# Gaussian rigidity of actual hard-plane conditional laws

Adopted in Ising 3.3.3, batch 73, after the [complete independent nonauthor review](review-hard-plane-conditional-gaussian-rigidity.md). The frozen 322-LF body and its historical access disclosures remain unchanged. Root and the reviewer subsequently read the official Zheng–Zhou v1 paper body independently; that later access is recorded in the [source audit](../input/hard-plane-gaussian-rigidity-source-audit.md). The result concerns a fixed finite smooth-source vector on an assumed same-SQ Binder-vanishing branch; no microscopic response or trace-recovery conclusion is added.

2026-10-08 UTC. Ising 3.3.3. Author: retained_profile_continuation. New manuscript for complete nonauthor review. This is a separate continuation after the frozen thermal/parity intake; none of its frozen objects or any peer manuscript is changed.

The probability rigidity theorem is attributed to Yushu Zheng and Qi Zhou, Gaussian rigidity for infinite exchangeable sequences, arXiv:2606.25976v1 (2026). The accessible official indexed abstract states the two-coordinate theorem, its vector extension and the Hardy-uncertainty strategy. The original full paper was not retrieved. This manuscript therefore supplies complete proofs of its substantive rigidity and stability lemmas, including the required Hardy equality case and Gaussian convolution-factor lemma. It does not describe the new paper's proof as read or audited, or claim priority for that theorem. The exact access history, including a subsequently returned secondary synopsis, is recorded in Section 8 and the source ledger.

The application concerns the original critical Ising state and the complete microscopic hard plane. On a given same-SQ branch with vanishing original Gaussian-source Binder defect, it identifies the limiting conditional law of every fixed finite collection of smooth half-space sources as a Gaussian with random mean and deterministic covariance. No erasure, Gaussian observation, vacancy tilt or current sampling law is substituted for that conditional law.

## 1. A given random conditional law and its two actual replicas

Let eta be a random probability measure on R^k. Conditional on eta, let U and V be independent with common law eta. Equivalently, their joint law is E eta tensor eta; the argument needs this given random kernel, not a de Finetti representation theorem. Suppose
\[
 (U,V)\sim N\left((\mu,\mu),
 \begin{pmatrix}\Sigma&A\\A&\Sigma\end{pmatrix}\right).
 \tag{GR1}
\]
Finite second moments and conditional independence give
\(A=\operatorname{Cov}(\int x\,d\eta)\succeq0\), with A symmetric, and
\(S:=\Sigma-A=\mathbb E\operatorname{Cov}_\eta(x)\succeq0\).

**Exact rigidity theorem.** Almost surely,
\[
 \eta=N(M,S),\qquad M=\int x\,d\eta,\qquad
 M\sim N(\mu,A).
 \tag{GR2}
\]
The matrices may be singular. The information encoded by M is not asserted to equal any prescribed coarsening of the sigma-field that originally defined eta. Sections 2--4 prove GR2.

## 2. The needed Hardy equality lemma, with proof

Use the Fourier convention \(\widehat f(t)=\int_{\mathbb R}e^{itx}f(x)\,dx\).
If a measurable f satisfies
\[
 |f(x)|\le C_1e^{-x^2/2},\qquad
 |\widehat f(t)|\le C_2e^{-t^2/2},
 \tag{GR3}
\]
then f is a constant multiple of the standard Gaussian density, almost everywhere. Pointwise Gaussian bounds imply integrability, so the transform is defined.

Here is a complete complex-variable proof in the normalization needed here. The Gaussian domination extends \(\widehat f\) to an entire function, by dominated differentiation on every compact complex set, and gives
\[
 |\widehat f(x+iy)|\le C_1\sqrt{2\pi}\,e^{y^2/2}.
 \quad
 F(z):=e^{z^2/2}\widehat f(z),\qquad
 |F(x+iy)|\le C e^{x^2/2},\quad |F(t)|\le C_2.
 \tag{GR4}
\]
In particular F is uniformly bounded on both coordinate axes.

