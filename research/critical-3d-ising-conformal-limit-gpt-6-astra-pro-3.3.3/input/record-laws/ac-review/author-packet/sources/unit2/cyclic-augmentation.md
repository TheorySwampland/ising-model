# Cyclic augmentation: a source-leaf test and the remaining comparison

Date: 2026-10-06. Workspace baseline: `d79e2cff9cd00ad4a274965abd2adac4381547c0`. This bounded investigation tests the graph-uniform comparison between augmented current collision and the physical fourth defect, with both endpoint pairs averaged using the same nonnegative source. No universal comparison on cyclic graphs, and no family with unbounded integrated ratio, was obtained.

The concrete calculation below tests a possible counterexample mechanism: hide an arbitrary cyclic core behind many weak source-bearing leaves, so the observed source becomes nearly Gaussian while augmented clusters might still collide inside the core. The exact projection formula shows how both quantities transform. A repeated-label fourth-cumulant bound controls the additional leaf correction, excluding arbitrarily large amplification by one such layer. This does not control arbitrary overlapping cycles or arbitrarily many layers.

## Original comparison and inherited boundary

On a finite free zero-field pair ferromagnet H, with finite nonnegative couplings, let `w>=0` be nonzero and write

\[
M_w=\sum_iw_i\sigma_i,\quad v=\mathbb E M_w^2,\quad
D_w=-\kappa_4(M_w),\quad \delta_w=\frac{D_w}{2v^2}.
\]

The law `Q_w` chooses ordered endpoints with probabilities `w_iw_jG_H(i,j)/v`, including repetitions, samples a sourced current and an independent sourceless current, and keeps their full union component containing the marked endpoint. For two independent samples set

\[
A_w=P_{Q_w\otimes Q_w}(C_1\cap C_2\ne\varnothing).
\]

This is the four-current augmented experiment. The physical defect uses two sourced currents. The inherited finite identities give `delta_w<=A_w` and, for

\[
\ell(S)=1-\frac{v_{H\setminus S}}v,\qquad
W(S)=Z_0(S)^2,
\]

\[
\delta_w=\mathbb E_{Q_w}\ell(C),\qquad
A_w-\delta_w
 =\mathbb E_{Q_w\otimes Q_w}
 [\mathbf1_{C_1\cap C_2=\varnothing}(R(C_1,C_2)-1)],
\tag{1}
\]

where the free induced graphs retain the original couplings and restricted source, and

\[
R(S,T)=\frac{W(V(H))W(V(H)\setminus(S\cup T))}
 {W(V(H)\setminus S)W(V(H)\setminus T)}\ge1
\quad(S\cap T=\varnothing).
\]

The desired factor two is precisely a bound on this positive correction by `delta_w`. The [inherited source-average note](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-averaged-current-transfer.md), equations (10) and (18), already proves the stronger `A_w<=(1+t_max)delta_w` on forests. Its last file commit is `0aef7d5e6503d657226a0f5982879bf8d7becd4e`. The [collective-loop note](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/collective-loop-compensation.md) disproves that sharper coefficient on complete graphs, including a Curie–Weiss family with vanishing individual bonds. It does not disprove factor two. Both notes were read in full before this test; the forest theorem is inherited, not a new result here.

## Exact transformation under source-bearing leaves

Let the core H carry integer source weights `k_i>=0`, not all zero. Hidden zero-source core vertices remain present. Define

\[
n=\sum_i k_i,\quad Y=\sum_i k_i\sigma_i,\quad
U=\mathbb E_HY^2,\quad D=-\kappa_{4,H}(Y),\quad
F_i=\sum_jG_H(i,j)k_j,
\]

and let `delta=D/(2U^2)` and A denote the core source quantities. At every core vertex i attach `k_i` distinct leaves, each by one edge with `t=tanh K in [0,1)`. Put unit source weight on every leaf and zero source weight on every core vertex in the enlarged graph. Thus the same leaf source is used in both endpoint pairs.

Write

\[
r=t^2,\quad V=n(1-r)+rU,\quad
\eta=\frac{rU}{V},\qquad
X=\sum_i k_i(F_i-1)^2.
\tag{2}
\]

At zero external field, summing out the leaf spins multiplies the core partition function by a constant. Hence the core Gibbs marginal, and all core quantities just defined, remain exactly the original ones.

**Proposition 1.** The enlarged leaf-source model satisfies

\[
\boxed{
D_{\mathrm L}=r^2D+2(1-r)[n(1-3r)+4rU],
\qquad
\delta_{\mathrm L}
 =\eta^2\delta+
 \frac{(1-r)[n(1-3r)+4rU]}{V^2}.
}
\tag{3}
\]

Its augmentation correction is exactly

