# Independent audit of the signed cumulant/current response

Reviewed 2026-10-06. The complete draft under review is the signed-cumulant-current-response note, SHA-256
\(99ce2cb9099ee8fe268dc1be0546dee66923d66eccb088787558facd9cfc4742\).
All finite-current, native sign-example, Gaussian-translation, and differentiated-error arguments were read and independently checked. They pass. This review does not infer a sign or convergence theorem that the draft leaves open.

## 1. Primary switching source and its precise scope

The primary source was inspected both through [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) and the repository's archived TeX, with SHA-256
\(0c232e43c16f80cd41f210b2f31fa64d479c225fc0df12a00cde037bca5082d6\).
The relevant locations are §3.1, Lemma 3.3 and equation (3.6); §3.2, equation (3.7); and the four-point representation (3.11). The source's current weights use \(\beta J_e\); the draft absorbs that product into its physical \(J_e\). Both have zero external field and nonnegative finite pair couplings. Strict positivity and connectedness in the draft ensure positive source denominators.

Only the dimension-independent switching identity and four-point representation are used. The paper's four-dimensional triviality theorem is not an input. Its subsequent infinite-volume current discussion is also unnecessary for the draft's passage: the draft defines its limiting endpoint kernel by a ratio of free-state spin correlations. This does not infer convergence of a nonlocal current connection event merely from local weak convergence.

## 2. The finite counting proof includes all label coincidences

At a fixed total multigraph \(N=n_1+n_2\), distinguish the \(N_e\) copies of each edge. Assigning a copy to the first or second current gives the binomial factors in their product weight. The remaining common factor is \(\prod_e J_e^{N_e}/N_e!\). The mod-two boundary map on red edge subsets has fibers of equal size whenever they are nonempty; its image consists precisely of subsets with even intersection with every component. This proves the required switching equality at each fixed total current.

Let \(A\) be the parity reduction of the four *labels* \(a,b,c,d\). In a total current of boundary \(A\), each component contains an even number of these labels counted with multiplicity. Components carrying labels therefore partition them either into one block of four or into two blocks of two. This proves the pointwise identity
\[
\mathbf1_{c\leftrightarrow d}
+\mathbf1_{b\leftrightarrow d}
+\mathbf1_{b\leftrightarrow c}
=1+2\mathbf1_{\text{all four labels connected}}.
\]
Coincident labels always lie in the same component, and a vertex is connected to itself. Thus the argument continues to hold on every diagonal.

Switching each pair product into the \((A,\varnothing)\) source sector, then switching once more with the all-connected event inserted, gives exactly
\[
U_4(a,b,c,d)
=-2g(ab)g(cd)\,\mathbb P^{ab,cd}(a\leftrightarrow c).
\tag{1}
\]
There is no extra diagonal correction. Two checks illustrate the repeated-label issue without replacing the all-graph proof. If all labels are the same, the connection event is certain and \(U_4=-2\). If \(a=b\) and \(c=d\), the identity reduces to the ordinary two-sourceless-current connection identity \(G(a-c)^2=\mathbb P^{\varnothing,\varnothing}(a\leftrightarrow c)\); both sides of (1) then equal \(-2G(a-c)^2\).

The bound \(0\le K_4=-U_4\le2g(ab)g(cd)\le2\) is therefore correct for every labeled tuple. Passing finite spin coefficients through free exhaustion, then dividing by the positive limiting pair correlations, yields the endpoint probability kernel \(r\in[0,1]\) used in the draft.

## 3. Endpoint differentiation has the necessary centering

For a nonzero nonnegative source \(w\), the two endpoints of one pair have law
\[
\mathsf P_w(x,y)=w_xw_yG(x-y)/V_w,
\qquad
\pi_w(x)=w_x(Gw)_x/V_w.
\]
Two independently sampled endpoint pairs followed by the conditional connection indicator give
\(\mathcal B(w)=2\mathsf Q_w(I)\). The all-equal terms make \(\mathcal B(w)>0\) for every nonzero finite source. Nonnegative absolutely summable sources pass by truncation, since the spin coefficients are bounded.

For a differentiable positive source on fixed finite support, put \(h=\dot w/w\) and \(k=\frac12\partial_t\log V_w=\mathbb E_{\pi_w}h\). The endpoint law's logarithmic derivative is
\[
H_4-4k,\qquad H_4=\sum_{j=1}^4h(X_j).
\]
In particular \(\mathbb E H_4=4k\). Hence
\[
\dot{\mathcal B}
=2\operatorname{Cov}_{\mathsf Q_w}(\mathbf1_I,H_4).
\tag{2}
\]
After conditioning on \(I\), the endpoint weight is proportional to \(w_aw_bw_cw_dK_4(a,b,c,d)\), which is symmetric in all four labels. This proves
\[
\partial_t\log\mathcal B
=4\big(\mathbb E[h(X_1)\mid I]-\mathbb E_{\pi_w}h\big).
\tag{3}
\]
The factor four and the subtraction of the ordinary endpoint mean both check.

