# Conditional Gaussianization of every sublinear cell scale

Research date: 2026-10-08 UTC. Unit **Ising 3.3.8**, batch 02.

## 1. Result and distinction between the two scales

This note works in the prescribed infinite-volume critical free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\). The observation scale \(L=1/a\) is any sufficiently large **real** number. The integer \(r\) is the spacing of a deterministic grid on the same lattice. No new temperature, coupling, disorder, or resampling of the grid spins is introduced.

Write
\[
 M_L(f)=\sum_x\sigma_x f(x/L),\qquad
 \Gamma_L^2=\mathbb E M_L(\psi)^2,\qquad X_L(f)=M_L(f)/\Gamma_L,
 \tag{CG1}
\]
where the fixed nonnegative smooth compact reference \(\psi\) is at least one on a unit cube. As established and source-audited in [the batch-01 grid theorem](amplitude-mechanism.md), with
\[
 G(z)=\mathbb E\sigma_0\sigma_z,\qquad
 \chi_n=\sum_{|z|_\infty\le n}G(z),
\]
one has, for all large real \(L\),
\[
 c_\psi L^3\chi_{\lfloor L\rfloor}\le\Gamma_L^2
 \le C_\psi L^3\chi_{\lfloor L\rfloor}.
 \tag{CG2}
\]
For \(2\le r\le\lfloor L\rfloor\), define
\[
 q_{L,r}=\chi_r/\chi_{\lfloor L\rfloor}\le1,\qquad
 \varepsilon_{L,r}=q_{L,r}^{3/2}(r/L)^{3/2}.
 \tag{CG3}
\]

There is a concrete field \(Y_{L,r}\), equal to the conditional predictor from the grid plus a conditionally Gaussian field inside its cells, with the following properties:

