#!/usr/bin/env python3
"""Convert the supported Blockbench Generic mesh subset to Mesh Mob Bridge JSON.

This first version intentionally rejects unsupported data instead of guessing.
It has no third-party dependencies and never modifies its input project.
"""

from __future__ import annotations

import argparse
import base64
import json
import math
import re
import sys
from pathlib import Path
from typing import Any


class ConversionError(Exception):
    pass


def fail(message: str) -> None:
    raise ConversionError(message)


def finite_vector(value: Any, length: int, label: str) -> list[float]:
    if not isinstance(value, list) or len(value) != length:
        fail(f"{label}: expected an array of {length} numbers")
    result = []
    for component in value:
        if not isinstance(component, (int, float)) or not math.isfinite(component):
            fail(f"{label}: contains a non-finite or non-numeric value")
        result.append(float(component))
    return result


def safe_output_path(root: Path, relative: str) -> Path:
    candidate = (root / relative).resolve()
    if candidate != root.resolve() and root.resolve() not in candidate.parents:
        fail(f"Texture path escapes the output folder: {relative}")
    return candidate


def texture_bytes(texture: dict[str, Any], source_dir: Path) -> bytes:
    source = texture.get("source")
    if isinstance(source, str) and source.startswith("data:"):
        match = re.fullmatch(r"data:image/png;base64,([A-Za-z0-9+/=\r\n]+)", source)
        if not match:
            fail(f"Texture '{texture.get('name', '?')}' must be an embedded PNG for now")
        try:
            encoded = re.sub(r"\s+", "", match.group(1))
            return base64.b64decode(encoded, validate=True)
        except ValueError as exc:
            fail(f"Invalid embedded PNG in texture '{texture.get('name', '?')}': {exc}")

    relative = texture.get("relative_path") or texture.get("path")
    if not isinstance(relative, str) or not relative.strip():
        fail(f"Texture '{texture.get('name', '?')}' has no embedded source or relative path")
    # Blockbench stores paths with either slash convention depending on platform.
    path = (source_dir / relative.replace("\\", "/")).resolve()
    if source_dir.resolve() not in path.parents:
        fail(f"Texture path escapes the .bbmodel folder: {relative}")
    if path.suffix.lower() != ".png" or not path.is_file():
        fail(f"Texture file not found or not PNG: {relative}")
    try:
        return path.read_bytes()
    except OSError as exc:
        fail(f"Could not read texture '{relative}': {exc}")


