# Reuse and contributions

## Start with a search · 从复用开始

Open Library.html locally or run `python tools/library.py jar`. Try `python tools/library.py 埃及 梯子` or an exact collection code. Check the source license and intended camera distance before adapting a model. Keep the original asset ID in production notes and record your changes.

先按物件、经文或地点查找。换片复用时记录源集合 ID、版本、许可、修改内容和适用景别。保留原库，用新工程试拍。

## Add a location · 收录新场景

1. Give each location its own directory and versioned release. Include a bilingual guide, previews, camera list, credits and checksums. Keep editable models in the release. Test unpacking in a second directory and appending to a blank scene.
   每个场景单独发版。目录放双语说明、预览、机位、来源和校验值。大文件放 Release。换目录解压，测试整场和单件追加。
2. Follow [Egypt’s CSV](egypt/collections.csv). Preserve each ID across revisions. Assign new IDs for variants and keep the exact Blender collection name, including spaces. Add a pack to [library.json](library.json). Its passage range describes the inspiration. It carries no Bible text or user data.
   沿用已有 ID，变体单独编号。保留 Blender 原始名称与空格。在索引中登记经文、版本、预览、下载和署名链接。经文范围只说明创作取材。
3. Run `python tools/library.py --build` then `python tools/library.py --check`. Review both generated files. Update SHA256SUMS after all changes. Leave existing release links intact.
   重新生成并检查 Library.html 和 catalog/library.csv，更新校验值。每包按自身版本下载，保留旧片工程与链接。

## Review evidence

Read [the permissions record](RIGHTS.md) before circulating files. Open an issue or pull request for a small change with the following evidence.

1. State which collection, scene version and shot interval change. Note whether the pivot, units or shared parents change.
2. Fill one [provenance row](templates/素材来源.csv) per dependency. State whether redistribution of an editable source is allowed. Record any authorisation for new project work.
3. Attach matched framing before and after. For animation provide a short moving proof including contact and the cut. Include one original-size crop.
4. Reopen with factory settings. Append the changed asset to a blank file. Check the origin and the scene in metres, frame 1 and the most extreme pose. Confirm packed image bytes, external paths and no unwanted scripts.
5. Regenerate affected catalogues and digests. Record changes and known gaps. Keep old versions recoverable. Do not commit vendor caches, private paths, API responses, recordings of uncertain status or unlicensed art.

Start from [the shot plan](templates/shot-plan.csv) and [the cue sheet](templates/cues.csv). Use a clean review branch. Bring changes back only after permission and review.

## Gallery previews · 网页预览

The gallery lives in docs/. The two commands below rebuild the sheets from the repository root. Use a separate staging directory outside the repository. For the updated grass, put the gallery release of Banks.blend in a working copy of Egypt-Genesis41/source/. Running the first command for all assets takes time. Append one collection code such as BOAT01 to limit it to a single test. Existing JPEG and JSON pairs are skipped.

在仓库根目录操作。使用独立的暂存目录，埃及工作副本用网页发布的 Banks.blend。第一条命令可在末尾加 BOAT01 等编号，只试拍一个集合。第二条命令要求所有预览齐全。棚拍渲染只用于预览，不会保存修改到 Blender 源库。

```sh
blender -b --factory-startup --disable-autoexec -t 8 --python-exit-code 1 -P tools/gallery_render.py -- /path/to/The-Watch.blend /path/to/Egypt-Genesis41 /path/to/stage/stills
python tools/gallery_index.py /path/to/stage
```

Review the framing for each variant. To override a shot, put the revised JPEG and JSON together in stage/revised. Refresh catalog/watch-packs.json and catalog/gallery-files.json when changing file assignments. A new location also needs a localized name, category and release mapping in the gallery. Confirm every download against its release digest before publishing.

检查各变体的构图。如需重拍，将同名 JPEG 与 JSON 一并放入暂存目录的 revised 子目录。更新分包时同步检查文件映射与哈希。新地点还需要在网页中补充中英文名称、分类和发布链接。
