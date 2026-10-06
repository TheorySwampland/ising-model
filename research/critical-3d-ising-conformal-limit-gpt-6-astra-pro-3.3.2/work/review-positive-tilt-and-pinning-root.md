# Root review of the positive-tilt and two-pin research batch

Research date: 2026-10-06. This review records the root researcher's mathematical checks for batch 11. All new results concern the originally prescribed critical infinite-volume free nearest-neighbor Ising state, or a finite-graph statement whose subsequent passage to that state is supplied. No other research unit was edited.

## 1. Read boundary and frozen proof identity

The root researcher read the complete new positive-source multiplicity proof, profile/radial bridge, two-pin residual proof including its final Gaussian Hölder section, inverse-covariance proof, real-tilt balance, reciprocal-transform obstruction, peer-mechanism audit, uniform real-tilt supplement, even Taylor surplus proof, weighted surplus comparison, and the respective complete reviews. The root authored the radial bridge and the spatial Polchinski checkpoint; their separate reviews distinguish independent checks from jointly developed estimates.

The frozen principal proofs at this point are:

| Proof | SHA-256 |
| --- | --- |
| positive-tilt-source-multiplicity.md | a3cca94383093eebf8fc0308091cedce42eeac18183f5f65251fa8bc97e9c6e9 |
| positive-tilt-radial-response.md | 7f5a2ce0adb48f494f54029041d953a6543ada18e83450c858d74adcce36832c |
| gaussian-pinning-residual.md | 5f355f4955e602cdfcbe8b35321d2f2709e0eaead45c182e13920dc3e50cc626 |
| inverse-covariance-real-tilt.md | 79a6887cd06b3ef0c93d8fb9d3aae2d82e6d32df2564a393ba05fa76d0d5af58 |
| real-tilt-energy-balance.md | 49cfe8cd6462fef0b23c0cbc584c2ed14de6375df663a3cceb4194a150cd0797 |
| reciprocal-transform-obstruction.md | 14b2ff8293543d817c27308cc68108723ff4fff22bac6ac2ea4419d031d0cdf7 |
| spatial-polchinski-source-checkpoint.md | 5bf2317c349fc530ad26c547354cc4d2e430bde43d058c301eac79bd7f8a9612 |
| uniform-real-tilt-cumulant-control.md | 3a2aee108e36b741b4ba1add9114e2c2e893dd099c32fc7ae46c06583b84c9ae |
| even-taylor-surplus-radial-flow.md | cefcb17213ebd8083e97e9e5b95faa2f900c25fbb083cbbd4021d4314481c1b9 |
| surplus-four-point-weighted-comparison.md | 9660498e8795c0f636326a3d7a0daf0effb9a41b9b72abe5829c8b7684066a5b |

The machine-readable batch source record maps the original scratch draft names to these committed relative paths and retains exact byte counts, source commit/blob identities, and all final review hashes. Copies preserve the frozen bytes.

The source branch fully read the six selected peer proofs/reviews; the four dependencies were read to the respective depths recorded in its audit. The root read that complete audit and the new finite extension, rather than claiming a second fresh full-text audit of all ten peer inputs. Previously established critical continuity, fixed-source current finiteness, the all-ratio susceptibility comparison, and Gaussian spectral estimates keep their existing primary proof records. Their primary proofs are not relabeled as newly reread.

## 2. Repeated Taylor labels and the rare-normalizer cancellation

The root checked the full finite source construction before any critical limit. For an odd ordered list of \(m\) labels, the probability weight is

\[
\frac{(\lambda b)^m}{m!\,H_u(\lambda)}
\left(\prod_jw_{p_j}\right)g_{\{u\}\triangle p_1\triangle\cdots\triangle p_m}.
\]

The labels are not replaced by a set in multiplicity counts. Every total-current component has an even reduced source boundary, so the root component has an odd number of labels, including coincident root labels. This proves \(K_u\ge1\) even when the reduced source set is empty. If \(m=1\), the one label lies in the root component and every nonroot count vanishes.

