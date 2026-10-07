# Actual even bond vectors: inverse spectral primitives and a finite-source certificate

Date: 2026-10-07, Ising 3.3.3 native-reflection investigator. The complete [non-author review](review-even-sector-spectral-certificate.md) approves ES1–ES40 within their separate actual, conditional and finite-model scopes. Adoption changes only this status paragraph, the Unit 2 display label and companion-file links. The approximation premise ES25/ES30 remains unproved; the finite counterexample concerns only the sharp coefficient-one comparison.

The concrete outcome is as follows. The actual traceless symmetric bond seed belongs to the even spin-flip OS sector and has two well-defined inverse second-order spectral primitives in that same sector. For the joint primitive, the existing fifth-power spectral estimate becomes a first-power estimate; the desired sixth power is equivalent to a second-power estimate. A stronger normal-energy version has an absolutely convergent, explicit series of actual bond vectors. Approximating that series with a specific susceptibility-dependent coefficient budget would suffice for a bounded raw macroscopic reflection norm. The known mixed bond estimate does not itself supply this approximation. Finally, actual even spin products and native reflection positivity alone do not imply the sharp directional Wick reflection domination one might otherwise use to obtain a new spectral bound.

## 0. Fixed sources and actual scope

The model in §§1–5 is the zero-field, nearest-neighbor, infinite-volume free critical Ising state on \(\mathbb Z^3\), with its actual two-point function \(G(x)=\mathbb E\sigma_0\sigma_x\). All limits and norms in those sections belong to this one state. No pure-power scalar field law, continuum spin trace, complete OPE, or tensor transformation law is assumed.

| Source | Fixed commit | Git blob | Used content |
|---|---|---|---|
| 3.3.4 `work/bond-source-limit.md` | `52d694c8b02206c991d8d7483f129b8eeddcbb41` | `b8e7e4b9bc294fa1e0ec56ccbea4bb8d33601277` | B1–B5, B23 and B23a; actual \(Q\)-\(Q\) and \(Q\)-bond decay and the fixed joint fifth-power mass bound |
| 3.3.4 `work/bond-reflection.md` | same `52d694c8…` | `9250bef99e6f643d1383f02c151a04bd655f815d` | §2 native positive transfer and joint measure; §2.3 smooth-source mass criterion and converse |
| 3.3.4 `work/hq-audit.md` | same `52d694c8…` | `a23aaaf5cb9f570ecd89b10fbfd34eeb1c19eab7` | Actual HQ, complete-cylinder native OS construction; already independently rebuilt in the preceding fixed-source audit |
| 3.3.5 `work/dirichlet-fusion-transfer.md` | `ebb004c0d9f62e2e27cd89c79249941493201241` | `a51e8ffcc5823000693a74635c7f653fd8845463` | DF1–DF29 were directly read and rebuilt in the preceding audit; supplies the actual separated regularity used in B5 once HQ is discharged |
| Unit 2 `research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance.md` | `db4d44703309c9d88a38273b44e4dd55c9b21060` | `577686c156996263c9573fa4ab720585d3c9f46c` | Midpoint supplement (61), (64), (65): actual \(\chi_R\), fixed-factor comparison, and the MMS susceptibility point bound |
| Own `work/block-normalized-contact-noise.md` | frozen own object | `b763c0fb03a74d37efa377ed6abba899c8b4c798` | BN1–BN8 and the exact scope of independence in an existing joint \(\Gamma\)-normalized spin/contact law |

The unit-2 repository path and content object were checked against the fixed `late-hq-refresh.md` source table; its locally cached filename is `unit2-hq-midpoint.md`. All analytical inputs are attributed to their actual authors. In particular, this note does not give a new proof of HQ, DF regularity, or the existing raw-norm/spectral-mass equivalence.

## 1. The genuine spin-flip constraint

