// node yap.mjs [prev KLASOR]
import { createRequire } from 'module'; import path from 'path'; import { spawn } from 'child_process';
const require=createRequire(import.meta.url);const { chromium }=require(path.join(process.execPath,'../../lib/node_modules/playwright'));
const FPS=30,N=Math.round(29.4*FPS),pv=process.argv[2]==='prev',b=await chromium.launch();
const ac=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.resolve('sahne.html'));await p.evaluate(()=>document.fonts.ready);return p};
if(pv){const p=await ac();let i=0;for(const t of [3.4,6.3,8.1,9.6,12.4,15.1,18.3,20.5,22.6,29]){await p.evaluate(t=>setT(t),t);await p.screenshot({path:`${process.argv[3]}/el${i++}.png`})}await b.close();process.exit(0)}
const ps=await Promise.all([ac(),ac(),ac(),ac()]);
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-i','ses.wav','-vf','scale=in_range=pc:out_range=tv','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','elektrik-reels.mp4'],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<N;i+=4){const fr=await Promise.all(ps.map(async(p,k)=>{await p.evaluate(t=>setT(t),(i+k)/FPS);return p.screenshot({type:'jpeg',quality:96})}));for(let k=0;k<4&&i+k<N;k++)if(!ff.stdin.write(fr[k]))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('ok');
