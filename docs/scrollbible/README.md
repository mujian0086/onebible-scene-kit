# ScrollBible models · OneBible Scene Kit 1.0

[Browse the gallery](https://mujian0086.github.io/onebible-scene-kit/scrollbible/) · [Download all models](https://github.com/mujian0086/onebible-scene-kit/releases/download/scrollbible-models-v1.0.0/ScrollBible-Models-1.0.0.zip) · [Release](https://github.com/mujian0086/onebible-scene-kit/releases/tag/scrollbible-models-v1.0.0) · [Model IDs](catalog.csv) · [Assemblies](examples.csv)

**ScrollBible** is OneBible’s interactive scroll experience. This library shares the film team’s scene models with artists building scrolls, films and real-time scenes. The [earlier Blender collections](https://mujian0086.github.io/onebible-scene-kit/) remain available separately.

Open a gallery image to see a larger render. Use the arrow keys to compare filtered results. These web previews use the original GLBs with directional lighting, shadows and filmic tone mapping. The versioned ZIP retains the original thumbnails.

![An assembled merchant vessel](studio/SB05-ship.webp)

## Try a model

1. Download and extract the ZIP. The website includes previews and the ship sample. Open **index.html** to browse locally, or use the two CSV files. No installation is needed to search the gallery.
2. In Blender, choose **File → Import → glTF 2.0** and select **examples/SB05-ship.glb**. Frame all objects with Home. Switch to Material Preview to see the painted sail and hull. Hide the starboard planking to inspect the ribs.
3. For a single model, import **collections/SB03-near.glb** and search the Outliner for **SB03-01** (dromedary). Keep the selected mesh and clear its display translation with Alt+G. For the lower-detail version, use the same ID in **SB03-far.glb**.
4. For web use, load a GLB with a glTF 2.0 loader. Find a mesh by the ID at the start of its name. Keep its UVs, embedded texture and vertex colors together. Use the same transform when changing detail and check contact points at your intended scale.

## What is included

Nine themed collections cover workshops, animals, woodlands, seafaring, the First Temple courtyard, Susa, springs and mines, wilderness journeys, and a Second Temple period public gateway. Each has a near and a far file. The 19 models in SB10 have an intermediate file. Seven keep their near geometry at this level to preserve their shape. The public court and colonnade are an artistic interpretation of a possible gateway. The site plan, inner courts and sanctuary are outside the scope of the model. The 234 catalog entries represent **233 distinct pairs of geometries**. The gold and silver couches (SB07-12 and SB07-03) use the same shapes with different colors. Eighteen assembled examples reuse the models. The ship example shows the hull and rigging without the cargo scene.

The GLBs use meters, with Y up and positive Z toward the viewer. The catalog dimensions use the near mesh and list width, height and depth. The collection grids are for browsing. Example files preserve scene placement. Animals are static poses. Water, fire and lightning are static shapes. Provide your own lighting and motion. Use the First Temple models for their intended setting. Shapes and colors are artistic interpretations.

## Credit and scope

OneBible created the geometry from procedural construction and Blender modeling. The surface atlas was generated from a seeded pattern. The GLBs contain mesh data, vertex color and the embedded texture. This edition organizes the components into display grids and includes isolated assemblies. The previews were rendered from these files.

Models, arrangements, previews, catalog and guide © OneBible, [CC BY 4.0](LICENSE-CC-BY-4.0.txt). Credit OneBible and include the source and license links. Describe changes when adapting the work. The HTML viewer code is provided under the [MIT License](LICENSE-MIT.txt).

> [ScrollBible models 1.0](https://github.com/mujian0086/onebible-scene-kit/releases/tag/scrollbible-models-v1.0.0) by OneBible · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

The release ZIP includes SHA256SUMS for the other files. Test imports used Blender 5.3.0. Models have two levels of detail and may need adjustment for another camera, rig or physical simulation.

[OneBible Illustrated](https://github.com/mujian0086/onebible-illustrated) · [Read Genesis 22](https://mujian0086.github.io/bible-visual-reader-site/)
