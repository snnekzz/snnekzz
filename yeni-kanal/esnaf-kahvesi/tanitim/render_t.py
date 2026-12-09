import math, subprocess, wave, sys
from PIL import Image, ImageDraw, ImageFont
G='/home/user/snnekzz/yeni-kanal/esnaf-kahvesi/gorseller/'
F='/tmp/is/calis/'
W,H,FPS=1080,1920,30
IMG={k:Image.open(G+v).convert('RGB') for k,v in dict(m='mekan-kahvehane.png',s1='b01-sahne1.png',s2='b01-sahne2.jpg',s3='b01-sahne3.jpg',s4='b01-sahne4.jpg',s5='b01-sahne5.jpg').items()}
COL={'RIZA':(40,150,240),'BAYRAM':(229,36,59),'SELİM':(150,90,230),'HAYRİ':(230,120,50),'NAİL':(255,190,40)}
TITLE={'RIZA':'KAHVECİ RIZA','BAYRAM':'KASAP BAYRAM','SELİM':'BERBER SELİM','HAYRİ':'HAYRİ AMCA · EMEKLİ MANAV','NAİL':'KUYUMCU NAİL'}
LINES=[(0.4,'1_riza','RIZA','Hoş geldin. Burası *Esnaf Kahvesi.* Otur bakalım… çay geliyor.'),
       (6.7,'2_bayram','BAYRAM','Ben Kasap Bayram! Kim bağırıyor diyorsan… *O BENİM!*'),
       (11.55,'3_selim','SELİM','Ben Berber Selim. *Duydunuz mu?* Daha bir şey olmadı… ama olacak.'),
       (17.2,'4_hayri','HAYRİ','Ha? *Kamera* mı? Ben Hayri. Manavdım… şimdi emekliyim. Ne dedin?'),
       (25.55,'5_nail','NAİL','Kuyumcu Nail. Altın, dolar, borsa… sorun bana. Ama önce *ücretini* konuşalım.'),
       (31.95,'6_riza','RIZA','Her gün buradayız. *Abone ol…* çayın soğumasın.')]
DUR={}
for s,f,_,_ in LINES:
    with wave.open(f'/tmp/ek2/ses/{f}.wav') as w: DUR[f]=w.getnframes()/w.getframerate()
TOTAL=38.5
# (start,end,img, (cx,cy,z) start, (cx,cy,z) end)
SHOTS=[(0,1.5,'m',(.5,.5,1.0),(.5,.5,1.12)),
       (1.5,6.55,'s5',(.72,.48,1.55),(.74,.46,1.7)),
       (6.55,11.4,'s3',(.42,.6,1.3),(.42,.58,1.45)),
       (11.4,17.0,'s1',(.83,.5,1.9),(.83,.48,2.05)),
       (17.0,25.4,'s2',(.56,.62,1.05),(.56,.6,1.3)),
       (25.4,31.8,'s4',(.42,.66,1.35),(.42,.64,1.5)),
       (31.8,TOTAL,'s5',(.5,.55,1.25),(.5,.55,1.0))]
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def lerp(a,b,x): return a+(b-a)*x
def view(t):
    for a,b,k,p0,p1 in SHOTS:
        if a<=t<b: break
    u=ease((t-a)/(b-a)) if k!='s5' or a>30 else ease((t-a)/(b-a))
    if a>30: u=ease((t-a)/1.2)
    cx,cy,z=(lerp(p0[i],p1[i],u) for i in range(3))
    im=IMG[k]; iw,ih=im.size; cw=iw/z; ch=cw*16/9
    if ch>ih: ch=ih; cw=ch*9/16
    sh=10 if 10.5<t<11.1 else 0
    x0=min(max(cx*iw-cw/2+sh*math.sin(t*90)*cw/W,0),iw-cw); y0=min(max(cy*ih-ch/2+sh*math.cos(t*70)*ch/H,0),ih-ch)
    return im.resize((W,H),Image.BICUBIC,box=(x0,y0,x0+cw,y0+ch))