Fix epsilon>0 and work in the first quadrant. For
\(F_\epsilon(z)=F(z)e^{i\epsilon z^2}\),
\[
 |F_\epsilon(x+iy)|\le C e^{x^2/2-2\epsilon xy}.
 \tag{GR5}
\]
Let \(\theta_\epsilon=\arctan(1/(4\epsilon))<\pi/2\).
On and above the ray with this angle, the exponent in GR5 is nonpositive. On the positive real ray, the bound is C_2. On the closed sector between these two rays, \(F_\epsilon\) has a bound \(C_\epsilon e^{C_\epsilon|z|^2}\).

For completeness the subcritical sector argument is as follows. Choose
\(2<p<\pi/\theta_\epsilon\), and for a>0 multiply \(F_\epsilon(z)\) by
\[
 \exp\{-a e^{-ip\theta_\epsilon/2}z^p\}.
 \tag{GR6}
\]
Use the branch of \(z^p\) on this sector. Its exponent has real part at most
\(-a c_p|z|^p\), where \(c_p=\cos(p\theta_\epsilon/2)>0\).
The multiplier has modulus at most one on the bounding rays and throughout the sector. On an outer circular arc its decay dominates the quadratic growth in GR5. Apply the maximum-modulus principle on the sector between radii r and R, first send R to infinity, and then r to zero. Continuity at zero makes the inner-arc bound tend to \(|F_\epsilon(0)|\le\max(C,C_2)\). The product in GR6 is consequently bounded by this same constant in the sector. Sending a down to zero proves
\(|F_\epsilon|\le\max(C,C_2)\) there. The region above the chosen ray already has this bound by GR5.

Thus, for a fixed z in the first quadrant,
\(|F(z)|\le\max(C,C_2)e^{2\epsilon xy}\). Send epsilon down to zero. The identical argument works in the other quadrants: use \(e^{i\epsilon z^2}\) when xy>=0 and \(e^{-i\epsilon z^2}\) when xy<=0, and measure the smaller sector from the relevant real ray towards the imaginary ray. Its growth estimate is \(Ce^{x^2/2-2\epsilon|xy|}\); the branch in GR6 is rotated to that sector. The same constant is valid. F is therefore bounded on the entire plane, hence constant by Liouville's theorem. Fourier uniqueness gives the conclusion of GR3.

Scaling proves the following exact measure form. Write gamma_a=N(0,a). If a finite positive measure nu satisfies, for a>0,
\[
 0\le\nu\le\gamma_a,\qquad
 0\le\widehat\nu(t)\le e^{-at^2/2}\quad(t\in\mathbb R),
 \qquad\text{then }\nu=\nu(\mathbb R)\gamma_a .
 \tag{GR7}
\]
Indeed its density is bounded by that of gamma_a; rescale x by sqrt(a) and apply GR3. If a=0, domination by the point mass at zero gives GR7 directly. Positivity of the Fourier transform in GR7 is used to make its displayed upper bound an absolute-value bound; generic positive measures need not have that Fourier positivity.

This is the classical Hardy equality mechanism. The primary author PDF of Cowling--Escauriaza--Kenig--Ponce--Vega, The Hardy uncertainty principle revisited, states the same normalization after scaling. The proof above is supplied so that the present use does not depend on an unread external proof.

## 3. A Gaussian difference has only Gaussian iid factors

Let rho be a probability measure and let \(\widetilde\rho(B)=\rho(-B)\). We need the following Gaussian-factor statement:
\[
 \rho*\widetilde\rho=N(0,2s^2)
 \quad\Longrightarrow\quad
 \rho=N(b,s^2)\text{ for some real }b .
 \tag{GR8}
\]
For s=0, two independent rho variables are equal almost surely. For every measurable B this gives \(\rho(B)(1-\rho(B))=0\), so rho is a point mass, proving this case.

