# Thermal count factorization and exterior conditioning

Date: 2026-10-07. The newly audited [full-count current mixing theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/quantitative-current-mixing.md), commit `4aee7e7`, gives more than bounds for products of two observables. Combined with the accepted centered-current exponential estimates, it controls the complete local count law after an actual thermal perturbation and its conditional law given the entire exterior. The spin-correlation response factorization is a corollary; no priority claim is made for that scalar consequence. The complete proof passes the [fresh independent review](thermal-count-factorization-review.md).

## Setting and imported estimate

Use the prescribed infinite-volume free critical nearest-neighbor Ising state and its original integer-current laws. Assume
\[
 c(1+|z|)^{-p}\le G_c(z)\le C(1+|z|)^{-p},
 \qquad 1<p<\frac32,\qquad \chi_R=R^{3-p}.
 \tag{1}
\]
The power assumption is used for the energy and likelihood bounds below. The imported current-mixing theorem itself is unconditional at criticality.

Take source vertices \(a_1,a_2\), distance \(d=|a_1-a_2|_\infty\), integer radii \(R_1,R_2\ge1\), and
\[
 L=\lfloor d/3\rfloor,\qquad
 R=\max\{R_1,R_2\}\le L^{1/600},\qquad
 L\ge L_0,\qquad \varepsilon_L=(\log L)^{-1/2}.
 \tag{2}
\]
Let \(A_j\) be the full integer counts on edges internal to \(a_j+\Lambda_{R_j}\). Let \(E\) be the full count restriction to edges with both endpoints outside \(a_1+\Lambda_L\). For sufficiently large \(L_0\), \(A_2\) is a coordinate projection of \(E\). Set
\[
 P=\mathbf P_c^{a_1a_2},\qquad
 I_j=\mathcal L_{\mathbf P_c^{a_j\infty}}(A_j),
 \tag{3}
\]
where the IIC laws are the original critical single-current IIC laws. Total variation means \(\sup_B|P(B)-Q(B)|\).

The imported theorem, (PM3), (PM29), and (PM30), applies to a fixed number of original independent two-source and vacuum currents. It gives the complete joint-count comparison, not only a rectangular-event estimate. Projection and the endpoint comparison imply
\[
 \begin{split}
 \|P_{A_1,E}-I_1\otimes P_E\|_{\rm TV}&\le C\varepsilon_L,\\
 \|P_{A_1,A_2}-I_1\otimes I_2\|_{\rm TV}&\le C\varepsilon_L.
 \end{split}
 \tag{4}
\]
For the first line, first decouple \(A_1\) from \(E\), then replace its marginal by \(I_1\). For the second, project to \(A_2\) and replace that marginal using the endpoint comparison centered at \(a_2\). The normalizer \(G_c(a_1-a_2)\) remains that of the original sourced law.

## Actual thermal likelihood

For \(j=1,2\), let real coefficients \(|b_{j,e}|\le B\) be supported on the edges of the \(j\)-th block. The two supports are disjoint. Define
\[
 \begin{split}
 Z_j&=\chi_{R_j}^{-1}\sum_e b_{j,e}
       [\sigma_u\sigma_v-G_c(u-v)],\\
 U_j&=(\beta_c\chi_{R_j})^{-1}\sum_e b_{j,e}
       [n_e-\beta_cG_c(u-v)],\\
 W_j(\theta,n)&=
 \exp\!\left[-\frac{\theta}{\chi_{R_j}}
                   \sum_e b_{j,e}G_c(u-v)\right]
 \prod_e\left(1+\frac{\theta b_{j,e}}
                        {\beta_c\chi_{R_j}}\right)^{n_e}.
 \end{split}
 \tag{5}
\]
For real \(|\theta|\) sufficiently small, every factor is positive. This is the exact centered factorial likelihood for additive couplings
\[
 J_e=\beta_c+
 \theta_1b_{1,e}/\chi_{R_1}
 +\theta_2b_{2,e}/\chi_{R_2}.
 \tag{6}
\]
It is not the exponential count tilt \(e^{\theta U_j}\).

