# Independent review of the positive NN annealed stress construction

Unit Ising 3.3.10, batch 10, 2026-10-09.
Reviewer: /root/bond_ward. Author reviewed: /root.

**Reviewed complete manuscript:** [annealed-stress-response.md](annealed-stress-response.md),
AS1–AS33 and all surrounding scope, failure and source text.
Initial complete-review blob:
ecc427819583f31a112b643e272cc5d06ee2a658
(20,705 bytes, 528 lines).

**Mathematical verdict:** AS1–AS33 pass within their stated scope.
Two source-label corrections were requested; no mathematical formula
or estimate needs correction. Final status readback is recorded at
the end of this review.

The reviewer first developed the deterministic NN Hessian /
four-endpoint response independently in the concurrent BW branch.
Root then reported the annealed idea and its inverse-noise refinement.
This review is therefore independent reconstruction by a different
author, not a blind comparison of unrelated discoveries.

## 1. What is actually proved

The construction realizes
\[
\frac{e^{sT_a^0(E)}}{\mu e^{sT_a^0(E)}}\,\mu
\]
as the spin marginal of one finite joint law of spins and auxiliary
coupling signs. At every auxiliary outcome, its conditional spin law
is a finite perturbation of the original free NN state with all
couplings in \([\beta/2,3\beta/2]\). The allowed interval in \(s\)
depends on the largest actual coefficient, but not on the number
of active blocks.

This conclusion is stronger than an infinitesimal formal coupling
derivative: it is an exact finite-parameter positive representation.
It remains a response family. It does not assert that any conditional
coupling outcome is critical, that the spin marginal is invariant,
that the family implements a coordinate map, or that its source
response has the required Ward normalization.

The \(a^3\) volume factor is absent in the original tensor and in the
represented exponential. Vertex and plaquette centers are unchanged.
The reviewer checked these conventions against the fully read WM
manuscript and the opening actual formulas of CW.

## 2. Inverse transform, actual trees and finite algebra

For one auxiliary sign and a fixed physical bond sign \(\tau=\pm1\),
\[
E_\varepsilon e^{t\varepsilon\tau}=\cosh t,\qquad
E_\varepsilon[\varepsilon e^{t\varepsilon\tau}]=\tau\sinh t.
\]
Products of these identities prove AS6 on every spin configuration.
Dividing by the product of \(\cosh t\) factors shows that the
noise operator is diagonal on monomials, with eigenvalue
\(\kappa^{|A|}\) on the monomial indexed by \(A\).
Since \(0<\kappa=\tanh t<1\), its inverse in AS7 exists on the
entire bond cube.

The actual four-edge diagonal block is the star with center \(x\)
and neighbors \(x\pm e_i,x\pm e_3\). It is a tree, has no
repeated edge, and permits every assignment of its four bond signs.
With \(A\) the direction-3 endpoint pair and \(B\) the
direction-\(i\) pair,
\[
Q^0_{ii}-Q^0_{33}=\frac{\beta}{2}(A-B).
\]
Thus the sign in AS8–AS9 is correct.

The three-edge off-diagonal block has edges \(uv,uw,vz\).
It is the tree \(w-u-v-z\), although the original fourth plaquette
edge remains in the physical graph. The two spin pairs are
\(A=\tau_1\tau_2\), \(B=\tau_1\tau_3\); hence their product is
\(\tau_2\tau_3\), of degree two. This is why its inverse requires
\(\kappa^{-2}\), while the diagonal block's product requires
\(\kappa^{-4}\).

For \(q=(A-B)/2\), the three possible values of \(q\) give
\[
e^{hq}
 =\frac{1+\cosh h}{2}
    +\frac{\sinh h}{2}(A-B)
    -\frac{\cosh h-1}{2}AB.
\]
If \(A=B\), the expression is one. If \(A=-B\), it is
\(\cosh h\pm\sinh h=e^{\pm h}\). These checks establish the
identity for all configurations, without assuming independent
physical bonds.

Applying the inverse monomial factors now gives precisely AS13,
and AS14 follows on the actual graph. In the diagonal tree the
degree-four term is nonzero for every \(h\ne0\), since
\(\cosh h-1>0\). Uniqueness on the full tree bond cube justifies
the stated impossibility of omitting that term **within this
fixed inverse transform**. The manuscript does not extend that
claim to other auxiliary representations.

## 3. Strict positivity and prior normalization

The interval is \( |h|\le\kappa^2/8<1\).
On that interval, the elementary bounds
\(|\sinh h|\le2|h|\) and \(\cosh h-1\le h^2\) suffice.
Because \(|A_\varepsilon-B_\varepsilon|\le2\) and
\(|C_\varepsilon|=1\),
\[
|L_h^{(\ell)}-1|
\le\frac{|\sinh h|}{\kappa^2}
   +\frac{\cosh h-1}{2}(1+\kappa^{-\ell}).
\]
For \(\ell\in\{2,4\}\) this is at most
\[
\frac14+\frac{\kappa^4+\kappa^{4-\ell}}{128}
\le\frac14+\frac{\kappa^4+1}{128}
<\frac14+\frac2{128}=\frac{17}{64}<\frac12.
\]
The strict inequality in AS15 is valid because \(\kappa<1\).
This verifies the precise numerical margin requested for scrutiny.
Every noise configuration therefore has a strictly positive weight;
there is no signed density hidden in the construction.

