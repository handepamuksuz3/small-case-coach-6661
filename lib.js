// ===== Small-Case Coach helper library (exact arithmetic, tested) =====
// Fractions: F(p,q) with BigInt. Display with str(x).
function _g(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a}
function F(p,q=1n){p=BigInt(p);q=BigInt(q);if(q===0n)throw Error("zero denominator");if(q<0n){p=-p;q=-q}const g=_g(p,q)||1n;return{p:p/g,q:q/g}}
function fr(x){if(typeof x==="object"&&x!==null&&"p"in x)return x;if(typeof x==="string"&&x.includes("/")){const[a,b]=x.split("/");return F(a,b)}if(Number.isInteger(x)||typeof x==="bigint")return F(x);let q=1n;while(!Number.isInteger(x)&&q<10n**12n){x*=10;q*=10n}return F(Math.round(x),q)}
const add=(a,b)=>F(a.p*b.q+b.p*a.q,a.q*b.q), sub=(a,b)=>F(a.p*b.q-b.p*a.q,a.q*b.q),
 mul=(a,b)=>F(a.p*b.p,a.q*b.q), div=(a,b)=>F(a.p*b.q,a.q*b.p), cmp=(a,b)=>{const d=a.p*b.q-b.p*a.q;return d>0n?1:d<0n?-1:0},
 isZ=a=>a.p===0n;
function str(x){if(Array.isArray(x))return"("+x.map(str).join(", ")+")";x=fr(x);return x.q===1n?String(x.p):x.p+"/"+x.q}
const M=A=>A.map(r=>r.map(fr)), V=v=>v.map(fr);
function dot(a,b){let s=F(0);for(let i=0;i<a.length;i++)s=add(s,mul(a[i],b[i]));return s}

// Solve square system; returns null if singular.
function solve(A,b){A=M(A);b=V(b);const n=A.length;const R=A.map((r,i)=>[...r,b[i]]);
 for(let c=0;c<n;c++){let p=-1;for(let r=c;r<n;r++)if(!isZ(R[r][c])){p=r;break}if(p<0)return null;[R[c],R[p]]=[R[p],R[c]];
  for(let r=0;r<n;r++)if(r!==c&&!isZ(R[r][c])){const f=div(R[r][c],R[c][c]);for(let k=c;k<=n;k++)R[r][k]=sub(R[r][k],mul(f,R[c][k]))}}
 return R.map((r,i)=>div(r[n],r[i]))}
function det(A){A=M(A);const n=A.length;let d=F(1);A=A.map(r=>[...r]);
 for(let c=0;c<n;c++){let p=-1;for(let r=c;r<n;r++)if(!isZ(A[r][c])){p=r;break}if(p<0)return F(0);if(p!==c){[A[c],A[p]]=[A[p],A[c]];d=F(-d.p,d.q)}
  d=mul(d,A[c][c]);for(let r=c+1;r<n;r++){const f=div(A[r][c],A[c][c]);for(let k=c;k<n;k++)A[r][k]=sub(A[r][k],mul(f,A[c][k]))}}return d}
function combos(n,k){const out=[],c=[];(function go(s){if(c.length===k){out.push([...c]);return}for(let i=s;i<n;i++){c.push(i);go(i+1);c.pop()}})(0);return out}

// vertices of {x : A x <= b}. Returns [{x, tight:[row indices]}], exact.
function vertices(A,b){A=M(A);b=V(b);const m=A.length,n=A[0].length,seen=new Set(),out=[];
 for(const S of combos(m,n)){const x=solve(S.map(i=>A[i]),S.map(i=>b[i]));if(!x)continue;
  if(A.every((r,i)=>cmp(dot(r,x),b[i])<=0)){const k=str(x);if(!seen.has(k)){seen.add(k);out.push({x,tight:A.map((r,i)=>i).filter(i=>cmp(dot(A[i],x),b[i])===0)})}}}
 return out}
const degenerate=(vs,n)=>vs.filter(v=>v.tight.length>n);