The first switch gives \(g_A Q^{\varnothing,A}(u\leftrightarrow p_j)=G_{up_j}g_{A\triangle\{u,p_j\}}\), with the self-mark case interpreted as its direct equality. Summing the selected label and then the remaining even Taylor list gives exactly \(H_u\Omega_u=\lambda bF_u\mathcal M\). No estimate of \(H_u\) enters this equality.

In the root-exclusion argument, after the first switch the component of the observation mark in the second single current avoids the root. Marked parity forces a second remaining label in that component. It is at this single-current stage that adding a fresh vacuum current is legitimate. The second switch leaves two selected labels and the original root with an odd residual list. Full Taylor averaging reconstructs \(H_u\), which cancels its denominator. The two selected labels give \(F_z^2\), or \(w_xF_x\) for a site-pinned label. This verifies the constants \(\lambda^2F_z^2/V\) and \(\lambda^2w_xF_x/V\), including repeated labels.

For a window containing possible source labels, a nonroot component crossing its boundary and one contained wholly inside it must be counted separately. The extra interior-label term is necessary. The exact wiring identity counts labels whose full component meets the window, using a first-entry path or a length-zero path. It therefore remains correct with repeated labels and with labels inside the window.

The local source-change kernel reweights the whole joint label/current law. Its parity normalizer is a ratio of \(\sinh J_e\) and \(\cosh J_e\), while the sourced partition factor has already canceled against the label weight. Resampling only the edge count after this reweighting produces the new-root law with its correct label distribution. Holding the old label distribution fixed would be incorrect; the proof does not do so.

For the critical passage, a fixed finite label list is handled first through the retained finite-component current localization. A countable positive Taylor mixture follows by Tonelli. At each fixed Gaussian width, \(\ell^1\) source truncation gives pointwise convergence of list probabilities with total mass one, hence total-variation convergence of the lists. The uniform second moment of the label count makes \(K,\widehat K,M_W^{\rm nr}\le m\) uniformly integrable. No source-count-uniform infinite-volume theorem is silently assumed.

**Verdict:** the source construction and the complete normalizer cancellation pass in their stated finite and infinite scopes.

## 3. Relative magnetization response and radial normalization

The entrywise estimate

\[
0\le G(u-x)-C_h(u,x)\le m_u(h)m_x(h),\qquad h\ge0,
\]

uses two different facts: DSS bounds the connected covariance above by its zero-field value, and GKS bounds the tilted uncentered pair moment below by its zero-field value. The upper rank-one expression is only entrywise. Promoting it to a Loewner upper bound would incorrectly remove signed transverse response, and is explicitly avoided.

For \(g_s=(1-s)f_N+sT_df_N\), the interpolation is nonnegative and has variance at most one. The derivative of \(\rho=m/(z\ell)\) is

\[
\partial_s\rho_u=
\frac{\sum_x\delta g_x(C_{zg_s}-G)_{ux}+
(1-\rho_u)\partial_s\ell_u}{\ell_u}.
\]

The second term has a plus sign. Each numerator keeps its linear-response subtraction. The Gaussian envelope gives \(|\delta g|\le C|d|b_Nw_{2N}/N\); the full-space covariance convolution maximum follows from the positive spectral measure and the complete positive Gaussian Poisson sum. Consequently the first term is \(O(z^2|d|/N)\), and the lower bound \(\ell_u\gtrsim_A b_N\chi_N\) handles the second on a fixed macroscopic region. The factor \(z\) cancels before division, so the resulting \(O(z^2|d|/N)\) bound is uniform down to zero tilt.

The translation convention was checked directly: \(T_df(x)=f(x+d)\) turns the response at \(u\) into that at \(u+d\). Thus the estimate concerns actual moved roots, not an unnormalized translated source with a changed variance constant.

The root and source reviewer independently derived the exact scale identity. The probability measure \(\mu_N(x)=f_N(x)(Gf_N)_x\) has radial mean \(k_N\), and \(\partial_{\log N}f_N=(q_N-k_N)f_N\). It follows without phase averaging that

