const fs=require('fs');eval(fs.readFileSync('/home/claude/coachsite/lib.js','utf8')+`
const C=JSON.parse(fs.readFileSync('/home/claude/coachsite/tests/lpcases.json'));let f=0;
for(const[c,A,b,st,val]of C){const r=lp(c,A,b);
 if(r.status!==st){f++;continue}
 if(st==="optimal"){const v=Number(r.value.p)/Number(r.value.q);if(Math.abs(v-val)>1e-7)f++;
  if(cmp(dot(V(r.y),V(b)),r.value)!==0||r.y.some(y=>y.p<0n))f++;
  if(A.some((row,i)=>cmp(dot(V(row),r.x),fr(b[i]))>0)||r.x.some(x=>x.p<0n))f++}}
console.log(C.length,"LP cases FAILURES:",f)`)
