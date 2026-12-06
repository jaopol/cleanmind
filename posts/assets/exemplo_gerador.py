from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, sys
W,H=1080,1350
BG1=(46,57,66); BG2=(66,80,92); CYAN=(132,231,254); BLUE=(108,175,220); WHITE=(245,248,250); MUTED=(176,192,204)
F="/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf"
def font(w,s): return ImageFont.truetype(F%w,s)

# extract logo (white + cyan marks) as transparent PNG
src=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
lum=src.mean(axis=2)
a=np.clip((lum-110)/(200-110),0,1)
cyan=(src[:,:,2]-src[:,:,0])>60
a=np.maximum(a,cyan*1.0)
rgba=np.dstack([src,a*255]).astype(np.uint8)
logo=Image.fromarray(rgba,'RGBA')
icon=logo.crop((310,195,720,590)); word=logo.crop((180,620,850,770))
icon.save('posts/icon.png'); word.save('posts/wordmark.png')

def base():
    im=Image.new('RGB',(W,H),BG1); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; c=tuple(int(BG2[i]*(1-t)+BG1[i]*t) for i in range(3)); d.line([(0,y),(W,y)],fill=c)
    glow=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(glow)
    g.ellipse((700,-200,1300,400),fill=CYAN+(40,)); glow=glow.filter(ImageFilter.GaussianBlur(120))
    im=Image.alpha_composite(im.convert('RGBA'),glow)
    return im
def footer(im):
    w=word.resize((int(word.width*0.42),int(word.height*0.42)),Image.LANCZOS)
    ic=icon.resize((70,int(70*icon.height/icon.width)),Image.LANCZOS)
    x=80; y=H-130
    im.alpha_composite(ic,(x,y)); im.alpha_composite(w,(x+90,y+5))
    d=ImageDraw.Draw(im); d.text((W-80,y+38),"@cleanmindapp",font=font("Regular",28),fill=MUTED,anchor="rm")
def wrap(d,text,f,maxw):
    out=[]
    for para in text.split("\n"):
        line=""
        for w in para.split():
            t=(line+" "+w).strip()
            if d.textlength(t,font=f)<=maxw: line=t
            else: out.append(line); line=w
        out.append(line)
    return out
def block(d,y,text,f,fill,maxw=920,gap=1.25,x=80):
    for l in wrap(d,text,f,maxw):
        d.text((x,y),l,font=f,fill=fill); y+=int(f.size*gap)
    return y
def tag(d,y,txt):
    f=font("Medium",30); w=d.textlength(txt,font=f)
    d.rounded_rectangle((80,y,80+w+48,y+58),radius=29,outline=CYAN,width=3)
    d.text((104,y+29),txt,font=f,fill=CYAN,anchor="lm"); return y+100

# Post 1 - apresentação
im=base(); d=ImageDraw.Draw(im)
big=icon.resize((220,int(220*icon.height/icon.width)),Image.LANCZOS); im.alpha_composite(big,(80,110))
y=tag(d,370,"Conheça o CleanMind")
y=block(d,y,"Cada dia limpo é uma nova conquista.",font("Bold",78),WHITE,gap=1.15)
y+=30
y=block(d,y,"Um app gratuito e sem anúncios para acompanhar sua recuperação, um dia de cada vez.",font("Regular",36),MUTED)
y+=40
for item in ["Contador de dias limpos","Check-ins emocionais diários","Desafios de 7 a 90 dias","Comunidade de apoio"]:
    d.ellipse((84,y+16,100,y+32),fill=CYAN); d.text((124,y),item,font=font("Medium",36),fill=WHITE); y+=62
footer(im); im.convert('RGB').save('posts/post1.png')

# Post 2 - dica: gatilho / onda
im=base(); d=ImageDraw.Draw(im)
y=tag(d,280,"Dica prática")
y=block(d,y,"A vontade vem como uma onda.\nE toda onda passa.",font("Bold",72),WHITE,gap=1.15)
y+=40
steps=[("1","Pare e perceba","Dê nome ao que está sentindo, sem se culpar."),("2","Espere 15 minutos","Respire fundo e mude de ambiente."),("3","Registre","Anote o gatilho no seu check-in.")]
for n,t,s in steps:
    d.ellipse((80,y,148,y+68),fill=CYAN); d.text((114,y+34),n,font=font("Bold",36),fill=BG1,anchor="mm")
    d.text((176,y-2),t,font=font("Medium",40),fill=WHITE)
    yy=block(d,y+52,s,font("Regular",32),MUTED,maxw=820,x=176); y=yy+36
footer(im); im.convert('RGB').save('posts/post2.png')

# Post 3 - recaída sem julgamento
im=base(); d=ImageDraw.Draw(im)
y=tag(d,380,"Lembrete do dia")
y=block(d,y,"Uma recaída não apaga o caminho que você já percorreu.",font("Bold",76),WHITE,gap=1.15)
y+=50
d.rectangle((80,y,88,y+170),fill=CYAN)
block(d,y,"Recomeçar também é coragem. O que importa é o próximo passo, e ele pode ser dado hoje.",font("Regular",38),MUTED,maxw=860,x=116)
footer(im); im.convert('RGB').save('posts/post3.png')
