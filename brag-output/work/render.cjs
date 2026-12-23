const {chromium}=require('playwright'),fs=require('fs');const [,,dir,spec,N='4',V='']=process.argv;
const fr=spec=='all'?[...Array(V?720:680).keys()]:spec.split(',').map(Number);
(async()=>{fs.mkdirSync(dir,{recursive:true});const srv=require('child_process').spawn('python3',['-m','http.server','8124','-d','/home/user/khandaq'],{stdio:'ignore'});await new Promise(r=>setTimeout(r,800));
try{await Promise.all([...Array(+N).keys()].map(async w=>{const b=await chromium.launch();const p=await b.newPage({viewport:V?{width:1080,height:1920}:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('response',r=>r.status()>=400&&console.log(r.status(),r.url()));
await p.goto('http://localhost:8124/brag-output/work/page.html'+(V?'?v':''));await p.evaluate(()=>window.ready);
for(let i=w;i<fr.length;i+=+N){await p.evaluate(f=>seek(f),fr[i]);await p.screenshot({path:`${dir}/${String(fr[i]).padStart(4,'0')}.jpg`,type:'jpeg',quality:96})}await b.close()}))}finally{srv.kill()}})()
