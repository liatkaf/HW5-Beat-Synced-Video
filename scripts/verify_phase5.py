"""Independent checks of both full Phase 5 renders; preserve original checker inputs."""
from pathlib import Path
import sys, json, subprocess, shutil, re, hashlib, time
import numpy as np
from verify_phase4_output import decode_audio
from render_video import ROOT,verify_frames,validate_timing,media_inputs,digest,run

P=ROOT/'work/phase5-evidence'; P.mkdir(exist_ok=True)
base=json.loads((ROOT/'timeline.json').read_text(encoding='utf-8-sig')); new=json.loads((ROOT/'timeline-v2.json').read_text(encoding='utf-8-sig')); alt=json.loads((ROOT/'work/timeline-v2-alternative.json').read_text(encoding='utf-8-sig')); changed=alt['slots'][2]['clip']; alt['slots'][2]['clip']=new['slots'][2]['clip'];assert alt==new and changed!=new['slots'][2]['clip']
beats=json.loads((ROOT/'beats.json').read_text(encoding='utf-8-sig'))['beats'];validate_timing(new,beats);assert len(media_inputs(new))==8
assert [(s['start_frame'],s['end_frame']) for s in base['slots']]==[(s['start_frame'],s['end_frame']) for s in new['slots']]
assert digest(ROOT/'final.mp4')=='7bedc5f169ce6ba494bb9c150f56f00aa6afaf888500998b57019e9dead106cc'
source=decode_audio(ROOT/'song.mp3'); evidence={}
for name in ('final.mp4','final-v2.mp4','work/final-v2-alternative.mp4'):
 path=ROOT/name; prob=verify_frames(path,1273,True);v,a=prob['streams'];run('ffmpeg','-v','error','-xerror','-i',str(path),'-map','0:v:0','-map','0:a:0','-f','null','-'); pcm=decode_audio(path); common=min(len(source),len(pcm)); corr=float(np.corrcoef(source[:common],pcm[:common])[0,1]); assert corr>.98
 stamps=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_frames','-show_entries','frame=best_effort_timestamp_time','-of','json',str(path)]))['frames']; assert len(stamps)==1273; err=max(abs(float(f['best_effort_timestamp_time'])-i/30) for i,f in enumerate(stamps)); assert err<1e-5
 evidence[name]={'sha256':digest(path),'bytes':path.stat().st_size,'decoded_frames':len(stamps),'max_timestamp_error_seconds':err,'video_duration':float(v['duration']),'audio_duration':float(a['duration']),'audio_video_difference_ms':1000*abs(float(v['duration'])-float(a['duration'])),'audio_correlation':corr,'audio_samples':len(pcm),'full_decode':True}
for s in new['slots']:
 frame=(s['start_frame']+s['end_frame'])//2; sec=frame/30
 for name,film in [('before','final.mp4'),('after','final-v2.mp4')]:run('ffmpeg','-v','error','-n','-ss',str(sec),'-i',str(ROOT/film),'-frames:v','1',str(P/f"{name}-{s['scene_id']}.png"))
for i,b in enumerate((ROOT/'lyrics-v2.srt').read_text(encoding='utf-8-sig').strip().split('\n\n'),1):
 times=b.splitlines()[1]; def_time=lambda x:sum(float(a.replace(',','.'))*60**i for i,a in enumerate(reversed(x.split(':')))); a,z=map(def_time,times.split(' --> '));run('ffmpeg','-v','error','-n','-ss',str((a+z)/2),'-i',str(ROOT/'final-v2.mp4'),'-frames:v','1',str(P/f'cue-{i:02}.png'))
for name,film in [('replacement-before','final-v2.mp4'),('replacement-after','work/final-v2-alternative.mp4')]:run('ffmpeg','-v','error','-n','-ss',str((new['slots'][2]['start_frame']+new['slots'][2]['end_frame'])/60),'-i',str(ROOT/film),'-frames:v','1',str(P/(name+'.png')))
for kind,pattern,cols,rows in [('scene','after-S*.png',4,4),('subtitle','cue-*.png',2,5)]:
 files=sorted(P.glob(pattern)); args=sum((['-i',str(f)] for f in files),[]); width=480 if kind=='scene' else 960; height=width*9//16; filters=';'.join(f'[{i}:v]scale={width}:{height}[v{i}]' for i in range(len(files)))+';'+''.join(f'[v{i}]' for i in range(len(files)))+f'xstack=inputs={len(files)}:layout='+'|'.join(f'{i%cols*width}_{i//cols*height}' for i in range(len(files)))+'[out]';run('ffmpeg','-v','error','-n',*args,'-filter_complex',filters,'-map','[out]','-frames:v','1',str(P/(kind+'-sheet.png')))
# Original lecturer checker in a self-contained copy, selecting the improved film by its required filename.
checker=P/'checker';checker.mkdir(exist_ok=True)
for name in ['check_project.py','check_env.py','beats.json','sources.csv','README.md']:shutil.copy2(ROOT/name,checker/name)
for name,target in [('final-v2.mp4','final.mp4'),('timeline-v2.json','timeline.json'),('lyrics-v2.srt','lyrics.srt')]:shutil.copy2(ROOT/name,checker/target)
for match in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',(ROOT/'README.md').read_text(encoding='utf-8-sig')):
 target=checker/match
 if (ROOT/match).is_file():target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/match,target)
for name,cmd in [('checker',[sys.executable,str(checker/'check_project.py')]),('environment',[sys.executable,str(ROOT/'check_env.py')]),('tests',[sys.executable,'-B','-m','unittest','discover','-s','tests','-v'])]:
 result=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8',errors='replace'); (P/(name+'.txt')).write_text(result.stdout+result.stderr,encoding='utf-8');evidence[name+'_exit']=result.returncode
runs=[]
for f in sorted((ROOT/'work').glob('phase5-render-*/result.json')):
 obj=json.loads(f.read_text(encoding='utf-8-sig'));runs.append({'output':obj['output'],'sha256':obj['sha256'],'seconds':obj['seconds']})
evidence.update({'render_runs':runs,'changed_json_field':'slots[2].clip','replacement_source':changed,'all_other_timeline_fields_equal':True,'unchanged_cut_boundaries':True,'max_beat_deviation_frames':max(min(abs(s['start_frame']/30-b) for b in beats)*30 for s in new['slots'][1:]),'stock_sources':8,'render_code_sha256':digest(ROOT/'scripts/render_phase5.py')});(P/'verification.json').write_text(json.dumps(evidence,indent=2),encoding='utf-8'); print(json.dumps(evidence,indent=2))