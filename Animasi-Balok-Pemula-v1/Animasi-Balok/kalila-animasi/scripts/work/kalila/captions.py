s='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,Trebuchet MS,60,&H00EBF8FF,&H00FFFFFF,&H00171D20,&H60090F12,-1,0,0,0,100,100,0,0,1,4,3,2,45,45,360,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
def ts(t):return f'0:{int(t)//60:02d}:{t%60:05.2f}'
for line in open('work/kalila/sub.txt'):
 a,b,w=line.strip().split(' ',2)
 a,b=float(a),float(b)
 chunks=[(a,b,w)]
 if a==7.22 and w.startswith('Dari depan, kalian bakal disambut gerbang tanaman rambat yang cantik banget.'):chunks=[(a,8.91,'Dari depan, kalian bakal disambut'),(8.91,b,'gerbang tanaman rambat yang cantik banget.')]
 for a,b,w in chunks:
  if len(w)>29 and ' ' in w:
   j=min([i for i,c in enumerate(w) if c==' '],key=lambda i:abs(i-len(w)/2))
   w=w[:j]+r'\N'+w[j+1:]
  if a==89.86 and w=='Kalila Bake & Grounds di Cigadung, Bandung.':w=r"Kalila Bake & Grounds\Ndi Cigadung, Bandung."
  if a>=89.86 or 11.6<a<18 or 30<a<37.5 or 47.55<a<51 or 64.4<a<66.9 or 73.5<a<76.1:w=r'{\an8\pos(540,185)}'+w
  s+=f'Dialogue: 0,{ts(a)},{ts(b)},Main,,0,0,0,,{{\\fad(60,70)}}{w}\n'
open('work/kalila/cap.ass','w').write(s)
