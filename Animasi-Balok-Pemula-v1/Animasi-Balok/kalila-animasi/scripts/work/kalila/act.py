import sys, pathlib, random
src=open('work/model.py').read()
exec(src[:src.index("group('01")].replace('segments=40,ring_count=24','segments=20,ring_count=12').replace('a.segments=8','a.segments=5').replace('cnt=24','cnt=14').replace('range(10)','range(6)').replace('j/10','j/6').replace('bevel_resolution=4','bevel_resolution=2'))
from mathutils import Matrix as M
from math import radians as R
root=pathlib.Path('work/kalila')
args=sys.argv[sys.argv.index('--')+1:]
who=int(args[0]);test=args[1]=='test'
group('Actor')
def node(name,parent=None,loc=(0,0,0)):
 o=b.data.objects.new(name,None);col.objects.link(o);o.parent=parent;o.location=loc;return o
def bind(o,p):o.parent=p;return o
A=node('Root');B=node('Body',A);H=node('Head',B,(0,0,2.28))
exec(src[src.index("group('01"):src.index("o=ball('Senyum")])
if who==0:exec(src[src.index("group('03"):src.index("glass=mat")])
exec(src[src.index("group('04"):src.index("for j,p in enumerate(locks)")])
if who==0:exec(src[src.index("for j,p in enumerate(locks)"):src.index("group('05")])
else:
 for sign in [-1,1]:
  for j in range(3):
   sweep('Lock',[(0,-.34,3.81+j*.07),(sign*.42,-.78,3.66+j*.09),(sign*.84,-.78,3.50+j*.08),(sign*1.1,-.45,3.21+j*.18)],[.12,.24,.21,.004],hair[j+1],ratio=.8)
  if who==4:
   for j in range(3):sweep('Bob',[(sign*.86,-.41+j*.3,3.65),(sign*1.04,-.42+j*.3,3.01),(sign*1.12,-.32+j*.3,2.41),(sign*1.38,-.24+j*.3,2.24)],[.13,.33,.3,.01],hair[j+1],ratio=.94)
  if who==1:
   sweep('Beard',[(sign*.94,-.54,2.94),(sign*.74,-.712,2.56),(sign*.43,-.75,2.36),(0,-.75,2.33)],[.045,.152,.205,.165],hair[0])
 if who==1:
  olive=mat('Olive','787336');ball('Beanie',(0,.03,3.92),(1.15,.97,.62),olive);ball('Cuff',(0,0,3.92),(1.26,1.074,.33),olive)
  for j in range(32):
   a=2*pi*j/32;ball('Cable',(1.19*cos(a),1.01*sin(a),3.91),(.115,.105,.193),olive)
 if who==3:
  for j in range(5):sweep('Fringe',[(-.81+j*.32,-.64,3.55),(-.58+j*.34,-.71,4.03),(-.31+j*.32,-.49,4.15),(-.09+j*.32,.05,4.03)],[.094,.251,.214,.01],hair[1+j%3])
O=b.data.objects
eyes=[];brows=[]
for o in list(s.objects):
 if o.type=='EMPTY':continue
 o.parent=H;o.location.z-=2.28
 if o.name.startswith(('Mata','Kilau')):eyes.append((o,o.location.copy(),o.scale.copy()))
 if o.name.startswith('Alis'):brows.append(o)
mouth=node('Smile',H,(0,-.793,.385))
lip=bind(ball('Lip',(0,0,-.052),(.154,.031,.106),ink),mouth)
bind(ball('Tongue',(0,-.027,-.104),(.094,.012,.043),rose),mouth)
bind(ball('Teeth',(0,-.029,.009),(.108,.008,.022),white),mouth)
if who==2:
 for q in (-1,1):
  bind(line('Lids',[(q*.393+x,-.838,.715-.075*q*x) for x in [-.132,.132]],.013,ink),H)
