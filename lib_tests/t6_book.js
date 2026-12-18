const fs=require('fs');const src=fs.readFileSync('/home/claude/coachsite/tests/_page.js','utf8');
const s=src.indexOf('const BOOK = '),e=src.indexOf('const firstProblem');eval(src.slice(s,e).replace('const BOOK','var BOOK').replace('const BTOK','var BTOK').replace('const BOOKIX','var BOOKIX').replace('const BOOKTI','var BOOKTI').replace('const BSTOP','var BSTOP').replace('const BALIAS','var BALIAS').replace('const BTOK0','var BTOK0').replace('const BDF','var BDF').replace('const BIDF','var BIDF'));
let f=0;const chk=(c,m)=>{if(!c){f++;console.log('FAIL',m)}};
let r=bookLookup({number:'11.2.2'});chk(/Theorem 11\.2\.2/.test(r),'number lookup');
r=bookLookup({number:'Ch. 11 #26'});chk(/matching LP/.test(r),'exercise lookup');
r=bookLookup({query:'polar polytope origin interior'});chk(/Definition 8\.5/.test(r),'query polar');
r=bookLookup({query:'totally unimodular incidence matrix'});chk(/TU|unimodular/i.test(r),'query TU');
r=bookLookup({query:'zzzz qqqq'});chk(/No matching item/.test(r),'no match');
console.log('book lookup FAILURES:',f)
