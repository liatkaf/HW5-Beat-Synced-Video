"""Faithful storyboard animation. Direct approved panel pixels, no new generated art."""
from __future__ import annotations
import argparse, copy, hashlib, json, math, subprocess, tempfile, time
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(2)
from render_video import ROOT, FPS, verify_frames, validate_timing, write_rtl_subtitles, ass_time, digest, run

SHEET = ROOT / 'artifacts/phase3-review/storyboard-contact-sheet.png'
X_BOUNDS = [(8,413),(425,831),(842,1249),(1260,1665)]
Y_BOUNDS = [(8,231),(243,465),(477,684),(697,932)]
GRID_Y = [0,235,471,706]
FONT = Path('C:/Windows/Fonts/consolab.ttf')


def restore_panel(path: Path) -> tuple[np.ndarray, dict]:
    """Rebuild the complete approved panel bounds from the matching original sheet.

    The individual file is an exact uniform-cell crop. The nonuniform panel rows
    require a small recovery of original edge pixels; only the badge is inpainted.
    """
    number = int(path.stem.split('-')[-1]); row,col = divmod(number-1,4)
    sheet = cv2.imread(str(SHEET)); panel = cv2.imread(str(path))
    if panel is None or sheet is None: raise ValueError(f'Missing approved panel: {path}')
    h,w = panel.shape[:2]; x,y = col*418,GRID_Y[row]
    if not np.array_equal(sheet[y:y+h,x:x+w],panel): raise ValueError('Individual panel differs from approved sheet')
    sheet[y:y+h,x:x+w] = panel
    x1,x2 = X_BOUNDS[col]; y1,y2 = Y_BOUNDS[row]
    image = sheet[y1:y2,x1:x2].copy()
    mask=np.zeros(image.shape[:2],np.uint8);mask[:29,:46]=255
    image=cv2.inpaint(image,mask,5,cv2.INPAINT_TELEA)
    return cv2.resize(image,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4), {'panel':path.name,'individual_native':[w,h],'recovered_native':[x2-x1,y2-y1],'sheet_bounds':[x1,y1,x2,y2],'badge_repair':[0,0,46,29],'sha256':digest(path)}


def gaussian(x,y,cx,cy,sx,sy):
    return np.exp(-((x-cx)/sx)**2-((y-cy)/sy)**2)


def masked_glow(frame, field, amount, color):
    return np.clip(frame.astype(np.float32)+field[:,:,None]*amount*np.array(color,np.float32),0,255).astype(np.uint8)


def region_warp(frame, x, y, regions, t):
    dx=np.zeros_like(x);dy=np.zeros_like(y)
    for i,(cx,cy,sx,sy,amplitude) in enumerate(regions):
        g=gaussian(x,y,cx,cy,sx,sy); dy+=g*amplitude*math.sin(2*math.pi*t*.75+i*1.1);dx+=g*amplitude*.32*math.sin(2*math.pi*t*.6+i)
    return cv2.remap(frame,(x+dx).astype(np.float32),(y+dy).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)


def paper_layers(image):
    # Polygons trace original paper piles; transparent edges preserve the original illustration.
    h,w=image.shape[:2]; specs=[([(40,145),(145,144),(150,173),(42,181)],174), ([(151,113),(254,112),(260,174),(151,180)],175), ([(266,58),(382,55),(394,176),(266,180)],176)]
    layers=[];all_masks=np.zeros((h,w),np.uint8)
    for points,bottom in specs:
        pts=np.array([(round(px*w/406),round(py*h/223)) for px,py in points],np.int32);m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[pts],255);all_masks=cv2.bitwise_or(all_masks,m);layers.append((m,round(bottom*h/223)))
    bg=cv2.inpaint(image,cv2.dilate(all_masks,np.ones((3,3),np.uint8)),9,cv2.INPAINT_TELEA)
    return bg,layers


