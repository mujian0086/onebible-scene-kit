"""Write an editable review table of evaluated camera poses. Safe to run in background."""
from pathlib import Path
import sys,csv,math,bpy as b
args=sys.argv[sys.argv.index('--')+1:]
s=b.context.scene
if not s.camera:raise ValueError('Open the full scene')
start=s.frame_current
try:
 with Path(args[0]).open('x',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f)
  w.writerow(['frame','seconds','x','y','z','qw','qx','qy','qz','lens_mm','distance_m','rotation_deg','planned_cut'])
  prev=None
  for k in range(s.frame_start,s.frame_end+1):
   s.frame_set(k)
   m=s.camera.matrix_world.copy();p=m.translation;q=m.to_quaternion()
   d=(p-prev[0]).length if prev else 0
   angle=math.degrees(2*math.acos(min(1,abs(q.dot(prev[1]))))) if prev else 0
   w.writerow([k,round((k-1)/s.render.fps,6),*[round(x,7)for x in (*p,*q,s.camera.data.lens,d,angle)],int(k==865)])
   prev=(p.copy(),q.copy())
finally:s.frame_set(start)