// LP: maximize c.x s.t. A x <= b, x >= 0 (set free:true to drop x>=0). Exact two-phase simplex, Bland's rule.
// Returns {status:"optimal"|"unbounded"|"infeasible", x, value, y (duals of A x<=b), pivots}
function lp(c,A,b,opts={}){if(!Array.isArray(c)||!Array.isArray(A)||!Array.isArray(b))throw Error("lp(c,A,b): c, A, b must be arrays");if(A.length!==b.length)throw Error("lp: A has "+A.length+" rows but b has "+b.length+" entries");A.forEach((r,i)=>{if(!Array.isArray(r)||r.length!==c.length)throw Error("lp: row "+i+" of A must have "+c.length+" entries (one per variable)")});if(opts.min){const r=lp(c.map(v=>{v=fr(v);return F(-v.p,v.q)}),A,b,Object.assign({},opts,{min:false}));if(r.status==="optimal")r.value=F(-r.value.p,r.value.q);return r}c=V(c);A=M(A);b=V(b);let n0=c.length;
 if(opts.free){A=A.map(r=>[...r,...r.map(v=>F(-v.p,v.q))]);c=[...c,...c.map(v=>F(-v.p,v.q))]}
 const m=A.length,n=c.length;
 // rows: A x + s = b ; if b<0 multiply by -1 and add artificial
 const T=[],basis=[];let na=0;const art=[];
 for(let i=0;i<m;i++){const neg=b[i].p<0n,sgn=neg?F(-1):F(1);const row=[...A[i].map(v=>mul(v,sgn))];for(let j=0;j<m;j++)row.push(j===i?sgn:F(0));T.push({row,rhs:mul(b[i],sgn),neg})}
 T.forEach((t,i)=>{if(t.neg){art.push(i)}});
 const W=n+m+art.length;T.forEach((t,i)=>{for(let k=0;k<art.length;k++)t.row.push(art[k]===i?F(1):F(0));basis[i]=t.neg?n+m+art.indexOf(i):n+i});
 let pivots=0;
 function run(obj){for(let it=0;it<5000;it++){const red=[];for(let j=0;j<W;j++){let z=F(0);T.forEach((t,i)=>{z=add(z,mul(obj[basis[i]]||F(0),t.row[j]))});red.push(sub(obj[j]||F(0),z))}
   let e=-1;for(let j=0;j<W;j++)if(red[j].p>0n&&!basis.includes(j)){e=j;break}if(e<0)return"opt";
   let r=-1,best=null;T.forEach((t,i)=>{if(t.row[e].p>0n){const q=div(t.rhs,t.row[e]);if(r<0||cmp(q,best)<0||(cmp(q,best)===0&&basis[i]<basis[r])){r=i;best=q}}});
   if(r<0)return"unb";const pv=T[r].row[e];T[r].row=T[r].row.map(v=>div(v,pv));T[r].rhs=div(T[r].rhs,pv);
   T.forEach((t,i)=>{if(i!==r&&!isZ(t.row[e])){const f=t.row[e];t.row=t.row.map((v,k)=>sub(v,mul(f,T[r].row[k])));t.rhs=sub(t.rhs,mul(f,T[r].rhs))}});basis[r]=e;pivots++}return"loop"}
 if(art.length){const o=Array(W).fill(F(0));for(let k=0;k<art.length;k++)o[n+m+k]=F(-1);run(o);
  let s=F(0);T.forEach((t,i)=>{if(basis[i]>=n+m)s=add(s,t.rhs)});if(s.p>0n)return{status:"infeasible",pivots};
  T.forEach((t,i)=>{if(basis[i]>=n+m){const j=[...Array(n+m).keys()].find(j=>!isZ(t.row[j])&&!basis.includes(j));if(j!==undefined){const pv=t.row[j];t.row=t.row.map(v=>div(v,pv));t.rhs=div(t.rhs,pv);T.forEach((u,k)=>{if(k!==i&&!isZ(u.row[j])){const f=u.row[j];u.row=u.row.map((v,q)=>sub(v,mul(f,t.row[q])));u.rhs=sub(u.rhs,mul(f,t.rhs))}});basis[i]=j}}});
  T.forEach(t=>{for(let k=0;k<art.length;k++)t.row[n+m+k]=F(0)})}
 const o=Array(W).fill(F(0));c.forEach((v,j)=>o[j]=v);const st=run(o);if(st==="unb")return{status:"unbounded",pivots};
 const x=Array(n).fill(F(0));T.forEach((t,i)=>{if(basis[i]<n)x[basis[i]]=t.rhs});
 const y=[];for(let i=0;i<m;i++){let z=F(0);T.forEach((t,k)=>{z=add(z,mul(o[basis[k]],t.row[n+i]))});y.push(z)}
 // dual of slack column: y_i = c_B B^-1 e_i (sign-adjusted for flipped rows)
 let X=x;if(opts.free)X=x.slice(0,n0).map((v,j)=>sub(v,x[n0+j]));
 return{status:"optimal",x:X,value:dot(c.slice(0,n0),opts.free?X:x.slice(0,n0)),y,pivots}}
