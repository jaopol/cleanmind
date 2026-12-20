"""Silhuetas CleanMind: personagem anônima em grafite com luz quente atrás."""
from PIL import Image, ImageDraw, ImageFilter
import math
W,H=1080,1350
INK=(38,47,56)          # silhueta
WARM=(232,212,176)      # luz quente
CYAN=(132,231,254)

def glow(im,cx,cy,r,color=WARM,alpha=150):
    g=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(g)
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=color+(alpha,))
    g=g.filter(ImageFilter.GaussianBlur(r*0.45)); im.alpha_composite(g)

def _shape(size, draw_fn, blur=1.2):
    m=Image.new('L',size,0); draw_fn(ImageDraw.Draw(m))
    return m.filter(ImageFilter.GaussianBlur(blur))

def paste_mask(im,mask,color=INK,rim=None):
    if rim:  # contorno de luz suave
        r=mask.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(6))
        layer=Image.new('RGBA',im.size,rim+(0,)); layer.putalpha(r.point(lambda v:int(v*0.55)))
        im.alpha_composite(layer)
    layer=Image.new('RGBA',im.size,color+(0,)); layer.putalpha(mask); im.alpha_composite(layer)

def costas(im,cx=540,top=760,s=1.0,rim=WARM):
    """De costas, olhando para a luz (como no vídeo)."""
    def f(d):
        hr=95*s; hy=top+hr
        d.ellipse((cx-hr*0.9,top,cx+hr*0.9,top+2*hr),fill=255)
        d.polygon([(cx-55*s,hy+60*s),(cx+55*s,hy+60*s),(cx+70*s,hy+150*s),(cx-70*s,hy+150*s)],fill=255)
        sh=hy+150*s
        d.rounded_rectangle((cx-300*s,sh,cx+300*s,H+200),radius=int(170*s),fill=255)
        d.polygon([(cx-80*s,sh-10),(cx+80*s,sh-10),(cx+300*s,sh+130*s),(cx-300*s,sh+130*s)],fill=255)
    paste_mask(im,_shape(im.size,f),rim=rim)

def cabeca_baixa(im,cx=540,ground=1180,s=1.0,rim=WARM):
    """Sentada no chão de perfil, abraçando os joelhos, cabeça baixa (momento difícil)."""
    def f(d):
        G=ground
        P=lambda x,y:(cx+x*s,G-y*s)
        d.polygon([P(-190,0),P(-205,120),P(-185,230),P(-130,320),P(-60,370),P(10,385),
                   P(90,360),P(170,330),P(215,280),P(225,200),P(235,0)],fill=255)
        d.ellipse((cx-5*s,G-470*s,cx+150*s,G-320*s),fill=255)   # cabeça apoiada nos joelhos
        d.ellipse((cx+120*s,G-360*s,cx+250*s,G-240*s),fill=255)  # joelhos
        d.rectangle((0,G-4,W,H+50),fill=255)                       # chão
    paste_mask(im,_shape(im.size,f),rim=rim)

def caminhando(im,cx=540,base=1150,s=1.0,rim=WARM,passo=0.0):
    """Figura de corpo inteiro caminhando rumo à luz."""
    def f(d):
        h=520*s; hr=h*0.075; top=base-h
        d.ellipse((cx-hr,top,cx+hr,top+2*hr),fill=255)
        nt=top+2*hr+6*s; sw=h*0.13
        d.polygon([(cx-sw,nt+20*s),(cx+sw,nt+20*s),(cx+sw*0.8,nt+h*0.40),(cx-sw*0.8,nt+h*0.40)],fill=255)
        d.ellipse((cx-sw,nt,cx+sw,nt+60*s),fill=255)
        hip=nt+h*0.38; lw=h*0.055
        for sgn in (-1,1):
            fx=cx+sgn*h*0.12*(0.6+passo)
            d.line([(cx+sgn*lw,hip),(fx,base)],fill=255,width=int(lw*1.9))
            ax=cx+sgn*sw*0.95; hx=cx+sgn*sw*1.25
            d.line([(ax,nt+30*s),(hx,hip+h*0.02)],fill=255,width=int(lw*1.4))
    paste_mask(im,_shape(im.size,f,1.0),rim=rim)

def chao(im,y,color=INK):
    d=ImageDraw.Draw(im); d.rectangle((0,y,W,H),fill=color+(255,))

def bracos_abertos(im,cx=540,base=1160,s=1.0,rim=WARM):
    """Em pé, braços abertos (conquista/marco)."""
    def f(d):
        h=520*s; hr=h*0.075; top=base-h
        d.ellipse((cx-hr,top,cx+hr,top+2*hr),fill=255)
        nt=top+2*hr+6*s; sw=h*0.13; lw=h*0.055
        d.ellipse((cx-sw,nt,cx+sw,nt+60*s),fill=255)
        d.polygon([(cx-sw,nt+20*s),(cx+sw,nt+20*s),(cx+sw*0.8,nt+h*0.40),(cx-sw*0.8,nt+h*0.40)],fill=255)
        hip=nt+h*0.38
        for sgn in (-1,1):
            d.line([(cx+sgn*lw,hip),(cx+sgn*h*0.09,base)],fill=255,width=int(lw*1.9))
            d.line([(cx+sgn*sw,nt+30*s),(cx+sgn*h*0.42,nt-h*0.18)],fill=255,width=int(lw*1.4))
            d.ellipse((cx+sgn*h*0.42-lw*0.9,nt-h*0.18-lw*0.9,cx+sgn*h*0.42+lw*0.9,nt-h*0.18+lw*0.9),fill=255)
    paste_mask(im,_shape(im.size,f,1.0),rim=rim)

