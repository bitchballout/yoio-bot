#!/usr/bin/env python3
# Prints 13.17 Material You renderizados por codigo (PIL) a partir
# das cores/raios reais do MainActivity M3. NAO sao foto do aparelho.
import os
from PIL import Image, ImageDraw, ImageFont
W,H,DP=1080,2340,3
HOME=os.path.expanduser("~"); OUT=os.path.join(HOME,"workspace/yoio-lojas/prints-m3-13-17")
AV=os.path.join(HOME,"workspace/android-build/yoio-native/res/drawable-nodpi/yoio_avatar.png")
F="/usr/share/fonts/truetype/noto/NotoSans-%s.ttf"
def font(s,b=False): return ImageFont.truetype(F%("Bold" if b else "Regular"),int(s*DP))
LIGHT=dict(bg=(247,250,245),surf=(238,244,237),tonal=(205,238,204),text=(24,29,24),muted=(86,96,86),acc=(46,125,50),onacc=(255,255,255),neon=(150,255,116))
DARK=dict(bg=(18,20,18),surf=(34,38,34),tonal=(38,66,42),text=(238,242,238),muted=(178,186,178),acc=(165,214,167),onacc=(10,40,14),neon=(150,255,116))
def rr(d,box,r,fill): d.rounded_rectangle(box,radius=r*DP,fill=fill)
def txt(d,x,y,s,size,c,b=False,anchor=None): d.text((x*DP,y*DP),s,font=font(size,b),fill=c,anchor=anchor)
def avatar(im,cx,cy,size):
    a=Image.open(AV).convert("RGB").resize((size*DP,size*DP))
    m=Image.new("L",(size*DP,size*DP),0); ImageDraw.Draw(m).rounded_rectangle([0,0,size*DP,size*DP],radius=int(size*0.28*DP),fill=255)
    im.paste(a,(int((cx-size/2)*DP),int((cy-size/2)*DP)),m)
def wrap(d,s,size,maxw,b=False):
    words=s.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=font(size,b))<=maxw*DP: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def bubble(d,im,y,s,c,user):
    lines=wrap(d,s,16,230); h=len(lines)*23+24
    w=max(d.textlength(l,font=font(16)) for l in lines)/DP+32
    x=340-w if user else 20
    # cantos variados aproximados
    rr(d,[x*DP,y*DP,(x+w)*DP,(y+h)*DP],28,c['tonal'] if user else c['surf'])
    d.rectangle([x*DP,(y+h-28)*DP,(x+28)*DP,(y+h)*DP],fill=c['tonal'] if user else c['surf']) if not user else None
    for i,l in enumerate(lines): txt(d,x+16,y+12+i*23,l,16,c['text'])
    return y+h+14
def nav(d,c,sel=0):
    d.rectangle([0,(780-76)*DP,W,H],fill=c['surf'])
    items=[("≡","Conversas"),("+","Nova conversa"),("◉","Configurações")]
    for i,(ic,lb) in enumerate(items):
        cx=60+i*120
        if i==sel: rr(d,[(cx-32)*DP,(780-68)*DP,(cx+32)*DP,(780-40)*DP],999,c['tonal'])
        txt(d,cx,780-66,ic,18,c['acc'] if i==sel else c['muted'],True,"ma")
        txt(d,cx,780-36,lb,11,c['text'] if i==sel else c['muted'],i==sel,"ma")
