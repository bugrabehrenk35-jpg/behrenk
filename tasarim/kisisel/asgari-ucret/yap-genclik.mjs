// node yap-genclik.mjs [prev KLASOR | ses-adi]  : ses-adi verilirse sahneler ses-<ad>.json'a göre zamanlanır
import { createRequire } from 'module'; import path from 'path'; import fs from 'fs'; import { spawn } from 'child_process';
const require=createRequire(import.meta.url);const { chromium }=require(path.join(process.execPath,'../../lib/node_modules/playwright'));
const ad=process.argv[2],pv=ad==='prev',J=ad&&!pv?JSON.parse(fs.readFileSync(`ses-${ad}.json`)):null,T=J?J.T.map((t,i)=>i?t-.15:0):null,FPS=30,N=Math.round((J?J.dur:23.5)*FPS);
const b=await chromium.launch();const ac=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.resolve('genclik.html'));await p.evaluate(()=>document.fonts.ready);if(T)await p.evaluate(x=>{T=x},T);return p};
if(pv){const p=await ac();for(const t of [2.4,4.1,6.6,9.7,12.9,16.6,19.6,23]){await p.evaluate(t=>setT(t),t);await p.screenshot({path:`${process.argv[3]}/pv-${t}.png`})}await b.close();process.exit(0)}
const ps=await Promise.all([ac(),ac(),ac()]);
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-',...(J?['-i',`ses-${ad}.wav`]:['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']),'-vf','scale=in_range=pc:out_range=tv','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',`asgari-ucret-genclik${J?'-'+ad:''}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<N;i+=3){const fr=await Promise.all(ps.map(async(p,k)=>{await p.evaluate(t=>setT(t),(i+k)/FPS);return p.screenshot({type:'jpeg',quality:95})}));for(let k=0;k<3&&i+k<N;k++)if(!ff.stdin.write(fr[k]))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('ok');