if who==1:
 for q in (-1,1):
  bind(ball('Mustache',(q*.114,-.815,.438),(.13,.047,.05),hair[0]),H)
group('Wardrobe')
def cube(p,xyz,d,m,r=.075):return bind(box('Piece',xyz,d,r,m),p)
def orb(p,xyz,d,m):return bind(ball('Round',xyz,d,m),p)
def wire(p,pts,r,m):return bind(line('Trim',pts,r,m),p)
def cyl(p,xyz,r,h,m,top=1):
 b.ops.mesh.primitive_cone_add(vertices=40,radius1=r,radius2=r*top,depth=h,location=xyz)
 o=bind(obj(b.context.object,'Cylinder',m),p);mod=o.modifiers.new('B','BEVEL');mod.width=.014;mod.segments=3;return o
cloth=mat('Cloth',['292932','878384','202027','384631','923e37'][who],.64,0,95)
trim=mat('Trim','afa59c');denim=mat('Jeans','4d6582');black=mat('Black','1a1921');red=mat('Red','c82720');purple=mat('Purple','783993')
xw=[.69,.85,.59,.74,.76][who]
cube(B,(0,0,1.74),(xw*2,.94,1.25),cloth,.204)
if who==0:
 for z in (1.31,1.68,2.05):
  for off in (-.09,.09):wire(B,[(-.56,-.474,z+off),(.56,-.474,z+off)],.011,trim)
  wire(B,[(j*.052,-.475,z+(-1)**j*.038) for j in range(-10,11)],.014,trim)
 wire(B,[(-.6,-.47,2.32),(.62,-.5,1.21)],.072,teal)
 wire(B,[(-.6,-.47,2.32),(-.58,.45,2.32),(.64,.48,1.27),(.709,-.46,1.24)],.072,teal)
 cube(B,(.69,-.43,1.26),(.64,.39,.61),teal,.11);cube(B,(.69,-.618,1.39),(.60,.066,.26),edge)
 for u in [0,1]:orb(B,(.69,-.668,1.31),(.114 if u else .038,.023,.035 if u else .133),gold)
if who in (2,3):
 cube(B,(0,-.47,1.75),(.34,.055,1.09),white if who==3 else black)
 for q in [-1,1]:wire(B,[(q*.18,-.51,1.19),(q*.18,-.51,2.22)],.015,thread)
if who==4:
 for j in range(-2,3):
  cube(B,(.25*j,-.476,1.74),(.092,.015,1.08),shoe,.005);cube(B,(0,-.485,1.74+.215*j),(1.27,.01,.083),shoe,.004)
if who in (1,4):
 bag=purple if who==4 else black;cube(B,(0,.56,1.76),(1.64,.73,1.45),bag,.26)
 for q in [-1,1]:cube(B,(q*.58,-.449,1.93),(.14,.108,.85),bag)
def link(parent,size,m):
 return cube(parent,(0,0,0),(size,size,1),m,.113)
limbs=[]
for q in [-1,1]:
 u=link(B,.413,cloth);v=link(B,.372,skin if who==1 else cloth);hand=cube(B,(0,0,0),(.39,.407,.415),skin,.128)
 legmat=pants if who<2 else denim
 thigh=link(A,.585,legmat);shin=link(A,.547,legmat if who!=4 else skin)
 foot=node('Foot',A);cube(foot,(0,-.094,.217),(.61,.89,.36),[shoe,black,black,black,red][who],.142)
 cube(foot,(0,-.094,.074),(.638,.92,.127),black if who==2 else white,.059)
 if who!=2:
  for j in range(3):cube(foot,(0,-.39+.081*j,.376),(.36,.042,.036),white,.017)
 if who==3:wire(foot,[(q*.31,-.38,.2),(q*.31,-.14,.28),(q*.31,.24,.22)],.033,white)
 limbs.append((q,u,v,hand,thigh,shin,foot))
