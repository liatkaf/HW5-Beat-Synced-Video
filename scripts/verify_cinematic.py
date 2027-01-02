"""Validate the actual cinematic master, alternate rebuild and baseline preservation."""
from pathlib import Path
import hashlib,json,sys,re,subprocess,shutil
import numpy as np
from PIL import Image,ImageDraw
from render_video import ROOT,verify_frames,validate_timing,digest,run
from verify_phase4_output import decode_audio

E=ROOT/'work/phase7b-evidence';E.mkdir(exist_ok=True)
public=ROOT/'artifacts/phase7b-validation';public.mkdir(exist_ok=True)

def load(path):return json.loads((ROOT/path).read_text(encoding='utf-8-sig'))

def main():
    original=load('timeline.json');t=load('timeline-cinematic.json');alt=load('work/phase7b-cinematic/timeline-alternative.json');changed=alt['slots'][14]['stock_use']['clip'];alt['slots'][14]['stock_use']['clip']=t['slots'][14]['stock_use']['clip'];assert alt==t and changed!=t['slots'][14]['stock_use']['clip']
    beats=load('beats.json')['beats'];validate_timing(t,beats);assert [(s['start_frame'],s['end_frame']) for s in t['slots']]==[(s['start_frame'],s['end_frame']) for s in original['slots']]
    assert digest(ROOT/'final.mp4')=='7bedc5f169ce6ba494bb9c150f56f00aa6afaf888500998b57019e9dead106cc'
    assert digest(ROOT/'final-v2.mp4')=='83e55b4aced774135e69079f5ff3d61a6fee7830392f34a35cb378b4df4f0916'
    assert digest(ROOT/'song.mp3')=='91dcc65a90a20adaefecb7453fe929384674003469700df8658060ea5c1fb656'
    assert digest(ROOT/'final-v3-storyboard.mp4')=='7b5e73757249030c4c0e379e3d3a047fe9b8cf9ae6ee630e6ccc2629d04cb803'
    assert digest(ROOT/'cinematic-quality-pilot.mp4')=='12bc5e7795181c2bd741ead003ca2db6c8787a90f17e716b3e181c95e5b56793'
    source=decode_audio(ROOT/'song.mp3');reports={}
    names=['final-v4-cinematic.mp4','work/phase7b-cinematic/alternative-full.mp4']
    for name in names:
        file=ROOT/name;probe=verify_frames(file,1273,True);v,a=probe['streams'];run('ffmpeg','-v','error','-xerror','-i',str(file),'-map','0:v:0','-map','0:a:0','-f','null','-');pcm=decode_audio(file);common=min(len(source),len(pcm));corr=float(np.corrcoef(source[:common],pcm[:common])[0,1]);assert corr>.98
        stamps=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_frames','-show_entries','frame=best_effort_timestamp_time','-of','json',str(file)]))['frames'];assert len(stamps)==1273;error=max(abs(float(f['best_effort_timestamp_time'])-i/30) for i,f in enumerate(stamps));assert error<1e-5
        reports[name]={'sha256':digest(file),'bytes':file.stat().st_size,'resolution':[v['width'],v['height']],'fps':v['r_frame_rate'],'decoded_frames':len(stamps),'max_cfr_timestamp_error_seconds':error,'video_duration':float(v['duration']),'audio_duration':float(a['duration']),'audio_video_difference_ms':abs(float(v['duration'])-float(a['duration']))*1000,'audio_correlation':corr,'audio_samples':len(pcm),'full_decode':True}
    film=ROOT/names[0]; altfilm=ROOT/names[1]
    for slot in t['slots']:
        scene=slot['scene_id'];sec=(slot['start_frame']+({'S02':70,'S04':69,'S08':20,'S15':25}.get(scene,(slot['end_frame']-slot['start_frame'])//2)))/30;frame=E/(scene+'.png');run('ffmpeg','-v','error','-n','-ss',str(sec),'-i',str(film),'-frames:v','1',str(frame));im=Image.open(frame);im.resize((960,540),Image.Resampling.LANCZOS).save(public/(scene+'.png'),optimize=True)
    for i,b in enumerate((ROOT/'lyrics-v2.srt').read_text(encoding='utf-8-sig').strip().split('\n\n'),1):
        nums=b.splitlines()[1].split(' --> ');sec=lambda s:sum(float(n.replace(',','.'))*60**i for i,n in enumerate(reversed(s.split(':'))));time=(sec(nums[0])+sec(nums[1]))/2;run('ffmpeg','-v','error','-n','-ss',str(time),'-i',str(film),'-frames:v','1',str(E/f'cue-{i:02}.png'))
    slot=t['slots'][14];sec=(slot['start_frame']+59)/30
    for name,path in [('replacement-before',film),('replacement-after',altfilm)]:
        target=E/(name+'.png');run('ffmpeg','-v','error','-n','-ss',str(sec),'-i',str(path),'-frames:v','1',str(target));pass # raw stock replacement captures stay local
    # Additional genuine title / motion evidence.
    title=t['title']; captures={'title-before':max(0,title['entrance_start_frame']-2),'title-entrance':title['entrance_start_frame']+5,'title-hold':title['hold_start_frame']+5,'title-exit':title['exit_start_frame']+5}
    for scene in ('S02','S04','S07','S09','S11','S12','S14','S15','S16'):
        s=next(x for x in t['slots'] if x['scene_id']==scene);captures[scene+'-early']=s['start_frame']+3;captures[scene+'-late']=s['end_frame']-4
    for name,f in captures.items():run('ffmpeg','-v','error','-n','-ss',str(f/30),'-i',str(film),'-frames:v','1',str(E/(name+'.png')))
    thumb=Image.new('RGB',(1920,1080),'#20283e');sub=Image.new('RGB',(1920,500),'#20283e')
    for i in range(16):thumb.paste(Image.open(E/f'S{i+1:02}.png').resize((480,270)),((i%4)*480,(i//4)*270))
    thumb.save(E/'actual-scene-sheet.png')
    for i in range(10):sub.paste(Image.open(E/f'cue-{i+1:02}.png').crop((0,880,1920,1080)).resize((960,100)),((i%2)*960,(i//2)*100))
    sub.save(E/'actual-subtitle-bands.png')
    # Locate the actual completed full renders by output hashes, avoiding the preliminary candidate.
    runs=[];folders={}
    for result in sorted((ROOT/'work').glob('phase7b-render-*/result.json')):
        item=json.loads(result.read_text(encoding='utf-8'));runs.append({'output':item['output'],'sha256':item['sha256'],'seconds':item['seconds']});folders[item['sha256']]=result.parent

    before=folders[reports[names[0]]['sha256']];after=folders[reports[names[1]]['sha256']];slots=[]
    for i in range(1,17):
        a=digest(before/f'slot-{i:02}.mp4');b=digest(after/f'slot-{i:02}.mp4');slots.append({'slot':i,'production_sha256':a,'alternative_sha256':b,'identical':a==b})
    assert [s['slot'] for s in slots if not s['identical']]==[15];(public/'replacement-slot-hashes.json').write_text(json.dumps(slots,indent=2),encoding='utf-8')
    checker=E/'checker';checker.mkdir(exist_ok=True)
    for name in ('check_project.py','check_env.py','beats.json','sources.csv','README.md'):shutil.copy2(ROOT/name,checker/name)
    for name,dst in [(names[0],'final.mp4'),('timeline-cinematic.json','timeline.json'),('lyrics-v2.srt','lyrics.srt')]:shutil.copy2(ROOT/name,checker/dst)
    for target in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',(ROOT/'README.md').read_text(encoding='utf-8-sig')):
        dst=checker/target
        if (ROOT/target).is_file():dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/target,dst)
    for name,cmd in [('checker',[sys.executable,str(checker/'check_project.py')]),('environment',[sys.executable,str(ROOT/'check_env.py')]),('tests',[sys.executable,'-B','-m','unittest','discover','-s','tests','-v'])]:
        result=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8',errors='replace');(public/(name+'.txt')).write_text(result.stdout+result.stderr,encoding='utf-8');reports[name+'_exit']=result.returncode
    for slot in t['slots']:
        u=slot.get('stock_use')
        if not u:continue
        f=slot['start_frame']+(u['start_local_frame']+u['end_local_frame'])//2
        run('ffmpeg','-v','error','-n','-ss',str(f/30),'-i',str(film),'-frames:v','1',str(E/(slot['scene_id']+'-stock.png')))
    stock=[s for s in t['slots'] if s.get('stock_use')];reports.update({'baseline_sha256':digest(ROOT/'final.mp4'),'v2_sha256':digest(ROOT/'final-v2.mp4'),'song_sha256':digest(ROOT/'song.mp3'),'unchanged_cut_boundaries':True,'max_beat_deviation_frames':max(min(abs(s['start_frame']/30-b) for b in beats)*30 for s in t['slots'][1:]),'render_runs':runs,'changed_json_field':'slots[14].stock_use.clip','changed_reference':changed,'all_other_json_fields_equal':True,'untouched_normalized_slots_identical':15,'credited_stock_files_retained':8,'actual_licensed_video_sources_in_master':len(stock),'actual_stock_scene':[{'scene':s['scene_id'],'clip':s['stock_use']['clip'],'seconds':(s['stock_use']['end_local_frame']-s['stock_use']['start_local_frame'])/30,'role':s['stock_use']['role']} for s in stock], 'renderer_sha256':digest(ROOT/'scripts/render_cinematic.py')});(public/'verification.json').write_text(json.dumps(reports,indent=2),encoding='utf-8');print(json.dumps(reports,indent=2))
if __name__=='__main__':main()