def convert(source: Path, output: Path) -> dict[str, Any]:
    try:
        project = json.loads(source.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"Could not read Blockbench project: {exc}")

    meta = project.get("meta", {})
    if meta.get("model_format") != "free":
        fail("Expected a Blockbench Generic Model project (meta.model_format = 'free')")
    elements = project.get("elements")
    if not isinstance(elements, list) or not elements:
        fail("Project has no model elements")

    textures = project.get("textures", [])
    if not isinstance(textures, list) or not textures:
        fail("Project must contain at least one PNG texture")

    groups = project.get("groups", [])
    if not isinstance(groups, list):
        fail("Project groups field must be an array")
    for group_index, group in enumerate(groups):
        if not isinstance(group, dict):
            fail(f"Group entry {group_index} is invalid")
        rotation = finite_vector(group.get("rotation", [0, 0, 0]), 3, f"Group {group_index} rotation")
        if any(abs(component) > 1e-7 for component in rotation):
            fail(f"Group '{group.get('name', group_index)}' is rotated; animated/rotated group transforms are not supported yet")

    output.mkdir(parents=True, exist_ok=True)
    texture_files: list[str] = []
    texture_sizes: list[list[int]] = []
    for index, texture in enumerate(textures):
        if not isinstance(texture, dict):
            fail(f"Texture entry {index} is invalid")
        filename = f"texture_{index}.png"
        data = texture_bytes(texture, source.parent)
        if not data.startswith(b"\x89PNG\r\n\x1a\n"):
            fail(f"Texture {index} is not a valid PNG file")
        (output / filename).write_bytes(data)
        texture_files.append(filename)
        width = texture.get("uv_width") or texture.get("width") or project.get("resolution", {}).get("width", 16)
        height = texture.get("uv_height") or texture.get("height") or project.get("resolution", {}).get("height", 16)
        if not isinstance(width, (int, float)) or not isinstance(height, (int, float)) or width <= 0 or height <= 0:
            fail(f"Texture {index} has invalid UV dimensions")
        texture_sizes.append([int(width), int(height)])

    meshes: list[dict[str, Any]] = []
    warnings: list[str] = []
    for element_index, element in enumerate(elements):
        element_type = element.get("type")
        if element_type != "mesh":
            fail(f"Element {element_index} ('{element.get('name', '?')}') is {element_type!r}; only mesh elements are supported")
        rotation = finite_vector(element.get("rotation", [0, 0, 0]), 3, f"Element {element_index} rotation")
        if any(abs(component) > 1e-7 for component in rotation):
            fail(f"Element {element_index} ('{element.get('name', '?')}') is rotated; mesh element rotations are not supported yet")

        vertices_raw = element.get("vertices")
        faces_raw = element.get("faces")
        if not isinstance(vertices_raw, dict) or not isinstance(faces_raw, dict) or not faces_raw:
            fail(f"Element {element_index} must have vertex and face maps")
        keys = list(vertices_raw.keys())
        key_to_index = {key: index for index, key in enumerate(keys)}
        vertices = [finite_vector(vertices_raw[key], 3, f"Element {element_index} vertex {key}") for key in keys]

        faces = []
        for face_key, face in faces_raw.items():
            indices = face.get("vertices") if isinstance(face, dict) else None
            uv_map = face.get("uv") if isinstance(face, dict) else None
            if not isinstance(indices, list) or len(indices) < 3:
                fail(f"Element {element_index}, face {face_key}: expected at least 3 vertex references")
            if len(indices) != 3 and len(indices) != 4:
                warnings.append(f"{element.get('name', '?')}/{face_key}: {len(indices)}-sided face will be fan-triangulated")
            missing = [key for key in indices if key not in key_to_index]
            if missing:
                fail(f"Element {element_index}, face {face_key}: references missing vertices {missing}")
            if not isinstance(uv_map, dict):
                fail(f"Element {element_index}, face {face_key}: missing per-vertex UV map")
            uvs = []
            for key in indices:
                if key not in uv_map:
                    fail(f"Element {element_index}, face {face_key}: no UV for vertex {key}")
                uvs.append(finite_vector(uv_map[key], 2, f"Element {element_index}, face {face_key}, UV {key}"))

            texture_index = face.get("texture")
            if texture_index is None:
                fail(f"Element {element_index}, face {face_key}: untextured faces are not supported yet")
            if not isinstance(texture_index, int) or texture_index < 0 or texture_index >= len(textures):
                fail(f"Element {element_index}, face {face_key}: invalid texture index {texture_index!r}")
            faces.append({
                "vertices": [key_to_index[key] for key in indices],
                "uv_pixels": uvs,
                "texture": texture_index,
            })

        meshes.append({
            "name": element.get("name", f"mesh_{element_index}"),
            "origin": finite_vector(element.get("origin", [0, 0, 0]), 3, f"Element {element_index} origin"),
            "vertices": vertices,
            "faces": faces,
        })

    height_values = [vertex[1] for mesh in meshes for vertex in mesh["vertices"]]
    model = {
        "format": "mesh-mob-bridge",
        "format_version": 1,
        "source": {"format": "blockbench", "model_format": "free"},
        "texture_sizes": texture_sizes,
        "textures": texture_files,
        "coordinate_units": "blockbench_model_units",
        "meshes": meshes,
        "bounds": {
            "min_y": min(height_values),
            "max_y": max(height_values),
        },
        "warnings": warnings,
    }
    target = safe_output_path(output, "model.meshbridge.json")
    target.write_text(json.dumps(model, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return model


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert Blockbench Generic mesh elements into Mesh Mob Bridge runtime JSON")
    parser.add_argument("input", type=Path, help="Blockbench Generic Model .bbmodel")
    parser.add_argument("--out", type=Path, required=True, help="Output folder for JSON and copied PNG textures")
    args = parser.parse_args()
    try:
        model = convert(args.input.resolve(), args.out.resolve())
    except ConversionError as exc:
        print(f"mesh-mob-bridge: error: {exc}", file=sys.stderr)
        return 2
    vertex_count = sum(len(mesh["vertices"]) for mesh in model["meshes"])
    face_count = sum(len(mesh["faces"]) for mesh in model["meshes"])
    print(f"Converted {len(model['meshes'])} meshes, {vertex_count} vertices, {face_count} faces, {len(model['textures'])} texture(s).")
    for warning in model["warnings"]:
        print(f"warning: {warning}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
