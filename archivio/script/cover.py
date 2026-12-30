import subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
# key: src clip, time, crop cx, linee (testo, colore), sottotitolo
C={
'00_capodanno':('/home/user/rivoluzione_v2_con_base.mp4','mk/41786.mp4',None,.4,["CHE DISASTRO","SEI A","CAPODANNO?"],"7 casi umani, uno sei tu"),
'01_primo_gennaio':(0,'mk/1991.mp4',9.2,.38,["TU, OGGI,","ALLE 15:40"],"danni del primo gennaio"),
'02_parenti':(0,'mk/41759.mp4',9.5,.5,["“ALLORA, LA","FIDANZATINA?”"],"pranzo coi parenti, sopravvissuti: 0"),
'03_gaming':(0,'mk/33872.mp4',6,.5,["0 KILL,","COLPA","DEL MOUSE"],"tipi di disagiati in ranked"),
'04_palestra':(0,'mk/52084.mp4',6,.55,["ISCRITTO","DA IERI,","GIÀ COACH"],"palestra a gennaio: il documentario"),
'05_situationship':(0,'mk/1552.mp4',4,.5,["TI HA SCRITTO","“AHAH”","DOPO 9 ORE"],"situationship: bollettino di guerra"),
'06_epifania':(0,'mk/52299.mp4',15,.5,["87 PAGINE","ENTRO","DOMANI"],"6 gennaio, panico generale"),
'07_rientro':(0,'mk/41785.mp4',7.6,.5,["PRIMA ORA,","GIÀ MORTI"],"rientro a scuola: prime vittime")}
def ft(s,w):
    f=ImageFont.truetype('font/t.ttf',s); f.set_variation_by_axes([36,100,w,0]); return f
def make(k):
    v,src,t,cx,L,sub=C[k]; v=v or f'/home/user/settimana_1/{k}_con_base.mp4'
    if t is None: t=float(sys.argv[2]) if len(sys.argv)>2 else 2.5
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',src,'-frames:v','1','-vf',f'scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920:(iw-1080)*{cx}:0,eq=contrast=1.15:saturation=1.3:gamma={dict([("01_primo_gennaio",1.6),("04_palestra",1.3)]).get(k,1.1)}',f'wk/c_{k}.png'],check=True)
    im=Image.open(f'wk/c_{k}.png').convert('RGB')
    g=Image.new('L',(1,1920)); [g.putpixel((0,y),int(max(0,min(1,(y-850)/350))*205)) for y in range(1920)]
    im.paste((0,0,0),(0,0),g.resize((1080,1920))); d=ImageDraw.Draw(im)
    s=190
    while max(d.textlength(x,font=ft(s,900)) for x in L)>960: s-=4
    y=1500-len(L)*s
    for i,x in enumerate(L): d.text((540,y+i*s*1.0),x,font=ft(s,900),fill='#ffe600' if i<len(L)-1 else 'white',anchor='ma',stroke_width=14,stroke_fill='black')
    f=ft(48,800); w=d.textlength(sub,font=f); yy=y+len(L)*s+50
    d.rounded_rectangle((540-w/2-28,yy-12,540+w/2+28,yy+66),14,fill='#ff4a1c'); d.text((540,yy),sub,font=f,fill='white',anchor='ma')
    im.save(f'wk/cover_{k}.png')
if __name__=='__main__':
    for k in C: make(k)
