# OneBible · 影视场景库

**[打开可视化素材库 ↗](https://mujian0086.github.io/onebible-scene-kit/?lang=zh) · [我们的主张](https://mujian0086.github.io/onebible-scene-kit/?lang=zh#about) · [贡献者](CONTRIBUTORS.md) · [反馈与合作](https://mujian0086.github.io/onebible-scene-kit/?lang=zh#contact)**

我们盼望共同读经和创作能增进教会之间的理解与合一。我们从新教背景出发，在读经软件和影视素材中都尽量保持中立，欢迎天主教、东正教、各新教传统、犹太社群和所有感兴趣的朋友按自己的需要使用。若有疏漏，请告诉我们，我们会尽快回应并作出必要的调整。

**[English](README.md) · [搜索 407 条素材记录](catalog/library.csv) · [下载](https://github.com/mujian0086/onebible-scene-kit/releases) · [影视制作流程](docs/01-制作流程.md) · [许可与来源](RIGHTS.md)**

OneBible 有两个方向。**读经软件**正在规划中。**电影级可视化**从这里开始，按经文和地点积累可编辑的 Blender 场景、道具、机位和制作经验。

| [埃及 · 创世记 41 章 47–57 节](egypt/README.md) | [伯利恒 · 路加福音 2 章 8–16 节](#守夜) |
| --- | --- |
| [![尼罗河上的粮船](egypt/upriver.jpg)](egypt/README.md) | [![月光下的伯利恒](previews/1105.jpg)](#守夜) |
| 同一座河畔城镇的丰年与饥年。6 个场景、14 个源库、225 个集合。 | 从野地到马槽的牧人视角。182 个可复用集合和一条完整的摄影机动画。 |
| [**埃及 ZIP · 1.13 GB**](https://github.com/mujian0086/onebible-scene-kit/releases/download/egypt-v0.1.0/Egypt-Genesis41.zip) · [机位表](egypt/cameras.csv) · [署名](egypt/RIGHTS.md) | [**《守夜》整场 · 695 MiB**](https://github.com/mujian0086/onebible-scene-kit/releases/download/v0.2.0/The-Watch.blend) · [入门包 · 108 MiB](https://github.com/mujian0086/onebible-scene-kit/releases/download/v0.2.0/Starter.blend) |

**想单独取一件道具？** 在[总目录](catalog/library.csv)搜“陶罐”，就能对比两地的造型。也可以[下载仓库](https://github.com/mujian0086/onebible-scene-kit/archive/refs/heads/main.zip)，解压后打开 `Library.html` 离线筛选。再从上表下载对应的模型包，埃及包要完整解压。在 Blender 5.3 中选择「文件 → 追加 → 清单里的 .blend 文件 → Collection」，按集合名取用。数量包含变体和重复摆放。

[如何加入新场景](CONTRIBUTING.md) · [供软件读取的经文索引](library.json) · [埃及预览与使用方法](egypt/README.md)

## 守夜

*那一夜，如果你是伯利恒城外的牧人，会看见什么？*

《守夜》是一部 80 秒的第一人称短片，取材于《路加福音》2 章 8–16 节。我们用 Blender 搭起野地、村巷和马槽，跟着一位牧人走到陌生人家的门口。你可以只取走一盏油灯，也可以沿用整座村庄，拍自己的故事。

## 完整工程

| [下载 v0.2.0](https://github.com/mujian0086/onebible-scene-kit/releases/tag/v0.2.0) | 用 Blender 5.3 打开 |
| --- | --- |
| [**Starter.blend**](https://github.com/mujian0086/onebible-scene-kit/releases/download/v0.2.0/Starter.blend) · 108 MiB | 12 件可移动模型，包含一家三口、羊、陶灯和石槽。按 **Home** 显示全部。 |
| [**The-Watch.blend**](https://github.com/mujian0086/onebible-scene-kit/releases/download/v0.2.0/The-Watch.blend) · 695 MiB | 整场布景、内嵌贴图、灯光与 28 mm 摄影机动画。按**小键盘 0** 进入牧人的视角。 |

两个文件都可以独立打开，无需插件。Git 仓库提供脚本、文档与目录。要使用配套工具，请将两个文件放入仓库的 `models/` 目录，运行 `python tools/verify.py`。[渲染与交付](docs/render.md) · [验证记录](docs/checks.md)

## 轻量练习 · 五件石作

[**直接下载 Stone-study.blend · 649 KiB**](https://github.com/mujian0086/onebible-scene-kit/raw/refs/heads/main/examples/Stone-study.blend) · [许可](LICENSE)

用 Blender 5.3 打开，按 **Home** 显示全部。文件内有石槽、门槛、院墙与两段矮墙，采用简化网格和程序材质，适合试构图、核对尺寸。下方画廊展示的是制作版模型。

## 四个时刻

| 野地守夜 · 第 1 帧 | 光照到羊群 · 第 236 帧 |
| :--- | :--- |
| ![夜晚的羊群](previews/1.jpg) | ![亮起来的山坡](previews/236.jpg) |
| **进伯利恒 · 第 865 帧** | **停在门外 · 第 1660 帧** |
| ![巷口](previews/865.jpg) | ![从门外看向马槽](previews/1660.jpg) |

全片只在第 36 秒硬切一次。牧人差点走过那扇门，听到动静才放慢脚步，犹豫着回头。镜头停在门外。最后八秒，现场画面留在经文后面。天空、调色和磨砂片尾都在[后期](docs/render.md)完成。

## 单件模型棚拍预览

| 羊 · Sheep 01 | 石槽 · Limestone feed trough 01 | 陶灯 · Oil lamp 01 |
| :---: | :---: | :---: |
| ![羊](previews/sheep.jpg) | ![石槽](previews/manger.jpg) | ![陶灯](previews/lamp.jpg) |
| **藤篮 · Lidded basket 01** | **水壶 · Water flask** | **石墙 · Weathered courses 01** |
| ![藤篮](previews/basket.jpg) | ![陶壶](previews/flask.jpg) | ![旧石墙](previews/wall.jpg) |

[232 个集合](catalog/collections.csv)中，**182 个标为可复用资产**，另有 45 个场景组合和 5 个灯光、定位或摄影机集合。数量包含同一设计的不同摆放与变体，例如 38 只羊和 63 个陶罐。三位人物按本片机位制作，动作有限。建筑和服装包含艺术推想。

在 Blender 中选择**文件 → 追加 → The-Watch.blend → Collection**，启用集合实例。移动实例可以保留内部动画。也可以在仓库根目录执行下列命令，单独导出羊和油灯。

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 13 -P tools/extract.py -- ../props.blend "Sheep 01" "Oil lamp 01"
```

## 把工作流带到下一部片子

1. 先读[制作流程](docs/01-制作流程.md)，用[镜头表](templates/镜头表.csv)和[声音点位](templates/cues.csv)安排动作与停顿。
2. 对照[逐帧摄影机表](catalog/camera.csv)研究运镜。用[物件表](catalog/objects.csv)查找 7,320 个物件，或在本地打开 [Catalog.html](Catalog.html) 筛选集合。
3. 参考[现场排障](docs/02-现场排障.md)检查悬空植被、墙面黑缝、人物穿插与光源。先[试渲六帧](docs/render.md)，再决定是否分批渲染。[Colab 笔记本](Colab.ipynb)默认关闭渲染。
4. 欢迎[贡献模型和制作经验](CONTRIBUTING.md)，附上[素材来源](templates/素材来源.csv)、测试图和[复盘记录](templates/复盘.md)。

工具可以生成节奏示范音轨。原片录音和总混未随包分发，请为自己的作品另配有使用权的声音。

## 署名

> [《守夜》](https://github.com/mujian0086/onebible-scene-kit) · **OneBible** · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)

OneBible 自制模型、场景、动画、预览和文档允许商用与改编，请保留来源、署名和许可链接，改编时注明改动。工具采用 [MIT](LICENSE-MIT.txt)。[Poly Haven](catalog/polyhaven.csv) 与 [MakeHuman](catalog/makehuman.csv) 的上游素材保留原 CC0 条款，详见[授权记录](RIGHTS.md)。

制作流程参考了[江南老家](https://github.com/garycaogan/gary-hometown-3d)和 [The Ninth Toll](https://github.com/RezAIT00/agent-demos/tree/main/prompts/ninth-toll)。