FN=ImageFont.truetype(F+'mont900.ttf',60); FS=ImageFont.truetype(F+'mont900.ttf',44); FB=ImageFont.truetype(F+'mont900.ttf',110)
def wrap(text,maxw):
    lines=[[]]
    for tk in text.split(' '):
        trial=' '.join(lines[-1]+[tk]).replace('*','')
        if lines[-1] and FN.getlength(trial)>maxw: lines.append([tk])
        else: lines[-1].append(tk)
    return lines
def fade(lay,a):
    if a<1: lay.putalpha(lay.getchannel('A').point(lambda v:int(v*a)))
    return lay
def subtitle(img,t):
    cur=None
    for L in LINES:
        if L[0]-0.05<=t<=L[0]+DUR[L[1]]+0.25: cur=L
    if not cur: return
    s,f,spk,txt=cur; a=min(1,(t-s+0.05)/0.15)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); c=COL[spk]
    y=230; tt=TITLE[spk]; tw=FS.getlength(tt)
    sc=min(1,(t-s+0.05)/0.2)
    d.rounded_rectangle((W/2-tw/2-34,y,W/2+tw/2+34,y+80),radius=20,fill=c+(255,),outline=(255,255,255,255),width=5)
    d.text((W/2,y+40),tt,font=FS,fill=(255,255,255),anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
    y+=115
    for ln in wrap(txt,940):
        words=[(w.replace('*',''),'*' in w) for w in ln]
        total=FN.getlength(' '.join(w for w,_ in words))+14*sum(h for _,h in words); x=W/2-total/2
        for w,hl in words:
            wl=FN.getlength(w)
            if hl: d.rounded_rectangle((x-10,y-6,x+wl+10,y+74),radius=12,fill=(255,214,0,255),outline=(0,0,0,255),width=4)
            d.text((x,y),w,font=FN,fill=(20,20,20) if hl else (255,255,255),stroke_width=0 if hl else 7,stroke_fill=(0,0,0))
            x+=wl+FN.getlength(' ')+(14 if hl else 0)
        y+=84
    img.alpha_composite(fade(lay,a))
def title(img,t):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    if t<1.6:
        a=min(1,t/.25)*(1-max(0,(t-1.3)/.3))
        d.text((W/2,820),'ESNAF',font=FB,fill=(255,214,0),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
        d.text((W/2,950),'KAHVESİ',font=FB,fill=(255,255,255),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
        img.alpha_composite(fade(lay,a))
    elif t>36.3:
        a=min(1,(t-36.3)/.3)
        d.text((W/2,1380),'ESNAF KAHVESİ',font=FB,fill=(255,214,0),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
        s='ABONE OL ☕'.replace(' ☕',''); tw=FN.getlength(s)
        d.rounded_rectangle((W/2-tw/2-40,1480,W/2+tw/2+40,1580),radius=22,fill=(229,36,59,255),outline=(255,255,255,255),width=5)
        d.text((W/2,1530),s,font=FN,fill=(255,255,255),anchor='mm')
        d.text((W/2,1650),'Her hafta yeni bölüm',font=FS,fill=(255,255,255),anchor='mm',stroke_width=5,stroke_fill=(0,0,0))
        img.alpha_composite(fade(lay,a))
def frame(t):
    img=view(t).convert('RGBA')
    v=Image.new('RGBA',(W,H),(0,0,0,0)); dv=ImageDraw.Draw(v)
    for y in range(0,600): dv.line([(0,y),(W,y)],fill=(0,0,0,int(130*(1-y/600)**1.5)))
    img.alpha_composite(v); subtitle(img,t); title(img,t)
    return img.convert('RGB')
if sys.argv[1]=='still':
    for tt in sys.argv[2:]: frame(float(tt)).save(f'/tmp/ek2/st_{tt}.png')
else:
    a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); p.wait()