def com_celular(im,cx=540,top=760,s=1.0,rim=WARM):
    """De perfil, olhando o celular (posts sobre o app). A tela emite luz ciano."""
    def f(d):
        hr=90*s
        d.ellipse((cx-hr,top,cx+hr,top+2*hr),fill=255)
        d.ellipse((cx+hr*0.6,top+hr*0.9,cx+hr*1.15,top+hr*1.4),fill=255)  # nariz/queixo leve
        nt=top+2*hr-10*s
        d.polygon([(cx-50*s,nt),(cx+40*s,nt),(cx+60*s,nt+90*s),(cx-70*s,nt+90*s)],fill=255)
        d.rounded_rectangle((cx-230*s,nt+70*s,cx+150*s,H+200),radius=int(150*s),fill=255)
        # braço dobrado segurando celular
        d.line([(cx+60*s,nt+200*s),(cx+230*s,nt+120*s)],fill=255,width=int(60*s))
    paste_mask(im,_shape(im.size,f),rim=rim)
    # tela do celular
    px,py=int(cx+215*s),int(top+2*90*s-10*s+60*s)
    glow(im,px+10,py+30,int(120*s),CYAN,110)
    d=ImageDraw.Draw(im); d.rounded_rectangle((px,py,px+int(28*s),py+int(60*s)),radius=6,fill=CYAN+(255,))

def degraus(im,x0=180,ground=1165,w=240,dh=85,n=3,rim=WARM):
    """Escada de degraus subindo para a direita (progresso/marcos). Retorna [(cx,topo)] de cada degrau."""
    tops=[]
    def f(d):
        for i in range(n):
            top=ground-dh*(i+1); x=x0+i*w
            d.rectangle((x,top,x+w+2,ground+5),fill=255); tops.append((x+w//2,top))
        d.rectangle((0,ground,W,H+50),fill=255)
    paste_mask(im,_shape(im.size,f,1.0),rim=rim)
    return tops

def grupo(im,cx=540,ground=1165,s=1.0,rim=WARM):
    """Três pessoas de costas, lado a lado, diante da luz (comunidade/apoio)."""
    for dx,top,k in ((-285,ground-345*s,0.72),(290,ground-375*s,0.76),(0,ground-440*s,0.86)):
        costas(im,cx=cx+dx*s,top=top,s=s*k,rim=rim)
    chao(im,ground)

def banco(im,cx=540,ground=1165,s=1.0,pessoa=-95,rim=WARM):
    """Pessoa sentada num banco, de costas, olhando a luz (descanso/pausa). pessoa = deslocamento no banco."""
    def corpo(d):
        px=cx+pessoa*s; G=ground; hr=50*s; top=G-455*s
        d.ellipse((px-hr*0.9,top,px+hr*0.9,top+2*hr),fill=255)
        d.rectangle((px-27*s,top+75*s,px+27*s,top+130*s),fill=255)
        d.polygon([(px-27*s,top+104*s),(px+27*s,top+104*s),(px+85*s,top+142*s),(px-85*s,top+142*s)],fill=255)
        d.rounded_rectangle((px-108*s,top+118*s,px+108*s,G-110*s),radius=int(58*s),fill=255)
        for sg in (-1,1):  # pernas abaixo do assento
            d.line([(px+sg*42*s,G-115*s),(px+sg*42*s,G+4)],fill=255,width=int(40*s))
    def assento(d):
        G=ground; L=cx-300*s; R=cx+300*s
        for a,b in ((262,212),(198,148),(118,92)):  # ripas do encosto e assento
            d.rounded_rectangle((L,G-a*s,R,G-b*s),radius=int(8*s),fill=255)
        for x in (L+45*s,R-45*s):
            d.rectangle((x-11*s,G-255*s,x+11*s,G+4),fill=255)
        d.rectangle((0,G,W,H+50),fill=255)
    def f(d): corpo(d); assento(d)
    paste_mask(im,_shape(im.size,f,1.0),rim=rim)


def montanha(im,cx=600,topo=890,ground=1175,rim=WARM,fundo=(58,70,80)):
    """Montanha com cume plano em (cx,topo) e uma serra mais clara ao fundo (grandes marcos)."""
    def serra(d):
        d.polygon([(0,ground-70),(150,ground-165),(270,ground-90),(400,ground-60),(560,ground-60),
                   (800,ground-120),(930,ground-200),(W,ground-120),(W,H),(0,H)],fill=255)
    def pico(d):
        k=ground-topo
        d.polygon([(cx-60,topo),(cx+60,topo),(cx+125,topo+k*0.24),(cx+190,topo+k*0.33),(cx+300,topo+k*0.70),
                   (cx+430,ground),(cx-520,ground),(cx-370,topo+k*0.74),(cx-275,topo+k*0.60),
                   (cx-170,topo+k*0.30),(cx-115,topo+k*0.22)],fill=255)
        d.rectangle((0,ground,W,H+50),fill=255)
    paste_mask(im,_shape(im.size,serra,1.5),color=fundo)
    paste_mask(im,_shape(im.size,pico,1.0),rim=rim)
