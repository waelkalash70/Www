// node render.js <video> <outdir> [fps] [--stills t1,t2,...]
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{
 const [v,out]=[process.argv[2],process.argv[3]];const fps=+(process.argv[4]||30);
 const si=process.argv.indexOf('--stills');const stills=si>0?process.argv[si+1].split(',').map(Number):null;
 fs.mkdirSync(out,{recursive:true});
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('console',m=>{if(m.type()==='error')console.log('ERR',m.text())});p.on('pageerror',e=>console.log('PAGEERR',e.message));
 await p.goto('http://127.0.0.1:8124/engine/index.html?v='+v);
 await p.waitForFunction('window.ready===true',null,{timeout:60000});
 const end=await p.evaluate('t.end');fs.writeFileSync(out+'/anchors.json',JSON.stringify(await p.evaluate('t')));
 const list=stills||[...Array(Math.ceil(end*fps)).keys()].map(i=>i/fps);
 const t0=Date.now();
 for(let k=0;k<list.length;k++){
  const T=list[k];
  const data=await p.evaluate(T=>{renderAt(T);return document.getElementById('c').toDataURL('image/jpeg',0.93)},T);
  fs.writeFileSync(`${out}/${stills?'s_'+T.toFixed(2):'f'+String(k).padStart(5,'0')}.jpg`,Buffer.from(data.split(',')[1],'base64'));
  if(k%300===0)console.log(k,'/',list.length,((Date.now()-t0)/1000).toFixed(0)+'s');
 }
 console.log('fertig',list.length,'Bilder, Ende',end);await b.close();})();
