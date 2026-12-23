import bpy as b,bmesh,sys,math,random,os
from mathutils import Vector as V
from math import pi,cos,sin
from random import uniform as U, choice as C
args=sys.argv[sys.argv.index('--')+1:]
test=args[0]=='test'
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES';s.cycles.samples=3 if test else 8;s.cycles.max_bounces=3;s.cycles.use_denoising=True
s.render.resolution_x=1080;s.render.resolution_y=1920;s.render.resolution_percentage=25 if test else 100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.compression=12
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new('Morning');s.world.color=(.66,.85,1.04)
def mat(h,e=0):
 m=b.data.materials.new(h);m.use_nodes=True;P=m.node_tree.nodes.get('Principled BSDF')
 v=tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
 P.inputs['Base Color'].default_value=v;P.inputs['Roughness'].default_value=.48
 P.inputs['Emission Color'].default_value=v;P.inputs['Emission Strength'].default_value=e
 return m
wood,dark,honey,cream,red,blue,sky,grass,soil,tar,iron,pot,sage,butter,bread,cocoa,pink,lemon,navy=map(mat,'ae5934 5d3029 d78a46 fff2d8 fb4830 1863c9 6fbefa 84bd46 835840 544a47 212635 c35938 92b374 ffc560 d4731f 472025 fd7291 ffd242 174550'.split())
leaf=list(map(mat,'225a3d 347544 509a41 86bf43 9fc748 61ae61'.split()));gold=mat('ffbb55',5);lit=mat('ffebaa',3);ivory=mat('fff3dc',.27)
def font_local(path):
 if os.path.isfile(path):return b.data.fonts.load(path)
 fallback=b.data.curves.new("Fallback","FONT")
 default=fallback.font
 b.data.curves.remove(fallback)
 return default
font=font_local('/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf')
script=font_local('/System/Library/Fonts/Supplemental/Brush Script.ttf')
cache={}
def add(d,p,name='block'):
 o=b.data.objects.new(name,d);s.collection.objects.link(o);o.location=p;return o
def box(x,y,z,w,d,h,m,r=.045,a=0,rz=0,rx=0):
 r=min(r,min(w,d,h)*.45);key=(w,d,h,m,r)
 if key not in cache:
  mesh=b.data.meshes.new('Soft block');bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
  for v in bm.verts:v.co.x*=w;v.co.y*=d;v.co.z*=h
  if r>.002:bmesh.ops.bevel(bm,geom=list(bm.edges),offset=r,segments=3,affect='EDGES',profile=.5)
  bm.to_mesh(mesh);bm.free();mesh.materials.append(m);cache[key]=mesh
 o=add(cache[key],(x,y,z));o.rotation_euler=(rx,a,rz);return o
def bar(p,q,w,m,d=None):
 p=V(p);q=V(q);o=box(*((p+q)*.5),w,d or w,(p-q).length+.02,m,w*.19);o.rotation_euler=(q-p).to_track_quat('Z','Y').to_euler();return o
def label(x,y,z,t,w,ma=ivory,hand=False):
 cu=b.data.curves.new(t,'FONT');cu.body=t;cu.font=script if hand else font;cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=.016;cu.bevel_depth=.005
 o=add(cu,(x,y,z),t);o.rotation_euler.x=pi/2;b.context.view_layer.update();o.scale=(w/max(.001,o.dimensions.x),)*3;return o
def light(x,y,z,pow,c,size,aim=(0,0,1)):
 l=b.data.lights.new('Light','AREA');l.energy=pow;l.color=c;l.shape='DISK';l.size=size
 o=add(l,(x,y,z));o.rotation_euler=(V(aim)-o.location).to_track_quat('-Z','Y').to_euler()
def cam(loc,at,lens=40,ortho=0):
 data=b.data.cameras.new('View');o=add(data,loc);s.camera=o;data.lens=lens;data.sensor_width=36;o.rotation_euler=(V(at)-V(loc)).to_track_quat('-Z','Y').to_euler()
 if ortho:data.type='ORTHO';data.ortho_scale=ortho
def bulbs(y,z,span=8):
 def pos(x):return (x,y,z+.019*x*x)
 for i in range(-span,span):bar(pos(i),pos(i+1),.044,iron)
 for i in range(-span,span+1,2):
  x,_,h=pos(i);box(x,y,h-.13,.12,.12,.29,iron);box(x,y,h-.368,.225,.23,.265,gold,.073)
