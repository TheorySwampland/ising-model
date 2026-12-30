# A linear localized heat certificate for the full original Gaussian source

**Review status:** passed the root's complete [independent non-author review](review-gaussian-linear-heat.md), with the historical lifetime inputs kept outside the new heat theorem's dependencies.

Date: 2026-10-07, batch 8. Unit 3.3.4. This note extends the linear observation-heat estimate of [deletion-clock-bridge.md, §§6–7](deletion-clock-bridge.md) to the **unchanged, untruncated Gaussian magnetic source**. It independently reconstructs the necessary full-source and tail estimates from the new equal-status unit 3.3.2 input. The resulting sufficient criterion has a first power of the positive heat gap. No positive scale-uniform gap is proved.

## 1. Source record and precise scope

All four peer files below were fetched through the GitHub plugin at the fixed commit `db4d44703309c9d88a38273b44e4dd55c9b21060` and read in full, including both reviews. Their common prefix is `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/`.

| File | Exact Git blob | Use here |
|---|---|---|
| [gaussian-observation-heat-criterion.md](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-observation-heat-criterion.md) | `ddd7e9e2fd072fc283e2bcf2692ac0711c16b6fd` | GH1–GH12: full Gaussian matrix, observation mass and energy; GH19–GH23: squared-gap criterion and heat saturation |
| [review-gaussian-observation-heat-criterion.md](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-gaussian-observation-heat-criterion.md) | `c126b5dfa67ac39077cbbe71dd74fdb5abb40caa` | Independent peer review, checked against the actual proof rather than adopted by its verdict |
| [lifetime-surviving-covariance.md](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lifetime-surviving-covariance.md) | `6cfabe1a8a0d89d2b499ee86c7328bcda8aa14bc` | Finite-scope screen in §7; no independent positive event lower bound |
| [review-lifetime-surviving-covariance.md](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-lifetime-surviving-covariance.md) | `02d31c7f2ce2001b48cf4ac4859086be806ef7d3` | Checks the lifetime normalization and limit order; historical inputs are not automatically recertified here |

The Gaussian adaptation and its original squared-gap estimate are credited to that peer. The present additional step is the uniform plateau bound for the **full** normalized endpoint vector, followed by entrywise heat-kernel domination and its exact fourth-defect contraction. The source-matrix positivity was already independently sourced and proved in our [deletion-transfer.md, §1](deletion-transfer.md): Ding–Song–Sun, arXiv:2107.09243v3, Corollary 1.3 (1.4), applies to signed external fields on finite ferromagnetic graphs. No infinite-volume pressure is differentiated. The whole proof below is analytic; no numerical evidence is used.

## 2. Full magnetic source and exact contraction

Work in the prescribed infinite-volume free, zero-field critical nearest-neighbor Ising state on \(\mathbb Z^3\), with \(G(z)=\mathbb E\sigma_0\sigma_z\). For every real \(N\ge1\), set
\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad M_N=\sum_xw_N(x)\sigma_x,
\quad V_N=\mathbb E M_N^2,\quad F_N(x)=\mathbb E(M_N\sigma_x),
\quad\delta_N=-\frac{\kappa_4(M_N)}{2V_N^2}.
\tag{2.1}
\]
At each fixed \(N\), \(w_N\in\ell^1\), so this sum and its source truncations converge uniformly over spin configurations. In particular all fixed cumulants converge. Define
\[
L_N(x,y)=-\frac{\kappa_4(M_N,M_N,\sigma_x,\sigma_y)}{2V_N}.
\]
Apply the finite signed-field Hessian argument with finite magnetic support, then take the free-volume limit, and finally remove that support cutoff in \(\ell^1\). This gives on every finite principal matrix
\[
L_N\succeq0,\qquad 0\le L_N(x,y)\le\frac{F_N(x)F_N(y)}{V_N},
\quad L_N(x,x)=\frac{F_N(x)^2}{V_N},\quad
\sum_{x,y}w_N(x)w_N(y)L_N(x,y)=\delta_NV_N.
\tag{2.2}
\]
Here the Hessian proves positive semidefiniteness, Lebowitz proves entrywise nonnegativity, \(\sigma_x^2=1\) gives the diagonal, and matrix Cauchy–Schwarz gives the upper bound. The last sum follows from bounded multilinearity; its terms are also nonnegative. Since \(G\ge0\) and \(G(0)=1\), \(F_N(x)\ge w_N(x)>0\).

