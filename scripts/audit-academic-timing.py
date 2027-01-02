from pathlib import Path
import json,hashlib,statistics
R=Path('.');W=R/'work/academic-excellence';V=R/'artifacts/final-source-evidence'
t=json.loads(Path('timeline-cinematic.json').read_text(encoding='utf-8'));b=json.loads(Path('beats.json').read_text(encoding='utf-8'))['beats'];slots={s['scene_id']:s for s in t['slots']}
def dev(f):return min(abs(f-x*30) for x in b)
events=[]
def event(scene,label,local,kind):
 f=slots[scene]['start_frame']+local;events.append({'scene':scene,'event':label,'absolute_frame':f,'seconds':f/30,'beat_deviation_frames':dev(f),'within_1_5_frames':dev(f)<=1.5,'kind':kind})
for a in (0,30,45):event('S02','paper stack growth onset',a,'local motion')
for a in (0,26,41):event('S02','paper stack opacity fade scheduled start (clipped at scene start)',a,'local motion')
for a in (14,38,54):event('S02','arrow/ray reveal',a,'local motion')
for a in (15,28,45,61):event('S04','hallucinated object reveal',a,'local motion')
event('S09','digital progress crossfade starts',10,'local motion')
event('S09','digital progress crossfade ends',16,'local motion')
event('S10','prompt-card reveal starts',15,'local motion')
event('S10','prompt-card reveal settles',27,'local motion')
for a in (30,60,90):event('S15','countdown seconds update',a,'local motion; 60 hidden by cutaway')
for s in ('S07','S11','S12','S14','S16'):
 event(s,'whole-scene motion starts',0,'scene boundary')
 event(s,'whole-scene motion ends',slots[s]['duration_frames'],'scene boundary')
event('S01','Wednesday clock label enters at film start',0,'film endpoint')
event('S01','Wednesday clock label exits',125,'title overlay')
for k,f in t['title'].items():
 if k.endswith('_frame'):events.append({'scene':'S01','event':k,'absolute_frame':f,'seconds':f/30,'beat_deviation_frames':dev(f),'within_1_5_frames':dev(f)<=1.5,'kind':'title phase'})
stock=json.loads((V/'source-use.json').read_text())
assert max(max(s['entry_beat_deviation_frames'],s['exit_beat_deviation_frames']) for s in stock)<=.501
d={'scene_boundary_max_frames':max(dev(s['start_frame']) for s in t['slots'][1:]),'stock_boundary_max_frames':max(max(s['entry_beat_deviation_frames'],s['exit_beat_deviation_frames']) for s in stock),'stock_boundaries_checked':16,'average_verse_scene_seconds':statistics.mean(s['duration_seconds'] for s in slots.values() if s['section_proposed']=='Verse'),'average_chorus_scene_seconds':statistics.mean(s['duration_seconds'] for s in slots.values() if s['section_proposed']=='Chorus'),'special_transition':{'scene':'S06','actual_code_frames':5,'timeline_described_frames':6,'start_frame':486,'duration_neutral':True},'events':events}
(V/'timing-audit.json').write_text(json.dumps(d,indent=2),encoding='utf-8')
print('Maximum internal scene and stock placement errors:',d['scene_boundary_max_frames'],d['stock_boundary_max_frames'])
