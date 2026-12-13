# Roadmap

## Milestone 0 — project foundation

- [x] Start from the official NeoForge 1.21.1 MDK.
- [x] Record the problem, target, and nearby open-source tools.
- [ ] Replace template demo content with the project namespace and minimum entity scaffold.

## Milestone 1 — static mesh preview

- [ ] Define and document the first supported Blockbench Generic Model subset.
- [ ] Add an offline converter that preserves per-face/per-vertex UVs and triangulates only where required by the renderer.
- [ ] Add a licensed tiny fixture for converter development.
- [ ] Audit GeckoMeshy export and GeckoMesh NeoForge artifact compatibility on 1.21.1 before choosing the runtime path.
- [ ] Render the fixture as a summonable NeoForge entity in a local development world, using the existing library if it fits.
- [ ] Capture a real game screenshot and explain current limitations.

## Milestone 2 — real asset workflow

- [ ] Preview the user's hongo model locally after the converter works.
- [ ] Get explicit license approval before including that artwork in a public release.
- [ ] Add an MCP-friendly or scriptable workflow to export/convert/preview without hand editing generated files.
- [ ] Publish versioned instructions and gather user reports.

## Later, based on user demand

- Animations and rig support.
- More Blockbench versions and Minecraft loaders.
- Integration or compatibility with GeckoLib/GeckoMesh where verified.
- Tooling for textures, model optimization, and agent-driven preview.
