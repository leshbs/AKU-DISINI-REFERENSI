import sys,os
sys.argv=['blender','--','0','final']
exec(open('work/kalila/act.py').read().split(" target=root/")[0])
s.frame_start=1;s.frame_end=80;s.render.fps=12
s.render.resolution_x=576;s.render.resolution_y=1024;cam.data.ortho_scale=6.8
s.render.filepath='//render/Kopi-';s.render.image_settings.compression=25
for f in range(80):
 render('sip',f,80)
 for o in [B,H,mouth,cup,*brows,*[t[0] for t in eyes],*[x for sub in limbs for x in sub[1:]]]:
  for attr in ('location','rotation_euler','scale'):o.keyframe_insert(data_path=attr,frame=f+1)
for o in [phone,*fingers]:o.hide_viewport=True;o.hide_render=True
for o,n in [(B,'Tubuh'),(H,'Kepala'),(cup,'Gelas'),(mouth,'Mulut'),(limbs[0][3],'Tangan kanan'),(limbs[1][3],'Tangan kiri')]:o.name=n
for f,n in [(1,'Siap'),(13,'Angkat'),(33,'Minum'),(44,'Turunkan'),(65,'Selesai')]:s.timeline_markers.new(n,frame=f)
s.frame_set(33)
for o in s.objects:o.select_set(False)
b.context.view_layer.objects.active=cup;cup.select_set(True)
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  space=area.spaces.active;space.region_3d.view_perspective='CAMERA';space.overlay.show_overlays=False;space.shading.color_type='MATERIAL'
for m in b.data.materials:
 if m.use_nodes and m.node_tree.nodes.get('Principled BSDF'):m.diffuse_color=m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('outputs/Tutorial-Kalila/Latihan-Kopi.blend'))
