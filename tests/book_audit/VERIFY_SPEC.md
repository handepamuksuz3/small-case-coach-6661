# Independently verify textbook transcriptions against page images

Another session transcribed definitions, theorems, lemmas, propositions and corollaries from C. A. Tovey, *Linear Optimization and Duality*. You check each one against the printed page. Be strict: a mathematical tutor will rely on these.

For each item in your input file, open its page image ("img"; also "img_next" if the statement continues), find "<kind> <num>", and compare the printed statement with "statement_latex", character by character in meaning:
- every hypothesis and quantifier present;
- every index, subscript, superscript, transpose, tilde, bar and bold vector correct;
- every inequality direction and relation symbol correct;
- nothing added that is not printed; nothing truncated;
- title and number correct; equation references (e.g. "(2.1)") kept as printed;
- "ref_content", if filled, really matches the referenced equation on the page.

Output a JSON array to your output file:
{"kind","num","match": true|false, "issues":["..."], "corrected_latex": "the full corrected statement if match is false, else empty", "corrected_ref_content": "if needed, else empty"}
Read only your input file and the page images it lists. Work alone. Do not trust the transcription: read the page. Reply with one short line.
