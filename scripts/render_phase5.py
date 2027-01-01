"""Render the Phase 5 edit from an isolated timeline, retaining Phase 4 inputs."""
import argparse, json, time, tempfile, hashlib
from pathlib import Path
from render_video import (ROOT,FPS,WIDTH,HEIGHT,local_path,normalize,input_args,video_track,run,verify_frames,validate_timing,media_inputs,write_titles,write_rtl_subtitles,final_filters,ass_time,digest)


def slot_render(slot, output):
    frames=slot['end_frame']-slot['start_frame']; duration=frames/FPS
    clip=local_path(slot['clip']); args=input_args(clip,slot.get('clip_in',0)); video_track(clip,duration)
    filters=[]; index=1
    if slot.get('secondary_clip'):
        second=local_path(slot['secondary_clip']); args+=input_args(second,0); index=2
        filters.extend([normalize(0,clip,frames,960,1080,'a',slot['motion'],slot.get('primary_crop')),normalize(1,second,frames,960,1080,'b','pull',slot.get('secondary_crop')),'[a][b]hstack[base]'])
    else: filters.append(normalize(0,clip,frames,1920,1080,'base',slot['motion']))
    current='base'
    for n,layer in enumerate(slot.get('stock_layers',[])+slot.get('storyboard_layers',[])):
        source=local_path(layer['clip']); args+=input_args(source,layer.get('clip_in',0)); x,y,w,h=layer['rect']
        if source.suffix=='.png' and layer.get('crop'):
            cx,cy,cw,ch=layer['crop']; filters.append(f'[{index}:v]crop={cw}:{ch}:{cx}:{cy},scale={w}:{h},setsar=1,format=yuv420p,loop=loop={frames}:size=1:start=0,setpts=N/30/TB[stock{n}]')
        else: filters.append(normalize(index,source,frames,w,h,f'stock{n}','push'))
        first,last=layer.get('visible_frames',[0,frames]); enable=f"enable='between(n,{first},{last-1})'"
        filters.append(f'[{current}]drawbox=x={max(0,x-6)}:y={max(0,y-6)}:w={min(1920,w+12)}:h={min(1080,h+12)}:color=0x20283E:t=fill:{enable}[panel{n}]')
        filters.append(f'[{"panel"+str(n)}][stock{n}]overlay={x}:{y}:shortest=1:{enable}[out{n}]'); current=f'out{n}'; index+=1
    run('ffmpeg','-nostdin','-v','error','-n',*args,'-filter_complex',';'.join(filters),'-map',f'[{current}]','-an','-frames:v',str(frames),'-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p',str(output));verify_frames(output,frames,False)


