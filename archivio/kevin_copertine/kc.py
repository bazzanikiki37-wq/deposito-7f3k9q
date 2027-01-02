import subprocess,sys
from PIL import Image,ImageDraw,ImageFont
C={'k06':(24.6,["HA DETTO SÌ","AL CALL","CENTER"],"e adesso ha un drago per amico"),
'k07':(12.0,["IN RITARDO","DI 973 ANNI"],"voleva solo altri 5 minuti"),
'k08':(4.3,["IL FRIGO","SE L’È","MANGIATO"],"doveva solo chiuderlo"),
'k09':(33.2,["IN FILA","DA UNA VITA"],"doveva solo timbrare"),
'k10':(21.3,["LA VITE","PIÙ FAMOSA","DI TE"],"doveva solo prenderla"),
'k11':(9.3,["1000 KEVIN,","NESSUNO","LAVORA"],"doveva fare una fotocopia"),
'k12':(12.4,["STANOTTE","LA SCOPA LA","GUIDA LUI"],"Befana licenziata")}
def ft(s,w):
    f=ImageFont.truetype('../font/t.ttf',s); f.set_variation_by_axes([36,100,w,0]); return f
for k,(t,L,sub) in C.items():
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',k+'.mp4','-frames:v','1',f'f_{k}.png'],check=True)
    im=Image.open(f'f_{k}.png').convert('RGB')
    g=Image.new('L',(1,1920)); [g.putpixel((0,y),int(max(0,min(1,(y-960)/170))*255)) for y in range(1920)]
    im.paste((20,12,30),(0,0),g.resize((1080,1920))); d=ImageDraw.Draw(im); s=185
    while max(d.textlength(x,font=ft(s,900)) for x in L)>960: s-=3
    y=1540-len(L)*s
    for i,x in enumerate(L): d.text((540,y+i*s),x,font=ft(s,900),fill='#ffe600' if i<len(L)-1 else 'white',anchor='ma',stroke_width=14,stroke_fill='black')
    f=ft(48,800); w=d.textlength(sub,font=f); yy=1590
    d.rounded_rectangle((540-w/2-28,yy-12,540+w/2+28,yy+66),14,fill='#e5262b'); d.text((540,yy),sub,font=f,fill='white',anchor='ma')
    im.save(f'c_{k}.png')