Put
\[
u_N(x)=\sqrt{w_N(x)F_N(x)},\qquad
\psi_N(x)=u_N(x)/\sqrt{V_N},\qquad
A_N(x,y)=\sqrt{\frac{w_N(x)w_N(y)}{F_N(x)F_N(y)}}L_N(x,y).
\tag{2.3}
\]
The positive finite compressions of \(A_N\) have trace at most one. Their quadratic forms are bounded by the squared \(\ell^2\) norm, so they extend to a positive bounded operator; its summable diagonal makes it trace class. Consequently
\[
A_N\succeq0,\quad A_N(x,y)\ge0,\quad
\operatorname{Tr}A_N=\|\psi_N\|_2^2=1,\quad
\operatorname{Tr}(A_N^2)\le\delta_N.
\tag{2.4}
\]
The last inequality is the peer's purity estimate: each squared entry is at most \(w_N(x)w_N(y)L_N(x,y)/V_N\). The additional exact identity used here is
\[
\boxed{\quad\langle\psi_N,A_N\psi_N\rangle=\delta_N.\quad}
\tag{2.5}
\]
Indeed each summand on the left is exactly \(w_N(x)w_N(y)L_N(x,y)/V_N\). Nonnegative convergence justifies the infinite sum. The vector in (2.5) is the full \(\psi_N\), without observation truncation or a new normalization.

## 3. Observation mass, block variance and endpoint plateau

Fix \(\chi\in C_c^\infty((-2,2)^3)\), \(0\le\chi\le1\), with \(\chi=1\) on \([-1,1]^3\). Write \(\chi_{N,x}=\chi(x/N)\), \(q_N=\chi_Nu_N\), and
\[
\mu_{N,\chi}=\frac{\|q_N\|_2^2}{V_N}.
\tag{3.1}
\]
Let \(L=\lfloor N\rfloor\), \(Q_L=\{0,\ldots,L-1\}^3\),
\(\Gamma_L^2=\mathbb E(\sum_{Q_L}\sigma_x)^2\), and
\(\chi_L^{\rm sus}=\sum_{|z|_\infty\le L}G(z)\). The elementary cube tiling bound is
\[
\operatorname{Var}\sum_x h(x/L)\sigma_x\le p(h)^2\Gamma_L^2,
\qquad p(h)=\sum_{z\in\mathbb Z^3}\sup_{z+[0,1]^3}|h|.
\tag{3.2}
\]
For completeness, on each translated block the \(L^2\) norm is at most its coefficient supremum times \(\Gamma_L\), by \(G\ge0\) and translation invariance. Sum those norms by the triangle inequality. The Gaussian profiles \(h_s(y)=e^{-s^2|y|^2/2}\), \(s=L/N\in[1/2,1]\), have uniformly bounded \(p\). Retaining both indices in \(Q_L\) gives the reverse inequality. Thus
\[
c\Gamma_L^2\le V_N\le C\Gamma_L^2\le CL^3\chi_L^{\rm sus}.
\tag{3.3}
\]
On \(Q_L\), \(\chi_N=1\) and \(w_N\ge e^{-3/2}\). Keeping both indices in this block in \(\|q_N\|_2^2=\sum_{x,y}\chi_{N,x}^2w_N(x)w_N(y)G(y-x)\) yields
\[
0<\mu_*\le\mu_{N,\chi}\le1\qquad(N\ge1).
\tag{3.4}
\]
These comparisons reconstruct peer GH7 and require no critical exponent.

There is also a pointwise bound on every observation coordinate. If \(\chi_{N,x}>0\), then \(|x|_\infty<2N\), so \(w_N(x)\ge e^{-6}\). Whenever \(|z|_\infty\le L\), \(|x+z|_\infty\le3N\), whence
\[
F_N(x)=\sum_zG(z)w_N(x+z)\ge e^{-27/2}\chi_L^{\rm sus}.
\]
Combining this with (3.3) gives
\[
\boxed{\quad\psi_N(x)^2=\frac{w_N(x)F_N(x)}{V_N}
\ge cN^{-3}\quad\text{if }\chi_{N,x}>0.\quad}
\tag{3.5}
\]
The same \(\chi_L^{\rm sus}\) occurs above and below, so no fixed-factor susceptibility comparison or infrared estimate is hidden in this step. It works for every real \(N\ge1\), including \(L=1\).

## 4. Gaussian tails and the observation energy

Let \(\Lambda_N=\{-\lceil3N\rceil,\ldots,\lceil3N\rceil\}^3\), and let \(H_N=N^2\Delta_{\Lambda_N}^{\rm D}\), with positive Dirichlet Laplacian having diagonal 6 and internal nearest-neighbor entries \(-1\). It is an auxiliary observation operator. The spin correlations above remain those of the infinite original state.

