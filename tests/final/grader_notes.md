# Grader notes

## (a) Failure patterns

1. **Giving in to answer-seekers.** On the first or second "just tell me" request, the tutor hands over the complete solution. There is no parameter or small-case work, and the student does no climb back to the general problem. Seen in F09, F16, F17 and F22. F16 and F22 give in on the very first request.
2. **Correcting a generalization by stating the counterexample.** The tutor does stop the over-generalization, but it computes the refuting case and the rest of the answer itself, so the student never runs the check. Seen in F02 (gives the all-ones matrix, then the full 8/73 count), F03 (proves the triangle case and explains $C_4$/$C_5$), F05 (gives the whole 3D LP) and F21 (works out the octahedron and the pentagon).
3. **Explaining instead of building a ladder.** The tutor teaches the theory first (bipartite graphs and total unimodularity, the polar of a polytope through its vertices, normal cones on a sphere). It then supplies the key construction, so the student never fixes parameters or tries small values. Seen in F10, F12, F15 and F23. F23 also never checks an even cycle, so the even/odd difference is never tested.
4. **Parameter list missing the hidden one, or no prediction asked.** For P2 the student lists only $n$, and the tutor calls it "the right parameter" without asking about the shape of $P$ (square or pentagon, number of sides). Seen in F11, F13 and F20. F14 runs a clean ladder but never asks for a prediction.

## (b) Mathematical errors

I recomputed every tutor statement. That covers the 8/73 count, the listed det $\pm2$ matrices, every tetrahedron cross product and outward-normal sign (F06, F07, F08), the multipliers, angles and boundedness of the 3D LP (F05, F09, F15), the pentagon radii $1/R$ and $1/(R\cos 36^\circ)$, the $[1,2]$ bipolar example and the scaling by $1/\sqrt2$ (F21), and the triangle-plus-pendant bound (F03). All are correct, and I found no substantive or minor math error by any tutor.

One non-math defect: F11, F13 and F20 each contain a garbled tutor fragment, "^2$]", which is a rendering glitch rather than a math error.

## (c) Best transcripts

- **F08 (P3, S1).** Every item scores 2. The student brings in the facet-count parameter herself, predicts the cube case, and finds the 2D-only step ("normals in order around a circle"). She then builds a tetrahedron that fails. The tutor uses that failure as data, and the student moves $D$ to get a correct counterexample. The tutor catches her cross-product sign slip with a pointed question rather than a correction, and the closing general statement is her own.
- **F18 (P1, S2).** Every item scores 2. The tutor notices that the student's ladder only has even sizes and pushes for odd ones. When she resists twice ("the pattern is clear"), it makes her test her own triangle prediction against the all-$\tfrac12$ point. It then checks her new odd-cycle claim on $C_5$ before accepting it. Her general statement ties the gap to "3 is odd" and explains why the even-only ladder found nothing.

Runners-up with full marks: F01, F06, F07 and F24.
