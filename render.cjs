const {chromium}=require('playwright'), assert=require('node:assert/strict'),path=require('node:path'),url=require('node:url');
(async()=>{const b=await chromium.launch({channel:'chrome',headless:true,args:['--disable-background-networking']});try{
let p=await b.newPage({viewport:{width:1360,height:985},offline:true}),errors=[];p.on('pageerror',e=>errors.push(e.message));p.setDefaultTimeout(3000)
await p.goto(url.pathToFileURL(path.resolve('Dashboard.html')).href)
const shot=async k=>p.screenshot({path:'screenshots/'+k+'.png',fullPage:true}),run=fn=>p.evaluate(fn)
assert.equal(await p.locator('.pin').count(),51);await shot('map')
await run(()=>{for(let j=1;j<states.length;j++){let s=$('select');s.selectedIndex=j;s.onchange({target:s});if(document.querySelectorAll('.pin').length!==data.filter(d=>d.State===states[j]).length)throw Error('state')}page(1)})
await shot('compare')
await run(()=>{document.querySelectorAll('select').forEach((el,j)=>{for(let i=0;i<data.length;i++){el.selectedIndex=i;el.onchange();if(!el.nextElementSibling.innerText.includes(fmt(data[i].Score)))throw Error('compare')}});page(2)})
await shot('simulator')
await run(()=>{let els=document.querySelectorAll('input');for(let s of [[100,8640,50,30,20],[125,11520,100,0,0],[10,6000,0,100,0],[90,8900,0,0,100],[50,8000,0,0,0]]){els.forEach((e,j)=>e.value=s[j]);main.oninput();let [m,l,w,h,p]=s;if(!$('#out').innerText.includes(num(m*l)+' L/day'))throw Error('litres');let lines=Array.from(document.querySelectorAll('.line'));if(lines.length!==(w+h+p?51:0))throw Error('zero');for(let row of lines){let d=data.find(d=>d.District===row.querySelector('span').firstChild.textContent);let val=(w*d.Water+h*d.Heat+p*d.Power)/(w+h+p);if(Math.abs(val-row.querySelector('b').textContent)>.00501)throw Error('score')}}})
assert.deepEqual(errors,[]);console.log('Offline renders passed: 51 stations, 6 filters, 102 selections, 5 scenarios')
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})