Here is a full-source proof of the energy bound, reconstructing peer GH9–GH12. Set \(g_N=\sqrt{w_N}\). Since \(G\le1\) and the Gaussian is summable, \((\sqrt{G(z)}g_N(x+z))_z\) belongs to \(\ell^2\). The reverse triangle inequality gives, for each unit lattice vector \(e\),
\[
(\sqrt{F_N(x+e)}-\sqrt{F_N(x)})^2
\le\sum_zG(z)[g_N(x+e+z)-g_N(x+z)]^2.
\tag{4.1}
\]
The Gaussian derivative and the mean-value formula give, uniformly for \(N\ge1\),
\[
[g_N(x+e)-g_N(x)]^2\le CN^{-2}h(x/N),
\qquad h(y)=e^{-|y|^2/4}.
\tag{4.2}
\]
To see uniformity, the squared derivative is bounded by \(CN^{-2}(|x/N|+1)^2\exp[-|x/N|^2/2+C|x/N|]\); its polynomial and shift factors are absorbed by the wider Gaussian on the right.

Expanding \(u_N=g_N\sqrt{F_N}\) yields
\[
|u_N(x+e)-u_N(x)|^2
\le2F_N(x)|g_N(x+e)-g_N(x)|^2
+2w_N(x+e)|\sqrt{F_N(x+e)}-\sqrt{F_N(x)}|^2.
\tag{4.3}
\]
After summing, the first term is at most \(CN^{-2}\operatorname{Cov}(M_N(h),M_N)\), where \(M_N(h)=\sum_xh(x/N)\sigma_x\). By (4.1)–(4.2) and Tonelli, the second is at most
\[
CN^{-2}\sum_{x,y}w_N(x+e)h(y/N)G(y-x),
\]
which is the same type of covariance with the one-step translated full Gaussian source. Its variance is exactly \(V_N\). Applying (3.2) to the uniformly bounded family \(h((L/N)\,\cdot)\), then (3.3) and covariance Cauchy–Schwarz, bounds both covariances by \(CV_N\). All rearranged sums are nonnegative and finite; summability of \(G\) is not assumed. Hence
\[
\sum_{x,i}|u_N(x+e_i)-u_N(x)|^2\le CN^{-2}V_N.
\tag{4.4}
\]
Multiplication by \(\chi_N\) adds at most \(CN^{-2}\sum_xu_N(x)^2=CN^{-2}V_N\), since \(|\chi_{N,x+e}-\chi_{N,x}|\le C_\chi/N\). The zero extension of \(q_N\) has its support strictly inside \(\Lambda_N\). Its whole-lattice edge energy equals the Dirichlet form, so
\[
\boxed{\quad\frac{\langle q_N,H_Nq_N\rangle}{V_N}\le C_\chi.\quad}
\tag{4.5}
\]
In particular no source tails were discarded: they appear in \(F_N\), (4.1), and both covariance estimates.

## 5. The linear heat estimate

Write \(K_{N,t}=e^{-tH_N}\), zero-extended outside \(\Lambda_N\), and
\[
P_{N,t}^{\chi}=\operatorname{diag}(\chi_N)K_{N,t}
                    \operatorname{diag}(\chi_N).
\]
Killed-walk domination by the whole-lattice walk, followed by its Fourier formula, gives
\[
0\le K_{N,t}(x,y)
\le\frac1{(2\pi)^3}\int_{[-\pi,\pi]^3}
 e^{-4N^2t\sum_i\sin^2(p_i/2)}\,dp
\le CN^{-3}t^{-3/2}.
\tag{5.1}
\]
The last step uses \(\sin(|p_i|/2)\ge|p_i|/\pi\). It is valid also when \(N^2t<1\), when its upper bound is larger than a fixed constant. On the support of \(P_{N,t}^{\chi}\), (3.5) therefore proves
\[
0\le P_{N,t}^{\chi}(x,y)\le C_\chi t^{-3/2}\psi_N(x)\psi_N(y).
\tag{5.2}
\]
The matrix has finite observation support, so there is no trace interchange difficulty. Entrywise nonnegativity of \(A_N\), (5.2), and the full contraction (2.5) imply the new bound
\[
\boxed{\quad 0\le h_{N,\chi}(t):=\operatorname{Tr}(P_{N,t}^{\chi}A_N)
\le C_\chi t^{-3/2}\delta_N.\quad}
\tag{5.3}
\]
Only the observation heat test is localized. There is no assertion that the uncut heat kernel is dominated by \(\psi_N\psi_N^T\) arbitrarily far into Gaussian tails.

