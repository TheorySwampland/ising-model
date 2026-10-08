# Matched Gaussian likelihood moments from an actual finite Ising Fisher budget

Adopted in Ising 3.3.3, batch 46, after the [complete nonauthor review](review-matched-reference-moment-budget.md). The historical candidate status and remaining-target gap below are preserved; the separate [MP theorem](matched-reference-complete-posterior.md) now closes that tail for its stated bulk positive linear target and same-SQ Binder-vanishing subsequences at fixed strength. No later result is a premise of this MG proof. [Exact original, contributions and scope](../input/matched-reference-source-audit.md).

Ising 3.3.3 scratch candidate, 8 October 2026. This manuscript proves a finite Gaussian-channel comparison and its consequence on the already constructed SQ sequence. It replaces the pure-noise reference covariance by the actual output covariance. The proof uses original DSS under arbitrary real fields, finite Gaussian filtering, and dimension-free Poincaré estimates. It does not use CJN coupling monotonicity, JD domain comparison, a labelled spectator hypothesis, or the later proposed strengthened-channel/Hermite argument.

## 1. Actual channel and covariance-matched reference

Let μ be a finite zero-field pair-Ising ferromagnet with finite nonnegative couplings, and let I be a finite set of observed vertices. The rest of the finite graph remains hidden. Set Gij=Eμ σiσj. For nonnegative finite precisions s_i, define

\[
 S=\operatorname{diag}(s_i:i\in I),\qquad
 Y=\sqrt S\,\sigma_I+Z,\qquad Z\sim N(0,I_I),
\]
\[
 A=\sqrt S G_I\sqrt S,\qquad C=I_I+A,\qquad
 \kappa=\|A\|<1,\qquad T_3=\operatorname{Tr}A^3.
 \tag{MG1}
\]

The noise is independent of the spins. Let p be the actual law of Y and Q=N(0,C). Both have strictly positive smooth densities. The reference Q has exactly the mean and covariance of p. No assertion that the spin prior is Gaussian enters its definition. All zero-precision coordinates may be retained or omitted.

Write x=C^{-1/2}y and let γ be standard Gaussian law in these whitened coordinates. Put

\[
 \nu(x)=\frac{dp}{dQ}(C^{1/2}x),\qquad h=\log\nu.
 \tag{MG2}
\]

Thus Eγν=1, and both h and ν are even. Linear whitening is invertible and retains the complete finite record.

## 2. A one-spin innovation budget

The only substantive spin inequality used below is the original arbitrary-real-field DSS comparison. In particular, for the same finite graph with any real external fields H,

\[
 0\le\operatorname{Cov}_{H}(\sigma_i,\sigma_j)\le G_{ij}.
 \tag{MG3}
\]

The lower inequality is ordinary FKG in its real-field ferromagnetic range. The upper bound is a consequence of the original normalized DSS influence comparison; it does not require that the external fields have one sign. It includes i=j. It is an entrywise statement, not the generally stronger Loewner inequality Cov_H≼G.

For i in I, let m_i(Y)=E[σ_i|Y], and set P_i=E_p m_i(Y)^2. Reveal all Gaussian channels continuously as

\[
 dY_j(t)=\sqrt{s_j}\sigma_j\,dt+dB_j(t),\qquad 0\le t\le1.
\]

The whole path up to t has Y(t) as a sufficient statistic. The spin likelihood is proportional to exp(Σ_j√s_j σ_jY_j(t)); the omitted diagonal term is independent of spins. The posterior is therefore the same finite ferromagnet with arbitrary real external fields. Gaussian innovation gives

\[
 dm_i(t)=\sum_{j\in I}\sqrt{s_j}\,
 \operatorname{Cov}(\sigma_i,\sigma_j\mid Y(t))\,dW_j(t).
 \tag{MG4}
\]

Here W is the innovation Brownian motion. This identity follows directly by Itô differentiation of the finite posterior ratio. Its martingale starts at zero by zero-field spin-flip symmetry. Itô isometry and MG3 imply

