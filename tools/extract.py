"""Blender 5.3. Call with -- OUTPUT.blend "Sheep 01". Original animation stays editable within an instance."""
import bpy as b,sys,csv
from pathlib import Path
root=Path(__file__).resolve().parents[1]
source=root/'models/The-Watch.blend'
args=sys.argv[sys.argv.index('--')+1:]
if len(args)<2:raise ValueError('Specify a NEW output path and at least one collection name')
target=Path(args[0]).resolve()
if target.suffix.lower()!='.blend' or target.exists():raise FileExistsError('Choose a new .blend file')
selection=list(dict.fromkeys(args[1:]))
if b.data.filepath:raise RuntimeError('Launch from factory startup with no file open')
b.ops.wm.read_factory_settings(use_empty=True)
with b.data.libraries.load(str(source),link=False) as (src,out):
 missing=set(selection)-set(src.collections)
 if missing:raise ValueError(('Unknown collections',sorted(missing)))
 out.collections=selection
scene=b.context.scene;scene.render.fps=24;scene.frame_end=1728
scene.render.engine='CYCLES'
x=0
for coll in out.collections:
 if not coll:raise RuntimeError('Missing collection')
 node=b.data.objects.new(coll.name+' - move me',None)
 node.instance_type='COLLECTION';node.instance_collection=coll
 node.empty_display_type='PLAIN_AXES';node.empty_display_size=.15
 scene.collection.objects.link(node)
 node.location.x=x
 x+=2.5
 node.select_set(True);b.context.view_layer.objects.active=node
scene.frame_set(1)
for scr in b.data.screens:
 for ar in scr.areas:
  for sp in ar.spaces:
   if sp.type=='VIEW_3D':
    sp.region_3d.view_distance=max(4,1.2*x)
    sp.region_3d.view_location=(x/2-1.25,0,.6)
   if sp.type=='FILE_BROWSER' and sp.params:
    sp.params.directory=b'//'+b'./'*85;sp.params.directory=b'//'
b.data.orphans_purge(do_recursive=True)
for lib in list(b.data.libraries):
 if not lib.users_id:b.data.libraries.remove(lib)
def remap(o,p,m):
 if p.lower().endswith('.blend') or 'provenance' in p:return '//provenance/source.blend'
 if p:return '//textures/'+Path(p).name
b.data.file_path_foreach(lambda o,p,m:'//'+'x'*230+'/source.blend' if p.lower().endswith('.blend') else None,flags=set())
b.data.file_path_foreach(remap,flags=set())
for i in b.data.images:
 if i.source=='FILE':
  i.filepath_raw='//textures/'+Path(i.filepath).name
  i.packed_files[0].filepath=i.filepath
 if i.source=='FILE' and not i.packed_file:raise RuntimeError(i.name)
if b.data.libraries:raise RuntimeError('Linked source')
target.parent.mkdir(exist_ok=True,parents=True)
b.ops.wm.save_as_mainfile(filepath=str(target),compress=True,relative_remap=False)
print('OK',target,selection)
