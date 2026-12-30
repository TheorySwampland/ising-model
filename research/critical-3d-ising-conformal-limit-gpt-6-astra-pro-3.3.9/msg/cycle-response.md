# Batch 07 cycle-response handoff and finite source review

Unit: Ising 3.3.9. Author/reviewer: cycle_remainder.
Date: 2026-10-09 UTC.

## Frozen mathematical object

The complete [cycle-response.md](../work/cycle-response.md) is frozen
for non-author review with the following identity:

| Item | Value |
|---|---|
| UTF-8 bytes | 33,494 |
| Literal LF | 814 |
| SHA-256 | ad059495c4a3fc3645194df0c05415ec49a0137959bdf660d68a3f30f24498ca |
| Git blob SHA | 5d06af4454db46bb8221e930a08a7d7127522035 |

CY1--CY33 contain the complete derivations. The proof has not yet received
its designated non-author verdict at this author freeze. Root has
assigned complement_mass to that review. The author's checks are not
counted as an independent review of the author's own manuscript.

The new raw notation is
\[
D=-\kappa_4(M_w)/2,\qquad \delta=D/V^2,\qquad
\mathscr H=V^2 I,\qquad \mathscr R=\mathscr H-D.
\]
Every normalized current law uses the unchanged nonnegative original
rank-one source, ordered physical marks, retained diagonal marks and
independent sourced-plus-vacuum currents. Both copies of the experiment
use the same source. Intermediate effective sources are explicitly
stated comparison sources.

## 1. Results available for adoption after non-author review

1. **An exact leaf projection on an arbitrary remainder graph.**
   A leaf source \(\alpha\) at \(u\), joined to \(v\) by
   \(t=\tanh J\), projects to \(\widetilde w=w+t\alpha\delta_v\).
   The projected nonempty component measure is
   \((\widetilde V/V_H)Q_{R,\widetilde w}\). Its missing mass
   \(\alpha^2(1-t^2)/V_H\) consists precisely of the retained singleton
   \(\{u\}\). The proof resolves all three mark sectors separately.
2. **An exact remainder recursion for arbitrary cyclic cores.**
   If \(A_e\) is the outward source response on an attached bridge
   and \(B_e\) the response in its genuine remaining graph, then
   \[
   \mathscr R_H
   =\mathscr R_\Gamma(a)
      +2\sum_{e\notin\Gamma}t_e^2(1-t_e^2)A_e^2B_e^2.
   \]
   The matching positive leaf recursion for \(D\) proves
   \(D_\Gamma(a)\le D_H\). This replaces the earlier forest-only
   use of an intersection Euler identity on the attached bridges.
3. **A uniform pure-cycle comparison \(I\le5\delta\).**
   Proper components lift to intervals of a periodic line. Their
   raw activities differ by exactly \((1+P)^{-2}\), where
   \(P=\prod_{e\in C}t_e\). Collision is bounded using periodic
   translates, an absolutely summable positive interval expansion,
   and the finite forest overlap density. The exceptional complete
   vertex set is paid using the existing exact deletion identity.
   A two-by-two transfer calculation retains the fourth-order
   correction:
   \[
   V_C=a v,\quad D_C=a d-\frac32(1-a^2)v^2,\quad
   a=(1-P)/(1+P).
   \]
   The separately proved source inequality
   \(\delta_C\ge2\sqrt P/(1+P)\) pays this correction. The split
   \(P\le1/64\) versus \(P\ge1/64\) gives one universal constant 5.
4. **All heterogeneous unicyclic graphs, arbitrary attached trees.**
   The credited two-cut cover is applied on each bridge's actual
   source-bearing remainder, and the newly audited fourth-order
   monotonicity compares raw \(D\)'s in the same source. The result is
   \[
   I_H\le\left(5+\frac4{(1+P)^2}\right)\delta_H\le9\delta_H.
   \]
   Disconnected components add their raw numerators with no loss.
   Together with VR9 this pays \(R^{\rm sh}\le8\delta\) in this class.
5. **Several cycles in a fixed core.**
   For minimum core correlation \(\rho_\Gamma>0\) and minimum core
   four-point kernel \(\gamma_\Gamma\), both defined over all labels
   including repetitions,
   \[
   I_H\le2\gamma_\Gamma^{-1}\delta_H
       \le2\rho_\Gamma^{-3}\delta_H.
   \]
   Its constant is independent of attached-tree geometry or source
   support, but not of the core. The quotient-tree fourth-kernel
   comparison is derived by all \(4+0,3+1,2+2\) bridge allocations.

The complete nearest-neighbor critical cubic model has many cycles per
connected component. The constants above have not been made uniform on
its increasing cores. There is no original positive fourth amplitude,
bounded normalized first zero, critical exponent, full field limit,
OS completion or Möbius covariance in this result.

