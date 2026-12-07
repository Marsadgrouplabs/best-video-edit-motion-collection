"""Render a dental treatment-journey reel from a timeline JSON (beat grid, captions, transitions, SFX, CTA card).

Usage: python render.py --timeline timeline.json [--preview]
Client data (clinic name, phone, address, website, colours, fonts, logo) lives in theme.json, never in this file.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import sys
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "out"
sys.path.insert(0, str(OUT / "deps"))  # local fallback for portable Python installs

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

cv2.setNumThreads(2)
FPS = 30


def rgb(hex_color: str) -> tuple[int, int, int]:
    h = hex_color.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def bgr(hex_color: str) -> tuple[int, int, int]:
    return rgb(hex_color)[::-1]


def ease_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def ease(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return .5 - .5 * math.cos(math.pi * t)


def fill(img: np.ndarray, w: int, h: int) -> np.ndarray:
    ih, iw = img.shape[:2]
    s = max(w / iw, h / ih)
    nw, nh = math.ceil(iw * s), math.ceil(ih * s)
    scaled = cv2.resize(img, (nw, nh), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    x, y = (nw - w) // 2, (nh - h) // 2
    return scaled[y:y + h, x:x + w].copy()


def zoom(img: np.ndarray, scale: float) -> np.ndarray:
    h, w = img.shape[:2]
    matrix = cv2.getRotationMatrix2D((w / 2, h / 2), 0, scale)
    return cv2.warpAffine(img, matrix, (w, h), flags=cv2.INTER_LINEAR,
                          borderMode=cv2.BORDER_REFLECT_101)


def screen(frame: np.ndarray, layer: np.ndarray) -> np.ndarray:
    f = frame.astype(np.float32) / 255
    return np.uint8(np.clip((1 - (1 - f) * (1 - layer)) * 255, 0, 255))


def glow(lines: np.ndarray, color: tuple[int, int, int], scale: float = 1) -> np.ndarray:
    """Reference renderer's two-radius neon glow, adapted to output scale."""
    l = lines.astype(np.float32) / 255
    g = cv2.GaussianBlur(l, (0, 0), max(1, 9 * scale)) * 2.4
    g += cv2.GaussianBlur(l, (0, 0), max(1, 3 * scale)) * 1.3
    tint = np.array(color, np.float32) / 255
    return np.clip(g[..., None] * tint + l[..., None] * .95, 0, 1)


def skeletonize(mask: np.ndarray) -> np.ndarray:
    """Iterative morphological skeleton; ximgproc is intentionally not required."""
    element = cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))
    current = np.uint8(mask > 0) * 255
    skel = np.zeros_like(current)
    while cv2.countNonZero(current):
        eroded = cv2.erode(current, element)
        opened = cv2.dilate(eroded, element)
        skel = cv2.bitwise_or(skel, cv2.subtract(current, opened))
        current = eroded
    return skel


