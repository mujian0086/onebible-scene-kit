# Provenance and proposed release terms · 来源与许可

Local release candidate. The project owner decides whether to distribute it. Existing third-party terms remain in force. No claim is made to invent triangle projection, mesh simplification, box fitting or glTF.

## Source ledger

|Contents|Origin and changes|Terms|
|---|---|---|
|WallBaseA in near.glb and far.glb|OneBible Stone-study, WallBaseA. Evaluated geometry, centre and base reset, converted to Y up, triangulated. Far mesh additionally decimated at ratio 0.35.|CC BY 4.0, credit below|
|WallBaseB in near.glb and far.glb|Same public study, WallBaseB. Same operations, separately evaluated.|CC BY 4.0|
|Handle|Generated rectangular bar, half depth 9.5 mm near and 9.0 mm far.|Proposed CC BY 4.0|
|Base|Generated 200 × 150 × 160 mm block, X × Y × Z.|Proposed CC BY 4.0|
|Match|Generated 400 × 300 × 320 mm control.|Proposed CC BY 4.0|
|Tall|Generated 400 × 380 × 320 mm block.|Proposed CC BY 4.0|
|Floating|Generated Base with its minimum Y raised by 12 mm.|Proposed CC BY 4.0|
|Case coordinates, comparison page, docs and generated results|Wall measurements and projected geometry derived here. Other examples use the generated controls.|CC BY 4.0 for OneBible adaptations, same terms proposed for new content|
|check.mjs, mesh.mjs, test.mjs, tools/|New portable implementation of the project's existing contact and replacement checks, using standard math from Three.js. No production modules required.|Proposed MIT under the Scene Kit software policy|
|vendor/three/|Unmodified selection from [Three.js r188](https://github.com/mrdoob/three.js/tree/r188), © 2010–2026 three.js authors. Exact upstream Git blobs below.|[MIT](vendor/three/LICENSE)|

Credit: **Stone-study, OneBible, [OneBible Scene Kit](https://github.com/mujian0086/onebible-scene-kit/tree/7e62e63bcc4d83deed6e07adad630a1ce7c6a99d), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)**. Adapted for Prop Fit by extracting two meshes, realigning, simplifying, reformatting and plotting them. Retain attribution, the source and license links and indicate further changes.

[Source blend](https://github.com/mujian0086/onebible-scene-kit/blob/7e62e63bcc4d83deed6e07adad630a1ce7c6a99d/examples/Stone-study.blend) · [Published checksums](https://github.com/mujian0086/onebible-scene-kit/blob/7e62e63bcc4d83deed6e07adad630a1ce7c6a99d/SHA256SUMS) · [Original terms](https://github.com/mujian0086/onebible-scene-kit/blob/7e62e63bcc4d83deed6e07adad630a1ce7c6a99d/LICENSE).
Source SHA-256 `3fcd078f30e40049d7dede16ceaff072fc82aa492b50b91f0bbc72325ca33d8d`. The source blend is not included. No external libraries or images were present in that file at inspection. The export contains positions and indices only, without materials, textures, audio or animation.

[MIT text](LICENSE-MIT.txt) · [CC BY 4.0 legal code](LICENSE-CC-BY-4.0.txt). The proposed terms for new material follow the existing Scene Kit split and await the owner's release decision. Blender 5.3.0, Node.js and the validator are not redistributed.

## Three.js r188 · Git blob IDs

```text
8ada2a5f982916b0ba4b7a0aa7de347587e745d7  LICENSE
90022f8d6603a7f082bba5326e4c0f8fecde095a  src/constants.js
b8980f2415d52b59a3e53bc4bc66f5dfc1d500c4  src/utils.js
f5b49d6d1f5fd4c7595e6ecbb8816ac508f8f421  src/math/Box3.js
b54d67a7842d989a9a3391559f96f0439ee9d5f0  src/math/Vector3.js
19f1d84d5d3730f4bf61cbef8df1c29b8a7f2e86  src/math/Vector4.js
95e04472fd66f5784bc1805a092c3595506eba2c  src/math/Triangle.js
c9faca31665218cee87a7110e2badc7ba868beca  src/math/Quaternion.js
d9e62445abc2428e502caaed825c20af779a18a1  src/math/MathUtils.js
```
