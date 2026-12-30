# Batch 14 SF: source-mass coupling to the actual reflected-current domain

- Unit: **Ising 3.3.6**.
- Author: B14 spatial agent; proof formed independently of the B14 posterior and cycle agents.
- Base: B13 SD is frozen. The fresh-peer intake is at commit `6f6cab3242b246bdbd5736f7a11e0d06b87800ae`.
- Status: **new proof submitted for a complete nonparticipant review; not yet independently accepted**.
- Original problem: the full three-dimensional critical non-Gaussian conformal scaling limit remains open.

## 1. Result and the exact retained input

This note transports the original zero-field critical Ising field to the **same random finite free domain** produced by B13's six reflected-current exclusions. Conditional on the current, the first spin field still has the complete prescribed critical free-state marginal. Conditional on that same current, the second spin field has the ordinary zero-field free Ising law on its actual domain. A single coupling controls every signed Schwartz probe. No normalization is changed.

The result does not establish the missing lower bound on the boundary response. It instead makes a future estimate on this actual finite domain directly relevant to the full field, its mixed moments, and its ordinary conditional Binder diagnostic. In particular, an assumed collapse of the original Binder diagnostic forces collapse of the conditional finite-domain diagnostic in probability.

Throughout, \(G(x,y)=\langle\sigma_x\sigma_y\rangle_{\beta_c}\) is the prescribed free-box critical state on \(\mathbb Z^3\), \(R\geq1\) is real, and
\[
 w_R(x)=\exp(-|x|^2/(2R^2)),\qquad
 C_R=\sum_{x,y}w_R(x)w_R(y)G(x,y),\qquad
 \chi(R)=\sum_{x\in\Lambda_R}G(0,x).
 \tag{SF1}
\]
Here \(\Lambda_R=\{x\in\mathbb Z^3:\|x\|_\infty\leq R\}\); changing a bounded number of integer-rounding conventions changes only constants.

Let \(n\geq8R\) be an integer, and let \(S_n\subset\Lambda_{n-1}\) be B13's actual six-face set obtained from one vacuum-current configuration. All six exclusions remain dependent. Define
\[
 K_n(x,y)=\mathbf1_{\{x,y\in S_n\}}\langle\sigma_x\sigma_y\rangle_{S_n}^{\mathrm f}.
 \tag{SF2}
\]
The expectation \(\mathbb E_{\rm cur}\) below always uses this unchanged current law. We adopt the following proved B13 statements, with their proofs and full independent review read:

1. \(0\leq K_n(x,y)\leq G(x,y)\) pathwise.
2. For \(x,y\in\Lambda_{n/4}\),
\[
 0\leq G(x,y)-\mathbb E_{\rm cur}K_n(x,y)
 \leq\sum_{\theta\in\mathcal R_n}G(x,\theta y),
 \tag{SF3}
\]
where \(\mathcal R_n\) is the collection of its six plane reflections, and every reflected separation on the displayed core is at least a fixed multiple of \(n\).
3. With constants uniform in all real \(r\geq1\), \(L\geq r\), and \(|z|\geq r\),
\[
 G(0,z)\leq C\frac{\chi(r)}{r^2|z|},\qquad
 \chi(L)\leq C(L/r)^2\chi(r),\qquad
 C_R\asymp R^3\chi(R).
 \tag{SF4}
\]
4. For \(C_{n,R}=\sum w_R(x)w_R(y)K_n(x,y)\),
\[
 0\leq C_{n,R}\leq C_R,\qquad
 d_{n,R}:=1-\mathbb E_{\rm cur}C_{n,R}/C_R\leq C R/n.
 \tag{SF5}
\]

References are [B13 SD](batch13-spatial-current-domain.md) and its [complete review](../msg/batch13-spatial-current-domain-review.md). Their frozen SHA-256 values and the precise external intake are in the [development note](../msg/batch14-spatial-development-note.md). The critical positive-definite covariance, the finite Gaussian convolution maximum at the origin, and the infrared bound used below are the same retained facts as in SD. No new exponent is assumed.

## 2. A finite source-mass coupling

### Proposition 2.1

