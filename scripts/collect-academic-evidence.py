"""Extract exact-length local stock excerpts and evidence from approved existing films."""
from pathlib import Path
import json,csv,hashlib,subprocess,html
from fractions import Fraction
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[1];W=ROOT/'work/academic-excellence';W.mkdir(exist_ok=True);V=ROOT/'artifacts/final-source-evidence';V.mkdir(exist_ok=True)
for p in ('clips','stock-frames','development-frames','source-frames'):(W/p).mkdir(exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(*a):return subprocess.run(a,cwd=ROOT,check=True,capture_output=True)
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def capture(file,frame,path):
    if not path.exists():run('ffmpeg','-v','error','-n','-ss',f'{frame/30:.9f}','-i',str(file),'-frames:v','1',str(path))
def probe(file):
    return json.loads(run('ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(file)).stdout)
def write(p,d):p.write_text(json.dumps(d,indent=2),encoding='utf-8')
baseline=read('artifacts/final-validation/verification.json');film=ROOT/baseline['file'];assert sha(film)==baseline['sha256']
t=read('timeline-cinematic.json');beats=read('beats.json')['beats'];credits={r['clip']:r for r in csv.DictReader((ROOT/'sources.csv').open(encoding='utf-8-sig'))};acquired={r['clip']:r for r in read('artifacts/phase4-validation/acquired-sources.json')}
def deviation(f):return min(abs(f-b*30) for b in beats)
rows=[]
for s in t['slots']:
    u=s.get('stock_use')
    if not u:continue
    source=ROOT/u['clip'];assert sha(source)==acquired[u['clip']]['sha256']
    n=u['end_local_frame']-u['start_local_frame'];start=s['start_frame']+u['start_local_frame'];end=start+n;mid=start+n//2
    src_start=Fraction(str(u['source_offset']));src_end=src_start+Fraction(n,30)
    outfile=W/'clips'/source.name
    # Same seek, fps and crop as render_cinematic.source_clip; only the necessary frames, no audio.
    if not outfile.exists():run('ffmpeg','-v','error','-n','-ss',str(u['source_offset']),'-i',str(source),'-vf','fps=30,scale=960:540:force_original_aspect_ratio=increase,crop=960:540,format=bgr24','-frames:v',str(n),'-an','-c:v','libx264','-crf','0','-pix_fmt','yuv444p',str(outfile))
    p=probe(outfile)['streams'];assert len(p)==1 and int(p[0]['nb_read_frames'])==n and p[0]['avg_frame_rate']=='30/1'
    scene=s['scene_id'];render=W/'stock-frames'/f'{scene}.png';srcframe=W/'source-frames'/f'{scene}.png';capture(film,mid,render);capture(outfile,n//2,srcframe)
    row={**credits[u['clip']],'scene':scene,'source_original_sha256':sha(source),'source_trim_start_seconds':float(src_start),'source_trim_end_exclusive_seconds':float(src_end),'timeline_start_frame':start,'timeline_end_exclusive_frame':end,'timeline_start_seconds':start/30,'timeline_end_exclusive_seconds':end/30,'frames_used':n,'duration_seconds':n/30,'integration':'cutaway' if scene in ('S01','S08','S15') else 'screen composition','narrative_purpose':u['role'],'midpoint_frame':mid,'rendered_frame_sha256':sha(render),'source_excerpt_sha256':sha(outfile),'source_excerpt_decoded_frames':int(p[0]['nb_read_frames']),'source_excerpt_audio_streams':0,'entry_beat_deviation_frames':deviation(start),'exit_beat_deviation_frames':deviation(end),'private_frame':f'stock-frames/{scene}.png','private_source_frame':f'source-frames/{scene}.png'}
    rows.append(row)
assert len(rows)==8
write(V/'source-use.json',rows)
# eight pairs, 4 rows with two rows per pair at smaller size, labels on images
sheet=Image.new('RGB',(1600,960),'#20283e');draw=ImageDraw.Draw(sheet)
for j,r in enumerate(rows):
    x=(j%2)*800;y=(j//2)*240
    for k,key in enumerate(('private_source_frame','private_frame')):
        sheet.paste(Image.open(W/r[key]).convert('RGB').resize((400,225)),(x+k*400,y+15))
    draw.text((x+4,y),r['scene']+' '+r['clip']+' | source / final',fill='white')
sheet.save(W/'stock-contact.png')
# Compare the same scene and same absolute frame through all full films; pilot only contains S03-S07.
pilot=read('work/phase7a-pilot/render-metadata.json');offset=pilot['source_start_frame'];versions=[('V1','final.mp4'),('V2','final-v2.mp4'),('V3','final-v3-storyboard.mp4'),('pilot','cinematic-quality-pilot.mp4'),('V4','final-v4-cinematic.mp4'),('louder',film.name)]
scenes={'S04':-5,'S06':20,'S10':40,'S14':20,'S15':25,'S16':90}
dev=[]
for scene,local in scenes.items():
    slot=next(s for s in t['slots'] if s['scene_id']==scene);f=slot['start_frame']+local if local>=0 else slot['end_frame']+local
    for version,file in versions:
        if version=='pilot' and not offset<=f<pilot['source_end_frame']:continue
        idx=f-offset if version=='pilot' else f;path=W/'development-frames'/f'{scene}-{version}.png';capture(ROOT/file,idx,path)
        dev.append({'scene':scene,'version':version,'source_file':file,'absolute_frame':f,'file_frame':idx,'sha256':sha(path),'private_frame':path.name})
for scene in scenes:
    a=next(r for r in dev if r['scene']==scene and r['version']=='V4');b=next(r for r in dev if r['scene']==scene and r['version']=='louder');assert a['sha256']==b['sha256']
P=ROOT/'artifacts/development-comparison';P.mkdir(exist_ok=True);write(P/'frame-manifest.json',dev)
sheet=Image.new('RGB',(1500,6*160),'#20283e');draw=ImageDraw.Draw(sheet)
for j,scene in enumerate(scenes):
    for k,(version,_) in enumerate(versions):
        x=k*250;y=j*160;name=W/'development-frames'/f'{scene}-{version}.png';draw.text((x+4,y),f'{scene} {version}',fill='white')
        if name.exists():sheet.paste(Image.open(name).convert('RGB').resize((250,141)),(x,y+15))
sheet.save(W/'development-contact.png')
print(f'{len(rows)} exact-duration normalized excerpts; {len(dev)} actual comparative frame captures; approved hash preserved:',sha(film))
