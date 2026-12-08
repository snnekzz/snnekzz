import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/home/user/snnekzz/videolar/uretim-araclari/harita-motoru/'
W,H=1080,1920; SS=2
def font(n,s): return ImageFont.truetype(F+n,s*SS)
ANT=lambda s:font('anton.ttf',s); M9=lambda s:font('mont900.ttf',s); M7=lambda s:font('mont700.ttf',s); CAV=lambda s:font('caveat.ttf',s)
YEL=(250,205,40); RED=(225,45,45); WHITE=(255,255,255); ROCK=(96,84,72); ROCK_D=(62,54,46); STONE=(150,138,120); MORTAR=(196,96,70)
SEA_T=(40,120,150); SEA_B=(6,24,40); SKY_T=(14,22,44); SKY_B=(70,96,130)
WL=int(H*0.47)*SS   # su çizgisi
def bg(fire=False):
    im=Image.new('RGB',(W*SS,H*SS)); d=ImageDraw.Draw(im)
    for y in range(H*SS):
        if y<WL: t=y/WL; a,b=SKY_T,SKY_B
        else: t=(y-WL)/(H*SS-WL); a,b=SEA_T,SEA_B
        c=tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
        if fire and y<WL: c=tuple(min(255,int(c[i]+(60,10,-20)[i]*t)) for i in range(3))
        d.line([(0,y),(W*SS,y)],fill=c)
    # deniz tabanı
    pts=[(0,H*SS)]+[(x*SS, int((1640+40*math.sin(x/140))*SS)) for x in range(0,W+20,20)]+[(W*SS,H*SS)]
    d.polygon(pts,fill=(38,44,40))
    return im
def waves(d,phase=0,amp=10):
    pts=[(x*SS,WL+int(amp*SS*math.sin(x/38+phase))) for x in range(0,W+8,8)]
    d.line(pts,fill=(170,220,235),width=4*SS)
def rock(d,grow=0):
    cx=540*SS
    pts=[(cx-170*SS,1640*SS),(cx-120*SS,1300*SS),(cx-70*SS,int(WL-40*SS)),(cx,int(WL-70*SS)),(cx+80*SS,int(WL-35*SS)),(cx+130*SS,1320*SS),(cx+180*SS,1640*SS)]
    d.polygon(pts,fill=ROCK,outline=ROCK_D)
    for i in range(14):
        random.seed(i); x=cx+random.randint(-110,110)*SS; y=random.randint(int(WL/SS),1600)*SS
        d.line([(x,y),(x+random.randint(-40,40)*SS,y+random.randint(10,50)*SS)],fill=ROCK_D,width=3*SS)
def rubble(d,frac=1.0):
    random.seed(7); cx=540*SS
    for i in range(int(420*frac)):
        side=random.choice((-1,1)); r=random.uniform(14,30)*SS
        x=cx+side*random.uniform(120,330)*SS
        top=WL-10*SS; bot=1650*SS
        k=(abs(x-cx)-120*SS)/(210*SS)        # şev: dışa doğru alçalır
        y=random.uniform(top+k*260*SS,bot)
        g=random.randint(-18,18); c=(STONE[0]+g,STONE[1]+g,STONE[2]+g)
        d.ellipse([x-r,y-r*.8,x+r,y+r*.8],fill=c,outline=(90,82,70))
