const {chromium}=require('playwright'),P=require('../puzzles.json');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1200,height:800}});
p.on('pageerror',e=>console.log('ERR',e.message));await p.route(/googleapis/,r=>r.abort());
const pr=P.find(x=>x.moves.split(' ').some((u,i)=>i%2&&u[4])),list=[P.find(x=>x.side=='b'),P.find(x=>x.side=='w'),pr];
await p.goto('http://localhost:8000/');
for(const x of list){await p.evaluate(id=>{const s=JSON.parse(localStorage['tactics-v1']);s.cur=id;localStorage['tactics-v1']=JSON.stringify(s)},x.id);await p.reload();await p.waitForTimeout(900);
 const t0=await p.textContent('#turn');if(x==list[0])await p.screenshot({path:'/tmp/a.png'});
 const m=x.moves.split(' ');for(let i=1;i<m.length;i+=2){await p.click(`[data-s=${m[i].slice(0,2)}]`);await p.click(`[data-s=${m[i].slice(2,4)}]`);if(m[i][4])await p.click(`[data-k=${m[i][4]}]`);await p.waitForTimeout(650)}
 console.log(x.side,x.r,t0,'->',await p.textContent('#turn'),await p.textContent('#msg'))}
const seq=[];for(let i=0;i<6;i++){await p.click('#next');seq.push(await p.textContent('#turn'))}console.log(seq.join());
await p.setViewportSize({width:375,height:760});await p.waitForTimeout(700);await p.screenshot({path:'/tmp/m.png'});await b.close()})()
