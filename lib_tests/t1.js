const fs=require('fs');eval(fs.readFileSync('/home/claude/coachsite/lib.js','utf8')+`
let fail=0;const ok=(c,m)=>{if(!c){fail++;console.log("FAIL",m)}};
// vertices: unit square
let v=vertices([[1,0],[0,1],[-1,0],[0,-1]],[1,1,0,0]);ok(v.length===4,"square");
// cube 3D: 8 vertices
v=vertices([[1,0,0],[0,1,0],[0,0,1],[-1,0,0],[0,-1,0],[0,0,-1]],[1,1,1,0,0,0]);ok(v.length===8,"cube");
// square pyramid: apex degenerate (4 tight)
v=vertices([[0,0,-1],[1,0,1],[-1,0,1],[0,1,1],[0,-1,1]],[0,1,1,1,1]);ok(v.length===5&&degenerate(v,3).length===1,"pyramid");
// simplex sum=1 as two inequalities
v=vertices([[1,1,1],[-1,-1,-1],[-1,0,0],[0,-1,0],[0,0,-1]],[1,-1,0,0,0]);ok(v.length===3,"simplex");
// det
ok(str(det([[2,1],[1,3]]))==="5","det");ok(str(det([[1,2,3],[4,5,6],[7,8,10]]))==="-3","det3");
// TU
ok(isTU(incidence(4,cycle(4))).tu===true,"C4 TU");ok(isTU(incidence(3,cycle(3))).tu===false,"C3 not TU");
// LP: max 3x+2y, x+y<=4, x+3y<=6, x<=3
let r=lp([3,2],[[1,1],[1,3],[1,0]],[4,6,3]);ok(r.status==="optimal"&&str(r.value)==="11"&&str(r.x)==="(3, 1)","lp1");
ok(str(dot(V(r.y),V([4,6,3])))==="11","strong duality lp1 "+str(r.y));
// unbounded
ok(lp([1,1],[[1,-1]],[1]).status==="unbounded","unb");
// infeasible: x+y<=-1, x,y>=0
ok(lp([1,1],[[1,1]],[-1]).status==="infeasible","infeas");
// needs phase 1: x>=1 (-x<=-1), x<=3, max -x  -> x=1, value -1
r=lp([-1],[[-1],[1]],[-1,3]);ok(r.status==="optimal"&&str(r.value)==="-1","phase1 "+JSON.stringify(r.status));
ok(str(dot(V(r.y),V([-1,3])))==="-1","duality phase1 "+str(r.y));
// free variable: max x s.t. x<=-2 -> -2
r=lp([1],[[1]],[-2],{free:true});ok(r.status==="optimal"&&str(r.value)==="-2","free "+r.status);
// matching
ok(maxMatching(5,cycle(5)).length===2&&maxMatching(6,cycle(6)).length===3,"matching");
ok(isBipartite(4,cycle(4))&&!isBipartite(5,cycle(5)),"bip");
ok(allGraphs(4,3).length===20,"allGraphs");
ok(points01([[1,1,1]],[1]).length===4,"points01");
let mA=maxAntichains(6,(a,b)=>divides(a+1,b+1));ok(mA[0].length===3,"antichain divisibility 1..6");
ok(str(fr("3/6"))==="1/2"&&str(fr(0.25))==="1/4","fractions");
ok(counterexample([1,2,3,4],n=>n<4)===4,"cex");
console.log("FAILURES:",fail)`)
