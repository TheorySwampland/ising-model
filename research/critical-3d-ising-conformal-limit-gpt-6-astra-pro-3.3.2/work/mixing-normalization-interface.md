# What quantitative current mixing gives the finite-deletion amplitude

Research date: 2026-10-06 UTC. Author: amplitude_batch16, independent unit 3.3.2. This note derives exact interfaces from the new quantitative-current-mixing manuscript, PM3 and PM29–PM30, at its revised SHA256 16f5264942b8601483867e43b642baf0a625faf605345ffb7b29898eda179c6b. Its main proof is under independent review. No earlier frozen manuscript or peer unit is changed.

The quantitative theorem improves finite-deletion limits and native averaged history/exterior independence. A single conditioned history still retains its own probability in the denominator. The theorem concerns widely separated windows and has a nonintegrable logarithmic rate. It therefore does not yet control the primitive required for fixed pure-power normalization.

## 1. Uniform convergence of the actual finite-deletion ratio

For a deterministic finite edge set \(B\), write
\[
D_B=\{n_e=0\text{ for every }e\in B\},\quad
d_B=\mu^\varnothing(D_B)>0,\quad
a_B(x)=\frac{\mu^{x\infty}(D_B)}{d_B}.
\tag{NI1}
\]
The native conditional construction and finite partition factorization were proved in this unit's finite-deletion-potential.md and retained in RD1–RD3. In particular, at finite endpoint \(y\),
\[
\mu^{xy}(D_B)=d_B\frac{G^B(x,y)}{G(x,y)}.
\tag{NI2}
\]
This identity holds in the prescribed infinite free current law by finite local partition identities. Edge deletion preserves vertices. It includes sets \(B\) that disconnect \(x\) from sufficiently distant endpoints; then the relevant amplitude is zero.

Assume \(x\) and all endpoints of \(B\) lie in \(\Lambda_n\), \(y\notin\Lambda_N\), and \(n\le N^{1/600}\), with \(N\) above the PM threshold. The zero-count event \(D_B\) is part of the complete local count record. PM29 and (NI1)–(NI2) therefore give
\[
\boxed{
\left|\frac{G^B(x,y)}{G(x,y)}-a_B(x)\right|
\le\min\left\{1,\frac{C}{d_B\sqrt{\log N}}\right\}.
}
\tag{NI3}
\]
The truncation by one uses \(0\le G^B/G\le1\) from GKS and \(0\le a_B\le1\) from its limiting definition. No lower bound on \(a_B\) is required for (NI3).

The zero-count probability has the exact spin representation and bound
\[
d_B=\left\langle e^{-\beta_c\sum_{e\in B}\sigma_e}\right\rangle
\ge e^{-\beta_c|B|}.
\tag{NI4}
\]
Hence the right side of (NI3) is at most
\[
\min\{1,C e^{\beta_c|B|}/\sqrt{\log N}\}.
\tag{NI5}
\]
For every fixed \(B\), this is a genuine rate for its original amplitude. It also holds for deterministic growing families \(B=B_N\) in the allowed local window. For example, if \(|B_N|\le(1/2-\varepsilon)\beta_c^{-1}\log\log N\), then (NI5) is at most \(C(\log N)^{-\varepsilon}\). This statement keeps both the support-radius condition and the edge-count cost.

## 2. Native averaged histories versus one selected history

Let \(L_n\) be the complete local count record of one original IIC current, and \(O_N\) its complete exterior count record, using the conventions of PM. Total variation disintegrates exactly:
\[
\left\|\mathcal L(L_n,O_N)
-\mathcal L(L_n)\otimes\mathcal L(O_N)\right\|_{\rm TV}
=
E_{L_n}\left[
\left\|\mathcal L(O_N\mid L_n)-\mathcal L(O_N)\right\|_{\rm TV}
\right].
\tag{NI6}
\]
The local record is countable, and the exterior count space is a standard countable product, so the conditional laws in this formula exist. The equality follows by summing the variation of the signed conditional kernels over the common local marginal.

