import * as T from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
export {T};
const g=new Uint8Array([120,185,255]);const gm=new T.DataTexture(g,3,1,T.RedFormat);gm.minFilter=gm.magFilter=T.NearestFilter;gm.needsUpdate=true;
const mc={};export const mat=c=>mc[c]??=new T.MeshToonMaterial({color:c,gradientMap:gm});
const glow={};export const bas=c=>glow[c]??=new T.MeshBasicMaterial({color:c});
const OUT=new T.ShaderMaterial({side:T.BackSide,uniforms:{w:{value:.024}},vertexShader:`uniform float w;void main(){vec4 p=projectionMatrix*modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);p.xy+=n.xy*w*vec2(projectionMatrix[0][0],projectionMatrix[1][1]);gl_Position=p;}`,fragmentShader:`void main(){gl_FragColor=vec4(.10,.06,.09,1.);}`});
const gc={};const G=(k,f)=>gc[k]??=f();
export const sph=()=>G('s',()=>new T.SphereGeometry(1,28,18));
export const hemi=(a=Math.PI/2)=>G('h'+a,()=>new T.SphereGeometry(1,28,12,0,7,0,a));
export const box=(w,h,d,r=.06)=>G(`b${w},${h},${d},${r}`,()=>new RoundedBoxGeometry(w,h,d,3,Math.min(r,w/2.1,h/2.1,d/2.1)));
export const cyl=(a,b,h,n=24)=>G(`c${a},${b},${h},${n}`,()=>new T.CylinderGeometry(a,b,h,n));
export const cap=(r,h)=>G(`p${r},${h}`,()=>new T.CapsuleGeometry(r,h,6,16));
export const tor=(r,t,a=Math.PI*2)=>G(`t${r},${t},${a}`,()=>new T.TorusGeometry(r,t,10,28,a));
export function o(par,geo,c,p=[0,0,0],r=[0,0,0],s=1,ol=true){
  const m=new T.Mesh(geo,typeof c==='string'?mat(c):c);m.position.set(...p);m.rotation.set(...r);Array.isArray(s)?m.scale.set(...s):m.scale.setScalar(s);
  m.castShadow=ol;m.receiveShadow=true;if(ol){const e=new T.Mesh(geo,OUT);m.add(e)}par.add(m);return m}
export function grp(par,p=[0,0,0],r=[0,0,0],s=1){const x=new T.Group();x.position.set(...p);x.rotation.set(...r);x.scale.setScalar(s);par.add(x);return x}
export function label(par,txt,w,h,bg,fg,p,r=[0,0,0],fs=.62){
  const c=document.createElement('canvas');c.width=512;c.height=Math.round(512*h/w);const x=c.getContext('2d');if(bg){x.fillStyle=bg;x.fillRect(0,0,512,c.height)}
  const L=txt.split('\n');let f=c.height*fs/L.length;x.font=`${f}px Lilita`;const mw=Math.max(...L.map(l=>x.measureText(l).width));if(mw>470){f*=470/mw;x.font=`${f}px Lilita`}
  x.fillStyle=fg;x.textAlign='center';x.textBaseline='middle';L.forEach((l,i)=>x.fillText(l,256,c.height*(i+.5)/L.length+(L.length>1?0:f*.03)));
  const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:t,transparent:!bg}));m.position.set(...p);m.rotation.set(...r);par.add(m);return m}
