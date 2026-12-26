from pathlib import Path
import sys,json
from PIL import Image
dest=Path(sys.argv[1])
files=sorted((f for f in dest.glob("*.png") if f.stem.isdigit()),key=lambda f:int(f.stem))
def complete(f):
 if not f.with_suffix('.json').exists() or f.stat().st_size<16:return False
 with open(f,'rb') as r:r.seek(-8,2);return r.read(4)==b'IEND'
files=[f for f in files if complete(f) and not f.with_suffix('.jpg').is_file()]
if not files:sys.exit()
width,height=Image.open(files[0]).size
import cv2 as cv, numpy as np, math, time, sys, json, bisect, subprocess as sp
from pathlib import Path
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
cv.setNumThreads(2)
proof=False
W,H=(576,324) if proof else (width,height)
y,x=np.mgrid[:H,:W].astype('f');u=x/W-.5;v=(H*.5-y)/W
def p(t,a,b):
 z=np.clip((t-a)/(b-a),0,1);return z*z*(3-2*z)
def c(r,g,b):return np.float32([b,g,r])
def ch(a):return a[:,:,None]
def byte(a):return np.clip(a+.5,0,255).astype('uint8')
def blur(a,d):return cv.GaussianBlur(a,(0,0),d)
def skytex():
 rng=np.random.default_rng(126);w,h=4236,1940
 Y,X=np.mgrid[:h,:w].astype('f')
 gas=np.zeros((h,w),'f')
 for i in range(8):
  noise=rng.normal(0,1,(3*2**i,7*2**i)).astype('f')
  gas+=cv.resize(noise,(w,h),interpolation=cv.INTER_CUBIC)*(.643**i)
 milky=np.exp(-((X+.786*Y-3054+gas*55)/196)**2)
 haze=8.4*gas+(milky*(13+gas*6))+4
 a=np.clip(haze,0,55)
 clouds=cv.resize(gas[:,530:3680],(w,h))
 def mask(t):return p(t,-.94,1.84)
 sheet=blur(mask(clouds*.90-.14*gas),1.8)
 edge=np.maximum(0,blur(sheet,46)-sheet)
 q=np.zeros_like(gas)
 for i in range(12480):
  xx,yy=rng.integers(1,w-1),rng.integers(1,h-1)
  lum=rng.random()**7*190+11
  if i%41==0:lum=260
  cv.circle(q,(int(xx),int(yy)),int(i%41==0),float(lum),-1)
 b=blur(q,.65)*1.7+blur(q,2.6)*.83
 return np.dstack((a,b*(1-.97*sheet),sheet,edge)).astype('f')