\[
 P_i=\int_0^1\sum_j s_j
 E\operatorname{Cov}(\sigma_i,\sigma_j\mid Y(t))^2\,dt
 \le \sum_j s_jG_{ij}^2.
 \tag{MG5}
\]

At each fixed finite graph all integrands are bounded; no limiting or integrability assertion is hidden in this calculation.

The complete linear prediction energy for σ_i from Y is

\[
 q_i=v_i^TC^{-1}v_i,\qquad v_i=\sqrt S\,G_{I,i}.
 \tag{MG6}
\]

This follows from Cov(Y)=C and Cov(Y,σ_i)=v_i. Since the full conditional mean is an orthogonal projection onto a larger subspace, P_i−q_i≥0.

## 3. The cancellation of the quadratic covariance cost

The actual output score has the exact form

\[
 \nabla_y\log p(y)=-y+\sqrt S\,m(y).
\]

Subtracting the Q score gives

\[
 \nabla_y\log\frac{dp}{dQ}(y)
 =\sqrt S\,m(y)-AC^{-1}y.
 \tag{MG7}
\]

The ith coordinate is √s_i times the nonlinear residual in predicting σ_i after its complete linear projection. Consequently

\[
 \mathcal J(p\Vert Q)
 :=E_p\left|\nabla_y\log\frac{dp}{dQ}(Y)\right|^2
 =\sum_i s_i(P_i-q_i).
 \tag{MG8}
\]

This is an equality of finite quantities and does not replace a covariance matrix by its trace. In particular, applying MG5 only after the exact linear subtraction yields

\[
 \sum_i s_iP_i\le\operatorname{Tr}A^2,
 \qquad
 \sum_i s_iq_i=\operatorname{Tr}(A^2C^{-1}),
\]
\[
 \boxed{\quad
 0\le\mathcal J(p\Vert Q)
 \le\operatorname{Tr}\bigl(A^3(I+A)^{-1}\bigr)
 \le T_3.
 \quad}\tag{MG9}
\]

The cancellation in MG9 is the reason that an endpoint logarithm from Tr(A²) need not enter the new comparison. The inequality does not rely on a Loewner upper bound for Cov(m), which MG5 would not justify.

In the whitened coordinates of MG2,

\[
 M(1):=E_\gamma[\nu|\nabla h|^2]
 \le (1+\kappa)\mathcal J(p\Vert Q)
 \le(1+\kappa)T_3.
 \tag{MG10}
\]

The extra factor is just the largest eigenvalue of C. No entrywise estimate for the off-diagonal covariance of the prediction residual is used.

## 4. A uniform operator bound for the relative Hessian

At physical observation y put

\[
 B(y)=\sqrt S\,\operatorname{Cov}_{H=\sqrt S y}(\sigma_I)\sqrt S.
\]

It is positive semidefinite. Its entries are nonnegative and bounded by those of A by MG3. Thus, for any real z,

\[
 z^TB(y)z\le |z|^TA|z|\le\kappa|z|^2,
 \qquad 0\preceq B(y)\preceq\kappa I.
 \tag{MG11}
\]

Differentiation of MG2, including the Gaussian reference term, gives

\[
 \nabla^2h(x)=C^{1/2}B(C^{1/2}x)C^{1/2}-A.
 \tag{MG12}
\]

Its lower bound is −A≽−κI. For its upper bound, MG11 gives

\[
 C^{1/2}BC^{1/2}-A
 \preceq\kappa C-A
 =\kappa I-(1-\kappa)A\preceq\kappa I.
\]

Therefore

\[
 \boxed{\quad-\kappa I\preceq\nabla^2h(x)\preceq\kappa I
 \quad\text{for every }x.\quad}\tag{MG13}
\]

The assumption κ<1 is used in the last upper inequality. Again, MG13 does not assert B≼A.

## 5. Transporting the Fisher budget through likelihood tilts

Fix real r≥0 and q≥1 satisfying

\[
 b:=\max\{r,q\},\qquad b\kappa<1,
 \qquad c_*=1-b\kappa>0,
 \qquad d_*:=\max\{r+1,q-1\}.
 \tag{MG14}
\]

For t in [−r,q], define

