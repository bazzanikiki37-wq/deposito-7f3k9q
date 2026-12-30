import subprocess,math,sys,os
from PIL import Image,ImageDraw,ImageFont
from plan import V
s=open('solo.py').read(); exec(s[:s.index('J={')]+s[s.index("def buf"):s.index('def a1')])
W,H,VH,VY,L_=1080,1920,800,700,6.5
os.makedirs('/home/user/settimana_1',exist_ok=True)
def ft(s,w):
    f=ImageFont.truetype('font/t.ttf',s); f.set_variation_by_axes([36,100,w,0]); return f
fc,fn,fh=ft(53,700),ft(40,600),ft(70,900)
key=sys.argv[1]; v=V[key]; N=len(v['m']); P=f'wk/{key}'
def fit(d,t,f,m=1030): assert d.textlength(t,font=f)<m,(t,d.textlength(t,font=f))
for i,(cap,clip,ss,sp,cx,top,fx) in enumerate(v['m']):
    for k in range(13):
        t=k*.5; im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im)
        T=lambda x,y,s,f,a='la',c='white',sw=4:(fit(d,s,f),d.text((x,y),s,font=f,fill=c,anchor=a,stroke_width=sw,stroke_fill='black'))
        y0=VY-26-66*len(cap)
        for q,l in enumerate(cap): T(W/2,y0+66*q,l,fc,'ma')
        n=math.ceil(L_-t-1e-6); u='secondo' if n==1 else 'secondi'
        T(34,VY+VH-106,f"{'prossimo meme' if i<N-1 else 'la fabbrica chiude'} in {n} {u}",fn); T(34,VY+VH-58,f"({v['sub'][i]})",fn)
        T(W-30,VY+18,f"pezzo n. {i+1}/{N}",fn,'ra')
        if i==0 and t<2:
            for q,l in enumerate(v['t']): T(W/2,VY+VH*.56+80*q,l,fh,'mm','#ffe600',9)
        if i==N-1 and t>=4: T(W/2,VY+VH*.72,v['end'],ft(56,900),'mm','#ffe600',8)
        im.save(f'{P}_{i}_{k:02d}.png')
    old=clip.startswith('c:'); src=('clip/'+clip[2:] if old else 'mk/'+clip)+'.mp4'
    pre='crop=iw*.93:ih*(.97):(iw-ow)/2:0,' if clip=='c:coffin' else 'crop=iw*.92:ih*.92,' if old else ''
    eq='eq=contrast=1.1:saturation=1.2'+{'c:coffin':':gamma=1.15','1991':':gamma=1.35:contrast=1.35','41806':':gamma=1.7','41807':':gamma=1.7','51605':':gamma=1.25','41785':'','51609':':gamma=1.4','1494':':gamma=1.3','c:mask':':gamma=1.15'}.get(clip,'')
    fl=f"[0:v]setpts=(PTS-STARTPTS)/{sp},fps=30,{pre}scale=1200:890:force_original_aspect_ratio=increase:flags=lanczos,setsar=1,crop={W}:{VH}:(iw-{W})*{cx}:(ih-{VH})*{top},{eq},tpad=stop_mode=clone:stop_duration=3,pad={W}:{H}:0:{VY}:black[v];[v][1:v]overlay[o]"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-framerate','2','-i',f'{P}_{i}_%02d.png','-filter_complex',fl,'-map','[o]','-frames:v','195','-r','30','-threads','2','-c:v','libx264','-crf','20','-preset','veryfast','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p',f'{P}_{i}.mp4'],check=True)
# --- audio
B=60/144; D=[L_]*N; mix=np.zeros((int(sum(D)*SR),2)); _a=add; cur=0
def A(t,x,g=1,pan=0):
    if t<L_-.03: _a(cur,t,x,g,pan)
def meow(d,b):
    t=tt(d); u=t/d; f=b*(1+.35*np.sin(np.pi*u**.8)); s_=2*((np.cumsum(f)/SR)%1)-1
    return (bp(s_,900,1700)*np.sin(np.pi*u)+bp(s_,400,900)*.6+bp(s_,2400,3400)*.35)*np.sin(np.pi*u)**.6
