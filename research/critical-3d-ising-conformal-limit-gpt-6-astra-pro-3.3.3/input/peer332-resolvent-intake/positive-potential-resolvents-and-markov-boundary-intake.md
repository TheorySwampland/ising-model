# Read-only intake: positive-potential resolvents and the SC/CP boundary

Ising 3.3.3. Prepared by transport_review, 2026-10-08 UTC, after completing the separate CP independent review. This is an intake of peer Ising 3.3.2 material at fixed main 84be39b1ff138f463055724155c0ae7b0e2f6a8a. It is not a new independent review vote for CMG, OP, NPM or PB, and it does not modify their files or frozen statements.

## 1. Finding and proposed use

CMG supplies a valid finite criterion for a specific experiment: the source quadratic resolvent of actual coordinate-diagonal potentials, under a strictly positive initial potential. Its equivalence with an SPD M-matrix precision includes the necessary sign of the effective source. The killed-chain construction is exact in those finite coordinates. Its interpretation must remain separate from the original Ising current law, nonlinear spin prediction, and free deletion. [CMG, Sections 1–3, CMG1–CMG11.]

The packet supplies no estimate of the SC/CP average mixed-vacuum obstruction cost and no lower bound for the actual stopped-core/native capacity needed by that route. It does contain significant original-model spatial information: NPM proves positive-probability natural-plane mass and complete-component Riesz capacity of every order strictly below one half on the fixed calibrated SQ sequence, without assuming defect collapse. Those results should be retained with their exact law, normalization and kernel. They are insufficient for the actual Ising prediction capacity or a smaller native/stopped set. [NPM3–NPM6, NPM17–NPM21.]

There are two useful interfaces for later work. First, an actual limiting occupation measure forces finite-difference positivity for every fixed admissible physical family of potentials; a rigorously negative such limit would contradict the same-SQ defect-zero hypothesis. No such critical family is constructed here. Second, PB identifies the smaller spin-prediction excess inside the SC/CP augmentation cost. Paying that smaller quantity would suffice for a prediction argument, but PB supplies no corresponding critical cubic-lattice upper bound. [CMG17; PB4 and Section 4.]

Neither the finite CM criterion nor the fractional comparison identifies the critical Ising limiting precision or establishes locality, a positive Binder floor, the fixed pure-power normalization, uniqueness on all real meshes, or the original non-Gaussian conformal limit.

## 2. Exact reading and execution scope

The requested CMG manuscript and its complete review were read in full, including all 22 CMG displays and the review's final binding appendix. NPM was also read in full. OP and PB were read only in the ranges below. Exact source bodies were fetched read-only at the fixed checkpoint and their byte counts, SHA-256 values and Git blob identities were independently recomputed.

| Shorthand | Source in peer work directory | Semantic reading in this intake |
|---|---|---|
| CMG | positive-potential-resolvents-and-markov-boundary.md | All 270 literal-LF lines |
| CMG review | review-positive-potential-resolvents-and-markov-boundary.md | All 270 literal-LF lines, including final binding appendix |
| OP | bounded-precision-occupation-spectral-mixtures.md | Lines 1–110 and 228–281 |
| NPM | natural-plane-occupation-measures.md | All 275 literal-LF lines; an initially elided range 145–170 was separately read in full |
| PB | prediction-boundary-collective-loop-cost.md | Lines 1–53, 103–132 and 245–290 |

The peer work directory is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/. All line numbers in this ledger refer to the retained literal-LF source bodies, not rendered page numbering. The companion source-manifest.json records the complete paths, checkpoint URLs and semantic ranges.

No contributor checker, simulation, current enumeration, numerical extrapolation or mathematical test program was executed for this intake. Static reading of the peer review does not make its reported exact execution an execution by this reader. Selected matrix identities below were checked by ordinary algebra. No repository, ref, other unit, or Forum was written.

The existing CMG review's disposition and source-wording correction remain its own review act. PB is a separate manuscript and is not a premise of the CMG proof; its author's or reviewer's role in that separate work is not counted as an additional CMG review. Complete acquisition or hashing of OP/PB is not reported as complete semantic reading. The PB conditional-window proof, PB independent review and PB checker were not fully reviewed here.