cup=node('Latte',B);coffee=mat('Coffee','cd8954');lid=mat('Lid','fff1d9',.21)
cyl(cup,(0,0,0),.256,.654,coffee,1.24);cyl(cup,(0,0,.34),.35,.06,lid);orb(cup,(0,0,.358),(.307,.307,.092),lid)
wire(cup,[(0,0,.4),(0,.036,.675),(0,.18,.815)],.027,red)
cu=b.data.curves.new('Kalila','FONT');cu.body='Kalila';cu.align_x='CENTER';cu.align_y='CENTER';cu.size=.163;cu.shear=.18;cu.extrude=.002
txt=bind(obj(O.new('Logo',cu),'Logo',red),cup);txt.location=(0,-.299,0);txt.rotation_euler.x=1.67
phone=node('Phone',B);cube(phone,(0,0,0),(.405,.095,.749),black,.04)
for j in range(2):orb(phone,(-.104,-.052,.248-j*.126),(.052,.017,.052),edge)
def aim(o,a,b):
 a=V(a);b=V(b);o.location=(a+b)*.5;o.scale.z=(b-a).length+.15;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler()
def light(xyz,pow,colr,size):
 b.ops.object.light_add(type='AREA',location=xyz);o=b.context.object;o.data.energy=pow;o.data.color=colr;o.data.size=size;o.rotation_euler=(V((0,0,2))-o.location).to_track_quat('-Z','Y').to_euler()