Put
\[
 F_j(\theta)=E_{I_j}W_j(\theta),\qquad
 M_j(\theta)=E_c e^{\theta Z_j}
            =\mathbf E_c^\varnothing W_j(\theta),\qquad
 I_j^\theta=\frac{W_j(\theta)}{F_j(\theta)}I_j.
 \tag{7}
\]
All normalizers in (7) are retained. There are constants \(\theta_*>0,C,c>0\), independent of the radii, profiles and source positions, such that for \(|\theta_j|\le\theta_*\),
\[
 \begin{gathered}
 E_P|W_j(\theta_j)|^4+
 E_{I_j}|W_j(\theta_j)|^4+
 \mathbf E_c^\varnothing|W_j(\theta_j)|^4\le C,\\
 F_j(\theta_j),\quad E_P W_j(\theta_j),\quad
 E_P[W_1(\theta_1)W_2(\theta_2)]\ge c,
 \qquad M_j(\theta_j)\ge1.
 \end{gathered}
 \tag{8}
\]
The same upper bounds hold on a slightly larger common complex parameter disk, with absolute values.

Here is the input and justification for (8). The accepted [centered-current and complex insertion estimates](growing-energy-odd-projection.md#centered-count-exponential-moment) apply uniformly to bounded profiles and arbitrary fixed source sets. For \(|W_j(z)|^4\), use the real count profile
\(4\beta_c\log|1+zb_{j,e}/(\beta_c\chi_{R_j})|\).
Its discrepancy from \(4\operatorname{Re}(zb_{j,e}/\chi_{R_j})\) has total at most
\[
 C_B|z|^2R_j^3/\chi_{R_j}^2
 =C_B|z|^2R_j^{2p-3}\le C_B|z|^2.
\]
Shrinking the disk gives the required exponential bound. The fixed-support IIC passage follows by uniform integrability on a larger disk. The uniform analytic expectations equal one at zero, so Cauchy estimates give their positive lower bounds on a smaller common real interval. For the product expectation use Hölder and the individual fourth moments first; this works also when \(R_1\ne R_2\). Finally, \(M_j\ge1\) is Jensen's inequality with the original critical centering.

For fixed support, the actual perturbed current law satisfies
\[
 \frac{d\mathbf P_J^{a_1a_2}}{dP}
 =\frac{W_1(\theta_1)W_2(\theta_2)}
        {E_P[W_1(\theta_1)W_2(\theta_2)]}.
 \tag{9}
\]
Prove the identity in finite free volume and exhaust with the support and sources fixed. Its deterministic centering cancels in the ratio. Similarly, for a single perturbed block, the far-source limit of the actual perturbed current is the original IIC reweighted by \(W_j/F_j\): local critical IIC convergence and the greater-than-one moment bound pass every finite count cylinder. Thus \(I_j^\theta\) has an actual fixed-support construction; no near-critical mixing theorem or joint growing-support IIC limit is assumed.

## Full law and conditional law

The two conclusions are
\[
 \boxed{
 \left\|
 \mathcal L_{\mathbf P_J^{a_1a_2}}(A_1,A_2)
 -I_1^{\theta_1}\otimes I_2^{\theta_2}
 \right\|_{\rm TV}
 \le C(\log L)^{-1/4},
 }
 \tag{10}
\]
and
\[
 \boxed{
 E_{\mathbf P_J^{a_1a_2}}
 \left\|
 \mathcal L_{\mathbf P_J^{a_1a_2}}(A_1\mid E)
 -I_1^{\theta_1}
 \right\|_{\rm TV}
 \le C(\log L)^{-1/4}.
 }
 \tag{11}
\]
The exterior in (11) is the entire infinite count restriction specified above, and the expectation uses its actual perturbed marginal. The statement is an averaged conditional bound, not a uniform estimate for every exterior configuration. Both results are uniform for the signed parameter square and coefficient arrays in (8).

We use the following elementary weighted-TV fact. If probability laws \(Q,Q'\) have TV distance at most \(\varepsilon\), a common nonnegative weight \(W\) obeys \(E_QW^2+E_{Q'}W^2\le C\), and both expectations of \(W\) are at least \(c>0\), then
\[
 \left\|
 \frac{WQ}{E_QW}-\frac{WQ'}{E_{Q'}W}
 \right\|_{\rm TV}\le C_c\sqrt{\varepsilon}.
 \tag{12}