\[
\boxed{
A_{\mathrm L}-\delta_{\mathrm L}
 =\eta^2(A-\delta)
   +\frac{2r^2(1-r)}{V^2}X.
}
\tag{4}
\]

For `t>0`, its marked augmented component reaches the core with probability eta. Conditional on reaching it, the projected core component has precisely the original core law `Q_k`. Every component not reaching the core is a singleton leaf, with probability `(1-r)/V` for each specified leaf.

### Spin calculation

Conditional on the core spins, distinct leaf spins are independent, and a leaf attached to i has mean `t sigma_i`. For the sum M of the n leaf spins,

\[
\mathbb E[e^{hM}\mid\sigma]
 =c(h)^n e^{g(h)Y},
\quad c(h)=\sqrt{1+(1-r)\sinh^2h},
\quad g(h)=\operatorname{arctanh}(t\tanh h).
\]

The expansions

\[
g(h)=th-\frac{t(1-r)}3h^3+O(h^5),\qquad
\log c(h)=\frac{1-r}{2}h^2
 -\frac{(1-r)(1-3r)}{12}h^4+O(h^6)
\]

give `E M^2=V` and (3) after averaging over Y. These are finite analytic identities. Moreover `U>=n`, since the n formal unit source labels have unit diagonal correlations and nonnegative off-diagonal correlations. Therefore

\[
(1-r)[n(1-3r)+4rU]\ge n(1-r)(1+r)\ge0,
\qquad \delta_{\mathrm L}\ge\eta^2\delta.
\tag{5}
\]

### Current projection and collision calculation

If two distinct source leaves are attached to core vertices i,j, their correlation is `rG_H(i,j)`, and each source-bearing leaf edge has odd current in the sourced copy. Both leaf edges are therefore open in the union. The restricted core current pair has sources `i triangle j` and the empty set. This includes distinct leaves with the same parent, where both core sources cancel but their mark remains.

For a repeated source leaf, its endpoint-pair weight is `1/V`. Both currents have even multiplicity on its leaf edge. Their union opens that edge with probability `1-sech^2 K=r`. Conditional on opening, the core pair is sourceless with the parent marked. Conditional parity factors on these bridge edges separate from the original core current weights.

Thus all ordered leaf endpoint pairs project to raw weights `r k_i k_jG_H(i,j)/V`, including `i=j`: the `k_i(k_i-1)` distinct pairs and `k_i` repeated pairs contribute exactly `r k_i^2/V`. Their total is eta. Dividing by eta gives `Q_k`, with its original source weights and normalizer. A repeated leaf whose bridge stays closed gives the singleton mass

\[
s=\frac{1-r}{V}.
\]

For a leaf a with parent i, its leaf-source potential is

\[
\mathbb E[M\sigma_a]=1-r+rF_i.
\]

The exact augmented one-visit identity therefore gives

\[
p_a:=Q_{\mathrm L}(a\in C)=\frac{(1-r+rF_i)^2}{V}.
\]

Two components that both reach the core intersect if and only if their core projections intersect. A shared leaf would force both components to contain that leaf's single parent, so it creates no extra collision when the projected components are disjoint. The both-reaching contribution is consequently `eta^2 A`. If exactly one component is the singleton a, the contribution is `2s(p_a-s)`; if both equal that singleton, the contribution is `s^2`. Hence

\[
A_{\mathrm L}=\eta^2 A+2s\sum_a p_a-ns^2.
\tag{6}
\]

Use `sum_i k_iF_i=U` to expand (6), then subtract (3). The remaining term is exactly `2r^2(1-r)sum_i k_i(F_i-1)^2/V^2`, proving (4). For `t=0`, no conditioning on core entry is used: the n source leaves are independent, `Q_L` is uniform on singleton leaves, and `A_L=delta_L=1/n`. Equations (2)–(6) have the same continuous interpretation there.

## The additional correction cannot grow arbitrarily in one layer

**Proposition 2.** For the integer source on the arbitrary ferromagnetic core,

\[
\boxed{D\ge12X+2U.}
\tag{7}
\]

**Proof.** Replace each weight `k_i` by `k_i` distinguishable formal unit source labels at vertex i. There are n labels. Write `H_ab` for the spin correlation of the physical vertices of labels a,b; distinct labels may occupy the same vertex. Then `H_aa=1`, `0<=H_ab<=1`, `U=sum_ab H_ab`, and `X=sum_a(sum_{b!=a}H_ab)^2`.

Expand D over all ordered quadruples of formal labels. Every summand `-u_4` is nonnegative by the finite zero-field four-spin inequality. Retain only quadruples in which a formal label repeats. The multiplicity types `4`, `3+1`, `2+2`, and `2+1+1` give respectively

