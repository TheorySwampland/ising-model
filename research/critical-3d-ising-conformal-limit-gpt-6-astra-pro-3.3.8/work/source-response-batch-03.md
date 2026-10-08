# All-real source pressure, grid entropy, and a block-resampling bracket

Research date: 2026-10-08 UTC. Unit **Ising 3.3.8**, batch 03.

## 1. Setup and the new control

Use the original infinite-volume critical free, zero-field, nearest-neighbor
Ising state, its fixed-reference normalization
\[
 X=X_L(f)=\Gamma_L^{-1}\sum_x\sigma_x f(x/L),\qquad
 \Gamma_L^2=\mathbb E\left(\sum_x\sigma_x\psi(x/L)\right)^2,
                                                               \tag{SR1}
\]
and the grid sigma-field \(\mathcal F_r\) from
[the cell theorem](cell-gaussianization.md). Here \(L\) is any sufficiently
large real number, \(2\le r\le\lfloor L\rfloor\), and \(f\) is a real,
possibly signed Schwartz function. Put
\[
 M_r=\mathbb E[X\mid\mathcal F_r],\quad
 Q_r=\operatorname{Var}(X\mid\mathcal F_r),\quad
 a_C=\chi_r\Gamma_L^{-2}\sum_{x\in C} f(x/L)^2,
 \quad S_r=\sum_Ca_C^{3/2}.                              \tag{SR2}
\]
All sums here are over cell interiors; the grid spins are observed exactly.
The actual-state susceptibility comparison gives
\[
 A_r:=\sum_Ca_C\le C_fq_{L,r},\qquad
 \sup_Ca_C\le C_fq_{L,r}(r/L)^3,
 \quad S_r\le C_f\varepsilon_{L,r},                    \tag{SR3}
\]
where \(q_{L,r}=\chi_r/\chi_{\lfloor L\rfloor}\le1\) and
\(\varepsilon_{L,r}=q_{L,r}^{3/2}(r/L)^{3/2}\).

The conditional log pressure
\(K_r(t)=\log\mathbb E[e^{tX}\mid\mathcal F_r]\) has the following
pathwise estimate, with deterministic constants valid for **all real**
\(t\):
\[
 \begin{split}
 K_r(t)&=tM_r+\tfrac12t^2Q_r+\rho_r(t),\\
 |\rho_r(t)|&\le\tfrac23S_r|t|^3,\\
 |\rho_r'(t)|&\le2S_rt^2,\\
 |\rho_r''(t)|&\le4S_r|t|.
 \end{split}                                                   \tag{SR4}
\]
The error does not involve an exponential-in-\(t\) hidden constant. This
improves the kind of real-source control available from bounded-functional
replacement: it compares positive expectations and their logarithms, and
also controls the actual conditional magnetic mean and variance under every
real source tilt. It does not control a derivative with respect to \(L\).

## 2. Proof of the all-real third-derivative bound

Given the grid, the cell interiors are independent. For one cell write
\(U_C=\Gamma_L^{-1}\sum_{x\in C}f(x/L)(\sigma_x-P_r\sigma_x)\).
The conditional boundary field may be signed. Tilting by any real \(tU_C\)
adds another real signed field, so the same finite-graph theorem applies:
conditional FKG and Ding--Song--Sun's arbitrary-real-field inequality give
\[
 0\le\operatorname{Cov}_{C,h}(\sigma_x,\sigma_y)
 \le G_C^{\mathrm f,0}(x,y)\le G(x-y),\qquad
 \sup_x\sum_{y\in C}\operatorname{Cov}_{C,h}(\sigma_x,\sigma_y)
 \le\chi_r.                                             \tag{SR5}
\]
The primary theorem is [arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/html/2107.09243v3).
Its graph and signed-field hypotheses were audited in the earlier grid and
cell notes. The last two steps are zero-field ferromagnetic volume
monotonicity and the cell diameter bound. No monotonicity of covariance along
an arbitrary signed field direction is asserted.

