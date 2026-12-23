import sys,functools,os,time
src=open('work/kalila/movie.py').read()
exec(src.split('pipe=')[0])
proof=len(sys.argv)>1
W=1080;H=1920
@functools.lru_cache(96)
def asset(path):
 a=c.imread(str(path),-1)
 if a is None:raise FileNotFoundError(path)
 return a
folder=pl.Path('work/blocks/plates')
@functools.lru_cache(20)
def backdrop(key):
 path=folder/(str(key)+'.png')
 if not path.exists() and proof:path=pl.Path('work/blocks/test')/path.name
 im=c.resize(asset(path),(W,H),interpolation=c.INTER_CUBIC)
 if key==1:
  # Render the garden and cafe inside the round mirror.
  base=backdrop(7)
  cv,cu=np.mgrid[0:H,0:W].astype(np.float32)
  cx=540;cy=877.44;dx=(cu-cx);dy=cv-cy;rad=(dx*dx+dy*dy)**.5
  factor=.702+.308*(rad/490)**2
  ref=c.remap(base,540+dx*factor,874+dy*factor,c.INTER_CUBIC,borderMode=c.BORDER_REPLICATE)
  alpha=np.clip((492-rad)/3,0,1)[:,:,None]
  im=(im*(1-alpha)+ref*alpha).astype('uint8')
 return im
def cut(i,dt):
 if i==4 and dt>=2.48:return 3
 return {9:7,16:7,17:2,19:1,20:1}.get(i,i)
def smooth(z):
 z=max(0,min(1,z));return z*z*(3-2*z)
def bg(i,dt,e):
 im=backdrop(cut(i,dt))
 z0,z1,x,y=cams[i-1]
 z=z0+(z1-z0)*e
 if i==4:
  if dt<2.48:z=1.0+dt*.042;x=.46;y=.5
  else:z=1.02+.083*e;x=.61;y=.69
 if i==1:z=1+.28*e;y=.47
 if i==3:z=1+.095*e
 if i==7:y=.4+.36*smooth((dt-2.4)/4);x=.37;z=1+.116*e
 if i==8:z=1+.044*e;y=.60
 if i==9:z=1.43-.26*e;x=.2;y=.86
 if i==10:z=1.05+.05*e;x=.12+.68*e;y=.85
 if i==16:z=1.051-e*.05;x=.36
 if i==17:z=1.35+.16*e;y=.31
 if i==12:z=1.025-.025*e;y=.03
 if i==14:z=1+.04*e;x=.1
 if i==6:z=1.13+.11*e;x=.37
 if i==13:z=1+.123*e;x=.68
 if i==19:z=1+.24*e;y=.46
 if i==20:z=1.35+.05*e;y=.48
 if i==21:z=1.025-.025*e;y=.37;x=.2
 h,w=im.shape[:2];sc=max(W/w,H/h)*z
 frame=c.warpAffine(im,np.float32([[sc,0,(W-w*sc)*x],[0,sc,(H-h*sc)*y]]),(W,H),borderMode=c.BORDER_REPLICATE)
 if i in [9,17]:frame=c.GaussianBlur(frame,(21,21),6)
 if i in [16,19,20,21]:frame=c.transform(frame,np.float32([[.79,0,0],[0,.91,0],[0,0,1.03]]))
 return frame,z,y
YY,XX=np.mgrid[0:H,0:W].astype('float32')
def paste(frame,a,cx,cy,ht,mask=None):
 w=int(ht*a.shape[1]/a.shape[0]);h=int(ht);x=int(cx-w*.5);y=int(cy-h*.5)
 l=max(0,x);r=min(W,x+w);u=max(0,y);v=min(H,y+h)
 if l>=r or u>=v:return
 pix=c.resize(a,(w,h),interpolation=c.INTER_LINEAR)[u-y:v-y,l-x:r-x]
 alpha=pix[:,:,3]
 if mask is not None:alpha=c.multiply(alpha,mask[u:v,l:r],scale=1/255)
 roi=frame[u:v,l:r]
 aa=c.cvtColor(alpha,c.COLOR_GRAY2BGR)
 roi[:]=c.add(c.multiply(roi,255-aa,scale=1/255),c.multiply(pix[:,:,:3],aa,scale=1/255))
def shadow(frame,x,y,w):
 hh=int(w*.27);ww=int(w)
 x=int(x);y=int(y);l=max(0,x-ww);r=min(W,x+ww);u=max(0,y-hh);v=min(H,y+hh)
 if l>=r or v<=u:return
 a=(1-.64*np.exp(-3*(((XX[u:v,l:r]-x)/ww)**2+((YY[u:v,l:r]-y)/hh)**2)))
 frame[u:v,l:r]=c.multiply(frame[u:v,l:r],c.cvtColor(a,c.COLOR_GRAY2BGR),dtype=c.CV_8U)