\[
D_{\mathrm{rep}}
=2n+8\sum_{a\ne b}H_{ab}
 +6\sum_{a\ne b}H_{ab}^2
 +12\sum_a\sum_{\substack{b\ne c\\b,c\ne a}}H_{ab}H_{ac}.
\]

These formulas follow directly from `sigma_i^2=1`; coincident physical locations do not invalidate any formal-label count. If `T=sum_{a!=b}H_ab^2`, the last display is

\[
D_{\mathrm{rep}}=12X+8U-6n-6T.
\]

Since `T<=sum_{a!=b}H_ab=U-n`, this is at least `12X+2U`. Discarded distinct-label terms are nonnegative, proving (7). ∎

Equations (4) and (7) now give

\[
\boxed{
0\le A_{\mathrm L}-\delta_{\mathrm L}
 \le\eta^2(A-\delta)
   +\frac{1-r}{3}\eta^2\delta.
}
\tag{8}
\]

For `t>0`, use (5), `A>=delta`, and `delta>0` to conclude

\[
\boxed{
\frac{A_{\mathrm L}}{\delta_{\mathrm L}}
 \le\frac A\delta+\frac{1-r}{3}.
}
\tag{9}
\]

The `t=0` case satisfies this separately. Thus a family of cores with bounded augmentation ratio cannot acquire an unbounded ratio by one arbitrarily large layer of these source-bearing leaves. This is an exclusion of the proposed amplification mechanism. It does not prove preservation of factor two, and it does not give a uniform estimate through an unbounded number of layers.

## Why the remaining correction needs averaging

A pointwise replacement for the missing averaged estimate is false even on a cyclic graph with uniform source and a fixed coupling. Let H be the complete graph on N vertices, every coupling equal to one, and every source weight equal to one. Let `v_N` be its source variance and choose `S={u}`. Exchangeability and the augmented one-visit formula give

\[
Q_w(C\cap S\ne\varnothing)=\frac{v_N}{N^2},\qquad
\ell(S)=1-\frac{v_{N-1}}{v_N},
\tag{10}
\]

where the induced `(N-1)`-vertex graph still has coupling one. Every nonconstant spin configuration has at least `N-1` disagreeing edges, so its weight relative to a constant configuration is at most `e^{-2(N-1)}`. Summing over at most `2^N` configurations shows `v_N=N^2(1+O(e^{-cN}))` for some `c>0`. Therefore the hit probability in (10) tends to one, whereas `ell(S)` is asymptotic to `2/N`. This S is admissible under `Q_w`: its singleton component mass is `W(H\u)/(W(H)v_N)>0`. Thus no graph-uniform pointwise inequality `hit_Q(S)<=C ell(S)` can prove the desired averaged comparison, even when restricted to possible first-cluster values. Here `delta_w->1`, so this is not an integrated-ratio counterexample.

The independently reviewed [four-current switch obstruction](four-current-switch.md) rules out fixed-total allocation comparisons and, with [its review's integrated calculation](four-current-switch-review.md), coefficientwise compensation within one four-distinct-source boundary sector. The [native vacancy note](native-capacity.md), equation (4a), gives the distinct square obstruction to a positive mixed-deletion integrand. Interpreting twice that mixed variance as the source-field second derivative of `log R` also rules out an automatic convexity argument; this is the same square calculation, not an independent new result.

## Provenance, review, and remaining task

The [inherited articulation theorem](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/articulation-current-transfer.md) already supplies a general one-vertex composition rule. The leaf calculation here is an explicit specialization used to assess a counterexample mechanism, not a new general composition principle. The source is on the attached leaves, unlike the zero-source appendage statement in the inherited [serial-refinement note](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/serial-refinement-current-contact.md). The repeated-label estimate (7) is proved directly, without coupling monotonicity of a fourth cumulant. The classical finite switching, one-visit, and four-spin sign inputs are those recorded in the inherited source-average note and Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section 3 and Appendix A.

The leaf identities were independently derived in a counterexample branch and checked algebraically by the native-geometry coordinator; the root coordinator separately reconstructed the repeated-label bound and read the complete note. The [fresh independent review](../../../../../../../critical-3d-ising-conformal-limit-2/msg/cyclic-augmentation-review.md) checked the current projection, singleton collision count, moment expansion, repeated-label estimate, ratio bound, zero-coupling endpoint, and complete-graph pointwise obstruction; no mathematical gap was found. No finite-graph scan, simulation, or asymptotic numerical extrapolation supports these conclusions.

The live mathematical question remains a uniform comparison of the fully averaged correction in (1) with the original physical defect on general cyclic graphs, or a rigorously constructed family disproving it. Neither the factor-two conjecture nor any larger graph-uniform factor is established here. The exact nearest-neighbor critical lattice, its positive limiting fourth defect, and the remaining scaling and conformal requirements are unresolved.