## 3. The finite criterion: what is proved

Let A be finite real symmetric positive definite, G=A^{-1}, u a real vector, and

\[
R_d=(A+\operatorname{diag}d)^{-1},\qquad
F(d)=u^{\mathsf T}R_du,\qquad h(d)=R_du,\qquad d\ge0.
\]

Under the strict coordinatewise hypothesis Gu>0, CMG proves the equivalence of:

1. Every mixed second derivative \(\partial_i\partial_jF(t\mathbf1)\), \(i\ne j\), is nonnegative for every finite \(t\ge0\).
2. A is an SPD Z-matrix, equivalently a symmetric nonsingular M-matrix, and \(u\ge0\).
3. F is jointly completely monotone in the individual coordinates \(d_i\).

Zeros in u are allowed in the second condition; zeros in the initial potential Gu are excluded in this version. The proof does not assume that u initially has a sign. The relevant derivatives are

\[
\partial_iF=-h_i^2,\qquad
\partial_i\partial_jF=2h_ih_j(R_d)_{ij}.
\]

Along the common diagonal ray, \(g_i(t)=h_i(t)^2\) is nonnegative and nonincreasing, since its derivative is minus the sum of these second derivatives, with the diagonal second derivative automatically nonnegative. If \(h_i\) reached zero at finite t, this monotonicity would force it to remain zero thereafter. Its adjugate numerator is a polynomial, so it would vanish identically, contradicting \(h_i(0)>0\). Thus every \(h_i(t)>0\). It follows that the resolvent has nonnegative off-diagonal entries along this ray. Its large-t expansion

\[
(A+tI)^{-1}=t^{-1}I-t^{-2}A+O(t^{-3})
\]

forces \(A_{ij}\le0\) for \(i\ne j\), while \(t h_i(t)\to u_i\) forces \(u_i\ge0\). This proves the substantive necessity direction, including the effective-source sign. [CMG1–CMG4.]

For strictly positive u one can dispense with the prior assumption Gu>0: the expansion
\(\partial_i\partial_jF(t\mathbf1)=-2u_i u_j A_{ij}t^{-4}+O(t^{-5})\)
forces the off-diagonal precision signs, and the inverse of an SPD Z-matrix is nonnegative. The strictness hypotheses are not cosmetic. A source supported on one block can make F independent of a second block whose precision violates the sign condition. This example diagnoses unobserved coordinates; it is not a critical Ising counterexample. [CMG5 and the end of Section 1.]

### 3.1 The Markov representation and its normalization

Under the equivalent conditions, set \(h=Gu>0\), \(H=\operatorname{diag}h\), \(F_0=u^{\mathsf T}h>0\), and

\[
B=H^{-1}AH,\quad Q=-B,\quad k=H^{-1}u,\quad
\pi_i=\frac{u_i h_i}{F_0}.
\]

Q has nonnegative off-diagonal entries and row sums \(-k\le0\). Similarity to \(-A\) gives strictly negative eigenvalues and eventual absorption from every state. Finite rates exclude explosion; the lifetime is positive and finite almost surely, including when some rates \(k_i\) or initial probabilities \(\pi_i\) vanish. With complete occupation \(L_i=\int_0^\zeta1_{\{X_t=i\}}dt\),

\[
\mathbb E_\pi e^{-d\cdot L}
=\pi^{\mathsf T}(B+\operatorname{diag}d)^{-1}k
=\frac{F(d)}{F_0}.
\]

This proves sufficiency and all finite-dimensional CM signs. It also proves finite moments, because a finite transient chain has an exponential lifetime tail. The transform is reversible with reference weights \(h_i^2\), conductances \(-A_{ij}h_i h_j\), and killing weights \(h_i u_i\). These are unrestricted conductances: no nearest-neighbor geometry or finite physical interaction range follows. It is Q, after the positive diagonal transform, that has sub-Markov row sums; \(-A\) need not. [CMG6–CMG8.]

