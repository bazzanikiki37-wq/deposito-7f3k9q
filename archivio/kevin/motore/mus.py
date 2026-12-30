import json,sys,wave,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;rng=np.random.default_rng(5);ep=sys.argv[1];D=json.load(open(ep+'.json'));V=np.load(ep+'_voce.npy').astype(float);N=int(sum(d['d'] for d in D)*SR)+1;V=np.pad(V,(0,max(0,N-len(V))))[:N]
tt=lambda d:np.arange(int(d*SR))/SR
def f(x,lo=None,hi=None):
  s=butter(2,[lo,hi],'band',fs=SR,output='sos') if lo and hi else butter(2,lo or hi,'high' if lo else 'low',fs=SR,output='sos');return sosfilt(s,x)
def put(b,t,x,g=1):
  s=int(t*SR)
  if s<0 or s>=N:return
  e=min(N,s+len(x));b[s:e]+=x[:e-s]*g
nz=lambda d:rng.standard_normal(int(d*SR))
saw=lambda fr,t:2*((fr*t)%1)-1
# --- base deep house originale, 125 bpm, la minore
B=60/125;m=np.zeros(N);bs=np.zeros(N);ch=np.zeros(N);dr=np.zeros(N)
t=tt(.32);kick=np.sin(2*np.pi*np.cumsum(47+120*np.exp(-t*38))/SR)*np.exp(-t*9)
hat=f(nz(.05),8000)*np.exp(-tt(.05)*70);oh=f(nz(.16),7000)*np.exp(-tt(.16)*18);clap=f(nz(.18),900,5000)*(np.exp(-tt(.18)*22))
hz=lambda n:440*2**((n-69)/12)
def org(ns,d):
  t=tt(d);x=sum(np.sin(2*np.pi*hz(n)*t)+.55*np.sin(4*np.pi*hz(n)*t)+.3*np.sin(6*np.pi*hz(n)*t)*np.exp(-t*9) for n in ns);return x*np.exp(-t*7)*np.minimum(t/.004,1)/len(ns)
prog=[[57,60,64,67],[53,57,60,64],[50,57,60,65],[52,56,59,62]];root=[33,29,38,28]
nb=int(N/SR/B)+2
for b in range(nb):
  T=b*B;bar=b//4;c=(bar//1)%4;q=b%4
  put(dr,T,kick,.95);put(dr,T+B/2,oh,.2)
  for h in(.25,.75):put(dr,T+h*B+.012,hat,.13)
  if q in(1,3):put(dr,T,clap,.32)
  for off in {0:(0.5,),1:(.25,),2:(0,.75),3:(.5,)}[q]:put(ch,T+off*B,org(prog[c],.42),.3)
  for off,o,l in {0:((0.5,0,.3),(.75,12,.14)),1:((.5,0,.3),),2:((.25,0,.14),(.5,0,.3)),3:((.5,7,.2),(.75,10,.14))}[q]:
    t=tt(l);x=np.tanh(1.6*(np.sin(2*np.pi*hz(root[c]+o)*t)+.35*saw(hz(root[c]+o),t)))*np.minimum(t/.005,1)*np.minimum((l-t)/.02,1);put(bs,T+off*B,x,.42)
  if bar%4>=2 and q in(0,2):
    for k,n in enumerate((76,74,72)[:2+(q==0)]):put(ch,T+k*.75*B,org([n],.3),.16)
bs=f(bs,None,500);ir=nz(1.1)*np.exp(-tt(1.1)*5);wet=fftconvolve(ch,ir)[:N];ch=ch+wet/np.abs(wet).max()*.12
ph=(np.arange(N)/SR%B)/B;m=dr+(bs+ch)*(.35+.65*np.minimum(1,ph*2.6))
# --- effetti
S=np.zeros(N)
def swp(a,b,d,g=1,w='s'):
  t=tt(d);fr=a*(b/a)**(t/d);p=np.cumsum(fr)/SR;x=np.sin(2*np.pi*p) if w=='s' else 2*(p%1)-1;return x*np.minimum(t/.01,1)*np.minimum((d-t)/.03,1)*g