\[
\partial_{\log N}\log\mathcal M_N(z)
=z^2\operatorname{Cov}_{\mu_N}(q_N,\rho_N(z)).
\]

The marked fourth coefficient is \(a_N(x)=-\kappa_4(\sigma_x,Y_N^3)/(Gf_N)_x\). Marked pairing gives its nonnegativity, and GKS applied to the split products \(\sigma_x\sigma_u\) and \(\sigma_v\sigma_w\) gives \(a_N\le2\). Multilinearity gives \(\mathbb E_{\mu_N}a_N=B_N\) and

\[
\partial_{\log N}B_N=4\operatorname{Cov}_{\mu_N}(q_N,a_N).
\]

The marked Taylor series has a uniform coefficient bound before division by the potentially small marked correlation; the correlation cancels exactly. This provides the uniform analytic disk needed for the coefficient calculation. The direct cumulant differentiation supplies an independent check.

The local parity/exterior covariance now has an integrable bound for \(R_N=\max\{2,\lfloor N^\alpha\rfloor\}\), \(0<\alpha<1/2\), after the complete source average. The underlying observable still includes internal source labels when they are present. The bound is not returned to arbitrary odd remote-source laws, and is not multiplied by \(N\) without retaining the resulting nonvanishing error.

The scalar full-sequence equivalence is also correct: a countable set of positive amplitudes accumulating at zero determines the entire MGF under the uniform exponential bounds. Weak convergence implies convergence of these MGF values by uniform integrability; conversely, their limits identify every entire subsequential limit, and tightness gives convergence along all real widths. The proof never exchanges a Taylor series with an infinite-time integral.

**Verdict:** profile regularity, the particular averaged decorrelation, and both signed radial identities pass. The macroscopic signed radial integral remains unproved.

## 4. Exact conditional-pin residual and its localization

For two distinct pins with correlation \(g\), the conditional means \((s_a+s_b)/(1+g)\) and \((s_a-s_b)/(1-g)\) are both retained. Subtracting their squares from the conditional second moments gives

\[
T^{ab}(r)=
\frac{2g}{1-g^2}(s_a^2+s_b^2-2gs_as_b)
+\frac{1-g^2}{2}\bigl(\operatorname{Var}(Z\mid+-)-\operatorname{Var}(Z\mid++)\bigr).
\]

The absolute-field Loewner comparison supplies the sign of the final conditional variance difference. Repeated pins have exact contribution \(2s_a^2\) and zero residual. The DLR bound \(G_{ab}\le\tanh(6\beta_c)<1\) for distinct pins makes all conditional denominators uniform in free boxes and the prescribed state.

The full Gram projection \(P_N\), not merely one diagonal relaxation, is comparable to

\[
S_N=\sum_{i,a}f_N(a)(Gf_N)_a\operatorname{Cov}(Z_{i,N},\sigma_a)^2.
\]

The previously proved weighted Cauchy–Schwarz lower bound and the new positive-Fourier Gaussian supremum upper bound give \(S_N\asymp\chi_N/N^3\). The retained \(B_N\gg N^{-3/4}/\log N\) then makes \(P_N/B_N\) integrable on logarithmic scale.

For short pin separations, matrix Cauchy–Schwarz applied to the exact PSD diagonal \(D^{ab}_{xx}=2G_{xa}G_{xb}\) bounds the conditional residual by \(C\chi_N/N^3\), uniformly in both pins. The actual source sum over each displacement is at most \(\|f_N\|_2^2\asymp1/\chi_N\). Their product and the displacement count give \(R_N^{\le L}\le C[(1+L)/N]^3\). This verifies the strict threshold \(\alpha<3/4\) and the adaptive \(N[B_N/\log^{1+\delta}N]^{1/3}\) cutoff.