PM30 gives the bound \(C/\sqrt{\log N}\) on (NI6), uniformly when \(n\le N^{1/600}\). By data processing, the same estimate holds after replacing \(L_n\) by any measurable local history record \(H=h(L_n)\):
\[
\boxed{
E_H\left[
\left\|\mathcal L_{\mu^{x\infty}}(O_N\mid H)
-\mathcal L_{\mu^{x\infty}}(O_N)\right\|_{\rm TV}
\right]\le C/\sqrt{\log N}.
}
\tag{NI7}
\]
For a first-exit backbone history from a smaller cube, include its inspected crossing edges in the local record by enlarging the inner radius by one. This is an estimate under the original sampled-history law; no inverse near-history amplitude occurs in the average.

Its observable is the original current outside a much larger cube. It neither reveals the whole continuation immediately after the inner exit nor compares two kernels produced by erasing an arbitrary old edge set. Those were the different full-future and erasure questions treated in RD and NH.

For a single event \(D_B\), put \(p_B(x)=d_Ba_B(x)\). If \(p_B(x)>0\), data processing to the binary record \(1_{D_B}\) and disintegration give
\[
2p_B(x)
\left\|\mathcal L(O_N\mid D_B)-\mathcal L(O_N)\right\|_{\rm TV}
\le C/\sqrt{\log N}.
\tag{NI8}
\]
To verify the factor, the signed difference of the conditional law on \(D_B^c\) from the marginal is \(-p_B/(1-p_B)\) times the corresponding difference on \(D_B\). Summing the two binary contributions gives \(2p_B\) times the displayed variation. The cases \(p_B=1\) and \(p_B=0\) are respectively trivial and undefined as conditioning.

Thus, for the native \(B\)-deleted IIC, defined by conditioning on \(D_B\),
\[
\boxed{
\left\|\mathcal L_{\mu_B^{x\infty}}(O_N)
-\mathcal L_{\mu^{x\infty}}(O_N)\right\|_{\rm TV}
\le
\min\left\{1,\frac{C}{2d_Ba_B(x)\sqrt{\log N}}\right\},
\quad a_B(x)>0.
}
\tag{NI9}
\]
The quantitative mixing theorem does not remove this denominator for an individually selected rare history. It also gives no bound on a quotient obtained by restoring a random set after sampling the history. The cancellation in (NI7) occurs because it uses the actual common history marginal.

## 3. A local source-insertion check and its limited two-point consequence

There is a bounded local observable that reads a nearest-neighbor two-point ratio. Let \(e=\{x,x+\mathbf e_j\}\), \(t=\tanh\beta_c\), and define
\[
h_e(n)=t\,1_{\{n_e\text{ even}\}}+t^{-1}1_{\{n_e\text{ odd}\}}.
\]
Removing one count from \(e\) in a finite current partition toggles its source boundary and gives
\[
E_{\mu^{xy}}(n_e/\beta_c)
=\frac{G(x+\mathbf e_j,y)}{G(x,y)}.
\]
Conditionally on the edge parity and the other counts, \(n_e\) has the corresponding even or odd Poisson weight. Its conditional mean divided by \(\beta_c\) is respectively \(t\) or \(t^{-1}\). Thus the exact bounded form is
\[
\boxed{\frac{G(x+\mathbf e_j,y)}{G(x,y)}
=E_{\mu^{xy}}h_e.}
\tag{NI10}
\]
This identity passes from finite volumes by local current convergence and the spin ratio. No uniform-integrability assertion for unbounded counts is needed.

The local IIC limit is invariant under every lattice symmetry fixing its root, because the far-endpoint limit is independent of the endpoint sequence. Therefore the limiting expectation of \(h_e\) is the same positive constant \(r_*\) for every root and adjacent orientation. Applying the same identity to the reciprocal ratio, rooted at \(x+\mathbf e_j\), gives \(r_*^2=1\), hence \(r_*=1\).

