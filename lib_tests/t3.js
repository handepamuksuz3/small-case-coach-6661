const fs=require('fs');eval(fs.readFileSync('/home/claude/coachsite/lib.js','utf8')+`
let f=0;for(const[A,b,exp]of JSON.parse(fs.readFileSync('/home/claude/coachsite/tests/vcases.json'))){const got=vertices(A,b).map(v=>str(v.x)).sort();if(JSON.stringify(got)!==JSON.stringify(exp)){f++;if(f<3)console.log(got,exp)}}
console.log("vertex FAILURES:",f)`)
