# Blockbench Mesh Mob Bridge

**Working title.** An open source toolkit for taking a textured mesh mob from Blockbench Generic Model into a real Minecraft Java entity, with NeoForge 1.21.1 as the first target.

The goal is to keep the source model editable and preserve its mesh surfaces, per-corner UVs, texture, and proportions in game. The first vertical slice will use a static mob in a local development world. Animation, natural spawning, additional loaders, and production server support come later.

The first usable piece is an offline converter in `tools/bbmesh_convert.py`. The NeoForge runtime renderer is still to be built; no successful in-game render has been claimed yet.

## Why this exists

Blockbench's Generic Model supports custom polygon meshes, and existing GeckoMeshy/GeckoMesh tools already provide part of the path into GeckoLib and Minecraft. The remaining goal here is a repeatable, clearly validated route from an AI-assisted Blockbench project to a working mod preview on the exact NeoForge target, with setup and compatibility evidence instead of hand-tuned one-off steps.

This project is exploring a reproducible integration around existing mesh exporters/renderers first. It will only build a separate runtime renderer if the compatibility audit shows a real need that the existing tools do not cover.

## Initial scope

- Minecraft Java 1.21.1 and NeoForge.
- Static textured mesh entities first.
- A build-time asset bridge from Blockbench Generic Model into a documented runtime format.
- A small example mod that can load and display the converted model.
- Clear validation messages for unsupported geometry, UVs, transforms, or textures.
- A repeatable local preview workflow for mod developers and AI-assisted Blockbench workflows.

## Try the converter

Requires Python 3.10 or newer. The converter has no third-party Python dependencies and leaves the `.bbmodel` untouched:

```powershell
python tools/bbmesh_convert.py path\to\model.bbmodel --out build\mesh-preview
```

For the included redistributable fixture:

```powershell
python tools/bbmesh_convert.py examples/minimal_mesh/model.bbmodel --out build/mesh-preview
```

The converter writes `model.meshbridge.json` and copies the referenced PNG textures into the output folder. The supported subset and current rejections are documented in [the runtime format notes](docs/FORMAT.md). This produces intermediate runtime data; it does not yet launch Minecraft or render the entity.

The first milestone is a working vertical slice. Support for animations, multiple Minecraft versions, Fabric, Forge, or other engines is not claimed yet.

## Status

- [x] Confirm an official NeoForge 1.21.1 MDK and create an isolated local project.
- [x] Identify nearby projects and record the scope distinction.
- [x] Implement the first strict Blockbench Generic mesh converter.
- [ ] Inspect and specify the Generic Model mesh input we will support.
- [ ] Convert one licensed fixture into runtime geometry and texture resources.
- [ ] Render that fixture on a registered NeoForge entity.
- [ ] Capture a real in-game preview and publish repeatable setup instructions.

## Project documents

- [Technical scope and initial architecture](docs/TECHNICAL-SCOPE.md)
- [Related projects and the gap this project will test](docs/PRIOR-ART.md)
- [Roadmap](ROADMAP.md)

## Build environment

The starter project targets NeoForge **21.1.268**, Minecraft **1.21.1**, and Java **21**, sourced from the official [NeoForge 1.21.1 ModDevGradle MDK](https://github.com/NeoForgeMDKs/MDK-1.21.1-ModDevGradle). These versions are starter configuration, not yet a verified build of this project.

Once the first implementation is ready, the planned developer commands are `gradlew runClient` for the local preview and `gradlew build` for the mod artifact. They have not been run for this project yet.

## Contributions

The initial audience is Blockbench artists and Minecraft mod developers who create organic mobs and need a clear path from editable mesh geometry to an in-game entity. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proposed workflow once implementation begins.

## License

Project-authored source is intended to use the MIT License. The inherited NeoForge MDK notice is retained separately in `TEMPLATE_LICENSE.txt`. Example models and textures will each declare their own license and attribution before being included.

---

## Español

**Título provisional.** Herramientas abiertas para llevar un mob con mallas y textura desde Generic Model de Blockbench a una entidad real de Minecraft Java. El primer objetivo es NeoForge 1.21.1.

La primera pieza funcional es un conversor local que conserva mallas, UV por cara/vértice y texturas PNG. El renderer de NeoForge aún está pendiente; no afirmamos que ya se vea dentro de Minecraft.

El proyecto está en preparación. Primero validaremos una ruta directa y repetible desde `.bbmodel`; después añadiremos animaciones, más versiones y otras plataformas si la comunidad lo necesita.