light((-4,-5,7),720,(1,.8,.61),4);light((4,-3,3),290,(1,.78,.53),4);light((2,2,5),1100,(1,.52,.16),2)
s.world=b.data.worlds.new('Sky');s.world.color=(.35,.37,.43)
b.ops.object.camera_add(location=(0,-14,3.38));cam=b.context.object;s.camera=cam;cam.rotation_euler=(V((0,0,2.31))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=5.15
s.render.engine='CYCLES';s.cycles.samples=4;s.cycles.max_bounces=2;s.cycles.use_denoising=True;s.render.use_persistent_data=True;s.render.film_transparent=True
s.render.resolution_x=448;s.render.resolution_y=560;s.render.resolution_percentage=75 if test else 100
s.render.image_settings.color_mode='RGBA';s.render.image_settings.compression=9
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
def smooth(x):x=min(1,max(0,x));return x*x*(3-2*x)
def pose(mode,f,N):
 t=f/12;u=f/N;ph=2*pi*t+who*1.23;walk=mode in ('back','walk','side');sip=mode=='sip';photo=mode=='photo';wave=mode in ('wave','friends');chat=mode in ('chat','talk');latte=sip or mode=='side';point=mode=='peek'
 g=smooth((u-.15)*4)*(1-smooth((u-.53)*4)) if sip else 0
 gesture=smooth(u*5)*(1-smooth((u-.81)*5))
 joy=sin(2*ph+who)
 wz=abs(sin(ph))*.095 if walk else .042*sin(ph*.58)+(.06*joy if chat else 0)
 lift=sin(ph)*.066 if walk else .032*sin(ph*.52)
 B.location=(lift,0,wz);B.rotation_euler=(0,R(2*sin(ph)),R(5*sin(ph)) if walk else 0)
 yaw={'back':180,'side':63,'chat':[-2,42,17,-28,-39][who],'talk':39,'peek':-43,'look':0}.get(mode,0)
 A.rotation_euler.z=R(yaw)
 turn=(20*sin(ph*.33) if mode in ('peek','look','chat') else 7*sin(ph*.42))
 if mode=='friends':turn+=([0,18,9,-9,-18][who])*(1-gesture)
 if point:turn+=35*smooth(u*2)
 if sip:turn*=1-g
 if photo:turn=9+7*sin(ph*.36)
 H.rotation_euler=(R(10 if mode=='look' else 3*sin(ph*1.14)-3*g-(6 if photo else 0)),R(4*sin(ph*.58)+(-6 if wave else 0)),R(turn))
 blink=max(0,1-abs((f+who*4+4)%27-13)/1.75)
 for o,l,scale in eyes:
  o.scale.z=scale.z*max(.046,(1-blink)*(1-.94*g))*(.61 if who==2 else 1)
  o.location.x=l.x+.033*sin(ph*.37)
  o.location.z=l.z-(.064*blink+(.044 if who==2 else 0) if 'Kilau' in o.name else 0)-(.052 if mode=='look' else 0)
 for j,o in enumerate(brows):o.location.z=-2.28+.035*sin(ph*1.12+j)+.044*gesture
 mouth.scale.z=(.6+.31*sin(ph*2.3) if chat or wave else .85+.13*sin(ph*1.6))*(1-.77*g)
 mouth.scale.x=1-.68*g
 cup.scale=(float(latte),)*3;phone.scale=(float(photo),)*3
 cup.location=(0,-1.12,1.49+.402*g+.024*(1-g)*sin(ph));phone.location=(.69+.16*sin(ph*.49),-1.14,2.15+.46*gesture)
 for q,up,lo,hand,th,sh,ft in limbs:
  base=V((q*xw,0,2.015))
  end=V((q*(xw+.28),-.22+(.46*q*cos(ph) if walk else .06*sin(ph)),1.146+.11*abs(cos(ph))))
  if latte:end=cup.location+V((q*.392,0,-.028))
  if photo and q==1:end=phone.location+V((.125,.123,-.201))
  if (wave or photo) and q==(-1 if who in [0,1,2] else 1):end=V((q*1.32+.24*sin(ph*1.82),-.69,1.54+1.31*gesture+.07*cos(ph*2)))
  if point and q==-1:end=V((-1.26,-.69,1.47+.81*gesture))
  if mode=='look':end=V((q*.91,-1.02,1.74+.18*sin(ph*.89+q)))
  if chat:end=V((q*(.81+.187*sin(ph*1.14)),-.94,1.82+(.61 if who==1 else .27)*(.5+.5*sin(ph*1.36+q))))
  mid=(base+end)*.5+V((q*.17,.047,-.24))
  if wave or photo:mid.x+=q*.13
  aim(up,base,mid);aim(lo,mid,end);hand.location=end;hand.rotation_euler.y=R(18*sin(ph*2) if wave else 0)
  cyc=(t+.19*who+(.5 if q<0 else 0))%1
  y=(cyc*1.44-.36 if cyc<.5 else .36-.72*smooth((cyc-.5)*2)) if walk else 0
  z=.19*sin(pi*(cyc-.5)*2) if walk and cyc>=.5 else 0
  ft.location=(q*.36,y,z+.025);ft.rotation_euler.x=-.18*sin(cyc*4*pi) if walk and cyc>.5 else 0
  thigh=V((q*.337+lift,0,1.33+wz));ankle=ft.location+V((0,0,.31));knee=(thigh+ankle)*.5+V((0,-.09-z,0))
  aim(th,thigh,knee);aim(sh,knee,ankle)
fingers=[]
for j in range(4):
 fingers.append(cube(B,(0,0,0),(.092,.164,.254),skin,.046))
def render(mode,f,N):
 pose(mode,f,N)
 for j,o in enumerate(fingers):
  hand=limbs[int(who in [3,4])][3]
  o.location=hand.location+V(((j-1.5)*.096,0,.18+.033*sin(j)))
  o.scale.z=smooth(f/N*6)*(1-smooth((f/N-.79)*5)) if mode in ('wave','friends','photo') else 0.001
  o.hide_render=mode not in ('wave','friends','photo')
 target=root/'ani'/('%d-%s-%03d.png'%(who,mode,f))
 s.render.filepath=str(target.absolute());b.ops.render.render(write_still=True)
for token in args[2:]:
 mode,num=token.split(':');N=int(num)
 for f in ([N//2] if test else range(N)):render(mode,f,N)
