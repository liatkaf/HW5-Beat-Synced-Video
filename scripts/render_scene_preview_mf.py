"""Local Windows Media Foundation H.264/AAC scene-only preview encoder.

FFmpeg remains the final production renderer. This alternative creates an honest
scene-motion preview when the installed FFmpeg executable is sandbox-inaccessible.
It never downloads media, embeds unverified subtitles, or claims licensed footage.
"""
from __future__ import annotations

import argparse
import ctypes as c
import math
import hashlib
import json
from pathlib import Path
import sys
import uuid
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[1]
P=c.c_void_p
U=c.c_uint32
H=c.c_long
I64=c.c_int64
WIDTH,HEIGHT,FPS=1920,1080,30
SONG_HASH="91dcc65a90a20adaefecb7453fe929384674003469700df8658060ea5c1fb656"
MAJOR="48eba18e-f8c9-4687-bf11-0a74c9f96a8f"
SUBTYPE="f7e34c9a-42e8-4714-b74b-cb29d72c35e5"
VIDEO="73646976-0000-0010-8000-00aa00389b71"
AUDIO="73647561-0000-0010-8000-00aa00389b71"
H264="34363248-0000-0010-8000-00aa00389b71"
NV12="3231564e-0000-0010-8000-00aa00389b71"
AAC="00001610-0000-0010-8000-00aa00389b71"
PCM="00000001-0000-0010-8000-00aa00389b71"
SIZE="1652c33d-d6b2-4012-b834-72030849a37d"
RATE="c459a2e8-3d2c-4e44-b132-fee5156c7bb0"
ASPECT="c6376a1e-8d0a-4027-be45-6d9a0ad39bb6"
INTERLACE="e2724bb8-e676-4806-b4b2-a8d6efb44ccd"
BITRATE="20332624-fb0d-4d9e-bd0d-cbf6786c102e"
CHANNELS="37e48bf5-645e-4c5b-89de-ada9e29b696a"
SAMPLE_RATE="5faeeae7-0290-4c31-9e8a-c534f68d9dba"
BITS="f2deb57f-40fa-4764-aa33-ed4f2d1ff669"
AVG_BYTES="1aab75c8-cfef-451c-ab95-ac034b8e1731"
BLOCK="322de230-9eeb-43bd-ab7a-ff412251541d"


def guid(value):
    return (c.c_ubyte*16).from_buffer_copy(uuid.UUID(value).bytes_le)


def check(hr,label):
    if hr<0:raise OSError(f"{label}: HRESULT 0x{hr & 0xffffffff:08x}")


def invoke(obj,index,argtypes,*args,label):
    vtable=c.cast(obj,c.POINTER(c.POINTER(P))).contents
    fn=c.WINFUNCTYPE(H,P,*argtypes)(vtable[index])
    check(fn(obj,*args),label)


def release(obj):
    if obj:
        vtable=c.cast(obj,c.POINTER(c.POINTER(P))).contents
        c.WINFUNCTYPE(U,P)(vtable[2])(obj)


def sg(obj,key,value):
    invoke(obj,24,[P,P],c.byref(guid(key)),c.byref(guid(value)),label="SetGUID")


def su(obj,key,value):
    invoke(obj,21,[P,U],c.byref(guid(key)),value,label="SetUINT32")


def sq(obj,key,a,b):
    invoke(obj,22,[P,c.c_uint64],c.byref(guid(key)),(a<<32)|b,label="SetUINT64")


def gu(obj,key):
    value=U()
    invoke(obj,7,[P,P],c.byref(guid(key)),c.byref(value),label="GetUINT32")
    return value.value


def gq(obj,key):
    value=c.c_uint64()
    invoke(obj,8,[P,P],c.byref(guid(key)),c.byref(value),label="GetUINT64")
    return value.value


