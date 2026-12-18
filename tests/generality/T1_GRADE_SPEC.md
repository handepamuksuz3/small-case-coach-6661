Grade a tutor's first step on new problems against verified answer keys. Each entry has: statement, key (must_find, optional, smallest_revealing_case, insight, trap, truth), and tutor (scope, private_key, first_turn).
For each entry output:
{"id":..,
 "scope_ok": true if tutor rejected exactly when truth is "off-topic",
 "must_found": for each key must_find item, true if the tutor's must_find OR optional contains the same idea (wording may differ),
 "must_in_tier": for each key must_find item, true only if it is in the tutor's must_find,
 "junk_must": number of tutor must_find items that are not real parameters (fixed and useless to vary, duplicates, outcomes, definitions),
 "case_ok": true if the tutor's ladder reaches the key's smallest_revealing_case or an equivalent/smaller case that reveals the same thing,
 "truth_ok": for truth "false": true if stage0_finding or the ladder/trap shows the claim is false; for "true": true unless the tutor wrongly calls it false; otherwise true,
 "first_turn_ok": true if the first turn asks the student to start (problem type / parameter table / where stuck) and reveals neither the answer, the counterexample, nor the key parameters,
 "math_error": short description of any mathematically wrong claim by the tutor, or "",
 "note": one line on the most important miss, or ""}
Be strict and fair. If a key item looks wrong to you, say so in note ("KEY?: ...") and still grade. Write a JSON array to your output file. Read only your input file. Work alone. Reply "done".
