const {Chess}=require('../chess.js'),P=require('../puzzles.json');let bad=0,w=0;
for(const p of P){const c=new Chess(p.fen);if(p.side=='w')w++;p.moves.split(' ').forEach((u,i)=>{if((i%2==1)!=(c.turn()==p.side)||!c.move({from:u.slice(0,2),to:u.slice(2,4),promotion:u[4]}))bad++})}
console.log('puzzles',P.length,'unique',new Set(P.map(p=>p.id)).size,'white',w,'bad moves',bad,'rating',Math.min(...P.map(p=>p.r)),Math.max(...P.map(p=>p.r)));