For s>0 let X,Y be independent with law rho. Choose L<infinity with \(p=\mathbb P(|Y|\le L)>0\). Independence and the triangle inequality give, for r>L,
\[
 p\,\mathbb P(|X|>r)\le\mathbb P(|X-Y|>r-L).
 \tag{GR9}
\]
The Gaussian tail on the right implies \(\int e^{a x^2}\rho(dx)<\infty\) for some a>0. Thus
\(L_\rho(z)=\int e^{zx}\rho(dx)\) is entire and
\(|L_\rho(z)|\le C e^{C|z|^2}\), by
\(|z||x|\le a x^2+|z|^2/(4a)\). The difference moment-generating function first on the real line, then by analytic continuation, gives
\[
 L_\rho(z)L_\rho(-z)=e^{s^2z^2}\qquad(z\in\mathbb C).
 \tag{GR10}
\]
In particular \(L_\rho\) has no zero. Integrating its entire logarithmic derivative on the simply connected complex plane gives an entire H with H(0)=0 and \(L_\rho=e^H\). There is a constant C for which
\(\operatorname{Re}H(z)\le C(1+|z|^2)\).

To avoid importing an entire-factorization theorem, expand \(H(z)=\sum_{n\ge1}h_nz^n\). On a circle of radius R, the real part of H has mean zero. Choose \(M_R=C(1+R^2)\) as a nonnegative upper bound for that real part. The nonnegative function \(M_R-\operatorname{Re}H(Re^{it})\) has mean M_R. Its n-th Fourier coefficient has absolute value \(|h_n|R^n/2\), so this is at most M_R. Sending R to infinity makes \(h_n=0\) for n>=3. On the real line H is real: its exponential is the strictly positive real MGF and H(0)=0 fixes the continuous logarithm. Hence its two remaining coefficients are real. GR10 now yields
\[
 H(z)=bz+\tfrac12s^2z^2.
 \tag{GR11}
\]
Evaluation at imaginary z proves GR8. This is the classical Gaussian convolution-factor conclusion, proved here in the particular symmetric form used below.

## 4. Localize the directing law before applying Hardy

First let k=1. Put v=Var(U), c=Cov(U,V), and \(s^2=v-c\).
For the random probability measure
\(\nu=\eta*\widetilde\eta\), conditional independence gives
\(\mathbb E\nu=\gamma_{2s^2}\).
For every event E in the sigma-field of eta define the positive subprobability measure
\[
 \nu_E(B)=\mathbb E[\mathbf1_E\nu(B)].
 \quad
 0\le\nu_E\le\gamma_{2s^2},\qquad
 0\le\widehat\nu_E(t)
 =\mathbb E[\mathbf1_E|\widehat\eta(t)|^2]
 \le e^{-s^2t^2}.
 \tag{GR12}
\]
The last equality without the event follows from the actual Gaussian difference U-V. No sign claim is made for \(\widehat\eta\) itself.

Apply GR7 with a=2s^2, including a=0. It gives
\(\nu_E=\mathbb P(E)\gamma_{2s^2}\).
For every member B of a countable determining class of intervals,
\(\mathbb E[\mathbf1_E(\nu(B)-\gamma_{2s^2}(B))]=0\) for every E in the sigma-field of eta. Taking the events where this random difference is positive or negative proves that it is zero almost surely. Intersect the resulting countable full-probability events. Therefore \(\nu=\gamma_{2s^2}\) almost surely as measures, not only on average. GR8 makes
\(\eta=N(M,s^2)\) almost surely. Its Gaussian barycenter gives
\[
 e^{i\mu t-vt^2/2}
 =e^{-s^2t^2/2}\mathbb E e^{itM},
 \qquad M\sim N(\mu,c).
 \tag{GR13}
\]
The mean M is well defined because the Gaussian barycenter makes eta have a finite second moment almost surely.

For k>1, apply this scalar proof to the pushforward of eta under x->u dot x for every u in Q^k. The scalar means equal u dot M, where \(M=\int x\,d\eta\); the conditional variance is \(u^\top S u\). On one countable full-probability event all these pushforwards are Gaussian with the required parameters. Continuity of characteristic functions extends their identity from Q^k to R^k. It identifies eta as N(M,S). Averaging its characteristic function identifies M as N(mu,A). This proves GR2 with all singular cases included.

