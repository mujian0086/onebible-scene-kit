# OneBible · Scene Kit

**[ScrollBible models](https://mujian0086.github.io/onebible-scene-kit/scrollbible/)** · [Download the GLBs](https://github.com/mujian0086/onebible-scene-kit/releases/download/scrollbible-models-v1.0.0/ScrollBible-Models-1.0.0.zip) · [Read Genesis 22](https://mujian0086.github.io/bible-visual-reader-site/) · [Illustrated Bible](https://github.com/mujian0086/onebible-illustrated)

ScrollBible is the interactive scroll experience within OneBible. Its film and scroll artists share this library. Browse [234 model IDs with near and far meshes](docs/scrollbible/), including a pair of color variants, and 18 assembled examples. The earlier 407 Blender collections remain available below.

[![Merchant vessel assembled from the ScrollBible seafaring collection](docs/scrollbible/studio/SB05-ship.webp)](https://mujian0086.github.io/onebible-scene-kit/scrollbible/)

**[Open the visual library ↗](https://mujian0086.github.io/onebible-scene-kit/) · [Our vision](https://mujian0086.github.io/onebible-scene-kit/#about) · [Contributors](CONTRIBUTORS.md) · [Feedback and collaboration](https://mujian0086.github.io/onebible-scene-kit/#contact)**

We hope that reading and creating together will foster understanding and unity among churches. We come from a Protestant background and aim for a neutral presentation in the Bible reader and the filmmaking library. Catholics, Orthodox Christians, Protestants, Jewish communities and everyone interested are welcome to use these resources in their own way. Please tell us what we have overlooked. We will respond and make needed changes as promptly as we can.

**[Prop Fit example](examples/prop-fit/) · [Search 407 collections](catalog/library.csv) · [Downloads](https://github.com/mujian0086/onebible-scene-kit/releases) · [Filmmaking workflow](docs/workflow.md) · [Troubleshooting](docs/troubleshooting.md) · [Credits](RIGHTS.md)**

OneBible brings together **Bible reading** and **cinematic visualization**. [OneBible Illustrated](https://github.com/mujian0086/onebible-illustrated) is available for offline reading. This repository is the filmmaking library, with editable Blender locations, props, cameras and production notes organized by passage.

| [Egypt · Genesis 41:47–57](egypt/README.md) | [Bethlehem · Luke 2:8–16](#the-watch) |
| --- | --- |
| [![A grain boat on the Nile](egypt/upriver.jpg)](egypt/README.md) | [![Moonlit Bethlehem](previews/1105.jpg)](#the-watch) |
| One town in plenty and famine. 6 scenes, 14 libraries and 225 collections. | The shepherd’s route from field to shelter. 182 reusable collections and an animated camera. |
| [**Egypt ZIP · 1.12 GB**](https://github.com/mujian0086/onebible-scene-kit/releases/download/egypt-v0.1.0/Egypt-Genesis41.zip) · [Camera list](egypt/cameras.csv) · [Credits](egypt/RIGHTS.md) | [**The Watch · 695 MiB**](https://github.com/mujian0086/onebible-scene-kit/releases/download/v0.2.0/The-Watch.blend) · [Starter · 108 MiB](https://github.com/mujian0086/onebible-scene-kit/releases/download/v0.2.0/Starter.blend) |

**Find one prop.** Search the [combined index](catalog/library.csv) or open `Library.html` locally after [downloading the repository](https://github.com/mujian0086/onebible-scene-kit/archive/refs/heads/main.zip). Look up “clay jar” to compare both locations. Download the matching pack above. In Blender 5.3 choose **File → Append → the listed .blend → Collection**. Extract Egypt in full first. Search by ID prefix in the Egypt libraries and by full name in The Watch. Counts include variants and repeated placements.

[How to add a location](CONTRIBUTING.md) · [Passage index for software](library.json) · [Egypt setup and previews](egypt/README.md)

## The Watch

*What would you have seen as a shepherd outside Bethlehem that night?*

**The Watch** is an 80-second, first-person telling of Luke 2:8–16. We built the hills, village and shelter in Blender, then followed one shepherd from the flock to a stranger’s doorway. This kit lets you borrow a single prop, study the camera or stage a different story in the same village.

## Production files

| [Download v0.2.0](https://github.com/mujian0086/onebible-scene-kit/releases/tag/v0.2.0) | What opens in Blender 5.3 |
| --- | --- |
| [**Starter.blend**](https://github.com/mujian0086/onebible-scene-kit/releases/download/v0.2.0/Starter.blend) · 108 MiB | Twelve movable models, including the family, a sheep, a lamp and the manger. Press **Home** to frame them all. |
| [**The-Watch.blend**](https://github.com/mujian0086/onebible-scene-kit/releases/download/v0.2.0/The-Watch.blend) · 695 MiB | The full location, packed textures, lighting and animated 28 mm camera. Press **Numpad 0** for the shepherd’s view. |

Both files open without add-ons. The Git repository contains the production tools, documentation and catalogue. To use the tools, put both downloaded files in `models/` and run `python tools/verify.py`. [Setup and rendering](docs/render.md) · [Test record](docs/checks.md)

## Lightweight study · five stone pieces

[**Download Stone-study.blend · 649 KiB**](https://github.com/mujian0086/onebible-scene-kit/raw/refs/heads/main/examples/Stone-study.blend) · [License](LICENSE)

Open the file in Blender 5.3 and press **Home**. This standalone study contains the trough, threshold, courtyard wall and two low wall sections with simplified geometry and procedural materials. Use it for blocking and scale tests. The gallery below shows the production assets.

## Inside the scene

| The flock · frame 1 | Light reaches the hillside · 236 |
| :--- | :--- |
| ![Sheep at night](previews/1.jpg) | ![Light over the field](previews/236.jpg) |
| **Entering Bethlehem · 865** | **At the threshold · 1660** |
| ![Village entrance](previews/865.jpg) | ![The family seen from outside](previews/1660.jpg) |

There is one hard cut at 36 seconds. Later, the shepherd hears a faint sound, slows down and looks back. The camera stops outside. In the final eight seconds the last image stays under the verse. The sky, colour grade and frosted ending are applied in [post-production](docs/render.md).

## Models in studio light

| Sheep 01 | Limestone feed trough 01 | Oil lamp 01 |
| :---: | :---: | :---: |
| ![Sheep](previews/sheep.jpg) | ![Manger](previews/manger.jpg) | ![Lamp](previews/lamp.jpg) |
| **Lidded basket 01** | **Water flask** | **Weathered courses 01** |
| ![Woven basket](previews/basket.jpg) | ![Clay flask](previews/flask.jpg) | ![Stonework](previews/wall.jpg) |

The [232 indexed groups](catalog/collections.csv) include **182 asset collections**, 45 scenery groups and 5 camera, light or positioning groups. Counts include variants and repeated placements, such as 38 sheep and 63 clay jars. The three people have limited animation for this shot. The architecture and costumes are artistic interpretations.

To reuse a model, choose **File → Append → The-Watch.blend → Collection** and turn on **Instance Collections**. Move the instance to preserve the local animation. Or create a separate file from a terminal in the kit folder.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 13 -P tools/extract.py -- ../props.blend "Sheep 01" "Oil lamp 01"
```

## Follow the production

1. [Plan the scene](docs/workflow.md) with the [shot list](templates/shot-plan.csv) and [sound cues](templates/cues.csv).
2. Inspect the [camera at every frame](catalog/camera.csv) or search the [7,320 objects](catalog/objects.csv). Open [Catalog.html](Catalog.html) locally for offline filtering.
3. [Render six proof frames](docs/render.md), review light and framing, then render in batches. The optional [Colab notebook](Colab.ipynb) starts with rendering disabled.
4. [Contribute a prop or a production note](CONTRIBUTING.md). Include its source, viewing distance and a test image.

The original recordings and final mix are excluded. The included sound generator creates a timing guide. For an actual production, bring your own cleared audio.

## Credit

> [The Watch](https://github.com/mujian0086/onebible-scene-kit) by **OneBible** · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Indicate changes when adapting the work. OneBible’s models, scenes, animation, previews and documentation use CC BY 4.0. [MIT](LICENSE-MIT.txt) covers the tools. [Poly Haven](catalog/polyhaven.csv) and [MakeHuman](catalog/makehuman.csv) assets retain their original CC0 terms. See [source records and exceptions](RIGHTS.md).

Workflow references include [Gary’s Hometown](https://github.com/garycaogan/gary-hometown-3d) and [The Ninth Toll](https://github.com/RezAIT00/agent-demos/tree/main/prompts/ninth-toll).
