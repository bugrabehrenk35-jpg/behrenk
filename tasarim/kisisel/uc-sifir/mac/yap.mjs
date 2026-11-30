import { createRequire } from 'module'; import path from 'path'; import { spawn } from 'child_process';
const require=createRequire(import.meta.url);
const { chromium }=require(path.join(process.execPath,'../../lib/node_modules/playwright'));
const FPS=30, DUR=17;
const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve('sahne.html')); await p.evaluate(()=>document.fonts.ready);
const prev=process.argv[2]==='prev';
if(prev){ for(const t of [1.2,2.1,3.2,6.1,9.0,10.0,12.9,15.5]){ await p.evaluate(t=>setT(t),t); await p.screenshot({path:`prev-${t}.png`}); } await b.close(); process.exit(0); }
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',String(FPS),'-i','-','-i','ses.wav','-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart','diploma-ligi.mp4'],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<FPS*DUR;i++){ await p.evaluate(t=>setT(t),i/FPS); const buf=await p.screenshot({type:"jpeg",quality:92}); if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r)); }
ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.log('ok');
