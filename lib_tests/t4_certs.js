const fs=require('fs');eval(fs.readFileSync('/home/claude/coachsite/lib.js','utf8')+`
let f=0;const C=JSON.parse(fs.readFileSync('/home/claude/coachsite/tests/lpcases.json'));const by={};
for(const[c,A,b,st]of C){const r=certify(c,A,b);by[r.status]=(by[r.status]||0)+1;if(!r.check.ok){f++;if(f<4)console.log(r.status,r.check.why,JSON.stringify([c,A,b]))}}
// checkers must reject bad certificates
if(checkOptimal([3,2],[[1,1],[1,3],[1,0]],[4,6,3],[3,1],[1,0,0]).ok)f++;
if(checkFarkas([[1,1]],[1],[1]).ok)f++;
if(checkRay([1],[[1]],[1],[0],[1]).ok)f++;
// sweep: matching = vertex cover holds for bipartite, fails on C3
const vc=(n,E)=>{for(let k=0;k<=n;k++)for(const S of combos(n,k))if(E.every(([u,v])=>S.includes(u)||S.includes(v)))return k};
let s=sweep(n=>allGraphs(n,n),[3,4],E=>{const n=1+Math.max(...E.flat());return maxMatching(n,E).length===vc(n,E)});if(s.ok||s.n!==3)f++;
s=sweep(n=>[cycle(n)],[4,6,8],E=>maxMatching(E.length,E).length===vc(E.length,E));if(!s.ok)f++;
console.log(JSON.stringify(by),"certificate FAILURES:",f)`)
