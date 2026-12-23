// node yap.mjs erkek|kadin  : ses-<ad>.wav ve ses-<ad>.json (satır başlangıçları) ile videoyu üretir
import { createRequire } from 'module'; import path from 'path'; import fs from 'fs'; import { spawn } from 'child_process';
const require=createRequire(import.meta.url);
const { chromium }=require(path.join(process.execPath,'../../lib/node_modules/playwright'));
const ad=process.argv[2],{T,dur}=JSON.parse(fs.readFileSync(`ses-${ad}.json`)),FPS=30,N=Math.round(dur*FPS);
const S=[0,.4,4.9,8.2,11.9,15.9,18.9,22.4,25.25],R=[0,...T];
const w=t=>{let i=R.length-1;while(i>0&&t<R[i])i--;return i===R.length-1?S[i]+t-R[i]:S[i]+(t-R[i])/(R[i+1]-R[i])*(S[i+1]-S[i])};
const b=await chromium.launch();const ps=await Promise.all([0,1,2].map(async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.resolve('sahne.html'));await p.evaluate(()=>document.fonts.ready);return p}));
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-i',`ses-${ad}.wav`,'-vf','scale=in_range=pc:out_range=tv','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',`asgari-ucret-reels-${ad}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<N;i+=3){const fr=await Promise.all(ps.map(async(p,k)=>{await p.evaluate(t=>setT(t),w((i+k)/FPS));return p.screenshot({type:'jpeg',quality:96})}));for(let k=0;k<3&&i+k<N;k++)if(!ff.stdin.write(fr[k]))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log(ad,'ok',dur);