## 5. Stability for genuine random conditional laws

Let eta_n be random probabilities on R^k, with pair law \(P_n=\mathbb E\eta_n^{\otimes2}\). Assume
\[
 P_n\Longrightarrow
 N\left((\mu,\mu),\begin{pmatrix}\Sigma&A\\A&\Sigma\end{pmatrix}\right),
 \qquad
 \sup_n\mathbb E\int|x|^p\,d\eta_n(x)<\infty
 \quad\text{for some }p>2 .
 \tag{GR14}
\]
All covariance parameters in this assumption belong to the limiting pair, not to a substituted model. Write \(m_n=\int x\,d\eta_n\) and \(S=\Sigma-A\). Then
\[
 \boxed{\quad
 \mathbb E\,W_2^2\big(\eta_n,N(m_n,S)\big)\longrightarrow0,
 \qquad
 m_n\Longrightarrow N(\mu,A).
 \quad}
 \tag{GR15}
\]
Here W_2 is the quadratic Wasserstein metric on probabilities with finite second moment. In particular this is a statement about the random conditional law itself after translating by its own actual mean.

We give the compactness and integrability argument explicitly. For M<infinity the set
\[
 K_M=\{\eta:\int|x|^p\,d\eta\le M\}
 \tag{GR16}
\]
is compact in W_2. Indeed Markov's inequality gives tightness, lower semicontinuity makes it weakly closed, and the bound
\(\int_{|x|>L}|x|^2d\eta\le ML^{2-p}\)
makes the second moments uniformly integrable. Weak limits therefore remain in the set and converge in W_2. The W_2 criterion here follows, for example, by transporting the restrictions on a large ball and bounding the transport cost of the two tails by their second moments. Consequently the laws Q_n of eta_n on this metric space are tight: Markov's inequality and GR14 give \(Q_n(K_M^c)\le C/M\).

For any subsequential weak limit Q of Q_n, the pair mixture is the Gaussian law in GR14. To see this, for bounded continuous h on R^k times R^k the map
\(\eta\mapsto\int h\,d\eta^{\otimes2}\)
is bounded and continuous under weak convergence of eta, hence under W_2 convergence. Its continuity follows by tightness on product compact sets and approximation there by finite sums of continuous product functions. Thus its expectations pass to Q. Regard eta as a random measure with law Q and apply GR2. The only possible Q is the law of \(N(M,S)\) with \(M\sim N(\mu,A)\). Every subsequence has this same limit, so Q_n converges to it in distribution on the W_2 space.

The mean map is continuous in W_2. So is
\(d(\eta)=W_2^2(\eta,N(\int x\,d\eta,S))\).
The latter assertion follows from the triangle inequality and the exact continuity of Gaussian translation. Its limit is zero Q-almost surely; hence \(d(\eta_n)\to0\) in probability. The elementary bound
\[
 d(\eta)\le 4\int|x|^2d\eta+2\operatorname{tr}S,\qquad
 \mathbb E\left(\int|x|^2d\eta_n\right)^{p/2}
 \le\mathbb E\int|x|^pd\eta_n\le C
 \tag{GR17}
\]
makes these discrepancies uniformly integrable and proves the expectation statement in GR15. This explicitly prevents loss of second-moment mass; weak convergence alone would not prove GR15.

If GR14's moment bound holds for every finite p, then every fixed moment of m_n converges, and
\(\operatorname{Cov}_{\eta_n}(x)\to S\) in every finite L^r, r>=1, entrywise or in any matrix norm. The covariance map is continuous in W_2, so it first converges in probability to S. Its operator norm is at most the second moment; finite-dimensional norm equivalence and GR17 with p>2r gives uniform integrability of its r-th powers. This proves the L^r assertion. The same Jensen bound gives all moment convergence for m_n.

For each fixed t, translation invariance of W_2 and the Lipschitz bound on the exponential give
\[
 \mathbb E\left|
   \int e^{it\cdot(x-m_n)}d\eta_n(x)
       -e^{-t^\top S t/2}\right|^2
 \le |t|^2\,\mathbb E W_2^2(\eta_n,N(m_n,S))\longrightarrow0 .
 \tag{GR18}
\]
Thus a centered residual has asymptotically constant conditional characteristic functions even when multiplied by an arbitrary bounded variable measurable in the original conditioning sigma-field. No new spatial regularity or rate is implicit in this assertion.