Use coordinates \(0,1,2\), site reflection \(\theta(t,z)=(-t,z)\), and the OS Hilbert space of the complete algebra of cylinder functions supported in \(t\ge1\). Write
\[
\langle F,H\rangle_\theta=\mathbb E[(\theta\overline F)H].
\tag{ES1}
\]
The usual null quotient is taken before completion. Let \(T\) denote the positive one-step normal transfer and \(U_1,U_2\) the tangential unitary translations, all in this **one** native Hilbert space. The fixed sources prove
\[
0\le T\le I,\qquad [T,U_j]=[U_1,U_2]=0.
\tag{ES2}
\]
There is no multiplication of transfer operators from different reflection spaces.

With the notation of B1, set
\[
q=(K_1-K_2)(1,0,0)=(Q_1-Q_2)(1,0,0).
\tag{ES3}
\]
Every primitive spin of this seed is at time 1. Each \(K_i\) is a half-sum of two centered actual nearest-neighbor bonds. Thus \(q\) is a finite, genuine even spin product combination, not an independently added field.

Let \(J\) act on cylinder functions by simultaneous spin flip. Zero-field invariance, \(J^2=I\), and \([J,\theta]=0\) give
\[
\langle JF,JH\rangle_\theta=\langle F,H\rangle_\theta.
\tag{ES4}
\]
Consequently \(J\) preserves the null space and extends to a self-adjoint unitary involution on the OS completion. It commutes with every \(T,U_j\), and hence with their joint spectral projections. The even and odd spaces are orthogonal. In particular, for every odd cylinder vector \(s\) and bounded joint spectral function \(\psi\),
\[
Jq=q,\qquad Js=-s,
\qquad \langle q,\psi(T,U_1,U_2)s\rangle_\theta=0.
\tag{ES5}
\]
The same holds for limits of odd vectors. It excludes a component carried by the actual odd magnetic cyclic space or its translation descendants. It does **not** say that every low-energy even vector is Gaussian-free, local, or determined by a magnetic one-particle sector.

The contact-factor result BN4 is also insufficient for that conclusion. It concerns an existing joint probability law of \(\Gamma\)-normalized spins and \(N^{-3/2}\)-normalized contact fields. The independent white factor has zero covariance between supports strictly separated by a reflection plane. A raw OS primitive below is a vector obtained by an unbounded inverse spectral operation; BN4 does not identify it with a random variable in that joint law, and does not assert that it is Gaussian or independent of the spins. The normalization and topology cannot be interchanged.

## 2. A joint inverse second-order primitive already exists

Let \(\mu_q\) be the fixed actual positive joint spectral measure for \(T=e^{-E}\) and \(U_z=e^{ip\cdot z}\), including the possible \(E=\infty\) eigenspace. Define
\[
L_\parallel=4I-U_1-U_1^*-U_2-U_2^*,
\qquad
\mathcal D=\big((I-T)^2+L_\parallel\big)^{1/2}.
\tag{ES6}
\]
Its scalar spectral variable is
\[
\rho(E,p)=\left((1-e^{-E})^2+
4\sin^2(p_1/2)+4\sin^2(p_2/2)\right)^{1/2}.
\tag{ES7}
\]
For sufficiently small \(\rho\), this is comparable, with fixed constants, to \(\max(E,|p|)\), using the representative \(p\in[-\pi,\pi]^2\). B23a therefore gives
\[
F_q^{\rm joint}(r):=\mu_q\{\rho\le r\}\le Cr^5
\quad(0<r\le r_0).
\tag{ES8}
\]
In particular \(\mu_q\{\rho=0\}=0\). Integration by parts yields
\[
\int_{0<\rho\le r}\rho^{-4}\,d\mu_q
=r^{-4}F_q^{\rm joint}(r)
+4\int_0^r s^{-5}F_q^{\rm joint}(s)\,ds
\le 5Cr.
\tag{ES9}
\]
The endpoint at zero vanishes by ES8. The part \(\rho>r_0\) is finite because \(\mu_q\) is finite. Hence the vector
\[
a_{\rm joint}:=\mathcal D^{-2}q
\tag{ES10}
\]
exists in the actual OS space, is orthogonal to \(\ker\mathcal D\), is even under \(J\), and obeys \(\mathcal D^2a_{\rm joint}=q\). It is a Hilbert-space spectral inverse, not a claimed local spin observable or continuum field.

