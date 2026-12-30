# Bounded readback of the Gaussian heat–scale bridge

Date: 2026-10-07, batch 9. Status: directional source audit complete; root readback complete. This record binds main 074b34ab1cebc3184cfd507df86851f0e2837c99, tree f4395c623596960914e2648dc83b454d5a45bb33. It introduces no amendment to this batch's six main manuscripts.

**Disposition.** The new reverse heat comparison and defect-weighted endpoint geometry are compatible with BO, PB and GP. They supply no absolute positive deficit, plane-posterior response lower bound, or replacement current law.

## 1. Exact source and reading boundary

Both files were fetched through the GitHub plugin and read completely: GHSC1–GHSC33, GHSC10a–c, and the entire review. Hashing the fetched UTF-8 bytes independently reproduced both Git blobs.

| Fixed file | Git blob | Bytes |
| --- | --- | ---: |
| [gaussian-heat-scale-bridge.md](https://github.com/TheorySwampland/ising-model/blob/074b34ab1cebc3184cfd507df86851f0e2837c99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-heat-scale-bridge.md) | e6ef035f99f0058436c54cf3563d6a8c9a8a991e | 26,872 |
| [review-gaussian-heat-scale-bridge.md](https://github.com/TheorySwampland/ising-model/blob/074b34ab1cebc3184cfd507df86851f0e2837c99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-gaussian-heat-scale-bridge.md) | cc1307be4093a013125e401a679c36171c76fb92 | 12,849 |

The peer review records an earlier candidate; this audit binds the actual main above. Local [BO](boundary-observation-clock.md) was reread completely, and [gaussian-linear-heat.md](gaussian-linear-heat.md), §§2–6, directionally. PB, GP and their complete reviews were already read in this batch. The primary DSS theorem, historical lifetime stack, original Lee–Yang A5 and lattice balance A12 were not reopened. The finite DSS sign is retained; only the algebra using the displayed A5/A12 statements is rechecked here.

## 2. Static Gaussian geometry: what was rederived

Keep the full \(w_N(x)=e^{-|x|^2/(2N^2)}\), \(V_N,F_N\), \(D_N=-\kappa_4(M_N)>0\), for every real \(N\ge1\). The peer's \(\mathcal K_N=D_N\), \(B_N=2\delta_N=D_N/V_N^2\). Finite-source inequalities pass through free exhaustion, then \(\ell^1\) source tails at fixed \(N\). The auxiliary spatial box does not truncate the spin source.

The positive Gaussian Fourier series makes \(F_N=G*w_N\) positive definite, hence \(F_N(x)\le F_N(0)\). Pairing \(y,-y\) gives \(F_N(x)\ge w_N(x)F_N(0)\). Thus, with \(W_{j,N}=\sum_xw_N(x)^j\),
\[
 F_N(0)W_{2,N}\le V_N\le F_N(0)W_{1,N},\qquad
 \frac{w_N(x)^2}{W_{1,N}}\le\psi_N(x)^2
       \le\frac{w_N(x)}{W_{2,N}}.
 \tag{LH1}
\]
This global endpoint-mark envelope does not bound every vertex of a current component.

Given the retained finite DSS sign \(-\kappa_4(\sigma_x,\sigma_y,M_v,M_v)\ge0\) for signed \(v\), contraction makes the quartic source functional convex on the positive cone. Degree-four homogeneity gives a subadditive fourth root; translation gives convolution contraction. This argument was rederived, as was the separate monotonicity from entrywise quartic positivity.

Completing the square and the uniform Poisson tails give \(w_{\sqrt2N}\le3(p_N*w_N)\), \(p_N=w_N/W_{1,N}\). Thus \(V_{\sqrt2N}\le9V_N\), \(D_{\sqrt2N}\le81D_N\). Multiplication of each original endpoint weight by \(e^{|x|^2/(4N^2)}\) proves
\[
 E_{\Pi_N^{(2)}}e^{S_2/4}\le9,\qquad
 E_{\Pi_N^{(4)}}e^{S_4/4}\le81.
 \tag{LH2}
\]
There is no inverse \(\delta_N\) left in these estimates.

For even masks \(0\le\zeta\le1\), completing the product gives \(p_N*(w_N\zeta)\ge a_Nw_N\), \(a_N=\sum\zeta w_N^2/W_{1,N}\). Hence \(E_{\Pi_N^{(s)}}\prod_i\zeta(X_i)\ge a_N^s\), \(s=2,4\). On the core \(|x|_\infty\le N\), \(a_N\ge e^{-3}/16\). This is **relative** four-defect core mass, without independent endpoints, source replacement or component confinement.

## 3. Reverse heat estimate and its precise time quantifier

The exact normalization is
\[
 \psi_N(x)A_N(x,y)\psi_N(y)
       =\delta_N\Pi_{N,12}^{(4)}(x,y).
 \tag{LH3}
\]
Expansion gives the factor \(D_N=2\delta_NV_N^2\). The cutoff remains \(\chi=1\) on \([-1,1]^3\), supported in \((-2,2)^3\), and
\(\mathsf H_N=N^2\Delta^{\rm D}_{[-\lceil3N\rceil,\lceil3N\rceil]^3}\).

The normalized product-cosine ground state has eigenvalue at most \(\pi^2/12\), and \(v_N^2\ge27N^{-3}/(64\cdot5^3)\) on the core. Equation (LH1) gives \(v_N\ge a_*\psi_N\) there; the normalization and constants were rechecked.

The lower proof uses \(e^{-t\mathsf H_N}\succeq e^{-t\lambda_1}v_Nv_N^{\mathsf T}\), congruence by \(\chi_N\), and trace pairing with \(A_N\succeq0\). Entrywise positivity then permits core restriction and (LH3) supplies its mass. The upper proof instead uses entrywise killed-walk domination and the lower endpoint envelope. These distinct arguments give
\[
 c_*\delta_N\le h_N(t)=\operatorname{Tr}(\chi_Ne^{-t\mathsf H_N}\chi_NA_N)
       \le C_\chi t^{-3/2}\delta_N,\qquad N\ge1,\quad0<t\le1.
 \tag{LH4}
\]
No pointwise off-diagonal lower heat-kernel bound is used.

The exact gap is \(h_N=b_N-\mathcal F_N/2\). The smaller certificate bracket \(g_N=\mu_N-C_\chi t-\mathcal F_N/2\) only obeys
\[
 c_*\delta_N-C_\chi t\le g_N(t)\le h_N(t).
 \tag{LH5}
\]
Thus a positive deficit tail is equivalent to the existence of one fixed-time positive bracket. Taking \(t_N\) proportional to a shrinking \(\delta_N\) does not meet that quantifier. Neither condition is proved.

GHSC25 gives locally bounded, nonzero subsequential limits of \(\alpha_N/\delta_N\); total mass may diverge. This relative auxiliary spectrum is not an absolute transfer amplitude.

## 4. Current laws, plane observation and the \(\Gamma\) convention

There is a precise finite-current reading, which prevents a law substitution. In a finite free graph, draw two independent source pairs with their original \(\Pi_H^{(2)}\) weights and then the two sourced currents. Four-point switching gives probability \(\delta_H\) for their joining event \(\mathcal J\). Bayes' rule gives
\[
 P_H((a,b,c,d)\mid\mathcal J)
 =\frac{w_aw_bw_cw_d[-\kappa_{4,H}(\sigma_a,\sigma_b,\sigma_c,\sigma_d)]}{D_H}
 =\Pi_H^{(4)}(a,b,c,d).
 \tag{LH6}
\]
This is PB's actual quartic experiment's four-label marginal, with repetitions retained. Fixed-\(N\) moment and source-tail limits suffice; no new whole-component limit is required. Its positive core mass is conditional on joining, whose probability is the unknown \(\delta_H\).

PB/GP's \(Q_H\) uses one sourced and one vacuum current. Its visit probability is \(F_H(z)^2/V_H\); the first endpoint marginal of \(\Pi_H^{(2)}\) is instead \(w_N(z)F_H(z)/V_H=\psi_H(z)^2\). Neither (LH1) nor (LH6) changes GP's selection density or supplies a new PB packing budget.

| Parameter | Actual object and retained scope |
| --- | --- |
| \(t\) in GHSC | Auxiliary spatial semigroup \(e^{-tN^2\Delta^{\rm D}}\); microscopic walk time is \(N^2t\), with fixed three-dimensional cutoff |
| \(s,T\) in BO | Finite planted observation precision, with deterministic diagonal rates \(r_z\) on the observed plane |
| \(\log N\) | Differentiation of the smooth full magnetic source; the rounded auxiliary heat box is not differentiated |
| \(j\) in PB | Genuine discrete source-component deletions, with the initial variance fixed in the cumulative fractions |

For BO, the likelihood is \(\exp\{\sum_zY_z(s)\sigma_z-\frac s2\sum_zr_z\sigma_z^2\}\). The second term is constant; the posterior keeps the original couplings and adds signed fields. This finite Bayes calculation was rechecked. BO's retained energy uses squared covariances in that posterior; GHSC tests a zero-field matrix with a spatial heat kernel. No identity equates them. A primitive mixed observation would add \(-s\sigma^{\mathsf T}C^{\mathsf T}C\sigma/2\), changing couplings in general; GHSC does not do this.

Finally let \(L=\lfloor N\rfloor\) and use BO's actual infinite-volume side-\(L\) block variance \(\Gamma_L^2\). The established Gaussian tiling comparison gives \(V_N\asymp\Gamma_L^2\), hence
\[
 -\kappa_4(M_N/\Gamma_L)
       =2\delta_N(V_N/\Gamma_L^2)^2.
 \tag{LH7}
\]
This transfers a genuine positive deficit to the \(\Gamma\)-normalized Gaussian amplitude. BO's half-space test and plane predictor remain distinct. It gives no fixed-power asymptotic for \(\Gamma_L\), field uniqueness or conformal covariance.

## 5. Logarithmic transport: direct check and historical dependency

Direct differentiation of the original positive endpoint weights gives
\[
 \partial_{\log N}\log\delta_N
   =j_N^{\rm rad}=E_{\Pi^{(4)}_N}S_4-2E_{\Pi^{(2)}_N}S_2,\qquad
 \partial_{\log N}ES_s=\operatorname{Var}(S_s)-2ES_s.
 \tag{LH8}
\]
Rescaled tests also require \(-\sum_i(X_i/N)\cdot\nabla_i\varphi\) in GHSC28. Equation (LH2) controls moments and both logarithmic derivatives, but not the radial drift's sign or primitive.

Given retained A12, \(\partial_{\log N}\log H_N(z)=J_N(z)+\eta_N^{\rm lat}(z)\), and A5's bounds on \(r_N=24H_N(z)/(z^4B_N)\), subtraction gives GHSC31 with **minus** the residual integral. Its \(O_z(N^{-2})\) bound is integrable in \(dN/N\). Substituting \(\log\delta_N=\log h_N(t)-\log(h_N(t)/\delta_N)\) gives GHSC32 with bounded endpoint corrections at fixed \(t,z\). This checks the algebra, not the historical A5/A12 proofs.

The primitive equivalence has an every-real-scale tail quantifier; it does not upgrade PB/GP's selected contacts to all scales. The independent-spin check \(B_N\sim(\sqrt2\,\pi^{3/2})^{-1}N^{-3}\), \(j_N^{\rm rad}\to-3\), follows from the two stated Gaussian sums. Its different-model limitation is correctly scoped.

No BO/PB/GP correction is triggered. Their observation-tail, cumulative-capture and single-component-loss results retain their scopes. The new static equivalence leaves the absolute critical lower budget open. No main proof, navigation, source JSON, commit or forum entry was changed.
