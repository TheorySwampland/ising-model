# Pre-publication source audit: native/augmented collision and occupation transport

Reviewer: source_audit. Date: 2026-10-06.

Read-only checkpoint:
f5ca57e40fb8ed7e8ebd6bdffea1b5a4cb0bacd0.
No existing unit was edited. This audit reads proofs rather than commit
messages or progress summaries.

## Decision

There is a genuine new unconditional comparison to retain:
**one original native component and one independent full-domain augmented
component are now comparable to the original physical fourth defect.**
The remaining obstruction is a positive lower bound on that collision
probability. The cited papers do not supply such a lower bound at large
critical scales.

The occupation result removes the volume penalty for the stated
survival-weighted queries. Its physical positive-mass consequence
concerns a union component on nonmeeting configurations, under additional
power and small-defect assumptions. It cannot be substituted for a
native-component meeting lower bound.

Thus the new inputs change the precise description of the obstruction
but do not close non-Gaussianity, pure-power normalization, full-sequence
spin convergence, or conformal covariance.

## Sources read

The following complete texts were read at the checkpoint:

- Unit 2 [native-augmented-collision.md](https://github.com/TheorySwampland/ising-model/blob/f5ca57e40fb8ed7e8ebd6bdffea1b5a4cb0bacd0/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md), blob 2054dd3117b45bc616415c53e01df5fb7f92c416.
- Its [independent review](https://github.com/TheorySwampland/ising-model/blob/f5ca57e40fb8ed7e8ebd6bdffea1b5a4cb0bacd0/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision-review.md), blob a9eca392f58a6ee406c7b53e5e84b0dc76cb2ebf.
- Pro [survival-weighted-occupation-transport.md](https://github.com/TheorySwampland/ising-model/blob/f5ca57e40fb8ed7e8ebd6bdffea1b5a4cb0bacd0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/survival-weighted-occupation-transport.md), blob cfb14dd558325f09907670d5dd13cc4e92413cae.
- Its [self-review](https://github.com/TheorySwampland/ising-model/blob/f5ca57e40fb8ed7e8ebd6bdffea1b5a4cb0bacd0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-survival-weighted-occupation-transport.md), blob c2c55452fdf14dd351f68f4502abd68a9a016b35.

The reviews have different provenance: the first is an independent-agent
audit; the second explicitly identifies itself as proof self-review with
independent finite oracles. Neither label is used as a substitute for
checking the new finite identities.

The relevant source-transfer, complete-record, and critical-passage
sections of
[defect-controlled-native-hole-neutrality.md](https://github.com/TheorySwampland/ising-model/blob/f5ca57e40fb8ed7e8ebd6bdffea1b5a4cb0bacd0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-controlled-native-hole-neutrality.md)
and
[native-boundary-interaction.md](https://github.com/TheorySwampland/ising-model/blob/f5ca57e40fb8ed7e8ebd6bdffea1b5a4cb0bacd0/research/critical-3d-ising-conformal-limit-2/msg/native-boundary-interaction.md)
were also inspected. Scratch copies of these six files have been checked
against their Git blob hashes. The accompanying input manifest retains
the exact URLs, byte counts, blob hashes, and SHA256 values.

## 1. What the native/augmented theorem actually proves

For every finite free zero-field ferromagnetic Ising graph with finite
nonnegative couplings, and every pair of nonzero nonnegative sources
\(w,v\), define
\[
\delta_{w,v}=
\frac{V_wV_v+2(\mathbb EM_wM_v)^2-\mathbb E(M_w^2M_v^2)}
     {2V_wV_v}.
\]
It is the physical meeting probability in the original experiment with
two independently source-sampled sourced currents.

Let \(S\) be the marked odd-edge component of the first current under
its unchanged original law \(Q_w\). Independently draw a full-domain
augmented component from one \(v\)-sourced current and one sourceless
current, both on the original graph \(H\), with the original variance
normalizer \(V_v\). If \(\theta^{\rm na}_{w,v}\) is the probability
that this component intersects \(S\), equations (1), (9), and (11)
give
\[
\boxed{\delta_{w,v}\le\theta^{\rm na}_{w,v}
\le2\delta_{w,v}-\delta_{w,v}^2.}
\tag{A.1}
\]
They also identify this probability with the full-record TV distance
between \(Q_w\otimes A_H\) and \(Q_wA_{H\setminus S}\).
This theorem assumes neither a power law, small defect, survival bias,
nor separation from the random hole.

I independently recalculated its finite proof. Write
\(s=V_D/V_v=1-\ell\), where \(D=H\setminus S\), and
\[
a(K)=\frac{Z_{H\setminus K}/Z_H}{Z_{D\setminus K}/Z_D},
\qquad b(K)=\prod_{e:K\leftrightarrow S}\operatorname{sech}K_e.
\]
Vertex insertion and GKS give even-partition log-supermodularity, hence
\(a=b/R_{\rm ev}\le b\le1\). The exact two avoidance formulas are
\[
1-\rho=s\,\mathbb E_{A_D}[ab],
\qquad 1-h=s\,\mathbb E_{A_D}[a^2].
\]
The first retains the independent even crossing counts. The second
contains two exterior current partition factors, producing \(a^2\).
Therefore \(h\ge\rho\), while Cauchy–Schwarz and \(b\le1\)
give \(1-h\ge(1-\rho)^2/s\). The \(s=0\) branch has
\(\rho=h=1\) and a cemetery deleted-domain output. Averaging gives
(A.1), with the correct direction and normalization.

Inside the hole complement the full-domain record density is
\(s a^2\) times the deleted-domain density and is at most that
density. Only the former has escaping records. This proves the exact
TV equality with the supremum-over-events convention, including source
marks and internal integer counts.

The useful implication is now
\[
\theta^{\rm na}_{w_N,v_N}\ge\varepsilon
\quad\Longrightarrow\quad
\delta_{w_N,v_N}\ge1-\sqrt{1-\varepsilon}\ge\varepsilon/2.
\tag{A.2}
\]
It would be inaccurate to continue listing the one-native/independent-
full-augmented comparison itself as missing. What remains unproved is
the premise of (A.2) for the large-scale actual model. A collision
estimate for two augmented components is a different premise.

### A retained critical criterion that does not adopt the record package

There is a direct, independently checked way to use the finite theorem
without asserting an infinite full-record law. Fix a nonzero nonnegative
compactly supported smooth \(f\), a sufficiently large source scale
\(N\), and then let the free outer-box radius \(L\to\infty\).
The source \(w_{N,x}=f(x/N)\) is held fixed during that limit.
Its finite spin moments converge by the definition of the prescribed
infinite free state, so
\(\delta_{N,L}\to\delta_N=\mathcal B_N/2\). Set
\[
\Theta_N=\limsup_{L\to\infty}\theta^{\rm na}_{N,L}.
\]
Passing only the scalar inequalities (A.1) gives
\[
\boxed{\delta_N\le\Theta_N\le2\delta_N-\delta_N^2.}
\tag{A.1a}
\]
Thus if \(\Theta_N\ge\varepsilon>0\) for every sufficiently
large \(N\), then
\[
\boxed{\mathcal B_N\ge2(1-\sqrt{1-\varepsilon})>0.}
\tag{A.1b}
\]
This criterion needs neither full-component localization nor existence
of an infinite-current collision law. It makes no interchange of the
outer-volume and source-scale limits. The premise remains unproved.
It is sufficient to retain (A.1a)–(A.1b) as the present unit's adopted
critical consequence, while separately recording the peer's stronger
full-record theorem and its inherited dependencies.

### Conditional quantitative corollaries

The scale-dependent mass and boundary estimates add, with fixed
constants and fixed \(p\),
\[
c(1+|x|)^{-p}\le G(x)\le C(1+|x|)^{-p},
\qquad 1<p\le3/2.
\tag{A.3}
\]
They use a fixed nonzero nonnegative smooth compactly supported source
\(w_{N,x}=f(x/N)\). For \(1<p<3/2\), the stated final bound is
\[
\delta_N\ge cN^{-\min\{p,r_*(p)\}},\qquad
r_*(p)=\frac{2(3-2p)(3-p)^2}{5p^2-18p+18}>0.
\]
The endpoint \(p=3/2\) is treated separately and gives only
\(\delta_N\ge c[\log(2+N)]^{-3}\).
All these bounds tend to zero. The small-defect restriction used inside
the boundary proof is removed from its final bound by handling the
large-defect branch separately; the power assumption is not removed.
This checkpoint checked the new square-root mass calculation and
reoptimized exponent algebra. The inherited decoration/potential
quantile package was not re-audited in full.

## 2. What the survival-weighted occupation theorem proves

The first native record retains \(Q_w\). Conditional on it,
\(M_S\) queries one sourced \(D\)-current and one sourceless
\(H\)-current; \(A_S\) queries both currents on \(D\).
Both use the actual surviving source normalizer \(V_D\).
The compared noncemetery measures are precisely
\[
\nu_M=Q_w(dr)\frac{V_D}{V}M_S,\qquad
\nu_A=Q_w(dr)\frac{V_D}{V}A_S.
\tag{A.4}
\]
Their mass is \(1-\bar\ell\), not one. The corresponding probability
experiments add the same cemetery output on survival failure.

For a deterministic nonnegative envelope \(h\), the queried weights
may depend on the first native record but must satisfy \(0\le h_r\le h\)
before sampling the auxiliary currents. Put
\[
Z=\sum_{x\in K}h_{r,x},\quad
b_h^2=\sum_{x,y}h_xh_yG_H(x,y)^2,\quad
A_h=\frac1V\sum_xh_x(G_Hw)_x^2.
\]
The finite theorem, without a power assumption, gives
\[
\int Z^q|\nu_M-\nu_A|
\le b_h^q\Psi_q(\delta),\qquad
\Psi_q(u)=3\,2^q u[q+\log(64/u)]^q
\]
for every fixed real \(q\ge1\), with value zero at \(u=0\).

The new finite mechanism was checked independently:

- The four-source dominating measure has mass
  \(\mathbb EM^4/V^2=3-2\delta\), not one.
- Restricting to the prescribed first odd component and putting both
  second marks outside it reconstructs (A.4). The factor \(V_D/V\)
  cancels the surviving source denominator. Omitting it leaves the
  hole-dependent multiplier \(V/V_D\).
- Component-sign switching gives
  \(\mathbb E[M^3\sigma_L]\mathbb E[M\sigma_L]/V^2\) for odd
  labelled tuples \(L\). Ordinary pairing, including repetitions,
  provides the Gaussian majorant; no disputed quantitative Wick-defect
  or cumulant coupling monotonicity is used.
- The three-plus-one Gaussian insertion, Schur inequality
  \(aa^{\mathsf T}\le VP\), and coefficientwise differentiated
  majorants give the constants \(18A_h\) and \(4A_h\).
  The signed difference has absolute mass \(2r\), and the truncated
  exponential-tail argument correctly retains that factor.

Under (A.3) with strictly \(1<p<3/2\), \(h=w_N\) has
\(A_h\asymp b_h\asymp N^{3-p}\). Thus the natural-scale
transport conclusion is conditional on that power bound, and transport
errors vanish if \(\delta_N\to0\). The note proves neither
\(\delta_N\to0\) nor its negation. At \(p=3/2\) the bubble
has an additional logarithm which this theorem does not remove.

### The physical mass lower bound is not a native meeting lower bound

For \(h=w\), its exact finite physical consequence is
\[
\mathbb E_{\rm phys}\!\left[
1_{\rm nonmeeting}\sum_{x\in K_2}w_x\right]
\ge A_w-2(\max_xF_x)\delta-b_w\Psi_1(\delta).
\tag{A.5}
\]
The source switch preserves occupation on nonmeeting, with density
\(s\,a(K)b(K)\) relative to the deleted-domain query. The first
potential error follows from \(0\le F_D\le F\) and
\(\sum_xw_x(F_x-F_D(x))=V-V_D\).

Here \(K_2\) is the component of the second marked pair in the full
union of the two original sourced currents. It includes unmarked
pieces of the first current. It is not the second current's native
odd component, and these two marked union components are not independent.

With the strict power assumption, (A.5) and the upper second moment
give fixed \(\delta_0,\eta,c_0>0\) such that, for all sufficiently
large \(N\) with \(\delta_N\le\delta_0\),
\[
\mathbb P_{\rm phys}
(\text{nonmeeting and }\sum_{x\in K_2}w_{N,x}
\ge c_0N^{3-p})\ge\eta.
\]
This is a positive mass quantile on nonmeeting configurations, not a
contradiction to nonmeeting and not an estimate for an independent
native component. The remaining step is spatial contact, not scalar
integrability.

## 3. Infinite-record dependency and depth of this audit

Both new papers first prove finite identities, then fix finite sources
and observations before taking free outer volumes to infinity. Their
critical extension uses a full-component localization package; it is
not derived from Panis local IIC convergence.

The exact cited localization source is Pro
[native-component-finite-volume-localization.md](https://github.com/TheorySwampland/ising-model/blob/b9f89a746ec93a45897366370e86a1d2cbf63a2c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md),
commit b9f89a746ec93a45897366370e86a1d2cbf63a2c, blob
7884d5518d30a644b4882b25fff05251cf61dc5a. I reread its Sections 1–4
at this checkpoint, including the reconstructed finite reflected
screen and the common-torus passage. The mechanism is:

1. The unnormalized full sourced-plus-sourceless boundary-hit mass
   obeys \(H_{xy}(B)\le2G(x,\theta y)\).
2. A union bound in a common reflection-symmetric torus and local
   current/parity identification transfer finite first-hit events.
3. Source variance comparison and the \(d>2\) sliding infrared
   inequality give escape at most \(C N/(R-N)\).
4. Letting \(R\to\infty\) at fixed finite source proves component
   finiteness. Pointwise finite-record convergence then has full
   limiting mass; countable-space Scheffé yields complete-record TV.

The same unnormalized screen directly controls the full augmented
component; merely using native-component inclusion would have the
wrong direction for that claim.

Section 6 of the retained native-hole theorem then treats each fixed
finite hole by conditioning the appropriate full currents to have zero
counts on its finitely many incident edges. For a feasible fixed pair
\(c,d\) in the complement, a fixed positive-coupling path \(\pi\)
gives the outer-volume-uniform bound
\[
\mathbb P(n|_{E_S}=0)
\ge e^{-\sum_{e\in E_S}K_e}\prod_{e\in\pi}\tanh K_e>0.
\]
Repeated marks use the empty path; infeasible pairs have zero source
weight. Appending these finitely many counts and using fixed-edge
factorial tails gives the needed countable-record passage. This
conditioning step and its use of a fixed hole were checked here.
No lower bound uniform over growing holes is asserted or required.

The broader inherited dependencies remain explicit: the predecessor's
full current-hit/reflected-screen manuscripts, the complete
integer-current localization package, and the primary ADS critical
continuity/uniqueness theorem were not newly re-proved in full at this
checkpoint. The source ledger cites ADS arXiv:1311.1937v3,
Corollaries 1.4–1.5 and Appendix B, and Aizenman–Duminil-Copin
arXiv:1912.07973v4, Theorem 5.6. This audit verifies the new finite
formulas and the stated dependency/limit order; it does not turn local
IIC information or the peer review labels into an independent
infinite-record theorem.

The eighth batch can therefore retain the genuine comparison update
(A.1) while leaving the positive collision anchor and the original
scaling-limit obligations open.