Let \(V\) be finite. Let \(0\leq J^0_e\leq J^1_e<\infty\) be two zero-field ferromagnetic pair-coupling systems on the same finite graph, both with free boundary. Fix \(a_x\geq0\) and \(0\leq t_x\leq1\). There is a coupling \((\sigma,\tau)\) of the \(J^1\) and \(J^0\) spin laws such that, writing
\[
 X_f=\sum_{x\in V}f_x\sigma_x,\qquad
 Y_f=\sum_{x\in V}t_x f_x\tau_x,
\]
one has
\[
 \mathbb E[X_a\mid Y_a]=Y_a,\qquad
 \mathbb E(X_a-Y_a)^2
 =\operatorname{Var}(X_a)-\operatorname{Var}(Y_a),
 \tag{SF6}
\]
and, **in this same coupling**, for every real \(f\) with \(|f_x|\leq a_x\),
\[
 \mathbb E(X_f-Y_f)^2
 \leq\operatorname{Var}(X_a)-\operatorname{Var}(Y_a).
 \tag{SF7}
\]
Thus \(Y_a\) is below \(X_a\) in convex order. The martingale assertion is for the chosen nonnegative envelope \(a\); it is not asserted for all signed \(f\).

### Proof

Set \(p^i_e=1-e^{-2J^i_e}\). The elementary edge identity
\[
 e^{J_e\sigma_u\sigma_v}
 =e^{J_e}\bigl[(1-p_e)+p_e\mathbf1_{\{\sigma_u=\sigma_v\}}\bigr]
\]
shows that the corresponding free FK bond law has weight
\(2^{k(\omega)}\prod_{\omega_e=1}p_e\prod_{\omega_e=0}(1-p_e)\), and that its spin law is obtained by giving its clusters independent fair signs.

There is a monotone coupling \(\omega^0\subset\omega^1\) of the two FK laws. For completeness, in a single-edge FK heat-bath update the open probability is \(p_e\) if the endpoints are already connected without that edge, and \(p_e/[p_e+2(1-p_e)]\) otherwise. These quantities are increasing in \(p_e\), and connectivity is increasing in the other bonds. The common-uniform coupled updates preserve the order. Starting from empty configurations and taking a finite-state stationary limit gives the required marginals. Edges with \(p_e=0\) are fixed closed; all remaining probabilities are strictly between zero and one, so the relevant finite heat-bath chains have their unique FK stationary laws.

Condition on this bond pair. Call the clusters of \(\omega^1\) coarse clusters \(C\), and those of \(\omega^0\) fine clusters \(D\). Each fine cluster lies in one coarse cluster. Put
\[
 A_C=\sum_{x\in C}a_x,\qquad
 B_D=\sum_{x\in D}t_xa_x,\qquad
 B_{C,0}=A_C-\sum_{D\subset C}B_D\geq0.
 \tag{SF8}
\]
Give the fine clusters independent fair signs \(\eta_D\). For every coarse cluster with \(A_C>0\), choose a fine cluster \(D\subset C\) with probability \(B_D/A_C\), or choose a fresh-sign option \(0\) with probability \(B_{C,0}/A_C\). Set its coarse sign \(\varepsilon_C\) equal to the selected \(\eta_D\), or to a new independent fair sign in option \(0\). Make these choices and fresh signs independently for different coarse clusters. If \(A_C=0\), simply use a new independent fair sign.

Conditional on the bond pair, the coarse signs are independent and fair: their fine-sign collections are disjoint. Thus both spin marginals are exactly the required physical zero-field laws. The source weights affect only the coupling of colors, never either FK or spin marginal.

Let \(\mathcal A\) contain the two bond configurations and all fine-cluster signs. Then
\[
 \mathbb E[\varepsilon_C\mid\mathcal A]
 =A_C^{-1}\sum_{D\subset C}B_D\eta_D\quad(A_C>0),
 \qquad
 \mathbb E[X_a\mid\mathcal A]=Y_a.
 \tag{SF9}
\]
Since \(Y_a\) is \(\mathcal A\)-measurable, (SF6)'s conditional expectation follows by the tower property. Both variables are centered, and
\(\mathbb E X_aY_a=\mathbb E Y_a^2\), which proves its variance identity.

