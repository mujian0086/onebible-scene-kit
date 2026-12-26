# Egypt · Genesis 41 | 埃及 · 创世记 41 章

![A grain boat on the Nile | 尼罗河上的粮船](upriver.jpg)

**[Download the Blender kit · 下载场景包](https://github.com/mujian0086/onebible-scene-kit/releases/download/egypt-v0.1.0/Egypt-Genesis41.zip)** · [225 collections / 集合](collections.csv) · [126 camera entries / 机位](cameras.csv) · [Sources / 来源](sources.csv) · [License / 许可](RIGHTS.md)

A riverside town in the years of plenty and famine, inspired by Genesis 41:47–57. The same river bend, fields and grain yards tell two parts of the story. This is an artistic interpretation. Buildings, costumes, geography and vegetation are production choices.

同一处河湾，两段不同的时光。取材于《创世记》41 章 47–57 节。河道、耕地和粮仓可以跨镜头复用，建筑、服饰、地貌与植被均含艺术推演。

| Plenty · 丰年 | Famine · 饥年 |
| --- | --- |
| ![Riverside fields and village](yard1.jpg) | ![Fallow fields and haze](lean1.jpg) |
| 01-City · frame 128 | 06-Famine · frame 54 |

## Open a scene · 打开场景

1. Extract the **whole ZIP**. Keep `places/` and `source/` side by side. Use Blender 5.3. The default GitHub source archive contains the guides only for Egypt.<br>
   完整解压上方的专用 ZIP，保持两个文件夹同级。用 Blender 5.3 打开下表文件。GitHub 自动生成的源码包不含埃及模型。
2. Open `places/01-City.blend` and press **Numpad 0** for camera **12 远帆**. Select **37 村与田** in the Outliner and press **Ctrl + Numpad 0** for the wide view. Try the same camera in 06-Famine.<br>
   先看默认的 12 号远帆机位，再在大纲视图选中 37 号，按 Ctrl + 小键盘 0 切到全景。饥年用相同机位对照。没有小键盘也可在场景属性里选择相机。
3. For one asset, use **File → Append → source/Riverboats.blend → Collection** and choose **NAV02**. Or add the extracted `source/` folder to Blender’s Asset Libraries. Work on a copy. Edits in a linked library can affect several scenes.<br>
   单独取船可用「文件 → 追加」，进入上述源库的 Collection 选 NAV02。也可以把 source 文件夹加到偏好设置的资产库。多个场景共用源文件，建议先复制再改。

| File in places/ | First use · 用途 | Cameras |
| --- | --- | ---: |
| 01-City.blend | Town and harvest · 丰年城市 | 46 |
| 02-Harvest.blend | Storing grain · 入仓 | 6 |
| 03-Distribution.blend | Distributing grain · 放粮 | 6 |
| 04-Boats.blend | Boats and rigging · 舟船 | 5 |
| 05-People.blend | 16 static posed figures · 群演姿态 | 17 |
| 06-Famine.blend | Town during famine · 饥年城市 | 46 |

![Boat study | 船体与帆索](boatA.jpg)

## Production limits · 使用边界

The 14 libraries include variants, assemblies and detail inserts. Camera counts include repeated views across scenes. People are for medium and distant shots. Isolated hands are framed inserts. Test your chosen angle and frame before rendering. Production stills predate the public pose and ground-contact revisions. The pack contains editable scenes without a finished film or soundtrack.

14 个源库中的集合含变体、组合件和局部特写。机位按场景分别统计，含重复视角。群演适合中远景，手部特写需按原构图取景。预览图来自制作期，公开版调整了部分姿势和站位。请先试拍自己的视角。包内提供可编辑场景，未附成片及音轨。

Tested in Blender 5.3.0 with script auto-run disabled. All 20 files opened with packed images and relative scene links. Both city layouts passed a static ground and obstacle check for 62 and 61 placements. This check covers the staged poses, not every possible animation frame. Verify extracted files against the included SHA256SUMS.

已在禁用脚本自动执行的 Blender 5.3.0 下逐个打开全部 20 个文件，检查贴图打包和相对引用。两套城市分别检查了 62 和 61 处静态人物落地与障碍物相交情况，未逐帧测试动画。解压后可用包内 SHA256SUMS 校验文件。