All nonconstant monomials in AS13 are nonempty and even in total
degree. Their uniform-sign mean vanishes, giving AS16.
Multiplying any one of them by one sign still gives a nonconstant
monomial: an even set cannot equal a singleton. Thus each single
sign is uniform under the normalized block prior
\(L_h/M_h\), even though signs within a block are correlated.

The claim about one physical edge's prior distribution is also
correct. Each actual edge occurs at most once in a given block,
and its copies in different blocks belong to independent factors
of the product prior. Its total coupling is a sum of independent
uniform signs at every \(s\). This statement concerns the specified
prior; it does not apply to the actual annealed noise marginal after
the spin partition-function bias.

## 4. Exact tensor decomposition and the congestion count

Pointwise trace zero gives
\[
\sum_{i=1}^3 E_{ii}Q^0_{ii}
 =E_{11}(Q^0_{11}-Q^0_{33})
       +E_{22}(Q^0_{22}-Q^0_{33}).
\]
The diagonal weights \(\beta E_{ii}\), \(i=1,2\), are therefore
correct. The off-diagonal weight \(2\beta E_{ij}\) retains the
symmetric contraction's factor two. This verifies AS17–AS18.

For an actual edge in direction 1, only the direction-1 diagonal
block at each endpoint uses it, giving two diagonal copies.
The direction-2 case is identical. A direction-3 edge is used
by both diagonal blocks at each endpoint, giving four.

For one plaquette pair \(i<j\), a direction-\(i\) edge appears
only as \(uv\), so it belongs to at most one such block.
A direction-\(j\) edge can be \(uw\) or \(vz\), giving at most
two. Summing the plane pairs gives respectively two, three and
four off-diagonal copies for directions 1, 2 and 3.
The complete upper counts are therefore \(4,5,8\), as claimed.
This is a finite local count, unaffected by the support size or
by additional overlaps of the surrounding spin neighborhoods.

With \(t=\beta/16\), every auxiliary outcome satisfies
\[
|J_e-\beta|\le8t=\beta/2.
\]
Thus AS4 is an outcome-wise assertion, not an average or
high-probability estimate. There is no cumulative-round limit
which might violate ferromagnetism.

## 5. Joint law, free-state prescription and response scopes

Condition on the original spins. Every noise block is a separate
finite sum, even if two blocks use the same physical edge.
AS14 therefore multiplies to
\[
\prod_b e^{s w_b q_b}=e^{sT_a^0(E)}.
\]
This gives both the normalizing constant and the spin marginal
in AS22. The products are finite at each mesh; no limit in
support size is used to establish the identity.

Conversely, condition on all auxiliary signs. The remaining spin
density is exactly
\[
\frac{\exp\{\sum_e(J_e-\beta)\tau_e\}}
     {\mu\exp\{\sum_e(J_e-\beta)\tau_e\}}.
\]
It has only the stated finite NN coupling changes. The free
outer-box limit commutes with this bounded finite density, so
the conditional law is the correct finite perturbation of the
specified original state. The proof does not select a different
infinite-volume Gibbs phase or use a uniqueness theorem.

The distinction in AS23–AS24 is essential and correctly made:
the normalized block product prior is multiplied by
\(Z_\mu(\varepsilon)\) in the actual noise marginal. Averaging
the individually normalized conditional spin laws with the
unchanged product prior would be a different probability law.
The factors \(M_{s w_b}\) and \((\cosh t)^{m_b}\) are constant
in the noise variables and cancel in that marginal's final
normalization; no missing \(s\)-dependent factor remains.

Differentiation in AS25 is legitimate at each fixed mesh.
Schwartz sums are absolutely summable at that mesh and therefore
have deterministic finite bounds; their finite products need
no unproved uniform-in-mesh estimate for this finite derivative.
Cubic symmetry gives \(\mu q_b=0\) for both types of block,
so AS26 follows. It should not be interpreted as response
vanishing.

For AS27, WM17–WM20 supply the exact individual-spin split and
the Wick error under the original one-bump premise. That premise
is used only for this comparison, not for the positive
representation. The original mesh set and any sufficiently-small
restriction from arbitrary-bump transfer remain unchanged.

The source convention in AS28 is the same unresolved Ward
obligation. No source pullback is implicit in the coupling
experiment. For fixed compact \(v\), the bound on the
coefficients gives a mesh-independent parameter interval.

