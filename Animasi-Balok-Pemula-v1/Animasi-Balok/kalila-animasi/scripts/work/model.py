import bpy as b, math, os
from math import sin,cos,pi
from mathutils import Vector as V
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
base=os.getcwd()+'/outputs/'
def group(name):
 global col
 col=b.data.collections.new(name);s.collection.children.link(col)
def mat(name,h,r=.45,metal=0,grain=0):
 m=b.data.materials.new(name);m.use_nodes=True
 c=tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
 m.diffuse_color=c;n=m.node_tree.nodes;p=n.get('Principled BSDF');p.inputs['Base Color'].default_value=c;p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=metal
 if grain:
  l=m.node_tree.links.new;tex=n.new('ShaderNodeTexCoord');a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=grain;l(tex.outputs['Object'],a.inputs[0]);d=n.new('ShaderNodeBump');d.inputs['Strength'].default_value=.32;d.inputs['Distance'].default_value=.002 if grain==185 else .009;l(a.outputs[0],d.inputs['Height']);l(d.outputs[0],p.inputs['Normal'])
 return m
skin=mat('Krem','ffcc93');ink=mat('Espreso','321c1b',.29);eye=mat('Iris','281515',.17);white=mat('Gading','fff5df');rose=mat('Lidah','fc8173');dot=mat('Bintik','c36a41')
hair=[mat('Kakao '+str(i),h,.49,0,185) for i,h in enumerate(['351e1c','452721','502e24','3e231e'])]
rim=mat('Bingkai','472721',.24,.5);gold=mat('Emas','ffb533',.29,.58);thread=mat('Benang','d3aa6a')
teal=mat('Denim','195057',.68,0,110);edge=mat('Manset','31656a',.7,0,110);pants=mat('Celana','292534',.7,0,90);fold=mat('Lipat','443d48',.7,0,95);shoe=mat('Kanvas','f3e1c5',.65,0,105);sole=mat('Sol','f5a729')
def obj(o,n,m):
 for c in list(o.users_collection):c.objects.unlink(o)
 col.objects.link(o);o.name=n;o.data.materials.append(m)
 if o.type=='MESH':
  for f in o.data.polygons:f.use_smooth=True
 return o
def box(n,p,d,r,m,ang=0):
 b.ops.mesh.primitive_cube_add(size=1,location=p);o=obj(b.context.object,n,m);o.data.transform(__import__('mathutils').Matrix.Diagonal((*d,1)));o.rotation_euler.y=ang
 a=o.modifiers.new('Radius','BEVEL');a.width=r;a.segments=8;o.modifiers.new('Normal','WEIGHTED_NORMAL');return o
def ball(n,p,d,m):
 b.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=24,location=p);o=obj(b.context.object,n,m);o.scale=d;return o
def line(n,pts,r,m,closed=False):
 c=b.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4;c.use_fill_caps=True
 u=c.splines.new('POLY');u.points.add(len(pts)-1)
 for q,p in zip(u.points,pts):q.co=(*p,1)
 u.use_cyclic_u=closed;return obj(b.data.objects.new(n,c),n,m)
def mesh(n,v,f,m):
 d=b.data.meshes.new(n);d.from_pydata(v,[],f);d.update();return obj(b.data.objects.new(n,d),n,m)
def sweep(n,points,widths,m,normal=(0,-1,0),ratio=.6):
 P=[V((*p,w)) for p,w in zip(points,widths)];P=[P[0]]+P+[P[-1]];path=[]
 for a,h,c,d in zip(P,P[1:],P[2:],P[3:]):
  for j in range(10):
   t=j/10;path.append(.5*(2*h+(-a+c)*t+(2*a-5*h+4*c-d)*t*t+(-a+3*h-3*c+d)*t**3))
 path.append(P[-2]);v=[];f=[];cnt=24
 for j,p in enumerate(path):
  T=(path[min(j+1,len(path)-1)]-path[max(j-1,0)]).xyz.normalized();A=T.cross(V(normal)).normalized();B=A.cross(T);w=max(.002,p.w)
  for k in range(cnt):
   t=k*2*pi/cnt;v.append(p.xyz+w*(A*cos(t)+B*ratio*sin(t)))
   if j:
    i=j*cnt+k;l=j*cnt+(k+1)%cnt;f.append((i-cnt,i,l,l-cnt))
 f.extend([tuple(range(cnt)),tuple(reversed(range(len(v)-cnt,len(v))))]);return mesh(n,v,f,m)
group('01 • Kepala')
box('Kepala',(0,0,3.02),(2,1.56,1.58),.345,skin)
for i in [-1,1]:ball('Telinga',(i*.99,0,2.81),(.13,.12,.16),skin)
group('02 • Ekspresi')
for i in [-1,1]:
 x=.393*i;ball('Mata',(x,-.78,2.95),(.102,.049,.177),eye);ball('Kilau',(x-.029,-.827,3.022),(.027,.012,.035),white)
 sweep('Alis',[(i*a,-.795,z) for a,z in [(.16,3.284),(.28,3.364),(.47,3.384),(.62,3.302)]],[.015,.052,.058,.009],hair[0])
 for a,z in [(.51,2.655),(.612,2.622),(.645,2.688)]:ball('Bintik',(i*a,-.782,z),(.017,.008,.017),dot)
