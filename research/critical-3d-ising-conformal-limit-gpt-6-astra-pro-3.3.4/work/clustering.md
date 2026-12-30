# Clustering of the variance-normalized field

Date: 2026-10-07. This note proves clustering for every field limit constructed in [variance-field.md](variance-field.md), in the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\). It covers all Schwartz probes and all square-integrable field observables. It does not prove uniqueness, pure-power normalization, rotation invariance, non-Gaussianity, or conformal covariance.

The actual model input is the sliding-scale infrared bound and Messager–Miracle-Solé (MMS) monotonicity in [Aizenman–Duminil-Copin, §5](https://arxiv.org/html/1912.07973v4), abbreviated ADC. These auxiliary results apply in dimension three; the paper's four-dimensional Gaussianity theorem is not used. The finite covariance comparison follows directly from FKG. The read-only overlap record in §7 identifies two ingredients already proved in unit 3.3.2. Here they are independently reconstructed with this unit's normalization and joined into a complete field-clustering argument.

## 1. Model input and its normalization

Write
\[
G(z)=\mathbb E[\sigma_0\sigma_z],\qquad
\chi_L=\sum_{\|z\|_\infty\le L}G(z),\qquad
Q_L=\{0,\ldots,L-1\}^3,
\]
\[
\Gamma_L^2=\mathbb E\left(\sum_{x\in Q_L}\sigma_x\right)^2,
\qquad
\Psi_L(f)=\Gamma_L^{-1}\sum_x\sigma_x f(x/L).
\tag{1.1}
\]
All integers \(L\ge1\) are considered. Constants may depend on the fixed target coupling \(\beta_c\), never on \(L\) or the physical translation.

ADC Proposition 5.1, especially (5.4), gives
\[
\|y\|_\infty\ge3\|x\|_\infty
\quad\Longrightarrow\quad G(x)\ge G(y).
\tag{1.2}
\]
ADC Theorem 5.6 states, for nearest-neighbor ferromagnetic models in \(d>2\), \(\beta\le\beta_c\), and \(R\ge\ell\ge1\),
\[
\frac{\chi_R}{R^2}
\le\frac{C(d)}{\beta}\frac{\chi_\ell}{\ell^2}.
\tag{1.3}
\]
We use it at the target's fixed positive \(\beta_c\). The critical extension is part of the cited theorem and proof. No decay exponent is assumed.

For any translation-invariant \(G\ge0\),
\[
2^{-6}L^3\chi_L\le\Gamma_L^2\le L^3\chi_L.
\tag{1.4}
\]
The upper bound counts the displacement from each \(x\in Q_L\). For the lower bound, each displacement \(\|z\|_\infty\le L\) occurs at least \(L^3\) times among pairs in \(Q_{2L}\), so \(\Gamma_{2L}^2\ge L^3\chi_L\). Tiling that box into eight translates of \(Q_L\), stationarity and the \(L^2\) triangle inequality give \(\Gamma_{2L}\le8\Gamma_L\).

**Lemma 1.** For \(\|z\|_\infty\ge6L\),
\[
G(z)\le C\frac{\chi_L}{L^2\|z\|_\infty}.
\tag{1.5}
\]

**Proof.** Set \(r=\|z\|_\infty\), \(n=\lfloor r/3\rfloor\). Then \(n\ge L\), \(n\asymp r\). Equation (1.2) gives \(G(z)\le G(x)\) for all \(\|x\|_\infty\le n\), hence
\[
G(z)\le\frac{\chi_n}{(2n+1)^3}
\le C\frac{n^2\chi_L/L^2}{n^3}
\le C\frac{\chi_L}{L^2r}.
\]
This uses (1.3) directly, without relying on the potentially confusing annulus display in the HTML rendering of ADC (5.36). \(\square\)

The exponent one here is \(d-2\) at \(d=3\). This relative upper bound does not assert \(G(z)\asymp |z|^{-1}\).

## 2. Uniform translated Schwartz covariance

For a measurable function \(h\), define, when finite,
\[
p(h)=\sum_{k\in\mathbb Z^3}\sup_{u\in k+[0,1]^3}|h(u)|,
\qquad
q_5(h)=\sup_u(1+\|u\|_\infty)^5|h(u)|.
\tag{2.1}
\]
No derivatives are required here, so cut-off absolute values are allowed. For Schwartz \(h\), \(p(h)\le Cq_5(h)\). If \(\tau_vh(u)=h(u-v)\), then
\[
p(\tau_vh)\le8p(h),\qquad v\in\mathbb R^3.
\tag{2.2}
\]
After an integer translation, each shifted unit cube intersects at most eight original cubes with nonempty interior, and each original cube is counted at most eight times. Half-open cubes or limiting suprema give the same bound at their boundaries.

Positivity, tiling and Cauchy–Schwarz, as in [variance-field.md, Lemma 1](variance-field.md), give
\[
\Gamma_L^{-2}\sum_{x,y}|h(x/L)||k(y/L)|G(x-y)
\le p(h)p(k).
\tag{2.3}
\]
Indeed each absolute-coefficient spin sum has \(L^2\) norm at most its \(p\)-value times \(\Gamma_L\). Such a spin sum is not asserted to be a nonnegative random variable. Also,
\[
\sum_x|h(x/L)|\le L^3p(h),
\tag{2.4}
\]
and for \(R\ge8\),
\[
p\!\left(h\mathbf1_{\{\|u\|_\infty>R/4\}}\right)
\le CR^{-2}q_5(h).
\tag{2.5}
\]
For (2.5), sum \((1+\|k\|_\infty)^{-5}\) over cubes at distance at least \(R/4-1\); the sum is \(O(R^{-2})\). A fixed adjustment covers cubes touching the cut.

**Theorem 2.** Uniformly in all integers \(L\ge1\), translations \(v\in\mathbb R^3\), and real Schwartz \(f,g\),
\[
\boxed{\quad
B_L(f,g;v):=\Gamma_L^{-2}
\sum_{x,y}|f(x/L)||g(y/L-v)|G(x-y)
\le\frac{Cq_5(f)q_5(g)}{1+\|v\|_\infty}.
\quad}
\tag{2.6}
\]
The same bound therefore applies to
\(\left|\mathbb E[\Psi_L(f)\Psi_L(\tau_vg)]\right|\).

**Proof.** Put \(R=\|v\|_\infty\). Bounded \(R\) follows from (2.2)–(2.3). For \(R\ge24\), split the first weight at \(\|x/L\|_\infty=R/4\), and the second at \(\|y/L-v\|_\infty=R/4\). The two inner pieces satisfy \(\|x-y\|_\infty\ge LR/2\ge6L\). Their contribution is at most
\[
\Gamma_L^{-2}\frac{C\chi_L}{L^3R}
\bigl(L^3p(f)\bigr)\bigl(8L^3p(g)\bigr)
\le CR^{-1}p(f)p(g),
\tag{2.7}
\]
by Lemma 1 and (1.4). Every other pair has at least one outer weight. Equations (2.2), (2.3) and (2.5) bound their total contribution by
\[
CR^{-2}[q_5(f)p(g)+p(f)q_5(g)].
\tag{2.8}
\]
Counting the outer–outer part twice is harmless. The two bounds and \(p\le Cq_5\) prove the theorem. \(\square\)

This proof handles arbitrary real translation directly. The separate proof of stationarity of a limiting field still uses the lattice-rounding argument in [variance-field.md, §4](variance-field.md).

## 3. Finite FKG covariance comparison

Let \(\mu\) be any finite ferromagnetic Ising measure; arbitrary external fields are permitted. For a real spin function \(F\), set
\[
a_i(F)=\tfrac12\max_{\sigma_{\Lambda\setminus\{i\}}}
|F(\sigma_{\Lambda\setminus\{i\}},+1)-F(\sigma_{\Lambda\setminus\{i\}},-1)|,
\quad H_F=\sum_i a_i(F)\sigma_i.
\tag{3.1}
\]
Then
\[
\boxed{\quad
|\operatorname{Cov}_\mu(F,K)|
\le\operatorname{Cov}_\mu(H_F,H_K)
=\sum_{i,j}a_i(F)a_j(K)\operatorname{Cov}_\mu(\sigma_i,\sigma_j).
\quad}
\tag{3.2}
\]

**Proof.** Both \(H_F+F\) and \(H_F-F\) are increasing, as are \(H_K\pm K\). Add the two FKG inequalities with equal signs to obtain
\(\operatorname{Cov}(H_F,H_K)+\operatorname{Cov}(F,K)\ge0\).
Adding the two opposite-sign comparisons gives
\(\operatorname{Cov}(H_F,H_K)-\operatorname{Cov}(F,K)\ge0\).
The mixed terms cancel in each sum. \(\square\)

For complex observables apply this real inequality to the real and imaginary parts. Bounding the four terms introduces at most a factor four. The real and imaginary parts of
\(e^{i\Psi_L(f)}\) each have coordinate oscillation at most
\(\Gamma_L^{-1}|f(x/L)|\). Thus
\[
\left|
\mathbb E e^{i\Psi_L(f)+i\Psi_L(\tau_vg)}
-\mathbb E e^{i\Psi_L(f)}\mathbb E e^{i\Psi_L(\tau_vg)}
\right|
\le4B_L(f,g;v).
\tag{3.3}
\]
Apply the finite lemma first to finite source truncations, take the free-volume limit, then remove the source truncations. At fixed \(L\), Schwartz coefficient sums are absolutely finite, so the source removal converges uniformly in every spin configuration. The covariance majorants also converge absolutely. No FKG comparison under an artificial replica boundary law is used.

## 4. Every subsequential field is mixing

Let \(\Psi_{L_j}\) converge in law to a field \(\Psi\) constructed in [variance-field.md](variance-field.md). That law is invariant under every real translation, and all Schwartz mixed moments converge along the same subsequence.

Equations (2.6) and (3.3) pass to the limit:
\[
|\mathbb E[\Psi(f)\Psi(\tau_vg)]|
\le\frac{Cq_5(f)q_5(g)}{1+\|v\|_\infty},
\tag{4.1}
\]
\[
\left|
\mathbb E e^{i\Psi(f)+i\Psi(\tau_vg)}
-\mathbb E e^{i\Psi(f)}\mathbb E e^{i\Psi(g)}
\right|
\le\frac{Cq_5(f)q_5(g)}{1+\|v\|_\infty}.
\tag{4.2}
\]
For the first passage use uniform integrability; for the second use bounded continuous evaluations and stationarity.

**Theorem 4 (mixing).** For any two square-integrable observables \(F,K\) of the canonical field, let \((T_vu)(f)=u(\tau_vf)\). Then
\[
\mathbb E[\overline{F(\Psi)}K(T_v\Psi)]
\longrightarrow
\mathbb E[\overline{F(\Psi)}]\mathbb E[K(\Psi)]
\qquad(\|v\|_\infty\to\infty).
\tag{4.3}
\]

**Proof.** Equation (4.2), with a sign changed as necessary, proves (4.3) for finite linear combinations of characters \(u\mapsto e^{iu(f)}\). These characters are dense in \(L^2\) of the field law. Indeed, the countable real Hermite coordinates generate the Borel sigma field of the separable negative Hilbert space carrying the law. Conditional expectations on increasingly many coordinates approximate any \(L^2\) observable. In each finite-dimensional coordinate law, a function orthogonal to all Fourier characters defines a finite signed or complex measure with zero Fourier transform, and hence vanishes. Every finite linear combination of Hermite functions is a Schwartz test.

Approximate \(F,K\) by these character combinations. Translation invariance makes \(K\mapsto K\circ T_v\) an \(L^2\) isometry, so Cauchy–Schwarz bounds the covariance approximation errors uniformly in \(v\). First let \(\|v\|\) tend to infinity, then send the approximation errors to zero. This proves (4.3) on the natural evaluation sigma field, equivalently the Hilbert-space Borel field of the version previously constructed. \(\square\)

Consequently each limiting law is ergodic under translations: an invariant square-integrable observable has covariance with its translate equal to its variance, which (4.3) forces to be zero. Ergodicity of each such law does not assert that different lattice subsequences have the same law.

## 5. Quantitative Schwartz moment clustering

Fix positive integers \(m,n\) and real Schwartz tests \(f_1,\ldots,f_m\), \(g_1,\ldots,g_n\). Put
\[
P_L=\prod_{i=1}^m\Psi_L(f_i),\qquad
K_{L,v}=\prod_{j=1}^n\Psi_L(\tau_vg_j).
\]
There is a constant depending only on these fixed tests and orders such that
\[
\boxed{\quad
|\operatorname{Cov}(P_L,K_{L,v})|
\le
\frac{C[\log(2+\|v\|_\infty)]^{(m+n-2)/2}}
     {1+\|v\|_\infty},
\qquad L\ge1.
\quad}
\tag{5.1}
\]
No order-uniform constant is asserted.

**Proof.** Let \(c_A(t)=\max(-A,\min(t,A))\), \(A\ge1\), and clip every evaluation in the two products at this level, obtaining \(P_L^{(A)},K_{L,v}^{(A)}\). Product telescoping and the 1-Lipschitz property of \(c_A\) give
\[
a_x(P_L^{(A)})\le
 A^{m-1}\Gamma_L^{-1}\sum_{i=1}^m|f_i(x/L)|,
\]
\[
a_y(K_{L,v}^{(A)})\le
 A^{n-1}\Gamma_L^{-1}\sum_{j=1}^n|g_j(y/L-v)|.
\tag{5.2}
\]
Apply (3.2) and (2.6), with the same finite-volume and source limits as in §3:
\[
|\operatorname{Cov}(P_L^{(A)},K_{L,v}^{(A)})|
\le\frac{CA^{m+n-2}}{1+\|v\|_\infty}.
\tag{5.3}
\]

The GHS and absolute-coefficient bound [variance-field.md, (1.5)](variance-field.md), and (2.2), give uniform sub-Gaussian tails for every evaluation here, including every real translate. Variance proxies depend only on the fixed tests. Thus
\[
\|P_L-P_L^{(A)}\|_2+
\|K_{L,v}-K_{L,v}^{(A)}\|_2
\le Ce^{-cA^2}.
\tag{5.4}
\]
Explicitly, each difference is supported where at least one evaluation exceeds \(A\) in absolute value. The union has probability at most \(Ce^{-c_0A^2}\). Hölder bounds the untruncated product contribution using its uniform fourth moment. The clipped product contributes a fixed power of \(A\) times that probability; decreasing the exponential constant absorbs this power. Taking square roots proves (5.4). All product \(L^2\) norms, including the clipped ones, are uniformly bounded by Hölder.

Removing the clipping therefore changes the covariance by at most \(Ce^{-cA^2}\). Choose \(A^2=K\log(2+\|v\|_\infty)\) with a fixed sufficiently large \(K\), so this error is \(O((1+\|v\|_\infty)^{-2})\). Equation (5.3) proves (5.1). \(\square\)

At each fixed \(v\), pass (5.1) along any field subsequence using the already proved mixed moment convergence. Stationarity identifies the translated marginal moment. We obtain
\[
\begin{split}
&\mathbb E\left[
 \prod_{i=1}^m\Psi(f_i)
 \prod_{j=1}^n\Psi(\tau_vg_j)\right]\\
&\qquad\longrightarrow
\mathbb E\prod_{i=1}^m\Psi(f_i)\,
\mathbb E\prod_{j=1}^n\Psi(g_j)
\qquad(\|v\|_\infty\to\infty).
\end{split}
\tag{5.5}
\]
Arbitrary Schwartz signs and coincident supports within either group are allowed. No pointwise kernel smoothness is used.

The full-test formulation also follows. If \(F\in\mathcal S(\mathbb R^{3m})\), define the random variable \(\Psi^{\otimes m}(F)\) first for finite tensor sums and extend continuously into \(L^2\). The continuous \(2m\)-point moment distribution controls its squared norm as \(S_{2m}(\overline F\otimes F)\). Tensor density gives the extension. For every sample \(u\in\mathcal S'\), \(u^{\otimes m}\) is a continuous tensor distribution; applying it to a tensor approximation and using an almost surely convergent subsequence of the \(L^2\) approximation identifies this extension with the sample tensor evaluation. The same holds for a test \(K\in\mathcal S(\mathbb R^{3n})\).

Theorem 4 applied to these \(L^2\) observables proves
\[
S_{m+n}(F\otimes\tau_v^{\otimes n}K)
\longrightarrow S_m(F)S_n(K).
\tag{5.6}
\]
Here \(\tau_v^{\otimes n}K(y_1,\ldots,y_n)=K(y_1-v,\ldots,y_n-v)\). Equation (5.6) is the distributional Schwinger clustering assertion. It does not assert pointwise kernels at distinct configurations.

## 6. Target consequence and remaining boundary

Every actual-block-variance field limit from the preceding batch now satisfies clustering, besides stationarity, cubic symmetry, coordinate reflection positivity and the common moment regularity proved there.

If the original fixed-pure-power fields converge in law to a field \(\Phi\), clustering follows for that limit too. Along \(a=1/L\), write those fields as \(b_L\Psi_L\). A fixed nonzero nonnegative Schwartz probe has uniformly positive second moment under \(\Psi_L\). Tightness of the proposed fields, together with [moment-transfer.md](moment-transfer.md), bounds the probe's second moment under \(b_L\Psi_L\). Hence \(b_L\) is bounded above. On a further subsequence take \(b_L\to b\ge0\) and \(\Psi_L\Rightarrow\Psi\); then the assumed limit law is the law of \(b\Psi\), which is stationary and mixing by Theorem 4 (including the zero-field case \(b=0\)). Equivalently the same covariance and clipping proofs apply to the multiplied fields with bounded additional factors. Restricting the assumed full convergence to integer inverse meshes already gives that same law; no extra mesh-limit assertion is needed for this implication.

This argument has no contraction between observation scales. Its large parameter is the physical separation of fixed-scale observables. Mixing of every limiting law therefore does not select a unique deterministic-scale limit. Nor does it produce a negative fourth cumulant. Gaussian fields can satisfy all the displayed properties.

Dimension \(d>2\) is substantive: the relative spatial exponent obtained from (1.3) is \(d-2\). This proof supplies no positive exponent when \(d=2\).

## 7. Source and overlap record

1. M. Aizenman and H. Duminil-Copin, [Marginal triviality of the scaling limits of critical 4D Ising and \(\phi_4^4\) models, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Annals of Mathematics 194 (2021), 163–235: Proposition 5.1 and (5.4); Theorem 5.6 and its critical extension. The actual \(d>2\) scope was read in the theorem. Its four-dimensional Gaussianity conclusion is not imported.
2. C. M. Fortuin, P. W. Kasteleyn, J. Ginibre, [Correlation inequalities on some partially ordered sets](https://doi.org/10.1007/BF01651330), Communications in Mathematical Physics 22 (1971), 89–103: FKG for ferromagnetic Ising measures. Section 3 gives the entire extra covariance argument.
3. Read-only unit 3.3.2 at repository commit \(9a6f54e80dde7256554c160575daefc5797b2065\): [fourth-moment-variance-reconstruction.md, §2](https://github.com/TheorySwampland/ising-model/blob/9a6f54e80dde7256554c160575daefc5797b2065/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-moment-variance-reconstruction.md), blob \(f3d4960550d39e14c59c6864d57cd9a33fd62dad\). It already proves \(O(1/R)\) cross covariance for translated positive compact probes with a smooth reference normalization. The displayed proof was independently checked. Section 2 here extends and calibrates the bound to the present box normalization, all Schwartz signs, a common seminorm and all translation directions; no priority is claimed for the infrared argument.
4. At the same pinned commit, [lipschitz-local-odd-moment-comparison.md, §3](https://github.com/TheorySwampland/ising-model/blob/9a6f54e80dde7256554c160575daefc5797b2065/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lipschitz-local-odd-moment-comparison.md) already contains exactly the real covariance comparison (3.2). Its two-sign proof was checked independently. That inequality is not counted as a new result here.
5. No numerical experiment is needed. The completed [independent review](review-clustering.md) checks the normalization in (2.7), translated Schwartz tails, nonlinear clipping and the extension to full field clustering.
