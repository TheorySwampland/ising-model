# A true-denominator bridge for the physical allocation quotient

Adopted in Ising 3.3.3 batch97 with the [complete nonauthor review](review-physical-quotient-negative-moment-bridge.md). Original QNB proof/review bytes and its historical pending/unpaid statements remain unchanged; the completed reviews and later QP results are distinguished in the [adoption report](../../../../../../output/continuation-full-quotient-budget-2026-10-09.md) and [source audit](../../../../../full-quotient-source-audit.md). [Exact originals](../../../../../full-quotient-intake/frozen-manuscripts.json).

Unit Ising 3.3.3. Author: retained_profile_continuation. Version QNB-v1, 2026-10-09 UTC. This is an author candidate; independent review is pending. Root proposed the preceding full-posterior research task and the possible physical usefulness of an A exp(CB) cost, then requested the present scope checks. The moving-reference OU argument below was developed by this author; root has not supplied its proof. All PAI/QPI and other frozen objects remain unchanged.

The exact magnitude-retaining physical quotient admits a dimension-free comparison between a weak experiment and the ordinary positive L2 density moments of a stronger experiment. Its inverse denominator is not replaced by a reference denominator. The two required all-degree positive sums are displayed explicitly and remain unbounded by the desired spatial source budget. Consequently this result alone proves no complete-posterior decay, native floor, or resolution of the original Ising question.

## 1. Original law, copied coordinates and the quotient

