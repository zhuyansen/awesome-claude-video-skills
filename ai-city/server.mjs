// JavaScript, server.mjs, Node.js 22, Linux cloud host
import http from 'node:http';
import {readFile} from 'node:fs/promises';
import {timingSafeEqual} from 'node:crypto';
import {WebSocketServer,WebSocket} from 'ws';
import {chromium} from 'playwright-core';
const token=process.env.CITY_TOKEN;
if(!token||token.length<24)throw Error('CITY_TOKEN must contain at least 24 characters');
const port=8080, fps=Math.max(1,Math.min(15,Number(process.env.CITY_FPS)||8));
const width=960,height=540;
const routes=new Map([['/', ['client.html','text/html']],['/game.html',['index.html','text/html']],['/three.module.js',['node_modules/three/build/three.module.js','text/javascript']]]);
const server=http.createServer(async(req,res)=>{
  const path=new URL(req.url,'http://localhost').pathname;
  if(req.method!=='GET'||!routes.has(path)){res.writeHead(404);return res.end();}
  try{const [file,type]=routes.get(path);res.writeHead(200,{'Content-Type':type,'Cache-Control':'no-store','X-Content-Type-Options':'nosniff','Referrer-Policy':'no-referrer','X-Frame-Options':'DENY'});res.end(await readFile(new URL(file,import.meta.url)))}catch{res.writeHead(500);res.end('Unavailable')}
});
const wss=new WebSocketServer({noServer:true,maxPayload:1024,perMessageDeflate:false});
server.on('upgrade',(req,socket,head)=>{if(req.url!=='/stream'){socket.destroy();return}const origin=req.headers.origin;try{if(!origin||new URL(origin).host!==req.headers.host){socket.destroy();return}}catch{socket.destroy();return}wss.handleUpgrade(req,socket,head,ws=>wss.emit('connection',ws))});
let active=null;
const allowed=new Set(['w','a','s','d','e','n','r','Shift']);
function valid(value){if(typeof value!=='string')return false;const a=Buffer.from(value),b=Buffer.from(token);return a.length===b.length&&timingSafeEqual(a,b)}
wss.on('connection',ws=>{
  let authorized=false,browser=null,page=null,context=null,stopped=false,pressed=new Set(),queue=Promise.resolve(),lastInput=Date.now(),count=0,windowStart=Date.now();
  const timeout=setTimeout(()=>ws.close(1008,'Authentication required'),5000);
  const idle=setInterval(()=>{if(authorized&&Date.now()-lastInput>120000)ws.close(1000,'Idle session')},10000);
  const cleanup=async()=>{if(stopped)return;stopped=true;clearTimeout(timeout);clearInterval(idle);try{await browser?.close()}catch{}if(active===ws)active=null};
  ws.on('close',()=>void cleanup());ws.on('error',()=>void cleanup());
  ws.on('message',raw=>{
    let m;try{m=JSON.parse(raw.toString())}catch{return}
    if(!authorized){
      if(m?.type!=='auth'||!valid(m.token)||active){ws.close(1008,'Unauthorized or busy');return}
      authorized=true;active=ws;clearTimeout(timeout);
      void (async()=>{try{
        browser=await chromium.launch({executablePath:'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
        if(stopped){await browser.close();return}
        context=await browser.newContext({viewport:{width,height},deviceScaleFactor:1});
        page=await context.newPage();await page.goto('http://127.0.0.1:'+port+'/game.html',{waitUntil:'domcontentloaded'});
        await page.waitForFunction(()=>document.querySelector('#stats')?.textContent?.includes('ON FOOT'),{timeout:30000});
        await page.addStyleTag({content:'#controls,#help{display:none!important}'});
        ws.send(JSON.stringify({type:'ready',width,height,fps}));
        while(!stopped&&ws.readyState===WebSocket.OPEN){
          const start=Date.now();if(ws.bufferedAmount<512000){const jpg=await page.screenshot({type:'jpeg',quality:65,timeout:5000});if(ws.readyState===WebSocket.OPEN)ws.send(jpg)}
          await new Promise(r=>setTimeout(r,Math.max(0,1000/fps-(Date.now()-start))));
        }
      }catch(e){if(ws.readyState===WebSocket.OPEN){ws.send(JSON.stringify({type:'error',message:'Cloud renderer failed; inspect server logs.'}));ws.close(1011)}console.error(e.message);await cleanup()}})();return;
    }
    if(Date.now()-windowStart>1000){windowStart=Date.now();count=0}if(++count>60)return;
    if(!page||!m||!['down','up','release'].includes(m.type))return;
    if(m.type!=='release'&&!allowed.has(m.key))return;lastInput=Date.now();
    queue=queue.then(async()=>{if(stopped)return;if(m.type==='release'){for(const k of pressed)await page.keyboard.up(k);pressed.clear();return}if(m.type==='down'&&!pressed.has(m.key)){await page.keyboard.down(m.key);pressed.add(m.key)}if(m.type==='up'&&pressed.has(m.key)){await page.keyboard.up(m.key);pressed.delete(m.key)}}).catch(()=>{});
  });
});
server.listen(port,'0.0.0.0',()=>console.log('AI CITY cloud gateway ready'));