\]
Indeed \(\int W\,d|Q-Q'|\le
[\int W^2\,d(Q+Q')]^{1/2}(2\varepsilon)^{1/2}\).
This controls both the unnormalized weighted difference and the difference of its normalizers.

Apply (12) to the second line of (4) with \(W=W_1W_2\). Under the actual law, its second moment is bounded by the product of the square roots of the individual fourth moments in (8). Under \(I_1\otimes I_2\), independence and the individual second moments suffice. The comparison's normalizer is exactly \(F_1F_2\). Equations (8)–(9) therefore prove (10).

For (11), instead apply (12) to the first line of (4). Write
\[
 \widehat P_E^{\,\theta_2}
 =\frac{W_2(\theta_2)}{E_{P_E}W_2(\theta_2)}P_E.
\]
This is the critical exterior marginal reweighted only by the second-block likelihood. It is a comparison law, and is not asserted to equal the actual exterior marginal under both perturbations. Since \(W_2\) is \(E\)-measurable, the reweighted product comparison is
\(I_1^{\theta_1}\otimes\widehat P_E^{\,\theta_2}\).
The same moment and normalizer bounds give
\[
 \left\|
 \mathcal L_{\mathbf P_J^{a_1a_2}}(A_1,E)
 -I_1^{\theta_1}\otimes\widehat P_E^{\,\theta_2}
 \right\|_{\rm TV}\le C\sqrt{\varepsilon_L}.
\]
Projection bounds the difference of the two exterior marginals by the same error. Replacing the comparison exterior marginal by the actual one therefore costs at most one more such error. Disintegration then gives exactly
\[
 \left\|Q_{A_1,E}-I_1^{\theta_1}\otimes Q_E\right\|_{\rm TV}
 =E_{Q_E}\|Q_{A_1\mid E}-I_1^{\theta_1}\|_{\rm TV},
 \qquad Q=\mathbf P_J^{a_1a_2},
\]
which proves (11). The count spaces are standard Borel; the local record has finitely many integer coordinates, so this identity also follows by summing its conditional atoms.

Every measurable function of a local count record inherits these TV estimates. In particular, (10)–(11) hold for the centered count insertion \(U_1\), or any fixed collection of such insertions in the first block, and (10) controls their joint law with second-block insertions. They also apply directly to the actual additive-path score
\[
 \partial_\theta\log W_j(\theta,n)
 =\chi_{R_j}^{-1}\sum_e b_{j,e}
 \left[\frac{n_e}{\beta_c+\theta b_{j,e}/\chi_{R_j}}
       -G_c(u-v)\right].
\]
These are statements about current-count observables. They do not identify a conditional Ising-spin energy law given exterior spins.

With \(\theta_2=0\), the preceding comparison also gives
\[
 \left\|
 \mathcal L_{\mathbf P_J^{a_1a_2}}(E)-P_E
 \right\|_{\rm TV}\le C(\log L)^{-1/4}.
 \tag{13}
\]
The corresponding result for the locally tilted original IIC follows directly from (PM30) and the same argument at fixed radii. A local thermal perturbation can have a nontrivial source-correlation normalizer while its remote count restriction changes by this vanishing amount.

## Spin response corollary

The exact current identity for the disjoint additive perturbations is
\[
 \frac{G_J(a_1,a_2)}{G_c(a_1-a_2)}
 =\frac{E_P[W_1(\theta_1)W_2(\theta_2)]}
        {\mathbf E_c^\varnothing[W_1(\theta_1)W_2(\theta_2)]}.
 \tag{14}
\]
To control the vacuum denominator, append one unused independent sourced color to a vacuum color and apply the same imported full-count theorem. Projecting away the sourced color gives the vacuum inner/exterior TV bound. Its two block marginals are the ordinary critical vacuum marginals. The weighted estimate therefore gives
\[
 \begin{split}
 E_P[W_1W_2]&=F_1F_2+O((\log L)^{-1/4}),\\
 \mathbf E_c^\varnothing[W_1W_2]
 &=M_1M_2+O((\log L)^{-1/4}).
 \end{split}
\]
The first line also follows directly from (4) and the weighted integral estimate in the proof of (12). Since \(M_j\ge1\), division is harmless. If \(f_j(\theta)=F_j(\theta)/M_j(\theta)\), the fixed-support source limit identifies \(f_j\) as the actual one-block rooted thermal amplitude. Thus
\[
 \boxed{
 \left|
 \frac{G_J(a_1,a_2)}{G_c(a_1-a_2)}
 -f_1(\theta_1)f_2(\theta_2)
 \right|\le C(\log L)^{-1/4}.
 }
 \tag{15}
\]
This retains both local thermal normalizers. It asserts neither convergence nor vanishing of either block's rooted coefficient as its radius grows.

## Growing field corollary

Retain the notation \(D_R=\sigma_0Z_R-\lambda_R\sigma_0\) and
\[
 \mathcal D_{N,R}(f)=N^{-3+p/2}\sum_xf(x/N)\tau_xD_R
\]
from [growing-energy-odd-projection.md](growing-energy-odd-projection.md). Its original uniform centered-current moments, exact factorial treatment of overlapping blocks, and all-distance estimate
\[
 |E_c[D_R\,\tau_zD_R]|\le C_BG_c(z)
 \tag{16}
\]
remain unchanged.

The directly imported exponent \(1/600\) gives the following extension:
\[
 \boxed{
 E_c|\mathcal D_{N,R}(f)|^2
 \le C_{B,f}\left[
 \left(\frac{R^{600}}N\right)^{3-p}
 +N^{-(3-p)/2}
 +\frac{(1+\log\log N)^2}{\sqrt{\log N}}
 \right].
 }
 \tag{17}
\]
Here \(f\) is Schwartz, \(N\) is sufficiently large and real, and \(R\ge1\) is an integer with \(R^{600}=o(N)\) along the family under consideration. Coefficients may be arbitrary bounded signed arrays depending on \(R,N\). No limit for \(\lambda_R\) is used.

For the proof, split displacements at
\[
 d_N=\left\lceil\max\{4R^{600},N^{1/2},2L_0\}\right\rceil.
\]
When \(|z|_\infty>d_N\), apply the imported theorem with outer radius \(\lfloor|z|_\infty/2\rfloor\) and local radius \(R\). The second block lies outside this outer cube. Equation (4), now at this separation, puts the two complete block records within \(C/\sqrt{\log N}\) TV of their two IIC records. The exact disjoint-window identity is
\[
 \frac{E_c[D_R\,\tau_zD_R]}{G_c(z)}
 =\mathbf E_c^{0z}[(U_0-\lambda_R)(U_z-\lambda_R)].
\]
Under the product IIC comparison, the expectation on the right is zero. Truncate each insertion at height \(T\), use the TV estimate for the bounded product, and bound the discarded product tails by the accepted joint exponential moment. Choosing \(T\) proportional to \(1+\log\log N\) gives the final term of (17).

For \(|z|_\infty\le d_N\), (16) and the Schwartz lattice convolution give at most \(C_{B,f}(d_N/N)^{3-p}\), which is bounded by the first two terms of (17), up to an absorbed \(O(N^{-(3-p)})\). The full covariance sum has its usual uniformly bounded power-envelope norm. This proves (17).

Consequently, every family
\[
 R_N=o(N^{1/600})
 \tag{18}
\]
has vanishing residual in every finite \(L^q\) on each Schwartz test, all fixed mixed moments with residual and spin smears vanish when at least one factor is a residual, and the residual fields converge in law to zero in strong \(\mathcal S'\). These passages use the already proved uniform moments and Schwartz-seminorm bound. In particular, every fixed exponent \(R_N\le N^\alpha\), \(\alpha<1/600\), is allowed. This corollary uses the published (PM2)–(PM3) quantifiers directly; it makes no claim that \(1/600\) is optimal for their proof.

The conclusions concern finitely many original sources and separated submacroscopic blocks. They do not supply macroscopic fusion, a limit of \(\lambda_R\), energy-variance vanishing, or Gaussian exclusion. The averaged conditional statement controls the actual current exterior law and does not extend uniformly to arbitrary imposed boundary data.