The positive-source four-linear Hölder inequality was independently checked from three cyclic PSD Cauchy–Schwarz inequalities, including zero cases. Positive-cone monotonicity and the exact discrete Gaussian convolution then control the fourth-cumulant size of broadened and tail sources by that of the original Gaussian. Signed gradient sources are handled by a PSD seminorm triangle inequality. This proves \(d_N\le CB_N\) and the relative pin-tail bound \(R_N^{\rm out(R)}\le Ce^{-R^2/4}B_N\).

A fixed macroscopic radius only makes the normalized tail average small; it does not make its time integral finite. The final proof explicitly uses a radius of order \(N\sqrt{\log\log N}\) when it claims to retain the entire budget modulo an integrable error. That qualification was requested during review and is included.

Finally, combining the heat identity and the radial fourth identity gives exactly

\[
\frac{\operatorname{Cov}_{\mu_N}(q_N,a_N)}{B_N}
=c_N-3R_N/B_N-3P_N/B_N+e_N/(4B_N).
\]

Both discarded terms are integrable, with their signs and factors correct. The residual \(R_N/B_N\) itself has a positive long-time lower mean and cannot be discarded.

**Verdict:** the native decomposition, both matching projection bounds, the separation cutoff, and the relative tail pass. No positive limiting Binder value or centered amplitude primitive follows.

## 5. Inverse covariance and real-tilt balance

The derivative of the conditional mixing weight is \((1-m_a^2)/2\). Differentiating the full law of total covariance yields

\[
-\partial_{h_a}C_h
=\frac{1-m_a^2}{2}(C^--C^+)
+\frac{2m_a}{1-m_a^2}(C_he_a)(C_he_a)^{\mathsf T}.
\]

Congruence by \(C_h^{-1}\) gives the rank-one lower bound for \(\partial_{h_a}C_h^{-1}\). The integrated diagonal potential and both optional lower bounds use the same potential separately; they are not added together. The one-site tilt saturates the displayed diagonal term and checks its coefficient.

The scalar resolvent step retains \(\operatorname{Tr}(D_f^{1/2}GD_f^{1/2})=f^{\mathsf T}Gf\). It gives the real-tilt factor \(2(1-e^{-z^2/2})/(3-2e^{-z^2/2})\) multiplying \(S_N\). Finite boxes and source truncation pass the scalar inequality; no inverse of the infinite critical covariance operator is introduced. The result quantifies the projection part and does not replace it by the full \(d_N\) or \(B_N\).

For the real-tilt balance, the scalar canonical product gives \(H_N(z)=\sum_j[u_j-\log(1+u_j)]\). The explicit logarithmic slope is a convex weighted average of the decreasing function \(2u^2/[(1+u)(u-\log(1+u))]\), whose range is \((2,4)\). The root recalculated its derivative and both endpoint limits. The variance bounds give long-time averages of \(c_N\) in \([1/2,5/6]\), and the Binder bound gives \(-\log H_N/T\) in \([0,3/4]\) in the stated one-sided uniform sense. These yield the claimed lower constant \(\varphi(R^2/2)/2\) and upper constant \(49/12\), with the correct \(H_N/B_N\) conversion.

The same scale sequence works for a compact nonzero real-amplitude interval because the energy loss is monotone in the absolute tilt. The proof does not assume signs of higher mixed cumulants, complete monotonicity of the energy transform, or an interchange of the small-amplitude limit with infinite-time averages.

**Verdict:** both complete proofs pass with their stated normalization and source boundaries.

## 6. Primary checkpoints and exact auxiliary calculation

The reciprocal-transform counterexample is exact: for two spins with \(\tanh J=3/4\), the inverse characteristic function on the signed diagonal is \(1+s^2/4-s^4/48+O(s^6)\). A real-vector MGF representation would force a negative fourth moment. This only closes the proposed joint reciprocal representation, not the unproved higher signed matrix inequalities.

The scalar Newman source, Shlosman locator and CJN partial read retain the depth stated by the law branch. No theorem from the unread parts of those articles is imported. The root read the complete counterexample and its source checkpoint; it does not claim a second complete primary audit of those records.