def tower(d,stone=True,burn=False,wall_h=520):
    cx=540*SS; base=WL-60*SS
    # platform
    d.rectangle([cx-300*SS,base,cx+300*SS,WL+10*SS],fill=(120,110,96))
    tw=150*SS; top=base-wall_h*SS
    col=(214,206,190) if stone else (150,104,60)
    d.rectangle([cx-tw//2,top,cx+tw//2,base],fill=col,outline=(90,80,70),width=3*SS)
    if stone:
        for y in range(int(top),int(base),36*SS):
            d.line([(cx-tw//2,y),(cx+tw//2,y)],fill=MORTAR,width=3*SS)
    # yan bina
    d.rectangle([cx-280*SS,base-150*SS,cx-tw//2,base],fill=col,outline=(90,80,70),width=3*SS)
    d.rectangle([cx+tw//2,base-110*SS,cx+260*SS,base],fill=col,outline=(90,80,70),width=3*SS)
    # fener
    lt=top-110*SS
    d.rectangle([cx-45*SS,lt,cx+45*SS,top],fill=(150,104,60) if not stone else (200,200,205),outline=(70,60,50),width=3*SS)
    d.pieslice([cx-60*SS,lt-60*SS,cx+60*SS,lt+60*SS],180,360,fill=(110,120,125))
    return top,lt
def glow(im,xy,r,col,a=150):
    l=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(l).ellipse([xy[0]-r,xy[1]-r,xy[0]+r,xy[1]+r],fill=col+(a,))
    l=l.filter(ImageFilter.GaussianBlur(r/2)); return Image.alpha_composite(im.convert('RGBA'),l).convert('RGB')
def label(d,txt,anchor,at,col=YEL):
    f=M9(34); x,y=at
    d.line([anchor,(x*SS,y*SS)],fill=col,width=4*SS); d.ellipse([anchor[0]-9*SS,anchor[1]-9*SS,anchor[0]+9*SS,anchor[1]+9*SS],fill=col)
    bb=d.textbbox((0,0),txt,font=f); w=bb[2]-bb[0]; h=bb[3]-bb[1]
    bx=x*SS-(w if x>540 else 0)-(20*SS if x>540 else -20*SS)*0
    bx=min(max(bx,40*SS),W*SS-w-70*SS)
    d.rounded_rectangle([bx-20*SS,y*SS-h//2-18*SS,bx+w+20*SS,y*SS+h//2+22*SS],12*SS,fill=(10,14,22))
    d.text((bx,y*SS-h//2-bb[1]),txt,font=f,fill=col)
def caption(d,words,hi):
    f=M9(62); y=250*SS
    line=' '.join(words); bb=d.textbbox((0,0),line,font=f); w=bb[2]-bb[0]
    x=(W*SS-w)//2
    d.rounded_rectangle([x-36*SS,y-26*SS,x+w+36*SS,y+(bb[3]-bb[1])+40*SS],22*SS,fill=(255,255,255))
    for wd in words:
        c=hi.get(wd.strip('?,.').lower(),(15,15,20))
        d.text((x,y-bb[1]),wd,font=f,fill=c); x+=d.textbbox((0,0),wd+' ',font=f)[2]
def badge(d,txt,col=RED):
    f=ANT(64); bb=d.textbbox((0,0),txt,font=f)
    d.rounded_rectangle([60*SS,110*SS,60*SS+bb[2]+50*SS,110*SS+bb[3]+30*SS],14*SS,fill=col)
    d.text((85*SS,118*SS),txt,font=f,fill=WHITE)
def brand(d):
    d.text((W*SS-70*SS,H*SS-90*SS),'Bilinmeyenin Peşinde',font=M7(26),fill=(255,255,255),anchor='rs')
def cur(d):  # akıntı okları
    for i,y in enumerate(range(int(WL/SS)+90,1560,150)):
        x0=60+(i%2)*120
        for x in range(x0,1000,330):
            d.line([(x*SS,y*SS),(x*SS+120*SS,y*SS)],fill=(120,200,230),width=5*SS)
            d.polygon([(x*SS+135*SS,y*SS),(x*SS+112*SS,y*SS-12*SS),(x*SS+112*SS,y*SS+12*SS)],fill=(120,200,230))
def fin(im): return im.resize((W,H),Image.LANCZOS)

out=[]
# 1 kanca
im=bg(); d=ImageDraw.Draw(im); cur(d); rock(d); waves(d)
im=glow(im,(540*SS,int(WL-280*SS)),180*SS,YEL,90); d=ImageDraw.Draw(im)
d.text((540*SS,int(WL-280*SS)),'?',font=ANT(300),fill=YEL,anchor='mm')
caption(d,['Sen','olsan','nasıl','yapardın?'],{'yapardın':RED}); badge(d,'KIZ KULESİ')
label(d,'AKINTI',(860*SS,1030*SS),(780,1180),(120,200,230)); brand(d); out.append(fin(im))
# 2 taş kalkan
im=bg(); d=ImageDraw.Draw(im); cur(d); rubble(d,1); rock(d); waves(d,1.3,16)
for k in range(5):
    x=(150+k*30)*SS; y=(560+k*80)*SS
    d.ellipse([x-22*SS,y-16*SS,x+22*SS,y+16*SS],fill=STONE,outline=(90,82,70))
d.polygon([(110*SS,WL-30*SS),(360*SS,WL-30*SS),(330*SS,WL+10*SS),(140*SS,WL+10*SS)],fill=(110,70,40))
caption(d,['Kayayı','taşla','büyütmek'],{'taşla':(150,138,120),'büyütmek':YEL})
label(d,'TAŞ KALKAN',(800*SS,1250*SS),(760,1480)); label(d,'DOĞAL KAYA',(560*SS,1400*SS),(560,1760),WHITE)
label(d,'DALGA KIRILIR',(300*SS,WL),(120,780),(120,200,230)); badge(d,'MUHTEMEL ÇÖZÜM',(40,120,90)); brand(d); out.append(fin(im))
# 3 horasan harcı (yakın plan duvar)
im=Image.new('RGB',(W*SS,H*SS),(30,34,40)); d=ImageDraw.Draw(im)
random.seed(3)
for r,y in enumerate(range(520*SS,1700*SS,120*SS)):
    off=(r%2)*110*SS
    for x in range(-200*SS+off,W*SS,220*SS):
        g=random.randint(-14,14)
        d.rectangle([x+8*SS,y+8*SS,x+212*SS,y+112*SS],fill=(200+g,190+g,170+g))
for y in range(520*SS,1700*SS,120*SS): d.rectangle([0,y,W*SS,y+8*SS],fill=MORTAR)
for r,y in enumerate(range(520*SS,1700*SS,120*SS)):
    off=(r%2)*110*SS
    for x in range(-200*SS+off,W*SS,220*SS): d.rectangle([x,y,x+8*SS,y+120*SS],fill=MORTAR)
# tuz damlaları geri sekiyor
for i in range(6):
    x=(150+i*150)*SS; y=(900+(i%3)*160)*SS
    d.ellipse([x-14*SS,y-14*SS,x+14*SS,y+14*SS],fill=(150,220,255)); d.line([(x+20*SS,y-20*SS),(x+70*SS,y-70*SS)],fill=(150,220,255),width=5*SS)
caption(d,['Suyla','bile','sertleşen','harç'],{'sertleşen':MORTAR,'harç':MORTAR})
label(d,'HORASAN HARCI',(460*SS,1048*SS),(300,1460),MORTAR); label(d,'KİREÇ + KİREMİT KIRIĞI',(700*SS,1288*SS),(560,1780),WHITE)
badge(d,'12. YÜZYIL'); brand(d); out.append(fin(im))
# 4 yangın
im=bg(True); d=ImageDraw.Draw(im); rubble(d,1); rock(d); top,lt=tower(d,stone=False,wall_h=300); waves(d)
for i in range(40):
    random.seed(100+i); x=540*SS+random.randint(-200,200)*SS; y=lt+random.randint(-80,380)*SS; r=random.randint(20,60)*SS
    d.ellipse([x-r,y-r*1.5,x+r,y+r*.5],fill=random.choice([(255,90,20),(255,160,30),(230,40,20)]))
im=glow(im,(540*SS,lt+120*SS),320*SS,(255,110,30),140); d=ImageDraw.Draw(im)
caption(d,['1721:','kule','yanıyor'],{'1721:':RED,'yanıyor':RED}); badge(d,'1721')
label(d,'AHŞAP FENER',(590*SS,lt),(900,700),(255,160,30)); brand(d); out.append(fin(im))
# 5 final katmanlar
im=bg(); d=ImageDraw.Draw(im); rubble(d,1); rock(d); top,lt=tower(d,stone=True,wall_h=300); waves(d)
im=glow(im,(540*SS,lt),120*SS,YEL,120); d=ImageDraw.Draw(im)
caption(d,['2.500','yılın','çözümleri'],{'2.500':YEL})
label(d,'OSMANLI TAŞ KULE (1725-1832)',(600*SS,top+200*SS),(1000,640),(214,206,190))
label(d,'TAŞ KALKAN',(820*SS,1230*SS),(760,1450),STONE); label(d,'KAYA (MÖ 5. YY GÜMRÜK)',(560*SS,1420*SS),(560,1770),WHITE)
badge(d,'BUGÜN',(40,120,90)); brand(d); out.append(fin(im))
for i,o in enumerate(out,1): o.save(f'kk_{i}.png')
# yan yana pafta
tw=432; th=768; sheet=Image.new('RGB',(tw*5+60,th+40),(18,18,22))
for i,o in enumerate(out): sheet.paste(o.resize((tw,th),Image.LANCZOS),(10+i*(tw+10),20))
sheet.save('kiz-kulesi-2d-onizleme.jpg',quality=90)
