# Transcribe textbook statements from page images

You transcribe definitions, theorems, lemmas, propositions and corollaries from page images of C. A. Tovey, *Linear Optimization and Duality*. A mathematical tutor will rely on your transcription, so fidelity matters more than speed.

For each item in your input file, open its page image ("img") with the Read tool. If the statement continues past the bottom of that page, also open "img_next". Find the boxed or labelled item "<kind> <num>", and transcribe **only its statement** (not the proof, not the surrounding text).

Rules:
- Transcribe exactly, in LaTeX: every hypothesis, quantifier, index, inequality direction, subscript, superscript, tilde, bar, transpose and bold vector, as printed. Use \mathbf{} for bold vectors, \tilde{}, \bar{}, ^T. Keep the book's notation and variable names; do not rename or simplify.
- Keep the item's title if it has one (e.g. "Weak Duality").
- If the statement refers to an equation or problem by number (e.g. "(2.1)", "the dual (2.3)"), keep the reference as printed and list it in "refs". If the referenced equation is visible on the same page or the page before/after you opened, you may add its content in "ref_content"; otherwise leave it empty. Never guess its content.
- If something is unreadable, write [unreadable] at that spot and set confidence to "low". Never fill gaps from memory.
- Write prose parts as plain text with inline math in $...$.

Output a JSON array to your output file, one object per item:
{"kind","num","title","page","statement_latex","refs":[...],"ref_content":"","confidence":"high|medium|low","notes":""}
Give every item the same care. Read only your input file and the page images it lists. Work alone. Reply with one short line.