For the assertion about all dominated probes, the contribution of a coarse cluster to the difference is
\[
 D_f(C)=
 \sum_{D\subset C}\sum_{x\in D}t_xf_x(\varepsilon_C-\eta_D)
 +\sum_{x\in C}(1-t_x)f_x\varepsilon_C .
 \tag{SF10}
\]
Each \(\varepsilon_C-\eta_D\) is either zero or \(2\varepsilon_C\). Consequently the corresponding summands for \(a\) all have the sign \(\varepsilon_C\), and
\[
 |D_f(C)|\leq |D_a(C)|.
\]
Conditional on the bond pair, the variables \(D_f(C)\) for different \(C\) are independent and centered. Hence their cross terms vanish, and
\[
 \mathbb E(X_f-Y_f)^2
 =\mathbb E\sum_C D_f(C)^2
 \leq\mathbb E\sum_C D_a(C)^2
 =\mathbb E(X_a-Y_a)^2.
\]
This proves (SF7), in one coupling for all such \(f\). \(\square\)

### Scope

The construction works for arbitrary finite nonnegative pair couplings and attenuation. It is a coupling of ordinary physical spin fields. It does not produce a coupling of current-allocation posterior likelihoods, and it gives no conditional information inequality for those likelihoods.

## 3. The infinite state and the unchanged random current

Fix any finite set \(S\subset\mathbb Z^3\), and fix \(a\in\ell^1(\mathbb Z^3)\), \(a\geq0\). In an increasing free outer box use \(J^1=\beta_c\) on its original nearest-neighbor edges, use \(J^0=J^1\) on edges wholly inside \(S\) and zero elsewhere, and set \(t=\mathbf1_S\). The lower spin law on \(S\) is exactly its ordinary free law at every sufficiently large outer box.

Apply Proposition 2.1 with the envelope restricted to each outer box. Extend the spins outside the box arbitrarily, and take a subsequential weak limit on the compact product spin space. The first marginal is the prescribed critical free-box state. The second marginal restricted to \(S\) is its free law. The \(\ell^1\) tails of each fixed source are uniformly bounded independently of every spin configuration. Consequently the first and second source moments and (SF7) pass to the limit. The resulting coupling \(\pi_S\) satisfies
\[
 \mathbb E_{\pi_S}|X_f-X_{S,f}|^2
 \leq C_a-C_{S,a},\qquad
 C_a=\sum_{x,y}a_xa_yG(x,y),\quad
 C_{S,a}=\sum_{x,y\in S}a_xa_yG_S^{\mathrm f}(x,y)
 \tag{SF11}
\]
for every \(|f|\leq a\), where \(X_f=\sum f_x\sigma_x\) and
\(X_{S,f}=\sum_{x\in S}f_x\tau_x\). One fixed subsequential coupling suffices: for any fixed dominated \(f\), the relevant functions on product spin space are continuous by their uniform tails, so the same weak limit preserves its inequality. Alternatively, finitely supported rational probes followed by uniform \(\ell^1\) approximation give the assertion simultaneously.

The envelope martingale identity also passes. Test it against every bounded continuous function of \(X_{S,a}\), use the uniform fixed-source bounds, and obtain
\(\mathbb E_{\pi_S}[X_a\mid X_{S,a}]=X_{S,a}\). No infinite FK bond record or infinite-cluster coloring assertion is needed.

For each fixed \(n\), only finitely many values of \(S_n\subset\Lambda_{n-1}\) are possible. Choose one such \(\pi_S\) for every value of \(S\). First sample the original current configuration; then sample spins according to \(\pi_{S_n}\). This gives, conditional on the **entire current**, the marginals
\[
 \operatorname{Law}(\sigma\mid{\rm current})=\mu_{\beta_c}^{\mathrm f},
 \qquad
 \operatorname{Law}(\tau|_{S_n}\mid{\rm current})=\mu_{S_n}^{\mathrm f}.
 \tag{SF12}
\]
In particular, the first spin field is independent of the current. The second has exactly the ordinary free law on the actual same-current domain, with no source tilt, resampling of the domain, or independent replacement of its six faces. For \(S_n=\varnothing\), its zero-extended field is zero.