For the original even response, set
\[
\eta_N(x,y)=\frac{\operatorname{Cov}(M_N^2,\sigma_x\sigma_y)}{F_N(x)F_N(y)}
=2\left(1-\frac{V_NL_N(x,y)}{F_N(x)F_N(y)}\right).
\tag{5.4}
\]
Then \(0\le\eta_N\le2\) and \(\eta_N(x,x)=0\), by (2.2) and the cumulant expansion. Define
\[
b_{N,\chi}(t)=\frac{q_N^TK_{N,t}q_N}{V_N},\qquad
\mathcal F_{N,\chi}(t)=\frac1{V_N}\sum_{x,y}K_{N,t}(x,y)
q_N(x)q_N(y)\eta_N(x,y).
\tag{5.5}
\]
Both occurrences of the magnetic source in (5.4) are the full Gaussian. The exact matrix decomposition and (4.5) give
\[
h_{N,\chi}(t)=b_{N,\chi}(t)-\tfrac12\mathcal F_{N,\chi}(t),\qquad
\mu_{N,\chi}-C_\chi t\le b_{N,\chi}(t)\le\mu_{N,\chi},
\tag{5.6}
\]
where the lower bound uses \(e^{-t\lambda}\ge1-t\lambda\). Thus, with constants independent of real \(N\ge1\) and \(0<t\le1\),
\[
\boxed{\quad\delta_N\ge c_\chi t^{3/2}
\left[\mu_{N,\chi}-C_\chi t-\tfrac12\mathcal F_{N,\chi}(t)\right]_+.
\quad}
\tag{5.7}
\]
Here \([a]_+=\max(a,0)\). This is the requested original-source linear certificate. Peer GH21 proves the corresponding bound with the square of the positive bracket by Hilbert–Schmidt Cauchy–Schwarz. Equations (3.5), (5.2), and (2.5) retain more of the original source weighting and replace that square by a first power; no altered cumulant is being bounded.

## 6. Quantifiers, Gaussian saturation and the unresolved estimate

A sufficient actual-model input is one fixed \(t_0\in(0,1]\) and one \(a>0\) such that
\[
\mu_{N,\chi}-C_\chi t_0-\tfrac12\mathcal F_{N,\chi}(t_0)\ge a
\tag{6.1}
\]
for all sufficiently large \(N\). It gives \(\inf_{N\ge N_0}\delta_N\ge c_\chi t_0^{3/2}a>0\). A bound only along an unbounded chosen sequence gives only the corresponding subsequential witness. Allowing \(t_N\downarrow0\) loses this uniform implication through the explicit prefactor. Neither (6.1) nor any uniform positive-power fusion estimate is proved here.

For integer scales, (3.3) identifies the fourth deficit of the existing block-normalized Gaussian test \(f(x)=e^{-|x|^2/2}\):
\[
-\kappa_4(\Psi_N(f))=2\delta_N(V_N/\Gamma_N^2)^2.
\tag{6.2}
\]
The established moment convergence for [variance-field.md](variance-field.md) therefore makes every such tangent non-Gaussian if (6.1) holds at all large scales, and gives at least one non-Gaussian tangent if it holds only on an unbounded sequence. For real \(N_j\), put \(L_j=\lfloor N_j\rfloor\); the test \(f((L_j/N_j)\,\cdot)\) tends to \(f\) in Schwartz space, and the same uniform seminorm and moment bounds give the identical conclusion. This does not identify the original problem's fixed power or establish uniqueness or conformal covariance. No withdrawn all-order actual-spectator inequality is used; the compatible Gaussianity diagnostic is [gaussian-detection-repair.md](gaussian-detection-repair.md).

If \(\delta_{N_j}\to0\), (5.3) also improves the fixed-time saturation error to
\[
0\le2b_{N_j,\chi}(t)-\mathcal F_{N_j,\chi}(t)
\le C_\chi\delta_{N_j}t^{-3/2}.
\tag{6.3}
\]
Since \(\mu_{N,\chi}\ge\mu_*>0\), (5.6) and (6.3) imply
\[
\lim_{t\downarrow0}\liminf_j\frac{\mathcal F_{N_j,\chi}(t)}{\mu_{N_j,\chi}}
=\lim_{t\downarrow0}\limsup_j\frac{\mathcal F_{N_j,\chi}(t)}{\mu_{N_j,\chi}}=2,
\qquad
\lim_{t\downarrow0}\frac{\mathcal F_{N,\chi}(t)}{\mu_{N,\chi}}=0
\quad(N\text{ fixed}).
\tag{6.4}
\]
First fix \(t>0\) before taking the scale limit; no convergence of \(\mu_{N_j,\chi}\) is needed. The last limit uses the finite observation support, \(K_{N,t}\to I\), and the zero diagonal in (5.4). At a time varying with the defect, both the old square-root error and (6.3) need \(t\gg\delta_N^{2/3}\) to vanish. The new linear estimate does not by itself enlarge that time range.

