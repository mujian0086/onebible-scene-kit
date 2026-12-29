# Making a first-person biblical short

[First tests](production.md) · [Troubleshooting](troubleshooting.md) · [Handoff](../templates/handoff.md) · [Issues](../templates/issues.csv) · [Render and delivery](render.md) · [Timeline cues](../templates/cues.csv)

## What the viewer needs to understand

A shepherd is doing familiar work. An unexpected light changes a familiar shadow. An invitation sends the shepherd toward a village. The shepherd almost passes a door, hears a child and hesitates before looking in. The viewer can understand these decisions without reading a title.

For another story, make a three-column record of what the text explicitly says, what images or research support, and what the director is inventing. In this scene, the exact streets, vegetation, lamps, facial features, distances, weather and blocking are artistic choices. Modern photographs can inform erosion and reflected light. Check period objects separately.

## The shot plan

| Time | Visual beat | What to check |
| --- | --- | --- |
| 0–8 s | Watch the flock at eye level. Let the near sheep react. | Build an ordinary night first. No unexplained orange edge light or repeated cuts to similar views. |
| 8–30 s | Shadows change, the head rises, the field brightens, then quiet returns. | Record the temporary speech first. Give the response time. A short balance correction should settle without repeated shake. |
| 30–36 s | The destination becomes meaningful. | The companion speaks nearby. Let a line, step or breath carry attention toward the cut. |
| 36–57.5 s | Frame 865 starts the lane. Walk past inhabited houses. | Keep a forward intention. Let several windows glow. Introduce the instrumental line just above the ambient floor. |
| 57.5–62 s | A brief sound comes from the side. | Finish a partial step. Slow, listen, then turn with uncertainty. The camera stays outside. |
| 62–70 s | Recognize a feeding trough, linen and two people. | Bring the lamp, cloth folds and trough into focus. Keep human volume visible in the shade. Watch the doorpost parallax. |
| 70–80 s | Frost spreads over the same image. Hold long enough to read. | At 24 fps there are 1,728 moving frames and 192 held frames. Review the transition and verse on a small screen. |

## Build and iterate

1. Block in metres. Agree on camera height, a 28 mm lens, gate position, route width, roof clearance and frame rate. Keep the camera and timing under one editor. Log any exception before changing shared coordinates. The [camera table](../catalog/camera.csv) stores world-space position and quaternion at each frame. To reproduce it run `blender -b --factory-startup --disable-autoexec models/The-Watch.blend --python-exit-code 13 -P tools/camera.py -- ../camera.csv`. It reports camera position jumps and shortest orientation differences. Optical settings and animated focus remain in Blender.
2. Make a full-duration grey pass with provisional sound. Show it to someone unfamiliar with the script. Ask why the shepherd looks up, leaves and stops. Rewrite unclear reactions before adding surface detail. Compare a silent pass with a sound pass. A few held images cannot answer timing questions.
3. Test three risks in short moving sections. Start with the difficult doorway under low light. Follow with the flock and advancing light. Finally test the cut, search and hesitant turn. Compare matched frames, a short moving segment and the view at phone size. Fix one cause per revision.
4. Build what the camera can see. Block the silhouettes of distant hills in overlapping planes of terrain, with irregular vegetation clusters following slope and exposure. Give the wall a core, irregular bedding, mortar and a worn coping. Keep joint values connected to nearby stone. Run erosion, splash, smoke and wear across individual blocks. Vary wood end grain, cloth tension and edge thickness. Inspect the near four corners for flat gaps, oversized textures and repeated objects.
5. For vegetation, ray-cast candidate roots toward the intended ground surface. Exclude roof pieces and high-traffic strips. Log misses, excessive burial and height error. Inspect moving tips during gusts and support feet in their contact phase. Repeat this after edits. A collection pivot check cannot establish terrain contact.
6. Keep one dominant light direction and plausible bounce. Compare sky, open ground, occluded wall and lamp falloff on fixed exposure. Toggle lights separately to locate unexplained highlights. Inspect input depth and colour transform before lifting dark areas. Model a child and cloth as separate volumes. Check neck-to-face tone, hair seams and sleeve contact in side light before adjusting focus.
7. Place footsteps against observed weight transfer. Keep breath close and quiet. Reduce high-frequency wind on entering shelter. Use a single small infant cue and retain a short reaction delay. Compare the mix with and without the melody. Listen in mono and on a phone. Make captions from the actual final dialogue.
8. Freeze a scene checksum, shot ranges, render settings, post version and audio ID. Run a cheap proof, then a few full-resolution crops. Record startup, slowest frame, memory and storage per frame. Price the remaining work using actual worker rates. Assign non-overlapping ranges and one operator per output folder. Resume verified gaps. Re-encode only the layers you changed.
9. Deliver editable files, credits, checksums and test limits. Save the last accepted cut and a rollback note. For the next version log a defect, its evidence and what fixed it. Verify a model by appending to a blank file and checking placement, orientation, animation and packed inputs.

## Small-team review

The [Nanolize workflow](https://github.com/NVlabs/nanolize/tree/main/nano-code2video) inspired the separation of inexpensive preview, review and acceptance. Keep this experiment optional. Compare the same scene, seed, review time and budget with and without a shot checklist. Track missed defects, repeated work, render minutes, model cost, reviewer time and editability after one relight. Use one approved GPU and stop at the agreed limit. No cluster software or external evaluation code ships here.

## How to contribute

Provide a standalone collection, metre scale, base pivot, intended viewing distance, neutral preview, scene preview and a ledger row for every input. Include a before/after frame at the same time, the reproduction steps and any known limitations. Keep public examples free of personal paths and private notes. Record authorship and a redistribution grant before merging. For a public repository, keep scripts and docs in Git, distribute the large binary kit on a versioned release and publish its checksum beside it. See [GitHub file limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) and [releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases).

[Shot list](../templates/shots.csv) · [Sources](../templates/sources.csv) · [Retrospective](../templates/retrospective.md)
