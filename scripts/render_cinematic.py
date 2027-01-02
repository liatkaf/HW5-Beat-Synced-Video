"""Phase 7B full cinematic storyboard film: native artwork, layered acting and licensed footage."""
from __future__ import annotations
import json,math,re,subprocess,sys,time,hashlib
from pathlib import Path
import cv2,numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'work/phase7b-cinematic'; ASSETS=ROOT/'artifacts/phase7b-scenes'; FPS=30
cv2.setNumThreads(2)


def run(*cmd):subprocess.run(cmd,cwd=ROOT,check=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def image(name):
    p=ASSETS/(name+'.png');a=cv2.imread(str(p));assert a is not None and a.shape[:2]==(941,1672);return a

def smooth(q):q=max(0,min(1,q));return q*q*(3-2*q)

def grid(img):
    h,w=img.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32);return x,y

def ellipse(x,y,cx,cy,rx,ry):
    d=((x-cx)/rx)**2+((y-cy)/ry)**2
    return np.clip((1.12-d)/.45,0,1).astype(np.float32)

class ActingPair:
    """Bidirectional dense optical flow between two locally aligned generated acting keyframes.
    The feathered region mask keeps the original surroundings exactly fixed."""
    def __init__(self,base,alternate,regions):
        self.base,self.alternate=base,alternate;self.x,self.y=grid(base);h,w=base.shape[:2]
        self.mask=np.maximum.reduce([ellipse(self.x,self.y,*r) for r in regions])[:,:,None]
        a=cv2.resize(cv2.cvtColor(base,cv2.COLOR_BGR2GRAY),(w//2,h//2));b=cv2.resize(cv2.cvtColor(alternate,cv2.COLOR_BGR2GRAY),(w//2,h//2));dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
        self.ab=cv2.resize(dis.calc(a,b,None),(w,h),interpolation=cv2.INTER_LINEAR)*2;self.ba=cv2.resize(dis.calc(b,a,None),(w,h),interpolation=cv2.INTER_LINEAR)*2
    def warp(self,source,flow,fraction):
        # Invert the interpolated forward deformation iteratively. This aligns
        # pupils and mouth boundaries more accurately than subtracting flow at
        # the destination coordinates only once.
        sx=self.x.copy();sy=self.y.copy()
        for _ in range(3):
            local=cv2.remap(flow,sx,sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            sx=self.x-fraction*local[:,:,0];sy=self.y-fraction*local[:,:,1]
        return cv2.remap(source,sx,sy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    def at(self,t,mask=None,underlay=None):
        t=max(0.,min(1.,t));mask=self.mask if mask is None else mask;underlay=self.base if underlay is None else underlay
        if t<.001:mix=self.base
        elif t>.999:mix=self.alternate
        elif t<.45:mix=self.warp(self.base,self.ab,t)
        elif t>.55:mix=self.warp(self.alternate,self.ba,1-t)
        else:
            a=self.warp(self.base,self.ab,t);b=self.warp(self.alternate,self.ba,1-t);weight=smooth((t-.45)/.10);mix=cv2.addWeighted(a,1-weight,b,weight,0)
        return np.clip(underlay*(1-mask)+mix*mask,0,255).astype(np.uint8)



def object_layers(base,plate):
    # Exact generated foreground object pixels, segmented using their aligned clean plate.
    specs=[('bird',[(472,260),(574,260),(600,411),(658,440),(680,530),(675,670),(490,670),(472,525)]),('rocket',[(697,273),(819,196),(951,188),(945,300),(919,383),(851,443),(807,437),(762,495),(643,501),(633,433),(679,366)]),('pineapple',[(880,348),(1017,361),(1014,662),(813,662),(814,470),(855,439)]),('piano',[(1013,253),(1311,245),(1315,559),(1009,556)])]
    diff=np.max(cv2.absdiff(base,plate),axis=2);layers=[];hsv=cv2.cvtColor(base,cv2.COLOR_BGR2HSV);H,S,V=cv2.split(hsv)
    for name,pts in specs:
        poly=np.zeros(base.shape[:2],np.uint8);cv2.fillPoly(poly,[np.array(pts,np.int32)],255);valid=(diff>23)&(poly>0)
        if name=='bird':valid &= (((H<45)|(H>170))&(S>48)) | (V<98)
        elif name=='pineapple':valid &= (((H<88)|(H>170))&(S>49)) | (V<115)
        elif name=='piano':valid &= (V<152) | (((H<38)|(H>170))&(S>50))
        binary=valid.astype(np.uint8)*255;binary=cv2.morphologyEx(binary,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8));contours,_=cv2.findContours(binary,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);mask=np.zeros_like(binary)
        assert contours, f'No mask for {name}'
        cv2.drawContours(mask,[max(contours,key=cv2.contourArea)],-1,255,-1)
        mask=cv2.bitwise_and(mask,poly);mask=cv2.dilate(mask,np.ones((3,3),np.uint8));alpha=cv2.GaussianBlur(mask.astype(np.float32)/255,(0,0),1.1)
        x,y,w,h=cv2.boundingRect(mask);margin=22;x=max(0,x-margin);y=max(0,y-margin);w=min(base.shape[1]-x,w+2*margin);h=min(base.shape[0]-y,h+2*margin);layers.append((name,base[y:y+h,x:x+w].copy(),alpha[y:y+h,x:x+w].copy(),x,y))
    return layers


def composite_layer(frame,layer,scale,dx,dy,opacity):
    if opacity<=0:return
    _,pixels,alpha,x,y=layer;h,w=alpha.shape;matrix=cv2.getRotationMatrix2D((w/2,h/2),0,scale);matrix[:,2]+=(dx,dy)
    pix=cv2.warpAffine(pixels,matrix,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT);a=cv2.warpAffine(alpha,matrix,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)*opacity;dst=frame[y:y+h,x:x+w];dst[:]=np.clip(dst*(1-a[:,:,None])+pix*a[:,:,None],0,255).astype(np.uint8)


def pulse(frame,field,amount,color):return np.clip(frame.astype(np.float32)+field[:,:,None]*amount*np.array(color,np.float32),0,255).astype(np.uint8)

def progress(frame,start,end,y,frac):
    # The image itself contains original white rounded outlines. Paint only the empty interior.
    right=round(start+(end-start)*frac);mask=np.zeros(frame.shape[:2],np.uint8)
    if right>start+9:
        cv2.line(mask,(start+8,y),(max(start+8,right-8),y),255,25,cv2.LINE_AA);cv2.circle(mask,(start+8,y),12,255,-1,cv2.LINE_AA);cv2.circle(mask,(max(start+8,right-8),y),12,255,-1,cv2.LINE_AA)
        a=mask.astype(np.float32)/255;frame[:]=np.clip(frame*(1-a[:,:,None])+np.array([99,179,245],np.float32)*a[:,:,None],0,255).astype(np.uint8)


def camera(frame,zoom,cx,cy):
    h,w=frame.shape[:2];matrix=cv2.getRotationMatrix2D((cx*w,cy*h),0,zoom);return cv2.warpAffine(frame,matrix,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)


from render_video import verify_frames,validate_timing,write_rtl_subtitles,ass_time


def source_clip(item,w,h):
    n=item['end_local_frame']-item['start_local_frame'];cmd=['ffmpeg','-nostdin','-v','error','-ss',str(item['source_offset']),'-i',str(ROOT/item['clip']),'-vf',f'fps=30,scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},format=bgr24','-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'];data=np.frombuffer(subprocess.check_output(cmd),np.uint8).reshape(-1,h,w,3);assert len(data)==n;return data


def perspective_screen(frame,clip,quad,weight=1):
    h,w=frame.shape[:2];a,b=clip.shape[:2];target=np.array(quad,np.float32);matrix=cv2.getPerspectiveTransform(np.array([[0,0],[b-1,0],[b-1,a-1],[0,a-1]],np.float32),target);tex=cv2.warpPerspective(clip,matrix,(w,h));mask=np.zeros((h,w),np.uint8);cv2.fillConvexPoly(mask,target.astype(np.int32),255);alpha=cv2.GaussianBlur(mask.astype(np.float32)/255,(0,0),1)*weight;return np.clip(frame*(1-alpha[:,:,None])+tex*alpha[:,:,None],0,255).astype(np.uint8)


def tint(clip,mode):
    img=clip.astype(np.float32)
    if mode=='warm':img=img*np.array([.76,.96,1.13])+np.array([4,9,10])
    elif mode=='red':
        g=cv2.cvtColor(clip,cv2.COLOR_BGR2GRAY).astype(np.float32);img=np.stack([12+g*.16,8+g*.20,30+g*.70],axis=-1)
    elif mode=='blue':
        g=cv2.cvtColor(clip,cv2.COLOR_BGR2GRAY).astype(np.float32);img=np.stack([26+g*.86,13+g*.52,10+g*.30],axis=-1)
    elif mode=='purple':
        g=cv2.cvtColor(clip,cv2.COLOR_BGR2GRAY).astype(np.float32);img=np.stack([34+g*.75,15+g*.34,24+g*.62],axis=-1)
    return np.clip(img,0,255).astype(np.uint8)


def texture(frame,clip,rect,mask_strength,mode):
    x1,y1,x2,y2=rect;roi=frame[y1:y2,x1:x2];tex=cv2.resize(tint(clip,mode),(x2-x1,y2-y1));base=roi.astype(np.float32);mx=np.max(base,axis=2);mn=np.min(base,axis=2);# protect original luminous cursor, blocks and red warning
    protect=np.clip((mx-75)/105,0,1);alpha=(1-protect)*mask_strength;edge=np.minimum.reduce(np.broadcast_arrays(np.arange(x2-x1)[None,:],np.arange(x2-x1)[::-1][None,:],np.arange(y2-y1)[:,None],np.arange(y2-y1)[::-1][:,None]));alpha*=np.clip(edge/20,0,1);roi[:]=np.clip(base*(1-alpha[:,:,None])+tex*alpha[:,:,None],0,255).astype(np.uint8);return frame


def motion_warp(frame,x,y,regions,phase):
    dx=np.zeros_like(x);dy=np.zeros_like(y)
    for j,(cx,cy,rx,ry,amp) in enumerate(regions):
        g=np.exp(-((x-cx)/rx)**2-((y-cy)/ry)**2);dy+=g*amp*math.sin(phase+j*1.3);dx+=g*amp*.35*math.cos(phase+j)
    return cv2.remap(frame,x+dx,y+dy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)


def layer_from_diff(base,plate,name,poly):
    mask=np.zeros(base.shape[:2],np.uint8);cv2.fillPoly(mask,[np.array(poly,np.int32)],255);diff=np.max(cv2.absdiff(base,plate),axis=2);binary=((diff>24)&(mask>0)).astype(np.uint8)*255;binary=cv2.morphologyEx(binary,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));contours,_=cv2.findContours(binary,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);out=np.zeros_like(binary);cv2.drawContours(out,[max(contours,key=cv2.contourArea)],-1,255,-1);out=cv2.bitwise_and(out,mask);a=cv2.GaussianBlur(out.astype(np.float32)/255,(0,0),1.5);x,y,w,h=cv2.boundingRect(out);margin=20;x=max(0,x-margin);y=max(0,y-margin);w=min(base.shape[1]-x,w+2*margin);h=min(base.shape[0]-y,h+2*margin);return(name,base[y:y+h,x:x+w].copy(),a[y:y+h,x:x+w].copy(),x,y)


def grow(frame,layer,factor,opacity=1):
    name,pix,a,x,y=layer;h,w=a.shape;M=np.array([[1,0,0],[0,factor,h*(1-factor)]],np.float32);img=cv2.warpAffine(pix,M,(w,h),flags=cv2.INTER_CUBIC);alpha=cv2.warpAffine(a,M,(w,h),flags=cv2.INTER_LINEAR)*opacity;dst=frame[y:y+h,x:x+w];dst[:]=np.clip(dst*(1-alpha[:,:,None])+img*alpha[:,:,None],0,255).astype(np.uint8)


def countdown(base,i):
    # Keep original first digits and sign; replace only seconds with matched seven-segment glyphs.
    if i<30:return base
    frame=base.copy();h,w=frame.shape[:2];mask=np.zeros((h,w),np.uint8);mask[75:184,1025:1175]=255;frame=cv2.inpaint(frame,mask,9,cv2.INPAINT_TELEA);digit=f'{36-int(i/30):02d}';glyphs={'0':'abcdef','1':'bc','2':'abdeg','3':'abcdg','4':'bcfg','5':'acdfg','6':'acdefg','7':'abc','8':'abcdefg','9':'abcdfg'};seg={'a':((.15,.06),(.85,.06)),'b':((.88,.08),(.80,.47)),'c':((.80,.54),(.72,.92)),'d':((.10,.94),(.70,.94)),'e':((.10,.54),(.03,.92)),'f':((.18,.08),(.11,.47)),'g':((.12,.50),(.79,.50))};glow=np.zeros_like(frame)
    for j,d in enumerate(digit):
        for n in glyphs[d]:
            a,b=seg[n];p1=(round(1030+j*69+a[0]*65),round(81+a[1]*94));p2=(round(1030+j*69+b[0]*65),round(81+b[1]*94));cv2.line(glow,p1,p2,(50,68,255),12,cv2.LINE_AA)
    return cv2.add(cv2.addWeighted(frame,1,cv2.GaussianBlur(glow,(0,0),5),.3,0),glow)


def render_slot(s,beats,folder,previous):
    scene=s['scene_id'];base=cv2.imread(str(ROOT/s['clip']));assert base.shape[:2]==(941,1672);x,y=grid(base);h,w=base.shape[:2];n=s['end_frame']-s['start_frame'];bf=[round(b*30)-s['start_frame'] for b in beats if s['start_frame']<=round(b*30)<s['end_frame']];light=np.exp(-((x-w*.5)/(w*.42))**2-((y-h*.65)/(h*.47))**2).astype(np.float32);acting=None;plate=None;layers=[]
    specs={'S01':('S01-glance',[(.37*w,.33*h,.12*w,.17*h),(.68*w,.35*h,.10*w,.17*h)]),'S03':('S03-whisper',[(.438*w,.48*h,.075*w,.075*h),(.694*w,.50*h,.065*w,.075*h)]),'S05':('S05-anticipation',[(.385*w,.34*h,.145*w,.28*h),(.735*w,.36*h,.145*w,.28*h)]),'S06':('S06-typing',[(.665*w,.842*h,.14*w,.11*h)]),'S08':('S08-writing',[(.25*w,.76*h,.15*w,.14*h),(.77*w,.76*h,.13*w,.14*h)]),'S13':('S13-reaction',[(.36*w,.43*h,.15*w,.24*h),(.78*w,.43*h,.15*w,.24*h)]),'S15':('S15-typing',[(.30*w,.83*h,.18*w,.10*h),(.71*w,.83*h,.17*w,.10*h)]),'S16':('S16-smile',[(.33*w,.29*h,.15*w,.25*h),(.73*w,.29*h,.15*w,.25*h)])}
    if scene in specs:ref,regions=specs[scene];acting=ActingPair(base,image(ref),regions)
    if scene=='S03':gaze_mask=np.maximum(ellipse(x,y,.619*w,.378*h,.07*w,.082*h),ellipse(x,y,.72*w,.326*h,.07*w,.082*h))[:,:,None]
    if scene=='S04':plate=image('S04-clean-plate');layers=object_layers(base,plate)
    if scene=='S02':
        plate=image('S02-clean');polys=[('small',[(185,545),(600,545),(605,675),(185,679)]),('middle',[(635,420),(1070,420),(1070,675),(635,680)]),('large',[(1075,198),(1590,198),(1590,677),(1075,680)]),('arrow1',[(447,415),(647,415),(647,544),(447,544)]),('arrow2',[(817,285),(1071,285),(1071,424),(817,424)]),('rays',[(1300,48),(1540,48),(1540,200),(1300,200)])];layers=[layer_from_diff(base,plate,name,poly) for name,poly in polys]
    if scene=='S10':plate=image('S10-clean')
    stock=s.get('stock_use');data=None
    if stock:data=source_clip(stock,960,540)
    file=folder/f"slot-{s['id']:02}.mp4";cmd=['ffmpeg','-nostdin','-v','error','-n','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','30','-i','-','-vf','scale=1920:1080:flags=lanczos,setsar=1','-frames:v',str(n),'-an','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p',str(file)];proc=subprocess.Popen(cmd,cwd=ROOT,stdin=subprocess.PIPE)
    for i in range(n):
        q=i/max(1,n-1);near=min([abs(b-i) for b in bf] or [100]);beatpulse=math.exp(-near/5.0);frame=base.copy();clip=None
        if stock and stock['start_local_frame']<=i<stock['end_local_frame']:clip=data[i-stock['start_local_frame']]
        if scene=='S01':
            frame=acting.at(smooth((q-.1)/.42));frame=camera(frame,1+.025*smooth(q),.52,.45)
            if clip is not None:frame=cv2.resize(tint(clip,'warm'),(w,h),interpolation=cv2.INTER_CUBIC)
        elif scene=='S02':
            frame=plate.copy();reveal=[0,30,45];
            for j,layer in enumerate(layers[:3]):grow(frame,layer,.35+.65*smooth((i-reveal[j])/15),smooth((i-reveal[j]+4)/7))
            for j,layer in enumerate(layers[3:]):composite_layer(frame,layer,1,0,0,smooth((i-[14,38,54][j])/9))
            settle=smooth((i-65)/10);frame=cv2.addWeighted(frame,1-settle,base,settle,0);frame=camera(frame,1+.021*q,.52,.48)
        elif scene=='S03':
            phase=.12+.73*(.5-.5*math.cos(i*.19));frame=acting.at(phase);gaze=smooth((q-.73)/.27);frame=acting.at(gaze,gaze_mask,frame);frame=camera(frame,1+.035*smooth(q),.54,.43)
        elif scene=='S04':
            frame=plate.copy();reveal=[15,28,45,61]
            if clip is not None:frame=perspective_screen(frame,tint(clip,'purple'),[(398,150),(1308,150),(1337,700),(361,700)],1-.2*smooth(i/15))
            for j,l in enumerate(layers):
                e=i-reveal[j];opacity=smooth(e/5);scale=.92+.08*smooth(e/9);dx=3*math.sin(i*.16+j);dy=7*math.sin(i*.15+j*1.4)*(1-smooth((i-65)/8));composite_layer(frame,l,scale,dx,dy,opacity)
            settle=smooth((i-66)/7);frame=cv2.addWeighted(frame,1-settle,base,settle,0);frame=camera(frame,1+.034*smooth(q),.50,.49)
        elif scene=='S05':
            frame=acting.at(1-smooth(i/13));frame=pulse(frame,light,5+12*beatpulse,[1,.5,.12]);frame=camera(frame,1+.042*(1-smooth(i/22)),.50,.45)
        elif scene=='S06':
            frame=acting.at(.5-.5*math.cos(2*math.pi*i/8));frame=camera(frame,1+.017*smooth(q),.55,.49)
            if i<5 and previous is not None:
                threshold=-.20+1.38*smooth((i+1)/5);coord=(x/w+.25*y/h)/1.25;a=np.clip((threshold-coord)/.035+.5,0,1)[:,:,None];frame=np.clip(previous*(1-a)+frame*a,0,255).astype(np.uint8)
        elif scene=='S07':
            progress(frame,353,679,798,.2+.78*smooth(q));progress(frame,1084,1408,798,.08+.89*smooth(q));frame=pulse(frame,light,4*beatpulse,[.75,.3,.04]);frame=camera(frame,1+.022*(1-smooth(q)),.5,.52)
        elif scene=='S08':
            frame=acting.at(.5-.5*math.cos(i*.7));frame=camera(frame,1+.019*q,.52,.6)
            if clip is not None:frame=cv2.resize(tint(clip,'warm'),(w,h),interpolation=cv2.INTER_CUBIC)
        elif scene=='S09':
            if clip is not None:frame=perspective_screen(base,tint(clip,'warm'),[(469,196),(1203,196),(1216,678),(451,678)],1-smooth((i-10)/6))
            else:
                gold=ellipse(x,y,.51*w,.48*h,.28*w,.32*h);frame=pulse(frame,gold,10+17*beatpulse,[.15,.66,1]);frame=camera(frame,1+.026*smooth(q),.5,.48)
        elif scene=='S10':
            if clip is not None:frame=perspective_screen(plate,tint(clip,'purple'),[(575,307),(1100,307),(1100,641),(575,641)],1);reveal=smooth((i-15)/12);frame=cv2.addWeighted(frame,1-reveal,base,reveal,0)
            else:frame=motion_warp(base,x,y,[(.36*w,.2*h,.13*w,.12*h,8),(.63*w,.2*h,.13*w,.12*h,7),(.7*w,.53*h,.15*w,.14*h,9),(.28*w,.54*h,.14*w,.14*h,7)],i*.17);frame=camera(frame,1+.021*q,.51,.48)
        elif scene=='S11':
            frame=motion_warp(base,x,y,[(.50*w,.23*h,.07*w,.20*h,12),(.25*w,.23*h,.12*w,.13*h,7),(.76*w,.18*h,.12*w,.13*h,8),(.2*w,.58*h,.14*w,.17*h,7),(.82*w,.60*h,.14*w,.13*h,8)],i*.18);frame=camera(frame,1+.016*(1-q),.50,.55)
        elif scene=='S12':
            if clip is not None:frame=texture(frame,clip,(443,166,1224,662),.56,'red')
            red=((base[:,:,2]>145)&(base[:,:,2]>base[:,:,1]*1.45)).astype(np.float32)*ellipse(x,y,.50*w,.47*h,.33*w,.30*h);frame=pulse(frame,red,22*beatpulse,[.22,.35,1]);# fill the original warning bar in red
            # actual original bar geometry is configured below after visual audit
            x1,x2,cy=558,1118,516;length=round((x2-x1)*max(.05,.78*(1-q)));cv2.line(frame,(x1,cy),(x1+length,cy),(45,38,223),18,cv2.LINE_AA)
        elif scene=='S13':frame=acting.at(.68*(1-smooth(q)));frame=camera(frame,1+.031*q,.50,.45)
        elif scene=='S14':
            if clip is not None:frame=texture(frame,clip,(95,100,1655,808),.65,'blue')
            frame=pulse(frame,ellipse(x,y,.23*w,.57*h,.18*w,.30*h),18*beatpulse,[1,.60,.15]);count=min(3,sum(b<=i for b in bf))
            for j in range(count):
                cx=1270-j*86;g=ellipse(x,y,cx,480,40,46);red=((base[:,:,2]>125)&(base[:,:,2]>base[:,:,1]*1.4)).astype(np.float32)*g;frame=np.clip(frame*(1-red[:,:,None]*.72),0,255).astype(np.uint8)
        elif scene=='S15':
            frame=acting.at(.5-.5*math.cos(i*.7));frame=countdown(frame,i);frame=camera(frame,1+.025*q,.5,.45)
            if clip is not None:frame=cv2.resize(tint(clip,'red'),(w,h),interpolation=cv2.INTER_CUBIC)
        elif scene=='S16':
            frame=acting.at(smooth((q-.12)/.40));g=ellipse(x,y,.73*w,.81*h,.105*w,.12*h);frame=pulse(frame,g,16+30*beatpulse,[.12,.72,1]);frame=camera(frame,1+.035*(1-smooth(q)),.50,.49)
        proc.stdin.write(frame.tobytes())
        if stock and i==((stock['start_local_frame']+stock['end_local_frame'])//2):cv2.imwrite(str(folder/f'{scene}-stock-evidence.png'),frame)
        if i==n-1:previous=frame.copy()
    proc.stdin.close();assert proc.wait()==0;verify_frames(file,n,False);return previous


def title_ass(t,path):
    v=t['title'];start,hold,exit_start,end=(v[k] for k in ('entrance_start_frame','hold_start_frame','exit_start_frame','exit_end_frame'));head='''[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: Title,Arial,54,&H00E5DAC9,&H00FFFFFF,&H003E2820,&H8020283E,-1,0,0,0,100,100,0,0,1,3,1,7,35,35,15,1\nStyle: Hebrew,Arial,44,&H0062AEE4,&H00FFFFFF,&H003E2820,&H8020283E,-1,0,0,0,100,100,0,0,1,3,1,7,35,35,15,-1\nStyle: Clock,Arial,40,&H0062AEE4,&H00FFFFFF,&H003E2820,&H8020283E,-1,0,0,0,100,100,0,0,1,3,1,8,35,35,15,-1\n\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n''';events=[]
    for style,text,y0 in [('Title',v['english'],18),('Hebrew',v['hebrew'],78)]:events.extend([f'Dialogue: 0,{ass_time(start)},{ass_time(hold)},{style},,0,0,0,,{{\\move(-1000,{y0},50,{y0})}}{text}',f'Dialogue: 0,{ass_time(hold)},{ass_time(exit_start)},{style},,0,0,0,,{{\\pos(50,{y0})}}{text}',f'Dialogue: 0,{ass_time(exit_start)},{ass_time(end)},{style},,0,0,0,,{{\\move(50,{y0},-1000,{y0})}}{text}'])
    events.append(f'Dialogue: 1,0:00:00.00,{ass_time(125)},Clock,,0,0,0,,{{\\pos(1680,420)}}\u202bיום רביעי · 15:00\u202c');path.write_text(head+'\n'.join(events)+'\n',encoding='utf-8')


def main():
    import argparse,tempfile
    p=argparse.ArgumentParser();p.add_argument('--timeline',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();start=time.perf_counter();t=json.loads(a.timeline.read_text(encoding='utf-8-sig'));beats=json.loads((ROOT/'beats.json').read_text(encoding='utf-8-sig'))['beats'];validate_timing(t,beats);assert sha(ROOT/'song.mp3')=='91dcc65a90a20adaefecb7453fe929384674003469700df8658060ea5c1fb656';out=(ROOT/a.output).resolve();assert out.is_relative_to(ROOT) and not out.exists();folder=Path(tempfile.mkdtemp(prefix='phase7b-render-',dir=ROOT/'work'));print(folder,flush=True);previous=None
    for s in t['slots']:print(s['scene_id'],flush=True);previous=render_slot(s,beats,folder,previous)
    concat=folder/'concat.txt';concat.write_text(''.join(f"file slot-{s['id']:02}.mp4\n" for s in t['slots']),encoding='utf-8');picture=folder/'picture.mp4';run('ffmpeg','-v','error','-n','-f','concat','-safe','1','-i',str(concat),'-i',str(ROOT/'song.mp3'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k',str(picture));verify_frames(picture,1273,True);title=folder/'title.ass';title_ass(t,title);rtl=folder/'lyrics-rtl.srt';write_rtl_subtitles(ROOT/'lyrics-v2.srt',rtl)
    filters=f"ass={title.relative_to(ROOT).as_posix()},subtitles={rtl.relative_to(ROOT).as_posix()}:force_style='FontName=Arial,FontSize=18,PrimaryColour=&H00F1F4F6,OutlineColour=&H00302020,BackColour=&H80302020,BorderStyle=1,Outline=1.4,Shadow=0.8,Alignment=2,MarginV=17,Encoding=-1'";rendered=folder/'movie.mp4';run('ffmpeg','-v','error','-n','-i',str(picture),'-vf',filters,'-map','0:v:0','-map','0:a:0','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',str(rendered));probe=verify_frames(rendered,1273,True);assert rendered.stat().st_size<95_000_000;rendered.rename(out);(folder/'result.json').write_text(json.dumps({'output':out.name,'sha256':sha(out),'seconds':time.perf_counter()-start,'probe':probe},indent=2),encoding='utf-8');print(out,flush=True)
if __name__=='__main__': main()