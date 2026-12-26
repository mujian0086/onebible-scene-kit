"""Optional original timing mock-up. Generates tones, not dialogue, field recordings or the film mix."""
from pathlib import Path
import sys,wave
import numpy as np
sr=48000
audio=np.zeros((80*sr,2),'f')
def cue(start,hz,seconds,amp,pan=0):
 a=round(start*sr)
 t=np.arange(min(round(sr*seconds),len(audio)-a))/sr
 f=t/seconds
 y=(1-np.exp(-t*110))*np.exp(-4*f)*(1-f)**2
 tone=np.sin(t*2*np.pi*hz)+.16*np.sin(t*2*np.pi*hz*2.002)
 audio[a:a+len(t)]+=amp*(tone*y)[:,None]*np.array([1-pan,1+pan])
for at in (.55,10.5,29.625,30.875,57.5):
 cue(at,523.25 if at!=57.5 else 659.25,.45,.035,-.18 if at==30.875 else .1)
for i in range(37):
 cue(36.08+i*.585,119,.12,.032,(-1)**i*.08)
# Silent Night / Gruber. Original synthesized guide with a gradual rise after the cut.
line=[(67,3),(69,1),(67,2),(64,6)]*2+[(74,4),(74,2),(71,6),(72,4),(72,2),(67,6)]
line+=[(69,4),(69,2),(72,3),(71,1),(69,2),(67,3),(69,1),(67,2),(64,6)]*2
at=36.08
for note,units in line:
 if at>78:break
 gain=.025+.084*min(1,(at-36)/32)
 cue(at,440*2**((note-69)/12),1.2+units*.47,gain)
 at+=units*.438
audio[-sr:]*=np.linspace(1,0,sr)[:,None]
path=Path(sys.argv[1])
with path.open('xb') as out,wave.open(out,'wb') as w:
 w.setparams((2,2,sr,0,'NONE','NONE'))
 w.writeframes((audio.clip(-1,1)*32767).astype('<i2').tobytes())
print(path,'80 s timing only')
