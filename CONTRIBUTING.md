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