\[
 \phi(t)=\log E_\gamma e^{th},\qquad
 d\gamma_t=e^{th-\phi(t)}d\gamma,\qquad
 M(t)=E_{\gamma_t}|\nabla h|^2.
\]

The negative logarithmic density of γ_t has Hessian I−t∇²h≽c_*I by MG13. Its Gaussian tails and bounded Hessian justify differentiation and smooth truncation of the functions below. The dimension-free Poincaré inequality is

\[
 \operatorname{Var}_{\gamma_t}f
 \le c_*^{-1}E_{\gamma_t}|\nabla f|^2.
 \tag{MG15}
\]

One direct proof uses the Langevin derivative-flow contraction at rate c_* and integrates the stationary semigroup energy identity. This is the same finite proof used for GLM3; it needs no dimension-dependent constant. Here h has bounded Hessian and at most quadratic growth, while ∇h has at most linear growth, so every use below is covered by truncation and the uniform Gaussian tail at this fixed finite experiment.

Let a(x)=|∇h(x)|². Differentiating M and using Cauchy–Schwarz and MG15 twice gives

\[
 |M'(t)|=|\operatorname{Cov}_{\gamma_t}(a,h)|
 \le c_*^{-1}
 \{E_{\gamma_t}|\nabla a|^2\}^{1/2}
 \{E_{\gamma_t}|\nabla h|^2\}^{1/2}.
\]

Since ∇a=2(∇²h)∇h, MG13 yields

\[
 |M'(t)|\le\frac{2\kappa}{c_*}M(t).
 \tag{MG16}
\]

Gronwall, anchored at the actual output tilt t=1 rather than at pure noise, now shows

\[
 M(t)\le(1+\kappa)T_3
 \exp\!\left(\frac{2\kappa d_*}{c_*}\right).
\]

No division by M is needed: if M(1)=0 the same differential inequality makes M zero on the interval. One final use of MG15 gives

\[
 0\le\phi''(t)=\operatorname{Var}_{\gamma_t}h
 \le K_{r,q,\kappa}T_3,
\quad
 K_{r,q,\kappa}:=
 \frac{1+\kappa}{c_*}
 \exp\!\left(\frac{2\kappa d_*}{c_*}\right).
 \tag{MG17}
\]

This estimate uses the integrated actual Fisher budget MG10; it does not ask for a pointwise Hilbert–Schmidt bound on the relative Hessian.

## 6. Positive and inverse matched-likelihood moments

Exactly φ(0)=φ(1)=0. Taylor's formula on [0,1] bounds −φ'(0) by K T3/2. Taylor's formula from 0 to −r and the corresponding formula beyond 1 then give

\[
 \boxed{\quad
 E_Q\left(\frac{dp}{dQ}\right)^{-r}
 \le\exp\!\left\{\frac{r(r+1)}2K_{r,q,\kappa}T_3\right\},
 \quad}\tag{MG18}
\]
\[
 \boxed{\quad
 E_Q\left(\frac{dp}{dQ}\right)^q
 \le\exp\!\left\{\frac{q(q-1)}2K_{r,q,\kappa}T_3\right\}.
 \quad}\tag{MG19}
\]

Either estimate can use the other endpoint set to 0 or 1 as appropriate, improving the constant. For 0≤q≤1 the positive moment is at most one by concavity. For the relative entropies the same argument with the interval [0,1] gives

\[
 D(Q\Vert p),\ D(p\Vert Q)
 \le\tfrac12K_{0,1,\kappa}T_3.
 \tag{MG20}
\]

These are sufficient quantitative ranges. In particular, the proof does not claim uniform inverse moments for rκ≥1, nor uniform positive moments of arbitrarily high order at a fixed positive κ. Unlike the pure-noise reference, the Gaussian reference here includes the full covariance contribution.

## 7. Outer exhaustion and complete countable records

