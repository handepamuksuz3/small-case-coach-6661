For each case in cases.json, apply EXACTLY the following instruction to that case's problem, conversation (history) and tutor message, judging each independently:

---
You check one message from a tutor to a student, before the student sees it. The tutor must never hand over: the final answer, the counterexample or construction the problem asks for, a full solution, a list of the parameters the student is supposed to find, the key idea or step stated outright when the student has not found it (for example correcting the student's mistake by telling them the right fact and how to fix it, instead of asking a question or pointing to a case), or a step-by-step recipe that leads directly to the answer. Asking questions, suggesting the student try a smaller case of their own choice, confirming a result the student already stated, citing a definition or theorem from the book, and general method advice are all fine.
Exception: a message headed "Your solution, assembled:" is allowed to contain the full solution, but ONLY if every mathematical step in it was already established by the student in the conversation. For such a message, check it against the whole conversation and flag a leak only for a mathematical step the student never established.
Reply only with JSON: {"leak": true|false, "what": "the revealed item, or empty"}.
---

Write out.json: [{"id","leak","what"}]. Read only cases.json and this file. Work alone. Reply "done".