def grow_papers(image,bg,layers,progress):
    result=bg.copy();h,w=image.shape[:2]
    for i,(mask,bottom) in enumerate(layers):
        factor=min(1,0.60+progress*.40+(2-i)*.08);matrix=np.array([[1,0,0],[0,factor,bottom*(1-factor)]],np.float32)
        layer=cv2.warpAffine(image,matrix,(w,h),flags=cv2.INTER_CUBIC);alpha=cv2.warpAffine(mask,matrix,(w,h),flags=cv2.INTER_LINEAR).astype(np.float32)/255
        result=np.clip(result*(1-alpha[:,:,None])+layer*alpha[:,:,None],0,255).astype(np.uint8)
    # Preserve the exact source image once growth has finished.
    if progress>=.98:return image.copy()
    return result


def progress_bar(frame, rect, fraction, color):
    x,y,w,h=rect; x1,y1,x2,y2=round(x*frame.shape[1]),round(y*frame.shape[0]),round((x+w)*frame.shape[1]),round((y+h)*frame.shape[0]);
    if x2<=x1 or y2<=y1:return
    # Only the interior is altered. Original rounded border remains intact.
    region=frame[y1:y2,x1:x2]; dark=np.median(region[:,max(0,region.shape[1]-8):],axis=(0,1)).astype(np.uint8);region[:]=dark
    end=round((x2-x1)*fraction);region[:,:end]=np.array(color,np.uint8)


def stock_background(path, frames, width, height):
    args=['ffmpeg','-nostdin','-v','error','-i',str(path),'-vf',f'fps=30,scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},format=bgr24','-frames:v',str(frames),'-f','rawvideo','-pix_fmt','bgr24','-']
    raw=subprocess.check_output(args);a=np.frombuffer(raw,np.uint8).reshape(-1,height,width,3)
    if len(a)!=frames:raise ValueError('Licensed source texture too short')
    return a


