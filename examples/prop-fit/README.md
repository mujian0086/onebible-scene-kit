# Prop Fit · OneBible Scene Kit

[中文说明](README.zh-CN.md) · [Offline comparison](preview.html) · [Rights](RIGHTS.md) · [Measurements](results.json)

A replacement wall can sit on the exact same ground line and still raise the top by **35.71 mm**. On the simplified mesh the gap grows to **41.80 mm**. This small offline example checks both ends of a prop swap and catches contact hints that float after simplification.

Unzip once. Open `preview.html` in a browser to switch between the two meshes, or run the following from the folder containing this file. Node.js 20+ is the intended runtime. Verification used Node 26.13.0. No package install, account, server, Blender, or network needed for checks.

```sh
node check.mjs
node test.mjs
```

The first command expects **8/8** scenarios to match their verdicts. Intentional FAIL rows are regression examples. The second checks the numbers and rejects malformed inputs. For a single case, stdout is JSON. Exit 0 means both levels pass, 1 indicates a threshold violation, 2 means an invalid input.

```sh
node check.mjs cases/surface.json
node check.mjs cases/wall.json
```

The first exits 0. The second exits 1 by design. No input files are changed.

|Case|Near / far, mm|Expected|Why|
|---|---|---|---|
|axis|9.50 / 9.00|CONTACT|A synthetic handle's centre is inside its surface.|
|surface|0.00 / 0.50|Pass|Move the same hint to the near surface, then reuse its coordinates on far.|
|match|0 / 0|Pass|Half scale restores the reference footprint and height.|
|tall|+40 / +40|TOP|Ground alignment hides a height change.|
|floating|+12 / +12|BASE and TOP|An already placed block has moved up.|
|wall|+35.71 / +41.80|TOP|Replace WallBaseA with WallBaseB at matched footprint.|
|wall-detail|0 / 20.49|CONTACT on far|A deliberately selected raised detail disappears at lower resolution.|
|wall-stable|0 / 0.13|Pass|A different point on the same wall stays close at both levels.|

The last three use actual [Stone-study](https://github.com/mujian0086/onebible-scene-kit/blob/7e62e63bcc4d83deed6e07adad630a1ce7c6a99d/examples/Stone-study.blend) geometry. The remaining five are analytically simple blocks. The two wall points occupy different locations and serve as contrasting examples. Check semantic suitability before moving any handle or attachment.

## Try your own prop

Copy a case JSON. Set `near` and `far` to your two GLBs relative to the JSON. Mesh names match the named root nodes. Use metres, Y up and the same baked coordinate frame in both files. Each file should contain both nodes for swaps. A contact needs one node and a shared point in metres. Use only trusted local inputs.

- **Contact.** Measure unsigned Euclidean distance to the nearest nondegenerate triangle. The proposed near point is rounded to a micrometre and evaluated unchanged on both levels. The original point determines the verdict. To adopt the proposal, review it, copy `proposedPointM` to `pointM` in a new case and rerun. A centre point on a symmetric solid may have equally close faces.
- **Swap.** `footprint` simulates uniform scaling by the smaller X and Z span ratio, then aligns bottom centres. Its zero base difference is a construction property. `placed` keeps existing positions to catch actual floating or sinking. Each level is evaluated independently. Positive top differences mean the new maximum Y is higher. No rotation is inferred.
- **Limits.** Edit `limitsMm` to set tolerances for contact, bottom and top. Values are millimetres. Absolute errors strictly above each limit fail before rounding. The supplied 1, 0.1 and 10 are example thresholds, not production requirements.

The reader is deliberately narrow. Use GLB 2.0 with one embedded buffer, static standalone mesh roots, baked transforms, one triangle primitive per tested node, float32 POSITION and optional unsigned indices. No skinning, morphs, sparse accessors, compression or animation. Max 32 MiB per GLB and one million entries per accessor. Only geometry is read. For existing Three.js pipelines, call `closest(fromThree(geometry), [x,y,z])` from `mesh.mjs` after baking the desired coordinate frame. Call `compareBounds(a,b,'placed')` with two precise Y-up boxes to audit an existing swap.

This test checks triangle proximity and axis-aligned extremes. An aligned top can still be hollow, sloped or obstructed. It cannot certify grasp quality, collision freedom, support area, pose or historical accuracy.

## Rebuild and inspect

The two GLBs are already present. To reproduce them independently, use the pinned source and Blender 5.3.0. The script verifies the source digest and writes new files only. Choose a fresh output directory.

```sh
blender -b --factory-startup --disable-autoexec -t 1 Stone-study.blend --python-exit-code 1 -P tools/rebuild.py -- rebuilt
node tools/preview.mjs
```

Compare the rebuilt GLBs with the hashes in `SHA256SUMS`. Different Blender builds can choose different decimation results. The second command refreshes the comparison page from the shipped models. Run it only if you intend to replace the page. The example fits under `examples/prop-fit/` in the existing Scene Kit. Its runtime is contained in this folder.
