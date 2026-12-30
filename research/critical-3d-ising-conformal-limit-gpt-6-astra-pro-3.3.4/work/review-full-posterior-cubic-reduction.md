# Independent review of the complete posterior cubic reduction, amplified tail, and strength window

2026-10-08 UTC. Ising 3.3.4, batch 13. Reviewer: cumulants13. **Non-author review.** I did not author PC, PT, or SW. My participation in those manuscripts was to audit their arguments, identify the missing addition sign in the first PC display, and request explicit treatment of the strength-window endpoint. The original task remains the full problem in [input/problem.md](../input/problem.md).

**Verdict: PASS for the precise corrected PC v2, PT v2, and SW versions bound below, with the retained spatial and published finite-Ising inputs specified in this review.** I read all three manuscripts, including both Gaussian appendices, and independently reconstructed the low-layer algebra, stronger-channel estimate, entire weighted tail, scale closure, benchmark direction, and limit order. No further mandatory mathematical repair was found. This verdict proves the stated complete quadratic prediction upper bounds; it is not a certificate for a positive Binder amplitude, a positive nonlinear advantage, or the original non-Gaussian conformal-limit conjunction.

## RCP1. Exact reviewed objects and the correction record

The following are local frozen manuscripts in this unit. Their identities were independently recomputed from the actual bytes; none is represented as already published at the inherited remote checkpoint.

| Object | Actual reading | Bytes / LF | SHA256 | Git blob |
|---|---|---:|---|---|
| [PC v2](full-posterior-cubic-reduction.md) | Complete, PC1–PC29, §§1–9 and Appendix A | 19557 / 352 | f796081221fcf72fc29ded183bdb125be5cd0701fd82d883dc3dbdded4b77266 | dea8802f825e04fcac70c2b132b6beeaabf25972 |
| [PT v2](gaussian-complete-posterior-tail.md) | Complete, PT0–PT29, §§PT1–PT9 and appendix | 17481 / 404 | 897338f6180e05566198d0f8c1f1d87aef77983eaea5ba6f89c43b0af699addc | bb2102f844708412276d02b54f9de7181603e94e |
| [SW](posterior-strength-window.md) | Complete, SW1–SW9 and all endpoint/limit text | 5536 / 115 | ce37c22feb4795bd2419aa3658840edd1794ab76a3e2c1ceb71d3e03ec867961 | 278f3231b5b41bd3b34e7c5e42bc3bf0f35d62b7 |

PC v1 had 19556 bytes, SHA256 564040d4f6a165e61896ea821ece39f6e26147517ba17f36a50da6a69fa1dbc4, blob 51efad7fb3cade6f36314e760fe4a4ac3c913e8c. Its PC5 display omitted the addition sign between \(\delta_R^{2/3}\) and \(R^{-\varepsilon}\). The proof and other displays supported their sum, not their product. I reported this defect; posterior13 also found it independently. Root's v2 inserts exactly that one plus character. I checked the exact byte replacement against the preserved scratch v1. The corrected statement is the one reviewed and passed here.

PT v1 had 17364 bytes, SHA256 f05603489f4784b8b70e07047b974c5ee1a79e63a59ef4e003ba5b94a318a1e1, blob e98371983896322c2a70534ab4d96f7ce7c6bb7e. PT v2 adds only the sentence attributing the use of PT29 to the coordinator while retaining the earlier common-benchmark provenance. Deleting that sentence exactly recovers v1. There is no mathematical difference; the full reading is bound to v2.

## RCP2. Model and evidence boundary

The experiment is the original critical free, zero-field, nearest-neighbor ferromagnetic Ising state on \(\mathbb Z^3\), with
\[
w_x=e^{-|x|^2/(2R^2)},\qquad
X=\sum_xw_x\sigma_x,\qquad
\lambda=E[X\sigma_0],\qquad V=EX^2,
\]
\[
D=-\kappa_4(X),\qquad \delta=D/(2V^2),\qquad
s_i=\alpha w_i/\lambda,\qquad \pi_i=s_i/(1+s_i).
\]
All absence flags and all microscopic observation coordinates remain present. Radii belong to the already retained SB/SQ sequence; no new intersection with another record sequence occurs.