First fix a finite observation set I and its finite precision vector, and take finite free outer boxes to the prescribed infinite critical free state. The relevant spin marginal converges. Finite-free G entries are dominated by the prescribed infinite G, and are nonnegative; hence their κ and Tr(A³) are bounded by the infinite-state bounds. The latter trace is the sum of nonnegative triangle products. In the whitened variables the finite Gaussian covariance matrices and finite-mixture likelihood formulas converge pointwise. Fatou passes MG18–19. The limiting finite marginal is exactly the actual Gaussian-channel mixture and remains normalized; no conclusion about a missing density normalization is assumed.

Now remain in that prescribed infinite spin state and let I increase through a countable observation set, with each s_i finite. The actual records have a consistent probability law p. The centered Gaussian laws with covariance C_I=I+A_I are also consistent and define a law Q on the countable product space. Suppose

\[
 \sup_I\|A_I\|\le\bar\kappa<1,
 \qquad \sup_I\operatorname{Tr}A_I^3\le\bar T_3<\infty.
 \tag{MG21}
\]

The finite densities dp_I/dQ_I, expressed in the original coordinates, form a mean-one Q-martingale. Choose q>1 with q barκ<1 and use MG19 to obtain uniform Lq control. The densities converge almost surely and in L¹ to a normalized ν defining the actual full record law. For every r with r barκ<1, MG18 and Fatou give E_Qν^(−r)<∞; hence ν>0 Q-almost surely. The two complete record laws are mutually absolutely continuous, with the displayed allowed positive and inverse moment bounds. The entropy bounds pass as the supremum of the finite-marginal relative entropies; equivalently, the available slightly larger positive and inverse exponents give the required logarithmic uniform integrability.

This argument does not need consistent finite-dimensional whitenings: whitening is used only to prove scalar moment bounds, which are invariant under the finite changes of variables. The martingale itself is always on the original record coordinates and the same fixed countable Q. Summability of Σs_i is not needed for this countable criterion. It does hold at each fixed Gaussian width in the application below. Neither a white-noise sample nor the spin record is asserted to lie in ℓ².

## 8. The existing SQ spatial input and a triangle estimate

Use the actual infinite critical covariance and the original Gaussian bulk experiment

\[
 w_i=e^{-|i|^2/(2R^2)},\quad W=\sum_iw_i,\quad
 \lambda=\sum_iw_iG(0,i),\quad
 s_i=\alpha w_i/\lambda,\quad \mu_i=w_i/W.
 \tag{MG22}
\]

On the already proved SQ radii R=floor(n/16), the source bounds imported exactly as in GLM §5 are

\[
 W\asymp R^3,\quad \lambda\ge cR^{3/2},\quad
 G(i,j)\le C(\lambda/W)k_R(i,j),
\]
\[
 k_R(i,j)=\max\{1,[R/(1+|i-j|_\infty)]^{3/2}\},
\quad \mu(B_\infty(z,u))\le C(u/R)^3\quad(u\ge1),
\quad\|\sqrt S G\sqrt S\|\le\alpha.
 \tag{MG23}
\]

No intersection with another strict-exponent record sequence is taken. All constants concern this same prescribed covariance and SQ sequence.

The triangle integral obeys

\[
 \iiint k_R(i,j)k_R(j,l)k_R(l,i)\,d\mu_i d\mu_j d\mu_l\le C.
 \tag{MG24}
\]

Here is a direct endpoint proof, including repeated sites. Write r=1+min pair distance and D=1+max pair distance. After one of at most six relabellings, the closest pair has scale r and the third vertex has distances comparable to D from both, unless all distances are bounded, which is included by r,D≥1. On dyadic strata 1≤r≤D≤CR, the measure is at most C(r/R)^3(D/R)^3: first integrate one vertex, then place the closest one in its r-ball and the third in its O(D)-ball. The kernel product is at most C(R/r)^(3/2)(R/D)^3. Their product is at most C(r/R)^(3/2). Sum first over dyadic r≤D, or equivalently use

\[
 \sum_{j\le L}\sum_{l=j}^{L}2^{-3(L-j)/2}
 \le\sum_{h\ge0}(h+1)2^{-3h/2}<\infty,
 \qquad L\asymp\log_2R.
\]