o=ball('Senyum',(0,-.781,2.648),(.167,.028,.159),ink)
for v in o.data.vertices:
 if v.co.z>0:v.co.z*=.08

ball('Lidah',(0,-.801,2.553),(.099,.009,.045),rose)
group('03 • Kacamata')
for i in [-1,1]:
 line('Frame',[(i*.404+.335*cos(t*pi/64),-.91,2.952+.335*sin(t*pi/64)) for t in range(128)],.019,rim,True)
 line('Gagang',[(i*.739,-.91,2.98),(i*.83,-.888,2.98),(i*1.039,-.56,2.98),(i*1.04,.017,2.968),(i*1.036,.15,2.85)],.021,rim)
 ball('Engsel',(i*.805,-.895,2.98),(.028,.023,.025),gold)
line('Jembatan',[(.077*cos(t*pi/32),-.91,2.953+.034*sin(t*pi/32)) for t in range(33)],.019,rim)
glass=mat('Lensa','ffffff')
nd=glass.node_tree.nodes
tr=nd.new('ShaderNodeBsdfTransparent');mix=nd.new('ShaderNodeMixShader');mix.inputs[0].default_value=.003
link=glass.node_tree.links.new
link(tr.outputs[0],mix.inputs[1]);link(nd.get('Principled BSDF').outputs[0],mix.inputs[2]);link(mix.outputs[0],nd.get('Material Output').inputs[0])
for i in [-1,1]:ball('Lensa',(i*.404,-.91,2.952),(.333,.012,.333),glass)
group('04 • Rambut')
box('Dasar rambut',(0,.055,3.724),(2.19,1.81,.58),.285,hair[0])
box('Belakang',(0,.523,3.20),(2.118,.83,1.45),.385,hair[0])
for j in range(15):
 a=-.21+(pi+.42)*j/14
 def polar(t,r,z):return (1.019*r*cos(t),.04+.882*r*sin(t),z)
 for k in range(2):
  z=2.4+.32*abs(cos(a))+.096*sin(j*4)+k*.41
  sweep('Lapisan', [polar(a-.29,.65,3.59+.42*k),polar(a-.21,1,3.36+.365*k),polar(a+.04,1.093+.058*k,z+.25),polar(a+.251,1.11+.165*k,z)],[.045,.285,.211,.003],hair[1+(j+k)%3],(cos(a),sin(a),0),.79)
ball('Mahkota',(0,.01,3.806),(1.06,.843,.319),hair[0])
for j in range(12):
 a=-.09+j*(pi+.18)/11
 sweep('Puncak',[polar(a-.38,.05,4.069),polar(a-.24,.534,4.031),polar(a,.962,3.804),polar(a+.31,1.187,3.46+.081*sin(j*2))],[.038,.223,.251,.002],hair[1+j%3],(cos(a),sin(a),.8),.61)
for i in [-1,1]:
 for j in range(3):
  sweep('Pelipis',[(i*.55,-.32,3.88),(i*.864,-.52,3.66),(i*(.94+j*.058),-.538,3.36+.11*j),(i*(.884+.187*j),-.54,2.856+j*.262)],[.075,.236,.188,.003],hair[3-j],(i*.46,-1,0),.92)
locks=[
[(.47,-.32,3.82),(.12,-.66,3.85),(-.53,-.799,3.68),(-1.19,-.54,3.52)],
[(.16,-.43,3.9),(-.19,-.795,3.686),(-.52,-.86,3.565),(-.89,-.72,3.41)],
[(.13,-.41,3.88),(.52,-.746,3.737),(.771,-.75,3.539),(.804,-.691,3.127)],
[(.01,-.5,3.91),(.428,-.76,3.819),(.804,-.681,3.678),(1.12,-.48,3.767)],
[(.401,-.61,3.866),(.207,-.838,3.788),(-.018,-.903,3.571),(-.081,-.899,3.272)],
[(.29,-.29,3.911),(-.013,-.536,3.977),(-.356,-.601,3.926),(-.714,-.548,4.028)]]
for j,p in enumerate(locks):sweep('Poni',p,[.058,.235,.178,.002],hair[[2,1,1,2,3,1][j]],ratio=.83)
sweep('Jambul',[(.09,0,3.88),(.19,-.06,4.13),(.06,-.136,4.352),(-.193,-.172,4.36),(-.348,-.188,4.211)],[.087,.093,.082,.049,.002],hair[1],ratio=.95)
group('05 • Jaket')
box('Kaos',(0,0,1.77),(1.24,.789,1.123),.131,white)
box('Punggung',(0,.12,1.795),(1.46,.706,1.051),.135,teal)
for i in [-1,1]:
 x=i*.45
 box('Panel',(x,-.136,1.798),(.565,.657,1.061),.089,teal)
 box('Kerah',(i*.267,-.475,2.128),(.198,.113,.364),.039,edge,-i*.5)
 box('Saku',(x,-.478,1.682),(.326,.075,.311),.05,edge)
 box('Tutup',(x,-.525,1.789),(.355,.07,.112),.027,teal)
 ball('Kancing',(x,-.565,1.777),(.033,.018,.033),gold)
 for a in [.2,.69]:line('Jahit',[(i*a,-.454,1.342),(i*a,-.454,2.165)],.006,thread)
 line('Jahit',[(i*.217,-.463,1.347),(i*.66,-.463,1.347)],.006,thread)
 line('Saku',[(x+a,-.517,z) for a,z in [(-.131,1.727),(-.131,1.57),(.131,1.57),(.131,1.727)]],.006,thread)
