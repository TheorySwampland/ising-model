# Independent review of the original-Gaussian observation heat criterion

Research batch 20, 2026-10-07. Unit: Ising 3.3.2. Reviewer: the independent new-unit/finite-tilt branch, distinct from the author of the Gaussian heat adaptation. This review reconstructs the source, matrix, energy and heat estimates analytically. No numerical Ising calculation is used.

**Verdict: pass for GH1–GH25 at the final stated scope.** The observation cutoff leaves the complete original Gaussian magnetic source and its variance unchanged. The positive trace mass, geometric energy bound, fractional criterion, surviving-pair normalization and fixed-time heat estimate are correct. Two scope points were repaired during review: the second-moment fusion implication now explicitly assumes \(0<\alpha\le2\), and the small-strip conclusion is restricted to its direct heat contribution while preserving the possibility of Gram-metric propagation. Neither the required response bound nor the original non-Gaussian conformal-limit problem is thereby solved.

## 1. Exact reviewed text and input boundary

The final main manuscript is to be placed at work/gaussian-observation-heat-criterion.md. The complete final text was read from its source copy, batch20-334/gaussian-heat-interface.md:

| Identity | Value |
|---|---|
| Bytes | 15680 |
| SHA-256 | de93aa01151f711f15cbc9ebde8b0e5cd647038146d05ee4e585119adff3e388 |
| Git blob of exact bytes | ddd7e9e2fd072fc283e2bcf2692ac0711c16b6fd |

The earlier 14918-byte draft, SHA-256 b65ea08f041cf501cec03f46b98eb8ae08dc33b7a537cd076d4f369e46840a86, was also read in full. The final reading verifies its publication header, explicit \(\alpha\) range and revised Section 6. No GH1–GH25 formula was changed in that revision.

The following actual inputs were read, beyond the main manuscript:

| Input | Exact identity | Reading used here |
|---|---|---|
| Equal-status 3.3.4 work/deletion-transfer.md, at commit 36721ad31a54f84965e18069de05c8c2c9e664d6 | blob b66744db36854cf9c1e79ea23b843d9969c9b0c5; SHA-256 57ada13afb3bae20ceb3605162e9409cc9e598e392dd54af3421273174b41b15 | Complete main proof, especially finite signed-field Hessian, ordered-pair sign, spectrum and \(0<\alpha\le2\) condition |
| 3.3.4 work/variance-field.md at the same fixed source snapshot | blob 2390ce7c41b30611eae0bbe5835820b6316b07d2; SHA-256 21631678c1ea4b46503df3ca5a8f7db103daa69f255872b11f55d9d1e4d8695c | The unit-cube tiling bound and its actual block-variance normalization |
| Own work/true-deletion-horizon.md | blob b3821c8aba4263f28fd7b7e0d9e748d979b0797a; SHA-256 36812a069626c5c9a9a48b7edc33acd5848d0548ca25eac0e69e437d007e11bb | Section 4 bounded-statistic passage and the complete H28–H35 surviving-pair interface |

The signed-field DSS premise was already verified in the preceding source audit. Here its finite Hessian consequence is independently reconstructed; there is no new differentiation of an infinite-volume pressure. The peer's review label is not a premise, and this review does not recertify every historical dependency of its paper.

## 2. GH1–GH5: the full Gaussian source and trace class

For each fixed \(N\), the original coefficient \(w_N\) belongs to \(\ell^1\). Therefore the magnetization and every magnetic-source truncation converge uniformly over all spin configurations. This justifies every fixed cumulant passage after taking the finite free-volume limit with the finite source and observation coordinates fixed. In particular \(V_N\) is the actual full-source variance, not the variance of a source altered by the observation window.

In finite volume, the signed-field maximum of each truncated spin pair correlation at zero field gives a negative semidefinite Hessian in all field directions. Summation with the nonnegative original weights \(w_aw_b/(2V)\) gives \(L\succeq0\). Repeated indices are allowed. The identity \(\sigma_x^2=1\) gives \(L_{xx}=F_x^2/V\); Lebowitz gives entrywise \(L_{xy}\ge0\), and matrix Cauchy–Schwarz gives \(L_{xy}\le F_xF_y/V\). These three distinct ingredients are not conflated with an entrywise proof of matrix positivity.

