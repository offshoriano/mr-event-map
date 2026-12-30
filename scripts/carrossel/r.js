const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
for(const d of process.argv.slice(2)){for(const f of fs.readdirSync(d).filter(x=>x.endsWith('.html')).sort()){
await p.goto('file://'+path.resolve(d,f));await p.waitForTimeout(250);await p.screenshot({path:path.resolve(d,f.replace('.html','.png'))});}}
await b.close()})()
