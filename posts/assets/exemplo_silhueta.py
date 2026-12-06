import sys; sys.path.insert(0,'posts/assets')
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from silhuetas import *
F="/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf"
def font(w,s): return ImageFont.truetype(F%w,s)
BG1=(46,57,66); BG2=(66,80,92); WHITE=(245,248,250); MUTED=(176,192,204)
icon=Image.open('posts/assets/icon.png'); word=Image.open('posts/assets/wordmark.png')
def base():
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(BG2[i]*(1-t)+BG1[i]*t) for i in range(3)))
    return im.convert('RGBA')
def footer(im):
    w=word.resize((int(word.width*0.42),int(word.height*0.42)),Image.LANCZOS)
    ic=icon.resize((70,int(70*icon.height/icon.width)),Image.LANCZOS); y=H-130
    im.alpha_composite(ic,(80,y)); im.alpha_composite(w,(170,y+5))
    ImageDraw.Draw(im).text((W-80,y+38),"@cleanmindapp",font=font("Regular",28),fill=MUTED,anchor="rm")
def wrap(d,text,f,maxw):
    out=[]
    for para in text.split("\n"):
        line=""
        for w_ in para.split():
            t=(line+" "+w_).strip()
            if d.textlength(t,font=f)<=maxw: line=t
            else: out.append(line); line=w_
        out.append(line)
    return out
def center_block(d,y,text,f,fill,gap=1.18):
    for l in wrap(d,text,f,920):
        d.text((W//2,y),l,font=f,fill=fill,anchor="ma"); y+=int(f.size*gap)
    return y
def tag(d,y,txt):
    f=font("Medium",30); w=d.textlength(txt,font=f); x=(W-w-48)/2
    d.rounded_rectangle((x,y,x+w+48,y+58),radius=29,outline=CYAN,width=3)
    d.text((W//2,y+29),txt,font=f,fill=CYAN,anchor="mm"); return y+95

def post(fname,tg,title,sub,pose):
    im=base(); pose(im); d=ImageDraw.Draw(im)
    y=tag(d,110,tg); y=center_block(d,y,title,font("Bold",64),WHITE)
    if sub: center_block(d,y+18,sub,font("Regular",34),MUTED,1.3)
    footer(im); im.convert('RGB').save(fname)

if __name__=='__main__':
    def p1(im): glow(im,540,880,430); cabeca_baixa(im,cx=500,ground=1185,s=1.0)
    post('s1.png',"Lembrete do dia","Dias difíceis também fazem parte do caminho.","Respira. Amanhã é uma nova chance.",p1)
    def p2(im): glow(im,540,760,380,alpha=170); chao(im,1150); caminhando(im,cx=540,base=1152,s=0.75,passo=0.3)
    post('s2.png',"Um dia de cada vez","Não precisa ver o caminho inteiro.","Só o próximo passo.",p2)
    def p3(im): glow(im,540,720,420,alpha=180); chao(im,1160); bracos_abertos(im,cx=540,base=1162,s=0.85)
    post('s3.png',"Marco de 30 dias","30 dias limpos.\nIsso é seu.","Comemore cada conquista.",p3)
    def p4(im): glow(im,420,800,380,alpha=120); com_celular(im,cx=440,top=720,s=1.0)
    post('s4.png',"Check-in diário","Como você está hoje?","Registrar o que sente é o primeiro passo para entender seus gatilhos.",p4)
    def p5(im): glow(im,540,880,430,alpha=170); costas(im,cx=540,top=760,s=1.0)
    post('s5.png',"Recomeço","Recomeçar é uma escolha.","E você pode fazer ela hoje.",p5)