def accents(timeline,beats,path):
    slots={s['scene_id']:s for s in timeline['slots']}
    lines=[]
    def event(scene,text,x,y,start=0,end=1,size=42,color='&H00C9DAE5&',move=None):
        slot=slots[scene]; a=slot['start_frame']; span=slot['end_frame']-a; f=a+round(start*span); l=a+round(end*span)
        pos=f'\\pos({x},{y})' if move is None else f'\\move({x},{y},{move[0]},{move[1]})'
        lines.append(f'Dialogue: 3,{ass_time(f)},{ass_time(l)},Card,,0,0,0,,{{{pos}\\fs{size}\\1c{color}\\fad(100,100)}}{text}')
    def beat_points(scene):
        s=slots[scene]; return [round(b*30) for b in beats if s['start_frame']<=round(b*30)<s['end_frame']]
    def shape(scene,x,y,w,h,color,start_frame,end_frame):
        lines.append(f'Dialogue: 2,{ass_time(start_frame)},{ass_time(end_frame)},Card,,0,0,0,,{{\\an7\\pos({x},{y})\\bord2\\3c&H003E2820&\\1c{color}\\p1}}m 0 0 l {w} 0 {w} {h} 0 {h}{{\\p0}}')
    event('S01','WEDNESDAY  15:00',1130,735,size=50,color='&H0062AEE4&')
    s=slots['S02']; points=beat_points('S02');
    for i,f in enumerate(points[:8]): shape('S02',1080,848-i*20,480,18,'&H00E5DAC9&',f,s['end_frame'])
    event('S02','ASSIGNMENTS',1120,620,size=38)
    event('S04','UNEXPECTED OUTPUT',1120,740,size=34,color='&H0062AEE4&')
    event('S05','THINKING...',1200,760,size=38)
    event('S07','LIAT  /  LIVNAT',1090,710,size=36)
    event('S08','TYPE  •  TYPE  •  TYPE',1040,820,start=.2,end=.9, size=32,move=(1210,820))
    event('S09','✓  SUCCESS!',1110,435,.1,.95,64,'&H0062AEE4&',move=(1140,400))
    for scene in ('S10','S11'):
        s=slots[scene];points=beat_points(scene)
        for i,f in enumerate(points[:6]):
            frac=(f-s['start_frame'])/(s['end_frame']-s['start_frame']); x=80+i%3*220; y=280+i//3*115
            event(scene,('ASK AGAIN','NEW PROMPT','•••')[i%3],x,y,frac,1,30,'&H00C9DAE5&',move=(x+65,y-45))
    event('S12','⚠  SYSTEM ERROR',1100,670,.05,.95,46,'&H006862DD&')
    event('S14','❄  CURSOR FROZEN',1100,670,.05,.95,40,'&H00F7CB93&')
    s=slots['S15'];
    for i,f in enumerate(beat_points('S15')):
        a=(f-s['start_frame'])/(s['end_frame']-s['start_frame']); b=min(1,a+15/(s['end_frame']-s['start_frame']));event('S15',f'00:{max(1,8-i):02d}',1150,420,a,b,100,'&H006862DD&')
    event('S16','★  ONE TOKEN LEFT  ★',550,740,.08,.50,50,'&H0062AEE4&',move=(620,700))
    event('S16','ENTER  •  ONE MORE PROMPT',510,800,.55,.98,48,'&H0062AEE4&')
    with path.open('a',encoding='utf-8') as stream:stream.write('\n'.join(lines)+'\n')


def main():
    p=argparse.ArgumentParser();p.add_argument('--timeline',required=True,type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args(); start=time.perf_counter(); timeline=json.loads(a.timeline.read_text(encoding='utf-8-sig')); beats=json.loads((ROOT/'beats.json').read_text())['beats'];validate_timing(timeline,beats);media_inputs(timeline)
    assert digest(ROOT/'song.mp3')=='91dcc65a90a20adaefecb7453fe929384674003469700df8658060ea5c1fb656'; out=(ROOT/a.output).resolve(); assert out.is_relative_to(ROOT) and not out.exists(); folder=Path(tempfile.mkdtemp(prefix='phase5-render-',dir=ROOT/'work')); print(folder,flush=True)
    for s in timeline['slots']:
        print(s['scene_id'],flush=True);slot_render(s,folder/f"slot-{s['id']:02d}.mp4")
    concat=folder/'concat.txt';concat.write_text(''.join(f"file slot-{s['id']:02d}.mp4\n" for s in timeline['slots']));base=folder/'base.mp4';run('ffmpeg','-v','error','-n','-f','concat','-safe','1','-i',str(concat),'-i',str(ROOT/'song.mp3'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k',str(base));verify_frames(base,1273,True)
    timeline['meter_display_frames']=[round(beats[0]*30),round(beats[-1]*30)];title=folder/'title.ass';write_titles(timeline,title);accents(timeline,beats,title);rtl=folder/'lyrics-rtl.srt';write_rtl_subtitles(ROOT/'lyrics-v2.srt',rtl);rendered=folder/'movie.mp4';run('ffmpeg','-v','error','-n','-i',str(base),'-vf',final_filters(timeline,title,rtl),'-map','0:v:0','-map','0:a:0','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',str(rendered));report=verify_frames(rendered,1273,True);assert rendered.stat().st_size<95_000_000;rendered.rename(out);(folder/'result.json').write_text(json.dumps({'output':out.name,'sha256':digest(out),'seconds':time.perf_counter()-start,'probe':report},indent=2));print(out,flush=True)
if __name__=='__main__': main()