def tooth_lines(img: np.ndarray, kind: str, scale: float) -> np.ndarray:
    """Color segment enamel inside a hand bounded upper tooth region."""
    h, w = img.shape[:2]
    roi = np.zeros((h, w), np.uint8)
    # Fractions are of each source image. These windows exclude lips, lower teeth,
    # fingers, gloves and the cheek retractor before the enamel threshold is used.
    windows = {
        "before": [(.06,.31),(.13,.27),(.23,.27),(.31,.26),(.45,.24),(.57,.24),
                   (.69,.29),(.82,.33),(.87,.40),(.86,.58),(.78,.62),(.74,.67),
                   (.66,.70),(.58,.69),(.48,.68),(.43,.69),(.31,.67),(.24,.59),
                   (.15,.57),(.07,.52)],
        "during": [(.13,.31),(.20,.25),(.28,.19),(.38,.21),(.46,.22),(.54,.18),
                   (.64,.22),(.76,.27),(.85,.34),(.85,.54),(.76,.56),(.67,.55),
                   (.57,.54),(.46,.53),(.36,.52),(.26,.56),(.15,.55)],
        "after": [(.19,.59),(.25,.53),(.35,.50),(.44,.47),(.54,.47),(.63,.52),
                  (.70,.57),(.70,.67),(.64,.70),(.58,.68),(.50,.69),(.42,.69),
                  (.34,.70),(.25,.71),(.19,.66)],
        "design": [(.17,.27),(.24,.25),(.37,.24),(.50,.235),(.61,.25),(.71,.27),
                   (.71,.33),(.58,.33),(.48,.322),(.37,.323),(.26,.33),(.17,.33)],
    }
    pts = np.array([[(round(x * w), round(y * h)) for x, y in windows[kind]]], np.int32)
    cv2.fillPoly(roi, pts, 255)
    blue, green, red = cv2.split(img)
    bright = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    enamel = ((bright > 93) & ((red.astype(np.int16) - green.astype(np.int16)) < 62)
              & ((green.astype(np.int16) - blue.astype(np.int16)) < 82)).astype(np.uint8) * 255
    enamel = cv2.bitwise_and(enamel, roi)
    k = max(3, round(9 * scale) | 1)
    enamel = cv2.morphologyEx(enamel, cv2.MORPH_CLOSE, np.ones((k, k), np.uint8))
    contours, _ = cv2.findContours(enamel, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    clean = np.zeros_like(enamel)
    min_area = .0006 * w * h
    for c in contours:
        if cv2.contourArea(c) >= min_area:
            cv2.drawContours(clean, [c], -1, 255, -1)
    # Thin the boundaries before lighting them. This avoids tracing texture,
    # decay patches, gums and reflections as a tangle of neon lines.
    outer = cv2.morphologyEx(clean, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8))
    return cv2.dilate(skeletonize(outer), np.ones((2, 2), np.uint8))


def read_image(path: Path) -> np.ndarray:
    img = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(path)
    return img


def face(path, size):
    return ImageFont.truetype(path, max(1, round(size)))


def caption_key(item):
    return tuple(item.get(k) for k in ("chip", "title", "subtitle")) if item.get("chip") else None


def wrap_text(value, fnt, limit):
    lines, line = [], ""
    for word in value.split():
        candidate = (line + " " + word).strip()
        if line and fnt.getlength(candidate) > limit:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    return lines


def caption_card(item, w, h, theme):
    s = w / 1080
    width = round(920*s)
    x0 = (w-width)//2
    x_text = x0+round(68*s)
    limit = x0+width-round(34*s)-x_text
    fonts = theme["fonts"]
    specs = []
    if item.get("chip"):
        specs.append(("label", [item["chip"]], face(fonts["title"],30*s), (59,174,163,255)))
    if item.get("title"):
        fnt=face(fonts["title"],58*s)
        specs.append(("title",wrap_text(item["title"],fnt,limit),fnt,(255,255,255,255)))
    if item.get("subtitle"):
        fnt=face(fonts["body"],34*s)
        specs.append(("subtitle",wrap_text(item["subtitle"],fnt,limit),fnt,(255,255,255,217)))
    entries=[(kind,line,fnt,color,fnt.getbbox(line)) for kind,lines,fnt,color in specs for line in lines]
    heights=[box[3]-box[1] for *_,box in entries]
    gap=round(10*s)
    card_h=sum(heights)+gap*max(0,len(entries)-1)+round(56*s)
    y0=round(1480*s)-card_h
    rect=(x0,y0,x0+width,y0+card_h)
    shadow=Image.new("RGBA",(w,h))
    ImageDraw.Draw(shadow).rounded_rectangle((x0,y0+round(10*s),x0+width,y0+card_h+round(10*s)),radius=round(28*s),fill=(0,0,0,89))
    shadow=shadow.filter(ImageFilter.GaussianBlur(24*s))
    im=Image.new("RGBA",(w,h))
    im.alpha_composite(shadow)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle(rect,radius=round(28*s),fill=(6,32,30,199),outline=(255,255,255,31),width=max(1,round(s)))
    d.rounded_rectangle((x0+round(34*s),y0+round(28*s),x0+round(42*s),y0+card_h-round(28*s)),radius=round(4*s),fill=(59,174,163,255))
    mask=Image.new("L",(w,h))
    md=ImageDraw.Draw(mask)
    cursor=y0+round(28*s)
    for (kind,line,fnt,color,box),height in zip(entries,heights):
        yy=cursor-box[1]
        if kind=="label":
            xx=x_text
            for ch in line:
                d.text((xx,yy),ch,font=fnt,fill=color)
                md.text((xx,yy),ch,font=fnt,fill=255)
                xx+=fnt.getlength(ch)+2*s
        else:
            d.text((x_text,yy),line,font=fnt,fill=color)
            md.text((x_text,yy),line,font=fnt,fill=255)
        cursor+=height+gap
    return im,mask,rect


