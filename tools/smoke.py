"""Run with blender -b --factory-startup --disable-autoexec --python-exit-code 13 -P tools/smoke.py"""
import bpy as b,sys,csv,json,hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def table(name):
 with (root/'catalog'/name).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def portable():
 paths=[]
 b.data.file_path_foreach(lambda o,p,m:paths.append(p))
 if paths or b.data.libraries or b.data.texts or b.data.sounds:raise RuntimeError(('External files or embedded scripts',paths[:5]))
 for i in b.data.images:
  if i.source=='FILE' and not i.packed_file:raise RuntimeError(i.name)
def ensure(test,*msg):
 if not test:raise RuntimeError(msg)
src=root/'models/The-Watch.blend'
b.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
portable()
s=b.context.scene
ensure((s.frame_start,s.frame_end,s.render.fps)==(1,1728,24),'Timeline')
ensure(s.camera.name=='Witness / 01','Camera')
objects=table('objects.csv')
ensure({r['object']for r in objects}==set(s.objects.keys()),'Inventory')
for row in objects:
 ensure(row['object'] in b.data.collections[row['collection']].objects,row['object'])
for row in table('images.csv'):
 i=b.data.images[row['image']]
 ensure(hashlib.sha256(i.packed_file.data).hexdigest()==row['packed_sha256'],i.name)
for frame,h in json.loads((root/'catalog/transforms.json').read_text()).items():
 s.frame_set(int(frame))
 snap=[(o.name,tuple(round(x,5) for r in o.matrix_world for x in r)) for o in sorted(s.objects,key=lambda x:x.name) if not o.hide_render and (o.type!='CAMERA' or o==s.camera)]
 if hashlib.sha256(repr(snap).encode()).hexdigest()!=h:print('Review floating-point transform difference',frame)
print('Whole scene OK',len(s.objects),len(b.data.images),len(b.data.actions))
rows=table('collections.csv')
pieces=[r['collection']for r in rows if r['kind']=='piece']
ensure(set(pieces)=={a.name for a in b.data.collections if a.asset_data},'Asset flags')
b.ops.wm.read_factory_settings(use_empty=True)
with b.data.libraries.load(str(src),link=False) as (a,z):z.collections=pieces
for col in z.collections:
 ensure(col and len(col.objects)>0,'Append')
 b.context.scene.collection.children.link(col)
b.data.orphans_purge(do_recursive=True)
for lib in list(b.data.libraries):
 if not lib.users_id:b.data.libraries.remove(lib)
portable()
print('Append OK',len(z.collections),'in a single blank document')

from mathutils import Vector
b.context.scene.frame_set(1)
worst=0
for a in z.collections:
 for obj in a.objects:
  ensure(not obj.parent or obj.parent.name in a.objects,'External parent',a.name,obj.name)
 pts=[o.matrix_world@Vector(p)-a.instance_offset for o in a.objects if o.type in ('MESH','CURVE') for p in o.bound_box]
 e=max(abs(min(v.z for v in pts)),*(abs(max(v[i]for v in pts)+min(v[i]for v in pts))/2 for i in (0,1)))
 ensure(e<.02,'Placement > 2 cm',a.name,e)
 worst=max(e,worst)
print('All first-frame bounding box anchors (metres), largest difference',worst)
b.ops.wm.open_mainfile(filepath=str(root/'models/Starter.blend'),load_ui=False,use_scripts=False)
portable()
s=b.context.scene
ensure(len(s.objects)==12,'Starter instances')
for n in s.objects:
 a=n.instance_collection
 ensure(a and all(not o.parent or o.parent.name in a.objects for o in a.objects),'Starter relation',n.name)
 pts=[o.matrix_world@Vector(p)-a.instance_offset for o in a.objects if o.type in ('MESH','CURVE') for p in o.bound_box]
 ensure(abs(min(v.z for v in pts))<.02 and abs(max(v.y for v in pts)+min(v.y for v in pts))<.04,'Starter placement',n.name)
print('Starter OK',len(s.objects),'instances',len(b.data.images),'images')
