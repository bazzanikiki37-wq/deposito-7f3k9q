import numpy as np,wave
SR=44100; rng=np.random.default_rng(3)
D=[8]*7+[9]; T=sum(D); mix=np.zeros((int(T*SR),2))
def tt(d): return np.arange(int(d*SR))/SR
def bp(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR)
    return np.fft.irfft(X/np.sqrt(1+(lo/np.maximum(f,1e-3))**8)/np.sqrt(1+(f/hi)**8),len(x))
def noise(d,lo,hi):
    x=bp(rng.standard_normal(int(d*SR)),lo,hi); return x/np.abs(x).max()
def add(m,t,x,g=1,pan=0):
    s=int((sum(D[:m])+t)*SR); e=min(s+len(x),int(sum(D[:m+1])*SR)); x=x[:e-s].copy()
    n=min(400,len(x)); x[-n:]*=np.linspace(1,0,n)
    mix[s:e,0]+=x*g*(1-max(pan,0)); mix[s:e,1]+=x*g*(1+min(pan,0))
def boom(d=2.5,f=42):
    t=tt(d); ph=2*np.pi*np.cumsum(f+90*np.exp(-t*14))/SR
    return np.tanh(2.2*np.sin(ph)*np.exp(-t*2.4))+.5*noise(d,40,2500)*np.exp(-t*5)
