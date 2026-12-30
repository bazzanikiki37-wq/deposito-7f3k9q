import subprocess,math
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
s=open('solo.py').read(); exec(s[:s.index('for (n,j),au in zip')])
VH=800; L_=7.5; VY=700
# clip,start,dur,speed,cx,top
Q=[(['zia Patrizia a mezzanotte e un minuto', 'quando scopre che non hai toccato', 'le lenticchie “che portano i soldi”', '(è sotto di 4.300 € dal 2011)'], [('41786', 0.4, 7.5, 1, 0.48, 0.3)]), (['il fenomeno che alle 21 urlava', '“stasera vi sotterro tutti, coglioni”', 'dopo mezzo bicchiere di Tavernello:', 'sono le 22:07 e sta chiedendo scusa', 'al bidone dell’umido'], [('40969', 0.1, 7.5, 1.02, 0.5, 0.35)]), (['avevate detto “tranqui siamo in 10”', 'e alle 23:40 spaccate si presenta', 'il 43esimo scappato di casa, amico del', 'cugino di Kevin, con mezzo Estathé', 'e una cassa da 3000 watt'], [('41758', 0.8, 7.5, 1.05, 0.62, 0.3)]), (['i mfs che alle 23:58 “finisco sta cazzo', 'di ranked e arrivo per il brindisi”', '(è il 4 gennaio)'], [('51605', 8.4, 3.75, 1, 0.7, 0.35), ('41785', 5.6, 3.75, 1.3, 0.5, 0.2)]), (['mio padre e mio zio, 58 anni a testa,', 'appena uno dei due si azzarda a dire', '“veramente tombola', 'l’avevo chiamata prima io”'], [('40957', 0, 7.5, 0.6, 0.55, 0.35)]), (['mia madre dal divano di nonna', 'al mio settimo “oh 5 minuti e andiamo”', '(sono le 02:46 e ha la borsa in mano', 'da un’ora e mezza)'], [('41769', 0.6, 5, 0.92, 0.75, 0.3), ('41759', 13, 2.5, 1, 0.5, 0.2)]), (['mio cugino di 13 anni col “petardino', 'tranquillo” che quel bastardo di Kevin', 'gli ha rifilato per 3 € e mezza Fiesta', 'dietro la palestra'], [('nasa1', 3, 7.5, 7.2, 0.5, 0)])]
def ft(s,w):
    f=ImageFont.truetype('font/t.ttf',s); f.set_variation_by_axes([36,100,w,0]); return f
