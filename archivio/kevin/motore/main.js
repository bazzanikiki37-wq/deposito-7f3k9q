import {T,bas} from './lib.js';import {EP} from './shots3.js';
const W=1080,H=1920;const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const x=cv.getContext('2d');document.body.appendChild(cv);
const MU={fno:1.25,fping:1.25,fyog:1.3,fcapo:1.3,fmondo:1.3,fcucc:1.25,farr:1.3,fcor:1.3,ttim:1.25,tdoc:1.25,tlun:1.5,tmar:1.4,tmare:1.25,tnon:1.3,tpausa:1.3,vguar:1.2,vsce:1.4,vlau:1.4,vcan:1.3,vgiu:1.45,vvin:1.35,vfam:1.25,vprof:1.3,vrug:1.35,vabb:1.3,cinno:1.35,cmon:1.35,cgri:1.35,cdue:1.3,cuno:1.3,cton:1.25,bgui:1.25,bdol:1.3,btu:1.3,inter:1.25,sole:1.15,gallo:1.25,luna:1.25,lamp:1.25,boll:1.25,leggi:1.3,ban:1.3,paura:1.4,plas:1.2,dubbio:1.3,pace:1.2,ballo:1.25,giu:1.15,mang:1.3,coll:1.25,bigl:1.3,sorso:1.3,futuro:1.25,otto:1.35,tasto:1.3,drago:1.3,giga:1.25,silen:1.25,pronto:1.25,si:1.3,piange:1.2,amici:1.3,risu:1.25,ep1storto:1.5,ep1anno:1.5,ep1esce:1.35,vicini:1.4,ziap:1.42,fine:1.45,apri:1.95,sosp:1.6,suona:1.5,rit:1.6,picc:1.4,dino:1.4,spos:1.5,figli:1.45,statua:1.3,ep3att:1.4,ep1click:1.35,ep1dormi:1.25,chiude:1.3,giud:1.35,legge:1.4,lui:1.35,ago:1.35,corri:1.3,feb:1.35,letto:1.12,sali:1.35,gira:1.15};let cur=null,curKey='';
function build(ep,sh){if(cur){cur.s.traverse(m=>{if(m.isMesh&&m.material.map){m.material.map.dispose();m.material.dispose()}});cur.sun.shadow.map?.dispose()}
 const s=new T.Scene();const S={s,up:[],fxs:[],bg(c){s.background=new T.Color(c)},c:new T.PerspectiveCamera(40,W/H,.1,60),
  cam(d,y,q={}){S.mu=MU[ep+sh.id]??MU[sh.id]??1.2;S.camD=d;S.camY=y;S.camX=q.x??0;S.cq=q},fx(t,X,Y,t0,c,k=1){S.fxs.push({t,X,Y,t0,c,k})}};
 s.add(new T.HemisphereLight('#fff4e6','#8a6f9a',2.1));const L=new T.DirectionalLight('#fff1d6',2.3);L.position.set(-3,6.5,6);L.castShadow=true;L.shadow.mapSize.set(1024,1024);Object.assign(L.shadow.camera,{left:-4,right:4,top:5,bottom:-3,near:.5,far:20});L.shadow.bias=-.002;L.shadow.normalBias=.03;s.add(L);S.sun=L;S.bg('#4a2f3c');
 S.an=EP[ep][sh.id](S);return S}