def bark(): t=tt(.16); s_=2*((np.cumsum(420*np.exp(-t*3)+60)/SR)%1)-1; return np.tanh(3*(bp(s_,400,1800)+.2*noise(.16,500,4000)))*np.sin(np.pi*t/.16)**.5
def F(n,t):
    if n=='vine': A(t,rev(boom(1.4,48)+.4*braam(55,1.4),1.2,.4),.9)
    if n=='horror': A(t,rev(stinger(1.5)),.6); A(t,boom(1.2),.6)
    if n=='braam': A(t,braam(41.2,3),.6)
    if n=='rise': d=L_-t-.05; A(t,bp(saw(116.5,d)+saw(123.5,d)+saw(233,d),80,2500)*np.linspace(.05,1,int(d*SR))**1.5,.22)
    if n=='drone': d=L_-t-.05; A(t,bp(saw(55,d)+saw(58.3,d),30,500),.25)
    if n=='drum':
        for k in range(12): A(t+k*.1,thud(150,.1),.25+.04*k)
    if n=='meow': A(t,meow(.9,500),.55)
    if n=='meow2': A(t,meow(1.2,400),.55)
    if n=='bark': A(t,bark(),.6); A(t+.28,bark(),.5)
    if n=='awk':
        for k,f in enumerate((196,233,277,233,207.7,247,294,247)): u=tt(.35); A(t+k*.36,(np.sin(2*np.pi*f*u)+.5*np.sin(4*np.pi*f*u))*np.exp(-u*14),.4)
    if n=='sad':
        for k,(f,d) in enumerate(((233,.35),(220,.35),(207.7,.35),(196,1.3))): u=tt(d); A(t+k*.38,bp(np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.02*np.sin(2*np.pi*6*u)))/SR)),150,1500)*np.minimum((d-u)/.05,1),.3)
    if n=='ding': A(t,rev(bell(1320,.9)),.35); A(t+.12,rev(bell(1760,.9)),.35)
    if n=='coin': A(t,bell(988,.2),.35); A(t+.09,bell(1319,.8),.4)
    if n=='bell':
        x=bell(1500,1.4)*(np.sin(2*np.pi*22*tt(1.4))>0); A(t,x,.45)
    if n=='drip':
        for s_ in np.arange(t+.2,6.4,.9): u=tt(.12); A(s_,rev(np.sin(2*np.pi*np.cumsum(900+2500*u)/SR)*np.exp(-u*35),1,.5),.2)
    if n=='rumble':
        for s_,d,f in((t,.9,48),(t+1.3,.6,62),(t+2.2,1.1,40)): u=tt(d); p=np.cumsum(f*(1+.4*np.sin(2*np.pi*5*u)))/SR; A(s_,bp(np.exp(-(p%1)*7)-.15,60,900)*np.sin(np.pi*u/d),1.0)
    if n in('nuke','nukeS'):
        g=.5 if n=='nukeS' else 1; u=tt(6); A(t,boom(4,30),1.2*g); A(t,noise(6,25,500)*np.exp(-u*.45),.9*g); A(t,noise(6,300,5000)*np.exp(-u*1.5),.4*g)
    if n=='launch': u=tt(6); A(t,boom(3,32),1); A(t,noise(6,25,900)*np.minimum(.5+u/4,1),.75); A(t,noise(6,900,5000)*np.minimum(u/5,1),.15)
    if n=='heart':
        for s_ in np.arange(t,6.3,.8): A(s_,thud(50,.3),.7); A(s_+.2,thud(44,.3),.5)
    if n=='munch':
        for s_ in np.arange(t+.1,6.3,.33): A(s_,noise(.12,500,4000)*np.sin(np.pi*tt(.12)/.12),.22)
    if n=='laugh':
        for k in range(7): u=tt(.13); s_=2*((np.cumsum(210*(1-.04*k)*np.exp(-u*2))/SR)%1)-1; A(t+k*.2,(bp(s_,500,1300)+.4*bp(s_,1300,2800))*np.sin(np.pi*u/.13),.5)
    if n=='type':
        for s_ in np.arange(t,6.3,.1): A(s_+rng.uniform(0,.03),noise(.03,1500,8000)*np.exp(-tt(.03)*150),.3,rng.uniform(-.4,.4))
    if n=='creak': A(t,rev(creak(.8,60,120)),.45)
    if n=='steps':
        for s_ in np.arange(t+.3,6.2,.8): A(s_,rev(thud(75)),.45)
    if n=='run':
        for k,s_ in enumerate(np.arange(t,6.3,.2)): A(s_,thud(110,.12)+.4*noise(.12,400,3000)*np.exp(-tt(.12)*50),.4,(-1)**k*.3)
    if n=='roar': A(t,rev(roar(1.3,170,120)),.55)
    if n=='snore':
        u=tt(1.6); A(t,noise(1.6,90,700)*(.5+.5*np.sign(np.sin(2*np.pi*27*u)))*np.sin(np.pi*u/1.6)**2,.6); u=tt(.9); A(t+1.7,np.sin(2*np.pi*(900-300*u)*u)*np.sin(np.pi*u/.9)**2,.12)
    if n=='crash': A(t,boom(2.5),1); u=tt(4); A(t,noise(4,300,7000)*np.exp(-u*1)*np.minimum(u/.2,1),.4); A(t+.1,rev(glass()),.25)
    if n=='whip':
        for s_ in np.arange(t+.2,6.3,.55): u=tt(.3); A(s_,noise(.3,500,5000)*np.sin(np.pi*u/.3)**2,.3); A(s_+.28,thud(90,.2),.5)
    if n=='clang': A(t,rev(bell(520,1)+.6*bell(790,1)),.35); A(t,thud(60,.3),.7)
    if n=='ring': u=tt(4); A(t,np.sin(2*np.pi*2900*u)*np.exp(-u*.5),.07); A(t,noise(5,250,1800),.08)
    if n=='birds':
        for s_ in rng.uniform(t,6,12): u=tt(.12); A(s_,np.sin(2*np.pi*np.cumsum(3200+900*np.sin(2*np.pi*14*u))/SR)*np.sin(np.pi*u/.12),.07,rng.uniform(-.6,.6))
    if n=='fire':
        for s_ in rng.uniform(t,6.4,90): A(s_,noise(.02,1500,9000)*np.exp(-tt(.02)*200),rng.uniform(.1,.4))
        A(t,noise(6.4,60,600),.25)
    if n=='splash': u=tt(5); A(t,noise(5,500,7000)*np.exp(-u*.5)*(.6+.4*np.sin(2*np.pi*3*u)),.25)
    if n=='punches':
        for s_ in(0,.7,1.3,1.9,2.7,3.2,4.0,4.7,5.3): A(t+s_,thud(80,.3)+.9*noise(.3,300,5000)*np.exp(-tt(.3)*38),.7)