tex=skytex()
gW,gH=W//4,H//4
xx,yy=u[::4,::4],v[::4,::4]
def lighting(k,i):
 pt,M,lens=info[str(i)]
 T=np.array(M,dtype='f')
 X,Y,Z=[(xx*T[0,m]+yy*T[1,m]-lens/36*T[2,m]) for m in range(3)]
 ih=np.maximum(np.sqrt(X*X+Y*Y),.01);az=np.arctan2(X,Y);el=np.arctan2(Z,ih)
 z=cv.resize(el,(W,H))
 a=cv.remap(tex,cv.resize(2118+az*1500,(W,H)),cv.resize(1720-el*1500,(W,H)),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
 air=ch(np.exp(-np.maximum(0,z)*4.3))
 cloud=a[:,:,2]
 edge=a[:,:,3]
 sky=c(8,17,30)+air*c(44,56,69)+ch(a[:,:,0])*c(.25,.32,.4)+ch(a[:,:,1]*p(z,.061,.434)*.367)*c(.974,1,1.05)
 sky*=ch(.997-.453*cloud)
 sky+=ch(edge*47)*c(.74,.92,1.06)
 if i>505:return sky,np.zeros_like(z),np.zeros_like(z),0,0
 i=float(np.interp(i,[1,65,92,129,315,361,401,436,469,504],[1,170,204,271,612,758,812,932,988,1056]))
 # The light's origin stays in the 3D field; the host brightens the whole sky.
 rise=p(i,170,204)*p(i,988,932)
 host=p(i,752,822)*p(i,986,932)
 x1,y1,z1=-23-pt[0],-513.18-pt[1],6.34-pt[2]
 horiz=az-math.atan2(x1,y1);vert=el-math.atan2(z1,math.hypot(x1,y1))
 d=(horiz**2+vert**2)**.5
 core=rise*(.885+.655*p(i,170,203)*p(i,309,203)+.035*math.sin(.021*i))
 # No visible star or disc as light source
 rays=.96+.035*np.sin(17*el+az*3)+.041*np.cos(31*az-3*el)
 glow=core*(79*np.exp(-d*2.16)+47*np.exp(-((horiz/.412)**2+((vert-.056)/.222)**2))+31*np.exp(-d*1.74))*rays
 glow=cv.resize(glow,(W,H),interpolation=cv.INTER_CUBIC)
 breeze=host*(.56+.46*np.exp(-((az+.015)**2+(el-.63)**2)/.257))
 wave=np.zeros_like(el)
 for q in range(34):
  dx=az+.991-q*.06
  dy=el-(.442+.244*math.sin(q*.241)+.02*math.cos(q*5.3)+.15*p(i,817,965))
  power=p(i,746+q*1.45,809+q*1.45)*p(i,987-q*.79,931-q*.43)
  wave+=power*(np.exp(-((dx+.11*dy)/.023)**2-(dy/.283)**2)*13+np.exp(-(dx/.057)**2-(dy/.103)**2)*29)
 light=cv.resize(57*breeze+.21*wave,(W,H),interpolation=cv.INTER_CUBIC)
 sky+=ch(light*(.787+.009*a[:,:,0]-.31*cloud+.97*edge))*c(1.24,1.179,1.07)
 glow*=1.02-.418*cloud+.74*edge
 return sky,glow,light,rise,host
def render(k,i):
 path=current
 a=cv.imdecode(np.fromfile(path,dtype=np.uint8),-1)
 assert a.shape[:2]==(height,width)
 if proof:a=cv.resize(a,(W,H),interpolation=cv.INTER_AREA)
 k='Flock' if frame<865 else 'Lane'
 divisor=257 if a.dtype==np.uint16 else 1
 z=a[:,:,:3].astype('f')/divisor;sky,glow,light,rise,host=lighting(k,i)
 mask=ch(a[:,:,3].astype('f')/(255*divisor))
 if frame>=865:
  # Extract shadow gradations before converting the high-precision film to display codes.
  y0=z[:,:,1]*.68+z[:,:,2]*.24+z[:,:,0]*.08
  back=p(frame,1430,1575)
  dark=p(frame,1062,1089)*p(frame,1168,1141)
  weight=(1-.66*back)
  # Smooth, monotonic shoulder for the brighter open road. Shadow contrast increases at the door.
  gain=np.interp(y0,[0,.35,1,2,3.6,6,10,16,23,35,55,85,135,220,255],[0,1.45,3.35,5.1,7.3,9.65,12.2,16.2,20.8,28.3,42,67,115,207,250]).astype('f')
  gain*=1+.014*dark*p(y0,52,6)
  ratio=gain/np.maximum(y0,.015)
  z=ch(gain)+(z-ch(y0))*ch(np.minimum(1.48,ratio)*.95)
  z=z*weight+(a[:,:,:3].astype('f')/divisor)*(1-weight)
 z*=(c(1.038,1.021,1.038)+p(frame,1430,1550)*c(.027,.005,-.019)) if k=='Lane' else c(1.065,1.026,1.019)
 if k=='Flock':
  blue,green,red=cv.split(z)
  leaf=p(green-blue,6,36)*p(green-red,-22,1)
  z=z*(1-ch(leaf)*.55)+ch((red+green+blue)/3)*ch(leaf)*.506
  z*=c(1,1,1)+rise*c(.009,.005,.012)
  sky+=ch(glow*1.13)*c(1,.924,.761)
  z+=ch(glow*(.002+.023*p(y/H,.91,.06)))*c(1,.798,.55)
  z+=ch(light*(.014+.045*p(y/H,.88,.36)))*c(1,.812,.54)
 if k=='Flock':z*=c(1,1,1.025)+p(i,497,633)*c(-.005,.01,.01)
 z*=ch(1+(.135*p(i,570,700)+.186*p(i,865,986)-.078*p(i,80,118)*p(i,477,442))*p(z[:,:,1],174,67))
 z=z*mask+sky*(1-mask)
 # The operator adjusts exposure gradually, allowing the brighter sky to roll off.
 z*=ch(1-.095*p(i,92,157)*p(i,449,397)*p(z[:,:,1],14,98))
 
 if k=='Flock':
  z+=ch(glow*.011)*c(1,.822,.603)
  z=z/(1+np.maximum(z-186,0)*.00349*(1-p(i,465,610)))
 # Separate color temperature of oil lamps, open sky and weathered stone
 b,g,r=cv.split(z)
 l=.23*r+.70*g+.07*b
 lamp=blur(p(r-b,7,41)*p(r-g,2,22),1.28)
 dusk=1-lamp
 sh=p(l,0,21)*p(l,137,36)
 mid=p(l,10,86)*p(l,212,104)
 blue=p(b-r,3,40)
 n=ch(l)
 z=n+(z-n)*ch(.79+.071*lamp-.051*blue)
 z+=ch(sh*dusk)*c(-.67,1.96,3.5)+ch(sh*blue)*c(-.24,1.95,1.44)
 z+=ch(lamp*(sh+.81*mid))*c(.73,2.04,2.81)
 if k=='Lane':
  z+=ch(sh*dusk)*c(.38,.22,-.65)*(1-p(frame,1430,1550))
 elif k=='Flock':
  z+=ch(mid*(1-rise))*c(.56,.93,1.01)*(1-p(i,500,641))
  z+=ch(sh*dusk)*c(1.63,2.53,1.88)*p(i,500,641)
  z+=ch(mid*rise)*c(2,1.28,1.2)
 # Preserve a rim of broken light, keep deep blacks below the animals.
 z+=ch((lamp*(.27*sh+.73*mid)))*c(6,5,3.5)
 if k=='Lane': z+=ch(sh*dusk)*c(1.83,1.12,.46)*(1-p(frame,1430,1550))
 z+=ch(dusk*(sh*.23+mid)*p(i,940,910))*c(-2.9,2,4.1)
 # Gain lifts faint bounced light near the threshold without lifting absolute blacks.
 z+=ch(p(i,925,882)*p(l,1,13)*p(l,72,19))*c(5.1,5.7,6.3)*(1 if frame<865 else .46)
 z*=ch(1-.051*p((u*u+v*v),.066,.325))
 # Adapt to the narrow street, then to a single practical.
 lane=p(frame,872,948)*p(frame,1462,1416)
 shutter=p(frame,1010,1100)*p(frame,1175,1110)
 room=p(frame,1424,1530)
 z*=ch(1+(.065*lane+.012*shutter+.037*room)*p(l,85,21)*p(l,1,11))
 z*=ch(1-.046*room*p(l,134,238)-.043*rise*p(l,74,181))
 z+=ch(p(l,3,17)*p(l,48,15))*(lane+.2*shutter)*c(.75,1.01,1.1)
 # Light adaptation. Protect practicals, the host, and the amber room.
 if frame<865:
  z*=ch(1-.126*(1-rise)*p(l,6,24)*p(l,145,65))
 else:
  amt=(1-p(frame,1384,1515))*(.145+.045*p(frame,928,1064)*p(frame,1305,1148))
  z*=ch(1-amt*p(l,1,14)*p(l,110,44)*(1-lamp*.63))
 # lit midtones and a restrained shoulder, sharp edge to edge
 z=byte(z)
 lut=byte(np.interp(np.arange(256),[0,6,25,55,89,128,185,240,255],[3,10,35,74,113,153,202,241,251]))
 z=cv.LUT(z,lut)
 if frame<865:return cv.addWeighted(z,1.081,blur(z,1.13),-.081,0)
 # Lens spill restricted to warm highlights. No uniform glow over black.
 f=z.astype('f');emit=p(f[:,:,2],105,214)*p(f[:,:,2]-f[:,:,0],13,60)
 f+=ch(blur(emit,W*.008)*5+blur(emit,W*.027)*4)*c(1,.64,.35)
 f=cv.addWeighted(f,.84,blur(f,.59*W/1152),.16,0)
 grain=np.random.default_rng(frame+321).normal(size=(H,W)).astype('f')
 return byte(f+ch(grain*(.39+.54*p(l,0,20)*p(l,128,43))))
for current in files:
 frame=int(current.stem);i=float(np.interp((frame-1)/24,[0,6.4,8,9.86,13,20,24.6,26.9,27.9,29.75,30.64,33,39.6,44,54,58.9,61.3,65,72],[1,34,65,91,130,260,318,379,408,455,469,512,610,710,843,891,932,991,1080]))
 info={str(i):json.loads(current.with_suffix('.json').read_text())}
 img=render('Watch',i)
 tmp=current.with_suffix('.pending.jpg')
 ok,buf=cv.imencode('.jpg',img,[1,98])
 if not ok:raise RuntimeError('JPEG encode failed')
 buf.tofile(str(tmp))
 tmp.replace(current.with_suffix('.jpg'))
 print(frame,i,round(img.mean(),1))