1. Its conditional mean and conditional covariance agree **exactly** with those of \(X_L\), for every pair of signed Schwartz probes and every \(L,r\). In particular \(\mathbb E Y_{L,r}(\psi)^2=1\), using the original \(\Gamma_L\).
2. For every fixed \(n\) and real Schwartz probes, all mixed moments differ by \(O(\varepsilon_{L,r})\). The assertion remains valid after multiplication by any grid-measurable random variable of absolute value at most one.
3. Every \(C_b^3\) functional of the whole field in a specified weighted negative Sobolev space has an \(O(\varepsilon_{L,r})\) expectation error, also with such a multiplier.
4. For every deterministic integer choice \(r(L)=o(L)\), the two families have the same possible strong-\(\mathcal S'\) limit laws, including full-sequence convergence whenever it holds for either family; every fixed mixed-moment limit transfers.

This extends the deletion theorem, whose small error required \(q_{L,r}\to0\). Here the discarded variance is allowed to remain of order one: it is retained as a random conditional Gaussian covariance. The approximation does not assert that \(X_L-P_rX_L\) is small, that the conditional covariance becomes deterministic, or that the original field has a Gaussian limit.

## 2. Exact conditional law and construction of the replacement

Set
\[
 \Sigma_r=\{x:\text{some }x_i\in r\mathbb Z\},\quad
 \mathcal F_r=\sigma(\sigma_x:x\in\Sigma_r),\quad
 P_r=\mathbb E[\,\cdot\mid\mathcal F_r].
 \tag{CG4}
\]
The cells are \(C_{r,z}=rz+\{1,\ldots,r-1\}^3\). Finite-range DLR gives conditional independence of all cells given \(\mathcal F_r\); the conditional law in each cell is its original ferromagnetic Ising law with the signed field induced by the observed boundary spins. The finite-union DLR argument establishing this statement in the infinite state is given in the cited batch-01 proof.

For \(x,y\) in a cell \(C\), put
\[
 m_x=\mathbb E[\sigma_x\mid\mathcal F_r],\qquad
 Q_C(x,y)=\operatorname{Cov}(\sigma_x,\sigma_y\mid\mathcal F_r).
 \tag{CG5}
\]
Conditional FKG and the arbitrary-real-field inequality of Ding--Song--Sun give, also after every real signed source tilt within \(C\),
\[
 0\le Q_{C,h}(x,y)\le
 \langle\sigma_x\sigma_y\rangle^{\mathrm f}_{C,0}
 \le G(x-y),\qquad
 \sup_x\sum_{y\in C}Q_{C,h}(x,y)\le\chi_r.
 \tag{CG6}
\]
The source is [arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/html/2107.09243v3). Its signed-field and graph scope was directly checked in batch 01. No assertion that the covariance decreases along each signed field direction is needed.

On an extension of the original probability space, independently for each cell conditional on \(\mathcal F_r\), let
\[
 g_C=Q_C^{1/2}\zeta_C,\qquad \zeta_C\sim N(0,I_C),
 \tag{CG7}
\]
with all \(\zeta_C\) independent of the spins. Define
\[
 Y_{L,r}(f)
 =P_rX_L(f)+\Gamma_L^{-1}\sum_C\sum_{x\in C}g_{C,x}f(x/L).
 \tag{CG8}
\]
The matrix square root is the ordinary measurable nonnegative square root of a finite PSD matrix. The same \(g_{C,x}\)'s define all probes and all observation scales at a fixed \(r\), so this is a random distribution rather than a separate Gaussian chosen for each probe.

At a grid site the residual is zero. Inside a cell, \(Q_C(x,x)\le1\). Thus for every fixed \(L\) the sampled Schwartz Gaussian series is absolutely convergent almost surely: its expected absolute sum is bounded by \(\Gamma_L^{-1}\sum_x|f(x/L)|\). Gaussian tail bounds and Borel--Cantelli also give at most polynomial growth of the countable family \(g_{C,x}\) almost surely. Consequently (CG8) defines a real tempered distribution. The Hilbert construction below gives a second, directly quantitative justification.

For all real probes \(f,g\),
\[
\begin{aligned}
 \mathbb E[Y_{L,r}(f)\mid\mathcal F_r]&=P_rX_L(f),\\
 \operatorname{Cov}(Y_{L,r}(f),Y_{L,r}(g)\mid\mathcal F_r)
 &=\Gamma_L^{-2}\sum_C\sum_{x,y\in C}
       Q_C(x,y)f(x/L)g(y/L)\\
 &=\operatorname{Cov}(X_L(f),X_L(g)\mid\mathcal F_r).
\end{aligned}
\tag{CG9}
\]
Total covariance therefore gives
\[
 \mathbb E Y_{L,r}(f)Y_{L,r}(g)=\mathbb E X_L(f)X_L(g).
 \tag{CG10}
\]
This is an exact identity before any limit. In particular, no new reference normalizer or scalar coboundary is required.

## 3. A conditional Hilbert moment lemma

Let \(\mathcal H\) be a real Hilbert space and \(v_x\in\mathcal H\), with finitely many sites in one cell. Set
\[
 U_C=\sum_{x\in C}v_x(\sigma_x-m_x),\qquad
 V_C=\sum_{x\in C}v_xg_{C,x},\qquad
 K_C=\chi_r\sum_{x\in C}v_x\otimes v_x,\quad
 a_C=\operatorname{Tr}K_C=\chi_r\sum_{x\in C}\|v_x\|^2.
 \tag{CG11}
\]
For any \(h\in\mathcal H\), integrating the tilted variance bound twice gives
\[
 \mathbb E[e^{\langle h,U_C\rangle}\mid\mathcal F_r]
 \le \exp\!\left(\tfrac12\langle h,K_Ch\rangle\right).
 \tag{CG12}
\]
Indeed, for real coefficients \(b_x=\langle h,v_x\rangle\), (CG6) and
\(2|b_xb_y|\le b_x^2+b_y^2\) give
\[
 \sum_{x,y}b_xb_yQ_{C,\mathrm{tilted}}(x,y)
 \le\sum_{x,y}|b_xb_y|Q_{C,\mathrm{tilted}}(x,y)
 \le\chi_r\sum_xb_x^2.
 \tag{CG13}
\]
Centering sets both the log MGF and its derivative at zero to zero. This proves (CG12). The argument is a Schur estimate at every tilted field, not an inference of Loewner order from entrywise inequalities.

For every fixed \(p\ge1\),
\[
 \mathbb E[\|U_C\|^p\mid\mathcal F_r]
 +\mathbb E[\|V_C\|^p\mid\mathcal F_r]
 \le C_p a_C^{p/2}.
 \tag{CG14}
\]
The constants are independent of the dimension of the span of the \(v_x\)'s. To see this without a dimension loss, first derive scalar subgaussian moments from Chernoff's bound and integration of the tail. For an independent standard Gaussian \(Z\) in that finite-dimensional span,
\[
 \mathbb E_Z\langle Z,u\rangle^{2k}=(2k-1)!!\,\|u\|^{2k}.
 \tag{CG15}
\]
The scalar moment bound from (CG12), followed by Gaussian integration, bounds the corresponding expectation by a constant times
\(\mathbb E_Z\langle Z,K_CZ\rangle^k\). If \(\lambda_j\) are the eigenvalues of \(K_C\), convexity applied to the weights \(\lambda_j/\sum_i\lambda_i\) gives
\[
 \mathbb E_Z\langle Z,K_CZ\rangle^k
 \le (2k-1)!!\,(\operatorname{Tr}K_C)^k.
 \tag{CG16}
\]
This proves the even moment bound and then all \(p\) by interpolation. If \(a_C=0\), both vectors are zero. The Gaussian vector \(V_C\) satisfies the same bound because its covariance is bounded by \(K_C\) as a quadratic form, by (CG13) at zero tilt.

In particular, this proof does **not** compare Taylor coefficients of two ordered MGFs or infer the sharp Gaussian \(2k\)-th moment constant for \(U_C\). Only a finite \(C_p\) is used.

## 4. Replacement of every cell: a uniform conditional estimate

Let \(P\) be an \(\mathcal F_r\)-measurable Hilbert vector. Suppose
\[
 A=\sum_Ca_C<\infty,\qquad a_*=\sup_Ca_C.
\]
For \(F\in C_b^3(\mathcal H)\), condition on \(\mathcal F_r\) and replace \(U_C\) by \(V_C\) one cell at a time. In a single replacement write \(W\) for the common background, which includes \(P\) and all other current summands. Conditional on \(\mathcal F_r\), \(W\) is independent of the cell being replaced. The linear and quadratic Taylor terms at \(W\) agree exactly because \(U_C,V_C\) are centered with the same covariance. The integral cubic remainder is bounded by \(\|D^3F\|_\infty\|u\|^3/6\). Therefore
\[
\begin{aligned}
 &\left|\mathbb E\!\left[
   F(P+\sum_CU_C)-F(P+\sum_CV_C)
   \mid\mathcal F_r\right]\right|\\
 &\hspace{1cm}\le C\|D^3F\|_\infty\sum_Ca_C^{3/2}
 \le C\|D^3F\|_\infty A\sqrt{a_*}.
\end{aligned}
\tag{CG17}
\]
The same inequality is valid for real and imaginary parts of a complex-valued \(F\). Finite sums suffice for the argument. For countably many cells, centered independence gives conditional \(L^2(\mathcal H)\) convergence whenever the covariance traces are summable, and bounded continuity passes (CG17) to the limit.

The right side is deterministic if the chosen proxies \(a_C\) are deterministic. Hence (CG17) may be multiplied by any \(\mathcal F_r\)-measurable \(B\), \(|B|\le1\), before taking expectation. Conditional odd moments generally do not vanish; no third-order cancellation has been assumed.

## 5. Whole-field theorem and the sublinear-cell rate

Fix \(s>3/2\), \(\rho(u)=(1+|u|^2)^{-2}\), and define
\[
 \mathcal H_s=\{T:\rho T\in H^{-s}(\mathbb R^3)\},\qquad
 \|T\|_{\mathcal H_s}=\|\rho T\|_{H^{-s}}.
 \tag{CG18}
\]
Identify this space isometrically with \(H^{-s}\). For a cell site let
\[
 v_x=\Gamma_L^{-1}\rho(x/L)\delta_{x/L}\in H^{-s}.
\]
Since \(\|\delta_u\|_{H^{-s}}^2=c_s<\infty\), (CG11) has deterministic proxy
\[
 a_C=c_s\chi_r\Gamma_L^{-2}\sum_{x\in C}\rho(x/L)^2.
 \tag{CG19}
\]
The elementary sampled estimates \(\sum_x\rho(x/L)^2\le CL^3\) and
\(\sup_C\sum_{x\in C}\rho(x/L)^2\le r^3\), together with (CG2), imply
\[
 A\le Cq_{L,r},\qquad
 a_*\le Cq_{L,r}(r/L)^3,\qquad
 \sum_Ca_C^{3/2}\le C\varepsilon_{L,r}.
 \tag{CG20}
\]
The norm and source constants are independent of the grid phase; shifted grids satisfy the same estimates.

Apply (CG17) with \(P=\rho P_rX_L\). For every \(F\in C_b^3(\mathcal H_s)\) and every \(\mathcal F_r\)-measurable \(|B|\le1\),
\[
 \boxed{\;
 |\mathbb E\,B[F(X_L)-F(Y_{L,r})]|
 \le C_{s,\psi}\|D^3F\|_\infty\varepsilon_{L,r}.
 \;}
 \tag{CG21}
\]
This is a comparison of the entire random distribution in a concrete Hilbert space. In particular, a fixed finite vector of signed Schwartz evaluations obeys the same rate in its \(C_b^3\) test metric. For its characteristic function, the third-derivative factor is bounded by a constant times the cube of the frequency norm and of the relevant probe seminorms.

The small parameter is the volume fraction occupied by a single cell in the observation region, multiplied by the total variance proxy. It does not require the total conditional residual variance to tend to zero.

## 6. All fixed signed mixed moments, including stable insertions

For definiteness use \(p_t(f)=\sup_u(1+|u|)^t|f(u)|\) with fixed \(t>3\). The established critical pairing/envelope estimate is
\[
 \sup_L\mathbb E|X_L(f)|^k\le C_{k,t,\psi}p_t(f)^k.
 \tag{CG22}
\]
Conditional Jensen gives the same bound for \(P_rX_L(f)\).

For a scalar probe, use in (CG11) the coefficient \(v_x=\Gamma_L^{-1}f(x/L)\). Then
\[
 A\le C q_{L,r}p_t(f)^2,\qquad
 a_*\le C q_{L,r}(r/L)^3p_t(f)^2.
 \tag{CG23}
\]
After scaling assume \(p_t(f)=1\), so \(A\le C\) and \(a_*\le C\).

In a polynomial replacement of degree \(n\), conditional independence gives exactly
\[
 \mathbb E[(W+U_C)^n-(W+V_C)^n\mid\mathcal F_r]
 =
 \sum_{j=3}^n {n\choose j}\,
 \mathbb E[W^{n-j}\mid\mathcal F_r]\,
 \mathbb E[U_C^j-V_C^j\mid\mathcal F_r].
 \tag{CG24}
\]
The centered part of \(W\) is a sum of cell residuals and Gaussians with total conditional subgaussian proxy at most \(A\). Its moments are therefore bounded uniformly conditionally. Thus, with \(P=P_rX_L(f)\), the absolute value of (CG24) is at most
\[
 C_n a_C^{3/2}(1+|P|^{(n-3)_+}).
 \tag{CG25}
\]
Here \(a_C^{j/2}\le C_n a_C^{3/2}\) for \(3\le j\le n\), and (CG14) supplies all needed moments. Integrating, using (CG22), and summing the cells proves the scalar assertion. Uniform higher moments justify truncation of the countable sums and passage to the limit.

By polarization, or by normalizing each input probe and using multilinearity,
\[
 \boxed{\;
 \left|\mathbb E B\!\left[
 \prod_{i=1}^nX_L(f_i)-\prod_{i=1}^nY_{L,r}(f_i)
 \right]\right|
 \le C_{n,t,\psi}\varepsilon_{L,r}\prod_{i=1}^np_t(f_i),
 \quad |B|\le1,\ B\in\mathcal F_r.
 \;}
 \tag{CG26}
\]
For \(n=1,2\), the difference is zero even conditionally, by (CG9). With \(B=1\), both fields are globally spin-flip symmetric: reversing the grid reverses the predictor and leaves \(Q_C\) unchanged, and the auxiliary Gaussian law is symmetric. Hence all odd annealed mixed moments also agree, each being zero. No such odd-moment assertion is made for an arbitrary insertion \(B\).

## 7. Strong-\(\mathcal S'\) tightness and full-sequence transfer

The source-audited positive covariance envelope in batch 01 gives
\[
 \sup_L\mathbb E\|X_L\|_{\mathcal H_s}^2<\infty.
 \tag{CG27}
\]
Equation (CG10), followed by Fourier integration of the nonnegative variance, gives the same bound for \(Y_{L,r}\), uniformly in \(L,r\). A bounded second moment in a Hilbert norm does not by itself give tightness in that same norm. The needed compactness is as follows.

Let
\[
 \widetilde{\mathcal H}_{s+1}
 =\{T:(1+|u|^2)^{-3}T\in H^{-s-1}\}.
\]
The inclusion \(\mathcal H_s\to\widetilde{\mathcal H}_{s+1}\) is compact. In the unweighted coordinates it is multiplication by \((1+|u|^2)^{-1}\) from \(H^{-s}\) to \(H^{-s-1}\). With a compact smooth cutoff, this is compact by local Rellich compactness (equivalently apply its adjoint from \(H^{s+1}\) to \(H^s\)). The cutoff tails tend to zero in operator norm because the multiplier and every derivative required for Sobolev multiplication tend uniformly to zero there. This proves compactness by norm approximation. The target Hilbert space embeds continuously into the **strong** dual \(\mathcal S'\): for every bounded Schwartz set the \(H^{s+1}\) norm of \((1+|u|^2)^3 f\) is bounded.

Markov's inequality applied to (CG27), followed by this compact embedding, proves tightness of both families in the target separable Hilbert space, hence in strong \(\mathcal S'\). Their finite-dimensional characteristic functions differ by a quantity tending to zero whenever \(r(L)=o(L)\), by (CG21). Along any sequence, a jointly tight pair of laws has subsequential limits with the same characteristic functional. Schwartz evaluations distinguish distributions and determine these tight laws. Therefore the two marginal sequences have exactly the same limit laws on every such subsequence. In particular,
\[
 \boxed{\quad
 X_L\Longrightarrow X\ \text{for all real }L\to\infty
 \quad\Longleftrightarrow\quad
 Y_{L,r(L)}\Longrightarrow X\ \text{for all real }L\to\infty .
 \quad}
 \tag{CG28}
\]
Every fixed mixed-moment limit transfers by (CG26), with uniform integrability also following from its proof and (CG22). This is an equivalence of convergence statements, not a proof that either family converges.

## 8. Useful schedules and exact preservation of the normalization problem

For \(r(L)=\max(2,\lfloor L^\alpha\rfloor)\), \(0<\alpha<1\), the proved error is
\[
 \varepsilon_{L,r(L)}\le C L^{-3(1-\alpha)/2}.
 \tag{CG29}
\]
For \(L_j=2^j\) and \(r_j=\max(2,\lfloor L_j/(1+j)^p\rfloor)\),
\[
 \varepsilon_{L_j,r_j}\le C(1+j)^{-3p/2};
 \qquad p>2/3\ \Longrightarrow\ \sum_j\varepsilon_{L_j,r_j}<\infty.
 \tag{CG30}
\]
Thus a bounded physical region may have only a polynomial number \(O((1+j)^{3p})\) of retained cells along the dyadic observation sequence, while preserving every fixed mixed moment to a summable error. The grid still carries many microscopic spins and its law is not identified.

The same construction covers finitely many physical scales \(b_iL\) on the same spin configuration. Either use the joint probes \(f_i(\cdot/b_i)\) with common denominator \(\Gamma_L\), or divide the corresponding coordinates by \(\Gamma_{b_iL}/\Gamma_L\). For finitely many fixed \(b_i>0\), (CG2) and the previously audited fixed-factor susceptibility comparison bound these ratios above and below. The finite-vector estimate and all mixed-moment bounds therefore remain of the stated order, provided \(r\) is eventually below every \(b_iL\).

The Gaussianization uses exactly \(\Gamma_L\), not an adjusted or fitted normalizer. Accordingly the question whether
\[
 \Gamma_L/L^\kappa\longrightarrow\gamma\in(0,\infty)
 \tag{CG31}
\]
is left **identical**. If (CG31) and a variance-normalized full limit are independently proved, multiplying (CG28) by the convergent factor \(\Gamma_L/L^\kappa\) transfers the corresponding fixed-power fields and all their moments. This note does not produce \(\kappa=3-\Delta_\sigma\), show \(2<\kappa<5/2\), or prove (CG31). A summable approximation to each unknown original law is not a summable bound on the change between successive original laws.

## 9. A local random white covariance, and its controlled difference

There is a further useful description for smooth probes. Define inside each cell the **random row mass**
\[
 \lambda_x=\sum_{y\in C}Q_C(x,y),\qquad 0\le\lambda_x\le\chi_r,
 \tag{CG32}
\]
and let \(\lambda_x=0\) on the grid. The diagonal form with entries \(\lambda_x\) dominates \(Q_C\) as a matrix, because
\[
 \sum_x\lambda_x b_x^2-\sum_{x,y}Q_C(x,y)b_xb_y
 =\frac12\sum_{x,y}Q_C(x,y)(b_x-b_y)^2\ge0.
 \tag{CG33}
\]
More generally its bilinear difference has the exact polarization of this formula. On an extension, add to \(g_C\) a centered independent conditional Gaussian of covariance \(\operatorname{diag}(\lambda)-Q_C\). Their sum has diagonal covariance, hence has conditionally independent coordinates with variances \(\lambda_x\). This constructs a field
\[
 Y^{\mathrm{loc}}_{L,r}(f)
 =P_rX_L(f)+\Gamma_L^{-1}\sum_x\sqrt{\lambda_x}\,\xi_x f(x/L),
 \tag{CG34}
\]
where, conditional on the grid, the \(\xi_x\)'s are independent standard Gaussians. The law, rather than the particular coupling, is the assertion in (CG34).

For fixed smooth Schwartz probes, (CG33), the mean-value theorem within a cell, and the weighted sampled-square bound give
\[
 \left|\operatorname{Cov}(Y^{\mathrm{loc}}(f),Y^{\mathrm{loc}}(g)\mid\mathcal F_r)
 -\operatorname{Cov}(Y(f),Y(g)\mid\mathcal F_r)\right|
 \le C_{f,g}q_{L,r}(r/L)^2
 \tag{CG35}
\]
uniformly over the boundary. One may for example bound the gradients by the seminorm
\(\sup_u(1+|u|)^t|\nabla f(u)|\), \(t>3\); points in the same cell differ by at most \(\sqrt3r/L\le\sqrt3\), so their polynomial envelopes are comparable.

In the described coupling the added Gaussian vector is conditionally centered and independent of \(Y\). Taylor expansion through degree one gives a \(C_b^2\) expectation error of at most the covariance-trace bound in (CG35). The same conditional polynomial expansion, starting with degree two, gives that order for every fixed mixed moment, using the moment bounds already proved. Consequently
\[
 \left|\mathbb E B\,[F(X_L(f_1),\ldots)-F(Y^{\mathrm{loc}}_{L,r}(f_1),\ldots)]\right|
 \le C_F\{\varepsilon_{L,r}+q_{L,r}(r/L)^2\}
 \tag{CG36}
\]
for fixed \(C_b^3\) finite-vector observables, and the same rate holds for fixed mixed moments. The second term is retained separately: if \(q_{L,r}\) is very small it need not be smaller than \(\varepsilon_{L,r}\).

The diagonal Gaussian describes local white fluctuations with a **random intensity determined by the grid**. Averaging \(\lambda_x\) is not justified. The colored version (CG8) preserves the exact covariance and reference variance; the local version (CG34) incurs the displayed order-two covariance error. Neither statement turns the field into an independent deterministic white-noise perturbation.

## 10. Relation to prior results, failures, and what remains

The adopted inputs are exactly the DLR, DSS, fixed-factor susceptibility, and signed-test pairing/envelope results already audited in [batch 01](../output/batch-01.md) and its [source ledger](../input/research-source-ledger.json). The primary finite-graph theorem is linked in Section 2. All remaining estimates and constructions are proved here; no result from another unit's newly posted summary is used as an extra assumption.

For orientation, remote snapshot 74cbd4b46942c393345d1d760e64bcfbc5b38af8 also contains:

* critical-3d-ising-conformal-limit/work/fk-conditional-white-noise.md: conditional FK Gaussianization **assuming** a critical white covariance tangent. That assumption is not imposed or proved here.
* critical-3d-ising-conformal-limit/work/innovation-white-noise.md: the separate \(L^{-3/2}\) white limit of bounded-range single-site DLR innovations. The cells here grow, their covariance stays random, and no mixing rate or white limit is invoked.
* critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/independent-vacancy-schwartz-gaussianization.md: a separately randomized vacancy experiment with an additional vanishing Binder-deficit branch. This is not the conditional law of the original revealed-grid experiment.
* critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-block-normalization.md: symmetric deterministic averaging of the source at a sublinear block radius. Its source Taylor estimate is distinct from a replacement of the conditional nonlinear cell law.

The first two texts were read in full during this batch; the latter two were read only to check definitions, hypotheses, and scope and are **not adopted proof inputs**. Their precise blobs and intake scope are recorded in the batch-02 ledger.

The old \(L^2\) deletion argument was deliberately not applied outside its proved range. Summing absolute single-site errors would lose the useful cell volume factor. Treating the cells as zero-field laws would be incorrect: their conditional third moments can be nonzero, so the proved replacement is third-order, not a presumed fourth-order one. Averaging the conditional covariance would discard fluctuations not controlled by DSS. The nonnegative matrix difference in (CG33) does justify the distinct local approximation with its explicit error.

The next missing physical-scale estimate concerns the joint law of the predictor \(P_rX_L\) and its random conditional covariance as \(L\) changes. The current theorem allows \(r=L/(\log L)^p\) with a summable replacement error on dyadic scales, but does not control that retained law. Non-Gaussianity, rotation invariance, clustering of the limiting field, smooth separated-point kernels, and special-conformal covariance remain unproved for the full original target.

## 11. Verification status

The main argument is analytic and uses no numerical fit or finite critical-point surrogate. An independent review and a targeted exact conditional-moment calibration are recorded separately in the message and check directories. Those checks concern the cancellations, random covariance, and replacement identities; they do not replace the infinite-state proof or establish a scaling exponent.
