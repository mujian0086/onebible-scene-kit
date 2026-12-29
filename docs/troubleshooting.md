# Troubleshoot a shot

[Village frame](../previews/1105.jpg) · [Workflow](workflow.md) · [Issue log](../templates/issues.csv)

Keep the original frame. Lock the camera, time and display transform. Change one cause at a time. Compare the full frame, phone size, a 100% crop and playback. Check whether defects in a brightened proof are visible at normal exposure.

| Symptom | Quick test and correction |
|---|---|
| Flat mountains or a village that feels too close | Disable textures. Break ridge silhouettes with valleys and terraces. Place trees by terrain and water. Check scale against doors, sheep and parallax. Reduce distant contrast. |
| Glowing grass or black lanes | Disable the fire, sky, windows and fill in turn. Trace bright edges to a source, limit window spill and preserve contact shadows. The opening camp light is off in N22. |
| Painted walls and black joints | Desaturate and check joint widths. Move sideways to inspect stone depth. Layer core, mortar, outer stones and coping. Vary pores and chips by stone and run weathering across joints. Inspect corners and openings. |
| Uniformly dirty bricks | Trace water, smoke and traffic. Wear down the threshold center, chip exposed edges and leave broad quiet surfaces. |
| Double ground or grass in the road | Look for overlapping slopes at ground level. Overlay footsteps on the scatter map, clear traveled areas, sink stones slightly and keep plants in cracks. Inspect the four corners. |
| Stiff cloth and plastic timber | Check suspension, sag and transmission. Vary light across folds. Align grain with the beam and add end grain, joints and soil marks. Inspect thickness and highlights. |
| Round sheep faces or spiky wool | Check the muzzle, cheeks, jaw and nostrils in profile and side light. Blend short facial hair into neck curls. Hold roots steady and let tips respond to wind. Check glints frame by frame. |
| Waxy figures | Move past the cheeks and inspect the jaw, ears, hairline and neck normals. Match skin materials. Shape clothing by gravity and contact. Separate door, trough and parents in depth before adjusting focus. |
| An adult-looking infant | Check length against the trough, head proportions and contact with the wrap. The figure here is about half a meter long. Keep the shoulder outline, lower the padding and use subtle local motion. |
| Menacing wind or scratchy steps | Watch the wind in silence, then solo each track. Match gusts with grass and fleece. Reduce wind in the lane. Vary steps by surface and foot. Check the infant cue on a phone, then on headphones. |
| Repeated or confusing turns | Inspect position and angular speed for half a second on either side. Tie each turn to a clue and allow a half step after the sound. Remove repeated angles and accidental cloak occlusion. |

## Check floating objects

1. Evaluate visible geometry after final transforms. Split scattered objects by connected component or instance. Check plant roots, hoof landings and climbing stems independently.
2. Cast down from above each candidate root to the intended road or soil, excluding props and overhangs. Record target, gap, coordinates and time. Flag misses and deep penetration. The N19 static inspection used 0.35 mm. Choose a tolerance for the species and precision.
3. Correct a copy. Recheck the same frame, maximum wind and nearest pass. Cast toward the wall for wall plants. For moving animals distinguish stance from swing before correcting a hoof.
4. Attach version, coverage, omissions and crops. Retest after terrain, scatter, instance, wind or camera changes. For a separate example of base and top drift see [Prop Fit](../examples/prop-fit/).
