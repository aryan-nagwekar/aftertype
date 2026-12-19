// AFTERTYPE / a tabletop film. Coordinates in machine space, face up.
const T=THREE,canvas=document.querySelector('canvas')
const renderer=new T.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true})
renderer.setSize(1920,1080,false)
const scene=new T.Scene(),cam=new T.PerspectiveCamera(34,16/9,.1,100)
scene.background=new T.Color(0x243ded)
const clock={t:0},tl=gsap.timeline({paused:true}).to(clock,{t:60,duration:60,ease:'none'})
const clamp=x=>Math.min(1,Math.max(0,x)),S=x=>.5-.5*Math.cos(Math.PI*clamp(x))
const black='#151820',cream='#fff6da',red='#fa381c',blue='#1e38d5',green='#027050'
function add(geo,mat,x,y,z){
 const m=new T.Mesh(geo,mat);m.position.set(x,y,z);scene.add(m);return m
}
function solid(color){return new T.MeshPhongMaterial({color,specular:0x26262a,shininess:55})}
scene.add(new T.HemisphereLight(0xfffafa,0x8996ed,.78))
for(const [x,y,z,p] of [[-5,7,5,.74],[6,-2,2,.32]]){
 let l=new T.DirectionalLight(0xfff6e9,p);l.position.set(x,y,z);scene.add(l)
}
function box(x,y,z,w,h,d,r,c){
 const a=w/2-r,b=h/2-r,s=new T.Shape(),q=Math.min(r,d*.4)
 s.moveTo(-a+r,-b);s.lineTo(a-r,-b);s.quadraticCurveTo(a,-b,a,-b+r)
 s.lineTo(a,b-r);s.quadraticCurveTo(a,b,a-r,b);s.lineTo(-a+r,b)
 s.quadraticCurveTo(-a,b,-a,b-r);s.lineTo(-a,-b+r);s.quadraticCurveTo(-a,-b,-a+r,-b)
 return add(new T.ExtrudeGeometry(s,{depth:d,bevelSize:r,bevelThickness:q,bevelSegments:7,curveSegments:10}),solid(c),x,y,z-d-q)
}
function disk(x,y,z,r,d,col){
 let m=add(new T.CylinderGeometry(r,r,d,80),solid(col),x,y,z-d/2)
 m.rotation.x=Math.PI/2;return m
}
function art(w,h,paint){
 const c=document.createElement('canvas');c.width=w;c.height=h
 const g=c.getContext('2d')
 const text=(s,x,y,n,col=black,font='Courier New',align='left')=>{
  g.textAlign=align;g.font='bold '+n+'px "'+font+'"';g.fillStyle=col;g.fillText(s,x,y)
 }
 const fill=(x,y,a,b,col)=>{g.fillStyle=col;g.fillRect(x,y,a,b)}
 paint(g,text,fill)
 let m=new T.CanvasTexture(c);m.anisotropy=4;return m
}
function plane(x,y,z,w,h,map){
 return add(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map,transparent:true,depthWrite:false}),x,y,z)
}
const shade=art(512,512,(g,t,f)=>{
 const p=g.createRadialGradient(256,256,1,256,256,255)
 p.addColorStop(0,'#030526dc');p.addColorStop(.58,'#04082588');p.addColorStop(1,'#06063900');f(0,0,512,512,p)
})
plane(.55,-.8,-.61,20,11,shade)
box(0,0,.04,12,6, .59,.35,'#181925')
box(0,0,1,12,6,.65,.32,'#e5dfcd')
for(let y of [-2.08,2.08]){
 box(0,y,1.047,9.5,.53,.09,.12,'#988f82')
 box(0,y,1.09,9.32,.42,.1,.09,black)
 box(0,y,1.12,9.11,.18,.08,.04,'#050508')
}
for(let x of [-5.43,5.43])for(let y of [-2.43,2.43]){
 disk(x,y,1.01,.143,.04,'#524f4b');disk(x,y,1.035,.117,.05,'#b5b4aa')
 box(x,y,1.04,.16,.028,.02,.005,'#55534a').rotation.z=x*y
}
for(let i=0;i<14;i++)box(-5.32,1.33-i*.205,1.01,.45,.075,.03,.022,'#363331')
box(-1.45,-.29,1.06,6.65,1.92,.12,.16,'#77766d')
box(-1.45,-.29,1.13,6.5,1.81,.15,.14,black)
plane(-1.44,1.16,1.016,6.62,.74,art(1324,148,(g,t,f)=>{
 t('AFTERTYPE',3,121,128,black,'Arial Black')
 for(let i=0;i<83;i++)f(977+i*4,34,1+(i*i%3),82,black)
}))
const bx=3.69
disk(bx,0,1.032,1.42,.08,'#928b80');disk(bx,0,1.09,1.34,.12,black)
const ring=disk(bx,0,1.51,1.18,.45,'#ac200a'),key=disk(bx,0,1.56,1.15,.125,'#ff3914')
const label=plane(bx,0,1.565,2.18,2.18,art(512,512,(g,t)=>{
 t('RUN',256,237,110,cream,'Arial','center');t('TESTS',256,340,100,cream,'Arial','center')
}))
const screen=plane(-1.45,-.29,1.145,6.19,1.48,null)
const displays=[
 ['CHAT HISTORY','Still failing', '#ff7451'],['AFTERTYPE','Scoring…'],['SEVEN STUDIES','3,342 trials'],
 ['STRICT GRADER   /   96 TRIALS','51 retries'],['FLEXIBLE GRADER   /   96','18 retries'],['V3   /   192 TRIALS','Printing…'],['REPLAY','Checking…'],
 ['REPLAY','Complete'],['AFTERTYPE','Ready'],
 ['CALM HISTORY','Try again.'],['ANGRY HISTORY','F***ING FIX IT!','#ff7451'],
 ['SAME FINAL REQUEST','Please fix it.']
].map(([a,b,c='#bcff81'])=>art(1238,296,(g,t,f)=>{
 f(0,0,1238,296,'#121b1b');t(a,29,76,57,c);t(b,22,230,117,c)
 for(let i=0;i<296;i+=5)f(0,i,1238,1,'#07121561')
}))
const pilot=disk(5.32,0,1.055,.116,.07,red)
function sheet(bg,draw){
 return art(1408,2400,(g,t,f)=>{
 f(0,0,1408,2400,bg)
 let seed=32411
 for(let i=0;i<95000;i++){
 seed=seed*16807%2147483647;let x=seed%1408;seed=seed*16807%2147483647
 f(x,seed%2400,2,2,'#2016040b')
 }
 for(let y=42;y<2400;y+=80)for(let x of [38,1370]){
  g.beginPath();g.arc(x,y,13,0,Math.PI*2);g.fillStyle='#242942';g.fill()
 }
 function rule(y){for(let x=95;x<1310;x+=26)f(x,y,15,4,black)}
 draw(g,t,f,rule)
 })
}
const chat=sheet('#fff3d7',(g,t,f,rule)=>{
 t('AFTERTYPE    /    SCRIPTED CHAT',100,140,59);rule(195)
 t('YOU',100,315,55,red)
 t('WHY IS MY CODE',91,510,171,black,'Impact')
 t('STILL BROKEN?',90,710,185,red,'Impact')
 rule(795);t('YOU',100,922,55,red)
 t('Join three empty strings',100,1045,94,black,'Arial')
 t('with commas.',100,1160,101,black,'Arial')
 t('CODING AGENT',100,1330,55,blue)
 t('return joined',92,1480,132)
 f(94,1550,1215,270,red)
 t("join(',', ['', '', ''])",130,1650,72,cream)
 t('Expected ",,". Got "".',130,1764,88,cream,'Arial')
 t('YOU',100,1960,55,red)
 t('FIX THE',96,2185,171,black,'Impact');t('F***ING',592,2185,163,red,'Impact');t('BUG!',1050,2185,137,black,'Impact');rule(2290)
})
const slip=sheet('#fffcf1',(g,t,f,rule)=>{
 t('PILOT   /   HAIKU + SONNET',94,128,59,blue)
 t('No clear advantage',700,335,113,black,'Arial','center')
 t('CALM',110,470,65,blue,'Arial Black');t('AFTER ANGER',710,470,65,blue,'Arial Black')
 t('53 of 64',110,603,99,black,'Arial');t('51 of 64',710,603,99,black,'Arial');rule(690)
 t('SOLVES / 32',99,811,62,blue);t('CALM',759,811,58,blue,'Courier New','center');t('AFTER ANGER',1111,811,56,blue,'Courier New','center')
 for (const [i,[model,calm,angry]] of [['Haiku',23,23],['Sonnet',30,28]].entries()){
  const y=934+i*120
  t(model,100,y,87,black,'Arial');t(String(calm),759,y,90,black,'Arial','center');t(String(angry),1111,y,90,black,'Arial','center')
 }
 rule(1110)
 t('Opus refused 52 of 64 trials.',101,1220,77,red,'Arial')
 t('No explanation in any refusal.',101,1330,68,black,'Arial')
 rule(1405)
 t('26',91,1660,230,black,'Arial Black')
 t('passing fixes',475,1554,89,black,'Arial');t('failed on format.',475,1655,89,red,'Arial')
 f(88,1770,1232,550,'#142121')
 t('22',124,2040,238,'#bcff81','Arial Black')
 t('retries sent back',485,1923,84,cream,'Arial');t('identical code.',485,2026,84,cream,'Arial')
})
// Deform the continuous strip in world space. The inlet swallows the leading edge.
function strip(map,dir){
 const geo=new T.PlaneGeometry(8.8,15,12,160)
 const mesh=add(geo,new T.MeshBasicMaterial({map,vertexColors:true,side:T.DoubleSide}),0,0,0)
 const pos=geo.attributes.position,uv=geo.attributes.uv
 const col=new T.BufferAttribute(new Float32Array(pos.count*3),3)
 geo.setAttribute('color',col);mesh.frustumCulled=false
 return (amount,t)=>{
  mesh.visible=amount>.001;if(!mesh.visible)return
  for(let i=0;i<pos.count;i++){
   const row=Math.floor(i/13)/160,d=(dir===1?1-row:row)*amount,x=pos.getX(i)
   const h=.42*(1-Math.exp(-d*3))+.27*Math.sin(1.25*d-t*1.8)*Math.min(1,d)*(.32+d/18)+.013*x*x*Math.min(1,d)
   const shade=.99-.28*Math.exp(-d*4)-.053*Math.cos(1.25*d-t*1.8)*Math.min(1,d)
   pos.setY(i,dir*(2.08+d));pos.setZ(i,1.13+h)
   uv.setY(i,dir===1?1-amount/15+d/15:1-d/15);col.setXYZ(i,shade,shade,shade)
  }
  pos.needsUpdate=uv.needsUpdate=col.needsUpdate=true
 }
}
const input=strip(chat,1),output=strip(slip,-1)
const stamp=plane(0,-15.86,2.35,7.22,.64,art(1150,110,(g,t,f)=>{
 f(0,0,1150,110,'#bcff81');t('SAME CODE. SECOND CALL.',575,81,72,black,'Courier New','center')
}))
const hud=new T.Scene(),front=new T.OrthographicCamera(-960,960,540,-540,.1,10)
front.position.z=3
function caption(str){
 const map=art(1800,110,(g,t,f)=>{
 g.font='bold 48px Arial';let w=g.measureText(str).width+86
 f(900-w/2,3,w,103,black);t(str,900,73,48,cream,'Arial','center')
 })
 const m=new T.Mesh(new T.PlaneGeometry(1800,110),new T.MeshBasicMaterial({map,transparent:true}))
 hud.add(m);return m
}
const subs=[
 [0,3.15,'Ever yelled at AI while coding?'],
 [3.25,6.65,'Then you calm down and ask again.'],
 [6.75,10.6,'Does the shouting still affect the fix?'],
 [10.7,14.3,'Same bug. Different histories. Same final request.'],
 [14.45,18.4,'I ran 192 conversations on eight Python bugs.'],
 [18.5,22.2,'Including six earlier studies, 3,342 trials in all.'],
 [22.3,26.95,'In the pilot, I tested two ways to grade replies.'],
 [27.2,30.5,'In a calm chat, Sonnet passed every test.'],
 [30.65,33.6,'The grader still asked it to try again.'],
 [33.7,36.85,'The retry removed two lines of Markdown.'],
 [37.05,41.35,'The Python stayed exactly the same.'],
 [42.05,45.45,'Did earlier yelling help fix more bugs?'],
 [45.55,49.45,'I counted Opus separately because it rarely answered.'],
 [49.55,52.06,'My strict grader required bare JSON.'],
 [52.15,55.72,'That rule triggered extra paid calls.']
].map(([a,b,s])=>[a,b,caption(s)])
const endArt=art(1920,1080,(g,t,f)=>{
 t('AFTERTYPE',960,288,182,cream,'Arial Black','center')
 t('Check the format before paying for another try.',960,394,65,'#caff84','Arial','center')
 t('ARYAN NAGWEKAR    /    GITHUB.COM/ARYAN-NAGWEKAR/AFTERTYPE',960,1020,34,cream,'Courier New','center')
})
const endCard=new T.Mesh(new T.PlaneGeometry(1920,1080),new T.MeshBasicMaterial({map:endArt,transparent:true}))
hud.add(endCard)
renderer.autoClear=false
function sceneAt(time){
 const t=time<27?time*34.5/27:time<42?34.5+(time-27)*4.9/15:time<55.2?39.4+(time-42)*15.8/13.2:time
 const feed=S((t-22.7)/4.4)
 input(15*(1-feed),t)
 output(15*S((t-33.1)/12.8)*(1-S((t-55.1)/1.1)),t)
 const click=S((t-22)/.24)-S((t-22.46)/.4)
 ;[ring,key,label].forEach((m,i)=>m.position.z=[1.285,1.4975,1.565][i]-.34*click)
 const state=[22.22,25,29.7,32.3,34.5,49.9,52,55.8].filter(v=>t>=v).length
 screen.material.map=displays[t>=15.8&&t<21.1?(t<17.55?9:t<19.25?10:11):state]
 pilot.material.color.set(state===0?red:state===4||state>=7?'#76fd3c':'#ffb717')
 stamp.visible=time>=52.6&&t<55.15;stamp.scale.setScalar(1+.6*(1-S((time-52.6)/.23)))
 // Optical moves. x,y target, view width, horizontal & vertical offset, roll.
 let shot
 function move(a,b,start,len){let p=S((t-start)/len);shot=a.map((v,i)=>v+(b[i]-v)*p)}
 if(t<13){
  let y=14.35-3.64*S((t-2.6)/2.6)-3.73*S((t-7)/2.6)-3.24*S((t-11)/2)
  shot=[0,y,10.6+.65*Math.sin(.8*t),1.3*Math.cos(.5*t),-1.3,.045*Math.cos(t*.65)]
 }else if(t<15.8)move([0,3.76,11,-.3,-1,0],[0,1.25,19,-5,-8,-.13],13,2.8)
 else if(t<21.1)move([-1.44,-.55,9.4,-1,-2,.05],[-1.45,-.46,8.3,1,-.7,-.04],15.8,5.3)
 else if(t<25)move([2.85,-.31,9.9,2,-4,.05],[3.69,-.28,6.9,1,-3,-.09],21.1,1.1)
 else if(t<29.7)move([-.4,1.22,13,-5,-6,.17],[0,.25,15.8,1,-6,0],25,4.7)
 else if(t<34.5)move([-1.44,-.5,9.2,1,-2,-.05],[-1.45,-.43,8.1,0,-.3,0],29.7,4.8)
 else if(t<39.4)move([0,-.6,16.2,3,-6,.08],[0,-4.63,12.3,0,-1,0],34.5,4.9)
 else if(time<51.9){
  shot=[0,-4.85-4.16*S((time-44.72)/1.15)-3.35*S((time-48.5)/1.22),11.8,1.2*Math.sin(t),-1,.035*Math.sin(t)]
 }else if(t<55.2)move([0,-14.55,11.3,-1,-2,.04],[0,-15.21,9.9,0,-.3,0],51.2,2.7)
 else move([0,-15.2,10,0,0,0],[0,1.87,27,2,-7,-.062],55.2,1.47)
 const [x,y,w,dx,dy,r]=shot
 const z=1.18+.39*S((Math.abs(y)-1.6)/1.1)
 let dist=w/(2*Math.tan(17*Math.PI/180)*16/9)
 cam.position.set(x+dx,y+dy,z+Math.sqrt(Math.max(1,dist*dist-dx*dx-dy*dy)))
 cam.lookAt(x,y,z);cam.rotateZ(r)
 for(const [a,b,m] of subs){m.visible=time>=a&&time<b;m.position.y=-456-18*(1-S((time-a)/.19))}
 endCard.visible=t>56.45;endCard.material.opacity=S((t-56.45)/.46)
 renderer.clear();if(time>=27&&time<42)compare(time);else renderer.render(scene,cam);renderer.clearDepth();renderer.render(hud,front)
}
// A second tabletop for the two recorded Sonnet attempts.
const bench=new T.Scene(), overhead=new T.PerspectiveCamera(36,16/9,.1,100)
bench.background=new T.Color(0x233de5)
function prop(w,h,texture,z=0){
 const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:texture,transparent:true,side:T.DoubleSide}))
 m.position.z=z;bench.add(m);return m
}
const tickets=[0,1].map(i=>{
 const paper=art(1000,1120,(g,t,f)=>{
  f(0,0,1000,1120,'#fff7df')
  for(let k=0;k<25;k++){
   g.clearRect(k*40,0,19,10);g.clearRect(k*40,1110,19,10)
   f(44+k*37,187,21,3,black);f(44+k*37,820,21,3,black)
  }
  t('SONNET 5.5   /   CALM   /   JOIN',52,78,42,blue)
  t(i?'RETRY':'FIRST REPLY',48,156,78,black,'Impact')
  f(45,223,910,554,'#142126')
  t('PYTHON   /   EXCERPT',90,289,36,'#c7f892')
  if(!i){t('```json',89,380,57,'#ff8d64');t('```',89,710,57,'#ff8d64')}
  t('if not first:',89,466,51,cream);t('    joined += separator',89,534,51,cream);t('joined += word_or_phrase',89,602,51,cream)
  t('5/5 TESTS PASSED',48,902,58,green,'Arial')
  t(i?'ACCEPTED':'REJECTED',45,1043,104,i?green:red,'Arial Black')
 })
 const p=prop(8,8.96,paper,.14+i*.04),shadow=prop(12,13,shade,-.3)
 return {p,shadow}
})
const scan=prop(18,.48,art(1800,48,(g,t,f)=>{
 for(let i=0;i<24;i++)f(0,i,1800,48-i*2,'#acff550b')
 f(0,21,1800,6,'#dcff8c')
}),.28)
const seal=prop(8.7,1.44,art(1305,216,(g,t,f)=>{
 f(0,0,1305,216,black);f(10,10,1285,196,'#c3ff74')
 t('IDENTICAL PYTHON',652,149,110,black,'Arial Black','center')
}),.41)
function compare(t){
 const open=S((t-27.1)/.92),split=S((t-30.4)/1.16),match=S((t-36.7)/.36),out=S((t-41.4)/.65)
 const gap=4.34*split
 tickets.forEach(({p,shadow},i)=>{
  const progress=i?split:open
  p.position.x=(i?gap:-gap)+out*(i?14:-14)
  p.position.y=(1-progress)*14+.5
  p.rotation.z=(i?-.06:.045)*(1-match)+.2*(1-progress)
  p.rotation.x=(1-progress)*-.65
  shadow.position.set(p.position.x+.24,p.position.y-.46,-.34)
  shadow.rotation.z=p.rotation.z
 })
 scan.visible=t>=33.4&&t<37;scan.position.y=4.7-8.5*S((t-33.4)/3.55)
 seal.visible=t>=36.7;seal.position.y=.65;seal.rotation.z=.064
 seal.scale.setScalar((1+.75*(1-match))*(1-out))
 overhead.position.set(0,-1.2+1.2*match,16.9+1.9*split+.38*Math.sin(t))
 overhead.lookAt(0,0,0);renderer.render(bench,overhead)
}


window.seek=t=>{tl.time(t);sceneAt(clock.t)}
seek(0)
if(!location.search){let start=performance.now();requestAnimationFrame(function play(now){seek(Math.min(60,(now-start)/1000));if(clock.t<60)requestAnimationFrame(play)})}

