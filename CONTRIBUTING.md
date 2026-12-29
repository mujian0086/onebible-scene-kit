# Reuse and contributions

## Start with a search

Open Library.html locally or run `python tools/library.py jar`. Try `python tools/library.py Egypt ladder` or an exact collection code. Check the source license and intended camera distance before adapting a model. Keep the original asset ID in production notes and record your changes.

## Add a location

1. Give each location its own directory and versioned release. Include an English guide, previews, camera list, credits and checksums. Keep editable models in the release. Test unpacking in a second directory and appending to a blank scene.
2. Follow [Egypt’s CSV](egypt/collections.csv). Preserve each ID across revisions. Assign new IDs for variants and record the exact collection name or a unique stable ID prefix as used in Egypt. Add a pack to [library.json](library.json). Its passage range describes the inspiration. It carries no Bible text or user data.
3. Run `python tools/library.py --build` then `python tools/library.py --check`. Review both generated files. Update SHA256SUMS after all changes. Leave existing release links intact.

## Review evidence

Read [the permissions record](RIGHTS.md) before circulating files. Open an issue or pull request for a small change with the following evidence.

1. State which collection, scene version and shot interval change. Note whether the pivot, units or shared parents change.
2. Fill one [provenance row](templates/sources.csv) per dependency. State whether redistribution of an editable source is allowed. Record any authorisation for new project work.
3. Attach matched framing before and after. For animation provide a short moving proof including contact and the cut. Include one original-size crop.
4. Reopen with factory settings. Append the changed asset to a blank file. Check the origin and the scene in metres, frame 1 and the most extreme pose. Confirm packed image bytes, external paths and no unwanted scripts.
5. Regenerate affected catalogues and digests. Record changes and known gaps. Keep old versions recoverable. Do not commit vendor caches, private paths, API responses, recordings of uncertain status or unlicensed art.

Start from [the shot plan](templates/shot-plan.csv) and [the cue sheet](templates/cues.csv). Use a clean review branch. Bring changes back only after permission and review.

## Gallery previews

The gallery lives in docs/. The two commands below rebuild the sheets from the repository root. Use a separate staging directory outside the repository. For the updated grass, put the gallery release of Banks.blend in a working copy of Egypt-Genesis41/source/. Running the first command for all assets takes time. Append one collection code such as BOAT01 to limit it to a single test. Existing JPEG and JSON pairs are skipped.

```sh
blender -b --factory-startup --disable-autoexec -t 8 --python-exit-code 1 -P tools/gallery_render.py -- /path/to/The-Watch.blend /path/to/Egypt-Genesis41 /path/to/stage/stills
python tools/gallery_index.py /path/to/stage
```

Review the framing for each variant. To override a shot, put the revised JPEG and JSON together in stage/revised. Refresh catalog/watch-packs.json and catalog/gallery-files.json when changing file assignments. A new location also needs a localized name, category and release mapping in the gallery. Confirm every download against its release digest before publishing.
