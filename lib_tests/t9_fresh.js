const fs=require('fs');const src=fs.readFileSync('/home/claude/coachsite/tests/_page.js','utf8');
const s=src.indexOf('const BOOK = '),e=src.indexOf('const firstProblem');eval(src.slice(s,e).replace('const BOOK','var BOOK').replace('const BTOK','var BTOK').replace('const BOOKIX','var BOOKIX').replace('const BOOKTI','var BOOKTI').replace('const BSTOP','var BSTOP').replace('const BALIAS','var BALIAS').replace('const BTOK0','var BTOK0').replace('const BDF','var BDF').replace('const BIDF','var BIDF'));
// [student question, acceptable items, words that must appear in the returned statement (hypotheses)]
const Q=[
["weak duality inequality between primal and dual objective values",["Theorem 2.1.1"],["satisfies"]],
["Helly theorem halfspaces every n+1 intersect",["Corollary 8.1.5","Corollary 8.1.7","Theorem 8.1.6"],["halfspaces"]],
["Konig theorem maximum matching equals minimum vertex cover",["Theorem 13.4.4"],["matching"]],
["Dilworth chains and antichains in a poset",["Theorem 13.4.6"],["chain"]],
["affine subspace dimension equals n minus rank",["Lemma 8.2.1"],["rank"]],
["number of faces of a polyhedron is finite",["Corollary 8.2.3"],["finite"]],
["facets of a polyhedron and irredundant inequalities",["Corollary 8.2.6","Theorem 8.2.7","Theorem 8.2.5"],["facet"]],
["Gaussian elimination numbers stay polynomial size",["Lemma 9.2.4","Theorem 9.2.3"],["polynomial"]],
["building a heap takes linear time",["Theorem 9.3.2","Theorem 12.6.3"],["O(n)"]],
["determining whether the integer hull is empty is NP-hard",["Theorem 15.3.1"],["NP-hard"]],
["sum of degrees equals twice the number of edges",["Proposition 11.3.1"],["2|E|"]],
["a local minimum of a convex function is global",["Theorem 1.3.1"],["convex"]],
["Newton's method converges quadratically",["Theorem 17.2.5"],["Newton","f"]],
["central path of the barrier method converges to an optimal solution",["Theorem 18.2.2","Theorem 18.2.1"],["alpha"]],
["perturbation lexicographic rule guarantees the simplex method terminates",["Theorem 5.2.1"],["perturbation"]]];
let t1=0,t3=0,hyp=0,miss=[];
for(const[q,exp,words]of Q){const r=bookLookup({query:q});const blocks=r.split('\n\n');const heads=blocks.map(b=>{const m=b.match(/\] (Definition|Theorem|Corollary|Lemma|Proposition|Example|Algorithm|Exercise) ([\d.]+|Ch\. \d+ #\d+)/);return m?m[1]+' '+m[2].replace(/\.$/,''):''});
 if(exp.includes(heads[0]))t1++; const k=heads.slice(0,3).findIndex(h=>exp.includes(h));
 if(k>=0){t3++; if(words.every(w=>blocks[k].includes(w)))hyp++; else miss.push('HYP '+q+' -> '+heads[k]);} else miss.push(q+' -> '+heads.slice(0,3).join(' | '))}
console.log('natural queries:',Q.length,'top1',t1,'top3',t3,'statement with key hypothesis',hyp);miss.forEach(m=>console.log('MISS',m));
