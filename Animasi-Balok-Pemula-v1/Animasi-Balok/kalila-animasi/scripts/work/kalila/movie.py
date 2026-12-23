import cv2 as c,numpy as np,math as m,subprocess as sp,pathlib as pl
c.setNumThreads(4)
p=pl.Path('work/kalila')
fps=24
files=sorted(pl.Path('outputs/Kalila-21-Adegan').glob('*.png'))
times=[0,2.52,7.22,11.64,18.24,24.54,30.1,37.54,40.96,47.6,51.46,56,61.82,64.48,66.94,73.52,76.14,79.4,81.56,87.06,89.86,94]
cams=[(1,1.51,.5,.6),(1.19,1,.6,.68),(1,1.19,.5,.71),(1.17,1,.14,.8),(1.22,1.03,.55,.05),(1.08,1.34,.5,.76),(1,1.22,.23,.24),(1.18,1,.54,.48),(1.24,1,.5,.67),(1.18,1,.32,.56),(1,1.23,.56,.55),(1.2,1,.5,.02),(1,1.25,.6,.49),(1.12,1,.24,.65),(1.11,1,.5,.52),(1,1.048,.5,.57),(1.06,1,.46,.59),(1,1.09,.55,.25),(1,1.18,.5,.56),(1,1.025,.5,.54),(1.085,1,.52,.45)]
pipe=sp.Popen('ffmpeg -v error -y -f rawvideo -pixel_format bgr24 -video_size 1080x1920 -framerate 24 -i - -i work/kalila/VO.wav -vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -threads 6 -preset veryfast -crf 16 -c:a aac -ar 48000 -b:a 160k -movflags +faststart outputs/Kalila.mp4'.split(),stdin=sp.PIPE)
rng=np.random.default_rng(23)
for i,(file,(z0,z1,x,y),a,b) in enumerate(zip(files,cams,times,times[1:]),1):
 im=c.imread(str(file));h,w=im.shape[:2]; k=max(1080/w,1920/h)
 particles=rng.random((26,5))
 print(i,flush=True)
 for j in range(round(a*fps),round(b*fps)):
  t=j/fps;dt=t-a;u=max(0,min(1,dt/(b-a)));e=u*.48+.52*u*u*(3-2*u)
  z=z0+(z1-z0)*e
  if i==7 and t>=32.66:y=.24+.50*(t-32.66)/(b-32.66)
  if i==4 and t>=14.22:x=.14+.68*min(1,(t-14.22)/3)
  sc=k*z
  frame=c.warpAffine(im,np.float32([[sc,0,(1080-w*sc)*x],[0,sc,(1920-h*sc)*y]]),(1080,1920),borderMode=c.BORDER_REPLICATE)
  for r,s,d,l,q in particles:
   depth=1.2+d*4
   X=int(1080*(x+(r-x)*z)+44*m.sin(dt*.9+l*6)/depth)
   Y=int(1920*(y+(s-y)*z)-dt*46/depth)
   if 6<X<1074 and 6<Y<1914 and not (.16<X/1080<.84 and .32<Y/1920<.72):
    R=int(6/depth)+1
    roi=frame[Y-R:Y+R+1,X-R:X+R+1]
    amt=(.12+.1*m.sin(t*2+q*6))
    c.addWeighted(roi,1-amt,np.full_like(roi,(135,220,255)),amt,0,roi)
  if i in [2,3,6,10,11,14,18]:
   for n in range(2):
    ph=dt+n*3+i
    px= int((.15+.73*n)*1080+112*m.sin(ph*2))
    py=int((dt*(320+60*n)+n*930+i*140)%2250-150)
    if -60<py<1980:
     angle=ph*2.8; tilt=m.cos(ph*4)
     pts=np.array([[0,-31],[9,-15],[12,0],[8,15],[0,29],[-7,15],[-11,-2],[-7,-14]])
     pts=(pts@np.array([[tilt*m.cos(angle),tilt*m.sin(angle)],[-m.sin(angle),m.cos(angle)]])+[px,py]).astype('int32')
     c.fillConvexPoly(frame,pts,(22,143+int(33*tilt),215),c.LINE_AA)
     c.line(frame,tuple(pts[0]),tuple(pts[4]),(69,193,238),1,c.LINE_AA)
  if i==20 and dt<.24:frame=c.convertScaleAbs(frame,alpha=1,beta=max(0,165*(1-dt/.24)**2))
  if t>93.77:frame=c.convertScaleAbs(frame,alpha=(94-t)/.23)
  pipe.stdin.write(frame.data)
pipe.stdin.close();assert pipe.wait()==0