## 2. Independent finite review of the newly adopted Defect theorem

This is a genuine non-author review of the peer source used in CY5,
separate from the future review of CY1--CY33.

### Exact source and verdict

The entire peer
[signed-energy-product.md](https://github.com/TheorySwampland/ising-model/blob/c70b75741b7c07cd559acbfcfb434bf24c40c240/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md)
was read at the stated immutable repository checkpoint. The fetched
Git blob is 4b31d0e121b4678328a042b8ca4518afc62bb4b0, 11,241 bytes.

**Verdict: PASS for the finite zero-field statements (1)--(16), including
the normalized real-character comparison and arbitrary repeated
quartets.** Its stronger signed assertion
\[
|U_\kappa(x_1,x_2,x_3,x_4)|\le-U_J(x_1,x_2,x_3,x_4),
\qquad J\ge|\kappa|,
\]
is supported by the displayed self-contained finite proof. The only
adopted consequence for the cycle manuscript is raw fourth-cumulant
monotonicity at nonnegative couplings and nonnegative original source.

The separate peer review was not personally reread here. Equation (17)
also invokes a separate conditioned-current identity, and equations
(18)--(19) invoke or specialize a signed-state limiting interface. Those
ancestries have not been audited in this task and are not premises of
CY1--CY33. This finite PASS does not wholesale certify the peer unit.

### Matched-parity covering and real-character positivity

The covering in the source is exact. Per coordinate, \(a,b\in\mathbb Z/8\)
with equal parity has 32 choices. For any prescribed pair of
\(\mathbb Z/4\) angles \((\bar\theta,\bar\phi)\), the equations
\[
a+b=2\bar\theta\pmod8,\qquad a-b=2\bar\phi\pmod8
\]
give \(a=\bar\theta+\bar\phi\pmod4\) and
\(b=\bar\theta-\bar\phi\pmod4\). Lifting the two residues by \(0\) or
\(4\) requires the two lift choices to agree. Thus there are exactly two
preimages. Coordinate products give \(2^{|V|}\) preimages, so the output
angles are independent uniform four-state angles.

For a charge vector \(q\), the sum and difference of real characters are
\[
f_q(\theta)+f_q(\phi)
=2\cos(\pi q\cdot a/4)\cos(\pi q\cdot b/4),
\]
\[
f_q(\theta)-f_q(\phi)
=-2\sin(\pi q\cdot a/4)\sin(\pi q\cdot b/4).
\]
A product with \(r\) minus signs therefore integrates to
\[
\frac{2^m(-1)^r}{32^{|V|}}
\sum_p\left(\sum_{a\equiv p\ (2)}F(a)\right)^2.
\]
For even \(r\) the sign is positive. For odd \(r\), inversion
\(a\mapsto-a\) preserves each parity vector and makes \(F\) odd, so each
inner sum vanishes. This proves the entire required product positivity,
including arbitrary integer charges and repeated factors. It does not
require a nonexistent positivity cone for every coordinate monomial of
a transformed spin vector.

### Mixed normalizers and domination

With independent angles carrying couplings \(J\) and \(\kappa\), multiply
the desired comparison by the actual product
\(\mathcal Z_J\mathcal Z_\kappa>0\). The exponent decomposes exactly as
\[
\sum_e(J_e+\kappa_e)(g_e(\theta)+g_e(\phi))
+\sum_e(J_e-\kappa_e)(g_e(\theta)-g_e(\phi)).
\]
Both coefficients are nonnegative. Expand the finite-dimensional bounded
exponential in these factors. Every integrated monomial, with the
leading target sum or difference, is nonnegative by the previous
calculation. Absolute convergence justifies summation of the integrals.
This proves both signs of the normalized comparison and hence the
absolute-value bound. No signed partition function has been replaced
by a ferromagnetic one.

### Replica coefficient and repeated labels

The map from two spin signs to \(z\in\{1,i,-1,-i\}\) is bijective and
satisfies
\[
\sigma_i\sigma_j+\tau_i\tau_j
=2\cos(\theta_i-\theta_j).
\]
The product of the two original Ising laws is therefore exactly the
clock law. Multiplication gives, pointwise including coincident sites,
\[
\cos(\theta_x+\theta_y)
=\frac{\sigma_x\tau_y+\tau_x\sigma_y}{2},\qquad
\sin(\theta_x+\theta_y)
=\frac{\tau_x\tau_y-\sigma_x\sigma_y}{2}.
\]
For the two relevant charge characters \(F_-\) and \(F_+\), replica
independence then gives
\[
F_--F_+=\operatorname{Cov}(\sigma_x\sigma_y,\sigma_u\sigma_v),
\]
\[
F_-+F_+=G(x,u)G(y,v)+G(x,v)G(y,u).
\]
Their difference identifies \(F_+=-U_4/2\), with the exact factor one
half. Four identical labels give \(F_+=1\) and \(U_4=-2\), while a
repeated energy probe is constant and has zero covariance. Both are
covered by the pointwise formulas, not by deleting the repeated marks.
The finite theorem and its monotonicity consequence follow.

No numerical scan or symbolic program was used in this independent
finite review.

## 3. Peer cover intake and actual predecessor scope

The complete Ising 3.3.6
[batch12-linear-unicyclic-budget.md](https://github.com/TheorySwampland/ising-model/blob/c70b75741b7c07cd559acbfcfb434bf24c40c240/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch12-linear-unicyclic-budget.md),
Git blob 0b4aa752c342d406f7fbbfcd3b9e545324a1389d, 18,189 bytes, was read.
Its target is a positive linear observation budget, not
\(Q_w^{\otimes2}\) complete-current intersection. The weighted antipodal
two-cut construction and correlation cover are the specific adopted
content, with a complete independent derivation in CY28. No peer
observation-channel theorem or unreviewed source ancestry is required.

The core bridge quartet allocations in CY32 agree with the elementary
bridge reduction displayed in that peer manuscript. Their formulas are
rederived explicitly from \(1+t\sigma_u\sigma_v\); no novelty claim is
made for this elementary identity. The peer cycle-quartet monotonicity
formula was read but is not needed as an additional premise after the
separately audited Defect theorem.

The original current law and forest theorem come from the fully read,
already non-author-reviewed batch-06 VR object:
24,710 bytes, 627 LF,
SHA-256 b71b8459a1e2f7028923e7be186a34b8558a84ac6a5ba4eba5094de81ee64943,
Git blob 312368442b5a17f28a5d4bffe5090e8d60bc96e9.
DG Sections 1--2 through DG8 were read to check CY4. No claim of a fresh
full DG or GG ancestor review is made.

The locally read Ising 3.3.1 pinned-GHS note has 17,300 bytes, 227 LF,
SHA-256 818877d1da5e18dc8960b9fd618db9b7ed0d54d60d353dbd8b691876f663e6ab,
Git blob 556e85d3ce8b1904e70ab4b2cc3ee62e90192c72. Only the explicitly
rederived finite pin identity is used; its macroscopic results are not
an input.

## 4. Failure records and unresolved original-model input

The abandoned universal-current attempts did not produce a verified
arbitrary-graph inequality. In particular, no general inequality
\(F_x^4\le C D_w\), no current FKG claim, no arbitrary edge-deletion
comparison of normalized overlap, and no four-tensor quadratic-form
positivity is retained. The finite-core theorem avoids all of these
through a separately proved quartet comparison.

The successful periodic proof required three corrections to tempting
shortcuts:

* A marked component covering the whole cycle can omit an edge. It
  cannot be assigned the same two distinct boundary factors as a
  proper interval; CY17 uses the original deletion identity instead.
* The proper-interval collision sum is at most the lifted line sum.
  Multiple translated intersections are deliberately overcounted,
  with positivity and absolute convergence justifying that bound.
* The loop contribution to the fourth derivative has a minus sign.
  CY24 retains it exactly and pays it using the separate scalar
  GHS/Jensen lower bound, split by the actual product \(P\).

The original cubic-graph target remains the already explicit
\[
\sum_{A\cap B=\varnothing}\mu_w(A,B)(1-e^{-\Lambda(A,B)})
\le C\delta_w
\]
with a constant uniform at the original critical source scales. CY2
establishes this on the unicyclic class, while CY33 has a core-dependent
constant on general attached-core graphs. Repeating either cost across
the many cycles of a cubic box has no controlled uniform bound. No
critical scale input is asserted from a finite graph class alone.

## 5. Work and verification boundaries

Only the new cycle mathematical manuscript and this new author record
were written for the research task. No predecessor, other unit, shared
repository rule, or pending concurrent work was changed. Root handles
the natural batch submission and forum decisions. The current graph
calculations are analytic; only byte/hash metadata used uv-managed
Python. No old mathematical checker or simulation was rerun.

A first add-file patch was rejected because one content line lacked its
patch prefix. No file was created by that rejected patch; the successful
retry generated all prefixes mechanically. Before the final freeze,
three presentation/provenance clarifications were made: explicit
positive-path proof of \(\rho_\Gamma>0\), a defined pushforward source
\(\pi_*w\) replacing ambiguous inverse-map notation, and the identity of
the actually read local pinned-GHS source. They did not change the
theorems or their proofs.