def caption_self_test(items,theme):
    count=0
    for w,h in ((1080,1920),(540,960)):
        for item in items:
            if not caption_key(item):
                continue
            _,mask,(x0,y0,x1,y1)=caption_card(item,w,h,theme)
            pixels=np.asarray(mask)
            inset=max(1,round(8*w/1080))
            assert np.count_nonzero(pixels)==np.count_nonzero(pixels[y0+inset:y1-inset,x0+inset:x1-inset]),item.get("title")
            count+=1
    print(f"Caption self-test PASS ({count} cards at two sizes)",flush=True)


def alpha_composite(frame,overlay,opacity=1,dy=0):
    layer=np.asarray(overlay)
    if dy:
        layer=cv2.warpAffine(layer,np.float32([[1,0,0],[0,1,dy]]),(frame.shape[1],frame.shape[0]))
    alpha=layer[:,:,3:4].astype(np.float32)*(opacity/255)
    return np.uint8(np.clip(frame.astype(np.float32)*(1-alpha)+layer[:,:,:3][:,:,::-1]*alpha,0,255))


def photo_crop(path,kind,size):
    source=read_image(ROOT/path)
    mask=tooth_lines(source,kind,1)
    ys,xs=np.where(mask>0)
    cx=float(xs.mean()) if len(xs) else source.shape[1]/2
    cy=float(ys.mean()) if len(ys) else source.shape[0]/2
    side=min(source.shape[:2])
    x0=max(0,min(source.shape[1]-side,round(cx-side/2)))
    y0=max(0,min(source.shape[0]-side,round(cy-side/2)))
    crop=cv2.resize(source[y0:y0+side,x0:x0+side],(size,size),interpolation=cv2.INTER_AREA)
    return Image.fromarray(cv2.cvtColor(crop,cv2.COLOR_BGR2RGB)).convert("RGBA")


def gradient(w,h,inner,outer,cy=.47):
    yy,xx=np.ogrid[:h,:w]
    r=np.clip(np.sqrt(((xx-w/2)/(w*.82))**2+((yy-h*cy)/(h*.66))**2),0,1)
    if inner=="#3BAEA3": r=.75+.25*r
    a=np.array(rgb(inner));b=np.array(rgb(outer))
    out=np.empty((h,w,4),np.uint8)
    out[:,:,:3]=np.uint8(a[None,None,:]*(1-r[...,None])+b[None,None,:]*r[...,None])
    out[:,:,3]=255
    return Image.fromarray(out,"RGBA")


def draw_icon(d,kind,x,y,s):
    q=lambda v:round(v*s)
    width=max(2,q(4))
    if kind=="phone":
        d.text((x,y),"☎",font=ImageFont.truetype("C:/Windows/Fonts/seguisym.ttf",q(46)),fill="white",anchor="mm")
    elif kind=="pin":
        d.ellipse((x-q(18),y-q(25),x+q(18),y+q(11)),outline="white",width=width)
        d.ellipse((x-q(5),y-q(12),x+q(5),y-q(2)),outline="white",width=width)
        d.line((x-q(15),y+q(10),x,y+q(27),x+q(15),y+q(10)),fill="white",width=width)
    else:
        d.ellipse((x-q(23),y-q(23),x+q(23),y+q(23)),outline="white",width=width)
        d.ellipse((x-q(10),y-q(23),x+q(10),y+q(23)),outline="white",width=width)
        d.line((x-q(22),y,x+q(22),y),fill="white",width=width)


