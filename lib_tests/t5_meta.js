const fs=require('fs');eval(fs.readFileSync('/home/claude/coachsite/lib.js','utf8')+`
let f=0;for(const[c,A,b]of JSON.parse(fs.readFileSync('/home/claude/coachsite/tests/lpcases.json'))){const r=metamorphicLP(c,A,b);if(!r.ok){f++;if(f<3)console.log(r.failed,JSON.stringify([c,A,b]))}}
console.log("metamorphic FAILURES:",f)`)
