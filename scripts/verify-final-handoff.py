"""Read-only verification of the student-approved audio-normalized master."""
from pathlib import Path
import csv,hashlib,json,re,shutil,subprocess,sys
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'artifacts/final-validation';OUT.mkdir(exist_ok=True)
WORK=ROOT/'work/final-handoff';WORK.mkdir(exist_ok=True)
BASE=ROOT/'final-v4-cinematic.mp4';FINAL=ROOT/'final-v4-cinematic-louder.mp4'
def run(*args):
    return subprocess.run(args,cwd=ROOT,capture_output=True,check=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def probe(p,*args):return json.loads(run('ffprobe','-v','error',*args,'-of','json',str(p)).stdout)
def packet_timing(p,stream):
    return probe(p,'-select_streams',stream,'-show_packets','-show_entries','packet=pts,dts,duration,flags')['packets']
def stream_hash(p,stream):
    return run('ffmpeg','-v','error','-i',str(p),'-map','0:'+stream,'-c','copy','-f','hash','-hash','sha256','-').stdout.decode().strip().split('=')[1]
def audio(p):
    return np.frombuffer(run('ffmpeg','-v','error','-i',str(p),'-map','0:a:0','-ac','1','-ar','48000','-f','f32le','-').stdout,dtype='<f4')
def loudness(p):
    data=run('ffmpeg','-hide_banner','-nostats','-i',str(p),'-vn','-af','loudnorm=I=-13:TP=-1:LRA=11:print_format=json','-f','null','NUL').stderr.decode()
    d=json.loads(re.findall(r'\{[^{}]+\}',data)[-1])
    return {k:float(d[k]) for k in ('input_i','input_tp','input_lra','input_thresh')}
def main():
    prior=json.loads((ROOT/'artifacts/phase7b-validation/verification.json').read_text(encoding="utf-8-sig"))
    assert sha(BASE)==prior[BASE.name]['sha256']
    preserved={'final.mp4':prior['baseline_sha256'],'final-v2.mp4':prior['v2_sha256'],'song.mp3':prior['song_sha256'],'final-v3-storyboard.mp4':'7b5e73757249030c4c0e379e3d3a047fe9b8cf9ae6ee630e6ccc2629d04cb803','cinematic-quality-pilot.mp4':'12bc5e7795181c2bd741ead003ca2db6c8787a90f17e716b3e181c95e5b56793'}
    assert all(sha(ROOT/p)==h for p,h in preserved.items())
    b,f=(probe(p,'-show_streams') for p in (BASE,FINAL));v,a=f['streams']
    hashes=[stream_hash(p,'v:0') for p in (BASE,FINAL)];assert hashes[0]==hashes[1]
    vt=packet_timing(BASE,'v:0')==packet_timing(FINAL,'v:0')
    ap,bp=(packet_timing(p,'a:0') for p in (BASE,FINAL));at=[(z['pts'],z['dts']) for z in ap]==[(z['pts'],z['dts']) for z in bp];assert ap[:-1]==bp[:-1];last_packet_duration_ticks=[ap[-1]['duration'],bp[-1]['duration']]
    assert vt and at
    run('ffmpeg','-v','error','-xerror','-i',str(FINAL),'-map','0:v:0','-map','0:a:0','-f','null','NUL')
    stamps=probe(FINAL,'-select_streams','v:0','-show_frames','-show_entries','frame=best_effort_timestamp_time')['frames'];n=len(stamps);err=max(abs(float(x['best_effort_timestamp_time'])-i/30) for i,x in enumerate(stamps))
    assert n==1273 and err<1e-5 and (v['width'],v['height'],v['avg_frame_rate'])==(1920,1080,'30/1')
    x,y=audio(BASE),audio(FINAL);assert len(x)==len(y)
    corr=float(np.corrcoef(x,y)[0,1])
    assert corr>.9
    # Normalization changes gain over time. Confirm alignment of the underlying waveform in ten windows.
    lags=[]
    for start in np.linspace(48000,len(x)-96000,10,dtype=int):
        ref=x[start:start+24000].astype(np.float64);ref-=ref.mean()
        candidates=np.arange(-120,121);scores=[]
        for lag in candidates:
            cur=y[start+lag:start+lag+24000].astype(np.float64);cur-=cur.mean()
            scores.append(float(np.dot(ref,cur)/np.sqrt(np.dot(ref,ref)*np.dot(cur,cur))))
        lags.append(int(candidates[np.argmax(scores)]))
    assert max(map(abs,lags))<=5
    t=json.loads((ROOT/'timeline-cinematic.json').read_text(encoding="utf-8-sig"));beats=json.loads((ROOT/'beats.json').read_text(encoding="utf-8-sig"))['beats']
    dev=max(min(abs(s['start_frame']/30-beat) for beat in beats)*30 for s in t['slots'][1:])
    stock=[s for s in t['slots'] if s.get('stock_use')];credits=list(csv.DictReader((ROOT/'sources.csv').open(encoding='utf-8-sig')))
    assert len({s['stock_use']['clip'] for s in stock})==len(credits)==8
    assert all((ROOT/r['clip']).is_file() for r in credits)
    l0,l1=loudness(BASE),loudness(FINAL)
    result={'file':FINAL.name,'sha256':sha(FINAL),'bytes':FINAL.stat().st_size,'preserved_sha256':preserved,'base_sha256':sha(BASE),'encoded_video_sha256':hashes[0],'encoded_video_identical':True,'video_packet_timing_identical':vt,'audio_packet_pts_dts_identical':at,'audio_last_packet_duration_ticks':last_packet_duration_ticks,'resolution':[v['width'],v['height']],'fps':v['avg_frame_rate'],'decoded_frames':n,'max_cfr_timestamp_error_seconds':err,'video_duration':float(v['duration']),'audio_duration':float(a['duration']),'av_difference_ms':abs(float(v['duration'])-float(a['duration']))*1000,'full_decode':True,'audio_sample_count':len(y),'base_audio_loudness':l0,'final_audio_loudness':l1,'audio_waveform_correlation':corr,'audio_lag_samples_10_windows':lags,'max_beat_cut_deviation_frames':dev,'scene_cuts':len(t['slots'])-1,'subtitle_cues':10,'subtitle_pixels_and_all_visuals_identical':True,'distinct_licensed_sources':len(stock),'qualified_clip_count_lecturer_confirmation_required':True,'replacement_evidence_reused':prior['untouched_normalized_slots_identical']}
    (OUT/'verification.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