def saw(f,d,det=.004,n=5):
    t=tt(d); return sum(2*((f*(1+det*(i-n//2))*t+rng.random())%1)-1 for i in range(n))/n
def braam(f,d):
    t=tt(d); x=saw(f,d)+saw(f*2,d)*.5+saw(f*1.5,d)*.3
    return np.tanh(1.8*bp(x,30,1400))*np.minimum(t/.03,1)*np.exp(-t*1.1)
def stinger(d=1.3):
    t=tt(d); x=sum(saw(f,d) for f in(622,659,880,932,1245))/3
    return bp(x,300,6000)*np.exp(-t*2.2)*(1+.3*np.sin(2*np.pi*13*t))
def organ(f,d):
    t=tt(d); x=sum(a*np.sin(2*np.pi*f*h*t) for h,a in((.5,.5),(1,1),(2,.7),(3,.35),(4,.4),(6,.15),(8,.2)))/3
    return x*np.minimum(t/.012,1)*np.minimum((d-t)/.03,1)
def rev(x,d=1.6,w=.35):
    ir=rng.standard_normal(int(d*SR))*np.exp(-tt(d)*4); n=len(x)+len(ir)
    y=np.fft.irfft(np.fft.rfft(x,n)*np.fft.rfft(ir,n),n); y/=np.abs(y).max()+1e-9
    y*=np.abs(x).max()*w; y[:len(x)]+=x; return y
def creak(d,f0,f1):
    t=tt(d); f=np.linspace(f0,f1,len(t))*(1+.12*np.sin(2*np.pi*3.1*t)); ph=np.cumsum(f)/SR
    p=np.exp(-(ph%1)*9); return bp(p-p.mean(),350,3500)*3*np.sin(np.pi*t/d)**.5
def thud(f=70,d=.4): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+1.2*np.exp(-t*30)))/SR)*np.exp(-t*11)
def glass():
    d=1.6;t=tt(d);x=noise(d,3000,14000)*np.exp(-t*9)
    for _ in range(45):
        s=int(rng.random()**2*.7*SR); u=t[:len(t)-s]; x[s:]+=.22*np.sin(2*np.pi*rng.uniform(2200,9000)*u)*np.exp(-u*rng.uniform(12,35))
    return x
def bell(f,d=1.5): t=tt(d); return sum(a*np.sin(2*np.pi*f*h*t)*np.exp(-t*k) for h,a,k in((1,1,3),(2.01,.4,5),(3.02,.2,8)))
# 0 scale
add(0,0,bp(saw(55,8)+saw(58.3,8),30,500)*np.linspace(.3,1,8*SR),.16)
for k,s in enumerate(np.arange(.5,6.3,.95)):
    add(0,s,thud(75),.35); add(0,s+.12,rev(creak(.6,60+12*k,95+14*k)),.42,(-1)**k*.3)
for s in np.arange(0,6.7,.5): add(0,s,noise(.03,2000,6000)*np.exp(-tt(.03)*150),.12,.5)
add(0,6.8,rev(stinger()),.75); add(0,6.8,boom(),.7)
# 1 cassa
add(1,.1,rev(bell(784)),.4); add(1,.5,rev(bell(622)),.4)
for s in np.arange(1,8,.13):
    g=(s/8)**1.4; add(1,s+rng.uniform(-.02,.02),thud(rng.uniform(55,95),.25),.6*g,rng.uniform(-.6,.6))
add(1,.8,noise(7.2,40,260)*np.linspace(0,1,int(7.2*SR))**1.5,.55)
add(1,2,bp(noise(6,500,2600)*(1+.6*np.sin(2*np.pi*6*tt(6))),500,2600)*np.linspace(0,1,6*SR)**2,.16)
for k,s in enumerate(np.arange(1,8,.5)):
    n=[146.8,146.8,174.6,146.8,196,174.6,220,233][k%8]; add(1,s,bp(saw(n,.42)+saw(n/2,.42),60,1800)*np.exp(-tt(.42)*4),.35)
# 2 toccata: re minore
A5,G5,F5,E5,D5,Cs5,D5b=880,784,698.5,659.3,587.3,554.4,587.3
s=.15; seq=[(A5,.12),(G5,.12),(A5,1.15),(0,.12),(G5,.13),(F5,.13),(E5,.13),(D5,.13),(Cs5,.32),(D5,.95)]
o=np.zeros(int(3.7*SR))
for f,d in seq:
    if f: x=organ(f,d)+organ(f/2,d); a=int(s*SR); o[a:a+len(x)]+=x[:len(o)-a]
    s+=d
add(2,0,rev(o,2.2,.5),.33)
ck=noise(.05,1500,9000)*np.exp(-tt(.05)*70); add(2,3.7,ck,.8); add(2,3.79,ck,.6)
ch=sum(organ(f,2.7) for f in(73.4,138.6,164.8,196,233.1,277.2,466,554))/3.5
add(2,3.75,rev(ch,2.2,.5),.42); add(2,3.75,boom(),.8)
add(2,6.5,rev(stinger(1.4)),.7); add(2,6.5,boom(1.5,36),.9)
# 3 armadio
add(3,0,rev(creak(.8,45,120)),.6)
add(3,.6,noise(7.4,30,220)*np.linspace(.3,1,int(7.4*SR)),.5)
for s in np.sort(rng.uniform(.8,7.9,46)):
    g=.35+.5*s/8; p=rng.uniform(-.7,.7); add(3,s,thud(rng.uniform(45,110),.45)+.4*noise(.45,200,1800)*np.exp(-tt(.45)*18),g*.7,p)
    if rng.random()<.35: add(3,s+.03,bell(rng.uniform(500,1900),.5),.13,p)
add(3,5,boom(),.8); add(3,5.3,rev(glass()),.22); add(3,6.6,rev(bell(1300,.9)),.2)
# 4 centrifuga
s=0
while s<5.45:
    r=.42*(1-s/5.5)+.075; add(4,s,thud(62,.22),.55+.3*s/5.5,.4*np.sin(s*20)); add(4,s+r/2,noise(.06,300,1500)*np.exp(-tt(.06)*50),.25); s+=r
t=tt(5.5); f=60+420*(t/5.5)**2; x=np.sin(2*np.pi*np.cumsum(f)/SR); add(4,0,bp(np.tanh(3*x),80,2500)*np.linspace(.2,1,len(t)),.17)
add(4,3,creak(2.4,60,160),.3)
add(4,5.5,boom(),1); add(4,5.5,noise(2.5,300,7000)*np.exp(-tt(2.5)*1.3)*np.minimum(tt(2.5)/.25,1),.45); add(4,5.6,rev(glass()),.2)
for k in range(5): add(4,5.8+k*.36,bell(420-40*k,.6),.16)
# 5 divano: russare + tv, poi risalita
for s in(.05,):
    t=tt(1.5); add(5,s,noise(1.5,90,700)*(.5+.5*np.sign(np.sin(2*np.pi*27*t)))*np.sin(np.pi*t/1.5)**2,.65)
add(5,1.62,ck,.7); add(5,1.66,noise(.3,1000,9000),.12)
t=tt(4.8); g=np.zeros(len(t))
for b in(55,82.4,110,116.5): g+=2*((np.cumsum(b*2**(t/4.8*1.0))/SR)%1)-1
add(5,1.8,bp(g,40,2200)*(t/4.8)**1.3*(1+.35*np.sin(2*np.pi*9*t))*.4,.6)
add(5,2.0,braam(36.7,3),.55); add(5,4.3,braam(41.2,2.3),.65)
add(5,6.6,rev(stinger(1.4)),.75); add(5,6.6,boom(1.4),.8)
# 6 gatto
for k,s in enumerate(np.arange(.1,4.4,.36)):
    n=[196,233,277,233,207.7,246.9,293.7,246.9][k%8]; u=tt(.35); add(6,s,rev((np.sin(2*np.pi*n*u)+.5*np.sin(4*np.pi*n*u))*np.exp(-u*14),.6,.25),.42,(-1)**k*.3)
def meow(d,b):
    t=tt(d); u=t/d; f=b*(1+.35*np.sin(np.pi*u**.8))*(1+.012*np.sin(2*np.pi*7*t)); src=2*((np.cumsum(f)/SR)%1)-1
    F1=700+500*np.sin(np.pi*u); a=bp(src,900,1700)*np.sin(np.pi*u)+bp(src,400,900)*.6+bp(src,2400,3400)*.35
    return a*np.sin(np.pi*u)**.6
add(6,3.0,meow(.9,520),.6)
add(6,5.75,rev(glass()),.85); add(6,5.75,boom(2.2),.85)
add(6,6.85,meow(1.0,440),.55)
# 7 tre
for s in(.4,1.5): add(7,s,boom(1,55),.6); add(7,s,rev(bell(440,1)),.3)
add(7,2.6,noise(1.15,200,5000)*np.linspace(0,1,int(1.15*SR))**4,.4)
add(7,3.8,boom(4,30),1.3); t=tt(5.2); add(7,3.8,noise(5.2,25,420)*np.exp(-t*.45),1.1); add(7,3.8,noise(5.2,300,5000)*np.exp(-t*1.5),.5)
add(7,3.9,braam(36.7,3),.6); add(7,5.8,boom(3,28),1.2); add(7,5.8,braam(32.7,3.2),.8)
add(7,4.6,np.sin(2*np.pi*3400*tt(4.4))*np.linspace(0,1,int(4.4*SR))**.5,.045)
mix=np.tanh(mix*1.15); mix[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None]
mix/=np.abs(mix).max()/.95
w=wave.open('audio.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes()); w.close()
for m in range(8):
    a=mix[int(sum(D[:m])*SR):int(sum(D[:m+1])*SR)]; print(m,'rms %.3f'%a.std(),[round(float(b.std()),2) for b in np.array_split(a,8)])