class Segment:
    def __init__(self,item,w,h,n,theme,logo,beat_frames):
        self.item,self.w,self.h,self.n,self.theme,self.beat_frames=item,w,h,n,theme,beat_frames
        self.s=w/1080
        self.kind=item["type"]
        self.cap=None
        if self.kind=="clip":
            path=ROOT/item["file"]
            self.cap=cv2.VideoCapture(str(path))
            if not self.cap.isOpened(): raise FileNotFoundError(path)
            self.source_fps=self.cap.get(cv2.CAP_PROP_FPS) or FPS
            self.source_count=round(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
            self.speed=((self.source_count/self.source_fps-float(item.get("in",0)))/(n/FPS) if item.get("speed")=="fit" else float(item.get("speed",1)))
            self.read_index=-1
            self.last=None
        elif self.kind=="compare_wipe":
            self.before=fill(read_image(ROOT/item["src"][0]),w,h)
            self.after=fill(read_image(ROOT/item["src"][1]),w,h)
            self.label_face=face(theme["fonts"]["title"],44*self.s)
        elif self.kind=="triptych":
            size=round(780*self.s)
            self.photos=[photo_crop(src,kind,size) for src,kind in zip(item["src"],("before","during","after"))]
            self.trip_base=gradient(w,h,"#077770","#03302D")
            ImageDraw.Draw(self.trip_base).text((w//2,round(330*self.s)),theme.get("photos_heading","Real patient photos"),font=face(theme["fonts"]["title"],58*self.s),fill="white",anchor="mm")
            self.trip_tiles=[]
            for photo in self.photos:
                pad=round(24*self.s);b=round(8*self.s)
                tile=Image.new("RGBA",(size+2*pad,size+2*pad))
                shadow=Image.new("RGBA",tile.size)
                ImageDraw.Draw(shadow).rounded_rectangle((pad,pad+round(8*self.s),size+pad,size+pad+round(8*self.s)),radius=round(28*self.s),fill=(0,0,0,120))
                tile.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(14*self.s)))
                ImageDraw.Draw(tile).rounded_rectangle((pad-b,pad-b,size+pad+b,size+pad+b),radius=round(30*self.s),fill="white")
                mask=Image.new("L",(size,size))
                ImageDraw.Draw(mask).rounded_rectangle((0,0,size-1,size-1),radius=round(24*self.s),fill=255)
                tile.paste(photo,(pad,pad),mask)
                self.trip_tiles.append(tile)
        elif self.kind=="end_card":
            self.end_base=gradient(w,h,theme["colors"]["teal_light"],theme["colors"]["teal_dark"])
            mark=logo.copy()
            mark.thumbnail((round(300*self.s),round(300*self.s)),Image.Resampling.LANCZOS)
            self.end_base.alpha_composite(mark,((w-mark.width)//2,round(380*self.s)-mark.height//2))
            d=ImageDraw.Draw(self.end_base)
            d.text((w//2,round(800*self.s)),theme.get("cta_heading","Book your visit today"),font=face(theme["fonts"]["title"],62*self.s),fill="white",anchor="mm")
            self.rows=[]
            for kind,value,size,top,height in [(r["kind"],r["value"],r.get("size",46),r["top"],r.get("height",112)) for r in theme["cta_rows"]]:
                row=Image.new("RGBA",(w,h))
                rd=ImageDraw.Draw(row)
                x0=round(110*self.s);y0=round(top*self.s);x1=round(970*self.s);y1=y0+round(height*self.s)
                rd.rounded_rectangle((x0,y0,x1,y1),radius=round(26*self.s),fill=(255,255,255,27))
                draw_icon(rd,kind,x0+round(65*self.s),(y0+y1)//2,self.s)
                fnt=face(theme["fonts"]["body"],size*self.s)
                lines=value.split("|") if "|" in value else wrap_text(value,fnt,round(690*self.s))
                line_h=round(48*self.s);first=(y0+y1)//2-(len(lines)-1)*line_h//2
                for j,line in enumerate(lines):
                    rd.text((x0+round(125*self.s),first+j*line_h),line,font=fnt,fill="white",anchor="lm")
                self.rows.append(row)
        elif self.kind in ("photo","design"):
            self.still=fill(read_image(ROOT/item["src"]),w,h)
        if self.kind!="end_card":
            mark=logo.copy()
            mark.thumbnail((round(110*self.s),round(110*self.s)),Image.Resampling.LANCZOS)
            mark.putalpha(mark.getchannel("A").point(lambda a:round(a*.85)))
            self.logo=Image.new("RGBA",(w,h))
            self.logo.alpha_composite(mark,(w-round(70*self.s)-mark.width,round(250*self.s)))
        self.caption=caption_card(item,w,h,theme)[0] if caption_key(item) else None

    def frame(self,index):
        t=index/max(1,self.n-1)
        if self.kind=="clip":
            target=min(self.source_count-1,round((float(self.item.get("in",0))+index/FPS*self.speed)*self.source_fps))
            while self.read_index<target:
                ok,decoded=self.cap.read()
                if not ok: break
                self.last=decoded;self.read_index+=1
            if self.last is None: raise RuntimeError(self.item["file"])
            return fill(self.last,self.w,self.h)
        if self.kind=="compare_wipe":
            y=round(self.h*(.5+.42*math.sin(2*math.pi*t)))
            frame=self.after.copy()
            frame[y:]=self.before[y:]
            line=np.zeros((self.h,self.w),np.uint8)
            cv2.line(line,(0,y),(self.w,y),255,max(2,round(4*self.s)),cv2.LINE_AA)
            frame=screen(frame,glow(line,(255,255,255),self.s))
            im=Image.fromarray(cv2.cvtColor(frame,cv2.COLOR_BGR2RGB))
            d=ImageDraw.Draw(im)
            for word,offset in (("AFTER",-48),("BEFORE",48)):
                pos=min(max(y+round(offset*self.s),round(60*self.s)),self.h-round(60*self.s))
                d.text((self.w//2,pos),word,font=self.label_face,fill="white",anchor="mm",stroke_width=max(1,round(3*self.s)),stroke_fill="black")
            return cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2BGR)
        if self.kind=="triptych":
            im=self.trip_base.copy()
            labels=("Before","Prepared","After")
            step=2*self.beat_frames;fade=8
            cur=min(2,index//step);local=index-cur*step
            def place(j,alpha,scale):
                tile=self.trip_tiles[j]
                if scale!=1: tile=tile.resize((round(tile.width*scale),round(tile.height*scale)),Image.Resampling.BICUBIC)
                if alpha<1:
                    tile=tile.copy();tile.putalpha(tile.getchannel("A").point(lambda a:round(a*alpha)))
                cy=round(830*self.s)
                im.alpha_composite(tile,((self.w-tile.width)//2,cy-tile.height//2))
            p=ease_out((local+1)/fade)
            if cur>0 and p<1: place(cur-1,1-p,1.0)
            place(cur,p,.94+.06*p+.02*(local/step))
            pills=Image.new("RGBA",(self.w,self.h));d=ImageDraw.Draw(pills)
            lf=face(self.theme["fonts"]["title"],34*self.s)
            pw=round(230*self.s);ph=round(64*self.s);gap=round(24*self.s);y0=round(1290*self.s)
            x=self.w//2-(3*pw+2*gap)//2
            for j,label in enumerate(labels):
                active=j==cur
                fillc=(43,163,154,255) if active else (255,255,255,(40 if j>cur else 70))
                d.rounded_rectangle((x,y0,x+pw,y0+ph),radius=ph//2,fill=fillc)
                d.text((x+pw//2,y0+ph//2),label,font=lf,fill=(255,255,255,255 if j<=cur else 150),anchor="mm")
                if j<2: d.text((x+pw+gap//2,y0+ph//2),"›",font=lf,fill=(255,255,255,160),anchor="mm")
                x+=pw+gap
            im.alpha_composite(pills)
            return cv2.cvtColor(np.asarray(im.convert("RGB")),cv2.COLOR_RGB2BGR)
        if self.kind=="end_card":
            im=self.end_base.copy()
            for j,row in enumerate(self.rows):
                local=index-j*self.beat_frames
                if local<0: continue
                p=ease_out((local+1)/9)
                if p<1:
                    layer=Image.new("RGBA",(self.w,self.h))
                    layer.alpha_composite(row,(0,round((1-p)*24*self.s)))
                    layer.putalpha(layer.getchannel("A").point(lambda a:round(a*p)))
                else: layer=row
                im.alpha_composite(layer)
            frame=cv2.cvtColor(np.asarray(im.convert("RGB")),cv2.COLOR_RGB2BGR)
            if index>=self.n-9: frame=np.uint8(frame*max(0,(self.n-index-1)/9))
            return frame
        return self.still.copy()

    def close(self):
        if self.cap is not None: self.cap.release()


def zoom_about(frame,scale,center):
    h,w=frame.shape[:2]
    matrix=cv2.getRotationMatrix2D(center,0,scale)
    return cv2.warpAffine(frame,matrix,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)


def radial_blur(frame,scale,center):
    layers=[zoom_about(frame,scale+d,center).astype(np.float32) for d in (-.045,-.015,.015,.045)]
    return np.uint8(np.clip(sum(layers)/4,0,255))


def transition_frame(old,new,kind,k,total,center):
    # The incoming image reaches 100% only on the following beat frame.
    p=ease((k+1)/(total+1))
    if kind=="zoom":
        a=radial_blur(old,1+.6*p,center)
        b=radial_blur(new,1.6-.6*p,center)
        mixed=cv2.addWeighted(a,1-p,b,p,0)
        return np.uint8(np.clip(mixed.astype(np.float32)*(1+.12*(1-abs(2*p-1))),0,255))
    mixed=cv2.addWeighted(old,1-p,new,p,0)
    if kind=="flash":
        strength=.86 if k in (1,2) else .48
        mixed=cv2.addWeighted(mixed,1-strength,np.full_like(mixed,255),strength,0)
    return mixed


def decode_audio(path,offset=0):
    cmd=["ffmpeg","-v","error"]
    if offset: cmd+=["-ss",str(offset)]
    cmd+=["-i",str(path),"-f","f32le","-ac","2","-ar","48000","-"]
    return np.frombuffer(subprocess.check_output(cmd),np.float32).reshape(-1,2).copy()


def make_audio(length_frames,events,path,music,music_offset):
    rate=48000;count=round(length_frames/FPS*rate)
    bed=decode_audio(ROOT/music,music_offset)
    if len(bed)<count: raise ValueError("Music shorter than edit")
    mix=bed[:count].copy()*.72
    cache={}
    for name,when,gain,end_time in events:
        if name not in cache: cache[name]=decode_audio(HERE/"assets"/name)
        effect=cache[name]
        start=round(when*rate);source_start=max(0,-start);start=max(0,start)
        end=min(count,start+len(effect)-source_start)
        if end_time is not None: end=min(end,round(end_time*rate))
        if end<=start: continue
        chunk=effect[source_start:source_start+end-start].copy()*gain
        if end_time is not None:
            fade=min(len(chunk),round(.5*rate))
            chunk[-fade:]*=np.linspace(1,0,fade)[:,None]
        mix[start:end]+=chunk
    fade_in=min(count,round(.3*rate));fade_out=min(count,round(1.5*rate))
    mix[:fade_in]*=np.linspace(0,1,fade_in,endpoint=False)[:,None]
    mix[-fade_out:]*=np.linspace(1,0,fade_out)[:,None]
    peak=np.max(np.abs(mix))
    if peak>.94: mix*=.94/peak
    subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(rate),"-ac","2","-i","-","-c:a","pcm_s16le",str(path)],input=mix.astype(np.float32).tobytes(),check=True)


def loudnorm_filter(audio):
    base="loudnorm=I=-14:TP=-1:LRA=11"
    proc=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",str(audio),"-af",base+":print_format=json","-f","null","NUL"],capture_output=True,text=True,check=True)
    match=re.search(r'\{\s*"input_i".*?\}',proc.stderr,re.S)
    if not match: raise RuntimeError("Could not read loudnorm first pass")
    data=json.loads(match.group())
    return (base+":measured_I="+data["input_i"]+":measured_TP="+data["input_tp"]+":measured_LRA="+data["input_lra"]+":measured_thresh="+data["input_thresh"]+":offset="+data["target_offset"]+":linear=true:print_format=summary")


def event_plan(items,boundaries,bpm):
    period=60/bpm;events=[];ticks=[]
    def add(name,when,gain,end=None): events.append((name,when,gain,end))
    for i,item in enumerate(items):
        start=boundaries[i]/FPS;end=boundaries[i+1]/FPS
        if caption_key(item) and (i==0 or caption_key(item)!=caption_key(items[i-1])):
            ticks.append(("tick-minimal.wav",start,.35,None))
        for e in item.get("sfx",[]): add(e["name"],start+e.get("at",0),e.get("gain",.4),e.get("end"))  # per-segment SFX: {"name","at"(s from segment start),"gain","end"}
        if item.get("trans")=="zoom":
            add("whoosh-soft.wav",(boundaries[i]-6)/FPS-.71,.5)
        if item.get("src")=="R3": add("scan-beep.wav",start+1.2,.5)
        if item.get("src")=="R4": add("digital-shimmer.wav",start-.94,.45)
        if item.get("src")=="R5": add("mill-whir.wav",start+.3,.22,end)
        if item["type"]=="triptych":
            for j in range(3): add("pop-minimal.wav",start+j*period,.45)
        if item["type"]=="end_card":
            add("chime-soft.wav",start,.5)
            for j in range(3): add("pop-minimal.wav",start+j*period,.4)
    events+=ticks[:max(0,15-len(events))]
    assert len(events)<=15, 'SFX plan over 15 events: remove some'
    return events


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--timeline",type=Path,default=HERE/"timeline_A.json")
    parser.add_argument("--preview",action="store_true")
    args=parser.parse_args()
    OUT.mkdir(exist_ok=True)
    timeline=json.loads(args.timeline.read_text(encoding="utf-8"))
    theme=json.loads((HERE/"theme.json").read_text(encoding="utf-8"))
    items=timeline["segments"]
    caption_self_test(items,theme)
    w,h=(540,960) if args.preview else tuple(theme["size"])
    logo=Image.open(HERE/theme["logo_white"]).convert("RGBA")
    bpm=float(timeline["bpm"]);period=60/bpm
    total=0;boundaries=[0]
    for item in items:
        total+=item["beats"]
        boundaries.append(round(total*period*FPS))
    segments=[Segment(item,w,h,boundaries[i+1]-boundaries[i],theme,logo,round(period*FPS)) for i,item in enumerate(items)]
    events=event_plan(items,boundaries,bpm)
    output=OUT/timeline["output"]
    suffix="A" if "_A_" in output.name else "B"
    picture=OUT/f"_picture_{suffix}.mp4";audio=OUT/f"_mix_{suffix}.wav"
    cmd=["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{w}x{h}","-r",str(FPS),"-i","-","-an","-c:v","libx264","-preset","veryfast","-crf","17","-pix_fmt","yuv420p",str(picture)]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    def raw(i,local):
        seg=segments[i];frame=seg.frame(local)
        if seg.kind=="end_card": return frame
        return alpha_composite(frame,seg.logo)
    def caption_opacity(i,local):
        seg=segments[i]
        if seg.caption is None: return 0,0
        same_prev=i>0 and caption_key(items[i])==caption_key(items[i-1])
        same_next=i+1<len(items) and caption_key(items[i])==caption_key(items[i+1])
        opacity=1;shift=0
        if not same_prev and local<9:
            p=ease_out((local+1)/9);opacity*=p;shift=round((1-p)*24*seg.s)
        if not same_next and local>=seg.n-6: opacity*=max(0,(seg.n-local-1)/6)
        return opacity,shift
    try:
        for i,seg in enumerate(segments):
            for local in range(seg.n):
                g=boundaries[i]+local
                frame=raw(i,local)
                if i+1<len(items):
                    incoming=items[i+1];kind=incoming.get("trans","dissolve")
                    overlap=12 if kind=="zoom" else 4 if kind=="flash" else 6
                    start=boundaries[i+1]-overlap
                    if g>=start:
                        if g==start: frozen_new=raw(i+1,0)
                        center=incoming.get("zoom_center",(540,980))
                        center=(round(center[0]*w/1080),round(center[1]*w/1080))
                        frame=transition_frame(frame,frozen_new,kind,g-start,overlap,center)
                op,sh=caption_opacity(i,local)
                if op>0: frame=alpha_composite(frame,segments[i].caption,op,sh)
                proc.stdin.write(frame.tobytes())
            seg.close()
            print(f"{i+1:02d}/{len(items)} {seg.kind} ({boundaries[i+1]/FPS:.2f}s)",flush=True)
    finally:
        proc.stdin.close()
    if proc.wait()!=0: raise RuntimeError("ffmpeg video encode failed")
    make_audio(boundaries[-1],events,audio,timeline["music"],timeline["music_offset"])
    af=loudnorm_filter(audio)
    subprocess.run(["ffmpeg","-y","-v","error","-i",str(picture),"-i",str(audio),"-map","0:v:0","-map","1:a:0","-c:v","copy","-af",af,"-c:a","aac","-b:a","192k","-movflags","+faststart","-shortest",str(output)],check=True)
    picture.unlink();audio.unlink()
    print(f"Rendered {output} ({boundaries[-1]/FPS:.3f}s, {w}x{h}, {len(events)} SFX)")


if __name__=="__main__": main()
