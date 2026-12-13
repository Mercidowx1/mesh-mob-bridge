# Project plan: make the bridge useful to mod authors

## The concrete problem

Blockbench MCP already lets Claude/Codex manipulate a model in Blockbench. The missing step for our use case is taking custom mesh geometry and its authored UVs into a real Java Edition mob preview without rebuilding organic shapes out of cubes.

## First user

An artist or small mod team building a custom, textured creature in Blockbench Generic Model and targeting Minecraft Java 1.21.1 with NeoForge.

## First milestone

1. Validate a Generic Model mesh project with actionable diagnostics.
2. Compare a handoff using GeckoMeshy + GeckoMesh against a direct NeoForge route.
3. Package the model, texture, loader dependencies, and a summonable preview entity for the route that works reliably on the selected 1.21.1 target.
4. Document the steps from an MCP-authored Blockbench project to a local game preview.
5. Keep example content legally redistributable and the user's private creature out of the public repo unless a license is approved.

## Why it can be an open-source project

The intended contribution surface is specific: real `.bbmodel` fixtures, export edge cases, UV correctness, NeoForge compatibility reports, and integration examples. The project must complement existing tools and earn adoption through working artifacts and contributors; a new repository by itself does not establish eligibility for a developer program.

## Honest status

The repository has an early strict mesh parser/converter and a NeoForge MDK foundation. Its final scope still depends on the GeckoMeshy/GeckoMesh compatibility audit. The in-game evidence, user documentation, and public contributor activity are not complete. Do not claim user counts, downloads, compatibility, or program eligibility without public evidence.