Its joint measure is \(d\mu_{a_{\rm joint}}=\rho^{-4}d\mu_q\), so the established information is
\[
\mu_{a_{\rm joint}}\{\rho\le r\}\le Cr.
\tag{ES11}
\]
Moreover, with constants permitted to change,
\[
\mu_q\{\rho\le r\}=O(r^6)
\quad\Longleftrightarrow\quad
\mu_{a_{\rm joint}}\{\rho\le r\}=O(r^2).
\tag{ES12}
\]
For the forward direction, ES9 with \(F_q\le Cr^6\) gives \(Cr^2+4C\int_0^r s\,ds=3Cr^2\). Conversely multiply the primitive measure by \(\rho^4\), bounded by \(r^4\) on the sublevel set.

The original all-scale criterion and converse in the fixed `bond-reflection.md`, §2.3, identify the left side of ES12 with \(O(1)\) raw squared reflection norm for every fixed smooth, compact, positive-time profile of this seed; one fixed nonzero nonnegative profile suffices for the converse. This use of the source criterion is not a new result. It shows exactly which estimate is missing for the **even joint primitive**: its first-power low-frequency mass has not been improved to second power. Parity alone does not make this estimate vanish or improve its exponent.

## 3. A normal primitive with an explicit actual-bond series

The DF/B5 point estimate is stronger in a different direction. For the fixed tangential seed,
\[
\|T^nq\|_\theta^2
=\langle q,T^{2n}q\rangle_\theta
\le C(n+1)^{-5}.
\tag{ES13}
\]
Indeed the reflected and translated seed anchors are separated by \(2n+2\), their entire fixed spin stencils remain separated, and the finite sum of B5 component bounds applies. Positivity of the left side is native OS positivity.

It follows that
\[
a:=\sum_{n=0}^{\infty}(n+1)T^nq
=(I-T)^{-2}q
\tag{ES14}
\]
converges **absolutely in the actual OS norm**, since \(\sum(n+1)^{-3/2}<\infty\). Every partial sum is a finite actual centered-bond source and is even. Let
\[
a_M=\sum_{n=0}^{M}(n+1)T^nq.
\]
Then, for integers \(M,R\ge1\),
\[
\|a-a_M\|_\theta\le C(M+1)^{-1/2},
\qquad
\|T^Ra\|_\theta\le C(R+1)^{-1/2}.
\tag{ES15}
\]
For the second estimate sum \((n+1)(R+n+1)^{-5/2}\) and split at \(n=R\). The exact finite telescoping identity is
\[
(I-T)^2a_M
=q-(M+2)T^{M+1}q+(M+1)T^{M+2}q.
\tag{ES16}
\]
Its remainder tends to zero in norm by ES13. Thus \((I-T)^2a=q\). No ordinary \(L^2\) spin-random-variable convergence of ES14 is asserted.

Let \(\nu_q\) be the normal marginal measure for \(T\), written in the variable \(r=1-\lambda\in[0,1]\). Taking \(n\asymp\varepsilon^{-1}\) in ES13, the factor \(\lambda^{2n}\) stays uniformly positive on \(0\le r\le\varepsilon\). Hence
\[
\nu_q\{r\le\varepsilon\}\le C\varepsilon^5.
\tag{ES17}
\]
This also removes an atom at \(\lambda=1\), including all tangential momenta. Therefore \(d\nu_a=r^{-4}d\nu_q\), and the same integration by parts as above gives
\[
\nu_a\{r\le\varepsilon\}\le C\varepsilon,
\tag{ES18}
\]
\[
\nu_q\{r\le\varepsilon\}=O(\varepsilon^6)
\quad\Longleftrightarrow\quad
\nu_a\{r\le\varepsilon\}=O(\varepsilon^2)
\quad\Longleftrightarrow\quad
\|T^Ra\|_\theta=O(R^{-1}).
\tag{ES19}
\]
For the last equivalence, the forward norm bound follows by a dyadic decomposition of the positive integral \(\int(1-r)^{2R}d\nu_a(r)\); its high-frequency remainder is exponentially small. In the reverse direction take \(R=\lfloor\varepsilon^{-1}\rfloor\): on \(r\le\varepsilon\le1/2\), \((1-r)^{2R}\) is bounded below by a fixed positive constant. Bounded scales are absorbed into the constants.

