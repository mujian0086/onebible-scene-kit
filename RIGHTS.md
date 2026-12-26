# Licenses and provenance · 许可与来源

© 2026 **OneBible** · [Source](https://github.com/mujian0086/onebible-scene-kit)

OneBible’s original models, scenes, animation, camera data, previews, guide arrangement, manuals, catalogue content and templates are available under [CC BY 4.0](LICENSE-CC-BY-4.0.txt). You may redistribute and adapt them, including for commercial projects. Credit OneBible, retain the source and license links, and indicate changes. The Python tools, notebook code and catalogue viewer code use the [MIT License](LICENSE-MIT.txt). Include the MIT notice with copies or substantial portions of that software.

OneBible 自制模型、布景、动画、相机数据、预览、示范编曲、文档、目录内容及模板采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)。允许商用与改编。请署名 OneBible，保留来源和许可链接并注明改动。工具、笔记本代码和目录浏览程序适用 MIT，分发代码时请保留相应声明。第三方原始素材仍按各自条款使用。

## Packs · 分场景署名

[**Egypt · Genesis 41**](egypt/RIGHTS.md) · [Input ledger / 输入来源表](egypt/sources.csv). See the Egypt guide for the ZIP contents and reuse limits. 以下示例及明细对应《守夜》，埃及请使用上方的独立署名和来源表。

### The Watch · 守夜

> [The Watch](https://github.com/mujian0086/onebible-scene-kit) by OneBible · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Adapted for this production.

Omit the last phrase for unmodified reuse. 直接使用原作时可去掉改编说明。

## Included third-party inputs

| Content | Evidence and processing | Upstream terms |
| --- | --- | --- |
| Stone, wood, linen, ground and related surfaces | [12 material sets](catalog/polyhaven.csv). Original image bytes compared with the MD5 field in Poly Haven’s /files/{id} response. [Image inventory](catalog/images.csv) records SHA-256 before and after packing and upstream URLs. Two linen JPEGs had production metadata removed without recompressing pixels. | [Poly Haven asset license](https://polyhaven.com/license) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| Vegetation, scattered stones, branches, bowls and baskets | [12 model sets](catalog/polyhaven.csv). All 24 local source libraries match their local ledger SHA-256. [899 mesh placements](catalog/geometry.csv) matched source-library geometry across 23 in-scene mesh data blocks. The fingerprint uses ordered local vertices rounded to six decimals and polygon indices. It excludes transforms, UVs, shaders and later modifications. | [Poly Haven](https://polyhaven.com/license) · CC0 1.0. Site text, thumbnails and logos are excluded. |
| Three posed figures | [Source table](catalog/makehuman.csv) lists the base mesh, weight reference and nine morph inputs matching Git blobs at the listed MPFB2 commit. Two skin PNGs and both matching material descriptors match SHA-256 of the [official system asset archive](https://static.makehumancommunity.org/assets/assetpacks/makehuman_system_assets.html). The local OBJ and material headers explicitly record CC0. They name Data Collection AB, Joel Palmius and Jonas Hauquier. | [MakeHuman and MPFB asset terms](https://static.makehumancommunity.org/about/license.html) · CC0 1.0 for these data assets. No application, add-on code or unrelated community asset pack is bundled. |
| Luke 2:14 in the example end card | [World English Bible Updated, Luke 2](https://ebible.org/engwebp/LUK02.htm). Retain the wording if using the translation name. The script uses the locally installed Pillow font. | [Public domain text and name guidance](https://ebible.org/engwebp/copyright.htm) |
| Timing guide | Generated tone cues with an instrumental sketch of Franz Xaver Gruber’s [1818 Silent Night melody](https://hymnary.org/hymn/JHCS1928/98). No sampled piano, modern recording, lyrics or imported performance. The arrangement, script and guide file are covered by the project licenses above. | Historical composition only. Clear rights for any replacement arrangement and recording separately. |

The upstream ledgers document provenance. They do not grant permission for a third party’s trademarks, endorsements or other non-copyright rights. Blender, FFmpeg and Python dependencies are installed separately under their own licenses. No external library is required to open either scene file in Blender.

## Project-built elements and exclusions

The project’s procedural sheep source constructs bodies, legs, fleece and head parts. The older asset research log rules out the shortlisted Sketchfab and paid sheep models. The final animated flock, camera motion, architecture, lighting and costumes include project work. Some use imported materials. Use [objects.csv](catalog/objects.csv) to trace objects, parent nodes and material slots. A mesh identity is not a guarantee of an independently authored design.

Excluded from this kit are old hidden relief figures and both supporting image files, unused images, external scan candidates, source photographs, production audio and stems, the original verse bitmap, original voice transcript, the finished movie, trial projects, cloud credentials and caches. Footage and audio licensed for inclusion in a film may require different terms for redistribution as source files. Use your own cleared recordings. For each new asset retain its source URL, author, exact terms and evidence covering distribution of editable files.

## 复核摘要

- Poly Haven 共 12 组模型、12 组表面材质。24 份本地源库与入库记录匹配。899 处扫描物件通过几何核对。103 个图像数据块的原始文件与官方清单匹配。作者列按本地来源台账保留，详细信息见各条上游链接。
- MakeHuman 人物相关的 11 份网格、权重和变形资料已对照 MPFB2 官方仓库，另外 2 张皮肤及 2 份材质描述与官方系统包逐一匹配。这里按实际资产核对，未将社区所有上传内容推定成同一许可。
- 图像共 105 个数据块、86 份不同的文件内容。同一图像可能由多个材质使用。提取后依然请附上本核查表。更换音轨、经文译本、字体或模型时重新核对发布范围。
- 本包包含可编辑的三维场景和节奏示范，未分发原片人声、现场录音或成片总混。

## Visual library · 可视化素材库

The gallery draws from the two releases above. Model previews are studio renders. Scene images are production stills. The 23 downloadable libraries include nine groups extracted from The Watch and fourteen Egypt libraries, including [a grass material update](egypt/RIGHTS.md). Gallery code uses the MIT license. Original previews use CC BY 4.0.

网页中 407 份模型集合配有独立棚拍预览，10 个场景视角使用制作期剧照。下载分为 9 个伯利恒源库和 14 个埃及源库。网页代码采用 MIT，原创预览图采用 CC BY 4.0。
