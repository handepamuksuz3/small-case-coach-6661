# Tests
- `node t1.js` hand cases; `node t2.js` 300 random LPs vs SciPy; `node t3.js` 200 random polyhedra vs exact Python; `node t4_certs.js` certificates for all 300 LPs plus checker rejection tests and sweep(). Each prints FAILURES: 0.
- `regression_cases.json`: behaviours that once failed and must keep passing. After any prompt change, run the coach on these cases and check each expectation.
