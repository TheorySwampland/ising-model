# Audit of the cumulant monotonicity input

Checked 2026-09-29. The fifth-pass [thermal response note](thermal-response-route.md) imported Camia–Jiang–Newman's asserted coupling monotonicity of even Ursell functions. A newly inspected primary source identifies a false auxiliary assertion in that proof. An independent exhaustive calculation below confirms the auxiliary counterexample. The monotonicity theorem itself is **not disproved** by this example, but no independent proof of the needed fourth-order case has been verified in this unit. The deductions using it must therefore be recorded conditionally.

This corrects the source status of part of commit `8257d94`. It does not refute the original Ising scaling-limit target, change its quantifiers, or invalidate results that do not use cumulant coupling monotonicity.

## Source and exact assertion

The original [CJN v2 source](../input/arxiv/2207.12247v2/source/Manuscript.tex), Proposition 2, formula (43), asserts a sign for a constrained sum over partitions of a current multigraph. [Borgnia–Chung–Shapiro, arXiv:2609.25348v1, Appendix A](https://arxiv.org/html/2609.25348v1#A1), gives a counterexample at \(k=2\) and identifies why the induction leaves its stated class. The [original source](../input/arxiv/2609.25348v1/source/main.tex), [HTML](../input/arxiv/2609.25348v1/paper.html), and [retrieval record](../input/arxiv/2609.25348v1/metadata.json) are preserved locally.

The disputed assertion is stronger than the unconstrained partition inequality used to express the actual Ursell derivative. Falsifying that stronger assertion does not determine the sign of the derivative. The newer paper expressly retains that distinction, and so does this audit.

## Finite check

Take marked set \(J=\{u,j_2,j_3,j_4\}\), distinguished pair \(\{u,v\}\), and current edges

\[
E=\{uj_2,uj_3,vj_4,ua,av,ub,bv\}.
\]

The underlying graph also has edge \(uv\), with current multiplicity zero. The vertices \(a,b\) are distinct unmarked vertices. Direct parity calculation gives

\[
\partial E=J\mathbin{\triangle}\{u,v\}.
\]

Assign every current edge to one of three labeled classes \(E_1,E_2,E_3\). For \(n=1\), require boundaries \(J\triangle\{u,v\},\varnothing,\varnothing\), and disconnection of \(u,v\) in \(E_1\cup E_2\). For \(n=2\), require boundaries \(P_1,P_2\triangle\{u,v\},\varnothing\), where \(P_1,P_2\) partition \(J\) into pairs, and disconnection in \(E_2\cup E_3\). Give these cases weights \(+1,-1\), respectively. These are the original definitions specialized to \(k=2\).

The restrictions require \(ua\) and \(uj_2\) to have different classes, and likewise \(ub\) and \(uj_3\). No restricted edge is a loop or the distinguished edge. Thus they satisfy the auxiliary assertion's written hypotheses.

The [exhaustive checker](cjn-auxiliary-check.py) tests all \(3^7=2187\) assignments, without sampling or floating-point arithmetic. It obtains

| Sum | \(n=1\) count | \(n=2\) count | Signed sum \(R\) |
| --- | --- | --- | --- |
| Unconstrained | 1 | 3 | \(-2\) |
| Constrained | 1 | 0 | \(1\) |

The unique constrained partition is

\[
E_1=\{uj_2,uj_3,vj_4\},\quad E_2=\varnothing,
\quad E_3=\{ua,av,ub,bv\}.
\]

It has \(n=1\). Consequently the claimed constrained sign \((-1)^{k-1}R\ge0\) is violated: its value is \(-1\). The unconstrained sum has the asserted sign in this same example. The script also verifies parity, admissibility of the restrictions, and the unique retained partition.

There is no partition overcount in this specialization. For \(n=1\), the two empty-source classes retain their prescribed order. For \(n=2\), \(v\notin J\) distinguishes the source class \(E_2\) by its odd boundary, so exchanging it with \(E_1\) cannot identify two admissible assignments.

## Failure of the induction step

In the original induction, two incident edges in the same class can be suppressed to one edge. Here suppressing \(ua,av\) produces an edge \(uv\). The old restriction involving \(ua\) then involves this new distinguished edge, which is excluded by the induction hypothesis. Suppressing both two-edge paths recovers the excluded parallel-edge example already discussed in CJN's Remark 3. The degree-two subdivisions make the restrictions admissible in the original graph, so the exclusion does not repair the written assertion.

The counterexample concerns \(k=2\), the order originally used in the weighted thermal proof. It cannot be dismissed as a problem only at higher cumulant order. The separate [current Hessian proof](current-hessian-bound.md) supplies the weaker estimate needed for that argument, as recorded below.

## Dependency correction

The following parts of [thermal-response-route.md](thermal-response-route.md) still use the disputed monotonicity input and remain conditional:

* Fourth-defect domination under weaker deterministic couplings, equation (2), and the resulting Gaussian transfer.
* The auxiliary-coupling comparison (19), whose total-cumulance step requires domination of the fourth defect by that at the upper couplings.

Their algebraic derivations remain useful as implications from the specified monotonicity hypothesis. The previous reviews checked those derivations and the cited theorem statement; they did not certify the theorem's combinatorial proof. That difference is material.

The mixed Hessian bound in equation (7), weighted inequalities (3), (8), (9), normalized response estimate (12), Gaussian response conclusion (13), and its second-chaos and Wick-square consequences were initially qualified in commit 04fac79. The independently reviewed [current-component proof](current-hessian-bound.md) now restores them without cumulant monotonicity and with their original constants. It proves an upper Hessian bound, not the sign of a fourth-cumulant derivative. The [adaptive dilution theorem](thermal-stability.md) uses the same valid bound.

The following inputs and deductions in that note survive independently: the current cluster-loss identity, one- and two-visit estimates, GKS and the ordinary fourth-point upper bound, the nonpositive diagonal coupling Hessian, energy second-moment bounds, exact one-edge tilt formulas, the local response upper bound, and the separately sourced Aizenman–Fernández thermal inequality. The last is retained only in its original stated scope, without an unproved weighted localization.

The fixed local odd projection, FK covariance-deficit coupling, local deletion/star comparison, FK sprinkling bound, and covariance-gradient rotation reduction do not use CJN coupling monotonicity. The earlier Lee–Yang product and boundary-magnetization bounds also do not require this import. No unconditional result outside the dependency list is withdrawn by this audit.

## Verification and remaining task

The research lead checked the original CJN partition definition and induction step, read the new primary appendix, and ran the exhaustive checker with `uv run`. An earlier independent source investigator had obtained the same enumeration; the primary appendix was also inspected independently in this pass. The replacement Hessian proof received two full independent reviews and a complete lead review. The actual monotonicity assertion remains unresolved here; neither the source correction nor the narrower repair settles it.