def actor(id,mode,f,x,y,h,ground=False,mask=None):
 path=p/'ani'/('%d-%s-%03d.png'%(id,mode,f))
 a=asset(path)
 if ground:shadow(frame,x,y+.439*h,.312*h)
 paste(frame,a,x,y,h,mask)
def cast(i,t,dt,e,z,y):
 f=max(0,int(dt*12+.0001));ph=dt*2*m.pi
 if i in (1,19,20):
  mid=H*(y+(.457-y)*z)
  mask=np.zeros((H,W),np.uint8)
  c.ellipse(mask,(540,int(mid)),(int(488*z),int(488*z)),0,0,360,255,-1,c.LINE_AA)
  if i==1:actor(0,'photo',min(41,int(e*34)+4),540,mid+110*z,955*z,False,mask)
  else:
   k=min(41,round((t-81.56)*9)) if i==19 and dt<3 else (round(21+7*m.cos((dt-3)*3.4)) if i==19 else 16)
   for id,dx,dy,ht in [(2,-154,54,570),(3,145,42,605),(1,-275,222,546),(4,275,220,530),(0,0,200,592)]:
    q=smooth((dt-.12*id)/1.64) if i==19 else 1
    if id:dx+=(1 if dx>0 else -1)*560*(1-q)
    actor(id,'friends' if id else 'photo',k,540+dx*z,mid+dy*z,ht*z,False,mask)
 if i==3:
  h=797-258*e
  actor(0,'back',f%12,534+10*m.sin(ph),1672-335*e-.443*h,h,True)
 if i==4 and dt>=2.48:
  d=dt-2.48;actor(0,'peek',min(49,int(d*12)),731-166*smooth(d/2.1),1110,987,True)
 if i==7 and dt>=3:
  h=785-56*(dt-3);actor(0,'back',f%12,622-35*(dt-3),2220-189*(dt-3)-h*.443,h,True)
 if i==8:
  mask=np.ones((H,W),np.uint8)*255
  mask[1203:]=0
  for xc in [77,540,1003]:
   for j in range(-2,3):
    xx=int(540+(xc+86*j-540)*z)
    c.rectangle(mask,(xx-55,1044+37*abs(j)),(xx+55,1231),0,-1)
  mask=c.GaussianBlur(mask,(13,13),3)
  actor(0,'look',min(f,39),490+92*e,988-56*e,1415,False,mask)
 if i==9:actor(0,'sip',min(79,f),539,1330-38*e,2010-92*e)
 if i==10:
  actor(0,'side',f%12,105+885*(dt/3.86),1328+11*e,804+71*e,True)
 if i==12 and dt>2.45:actor(0,'back',f%12,510,2090-789*smooth((dt-2.45)/3.38),684-292*smooth((dt-2.45)/3.38),True)
 if i==16:
  for id,x0,bot,ht in [(2,354,1370,496),(3,728,1370,570),(1,185,1509,535),(4,881,1524,524),(0,538,1583,601)]:
   h=ht*(.89+.19*e);actor(id,'walk',f%12,540+(x0-540)*(.91+.14*e),bot+145*e-h*.44,h,True)
 if i==17:
  for id,x0,cy,h in [(2,347,1037,670),(3,731,1032,746),(1,153,1258,675),(4,927,1254,670),(0,540,1260,722)]:
   actor(id,'chat',min(39,f),x0,cy,h)
  paste(frame,asset(pl.Path('work/blocks/table.png')),540,1558,748)
 if i==21:actor(0,'wave',min(49,f),575,1288-14*e,924+42*e,True)
def insect(frame,t,x,y,size):
 # Rotating wings with projected tips, flapping about a common thorax
 theta=t*2*m.pi*5;roll=.3*m.sin(4*t)+.22
 def project(u,v,q):
  xx=q*u*m.cos(1.18*m.sin(theta));yy=v+.42*u*m.sin(1.18*m.sin(theta))
  return int(x+size*(xx*m.cos(roll)-yy*m.sin(roll))),int(y+size*(yy*m.cos(roll)+xx*m.sin(roll)))
 for q in (-1,1):
  for points in [[(0,0),(.43,-.42),(.88,-.66),(.96,-.29),(.8,.12),(.3,.22)],[(0,.01),(.69,.14),(.59,.49),(.22,.63),(.06,.27)]]:
   pts=np.array([project(u,v,q) for u,v in points],np.int32)
   c.fillConvexPoly(frame,pts,(34,150,255),c.LINE_AA)
   c.polylines(frame,[pts],True,(25,43,68),2,c.LINE_AA)
   for a,b in zip(pts[2:4],pts[3:5]):c.line(frame,(x,y),tuple(a),(30,86,157),1,c.LINE_AA)
  c.circle(frame,project(.773,-.295,q),2,(202,253,255),-1,c.LINE_AA)
 c.line(frame,project(0,-.2,1),project(0,.28,1),(29,37,56),3,c.LINE_AA)