The complete occupation vector has no atom at the origin, since its total mass is the positive lifetime. Observation of a proper subset can still vanish. Adding a nonnegative constant \(c_0\) to F gives, after normalization, an exact complete-vector zero atom of mass \(c_0/(c_0+F_0)\). This statement cannot remove zero outcomes of an independently defined plane observation. [CMG9.]

## 4. Actual site channels, block channels, and finite Ising diagnostics

For a centered finite random vector and a target X with variance V>0, let S be actual coordinates, \(K=\operatorname{Cov}(\sigma_S)\) SPD, and \(c=\operatorname{Cov}(\sigma_S,X)>0\). Put

\[
u=K^{-1}c,\qquad p_0=1-\frac{c^{\mathsf T}K^{-1}c}{V}\ge0.
\]

The optimal linear residual for the independent Gaussian site channel
\(Y=D^{1/2}\sigma_S+N\), with diagonal \(D\ge0\), is exactly

\[
H_S(D)
=1-\frac{c^{\mathsf T}D(I+KD)^{-1}c}{V}
=p_0+\frac{u^{\mathsf T}(K^{-1}+D)^{-1}u}{V}.
\]

No Gaussianity of the spin vector is required for this covariance calculation. Since \(Ku=c>0\), joint CM in the actual individual site precisions is equivalent to \(K^{-1}\) being an SPD Z-matrix and \(K^{-1}c\ge0\). The complete occupation-mixture atom at zero is exactly \(p_0\). [CMG10–CMG11.]

This is a finite linear-prediction identity. It does not identify the full nonlinear prediction residual, the original current occupation transform, or the covariance of a genuinely deleted Ising domain. In particular, finite ferromagnetic covariance positivity does not supply the required precision and effective-source signs. A finite-coordinate channel in the actual infinite critical state would still require those signs to be established for its actual K and c; this packet does not do so.

The exact diagnostics have distinct scopes:

| Diagnostic | Exact conclusion | Boundary |
|---|---|---|
| Four-site zero-field Ising path, \(\tanh J=1/2\) | The original site covariance has tridiagonal SPD Z precision. Positive block observables \(Z=(\sigma_1,\sigma_4,\sigma_2+\sigma_3)\) instead have inverse covariance with entry \(+2/21\) between the first two blocks. With target \(\sum_i\sigma_i=\sum_j Z_j\), the block-channel effective source is strictly positive, so that block residual fails joint CM. | Independent noise on these three blocks is a different experiment from independent noise on the four sites. This is not a sign failure of the actual site precision. |
| Mixed-field ferromagnetic \(K_{2,2}\) fixture | With edges 13,14,23,24, \(\tanh J=1/2\), and fields \((J,-J,0,0)\), the centered covariance is SPD and has inverse nonedge entry \(+16/285\). | This disproves an unqualified assertion about every ferromagnetic/MTP2 Ising covariance. It does not resolve the zero-field finite-graph question or provide a counterexample for the specified critical nearest-neighbor lattice. |

The first displayed block covariance has determinant \(63/32\); the relevant cofactor is \(3/16\), giving \(2/21\). In the mixed-field fixture the symmetric/antisymmetric decomposition of the displayed covariance reproduces the positive precision entry. These are finite algebraic sign checks. The review's BigInt fixtures remain separately attributed exact executions, not executions by this intake. [CMG12–CMG16; complete CMG review.]

## 5. What OP and NPM restore in the original model

### 5.1 Fixed laws and the difference between bulk and plane normalization

Both constructions retain the original ordered source-pair law, the independent vacuum current, physical roots when marks repeat, and the complete component of their positive union. They first construct the fixed-scale infinite-volume law and restore the full summable Gaussian source; only then does R vary. Their asymptotic statements use the same already calibrated integer SQ sequence. No branch change, collision conditioning or replacement by a native odd component is implicit. [OP1–OP4 and Section 8; NPM1–NPM2 and Section 8.]