const ez=u=>{u=Math.min(1,Math.max(0,u));return u*u*(3-2*u)};
function txt(t,X,Y,fs,c,st=.2,rot=0,maxw=980){x.save();x.translate(X,Y);x.rotate(rot);x.font=`${fs}px Lilita`;let w=x.measureText(t).width;if(w>maxw){fs*=maxw/w;x.font=`${fs}px Lilita`}x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.lineWidth=fs*st;x.strokeStyle='#1c0f18';x.strokeText(t,0,fs*.05);x.strokeText(t,0,0);x.fillStyle=c;x.fillText(t,0,0);x.restore()}
const STOP=new Set('hai alla della dalla dello con che una uno per nella sei tre gli del dal non poi suo tuo ci si ti e è il la lo le i di a da in un l tu tutti quasi sono altri fatto fanno sul sulla tutto prima quando dagli'.split(' '));
window.frame=(ep,D,f,q)=>{const t=f/30;let i=D.findIndex(s=>t<s.t+s.d-1e-6);if(i<0)i=D.length-1;const sh=D[i],key=ep+i;const u=t-sh.t,p=u/sh.d;
 if(key!==curKey||q?.fresh){cur=build(ep,sh);curKey=key;if(!q?.fresh||true)for(let a=0;a<u-1e-6;a+=1/30){cur.an(a,sh.d,a/sh.d)}}
 const S=cur;S.red=0;S.an(u,sh.d,p);S.up.forEach(g=>g(u,sh.d,p));
 const a=S.cq.a??0,d=(S.camD-(S.cq.push??0)*ez(p))*S.mu,h=S.cq.h??0;let sx=0,sy=0;const k=S.shake!=null?u-S.shake:-1;if(k>0&&k<.35){const m=.12*(1-k/.35);sx=Math.sin(k*90)*m;sy=Math.cos(k*77)*m}
 const Y=S.camY-.12*d/4;S.c.position.set((S.camX||0)+(S.camOff||0)+Math.sin(a)*d+sx,Y+h+sy+.1,Math.cos(a)*d);S.c.lookAt((S.camX||0)+(S.camOff||0)+sx,Y+sy,0);
 R.render(S.s,S.c);x.globalAlpha=1;x.drawImage(R.domElement,0,0);
 // vignetta
 const vg=x.createRadialGradient(W/2,H*.45,H*.33,W/2,H*.45,H*.68);vg.addColorStop(0,'rgba(20,8,24,0)');vg.addColorStop(1,'rgba(20,8,24,.42)');x.fillStyle=vg;x.fillRect(0,0,W,H);
 if(S.dark){x.fillStyle=`rgba(8,6,30,${S.dark})`;x.fillRect(0,0,W,H)}if(S.red>0){x.fillStyle=S.blue!=null&&Math.sin(S.blue)<0?'rgba(40,90,255,.2)':`rgba(255,20,20,${S.red})`;x.fillRect(0,0,W,H)}
 if(S.lines){x.strokeStyle=`rgba(255,255,255,${S.lines})`;for(let j=0;j<16;j++){const A=j*.3927+Math.sin(f*3+j*9)*.2,r=720+((f*37+j*91)%160);x.lineWidth=5+j%4*3;x.beginPath();x.moveTo(W/2+Math.cos(A)*r,H*.45+Math.sin(A)*r);x.lineTo(W/2+Math.cos(A)*1300,H*.45+Math.sin(A)*1300);x.stroke()}}
 const fl=S.flash!=null?u-S.flash:-1;if(fl>=0&&fl<.2){x.fillStyle=`rgba(255,255,255,${.9*(1-fl/.2)})`;x.fillRect(0,0,W,H)}
 S.fxs.forEach(e=>{const v=u-e.t0;if(v<0||v>1.25)return;const s=v<.16?.4+v/.16*.8:1.2-Math.min(1,(v-.16)/.1)*.2;x.globalAlpha=v>1?1-(v-1)/.25:1;txt(e.t,e.X*W,e.Y*H-v*18,118*e.k*s,e.c,.2,(e.X<.5?-1:e.X>.5?1:-.6)*.1+Math.sin(v*24)*.02,900);x.globalAlpha=1});
 // cartellino HUD
 {const e=u<.13?.86+.2*Math.sin(u/.13*1.9):1.0;x.save();x.translate(W/2,262);x.rotate(-.022);x.scale(e,e);const w=560,hh=206;x.fillStyle='#1c0f18';x.beginPath();x.roundRect(-w/2-6,-hh/2-2,w+12,hh+16,22);x.fill();x.fillStyle='#fff1d2';x.beginPath();x.roundRect(-w/2,-hh/2,w,hh,18);x.fill();x.fillStyle='#e3262e';x.beginPath();x.roundRect(-w/2,-hh/2,w,50,[18,18,0,0]);x.fill();
  x.fillStyle='#1c0f18';for(const X of[-1,1]){x.beginPath();x.arc(X*(w/2-28),-hh/2+25,9,0,7);x.fill()}
  const q=(t,y,fs,c,m)=>{x.font=`${fs}px Lilita`;const z=x.measureText(t).width;if(z>m)x.font=`${fs*m/z}px Lilita`;x.fillStyle=c;x.textAlign='center';x.textBaseline='middle';x.fillText(t,0,y)};
  let val=sh.hud[1];if(sh.id==='gira'||sh.id==='gira6')val=String(Math.round(Math.min(1200,u*520)));if(ep==='ep1'&&sh.id==='vola')val=Math.round(Math.min(900,u*300))+' M';if(sh.id==='gen')val=Math.round(31+Math.min(59,u*60))+' GIORNI';
  q(sh.hud[0],-hh/2+27,33,'#fff1d2',w-120);q(val,-2,88,'#2a1520',w-50);q(sh.hud[2],72,35,'#8a5a4a',w-60);x.restore()}
 // parola
 let wd=null;for(const w of sh.w)if(t>=w[0]-.03)wd=w;if(wd&&t<sh.w.at(-1)[0]+sh.w.at(-1)[1]+.45){let s=wd[2].replace(/[.,;:!?]+$/,'').toUpperCase();const n=wd[2].toLowerCase().replace(/[.,;:!?]+$/,'').replace(/^.*'/,'');const last=wd===sh.w.at(-1);const key=n.length>3&&!STOP.has(n)&&(n.length>5||last);const v=t-wd[0]+.03,e=v<.09?.8+v/.09*.28:1.08-Math.min(1,(v-.09)/.07)*.08;if(last&&/\?$/.test(sh.text))s+='?';txt(s,W/2,1262,132*e,sh.v==='z'?'#ff9fd0':key?'#ffc91f':'#fff',.22,0,940)}
 // cartello finale
 const tot=D.at(-1).t+D.at(-1).d;const r=tot-t;if(r<1.9){const v=1.9-r;x.fillStyle=`rgba(20,8,24,${Math.min(.5,v*3)})`;x.fillRect(0,0,W,H);const e=v<.15?1.5-v/.15*.5:1;x.save();x.translate(W/2,H*.42);x.rotate(-.05);x.scale(e,e);x.fillStyle='#1c0f18';x.beginPath();x.roundRect(-428,-138,856,290,34);x.fill();x.fillStyle='#e3262e';x.beginPath();x.roundRect(-416,-138,832,270,30);x.fill();x.restore();txt('TIMBRA IL CARTELLINO',W/2,H*.42-48,76*e,'#fff1d2',.12,-.05,780);txt('+ SEGUI KEVIN',W/2,H*.42+52,104*e,'#ffc91f',.14,-.05,780)}
 return cv.toDataURL('image/jpeg',.93).slice(23)};
window.ready=document.fonts.load('80px Lilita').then(()=>true);
