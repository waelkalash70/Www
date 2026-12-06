const {chromium}=require('playwright');const fs=require('fs');
(async()=>{
 const [from,to,step]=[+process.argv[2],+process.argv[3],+(process.argv[4]||1)];
 const list=process.argv[5]?process.argv[5].split(',').map(Number):null;
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('console',m=>{if(m.type()==='error')console.log('ERR',m.text())});p.on('pageerror',e=>console.log('PAGEERR',e.message));
 await p.goto('http://127.0.0.1:8123/'+(process.env.PAGE||'index.html'));await p.waitForFunction('window.ready===true',null,{timeout:120000});
 const frames=list||[];if(!list)for(let i=from;i<to;i+=step)frames.push(i);
 for(const i of frames){const t0=Date.now();await p.evaluate(T=>window.renderAt(T),i/30);
  await p.screenshot({path:`${process.env.OUT||'frames'}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:94});
  if(i===frames[0])console.log('frame',i,Date.now()-t0,'ms');}
 await b.close();})();