def vine(x,y,z,n):
 box(x,y,z-n*.122,.038,.038,n*.244,leaf[0])
 for j in range(n):
  q=(-1)**j;box(x+.103*q,y-.04,z-.243*j,.238,.115,.344,C(leaf[1:]),.042,q*.66)
def shrub(x,y,z=0,k=1):
 for j in range(8):
  a=j*2.4
  box(x+.34*k*cos(a),y+.34*k*sin(a),z+.42*k,.43*k,.34*k,(.83+j%3*.16)*k,C(leaf),.09,.66,a)
def flowers(x,y,z):
 for q in range(4):box(x+.12*cos(q*pi/2),y,z+.12*sin(q*pi/2),.175,.12,.17,pink)
 box(x,y-.07,z,.142,.1,.14,lemon)
def tree(x,y,h):
 box(x,y,h/2,.83,.85,h,dark,.07)
 for q in (-1,1):bar((x,y,h*.65),(x+q*1.67,y,h*.92),.43,wood)
 for j in range(18):
  a=j*2.4;rad=U(.3,2.5);xx=x+cos(a)*rad;yy=y+sin(a)*rad
  box(xx,yy,h+U(-.85,1.5),C([1.5,2,2.5]),1.94,C([1.12,1.68,2]),C(leaf),.16,0,C([0,.1,-.1]))
 for j in range(4):vine(x+U(-1.8,1.8),y-.52,h-.41,random.randint(3,10))
def garden(meadow=False):
 box(0,0,-.21,48,52,.4,grass if meadow else tar)
 for j in range(260):
  x=U(-7,7);y=U(-9,9)
  if j%5:box(x,y,.006,.18,.146,.044,C([soil,dark,tar] if not meadow else leaf[2:]),.01,0,U(-1,1))
  else:box(x,y,.045,.145,.289,.051,C([lemon,honey,leaf[2],leaf[3]]),.023,.12,U(-3,3))
 for x in range(-12,13,3):tree(x,10+U(-1,1),U(6,11));box(x,10,1.6,3.4,2.1,3.2,C(leaf[:3]),.24)
 for q in [-1,1]:
  for j in range(6):
   tree(q*(5.6+j%2),8-j*2.5,U(7,10));shrub(q*4.56,8-j*2.5,0,1.54)
   box(q*5,8-j*2.5,.65,1.7,3,1.3,C(leaf[:3]),.15)
  for j in range(7):flowers(q*U(4.1,4.6),U(-5,8),U(1.1,1.7))
def chairs(x,y,m,camp=False):
 q=1 if x>0 else -1
 if camp:
  for j in [-1,1]:
   for k in [-1,1]:bar((x-.64*k,y+j*.65,0),(x+.67*k,y+j*.65,1.04),.078,iron)
   box(x,y+j*.65,1.07,1.51,.136,.10,honey)
  box(x+.64*q,y,1.31,.14,1.42,1.42,sage,.05,q*.19);box(x,y,.78,1.4,1.38,.14,sage)
 else:
  for j in [-1,1]:
   for k in [-1,1]:box(x+.59*k,y+j*.68,.42,.123,.124,.86,m)
   box(x+.633*q,y+.677*j,1.17,.119,.123,.80,m)
  box(x+.633*q,y,1.55,.13,1.47,.145,m)
  for j in range(-4,5):box(x+.15*j,y,.81,.136,1.54,.136,m)
def patio(camp=False):
 for j in range(3):
  y=j*3.24-2
  for q in [-1,1]:chairs(q*(2.45 if camp else 2),y,sky if (q==1)^(j%2==0) else red,camp)
  if not camp:box(0,y,.78,1.72,1.57,.13,sky,.061);box(0,y,.4,.105,.105,.8,iron);box(0,y,.071,.99,.99,.13,iron)
def pastry(x,y,z,k):
 for i in range(-2,3):box(x+.228*i*k,y-.062*i*i*k,z+(.242-.043*abs(i))*k,.285*k,(.57-.091*abs(i))*k,(.47-.084*abs(i))*k,butter if i%2 else bread,.096*k,.16*i,-.18*i)
