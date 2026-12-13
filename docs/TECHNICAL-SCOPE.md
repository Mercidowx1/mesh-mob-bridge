# Technical scope

## User problem

An artist can create a curved, textured mob from mesh elements in a Blockbench Generic Model, but that project is not itself a Java Edition entity model. The bridge should make the gap between editable authoring and a modded in-game preview understandable and repeatable.

## Proposed first vertical slice

1. Read one Blockbench Generic Model `.bbmodel` and its embedded or external texture.
2. Validate the subset the prototype supports and report exact element/face/UV errors instead of producing a silently damaged model.
3. Compare its geometry/UV output with GeckoMeshy's Blockbench GeckoLib or Bedrock exporter.
4. Prefer GeckoMesh + GeckoLib for runtime mesh rendering if a NeoForge 1.21.1-compatible artifact and fixture work reliably.
5. Package and register a minimal entity that can be summoned in a local development world.

Initial constraints to investigate before implementation: mesh-local vertex coordinates and element origins; group hierarchy and transforms; UV origin and texture dimensions; triangle and quad faces; winding and normals; entity scale, pivot, and shadow; resource reload and renderer caching.

## Explicit exclusions for v0

- Animation and skinned/deforming mesh support.
- Natural spawning, AI, loot, sounds, particles, and final gameplay behavior.
- Promise of support for every Blockbench file or every model format.
- Support for Minecraft versions other than 1.21.1, or loaders other than NeoForge.
- Publishing the user's hongo artwork or copied references without a clear license.

## Existing integration points

Blockbench MCP already gives AI agents tools to create and edit mesh geometry inside Blockbench. GeckoMeshy adds mesh parsing/compiling to Blockbench's Bedrock and GeckoLib exporters; GeckoMesh adds Bedrock-style PolyMesh geometry to GeckoLib's bake pipeline. This project should complement both with validation, target-specific packaging, and a reproducible end-to-end preview rather than recreate mesh editing or mesh rendering tools.

## Design principles

- Preserve source files and make conversions reproducible.
- Fail loudly on unsupported data and explain the fix.
- Keep mesh and texture handling cached after resource loading, not rebuilt per frame.
- Store example assets with explicit provenance and license.
- Separate client rendering classes from common/server code.
- Report measured scope and test evidence accurately.