X={'boom':lambda:np.tanh(3*np.sin(2*np.pi*np.cumsum(38+110*np.exp(-tt(1.2)*16))/SR)*np.exp(-tt(1.2)*3.5)+f(nz(1.2),None,1800)*np.exp(-tt(1.2)*6)),
'crash':lambda:f(nz(.9),300,7000)*np.exp(-tt(.9)*6)*1.1+np.pad(X['boom']()[:int(.6*SR)],(0,int(.9*SR)-int(.6*SR)))*.8,
'clic':lambda:np.concatenate([f(nz(.03),1200,6000)*1.4,np.zeros(1800),swp(180,90,.12,.9)]),
'pop':lambda:swp(320,900,.09),'boing':lambda:np.sin(2*np.pi*np.cumsum(190+90*np.sin(2*np.pi*11*tt(.7))*np.exp(-tt(.7)*4))/SR)*np.exp(-tt(.7)*4.5),
'ring':lambda:np.sin(2*np.pi*2100*tt(.8))*(np.sin(2*np.pi*22*tt(.8))>0)*.5+np.sin(2*np.pi*2650*tt(.8))*(np.sin(2*np.pi*22*tt(.8))<0)*.5,
'whoosh':lambda:f(nz(.6),500,4500)*np.sin(np.pi*tt(.6)/.6)**2,'fiu':lambda:swp(500,2600,1.4,.5),'giu':lambda:swp(1900,300,.9,.5),
'toc':lambda:np.concatenate([np.concatenate([f(nz(.09),150,1200)*np.exp(-tt(.09)*45)*1.8,np.zeros(int(.1*SR))]) for _ in range(3)]),
'dong':lambda:sum(a*np.sin(2*np.pi*220*h*tt(2))*np.exp(-tt(2)*k) for h,a,k in((1,.7,2),(2.76,.4,3.5),(5.4,.2,6))),
'ding':lambda:sum(np.sin(2*np.pi*q*tt(.7))*np.exp(-tt(.7)*7)*.5 for q in(1318,1976)),
'tada':lambda:np.concatenate([org([60,64,67,72],.16)*1.2,org([65,69,72,77],.7)*1.6]),'sosp':lambda:f(nz(1.1),500,2400)*np.sin(np.pi*tt(1.1)/1.1)*.6,
'bip':lambda:np.concatenate([np.sin(2*np.pi*1400*tt(.09)),np.zeros(3000),np.sin(2*np.pi*1400*tt(.09))])*.5,'clacson':lambda:(saw(330,tt(.5))+saw(415,tt(.5)))*.35,
'prrt':lambda:saw(95,tt(.6)*(1+.1*np.sin(40*tt(.6))))*(.6+.4*np.sin(2*np.pi*31*tt(.6)))*.6,'sir':lambda:np.sin(2*np.pi*np.cumsum(np.where((tt(1.4)*2.6)%1<.5,900,680))/SR)*.4,
'russ':lambda:f(nz(1.1),90,600)*(.5+.5*np.sign(np.sin(2*np.pi*28*tt(1.1))))*np.sin(np.pi*tt(1.1)/1.1)*1.3,'grr':lambda:np.tanh(3*saw(62,tt(.8))*(.6+.4*np.sin(2*np.pi*24*tt(.8))))*.5,'roar':lambda:f(np.tanh(3*saw(1,np.cumsum(np.linspace(190,75,int(.9*SR)))/SR))+nz(.9)*.4,100,2200)*np.sin(np.pi*tt(.9)/.9)**.5*.9,'miccia':lambda:f(nz(1.0),4000)*.5,'motore':lambda:f(saw(55,tt(1.6))+nz(1.6)*.3,40,500)*np.minimum(tt(1.6),1)*.8,'urlo':lambda:np.sin(2*np.pi*np.cumsum(700+60*np.sin(2*np.pi*9*tt(.8)))/SR)*np.sin(np.pi*tt(.8)/.8)*.35,'gulp':lambda:swp(420,130,.16)}
E={'ep1':dict(fab=[('bip',.5)],anno=[('pop',0),('ding',.5)],zia=[('boom',0)],facile=[('ding',.2)],dormi=[('russ',.6)],click=[('clic',.28),('ring',.45)],esce=[('ring',.05),('whoosh',.7)],storto=[('boing',.2)],gen=[('fiu',.2)],feb=[('crash',.55)],ago=[('gulp',.2)],lun=[('grr',.4),('boom',.75),('grr',1.0)],corri=[('urlo',.15),('whoosh',.8)],dom=[('whoosh',.2),('clic',1.45)],las=[('russ',1.4)],buss=[('toc',1.5),('crash',3.05)],tetto=[('whoosh',.2),('miccia',1.8)],vola=[('fiu',0),('fiu',1.2),('fiu',2.3)],boom=[('boom',.08),('crash',.1),('crash',.55)],vicini=[('ding',.2),('ding',.5),('ding',.8)],cade=[('giu',-.4),('crash',.3)],att=[('giu',-.4),('clic',.5),('boing',.5)],norm=[('dong',.15)],guard=[('gulp',.2),('gulp',1.6)],fine=[('boom',0),('pop',2.4)]),
'ep2':dict(fab=[('bip',.5)],rep=[('motore',0),('pop',.4),('pop',.9)],zia=[('boom',0)],ziap=[],facile=[('ding',.3)],testa=[('gulp',.8)],chiude=[('clic',.2),('boom',.2)],gira=[('whoosh',0),('whoosh',.7),('whoosh',1.4),('fiu',1.5)],citta=[('pop',.4),('tada',.8)],piedi=[('gulp',.4)],due=[('crash',1.3)],arr=[('sir',.2),('sir',1.4)],giud=[('toc',.5)],cond=[('boom',.8)],piangi=[('prrt',1.3)],comm=[('tada',1.4)],legge=[('boom',.75)],festa=[('tada',.2)],lui=[('ding',1.3)],spos=[('tada',.9)],figli=[('pop',.3),('pop',.8),('ding',1.5)],abb=[('grr',1.7),('whoosh',2.2)],vola=[('crash',.45)],att=[('tada',1.4)],guard=[('gulp',.2),('gulp',1.6)],fine=[('boom',0),('giu',1.3)]),
'ep3':dict(fab=[('bip',.5)],zia=[('boom',0)],suona=[('ring',.8),('ring',1.65)],cinque=[('gulp',.6)],sosp=[('sosp',.1)],apri=[('pop',1.45)],tremila=[('tada',.1)],picc=[('bip',.6)],robot=[('bip',.4),('bip',1.0)],rit=[('boom',.6)],bus=[('whoosh',.1),('motore',1.6),('clacson',2.2)],dino=[('roar',.2)],salta=[('crash',.35)],prei=[('boing',.4)],inv=[('pop',.3),('pop',.9),('ding',1.8)],statua=[('tada',.1)],met=[('giu',.1)],dici=[('gulp',.8)],torna=[('sosp',.2),('fiu',1.8)],salvi=[('tada',.3),('ring',2.15)],corri=[('whoosh',.3),('whoosh',1.2),('whoosh',2.1)],att=[('ding',.9),('tada',1.0),('gulp',2.7)],guard=[('gulp',.2),('gulp',1.6)],fine=[('boom',0),('pop',2.4)])}
E['ep4']=dict(ziap=[('boom',0)],inter=[('clic',.55)],sole=[('clic',.42),('giu',.5)],gallo=[('boing',.3)],luna=[('bip',.4)],scala=[('fiu',.8)],arriva=[('russ',1.4)],soll=[('boing',.3),('pop',2)],lamp=[('ding',.4),('pop',.1)],rosa=[('boing',.5)],disco=[('tada',.1)],ballo=[('pop',0),('pop',1.05),('pop',2.2),('tada',2.9)],boll=[('crash',.35)],leggi=[('boom',.35)],scivola=[('giu',.2),('whoosh',1.2),('giu',2)],cade4=[('crash',.25)],norm=[('dong',.2)],guard=[],fine=[('ding',2.0)])
E['ep5']=dict(ziap=[('boom',0)],bido=[('pop',.5),('grr',2.3)],giu=[('gulp',.9),('clic',1.3)],cadi=[('giu',.1)],regno=[('tada',.5)],ban=[('tada',.1)],paura=[('boing',.7)],plas=[('boom',.05)],guer=[('sir',.1),('crash',.9)],mezzo=[('whoosh',.3),('pop',1.2),('whoosh',1.5)],pace=[('pop',.4),('tada',2.2)],dubbio=[('pop',1.4),('pop',1.65),('pop',1.9)],guer2=[('crash',.5)],sciv=[('boing',.7),('boom',1.4)],lancio=[('pop',.2),('fiu',.25)],norm=[('dong',.2)],guard=[],fine=[('ding',2.0)])
E['ep6']=dict(ziap=[('boom',0)],monet=[('ding',.6),('gulp',2.0)],mang=[('crash',.45)],coll=[('bip',.3)],ass=[('ding',.3),('pop',.9)],fila=[('bip',.6)],tuffo=[('fiu',.1),('crash',1.5)],squa=[('boom',.2),('boom',.9),('whoosh',1.3)],gira6=[('whoosh',0),('whoosh',.7),('whoosh',1.4),('fiu',1.5)],sorso=[('gulp',.2),('gulp',.6),('ring',1.05)],futuro=[('fiu',.1),('crash',1.8)],corri=[('whoosh',.1),('whoosh',.8)],ieri=[('russ',.3)],bigl=[('clic',.25)],att6=[('tada',1.2)],guard=[('gulp',.7)],fine=[('ding',2.0)])
E['ep7']=dict(ziap=[('ring',0),('ring',1.3)],pronto=[('clic',.05),('bip',1.0)],si=[('ding',.3),('clic',.72)],risu=[('whoosh',.3),('fiu',.4)],filo=[('fiu',0),('whoosh',.5)],attesa=[('boom',.3),('ding',.7)],schel=[('boing',1.6)],otto=[('pop',.1)],tasto=[('bip',2.55)],bot=[('clic',.12),('giu',.5)],drago=[('roar',.35)],giga=[('pop',.4),('pop',2.3)],silen=[('ding',1.5)],piange=[('roar',.1),('whoosh',.8),('whoosh',1.5)],amici=[('tada',.2)],volo7=[('whoosh',.1),('whoosh',.7)],norm=[('dong',.2)],guard=[],fine=[('pop',2.5)])
E['ep8']=dict(ziap=[('boom',0)],fno=[('grr',.1),('boom',.5)],ftira=[('whoosh',.2),('clic',.9)],fpolo=[('sosp',.1)],fping=[('bip',.4)],fcam=[('boing',.9),('ding',1.6)],fyog=[('grr',.5)],fcapo=[('boom',.1),('grr',.7)],fmondo=[('roar',.3)],fcucc=[('ding',.35)],farr=[('boing',.1)],fre=[('tada',.3)],fcor=[('pop',.2)],fbuio=[('clic',.35)],fchi=[('pop',.2),('pop',1.0),('pop',1.5)],fcubo=[('boom',.4)],norm=[('dong',.2)],guard=[],fine=[('miccia' if 'miccia' in X else 'pop',1.2)])
E['ep9']=dict(ziap=[('boom',0)],ttim=[('clic',1.45),('boom',1.5)],tdoc=[('pop',.1)],tbus=[('giu',.1),('prrt',.8)],tsped=[('fiu',.1)],tspor=[('clic',.2),('clic',.7),('clic',1.2)],tlun=[('motore' if 'motore' in X else 'grr',.3),('boom',1.1)],tmar=[('grr',.2)],tmare=[('ding',.3)],tnon=[('boing',.3)],tfron=[('clic',.1),('whoosh',.5)],tpausa=[('boing',1.2)],tbar=[('fiu',.7),('fiu',2.2)],tappr=[('tada',.7)],tschi=[('giu',.2),('crash',1.02)],tpiat=[('whoosh',.2),('pop',1.0)],norm=[('dong',.2)],guard=[],fine=[('ding',2.0)])
E['ep10']=dict(ziap=[('boom',0)],vcas=[('ding',.7),('ding',.9),('ding',1.1)],vguar=[('boing',.2)],vsce=[('pop',.3),('pop',.8)],vlau=[('ding',.3)],vtal=[('tada',.2)],vcan=[('ding',.2),('pop',1.15),('whoosh',2.4),('whoosh',3.1)],vgiu=[('pop',.5),('pop',.8),('pop',1.1)],vvin=[('tada',.3)],vfam=[('clic',.15),('clic',.85),('clic',1.55),('clic',2.25)],vprof=[('ding',.95),('boom',2.45)],vrug=[('prrt',1.0)],vtor=[('sosp',.4)],vabb=[('pop',1.4),('sosp',1.45)],norm=[('dong',.2)],guard=[],fine=[('boing',1.2)])
E['ep11']=dict(ziap=[('boom',0)],cfac=[('russ',.2),('bip',1.2)],cesce=[('prrt',.1),('pop',.9)],cmille=[('pop',.1),('pop',.4),('pop',.7),('pop',1.0),('pop',1.3)],claz=[('russ',.3),('russ',1.3)],cnaz=[('tada',.4)],cinno=[('sosp',.3)],cmon=[('pop',.1)],cpre=[('tada',.2),('russ',1.8)],cton=[('bip',.3),('bip',.8)],cgri=[('giu',.4)],cspa=[('pop',1.3),('pop',1.6),('pop',1.9)],cdue=[('boing',1.2)],cgar=[('russ',.3),('russ',1.4)],cuno=[('pop',.6)],norm=[('dong',.2)],guard=[],fine=[('whoosh',1.0)])
E['ep12']=dict(ziap=[('boom',0)],barr=[('giu',.4),('crash',1.12)],bsco=[('prrt',.4)],bgui=[('ding',1.6)],bret=[('bip',.3),('bip',.8),('whoosh',1.3)],bpic=[('boom',.4),('ding',1.2),('clic',2.1)],bbim=[('boom',.5)],bven=[('ding',.8),('grr',1.4)],bdol=[('boing',.7)],btu=[('prrt',.65)],bcas=[('whoosh',.2)],blun=[('tada',.2)],brim=[('boom',.3),('boom',.7)],bins=[('whoosh',.1),('whoosh',.8)],bcam=[('giu',.1),('boom',.75)],norm=[('dong',.2)],guard=[],fine=[('boing',1.5)])
G={'ring':.22,'fiu':.35,'giu':.35,'ding':.3,'whoosh':.5,'tada':.4,'miccia':.35,'sir':.3,'boom':.55,'crash':.5,'russ':.5,'motore':.45,'dong':.5}
for d in D:
  if d['id']!='letto':put(S,d['t']-.03,f(nz(.12),700,5000)*np.sin(np.pi*tt(.12)/.12)**2,.18)
  for n,o in E[ep].get(d['id'],[]):put(S,d['t']+o,X[n](),G.get(n,.45))
# --- mix con ducking
V=f(V,85);V/=np.sqrt(np.mean(V[np.abs(V)>.02]**2));V=np.tanh(V*.22)/.22*.15
env=fftconvolve(np.abs(V),np.ones(3000)/3000,'same');du=1-.45*np.clip(env/.1,0,1)
m/=np.sqrt(np.mean(m**2));fd=np.ones(N);fd[-int(.6*SR):]=np.linspace(1,.0,int(.6*SR))
mix=V+m*.062*du*fd+S*.42*(1-.25*np.clip(env/.1,0,1))
mix=np.tanh(mix*1.0);st=np.stack([mix,mix],1);d=int(.011*SR);sd=f(m-dr/np.sqrt(np.mean(dr**2))*0,900)*.018*du*fd;st[:,0]+=sd;st[d:,1]+=-sd[:-d]*.8
st*=min(1,.9/np.abs(st).max());w=wave.open(ep+'.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close();print(ep,N/SR,'voce rms',V.std(),'musica',(m*.062*du).std())
