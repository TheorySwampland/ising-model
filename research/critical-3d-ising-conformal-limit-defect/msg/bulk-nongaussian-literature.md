# Bulk non-Gaussian literature interface

Research date: 2026-10-08. Scope: the exact critical nearest-neighbor free state in [the input](../input/problem.md), and the four-smooth-leg target in [the bridge](../work/bulk-bridge.md). The unit entry and inputs were read in full. This is a primary-source applicability audit, not a claim that a literature search proves nonexistence of a theorem.

No inspected result supplies a positive lower bound, uniform in mesh, for the normalized fourth cumulant with four macroscopically separated smooth legs in the prescribed three-dimensional state. There is nevertheless a useful recent lower bound beyond the sign of the Ursell function: the torus-integrated response estimate below. Its scope and the unresolved transfer are explicit.

## Exact normalization

Write \(G(x,y)=\langle\sigma_x\sigma_y\rangle_{\beta_c}^{\mathrm f}\). Choose four nonzero nonnegative \(C_c^\infty(\mathbb R^3)\) functions with pairwise disjoint supports and put

\[
w_{a,j}(x)=f_j(ax),\qquad
A_{a,ij}=\sum_{x,y}w_{a,i}(x)w_{a,j}(y)G(x,y).
\]

For a finite free volume, use its \(G\) in the following formulas. The random-current switching identity is

\[
-U_4(x_1,x_2,x_3,x_4)
=2G(x_1,x_2)G(x_3,x_4)
\mathbf P^{x_1x_2,x_3x_4}
 [x_1\leftrightarrow x_3\text{ in }n_1+n_2].
\tag{1}
\]