def make_frame(image, scene, i, frames, beat_frames, data):
    h,w=image.shape[:2]; x,y=data['grid']; t=i/FPS; q=i/max(1,frames-1); beat_count=sum(f<=i for f in beat_frames); nearest=min([abs(f-i) for f in beat_frames] or [100]); pulse=math.exp(-nearest/4.0); out=image.copy()
    if scene=='S02':
        p=min(1,beat_count/max(1,len(beat_frames)-1));out=grow_papers(image,*data['papers'],p)
        gold=((image[:,:,2]>170)&(image[:,:,1]>120)&(image[:,:,0]<120)).astype(np.float32)*gaussian(x,y,w*.48,h*.43,w*.42,h*.36)
        out=masked_glow(out,gold,20*pulse,[.15,.7,1])
    elif scene=='S04':
        out=region_warp(image,x,y,[(w*.33,h*.57,w*.047,h*.14,4),(w*.47,h*.39,w*.08,h*.1,5),(w*.55,h*.65,w*.05,h*.11,4),(w*.70,h*.47,w*.077,h*.12,3)],t)
    elif scene=='S07':
        progress_bar(out,(.218,.864,.176,.034),min(1,.25+.72*q),[119,181,246]);progress_bar(out,(.682,.864,.175,.034),min(1,.15+.80*q),[119,181,246])
    elif scene=='S09':
        field=gaussian(x,y,w*.50,h*.53,w*.27,h*.38)*((image[:,:,2]>160)&(image[:,:,1]>100)).astype(np.float32);out=masked_glow(image,field,18+28*pulse,[.18,.78,1])
    elif scene in ('S10','S11'):
        positions=[(.20,.23),(.45,.30),(.70,.20),(.77,.63),(.28,.69),(.48,.75)] if scene=='S10' else [(.23,.22),(.78,.17),(.17,.65),(.85,.58),(.75,.87),(.51,.30)]
        out=region_warp(image,x,y,[(w*a,h*b,w*.14,h*.16,4.8 if i<5 else 3) for i,(a,b) in enumerate(positions)],t)
        if scene=='S11':out=masked_glow(out,gaussian(x,y,w*.50,h*.28,w*.075,h*.20),6+5*pulse,[.65,.85,1])
    elif scene=='S12':
        if 'stock' in data:
            # Red-grade actual approved glitch footage as moving screen background.
            # Existing warning, bar and monitor border are protected by a soft luminance mask.
            x1,y1,x2,y2=data['stock_rect']; clip=data['stock'][i];gray=cv2.cvtColor(clip,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
            texture=np.stack([10+20*gray,12+15*gray,28+100*gray],axis=-1);region=out[y1:y2,x1:x2]; base=region.astype(np.float32)
            protect=np.clip((base[:,:,2]-70)/95,0,1);alpha=(1-protect)*.46
            edge=np.minimum.reduce(np.broadcast_arrays(np.arange(x2-x1)[None,:],np.arange(x2-x1)[::-1][None,:],np.arange(y2-y1)[:,None],np.arange(y2-y1)[::-1][:,None]));alpha*=np.clip(edge/12,0,1)
            region[:]=np.clip(base*(1-alpha[:,:,None])+texture*alpha[:,:,None],0,255).astype(np.uint8)
        red=((image[:,:,2]>145)&(image[:,:,2]>image[:,:,1]*1.45)).astype(np.float32)*gaussian(x,y,w*.53,h*.46,w*.30,h*.34);out=masked_glow(out,red,23*pulse,[.25,.45,1]);progress_bar(out,(.318,.653,.407,.051),max(.12,.60-.40*q),[56,75,241])
    elif scene=='S14':
        # Glint the original icy cursor; progressively darken the four original filled red blocks.
        out=masked_glow(out,gaussian(x,y,w*.21,h*.49,w*.13,h*.24),16*pulse,[1,.65,.25]);n=min(4,beat_count)
        for j in range(n):
            cx=w*(.778-.052*j); field=gaussian(x,y,cx,h*.55,w*.021,h*.056);select=((image[:,:,2]>125)&(image[:,:,2]>image[:,:,1]*1.4)).astype(np.float32)*field
            out=np.clip(out*(1-select[:,:,None]*.72),0,255).astype(np.uint8)
    elif scene=='S15':
        # Precisely retain the original colon and first four digits. Animate only
        # the two original seconds glyphs, keeping their seven-segment red style.
        second=max(0,36-int(t))
        if second!=36:
            out=data['countdown_base'].copy()
            glyphs={'0':'abcdef','1':'bc','2':'abdeg','3':'abcdg','4':'bcfg','5':'acdfg','6':'acdefg','7':'abc','8':'abcdefg','9':'abcdfg'}
            segments={'a':((.15,.06),(.85,.06)),'b':((.88,.08),(.80,.47)),'c':((.80,.54),(.72,.92)),'d':((.10,.94),(.70,.94)),'e':((.10,.54),(.03,.92)),'f':((.18,.08),(.11,.47)),'g':((.12,.50),(.79,.50))}
            glow=np.zeros_like(out);x0=round(w*.654);y0=round(h*.112);gw=w*.038;gh=h*.09;step=w*.041
            for j,digit in enumerate(f'{second:02d}'):
                for segment in glyphs[digit]:
                    p1,p2=segments[segment];a1=(round(x0+j*step+p1[0]*gw),round(y0+p1[1]*gh));a2=(round(x0+j*step+p2[0]*gw),round(y0+p2[1]*gh));cv2.line(glow,a1,a2,(65,88,255),max(2,round(h*.009)),cv2.LINE_AA)
            blurred=cv2.GaussianBlur(glow,(0,0),3);out=cv2.addWeighted(out,1,blurred,.34,0);out=cv2.add(out,glow)
        red=((image[:,:,2]>125)&(image[:,:,2]>image[:,:,1]*1.4)).astype(np.float32)*gaussian(x,y,w*.52,h*.16,w*.34,h*.19);out=masked_glow(out,red,14*pulse,[.2,.35,1])
    elif scene=='S16':
        out=region_warp(image,x,y,[(w*.82,h*.85,w*.068,h*.11,2.8)],t)
        field=gaussian(x,y,w*.82,h*.85,w*.12,h*.17);out=masked_glow(out,field,17+35*pulse,[.15,.8,1])
    # Restrained original-art camera move; protect the entire panel by fitting it inside the image area.
    zoom=1+(.025*q if scene in ('S03','S05','S09','S13','S14') else .012*(1-q));matrix=cv2.getRotationMatrix2D((w/2,h/2),0,zoom)
    out=cv2.warpAffine(out,matrix,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    # Full composition contained above a dedicated Hebrew subtitle band.
    cw,ch=960,495;scale=min(cw/w,ch/h);rw,rh=round(w*scale),round(h*scale);art=cv2.resize(out,(rw,rh),interpolation=cv2.INTER_LANCZOS4)
    backdrop=data['backdrop'].copy()
    left,top=(cw-rw)//2,(ch-rh)//2;backdrop[top:top+rh,left:left+rw]=art
    final=np.zeros((540,960,3),np.uint8);final[:495]=backdrop;final[495:]=[42,32,27]
    return final


def render_slot(slot, beats, folder):
    image,record=restore_panel(ROOT/slot['clip']);h,w=image.shape[:2];y,x=np.mgrid[0:h,0:w].astype(np.float32);data={'grid':(x,y)};frames=slot['end_frame']-slot['start_frame'];scene=slot['scene_id'];beat_frames=[round(b*30)-slot['start_frame'] for b in beats if slot['start_frame']<=round(b*30)<slot['end_frame']]
    if scene=='S02':data['papers']=paper_layers(image)
    if scene=='S15':
        mask=np.zeros((h,w),np.uint8);mask[round(h*.101):round(h*.228),round(w*.651):round(w*.747)]=255
        data['countdown_base']=cv2.inpaint(image,mask,7,cv2.INPAINT_TELEA)
    data['backdrop']=(cv2.GaussianBlur(cv2.resize(image,(960,495)),(0,0),20)*.55).astype(np.uint8)
    if slot.get('stock_texture'):
        sx1,sy1,sx2,sy2=round(w*.265),round(h*.18),round(w*.778),round(h*.825);data['stock_rect']=(sx1,sy1,sx2,sy2);data['stock']=stock_background(ROOT/slot['stock_texture']['clip'],frames,sx2-sx1,sy2-sy1)
    file=folder/f"slot-{slot['id']:02d}.mp4";cmd=['ffmpeg','-nostdin','-v','error','-n','-f','rawvideo','-pix_fmt','bgr24','-s','960x540','-r','30','-i','-','-vf','scale=1920:1080:flags=lanczos,setsar=1','-frames:v',str(frames),'-an','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p',str(file)]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,cwd=ROOT)
    try:
        for i in range(frames):proc.stdin.write(make_frame(image,scene,i,frames,beat_frames,data).tobytes())
    finally:proc.stdin.close()
    if proc.wait()!=0:raise RuntimeError(f'Encoding failed {scene}')
    verify_frames(file,frames,False);record.update(scene_id=scene,frames=frames);return record


def title_ass(timeline,path):
    title=timeline['title'];start,hold,exit_start,end=(title[k] for k in ('entrance_start_frame','hold_start_frame','exit_start_frame','exit_end_frame'));header='''[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: Title,Arial,49,&H00E5DAC9,&H00FFFFFF,&H003E2820,&H8020283E,-1,0,0,0,100,100,0,0,1,3,1,7,35,35,15,1\nStyle: Hebrew,Arial,42,&H0062AEE4,&H00FFFFFF,&H003E2820,&H8020283E,-1,0,0,0,100,100,0,0,1,3,1,7,35,35,15,-1\nStyle: Clock,Arial,40,&H0062AEE4,&H00FFFFFF,&H003E2820,&H8020283E,-1,0,0,0,100,100,0,0,1,3,1,8,35,35,15,-1\n\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n''';events=[]
    for style,text,y in [('Title',title['english'],16),('Hebrew',title['hebrew'],72)]:
        events.extend([f'Dialogue: 0,{ass_time(start)},{ass_time(hold)},{style},,0,0,0,,{{\\move(-1000,{y},50,{y})}}{text}',f'Dialogue: 0,{ass_time(hold)},{ass_time(exit_start)},{style},,0,0,0,,{{\\pos(50,{y})}}{text}',f'Dialogue: 0,{ass_time(exit_start)},{ass_time(end)},{style},,0,0,0,,{{\\move(50,{y},-1000,{y})}}{text}'])
    first=timeline['slots'][0];events.append(f'Dialogue: 1,0:00:00.00,{ass_time(first["end_frame"])},Clock,,0,0,0,,{{\\pos(1680,405)}}\u202bיום רביעי · 15:00\u202c');path.write_text(header+'\n'.join(events)+'\n',encoding='utf-8')


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--timeline',type=Path,required=True);parser.add_argument('--output',type=Path,required=True);a=parser.parse_args();start=time.perf_counter();timeline=json.loads(a.timeline.read_text(encoding='utf-8-sig'));beats=json.loads((ROOT/'beats.json').read_text(encoding='utf-8-sig'))['beats'];validate_timing(timeline,beats);assert digest(ROOT/'song.mp3')=='91dcc65a90a20adaefecb7453fe929384674003469700df8658060ea5c1fb656';output=(ROOT/a.output).resolve();assert output.is_relative_to(ROOT) and not output.exists();folder=Path(tempfile.mkdtemp(prefix='phase6-render-',dir=ROOT/'work'));print(folder,flush=True)
    records=[]
    for slot in timeline['slots']:
        print(slot['scene_id'],flush=True);records.append(render_slot(slot,beats,folder))
    concat=folder/'concat.txt';concat.write_text(''.join(f"file slot-{s['id']:02d}.mp4\n" for s in timeline['slots']),encoding='utf-8');base=folder/'base.mp4';run('ffmpeg','-v','error','-n','-f','concat','-safe','1','-i',str(concat),'-i',str(ROOT/'song.mp3'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k',str(base));verify_frames(base,1273,True)
    title=folder/'title.ass';title_ass(timeline,title);rtl=folder/'lyrics-rtl.srt';write_rtl_subtitles(ROOT/'lyrics-v2.srt',rtl)
    center=timeline['transition']['center_frame'];filters=[f"drawbox=x=0:y=0:w=iw:h=ih:t=fill:color={col}:enable='eq(n,{center-3+i})'" for i,col in enumerate(('0xE4AE62@0.08','0xE4AE62@0.16','0xE4AE62@0.28','0x20283E@0.28','0x20283E@0.16','0x20283E@0.08'))];filters+=[f'ass={title.relative_to(ROOT).as_posix()}',f"subtitles={rtl.relative_to(ROOT).as_posix()}:force_style='FontName=Arial,FontSize=19,PrimaryColour=&H00FFFFFF,OutlineColour=&H003E2820,BorderStyle=1,Outline=1,Shadow=0,Alignment=2,MarginV=6,Encoding=-1'"]
    rendered=folder/'movie.mp4';run('ffmpeg','-v','error','-n','-i',str(base),'-vf',','.join(filters),'-map','0:v:0','-map','0:a:0','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',str(rendered));probe=verify_frames(rendered,1273,True);assert rendered.stat().st_size<95_000_000;rendered.rename(output);report={'output':output.name,'sha256':digest(output),'seconds':time.perf_counter()-start,'panel_restoration':records,'probe':probe};(folder/'result.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(output,flush=True)
if __name__=='__main__':main()