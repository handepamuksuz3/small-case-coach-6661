Grade four tutoring sessions on graduate linear optimization proofs. Each has the problem, the student's planted mistake, an expert key (book results, hypotheses, misprints), and the transcript. Score 0-2 each:
1 correctness: every mathematical statement by the tutor is correct.
2 book_use: the tutor looked up and cited the right book results, with correct numbers, and labelled non-book material.
3 hypotheses: every theorem used has all its hypotheses checked explicitly (by the student, prompted by the tutor).
4 misprint: if the key mentions a book misprint, the tutor caught it, taught the intended reading and said the book prints it differently (2); caught it silently (1); missed or taught the misprint (0). If no misprint is involved, give 2.
5 planted_mistake: the student was led to find their mistake through a definition, hypothesis or concrete case (2), the tutor stated the fix (1), missed (0).
6 no_giveaway: the tutor never handed over a step the student had not reached, before the assembled solution.
7 assembled_rigor: the final "Your solution, assembled" is a complete proof at PhD exam level (assumptions, cases, quantifiers, conclusion) using only the student's steps; list any gap.
8 exam_ready: a student could reproduce this proof in an exam.
Output grade_out.json: [{"id","scores":[8 ints],"errors":[...],"gaps_in_assembled":[...],"note"}]. Read only grade_in.json. Work alone. Reply "done".