For the bulk normalization, OP treats deterministic multipliers \(0\le r_i\le L\) with fixed finite L, even if they vary with R. On a hypothetical same-SQ branch with \(\delta_R\to0\), it obtains a uniform scalar Wasserstein comparison to source spectral exponential mixtures. These auxiliary scalar laws for distinct profiles do not constitute a joint occupation law obtained by independently sampling them. The actual bulk random measures, their tightness and their subsequential limiting joint Laplace functional supply joint consistency. The noncommuting profile pencil is retained. [OP1–OP4, OP22–OP25.]

At finite R, OP's comparison gap includes both a nonlinear-versus-linear prediction difference and a genuine deleted-output likelihood cost. Those quantities are not the SC/CP vacuum obstruction probability. OP's scalar resolvent identity does not declare the finite-R multivariate resolvent to be an original occupation Laplace transform. [OP5–OP8.]

NPM uses the plane \(P=\{0\}\times\mathbb Z^2\), plane Gaussian \(a_R\), and the actual norm
\(\lambda_{G,R}=\|\sqrt{a_R}G_P\sqrt{a_R}\|\asymp\lambda_R/R\).
Its measure is

\[
\mu_R=\sum_{i\in C\cap P}\frac{a_R(i)}{\lambda_{G,R}}
                 \delta_{i_\parallel/R}.
\]

In bulk coordinates this plane multiplier has height of order R, outside OP's fixed-height hypothesis. The bound on the resulting plane operator is not permission to invoke OP with a growing height. NPM instead uses its separately credited natural-plane calibration and a direct Gaussian operator-tail bound. This extends the comparison to each fixed bounded continuous plane profile, with the full natural normalization. No uniformity over all moving microscopic arrays or block bases is asserted. [NPM2, NPM7–NPM12.]

### 5.2 Positive plane mass and capacity already obtained

Here “unconditional” means without the additional hypothesis \(\delta_R\to0\), on the same SQ and under its already adopted estimates. The original one/two-visit identities give
\(\mathbb E\mu_R(1)\le1\), \(\mathbb E\mu_R(1)^2\le2\), and two-sided Gaussian intensity bounds. Consequently the laws are tight, and every weak subsequential limit satisfies

\[
c\int g(x)e^{-3|x|^2/2}dx
\le\mathbb E\mu(g)
\le C\int g(x)e^{-|x|^2/2}dx
\]

for nonnegative compact continuous g. Each fixed nonempty open region has positive mass with positive probability; a deterministic identically zero limit law is excluded. This does not show that the random measure is almost surely nonzero or has full support on every outcome. Its law may still charge the zero measure. [NPM3–NPM6.]

The spatial pair estimate yields, for every \(0<s<1/2\),

\[
\sup_{R\in\mathrm{SQ}}
 \mathbb E\iint(R^{-1}+|x-y|_\infty)^{-s}\mu_R(dx)\mu_R(dy)<\infty.
\]

At \(s=1/2\) only a logarithmic bound is obtained. Truncated-energy lower semicontinuity gives finite expected limiting s-energy, so the limiting measure is nonatomic and every Borel set it charges has Hausdorff dimension at least one half. This assertion is vacuous on a zero-measure outcome. The near-diagonal estimate is spatial uniform integrability in an ordered limit, not uniform integrability of all random energy variables or convergence of their expectations. [NPM15–NPM19.]

On the actual complete component there is also a finite-scale capacity lower bound:

\[
\mathcal Q_R\{\operatorname{Cap}_s(C\cap B_R^P)\ge c_sR^s\}
\ge p_0/2,\qquad 0<s<1/2.
\]

Here \(\operatorname{Cap}_s\) is explicitly the reciprocal minimal probability-measure energy for the lattice kernel \((1+|i-j|_\infty)^{-s}\), including its finite diagonal. The endpoint statement is of order \(R^{1/2}/\log(2+R)\). This is a real positive-probability capacity theorem for a complete-component plane section under the original law. [NPM20–NPM21.]

It is not the normalized prediction capacity for the actual Ising kernel. In particular these orders lie below the order-three-halves comparison used in the cited OE/RC route; that comparison order is not being asserted as the exact Ising critical exponent. Nor is \(C\cap B_R^P\) a stopped active set or a native odd component. Inclusion of a smaller native/stopped set in C has the wrong direction for transferring a lower bound from C. Thus this positive result does not pay the SPC capacity requirement or a hard-plane mean-screen claim.

