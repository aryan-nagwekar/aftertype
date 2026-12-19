const {chromium}=require('playwright'),{spawn}=require('node:child_process'),fs=require('node:fs'),{once}=require('node:events')
const {pathToFileURL}=require('node:url')
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',args:['--enable-gpu']})
 try{
 const p=await browser.newPage({viewport:{width:1920,height:1080}})
 await p.goto(pathToFileURL(__dirname+'/index.html')+'?capture')
 const frame=async t=>Buffer.from(await p.evaluate(t=>{window.seek(t);return document.querySelector('canvas').toDataURL('image/jpeg',.94).split(',')[1]},t),'base64')
 fs.mkdirSync('preview',{recursive:true})
 for(let t of [0,5,9,12,15,19,21,24,26,29,32,35,39,43,46,47,49,50,53,54,58])fs.writeFileSync('preview/'+t+'.jpg',await frame(t))
 if(!(await frame(15)).equals(fs.readFileSync('preview/15.jpg')))throw Error('seek mismatch')
 if(process.argv.includes('--preview'))return
 const ff=spawn('ffmpeg',['-v','error','-n','-f','image2pipe','-framerate','30','-vcodec','mjpeg','-i','-','-c:v','libx264','-threads','4','-preset','veryfast','-crf','17','-vf','scale=in_range=full:out_range=tv,format=yuv420p','-color_range','tv','-pix_fmt','yuv420p','-movflags','+faststart','-an','product.mp4'],{stdio:['pipe','inherit','inherit']})
 const done=once(ff,'close')
 for(let i=0;i<1800;i++){if(!ff.stdin.write(await frame(i/30)))await once(ff.stdin,'drain');if(i%90===0)console.log('frame',i)}
 ff.stdin.end();if((await done)[0])throw Error('ffmpeg')
 }finally{await browser.close()}
})()