## 4. A polynomial envelope retains the variance

A Gaussian envelope does not dominate every Schwartz function. We therefore use
\[
 a_R(x)=(1+|x|^2/R^2)^{-4},\qquad
 \widehat C_R=\sum_{x,y}a_R(x)a_R(y)G(x,y),\qquad
 \widehat C_{n,R}=\sum_{x,y}a_R(x)a_R(y)K_n(x,y).
 \tag{SF13}
\]
The original Gaussian \(C_R\) is unchanged; the hat notation denotes an auxiliary coupling cost.

We claim, uniformly in all real \(R\geq1\) and integer \(n\geq8R\),
\[
 \widehat C_R\asymp C_R\asymp R^3\chi(R),\qquad
 0\leq\widehat C_R-\mathbb E_{\rm cur}\widehat C_{n,R}
 \leq C(R/n)C_R.
 \tag{SF14}
\]

Here are the details. Lattice summation gives
\[
 \sum_xa_R(x)\leq CR^3,\qquad
 \sum_{x\notin\Lambda_{n/4}}a_R(x)
 \leq CR^3(R/n)^5.
 \tag{SF15}
\]
Dyadic decomposition and (SF4) give
\(\lambda_{a,R}:=\sum_xa_R(x)G(0,x)\leq C\chi(R)\): the \(j\)-th outer shell is bounded by
\(C2^{-8j}\chi(2^{j+1}R)\leq C2^{-6j}\chi(R)\).

Also
\[
 F_{a,R}(z):=\sum_xa_R(x)G(z,x)\leq F_{a,R}(0)=\lambda_{a,R}.
 \tag{SF16}
\]
To justify the maximum, use
\[
 (1+s)^{-4}=\frac16\int_0^\infty t^3e^{-t}e^{-ts}\,dt.
\]
Every discrete Gaussian \(x\mapsto e^{-t|x|^2/R^2}\) has a nonnegative Fourier series, and \(G\) is a positive-definite lattice covariance with a finite positive spectral measure. Their convolution is therefore positive definite and is at most its value at zero. This is first an absolutely convergent convolution, since the Gaussian is summable and \(|G|\leq1\). The displayed positive mixture and Tonelli prove (SF16). The nonnegative Fourier series follows directly from the one-dimensional Gaussian Poisson summation formula and taking products, so no regularity of a critical spectral density is assumed.

It follows that \(\widehat C_R\leq(\sum a_R)\lambda_{a,R}\leq CR^3\chi(R)\). Conversely \(a_R\) is bounded below by a positive constant on \(\Lambda_R\). For every \(z\in\Lambda_R\), at least \(cR^3\) pairs \(x,y\in\Lambda_R\) have \(y-x=z\). Summing these pairs gives \(\widehat C_R\geq cR^3\chi(R)\).

For the variance loss, split the pair sum into \(x,y\in\Lambda_{n/4}\) and its complement. On the core, (SF3) and (SF4) bound each summand \(G-\mathbb E K_n\) by \(C\chi(R)/(R^2n)\), hence its weighted sum by \(CR^4\chi(R)/n\). In the complement use \(0\leq G-\mathbb E K_n\leq G\), (SF15), and (SF16), giving at most
\[
 2\bigl(\sup_zF_{a,R}(z)\bigr)
   \sum_{x\notin\Lambda_{n/4}}a_R(x)
 \leq CR^3\chi(R)(R/n)^5.
\]
This is bounded by the core estimate and proves (SF14). The proof pays all polynomial tails explicitly.

## 5. One coupling for the entire Schwartz field