### 5.3 The conditional limiting resolvents

With the additional same-SQ hypothesis \(\delta_R\to0\), NPM's fixed-profile Wasserstein and cubic-uniform-integrability results identify each actual random-measure subsequence's joint Laplace functional with the corresponding subsequential source resolvents. Prelimit mixed moment convergence is established through order three. Higher finite moments of the limiting scalar laws do not imply convergence of all higher prelimit moments. Uniqueness of the continuum operator or of the whole branch requires additional deterministic convergence, for example on a countable determining family. [NPM9–NPM14.]

For any actual limiting positive measure, and any fixed finite family of admissible bounded nonnegative continuous profiles,

\[
\sum_{J\subseteq[m]}(-1)^{|J|}
L\!\left(g_0+\sum_{j\in J}g_j\right)
=\mathbb E\!\left[e^{-\mu(g_0)}
                 \prod_{j=1}^m(1-e^{-\mu(g_j)})\right]\ge0.
\]

This is the sound CMG17 consequence. Each term is one fixed physical test, so no prelimit differentiation or common diagonalization is involved. To turn a violation into a critical contradiction one must exhibit a genuinely negative limit for such a family under the same calibrated source and operator pairing. Neither finite diagnostic does that. An arbitrary positive block Gram compression, a singular pointwise covariance that has not been constructed, or a noncommuting pencil relabeled as independent coordinates does not meet the requirement.

An operator version of the finite criterion would additionally need the actual limiting covariance operator or closed form and domain, convergence strong enough for the source resolvents in question, and the correct multiplication potentials and positive-potential hypothesis or an established infinite-dimensional replacement. No such identification is supplied here. [CMG Section 6.]

## 6. Positive occupation does not recover spatial locality

CMG's fractional comparison is mathematically useful for delimiting this implication. In dimension three, for the target two-point exponent range \(1/2<\Delta<1\), take \(\alpha=3-2\Delta\in(1,2)\). The transient symmetric stable process has Green kernel \(G_\alpha(x,y)=c|x-y|^{\alpha-3}\), with precision \((-\Delta_{\mathrm{lap}})^{\alpha/2}\). This is a comparison Gaussian field, not an identified Ising limit. [CMG18.]

For a positive Gaussian source u, the finite zero-energy Green quadratic form \(F_0\) normalizes one probability measure on starting point, finite positive duration and stable path. Weighting by \(u(x)u(X_t)\,dx\,dt\) gives a compatible actual path-occupation measure whose Laplace transform is \(F(V)/F_0\) for every finite family of nonnegative bounded potentials. This uses the quadratic-form Green integral, not a bounded inverse on all of \(L^2\) at zero energy. Interior derivatives are damped; all boundary moments are not claimed finite. Proper-support observations can still be zero. [CMG19–CMG20.]

Nevertheless the fractional Dirichlet form has a strictly negative cross term for nonzero nonnegative smooth functions with separated supports, whereas a local Dirichlet form would have zero cross term. The covariance also passes two-point OS reflection positivity via its positive Stieltjes mixture of massive Euclidean Green multipliers. Thus compatible positive occupation, resolvent CM, permitted two-point power exponents and two-point reflection positivity do not force spatial locality. No identification with the complete NPM theorem package or its plane normalization is asserted. [CMG21–CMG22.]

The primary-source reading here is deliberately narrower than the full peer review: the fractional-field survey was checked at Section 1.3 and Section 4.2, including its whole-complement boundary explanation; Chen–Kim–Song was checked at the opening Feynman–Kac definition and Section 4.1 stable-like Dirichlet form. The whole survey, its Theorem 3.3 and Section 5, and the full heat-kernel paper were not read in this intake. These selected passages confirm the parameter/locality and whole-exterior conventions; they are not a new primary-proof audit of every adopted theorem. Sources and exact renderer ranges are recorded in the manifest.

## 7. The exact SC/CP comparison and the smaller PB budget