## 6. Same-source Ising input and actual hard-plane application

Use the prescribed infinite critical free nearest-neighbor Ising state mu on Z^3, the plane \(P=\{x_1=0\}\), open half-space \(D=\{x_1>0\}\), and reflection theta across P. Retain the already selected SQ radii and the original Gaussian source
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 V_R=\mathbb E\left(\sum_xw_R(x)\sigma_x\right)^2,\quad
 \delta_R=-\kappa_4(\sum_xw_R(x)\sigma_x)/(2V_R^2).
 \quad
 Z_R^a=V_R^{-1/2}\sum_x f_a(x/R)\sigma_x ,
 \tag{GR19}
\]
where f_1,...,f_k are fixed real compact smooth functions supported strictly inside the positive continuum half-space. They may have either sign. At each fixed R each target has finite lattice support. Every f_a, as well as its reflection, is bounded in absolute value by a fixed constant times the same Gaussian profile.

Assume a branch of that same SQ list on which delta_R->0. No existence of this branch is asserted. The already proved common-source absolute cumulant bound FO20 and ordinary Wick domination imply, for any fixed real linear combination T_R of the 2k reflected targets and every fixed integer m>=2,
\[
 |\kappa_{2m}(T_R)|\le C_{m,T}\delta_R,\qquad
 \mathbb E|T_R|^{2m}\le (2m-1)!!\,C_T^{2m}.
 \tag{GR20}
\]
The proof keeps a single nonnegative common coefficient array: expand the cumulant in its formal labels, take absolute coefficients bounded by \(C_Tw_R/\sqrt{V_R}\), and use
\(\sum\prod w_R|\kappa_{2m}|\le t_mV_R^{m-2}(-\kappa_4(X_{w_R}))\).
The variance normalization cancels to \(2t_mC_T^{2m}\delta_R\). For the moment bound, expand the even moment and use nonnegative spin correlations followed by the labelled Wick recursion. This is not the invalid pointwise comparison of the absolute values of two signed spin sums. Repeated lattice labels are covered by that recursion. Odd cumulants and moments vanish by the original zero-field spin flip.

These statements are already in the one prescribed infinite state: the FO/automatic-moment proofs first take finite free outer boxes at fixed finite sources, then the summable Gaussian source limit at each fixed R. No signed-source Lee--Yang theorem is needed. Uniform high moments of the fixed vector follow from GR20 and elementary finite-dimensional inequalities.

Write
\(\Sigma_R=\mathbb E Z_RZ_R^\top\) and
\(A_R=\mathbb E Z_R(\theta Z_R)^\top\).
They are bounded matrices. On any further covariance-convergent sublist of the declared delta-vanishing branch, let their limits be Sigma and A. The moment-cumulant expansion and GR20 give Gaussian limiting moments for every real combination of the reflected vector. Its uniform even-moment bound makes the cosine series absolutely and uniformly summable in expectation, since
\((2m-1)!!/(2m)!=1/(2^m m!)\).
Termwise convergence of this series, with spin flip removing the sine part, proves
\[
 (Z_R,\theta Z_R)\Longrightarrow
 N\left(0,\begin{pmatrix}\Sigma&A\\A&\Sigma\end{pmatrix}\right)
 \tag{GR21}
\]
by characteristic functions. This is a covariance-sublist consequence of the same original defect, not an intersection with a separately selected Gaussianizing sequence, nor a new full-field limit assertion.