// Total unimodularity: every square submatrix has det in {-1,0,1}. Returns {tu:true} or {tu:false, rows, cols, det}.
function isTU(A){A=M(A);const m=A.length,n=A[0].length;for(let k=1;k<=Math.min(m,n);k++)for(const R of combos(m,k))for(const C of combos(n,k)){const d=det(R.map(i=>C.map(j=>A[i][j])));if(!(d.q===1n&&(d.p===0n||d.p===1n||d.p===-1n)))return{tu:false,rows:R,cols:C,det:str(d)}}return{tu:true}}

// Enumeration
function tuples(n,values){values=values.map(fr);const out=[];(function go(c){if(c.length===n){out.push([...c]);return}for(const v of values){c.push(v);go(c);c.pop()}})([]);return out}
const subsets=n=>[...Array(1<<n).keys()].map(s=>[...Array(n).keys()].filter(i=>s>>i&1));
function points01(A,b){A=M(A);b=V(b);return tuples(A[0].length,[0,1]).filter(x=>A.every((r,i)=>cmp(dot(r,x),b[i])<=0))}
// Search: return first instance where test(inst) is false, or null.
function counterexample(instances,test){for(const I of instances){try{if(!test(I))return I}catch(e){return{instance:I,error:e.message}}}return null}

// Graphs: vertices 0..n-1, edges [u,v]
const cycle=n=>[...Array(n).keys()].map(i=>[i,(i+1)%n]), path=n=>[...Array(n-1).keys()].map(i=>[i,i+1]),
 complete=n=>combos(n,2), star=n=>[...Array(n-1).keys()].map(i=>[0,i+1]);
const allGraphs=(n,m)=>combos(n*(n-1)/2,m).map(S=>S.map(i=>complete(n)[i]));
function maxMatching(n,E){let best=[];for(const S of subsets(E.length)){if(S.length<=best.length)continue;const used=new Set();let ok=true;for(const i of S){const[u,v]=E[i];if(used.has(u)||used.has(v)){ok=false;break}used.add(u);used.add(v)}if(ok)best=S.map(i=>E[i])}return best}
function incidence(n,E){return[...Array(n).keys()].map(v=>E.map(([a,b])=>a===v||b===v?1:0))}
function isBipartite(n,E){const col=Array(n).fill(-1);for(let s=0;s<n;s++){if(col[s]>=0)continue;col[s]=0;const q=[s];while(q.length){const u=q.shift();for(const[a,b]of E){const w=a===u?b:b===u?a:-1;if(w<0)continue;if(col[w]<0){col[w]=1-col[u];q.push(w)}else if(col[w]===col[u])return false}}}return true}

// Posets: less(a,b) is a strict order on 0..n-1
function antichains(n,less){return subsets(n).filter(S=>S.every(a=>S.every(b=>a===b||(!less(a,b)&&!less(b,a)))))}
const maxAntichains=(n,less)=>{const A=antichains(n,less),k=Math.max(...A.map(s=>s.length));return A.filter(s=>s.length===k)};
const divides=(a,b)=>a!==b&&b%a===0;

// ===== Certificates: every LP claim comes with a proof that is checked independently =====
// checkOptimal: x feasible for Ax<=b,x>=0; y>=0, A^T y>=c; c.x == b.y
function checkOptimal(c,A,b,x,y){c=V(c);A=M(A);b=V(b);x=V(x);y=V(y);const why=[];
 if(x.some(v=>v.p<0n))why.push("x has a negative entry");
 A.forEach((r,i)=>{if(cmp(dot(r,x),b[i])>0)why.push("row "+i+" violated by x")});
 if(y.some(v=>v.p<0n))why.push("y has a negative entry");
 for(let j=0;j<c.length;j++){let s=F(0);A.forEach((r,i)=>{s=add(s,mul(r[j],y[i]))});if(cmp(s,c[j])<0)why.push("dual constraint "+j+" violated")}
 if(cmp(dot(c,x),dot(b,y))!==0)why.push("objectives differ: c.x="+str(dot(c,x))+", b.y="+str(dot(b,y)));
 return{ok:why.length===0,why}}