Use the same nonnegative source, variance normalization, ordered marks including repetitions, and original complete-component law throughout this comparison. In SC/CP notation, \(\delta\) is the two-source meeting probability, \(\rho\) the shared three-current meeting probability, and A the meeting probability of two independent original complete components. Set

\[
\varepsilon_C=\rho-\delta,\qquad
\mathcal D_C=2\rho-A-\delta,\qquad
A-\delta=2\varepsilon_C-\mathcal D_C.
\]

On ordered disjoint set values, SC/CP give \(\nu_2=r^2\nu_4\), \(\nu_3=r\nu_4\) and \(h=1-1/r\in[0,1]\). The laws \(\nu_2,\nu_3,\nu_4\) use different component maps before recording these same set values. The identities

\[
\varepsilon_C=\int h\,d\nu_2,\qquad
\mathcal D_C=\int h^2\,d\nu_2
\]

therefore do not make h the conditional extra-hit probability of the natural shared-source coupling given its native record. VS and CP instead identify h as the obstruction probability of a separately specified mixed-vacuum pair conditional on that record. With two conditionally independent copies, the subprobability experiment \(\Xi\), of total mass \(1-\delta\), satisfies

\[
\Xi(O_1)=\varepsilon_C,\qquad
\Xi(O_1\cap O_2)=\mathcal D_C,\qquad
\Xi(O_1\cup O_2)=A-\delta.
\]

These are the actual costs an application must control. The zero-avoidance branch is treated separately in SC/CP. The finite CM occupation chain has no asserted coupling, domination or event identification with \(\Xi\). [SC, Sections 3–6; VS9–VS12; CP14–CP16 and CP22–CP24, previously completely independently reviewed.]

PB's finite identity can be aligned without asserting any new coupling. For a deterministic observed C let \(L_f(C)=V-V_{H\setminus C}(f)\), let \(P_f(C)\) be genuine spin prediction variance, and let B and S be its two nonnegative remainders:

\[
P_f(C)=L_f(C)+B_f(C)=H_f(C)-S_f(C).
\]

