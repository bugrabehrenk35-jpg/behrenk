import { createRequire } from 'module'; import path from 'path'; import { spawn } from 'child_process';
const require=createRequire(import.meta.url);
const { chromium }=require(path.join(process.execPath,'../../lib/node_modules/playwright'));
const FPS=30,DUR=21,O=process.argv[3]||'.';
const b=await chromium.launch(); const ac=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.resolve('sahne.html'));await p.evaluate(()=>document.fonts.ready);return p};
if(process.argv[2]==='prev'){const p=await ac();for(const t of [1.8,3.55,5.5,6.65,10.5,15,20]){await p.evaluate(t=>setT(t),t);await p.screenshot({path:`${O}/pv-${t}.png`})}await b.close();process.exit(0)}
const ps=await Promise.all([ac(),ac(),ac(),ac()]);
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-vf','scale=in_range=pc:out_range=tv','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart','asgari-ucret-reels.mp4'],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<FPS*DUR;i+=4){const fr=await Promise.all(ps.map(async(p,k)=>{await p.evaluate(t=>setT(t),(i+k)/FPS);return p.screenshot({type:'jpeg',quality:96})}));for(let k=0;k<4&&i+k<FPS*DUR;k++)if(!ff.stdin.write(fr[k]))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('ok');