The root and amplitude reviewer both read the full displayed Bauerschmidt–Dagallier proof in Sections 1.1–1.2. The cited earlier Polchinski criterion was not independently read in this batch and is not adopted. The finite heat-precision calculation and the fixed-source critical log-Sobolev contradiction are self-contained and separately reviewed.

The source branch's small relay algebra was inspected and executed again to produce the saved exact report: 256 ordered Bernoulli mask pairs and three integer polynomial identities, without floating-point tolerance or a current occupation cutoff. The positive rational square-versus-edge difference checks the specific relay formula. This is not a simulation of a critical three-dimensional field or a general proof checker.

## 7. Uniform real tilt and the common positive-density set

The root read the complete uniform real-tilt proof and its final independent review. The positive envelope dominates the source and absolute gradients. The variance comparison first uses Loewner order on a quadratic form, and then the separately known entrywise positivity to replace signed weights by the envelope. The scalar canonical variance loss is exactly

\[
2z^2\sum_j a_j^2\frac{3+a_jz^2}{(1+a_jz^2)^2}
\le\frac{z^2}{2}\mathfrak q(u)^4.
\]

The Gaussian factor cancels. Summing the three gradient directions gives the stated all-real bound for \(\delta_N\).

The root checked the positive polarization factorial at every even order. Inclusion-exclusion supplies \(1/n!\); subset counting and \(n^n\le e^nn!\) give the displayed uniform factorial bound. Two signed slots and three gradients cost a factor of twelve, which is absorbed by \(12^{1-n/4}/m\le1\), \(n=2m\ge4\). No higher signed-slot sign is used.

The scalar zero-free radius is \((12/B_N)^{1/4}\). The resulting cumulant series converges inside that disk. With \(Q=A^2|z|^2\sqrt{B_N}\), the local remainder constant is checked by

\[
\sum_{m\ge3}(2m)(2m-1)2^{-(m-3)}=128.
\]

For real \(Q>1/2\), positivity and the global energy bound give the same stated order by a separate estimate. This continuation is only on the real axis. It proves the global \(Cz^4B_N^{3/2}\) remainder without interchanging a small-field limit with scale.

The root also reread the finite-current counting and complete Gaussian center reduction in the retained signed-cumulant/current-response note. With the positive, bounded \(K_4=-\kappa_4\), translation invariance gives

\[
F_N=B_NV_N^2=(\pi/2)^{3/2}N^3\mathcal Z_4(N)(1+e_{4,N}).
\]

The derivative of the defined relative error is its theta derivative plus the covariance with \(\mathcal R_4/N^2\). The diagonal lower bound \(\mathcal Z_4\ge2\) and the nine-dimensional Gaussian sum bound keep this covariance exponentially small. Thus

\[
\partial_{\log N}\log F_N
=3+\mathbb E_{4,N}(\mathcal R_4/N^2)+O(e^{-cN^2}).
\]

Comparison with the exact native heat equation gives \(d_N/B_N\le3/4+\varepsilon_N\), with a nonnegative logarithmically integrable error. The \(3/4\) uses the common translation volume; raw positive-source monotonicity alone would only give one.

The finite-time inequality

\[
\theta_N\le\eta+(3/4-\eta)\mathbf1_{\{\theta_N\ge\eta\}}+\varepsilon_N,
\qquad \theta_N=d_N/B_N,
\]

and the retained lower mean \(1/6\) yield lower density \((1/6-\eta)/(3/4-\eta)\). The localized pin residual has the same lower mean and upper bound, because its omitted normalized part is nonnegative and integrable. At \(\eta=1/12\) the lower density is exactly \(1/8\). The uniform fourth-order remainder first gives a common small-real-tilt bound on that set; monotonicity extends it to every real parameter on the same set.

The root checked the two scalar integral remainders for \(h(u)=u-\log(1+u)\). They give the stated approximation of \(\Xi_N\) by four and \(\Theta_N\) by \(12d_N/B_N\), with error \(Cz^2\sqrt{B_N}\) when \(0<z^2\sqrt{B_N}\le1\). This is not a claim of integrability in scale.

