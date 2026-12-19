const {chromium}=require('playwright'),{pathToFileURL}=require('node:url')
;(async()=>{
 const b=await chromium.launch({channel:'chrome'})
 try{
 const p=await b.newPage({viewport:{width:1440,height:1040}})
 const errors=[];p.on('pageerror',e=>errors.push(e.message))
 await p.goto(pathToFileURL(process.cwd()+'/index.html').href)
 await p.screenshot({path:'dashboard.png'})
 await p.locator('nav button').nth(1).click()
 for(let i=0;i<3;i++){
  await p.locator('[data-mode]').nth(i).click()
  if(await p.locator('.pct').innerText()!==['+43.2%','+14.2%','+3.8%'][i])throw Error('metric')
 }

 await p.click('#watch');await p.waitForFunction(()=>document.querySelector('video').currentTime>0.1,null,{timeout:9000});await p.click('#close')
 for(const width of [1440,390]){
 await p.setViewportSize({width,height:950})
 for(let i=0;i<7;i++){
  await p.locator('nav button').nth(i).click()
  if(!i)for(let m of ['duo','opus','haiku','sonnet','all']){
    await p.selectOption('#pilotModel',m)
    const totals={duo:[53,51,64],opus:[1,7,32],haiku:[23,23,32],sonnet:[30,28,32],all:[54,58,96]}[m]
    const shown=await p.locator('.result').allTextContents()
    if(shown.length!==2||shown.some((t,i)=>t!==totals[i]+' of '+totals[2]+' solved'))throw Error('pilot totals '+m+JSON.stringify(shown))
    if(await p.locator('#view').innerText().then(s=>/NaN|undefined|Infinity/.test(s)))throw Error('pilot')
  }
  if(await p.locator('#model').isVisible()) for(let m of ['haiku','sonnet','opus']){
    await p.selectOption('#model',m)
    if(i===1)for(let s of ['outbox','rollup','shifts','pipeline','telemetry','All systems'])await p.selectOption('#system',s)
    if(await p.locator('main').innerText().then(s=>/NaN|undefined|Infinity/.test(s)))throw Error('missing data')
  }
  if(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1))throw Error('overflow '+width+' '+i)
 }}
 if(errors.length)throw Error(errors.join(';'))
 console.log('All dashboard views, model and system filters, mobile widths, video playback OK')
 }finally{await b.close()}
})()