export const SK='#f0b48c',SK2='#d98f6c';
export function face(par,q={}){ // q: r,gap,y,z,skin,lid,mouth,brow,r2
  const r=q.r??.2,gap=q.gap??r*1.15,y=q.y??0,z=q.z??0,E=[];
  for(const s of[-1,1]){const R=s>0?(q.r2??r):r;const e=grp(par,[s*gap,y,z]);e.scale.set(R,R,R*.55);
    o(e,sph(),'#fffdf5');const pu=o(e,sph(),'#1b1420',[0,0,.74],[0,0,0],[.36,.42,.3],false);const gl=o(e,sph(),bas('#ffffff'),[.14,.2,.97],[0,0,0],.1,false);
    const l=o(e,hemi(),q.skin??SK2,[0,0,0],[0,0,0],1.14);let b=null;if(q.brow){b=o(par,cap(.035,.2),q.brow,[s*gap,y+R*1.35,z+R*.3],[0,0,Math.PI/2+s*.12])}
    E.push({e,pu,gl,l,b,s,by:y+R*1.35})}
  const mg=grp(par,[0,q.my??y-r*1.9,q.mz??z+.02]);const ms=q.ms??r*1.2;
  const el=o(mg,sph(),'#5c1722',[0,0,0],[0,0,0],[ms,ms*.3,.05]);const tg=o(mg,sph(),'#ef6a78',[0,-ms*.3,.035],[0,0,0],[ms*.5,ms*.25,.03],false);
  const ar=o(mg,tor(1,.12,Math.PI),'#3a1520',[0,0,.02],[0,0,Math.PI],ms,false);
  const F={E,mg,lid(v,v2){E.forEach((e,i)=>e.l.rotation.x=-1.25+(i&&v2!=null?v2:v)*2.75);return F},look(x,y){E.forEach(e=>{const m=Math.min(1,.55/(Math.hypot(x*.5,y*.5)+1e-6));const X=x*.5*m,Y=y*.5*m,Z=.74-(X*X+Y*Y)*.55;e.pu.position.set(X,Y,Z);e.gl.position.set(X+.14,Y+.2,Z+.22)});return F},
    mouth(k,a=1){el.visible=k!=='smile'&&k!=='sad';ar.visible=!el.visible;tg.visible=k==='open'&&a>.35;
      if(k==='flat')el.scale.set(ms*.8,ms*.09,.04);if(k==='o')el.scale.set(ms*.4*a,ms*.5*a,.05);if(k==='open')el.scale.set(ms*.85,Math.max(.02,ms*.75*a),.05);
      tg.scale.set(ms*.5,ms*.28*a,.03);tg.position.y=-ms*.38*a;ar.rotation.z=k==='sad'?0:Math.PI;ar.position.y=k==='sad'?-ms*.5:ms*.4;return F},
    brow(a,up=0){E.forEach(e=>{if(e.b){e.b.rotation.z=Math.PI/2-e.s*a;e.b.position.y=e.by+up}});return F}};
  return F.lid(q.lid??.2).look(0,0).mouth(q.mouth??'flat')}