line('Jahit belakang',[(-.641,.472,2.003),(.641,.472,2.003)],.008,thread)
v=[(.51,-.575,2.038)]+[(.51+(.13 if j%2==0 else .052)*sin(j*pi/4),-.486,2.038+(.147 if j%2==0 else .053)*cos(j*pi/4)) for j in range(8)]
o=mesh('Bintang',v,[(0,(j+1)%8+1,j+1) for j in range(8)],gold)
for f in o.data.polygons:f.use_smooth=False
o.modifiers.new('Tebal','SOLIDIFY').thickness=.016
group('06 • Lengan')
for i in [-1,1]:
 def arm(name,t,w,h,m,r):
  box(name,(i*(.781+.446*t),0,2.05-.895*t),(w,w*1.1,h),r,m,-i*.462)
 arm('Lengan',.235,.547,.798,teal,.145);arm('Gulung',.538,.574,.195,edge,.055);arm('Tangan',.785,.463,.503,skin,.116)
group('07 • Celana dan sepatu')
for i in [-1,1]:
 x=.362*i
 box('Celana',(x,0,.944),(.682,.709,.953),.101,pants)
 box('Lipat',(x,0,.649),(.704,.73,.176),.041,fold)
 box('Sol',(x,-.127,.107),(.699,1.054,.212),.092,sole)
 box('Sepatu',(x,-.124,.324),(.688,1.036,.431),.171,shoe)
 box('Ujung',(x,-.408,.27),(.693,.509,.253),.107,white)
 for j in range(3):
  y=-.545+j*.066
  line('Tali',[(x+a,y,.545+.009*j-.024*abs(a)/.154) for a in [-.154,0,.154]],.025,white)
 for j in range(9):
  box('Alur',(x-.209+j*.052,-.654,.097),(.013,.009,.076),.004,thread)
group('08 • Studio')
box('Lantai',(0,0,-.06),(200,200,.12),.01,mat('Pasir','ebdace'))
def aim(o,z=2.18):o.rotation_euler=(V((0,0,z))-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,p,e,size,c):
 d=b.data.lights.new(name,'AREA');d.energy=e;d.shape='DISK';d.size=size;d.color=c;o=b.data.objects.new(name,d);col.objects.link(o);o.location=p;aim(o)
for a in range(4):
 t=pi/2*a
 o=box('Dinding',(8*cos(t),8*sin(t),5),(0.1,16,11),.03,mat('Latar','f4ddc9'));o.rotation_euler.z=t;o.display_type="WIRE"
light('Key',(-4,-5,7),570,4,(1,.855,.724));light('Fill',(4,-4,4),245,4,(.88,.94,1));light('Rim',(1,3,6),780,3,(1,.777,.561))
s.world=b.data.worlds.new('Studio');s.world.color=(.52,.48,.45)
for j,a in enumerate([0,37,90,180]):
 n=['Depan','Tiga perempat','Samping','Belakang'][j];c=b.data.cameras.new(n);c.type='ORTHO';c.ortho_scale=4.96;o=b.data.objects.new(n,c);col.objects.link(o);o.location=(6*sin(math.radians(a)),-6*cos(math.radians(a)),2.835);aim(o);s.timeline_markers.new(n,frame=j+1).camera=o
 if j==0:s.camera=o
s.frame_end=4;s.frame_set(1);s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=True;s.cycles.max_bounces=4
s.render.resolution_x=900;s.render.resolution_y=1260;s.render.resolution_percentage=100;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  sp=area.spaces.active;sp.region_3d.view_perspective='CAMERA';sp.overlay.show_overlays=False;sp.shading.color_type='MATERIAL';sp.shading.show_cavity=True
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=base+'Maskot-V2.blend')
s.render.resolution_percentage=int(os.getenv('SIZE','32'));s.cycles.samples=int(os.getenv('SAMPLES','3'))
for j in range(1,5):
 s.frame_set(j);s.render.filepath=os.getcwd()+'/work/f%d.png'%j;b.ops.render.render(write_still=True)