Writing \(\mathcal I_w=\operatorname{Var}_{\mathsf P_w}(h(X)+h(Y))\), the unconditional endpoint pairs are independent, so \(\operatorname{Var}H_4=2\mathcal I_w\). Cauchy--Schwarz gives the draft's constant
\[
|\dot{\mathcal B}|
\le2\sqrt{\mathcal B(1-\mathcal B/2)\mathcal I_w}
\le4\sqrt{\mathcal B(1-\mathcal B/2)\operatorname{Var}_{\pi_w}h}.
\]
This is a stable bound on one normalized cumulant. It is not a decay or integrability estimate for its scale derivative. The identity \(\mathcal B=3\sum_jp_j^2\) is consistent with the already reviewed Lee--Yang mass convention: the fourth coefficient in \(\sum_j\log(1+p_jz^2/2)\) is \(-\sum_jp_j^2/8\).

For the Gaussian probe later in the note, its logarithmic source derivative is unbounded as a function of the lattice site. This introduces no hidden finite-support exception: the Gaussian and all its finitely many scale derivatives are absolutely summable uniformly on compact positive \(N\)-intervals. Bounded spin coefficients then justify differentiating the source sums and passing the truncated versions of (2)--(3). The positive fourth deficit is not replaced by a putative macroscopic lower bound.

## 4. Both native positive-growth examples are valid

For two distinct spins in the actual state, \(0<g=G(x)<1\) follows from a positive finite path and finite energy. Spin-flip symmetry determines their complete two-spin law. Direct expansion yields
\[
V_q=1+2gq+q^2,\qquad
\mathcal B_g(q)=2-\frac{4(1-g^2)q^2}{V_q^2},
\]
\[
\mathcal B'_g(q)=
\frac{8(1-g^2)q(q^2-1)}{V_q^3}.
\]
Thus increasing one positive source coefficient gives both possible signs of the normalized derivative, at different positive \(q\)'s. This is a statement about a finite source in the prescribed critical model.

The homogeneity argument is also valid: for a degree-zero differentiable source statistic, \(DF(w)[w]=0\). At an interior positive source, adding a sufficiently large multiple of \(w\) makes any direction nonnegative without changing its derivative. A universal nonnegative-direction sign would therefore force all derivatives to vanish.

The remote adjacent-pair refinement needs no unproved many-spin mixing theorem. The complete three-spin law is determined by its three pair correlations and zero odd moments. The two remote correlations tend to zero by the infrared bound, while the adjacent pair correlation stays fixed. This gives exactly the independent anchor/pair limit used in the draft. If the pair variance is \(F=2(1+g_1)\) and its deficit is \(b=(1+3g_1)/(1+g_1)\), then
\[
b_\infty'(q)=
\frac{4qF(bq^2F-2)}{(1+q^2F)^3}>0
\quad\text{when}\quad q>(1+3g_1)^{-1/2}.
\]
That interval contains weights strictly below one. The finite three-spin moments and their \(q\)-derivatives are continuous polynomials before their positive variance denominator; strict positivity of the derivative therefore persists for sufficiently large finite separation.

Neither example refutes a sign theorem restricted to dilation of one prescribed radial probe. The draft states that boundary correctly.

## 5. Gaussian center-of-mass reduction and all constants

For \(w_N(x)=e^{-|x|^2/(2N^2)}\), completing the square for two endpoints gives
\[
|u|^2+|u+d|^2=2|u+d/2|^2+\frac{|d|^2}{2}.
\]
Thus \(R_2=|d|^2/2\) and the relative Gaussian weight is \(e^{-|d|^2/(4N^2)}\), as stated.

For four endpoints \(u+d_i\) with \(d_1=0\),
\[
\sum_{i=1}^4|u+d_i|^2
=4|u+\bar d|^2+R_4,\qquad
R_4=\frac14\sum_{i<j}|d_i-d_j|^2.
\]
On each coordinate triple \((d_2,d_3,d_4)\), the quadratic-form matrix is \(I-\frac14\mathbf1\mathbf1^{\mathsf T}\), whose eigenvalues are \(1,1,1/4\). Therefore
\[
\frac14\sum_{i=2}^4|d_i|^2\le R_4\le\sum_{i=2}^4|d_i|^2.
\tag{4}
\]
In particular the relative four-endpoint sums are genuinely nine-dimensional positive-definite Gaussian lattice sums, with no undamped translation direction left over.

