import subprocess,sys
from PIL import Image,ImageDraw,ImageFont
src=open('a2.py').read(); src=src[:src.index('SFX=mix')]; exec(src)
W,H,VH=1080,1920,800
J={
'capodanno_01_tavernello':dict(clip='40969',ss=0,sp=1,d=8.2,cx=.5,top=0.35,cap=["quando il madrefottitore che alle 21:15","diceva “stasera non mi ferma nessuno”","beve mezzo bicchiere di Tavernello","e alle croccanti 22:07 è già sul","marciapiede a dire “ti voglio bene fra”","al bidone dell’umido"]),
'capodanno_02_zia_patrizia':dict(clip='41786',ss=0,sp=1,d=7.9,cx=.48,top=.3,cap=["zia Patrizia alle croccanti 00:01","quando scopre che non hai mangiato","le lenticchie “che portano i soldi”","(è sotto di 4.300 € dal 2011)"]),
'capodanno_03_petardino':dict(clip='nasa1',ss=3,sp=6.8,d=8.6,cx=.5,top=0,cap=["mio cugino di 13 anni dopo che un","madrefottitore di nome Kevin gli ha","venduto “un petardino tranquillo”","a 3 € e mezza Fiesta nel parcheggio","dietro la palestra"]),
}
f=ImageFont.truetype('font/t.ttf',55); f.set_variation_by_axes([36,100,700,0])
def buf(d): 
    global mix,D; D=[d]; mix=np.zeros((int(d*SR),2))
def save(n):
    global mix
    m=np.tanh(mix*1.1); k=int(.05*SR); m[-k:]*=np.linspace(1,0,k)[:,None]; m/=np.abs(m).max()/.9
    w=wave.open(n,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype('<i2').tobytes()); w.close()
def roar(d,f0,f1):
    t=tt(d); f_=np.linspace(f0,f1,len(t))*(1+.05*np.sin(2*np.pi*31*t)); s=2*((np.cumsum(f_)/SR)%1)-1
    return np.tanh(2.5*(bp(s,350,1100)+.8*bp(s,1100,2600)+.15*noise(d,500,4000)))*np.sin(np.pi*np.linspace(0,1,len(t))**.6)
def a1():
    crowd=noise(8.2,250,1800); add(0,0,crowd,.09)
    p=thud(80,.3)+.9*noise(.3,300,5000)*np.exp(-tt(.3)*38); add(0,.4,p,1.1); add(0,.4,rev(bell(1050,1.6)),.3)
    t=tt(5); add(0,.7,np.sin(2*np.pi*2900*t)*np.exp(-t*.5),.07)
    t=tt(1.6); add(0,3.6,np.sin(2*np.pi*np.cumsum(1500*np.exp(-t*1.4))/SR),.13)
    add(0,5.5,rev(boom(1.4,48)+.4*braam(55,1.4),1.2,.4),.9); add(0,6.2,rev(bell(310,.8)),.3); add(0,6.35,rev(bell(270,.6)),.2)
def a2():
    for i,s in enumerate(np.arange(0,7.6,.27)): add(0,s,thud(100,.14)+.5*noise(.14,300,3000)*np.exp(-tt(.14)*45),.45,(-1)**i*.3)
    for k in range(3): add(0,.05+k*.0,bell(523*2**(k*4/12),2),.12)
    for s,d,a,b in((.6,1.1,170,130),(2.7,1.2,200,140),(4.6,1.1,180,220),(6.5,1.2,250,150)): add(0,s,rev(roar(d,a,b)),.55)
    x=bp(saw(233,7.8)+saw(247,7.8)+saw(262,7.8),200,3000)*np.linspace(.05,1,int(7.8*SR))**1.5; add(0,0,x,.3); add(0,6.6,boom(1.2),.9)
def a3():
    add(0,0,noise(.9,3000,12000)*np.linspace(.4,1,int(.9*SR)),.3); add(0,.9,boom(3,32),1.2)
    u=tt(7.7); add(0,.9,noise(7.7,25,900)*np.minimum(.5+u/4,1),.8); add(0,.9,noise(7.7,900,5000)*np.minimum(u/5,1)*(rng.random(len(u))>.3),.2)
    for k,s in enumerate(np.arange(1.7,8.4,.42)): t=tt(.36); add(0,s,np.sign(np.sin(2*np.pi*(780 if k%2 else 980)*t)),.09,.4) 
    add(0,3,braam(46,3),.4)
for (n,j),au in zip(J.items(),(a1,a2,a3)):
    im=Image.new('RGB',(W,H)); dr=ImageDraw.Draw(im); L=j['cap']; lh=68; VY=250+lh*len(L)+34
    ov=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(ov)
    for i,l in enumerate(L):
        w=d.textlength(l,font=f); assert w<1030,(l,w)
        d.text((W/2,250+lh*i),l,font=f,fill='white',anchor='ma',stroke_width=4,stroke_fill='black')
    ov.save(f'{n}.png'); buf(j['d']); au(); save(f'{n}.wav')
    vf=f"[0:v]setpts=(PTS-STARTPTS)/{j['sp']},fps=30,scale=-2:1000:flags=lanczos,setsar=1,crop={W}:{VH}:(iw-{W})*{j['cx']}:(ih-{VH})*{j['top']},eq=contrast=1.08:saturation=1.15,pad={W}:{H}:0:{VY}:black[v];[v][1:v]overlay[o]"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(j['ss']),'-i',f"mk/{j['clip']}.mp4",'-i',f'{n}.png','-i',f'{n}.wav','-filter_complex',vf,'-map','[o]','-map','2:a','-t',str(j['d']),'-af','loudnorm=I=-16:TP=-1.5,aresample=44100','-c:v','libx264','-crf','19','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',f'/home/user/{n}.mp4'],check=True)