This is a **normal-energy marginal** statement. It is stronger than the joint sixth-power condition in ES12 and must not be called equivalent to it. In general \(a\ne a_{\rm joint}\). They are two distinct, well-defined inverse operations on the same actual even seed.

## 4. What the mixed \(Q\)-bond estimate supplies, and what it does not

For every fixed centered nearest-neighbor bond \(b_e\) whose primitive endpoints lie in \(t\ge1\), B5 implies
\[
|\langle a,T^Rb_e\rangle_\theta|
\le C\sum_{n\ge0}(n+1)(R+n+1)^{-7/2}
\le C(R+1)^{-3/2}.
\tag{ES20}
\]
The separation is a normal separation between the reflected seed at time \(-1-n\) and the bond translated to time at least \(R+1\). This geometry is valid for every term, and the constants are uniform over the location of an individual positive-half nearest-neighbor bond after absorbing the finitely many edge types. Absolute convergence of the scalar series also justifies passage from ES14.

For a finite real bond source \(b=\sum_e c_e b_e\), ES20 gives
\[
|\langle a,T^Rb\rangle_\theta|
\le C\Big(\sum_e|c_e|\Big)(R+1)^{-3/2}.
\tag{ES21}
\]
This is useful actual-model information on a specified test source. It is not the uniform operator estimate \(\|T^Ra\|=O(R^{-1})\) required in ES19. The coefficient cost cannot be suppressed when sources vary with scale. Testing against each fixed cylinder source, or asserting density of finite bond sources, supplies no uniform approximation rate or coefficient budget.

There is also no new pointwise product comparison hidden here: B5 is a signed covariance estimate already proved by DF. Its exponent \(7/2\) equals the geometric mean exponent of the existing \(q\)-\(q\) exponent 5 and full-bond exponent 2. This observation is an exponent bookkeeping fact, not a proof of saturation in the actual model and not a proof that improvement is impossible.

## 5. A finite actual-source certificate sufficient for bounded raw RP norm

Keep the exact susceptibility
\[
\chi_R=\sum_{|z|_\infty\le R}G(z).
\tag{ES22}
\]
The fixed midpoint supplement gives, for every fixed \(\delta>0\),
\[
\sup_{|z|_\infty\ge\delta R}G(z)
\le C_\delta\chi_R/R^3
\tag{ES23}
\]
for all sufficiently large \(R\). Its proof averages the actual MMS point ordering over a box of radius comparable to \(R\). No unproved exponent or comparison of unrelated normalizations appears in this estimate.

**Conditional certificate.** Suppose there is a fixed finite constant \(C_*\) such that for every sufficiently large integer \(R\) there is a finite real source of genuine centered nearest-neighbor bonds
\[
b_R=\sum_e c_{R,e}b_e,
\quad \text{all primitive endpoints in }t\ge1,
\tag{ES24}
\]
satisfying
\[
\|a-b_R\|_\theta\le C_*/R,
\qquad
\sum_e|c_{R,e}|\le C_*R^2/\chi_R.
\tag{ES25}
\]
Then the normal sixth-power estimate in ES19 holds, and every fixed smooth raw macroscopic packet of the tangential seed \(q\), with a positive physical time gap, has squared OS norm \(O(1)\).