PM29 and the oscillation \(t^{-1}-t\) consequently yield, uniformly in the direction of the distant endpoint,
\[
\left|\frac{G(x+\mathbf e_j,y)}{G(x,y)}-1\right|
\le \frac{C(t^{-1}-t)}{\sqrt{\log |y-x|_\infty}}
\tag{NI11}
\]
for sufficiently large separation. This is an explicit local ratio modulus in the actual model. Iterating it along a path of length \(\ell\), staying at distance at least \(N\) from the far endpoint, gives only
\[
\left|\log\frac{G(x+h,y)}{G(x,y)}\right|
\le C\ell/\sqrt{\log N}.
\tag{NI12}
\]
It does not control a displacement comparable to \(N\). In particular it cannot be turned into a bounded dyadic-scale normalization increment by adding \(O(N)\) such local steps.

## 4. The fixed pure-power primitive remains a different estimate

The unchanged original problem requires one \(\Delta_\sigma\in(1/2,1)\) and one fixed \(c>0\) in
\(\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)\), together with full-sequence moment convergence and the normalized conformal two-point function. A necessary scalar test is already obtained by taking a fixed nonzero real Gaussian Schwartz function \(f\ge0\) and writing
\[
V_f(R)=\sum_{x,y}f(x/R)f(y/R)G(x,y).
\]
Full-sequence convergence with a fixed pure power itself gives dilation covariance on all test functions, by comparing \(\Phi_a(f(\lambda\,\cdot))\) with \(\Phi_{\lambda a}(f)\). Thus the covariance is homogeneous also as a distribution. Since \(2\Delta_\sigma<3\), its specified off-diagonal kernel is locally integrable and has a unique homogeneous extension: a translation-invariant contact term would be a derivative of the delta distribution, of homogeneity at least three, and is excluded. The required second-moment conclusion would therefore imply
\[
R^{-(6-2\Delta_\sigma)}V_f(R)
\longrightarrow
c^{-2}\iint f(u)f(v)|u-v|^{-2\Delta_\sigma}\,du\,dv
\quad\text{in }(0,\infty).
\tag{NI13}
\]
The lattice sums and their scale derivatives converge absolutely for this \(f\). Set
\[
\Psi_\Delta(t)=\log V_f(e^t)-(6-2\Delta)t.
\tag{NI14}
\]
Even this one-probe necessary condition asks for a finite real limit of \(\Psi_\Delta(t)\). Its exact primitive is
\[
\Psi_\Delta(t)-\Psi_\Delta(t_0)
=\int_{t_0}^t
\left[\frac{d}{ds}\log V_f(e^s)-(6-2\Delta)\right]\,ds.
\tag{NI15}
\]
Absolute integrability of the integrand would suffice; a separately proved cancellation giving convergence of this primitive could also suffice. Neither is supplied by PM or (NI3)–(NI12).

There are three concrete gaps. First, the theorem controls fixed-source current records at \(n\le N^{1/600}\), whereas the normalization derivative compares source positions and correlations throughout a window of radius \(R\) at that same scale. Second, the derivative uses its own source-weighted spin law and normalization; it is not a bounded local/exterior current test with a uniformly controlled density. Third, the available \(1/\sqrt{\log N}\) error is itself nonintegrable in logarithmic scale. PM does not even assert that this error bounds the integrand in (NI15); granting that additional assertion would still not prove convergence of the primitive.

Equivalently, along \(R=2^k\), fixed-power convergence requires convergence of the signed sum of increments
\[
\sum_{j<k}\left[
\log\frac{V_f(2^{j+1})}{V_f(2^j)}
-(6-2\Delta)\log2\right].
\tag{NI16}
\]
A bound of order \(k^{-1/2}\) on a separate mixing error is neither an estimate of these increments nor a summable domination for them. This is a limitation of the established implication; it is not a counterexample to fixed-power normalization in the critical Ising model.

The new results give a rate for every fixed deterministic deletion and for actual averaged local histories versus the distant exterior. The remaining original task is to relate comparable-scale normalization changes to an integrable or cancelling quantity under the native source weights, while also identifying the exponent and a positive non-Gaussian limit. No original obligation is declared completed by this interface note.