The congruence defining \(\mathcal A_N\) need only be made on finite principal matrices; no boundedness of the infinite diagonal multiplier \(\sqrt{w_N/F_N}\) is required. Each such compression is positive and has trace at most
\[
\sum_x\frac{w_N(x)F_N(x)}{V_N}=1.
\]

For a finitely supported vector, its quadratic form is therefore at most its squared \(\ell^2\) norm. This extends to a positive bounded operator. A positive bounded operator with summable diagonal is trace class, and its trace is that sum. Thus GH4–GH5 construct the infinite operator without an unproved infinite-current decomposition.

The Hilbert–Schmidt bound has the correct factor:

\[
\mathcal A_N(x,y)^2
=\frac{w_N(x)w_N(y)}{F_N(x)F_N(y)}L_N(x,y)^2
\le\frac{w_N(x)w_N(y)}{V_N}L_N(x,y).
\]

Nonnegative summation and \(w_N^TL_Nw_N=\delta_NV_N\) give \(\|\mathcal A_N\|_{\mathrm{HS}}^2\le\delta_N\), rather than a multiple based on a different Binder convention. Positive trace one implies strict positive Hilbert–Schmidt norm at each fixed \(N\). It does not imply a scale-independent lower bound.

## 3. GH6–GH12: compression is only on observations

The new factor \(\chi_N\) multiplies the two observation indices of \(\mathcal A_N\) and the observation vector \(u_N=\sqrt{w_NF_N}\). It never replaces either occurrence of \(M_N\) in the cumulant or even covariance. In particular \(F_N,V_N,L_N,\mathcal C_N\) continue to use the full Gaussian. Dividing the observation matrix by its trace later is a matrix estimate, not a new spin or current normalization.

Let \(L=\lfloor N\rfloor\). The elementary tiling bound applies to the family of profiles \(y\mapsto \exp[-(L/N)^2|y|^2/2]\), whose unit-cube seminorm is uniformly bounded for \(L/N\in[1/2,1]\). Hence \(V_N\le C\Gamma_L^2\). The original block \(Q_L=\{0,\ldots,L-1\}^3\) is inside the region where \(\chi_N=1\), and \(w_N\ge e^{-3/2}\) there. Keeping both magnetic and observation indices in that block gives

\[
m_NV_N
=\sum_{x,y}\chi_{N,x}^2w_N(x)w_N(y)G(x,y)
\ge e^{-3}\Gamma_L^2.
\]

Thus \(m_N\ge m_*>0\) uniformly for every real \(N\ge1\). It is unnecessary to assume a critical exponent, a limiting endpoint density, or convergence of \(m_N\). The trace and Hilbert–Schmidt compression inequalities in GH7 then follow directly.

For the geometric energy, \(g_N=\sqrt{w_N}\) is summable in the required weighted square norm even though \(G\) need not be summable. The reverse triangle inequality in \(\ell^2(G)\) therefore proves GH10. The squared Gaussian gradient is bounded by
\[
C N^{-2}\exp[-|x/N|^2/4].
\]
This follows from the mean-value derivative of \(e^{-|x|^2/(4N^2)}\), absorbing its polynomial factor and a shift of size at most \(1/N\) in the wider Gaussian. The bound is uniform for all \(N\ge1\).

Expanding \(u_N=g_N\sqrt{F_N}\) gives two nonnegative terms. The first sums to at most \(CN^{-2}\operatorname{Cov}(M_N(h),M_N)\). For the second, the change of variable \(y=x+z\) leaves
\[
C N^{-2}\sum_{x,y}w_N(x+e)h(y/N)G(y-x),
\]
the covariance of \(M_N(h)\) with a translate of the full original source. Translation invariance preserves its variance exactly. Tiling and \(V_N\asymp\Gamma_{\lfloor N\rfloor}^2\) bound both covariances by \(CV_N\). No source compactness or two-point summability is substituted at this step.

Multiplication by \(\chi_N\) adds at most \(CN^{-2}\sum_xu_N(x)^2=CN^{-2}V_N\). The cutoff is supported a fixed physical distance from the auxiliary Dirichlet boundary, so its zero-extended whole-lattice gradient sum is exactly the Dirichlet quadratic form. This proves the first GH9 inequality.

