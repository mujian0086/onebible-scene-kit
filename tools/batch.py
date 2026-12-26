"""Chunked renderer. Defaults to a six-frame proof. No farm, network or automatic full run."""
from pathlib import Path
import argparse,os,subprocess as sp,sys,time,json,shutil
from PIL import Image
here=Path(__file__).resolve().parent
root=here.parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('folder',type=Path)
p.add_argument('--blender',default='blender')
p.add_argument('--full',action='store_true')
p.add_argument('--start',type=int,default=1)
p.add_argument('--end',type=int,default=1728)
p.add_argument('--chunk',type=int,default=48)
p.add_argument('--max-chunks',type=int,default=1)
p.add_argument('--minutes',type=float,default=15)
p.add_argument('--require-gpu',action='store_true')
a=p.parse_args()
if not (1<=a.start<=a.end<=1728 and a.chunk>0 and a.max_chunks>0 and a.minutes>0):p.error('Invalid range or limits')
out=a.folder.resolve()
if a.require_gpu:os.environ['WATCH_GPU']=os.getenv('WATCH_GPU','OPTIX')
if a.require_gpu and os.environ['WATCH_GPU'] not in ('OPTIX','CUDA'):p.error('Specify OPTIX or CUDA')
def valid(n):
 try:
  q=out/str(n)
  if len(json.loads(q.with_suffix('.json').read_text()))!=3:return False
  for ext in ('.png','.jpg'):
   with Image.open(q.with_suffix(ext)) as im:
    if im.size!=(w,w*9//16):return False
    im.verify()
  return True
 except Exception:return False
w,samples=(1920,48) if a.full else (640,4)
frames=list(range(a.start,a.end+1)) if a.full else [1,236,865,1105,1660,1728]
t=time.monotonic()
pending=[k for k in frames if not valid(k)]
if not pending:pending=frames[:1] # render.py still checks settings, then skips existing output
for j in range(0,len(pending),a.chunk):
 if j//a.chunk>=a.max_chunks or time.monotonic()-t>=60*a.minutes:break
 group=pending[j:j+a.chunk]
 cmd=[a.blender,'-b','--factory-startup','--disable-autoexec',str(root/'models/The-Watch.blend'),'--python-exit-code','13','-P',str(here/'render.py'),'--',str(out),str(w),str(samples),*map(str,group)]
 sp.run(cmd,check=True)
 sp.run([sys.executable,str(here/'grade.py'),str(out)],check=True)
 bad=[k for k in group if not valid(k)]
 if bad:raise RuntimeError(('Inspect incomplete or corrupt frames in working output',bad))
 print('Verified chunk',group[0],group[-1],round(time.monotonic()-t,1),'s',round(shutil.disk_usage(out).free/2**30,2),'GiB free',flush=True)
left=[k for k in frames if not valid(k)]
print('Remaining',len(left),'first 8',left[:8])