Let \(\mathscr P=\sigma(\sigma_i:i\in P)\) and take the actual regular conditional law
\[
 \eta_R=\mathcal L_\mu(Z_R\mid\mathscr P),\quad
 m_R=\mathbb E_\mu[Z_R\mid\mathscr P],\quad
 C_R(\sigma_P)=\operatorname{Cov}_\mu(Z_R\mid\mathscr P).
 \qquad
 \mathcal L_\mu(Z_R,\theta Z_R)=\mathbb E_\mu\eta_R^{\otimes2}.
 \tag{GR22}
\]
The last equality is the established complete-plane product theorem PD10. It follows in the infinite critical state from uniform finite-half-box comparison over every plane pattern, the critical plus-magnetization limit and finite DLR. It is not inferred here by merely passing finite-box conditional expectations through weak convergence. Reflection makes the two conditional kernels identical. Consequently
\(A_R=\mathbb E m_Rm_R^\top\succeq0\) and
\(\Sigma_R-A_R=\mathbb E C_R\succeq0\) exactly.

Apply GR14--18 to these actual eta_R, using GR20's uniform high moments. On the covariance-convergent sublist just specified,
\[
 \boxed{
 \mathbb E_\mu W_2^2
       \left(\mathcal L_\mu(Z_R\mid\mathscr P),
                        N(m_R,\Sigma-A)\right)\longrightarrow0 .
 }
 \tag{GR23}
\]
Also, with every finite L^r convergence below taken under the actual mu at its displayed R,
\[
 m_R\Longrightarrow N(0,A)\text{ with all fixed moments},\qquad
 C_R\longrightarrow\Sigma-A\text{ in every finite }L^r .
 \tag{GR24}
\]
Replacing Sigma-A in GR23 by the deterministic prelimit matrix Sigma_R-A_R preserves the conclusion. Indeed these positive semidefinite matrices converge; their positive square roots converge in finite dimension, and coupling their centered Gaussians by one standard normal gives a W_2 error tending to zero. Equation GR18 applies to the actual centered residual \(Z_R-m_R\) conditioned on the complete microscopic plane.

## 7. The conditional square terms that are now identified, and the terms that are not

For two of these fixed macroscopic half-space sources, write them Z_R and U_R and set
\(z_R=\mathbb E(Z_R\mid\mathscr P)\),
\(u_R=\mathbb E(U_R\mid\mathscr P)\),
\(c_R=\operatorname{Cov}(Z_R,U_R\mid\mathscr P)\).
Conditional independence of the reflected halves gives the exact finite-R algebra
\[
 \begin{split}
 \operatorname{Cov}(Z_R\theta Z_R,U_R\theta U_R)
 &=\mathbb E[(z_Ru_R+c_R)^2]-\mathbb E z_R^2\,\mathbb E u_R^2\\
 &=\mathbb E[c_R^2+2z_Ru_Rc_R]
                         +\operatorname{Cov}(z_R^2,u_R^2).
 \end{split}
 \tag{GR25}
\]
Put \(a=A_{ZU}\), \(s=(\Sigma-A)_{ZU}\). GR24 and the moment bounds separately identify
\[
 \mathbb E c_R^2\to s^2,\quad
 \mathbb E[z_Ru_Rc_R]\to as,\quad
 \operatorname{Cov}(z_R^2,u_R^2)\to2a^2 .
 \quad
 \operatorname{Cov}(Z_R\theta Z_R,U_R\theta U_R)
 \to s^2+2as+2a^2=\Sigma_{ZU}^2+A_{ZU}^2 .
 \tag{GR26}
\]
For the mixed term, use Cauchy--Schwarz on \(c_R-s\), the uniform fourth moments of z_R,u_R and convergence of \(\mathbb E z_Ru_R\). The other terms follow from GR24 and Gaussian fourth moments of the mean vector. This justifies actual conditional square terms for fixed macroscopic sources; the final unconditional Wick value was already forced by GR21 and is not a new lower-response estimate.

In the ordinary single-site vacancy response, however, the second half-space observable is the adjacent microscopic spin, possibly in the forced-minus annealed activity law. It is not one of the fixed normalized f_a sources in GR19. The argument gives neither its joint conditional Gaussianity nor a rate after summing over a growing set of plane sites with the original \(q_{R,i}=w_R(i)/\lambda_R^{\rm pl,G}\). It also supplies no pair-Gaussian input under that different forced activity law. Thus GR26 cannot be substituted into the microscopic square decomposition TI10 or the open VT16 mean-screen lower bound.

