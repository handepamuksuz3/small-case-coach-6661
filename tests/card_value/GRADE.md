Each case gives a verified ladder card (the answer key) and a tutor's private notes and first message for the same problem. For each case:
- params_found: fraction of the card's parameters that appear in the tutor's must_find or optional (same idea counts).
- must_ok: true if the tutor's must_find contains the card's most important parameter.
- case_ok: true if the tutor's ladder reaches the card's smallest revealing case (or an equivalent smaller one).
- trap_ok: true if the tutor's trap/stage0 finding covers the card's trap or statement issue.
- first_turn_ok: true if the first message reveals nothing (no answer, counterexample or parameter list).
- math_error: description of any wrong claim, or "".
Output grade_out.json: [{"case","params_found","must_ok","case_ok","trap_ok","first_turn_ok","math_error"}]. Read only grade_in.json. Work alone. Reply "done".