function limb(par,p,c1,c2,len,hr){const a=grp(par,p);o(a,cap(.085,len),c1,[0,-len/2-.03,0]);const h=o(a,sph(),c2,[0,-len-.12,0],[0,0,0],hr);a.h=h;return a}
export function kevin(par,p=[0,0,0],ry=0,s=1,q={}){
  const k=grp(par,p,[0,ry,0],s),b=grp(k);const V=q.pig?'#8fb7d9':'#ff7a1a';
  const lL=grp(b,[-.19,.42,0]),lR=grp(b,[.19,.42,0]);const bareL=q.mutande;
  for(const l of[lL,lR]){o(l,cap(.11,.16),bareL?SK:'#2f6f73',[0,-.14,0]);o(l,box(.25,.17,.38,.08),q.sock?(l===lL?q.sock:q.sock2??q.sock):'#5a3a28',[0,-.33,.06])}
  if(bareL)o(b,sph(),'#ffffff',[0,.52,0],[0,0,0],[.37,.22,.3]);
  o(b,cap(.35,.34),V,[0,.85,0],[0,0,0],[1,1,.86]);if(!q.pig){for(const y of[.72,.98])o(b,cyl(.363,.363,.075),'#ffe95e',[0,y,0],[0,0,0],[1,1,.86],false);o(b,box(.2,.12,.03,.01),'#fff6dc',[.15,1.09,.3],[-.15,.2,0])}
  const aL=limb(b,[-.36,1.1,0],V,q.pig?SK:'#ffd23f',.36,.12),aR=limb(b,[.36,1.1,0],V,q.pig?SK:'#ffd23f',.36,.12);
  const H=grp(b,[0,1.32,0]);o(H,sph(),SK,[0,.42,0],[0,0,0],[.52,.57,.49]);for(const x of[-1,1])o(H,sph(),SK,[x*.53,.36,0],[0,0,0],[.1,.15,.09]);
  for(const x of[-1,1])o(H,sph(),'#a5668f',[x*.2,.33,.4],[.1,x*.35,0],[.17,.09,.07],false);
  const f=face(H,{r:.17,r2:.215,gap:.2,y:.47,z:.4,skin:'#dd9a78',brow:'#6b3a22',my:.13,mz:.46,ms:.17});
  o(H,sph(),'#ee8f73',[0,.31,.54],[0,0,0],[.12,.1,.12]);
  o(H,box(.09,.1,.03,.015),'#fffbe8',[.05,.1,.52],[0,0,0],1,false);
  const he=grp(H,[.03,.84,0],[-.12,0,-.16]);if(!q.nohelm){o(he,hemi(),'#ffc91f',[0,0,0],[0,0,0],[.4,.34,.42]);o(he,cyl(.47,.49,.05),'#ffc91f',[0,0,.05]);o(he,box(.1,.1,.72,.05),'#ffe27a',[0,.3,0]);label(he,'K',.18,.18,null,'#c4361f',[0,.14,.41],[-.35,0,0],.95)}else{for(let i=0;i<5;i++)o(he,cap(.03,.16),'#6b3a22',[-.16+i*.08,.12,0],[0,0,.5-i*.25])}
  Object.assign(k,{b,H,f,aL,aR,lL,lR,he,arms(l,r,fl=0,fr=0){aL.rotation.set(-fl,0,-l);aR.rotation.set(-fr,0,r);return k},run(t,v=14){const s=Math.sin(t*v);lL.rotation.x=s;lR.rotation.x=-s;aL.rotation.set(-s*1.3,0,-.5);aR.rotation.set(s*1.3,0,.5);b.position.y=Math.abs(Math.cos(t*v))*.12;b.rotation.x=.16;return k}});
  k.arms(.25,.25);f.lid(.55,.4);return k}