def bakery():
 box(0,3.62,2.03,8.6,4.53,4.08,wood,.115)
 for j in range(28):box(-4.05+j*.30,1.33,.7,.284,.12,1.4,C([wood,wood,pot]))
 box(0,1.21,2.78,8.25,.27,2.53,dark)
 box(0,1,1.55,8.8,.95,.215,red)
 for j in range(3):
  z=1.68+j*.751
  box(-1.43,1,z,5.28,.67,.097,honey)
  for k in range(5):
   x=-3.51+k*1.039
   if (j+k)%2:pastry(x,.913,z+.069,.705)
   else:
    for u in [-.19,.19]:box(x+u,.94,z+.213,.39,.455,.318,butter,.113)
   box(x,.64,z+.05,.277,.047,.119,cream,.018)
  box(-1.43,.91,z+.633,5,.14,.063,gold)
  light(-1.45,.44,z+.59,38,(1,.45,.11),2.6,(-1.4,1,z))
 for j in range(6):box(-4.053+j*1.041,.612,2.753,.092,.126,2.37,wood)
 box(2.57,.884,3.44,1.95,.127,.53,red);label(2.57,.795,3.44,'ORDER',1.23)
 for x in [1.99,2.41,2.83]:box(x,1,1.905,.34,.34,.51,cream);box(x,1,2.19,.4,.4,.08,navy)
 box(0,2.89,4.25,9.38,5.4,.34,blue)
 for j in range(25):box(-4.55+.38*j,2.91,4.77,.348,5.55,.19,blue,.043,0,0,.171)
 box(-1.31,.08,4.67,4.94,.221,1.23,blue,.10);label(-1.32,-.081,4.77,'Kalila',3.54,ivory,True)
 for x in (-3.72,-2.73,3.63):
  box(x,.33,.33,.83,.75,.68,pot,.076);shrub(x,.33,.57)
 for x in [-4.41,4.41]:
  box(x,-3,3.35,.26,.26,6.7,wood)
  bar((x,-3,5.44),(.77*x,-3,6.50),.196,wood)
 for y in [-3,-1,1]:box(0,y,6.6,10,.24,.24,honey)
 bulbs(-2,5.84)
