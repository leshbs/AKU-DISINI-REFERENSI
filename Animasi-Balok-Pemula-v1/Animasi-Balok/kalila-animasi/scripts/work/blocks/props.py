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
s.render.film_transparent=True
s.render.resolution_x=1250;s.render.resolution_y=680;s.render.image_settings.color_mode='RGBA';s.cycles.samples=8
light(-4,-4,6,550,(1,.83,.68),4);light(2,2,4,410,(1,.65,.41),3)
box(0,0,-.036,5.7,3.49,.16,sky,.073)
for x in [-2.45,2.45]:
 for y in [-1.34,1.34]:box(x,y,-1,.175,.175,2,navy)
for j,(x,y) in enumerate([(-2.11,-.67),(-1.18,.89),(0,1.07),(1.29,.81),(2.13,-.58)]):
 box(x,y,.095,.69,.69,.073,honey)
 box(x,y,.492,.526,.526,.77,[honey,sage,honey,wood,honey][j],.114)
 box(x,y,.893,.588,.588,.092,cream)
 box(x,y,.963,.444,.444,.113,cream)
 box(x,y-.28,.514,.22,.017,.226,red)
 bar((x,y,.96),(x+.087,y,1.373),.054,red)
box(0,-.52,.13,2.65,1.61,.132,cream,.064)
for x in [-.69,.69]:pastry(x,-.42,.23,1.007)
cam((0,-14,5.76),(0,0,.296),42,6.5)
s.render.filepath=os.path.abspath('work/blocks/table.png')
b.ops.render.render(write_still=True)
