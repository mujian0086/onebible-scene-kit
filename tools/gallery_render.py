"""Render studio views from the original collection geometry. Run Blender from the repo root."""
import bpy as b,sys,csv,math,time,json,hashlib,collections,traceback
from mathutils import Vector as V
from pathlib import Path as P
watch,egypt,out,*keys=sys.argv[sys.argv.index('--')+1:]
out=P(out).resolve();out.mkdir(exist_ok=True,parents=True)
groups=collections.defaultdict(dict)
for r in csv.DictReader(open('catalog/library.csv',encoding='utf-8-sig',newline='')):
 n=r['collection']; key=n.split()[0] if r['id'].startswith('egypt-') else 'W'+hashlib.sha1(n.encode()).hexdigest()[:9]
 if keys==['watch'] and not key.startswith('W'):continue
 if keys==['egypt'] and key.startswith('W'):continue
 if keys and keys not in (['watch'],['egypt']) and key not in keys and n not in keys and r['library'] not in keys:continue
 if (out/(key+'.jpg')).exists() and (out/(key+'.json')).exists():continue
 groups[r['library']][n]=key
def aim(o,at):
 o.rotation_euler=(at-o.location).to_track_quat('-Z','Y').to_euler()
def shot(c,k):
 n=c.name
 inst=b.data.objects.new('Instance',None);inst.instance_type='COLLECTION';inst.instance_collection=c;s.collection.objects.link(inst)
 floor.hide_render=False;s.world.color=(.28,.30,.34);s.cycles.samples=3
 s.frame_set({'ACT03':145,'ACT02':118,'GRA02':140,'ACT01':110}.get(k,1))
 dg=b.context.evaluated_depsgraph_get()
 pts=[]
 for item in dg.object_instances:
  o=item.object
  if o.type in ('MESH','CURVE','SURFACE','VOLUME') and o.original!=floor and not o.hide_render:
   if len(set(tuple(co) for co in o.bound_box))>1:pts.extend(item.matrix_world @ V(co) for co in o.bound_box)
 if k.startswith('W'):
  pts=[o.matrix_world @ V(co)-c.instance_offset for o in c.all_objects if o.type in ('MESH','CURVE') for co in o.bound_box]
 if not pts:raise ValueError('No shape: '+k)
 lo,hi=(V(fn(d) for d in zip(*pts)) for fn in (min,max))
 ext=hi-lo
 at=(lo+hi)*.5
 size=max(ext)
 if size<1e-5:raise ValueError('Zero size')
 dr=(2.5,-4.5,2.65)
 if k.startswith(('BOAT','NAV')):dr=(5,-2.35,2.15)
 if k.startswith('PEO'):dr=(2,-5,1.6)
 if k.startswith(('HME','DST','ADM','YRD')):dr=(3,-4.5,3)
 if n.startswith('Sheep'):dr=((4,3,1.9) if ext.y>ext.x else (2,-5,1.9))
 if n.startswith('Street'):dr=(1,-4,1.4) if ext.x>ext.y else (4,-1,1.45)
 if n.startswith(('Mary','Joseph','Swaddled')):dr=(1,-4,2)
 if ext.z<max(ext.x,ext.y)*.16:dr=(1.6,-4,5)
 if n=='Sheep 03':dr=(-4,-2,1.6)
 if n=='Joseph':dr=(-3,4,2)
 if k=='LAN05':
  s.world.color=(.025,.03,.045)
  floor.hide_render=True
  for o in c.all_objects:
   if o.type=='MESH':
    for m in o.data.materials:
     if m and m.node_tree:
      for node in m.node_tree.nodes:
       if node.type in ('VOLUME_SCATTER','PRINCIPLED_VOLUME','VOLUME_ABSORPTION'):
        socket=node.inputs.get('Density')
        if socket:
         if socket.is_linked:
          a=socket.links[0].from_socket
          mult=m.node_tree.nodes.new('ShaderNodeMath');mult.operation='MULTIPLY';mult.inputs[1].default_value=30
          m.node_tree.links.new(a,mult.inputs[0]);m.node_tree.links.new(mult.outputs[0],socket)
         else:socket.default_value*=30
  s.cycles.samples=10
 if n=='Oil lamp 01':
  for obj in c.all_objects:
   if obj.type=='LIGHT':obj.hide_render=True
  for m in b.data.materials:
   if m.node_tree:
    for node in m.node_tree.nodes:
     if node.type in ('EMISSION','BSDF_PRINCIPLED'):
      socket=node.inputs.get('Strength') or node.inputs.get('Emission Strength')
      if socket:
       for link in list(socket.links):m.node_tree.links.remove(link)
       socket.default_value=.1
 cam.location=at+V(dr).normalized()*size*4;aim(cam,at)
 mat=cam.rotation_euler.to_matrix().transposed()
 proj=[mat@(p-at) for p in pts]
 x,y,z=zip(*proj);w=max(max(x)-min(x),(max(y)-min(y))*4/3)*1.15
 cam.data.ortho_scale=w;cam.data.clip_start=.001*size;cam.data.clip_end=size*200
 shift=mat.transposed()@V(((max(x)+min(x))/2,(max(y)+min(y))/2,0))
 cam.location+=shift
 floor.location=(at.x,at.y,lo.z-.002*size);floor.scale=(size*80,)*3
 for l,pos,pow in lamps:
  l.location=at+V(pos)*size;l.data.energy=pow*size*size;l.data.size=size*3.5;aim(l,at)
 path=out/(k+'.jpg')
 s.render.filepath=str(path)
 t=time.time();b.ops.render.render(write_still=True)
 print('SHOT',k,n,round(time.time()-t,2),[round(x,3) for x in ext],flush=True)
 path.with_suffix('.json').write_text(json.dumps(dict(name=n if k.startswith('W') else k,size=list(ext),frame=s.frame_current,angle=dr),ensure_ascii=False),'utf8')
 b.data.objects.remove(inst,do_unlink=True)
