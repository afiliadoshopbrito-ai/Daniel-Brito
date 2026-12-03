const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/overlay.html');await p.waitForSelector('body[data-ok]');await p.waitForTimeout(300);
const N=Math.round(9.6*30);
for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`seq/f${String(i).padStart(4,'0')}.png`,omitBackground:true});}
await b.close()})()