Let sigma,tau have the original independent zero-field Ising law, let q_x=sigma_x tau_x, and let F=F(q) be any centered real L2 target under this unchanged law. Important examples are F=m-1 and F=d, where
\[
 X=\sum_xw_x\sigma_x,\quad X'=\sum_xw_x\tau_x,\quad V=EX^2>0,\qquad
 m=E(X^2/V\mid q),\quad d=E(XX'/V\mid q).
 \tag{QNB1}
\]
The finite argument below in fact works for any prior on q and any such F; it does not assume independent allocation signs. At a fixed real R the original full Gaussian source is summable, so these two targets are L2.

For a finite copied-coordinate set I, write x_i for the physical site and r_i for the precision. Different copied indices may have the same x_i. All their Gaussian noises are independent. Observe the PAI physical quotient
\[
 Y_i=\sqrt{r_i}\sigma_{x_i}+N_i,\quad
 Y_i'=\sqrt{r_i}\tau_{x_i}+N_i',\qquad
 Z_i=(|Y_i|,|Y_i'|,\operatorname{sgn}Y_i\operatorname{sgn}Y_i').
 \tag{QNB2}
\]
Every conditional quotient kernel depends only on q_{x_i}, not on the common spin orientation. Thus the kernels are independent given q even for repeated sites. The source-insertion identities of PAI follow from this conditional independence; there is no claim of that property for the unquotiented raw pair.

Let phi denote the standard Gaussian density, and let
\[
 \mu_r(dy\,dy')=\prod_{i\in I}
 \{\phi(y_i)e^{-r_i/2}\cosh(\sqrt{r_i}y_i)\}
 \{\phi(y_i')e^{-r_i/2}\cosh(\sqrt{r_i}y_i')\}\,dy\,dy'.
\]
This product probability is a reference output measure, not a replacement q prior. Set
\[
 T_i=\tanh(\sqrt{r_i}y_i)\tanh(\sqrt{r_i}y_i'),\quad
 D_r=E_q\prod_i(1+q_{x_i}T_i),\quad
 N_r=E_q\!\left[F\prod_i(1+q_{x_i}T_i)\right].
 \tag{QNB3}
\]
The expectations in QNB3 are under the original q and source law. Direct one-site averaging over the two orientations of (sigma,tau) with given product gives its kernel density 1+qT relative to the local reference. Hence D_r is the true quotient output density, N_r its true F-weighted signed density, and
\[
 ED_r=1,\qquad
 \mathcal J_r(F):=E_{\rm actual}|E(F\mid Z_I)|^2
   =\int N_r^2/D_r\,d\mu_r .
 \tag{QNB4}
\]
The formulas on raw Euclidean coordinates are invariant under each local simultaneous reversal (y_i,y_i') -> (-y_i,-y_i'). Their pushforwards therefore give exactly the quotient formulas. In fact D_r and N_r are functions of T_I. No restriction to additive functions or fixed polynomial degrees is made in QNB4.

## 2. A common OU flow really represents this experiment

Given the original q, introduce independent uniform orientations eta_i, one per copied coordinate, and give the i-th raw pair latent signs (eta_i,eta_i q_{x_i}). This device represents the quotient kernel exactly; it does not purport to represent the original unquotiented spin field. Attach the same original F to q. Independent orientations produce precisely the positive density p_r=mu_r D_r and signed density h_r=mu_r N_r on R^{2|I|}.

Fix stronger precisions r_i^+ with 0<=r_i^+<=r_0<1 and put c=1-r_0. For s>=0 set r_i(s)=e^{-2s}r_i^+. Applying the standard OU kernel
\[
 y\longmapsto e^{-s}y+\sqrt{1-e^{-2s}}\,g
 \tag{QNB5}
\]
independently to all raw coordinates preserves unit conditional noise variance and scales every conditional mean to sqrt(r_i(s)) times its original latent sign. Therefore the reference, original output and source-weighted output all satisfy the same Fokker--Planck equation
\[
 \partial_s a=L^*a,\qquad L^*a=\Delta a+\nabla\!\cdot(ya):
 \quad a=\mu_s,\ p_s,\ h_s.
 \tag{QNB6}
\]
This is a flow of their actual distributions, not an assumed compatible infinite whitening. The OU kernel commutes with every local simultaneous reversal. It consequently induces a well-defined Markov kernel on the quotient: two representatives of an orbit give the same output-orbit distribution. The source target and the actual q law never change along this flow.

For finite I, D_s>0 everywhere, D_s<=2^{|I|}, and
\[
 D_s\ge\prod_i(1-|T_i|).
 \tag{QNB7}
\]
Using 1-tanh|a|>=e^{-2|a|} and |T_i|<=tanh(sqrt(r_i(s))|y_i|), the right side is bounded below by an exponential of a finite sum of |y_i|. All real moments of D_s, including inverse moments, are thus finite at every fixed finite experiment. Also |N_s|<=2^{|I|}E|F|. Smoothness and Gaussian tails justify the computations below by truncation; constants used for this justification may depend on I, whereas the final inequalities do not.

## 3. Logarithmic Sobolev constant and relative-density calculus

The moving reference has potential
\[
 V_s(y,y')=\sum_i\{y_i^2/2-\log\cosh(\sqrt{r_i(s)}y_i)
 +(y_i')^2/2-\log\cosh(\sqrt{r_i(s)}y_i')\}+\text{constant}.
\]
Each diagonal Hessian entry is 1-r_i(s) sech^2(sqrt(r_i(s))y), so
\[
 \nabla^2V_s\succeq c\,{\rm Id},\qquad
 \operatorname{Ent}_{\mu_s}(g^2)\le {2\over c}\int|\nabla g|^2\,d\mu_s .
 \tag{QNB8}
\]
Here is the standard curvature proof at the precise constant used. For the invariant diffusion with generator Delta-grad V_s dot grad, the derivative of its stochastic flow has operator norm at most e^{-ct}. Consequently
\[
 |\nabla P_t a|^2/(P_t a)\le
 e^{-2ct}P_t(|\nabla a|^2/a),\qquad a>0.
\]
Entropy dissipation and invariance integrate this over t from zero to infinity, giving Ent(a)<= (2c)^{-1}E(|grad a|^2/a). Substitution a=g^2 gives QNB8. First apply this to smooth positive bounded a bounded away from zero. The smooth uniformly convex potential has globally Lipschitz gradient and a confining Gaussian tail, so its invariant diffusion converges to its invariant probability; the entropy limit is zero in this bounded class. Truncation and lower semicontinuity extend the inequality to the functions used below. This is the classical curvature/entropy argument, not a new LSI theorem.

If f_s=a_s/mu_s is a positive relative density and both a_s and mu_s obey QNB6, direct differentiation and integration by parts give, for a fixed real p !=0,
\[
 {d\over ds}\int f_s^p\,d\mu_s
       =-p(p-1)\int f_s^{p-2}|\nabla f_s|^2\,d\mu_s .
 \tag{QNB9}
\]
The drift of f_s is Delta f_s+(y+2 grad log mu_s) dot grad f_s. The time derivative of mu_s is essential for the cancellation in QNB9.

For a differentiable p=p(s), write I_p=E_{\mu_s}f_s^p and ||f||_{p,\mu}=(E_\mu f^p)^{1/p}. Then
\[
 {d\over ds}\log\|f_s\|_{p(s),\mu_s}
 ={p'\over p^2}{\operatorname{Ent}_{\mu_s}(f_s^p)\over I_p}
 -(p-1){E_{\mu_s}f_s^{p-2}|\nabla f_s|^2\over I_p}.
 \tag{QNB10}
\]
Apply QNB8 to g=f_s^{p/2}, including p<0. If p'=2c(p-1), QNB10 is <=0 for p>1 and >=0 for p<1, p!=0. The reversal in the second assertion comes from p'<0 when multiplying the entropy upper bound. This proves the forward and reverse bounds needed here, with respect to the moving references, without borrowing a stationary-product assertion.

At p=0 define ||f||_{0,\mu}=exp(E_\mu log f). The exponential lower bound QNB7 and Gaussian tails imply continuity of log||D_s||_{p,\mu_s} jointly in (s,p) at p=0 on compact time intervals. Its expansion is E log D_s+(p/2)Var(log D_s)+O(p^2) locally. Therefore the reverse monotonicity on either side joins across the one crossing of p=0. No division by p at the crossing is used.

For a signed N_0 use the positive initial majorant (N_0^2+epsilon^2)^{1/2}. Its relative output under the same baseline OU coupling majorizes |N_s| by conditional Jensen. Apply the p>1 argument and let epsilon decrease to zero. This pays signed targets; no power of a negative N is inserted into QNB10.

## 4. Dimension-free negative moments and complete finite posterior

Take
\[
 s_*= {\log6\over2c},\qquad \theta=e^{-2s_*}=6^{-1/c}.
 \tag{QNB11}
\]
Starting the reverse curve at p(0)=1/2 gives p(s_*)=-2. Starting the forward curve at p(0)=2 gives p(s_*)=7, which in particular controls the L4 norm. Thus
\[
 \|D_{\theta r^+}\|_{-2,\mu_{\theta r^+}}
       \ge\|D_{r^+}\|_{1/2,\mu_{r^+}},\qquad
 \|N_{\theta r^+}\|_{4,\mu_{\theta r^+}}
       \le\|N_{r^+}\|_{2,\mu_{r^+}}.
 \tag{QNB12}
\]
Since E D_{r^+}=1, ordinary Holder gives
1<=(E sqrt(D_{r^+}))^{2/3}(E D_{r^+}^2)^{1/3}. Consequently, with
\[
 B_I^+=E_{\mu_{r^+}}D_{r^+}^2,\qquad
 S_I^+(F)=E_{\mu_{r^+}}N_{r^+}^2,
\]
one has
\[
 \boxed{\ E_{\mu_{\theta r^+}}D_{\theta r^+}^{-2}
                  \le(B_I^+)^2,\qquad
 \mathcal J_{\theta r^+}(F)\le S_I^+(F)B_I^+.\ }
 \tag{QNB13}
\]
The second assertion is actual-denominator Holder:
E(N^2/D)<= (E N^4)^{1/2}(E D^{-2})^{1/2}. It controls the full finite quotient posterior, not a polynomial projection.

More generally QNB13 holds at any 0<=r_i^-<=theta r_i^+ coordinatewise. After the common OU step apply additional independent coordinate OU kernels. Equivariance again descends them to the quotient. The weak relative density is the baseline conditional expectation of the previous relative density, so convex Jensen decreases E D^{-2}; actual conditional projection decreases \mathcal J. A zero final precision forgets that coordinate and follows either directly or by the same limit. Zero stronger precisions also cause no exception.

For example r_0=1/2 permits r_i^+=36r_i^- whenever max_i r_i^-<=1/72. The baseline references differ at the two precisions; neither measure in QNB13 is replaced by standard Gaussian measure.

## 5. The two positive all-degree sums are exact

Under mu_{r^+}, the T_i are independent and symmetric with
e_i^+=E T_i^2=b(r_i^+)^2<= (r_i^+)^2. Expanding the finite products in QNB3 gives orthogonal monomials. If q_S=product_{i in S}q_{x_i}, then
\[
 B_I^+=\sum_{S\subset I}e_S^+(E q_S)^2,\qquad
 S_I^+(F)=\sum_{S\subset I}e_S^+(E[Fq_S])^2.
 \tag{QNB14}
\]
These formulas retain every subset of copied labels, not only a bounded degree. A repeated physical site is reduced by the actual identity q_x^2=1 only inside its coefficient, never by discarding its independent channel copies.

For the actual Ising source, writing sigma_S=product_{i in S}sigma_{x_i} and G_S=E sigma_S, replica independence yields
\[
 E q_S=G_S^2,\quad
 E[(m-1)q_S]=G_S\,\operatorname{Cov}(X^2,\sigma_S)/V,\quad
 E[dq_S]=(E[X\sigma_S])^2/V .
 \tag{QNB15}
\]
These identities include repeated labels and the empty subset. Empty source coefficients vanish for the centered targets. Original spin-flip symmetry eliminates the inappropriate parity sectors. In particular B_I^+=sum e_S^+G_S^4; it is not a determinant or the exponential of Tr K_e^2 by definition.

The reference B_I^+ has a different meaning from the QPI quantity B_e=Tr K_e^2. The notation and factors must not be identified. A sufficient next input would bound the full product S_I^+(F) B_I^+ by C A_{e^+} exp(C B_{e^+}) uniformly in finite I and actual R. Neither QPI's fixed-degree estimates, PT's initial tensor estimate, nor QNB13 proves that input.

## 6. Countable records and fixed-R order

For a countable copied record exhaust by finite sets I_n, keeping one fixed original law, source and both precision sequences. Formula QNB14 shows that B_{I_n}^+ and S_{I_n}^+(F) increase to nonnegative all-finite-subset sums, denoted B_\infty^+ and S_\infty^+(F). If both are finite, the finite D and N form L2-bounded martingales under the product stronger reference; their limits give the corresponding complete output and signed density. This uses finite-coordinate consistency and uniform integrability, not an infinite vector in l2.

Regardless of using that density description, the actual weak conditional projections increase to E(F|Z_all). Therefore, under the stated finite-sum condition,
\[
 E_{\rm actual}|E(F\mid Z_{\rm all}^-)|^2
       \le S_\infty^+(F)B_\infty^+.
 \tag{QNB16}
\]
Likewise the weak density martingale is uniformly L2 bounded by the stronger one (baseline conditional Jensen). Its inverse-second-moment bound passes by Fatou to a complete density which is strictly positive almost everywhere under the weak reference. This justifies the complete inverse statement as well. No compatible infinite Gaussian whitening or unproved full-record Fisher monotonicity is invoked. If the positive sums are infinite, QNB16 supplies no finite bound.

The theorem can be applied directly to the actual infinite-volume critical free spin law at every fixed real R: a finite copied kernel only needs its finite spin marginals, and the full summable source defines bounded X at that R. If constructed through genuine finite free boxes instead, first fix a finite source and copied window, take the actual free-box limit, and then restore the fixed-R summable source. The finite coefficients in QNB14--15 converge. For QNB4 the common lower bound QNB7 and the uniform finite-source bound on N give an integrable Gaussian-times-exponential majorant, so the actual finite posterior also converges. Only after this step exhaust copied coordinates and then vary R. No constants from this dominated-convergence justification are claimed uniform in R.

For natural physical planes the source, the plane normalization Lambda_R and all copied heights stay fixed when doses are multiplied by 36. The existing same-SQ Lambda_R>=c sqrt(R) makes the small per-site condition eventual at every fixed per-copy dose; the original NDT slow growth in the number of copies does not itself increase the largest individual precision. Geometry independent of the spins can be conditioned on and retained throughout. A future uniform bound on the two positive sums would then average over such metadata. At present the fixed-degree QPI cost and the all-degree sums have not been joined.

## 7. Scope and provenance

The actual quotient and original source definitions are those of PAI/QPI, independently rederived in Sections 1--2. The author previously independently reviewed those two works and NDT/RLS; those historical roles are not new review votes. The moving-reference entropy interpolation is a classical hypercontractive/reverse-hypercontractive method. Sections 3--4 supply the needed derivation, including the present nonstationary reference, negative exponents and signed target. A limited author-hosted primary slide check of ordinary Borell and product reverse hypercontractivity is recorded in the ledger; it is not a claim to have read the inaccessible arXiv paper or a substitute for the displayed proof.

The post-batch22 finite-model complete-recovery counterexample is compatible with this theorem because its complete hard q record does not pay the two stronger noisy all-degree sums. The new peer trace-dependent thermal estimate also remains an initial coefficient result. Neither input closes these sums. Only new orphan author objects are created; no peer, repository path, tree, ref or Forum is modified.
