import numpy as np
import wave
from pathlib import Path
sr=44100; length=32; total=sr*length
mix=np.zeros(total)
chords=[[48,55,59,62,64],[43,50,55,57,59],[45,52,55,60,64],[41,48,52,57,64]]
def tone(note,start,dur,amp,kind):
 t=np.arange(int(sr*dur))/sr; f=440*2**((note-69)/12)
 if kind=='pad':
  env=np.minimum(t/.8,1)*np.minimum((dur-t)/1.5,1); y=(np.sin(2*np.pi*f*t)+.25*np.sin(2*np.pi*f*1.002*t)+.12*np.sin(4*np.pi*f*t))/1.37
 elif kind=='bell':
  env=np.minimum(t/.025,1)*np.exp(-t/1.15)*np.minimum((dur-t)/.15,1);y=np.sin(2*np.pi*f*t)+.22*np.sin(2*np.pi*f*2.01*t)*np.exp(-t/.5)+.10*np.sin(2*np.pi*f*3*t)
 else:
  env=np.minimum(t/.025,1)*np.exp(-t/.13)*np.minimum((dur-t)/.08,1);y=np.sin(2*np.pi*f*t)
 idx=(int(start*sr)+np.arange(len(t)))%total;np.add.at(mix,idx,amp*env*y)
for i in range(8):
 c=chords[i%4]; st=i*4
 for j,n in enumerate(c):tone(n,st+j*.12,5.3,.036,'pad')
 for j,n in enumerate([[76,79,74],[74,71,69],[72,76,71],[69,72,67]][i%4]):tone(n,st+.7+j*1.1,2.9,.075,'bell')
 for k in range(4):
  tone(c[0]-12,st+k,.44,.045,'pulse');tone(c[0]-12,st+k+.24,.3,.024,'pulse')
left=mix+.18*np.roll(mix,int(sr*.19))+.08*np.roll(mix,int(sr*.43));right=mix+.18*np.roll(mix,int(sr*.27))+.08*np.roll(mix,int(sr*.53));out=np.column_stack([left,right]);out*=.65/np.max(np.abs(out));
with wave.open('/tmp/latido_humans.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((out*32767).astype('<i2').tobytes())