export function zia(par,p=[0,0,0],ry=0,s=1,q={}){
  const k=grp(par,p,[0,ry,0],s),b=grp(k);const D=q.pig?'#f2a7c3':'#8b3fa0';
  for(const x of[-1,1])o(b,box(.27,.15,.42,.07),'#ff8fb8',[x*.24,.08,.1]);
  o(b,sph(),D,[0,.72,0],[0,0,0],[.68,.66,.56]);o(b,sph(),D,[0,1.12,.02],[0,0,0],[.54,.42,.47]);
  const rs=(i)=>((Math.sin(i*91.7)*4375.5)%1+1)%1;for(let i=0;i<26;i++){const a=(rs(i)-.5)*2.6,y=(rs(i+50)-.4)*1.0,c=Math.sqrt(1-y*y);o(b,sph(),q.pig?'#fff':'#e8b53a',[Math.sin(a)*c*.675,.74+y*.62,Math.cos(a)*c*.555],[0,a,0],[.06,.05,.03],false)}
  const aL=limb(b,[-.55,1.2,0],D,SK,.4,.12),aR=limb(b,[.55,1.2,0],D,SK,.4,.12);
  const H=grp(b,[0,1.42,.04]);o(H,sph(),SK,[0,.4,0],[0,0,0],[.47,.5,.44]);
  const hc='#b5312f';[[0,.86,-.02,.33],[-.32,.76,0,.28],[.32,.76,0,.28],[-.5,.48,-.05,.25],[.5,.48,-.05,.25],[0,.62,-.3,.46],[-.45,.2,-.15,.2],[.45,.2,-.15,.2],[-.16,.96,.1,.2],[.18,.97,.08,.2]].forEach(a=>o(H,sph(),hc,a.slice(0,3),[0,0,0],a[3]));
  if(q.pig)for(const x of[-.3,0,.3])o(H,cyl(.09,.09,.3,12),['#6fd3e8','#ffd23f','#7ed957'][Math.round(x/.3)+1],[x,.98-Math.abs(x)*.3,.2],[0,0,Math.PI/2]);
  const f=face(H,{r:.13,gap:.18,y:.42,z:.37,skin:'#5fb7c9',brow:'#5a1a18',my:.1,mz:.41,ms:.15,lid:.4});
  for(const x of[-1,1]){o(H,tor(.17,.03),'#1f1b2e',[x*.19,.42,.47],[0,0,0],[1.08,.9,1],false);o(H,cap(.03,.08),'#1f1b2e',[x*.38,.56,.44],[0,0,-x*.9],1,false);o(H,sph(),'#ffd23f',[x*.47,.16,.08],[0,0,0],.07)}
  o(H,sph(),SK2,[0,.28,.45],[0,0,0],[.08,.08,.09]);f.mg.children[0].material=mat('#c4163a');
  Object.assign(k,{b,H,f,aL,aR,arms(l,r,fl=0,fr=0){aL.rotation.set(-fl,0,-l);aR.rotation.set(-fr,0,r);return k},talk(t){f.mouth('open',.25+.6*Math.abs(Math.sin(t*13)*Math.cos(t*5)));H.rotation.z=Math.sin(t*6)*.05;return k}});return k}
// creature
export function sock(par,p,s=1,c1='#e84a4a',c2='#fff3da',lid=.3){const k=grp(par,p,[0,0,0],s);for(let i=0;i<6;i++)o(k,cyl(.3,.3,.2),i%2?c1:c2,[0,1.35-i*.19,0]);o(k,cyl(.35,.35,.16),c1,[0,1.5,0]);o(k,sph(),c2,[0,.3,.05],[0,0,0],[.31,.3,.34]);o(k,cap(.27,.25),c1,[0,.27,.3],[Math.PI/2,0,0]);k.f=face(k,{r:.12,gap:.13,y:1.12,z:.27,lid,skin:c1,my:.88,mz:.3,ms:.1});return k}
export function monday(par,p,s=1,n=1){const k=grp(par,p,[0,0,0],s);o(k,box(1,1,.42,.1),'#8c98ad',[0,.85,0]);o(k,box(1.02,.26,.44,.06),'#c93434',[0,1.28,0]);label(k,'LUN',.7,.24,null,'#fff',[0,1.28,.232],[0,0,0],.95);
  for(const x of[-1,1]){o(k,tor(.07,.025),'#ddd',[x*.28,1.45,.05],[0,1.57,0])}const l1=o(k,cap(.07,.2),'#3b4252',[-.22,.2,0]),l2=o(k,cap(.07,.2),'#3b4252',[.22,.2,0]);o(k,box(.12,.42,.05,.02),'#24406e',[0,.5,.24]);
  k.f=face(k,{r:.13,gap:.17,y:.98,z:.2,lid:.45,skin:'#6d7890',brow:'#2a2f3b',my:.75,mz:.225,ms:.13,mouth:'sad'});k.f.brow(-.45);
  const a1=limb(k,[-.5,.85,0],'#8c98ad','#fff',.28,.09),a2=limb(k,[.5,.85,0],'#8c98ad','#fff',.28,.09);k.run=(t)=>{const s=Math.sin(t*15+n*1.7);l1.rotation.x=s;l2.rotation.x=-s;k.position.y=(p[1]||0)+Math.abs(s)*.15;a1.rotation.set(-1.5+s*.3,0,-.2);a2.rotation.set(-1.5-s*.3,0,.2);k.rotation.z=s*.08};return k}