The two currents are independent, with the indicated source pairs; the event is connectivity in their union. The theorem does not say that just the two individual source clusters must directly intersect. Equation (1) is [Aizenman, Theorem 5.4, equation (5.13)](https://arxiv.org/pdf/2112.04248v3). Finite-volume identities pass to the thermodynamic cumulants; equivalently, define the infinite-state probability through this limit. No mesh-uniform claim follows from strict positivity at each fixed lattice configuration.

The following contraction is an immediate calculation, included to fix the precise missing estimate. Define the probability measure on source quadruples

\[
\pi_a(\boldsymbol x)=
\frac{\prod_{j=1}^4w_{a,j}(x_j)
G(x_1,x_2)G(x_3,x_4)}{A_{a,12}A_{a,34}},
\]

and let \(p_a(\boldsymbol x)\) denote the probability in (1). For any deterministic positive field multiplier \(b_a\), let \(M_{a,j}=b_a\sum_xw_{a,j}(x)\sigma_x\), and \(C_{a,ij}=\mathbb E[M_{a,i}M_{a,j}]=b_a^2A_{a,ij}\). Then

\[
\boxed{
-\kappa(M_{a,1},M_{a,2},M_{a,3},M_{a,4})
=2C_{a,12}C_{a,34}\,\mathbb E_{\pi_a}p_a.
}
\tag{2}
\]

Thus an averaged lower bound \(\liminf_{a\downarrow0}\mathbb E_{\pi_a}p_a>0\), together with positive limiting \(C_{a,12},C_{a,34}\), is sufficient. It is weaker than demanding a pointwise lower bound for every quadruple. Taking \(f_3=f_1\circ\theta\), \(f_4=f_2\circ\theta\), with the first two supports strictly in one half-space, gives the reflection-paired interface without fused microscopic legs. The multiplier cancels from the normalized interaction ratio, so (2) applies both to a variance normalization and to the target \(b_a=ca^{3-\Delta_\sigma}\). Under the target moment convergence, polarization then yields the required single-test non-Gaussian witness.

## Reflected-current lower bound

[Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/pdf/2404.05700v2), Theorems 1.2–1.3, concerns the infinite-volume nearest-neighbor Ising or \(\varphi^4\) model, \(d\ge3\), \(0<\beta\le\beta_c\). For \(N_0\le n\le L(\beta)\), reflection \(R_n\) in \(x_1=n\), and \(\Lambda_n=[-n,n]^d\cap\mathbb Z^d\),

\[
\beta\sum_{\substack{x,y\in\Lambda_n\\y\sim x}}
[G_\beta(0,x)-G_\beta(0,R_nx)]G_\beta(y,R_ny)\ge c_0.
\tag{3}
\]

For \(N_1\le n\le L(\beta)\), with \(\chi_r(\beta)=\sum_{x\in\Lambda_r}G_\beta(0,x)\),

\[
G_\beta(0,ne_1)\ge
\frac{c_1/\beta}{\chi_{4n}(\beta)+n^{d-2}\sum_{k=0}^{4n}(k+2)G_\beta(0,ke_1)}.
\tag{4}
\]

Here \(L(\beta_c)=\infty\). In \(d=3\), Theorem 1.5 gives \(\eta\le1/2\) if that exponent exists. Theorem 1.8 and Remark 1.9 give \(B_\infty=\infty\) and \(B_{16n}^2\ge c\log n\), where \(B_r=\sum_{x\in\Lambda_r}G(0,x)^2\). They do not establish a uniform \(G(0,x)\ge c|x|^{-3/2}\) bound. The reflected-current construction appears in Lemma 2.3.

Applicability judgment: (3) is a lower bound on a sum of products of propagators. It does not contain the collision factor \(p_a\) in (2). Bubble divergence alone cannot fill that gap: the same paper proves divergence in dimension four, where Gaussian scaling limits are proved by [Aizenman–Duminil-Copin](https://annals.math.princeton.edu/2021/194-1/p03). This is a logical comparison between two rigorous results, not a Gaussian counterexample to the three-dimensional target.

## Response lower bound on a torus

[Liu–Panis–Slade, arXiv:2405.17353v2](https://arxiv.org/pdf/2405.17353v2), Proposition 1.11, proves for nearest-neighbor Ising on \(T_r=(\mathbb Z/r\mathbb Z)^d\), every \(d\ge1,r\ge3,\beta>0\),

\[
I_r:=\sum_{x,y,z\in T_r}|U_4(0,x,y,z)|
\ge\frac1{128d^2}
\min\left\{\beta\chi_r^2\chi'_r,\frac{(\chi'_r)^2}{B_r}\right\},
\tag{5}
\]

where \(\chi_r=\sum_{x\in T_r}G_r(0,x)\), \(B_r=\sum_{x\in T_r}G_r(0,x)^2\), and the prime is \(\partial_\beta\). Proposition B.1 gives, for general translation-invariant ferromagnetic couplings and \(p\in[0,1]\),

\[
I_r\ge2p\beta\chi_r^2\chi'_r
-32p^2\beta^2|J|^2\chi_r^4B_r.
\tag{6}
\]

Theorem 1.4 obtains a positive uniform normalized lower bound only for \(d>4\), at \(\beta_* =\beta_c-c_4r^{-d/2}\). Appendix B, Lemma B.2, retains four external points before the sum, but has a response remainder requiring control. Its proof uses dilution and current-cluster deletion, not a monotonicity assumption for \(U_4\).

For clarity, direct counting gives the dimensionless torus interaction

\[
g_r=-\frac{\kappa_4(S_r)}{\operatorname{Var}(S_r)^2}
=\frac{I_r}{r^d\chi_r^2},\qquad
S_r=r^{-d}\sum_{x\in T_r}\sigma_x.
\]

The factor \(r^d\) is essential. In dimension three, (5) gives

\[
g_r\ge\frac1{1152}
\min\left\{\frac{\beta\chi'_r}{r^3},
\frac{(\chi'_r/\chi_r)^2}{r^3B_r}\right\}.
\tag{7}
\]

No supplied estimate keeps the right side of (7) away from zero at the three-dimensional critical point. Moreover, even a torus lower bound would still require a controlled comparison with the prescribed infinite free state. Summing over every site gives no lower bound restricted to four fixed separated supports: nonpositivity of \(U_4\) permits discarding terms for an upper bound on a restricted positive sum, not for the lower bound required here. These are independent missing steps. Equations (5)–(6) are therefore a real reusable estimate and a possible route for a new localized proof, but not a completed bridge.

## Current mixing and geometric scope

[Panis, arXiv:2406.15243v2](https://arxiv.org/pdf/2406.15243v2), Theorem 2.5, now proves the current mixing statement in every \(d\ge3\). Given \(s\ge1,\varepsilon>0\), and each fixed inner radius \(n\), there are \(N\ge n\) and \(\beta(\varepsilon)<\beta_c\) such that \(s\) currents, with up to \(s\) source pairs joining \(\Lambda_n\) to \(\Lambda_N^c\), have inner/outer mixing error at most \(\varepsilon\) for \(\beta\in[\beta(\varepsilon),\beta_c]\). Equations (2.9)–(2.10) also control sensitivity to moving distant sources. Section 5 supplies the nonquantitative three-dimensional argument using critical magnetization continuity. Theorem 3.1 constructs the associated incipient infinite-current measures.

This provides no scale-uniform control of \(N/n\) and no positive collision bound. Fixed-window weak convergence of conditioned currents is not convergence of the nonlocal collision event at a growing macroscopic scale. In particular, the source-insensitivity conclusion cannot be read as allowing four mutually separated endpoints to be fused before computing (2).

The exact positive intersection bound available in [Aizenman, §6.3, equation (6.7)](https://arxiv.org/pdf/2112.04248v3) is two-dimensional: opposite-vertex sourced currents for a symmetry-aligned square intersect with probability at least \(1/2\), at any temperature. The argument requires planar crossing. Reflection symmetry by itself does not force two paths to meet in three dimensions; paths can pass at distinct heights. This identifies the missing geometric ingredient for the reflection-paired choice above.

The title [Non-gaussianity of the critical 3d Ising model](https://arxiv.org/abs/1612.02436) refers to four-point functions extracted from numerical conformal-bootstrap data, not a construction theorem for this fixed lattice state. It supplies physical evidence but no additional rigorous lower bound usable in (2).

## Search and review

The search inspected the current primary versions above and [Panis's publication list](https://www.unige.ch/~panisr/research.html), including 2026 entries. The recent near-critical mass and random-walk papers concern \(d\ge4\) or models above their upper critical dimension; no three-dimensional four-smooth-leg conclusion was adopted from those titles. Panis's [effective-dimension triviality paper](https://arxiv.org/abs/2309.05797) concerns Gaussianity for reflection-positive interactions with effective dimension at least four, including some long-range models in low geometric dimension; that hypothesis does not include the nearest-neighbor critical three-dimensional target.

An independent source scan confirmed the scope of the Panis mixing theorem, the torus lower bound, and the two-dimensional crossing estimate. The contractions (2) and (7) are algebraic normalization checks, not new probabilistic estimates. No finite numerical test was rerun. No claim of historical novelty is made.

The next genuinely new estimate is a positive mesh-uniform lower bound for the weighted collision average in (2), or a localized version of the dilution lower bound that proves it while retaining the current-cluster response remainder. Current mixing, reflected propagator bounds, and bubble divergence are useful inputs but do not already contain that conclusion.

## Finite-graph applicability addendum

Follow-up inspection for the team's localized proof confirmed that torus translation invariance is not used in the cluster-deletion argument through LPS (B.19)–(B.21), nor in the pointwise diagram steps (B.34)–(B.35). It enters when external vertices are summed after (B.35). Thus the proof before that summation can be carried on a connected finite ferromagnetic graph with zero field and free boundary, including a finite set of bonds chosen for dilution. Keeping the dilution window finite also avoids needing an infinite product of coupling derivatives.

The coefficient audit is: the six-spin truncated upper bound (B.34) has coefficient \(2\) multiplying the sum over both endpoint choices on each bond and the exchange of the two external vertices; the two-port current-visitation bound (B.35) has coefficient \(1\) before its analogous sum and external exchange; integration of \(\theta\) contributes \(1/2\). Equal bonds must be removed before replacing the dilution indicator by \(p^2\): for a binary bond \(E\),

\[
\kappa(X,E,E)=-2\langle E\rangle\operatorname{Cov}(X,E)\le0
\]

when \(X\) is a spin pair in the ferromagnet.

For source provenance, the visitation bound follows from [Aizenman–Duminil-Copin, Proposition A.3, equations (A.10)–(A.11)](https://arxiv.org/pdf/1912.07973v4). That proof explicitly starts in finite volume and uses switching and Griffiths inequalities; no dimensional or translation hypothesis is used there. The six-spin upper bound should be cited directly as LPS (B.34). LPS's footnote explains that [Aizenman–Fernández, Proposition 5.2](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf) was formulated with one external endpoint a ghost vertex and needs adaptation for the displayed free-endpoint form; it is not literally the same statement. This addendum checks the source interface and coefficients, leaving the team's new weighted contraction to its own proof.

## Single-bond corollary audit

The proposed sharpened corollary passes the following independent algebra audit. Work first in a connected finite free ferromagnetic graph, at zero field. Let \(e=\{u,v\}\) have dimensionless coupling \(\kappa_e>0\), set \(E=\sigma_u\sigma_v\), \(t=\tanh\kappa_e\), \(g=\langle E\rangle\), and take four nonnegative deterministic finitely supported weights with pairwise disjoint supports. Incorporate every field-normalization factor into these weights:

\[
M_j=\sum_xw_j(x)\sigma_x,\quad
F_j(z)=\langle M_j\sigma_z\rangle,\quad
C_{34}=\langle M_3M_4\rangle,\quad
D=-\kappa(M_1,M_2,M_3,M_4).
\]

Write \(\Delta_{\rm del}C_{34}=C_{34}-C_{34}^{\rm del}\) for deletion of \(e\), and \(\Delta_{\rm flip}C_{34}=C_{34}-C_{34}^{\rm flip}\) for reversal of its coupling. Both differences use the same weights and normalization as the baseline.

For the double current with sources \(xy,\varnothing\), let \(\mathcal C_{xy}\) be the cluster containing \(x\). Define

\[
H_{12}(e)=\sum_{x,y}w_1(x)w_2(y)G(x,y)
\mathbf P^{xy,\varnothing}[\mathcal C_{xy}\cap\{u,v\}\ne\varnothing].
\]

In LPS (B.19), choose the dilution set to be just \(\{e\}\). For each current realization, the partially deleted graph is the original graph when neither endpoint is in \(\mathcal C_{xy}\), and is exactly the graph with \(e\) deleted otherwise. Thus the covariance difference in that formula factors into the current indicator times the deterministic one-edge deletion response. Nonnegative contraction of the four external weights gives

\[
D\ge2H_{12}(e)\Delta_{\rm del}C_{34}.
\tag{8}
\]

There is no residual current-dependent coupling in the deletion response. The singleton visitation identity gives

\[
\sum_{x,y}w_1(x)w_2(y)G(x,y)
\mathbf P^{xy,\varnothing}[z\in\mathcal C_{xy}]
=F_1(z)F_2(z).
\]

An event containing either singleton has probability at least half their sum, hence

\[
2H_{12}(e)\ge F_1(u)F_2(u)+F_1(v)F_2(v).
\tag{9}
\]

The exact binary identity for any observable \(X\) is

\[
\langle X\rangle_\lambda-\langle X\rangle
=\frac{\tanh\lambda}{1+\tanh\lambda\,g}
\operatorname{Cov}(X,E).
\]

Setting \(\lambda=-\kappa_e\) and \(\lambda=-2\kappa_e\), and writing \(R_{34,e}=\operatorname{Cov}(M_3M_4,E)\ge0\), proves

\[
\Delta_{\rm del}C_{34}
=\frac{t}{1-tg}R_{34,e},\qquad
\Delta_{\rm flip}C_{34}
=\frac{2t}{1+t^2-2tg}R_{34,e}.
\tag{10}
\]

Consequently

\[
\boxed{
D\ge\gamma_e\,[F_1(u)F_2(u)+F_1(v)F_2(v)]
\Delta_{\rm flip}C_{34},\qquad
\gamma_e=\frac{1+t^2-2tg}{2(1-tg)}.
}
\tag{11}
\]

Griffiths monotonicity from the isolated positive edge gives \(t\le g\le1\). The derivative of \(\gamma_e\) in \(g\) is \(-t(1-t^2)/(2(1-tg)^2)\), so

\[
\frac{1-t}{2}\le\gamma_e\le\frac12.
\]

Every denominator is positive for finite \(\kappa_e\). No Griffiths inequality is applied in the flipped, possibly frustrated state: the sign of its response follows from (10) and the baseline ferromagnetic covariance. In particular, a literal flip does not need to be replaced by an infinitesimal perturbation.

For the unit's actual critical state, hold the mesh and weights fixed and send the free box to infinity. All baseline quantities in (9)–(11) are finite combinations of local spin moments. The modified quantities converge by the exact bounded one-bond reweighting, or by the established signed critical uniqueness. Thus (11) passes directly to the prescribed infinite-volume state; no limiting nonlocal current event is needed. This order of limits precedes the mesh limit. The four field multipliers occur homogeneously once each on both sides.

There is a useful quantitative limit on this witness. For \(w_{a,j}(x)=ca^{3-\Delta}f_j(ax)\), \(f_j\in C_c^\infty\), \(f_j\ge0\), and \(\Delta<1\), the unit's infrared bound gives uniformly in the lattice vertex \(z\)

\[
F_{a,j}(z)\le C_j a^{1-\Delta}.
\]

Indeed, the lattice sum of \((1+|x-z|)^{-1}\) over a support of diameter \(O(a^{-1})\) is \(O(a^{-2})\), uniformly in \(z\). The baseline Lebowitz inequality yields

\[
0\le R_{34,e}\le F_3(u)F_4(v)+F_3(v)F_4(u).
\]

For \(\kappa_e=\beta_c\), the entire right side of (11) is therefore \(O(a^{4-4\Delta})\to0\), uniformly even for a moving microscopic bond \(e=e(a)\). This is an upper bound on the lower-bound witness, not an upper bound on \(D\). The corollary preserves four smooth legs exactly, but one microscopic flip alone cannot provide the nonvanishing continuum amplitude; a growing window or another collective estimate remains necessary.
