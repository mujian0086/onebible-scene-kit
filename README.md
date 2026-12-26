# OneBible Scene Kit

**[中文](README.zh-CN.md) · [Downloads](https://github.com/mujian0086/onebible-scene-kit/releases) · [Asset index](catalog/collections.csv) · [Workflow](docs/workflow.md) · [Licenses](RIGHTS.md)**

*What would you have seen as a shepherd outside Bethlehem that night?*

![A shepherd looks down a moonlit lane in Bethlehem](previews/1105.jpg)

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
