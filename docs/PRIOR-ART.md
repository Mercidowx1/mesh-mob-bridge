# Related projects and project distinction

Research checked on 2026-12-13. This is an initial scan, not a claim that every Blockbench/Minecraft tool has been catalogued.

## Blockbench MCP Plugin

Jason J. Gardner's Blockbench MCP plugin already lets AI clients inspect and edit Blockbench projects, including mesh creation/editing workflows. It addresses the authoring interface. This project will not duplicate that work; it focuses on getting a validated mesh asset into a NeoForge entity and previewing it in game.

Source: <https://github.com/jasonjgardner/blockbench-mcp-plugin>

## glTF to Minecraft

HadesScience's Blockbench plugin imports glTF/GLB and converts models into Minecraft-compatible outputs, including cube-based GeckoLib and Bedrock models. Rounded forms are represented with thin plates/cubes. It is a valuable adjacent project, but its described input path is glTF/GLB and its model reconstruction approach differs from rendering the authored `.bbmodel` mesh topology directly.

Source: <https://github.com/HadesScience/gltf-to-minecraft>

## GeckoMesh

Bay4lly's GeckoMesh project adds Bedrock-style PolyMesh geometry to GeckoLib's model pipeline. Its project page lists NeoForge 20.4.x through Minecraft 1.21.11 and describes a Bedrock `poly_mesh` section in geometry JSON. Exact artifact availability for NeoForge 1.21.1 still needs to be checked against its Files/releases before we promise that target.

## GeckoMeshy Blockbench plugin

The prior-art review found a nearer match than we first realized. GeckoMeshy's source enables mesh elements in Blockbench's Bedrock and GeckoLib formats, and attaches mesh parsing/compiling hooks to those exporters. It already covers an important part of the Generic Model → GeckoLib/Bedrock mesh path. This repository must not present “export mesh from Blockbench” as an unsolved problem or reimplement GeckoMeshy.

The project direction is now to build the missing, reproducible *mod-author workflow around* that existing ecosystem: inspect/validate an MCP-authored Generic project, package export + texture + GeckoMesh/GeckoLib metadata for a specific NeoForge target, and provide a working in-game fixture with clear compatibility evidence. If investigation shows GeckoMeshy already handles all of this well, the better open-source work may be an upstream contribution or documentation rather than a competing project.

Sources:

- <https://github.com/Bay4lly/geckomesh>
- <https://github.com/Bay4lly/geckomesh/blob/main/gradle.properties>
- <https://github.com/Bay4lly/geckomesh/blob/main/neoforge/build.gradle>
- <https://www.curseforge.com/minecraft/mc-mods/geckomesh>

## The gap this project will test

The initial hypothesis is a focused handoff from Blockbench MCP-authored Generic projects to a reproducible NeoForge mod preview, using GeckoMesh/GeckoMeshy where they already solve mesh export/rendering. The prototype must compare its output with this existing route before building a separate renderer.

The project will describe this as a tested capability only after a successful in-game preview and repeatable build exist.
