# Mesh Mob Bridge runtime format v1

The converter emits UTF-8 JSON (`model.meshbridge.json`) plus the referenced PNG files. Coordinates remain in Blockbench model units; one model unit is intended to map to one sixteenth of a Minecraft block in the renderer.

Each mesh stores its name, pivot (`origin`), an ordered vertex array, and faces. A face stores vertex indices, one pixel-space UV per corner, and a texture index. UVs are not merged by vertex: a single geometric vertex can have different UVs on adjacent faces. Texture UV dimensions are stored per texture in `texture_sizes`.

## Supported by converter v0

- Blockbench Generic Model project (`meta.model_format: free`).
- Polygon mesh elements only; no cubes or texture meshes.
- Triangles and quads, plus larger polygons that can be fan-triangulated (with a warning).
- Per-corner UVs and integer texture indices.
- Embedded PNGs and relative PNG files.
- Unrotated elements and groups.

The converter rejects missing vertices/UVs, invalid texture references, unsupported image types, unsafe texture paths, rotated transforms, and non-mesh elements. It does not silently flatten or voxelize geometry.

## Not implemented yet

Nested group hierarchy and transforms, element rotation, animation, material blending, transparency modes, normals/smoothing controls, cubes, and the NeoForge renderer. Until those are implemented, this JSON is an intermediate format rather than a ready-to-install mod asset.