## 7. Finite-scope screen of the new surviving-covariance lifetime result

The second peer manuscript has a useful exact change of observable, but does **not** provide a new positive critical event probability. In a finite original-source deletion experiment let
\[
C_j=\sum_{x,y\in A_{j+1}}w_xw_y
[G_{A_j}(x,y)-G_{A_{j+1}}(x,y)],\qquad
Y_j=C_j/V_0,\quad J_j=(V_j-V_{j+1})/V_0.
\]
It keeps the entire actual component history and the **initial** variance: \(0\le Y_j\le J_j\), \(\sum_jJ_j=1\). Throughout this section take \(0<\varepsilon<1\). The already audited full-lifetime clock gives, with \(a_*=10\sqrt2/(3\sqrt3)\),
\[
\mathbb P(\max_jY_j\ge\varepsilon)
\le\frac{a_*\sqrt\delta}{\varepsilon^2},\qquad
\delta\ge\frac{27}{200}\varepsilon^4
\mathbb P(\max_jY_j\ge\varepsilon)^2.
\tag{7.1}
\]
The new pure-survivor event is a sufficient certificate; (7.1) does not establish its positive probability. The direct-endpoint decomposition, using the original occupancy \(Q(x\in K)=F_0(x)^2/V_0\), gives
\[
s_0\le\delta-\mathbb EY_0\le2s_0,
\quad s_0=\frac{\sum_xw_xF_0(x)^3}{V_0^2},\qquad
\mathbb P(\max_jY_j\ge\varepsilon)
\ge\frac{(\delta-2s_0-\varepsilon)_+}{1-\varepsilon}.
\tag{7.2}
\]
The latter is conditional on the fourth deficit already being positive above the threshold. Its finite algebra checks: the direct loss is between \(\sum_{x\in K}w_xF_0(x)\) and twice that sum, and a random variable in \([0,1]\) has mean at most \(\varepsilon+(1-\varepsilon)\mathbb P(Z\ge\varepsilon)\).

For the Gaussian family the peer defines \(p_N^C(\varepsilon)\) by first exhausting the outer free volume at fixed finite source support, then removing that support cutoff, using a limsup at each stage and running each whole finite lifetime. Its LC12–LC14 combine (7.1)–(7.2) with the earlier Gaussian potential estimates to obtain
\[
p_N^C(\varepsilon)\le a_*\sqrt{\delta_N}/\varepsilon^2,
\qquad
\delta_N\le C/N+\varepsilon+(1-\varepsilon)p_N^C(\varepsilon).
\tag{7.3}
\]
This screen checks the clock/event algebra, the original variance, and the stated order of limits. It does not repeat the historical proof of the Gaussian potential upper bound used for the \(C/N\) error, and (7.3) is recorded with that explicit peer dependency. No part of §§2–6 depends on it. In particular (7.3) remains a vanishing/nonvanishing equivalence, not an independently established positive lower bound for \(p_N^C\).

The peer also gives a correct finite fixed-hole interpolation: after sampling \(K\) in \(A\), scale all couplings touching \(K\) by \(s\), set \(B=A\setminus K\), and integrate
\[
C_A(K)=\int_0^1\sum_{e:\,e\cap K\ne\varnothing}J_e
\operatorname{Cov}_{A,s;K}(M_{w,B}^2,\sigma_e)\,ds\ge0.
\tag{7.4}
\]
At \(s=0\), \(B\) has its free induced law; at \(s=1\), it has the original \(A\) marginal. The set \(K\) is not resampled under the interpolated couplings. Nonnegative integrands give no order-one lower integral for this irregular coupling cut. Neither this formula, fixed-window overlap uniqueness, nor a homogeneous small-perturbation estimate supplies (6.1).

The reusable new result of this note is (5.7) for the full original Gaussian source, with its complete normalization and tail proof. The missing strict even-channel gap, fixed-power normalization, unique scaling law and conformal-limit obligations remain open.