class Foundation:
    def __enter__(self):
        self.ole=c.WinDLL("ole32");self.mf=c.WinDLL("mfplat");self.rw=c.WinDLL("mfreadwrite")
        self.ole.CoInitializeEx.argtypes=[P,U];self.ole.CoInitializeEx.restype=H
        self.mf.MFStartup.argtypes=[U,U];self.mf.MFStartup.restype=H
        self.mf.MFCreateMediaType.argtypes=[c.POINTER(P)];self.mf.MFCreateMediaType.restype=H
        self.mf.MFCreateSample.argtypes=[c.POINTER(P)];self.mf.MFCreateSample.restype=H
        self.mf.MFCreateMemoryBuffer.argtypes=[U,c.POINTER(P)];self.mf.MFCreateMemoryBuffer.restype=H
        self.rw.MFCreateSinkWriterFromURL.argtypes=[c.c_wchar_p,P,P,c.POINTER(P)];self.rw.MFCreateSinkWriterFromURL.restype=H
        self.rw.MFCreateSourceReaderFromURL.argtypes=[c.c_wchar_p,P,c.POINTER(P)];self.rw.MFCreateSourceReaderFromURL.restype=H
        check(self.ole.CoInitializeEx(None,0),"CoInitializeEx")
        check(self.mf.MFStartup(0x00020070,0),"MFStartup")
        return self
    def __exit__(self,*_):
        self.mf.MFShutdown();self.ole.CoUninitialize()
    def media(self,major,sub):
        obj=P();check(self.mf.MFCreateMediaType(c.byref(obj)),"Create media type")
        sg(obj,MAJOR,major);sg(obj,SUBTYPE,sub)
        return obj
    def video(self,sub,w,h):
        obj=self.media(VIDEO,sub)
        sq(obj,SIZE,w,h);sq(obj,RATE,FPS,1);sq(obj,ASPECT,1,1);su(obj,INTERLACE,2)
        if sub==H264:su(obj,BITRATE,6000000)
        return obj
    def audio(self,sub):
        obj=self.media(AUDIO,sub)
        su(obj,CHANNELS,2);su(obj,SAMPLE_RATE,48000);su(obj,BITS,16)
        su(obj,AVG_BYTES,192000 if sub==PCM else 24000)
        if sub==PCM:su(obj,BLOCK,4)
        return obj
    def send(self,writer,index,raw,stamp,duration):
        sample,buf,data=P(),P(),P()
        try:
            check(self.mf.MFCreateSample(c.byref(sample)),"Create sample")
            check(self.mf.MFCreateMemoryBuffer(len(raw),c.byref(buf)),"Create buffer")
            invoke(buf,3,[P,P,P],c.byref(data),None,None,label="Lock")
            try:c.memmove(data,raw,len(raw))
            finally:invoke(buf,4,[],label="Unlock")
            invoke(buf,6,[U],len(raw),label="Set current length")
            invoke(sample,42,[P],buf,label="Add buffer")
            invoke(sample,36,[I64],stamp,label="Set sample time")
            invoke(sample,38,[I64],duration,label="Set sample duration")
            invoke(writer,6,[U,P],index,sample,label="Write sample")
        finally:release(buf);release(sample)
    def write(self,path,frames,pcm,w,h):
        writer=P();types=[]
        try:
            check(self.rw.MFCreateSinkWriterFromURL(str(path.resolve()),None,None,c.byref(writer)),"Create MP4 sink writer")
            videoout=self.video(H264,w,h);types.append(videoout)
            videoin=self.video(NV12,w,h);types.append(videoin)
            audioout=self.audio(AAC);types.append(audioout)
            audioin=self.audio(PCM);types.append(audioin)
            vi,ai=U(),U()
            invoke(writer,3,[P,P],videoout,c.byref(vi),label="Add H264 stream")
            invoke(writer,3,[P,P],audioout,c.byref(ai),label="Add AAC stream")
            invoke(writer,4,[U,P,P],vi,videoin,None,label="Set NV12 input")
            invoke(writer,4,[U,P,P],ai,audioin,None,label="Set PCM input")
            invoke(writer,5,[],label="Begin writing")
            count=0
            for i,image in enumerate(frames):
                start=round(i*10000000/FPS);end=round((i+1)*10000000/FPS)
                self.send(writer,vi,nv12(image),start,end-start)
                a0=i*1600;a1=min((i+1)*1600,len(pcm)//4)
                if a1>a0:
                    at0=round(a0*10000000/48000);at1=round(a1*10000000/48000)
                    self.send(writer,ai,pcm[a0*4:a1*4],at0,at1-at0)
                count=i+1
                if count%150==0:print(f"Encoded {count} frames",flush=True)
            invoke(writer,11,[],label="Finalize MP4")
            return count
        finally:
            for obj in types:release(obj)
            release(writer)
    def inspect_video(self,path,w,h,captures=None):
        reader,partial,current=P(),P(),P()
        first_video=U(0xfffffffc);all_streams=U(0xfffffffe)
        try:
            check(self.rw.MFCreateSourceReaderFromURL(str(path.resolve()),None,c.byref(reader)),"Open playable MP4")
            invoke(reader,4,[U,c.c_int],all_streams,0,label="Deselect streams")
            invoke(reader,4,[U,c.c_int],first_video,1,label="Select video")
            partial=self.media(VIDEO,NV12)
            invoke(reader,7,[U,P,P],first_video,None,partial,label="Decode video to NV12")
            invoke(reader,6,[U,P],first_video,c.byref(current),label="Read video format")
            sz=gq(current,SIZE);rate=gq(current,RATE)
            count=0;first=None;last=None
            while True:
                sample,flags,stream,stamp=P(),U(),U(),I64()
                invoke(reader,9,[U,U,P,P,P,P],first_video,0,c.byref(stream),c.byref(flags),c.byref(stamp),c.byref(sample),label="Decode video sample")
                try:
                    if flags.value&1:raise ValueError("Video decode error.")
                    if sample:
                        if captures and count in captures:
                            buffer,data,length=P(),P(),U()
                            try:
                                invoke(sample,41,[P],c.byref(buffer),label="Contiguous decoded video buffer")
                                invoke(buffer,3,[P,P,P],c.byref(data),None,c.byref(length),label="Lock decoded frame")
                                try:raw=c.string_at(data,length.value)
                                finally:invoke(buffer,4,[],label="Unlock decoded frame")
                                decode_nv12(raw,w,h).save(captures[count])
                            finally:release(buffer)
                        count+=1;first=stamp.value if first is None else first;last=stamp.value
                    if flags.value&2:break
                finally:release(sample)
            return {"width":sz>>32,"height":sz&0xffffffff,"fps":f"{rate>>32}/{rate&0xffffffff}","decoded_video_frames":count,
                    "first_frame_timestamp_seconds":first/1e7 if first is not None else None,"last_frame_timestamp_seconds":last/1e7 if last is not None else None}
        finally:release(current);release(partial);release(reader)


def nv12(image):
    # Convert RGB to limited-range BT.601 NV12 using Pillow and vectorized chroma packing.
    y,cb,cr=image.convert("YCbCr").split()
    w,h=image.size
    uv=np.empty((h//2,w),dtype=np.uint8)
    # The decoder uses limited-range YUV. Compress full range luma/chroma accordingly.
    ydata=(np.asarray(y,dtype=np.float32)*(219/255)+16).round().astype(np.uint8)
    cbdata=(np.asarray(cb.resize((w//2,h//2),Image.Resampling.BOX),dtype=np.float32)*(224/255)+16).round().astype(np.uint8)
    crdata=(np.asarray(cr.resize((w//2,h//2),Image.Resampling.BOX),dtype=np.float32)*(224/255)+16).round().astype(np.uint8)
    uv[:,0::2]=cbdata;uv[:,1::2]=crdata
    return ydata.tobytes()+uv.tobytes()


def decode_nv12(raw,w,h):
    # Media Foundation can pad decoded NV12 surfaces to a multiple of 16 rows.
    padded_h=(len(raw)*2)//(w*3)
    if padded_h<h or padded_h>h+32 or padded_h%2 or len(raw)!=w*padded_h*3//2:
        raise ValueError(f"Unexpected NV12 decoded buffer length {len(raw)}")
    values=np.frombuffer(raw,dtype=np.uint8)
    y=values[:w*padded_h].reshape(padded_h,w)[:h,:]
    uv=values[w*padded_h:].reshape(padded_h//2,w)[:h//2,:]
    cb=np.repeat(np.repeat(uv[:,0::2],2,0),2,1)
    cr=np.repeat(np.repeat(uv[:,1::2],2,0),2,1)
    full=[np.clip((y.astype(np.float32)-16)*255/219,0,255).astype(np.uint8)]
    full.extend(np.clip((v.astype(np.float32)-16)*255/224,0,255).astype(np.uint8) for v in (cb,cr))
    return Image.merge("YCbCr",tuple(Image.fromarray(i) for i in full)).convert("RGB")


PALETTE={"navy":"#20283E","cream":"#E5DAC9","amber":"#E4AE62","purple":"#8274B8","red":"#DD6268"}
FONTROOT=Path("C:/Windows/Fonts")
FONTS={}
def font(size,bold=False):
    key=(size,bold)
    if key not in FONTS:FONTS[key]=ImageFont.truetype(str(FONTROOT/("arialbd.ttf" if bold else "arial.ttf")),size)
    return FONTS[key]


def crop_motion(image,w,h,progress,reverse=False):
    aspect=w/h
    basew=min(image.width,image.height*aspect)
    baseh=basew/aspect
    zoom=1+.055*(1-progress if reverse else progress)
    cw,ch=basew/zoom,baseh/zoom
    cx,cy=image.width/2,image.height/2
    return image.transform((w,h),Image.Transform.EXTENT,(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2),Image.Resampling.BICUBIC)


def text_at(draw,xy,text,size=32,color="cream",bold=False,anchor=None):
    draw.text(xy,text,font=font(size,bold),fill=PALETTE.get(color,color),anchor=anchor,
              stroke_width=1,stroke_fill=PALETTE["navy"])


SCREEN_RECTS={"S01":(1120,190,1825,555),"S02":(1040,196,1850,675),"S04":(1020,215,1760,606),
              "S05":(1060,198,1860,670),"S07":(990,187,1850,665),"S10":(1030,196,1860,768),
              "S12":(1040,205,1850,705),"S15":(1040,198,1855,752)}


def ui_preview(draw,scene,progress,phase):
    """Original fictional motion graphics in the pending-stock screen, no claimed footage."""
    if scene not in SCREEN_RECTS:return
    x,y,r,b=SCREEN_RECTS[scene]; w,h=r-x,b-y
    draw.rounded_rectangle((x,y,r,b),radius=22,fill="#171D34",outline=PALETTE["purple"],width=4)
    text_at(draw,(x+26,y+18),"PROMPT LAB",28,"amber",True)
    draw.line((x+26,y+59,r-26,y+59),fill=PALETTE["purple"],width=3)
    cx=(x+r)//2;cy=(y+b)//2+10
    if scene=="S01":
        radius=min(w,h)*.30
        draw.ellipse((cx-radius,cy-radius,cx+radius,cy+radius),outline=PALETTE["amber"],width=6)
        for i in range(12):
            a=2*math.pi*i/12
            draw.line((cx+radius*.85*math.sin(a),cy-radius*.85*math.cos(a),cx+radius*.96*math.sin(a),cy-radius*.96*math.cos(a)),fill=PALETTE["cream"],width=4)
        draw.line((cx,cy,cx+radius*.55,cy),fill=PALETTE["amber"],width=7)
        draw.line((cx,cy,cx,cy-radius*.77),fill=PALETTE["cream"],width=6)
        angle=progress*2*math.pi
        draw.line((cx,cy,cx+radius*.8*math.sin(angle),cy-radius*.8*math.cos(angle)),fill=PALETTE["red"],width=3)
        text_at(draw,(cx,b-45),"WEDNESDAY  15:00",27,"cream",True,anchor="mm")
    elif scene=="S02":
        for j in range(6):
            offset=(j*70+int(progress*260))%int(h-110)
            top=y+80+offset
            if top+45<b-15:
                draw.rounded_rectangle((x+52,top,r-70,top+42),radius=8,fill=PALETTE["purple"] if j%2 else "#39415B")
                text_at(draw,(x+67,top+8),f"ASSIGNMENT  {j+1:02}",22)
    elif scene in ("S04","S10"):
        for j in range(8):
            theta=j*.9+2*math.pi*progress
            px=cx+math.cos(theta)*(w*.32);py=cy+math.sin(theta*1.3)*(h*.24)
            q=22+14*(1+math.sin(theta))
            draw.rounded_rectangle((px-q,py-q,px+q,py+q),radius=7,fill=PALETTE["amber"] if j%2 else PALETTE["purple"])
        text_at(draw,(cx,b-50),"REPLY: VAGUE RESULT" if scene=="S04" else "PROMPT FLOOD",28,"cream",True,anchor="mm")
    elif scene=="S05":
        for j in range(8):
            theta=j*math.pi/4+progress*math.pi*3; rr=min(w,h)*.24
            px=cx+math.cos(theta)*rr;py=cy+math.sin(theta)*rr
            draw.ellipse((px-11,py-11,px+11,py+11),fill=PALETTE["amber"] if j==0 else PALETTE["purple"])
        text_at(draw,(cx,b-48),"THINKING... STILL",30,"cream",True,anchor="mm")
    elif scene=="S07":
        for j,name in enumerate(("LIAT","LIVNAT")):
            top=y+100+j*125;amount=.20+(.6*progress if j else .25*progress)
            text_at(draw,(x+48,top),name,27,"cream",True)
            draw.rounded_rectangle((x+48,top+43,r-48,top+69),radius=10,fill="#39415B")
            draw.rounded_rectangle((x+48,top+43,x+48+(w-96)*amount,top+69),radius=10,fill=PALETTE["amber"])
    elif scene=="S12":
        draw.rounded_rectangle((x+75,cy-60,r-75,cy+65),radius=14,fill="#422A3B",outline=PALETTE["red"],width=5)
        text_at(draw,(cx,cy),"REPLY NOT READY",36,"cream",True,anchor="mm")
        for j in range(4):
            py=b-85+j*13;dx=int(60*math.sin((j+1)*phase))
            draw.line((x+100+dx,py,r-100,py),fill=PALETTE["red"],width=3)
    elif scene=="S15":
        count=max(0,math.ceil((1-progress)*5))
        text_at(draw,(cx,cy-35),f"00:0{count}",90,"red",True,anchor="mm")
        text_at(draw,(cx,cy+45),"DEADLINE APPROACHING",28,"cream",True,anchor="mm")
        draw.rounded_rectangle((x+58,b-64,r-58,b-40),radius=9,fill="#39415B")
        draw.rounded_rectangle((x+58,b-64,x+58+(w-116)*max(.005,1-progress),b-40),radius=9,fill=PALETTE["red"])


def render_frames(timeline):
    scene_dir=ROOT/"work/phase4-scenes"
    images={s["scene_id"]:Image.open(scene_dir/(s["scene_id"]+".png")).convert("RGB") for s in timeline["slots"]}
    transition=timeline["transition"]["center_frame"]
    title=timeline["title"];meter=timeline["token_meter"]["keyframes"]
    beats=json.loads((ROOT/"beats.json").read_text(encoding="utf-8-sig"))["beats"]
    meter_start,meter_end=round(beats[0]*FPS),round(beats[-1]*FPS)
    for slot in timeline["slots"]:
        scene=slot["scene_id"];im=images[scene];span=slot["end_frame"]-slot["start_frame"]
        for local,n in enumerate(range(slot["start_frame"],slot["end_frame"])):
            t=local/max(1,span-1);smooth=t*t*(3-2*t);phase=n/FPS*2*math.pi
            if scene in ("S06","S13"):
                half=im.width//2
                left=crop_motion(im.crop((0,0,half,im.height)),WIDTH//2,HEIGHT,smooth)
                right=crop_motion(im.crop((half,0,im.width,im.height)),WIDTH//2,HEIGHT,smooth,True)
                frame=Image.new("RGB",(WIDTH,HEIGHT));frame.paste(left,(0,0));frame.paste(right,(WIDTH//2,0))
            else:frame=crop_motion(im,WIDTH,HEIGHT,smooth,scene in ("S07","S11","S16"))
            draw=ImageDraw.Draw(frame)
            ui_preview(draw,scene,smooth,phase)
            if scene=="S08":
                for j in range(5):
                    x=int(90+j*120+40*math.sin(phase+j));y=int(755+25*math.cos(phase+j))
                    draw.rounded_rectangle((x,y,x+90,y+45),radius=8,fill=PALETTE["amber"] if j%2 else PALETTE["purple"])
            if scene=="S09":
                draw.rounded_rectangle((1140,294,1410,370),radius=14,fill=PALETTE["navy"],outline=PALETTE["amber"],width=3)
                text_at(draw,(1275,332),"DONE!" if t<.65 else "NEW TASK",32,"amber",True,anchor="mm")
            if scene=="S11":
                for j in range(3):
                    x=int(1050+220*math.sin(phase+j*2.1));y=int(730+68*math.cos(phase+j*2.1))
                    draw.rounded_rectangle((x,y,x+85,y+38),radius=6,fill=PALETTE["cream"],outline=PALETTE["purple"],width=3)
            if scene=="S16":
                alpha=1 if t>.2 else t/.2
                draw.rounded_rectangle((570,770,890,864),radius=18,fill=PALETTE["navy"],outline=PALETTE["amber"],width=5)
                text_at(draw,(730,815),"ENTER  " + chr(8629),46,"amber",True,anchor="mm")
                if t>.24:
                    x=int(1480+230*t);y=int(310-180*t+30*math.sin(t*math.pi))
                    draw.ellipse((x-20,y-20,x+20,y+20),fill=PALETTE["amber"],outline=PALETTE["cream"],width=3)
            if meter_start<=n<meter_end:
                value=max((k for k in meter if k["frame"]<=n),key=lambda a:a["frame"])["level"]
                draw.rounded_rectangle((1515,30,1870,145),radius=14,fill=PALETTE["navy"],outline=PALETTE["purple"],width=3)
                text_at(draw,(1538,46),"STORY TOKENS",25,"cream",True)
                for j in range(5):
                    x=1540+j*61
                    color=PALETTE["red"] if value<=1 and scene!="S16" else PALETTE["amber"]
                    draw.rounded_rectangle((x,92,x+48,124),radius=5,fill=color if j<value else "#4A5067",outline="#8274B8",width=2)
            if title["entrance_start_frame"]<=n<title["exit_end_frame"]:
                if n<title["hold_start_frame"]:x=int(-1050+1120*(n-title["entrance_start_frame"])/(title["hold_start_frame"]-title["entrance_start_frame"]))
                elif n>=title["exit_start_frame"]:x=int(70-1120*(n-title["exit_start_frame"])/(title["exit_end_frame"]-title["exit_start_frame"]))
                else:x=70
                draw.rounded_rectangle((x-12,65,x+850,235),radius=18,fill=PALETTE["navy"],outline=PALETTE["amber"],width=3)
                text_at(draw,(x,89),"JUST ONE MORE PROMPT",55,"cream",True)
                # Pure Hebrew title only. BASIC Pillow does not support bidi shaping here; the supplied
                # literal is exclusively Hebrew letters and spaces, so reverse for visual RTL order.
                text_at(draw,(x+830,159),title["hebrew"][::-1],45,"amber",True,anchor="ra")
            if transition-3<=n<transition+3:
                colors=["#E4AE62"]*3+["#20283E"]*3;weights=[.12,.28,.5,.5,.28,.12]
                k=n-(transition-3);frame=Image.blend(frame,Image.new("RGB",frame.size,colors[k]),weights[k])
                draw=ImageDraw.Draw(frame)
            draw.rounded_rectangle((28,1009,535,1054),radius=10,fill="#20283E")
            text_at(draw,(44,1019),"SCENE-ONLY PREVIEW  |  STOCK FOOTAGE PENDING",21,"cream",True)
            yield frame


def inspect_existing_preview(path, timeline, evidence, count):
    evidence.mkdir(exist_ok=True)
    captures={0:evidence/"title-before.png",26:evidence/"title-entering.png",60:evidence/"title-hold.png",160:evidence/"title-exit.png",
              timeline["transition"]["center_frame"]:evidence/"transition.png",timeline["frame_count"]-20:evidence/"ending.png"}
    for slot in timeline["slots"]:
        frame=(slot["start_frame"]+slot["end_frame"])//2
        captures[frame]=evidence/(slot["scene_id"]+".png")
    with Foundation() as mf:probe=mf.inspect_video(path,WIDTH,HEIGHT,captures)
    assert count==timeline["frame_count"]==probe["decoded_video_frames"]
    report={"method":"Windows Media Foundation H264/AAC; original scene stills with 2.5D camera motion and animated fictional UI, provisional beat cuts","status":"scene-only rough preview; 0 approved stock footage files acquired; no reviewed subtitles",
            "actual_frames_written":count,"video_duration_seconds":count/FPS,"original_song_duration_seconds":42.421,"licensed_video_clip_count":0,
            "output":path.name,**probe}
    (evidence/"preview-verification.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))


def full_preview(verify_only=False):
    timeline=json.loads((ROOT/"timeline-proposal.json").read_text(encoding="utf-8-sig"))
    path=ROOT/"rough-scene-preview-v2.mp4"
    evidence=ROOT/"work/phase4-scene-preview-v2-evidence"
    if verify_only:
        if not path.is_file():raise FileNotFoundError(path)
        inspect_existing_preview(path,timeline,evidence,timeline["frame_count"])
        return
    if path.exists():raise FileExistsError(path)
    for slot in timeline["slots"]:
        if not (ROOT/"work/phase4-scenes"/(slot["scene_id"]+".png")).is_file():
            raise FileNotFoundError(slot["scene_id"])
    evidence.mkdir(exist_ok=False)
    with Foundation() as mf:
        count=mf.write(path,render_frames(timeline),pcm_source(),WIDTH,HEIGHT)
    inspect_existing_preview(path,timeline,evidence,count)


def pcm_source():
    if hashlib.sha256((ROOT/"song.mp3").read_bytes()).hexdigest()!=SONG_HASH:raise ValueError("Approved song hash mismatch.")
    f=ROOT/"work/phase2b/B/decoded.wav"
    with wave.open(str(f),"rb") as stream:
        if (stream.getnchannels(),stream.getsampwidth(),stream.getframerate())!=(2,2,48000):raise ValueError("Unexpected preserved PCM format.")
        return stream.readframes(stream.getnframes())


def smoke():
    work=ROOT/"work"
    path=work/"phase4-mf-smoke.mp4"
    if path.exists():raise FileExistsError(path)
    picture=Image.open(work/"phase4-scenes/S03.png").convert("RGB").resize((640,360))
    with Foundation() as mf:
        count=mf.write(path,(picture for _ in range(30)),pcm_source()[:48000*4],640,360)
        probe=mf.inspect_video(path,640,360)
    print(json.dumps({"actual_frames_written":count,**probe},indent=2))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--smoke",action="store_true")
    parser.add_argument("--verify-existing",action="store_true")
    args=parser.parse_args()
    if args.smoke:smoke()
    else:full_preview(args.verify_existing)