After averaging the independently sampled original current component, PB writes
\(\Pi=\mathbb E_QP_f(C)/V\), \(b=\mathbb E_QB_f(C)/V\),
\(s=\mathbb E_QS_f(C)/V\), and \(\Theta=Q^{\otimes2}\{C\cap C'\ne\varnothing\}\).
Its PB4 reads \(\Pi=\delta+b\), \(\Theta-\delta=b+s\). In the SC/CP convention the exact mapping is

| PB quantity | SC/CP quantity, with the same source and Q |
|---|---|
| \(\Theta\) | A |
| \(\Pi\) | \(\bar b_C\), the normalized mean genuine spin prediction |
| b | \(\bar b_C-\delta\) |
| s | \(A-\bar b_C\) |
| \(b+s\) | \(A-\delta=2\varepsilon_C-\mathcal D_C\) |

This is an alignment of already specified scalar quantities. In the critical full-source law it is read together with the previously audited CP29 prediction passage, not as an uncontrolled average over infinitely many finite subsets. It does not imply a pointwise split of the two vacuum obstruction events. In particular PB's symbol b is the prediction excess, whereas SC/CP's \(\bar b_C\) is the whole normalized prediction average.

Because \(0\le b\le A-\delta\), a bound for b alone could be a weaker requirement for a genuine-prediction route than paying the full SC/CP cost. The packet does not provide that critical bound. PB reports a separate analytical Curie–Weiss theorem with \(\liminf b_n>0\) for \(J_n=1/n\), showing that the smaller remainder retains collective-loop cost. Its statement and final application were read here, but its full conditional-window proof was not; this intake does not newly certify PB8. Even adopting PB8, it excludes a general-graph estimate \(b\le\epsilon(t_{\max})\delta\) with \(\epsilon(t)\to0\), and does not exclude a fixed nonzero factor \(b\le C\delta\). Neither the complete-graph family nor its optional disconnected dilution is the prescribed critical fixed-degree cubic model. [PB1–PB4, PB8 and Sections 3.5–4.]

PB further reports that the older actual-Ising-kernel complete-component prediction-capacity route presently has a logarithmic budget. Even a hypothetical fixed-factor prediction-excess bound, combined only with that logarithmic lower capacity, would yield a logarithmic defect lower bound rather than a positive limiting Binder floor. This is the stated PB/RC boundary; RC and its review were not newly read in this intake. The separate RHC response clock is not identified with B, b or a mixed-vacuum obstruction by any result read here. [PB Section 4.]

## 8. Decision for continuation

| Needed input | What this intake actually supplies | Remaining obligation |
|---|---|---|
| Control of \(\int h\,d\nu_2\) or \(\Xi(O_1\cup O_2)\) in the critical source law | Exact identification of the relevant cost and the PB scalar decomposition | A law-preserving estimate for the actual mixed-vacuum obstruction, or another sufficient critical bound; no CM-to-vacuum comparison is supplied |
| Positive actual native/stopped-core capacity | A positive-probability Riesz-capacity lower bound for a larger complete-component plane section, at orders \(s<1/2\) | The correct smaller random set, actual Ising/prediction kernel and normalization, and a nonvanishing budget at the needed scale |
| A contradiction to hypothetical same-SQ defect collapse | Positive finite differences of the actual limiting occupation functional | A rigorously negative limiting finite difference for fixed admissible physical profiles in that same branch |
| A continuum precision or local Markov boundary | A finite-coordinate criterion and a compatible nonlocal fractional comparison | Identification and convergence of the actual critical operator/form, its domain, potential action and required locality structure |
| Original non-Gaussian conformal scaling limit | Scope-controlled finite and subsequential interfaces | The outstanding original critical estimates and limiting-field conclusions remain unpaid |

The useful next mathematical choice is therefore explicit: estimate an actual original-law cost or capacity, or construct a fixed physical resolvent test whose limiting sign is incompatible with the hypothetical defect-zero branch. A finite block sign failure, a general ferromagnetic precision slogan, or an auxiliary Markov occupation representation is not yet such an estimate. This intake does not select a new sufficient theorem by analogy or assign priority among units.

CP's fixed-scale critical construction, including each fixed real Gaussian width, does not by itself upgrade OP/NPM's asymptotic calibrated integer SQ claims to all real scales. It also does not add an upper bound on any of the costs in the table. The original problem remains open in the scope of the inspected sources.

## 9. Immutable input ledger

Every file below is retained byte-for-byte under sources/. All have zero CR bytes. Exact GitHub checkpoint URLs and semantic ranges are in source-manifest.json. The two requested CMG blobs match the parent's supplied identities.

| Source | UTF-8 bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| CMG | 28241 / 270 | 89833a76cf0624811b21baf93df3865e49f9baee3410797d3724f652fc1a596d | f76aaa45a78d21e7945bff08bfd359a4f76eae20 |
| CMG review | 45425 / 270 | 634baacf81b44d894c4e24ec7b1872e9326fa7cd74754c59f04670883c091416 | b7be4195784198a618d191fe4cfea0d24500658c |
| OP | 34951 / 313 | c68926d8281fa4637ccd724d2102a17cd93337c51c586846069017acf705a971 | ee24cb9e12350e440852fe6e045462b85e7a5ab5 |
| NPM | 31057 / 275 | 67ddb8b467fd0076288a76622805cd14742ba9494510cff122f04cd301e97e12 | 2b249ccc73fcafde0c29a4ff00b9e5a721e856c4 |
| PB | 22517 / 290 | ce151e3859523a91815a3ee22dfc0b795c11902458e5c572e7a050737f7f7905 | b3441f980238beaf1e1d6c2eb121acb93831e04e |

The external primary sources were consulted only at the bounded scopes in Section 6: the fractional Gaussian field survey, https://arxiv.org/pdf/1407.5598, and Chen–Kim–Song, https://rsong.web.illinois.edu/pages/phkds.pdf. Their full contents are not archived or claimed as completely read here. Source inspection is distinct from executing a checker, from a new independent review, and from a publication act.