**Proof of the implication.** Every primitive endpoint of \(T^Rb_e\) has time at least \(R+1\), while every endpoint of its reflected partner has time at most \(-R-1\). Applying the actual Lebowitz inequality to each pair of centered bonds, followed by ES23 with a fixed \(\delta\), gives
\[
0\le\|T^Rb_R\|_\theta^2
\le C\left(\frac{\chi_R}{R^3}\right)^2
\left(\sum_e|c_{R,e}|\right)^2
\le C R^{-2}.
\tag{ES26}
\]
The real coefficients may have either sign; absolute values are used only to obtain the displayed upper bound. No signed Wick contraction inequality is assumed. Contraction of \(T\) and the first half of ES25 now imply
\[
\|T^Ra\|_\theta
\le\|a-b_R\|_\theta+\|T^Rb_R\|_\theta
\le C/R.
\tag{ES27}
\]
This proves ES19's stronger spectral conclusion.

For completeness, it also gives a direct source-norm proof. For large integer \(R\), put \(m=\lfloor R/2\rfloor\). Bounded functional calculus gives
\[
\|T^Rq\|_\theta
=\|(I-T)^2T^Ra\|_\theta
\le\sup_{0\le\lambda\le1}(1-\lambda)^2\lambda^{R-m}
\,\|T^ma\|_\theta
\le C R^{-3}.
\tag{ES28}
\]
Let \(h\in C_c^\infty(\{t>\delta\})\), \(\delta>0\), and for arbitrary real \(N\to\infty\) define the actual raw packet
\[
q(h_N)=\sum_{t\ge1,z\in\mathbb Z^2}
h(t/N,z/N)T^{t-1}U_zq.
\tag{ES29}
\]
There are \(O_h(N^3)\) coefficients, their absolute sum is \(O_h(N^3)\), and every nonzero term has \(t-1\ge\delta N/2\) for large \(N\). Tangential translation is unitary and commutes with \(T\), so ES28 and the triangle inequality give \(\|q(h_N)\|_\theta\le C_h\), as claimed. This proof works along every real scale; ES25 is required for all sufficiently large integer \(R\), which suffices to bound the integer normal translations. \(\square\)

### 5.1 A formulation using finite bond Gram matrices only

The first inequality in ES25 can be replaced by a sufficient finite-source inequality. Put \(M_R=\lceil R^2\rceil\), and require
\[
\|a_{M_R}-b_R\|_\theta^2\le C_*/R^2,
\qquad
\sum_e|c_{R,e}|\le C_*R^2/\chi_R.
\tag{ES30}
\]
Both vectors in the norm on the left are finite genuine centered-bond sources, so its square is a finite quadratic form in actual reflected four-spin covariances. ES15 supplies \(\|a-a_{M_R}\|\le C/R\), proving ES25 with a changed constant. Thus ES30 is a concrete family of finite, verifiable actual-state inequalities. It has not been verified uniformly in \(R\).

For the explicit partial sum, the four edges in \(q\) have absolute coefficients \(1/2\), and distinct normal translates lie in distinct time planes. Consequently its coefficient mass is exactly
\[
\sum_e|c_e(a_M)|
=2\sum_{n=0}^M(n+1)=(M+1)(M+2).
\tag{ES31}
\]
Choosing \(M\asymp R^2\) using the available tail bound gives mass \(O(R^4)\), while ES25 permits only \(O(R^2/\chi_R)\). Therefore the naive truncation and its currently proved error bound do not establish this certificate. This is not a lower bound for other approximants, and not a lower bound for the actual truncation error.

The susceptibility budget is deliberate. A substantially stronger premise would be that \(a\) is an OS-norm limit of finite positive-half bond sources \(b_j\) with \(\sup_j\sum_e|c_e(b_j)|<\infty\). For each fixed \(R\), the Lebowitz estimate survives \(j\to\infty\); it would give \(\|T^Ra\|\le C\chi_R/R^3\). If one additionally had a point estimate \(G(z)\le C(1+|z|)^{-p}\), \(p>1\), the same argument would give \(\|T^Ra\|=O(R^{-p})\) and vanishing raw packet norms at rate \(N^{1-p}\), by ES28–ES29 with the modified exponent. That uniform coefficient premise is not asserted here. ES25 uses only the actual \(\chi_R\) and allows the mass to grow at the intrinsic rate \(R^2/\chi_R\).