def shot(i):
 global s
 for o in list(s.objects):b.data.objects.remove(o,do_unlink=True)
 random.seed(369)
 dusk=i==18 or i==21
 s.world.color=(.25,.34,.56) if dusk else (.63,.82,1.04)
 light((-3),-6,8,980 if not dusk else 450,(1,.81,.65),5)
 light(4,1,7,1020,(1,.56,.22),4)
 sun=b.data.lights.new('Sun','SUN');sun.energy=6 if not dusk else 3.7;sun.angle=.14;sun.color=(1,.78,.49) if not dusk else (1,.45,.10)
 add(sun,(0,0,9)).rotation_euler=(.34,-.72 if not dusk else -1.21,.1)
 garden(i==14)
 skyMat=mat('ff9147' if dusk else 'a1dcff',1.5 if dusk else 1.9)
 box(0,22,11,90,1,56,skyMat)
 for j in range(45):
  xx=U(-14,14);yy=U(12,17);hh=U(4,12)
  box(xx,yy,hh*.5,.51,.57,hh,dark)
  box(xx,yy,hh,2.6,2.4,3,C(leaf),.18)
 for j in range(62):
  x=U(-9,9);yy=U(7.5,8.5);zz=U(1.9,3.8)
  box(x,yy,zz,U(.6,1.5),1.04,U(.75,1.45),C(leaf),.09,U(-.18,.18))
  if j%2==0:flowers(x,yy-.55,zz)
 for q in [-1,1]:
  for j in range(14):
   x=q*U(3.2,5.2);yy=U(1.4,7.2)
   box(x,yy,3.65,.142,.138,7.3,leaf[1])
   for v in range(3):
    z=U(3.4,7.12);box(x+q*.12,yy,z,.18,.17,.59,C(leaf),.046,-.65*q)
  for j in range(6):vine(q*U(2.1,4.4),U(-1,5),7.8,random.randint(5,14))
 for j in range(26):
  x=U(-6,6);y=U(3,8);z=U(.36,7.44)
  box(x,y,z,.056,.065,.063,lit,.026)
 for j in range(6):
  box(-3+j*1.3,4.5,9.56+sin(j),2.4,2.3,1.38,C(leaf[1:]),.156)
 if dusk:
  light(3,4,5,1800,(1,.32,.052),3)
 if i in [7,21]:
  bakery();cam((2.38,-14.7,4.11),(0,1,3.15),34)
 elif i in [2,6,15,18]:
  patio();bulbs(0,5.19);bulbs(4,5.82)
  if i==6:
   box(-2,-2,.929,.30,.48,.072,lemon,.034,.06,.65)
   cam((-1.2,-4.66,1.53),(-1.78,-1.78,1.31),34)
  elif i==18:cam((1.55,-9.56,2.06),(0,.2,2.48),34)
  elif i==15:
   for x,t in [(-1.16,'Musala'),(1.16,'Toilet')]:
    box(x,-1.29,3.31,2.09,.14,1.58,navy,.065)
    label(x,-1.38,2.94,t,1.28)
    if x<0:
     box(x,-1.39,3.50,.66,.035,.25,ivory)
     box(x,-1.39,3.69,.4,.031,.4,ivory,.01,.785)
     for q in [-1,1]:box(x+q*.395,-1.39,3.58,.088,.04,.46,ivory)
    else:
     for q in [-1,1]:
      box(x+q*.2,-1.39,3.77,.166,.04,.166,ivory)
      box(x+q*.2,-1.39,3.48,.17,.04,.31,ivory)
      for k in [-1,1]:box(x+q*.2+k*.062,-1.39,3.28,.054,.04,.14,ivory)
   cam((0,-11,4.05),(0,0,3),37)
  else:cam((-.55,-11,4.58),(0,.22,2.53),39)
 elif i in [3,4]:
  bulbs(4,5)
  for q in [-1,1]:
   box(q*2.16,0,2.2,.819,.82,4.4,leaf[0],.09)
   for j in range(32):
    z=U(.25,4.61);x=2.14+U(-.35,.35)
    box(q*x,U(-.45,.15),z,.64,.64,.69,C(leaf),.105,U(-.31,.31))
    if j%5==0:flowers(q*x,-.807,z)
   shrub(3.48*q,.33,0,1.43)
   for j in range(3):chairs(2.37*q,3.4+j*1.84,red if j%2==0 else sky)
  for j in range(-10,11):
   x=.231*j;z=4.3+1.2*(1-(x/2.37)**2)
   box(x,0,z,.813,1.16,1.23,C(leaf),.089,.12*j)
   for k in range(3):box(x+U(-.33,.33),-.58,z+U(-.48,.52),.54,.42,.55,C(leaf),.067,U(-.48,.48))
   if j%3==0:vine(x,-.86,z+.26,random.randint(3,6));flowers(x,-.93,z+.12)
  for j in range(-4,5):box(j*.483,0,.03,.46,1.11,.121,soil)
  box(-2.08,-1.53,1.06,1.47,.12,1.87,blue)
  for q in [-1,1]:
   box(-2.08+.695*q,-1.55,1.09,.07,.13,2.18,blue)
   box(-2.08+.695*q,-1.12,1.03,.07,.11,2.15,blue,.03,0,0,.38)
  label(-2.08,-1.621,1.54,'Kalila',1.12,ivory,True)
  label(-2.08,-1.615,.94,'STEP RIGHT IN',1.29)
  box(-2.09,-1.612,.592,.69,.056,.056,ivory)
  for q in [-1,1]:box(-1.79,-1.61,.59+.065*q,.24,.05,.064,ivory,.015,.65*q)
  if i==3:cam((0,-12.5,3.62),(0,0,2.76),37)
  else:cam((-2.42,-5.81,1.47),(-2.05,-1.51,1.065),42)
 elif i==5:
  for j in range(3):bulbs(j*2,5.28+j*.234)
  for j in range(-5,6):
   x=j*1.01;box(x,3,7.3+.7*sin(j),2.33,2.44,1.39,C(leaf),.16);vine(x,2,7.35,random.randint(5,14))
  cam((.34,-3.68,2.92),(.51,1,5.22),38)
 elif i==8:
  bulbs(3,5.07)
  for q in [-1,1]:box(q*2.38,0,2.62,.241,.31,5.24,wood)
  box(0,0,5.12,5.1,.71,.34,honey)
  for j in [0,1]:
   z=1.02-j*1.03
   box(0,-.18,z,6.73,1.67,.166,honey)
   for q in [-1,0,1]:pastry(q*1.84,0,z+.096,1.48)
  box(0,-.72,-.24,9,1,.466,wood);box(0,-.53,.435,8,.059,.933,dark)
  light(0,-2,3,178,(1,.64,.27),3)
  cam((0,-8.52,2.94),(0,0,2.2),39)
 elif i in [10,11]:
  for j in range(28):box(0,j*.447-3.72,.03,8,.427,.134,wood if j%3 else honey)
  for x in [-3.8,3.8]:
   for y in [-3.55,1.67,6.55]:box(x,y,2.86,.245,.25,5.72,wood)
   box(x,1.6,5.74,.29,11,.27,honey)
  for y in [-3.55,-.94,1.67,4.28,6.55]:box(0,y,5.75,8,.225,.26,wood)
  for j in range(45):
   x=U(-4,4);y=U(-3.3,4);h=U(.61,3.44) if abs(x)>1.42 else U(.62,1.4)
   box(x,y,5.73-h*.5,.038,.041,h,dark)
   if j%3==1:vine(x,y-.037,5.73,int(h*3))
  patio(True);bulbs(-1,5.02)
  if i==10:cam((-1.56,-13.22,3.36),(0,0,2.62),37)
  else:cam((.48,-9.74,3.66),(0,.6,2.99),36)
 elif i==12:
  for j in range(41):box(0,j*.39-6.3,.08,9.4,.377,.212,honey if j%4==0 else wood)
  for q in [-1,1]:
   for j in range(8):
    y=j*2-5.22
    box(q*4.49,y,1.85,.21,.24,3.7,dark)
    bar((q*4.69,y,3.17),(0,y,8.89),.29,dark)
    box(q*2.39,y,6.26,7.56,1.96,.184,wood if j%2 else honey,.03,.883*q)
    if j%2:box(2.305*q,y,.995,2.07,3.68,.164,cream)
    for k in [-1,1]:
     x=q*2.305+k*.804
     box(x,y,.55,.132,.14,.98,dark)
     box(q*2.305+k*1.29,y,.684,.67,1.09,.145,cream)
     box(q*2.305+k*1.59,y,1.049,.12,1.09,.82,cream)
  bulbs(-3,5.48);bulbs(3,5.48);light(0,2,5.7,760,(1,.72,.41),4,(0,3,0))
  cam((0,-15.67,3.15),(0,1,3.56),32)
 elif i==13:
  for j in range(23):box(j*.393-4.12,0,2.77,.375,.36,5.54,iron)
  box(-1.84,-.23,2.84,1.86,.24,2.11,honey)
  for j in range(9):box(-1.84,-.397,2.046+j*.19,1.603,.11,.16,dark)
  box(.69,-.332,2.86,2.1,.37,2.13,red,.138)
  label(.69,-.558,3.18,'PHOTO',1.58,lit);label(.69,-.558,2.62,'BOOTH',1.57,lit)
  box(.69,-.57,2.18,1.33,.043,.07,lit)
  for q in [-1,1]:
   for j in range(6):vine(q*U(1.86,3.05),-1.4,5.66,random.randint(6,22))
   shrub(q*1.44,-1.26,0,1.23)
  for j in range(8):box(U(-3,3),-1,5.5,.95,1.36,.75,C(leaf),.1)
  light(1,-3,3,94,(1,.18,.05),1.7)
  cam((1.57,-8.5,3.64),(.3,-.35,2.93),42)
 elif i==14:
  box(-1.12,-2,1.65,.204,.15,3.3,wood)
  box(-1.12,-2.04,2.614,2.15,.193,1.745,blue,.083)
  label(-1.12,-2.162,2.868,'PICNIC',1.696);label(-1.12,-2.162,2.302,'AREA',1.12)
  for j in range(7):
   for k in range(5):box(.36+j*.51,2+.51*k,.059,.51,.51,.047,red if (j+k)%2 else cream,.01)
  box(1.47,3,.45,1.14,.791,.695,honey)
  for q in [-1,1]:box(1.47+.46*q,3,.932,.068,.12,.56,wood)
  box(1.47,3,1.22,.959,.11,.09,wood)
  bulbs(4,5.3);cam((1,-10.42,3.72),(-.32,-.5,2.45),36)
 elif i==1:
  box(0,0,4,2.15,1.3,16,dark)
  for j in range(9):box(-.91+.223*j,-.67,4,.195,.085,16,wood if j%3 else dark)
  for q in [-1,1]:
   for j in range(8):vine(q*U(1.1,3.45),-.844,U(6.5,9.7),random.randint(9,23))
   shrub(q*1.85,-.45,.16,1.35)
  box(0,-1,1.63,1.074,.76,.87,honey)
  box(0,-1.41,1.65,.39,.116,.401,dark,.056)
  for q in [-1,1]:box(q*.326,-1,2.24,.94,1.024,.156,wood,.061,q*.598)
  b.ops.mesh.primitive_torus_add(major_radius=2.677,minor_radius=.122,major_segments=96,minor_segments=16,location=(0,-.98,5.43),rotation=(pi/2,0,0));b.context.object.data.materials.append(red)
  cam((0,-15,5),(0,0,5),40,10)
 if s.camera is None:return
 s.render.filepath=os.path.abspath('work/blocks/'+args[0]+'/'+str(i)+'.png')
 b.ops.render.render(write_still=True)
for v in args[1:]:shot(int(v))