ham=rev(thud(120,.5)+.5*bell(640,.5),.5,.3)
for cur in range(N):
    A(0,ham,.45)
    for n_,t_ in v['m'][cur][6]: F(n_,t_)
FX=mix.copy(); save(P+'_fx.wav'); mi=mix
vi=list(V).index(key); g=open('a2.py').read(); g=g[g.index('MUS='):g.index('env=np.ones')]
g=g.replace('415.3',str(415.3*2**([0,-2,1,3,-3,2,-1][vi]/12))).replace('46.25',str(46.25*2**([0,-2,1,3,-3,2,-1][vi]/12)))
R_=[[0,0,3,0,7,6,3,0,0,0,3,5,8,7,3,-2],[0,7,3,7,0,8,3,8,0,7,5,3,2,0,-2,0],[0,0,0,3,5,3,0,-2,0,0,0,3,7,5,3,0],[0,3,0,7,0,8,7,3,0,3,0,5,0,3,2,-1]][vi%4]
g=g.replace('mel=[0,0,3,0,7,6,3,0, 0,0,3,5,8,7,3,-2]','mel='+repr(R_)); assert repr(R_) in g
mix=FX; exec(g); mix=FX+MUS*.42; save(P+'_mus.wav')
open(P+'.txt','w').write(''.join(f"file '{key}_{i}.mp4'\n" for i in range(N)))
for a,o in(('fx','solo_effetti'),('mus','con_base')):
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',P+'.txt','-i',f'{P}_{a}.wav','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5,aresample=44100','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'/home/user/settimana_1/{key}_{o}.mp4'],check=True)
print('OK',key,sum(D))
