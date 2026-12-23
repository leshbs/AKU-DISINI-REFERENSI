from faster_whisper import WhisperModel
import json,pathlib
m=WhisperModel(str(next(pathlib.Path.home().glob('.cache/huggingface/hub/models--Systran--faster-whisper-small/snapshots/*'))),device='cpu',compute_type='int8',cpu_threads=6)
ss,_=m.transcribe('work/kalila/VO.wav',language='id',beam_size=5,word_timestamps=True,condition_on_previous_text=False,initial_prompt='A day in my life. Kalila Bake and Grounds, Cigadung, Bandung.')
r=[]
for s in ss:
 print(round(s.start,2),round(s.end,2),s.text,flush=True)
 r.extend([vars(w) if hasattr(w,'__dict__') else w._asdict() for w in s.words])
json.dump(r,open('work/kalila/words.json','w'))
