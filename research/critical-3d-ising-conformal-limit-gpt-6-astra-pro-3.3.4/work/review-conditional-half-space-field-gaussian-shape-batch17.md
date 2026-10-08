# Independent review of actual half-space conditional Gaussian fields

2026-10-08 UTC, batch 17. Reviewer: plane17. Reviewed author: root. This is one complete nonauthor review of the frozen [CGF manuscript](conditional-half-space-field-gaussian-shape-batch17.md), covering CGF1–CGF29 and all intervening arguments.

**Verdict: PASS, with the hypotheses and boundaries stated below. No mandatory mathematical revision is required.** The passage from finite smooth-source GR to a localized negative Sobolev field is valid. The actual conditional laws converge, after translation by their own actual means, in averaged Hilbert \(W_2^2\); the actual conditional covariances converge in every finite trace-norm moment. The comparison passes uniformly through every well-defined plane-only observation kernel. The compatible weighted exhaustion really defines a distribution on the entire open half-space. None of these conclusions identifies the actual conditional mean from a chosen continuum trace, a limiting record, or a prescribed noisy observation.

## 1. Independence, frozen identity and actual source reading

I did not derive any new CGF assertion, read an unfrozen CGF draft, or inspect an author self-review before the author's freeze. Root supplied the task and the fixed GR source pointers. The preliminary GR source reading was completed before the new manuscript was released; the preserved preliminary reviewer ledger records that timing. My separate authorship of NP in this batch is not an independent review of NP and is not a premise of CGF.

The reviewed author v1 is exactly **27,425 bytes / 355 LF**, SHA-256 **b2a360b045f1fdbbc1857d0b6ab61cd11b6009087ca733f74712169d56123c36**, Git blob **b64b485a4d0b56929d8535d3cd7ed11727adc9ad**. I independently checked equality of the actual repository manuscript, the root author snapshot and my reviewer snapshot. The author receipt records its freeze at 2026-10-08 14:51:31 UTC. The main manuscript remains unchanged.

The substantive sources are the complete adopted [GR main](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/hard-plane-conditional-gaussian-rigidity.md) and [complete GR review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-hard-plane-conditional-gaussian-rigidity.md), at fixed main commit 49750f735354bbf8060266fbb64bbda159d47dee and complete untruncated tree e9f07d21b10bb536e9bd32f2b5fc0c6282f28ca4.

| Actually read object | Bytes / LF | Git blob | Reading scope |
|---|---:|---|---|
| New CGF author v1 | 27,425 / 355 | b64b485a4d0b56929d8535d3cd7ed11727adc9ad | Entire actual manuscript; full reread in ranges 1–180 and 181–355 |
| Adopted GR main | 26,165 / 324 | 6535c13e46e50e1791cef7b128a13776c1a06ea2 | Entire canonical source, including adoption, proofs and access history; full additional reread 1–165 and 166–324 |
| Adopted GR review | 30,226 / 284 | 3d6bf7f8251ea4302c38316290c157fd6e847970 | Entire canonical review, including all mathematical and source-audit sections; full additional reread 1–145 and 146–284 |
| Root author receipt | 795 / 22 | 3a738a61d582b7558daf6c3ac88df32ea3d1854d | Full identity receipt; no author metadata code executed |
| Preliminary reviewer source ledger | 2,570 / 49 | 4770f0ac3558c383ba5e929d3bc65939197f70e6 | Full preserved prefreeze source record |

The [review source ledger](../input/batch-17-cgf-review-source-identities.json) records complete SHA-256 values, exact paths, ranges, fixed-tree comparisons and retained goal/instruction reads. It also records a harmless instruction-cache identity discrepancy: local AGENTS has one extra final LF compared with the canonical fixed blob. I fetched and fully read the canonical 997-byte / 30-LF blob; the instruction text is identical, both identities are retained, and neither original was edited. AGENTS2 was not read.

The GR theorem is reused with its stated attribution. I traced the needed finite-vector implication through its full probability proof and actual Ising application. I do not turn the GR reviewer's primary-paper access or prior FO/PD audits into fresh primary-paper reading by me. No external probability/PDE paper, FO ancestor, PD ancestor, or IHR manuscript was newly audited for this CGF review. The mathematical input here is the fully read, already adopted GR theorem with its complete review.

## 2. CGF1–CGF2, CGF5 and CGF8: the actual experiment and measurable objects