Let \(b_R\) be any deterministic real amplitude, and put \(Q_R=b_R^2C_R\). Under the coupling of Section 3 formed with \(a_R\), define
\[
 \mathcal X_R(f)=b_R\sum_{x\in\mathbb Z^3}\sigma_xf(x/R),\qquad
 \mathcal Y_{n,R}(f)=b_R\sum_{x\in S_n}\tau_xf(x/R).
 \tag{SF17}
\]
These are the original and actual-domain fields, at the same amplitude. For a real Schwartz function let
\[
 p(f)=\sup_{z\in\mathbb R^3}(1+|z|^2)^4|f(z)|.
\]
By (SF11) and (SF14), this one field coupling satisfies
\[
 \mathbb E|\mathcal X_R(f)-\mathcal Y_{n,R}(f)|^2
 \leq C Q_R(R/n)p(f)^2.
 \tag{SF18}
\]
There is no probe-dependent change to the field coupling in (SF18).

### A fixed, explicitly weighted Hilbert space

Ordinary unweighted Euclidean negative Sobolev space is not the appropriate assertion for a stationary field on all of \(\mathbb R^3\). Use instead the harmonic oscillator
\[
 \mathcal H=1-\Delta+|z|^2,\qquad
 \mathcal Hh_\alpha=\lambda_\alpha h_\alpha,\quad
 \lambda_\alpha=2|\alpha|+4,\quad \alpha\in\mathbb N^3,
\]
with normalized Hermite functions. In this note the convention is
\[
 \|T\|_{-s,\mathrm{osc}}^2
 :=\sum_{\alpha\in\mathbb N^3}\lambda_\alpha^{-2s}
          |T(h_\alpha)|^2.
 \tag{SF19}
\]
Thus the space denoted \(H^{-7}_{\rm osc}\) uses the weight \(\lambda_\alpha^{-14}\). It is the dual of the completion with norm \(\|\mathcal H^7f\|_2\), and its inclusion in \(\mathcal S'\) is continuous. This fixes both the confining spatial weight and the exponent convention.

One has
\[
 p(f)\leq C\|\mathcal H^5 f\|_2.
 \tag{SF20}
\]
Indeed apply the ordinary \(H^2(\mathbb R^3)\) Sobolev embedding into \(L^\infty\) to \((1+|z|^2)^4f\). The resulting terms are of the form \(z^\beta\partial^\gamma f\) with \(|\beta|+|\gamma|\leq10\). Expressing coordinates and derivatives through Hermite creation and annihilation operators, each word of length at most ten is bounded from the \(\mathcal H^5\) graph norm to \(L^2\). On the Hermite basis its coefficient is at most \(C\lambda_\alpha^5\), and it shifts the index by only a bounded amount; finite summation proves the stated operator bound. This proves (SF20).

Now \(p(h_\alpha)^2\leq C\lambda_\alpha^{10}\). Since the number of indices with \(|\alpha|=k\) is \((k+1)(k+2)/2\), one has \(\sum_\alpha\lambda_\alpha^{-4}<\infty\). Tonelli applied to (SF18) gives
\[
 \mathbb E\|\mathcal X_R-\mathcal Y_{n,R}\|_{-7,\mathrm{osc}}^2
 \leq C Q_R R/n.
 \tag{SF21}
\]
The fields are already tempered distributions: each bounded lattice-spin configuration defines a continuous functional on Schwartz space by absolute summation. Their Hermite coefficients therefore identify the corresponding Hilbert elements whenever the displayed series is finite.

The same calculation, using \(K_n\leq G\), \(|f(x/R)|\leq p(f)a_R(x)\), and (SF14), gives
\[
 \mathbb E\|\mathcal X_R\|_{-7,\mathrm{osc}}^2+
 \mathbb E\|\mathcal Y_{n,R}\|_{-7,\mathrm{osc}}^2
 \leq C Q_R.
 \tag{SF22}
\]
If \(Q_R\) is bounded, both families are tight in \(H^{-8}_{\rm osc}\). In fact balls in \(H^{-7}_{\rm osc}\) have compact closure in \(H^{-8}_{\rm osc}\), since the singular values of the inclusion are \(\lambda_\alpha^{-1}\to0\); use (SF22) and Markov's inequality. Both Hilbert spaces are separable, and Hermite coordinates determine their Borel probability laws.

## 6. All fixed mixed moments: the credited Wick increment input

We use a **pre-existing** finite comparison theorem from the frozen Defect predecessor:
[Wick increment comparison, frozen commit](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md)
and its complete review, both read in full and archived in
[the B14 intake](../input/batch14-spatial-peer-intake.json).
This theorem is not a new B14 result.

For finite ordered nonnegative pair couplings, every formal even list \(A\) of \(2m\) positions, including repetitions, satisfies
\[
 0\leq G_1(A)-G_0(A)\leq W_1(A)-W_0(A),
 \qquad
 0\leq [W_0-G_0](A)\leq[W_1-G_1](A).
 \tag{SF23}
\]
Here \(G_i(A)\) is its spin moment and \(W_i(A)\) the sum over all perfect matchings of the positions, with the corresponding products of two-point functions.

For provenance, the predecessor proves positivity and monotonicity of the **full Wick remainder** using the normalized four-state clock inequalities for arbitrary integer charges, a residue-class filter, and a positive matching recursion. Its recursion is
\[
 c_mD(A)=R_J(A)+\frac12
 \sum_{\substack{\varnothing\ne B\subsetneq A\\ |B|\ {\rm even}}}
 \bigl[D(B)W(A\setminus B)+G(B)D(A\setminus B)\bigr],
 \quad c_m=2^{m-1}-1.
\]
The filtered clock sum \(R_J(A)\) is nonnegative and increasing in the pair couplings. Induction proves the remainder monotonicity and the pointwise increment bound. This is neither a sign assertion for every higher connected cumulant nor a conditional allocation-posterior theorem. The arbitrary-charge clock normalization has also been fully checked in our retained [B12 source audit](../msg/batch12-clock-source-audit.md). We adopt the finite spin comparison part, not any separate information-theoretic consequence.

To apply it to a finite \(S\), zero-extend both the spin field and its covariance outside \(S\). For a formal list with all positions inside \(S\), (SF23) passes from a finite outer box with only \(S\)-internal lower couplings to the prescribed full free state, using fixed-list free-state limits. If at least one formal position is outside \(S\), the zero-extended lower moment is zero and every term in its Wick sum is zero. Then the required bounds are exactly the full-state nonnegative-moment and Wick upper bounds already retained in DL. A repeated outside site still has zero diagonal covariance in this zero-extended field; it must not be replaced by the value one of an isolated spin.

Consequently, for \(a\in\ell^1_+\),
\[
\begin{split}
 0&\leq \mathbb E X_a^{2m}-\mathbb E_S X_{S,a}^{2m}\\
 &\leq(2m-1)!!(C_a^m-C_{S,a}^m)\\
 &\leq m(2m-1)!!\,C_a^{m-1}(C_a-C_{S,a}).
\end{split}
 \tag{SF24}
\]
All expansions are absolutely convergent for a fixed source. For arbitrary real mixed probes, expand the corresponding spin moments. Each pointwise even-moment loss is nonnegative, so the absolute value of their signed sum is at most the sum with the envelope coefficients. Applying (SF24), then (SF14), yields, for every fixed \(m\geq1\),
\[
 \left|
 \mathbb E\prod_{j=1}^{2m}\mathcal X_R(f_j)
 -\mathbb E\prod_{j=1}^{2m}\mathcal Y_{n,R}(f_j)
 \right|
 \leq C_m\!\left(\prod_{j=1}^{2m}p(f_j)\right)
            Q_R^m R/n .
 \tag{SF25}
\]
Both odd mixed moments vanish by spin-flip symmetry. The outer expectation for \(\mathcal Y\) includes the actual current domain and its conditional free spin law. In particular, powers of \(C_{n,R}\) arising before the last bound remain **inside** their current expectation; they are not replaced by powers of the mean. The estimate is for each fixed order and does not interchange an increasing moment order with the scale limit.

## 7. Conditional Binder transport and physical Laplace transport

This section returns to the **original Gaussian source** \(w_R\). Write
\[
 C=C_R,\quad C_S=C_{n,R},\quad r=C_S/C,\quad d=1-\mathbb E_{\rm cur}r.
\]
Thus \(0\leq r\leq1\) and \(d\leq CR/n\). Let \(M_4\) and \(M_{4,S}\) be the full and conditional free-domain fourth moments of this same unnormalized source. Define
\[
 \delta_R=\frac{3C^2-M_4}{2C^2},\qquad
 \delta_S=
 \begin{cases}
 (3C_S^2-M_{4,S})/(2C_S^2),&C_S>0,\\
 0,&C_S=0.
 \end{cases}
 \tag{SF26}
\]
The convention in the second line is legitimate because zero variance here implies the zero field variable. Jensen and the Wick bound give \(0\leq\delta_R,\delta_S\leq1\). The full field amplitude \(b_R\) remains deterministic throughout; defining this diagnostic does not renormalize either field.

Wick remainder monotonicity, including the zero-extension case, gives pointwise
\[
 0\leq (3C^2-M_4)-(3C_S^2-M_{4,S})
       \leq3(C^2-C_S^2).
\]
Therefore
\[
 0\leq\delta_R-\mathbb E_{\rm cur}(r^2\delta_S)\leq3d,
 \qquad
 \boxed{\ \delta_R-3d\leq\mathbb E_{\rm cur}\delta_S
                   \leq\delta_R+2d\ }.
 \tag{SF27}
\]
For the upper bound, use
\(\mathbb E[(1-r^2)\delta_S]\leq\mathbb E(1-r^2)\leq2d\); the lower bound follows by dropping this nonnegative quantity. In particular,
\[
 \mathbb P_{\rm cur}(\delta_S>\eta)
 \leq(\delta_R+2d)/\eta\quad(\eta>0).
\]
Thus \(\delta_R\to0\) and \(n/R\to\infty\) imply \(\delta_S\to0\) in probability on this actual domain. Conversely, a proved bound
\(\mathbb P_{\rm cur}(\delta_S\geq b)\geq p\) would imply
\(\delta_R\geq bp-2d\). No such positive-probability lower bound is proved here.

The mixed law obtained by averaging the domain has a different fourth cumulant:
\[
 \frac{3(\mathbb E_{\rm cur} C_S)^2-\mathbb E_{\rm cur}M_{4,S}}{2C^2}
 =\mathbb E_{\rm cur}(r^2\delta_S)-\frac32\operatorname{Var}_{\rm cur}(r).
 \tag{SF28}
\]
Since \(\operatorname{Var}(r)\leq d\), this lies between
\(\delta_R-\frac92d\) and \(\delta_R\). The negative variance correction prevents a general positivity inference from this formula; no negative-value example for this particular S_n is asserted here. If one wants the ordinary Binder diagnostic of the mixed law, its denominator is \(2(\mathbb E C_S)^2\), so one must further divide (SF28) by \((\mathbb E r)^2\), when \(\mathbb E r>0\). Neither expression is the average of the ordinary conditional diagnostics in (SF26).

There is also a physical magnetic Laplace consequence. For real \(u\) let
\[
 L_R(u)=\mathbb E e^{u b_R X_{w_R}},\qquad
 L_S(u)=\mathbb E_S e^{u b_R X_{S,w_R}} .
\]
Summing (SF24) over even orders, with its exact first bound, gives
\[
\begin{split}
 0&\leq L_R(u)-L_S(u)
 \leq e^{u^2b_R^2 C/2}-e^{u^2b_R^2 C_S/2},\\
 0&\leq L_R(u)-\mathbb E_{\rm cur}L_S(u)
 \leq \tfrac12u^2Q_R e^{u^2Q_R/2}\,d.
\end{split}
 \tag{SF29}
\]
Each fixed source is absolutely summable and its spin variable bounded, so the series manipulations are justified. Both Laplace transforms are at least one by centering and Jensen. Therefore the same last bound controls both
\(\log L_R-\log\mathbb E_{\rm cur}L_S\) and
\(\log L_R-\mathbb E_{\rm cur}\log L_S\); both are nonnegative. If \(Q_R\) is bounded the bounds are uniform on each compact real \(u\)-interval. These are ordinary physical magnetic sources, not the history-dependent allocation likelihood denominator.

## 8. Consequence for the exact full-mesh original target

Now take the exact pure-power amplitude
\[
 b_R=cR^{\Delta-3},\qquad c>0,\quad \tfrac12<\Delta<1,
 \qquad R=1/a
 \tag{SF30}
\]
for **every real** \(R\to\infty\), and choose any integer-valued \(n(R)\geq8R\) with \(n(R)/R\to\infty\).

If \(Q_R\) is bounded, (SF21) says that the two fields approach each other in mean-square \(H^{-7}_{\rm osc}\); (SF22) makes both tight in \(H^{-8}_{\rm osc}\); and (SF25) makes all fixed real Schwartz mixed-moment differences tend to zero. Any full \(\mathcal S'\) law limit and all mixed-moment limits of either family therefore transfer to the other, with the **identical** limit and the **identical** constants \(c,\Delta\).

Here is a precise law argument avoiding a nonmetrizable convergence shortcut. Every subsequence of either family has a further weakly convergent subsequence in the separable Hilbert space \(H^{-8}_{\rm osc}\). By (SF21) their Hermite-coordinate laws have the same limits. If either family already has a full \(\mathcal S'\) law limit, these coordinate laws are prescribed by that limit. Hermite coordinates determine the Hilbert Borel law, so all such subsequential Hilbert limits agree. Tightness and uniqueness give full Hilbert convergence, whose continuous inclusion into \(\mathcal S'\) gives the required full distributional convergence.

The boundedness condition is automatic in either direction when considering the **complete original task**, because that task includes mixed-moment convergence for the Gaussian Schwartz probe \(w(z)=e^{-|z|^2/2}\). Its full-field second moment is \(Q_R\); its actual-domain second moment is \(Q_R(1-d_{n,R})\), with \(d_{n,R}\to0\). Bounded second moments of either family therefore imply bounded \(Q_R\). Thus proving the original full law-and-all-moments target for one of these two families is equivalent to proving it for the other. Once the common limit is identified, any established non-Gaussianity, OS properties, clustering, separated kernels, and Möbius covariance are properties of that same limiting law. This transfer itself proves none of those missing properties.

For clarity, there is a weaker unconditional estimate without bounded \(Q_R\). The retained infrared bound gives \(C_R\leq CR^5\), hence
\[
 Q_R\leq Cc^2R^{2\Delta-1},\qquad
 \mathbb E\|\mathcal X_R-\mathcal Y_{n,R}\|_{-7,\mathrm{osc}}^2
 \leq Cc^2 R^{2\Delta}/n.
\]
Choosing \(n(R)=\max(\lceil8R\rceil,\lceil R^2\rceil)\) makes this field difference tend to zero for every allowed \(\Delta<1\), without assuming an exponent law. However the corresponding order-\(2m\) bound is only \(C_{m,f}R^{1+m(2\Delta-1)}/n\); the quadratic choice alone need not make all high-order errors vanish. A superpolynomial choice such as
\(n(R)=\max(\lceil8R\rceil,\lceil e^R\rceil)\)
makes every fixed-order error tend to zero unconditionally. Under either full-target moment premise, the much weaker condition \(n(R)/R\to\infty\) already suffices.

No subsequence of the original mesh, slowly varying normalization, or random variance normalization has been substituted.

## 9. What remains to bridge

The B13 response
\[
 \Phi_n=\beta_c\sum_{\substack{x\in S_n,\ y\notin S_n\\x\sim y}}
             G_{S_n}^{\mathrm f}(0,x)
\]
still has its proved upper payment by the outer flux. The missing uniform lower payment by the retained bubble remains open. The present coupling is sampled after the actual domain and controls source observables; it does not restrict the geometry of holes or produce new boundary edges carrying enough correlation.

The precise new interface is therefore:

- all original Schwartz field and fixed-moment questions can be transferred to these actual finite free domains at the same deterministic normalization;
- hypothetical original Gaussian/Binder collapse forces ordinary conditional Binder collapse on the same domains in probability;
- a future positive-probability conditional Binder lower estimate on those domains would transfer back quantitatively by (SF27);
- neither that lower estimate nor the retained-bubble boundary payment has been obtained.

The abandoned four-point subtraction route, the actual peer read/adoption scopes, and the frozen source receipts are recorded separately in the development note. No conclusion is adopted merely because another unit states it.