The Gaussian Fourier integral gives
\[
\Theta_{n,N}(b)=
\left(\frac{2\pi}{n}\right)^{3/2}N^3
\sum_{k\in\mathbb Z^3}
e^{-2\pi^2N^2|k|^2/n}e^{2\pi i k\cdot b}.
\]
Its nonzero Fourier modes and their logarithmic \(N\)-derivatives converge absolutely and are bounded uniformly in \(b\) by \(Ce^{-cN^2}\) and \(CN^2e^{-cN^2}\). No convergence of an Ising observable is involved in this identity.

The exact common-translation prefactors are consequently
\[
V_N=\pi^{3/2}N^3Z_2(1+e_2),\qquad
C_N=(\pi/2)^{3/2}N^3Z_4(1+e_4).
\]
Their quotient gives precisely
\[
\mathcal B_N=(2\pi)^{-3/2}N^{-3}\frac{Z_4}{Z_2^2}
\big(1+O(e^{-cN^2})\big).
\tag{5}
\]
The power \(N^{-3}\) and the constant \((2\pi)^{-3/2}\) both check.

## 6. Differentiating the relative errors is justified

The draft does not differentiate an unspecified big-O remainder. It writes \(e_n(N)=\mathbb E_{n,N}\delta_{n,N}\), so
\[
\dot e_n=
\mathbb E_{n,N}\dot\delta_{n,N}
+\operatorname{Cov}_{n,N}
\left(\delta_{n,N},R_n/N^2\right).
\tag{6}
\]
The first term has the uniform Fourier bound. For the second, the diagonal terms give \(Z_2\ge1\) and \(Z_4\ge2\), while \(0\le G\le1\) and \(0\le K_4\le2\). The two-point quadratic form and (4) imply
\[
\mathbb E_{n,N}(R_n/N^2)\le C N^{3(n-1)}
\quad(n=2,4;\ N\ge1).
\tag{7}
\]
For example, the four-point numerator is bounded by a constant times
\(\sum_{d\in\mathbb Z^9}(|d|^2/N^2)e^{-c|d|^2/N^2}=O(N^9)\).
The strictly positive diagonal denominator is enough; a critical exponent or macroscopic cumulant lower bound is not needed.

Since \(R_n/N^2\ge0\),
the covariance in (6) is at most
\(2\|\delta_{n,N}\|_\infty\mathbb E_{n,N}(R_n/N^2)\) in absolute value. A fixed polynomial factor is absorbed by decreasing the exponential constant. Hence \(|\dot e_n|\le Ce^{-c'N^2}\). For all sufficiently large \(N\), \(1+e_n\) is bounded away from zero, so the logarithm in (5) can indeed be differentiated with the same exponential order.

The resulting identity is therefore valid:
\[
\partial_{\log N}\log\mathcal B_N
=-3+\mathbb E_{4,N}(R_4/N^2)
-2\mathbb E_{2,N}(R_2/N^2)+O(e^{-cN^2}).
\tag{8}
\]
The term \(-3\) counts one remaining translation volume in the connected numerator and two in the squared variance. It is not lost under variance normalization.

As consistency checks on the algebra, for the independent-spin coefficient kernel only the all-equal connected tuple survives, giving \(Z_2=1,Z_4=2\) and the expected \(N^{-3}\) normalized deficit. For the constant-spin coefficient kernels \(G=1,K_4=2\), the leading relative spread means are 3 and 9, so \(-3+9-2\cdot3=0\), as required by constant deficit. These are algebraic limiting checks, not substitutes for the native theorem or simulations of the critical state.

## 7. Review conclusion and retained gap

No mathematical correction was required. The exact repeated-label switching, normalized source derivative, finite native sign examples, and Gaussian theta differentiation all pass independent proof review.

Equation (8) leaves a concrete comparison between two positive but different macroscopic endpoint laws. The ordinary positivity inequalities do not compare their relative spreads. A bound such as
\(\mathbb E_{4,N}R_4\le2\mathbb E_{2,N}R_2+3N^2\)
would give a one-sided logarithmic response up to an integrable error, but it is not established by the reviewed argument. Fixed-window current-IIC projection does not apply uniformly to these moving endpoints. Even convergence of this one Binder statistic would leave the remaining zero coordinates and full spin-field law to be controlled.

The audit therefore supports the draft as a precise response reduction and an exact limitation on a proposed monotonicity route. It does not close fixed pure-power normalization, a nonzero limiting fourth cumulant, full-sequence spin uniqueness, or conformal covariance.