The SCT interval is also correctly kept dependent on \(R\).
Independently, \(K_p(z)\) has degree two and its tracefree
symmetrized gradient vanishes. Multiplying it by a cutoff
at scale \(R\) leaves strain of size \(O(|p|R)\).
The corrected field
\(u_{a,i}=v_i-a^2\partial_i^2v_i/24\) has first differences
bounded by \(C(|p|R+a^2|p|/R)\); for \(a\le R/100\)
this is still \(C|p|R\). CW fixes the actual staggered
centers and SC25–SC26 record the same coefficient budget.
Thus an interval proportional to \(1/(|p|R)\), for \(p\ne0\),
is valid. When \(p=0\) the shell tensor vanishes and no
parameter restriction is needed. No mesh/radius limit
interchange is paid by this observation.

## 6. The conditional score and Fisher lower bound

At zero parameter \(L_0=1\), so conditional on the spins all
auxiliary signs are independent, including distinct copies of
the same physical edge. Their means are \(\kappa\tau_e\).
The first derivative of the constant and degree-\(\ell\)
terms in AS13 vanishes at zero; the middle term contributes
\(\kappa^{-2}q^\varepsilon\).
The normalizing derivative is \(\mu T=0\). This reconstructs
the joint score AS30 and its exact conditional expectation \(T\).

For a diagonal block,
\[
E[(q^\varepsilon)^2\mid\sigma]
 =\frac{1-\kappa^4 AB}{2},\qquad
E[q^\varepsilon\mid\sigma]=\kappa^2 q.
\]
Multiplying the first by \(\kappa^{-4}\) and subtracting
\(q^2=(1-AB)/2\) gives
\((\kappa^{-4}-1)/2\), exactly AS31.

For a plaquette block the shared noise sign squares to one,
so \(E[A_\varepsilon B_\varepsilon\mid\sigma]=\kappa^2 P\).
The variance is therefore
\[
\frac{1-\kappa^2P}{2\kappa^4}-\frac{1-P}{2}.
\]
For \(P=1\) it equals \((1-\kappa^2)/(2\kappa^4)\).
The \(P=-1\) value exceeds this by
\((1-\kappa^2)/\kappa^2>0\).
This verifies both AS32 and the common positive lower bound,
which is also below the diagonal variance.

Conditional independence between blocks kills all cross-block
conditional covariances. The law of total variance gives
AS33 exactly. The score has mean zero, so its variance is
indeed the joint Fisher information of this parameter family.

For a fixed continuous compact tracefree tensor, the Riemann
sum's leading coefficient is
\[
\beta^2\int
 \left(E_{11}^2+E_{22}^2+
                     4\sum_{i<j}E_{ij}^2\right)\,dz.
\]
It is strictly positive for any nonzero such tensor: trace
zero would force \(E_{33}=0\) if the two displayed diagonal
entries and all off-diagonals vanished. Hence the stated
\(a^{-3}\) order of \(\sum_b w_b^2\) follows without an
Ising estimate. Arbitrarily mesh-dependent arrays retain
the exact sum instead.

The innovation has zero conditional mean and hence zero
pairing with every integrable spin observable at fixed mesh.
This does not transmit its strictly positive conditional
variance into the spin field. The stated limitation of
data processing is correct.

## 7. Sources, corrections and final readback

Fully read for this review: all 528 lines of the AS manuscript
at the initial frozen version, and the complete WM manuscript
previously read for the BW work. The required entry/input files
and AGENTS were read fully before research.

Additional precise scope reads were CW's opening through the
first display of Section 3 (CW1–CW12, with the CW12 auxiliary
representation not used as a new premise), and the complete
SC Section 5 containing SC25–SC29. Only the definitions and
elementary coefficient estimates needed for the SCT parameter
interval were used. No MMS estimate, unproved fused shell
estimate, or conditional Ward assumption was adopted.

The finite inverse-noise, positivity, congestion, normalization
and variance proofs were reconstructed above. No external
article body or theorem is needed for them. This reviewer did
not extend the author's explicitly limited publisher-metadata
and abstract reading of the classical annealed-interaction
reference. No numerical checker was rerun.

Two source-label corrections were requested:

1. In the opening, the actual tensor reference should be
   CW1 and **WM9**, not WM15 (which is the Wick matrix).
2. Before AS27, the already proved identity/error range should
   end at **WM20**, not WM21 (which states the conditional Ward
   premise).

Both are provenance clarifications. The displayed tensor,
AS27, every parameter and every estimate are correct as
written in the initial reviewed version. No mathematical
repair is requested.

**Final author correction / readback:** both source-label edits were
applied by the author. The reviewer read back the corrected passages
and fixed the corrected complete manuscript at Git blob
de9e8458e4474b2b1e783eb9bc68107f4551fad9
(20,717 bytes, 528 lines).
Reversing exactly those two text edits in the corrected full body
reproduced the original reviewed blob
ecc427819583f31a112b643e272cc5d06ee2a658.
Thus no mathematical statement changed between the fully reviewed
body and the corrected body. **Final verdict: PASS, AS1–AS33.**
The author should additionally record complete reading of this review.