The normalization and hypothesis remain exactly
\[
 \Phi_R(f)=V_R^{-1/2}\sum_x f(x/R)\sigma_x,\qquad
 \delta_R=-\kappa_4(X_{w_R})/(2V_R^2)\longrightarrow0
\]
on an already supplied branch of the same SQ list. The construction does not assert that such a branch exists. The later covariance sublist is chosen inside this branch, not by intersecting it with a separately constructed Gaussianizing sequence. The fixed variance normalization is not promoted to the pure-power normalization requested in the original problem.

The complete microscopic plane can be represented by the random element
\(\Pi=(\sigma_i)_{i\in P}\) of the compact metrizable space \(\{-1,1\}^{P}\). At each fixed \(R\), \(F_R\) is a measurable finite sum of point masses in the chosen separable Hilbert space. Reflection gives \(F_R'\). The adopted complete-plane product theorem applies to the actual infinite-state half-space configurations before taking any \(R\)-limit. Applying measurable field maps therefore gives
\[
 \mathcal L(F_R,F_R'\mid\Pi)=\eta_R(\Pi)\otimes\eta_R(\Pi)
 \quad\hbox{almost surely}.
 \tag{RCGF1}
\]
This is stronger than an unconditional reflected Gaussian limit. It is not obtained by passing finite-box conditional expectations through weak convergence.

Regular conditional probabilities exist because both the plane and \(H\) are standard Borel spaces. The unconditional second-moment bound implies that \(\eta_R(\Pi)\) has finite second moment for almost every plane. Thus it may be viewed as a measurable random element of \(\mathcal P_2(H)\): the Wasserstein Borel structure agrees with the weak Borel structure restricted to probabilities with finite second moment, with the moment map itself Borel. For example, the moment is the increasing limit of bounded continuous truncated norm-square integrals. Versions on exceptional plane patterns can be assigned an arbitrary fixed measure. The relevant projections form a countable family, so their conditional versions can be made consistent simultaneously along the declared countable sequence.

The Bochner mean \(M_R=E(F_R\mid\Pi)\) exists since \(F_R\in L^2(H)\), and RCGF1 makes it the mean of \(F_R'\) as well. The map \(u\mapsto u\otimes u\) is continuous into the separable trace-class Banach space, with
\[
 \|u\otimes u\|_1=\|u\|_H^2.
 \tag{RCGF2}
\]
Consequently the conditional covariance in CGF8 is a legitimate trace-class Bochner conditional expectation. It is positive almost surely, and trace may be interchanged with conditional expectation by integrability and the trace functional. The cross rank-one operator is integrable as well, since \(\|u\otimes v\|_1=\|u\|\,\|v\|\).

GR23–GR24 supply exactly the finite-dimensional inputs used in CGF2: fixed real smooth strict-half-space sources, their actual reflected conditional iid copies, Gaussian pair limits on a covariance sublist, actual-mean-centered \(W_2\) stability, and all fixed covariance moments. Multiplying a trigonometric source by the fixed compact cutoff keeps every finite coordinate family in this admissible class. No growing family is fed directly into GR.

## 3. CGF3–CGF9: summable Hilbert tails from a common positive envelope

Let \(u_j=u(e_j)\) and \(h_j=(1+|\kappa_j|^2)^{-s}\). The orthonormal coordinates in \(H^{-s}\) are \(\sqrt{h_j}u_j\), not the raw \(u_j\). Frequencies on a three-dimensional torus have counting growth of order \(N^3\); hence for \(s>3/2\),
\[
 \sum_{|\kappa_j|>N}h_j\le C(1+N)^{3-2s}.
 \tag{RCGF3}
\]
This also verifies the point-mass embedding: the real trigonometric basis has uniformly bounded point values, so \(\|\delta_x\|_{H^{-s}}^2=\sum_jh_j e_j(x)^2<\infty\). The bound depends on the fixed torus and says nothing about the physical scaling dimension.

The fixed support of \(\chi\) and the uniform basis supremum give a single \(K_\chi\) with
\[
 |\chi(u)e_j(u)|\le K_\chi e^{-|u|^2/2}
\]
for every \(j\). For each integer \(p\), the labelled even-moment expansion, positivity of the even spin correlations, and the adopted pairing bound yield
\[
 E|F_R(e_j)|^{2p}\le (2p-1)!!K_\chi^{2p}.
 \tag{RCGF4}
\]
The sum is over all ordered physical labels, including repeated sites. The positive Gaussian source enters after taking absolute values of coefficients in the expansion. A pointwise inequality between the absolute values of signed spin sums would not justify this estimate and is not used.

Apply Minkowski first to finite nonnegative frequency sums, then use monotone convergence:
\[
 \left\|\sum_{|\kappa_j|>N}h_j|F_R(e_j)|^2\right\|_{L^p}
 \le ((2p-1)!!)^{1/p}K_\chi^2\sum_{|\kappa_j|>N}h_j.
 \tag{RCGF5}
\]
This proves CGF7 with constants independent of the frequency cutoff and scale. Reflection gives the identical estimate for \(F_R'\). The full sum gives all finite Hilbert norm moments; noninteger orders follow by choosing an integer upper order. In particular, the infinite series is finite almost surely. No derivative bound growing with frequency is required.

For the conditional mean, Jensen and the bounded linearity of \(Q_N\) give
\[
 \|Q_NM_R\|^2\le E(\|Q_NF_R\|^2\mid\Pi).
\]
For the conditional covariance,
\[
 \operatorname{Tr}(Q_NC_RQ_N)
 =E(\|Q_NF_R\|^2\mid\Pi)-\|Q_NM_R\|^2
 \le E(\|Q_NF_R\|^2\mid\Pi).
 \tag{RCGF6}
\]
The left side is nonnegative. Conditional expectation contracts \(L^p\), so RCGF5 proves all tail and full-trace bounds in CGF9. These estimates concern the actual zero-field prior, before a channel is introduced; they are not posterior ferromagnetic inequalities.

## 4. CGF10–CGF12: construction of the Hilbert Gaussian pair and its operators

Every covariance entry of the countable reflected source family is bounded. A diagonal selection gives one further covariance-convergent sublist. Every finite block then converges by the adopted finite-source Gaussian result.

Here is an explicit justification that the limiting finite blocks define an \(H\times H\) Gaussian law. Use their consistency to construct one countable centered Gaussian coordinate family on an auxiliary probability space. In Hilbert orthonormal coordinates its expected square sum is finite, since finite partial sums inherit RCGF5 with \(p=1\). Therefore the series of basis vectors times those coordinates is Cauchy in \(L^2(H\times H)\), and its limit belongs to \(H\times H\) almost surely. Every continuous linear functional is the \(L^2\) limit of Gaussian finite-coordinate functionals, so the resulting measure is Gaussian. Its second-moment tail retains the bound \(C\tau_N\).

For a bounded Lipschitz \(h\) on the product Hilbert space,
\[
 \left|E h(F_R,F_R')-
 E h(P_NF_R,P_NF_R')\right|
 \le C\operatorname{Lip}(h)\sqrt{\tau_N}.
 \tag{RCGF7}
\]
There is the same estimate for the constructed Gaussian limit. Pass to the scale limit for fixed \(N\) and then to the frequency limit. This proves CGF10 and tightness. Uniform moments of an order strictly higher than any specified polynomial degree make the tails of continuous polynomial-growth test functions uniformly integrable. Thus their expectations also converge. A bounded Hilbert norm moment alone would not justify this step; the explicit projection tails are what eliminate escape of mass to higher modes.

At every scale RCGF1 gives the trace-class identities
\[
 A_R=E(F_R\otimes F_R')=E(M_R\otimes M_R)\succeq0,\qquad
 \Sigma_R-A_R=EC_R\succeq0.
 \tag{RCGF8}
\]
Their finite-block limits yield positivity of \(A\) and \(S=\Sigma-A\), with \(A,S\preceq\Sigma\). The covariance \(\Sigma\) of the constructed \(H\)-valued Gaussian is positive trace class, and these operator inequalities give the same conclusion for \(A,S\). The original tail bound gives \(\operatorname{Tr}(Q_N\Sigma Q_N)\le C\tau_N\), and therefore also bounds the \(A\) and \(S\) tails. Section 6 below separately verifies the claimed trace-norm convergence of the prelimit operators.

Positivity of \(A\) is not inferred just from a symmetric block Gaussian covariance. For example \(F'=-F\) has a negative cross covariance. The actual conditional product identity RCGF8 excludes this example. All statements allow nontrivial kernels and zero eigenvalues; no covariance inverse is used.

## 5. CGF13–CGF18: conditional \(W_2\), its order of limits and stable residual shape

For a fixed plane realization write \(\widetilde\eta_R\) for the translate of \(\eta_R\) by \(-M_R\). Let
\[
 e_{R,N}=W_2^2\big((P_N)_\#\eta_R,
                   N_H(P_NM_R,P_NSP_N)\big).
\]
Translation in the finite-dimensional range of \(P_N\) identifies this with the distance between the projected centered kernels. Transport each centered kernel to its own projection, and use the triangle inequality in three steps:
\[
 \begin{split}
 d_R
 &=W_2^2(\widetilde\eta_R,\gamma_S)\\
 &\le 3e_{R,N}
   +3\operatorname{Tr}(Q_NC_RQ_N)
   +3\operatorname{Tr}(Q_NSQ_N).
 \end{split}
 \tag{RCGF9}
\]
The projection cost of the first kernel is exactly its conditional second-moment tail. The Gaussian projection cost is exactly the displayed deterministic trace. Both centers are the same actual \(M_R\); no limiting random mean has been substituted in a finite-scale conditional distance.

For each fixed \(N\), the finite-dimensional GR conclusion gives \(Ee_{R,N}\to0\). Averaging RCGF9, using RCGF6 and \(S\preceq\Sigma\), then sending \(R\to\infty\) before \(N\to\infty\), proves CGF14–CGF15. A frequency cutoff depending on \(R\) is unnecessary; no missing uniform finite-dimensional rate is being assumed.

Independent coupling of the centered laws actually gives the slightly sharper bound
\[
 d_R\le \operatorname{Tr}C_R+\operatorname{Tr}S.
 \tag{RCGF10}
\]
The manuscript's factor-two bound in CGF16 is therefore valid. The all-order trace moments make \((d_R^p)\) uniformly integrable for every fixed \(p\), while \(Ed_R\to0\) implies convergence in probability. Hence \(Ed_R^p\to0\) for every finite \(p\). This is convergence of the squared distance as a random variable under the actual plane law.

Finite-dimensional GR mean convergence, the conditional-mean tails in CGF9 and the same Hilbert construction prove \(M_R\Rightarrow N_H(0,A)\), with all continuous polynomial-growth expectations. To obtain CGF17, condition on the actual plane first. The two residual kernels are iid with law \(\widetilde\eta_R\); the product comparison with \(\gamma_S\otimes\gamma_S\) has squared transportation cost at most \(2d_R\). Testing a bounded Lipschitz function of the mean and two residuals changes its expectation by at most a constant times \(\sqrt{Ed_R}\). After this comparison the two Gaussian residuals are independent of the actual mean; only its marginal distribution remains to be passed to the limit. This proves independence of the three limiting fields without taking a limit of conditioning sigma-fields.

For the bounded multiplier statement, conditional Kantorovich comparison gives
\[
 \left|E[h(F_R-M_R)\mid\Pi]-\gamma_Sh\right|
 \le\operatorname{Lip}(h)\sqrt{d_R}.
 \tag{RCGF11}
\]
Multiply by any \(\Pi\)-measurable \(B_R\) with \(|B_R|\le1\), average and apply Cauchy–Schwarz. This proves CGF18 uniformly for such scale-dependent multipliers. It does not provide a rate for multipliers whose bounds grow with the scale.

## 6. CGF19–CGF20: trace norm and the actual class of dual targets

For positive trace-class \(B\),
\[
 B-PBP=QBQ+PBQ+QBP,\qquad
 PBQ=(PB^{1/2})(B^{1/2}Q).
\]
The two factors in the second expression are Hilbert–Schmidt, so
\[
 \|PBQ\|_1
 \le \|PB^{1/2}\|_2\|B^{1/2}Q\|_2
 =\sqrt{\operatorname{Tr}(PBP)\operatorname{Tr}(QBQ)}.
 \tag{RCGF12}
\]
Taking the adjoint handles \(QBP\); \(QBQ\) is positive and has trace norm equal to its trace. This proves CGF19, also when \(B\) is singular.

For nonnegative random \(U,V\), Hölder gives
\(\|\sqrt{UV}\|_{L^p}\le\|U\|_{L^p}^{1/2}\|V\|_{L^p}^{1/2}\).
Use \(U=\operatorname{Tr}C_R\), \(V=\operatorname{Tr}(Q_NC_RQ_N)\), and RCGF6. Thus
\[
 \big\|\|C_R-P_NC_RP_N\|_1\big\|_{L^p}
 \le C_p(\tau_N+\sqrt{\tau_N}).
 \tag{RCGF13}
\]
The same deterministic estimate applies to \(S\). For fixed \(N\), the projected conditional covariance is exactly the covariance of the projected vector, so finite-dimensional GR gives its \(L^p\) convergence to \(P_NSP_N\). Finite-dimensional norm equivalence and the two tails prove CGF20. Applying the same argument to \(\Sigma_R,A_R\), with \(A_R\preceq\Sigma_R\), proves their deterministic trace-norm convergence. In particular, traces converge; this is stronger than convergence of each fixed matrix element.

The statement about dual sources is also sound. For \(f\in H^s\), let \(Jf\in H\) be the Riesz representative of \(u\mapsto u(f)\). Then \(\|Jf\|_H=\|f\|_{H^s}\); the weights in \(J\) are precisely the inverse square roots of those in the Hilbert coordinates. If \(f_R,g_R\) are measurable functions of the plane with bounded dual norms, conditional expectation treats them as fixed vectors and
\[
 \left|\operatorname{Cov}\big(F_R(f_R),F_R(g_R)\mid\Pi\big)
 -\langle Jf_R,SJg_R\rangle_H\right|
 \le \|C_R-S\|_1\|f_R\|_{H^s}\|g_R\|_{H^s}.
 \tag{RCGF14}
\]
The deterministic operator \(S\) is evaluated at the same realized random sources. This does not say that those sources converge or become deterministic. It also does not control original lattice-site observations or unrescaled moving trace layers with unbounded dual norms.

## 7. CGF21–CGF26: arbitrary genuine plane channels and the mixture proof

The observation hypothesis is joint conditional independence
\[
 (F_R,F_R')\perp\!\!\!\perp Y_R\mid\Pi.
\]
A Markov extension generated from the plane and auxiliary randomness independent of both halves has exactly this property. Arbitrary strengths, countably many coordinates, masks and adaptive plane observations are permitted whenever they define a genuine standard Borel kernel. A formal divergent signal array would not define such a kernel and is not included. No moment bound on \(Y_R\) itself is needed.

Let \(\pi_y\) be a regular conditional law of the actual plane given \(Y_R=y\). Then
\[
 \mathcal L(F_R\mid Y_R=y)=\int\eta_R(z)\,\pi_y(dz),\qquad
 \rho_{R,y}*\gamma_S=\int N_H(M_R(z),S)\,\pi_y(dz).
 \tag{RCGF15}
\]
All the mixing is under the original plane marginal and its actual observation posterior. The Gaussian in the second expression is only a reference residual.

I checked the measurability point in CGF23 without requiring an unproved selection of infinite-dimensional optimal couplings. A separable Hilbert space admits finite-image Borel maps \(q_\ell\) such that \(q_\ell x\to x\) and \(\|q_\ell x-x\|\le 2\|x\|+1\). One construction projects onto the first \(\ell\) orthonormal coordinates, rounds inside a ball of radius \(\ell\) with mesh small enough that the total rounding error is at most \(1/\ell\), and sends the exterior to zero. Therefore \(q_\ell\) converges in \(L^2\) under any fixed probability with finite second moment.

For a measurable family \((\mu_z,\nu_z)\) mixed by \(\pi\), put
\[
 a_\ell(z)=\left(\int\|x-q_\ell x\|^2\,\mu_z(dx)\right)^{1/2},
 \quad
 b_\ell(z)=\left(\int\|x-q_\ell x\|^2\,\nu_z(dx)\right)^{1/2}.
\]
When the averaged laws have finite second moments, \(\|a_\ell\|_{L^2(\pi)}+\|b_\ell\|_{L^2(\pi)}\to0\). For each finite image, an optimal transport matrix is a Borel function of the two mass vectors. For completeness, the fixed finite constraint matrix has finitely many candidate bases; each feasible basic solution is a linear function of the marginal masses, its feasibility conditions are Borel, and minimum cost with lexicographic tie breaking selects measurably among the finitely many candidates. Degenerate marginals and zero cells cause no difficulty.

Mixing those finite matrices gives
\[
 W_2\big((q_\ell)_\#\bar\mu,(q_\ell)_\#\bar\nu\big)
 \le\left\|W_2\big((q_\ell)_\#\mu_z,(q_\ell)_\#\nu_z\big)
       \right\|_{L^2(\pi)}.
\]
Pointwise triangle inequalities bound the expression inside the last norm by \(W_2(\mu_z,\nu_z)+a_\ell(z)+b_\ell(z)\). The two averaged projection errors also tend to zero. Passing \(\ell\to\infty\) proves exactly CGF23. If its right side is infinite the assertion is trivial; in this application it is finite by the conditional trace bounds. This verifies the manuscript's finite-quantizer alternative, including the required Borel dependence.

Apply the inequality to RCGF15. In fact the stronger pointwise statement holds:
\[
 W_2^2\big(\mathcal L(F_R\mid Y_R),\rho_{R,Y}*\gamma_S\big)
 \le E(d_R\mid Y_R)\quad\hbox{almost surely}.
 \tag{RCGF16}
\]
Averaging proves CGF22. Since the right side after averaging is the same \(Ed_R\) for every admissible kernel, the stated supremum over kernels is justified. The covariance sublist and error do not need to be chosen anew for each channel.

The conditional-moment identities are finite-scale Bochner identities. Write \(m_Y=E(M_R\mid Y_R)\). Conditional on \((\Pi,Y_R)\), the two residuals \(F_R-M_R,F_R'-M_R\) have zero means, covariance \(C_R\) individually and zero cross covariance. Expanding around \(m_Y\) therefore gives
\[
 \begin{split}
 E(F_R\mid Y_R)&=m_Y,\\
 \operatorname{Cov}(F_R\mid Y_R)
 &=E(C_R\mid Y_R)+\operatorname{Cov}(M_R\mid Y_R),\\
 \operatorname{Cov}(F_R,F_R'\mid Y_R)
 &=\operatorname{Cov}(M_R\mid Y_R).
 \end{split}
 \tag{RCGF17}
\]
The last operator is consequently positive and self-adjoint in this particular experiment. Conditional expectation contracts the \(L^p\) norm of a trace-class random operator, so the second-line error after subtracting \(S+\operatorname{Cov}(M_R\mid Y_R)\) is bounded by the right side of CGF25, uniformly over kernels. Taking the Hilbert norm-square and using the same vanishing cross term gives CGF26 exactly.

Thus the hard residual variance tends to \(\operatorname{Tr}S\) and the hard prediction energy to \(\operatorname{Tr}A\). The soft loss is exactly \(E\|M_R-E(M_R\mid Y_R)\|^2\). Neither the mixture comparison nor the Gaussian marginal law of \(M_R\) assigns a value to that loss.

## 8. CGF27: weighted exhaustion, closed compatibility and support

Let \(K_j,\chi_j,H_j\) be as in the main manuscript. From RCGF5 one may take
\[
 B_j=K_{\chi_j}^2\sum_k(1+|\kappa_{j,k}|^2)^{-s},
 \qquad c_p=((2p-1)!!)^{1/p}.
\]
Thus \(B_j\) is independent of \(p\), while \(c_p\) is independent of \(j\). The weights \(\omega_j=2^{-j}/(1+B_j)\) ensure
\[
 \left\|\sum_{j>J}\omega_j\|\chi_j\Phi_R\|_{H_j}^2\right\|_{L^p}
 \le c_p\sum_{j>J}\omega_jB_j\longrightarrow0.
 \tag{RCGF18}
\]
The series defines a measurable \(\mathscr H\)-valued random element almost surely. Its full norm has every finite moment. For the first finitely many components, choose ordinary finite frequency projections; combining the two tails gives increasing finite-rank orthogonal projections with every-moment errors tending to zero. The orthonormal coordinates carry both factors \(\sqrt{\omega_j}\sqrt{h_{j,k}}\). They are still fixed smooth signed Ising sources, so the finite-vector input applies. One countable covariance diagonalization then reproduces Sections 4–7 in \(\mathscr H\). This argument does not pretend that bounded Hilbert norm balls are compact.

The distribution compatibility deserves a precise formulation because the components may live on different tori. Let \(K_j'=\operatorname{supp}\chi_j\), lying strictly inside the chosen fundamental cell. Choose a fixed smooth cutoff \(\psi_j\) supported inside that cell and equal to one near \(K_j'\). Define a continuous linear map \(E_j:H_j\to\mathcal D'(\mathbb R^3)\) by
\[
 (E_j u)(f)=u(\psi_j f),
 \tag{RCGF19}
\]
where \(\psi_j f\) is viewed periodically inside the cell. For every fixed compact test \(f\), its \(H^s\) norm is finite, so this pairing is continuous. Bounded families of tests have bounded such norms, which also gives continuity for the strong distribution topology. On the closed subspace of torus distributions supported in \(K_j'\), \(E_j\) is the canonical extension by zero, independent of the chosen auxiliary cutoff.

In the weighted direct sum, each coordinate projection is continuous because every \(\omega_j>0\). The set \(\mathcal C\) of vectors satisfying
\[
 \operatorname{supp}u_j\subset K_j',\qquad
 \chi_\ell E_j u_j=\chi_j E_\ell u_\ell
 \quad\hbox{for all }j,\ell
 \tag{RCGF20}
\]
is a closed linear subspace of \(\mathscr H\). Indeed each support condition is an intersection of kernels of continuous test pairings, and each compatibility condition is another such intersection. One can use countable determining test families in the fixed separable local spaces if simultaneous null-set versions are desired.

Every actual field vector belongs to \(\mathcal C\). A compatible vector determines a unique distribution \(u\) on \(D\): for \(f\in C_c^\infty(D)\), choose \(j\) such that \(\chi_j=1\) near \(\operatorname{supp}f\), and set \(u(f)=(E_ju_j)(f)\). If \(\ell\) is another such index, compatibility tested on \(f\) makes the two values equal. Linearity follows by choosing one component for the union of finitely many supports. Continuity on each fixed compact test space follows from that component's distribution continuity. Explicitly, the evaluation is bounded by \(\omega_j^{-1/2}\|(u_\ell)_\ell\|_{\mathscr H}\|\psi_jf\|_{H_j^s}\), so the reconstruction map is continuous on each such local class and is measurable. Moreover \(u_j=\chi_j u\): choose an index \(\ell\) for which \(\chi_\ell=1\) near all of \(K_j'\), and use RCGF20 and the support condition. Nested supports of the individual cutoffs are not needed.

Bochner conditional expectations preserve a closed linear subspace, so the actual \(\mathscr M_R\) and actual residuals also lie in \(\mathcal C\). Their limiting laws remain supported there by weak convergence and closedness. Equivalently, the covariance operators vanish on \(\mathcal C^\perp\), so the Gaussian residual with covariance \(\mathscr S\) has zero expected squared norm outside \(\mathcal C\). This verifies both the support and compatibility statements for the Gaussian fields; it does not rely on an unjustified simultaneous assertion over uncountably many zero-variance defects.

The weighted topology controls each later fixed compact set, with constants allowed to depend on it. It supplies a distribution on the open half-space, not a boundary trace or a global Schwartz-space growth estimate. The weights change neither the spin law nor \(V_R\). An original microscopic boundary observable need not have a bounded dual norm in this topology. Consequently the exhaustion does not identify the microscopic plane sigma-field with the sigma-field of an eventual continuum trace.

## 9. CGF28–CGF29: exact real precision really defeats the proposed shortcut

Let \(M,T,G,G'\) be independent standard Gaussians and \(F=M+G,F'=M+G'\). The conditional pair given \(\sigma(M,T)\) is exactly iid \(N(M,1)\), so the Gaussian-shape error is identically zero. With the Borel bijection \(h:\mathbb R\to(0,1)\),
\[
 T_n=\frac{\lfloor nT\rfloor}{n}+\frac{h(M)}{n^2}
\]
satisfies \(|T_n-T|\le n^{-1}+n^{-2}\). Thus the joint vector converges in distribution and in every fixed mixed moment to \((F,F',T)\); Gaussian moment bounds and the deterministic approximation error justify the products.

Since \(0<h(M)/n<1\),
\[
 \lfloor nT_n\rfloor=\lfloor nT\rfloor,\qquad
 h(M)=n\{nT_n-\lfloor nT_n\rfloor\}.
 \tag{RCGF21}
\]
This uses the mathematical floor and is also correct for negative \(T\). The inverse of the chosen \(h\) is Borel, so \(M\) is measurable from \(T_n\). Independence of \(G\) from \((M,T)\) gives
\[
 E(F\mid T_n)=M,\qquad E[E(F\mid T_n)^2]=1.
\]
The limiting observation \(T\) is independent of \(F\) and has zero prediction energy. Consequently even exact conditional Gaussian shape and joint Gaussian convergence with all moments do not justify convergence of conditional expectations to conditioning on the limiting record.

This is a valid probability diagnostic inside the class of exact plane-measurable kernels. It is not an Ising example, an obstruction for an experiment with fixed nonzero observation noise, or a counterexample to the original conformal-limit problem. CGF22 is exact in this example because its reference mixture retains the actual law of \(M\) given \(T_n\), rather than replacing it by the law given \(T\).

## 10. Adversarial checks and remaining limits

The following checks are analytic counterchecks, not numerical tests or alternative Ising models.

| Potential failure | Audit result |
|---|---|
| Finite Gaussian coordinate limits but high-frequency mass escapes | The example \(\xi e_n\) in \(\ell^2\) shows that bounded norm moments alone fail. It violates CGF7's uniform projection tail. The manuscript pays the needed extra condition. |
| Importing finite-dimensional compactness of moment balls into \(H\) | Not done. The proof constructs the Gaussian series and uses finite-rank approximation with summable tails. |
| Cross covariance need not be positive | Correct for a generic reflected pair, but excluded here by the actual identity \(A_R=E(M_R\otimes M_R)\). |
| Singular \(A\) or \(S\) invalidates transport/covariance limits | No inverse appears. If \(S=0\), the comparison is with \(\delta_{M_R}\) and its squared distance is \(\operatorname{Tr}C_R\); the arguments remain valid. |
| A channel shares half-space residual noise | Such a channel can break CGF22 and is excluded by CGF21. For example \(M=0,F=G,Y=G\) has hard shape error zero but \(E W_2^2(\delta_Y,N(0,1))=2\). |
| Infinite records require an unjustified limit of sigma-fields | Standard Borel disintegration and mixture convexity apply directly to the complete record. No record truncation is exchanged with an \(R\)-limit. |
| Incompatible local torus limits fail to define a field | Fixed compact support and the closed relations RCGF20 ensure compatibility and a unique \(D\)-distribution. |
| Gaussian marginal means imply trace recovery | CGF28–CGF29 explicitly disprove that inference for general exact observations. The theorem leaves the actual mean-recovery term intact. |

The original fixed-\(R\) infinite-state construction is inherited from GR/PD and completed before the scale limit. The new field proof orders finite frequency limits after scale limits where the finite-dimensional convergence is used. The arbitrary-channel result keeps the true output kernel at each \(R\) and does not require its limiting law to exist. No signed LR target is replaced by a nonnegative test source; no microscopic gain, positive-time signed covariance budget or natural-plane recovery error is obtained from the trace-norm statement.

## 11. Assertion disposition and adoption scope

| Author assertions | Independent disposition |
|---|---|
| CGF1–CGF2 | Same original defect branch, unchanged variance normalizer and legitimate finite-source GR reuse: PASS |
| CGF3–CGF7 | Correct Hilbert coordinates, atomic embedding, labelled signed-source moments and summable frequency tails: PASS |
| CGF8–CGF9 | Measurable actual Bochner means, positive trace-class conditional covariance and all conditional tail moments: PASS |
| CGF10–CGF12 | One countable covariance selection, genuine Hilbert Gaussian pair, positive operators and no hidden inverse: PASS |
| CGF13–CGF18 | Actual-mean centering, fixed-projection-first argument, averaged \(W_2^2\), every finite distance moment and stable residual independence: PASS |
| CGF19–CGF20 | Hilbert–Schmidt factorization, trace-norm tails, all conditional covariance moments and correctly bounded random dual targets: PASS |
| CGF21–CGF23 | Genuine plane-only kernel condition, Borel mixtures, finite quantization proof and uniform arbitrary-channel reduction: PASS |
| CGF24–CGF26 | Exact conditional operator identities, uniform trace-norm error and exact prediction Pythagoras: PASS |
| CGF27 | Summable component moments, finite-rank Hilbert approximation, supported closed compatibility and whole-open-half-space distribution: PASS |
| CGF28–CGF29 | Exact recoverability at vanishing real precision, all-moment joint Gaussian convergence and correct diagnostic scope: PASS |

**Adoption recommendation:** adopt the unchanged author v1 together with this complete nonauthor review and its exact source ledger. The additional measurability and compatible-subspace details above make the implicit standard constructions explicit; they do not require a change to the frozen claims or a strengthening of their hypotheses.

The proved addition is a spatially coherent conditional Gaussian shape theorem on a hypothetical same-SQ vanishing-defect branch, uniform through arbitrary actual plane observations. The unresolved mathematical variable is still the actual mean \(M_R\) and its recoverability from a specified record. This is a Hilbert space of spin distributions, with no identification with the current-component Hilbert space of IHR or the deterministic spin-linear prediction space of LR.

The original problem remains open: these results neither construct the required fixed-power full-real-mesh scaling limit nor establish its uniqueness, all Schwartz mixed moments, non-Gaussianity, the full OS axioms, smooth separated kernels, or complete Möbius covariance. No scale-independent original connected four-point floor or contradiction to the stipulated \(\delta_R\to0\) branch is claimed.

No numerical theorem test was used. Reviewer-controlled Python, run via uv, was used only for byte/hash/tree accounting. Only new batch-17 review/source artifacts and reviewer scratch snapshots were written; the frozen CGF manuscript, all previous unit files and every other unit remain unchanged by this review.
