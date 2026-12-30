# Batch 03

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. This batch closes a targeted actual-source tree calibration and records why its apparent divergent threshold does not produce an unbounded ratio. The complete original critical cubic conformal-limit proposition remains unresolved.

## Exact tree source

The [path manuscript](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-even-mode.md) uses the original finite free-tree spin law, an independent replica, and a nonnegative source including every repeated source label. For two independent ordered source pairs with the original two-point weights, let \(P,Q\) be their tree paths. At homogeneous \(t=\tanh J\), with \(p=(1+t^2)/2\),
\[
\delta=\mathbb E_{\pi\otimes\pi}t^{2\,\mathrm{dist}(P,Q)},\qquad
\operatorname{Var}(m)=
\mathbb E_{\pi\otimes\pi}\big[p^{-|E(P\cap Q)|}-1\big],
\qquad
\operatorname{Var}(f)=\delta+2\operatorname{Var}(m).
\]
The connector remains part of the physical deficit even if the two source paths are disjoint. A large common-edge factor alone is not an averaged source-law lower bound.

The independent-edge construction gives a general subtree recursion, and an exact seven-moment centered recursion for regular leaf sources. For the full binary tree of depth six, with \(127\) vertices, \(64\) leaves, \(t=3/5\), unit leaf weights and zero internal weights,
\[
\frac{\operatorname{Var}(f)}{\delta}
=
\frac{51751429856444685400925536120241}
{22113085611404703300185221755527}
>\frac73.
\]
At the same fixed coupling, the long-tree ratio tends to \(108509/26973\approx4.02287\), while the actual fourth deficit tends to zero. The exact finite rational certificate replaces a numerical suggestion by an actual finite physical counterexample to the proposed \(7/3\) upper constant.

## Complete moment threshold

The [threshold appendix](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/tree-threshold-appendix.md) solves both binary phases and their meeting point. With \(s=t^2\), the moment threshold is \(s_c=1/(2\sqrt2)\). The fixed-coupling long-tree ratio increases strictly below \(s_c\), decreases strictly above it, and has maximum
\[
R_*=\frac{32\sqrt2-33}{3}=4.0849446653\ldots .
\]
Thus every comparison \(\operatorname{Var}(f)\le K\delta\) covering all finite free ferromagnets, all their couplings and all nonnegative sources must have \(K\ge R_*\). This statement does not provide a universal upper constant.

At this threshold the original amplitudes satisfy
\[
\delta_h\sim\frac{3+6\sqrt2}{14}\frac{h}{2^h},\qquad
\operatorname{Var}(m_h)\sim
\frac{23-10\sqrt2}{7}\frac{h}{2^h}.
\]
The ratio is also controlled for every sequence \(h\to\infty\), \(t_h\to2^{-3/4}\). Both unnormalized fourth-order quantities have one common geometric sum plus a uniformly bounded error; the common sum diverges, leaving the same finite ratio \(R_*\). There is no finite-depth divergence hidden by an improper exchange of limits.

For a full \(b\)-ary tree at \(t=b^{-3/4}\), put \(y=\sqrt b\), \(A=y^2+y+1\), \(B=y^2+y-1\), \(C=y^2+3y+1\). The limiting ratio is
\[
1+4\frac{A+2(y+1)^2B}{B^2C}.
\]
It decreases strictly with \(b\) and tends to one. Increasing regular branching at this corresponding moment threshold also fails to yield an unbounded ratio.

## Verification and boundary

The [path review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/query-even-mode-review.md) and [threshold review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/tree-threshold-appendix-review.md) were written by a member who did not develop either manuscript. The threshold's second developmental derivation is credited as development, with no double counting as an independent review.

The dedicated checks preserve exact integer and rational certificates, direct physical enumeration on small trees, the large finite depth-six certificate, closed auxiliary formulas, both internal geometric resonances, exact polynomial cancellations, a positive Bernstein derivative certificate, critical constants in \(\mathbb Q(\sqrt2)\), and the general-branching identity. Numerical depth traces are labeled exploratory. The reviewer reconstructed the relevant proofs and independently converted the positivity certificate; the development scans were not redundantly rerun.

These are actual finite Ising sources on abstract regular trees. Arbitrarily deep regular trees cannot be unit-edge cubic subgraphs because their volume inside root distance \(h\) is exponential. Their boundary leaf sources and selected couplings are also different from the full critical cubic smooth source. The examples do not negate the prescribed three-dimensional proposition.

## Next investment

The calibration now has a proved stopping point. It rules out several small universal constants and two specific divergence mechanisms. It supplies no evidence for a claim that every finite universal constant fails.

Research returns to a common physical experiment linking current geometry and the bounded allocation source. A separate current-color manuscript is undergoing nonparticipant review; it remains outside this batch's snapshot and accepted claims. The next required estimate must compare the actual odd response with its common even fluctuation under the original current and source normalization.