**Verdict:** the all-real upper bound, uniform analytic remainder, common logarithmic-density set, localized residual, and near-Gaussian response comparison pass. All lower bounds remain relative to the actual \(B_N\).

## 8. Exact even-source cancellation and weighted four-label comparison

The root read the complete even Taylor proof. An ordered even list has weight \(z^m\prod_i f_{p_i}g_A/(m!M)\), followed by independent currents with sources \((\varnothing,A)\). Every total-current component carries an even number \(c_C\) of labels, including multiplicity. Selecting two ordered indices and switching supplies \(m(m-1)/m!=1/(m-2)!\). Summing the residual even list cancels \(M\), and yields

\[
\mathbb E\sum_i a(p_i)(c_i-1)=z^2\sum_{u,v}a(u)f_uf_vG_{uv}.
\]

There is no factor \(1/2\); coincident sites still have distinct label indices and a certain self-connection. The single-label intensity is \(zf_um_u(z)\). Subtracting it gives the nonnegative measure

\[
\nu_{N,z}(x)
=\mathbb E\sum_{i:p_i=x}(c_i-2)
=z^2\mu_N(x)(1-\rho_{N,x}(z)).
\]

Its total mass is \(\mathscr D_N=z^2-zM_N'/M_N=zH_N'\). The empty-list and two-label sectors vanish exactly. A connected four-label component contributes eight, so the leading mass is \(B_Nz^4/6\), and its endpoint marginal is \(\mu_Na_N/B_N\). The root checked all factors from the independent four-label identity \(-\kappa_4=2g_A\mathbb P(\text{all marks connected})\).

For \(a=q_N-k_N\), the ordered-pair expectation vanishes. Consequently

\[
\partial_{\log N}\log M_N(z)
=-\nu_{N,z}(q_N-k_N)
=-\mathscr D_N(z)[\mathfrak q_N(z)-k_N],
\]

where \(\mathfrak q_N(z)\) is the mean of \(q_N\) under the normalized positive surplus measure. This identity is direct and contains no nearest-neighbor path sum. Source-count and radial location tails are controlled before the fixed-scale critical and summable-source limits; no uniform theorem for growing source lists is presumed. The independent reviewer found the missing factor two in the intermediate second-moment bound for the even label count. The final proof has \(e^{z^2v/2}(2z^2v+z^4v^2)\); all subsequent uniform-integrability conclusions are valid.

Wiring two distinct original components adds \(c_kA_j+c_jA_k\), with a plus sign. This term is not removed by the global pair-measure centering. The heat equation gives

\[
\mathfrak q_N(z)=3-\frac{z^2\delta_N(z)}{\mathscr D_N(z)}
-\frac{\varepsilon_N^{\mathrm{heat}}(z)}{\mathscr D_N(z)}.
\]

The sign of the final error, its fourth coefficient \(-e_Nz^4/24\), and the resulting zero-tilt formula \(3-3d_N/B_N+e_N/(4B_N)\) were checked independently. The factors \(z^4\) cancel before bounding the normalized error, so the estimate is uniform down to zero real tilt on bounded intervals.

The root then read the complete weighted-variation supplement. Its weight is \(W_N=1+q_N\), and the positive envelope \(u_N=2b_Nw_{\sqrt2N}\) dominates \(W_Nf_N\), because \((1+s)e^{-s/4}\le4e^{-3/4}<2\). The variation norm is the lattice weighted \(\ell^1\) norm, with its dual supremum over real \(|h|\le W_N\).

The global weighted mass estimate uses the exact magnetization integral

\[
\nu_{N,z}(h)
=z\int_0^z(hf_N)^{\mathsf T}(G-C_{sf_N})f_N\,ds.
\]

For positive \(h=W_N\), the bilinear expression is first bounded entrywise by \(u_N^{\mathsf T}(G-C_{sf_N})u_N\). Only then is Loewner order applied, on the same vector, to change the field to \(su_N\). Scalar Lee--Yang gives a bound \(Cz^4B_N\). Positive fourth-source Hölder gives the corresponding bound on \((\mu_Na_N)(W_N)\).

