# 유튜브 화면 요소를 어림 위치로 얹어 겹침 확인 (공식 좌표 아님, 넉넉하게 잡음)
from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/opentype/inter/Inter-Black.otf'
def zones(im,zs):
    im=im.convert('RGBA');o=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(o)
    for z in zs: d.rectangle(z,fill=(0,160,255,110),outline=(255,255,255,255),width=4)
    return Image.alpha_composite(im,o).convert('RGB')
v=zones(Image.open('V2.png'),[(1090,640,1265,705)])
sh=[zones(Image.open(f'SH{i}.png'),[(0,0,1080,150),(900,860,1080,1700),(0,1440,1080,1920)]) for i in (1,2)]
c=Image.new('RGB',(1280+2*405+40,720),'white');c.paste(v,(0,0))
for i,x in enumerate(sh): c.paste(x.resize((405,720)),(1300+i*425,0))
c.save('ui_check.jpg',quality=90)
Image.open('V2.png').convert('RGB').save('V2.jpg',quality=92)
for i in (1,2): Image.open(f'SH{i}.png').convert('RGB').save(f'SH{i}.jpg',quality=92)