// checkFarkas: y>=0, y^T A >= 0, y^T b < 0 proves {Ax<=b, x>=0} is empty
function checkFarkas(A,b,y){A=M(A);b=V(b);y=V(y);const why=[];if(y.some(v=>v.p<0n))why.push("y has a negative entry");
 for(let j=0;j<A[0].length;j++){let s=F(0);A.forEach((r,i)=>{s=add(s,mul(r[j],y[i]))});if(s.p<0n)why.push("(y^T A)_"+j+" < 0")}
 if(dot(y,b).p>=0n)why.push("y.b is not negative");return{ok:why.length===0,why}}
// checkRay: x feasible, d>=0, A d<=0, c.d>0 proves max c.x is unbounded
function checkRay(c,A,b,x,d){c=V(c);A=M(A);b=V(b);x=V(x);d=V(d);const why=[];
 if(x.some(v=>v.p<0n)||A.some((r,i)=>cmp(dot(r,x),b[i])>0))why.push("x is not feasible");
 if(d.some(v=>v.p<0n))why.push("d has a negative entry");if(A.some(r=>dot(r,d).p>0n))why.push("A d has a positive entry");
 if(dot(c,d).p<=0n)why.push("c.d is not positive");return{ok:why.length===0,why}}
// certify: solve, build a certificate, check it with the independent checkers above.
function certify(c,A,b){const r=lp(c,A,b),Am=M(A),bv=V(b),cv=V(c),m=Am.length,n=cv.length;
 if(r.status==="optimal")return Object.assign(r,{cert:{x:r.x,y:r.y},check:checkOptimal(c,A,b,r.x,r.y)});
 if(r.status==="infeasible"){const At=[...Array(n).keys()].map(j=>Am.map(row=>F(-row[j].p,row[j].q)));
  const f=lp(bv.map(v=>F(-v.p,v.q)),[...At,bv.map(v=>F(-v.p,v.q))],[...Array(n).fill(0),1]);
  return Object.assign(r,{cert:{y:f.x},check:f.status==="optimal"?checkFarkas(A,b,f.x):{ok:false,why:["no Farkas vector found"]}})}
 const x0=lp(Array(n).fill(0),A,b).x,ray=lp(cv,[...Am,cv],[...Array(m).fill(0),1]);
 return Object.assign(r,{cert:{x:x0,d:ray.x},check:checkRay(c,A,b,x0,ray.x)})}
// sweep: bounded check of a claim on every instance up to some size.
// gen(n) returns a list of instances of size n; test(inst) returns true if the claim holds.
function sweep(gen,sizes,test){let checked=0;for(const n of sizes){for(const I of gen(n)){checked++;let ok;try{ok=test(I)}catch(e){return{ok:false,n,instance:I,error:e.message,checked}}if(!ok)return{ok:false,n,instance:I,checked}}}return{ok:true,checked,note:"true for every instance of these sizes only, not a proof"}}

// metamorphic: change the LP in ways whose effect is known, and check the answers agree.
function metamorphicLP(c,A,b){const cv=V(c),Am=M(A),bv=V(b),n=cv.length,m=Am.length,base=lp(c,A,b),fail=[];const neg=v=>F(-v.p,v.q);
 const r1=lp(cv.map(v=>mul(v,F(2))),A,b);if(r1.status!==base.status||(base.status==="optimal"&&cmp(r1.value,mul(base.value,F(2)))!==0))fail.push("scaling the objective by 2");
 const perm=[...Array(n).keys()].reverse(),r2=lp(perm.map(j=>cv[j]),Am.map(r=>perm.map(j=>r[j])),bv);
 if(r2.status!==base.status||(base.status==="optimal"&&cmp(r2.value,base.value)!==0))fail.push("reordering the variables");
 if(m>=2){const red=Am[0].map((v,j)=>add(v,Am[1][j])),r3=lp(cv,[...Am,red],[...bv,add(bv[0],bv[1])]);if(r3.status!==base.status||(base.status==="optimal"&&cmp(r3.value,base.value)!==0))fail.push("adding a redundant constraint")}
 if(base.status==="optimal"){const At=[...Array(n).keys()].map(j=>Am.map(r=>neg(r[j]))),d=lp(bv.map(neg),At,cv.map(neg));if(d.status!=="optimal"||cmp(neg(d.value),base.value)!==0)fail.push("the dual's optimum differs from the primal's")}
 return{ok:fail.length===0,failed:fail,status:base.status}}
// ===== end library =====