export function clock(par,p,s=1){const k=grp(par,p,[0,0,0],s);o(k,cyl(.62,.62,.34,32),'#e2483d',[0,.75,0],[Math.PI/2,0,0]);o(k,cyl(.52,.52,.02,32),'#fff8e6',[0,.75,.18],[Math.PI/2,0,0],1,false);const b=[];for(const x of[-1,1]){b.push(o(k,hemi(),'#ffc91f',[x*.38,1.33,0],[0,0,-x*.55],.25));o(k,cap(.07,.14),'#ffc91f',[x*.34,.14,0],[0,0,x*.4])}
  const f=face(k,{r:.14,gap:.18,y:.86,z:.17,lid:.2,skin:'#e2483d',my:.55,mz:.2,ms:.14,brow:'#5a1a18'});k.f=f;k.ring=t=>{k.rotation.z=Math.sin(t*60)*.09;k.position.y=(p[1]||0)+Math.abs(Math.sin(t*30))*.1};return k}
export function trex(par,p,ry=0,s=1,q={}){const k=grp(par,p,[0,ry,0],s),c=q.c??'#59b36a';o(k,sph(),c,[0,1.2,0],[.2,0,0],[.62,.8,.65]);o(k,sph(),'#d9efb0',[0,1.12,.2],[.2,0,0],[.45,.62,.52],false);for(const x of[-1,1]){o(k,sph(),c,[x*.45,.65,0],[0,0,0],[.27,.42,.36]);o(k,box(.34,.2,.55,.09),c,[x*.45,.12,.15])}
  o(k,cyl(.05,.36,1.3,14),c,[0,.75,-.95],[-1.9,0,0]);const H=grp(k,[0,2.05,.2]);o(H,box(.85,.62,1.1,.24),c,[0,.25,.2]);const j=o(H,box(.74,.18,.95,.08),c,[0,-.15,.25],[.15,0,0]);for(let i=0;i<5;i++)o(H,cyl(.06,.005,.14,8),'#fffbe8',[-.28+i*.14,-.06,.72],[0,0,0],1,false);
  const a=[];for(const x of[-1,1])a.push(limb(k,[x*.4,1.5,.5],c,c,.14,.08));const f=face(H,{r:.16,gap:.27,y:.52,z:.5,lid:.35,skin:'#3f8f52',my:-9});for(let i=0;i<4;i++)o(k,cyl(.005,.12,.2,8),'#ef8f3a',[0,1.75-i*.3,-.55-i*.15],[-.9,0,0]);
  if(q.cap){o(H,cyl(.42,.42,.18),'#22345e',[0,.66,.1]);o(H,box(.7,.05,.35,.02),'#111827',[0,.6,.6]);label(H,'CONTROLLORE',.7,.15,null,'#ffd23f',[0,.68,.53],[0,0,0],.9)}Object.assign(k,{H,j,a,f});return k}
