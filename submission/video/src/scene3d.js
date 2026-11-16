import * as THREE from './three.module.js';
export function create(canvas){
  const W=1280,H=720;
  const r=new THREE.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true});
  r.setPixelRatio(1); r.setSize(W,H,false);
  const scene=new THREE.Scene(); scene.background=new THREE.Color(0xc4ccd4); scene.fog=new THREE.FogExp2(0xc4ccd4,0.006);
  const cam=new THREE.PerspectiveCamera(48,W/H,0.5,700);
  let seed=11; const rnd=()=>{seed=(seed*16807)%2147483647;return (seed-1)/2147483646;};
  const lc=(a,b,t)=>new THREE.Color(a).lerp(new THREE.Color(b),t);
  const sm=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x);};
  const ramp=(t,a,b)=>sm((t-a)/(b-a));
  const pts=[[-125,30],[-88,-8],[-52,16],[-18,-24],[16,-4],[48,-36],[86,-6],[122,-26]].map(([x,z])=>new THREE.Vector3(x,0,z));
  const curve=new THREE.CatmullRomCurve3(pts,false,'centripetal');
  const nrmAt=u=>{const t=curve.getTangentAt(u);return new THREE.Vector3(-t.z,0,t.x).normalize();};
  function ribbon(w,y,color){
    const n=500,pos=[],idx=[];
    for(let i=0;i<=n;i++){const u=i/n,p=curve.getPointAt(u),nr=nrmAt(u);
      pos.push(p.x+nr.x*w/2,y,p.z+nr.z*w/2,p.x-nr.x*w/2,y,p.z-nr.z*w/2);
      if(i<n){const a=i*2;idx.push(a,a+1,a+2,a+1,a+3,a+2);}}
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setIndex(idx);
    return new THREE.Mesh(g,new THREE.MeshBasicMaterial({color,side:THREE.DoubleSide}));
  }
  const sidewalk=ribbon(14,0.015,0xa5a5a0), road=ribbon(8,0.02,0x3a3d42), line=ribbon(0.3,0.04,0xe9e9e9);
  scene.add(sidewalk,road,line);
  const ground=new THREE.Mesh(new THREE.PlaneGeometry(900,600),new THREE.MeshStandardMaterial({color:0x7c7e80,roughness:1}));
  ground.rotation.x=-Math.PI/2; scene.add(ground);
  const grid=new THREE.GridHelper(900,180,0x101a38,0x0a1126); grid.position.y=0.011; grid.material.transparent=true; scene.add(grid);
  const hemi=new THREE.HemisphereLight(0xdfe8f2,0x8a8a84,1.1); scene.add(hemi);
  const dl=new THREE.DirectionalLight(0xfff2dd,0.9); dl.position.set(-60,90,40); scene.add(dl);
  function winTex(seed2){const c=document.createElement('canvas');c.width=64;c.height=128;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,64,128);
    let s=seed2;const rr=()=>{s=(s*16807)%2147483647;return (s-1)/2147483646;};
    for(let row=0;row<15;row++)for(let col=0;col<6;col++){x.fillStyle='rgba(55,70,88,.85)';x.fillRect(4+col*10,4+row*8,6,5);}
    const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t;}
  function emTex(seed2){const c=document.createElement('canvas');c.width=64;c.height=128;const x=c.getContext('2d');x.fillStyle='#000';x.fillRect(0,0,64,128);
    let s=seed2;const rr=()=>{s=(s*16807)%2147483647;return (s-1)/2147483646;};
    for(let row=0;row<15;row++)for(let col=0;col<6;col++){const v=rr();if(v<0.34){x.fillStyle=v<0.07?'rgba(120,170,255,.9)':`rgba(255,${200+Math.floor(rr()*40)},${130+Math.floor(rr()*40)},${0.5+rr()*0.5})`;x.fillRect(4+col*10,4+row*8,6,5);}}
    const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t;}
  const dayC=[0xcfc8ba,0xa6b4c8,0xb4aea6,0x8fb0e0];
  const mats=dayC.map((c,i)=>new THREE.MeshStandardMaterial({color:c,roughness:.9,map:winTex(3+i),emissive:0xffffff,emissiveMap:emTex(5+i*4),emissiveIntensity:0}));
  const samples=[];for(let i=0;i<=150;i++)samples.push(curve.getPointAt(i/150));
  let placed=0,tries=0;const blds=[];
  while(placed<230&&tries<2500){tries++;const x=(rnd()-.5)*340,z=(rnd()-.5)*220;let ok=true;
    for(const p of samples){if(Math.hypot(p.x-x,p.z-z)<13){ok=false;break;}} if(!ok)continue;
    const w=4+rnd()*7,d=4+rnd()*7,h=5+Math.pow(rnd(),2)*28;
    const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mats[Math.floor(rnd()*4)]);m.position.set(x,h/2,z);m.rotation.y=(rnd()-.5)*0.2;scene.add(m);blds.push(m);placed++;}
  // stops with people
  const stops=[];
  const bodyGeo=new THREE.CapsuleGeometry(.3,.95,4,8), headGeo=new THREE.SphereGeometry(.24,10,8);
  const NP=20*8; const bodies=new THREE.InstancedMesh(bodyGeo,new THREE.MeshStandardMaterial({roughness:.9}),NP), heads=new THREE.InstancedMesh(headGeo,new THREE.MeshStandardMaterial({color:0xc89a7a,roughness:.9}),NP);
  const clothes=[0x2a2f3a,0x7a2e2e,0x2f4f6f,0x8a8a8a,0xd8d8d0,0x3d5a3d,0x1f1f26,0xb5651d]; const dm=new THREE.Object3D(); let pi=0;
  for(let i=0;i<20;i++){const u=(i+.5)/20,p=curve.getPointAt(u),nr=nrmAt(u);const pos=p.clone().addScaledVector(nr,5.4);
    const pole=new THREE.Mesh(new THREE.CylinderGeometry(.22,.22,3.2,8),new THREE.MeshBasicMaterial({color:0xcfe0ff}));pole.position.set(pos.x,1.6,pos.z);scene.add(pole);
    const sign=new THREE.Mesh(new THREE.BoxGeometry(1.4,.8,.12),new THREE.MeshBasicMaterial({color:0x2a6cff}));sign.position.set(pos.x,3.3,pos.z);sign.lookAt(pos.x+nr.x*5,3.3,pos.z+nr.z*5);scene.add(sign);
    const ring=new THREE.Mesh(new THREE.TorusGeometry(1.8,.2,8,28),new THREE.MeshBasicMaterial({color:0x3b8cf0}));ring.rotation.x=Math.PI/2;ring.position.set(pos.x,.1,pos.z);scene.add(ring);
    stops.push({u,pos});
    for(let k=0;k<8;k++){const a=rnd()*6.283,rr=1+rnd()*2.6;const x=pos.x+Math.cos(a)*rr+nr.x*1.5,z=pos.z+Math.sin(a)*rr+nr.z*1.5;const sc=.9+rnd()*.25;
      dm.position.set(x,.8*sc+.3,z);dm.scale.set(1,sc,1);dm.rotation.y=rnd()*6;dm.updateMatrix();bodies.setMatrixAt(pi,dm.matrix);bodies.setColorAt(pi,new THREE.Color(clothes[Math.floor(rnd()*clothes.length)]));
      dm.position.set(x,1.55*sc+.35,z);dm.updateMatrix();heads.setMatrixAt(pi,dm.matrix);pi++;}}
  scene.add(bodies,heads);
  function beam(pos,h,col=0xff4d4f){const g=new THREE.Group();
    const b=new THREE.Mesh(new THREE.CylinderGeometry(1.1,1.1,h,20,1,true),new THREE.MeshBasicMaterial({color:col,transparent:true,opacity:.35,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}));b.position.y=h/2;g.add(b);
    const core=new THREE.Mesh(new THREE.CylinderGeometry(.25,.25,h,8),new THREE.MeshBasicMaterial({color:0xff8a8c,transparent:true,opacity:.9}));core.position.y=h/2;g.add(core);
    const ring=new THREE.Mesh(new THREE.RingGeometry(1.6,2.2,40),new THREE.MeshBasicMaterial({color:col,transparent:true,opacity:.7,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,depthWrite:false}));ring.rotation.x=-Math.PI/2;ring.position.y=.12;g.add(ring);
    g.position.set(pos.x,0,pos.z);g.userData={b,ring,core};scene.add(g);return g;}
  const main=[11,12].map(i=>beam(stops[i].pos,30));
  const extra=[1,3,5,7,9,15,17,19].map(i=>beam(stops[i].pos,16));
  const pl=new THREE.PointLight(0xff3b3d,300,45,2);pl.position.set((stops[11].pos.x+stops[12].pos.x)/2,8,(stops[11].pos.z+stops[12].pos.z)/2);scene.add(pl);
  const incMid=new THREE.Vector3((stops[11].pos.x+stops[12].pos.x)/2,0,(stops[11].pos.z+stops[12].pos.z)/2);
  for(const m of blds){if(Math.hypot(m.position.x-incMid.x,m.position.z-incMid.z)<30)scene.remove(m);}
  // textures for bus signs
  function textTex(txt,fg,bg,w=256,h=64,fs=40){const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');x.fillStyle=bg;x.fillRect(0,0,w,h);x.fillStyle=fg;x.font=`700 ${fs}px Inter, Arial`;x.textAlign='center';x.textBaseline='middle';x.fillText(txt,w/2,h/2+2);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t;}
  const signTex=textTex('LÍNEA 47','#ffb347','#120d05',256,64,42), numTex=textTex('47','#ffffff','#c8322f',96,96,64), plateTex=textTex('A4Y-047','#222','#f2c200',128,48,30);
  const winMat=new THREE.MeshBasicMaterial({color:0x25313f}); const glassMat=new THREE.MeshBasicMaterial({color:0x1a2530});
  const L=[ [0x2e9bd8,0xf4f4f0], [0x2f8f4e,0xf4f4f0], [0xf08a24,0xf4f4f0], [0xb3262e,0xf4f4f0], [0x2a54a8,0xf4f4f0], [0x2e9bd8,0xf4f4f0] ];
  function makeBus(liv,combi){const g=new THREE.Group();const len=combi?6.6:10.5,hh=combi?2.7:3.1,wd=2.55;
    const lower=new THREE.Mesh(new THREE.BoxGeometry(wd,hh*.42,len),new THREE.MeshStandardMaterial({color:liv[0],roughness:.6,emissive:liv[0],emissiveIntensity:.28}));lower.position.y=.55+hh*.21;g.add(lower);
    const upper=new THREE.Mesh(new THREE.BoxGeometry(wd,hh*.58,len),new THREE.MeshStandardMaterial({color:liv[1],roughness:.6,emissive:0xffffff,emissiveIntensity:.32}));upper.position.y=.55+hh*.42+hh*.29;g.add(upper);
    const win=new THREE.Mesh(new THREE.BoxGeometry(wd+.04,hh*.3,len*.78),winMat);win.position.set(0,.55+hh*.42+hh*.3,-len*.05);g.add(win);
    const ws=new THREE.Mesh(new THREE.PlaneGeometry(wd*.9,hh*.36),glassMat);ws.position.set(0,.55+hh*.42+hh*.3,len/2+.02);g.add(ws);
    const sign=new THREE.Mesh(new THREE.PlaneGeometry(wd*.78,.4),new THREE.MeshBasicMaterial({map:signTex}));sign.position.set(0,.55+hh*.98+.12,len/2+.02);g.add(sign);
    const num=new THREE.Mesh(new THREE.PlaneGeometry(.62,.62),new THREE.MeshBasicMaterial({map:numTex}));num.position.set(wd*.28,.55+hh*.42+hh*.12,len/2+.04);g.add(num);
    const plate=new THREE.Mesh(new THREE.PlaneGeometry(.8,.3),new THREE.MeshBasicMaterial({map:plateTex}));plate.position.set(0,.62,len/2+.03);g.add(plate);
    for(const sx of[-.85,.85]){const hl=new THREE.Mesh(new THREE.BoxGeometry(.45,.28,.1),new THREE.MeshBasicMaterial({color:0xffffee}));hl.position.set(sx,.95,len/2+.03);g.add(hl);
      const tl=new THREE.Mesh(new THREE.BoxGeometry(.45,.26,.1),new THREE.MeshBasicMaterial({color:0xff2b2b}));tl.position.set(sx,1.0,-len/2-.03);g.add(tl);
      for(const sz of combi?[-len*.3,len*.3]:[-len*.3,len*.28]){const wh=new THREE.Mesh(new THREE.CylinderGeometry(.55,.55,.3,14),new THREE.MeshBasicMaterial({color:0x0b0b0d}));wh.rotation.z=Math.PI/2;wh.position.set(sx*1.5,.55,sz);g.add(wh);}}
    return g;}
  function makeCar(col){const g=new THREE.Group();const b=new THREE.Mesh(new THREE.BoxGeometry(1.9,.8,4.2),new THREE.MeshStandardMaterial({color:col,roughness:.5}));b.position.y=.75;g.add(b);
    const c=new THREE.Mesh(new THREE.BoxGeometry(1.7,.7,2.2),glassMat);c.position.set(0,1.45,-.2);g.add(c);const roof=new THREE.Mesh(new THREE.BoxGeometry(1.72,.1,2.1),new THREE.MeshStandardMaterial({color:col}));roof.position.set(0,1.85,-.2);g.add(roof);
    for(const sx of[-.7,.7]){const hl=new THREE.Mesh(new THREE.BoxGeometry(.4,.2,.08),new THREE.MeshBasicMaterial({color:0xffffee}));hl.position.set(sx,.85,2.12);g.add(hl);
      const tl=new THREE.Mesh(new THREE.BoxGeometry(.4,.2,.08),new THREE.MeshBasicMaterial({color:0xff2b2b}));tl.position.set(sx,.85,-2.12);g.add(tl);}
    return g;}
  const veh=[];
  const spec=[[0,0],[1,0],[2,1],[3,0],[4,0],[5,1],[0,0],[2,0]];
  spec.forEach(([li,cb],i)=>{const b=makeBus(L[li],cb);scene.add(b);veh.push({g:b,u0:(i*0.127+0.05)%1,sp:(i%2?-1:1)*(0.026+0.003*(i%4)),lane:(i%2?-1:1)*1.9});});
  veh[0].u0=0.06;veh[0].sp=0.03;veh[0].lane=1.9;
  [[0xf2c200],[0xf2c200],[0xeeeeee],[0x9a2b2b],[0xdddddd],[0x2b3f66]].forEach(([c],i)=>{const g=makeCar(c);scene.add(g);veh.push({g,u0:(i*0.171+0.11)%1,sp:(i%2?-1:1)*(0.034+0.004*(i%3)),lane:(i%2?-1:1)*(1.7+(i%2)*.4)});});
  function pose(b,t){let u=(b.u0+b.sp*t)%1;if(u<0)u+=1;const uu=Math.min(.999,Math.max(.001,u));
    const p=curve.getPointAt(uu),tn=curve.getTangentAt(uu),nr=nrmAt(uu);return {p:p.clone().addScaledVector(nr,b.lane),tn:tn.clone().multiplyScalar(b.sp>=0?1:-1),nr};}
  const bcols=[0xcfc8ba,0xa6b4c8,0xb4aea6,0x8fb0e0];
  function render(t,tm){
    const nt=ramp(t,11,24);
    scene.background.copy(lc(0xc4ccd4,0x02040a,nt)); scene.fog.color.copy(scene.background); scene.fog.density=0.006+0.0045*nt;
    hemi.color.copy(lc(0xdfe8f2,0x5a78d8,nt));hemi.groundColor.copy(lc(0x8a8a84,0x000000,nt));hemi.intensity=1.1-0.15*nt;
    dl.color.copy(lc(0xfff2dd,0x7f9bff,nt));dl.intensity=0.9-0.4*nt;
    mats.forEach((m,i)=>{m.color.copy(lc(dayC[i],0x0a0e18,nt));m.emissiveIntensity=.85*nt;});
    ground.material.color.copy(lc(0x7c7e80,0x04060b,nt));sidewalk.material.color.copy(lc(0xa5a5a0,0x070b14,nt));road.material.color.copy(lc(0x3a3d42,0x141c2c,nt));line.material.color.copy(lc(0xe9e9e9,0x3b82ff,nt));
    grid.material.opacity=nt;winMat.color.copy(lc(0x25313f,0xffe6a8,nt));
    veh.forEach(b=>{const o=pose(b,t+6);b.g.position.copy(o.p);b.g.lookAt(o.p.clone().add(o.tn));});
    const o=pose(veh[0],t+6);const hero=o.p.clone();
    const a=0.25+0.11*t;
    const A=hero.clone().addScaledVector(o.tn,13*Math.cos(a)).addScaledVector(o.nr,-(5+9*Math.sin(a))).add(new THREE.Vector3(0,2.7+0.3*Math.sin(t*.7),0));
    const Alook=hero.clone().add(new THREE.Vector3(0,1.9,0));
    const th=0.35+0.045*t;const C=new THREE.Vector3(5,0,-6);
    const B=new THREE.Vector3(C.x+Math.cos(th)*98,64,C.z+Math.sin(th)*98);
    const Cp=new THREE.Vector3(incMid.x+Math.cos(th+1.3)*48,38-ramp(t,24,34)*6,incMid.z+Math.sin(th+1.3)*48);
    const bb=ramp(t,8.2,19), cc=ramp(t,22,33);
    cam.position.copy(A.clone().lerp(B,bb).lerp(Cp,cc));
    cam.lookAt(Alook.clone().lerp(C,bb).lerp(incMid.clone().add(new THREE.Vector3(0,7,0)),cc));
    const gi=ramp(t,tm.inc0,tm.inc0+1.2);
    main.forEach((g,i)=>{g.visible=gi>0.01;g.scale.set(1,gi,1);const p=.5+.5*Math.sin(t*3+i);g.userData.b.material.opacity=.22+.2*p;g.userData.ring.scale.setScalar(1+.35*((t*.8+i*.4)%1));g.userData.ring.material.opacity=.8*(1-((t*.8+i*.4)%1));});
    pl.intensity=300*gi*(.7+.3*Math.sin(t*3))*nt;
    extra.forEach((g,i)=>{const a2=tm.extra0+(tm.extra1-tm.extra0)*i/extra.length;const e=ramp(t,a2,a2+.8);g.visible=e>.01;g.scale.set(1,e,1);const p=.5+.5*Math.sin(t*2.4+i*1.7);g.userData.b.material.opacity=.15+.18*p;g.userData.ring.scale.setScalar(1+.3*((t*.7+i*.3)%1));g.userData.ring.material.opacity=.6*(1-((t*.7+i*.3)%1));});
    r.render(scene,cam);
    const q=incMid.clone().add(new THREE.Vector3(0,33,0)).project(cam);
    return {lab:{x:(q.x*.5+.5)*W,y:(-q.y*.5+.5)*H,vis:q.z<1},nt};
  }
  return {render};
}
