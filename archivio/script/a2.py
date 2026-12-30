import re
src=open('audio.py').read(); src=src[:src.index('# 0 scale')].replace('D=[8]*7+[9]','B=60/144; D=[12*B]*7+[18*B]')
exec(src)
SFX=mix; MUS=np.zeros_like(mix)
def m(t,x,g,pan=0):
    s=int(t*SR); e=min(s+len(x),len(MUS)); x=x[:e-s]
    if e>s: MUS[s:e,0]+=x*g*(1-max(pan,0)); MUS[s:e,1]+=x*g*(1+min(pan,0))
def cow(f,d=.32):
    t=tt(d); q=lambda f:np.sign(np.sin(2*np.pi*f*t)); return bp(q(f)+q(f*1.48)*.8,350,6000)*(np.exp(-t*11)+.25*np.exp(-t*4))
def b808(f,d):
    t=tt(d); return np.tanh(4.5*np.sin(2*np.pi*np.cumsum(f*(1+2.2*np.exp(-t*45)))/SR)*np.exp(-t*1.8))*np.minimum((d-t)/.02,1)
hat=noise(.06,6000,15000)*np.exp(-tt(.06)*70); oh=noise(.2,6000,14000)*np.exp(-tt(.2)*17)
clap=noise(.25,900,6000)*np.exp(-tt(.25)*20); k0=thud(55,.3)
nb=int(sum(D)/B); mel=[0,0,3,0,7,6,3,0, 0,0,3,5,8,7,3,-2]; root=[0,0,-4,-2]
for b in range(nb):
    for h in range(2):
        i=b*2+h; m((b+h/2)*B,cow(415.3*2**(mel[i%16]/12)),.2,.15*(-1)**i)
    r=46.25*2**(root[(b//4)%4]/12)
    if b%4 in(0,2): m(b*B,b808(r,B*1.45),.42); m(b*B,k0,.5)
    if b%4==1: m((b+.5)*B,b808(r,B*.45),.4)
    if b%2==1: m(b*B,clap,.38)
    for h in range(4): m((b+h/4)*B,hat,.11 if h%2 else .17,.3)
    m((b+.5)*B,oh,.09,-.3)
env=np.ones(len(MUS))
def duck(mm,t,d,g):
    a=int((sum(D[:mm])+t)*SR); env[a:a+int(d*SR)]=np.minimum(env[a:a+int(d*SR)],g)
def roar(d,f0,f1):
    t=tt(d); f=np.linspace(f0,f1,len(t))*(1+.05*np.sin(2*np.pi*31*t)); s=2*((np.cumsum(f)/SR)%1)-1
    return np.tanh(2.5*(bp(s,350,1100)+.8*bp(s,1100,2600)+.3*bp(rng.standard_normal(len(t)),500,4000)*.5))*np.sin(np.pi*np.linspace(0,1,len(t))**.6)
def whoosh(d=.4): t=tt(d); return noise(d,400,7000)*np.sin(np.pi*t/d)**2
def vine(): return rev(boom(1.4,48)+.4*braam(55,1.4),1.2,.4)
for i in range(1,8): add(i,0,whoosh(.25),.35)
add(0,0,vine(),.7); add(0,.1,rev(roar(1.2,190,120)),.45); add(0,10*B,rev(roar(.83,260,150)),.6); add(0,10*B,boom(.8),.7)
duck(1,0,8*B,.28); add(1,.3,bp(saw(233,2.9)+saw(247,2.9),200,3000)*np.linspace(.1,1,int(2.9*SR)),.28)
add(1,2.85,rev(roar(.5,520,640)),.3); add(1,8*B,rev(stinger(1.5)),.7); add(1,8*B,vine(),.8)
def punch(g,mm,t): add(mm,t,thud(80,.3)+.9*noise(.3,300,5000)*np.exp(-tt(.3)*38),g)
punch(1.1,2,.35); add(2,.36,rev(bell(1050,1.6)),.35); duck(2,.5,5*B-.5,.3)
for k,f in enumerate((1200,1420,1310)): add(2,.8+k*.18,np.sin(2*np.pi*f*tt(.12))*np.exp(-tt(.12)*20),.15)
t=tt(1.5); add(2,5*B,np.sin(2*np.pi*np.cumsum(1500*np.exp(-t*1.4))/SR)*.8,.16); add(2,5*B+1.5,vine(),.8)
duck(3,0,8*B,.35)
for s in(.2,.75,1.3,1.85,2.4): add(3,s,np.sin(2*np.pi*(430)*tt(.28))*np.minimum((.28-tt(.28))/.02,1),.17)
add(3,.0,noise(3.2,1500,7000)*(.4+.6*(np.sin(2*np.pi*7*tt(3.2))>0)),.07); add(3,8*B,vine(),.9)
ck=noise(.03,1500,8000)*np.exp(-tt(.03)*150)
for s in np.arange(.05,2.0,.095): add(4,s+rng.uniform(0,.03),ck,.35,rng.uniform(-.4,.4))
add(4,5*B,vine(),1.0); add(4,5*B+.4,rev(roar(1.8,95,70)),.45)
for s in np.arange(0,5,B/2): add(5,s,thud(110,.12)+.4*noise(.12,400,3000)*np.exp(-tt(.12)*50),.4,(-1)**int(s/(B/2))*.4)
add(5,4*B,rev(stinger(.8)),.4); add(5,4*B,boom(1),.6)
for b in(1,2,3,4,5,5.5,6,7,8): punch(.75,6,b*B)
add(6,0,rev(bell(1050,.8)),.4)
for s in(7.2,8.4,9.2): add(6,s*B,rev(bell(2100,.7)),.2)   # cassa
duck(7,0,6*B,.3); add(7,0,noise(2.6,700,6000)*(rng.random(int(2.6*SR))>.35),.13)
for k in range(5): add(7,k*B,bell(880,.3),.18)
add(7,5*B,whoosh(B),.6)
add(7,6*B,boom(3,32),1.3); u=tt(5); add(7,6*B,noise(5,25,900)*np.exp(-u*.5),.75); add(7,6*B,braam(46,3),.6)
for i in range(13): pass
k=np.ones(800)/800; env=np.convolve(env,k,'same')
mix=np.tanh(1.1*(MUS*env[:,None]*.8+SFX)); n=int(.25*SR); mix[-n:]*=np.linspace(1,0,n)[:,None]; mix/=np.abs(mix).max()/.95
w=wave.open('a2.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes()); w.close()
print(sum(D),[round(float(mix[int(sum(D[:i])*SR):int(sum(D[:i+1])*SR)].std()),2) for i in range(8)])
