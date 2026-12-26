from pathlib import Path
import subprocess as sp,sys
from PIL import Image
folder=Path(sys.argv[1]);out=Path(sys.argv[2])
preview='--keys' in sys.argv[3:]
import os
if out.exists():raise FileExistsError(out)
out.parent.mkdir(exist_ok=True,parents=True)
audio=os.environ.get('WATCH_AUDIO')
if audio and not Path(audio).is_file():raise FileNotFoundError(audio)
sound=['-i',audio] if audio else ['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']
if audio:
 duration=float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1',audio],text=True))
 if abs(duration-80)>1/24:raise ValueError('Supply an 80 second track')
keys=sorted(int(f.stem) for f in folder.glob('*.jpg') if f.stem.isdigit()) if preview else list(range(1,1729))
assert keys[0]==1 and keys[-1]==1728
W,H=Image.open(folder/'1.jpg').size
if not preview:assert (W,H)==(1920,1080)
for i in keys:
 with Image.open(folder/f'{i}.jpg') as im:
  assert im.size==(W,H)
  im.verify()
from PIL import ImageDraw,ImageFont
card=Image.new('RGB',(W,H))
if os.getenv('WATCH_CARD'):
 card=Image.open(os.environ['WATCH_CARD']).convert('RGB').resize((W,H),Image.Resampling.LANCZOS)
else:
 draw=ImageDraw.Draw(card)
 for line,y,size in [('Glory to God in the highest,',.43,.032),('on earth peace, good will toward men.',.52,.032),('LUKE 2:14  /  WEB',.64,.016)]:
  font=ImageFont.load_default(size=max(7,round(W*size)))
  draw.text((W/2,H*y),line,fill='white',font=font,anchor='mm')
import numpy as np
from PIL import ImageFilter
mask=card.convert('L').point(lambda x:max(0,min(255,round((x-6)*1.17))))
paper=Image.new('RGB',(W,H),(255,241,216))
shade=Image.new('RGB',(W,H),(27,14,8))
shadow=mask.filter(ImageFilter.GaussianBlur(W*.0027))
grain=np.random.default_rng(104).normal(0,2.9,(H,W,1)).astype('f')
def frosted(im,f):
 haze=im.filter(ImageFilter.GaussianBlur(.4+W*.019*f))
 a=np.asarray(haze,dtype='f')*(1-.325*f)+grain*f+np.array([12,9,7])*f
 return Image.blend(im,Image.fromarray(a.clip(0,255).astype('uint8')),min(1,f*3))
def title(im):
 return Image.composite(paper,Image.composite(shade,im,shadow),mask)
tmp=out.with_suffix('.part.mp4')
cmd=['ffmpeg','-hide_banner','-loglevel','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-framerate','24','-i','pipe:0',*sound,'-map','0:v','-map','1:a','-threads','4','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','15','-preset','veryfast' if preview else 'medium','-c:a','aac','-b:a','256k','-ar','48000','-ac','2','-movflags','+faststart','-t','80',str(tmp)]
p=sp.Popen(cmd,stdin=sp.PIPE)
def ease(a):
 f=min(1,max(0,a));return f*f*(3-2*f)
try:
 for n,i in enumerate(keys):
  im=Image.open(folder/f'{i}.jpg').convert('RGB')
  end=keys[n+1] if n+1<len(keys) else 1729
  raw=im.tobytes()
  for k in range(i,end):
   if k<=1680:p.stdin.write(raw);continue
   bg=frosted(im,ease((k-1680)/48))
   p.stdin.write(Image.blend(bg,title(bg),ease((k-1717)/34)).tobytes())
  if i==1728:plate=bg;scripture=title(plate)
 for k in range(1729,1921):
  p.stdin.write(Image.blend(plate,scripture,ease((k-1717)/34)).tobytes())
finally:
 p.stdin.close();status=p.wait()
if status:raise RuntimeError(status)
tmp.replace(out)