for lib,items in groups.items():
 b.ops.wm.read_factory_settings(use_empty=True)
 src=watch if lib=='The-Watch.blend' else str(P(egypt)/lib)
 with b.data.libraries.load(src,link=False) as (a,d):
  lookup={}
  for key in items:
   matches=[n for n in a.collections if n==key or (lib!='The-Watch.blend' and n.split(' ',1)[0]==key)]
   if len(matches)!=1:raise ValueError((lib,key,len(matches)))
   lookup[matches[0]]=items[key]
  d.collections=list(lookup)
 s=b.context.scene;s.render.engine='CYCLES';s.cycles.samples=3;s.cycles.use_denoising=True;s.cycles.max_bounces=3;s.cycles.transparent_max_bounces=8;s.cycles.use_adaptive_sampling=False
 s.render.resolution_x=560;s.render.resolution_y=420;s.render.resolution_percentage=100;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=91;s.render.use_stamp=False
 s.world=b.data.worlds.new('Studio');s.world.color=(.28,.30,.34)
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.use_persistent_data=True
 for light in b.data.lights:light.energy=0
 for material in b.data.materials:
  if material.node_tree:
   for node in material.node_tree.nodes:
    if node.type=='EMISSION':node.inputs['Strength'].default_value=1.2
    if node.type=='BSDF_PRINCIPLED' and node.inputs.get('Emission Strength'):node.inputs['Emission Strength'].default_value=.05
 b.ops.mesh.primitive_plane_add(size=2)
 floor=b.context.object;m=b.data.materials.new('Studio base');m.diffuse_color=(.59,.55,.48,1);floor.data.materials.append(m)
 b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO'
 lamps=[]
 for pos,power in [((-3,-3,5),810),((2,3,3),460)]:
  b.ops.object.light_add(type='AREA');o=b.context.object;o.data.shape='DISK';lamps.append((o,pos,power))
 for c in d.collections:
  try:shot(c,lookup[c.name])
  except Exception:
   traceback.print_exc()
   for ob in list(s.objects):
    if ob.instance_collection:b.data.objects.remove(ob,do_unlink=True)