fc,fn,fh=ft(53,700),ft(40,600),ft(64,900)
SUB=["(turno di notte)","(straordinari non pagati)","(il capo mi guarda)","(zero pausa sigaretta)","(il sindacato è contrario)","(tredicesima mai vista)",""]
def rend(i):
    cap,seg=Q[i]
    for k in range(15):
        t=k*.5; im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); T=lambda x,y,s,f,a='la',c='white',sw=4:d.text((x,y),s,font=f,fill=c,anchor=a,stroke_width=sw,stroke_fill='black')
        y0=VY-26-66*len(cap)
        for q,l in enumerate(cap):
            assert d.textlength(l,font=fc)<1040,(l,d.textlength(l,font=fc)); T(W/2,y0+66*q,l,fc,'ma')
        n=math.ceil(L_-t-1e-6); u='secondo' if n==1 else 'secondi'
        T(34,VY+VH-(106 if SUB[i] else 62),f"prossimo meme in {n} {u}" if i<6 else f"la fabbrica chiude in {n} {u}",fn)
        if SUB[i]: T(34,VY+VH-58,SUB[i],fn)
        T(W-30,VY+18,f"pezzo n. {i+1}/7",fn,'ra')
        if i==0 and t<2.5:
            T(W/2,VY+VH*.52,"RIVOLUZIONE INDUSTRIALE",fh,'mm','#ffe600',9); T(W/2,VY+VH*.61,"DEI MEME DI CAPODANNO",fh,'mm','#ffe600',9)
        if i==6 and t>=5: T(W/2,VY+VH*.74,"si riapre nel 2027",fh,'mm','#ffe600',9)
        im.save(f'fab/{i}_{k:02d}.png')
    inp=[];fl='';n=len(seg)
    for a,(c,ss,d_,sp,cx,top) in enumerate(seg):
        inp+=['-ss',str(ss),'-i',f'mk/{c}.mp4']
        eq='eq=contrast=1.1:saturation=1.2'+(':gamma=1.25' if c in('41769','41759','51605') else '')
        fl+=f"[{a}:v]setpts=(PTS-STARTPTS)/{sp},fps=30,scale=-2:1000:flags=lanczos,setsar=1,crop={W}:{VH}:(iw-{W})*{cx}:(ih-{VH})*{top},{eq},tpad=stop_mode=clone:stop_duration=2,trim=duration={d_},setpts=PTS-STARTPTS[s{a}];"
    fl+=''.join(f'[s{a}]' for a in range(n))+f"concat=n={n}:v=1,pad={W}:{H}:0:{VY}:black[v];[v][{n}:v]overlay[o]"
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-framerate','2','-i',f'fab/{i}_%02d.png','-filter_complex',fl,'-map','[o]','-frames:v','225','-r','30','-c:v','libx264','-crf','19','-preset','fast','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p',f'fab/{i}.mp4'],check=True)
with ThreadPoolExecutor(4) as e: list(e.map(rend,range(7)))
# audio
D=[L_]*7; mix=np.zeros((int(sum(D)*SR),2)); _add=add; cur=[0]
def add(m,t,x,g=1,pan=0): t<L_-.02 and _add(cur[0],t,x,g,pan)
vine=lambda:rev(boom(1.4,48)+.4*braam(55,1.4),1.2,.4)
hammer=rev(thud(120,.5)+.5*bell(640,.5),.5,.3)
for i in range(7):
    cur[0]=i; add(0,0,hammer,.5); add(0,.14,noise(.35,2500,9000)*np.exp(-tt(.35)*9),.18)
cur[0]=0; a2()
cur[0]=1; a1()
cur[0]=2; 
for k in range(3): add(0,.5+k*.35,thud(150,.15),.5)
add(0,1.8,creak(1.0,50,120),.4); add(0,3.0,vine(),.8)
for b in np.arange(3.2,7.4,.42): add(0,b,thud(52,.35),.7); add(0,b+.21,noise(.05,6000,14000)*np.exp(-tt(.05)*60),.15)
cur[0]=3
ck=noise(.03,1500,8000)*np.exp(-tt(.03)*150)
for t0 in np.arange(.2,3.7,.1): add(0,t0+rng.uniform(0,.03),ck,.35,rng.uniform(-.4,.4))
add(0,3.75,vine(),1); add(0,4.3,rev(roar(2,95,70)),.4)
cur[0]=4
add(0,.1,rev(bell(1050,.8)),.4)
for b in(.5,1.2,1.8,2.6,3.3,3.9,4.6,5.3,6.1,6.8): add(0,b,thud(80,.3)+.9*noise(.3,300,5000)*np.exp(-tt(.3)*38),.75)
cur[0]=5
x=bp(saw(233,5)+saw(247,5),200,3000)*np.linspace(.1,1,5*SR); add(0,0,x,.3); add(0,4.2,rev(roar(.6,520,640)),.3); add(0,5,rev(stinger(1.6)),.7); add(0,5,vine(),.8)
cur[0]=6; a3()
FX=mix.copy(); save('fab/fx.wav')
g=open('a2.py').read(); g=g[g.index('MUS='):g.index('env=np.ones')]; B=60/144; mix=FX; exec(g)
mix=FX+MUS*.45; save('fab/mus.wav')
open('fab/l.txt','w').write(''.join(f"file '{i}.mp4'\n" for i in range(7)))
for a,o in(('fx','rivoluzione_v2_effetti'),('mus','rivoluzione_v2_con_base')):
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','fab/l.txt','-i',f'fab/{a}.wav','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5,aresample=44100','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'/home/user/{o}.mp4'],check=True)