For the second, the spectral probability weights are
\[
\frac{|\langle q_N,e_k\rangle|^2}{V_Nm_N},
\]
not \(|\langle q_N,e_k\rangle|^2/V_N\). Concavity yields
\[
\frac{\langle q_N,H_N^sq_N\rangle}{V_N}
\le m_N^{1-s}
 \left(\frac{\langle q_N,H_Nq_N\rangle}{V_N}\right)^s,
\]
which is precisely the factor in GH9.

## 4. GH13–GH18: sign, ordered pairs, trace mass and surviving pairs

Set \(R_N(x,y)=V_NL_N(x,y)/(F_N(x)F_N(y))\). This is a positive semidefinite unit-diagonal matrix with entries in \([0,1]\). Consequently
\(\eta_N=2(1-R_N)\in[0,2]\), with zero diagonal, is a squared Gram distance. It is a normalized even-channel quantity, rather than the ordinary spin metric.

The exact entrywise decomposition is
\[
\mathcal A_N^\chi(x,y)
=\frac{q_N(x)q_N(y)}{V_N}
 \left(1-\frac{\eta_N(x,y)}2\right).
\]

The positive killed-walk subordination formula makes every off-diagonal entry of \(H_N^s\) nonpositive when \(0<s<1\), and the same sign is immediate at \(s=1\). Tracing the decomposition therefore gives a positive response term with coefficient \(1/(2V_N)\) on the ordered-pair sum. The diagonal covariance is exactly zero. This verifies GH14–GH15, including the sign and the absence of a missing factor of two.

The Dirichlet sine eigenvalues on the side-\(O(N)\) auxiliary box satisfy \(\lambda_k\ge c|k|^2\) uniformly even for real \(N\ge1\). Therefore the finite-dimensional heat trace has the uniform bound \(C_st^{-3/(2s)}\). Jensen applied to the diagonal weights of \(\mathcal A_N^\chi/m_N\), followed by Hilbert–Schmidt Cauchy–Schwarz, gives
\[
m_Ne^{-t\mathcal E_{N,s}/m_N}
\le \sqrt{\delta_N}
 \big(\operatorname{Tr}e^{-2tH_N^s}\big)^{1/2}.
\]

No commutation of the two matrices is needed. With \(t=m_N/(m_N+\mathcal E_{N,s})\), the exponential is at least \(e^{-1}\). Squaring produces the factor \(m_N^2t^{3/(2s)}\). Only the proved \(m_N\ge m_*\), together with GH9 and GH15, absorbs that factor into the constant in GH17. Thus the observation trace has not been silently set to one.

The definition of \(\delta_N\) is the same as H29–H33: \(-\kappa_4(M_N)/(2V_N^2)\). Those formulas use one original pair-source normalizer and one relative-variance normalizer for the surviving-pair response. The decomposition separates direct loss of source sites from covariance decrease between two surviving sites. H33 gives
\[
0\le\delta_N-\Gamma_N^{\mathrm{surv}}\le C/N
\]
for every scalar response obtained by the specified fixed-\(N\), fixed-horizon bounded-statistic passage. Adding this bounded statistic to the finite vector is legitimate; no unique infinite deletion history is required. GH18 follows pointwise for every such scalar response, with no new choice of current law.

## 5. GH19–GH24: one fixed physical heat time

Tracing the same matrix decomposition against \(P_{N,t}\) gives the exact identity
\(\operatorname{Tr}(\mathcal A_N^\chi P_{N,t})=b_N^\chi(t)-\mathcal F_N^\chi(t)/2\).
The spectral bound \(e^{-t\lambda}\ge1-t\lambda\) and GH9 give \(b_N^\chi(t)\ge m_N-C_\chi t\). Positivity and \(\eta_N\le2\) give the other inequalities in GH20. Heat-trace Cauchy–Schwarz then proves GH21 with the factor \(t^{3/2}\).

Its sufficient premise must have the following quantifiers: there exist one \(t_0\in(0,1]\) and one \(\epsilon>0\), both independent of \(N\), such that the displayed bracket is at least \(\epsilon\) for all sufficiently large \(N\). Then \(\delta_N\ge c t_0^{3/2}\epsilon^2\), and H33 also bounds every surviving-pair response away from zero for large \(N\). A bound only along a controlled subsequence proves the corresponding conclusion only there. Replacing \(t_0\) by \(t_N\downarrow0\) generally loses this uniform conclusion through its explicit prefactor.