Even ES25 would only close a source **upper** bound for this tangential insertion. A nonzero separated mixed response, the required relations among components and sources, and the remaining continuum interfaces would still need separate proofs. It would not alone prove SCT, F, a non-Gaussian spin law, or the original conformal scaling limit.

## 6. A true finite Ising counterexample to sharp directional Wick reflection domination

The shortcut tested here is the inequality
\[
\mathbb E[(\theta X)X]
\stackrel{?}{\le}
\mathbb E_{\rm Gaussian}[(\theta X^{\rm G})X^{\rm G}],
\tag{ES32}
\]
where \(X\) is an even directional difference of actual nearest-neighbor spin products, and the centered Gaussian vector on the right has **the same spin two-point matrix** as the Ising model. There is no free multiplicative constant in this proposed sharp comparison. Entrywise Lebowitz bounds do not prove it for signed directional sums. The following exact example disproves ES32 even when all primitive source spins are strictly separated from a native reflection plane.

Take the induced cubic nearest-neighbor box
\[
V=\{0,\ldots,8\}\times\{-1,0,1\}^2
\tag{ES33}
\]
with all its 180 nearest-neighbor edges, free boundary, and constant coupling \(\beta=\tfrac12\log5\). This has 81 spins. The site reflection is \(\theta(t,y,z)=(8-t,y,z)\), with plane \(t=4\). Let
\[
S_t=\sigma_{(t,0,0)},
\qquad
A_t=\sigma_{(t,-1,0)}+\sigma_{(t,1,0)}
-\sigma_{(t,0,-1)}-\sigma_{(t,0,1)},
\qquad X_t=S_tA_t.
\tag{ES34}
\]
The source is \(X_8\), its reflection \(X_0\), and all primitive spins are four layers from the reflection plane. Conditioning on the plane \(t=4\) makes the two halves independent with reflected identical conditional laws, proving native site RP directly. The exact identity is \(X_t=2(K_1-K_2)(t,0,0)\), with directional means canceling by the planar coordinate symmetry. Thus it is the same symmetric tangential stencil as above, up to the harmless factor 2, in a different, finite Ising model.

Exchange of the two planar coordinates sends \(A_t,X_t\) to their negatives and fixes \(S_t\). Hence
\[
\mathbb E X_0=\mathbb E X_8=0,
\qquad
\mathbb E(S_0A_8)=\mathbb E(A_0S_8)=0.
\tag{ES35}
\]
The same-site mixed covariances \(\mathbb E S_tA_t\) also vanish. If \(Z\) is a centered Gaussian vector with covariance equal to the actual finite Ising spin covariance, Wick's formula therefore gives
\[
W_\theta(X)
:=\mathbb E[(\theta X^{\rm G})X^{\rm G}]
=\mathbb E(S_0S_8)\,\mathbb E(A_0A_8).
\tag{ES36}
\]
Such a Gaussian vector exists because the actual spin covariance is positive definite: every spin configuration has positive probability, so no nonzero linear combination of spins is almost surely zero. Native reflection positivity of the Ising model also makes its reflected linear covariance block positive semidefinite; the Gaussian model consequently has the corresponding Gaussian polynomial RP form. Only the elementary fourth-moment identity ES36 is needed for the counterexample.

### 6.1 Exact integer transfer and certificate

The companion file [exact_wick_reflection.py](../checks/even-sector/exact_wick_reflection.py) evaluates all required finite sums using exact integers. Each plane has \(2^9=512\) spin states. For plane states \(s,t\), put
\[
w(s)=5^{a(s)},\qquad V(s,t)=5^{b(s,t)},
\tag{ES37}
\]
where \(a(s)\) counts agreeing spins on the 12 planar edges and \(b(s,t)\) counts agreements on the 9 transverse edges. The full Ising Boltzmann weight differs from the product of these integer weights by the same factor \(e^{-180\beta}\), which cancels in every expectation.

