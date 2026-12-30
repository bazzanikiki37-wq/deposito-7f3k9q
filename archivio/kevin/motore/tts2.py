import certifi,asyncio,json,subprocess,os,sys
certifi.where=lambda:'/root/.ccr/ca-bundle.crt'
import edge_tts,numpy as np
from testi2 import E2 as EP
V={'n':('it-IT-DiegoNeural','+14%','+0Hz'),'z':('it-IT-IsabellaNeural','+0%','-14Hz')}
SR=44100;sem=asyncio.Semaphore(4)
async def one(ep,i,l):
  f=f'tts2/{ep}_{i}.mp3';v=V[l[1]]
  async with sem:
    for k in range(4):
      try:
        c=edge_tts.Communicate(l[2],v[0],rate=v[1],pitch=v[2],boundary='WordBoundary',proxy=os.environ.get('HTTPS_PROXY'));w=[]
        with open(f,'wb') as o:
          async for x in c.stream():
            if x['type']=='audio':o.write(x['data'])
            elif x['type']=='WordBoundary':w.append((x['offset']/1e7,x['duration']/1e7,x['text']))
        return w
      except Exception as e:
        err=e;await asyncio.sleep(2)
    raise err
async def main():
  os.makedirs('tts2',exist_ok=True)
  for ep,L in EP.items():
    W=await asyncio.gather(*(one(ep,i,l) for i,l in enumerate(L)))
    t=0;out=[];mix=[]
    for i,(l,w) in enumerate(zip(L,W)):
      a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'tts2/{ep}_{i}.mp3','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768
      s=max(0,w[0][0]-.03);e=w[-1][0]+w[-1][1]+.1;a=a[int(s*SR):int(e*SR)]
      gap=.12
      if l[0] in('click','facile','chiude','storto'):gap=.35
      if l[0]=='guard':gap=.55
      if l[0]=='fine':gap=2.6
      d=len(a)/SR+gap
      d=max(d,1.15);d=round(d*30)/30
      b=np.zeros(int(round(d*SR)));b[:len(a)]=a[:len(b)];mix.append(b)
      # parole originali con punteggiatura
      out.append(dict(id=l[0],v=l[1],t=t,d=d,hud=l[3:6],text=l[2],w=[(t+x[0]-s,x[1],x[2]) for x in w]));t+=d
    m=np.concatenate(mix);np.save(f'{ep}_voce.npy',m.astype(np.float32))
    json.dump(out,open(f'{ep}.json','w'),ensure_ascii=False);print(ep,round(t,1),'s',[ (o['id'],round(o['d'],1)) for o in out])
asyncio.run(main())
