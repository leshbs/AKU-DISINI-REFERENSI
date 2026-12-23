"""Jalankan dari salinan folder scripts di direktori baru."""
import os,sys,shutil,subprocess as sp
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
b=os.environ.get('BLENDER') or shutil.which('blender') or '/Applications/Blender.app/Contents/MacOS/Blender'
if not Path(b).is_file():
 choices=sorted(Path(os.getenv('ProgramFiles','C:/Program Files')).glob('Blender Foundation/Blender */blender.exe'))
 if not choices:sys.exit('Blender belum ditemukan. Atur BLENDER ke lokasi program Blender.')
 b=str(choices[-1])
def run(*args):sp.run(args,check=True)
def render(script,*args):run(b,'-b','--factory-startup','--python-exit-code','1','-P',script,'--',*args)
K=Path('work/kalila')
B=Path('work/blocks')
for d in [K/'ani',B/'plates',B/'test',Path('outputs/Tutorial-Kalila')]:d.mkdir(parents=True,exist_ok=True)
mode=sys.argv[1] if len(sys.argv)>1 else 'latihan'
if mode=='latihan':render('latihan.py')
elif mode=='uji':
 render('work/blocks/world.py','test','7')
 render('work/kalila/act.py','0','test','sip:80')
elif mode=='video':
 if not shutil.which('ffmpeg'):sys.exit('FFmpeg belum ditemukan.')
 render('latihan.py')
 dest=Path('outputs/Tutorial-Kalila')
 frames=dest/'render'
 frames.mkdir(exist_ok=True)
 run(b,'-b','--factory-startup','--disable-autoexec',dest/'Latihan-Kopi.blend','-o',str(frames.resolve()/'Kopi-####'),'-F','PNG','-a')
 run('ffmpeg','-v','error','-y','-f','lavfi','-i','color=c=0xf9e7c5:s=576x1024:r=24','-framerate','12','-start_number','1','-i',frames/'Kopi-%04d.png','-filter_complex','[0:v][1:v]overlay=shortest=1,format=yuv420p','-c:v','libx264','-movflags','+faststart',dest/'Kopi.mp4')
elif mode=='film':
 if not shutil.which('ffmpeg'):sys.exit('FFmpeg belum ditemukan.')
 import numpy,cv2
 if not (K/'VO.wav').is_file():sys.exit('Siapkan work/kalila/VO.wav sesuai durasi 94 detik.')
 render('work/blocks/world.py','plates',*'1 2 3 4 5 6 7 8 10 11 12 13 14 15 18 21'.split())
 render('work/blocks/props.py','final')
 render('work/kalila/act.py','0','final',*'photo:42 back:12 peek:50 look:40 sip:80 side:12 walk:12 chat:40 wave:50'.split())
 for i in range(1,5):render('work/kalila/act.py',str(i),'final','walk:12','chat:40','friends:42')
 run(sys.executable,'work/kalila/sound.py')
 run('ffmpeg','-y','-i',K/'VO.wav','-i',K/'atmos.wav','-filter_complex','amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95',K/'mix.wav')
 run(sys.executable,'work/blocks/movie.py')
else:sys.exit('Pilih latihan, uji, video, atau film.')
