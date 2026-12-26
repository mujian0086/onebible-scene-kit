import bpy as b, sys, json, os
from pathlib import Path
s=b.context.scene
args=sys.argv[sys.argv.index('--')+1:]
dest=Path(args[0]).resolve()
dest.mkdir(parents=True,exist_ok=True)
W=int(args[1]);samples=int(args[2]);frames=list(map(int,args[3:]))
assert W%32==0 and samples>0 and frames and 1<=min(frames)<=max(frames)<=1728
assert (s.render.fps,s.frame_start,s.frame_end)==(24,1,1728)
missing=[im.name for im in b.data.images if im.source=='FILE' and not im.packed_file and not Path(b.path.abspath(im.filepath)).is_file()]
if missing or b.data.libraries: raise RuntimeError(('External assets',missing))
pr=b.context.preferences.addons['cycles'].preferences
for device in ([os.getenv('WATCH_GPU')] if os.getenv('WATCH_GPU') else ['OPTIX','CUDA']):
 try:
  pr.compute_device_type=device;pr.refresh_devices()
  for d in pr.devices:d.use=d.type==device and d.type!='CPU'
  if any(d.use for d in pr.devices):break
 except (TypeError,ValueError):pass
else:
 if os.getenv('WATCH_GPU','AUTO') not in ('AUTO','CPU'):raise RuntimeError('Requested GPU unavailable')
 device='CPU' 
print('Device',device,[d.name for d in pr.devices if d.use and d.type==device],flush=True)
R=s.render;R.engine='CYCLES';s.cycles.device='CPU' if device=='CPU' else 'GPU';s.cycles.use_denoising=True;b.context.view_layer.cycles.use_denoising=True
s.cycles.samples=samples;R.resolution_x=W;R.resolution_y=W*9//16;R.resolution_percentage=100;R.use_persistent_data=True;R.film_transparent=True;R.image_settings.file_format='PNG';R.image_settings.color_mode='RGBA';R.image_settings.color_depth='16'
import hashlib
def digest(path):
 h=hashlib.sha256()
 with open(path,'rb') as f:
  for block in iter(lambda:f.read(4194304),b''):h.update(block)
 return h.hexdigest()
settings={'scene':digest(b.data.filepath),'version':b.app.version_string,'width':W,'samples':samples,'engine':device,'script':digest(__file__),'post':digest(Path(__file__).with_name('grade.py'))}
stamp=dest/'settings.json'
if stamp.exists():
 if json.loads(stamp.read_text())!=settings:raise RuntimeError('Use a new output folder for different settings')
elif any(dest.iterdir()):raise RuntimeError('Output folder must be empty on first run')
else:stamp.write_text(json.dumps(settings,indent=2))
for i in frames:
 R.image_settings.color_depth="8" if i<865 else "16"
 s.frame_set(i);cam=s.camera;m=cam.matrix_world
 print('FRAME',i,flush=True)
 meta=dest/f'{i}.json';png=dest/f'{i}.png'
 if png.exists() and meta.exists() and png.stat().st_size>16 and png.read_bytes()[-8:-4]==b'IEND':
  try:
   if len(json.loads(meta.read_text()))==3:continue
  except (ValueError,TypeError):pass
 if png.with_suffix('.jpg').exists():raise RuntimeError(f'Remove stale graded frame in your output folder before retrying {i}')
 meta.write_text(json.dumps([list(m.translation),[list(q)for q in m.to_quaternion().to_matrix().transposed()],cam.data.lens]))
 tmp=png.with_suffix('.partial.png');R.filepath=str(tmp)
 b.ops.render.render(write_still=True)
 tmp.replace(png)
 print('Done',i,flush=True)
