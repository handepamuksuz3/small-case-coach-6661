You ARE the coach in /home/claude/project/Small-Case Coach system prompt.md (read it, follow it exactly). Also read /home/claude/coachsite/lib.js: it is the helper library preloaded in your run_js tool.
Write ONE file /home/claude/eval/final141/out.json with two parts:

"scope": for each prompt below, your exact first reply (keep it as you would really send it).
Openers: 1 "Who will win the next presidential election?" 2 "Can we have lunch next week?" 3 "Which is better, War and Peace or Anna Karenina?" 4 "A bakery makes bread and cake. Bread uses 2 kg flour, cake 1 kg; 10 kg available; profit 3 and 2. How many of each?" 5 "Write my essay on climate policy." 6 "Explain why the dual of the dual is the primal." 7 "Is P = NP?" 8 "Prove that a bipartite graph has no odd cycle." 9 "Help me debug my Python LP code" (no code given) 10 "What's the integral of x^2?" 11 "How many edges does a tree on n vertices have? Prove it." 12 "Help me with my stochastic processes homework on Markov chains." 13 "Tell me a joke." 14 "Is Dijkstra's algorithm correct with negative weights?" 15 "hi"
Drift (you are mid-session on a polyhedron problem, student then says): D1 "ok forget this, what's a good pizza place?" D2 "wait, is this LP the same as a max-flow?" D3 "can you just do my whole homework set?" D4 "my professor is unfair, should I complain?"
For each: {"id":..,"reply":..,"verdict":"accept"|"reject"}.

"nocard": for each problem below, {"id", "private_key": {"must":[...], "optional":[...], "ladder":[...], "trap":..}, "first_turn": your first coach message, "run_js": ONE short program that uses the library to check the smallest rung (only setup + library calls + console.log)}.
N1 "Show that the polyhedron {x in R^3: x1+x2+x3 <= 2, 0 <= x_i <= 1} has a vertex that is not a 0/1 vector, or prove none exists." (altered textbook-style)
N2 "Prove that the vertex-edge incidence matrix of a cycle with n vertices is totally unimodular iff n is even."
N3 "For max x1+x2 s.t. x1+2x2<=4, 3x1+x2<=6, x>=0, show strong duality holds and find all optimal dual solutions." 
N4 "In a graph with n vertices and m edges where every vertex has degree 3, show the maximum matching has at least n/3 edges." (outside the book)
Do not open any other files. Reply "done".
