const fs=require('fs');const src=fs.readFileSync('/home/claude/coachsite/tests/_page.js','utf8');
const s=src.indexOf('const BOOK = '),e=src.indexOf('const firstProblem');eval(src.slice(s,e).replace('const BOOK','var BOOK').replace('const BTOK','var BTOK').replace('const BOOKIX','var BOOKIX').replace('const BOOKTI','var BOOKTI').replace('const BSTOP','var BSTOP').replace('const BALIAS','var BALIAS').replace('const BTOK0','var BTOK0').replace('const BDF','var BDF').replace('const BIDF','var BIDF'));
// [student question, acceptable items, words that must appear in the returned statement (hypotheses)]
const Q=[
["if an LP is feasible and bounded does it attain its optimum at a vertex",["Theorem 4.4.8"],["pointed"]],
["can a polyhedron that contains a line have an extreme point",["Corollary 4.4.4"],["line"]],
["is every basic feasible solution an extreme point",["Proposition 4.4.2"],["BFS","extreme"]],
["when does a nonempty polyhedron have at least one extreme point",["Theorem 4.4.5"],["line"]],
["why are network flow problems integer when supplies and capacities are integer",["Theorem 11.2.3","Corollary 11.2.4"],["integer"]],
["is the incidence matrix of a directed graph totally unimodular",["Theorem 11.2.2"],["TU"]],
["if A is TU is its transpose TU",["Proposition 11.2.1"],["TU"]],
["Farkas lemma exactly one of two systems feasible",["Theorem 4.3.1","Theorem 4.3.2","Corollary 4.3.3","Theorem 8.1.1"],["exactly one"]],
["separating hyperplane for a closed convex set and a point outside",["Theorem 4.1.1","Proposition 8.1.9"],["closed"]],
["does the simplex method always terminate without degeneracy",["Theorem 5.1.2"],["degenerate"]],
["Bland's rule prevents cycling",["Theorem 5.2.3"],["Bland"]],
["the simplex method takes exponentially many iterations on Klee Minty cubes",["Theorem 10.1.1","Corollary 10.1.2"],["2^n"]],
["linear programming can be solved in polynomial time with the ellipsoid method",["Theorem 10.2.7","Theorem 10.2.8","Corollary 10.2.9"],["polynomial"]],
["max flow equals min cut",["Theorem 13.4.2","Corollary 13.1.3"],["flow"]],
["Hall's condition for a perfect matching in a bipartite graph",["Theorem 13.4.3"],["perfect matching"]],
["Dijkstra algorithm correctness with nonnegative arc lengths",["Theorem 12.6.2"],["nonnegative"]],
["running time of Dijkstra with a binary heap",["Theorem 12.6.4"],["log"]],
["Bellman Ford shortest paths O(|V||E|)",["Theorem 12.5.2"],["|V||E|"]],
["shortest paths exist when there are no negative cycles",["Theorem 12.3.1","Corollary 12.3.2"],["negative cycles"]],
["a tree with n nodes has n-1 edges",["Proposition 11.3.3"],["|V|-1"]],
["every basis of the network matrix corresponds to a spanning tree",["Proposition 11.3.6"],["linearly independent"]],
["Caratheodory: a point of a polytope is a convex combination of at most n+1 extreme points",["Theorem 8.1.8"],["n+1"]],
["polar of a polytope with the origin in the interior is a polytope",["Theorem 8.4.1"],["interior"]],
["Fourier Motzkin elimination projection of a polyhedron is a polyhedron",["Theorem 4.2.2","Corollary 4.2.3"],["projection"]],
["shadow prices predictions are optimistic when a constraint is tightened",["Theorem 7.1.1"],["tightened"]],
["a continuous function on a compact set attains its minimum",["Corollary 19.2.4","Theorem 19.2.3"],["continuous"]],
["positive definite matrix iff leading principal minors positive",["Theorem 16.1.4"],["leading principal"]],
["strong duality both primal and dual feasible implies optimal solutions with equal value",["Theorem 2.1.3","Theorem 2.1.5"],["feasible"]],
["complementary slackness conditions for optimality",["Corollary 2.1.2","Corollary 2.1.4"],["slackness"]],
["Edmonds Karp shortest augmenting paths number of iterations",["Theorem 13.2.1","Corollary 13.2.2"],["SAP"]]];
let t1=0,t3=0,hyp=0,miss=[];
for(const[q,exp,words]of Q){const r=bookLookup({query:q});const blocks=r.split('\n\n');const heads=blocks.map(b=>{const m=b.match(/\] (Definition|Theorem|Corollary|Lemma|Proposition|Example|Algorithm|Exercise) ([\d.]+|Ch\. \d+ #\d+)/);return m?m[1]+' '+m[2].replace(/\.$/,''):''});
 if(exp.includes(heads[0]))t1++; const k=heads.slice(0,3).findIndex(h=>exp.includes(h));
 if(k>=0){t3++; if(words.every(w=>blocks[k].includes(w)))hyp++; else miss.push('HYP '+q+' -> '+heads[k]);} else miss.push(q+' -> '+heads.slice(0,3).join(' | '))}
console.log('natural queries:',Q.length,'top1',t1,'top3',t3,'statement with key hypothesis',hyp);miss.forEach(m=>console.log('MISS',m));