For a branch \(\delta_{N_j}\to0\), GH22 is first applied at each fixed \(t>0\). Division by \(m_{N_j}\ge m_*\) gives an error at most \(C\sqrt{\delta_{N_j}}t^{-3/4}/m_*\). The inner limits of \(\mathcal F^\chi/m_N\) are therefore between \(2-2C_\chi t/m_*\) and \(2\). Only after that limit is \(t\downarrow0\) taken, yielding GH23. This proof needs neither convergence of \(m_N\) nor convergence of \(b_N^\chi(t)\). The opposite, fixed-\(N\) small-time limit is zero by the finite observation matrix and the exact zero diagonal of \(\eta_N\).

The fractional subordination coefficient in GH24 is \(s/[2\Gamma(1-s)]\), consistent with the ordered response sum. For fixed \(N\), its near-zero integral converges because \(\mathcal F_N^\chi(t)=O_N(t)\); the large-time part is controlled by \(\mathcal F_N^\chi(t)\le2m_N\). A uniform positive power of \(t\) would control every smaller fractional order, as stated.

The original draft omitted the range in the pointwise fusion implication. It now explicitly assumes \(0<\alpha\le2\), matching the full peer theorem. With that range, concavity and the killed-walk comparison give
\[
E\min\{(|X_{N^2t}-x|/N)^\alpha,1\}
\le \min\{(6t)^{\alpha/2},1\}.
\]
For \(\alpha>2\), the second-moment argument does not give this bound, and even a fixed finite matrix normally has a linear small-time response. The explicit range repair is therefore mathematically necessary for that stated implication.

## 6. GH25: direct small-strip mass and the repaired Gram scope

For the restricted symmetric strip, \(\eta_N\le2\), the heat-kernel symmetry and \(2q_xq_y\le q_x^2+q_y^2\) give
\[
\mathcal F_N^\chi(t;h)
\le 2m_N\sup_x\sum_{|x-y|_\infty\le h}P_{N,t}(x,y).
\]

The killed kernel is at most the whole-lattice kernel at time \(N^2t\). Its Fourier integral gives the uniform supremum \(C(N^2t)^{-3/2}\); for \(N^2t<1\), the right side is simply larger than a constant. There are at most \(C(h+1)^3\) allowed sites in each row. This proves GH25 with the original variance and the correct division by \(m_N\).

At a fixed physical \(t_0>0\), the direct strip contribution for \(h=N^\zeta\), \(0\le\zeta<1\), is \(O_{t_0}(N^{-3(1-\zeta)})\). Thus an improvement used only in this restricted sum cannot produce an order-one improvement of GH21. Choosing a shrinking time of order \(h^2/N^2\) does not repair that particular argument: the prefactor in GH21 would then be of order \((h/N)^3\), which also vanishes.

The review identified an overstatement in the earlier prose suggesting that even exact local zero could never yield a macroscopic conclusion. Because \(\eta_N\) is a squared Gram distance, exact zero on every nearest-neighbor edge of a connected observation support forces zero throughout that component. More generally, the explicitly conditional assumptions

- every hop of a connecting chain has length at most \(h\);
- each such hop satisfies \(\eta_N\le\varepsilon_N\);
- the chain has at most \(C N/h\) hops;

give \(\eta_N\le C'(N/h)^2\varepsilon_N\) between its endpoints. The final main text now retains exactly this possibility and restricts GH25's limitation to a direct heat-sum argument. This is a substantive scope correction, not a counterexample to the heat estimate.

The complete-Taylor transport result is an estimate on a different labeled current law and has not been identified with a bound on this even-channel \(\eta_N\). Even if such an identification supplied an \(O(1/\log N)\) hop bound, the displayed Gram chain would not tend to zero on a subpower window. A new matching-law estimate and sufficient quantitative propagation are still needed. No inverse-logarithmic error is treated as integrable against \(dN/N\).

## 7. Final assessment

GH1–GH25 are valid for the original full Gaussian source with observation compression only. Their new contribution is a proved sufficient criterion and a precise accounting of the observation mass and heat scales. They neither prove the required uniform even-channel bound nor establish an integrable radial forcing. Fixed pure-power normalization, unique full-mesh field convergence, persistent non-Gaussianity and the full conformal/OS conjunction remain separate obligations.

The final text incorporates both review corrections, retains the exact source and survivor normalizers, and states the local-to-macroscopic limitation at the defensible scope. No further mathematical correction is requested.
