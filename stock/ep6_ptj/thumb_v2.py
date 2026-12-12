# 6편 썸네일 v2: 흰 테두리 없이 인물을 배경에 자연스럽게
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
import json
EB='/tmp/Pretendard-ExtraBold.ttf'; W,H=1280,720
Y=(255,210,60); R=(230,45,45); TX=(255,255,255); NV=(10,18,40)
F=lambda s: ImageFont.truetype(EB,s)
SRC='/home/user/new/stock/ep6_ptj/xfer_in/paul_tudor_jones_2006.jpg'
CUT='/tmp/pt/cut_birefnet-portrait.png'
CD=json.load(open('/mnt/project-files/stock/ep6_ptj/data/chart_data.json'))
OUT='/mnt/project-files/stock/ep6_ptj/thumbs/'
def bg():
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line((0,y,W,y),fill=(int(12+6*t),int(20+4*t),int(44-12*t)))
    rows=CD['gfc']; n=len(rows); cl=[r[1] for r in rows]; ma=[r[2] for r in rows]; lo,hi=min(cl+ma),max(cl+ma)
    ch=Image.new('RGBA',(W,H)); cd=ImageDraw.Draw(ch)
    X=lambda i:420+860*i/(n-1); Yv=lambda v:690-380*(v-lo)/(hi-lo)
    cd.line([(X(i),Yv(cl[i])) for i in range(n)],fill=(235,80,80,55),width=5)
    cd.line([(X(i),Yv(ma[i])) for i in range(n) if ma[i]],fill=(255,210,60,70),width=7)
    im.paste(ch,(0,0),ch); return im
def grade(p, warm=0.92, con=1.08, sat=0.95, bri=1.0):
    a=p.split()[3] if p.mode=='RGBA' else None
    rgb=p.convert('RGB'); rgb=ImageEnhance.Contrast(rgb).enhance(con); rgb=ImageEnhance.Color(rgb).enhance(sat); rgb=ImageEnhance.Brightness(rgb).enhance(bri)
    r,g,b=rgb.split(); b=b.point(lambda x:min(255,int(x/warm))); r=r.point(lambda x:int(x*warm+ (1-warm)*40))
    rgb=Image.merge('RGB',(r,g,b))
    if a: rgb.putalpha(a)
    return rgb
def text(im, tag, l1, l2, pill, l2size=190, RX=1240):
    d=ImageDraw.Draw(im)
    def T(xy,s,f,fill,sw):
        sh=Image.new('RGBA',(W,H)); ImageDraw.Draw(sh).text((xy[0]+4,xy[1]+10),s,font=f,fill=(0,0,0,200),stroke_width=sw,stroke_fill=(0,0,0,200),anchor='ra')
        im.paste(sh.filter(ImageFilter.GaussianBlur(6)),(0,0),sh.filter(ImageFilter.GaussianBlur(6)))
        ImageDraw.Draw(im).text(xy,s,font=f,fill=fill,stroke_width=sw,stroke_fill=(5,8,18),anchor='ra')
    f=F(46); tw=f.getlength(tag); d.rounded_rectangle((RX-tw-40,40,RX,112),16,fill=TX); d.text((RX-20,51),tag,font=f,fill=NV,anchor='ra')
    T((RX,138),l1,F(112),TX,7)
    T((RX,268),l2,F(l2size),Y,10)
    d=ImageDraw.Draw(im); f=F(54); tw=f.getlength(pill); d.rounded_rectangle((RX-tw-52,486,RX,574),18,fill=R); d.text((RX-26,498),pill,font=f,fill=TX,anchor='ra')
    return im

# A: 원본 사진(배경 포함)을 왼쪽에 두고 오른쪽 가장자리를 배경으로 녹임
def A():
    im=bg(); P=grade(Image.open(SRC).convert('RGB'),warm=0.9,sat=0.85,bri=0.92)
    s=H/P.height*1.02; P=P.resize((int(P.width*s),int(P.height*s)),Image.LANCZOS); P=P.crop((60,0,60+640,H))
    m=Image.new('L',P.size,255); md=ImageDraw.Draw(m)
    for x in range(P.width):
        t=max(0,(x-330)/(P.width-330)); md.line((x,0,x,H),fill=int(255*(1-t)**1.6))
    im.paste(P,(0,0),m)
    # 사람 뒤 배경만 살짝 어둡게(누끼 마스크로 사람은 그대로)
    C=Image.open(CUT).convert('RGBA'); C=C.resize((int(C.width*s),int(C.height*s)),Image.LANCZOS).crop((60,0,700,H))
    dark=Image.new('RGBA',(640,H),(8,14,34,150)); inv=ImageChops.invert(C.split()[3].filter(ImageFilter.GaussianBlur(3)))
    inv=ImageChops.multiply(inv,m); dark.putalpha(ImageChops.multiply(inv,Image.new('L',(640,H),150)))
    im.paste(dark,(0,0),dark)
    return im
# B: 매끈한 누끼(BiRefNet), 흰 테두리 대신 은은한 푸른 역광 + 아래쪽 페이드
def B(scale=1.0, px=-40, name='B'):
    im=bg().convert('RGBA')
    gl=Image.new('L',(W,H)); ImageDraw.Draw(gl).ellipse((-60,60,640,820),fill=200); gl=gl.filter(ImageFilter.GaussianBlur(110))
    im=Image.composite(Image.new('RGBA',(W,H),(52,88,160,255)),im,gl)
    C=grade(Image.open(CUT).convert('RGBA'),warm=0.94,sat=0.95); C=C.crop(C.getbbox())
    s=760*scale/C.height; C=C.resize((int(C.width*s),int(C.height*s)),Image.LANCZOS)
    a=C.split()[3].filter(ImageFilter.GaussianBlur(1.2))
    # 아래쪽 자연 페이드
    fm=Image.new('L',C.size,255); fd=ImageDraw.Draw(fm)
    for y in range(C.height):
        t=(y-(C.height-160))/160
        if t>0: fd.line((0,y,C.width,y),fill=int(255*(1-t)))
    for x in range(C.width):
        t=(x-(C.width-170))/170
        if t>0: fd.line((x,0,x,C.height),fill=int(255*(1-t)**1.5))
    a=ImageChops.multiply(a,fm); C.putalpha(a)
    py=H-C.height+40
    rim=Image.new('RGBA',C.size,(150,200,255,0)); rim.putalpha(a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*0.55)))
    sh=Image.new('RGBA',C.size,(0,0,0,0)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(24)).point(lambda v:int(v*0.6)))
    im.alpha_composite(sh,(px+18,py+6)); im.alpha_composite(rim,(px,py)); im.alpha_composite(C,(px,py))
    return im.convert('RGB')
def save(im,name):
    im.save(OUT+name+'.jpg',quality=95); return im
TXT=('폴 튜더 존스 200일선','금융위기 -57%','8%만 잃음','선 하나로 피했다')
a=save(text(A(),*TXT),'T1v2_A')
b=save(text(B(),*TXT),'T1v2_B')
c=save(text(B(scale=1.22,px=-90),*TXT),'T1v2_C')