Let \(k_C(t)=\log\mathbb E[e^{tU_C}\mid\mathcal F_r]\). Schur's bound
using (SR5) gives \(0\le k_C''(t)\le a_C\) for every real \(t\).
Moreover, under the tilted cell law at \(t\), the centered source
\(Y=U_C-\mathbb E_tU_C\) satisfies
\[
 \mathbb E_t e^{uY}\le e^{a_Cu^2/2}\quad(u\in\mathbb R).
                                                               \tag{SR6}
\]
This follows by integrating the same variance bound along the source from
\(t\) to \(t+u\). Consequently
\(\mathbb P_t(|Y|\ge v)\le2e^{-v^2/(2a_C)}\),
\(\mathbb E_tY^2\le a_C\), and
\(\mathbb E_tY^4\le16a_C^2\). Cauchy--Schwarz now gives
\[
 |k_C'''(t)|=|\mathbb E_tY^3|
 \le(\mathbb E_tY^2\,\mathbb E_tY^4)^{1/2}
 \le4a_C^{3/2}\qquad(t\in\mathbb R).                  \tag{SR7}
\]
If \(a_C=0\), the assertion is interpreted directly with \(U_C=0\).

Summing cells yields \(|K_r'''(t)|\le4S_r\) for every real \(t\).
Since \(K_r(0)=0\), \(K_r'(0)=M_r\), and \(K_r''(0)=Q_r\), integration
gives all three inequalities in (SR4), including their constants.

There is no infinite-volume analyticity claim hidden here. For each fixed
\(L\), Schwartz decay gives \(\sum_x|f(x/L)|<\infty\), so \(X\) is
bounded. Truncating the collection of cells gives uniform convergence of the
sources; their real MGFs and every fixed derivative converge on compact real
intervals. The cell derivative bounds are summable by (SR3); integrating them
therefore gives the stated bounds in the limit, simultaneously for all real
\(t\). The whole real line follows by taking a countable increasing family
of compact intervals. Thus source values growing with \(L/r\) are allowed;
the displayed polynomial error itself may of course then be large.

## 3. The true magnetic grid law and its relative entropy

Write
\[
 A_r(t)=tM_r+\tfrac12t^2Q_r,\quad
 \delta_r(t)=\tfrac23S_r|t|^3,\quad
 \Psi(t)=\log\mathbb E e^{tX},\quad
 \widehat\Psi_r(t)=\log\mathbb E e^{A_r(t)}.             \tag{SR8}
\]
Taking positive expectations in the two sides of
\(A_r-\delta_r\le K_r\le A_r+\delta_r\) gives
\[
 |\Psi(t)-\widehat\Psi_r(t)|\le\delta_r(t).             \tag{SR9}
\]
This is a log-pressure error, rather than an error in an unbounded test with
an unspecified source-dependent constant.

Let \(\mu_t\) be the genuine source-tilted spin law
\(d\mu_t/d\mu=e^{tX-\Psi(t)}\). Its marginal on the actual grid is
\(\pi_t\), with density \(e^{K_r(t)-\Psi(t)}\) relative to the original
grid marginal. Let \(\widehat\pi_t\) instead have grid density
\(e^{A_r(t)-\widehat\Psi_r(t)}\). This second measure is exactly the grid
marginal obtained by tilting the conditional Gaussian replacement. Then
\[
 \frac{d\pi_t}{d\widehat\pi_t}
 =\frac{e^{\rho_r(t)}}{\mathbb E_{\widehat\pi_t}e^{\rho_r(t)}},
 \qquad
 e^{-2\delta_r(t)}\le\frac{d\pi_t}{d\widehat\pi_t}
                  \le e^{2\delta_r(t)},                       \tag{SR10}
\]
and the two relative entropies satisfy
\[
 \boxed{\quad
 D(\pi_t\Vert\widehat\pi_t),\ D(\widehat\pi_t\Vert\pi_t)
 \le\tfrac12\delta_r(t)^2
 =\tfrac29S_r^2|t|^6.\quad}                           \tag{SR11}
\]
Indeed set \(h(u)=\log\mathbb E_{\widehat\pi_t}e^{u\rho_r(t)}\).
Under every interpolating tilt, the random variable \(\rho_r(t)\) lies in
\([-\delta_r,\delta_r]\); hence \(h''(u)=\operatorname{Var}_u\rho_r
\le\delta_r^2\). The two entropies are
\(h'(1)-h(1)=\int_0^1u h''(u)\,du\) and
\(h(1)-h'(0)=\int_0^1(1-u)h''(u)\,du\), respectively. This proves (SR11)
without any comparison of microscopic densities to Gaussian densities.
In the usual probability convention for total variation, Pinsker's inequality
also gives
\(\|\pi_t-\widehat\pi_t\|_{\mathrm{TV}}
\le\min(1,\delta_r(t)/2)\).

The exact response decomposition in the true tilted state is
\[
 \Psi'(t)=\mathbb E_{\pi_t}K_r'(t),\qquad
 \Psi''(t)=\mathbb E_{\pi_t}K_r''(t)
                    +\operatorname{Var}_{\pi_t}K_r'(t).       \tag{SR12}
\]
Equations (SR4), (SR10)--(SR12) connect the genuine conditional magnetic
response to \(M_r+tQ_r\) and \(Q_r\), with a controlled grid-law error.
They retain the fluctuation term in (SR12); suppressing that term would
incorrectly remove the principal remaining dependence on the grid.

These entropy comparisons are solely between two laws on the **same grid
sigma-field**. The full original source is discrete and its Gaussianized
source generally is not. No finite relative entropy between those two full
source laws is claimed.

## 4. An exact nested identity and its endpoint-only error

For \(r\mid s\), the grid sigma-fields satisfy
\(\mathcal F_s\subseteq\mathcal F_r\). The tower property gives, for every
real \(t\), the exact identity
\[
 \mathbb E[e^{K_r(t)}\mid\mathcal F_s]=e^{K_s(t)}.       \tag{SR13}
\]
Using the two deterministic errors in (SR4) before taking logarithms gives
\[
 \boxed{\quad
 \left|\log\mathbb E[e^{A_r(t)}\mid\mathcal F_s]-A_s(t)\right|
 \le\delta_r(t)+\delta_s(t).\quad}                    \tag{SR14}
\]
This compares the endpoints of any finite divisibility chain; there is no
factor equal to its number of intermediate levels. Equivalently the
conditional expectation of \(e^{A_r(t)-A_s(t)}\) lies between
\(e^{-\delta_r-\delta_s}\) and \(e^{\delta_r+\delta_s}\).
The actual exponential record \(e^{K_r(t)}\) is an exact reverse martingale.

Differentiating the exact identity at zero, or using conditional total
variance directly, gives
\[
 M_s=\mathbb E[M_r\mid\mathcal F_s],\qquad
 Q_s=\mathbb E[Q_r\mid\mathcal F_s]
                     +\operatorname{Var}(M_r\mid\mathcal F_s).\tag{SR15}
\]
For a finite vector of signed probes the same formula holds as an identity
of covariance matrices, with a nonnegative last term. This is stronger than
an annealed orthogonality statement, but it still permits plateaux in which
one of the two terms carries essentially all the variance. The separate
[nested-grid path theorem](hierarchy-gaussianization-batch-03.md) controls the
joint law of the entire predictor record without a number-of-levels loss.

## 5. A native block heat-bath bracket with a smaller error scale

The following auxiliary dynamics acts on the actual conditional cell law,
without changing the coarse grid, the temperature, or the source weights.
Given \(\mathcal F_r\), independently reset each full cell from its original
conditional Ising law at rate one, starting in that conditional stationary
law. Denote its centered scalar contribution at time \(u\) by \(U_C(u)\)
and let
\[
 U(u)=\sum_CU_C(u)=X(u)-M_r,\qquad
 q_C=\mathbb E[U_C(0)^2\mid\mathcal F_r],\quad Q_r=\sum_Cq_C.
                                                               \tag{SR16}
\]
The block generator satisfies \(\mathcal L_rU=-U\). Therefore
\[
 N_T=U(T)-U(0)+\int_0^TU(u)\,du                         \tag{SR17}
\]
is a square-integrable martingale for the grid plus dynamical filtration.
A cell jump replaces \(U_C\) by an independent copy \(U_C'\). Its
conditional squared-jump rate is
\(\mathbb E[(U_C'-U_C)^2\mid U_C,\mathcal F_r]=q_C+U_C^2\).
Thus the predictable bracket is exactly
\[
 \langle N\rangle_T
 =\int_0^T\left(Q_r+\sum_CU_C(u)^2\right)du.           \tag{SR18}
\]
For each stationary reset cell, a centered function of that cell has
time covariance \(e^{-|u-v|}\) times its static variance: no reset has
probability \(e^{-|u-v|}\), and after at least one reset the endpoint is
independent. Distinct cells are conditionally independent. Consequently
\[
 \begin{split}
 &\mathbb E\left[
 (\langle N\rangle_T-2TQ_r)^2\mid\mathcal F_r\right]\\
 &\quad=2(T-1+e^{-T})\sum_C
        \operatorname{Var}(U_C(0)^2\mid\mathcal F_r)\\
 &\quad\le32(T-1+e^{-T})\sum_Ca_C^2\\
 &\quad\le C_f(T\wedge T^2)q_{L,r}^2(r/L)^3.
 \end{split}                                                   \tag{SR19}
\]
The equality follows from
\(\int_0^T\int_0^Te^{-|u-v|}\,du\,dv=2(T-1+e^{-T})\).
The inequality uses the conditional fourth moment bound
\(\mathbb E U_C^4\le16a_C^2\) and
\(\sum_Ca_C^2\le A_r\sup_Ca_C\). Constants are independent of the
revealed grid and of \(T\ge0\).

With the convention
\(\mathcal E_r(F,F)=-\mathbb E[F\mathcal L_rF\mid\mathcal F_r]\),
the Dirichlet form on this linear source is exactly
\[
 \mathcal E_r(X,X)=Q_r,\qquad
 \Gamma_r(X)=\tfrac12\left(Q_r+\sum_CU_C^2\right),     \tag{SR20}
\]
where \(\Gamma_r\) denotes half the squared-jump rate. This supplies a
concrete original-state realization of the retained random variance as a
block Dirichlet form and as a concentrated martingale bracket.

For countably many cells, one can construct independent stationary marked
Poisson reset processes cell by cell. The deterministic absolute source
bound \(\sum_x|f(x/L)|<\infty\) gives uniform convergence in the cell
truncation of the source paths on compact time intervals. The centered
martingales converge in \(L^2\) uniformly on compact time intervals by their
summable bracket expectations. Formula (SR19) passes by the summable
fourth-moment bound. Thus a finite-volume dynamics approximation is not
silently being substituted for the critical infinite-volume state.

This is **auxiliary block-resampling time**, with a rate-one clock on an
entire cell. It is not physical dilation, not ordinary single-site Glauber
time, and not a claim about the dynamic critical exponent. A rate-one
spectral gap for a complete reset gives no new mixing bound for the
unmodified spin dynamics. Nor does concentration around the random \(Q_r\)
prove that \(Q_r\) becomes deterministic.

## 6. Failure ledger and relation to the original target

An initially tempting upper-tail consequence of (SR4) is vacuous for a
positive normalized source. If \(f\ge0\) and \(\operatorname{Var}X=1\),
(SR5) already gives pathwise
\[
 Q_r\le\Gamma_L^{-2}\sum_{x,y}f(x/L)f(y/L)G(x-y)=1.    \tag{SR21}
\]
Hence any proposed bound on \(\mathbb P(Q_r>1+\delta)\) gives no new
information; that event is empty. This was caught before being promoted to
a research result. For signed probes, one cannot substitute their actual
zero-field variance for the Schur proxy in the arbitrary-field bound.

Useful joint constraints on the positive-source predictor and the deficit
\(1-Q_r\) are developed by the separate FK branch, which uses (SR4) as an
input. They are not counted here as an independent discovery. This note's
new estimates are the all-real pressure jets, the same-grid entropy bound,
the endpoint nested pressure comparison, and the displayed actual-cell
reset bracket identity and error.

None supplies decay of \(q_{L,r}\), convergence of the retained grid law,
integrable physical-scale drift, a pure-power normalizing amplitude, or the
full-sequence non-Gaussian conformal scaling limit. The distinction matters:
an accurate reduced source experiment can still have an unknown evolving
predictor and random covariance. The complete original problem remains the
target, and these are finite-lattice quantitative reductions within that
problem.

The independent exact check
[`source_response_reset.py`](../check/source_response_reset.py) verifies
the reset generator, squared-jump bracket, centered-square eigenfunction,
and two-cell tensorization with rational conditional Ising weights. Its
result is saved separately. It verifies finite identities; it neither tests
the arbitrary-field theorem over a continuum of fields nor supplies
critical asymptotics. No broad numerical scan was used.
