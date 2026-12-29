"""Run with Blender 5.3.0, Stone-study.blend and --disable-autoexec. Writes only new files."""
import hashlib
import json
import struct
import sys
from pathlib import Path

import bpy

SOURCE = "3fcd078f30e40049d7dede16ceaff072fc82aa492b50b91f0bbc72325ca33d8d"
if hashlib.sha256(Path(bpy.data.filepath).read_bytes()).hexdigest() != SOURCE:
    raise ValueError("Expected the published Stone-study.blend")
out = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
out.mkdir(exist_ok=True, parents=True)


def wall(name, ratio):
    obj = bpy.data.objects[name]
    if ratio < 1:
        mod = obj.modifiers.new("Preview LOD", "DECIMATE")
        mod.ratio = ratio
    ev = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = ev.to_mesh()
    mesh.calc_loop_triangles()
    xyz = [ev.matrix_world @ v.co for v in mesh.vertices]
    x0, y0, z0 = (min(p[i] for p in xyz) for i in range(3))
    cx = (x0 + max(p.x for p in xyz)) / 2
    cy = (y0 + max(p.y for p in xyz)) / 2
    vertices = [(p.x - cx, p.z - z0, cy - p.y) for p in xyz]
    indices = [i for tri in mesh.loop_triangles for i in tri.vertices]
    ev.to_mesh_clear()
    return vertices, indices


def block(hx, height, hz, base=0):
    pts = [(x, base+y, z) for y in (0, height)
           for x, z in [(-hx,-hz),(hx,-hz),(hx,hz),(-hx,hz)]]
    ids = [0,1,2,0,2,3,4,6,5,4,7,6]
    for a in range(4):
        b = (a+1) % 4
        ids.extend([a,a+4,b+4,a,b+4,b])
    return pts, ids


def write_glb(path, parts):
    model = dict(asset={"version":"2.0"}, scene=0, scenes=[{"nodes":list(range(len(parts)))}],
                 meshes=[], nodes=[], bufferViews=[], accessors=[])
    data = bytearray()
    for name, (verts, indices) in parts.items():
        first = len(model["accessors"])
        model["nodes"].append(dict(name=name, mesh=len(model["meshes"])))
        model["meshes"].append({"primitives":[dict(attributes={"POSITION":first}, indices=first+1)]})
        values = struct.pack("<%df" % (3*len(verts)), *(v for pt in verts for v in pt))
        rounded = list(struct.iter_unpack("<fff", values))
        for raw, typ, code, count, target in [
            (values, "VEC3", 5126, len(verts), 34962),
            (struct.pack("<%dI" % len(indices), *indices), "SCALAR", 5125, len(indices), 34963)
        ]:
            acc = dict(bufferView=len(model["bufferViews"]), componentType=code, type=typ, count=count)
            if typ == "VEC3":
                acc.update(min=list(map(min, zip(*rounded))), max=list(map(max, zip(*rounded))))
            model["accessors"].append(acc)
            model["bufferViews"].append(dict(buffer=0, byteOffset=len(data), byteLength=len(raw), target=target))
            data.extend(raw)
    model["buffers"] = [{"byteLength":len(data)}]
    info = json.dumps(model, separators=(",",":")).encode()
    info += b" " * (-len(info) % 4)
    with path.open("xb") as f:
        f.write(struct.pack("<4sIII4s", b"glTF", 2, 28+len(info)+len(data), len(info), b"JSON"))
        f.write(info)
        f.write(struct.pack("<I4s", len(data), b"BIN"))
        f.write(data)


for level, ratio, shaft in [("near", 1.0, .0095), ("far", .35, .0090)]:
    parts = {name:wall(name, ratio) for name in ("WallBaseA","WallBaseB")}
    parts.update(Handle=block(.025,.20,shaft), Base=block(.10,.15,.08),
                 Match=block(.20,.30,.16), Tall=block(.20,.38,.16),
                 Floating=block(.10,.15,.08,.012))
    write_glb(out / (level+".glb"), parts)
    print(level, {k:len(v[1])//3 for k,v in parts.items()})