def conversa(c,name):
    im=Image.new("RGB",(W,H),c['bg']); d=ImageDraw.Draw(im)
    rr(d,[14*DP,14*DP,62*DP,62*DP],999,c['tonal']); txt(d,38,26,"≡",20,c['text'],False,"ma")
    avatar(im,180,38,40)
    rr(d,[298*DP,14*DP,346*DP,62*DP],999,c['surf']); txt(d,322,24,"+",24,c['text'],True,"ma")
    y=110
    y=bubble(d,im,y,"eu dormi nada hj",c,True)
    y=bubble(d,im,y,"descansa um pouco, sem pressa. eu guardo o assunto pra depois.",c,False)
    y=bubble(d,im,y,"meu gato dormiu no sofa o dia todo",c,True)
    y=bubble(d,im,y,"Gato dorme no sofa porque casa fica quietinha.",c,False)
    y=bubble(d,im,y,"concordo",c,True)
    y=bubble(d,im,y,"concordo. tá certo isso aí.",c,False)
    # chips
    for i,(s,sel) in enumerate([("Leve",False),("Normal",True),("Max",False)]):
        x=20+i*92; rr(d,[x*DP,y*DP,(x+82)*DP,(y+38)*DP],999,c['acc'] if sel else c['tonal'])
        txt(d,x+41,y+8,s,14,c['onacc'] if sel else c['text'],True,"ma")
    # FAB
    d.ellipse([(360-78)*DP,(780-228)*DP,(360-18)*DP,(780-168)*DP],fill=c['acc'])
    txt(d,360-48,780-216,"+",30,c['onacc'],True,"ma")
    # composer
    rr(d,[16*DP,(780-150)*DP,344*DP,(780-92)*DP],28,c['surf'])
    txt(d,36,780-132,"Mensagem",16,c['muted'])
    d.ellipse([292*DP,(780-146)*DP,340*DP,(780-98)*DP],fill=c['acc'])
    txt(d,316,780-136,"↑",22,c['onacc'],True,"ma")
    nav(d,c,0)
    im.save(os.path.join(OUT,name)); print(name)
def config(c,name):
    im=Image.new("RGB",(W,H),c['bg']); d=ImageDraw.Draw(im)
    rr(d,[14*DP,14*DP,62*DP,62*DP],999,c['tonal']); txt(d,38,26,"←",20,c['text'],False,"ma")
    txt(d,76,22,"Configurações",27,c['text'],True)
    rows=[("Personalização do Bot","19 funções para ajustar o jeito do yoio"),("Modelo","Normal · o equilíbrio de sempre"),("Tema","Sistema"),("Cor de destaque","Material You (sistema + neon)"),("País / idioma","Brasil · PT"),("O que eu lembro de tu","Ver e apagar memória item a item"),("Minha senha","Senha atual salva neste aparelho"),("Sair da conta","funções de conta, sessão e dados locais")]
    y=96
    for t,v in rows:
        rr(d,[18*DP,y*DP,342*DP,(y+76)*DP],28,c['surf'])
        txt(d,36,y+14,t,16,c['text'],True); txt(d,36,y+42,v,13,c['muted'])
        y+=88
    nav(d,c,2); im.save(os.path.join(OUT,name)); print(name)
def login(c,name):
    im=Image.new("RGB",(W,H),c['bg']); d=ImageDraw.Draw(im)
    avatar(im,180,150,110)
    txt(d,180,235,"yoio",44,c['text'],True,"ma")
    txt(d,180,300,"um bot semi-inteligência, eu acho...",17,c['text'],False,"ma")
    for i,hint in enumerate(["Username","Senha (conta real no banco)"]):
        y=360+i*76; rr(d,[28*DP,y*DP,332*DP,(y+60)*DP],24,c['surf']); txt(d,48,y+18,hint,16,c['muted'])
    rr(d,[28*DP,512*DP,332*DP,568*DP],999,c['tonal']); txt(d,180,528,"Gerar senha",16,c['text'],True,"ma")
    rr(d,[28*DP,584*DP,332*DP,644*DP],999,c['acc']); txt(d,180,602,"Continuar",17,c['onacc'],True,"ma")
    txt(d,180,676,"Conta real no banco: só username + senha, sem e-mail.",12,c['muted'],False,"ma")
    im.save(os.path.join(OUT,name)); print(name)
conversa(LIGHT,"1-conversa-claro.png"); conversa(DARK,"2-conversa-escuro.png")
config(LIGHT,"3-configuracoes.png"); login(LIGHT,"4-login.png")