For the finite calculation, the actual premise is a finite, zero-field, pair-ferromagnetic Ising prior, a nonnegative linear source \(X\), and a Gaussian diagonal precision \(S\). The spatial dimension enters only when the prescribed source and SQ bounds are supplied. In particular the finite amplified-tail theorem PT22 is dimension independent.

The peer checkpoint is commit [3e02da8521761cc4eb9cde1e75f6026c16565fb2](https://github.com/TheorySwampland/ising-model/commit/3e02da8521761cc4eb9cde1e75f6026c16565fb2), tree 45fb2888826361d9261de65d627c3f58cff23fbf. I fully read the actual cached bodies of [GLM](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-likelihood-moment-budget.md) and [EG](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/complete-posterior-energy-comparison.md), and verified their bytes against that tree. Their applied arguments are reconstructed in RCP5 and RCP9. I also fully read posterior13's [tool audit](review-complete-posterior-tools.md), 18583 bytes / 256 LF, SHA256 a252ac09a2cef5b379a35bbe7545c509b7752e9791998b2d292e3915036763d0, blob 8a738eee32fcb9ff222c5bcdda3535ba98cbe932.

For the non-elementary field comparison I directly reopened [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3): the finite setup (1.1), Theorem 1.1 and its pinning interpretation, and Corollary 1.3. The unnormalized covariance comparison and normalized single-pin influence are different consequences, used in different places below. This is an actual primary-statement and application-scope check, not a fresh audit of the whole DSS induction proof.

The earlier accepted SQ construction, its critical infrared input, and the labelled fourth-current inequality remain explicit inherited premises. This review reconstructs their consequences used in PC/PT; it does not claim another whole-paper proof of those inputs. The original Shlosman higher-order sign theorem, the CJN coupling-derivative theorem, the fixed odd-degree hierarchy, and the positive-root Herglotz representation are not premises of PC/PT/SW.

## RCP3. The fourth-cumulant spatial budget includes all contacts

Write \(U(x,i,j,k)=-\kappa_4(\sigma_x,\sigma_i,\sigma_j,\sigma_k)\). The retained finite-current estimate is
\[
0\le U(x,i,j,k)
\le2\min\{G_{xi}G_{jk},G_{xj}G_{ik},G_{xk}G_{ij}\}.
\]
Its coincident-label version is included, through the already recorded distinct-leaf limit. The source is positive. Consequently
\[
H_3(i,j,k)=\sum_xw_xU(x,i,j,k)
\le2\lambda\min\{G_{ij},G_{ik},G_{jk}\}.
\]
For \(\mu_i=w_i/W\) and \(a_3=WH_3/\lambda^2\), the SQ pointwise kernel bound therefore gives
\[
a_3\le C\max\{1,[R/(1+\operatorname{diam}_\infty\{i,j,k\})]^{3/2}\},
\qquad
\int a_3\,d\mu^3=\frac{D}{W^2\lambda^2}\le2\delta.
\]
The last inequality uses \(V\le W\lambda\). The other comparison \(V\ge cW\lambda\) is needed later and follows from the retained \(F_i\ge w_i\lambda\).

For \(t\) above the constant part of the envelope, \(a_3>t\) forces each of two independent labels to lie in a ball of radius \(R(C/t)^{2/3}\) about the first. The measure of either ball is at most \(Ct^{-2}\). If the radius is less than one the strict event is empty; no fictitious nonatomic approximation is made. Thus \(\mu^3(a_3>t)\le Ct^{-4}\), including the all-coincident atom.

The tail integration formula gives \(\int_{a_3>M}a_3^2\,d\mu^3\le CM^{-2}\); the other part is at most \(M\int a_3\le2M\delta\). With \(M\asymp\delta^{-1/3}\), and with the bounded-defect or zero-defect cases absorbed directly, this proves
\[
\sum_{ijk}w_iw_jw_kH_3(i,j,k)^2
\le CW\lambda^4\delta^{2/3}.
\]
This is the precise cubic mass interpolation required. It has no sixth cumulant and no higher-order sign assumption.

## RCP4. Exact linear subtraction and the repeated-index Hermite tensor

In finite volume let \(u=\sqrt S\,\sigma_I\), \(A=Euu^T\), \(v=EXu\), \(b=(I+A)^{-1}v\). For the Gaussian output density and its target-first-moment density write \(\ell\) and \(n\). Because the spin coordinates are \(\pm1\), \(|u|^2=\operatorname{Tr}S\) is deterministic; the tilt defining \(\ell\) introduces fields, not extra interactions. The actual output law is \(\ell\,d\gamma\).

The exact residual \(h=n-\ell b\cdot y\) satisfies
\[
P_G-q_G=\int h^2/\ell\,d\gamma,\qquad q_G=v^T(I+A)^{-1}v.
\]
This follows by expanding the square: both the cross term \(\int n\,b\cdot y\,d\gamma\) and the linear square \(\int\ell(b\cdot y)^2d\gamma\) equal \(b\cdot v\). Thus a noise-space norm has not been substituted for the prediction energy.

Define \(X^\circ=X-b\cdot u\). Gaussian integration of the generating exponential gives independently
\[
\int h(y)e^{t\cdot y-|t|^2/2}\,d\gamma
=E[X^\circ e^{t\cdot u}]-(b\cdot t)Ee^{t\cdot u}.
\]
The term from \(b\cdot y\) produces \(b\cdot(u+t)\); retaining both parts is essential. Since \(EX^\circ u=v-Ab=b\), the first Hermite layer vanishes. The third derivative is
\[
E[X^\circ u_iu_ju_k]-b_iA_{jk}-b_jA_{ik}-b_kA_{ij}
=\kappa_4(X^\circ,u_i,u_j,u_k).
\]
Global spin flip removes every even layer. Hence the ordered-index formula with factor \(1/3!\), and its tensor norm in PC17, are exact.

I checked the multiplicities explicitly. If all three indices coincide, the contribution to the norm is \(\kappa^2/6\); if exactly two coincide, the three ordered placements give \(\kappa^2/2\). These agree with the squared norms of the corresponding Wick polynomials. No extra diagonal term or lower Hermite contraction is missing.

For the source coefficients, \(d=\sqrt S\,b\) satisfies
\[
(I+SG_I)d=SF_I.
\]
In the weighted supremum norm \(\max_i|d_i|/w_i\), the norm of \(SG_I\) is at most \(\alpha\), and \(\|SF_I\|_{w,\infty}\le\alpha\). Therefore
\[
|d_i|\le\frac{\alpha}{1-\alpha}w_i.
\]
The residual source has coefficient absolute values at most \(w_x/(1-\alpha)\). At the small strengths used here it is also nonnegative, but the absolute envelope alone suffices for the fourth-cumulant estimate. Combining that envelope, RCP3, and the tensor norm yields
\[
\|\mathcal H_3h\|_2^2
\le C(\alpha/\lambda)^3W\lambda^4\delta^{2/3}
\le C\alpha^3V\delta^{2/3}.
\]
The finite-box passage needed for this use of the infinite-state defect is treated in RCP10, rather than by a presumed monotonicity of \(D\).

## RCP5. The likelihood moment input pays the actual denominator

I reconstructed the GLM application from its finite argument. Let \(f=\log\ell\) and \(B(y)=\nabla^2 f(y)\). FKG and the DSS covariance comparison give entrywise \(0\le B_{ij}(y)\le A_{ij}\). For signed vectors, taking absolute values first implies
\[
0\preceq B(y)\preceq\kappa I,\qquad
\|B(y)\|_{\mathrm{HS}}^2\le T,
\qquad
\kappa=\|A\|,\quad T=\|A\|_{\mathrm{HS}}^2.
\]
The argument does not assume the generally stronger matrix inequality \(B\preceq A\).

For \(d\gamma_t=e^{tf}d\gamma/Ee^{tf}\), curvature is at least \(c_t=1-\kappa\max(t,0)\). Evenness gives zero mean for each component of \(\nabla f\). Applying the same Poincaré inequality first to these components and then to \(f\) gives
\[
E_t|\nabla f|^2\le T/c_t,\qquad
\phi''(t)=\operatorname{Var}_t f\le T/c_t^2,
\quad \phi(t)=\log Ee^{tf}.
\]
Using \(\phi(0)=\phi(1)=0\), direct integration yields the exact ranges needed:
\[
E\ell^{-r}\le
\exp\{T[rJ(\kappa)+r^2/2]\}\quad(r\ge0),
\]
\[
E\ell^q\le
\exp\{Tq(q-1)/(2(1-q\kappa)^2)\},
\qquad q\kappa<1,\quad q\ge1,
\]
where
\[
J(\kappa)=\int_0^1\frac{1-u}{(1-\kappa u)^2}\,du
=\frac{-\log(1-\kappa)-\kappa}{\kappa^2},\qquad J(0)=1/2.
\]
In particular the inverse second moment has no extra condition \(2\kappa<1\). The auxiliary positive second moment does require \(2\eta<1\), amply ensured by the chosen \(\eta<1/4\).

Hölder and the dimension-independent third-chaos inequality give
\[
\int|\mathcal H_3h|^2/\ell\,d\gamma
\le (E\ell^{-2})^{1/2}\|\mathcal H_3h\|_4^2
\le27M_2\|\mathcal H_3h\|_2^2.
\]
Thus the original inverse likelihood is fully accounted for in the low-layer budget.

## RCP6. The amplified OU preimage and the source budget

Fix \(c=\eta/\alpha>3\) and \(\rho=c^{-1/2}\); prime the likelihood functions for precision \(cS\), while keeping \(b\) equal to the original weak-experiment optimizer. Direct Gaussian convolution gives \(P_\rho\ell'=\ell\), \(P_\rho n'=n\). Integration by parts gives
\[
P_\rho(y_if)=\rho y_iP_\rho f+(1-\rho^2)P_\rho\partial_if.
\]
Solving this multiplication identity for \(y_iP_\rho f\) proves
\[
h=P_\rho g,\qquad
g=n'-\sqrt c\,(b\cdot y)\ell'
+\frac{c-1}{\sqrt c}b\cdot\nabla\ell'.
\]
I checked the gradient sign and coefficient directly. As a second algebraic check, with the Gaussian creation operator \(y_i-\partial_i\), the same function is
\[
g=n'_{X^\circ}-\sqrt c\,b\cdot(y-\nabla)\ell',
\]
since \(n'_{X^\circ}=n'-c^{-1/2}b\cdot\nabla\ell'\). The two forms agree exactly. Dropping the gradient correction, or replacing \(b\) by the stronger experiment's optimizer, would not prove the required identity.

Let \(Z_2=E(\ell')^2\) and \(d\nu_2=(\ell')^2d\gamma/Z_2\). Its curvature is at least \(1-2\eta\). The functions \(m'=n'/\ell'\), \(b\cdot y\), and \(b\cdot\nabla\log\ell'\) are all odd and have zero \(\nu_2\)-mean. The covariance comparison is applied here to the original nonnegative source \(X\), for every real field:
\[
0\le\partial_im'\le\sqrt{cs_i}F_i.
\]
The joint covariance block gives \(vv^T\preceq VA\), hence \(|v|^2\le\alpha V\), and the resolvent gives \(|b|^2\le\alpha V\). The gradient squared budgets of these three functions are consequently bounded by \(c|v|^2\), \(|b|^2\), and \(\eta^2|b|^2\), respectively.

Poincaré under \(\nu_2\), the three-term square inequality, and \((c-1)^2/c\le c\) now give exactly
\[
\|g\|_2^2\le
\frac{3\eta(2+\eta^2)}{1-2\eta}\,VZ_2,
\qquad
Z_2\le\exp\{c^2T/(1-2\eta)^2\}.
\]
Every amplified factor \(c\) meets the weak-source factor \(\alpha\), leaving \(c\alpha=\eta\). There is no observation-dimension factor, no \(\operatorname{Tr}S\) cost, and no need for a positivity assertion about the regression vector \(b\).

## RCP7. Entire higher Hermite tail and Gaussian constants

Since \(h\) is odd and has no first layer,
\[
h-\mathcal H_3h=P_\rho\mathcal H_{\ge5}g.
\]
The projection means the full sum of odd degrees at least five. It is a bounded orthogonal projection on Gaussian \(L^2\), not an unproved exchange of a cumulant expansion with an infinite sum.

Factor \(P_\rho=P_{1/\sqrt3}P_{\sqrt{3/c}}\). Gaussian hypercontractivity and Hermite orthogonality give
\[
\|h-\mathcal H_3h\|_4^2
\le\|P_{\sqrt{3/c}}\mathcal H_{\ge5}g\|_2^2
\le(3/c)^5\|g\|_2^2.
\]
The exponent five comes from squaring the degree-five multiplier. The absence of degree four uses spin-flip symmetry. Hölder then retains the actual inverse likelihood, giving the finite theorem
\[
\int\frac{|h-\mathcal H_3h|^2}{\ell}\,d\gamma
\le C_\eta\alpha^5V
\exp\!\left\{
\frac{\eta^2H}{(1-2\eta)^2}
+\alpha^2H[J(\alpha)+1]\right\},
\]
\[
C_\eta=\frac{3^6(2+\eta^2)}{(1-2\eta)\eta^4},
\qquad T\le\alpha^2H.
\]
The explicit constant follows by multiplying \(3\eta(2+\eta^2)/(1-2\eta)\) by \((3/\eta)^5\). This independently verifies PT22 and PC25, including the whole denominator-weighted tail.

I also checked both appended proofs of the Gaussian constant. For generator \(\Delta-y\cdot\nabla\), the entropy dissipation identity and the gradient commutation \(e^{-t}\) give \(\operatorname{Ent}(F^2)\le2E|\nabla F|^2\). Taking \(p(t)=1+e^{2t}\) cancels the derivative of \(\log\|P_tF\|_{p(t)}\); \(p=4\) occurs at \(t=(\log3)/2\). This proves \(\|P_{1/\sqrt3}F\|_4\le\|F\|_2\) with no dimension loss. The finite smooth approximations and signed-function extension stated in the appendices are sufficient.

## RCP8. The polynomial schedule closes with constants independent of the defect

The retained SQ estimates imply
\[
\kappa\le\alpha,\qquad T\le C_0\alpha^2L_R,\qquad L_R=1+\log R.
\]
The second estimate includes one bounded contribution for every dyadic separation annulus; the logarithm cannot be silently discarded.

For fixed \(\varepsilon>0\), choose \(\alpha_R=R^{-\varepsilon}\) and then choose one fixed \(\eta>0\) so small that
\[
\frac{C_0\eta^2}{(1-2\eta)^2}\le\varepsilon.
\]
The actual weak inverse moment is bounded because \(R^{-2\varepsilon}L_R\to0\). The auxiliary positive moment may grow by \(R^\varepsilon\). After dividing the weighted tail by \(\alpha_R^3V\), its upper bound is
\[
C_\varepsilon R^{-2\varepsilon+\varepsilon}
=C_\varepsilon R^{-\varepsilon}.
\]
The constant choice and the eventual requirement \(\alpha_R<\eta/3\) are independent of \(\delta_R\). Combining the tail with the cubic budget through the weighted two-term square inequality proves PC4 and PT0.

The Gaussian conclusion permits every \(\varepsilon>0\). The additional erasure error tends to zero for \(0<\varepsilon<1\); PC correctly states that smaller interval for its joint theorem. There is no claim that the stronger fixed-strength experiment has uniformly bounded likelihood moments along the scale sequence.

## RCP9. Complete channel comparison and the direction of the shared benchmark

For clarity I reconstructed the particular EG implication used here. At a single site, the normalized DSS pin estimate bounds
\[
\left|\frac{\operatorname{Cov}(X,\sigma_i)}{1-m_i^2}\right|\le F_i.
\]
This is obtained from the single-pin influence theorem; it is not obtained by dividing an unnormalized bound by a possibly small variance. Other Gaussian channels supply real fields, and erasure channels supply pins. Thus the original pair couplings are preserved throughout a finite hybrid replacement.

For a binary spin of mean \(m\), the erasure gain is \(\pi a^2(1-m^2)\). In the Gaussian scalar experiment the posterior mean martingale satisfies \(dm_t=(1-m_t^2)dW_t\); its squared-change function has the bounds used in EG. With \(s=\pi/(1-\pi)\), the one-coordinate discrepancy is bounded by \(F_i^2\pi m_i^2\) in the needed upper direction. The earlier hybrid data have
\[
E m_i^2\le2\sum_{j\ne i}\pi_jG_{ij}^2,
\]
by the martingale decomposition and the same normalized influence estimate. The reverse direction is bounded by the corresponding \(\pi_i s_iF_i^2\) sum.

The resulting finite EG sandwich, the covariance block inequality \(FF^T\preceq VG\), and GLM's spatial budget give
\[
|P_E-P_G|\le C\alpha^2V\sqrt{L_R}/R.
\]
In the spatial step, the square-row bound is
\[
\sup_i\sum_j\pi_jG_{ij}^2
\le C\alpha\min\{R/\lambda,\lambda L_R/W\}
\le C\alpha\sqrt{L_R}/R.
\]
The first bound combines the retained infrared square row with the SQ square kernel; the geometric mean uses \(W\asymp R^3\). Diagonal contributions are included. No new choice of radius is made.

The rescaled Gaussian coordinates \(Y_i/\sqrt{s_i}\) and erasure coordinates \(\xi_i\sigma_i/\pi_i\) both have covariance \(G_I+S^{-1}\) and target covariance \(F_I\). Hence their deterministic linear benchmark is
\[
q=F_I^T(G_I+S^{-1})^{-1}F_I=q_G.
\]
For each realized mask, the deterministic erasure rule is an allowed mask-dependent linear rule. Therefore \(Q_{1,E}\ge q_G\), not equality. This direction gives
\[
0\le P_E-Q_{1,E}
\le |P_E-P_G|+(P_G-q_G).
\]
The additional normalized error is \(\sqrt{L_R}/(\alpha R)\). Substituting the polynomial strength proves corrected PC5; \(\varepsilon=1/2\) gives PC6. No closeness of the two linear optimizers is required.

## RCP10. Free volume, summable source, complete observations, then scale

The order of limits matters and is respected in both manuscripts. Fix \(R,\alpha,\eta\) and a finite observation set \(I\). First exhaust finite free boxes \(H\supset I\), with positive source \(X_H=\sum_{x\in H}w_x\sigma_x\) and the fixed infinite-state parameters \(\lambda,s_i\). Thus every observed site is in the source support while the residual coefficient bound is used. Finite-free covariance domination supplies the same operator and square-norm upper bounds.

The deterministic \(\ell^1\) source tail reduces convergence of any fixed moment to finite-marginal convergence. Therefore \(V_H\to V\) and \(D_H\to D\). For the cubic interpolation in finite volume its mass is exactly \(D_H/(W^2\lambda^2)\), with the same pointwise envelope. Passing this bound to the limit gives the infinite-defect estimate. Alternatively pass every fixed tensor first and then use the positive deterministic source sum. Neither argument assumes \(D_H\le D\) or monotonicity of fourth cumulants in couplings.

For fixed \(I\), the finite Gaussian mixture bounds and source-tail contraction give the required convergence of densities, first-moment densities, Gaussian scores, and linear coefficients. The weighted tail can also pass by Fatou after a convergent subsequence. Thus no separate infinite-volume Gibbs measure with an arbitrary infinite Gaussian field is being postulated.

Only after the free-volume passage does \(I\) exhaust the lattice. Conditional expectations converge in \(L^2\), and the finite Gaussian linear spaces increase to their full closed linear span. For erasure, \(\sum_i\pi_i<\infty\) at every fixed \(R\), so the realized full mask is finite almost surely; its linear projection is eventually the full one and is bounded by \(V\). This proves the score-limit assertions used by PC.

PT also states an explicit full Gaussian reference construction. At the eventual small strengths one may take a fixed \(q>4\) with \(q\alpha<1\). GLM bounds the likelihood martingale uniformly in \(L^q(\gamma)\), giving convergence in \(L^4\). The bounded source gives \(|n_I|\le W_R\ell_I\), so its signed density martingale converges in \(L^2\) and identifies \(n=\ell E[X\mid Y]\). The inverse-moment bound and Fatou imply \(\ell>0\) almost surely. Bounded positive operator compressions satisfy
\[
A_I\to A\ \hbox{strongly},\qquad
(I+A_I)^{-1}P_Iv\to(I+A)^{-1}v
\quad\hbox{in }\ell^2.
\]
The corresponding Gaussian linear forms converge in every fixed \(L^p\); multiplying with the \(L^4\) likelihood convergence gives \(h_I\to h\) in \(L^2\). Hermite projection is bounded in that space. An almost-sure subsequence and Fatou transfer the weighted entire-tail integral.

All strengthened-channel derivatives and the preimage \(g\) need only be used in finite windows. The proof does not assume that a countable Gaussian noise vector belongs to \(\ell^2\), or that a countable derivative series exists pointwise. Finally, after these fixed-\(R\) passages, the SQ radius and the strength schedule vary. There is no unresolved order-of-limits step in the stated conclusions.

## RCP11. Independent audit of the logarithmic strength window

This section adds the separately frozen SW manuscript to the review. The optimization was proposed by posterior13 and written by root. I independently substituted its parameters into the explicit PT22 constant.

Let \(L=1+\log R\), choose a fixed sufficiently small \(a>0\), and set
\[
\eta_R=a/\sqrt L,\qquad 0<\alpha\le a/(3\sqrt L).
\]
Then \(\eta_R^2C_0L=C_0a^2\), while \(\alpha^2L\le a^2/9\). Both likelihood exponent costs in PT22 are consequently bounded uniformly in \(R,\alpha\) in this window. The remaining prefactor satisfies
\[
C_{\eta_R}\le C_aL^2.
\]
The entire normalized tail is therefore at most \(C_a\alpha^2L^2\); the cubic inverse moment is uniformly bounded as well. This proves SW3.

The endpoint deserves the explicit sentence now present in SW §2. At \(\alpha=\eta/3\), \(c=3\) and \(P_{\sqrt{3/c}}=P_1\). Its degree-at-least-five \(L^2\) bound is still \((3/c)^5=1\), so the finite calculation holds directly with the non-strict endpoint. No continuity assertion in the strength is needed. This is the only extension beyond the strict inequality written in PT5.

RCP9 transfers SW3 to
\[
0\le\frac{P_E-Q_{1,E}}{\alpha^3V}
\le C\left\{\delta_R^{2/3}+\alpha^2L^2+\frac{\sqrt L}{\alpha R}\right\}.
\]
The constants and scale threshold are uniform over the displayed strength window and independent of the defect. The bound can be large near its boundaries; validity is not the same as vanishing.

For \(\alpha_R=R^{-1/3}L^{-1/2}\), both geometric terms equal \(LR^{-2/3}\), and the window condition holds on a fixed eventual tail. More generally, \(\alpha_RL\to0\) and \(\alpha_RR/\sqrt L\to\infty\) ensure eventual membership in the window and vanishing of both terms. In particular the stated logarithmic schedules \(\alpha_R=L^{-1-\theta}\), \(\theta>0\), are valid. At \(\alpha\asymp L^{-1/2}\), the bound does not assert vanishing; SW explicitly retains that qualification.

Allowing \(\eta_R\) to depend on \(R\) does not change RCP10: it is fixed during each finite-volume and finite-window passage. The explicit PT22 formula permits this substitution without concealing an uncontrolled \(\eta\)-dependent constant. The positive-limsup and uniform-positive-advantage implications for the Binder defect follow directly from this upper bound and the vanishing geometric errors. Their positive premises remain unproved.

## RCP12. What has advanced, and what remains open

The complete posterior upper bound is a substantive advance beyond control of every fixed raw-spin degree. Its full high Hermite tail is now bounded in the exact inverse-density norm at the specified strengths. The earlier obstruction to summing fixed-degree estimates is not a defect in this new argument: the amplified exact OU preimage and its tilted source budget supply the additional norm control that those estimates lacked.

The precise conclusions passed are PC4–PC6, PT0/PT22 and the complete-observation passages, and SW3–SW4/SW8–SW9, on the retained sequence and with the stated source and strengths. The bounds imply that a vanishing Binder defect forces a vanishing normalized complete nonlinear advantage on the admissible vanishing-error schedules. Equivalently, a proved positive advantage on such a schedule would force a positive Binder amplitude in the corresponding limsup or uniform sense.

No such positive advantage is established by these manuscripts. They do not establish all-real-scale transfer, fixed positive-strength tail decay, smooth-record sufficiency, equality of complete posterior laws, a full-field scaling limit, a fixed pure-power normalization on the full mesh sequence, reflection positivity of a constructed limiting field, or full Möbius covariance. The original problem remains unresolved. In particular the validity of this complete upper reduction must not be used as evidence that its missing positive premise already holds.

## RCP13. Source roles, reading depth, and reproducibility record

The following peer source identities match the actual complete tree at the pinned commit:

| Source | Bytes / LF | SHA256 | Git blob | This reviewer's reading |
|---|---:|---|---|---|
| GLM main text | 14786 / 248 | f61b9ceac750fe78fc0fae82010efebdfc5629c2ce5460e5cc8b55be4d601c38 | 711bf6e6c0d8a34be51cda78d0d000bd2599c0d1 | Entire body; independently reconstructed moments, curvature, and the applied square-row estimate |
| EG main text | 21303 / 321 | ee00c3530866211d24d21f0fe1d6e171da652ffd55a2de3757cb57a841fcedea | 473ae7988c6debac984b1eced2f4721bf2a90513 | Entire body; independently reconstructed the finite normalized-pin/hybrid comparison and its use here |

The cached names are posterior13-GLM.md and posterior13-EG.md in scratch. They were obtained through the GitHub plugin and remain read-only. The separate peer EG/GLM reviews were not freshly read by this reviewer; their existence and posterior13's full readings do not count as my own reading. Likewise my direct DSS retrieval covers the setup and named theorem/corollary, not the complete original proof.

The actual DSS tool response was preserved as cumulants13-dss-primary.json: 25234 bytes, SHA256 de81dbae590030d92241209abe2d0e2ba525eccef237946d5c6cce07c2317487, blob eb70aae6feaf8d600cc7698b8ba1ba2ceff0e1db. This is a retrieval-response identity, not a hash of the publisher's full PDF.

The machine-readable companion cumulants13-posterior-review-sources.json records the source roles, current byte identities, tree bindings, historical PC/PT differences, actual read depths, and this review's output identity. The independent fixed-odd/positive-source audit is a separate authored result and has not been treated as an input here. No author manuscript or other unit was edited during this review. Verification was analytic and byte-level; no finite numerical experiment was substituted for a limiting proof.
