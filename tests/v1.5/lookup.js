const fs=require('fs');const src=fs.readFileSync('/home/claude/coachsite/tests/_page.js','utf8');
const s=src.indexOf('const BOOK = '),e=src.indexOf('const firstProblem');eval(src.slice(s,e).replace('const BOOK','var BOOK').replace('const BTOK','var BTOK').replace('const BOOKIX','var BOOKIX'));
console.log(bookLookup({query:process.argv[2]||'',number:process.argv[3]||''}));