One signed test slot costs a factor of two in the polarization estimate. The local remainder sum is

\[
\sum_{m\ge3}(2m)2^{-(m-3)}=16.
\]

The same real-axis mass estimate completes

\[
\left\|\nu_{N,z}-\frac{z^4}{6}\mu_Na_N\right\|_{W_N}
\le C|z|^6B_N^{3/2}
\]

for every real \(z\). The scalar canonical bound

\[
\mathscr D_N(z)\ge
\frac{B_Nz^4}{6(1+z^2\sqrt{B_N/12})}
\]

keeps the actual normalizer. It proves weighted variation \(O(z^2\sqrt{B_N})\) between the normalized surplus endpoint law and \(\mu_Na_N/B_N\) when \(0<z^2\sqrt{B_N}\le1\). In particular their radial means have this error. Neither a pointwise denominator bound nor a higher signed matrix sign is added.

Finally, subtracting the exact quartic radial derivative gives, without a lattice alias,

\[
\left|\partial_{\log N}\left(\log M_N(z)+\frac{z^4}{24}B_N\right)\right|
\le3C|z|^6B_N^{3/2}.
\]

Here \(0\le k_N\le3\) implies \(|q_N-k_N|\le3W_N\). This corollary directly uses the norm controlled in the supplement; it does not assert that \(B_N^{3/2}\) has an integrable scale integral.

**Verdict:** the positive surplus construction, native two-label cancellation, marked four-label limit, weighted comparison, and quartic-subtracted drift pass. The centering of the remaining radial mean against \(k_N\) is still unproved.

## 9. Concurrent source review and adopted profile transport

At the final read checkpoint f698ba07ee7d7bc709bd7314096ba1ded6e4a71f, the root read the complete new exact-singleton-product-transport proof and the amplitude branch's complete checkpoint. The shared-source component factorization, pair inside the target, source-exact switching, finite pendant-clone extension, and ghost parity were checked directly. The root did not freshly read the entire peer review or its older positive-field dependency; the amplitude branch did. The separate checkpoint also retains its primary DLQ component-lemma reading depth.

Full positive odd Taylor averaging of the occurrence-list deficit gives \(M_N(z)W_{N,x}(z)\). The common MGF cancels in its root transport inequality. For \(z>0\), this proves \(W_{N,u}(z)\ge G_{uw}W_{N,w}(z)\). Its normalized surplus-profile form extends by spin flip to nonzero real tilts; the inequality for the odd function W itself reverses at negative tilt. Fixed-scale free-volume and summable-source limits use bounded spin observables and their deterministic exponential tails. They need no extra augmented-current limit. This comparison keeps the original source and normalizer. It supplies no order after multiplication by the signed radial score.

The root also read the law branch's complete parallel-modulus checkpoint. That branch fully read all three specified peer texts and independently recomputed the finite rational gap. Its positive theorem is confined to recursive two-terminal series-parallel networks and the stated pendant experiment. The root does not claim a second complete reading of all three source proofs. Their current-sector independence, same-source factor \(\delta=B_N/2\), deleted-edge and high-coupling hypotheses, and missing full-cubic common-source modulus remain explicit. No full critical modulus is adopted.

Both concurrent changes remain in the parent tree and are read-only inputs to this unit. The main frozen results require no alteration.

## 10. Remaining original obligation

All stated fixed-model source and error comparisons above are compatible with \(B_N\to0\), and with more than one normalized tangent. The new integrable local response must still be distinguished from the unproved macroscopic radial signed integral. The surviving conditional-pin energy has a positive accumulated size but no proved centered integral selecting a fixed exponent and amplitude.

The original fixed pure power, full joint field law and all Schwartz moments, persistent non-Gaussianity, complete OS conjunction, smooth separated correlations, and Möbius covariance remain open. This review approves the displayed partial results and their proof boundaries; it does not approve the original target as solved.