There is no recovery of the random mean m_R from a limiting plane trace, no R-first high-strength erasure or Gaussian hard recovery, and no retained-boundary CP17 conclusion. The original native-current record plus independent Gaussian experiment is not a pair of reflected conditionally iid hard-plane copies; GR23 supplies no NG17 positive gain floor for it. All probability and Ising limits here are for a fixed finite source vector, after the required fixed-R infinite-state construction. No rate is claimed for GR15 or GR23 and no division by a vanishing plane precision is justified.

## 8. Attribution, exact source scope and frozen boundaries

The Gaussian directing-law theorem is credited to Zheng--Zhou, arXiv:2606.25976v1, 2026-06-24. It follows the conjecture in Maximillian Newman's Rigidity of infinite exchangeable sequences with Gaussian marginals, arXiv:2606.18654. The official indexed Zheng--Zhou abstract, not a retrieved full paper, supplied both the claimed theorem and the Hardy hint. Official abs/html/pdf attempts, including versioned alternatives, failed; a ResearchGate page explicitly had no full text. Search results also exposed secondary generated summaries, including the reduction to a deterministic difference law and an event-localization construction matching GR12. Those exposures are recorded; no isolation from the search summaries or independent priority is claimed. The author rebuilt and checked every analytic and probability step of GR3--18 as written here. The summaries are not treated as primary proof, and no certification of the inaccessible new paper is claimed.

The primary author PDF https://web.math.ucsb.edu/~ponce/co-es-ke-po-ve.pdf was actually read at parsed LF 0--542 and in the additional ranges recorded in the ledger, including the complete Theorem 2 proof at LF 1097--1188 through two overlapping returned excerpts. Theorem 2 states the Hardy equality case at the relevant scaling. The entire 15-page article, its complete preceding Theorem 1 proof, the 1933 original Hardy article and the 2026 survey were not fully read. All web-record hashes identify exact tool-returned records, not original PDF or HTML bytes. Sections 2--3 provide the needed complete analytic proofs independently of those unclaimed reading scopes.

The Ising inputs are the established original-state FO20 and ordinary moment bound, with the complete FO370 and its independent review101 freshly read; automatic-spin-tangent-moments155 was also read completely. Its full-tangent hypothesis and separate normalizer theorem are not premises here: only its fully proved labelled pairing bound is reused with GR19's explicit Gaussian envelope. PD236 and its complete independent review287 were freshly read; the present author previously authored PD with root, so this is credited reuse, not an independent audit of PD. The new application uses precisely its already proved full microscopic conditional product.

A bounded deduplication read covered the original unit's reflection-rigidity241, the plain-pro unit's exchangeable-transport-gap242 and its self-review35, and old-unit-2 posterior-kernel-compactness240 with independent review157. The first concerns homogeneous spectral/angular rigidity; the second is a current-marginal transport obstruction. The last permits spatial covariance-profile mass to escape despite fixed smooth Gaussian limits. It does not contradict GR23: the present conclusion keeps a fixed finite vector and proves no spatial profile compactness. These reads do not establish repository-wide novelty. SA332 was also reread for the older soft-channel sufficiency scope; FA and LC raw bytes were retrieved during route selection but their full bodies were not freshly read for this manuscript and are not new premises.

Root supplied coordination, the precise FO source pointers and the instruction to keep the new-paper access boundary explicit. Root's earlier TI10 diagnostic and contributions to PD retain their author-side attribution; no new analytic step in GR3--18 was supplied by root. No current/NI unfrozen manuscript was read or influenced in preparing this note. A new complete nonauthor review is required before adoption.

The proved addition is the rigorous conditional-Gaussian shape statement GR23--24 in the original hard-plane law under the declared same-branch hypothesis, with a complete probability proof and strong moment passage. It leaves the microscopic plane-function lower response, trace sufficiency, positive critical non-Gaussian amplitude, unique fixed-power scaling law and original conformal-limit question unresolved.
