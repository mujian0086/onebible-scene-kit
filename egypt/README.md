# Egypt · Genesis 41

![A grain boat on the Nile](upriver.jpg)

**[Download the Blender kit](https://github.com/mujian0086/onebible-scene-kit/releases/download/egypt-v0.1.0/Egypt-Genesis41.zip)** · [225 collections](collections.csv) · [126 camera entries](cameras.csv) · [Sources](sources.csv) · [License](RIGHTS.md)

A riverside town in the years of plenty and famine, inspired by Genesis 41:47–57. The same river bend, fields and grain yards tell two parts of the story. This is an artistic interpretation. Buildings, costumes, geography and vegetation are production choices.

| Plenty | Famine |
| --- | --- |
| ![Riverside fields and village](yard1.jpg) | ![Fallow fields and haze](lean1.jpg) |
| 01-City · frame 128 | 06-Famine · frame 54 |

Use the ID at the start of each name to match the English catalog with Blender. Internal names in the original scene files retain their production suffixes so that links continue to resolve.

## Open a scene

1. Extract the **whole ZIP**. Keep `places/` and `source/` side by side. Use Blender 5.3. The default GitHub source archive contains the guides only for Egypt.
2. Open `places/01-City.blend` and press **Numpad 0** for camera **12 (Distant sail)**. Select **37 (Village and fields)** in the Outliner and press **Ctrl + Numpad 0** for the wide view. Try the same camera in 06-Famine.
3. For one asset, use **File → Append → source/Riverboats.blend → Collection** and choose **NAV02**. Or add the extracted `source/` folder to Blender’s Asset Libraries. Work on a copy. Edits in a linked library can affect several scenes.

| File in places/ | First use | Cameras |
| --- | --- | ---: |
| 01-City.blend | Town and harvest | 46 |
| 02-Harvest.blend | Storing grain | 6 |
| 03-Distribution.blend | Distributing grain | 6 |
| 04-Boats.blend | Boats and rigging | 5 |
| 05-People.blend | 16 static posed figures | 17 |
| 06-Famine.blend | Town during famine | 46 |

![Boat study](boatA.jpg)

## Production limits

The 14 libraries include variants, assemblies and detail inserts. Camera counts include repeated views across scenes. People are for medium and distant shots. Isolated hands are framed inserts. Test your chosen angle and frame before rendering. Production stills predate the public pose and ground-contact revisions. The pack contains editable scenes without a finished film or soundtrack.

Tested in Blender 5.3.0 with script auto-run disabled. All 20 files opened with packed images and relative scene links. Both city layouts passed a static ground and obstacle check for 62 and 61 placements. This check covers the staged poses, not every possible animation frame. Verify extracted files against the included SHA256SUMS.