gy,gx=np.mgrid[0:240,0:135].astype(np.float32)
gx/=135;gy/=240
def sunshine(i,t):
 if i in [1,19,20]:return
 warm=i in [18,21]
 dusk=1.18 if warm else 1
 r=gx+.8*gy-.024*m.sin(t*.53)
 ray=.48*np.exp(-((r-.86)/.064)**2)+.22*np.exp(-((r-.982)/.023)**2)+.29*np.exp(-((r-1.106)/.081)**2)
 k=(ray*.36+np.exp(-(((gx-.95)/.37)**2+((gy-.065)/.233)**2))*.57)*np.maximum(0,1-gy*1.5)*dusk
 if i in (4,8,9,13,15):k*=.32
 glow=(k[:,:,None]*np.float32([44,92,132])).clip(0,255).astype(np.uint8)
 c.add(frame,c.resize(glow,(W,H)),dst=frame)
def effects(i,t,dt,u):
 sunshine(i,t)
 if i in [2,5,6,11,14,15]:
  x=round(-98+1280*u);y=round(810+197*m.sin(4*u+i)+38*m.cos(17*u))
  if i==15:y=round(490+96*m.sin(7*u))
  if i==6:x=round(421+555*u);y=round(1222-693*u+47*m.cos(13*u))
  insect(frame,t,x,y,21+11*m.sin(m.pi*u))
 if i in [5,7,11,12,13,18]:
  small=c.resize(frame,(135,240));bright=c.inRange(small,(80,179,220),(255,255,255))
  light=c.GaussianBlur(bright,(23,23),5)
  glow=c.merge([light*.18,light*.66,light*1.0]).astype('uint8')
  c.addWeighted(frame,1,c.resize(glow,(W,H)),.21+.135*m.sin(2.45*t),0,frame)
 if i in [13,20] and (dt<.24 if i==20 else 1.36<dt<1.58):
  d=dt if i==20 else dt-1.36
  c.add(frame,(1,1,1,0) if d>.24 else (168*(1-d/.24)**2,)*3+(0,),dst=frame)
 if t>93.77:c.convertScaleAbs(frame,dst=frame,alpha=(94-t)/.23)
if not proof:
 pipe=sp.Popen('ffmpeg -v error -y -f rawvideo -pixel_format bgr24 -video_size 1080x1920 -framerate 24 -i - -i work/kalila/VO.wav -i work/kalila/mix.wav -filter_complex [0:v]scale=out_color_matrix=bt709,format=yuv420p,split=2[v][a];[a]ass=work/blocks/cap.ass[b] -map [v] -map 1:a -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:v libx264 -preset veryfast -threads 4 -crf 17 -c:a aac -ar 48000 -b:a 160k -movflags +faststart outputs/Kalila-Blok.mp4 -map [b] -map 2:a -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:v libx264 -preset veryfast -threads 4 -crf 17 -c:a aac -ar 48000 -b:a 160k -movflags +faststart outputs/Kalila-Blok-Subtitle.mp4'.split(),stdin=sp.PIPE)
rng=np.random.default_rng(23)
extras=src[src.index('  for r,s,d,l,q'):src.index('  if i==20')]
extras=compile('if True:\n'+extras,'fx','exec')
for i,(a,b) in enumerate(zip(times,times[1:]),1):
 if proof and str(i) not in sys.argv:continue
 particles=rng.random((26,5));print(i,flush=True)
 for j in ([round((a+.55*(b-a))*24)] if proof else range(round(a*fps),round(b*fps))):
  t=j/fps;dt=max(0,t-a);u=max(0,min(1,dt/(b-a)));e=u*.48+.52*u*u*(3-2*u)
  frame,z,y=bg(i,dt,e);x=.5
  cast(i,t,dt,e,z,y)
  exec(extras)
  effects(i,t,dt,u)
  if proof:c.imwrite('work/blocks/shot%d.jpg'%i,c.resize(frame,(315,560),interpolation=c.INTER_AREA))
  else:pipe.stdin.write(frame.data)
if not proof:pipe.stdin.close();assert pipe.wait()==0
