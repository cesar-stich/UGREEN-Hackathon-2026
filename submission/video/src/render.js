const {chromium}=require('playwright');
const fs=require('fs');
(async()=>{
 const [,,w,nw,fps,outdir,only]=process.argv; const W=+w,NW=+nw,FPS=+fps;
 const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--enable-webgl']});
 const p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1});
 p.on('pageerror',e=>console.error('PAGEERR',e.message)); p.on('console',m=>{if(m.type()==='error')console.error('CONSOLE',m.text())});
 await p.goto('http://localhost:8765/index.html'); await p.waitForSelector('body[data-ready="1"]',{timeout:60000});
 await p.waitForTimeout(500);
 const total=await p.evaluate(()=>window.totalDur); const N=Math.ceil(total*FPS);
 if(only){ // list of times
   for(const tv of only.split(',').map(Number)){await p.evaluate(t=>window.renderFrame(t),tv);await p.waitForTimeout(80);await p.screenshot({path:`${outdir}/t_${tv.toFixed(1)}.jpg`,type:'jpeg',quality:88});}
   await b.close();return;}
 for(let i=W;i<N;i+=NW){await p.evaluate(t=>window.renderFrame(t),i/FPS);await p.screenshot({path:`${outdir}/f_${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});}
 await b.close();console.log('worker',W,'done');
})();
