import numpy as np,wave
sr=24000
r=np.random.default_rng(55)
track=np.zeros(94*sr)
def add(at,y):
 n=round(at*sr);track[n:n+len(y)]+=y
def noise(d,width):
 return np.convolve(r.normal(size=int(sr*d)),np.ones(width)/np.sqrt(width),'same')
def t(d):return np.arange(int(sr*d))/sr
def strike(at,hz,d,amp):
 x=t(d);add(at,amp*np.sin(x*hz*2*np.pi)*np.exp(-6*x/d)*np.minimum(1,x*650))
for at in [7.27,33.21,47.68,58.58,73.58]:
 for j in range({7.27:9,33.21:8,47.68:8,58.58:6,73.58:5}[at]):
  a=at+.5*j+r.uniform(0,.013);x=t(.17);add(a,.009*noise(.17,21)*np.exp(-21*x)*np.minimum(1,100*x));strike(a,95+r.uniform(-12,12),.1,.012)
  for k in range(11):strike(a+r.uniform(0,.11),r.uniform(680,2860),.016,.007)
for at in (2.15,63.2,87.065):
 for j in range(2):
  a=at+j*.082;x=t(.07);add(a,noise(.07,5)*.029*np.exp(-76*x));strike(a,450+230*j,.05,.034);strike(a+.01,1380,.025,.016)
for at in [41.3,42.45,45.96,76.21]:
 for k in range(4):
  a=at+k*.081;freq=r.uniform(1790,2390);strike(a,freq,.25,.009);strike(a,freq*1.65,.16,.004)
for at in (2.88,6.62,18.28,23.86,29.52,51.56,55.48,64.64,71.44,80.93,89.46):
 for i in range(2):
  x=t(.18);freq=2290+340*i+420*np.sin(21*x)+r.random()*200
  add(at+.24*i,.005*np.sin(2*np.pi*np.cumsum(freq)/sr)*np.sin(np.pi*x/.18)**2)
x=t(94);track+=noise(94,78)*.00185*(.69+.24*np.sin(1.32*x)+.13*np.sin(2.17*x))*np.minimum(1,np.minimum(x,94-x)*2)
with wave.open('work/kalila/atmos.wav','wb') as w:
 w.setparams((1,2,sr,0,'NONE',''));w.writeframes((32767*track).astype('<i2').tobytes())