export function pigeon(par,p,ry=0,s=1){const k=grp(par,p,[0,ry,0],s);o(k,sph(),'#8a93a8',[0,.55,0],[.35,0,0],[.36,.42,.48]);o(k,sph(),'#5fa38f',[0,.92,.2],[0,0,0],[.2,.26,.2]);const H=grp(k,[0,1.22,.26]);o(H,sph(),'#7a849b',[0,0,0],[0,0,0],.25);o(H,cyl(.005,.07,.2,8),'#f2a33a',[0,-.04,.3],[1.57,0,0]);k.f=face(H,{r:.1,gap:.13,y:.05,z:.18,lid:.3,skin:'#5f687d',my:-9});for(const x of[-1,1]){o(k,cyl(.025,.025,.25,8),'#ef7a4a',[x*.13,.12,0]);o(k,box(.14,.04,.2,.02),'#ef7a4a',[x*.13,.02,.06])}o(k,box(.09,.34,.04,.02),'#c93434',[0,.6,.47],[-.15,0,0]);k.H=H;return k}
// ambienti
export function floor(S,c1,c2,n=16){const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');x.fillStyle=c1;x.fillRect(0,0,128,128);x.fillStyle=c2;x.fillRect(0,0,64,64);x.fillRect(64,64,64,64);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(n,n);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;const m=new T.Mesh(new T.PlaneGeometry(40,40),new T.MeshToonMaterial({map:t,gradientMap:gm}));m.rotation.x=-Math.PI/2;m.receiveShadow=true;S.s.add(m);return m}
export function wall(S,c,z=-2.6,c2){o(S.s,box(20,9,.2),c,[0,4.4,z],[0,0,0],1,false);if(c2)o(S.s,box(20,1.2,.1),c2,[0,.6,z+.14]);}
export function gear(S,p,r,c,v=1){const k=grp(S.s,p);o(k,cyl(r,r,.2,28),c,[0,0,0],[1.57,0,0]);for(let i=0;i<10;i++){const a=i/10*6.283;o(k,box(r*.32,r*.3,.2,.03),c,[Math.cos(a)*r*1.08,Math.sin(a)*r*1.08,0],[0,0,a])}o(k,cyl(r*.35,r*.35,.26,20),'#3b2f3a',[0,0,.02],[1.57,0,0]);S.up.push(t=>k.rotation.z=t*v);return k}
export function factory(S,q={}){S.bg('#4a2f3c');floor(S,'#c98a4b','#b87740');wall(S,q.w??'#2f7f86',-2.8,'#1f5a62');
  gear(S,[-1.7,3.1,-2.5],.62,'#e0a63a',1.2);gear(S,[-.75,3.75,-2.55],.42,'#c45a35',-1.8);gear(S,[1.75,1.9,-2.5],.5,'#e0a63a',-1.4);
  for(const y of[2.1,2.35])o(S.s,cyl(.09,.09,12,12),y>2.2?'#c45a35':'#d7d0bd',[0,y,-2.55],[0,0,1.57]);o(S.s,cyl(.16,.16,.2),'#8d8674',[.6,2.22,-2.5],[0,0,1.57]);
  if(q.sign!==0){const g=grp(S.s,[.55,3.35,-2.4],[0,0,.05]);o(g,box(2.1,.72,.1,.05),'#3b2f3a');label(g,'FABBRICA\nABUSIVA',2,.64,'#ffd23f','#3b1f1a',[0,0,.06],[0,0,0],.92)}
  if(q.belt){o(S.s,box(9,.5,.9,.06),'#5d5566',[0,.3,-1.4]);const it=[];for(let i=0;i<9;i++)it.push(o(S.s,box(.42,.4,.42,.05),['#d9a066','#c98a4b'][i%2],[0,.77,-1.4]));S.up.push(t=>it.forEach((m,i)=>m.position.x=((i*1+t*1.1)%9)-4.5))}
  const l=grp(S.s,[0,4.6,-.6]);o(l,cyl(.02,.02,2),'#222',[0,.9,0],[0,0,0],1,false);o(l,cyl(.12,.5,.35),'#d9482f',[0,-.15,0]);o(l,sph(),bas('#fff2b0'),[0,-.32,0],[0,0,0],.17,false);S.up.push(t=>l.rotation.z=Math.sin(t*1.5)*.08)}
export function bedroom(S,q={}){S.bg('#241d3d');floor(S,'#5a4568','#523e60',10);wall(S,'#4b4a86',-2.2,'#3a3870');const w=grp(S.s,[.75,2.7,-2.05]);o(w,box(1.2,1.3,.08),'#e9dfc9');o(w,box(1.02,1.12,.1,.02),bas(q.day?'#ffd98a':'#1d2657'),[0,0,.02],[0,0,0],1,false);if(!q.day)o(w,sph(),bas('#fff3c4'),[.2,.2,.08],[0,0,0],[.17,.17,.02],false);o(w,box(.06,1.1,.06,.01),'#e9dfc9',[0,0,.08],[0,0,0],1,false);
  const b=grp(S.s);o(b,box(1.9,.35,2.6,.1),'#8a5a3b',[0,.25,-.5]);o(b,box(1.8,.3,2.5,.14),'#f4efe2',[0,.52,-.5]);o(b,box(2,1.3,.18,.12),'#8a5a3b',[0,.75,-1.8]);o(b,box(1,.24,.55,.12),'#fff',[0,.76,-1.35]);return b}
export function city(S,q={}){S.bg(q.sky??'#141a45');for(let i=0;i<13;i++){const h=1.6+((i*37)%7)*.45,x=-6+i*1.0;o(S.s,box(.92,h,.9,.03),['#3d3f78','#4d4688','#35507c'][i%3],[x,h/2+(q.y??0),q.z??-5]);for(let j=0;j<h*2.2-1;j++)for(const k of[-.22,.22])if((i*7+j*3+(k>0?1:0))%3)o(S.s,box(.17,.2,.03,.01),bas('#ffd970'),[x+k,.4+j*.42+(q.y??0),(q.z??-5)+.46],[0,0,0],1,false)}}
export function stars(S,n=60){for(let i=0;i<n;i++){const a=((i*7919)%1000)/1000,b=((i*104729)%1000)/1000;o(S.s,sph(),bas('#ffffff'),[-9+a*18,-2+b*14,-11],[0,0,0],.03+.03*((i%5)/5),false)}}
export function button(par,p,s=1){const k=grp(par,p,[0,0,0],s);o(k,cyl(.5,.6,.3),'#ffd23f',[0,.15,0]);for(let i=0;i<8;i++)o(k,box(.12,.31,.03,.01),'#2a2230',[Math.sin(i*.785)*.55,.15,Math.cos(i*.785)*.55],[0,i*.785,0],1,false);k.c=o(k,cyl(.36,.38,.22),'#e3262e',[0,.38,0]);return k}
export function burst(S,p,t0,n=14,cols=['#ffd23f','#ff7a1a','#fff'],sp=3,gr=4,sz=.09){const L=[];for(let i=0;i<n;i++){const a=i*2.4,e=((i*37)%10)/10;L.push([o(S.s,sph(),bas(cols[i%cols.length]),p,[0,0,0],sz,false),Math.cos(a)*sp*(.5+e*.6),Math.sin(a)*sp*(.5+e*.6)+1,(e-.3)*2])}S.up.push(t=>{const u=t-t0;L.forEach(([m,x,y,z])=>{m.visible=u>0&&u<1.4;if(m.visible){m.position.set(p[0]+x*u,p[1]+y*u-gr*u*u/2,p[2]+z*u);m.scale.setScalar(sz*Math.max(.01,1-u/1.4))}})})}
export function year(par,txt,p,s,c,f=true){const k=grp(par,p,[0,0,0],s);const m={2:[[.35,.12,0,.62],[.12,.35,.2,.45],[.35,.12,0,.31],[.12,.35,-.2,.16],[.5,.12,0,0]],0:[[.42,.12,0,.62],[.12,.6,.2,.31],[.12,.6,-.2,.31],[.42,.12,0,0]],7:[[.5,.12,0,.62],[.12,.6,.17,.28]],6:[[.4,.12,0,.62],[.12,.6,-.2,.31],[.4,.12,0,.31],[.12,.3,.2,.16],[.4,.12,0,0]]};
  [...txt].forEach((ch,i)=>m[ch].forEach(([w,h,x,y])=>o(k,box(w+.06,h+.06,.24,.05),c[i%c.length],[-.99+i*.66+x,y+.1,0])));if(f)k.f=face(k,{r:.13,gap:.16,y:1.0,z:.1,lid:.2,skin:c[0],my:-9});return k}