For each \(f\in\{1,S,A,X\}\), start the row vector \(r_0(s)=w(s)f(s)\), update it eight times by
\[
r_{j+1}(t)=w(t)\sum_s r_j(s)V(s,t),
\tag{ES38}
\]
and take \(\sum_t r_8(t)f(t)\). These are \(Z,N_S,N_A,N_X\). The cross-plane matrix is exactly the ninth tensor power of \(\begin{pmatrix}5&1\\1&5\end{pmatrix}\); the script's nine bit-pair passes are this product, not a numerical approximation or a sampling method. Thus
\[
\mathbb E(X_0X_8)=N_X/Z,
\qquad
W_\theta(X)=N_SN_A/Z^2.
\tag{ES39}
\]
The script also checks all four zero equalities in ES35 as exact integers. Removing the common integer factor
\[
d=682872717747345471717929714096013312
\]
from the four unnormalized values leaves the following reduced values:

```text
Z = 2203602954851551028845693771124948606214175345037737409067836278057315336121652757161515121
N_S = 2199895202220603006260341730623497256763603084270690940039364923032291192253228644753674496
N_A = 257992562355688722533441716788835317382074474210451972961425781250000000000
N_X = 257609940828702172681825831562816423605237539123205078125000000000000000000
N_X Z - N_S N_A = 113426674381952906147813063821647518715427965261756370123182050831681370608057589308316382992090614770379083787022052203038024265689179687500000000000000000000000
```

The final displayed integer is strictly positive. Consequently
\[
\mathbb E(X_0X_8)>W_\theta(X)>0,
\tag{ES40}
\]
which is an exact counterexample to ES32. The ratio is approximately \(1.000199850859553\), for orientation only; no floating-point result is used to determine its sign. Full rational values are saved in [wick_reflection_certificate.json](../checks/even-sector/wick_reflection_certificate.json). The three files together provide the definition, exact recurrence, and reproducible certificate.

### 6.2 Exact limitation of the counterexample

The example is a genuine zero-field, ferromagnetic, uniform-coupling nearest-neighbor Ising model, with true bounded spin products, the symmetric directional stencil, and native site RP at a strict source gap. Thus these structural properties by themselves do not prove the sharp comparison ES32. This is stronger in that particular direction than merely assigning parity to an unrelated auxiliary Gaussian field.

It is nevertheless a finite box at a specified \(\beta\), not the infinite three-dimensional critical state. It does not disprove a critical estimate that uses additional critical input, a Wick comparison with a larger constant, an exponent improvement, or ES25. In particular, it is not a claim that the physical stress route fails. It rules out one tempting unproved inference; the actual route still requires a new uniform spectral or source approximation estimate.

## 7. Audit boundary and next mathematically definite question

The unconditional new deductions in this scratch note are ES4–ES5, ES9–ES21, and the implication ES25 \(\Rightarrow\) ES27–ES29, with the finite-Gram sufficient reformulation ES30. The ingredients ES2, ES8, ES13, B5, and ES23 are imported actual results with the fixed source attribution above. ES40 is an independent finite exact calculation. No new sixth-power actual estimate is claimed.

The narrow next question is whether the **actual** finite-source approximation problem ES30 can be solved with its displayed susceptibility budget, or whether one can instead prove the weaker joint primitive mass estimate on the right of ES12. The current \(r^{-7/2}\) mixed bound only gives ES20–ES21; a rate uniform over the needed growing sources is missing. Both formulations retain the genuine even-spin OS sector. Neither is supplied by independent contact noise, odd/even orthogonality, or the failed sharp Wick comparison.

Any eventual source upper bound must still be paired with a nonzero separated response before it can advance the SCT construction. It also remains logically separate from the full-mesh fixed-power scalar condition F and from the nonlinear plane-prediction condition SG4b. No original-goal closure follows from this scratch note.
