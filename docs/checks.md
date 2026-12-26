# Verification record · v0.2.0

These measurements apply to the packaged scene, not every possible new camera angle.

| Check | Result |
| --- | --- |
| Clean launch | Blender 5.3.0 factory startup, automatic script execution disabled. Both files opened with zero linked libraries, zero external paths from the default path visitor and all file images packed. A relative weak append record under provenance is metadata, not a file dependency. |
| Editable scene | 6,365 meshes, 767 curves, 123 empties, 64 lights, 1 camera. 4,646 mesh data blocks and 777 action data blocks. The scene contains 7,320 objects. Original hidden obsolete geometry, unused cameras and unreferenced media were excluded. |
| Original vs. kit | Compared object names and world transforms of all render-enabled objects except unused cameras at 1, 236, 864, 865, 1105, 1380, 1660 and 1728, rounded to five decimal places. All eight fingerprints matched. This test does not check every vertex or pixel. |
| Camera | All 1,728 frames sampled at 24 fps, 28 mm. Largest position step is 510.002 m at the intended frame 865 cut. The next largest is 0.061 m. Maximum orientation step is about 2.02° near 60.21 s. |
| Portability | Appended all 182 asset-marked collections into one blank scene. Every parent is present inside its group. Maximum first-frame base or horizontal centring error relative to the bounding box was 0.000031 m. Reopened Starter independently with 12 instances and 22 packed images. Inspect actual terrain contact after placement. |
| Images | All 105 packed file hashes verified after reopening. Two JPEGs have revised metadata. 24 Poly Haven source libraries matched the local hash ledger. All 899 named scan placements passed the geometry comparison. All 15 listed MakeHuman inputs matched upstream data. |
| Privacy | Scanned decompressed files for known private path markers including the original workspace, account, staging and user folder strings. No matches after cleanup. No embedded text scripts, sounds, cloud account data or reference photographs included deliberately. |
| Proof | Local NVIDIA OptiX, 640×360, 4 samples. Rendered and graded the six delivered stills. Re-running the approved proof settings reported zero remaining frames. |
| Assembly | Six held images plus a newly synthesized timing track, ending with a softened hold and an English verse. FFmpeg decoded 1,920 frames in 80 s at 24 fps with H.264 and 48 kHz stereo AAC. Sample peak −18.2 dBFS. |
| Outstanding | No full-resolution rerender, continuous animation verification, every-frame contact audit, cloud run, other-OS run or camera-by-camera historical validation. |

完整工程通过八个时点的变换比对、六帧低采样出图和后期流程测试。182 个资产集合通过空文件批量追加及首帧定位检查，另有独立的 12 件入门文件。没有重算全片，未重新进行全程植被和衣物接触检查。请在新机位上单独检查可见范围、接地、失焦、光影、声画同步及授权。