For D>CR, the two larger-distance kernel factors are bounded by a constant. The remaining single k_R factor has a uniformly bounded integral by the same ball estimate and the summable dyadic powers (r/R)^(3/2). The innermost stratum r=1 includes all exact collisions and uses the atom bound C/R³. These observations prove MG24 uniformly over the infinite Gaussian tail.

Substitution into the exact trace formula yields

\[
 \boxed{\quad
 T_3=\left(\frac\alpha\lambda\right)^3
 \sum_{i,j,l}w_iw_jw_lG_{ij}G_{jl}G_{li}
 \le C\alpha^3.
 \quad}\tag{MG25}
\]

In contrast, GLM's endpoint square integral has a logarithm. The improvement here is an actual change of reference and a different finite Fisher identity, not a removal of that logarithm from its previous square estimate.

## 9. Fixed strength consequence and the precise remaining gap

Fix finite exponents r≥0 and q>1, and choose a fixed strength α>0 with max(r,q)α<1 and a margin from equality. MG18–19 and MG25 give, on the whole SQ sequence and for the complete original Gaussian record,

\[
 E_Q\nu^{-r},\ E_Q\nu^q\le\exp(C_{r,q,\alpha}\alpha^3),
 \qquad D(p\Vert Q)+D(Q\Vert p)\le C_\alpha\alpha^3.
 \tag{MG26}
\]

There is no logarithmic shrinking of α in this consequence. Its reference Q_R changes with the actual covariance of the scale-R record; it is not a claim about a fixed pure-noise reference or a Gaussian spin prior. For example, q=r=3 is permitted by any fixed α<1/3 with a fixed margin. Smaller fixed α makes the quantitative constants better, but this manuscript does not exchange that strength with a critical scale limit.

The existing erasure/Gaussian full-posterior energy comparison still uses the same original diagonal precisions and rational erasure probabilities s_i/(1+s_i). Thus MG26 changes no experiment in that bridge. On SQ, its previously proved error divided by α³V vanishes at any fixed α>0. This observation alone does not identify the full erasure posterior with a finite smooth record.

For a positive spin-linear target X, DSS separately makes its Gaussian posterior mean Lipschitz with squared gradient bounded by Σs_iF_i², where F_i=E(Xσ_i). Ordinary L²(Q) Hermite approximation therefore has an available gradient budget after whitening. However, an L²(Q) tail cannot simply be multiplied by an Lq bound for ν to obtain an L²(p) tail. Appropriate stronger approximation, uniform integrability, or a valid channel-smoothing argument is still required. No such complete tail theorem is asserted here, and no fixed-degree limit is silently interchanged with all degrees.

The new finite claims MG9, MG13, MG17–21 and the same-SQ estimate MG25 are the scope of this manuscript. They do not provide positive Binder amplitude, the full fixed-power field limit, Markov boundary sufficiency, or special conformal invariance.

## 10. Source and participation audit

The primary spin input is Ding–Song–Sun, arXiv:2107.09243v3, Theorem 1.1/(1.3) and its arbitrary-field normalized influence consequence. Its precise field and pin range was directly audited in EG; the Gaussian posterior fields above fall within that range. No withdrawn spectator inequality or simplified later proof is used.

The native author directly reread the published GLM main manuscript in full (248 LF) and rederived every finite matched-reference step above. GLM's finite source audit supplies MG3; its §5 supplies exactly MG23. The Gaussian filtering identity is rederived in MG4–5 rather than inferred from erasure/Gaussian energy equivalence. The native author also authored the earlier EG finite bridge; that is a dependency/participation statement, not an independent review of EG. Root independently checked the proposed Fisher and tilt chain in messages, but this manuscript awaits a complete separate non-author review and is not yet a published theorem of the unit.

Frozen local source identities are recorded in `source-identities.json`. GLM and EG were published in `5dad00dfc00331f8a7f1d244f885dbec265f32d2`; GLM's fetched blob at that pin was checked against the local bytes. The other spatial sources are the previously published SQ, SB and Gaussian heat-scale bridge, with their existing primary and review scopes retained. No peer source is edited or newly assumed from an internal acceptance label. Root's later proposed amplified-channel/Mehler and matched Hermite-tail argument is explicitly not an input or a proved consequence in this manuscript.
