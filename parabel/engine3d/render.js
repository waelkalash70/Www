// node render.js <video> <outdir> [fps] [--stills t1,t2,...]
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{
 const [v,out]=[process.argv[2],process.argv[3]];const fps=+(process.argv[4]||30);
 const si=process.argv.indexOf('--stills');const stills=si>0?process.argv[si+1].split(',').map(Number):null;
 fs.mkdirSync(out,{recursive:true});
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('console',m=>{if(m.type()==='error')console.log('ERR',m.text())});p.on('pageerror',e=>console.log('PAGEERR',e.message));
 const path=require('path');const ROOT=path.resolve(__dirname,'..');const MIME={'.js':'text/javascript','.html':'text/html','.json':'application/json','.woff2':'font/woff2','.css':'text/css'};
 await p.route('http://local.parabel/**',r=>{const u=new URL(r.request().url());const f=path.join(ROOT,decodeURIComponent(u.pathname));if(!f.startsWith(ROOT)||!fs.existsSync(f))return r.fulfill({status:404,body:''});r.fulfill({status:200,contentType:MIME[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});});
 await p.goto('http://local.parabel/engine3d/index.html?v='+v+(process.argv.includes('--clean')?'&clean=1':''));
 await p.waitForFunction('window.ready===true',null,{timeout:180000});
 const end=await p.evaluate('t.end');fs.writeFileSync(out+'/anchors.json',JSON.stringify(await p.evaluate('t')));
 const fi=process.argv.indexOf('--frames');let list=stills||[...Array(Math.ceil(end*fps)).keys()].map(i=>i/fps);let idx=list.map((_,i)=>i);if(fi>0){const [a,b]=process.argv[fi+1].split(',').map(Number);idx=idx.filter(i=>i>=a&&i<=b);}
 const ri=process.argv.indexOf('--part');if(ri>0&&!stills){const [k,n]=process.argv[ri+1].split('/').map(Number);const per=Math.ceil(list.length/n);idx=idx.slice(k*per,(k+1)*per);}
 const t0=Date.now();
 for(const k of idx){
  const T=list[k];
  const data=await p.evaluate(T=>{renderAt(T);return document.getElementById('c').toDataURL('image/jpeg',0.93)},T);
  fs.writeFileSync(`${out}/${stills?'s_'+T.toFixed(2):'f'+String(k).padStart(5,'0')}.jpg`,Buffer.from(data.split(',')[1],'base64'));
  if(k%300===0)console.log(k,'/',list.length,((Date.now()-t0)/1000).toFixed(0)+'s');
 }
 console.log('fertig',list.length,'Bilder, Ende',end);await b.close();})();
