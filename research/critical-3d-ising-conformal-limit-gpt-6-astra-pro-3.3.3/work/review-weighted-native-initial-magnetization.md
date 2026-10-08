# Complete independent review: weighted native initial magnetization

Adopted in Ising 3.3.3, batch 49. Root read the full 258-LF author and this full 243-LF nonauthor review; root supplied the author seed and is not counted as an independent reviewer. [Original bodies](../input/native-and-retained/frozen-manuscripts.json), [source records](../input/native-and-retained/source-identities.json), and [coordinating reconstruction](review-native-and-retained-profile-chain.md).

2026-10-08 UTC. Unit **Ising 3.3.3**. Reviewer: `/root/review_native_initial_cost`, assigned after the author manuscript was frozen. I did not supply its proof seed, participate in its derivation, or edit its manuscript. The coordinating root supplied the seed; the old-unit investigator is the author. Their author roles are preserved.

**Decision: pass NI1–NI22 within the stated finite observation class and the adopted original critical/native-law inputs. No mandatory mathematical correction was found.** The result controls the weighted initial-magnetization term left explicit in PI §10 at checkpoint `3b4b2841bb510f558d2b5cb12cfe517d3673e23d`. Its comparison is between two complete weak channels after the same original hard native record. It supplies no native recovery upper bound or positive Binder amplitude.

The exact reviewed author is `audit-old/native-initial-cost/weighted-native-initial-magnetization.md`: **19,634 bytes; 258 LF; SHA-256 `9d8542695cc9831cc29c2fef4255d1bc0c412ec50f0ae0e7bf2180b21217101e`; Git blob `e3f4fca7e240278f89d90e18031dabbbbebff26f`**. Its source manifest is **5,025 bytes; 93 LF; SHA-256 `6f76531d7e6b5f7e4ea85d81236fc513d574b7b6cb7cdfdfe64e48b032d1caf3`; blob `94ab5398378173c50a392c8f3d958df3cda5e042`**. Both were read completely and independently rehashed against the author's frozen record. No author byte was changed.

## 1. Source reading and the boundary of this audit

The accompanying `source-identities.json` records exact bytes and individual read scopes. The fresh mathematical readings were:

| Source | Reading performed for this review | Use |
|---|---|---|
| NI author | All 258 lines, including every assumption and limit paragraph | Object under review; NI1–NI22 reconstructed below |
| LG author | All 204 lines | Weighted target half-jump, scalar channel gains, complete hybrid telescope |
| PI author and review | All 457 and 372 lines | Original observation conventions, PI §10's historical initial-cost gap, PI25's actual deletion loss |
| NPR author and review | All 572 and 358 lines | Exact native record, independent spin sample, full posterior interpretation and signed positive envelopes |
| NP author and review | All 532 and 278 lines | NP1–NP15 reconstructed as required inputs, with §7's ordered source/current passages; the two-hub material was read but is not used here |
| GLM author | All 248 lines | GLM9–GLM10's actual same-SQ square-row estimate, including its diagonal |
| DSS primary | Finite setup, signed/infinite-field convention, Theorem 1.1/(1.3) and Corollary 1.3/(1.4), introduction lines 48–77 | Direct theorem-scope check and reconstruction of its normalized single-pin application |

The DSS source was directly opened at [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), retrieval reference `turn416view0`. Its complete induction proof was not re-audited in this subtask. The application uses the original theorem with its explicit infinite-field condition; it does not use an alternative appendix argument. Ordinary finite ferromagnetic monotone coupling is reconstructed below.

All seven published files NP, NP review, PI, PI review, NPR, NPR review and GLM were freshly fetched through the GitHub plugin at the immutable `3b4b2841bb510f558d2b5cb12cfe517d3673e23d` checkpoint. Their complete returned UTF-8 contents were compared exactly with the complete local files just read. All comparisons passed; `remote-readback.json` records those immutable bindings. This is a fresh complete-file comparison, not a new complete-tree audit.

The NP theorem retains its credited HP/NA/SV ancestry, including the critical double-vacuum finiteness input; GLM retains its credited SQ/SB spatial inputs. I reconstructed the finite identities and limit uses displayed in the directly read NP and GLM manuscripts. I did not newly read every historical HP, NA, SV, SQ or SB manuscript or reprove their primary inputs. The old broad peer intake listed in the author manifest was rehashed as an identity check, not counted as a fresh complete reading or used as an additional mathematical premise.

The historical PI §10 comparison concerns precisely the fixed checkpoint above. It is not a census of later peer progress. Any later overlapping native-cost result requires its own direct intake and credit at adoption; this review makes no first-discovery claim.

## 2. NI1–NI5: the normalized covariance step

Fix one admissible observation value. Its conditional spin law has the original finite pair couplings, additional real fields and common signed pins. At an unpinned site \(i\), both spin signs have positive probability. Write \(m=E[\sigma_i\mid O]\), and let \(u_+,u_-\) be the two conditional means of \(\sigma_j\). Direct binary regression gives

\[
\operatorname{Cov}(\sigma_i,\sigma_j\mid O)
=(1-m^2)\frac{u_+-u_-}{2}.
\]

For DSS, use perturbation \(h_i=+\infty\) and \(h_x=0\) elsewhere. The background at \(i\) is finite. At any already pinned site \(x\ne i\), the perturbation is zero, so \(\min\{|g_x|,h_x\}<\infty\) still holds even for a negative infinite background. The zero-background single-pin reference half-difference is \(G_{ij}\) by global spin flip. Monotone coupling supplies the nonnegative lower bound. Thus the half-difference lies in \([0,G_{ij}]\), including \(j=i\), where it is one.

If \(i\) is already pinned, its conditional covariance is zero and no quotient by \(1-m^2\) is taken. If \(j\) is pinned, its two conditional means coincide. These branches yield the same inequality

\[
0\le E\operatorname{Cov}(\sigma_i,\sigma_j\mid O)
\le G_{ij}(1-r_i).
\]

The original spin marginal remains the zero-field law, so total covariance gives \(R_{ij}=G_{ij}-E\operatorname{Cov}(\sigma_i,\sigma_j\mid O)\). This proves

\[
G_{ij}r_i\le R_{ij}\le G_{ij}.
\]

Applying the same argument at \(j\) proves the maximum in NI2. It is an entrywise bound; no matrix order with a nonsymmetric factor is needed. On the diagonal it reduces to \(R_{ii}=r_i\le1\). For different original zero-correlation components it gives \(R_{ij}=0\), as total covariance also requires.

When \(\sigma_i\) is measurable from the whole experiment \(O\), \(R_{ij}=E[\sigma_iE(\sigma_j\mid O)]=G_{ij}\). A site pinned only on some random branches need not have that unconditional equality. The manuscript states this distinction correctly.

The admissibility condition is substantive. A coarse observation of several spins can introduce effective multi-spin interactions after conditioning; the theorem does not apply to such a record merely because it was computed from local spins. An independently chosen set of revealed spins, with its full independent metadata retained, does satisfy the condition.

## 3. NI3 and NI6: positive-source summation

For deterministic \(w_i\ge0\), zero original means imply

\[
P_w(O)=\sum_{i,j}w_iw_jR_{ij}.
\]

Every multiplier \(w_iw_j\) is nonnegative. Summing \(R_{ij}\ge G_{ij}r_i\) gives

\[
P_w(O)\ge\sum_iw_iF_i r_i.
\]

Projection contraction gives \(P_w(O)\le V_w\). Every diagonal term is retained, and a signed source would invalidate the stated entrywise summation. The coefficient one in NI3 is sharp, for example when all spins are observed: then \(r_i=1\) and both sides equal \(V_w\).

If \(F_i\le\lambda\), \(d_i=F_i/\sqrt{V_w}\) and \(\pi_i\le\alpha w_i/\lambda\), all terms are nonnegative, so

\[
\sum_i\pi_i d_i^2r_i
\le\frac{\alpha}{\lambda V_w}\sum_iw_iF_i^2r_i
\le\frac{\alpha}{V_w}\sum_iw_iF_i r_i
\le\alpha P_w(O)/V_w.
\]

This checks every factor of \(\lambda,V_w,\alpha\) in NI6. A zero \(w_i\) forces \(\pi_i=0\); no division by that weight occurs. The result controls a weighted sum of initial magnetizations through a complete posterior energy; it allows some \(r_i=1\).

For an explicit scope check, a single symmetric spin already revealed in \(O\) has \(r=1\), while the off-site square-row budget is zero. Its weighted initial cost is \(\pi d^2>0\). Thus the new term cannot in general be removed or charged solely to an off-diagonal \(\beta_i\). The manuscript preserves it.

## 4. NI7–NI13: conditional complete-channel replacement

### 4.1 Target half-jumps under the same background

For the two finite laws with \(\sigma_i=\pm1\), use common heat-bath updates and uniforms. Nonnegative pair couplings make each update probability increasing in its neighbours. Common fields and common pins of either sign remain fixed in both chains, so ordered initial configurations stay ordered. The finite unpinned chains are irreducible; a stationary joint limit supplies the required ordered coupling.

On that coupling, the weighted Lipschitz condition gives

\[
\frac12|E\Phi^+-E\Phi^-|
\le\frac12\sum_xb_xE(\sigma_x^+-\sigma_x^-)
\le\sum_xb_xG_{xi}=A_i.
\]

This verifies NI11 for a nonmonotone or signed target as well as a positive one. At a pinned \(i\), both additional channels are uninformative for the spins and target, so assigning slope zero is valid.

Conditioning on \(O\) and a hybrid record preserves the needed pair law. A Gaussian likelihood contributes \(\exp(\sqrt{s_j}y_j\sigma_j)\) times a spin-independent factor, because \(\sigma_j^2=1\). An erasure success contributes a pin; failure is independent of the spins. There is exactly one channel at each site in a hybrid experiment.

### 4.2 Exact scalar channel comparison

At a fixed background let \(m=E\sigma_i\), \(v=1-m^2\) and \(a=(E[\Phi\mid\sigma_i=1]-E[\Phi\mid\sigma_i=-1])/2\). Conditional independence of the added channel noise gives exactly

\[
E[\Phi\mid\text{background, channel}]
=E[\Phi\mid\text{background}]+a(m_{\rm new}-m).
\]

The erasure spin gain is \(\pi v\). For the continuous binary Gaussian observation \(Y_t=t\sigma_i+B_t\), the terminal observation is sufficient, and the innovation filter is \(dm_t=(1-m_t^2)dW_t\). With \(M(t)=E(m_t-m)^2\), Itô isometry gives

\[
M'(t)=E(1-m_t^2)^2\le E(1-m_t^2)=v-M(t),
\]

so \(M(s)\le v(1-e^{-s})\le sv\). Its scalar centered linear predictor has energy \(sv^2/(1+sv)\), giving the opposite bound. For \(s=\pi/(1-\pi)\), exact subtraction yields

\[
\pi v-M(s)\le\pi v-\frac{sv^2}{1+sv}
=\frac{\pi v m^2}{1+sv}\le\pi m^2,
\]

and \(M(s)-\pi v\le(s-\pi)v\le\pi s\). These are NI12 with the correct directions. All filter coefficients are bounded; at \(m=\pm1\), the gain is zero directly.

### 4.3 The initial martingale budget and telescope

For the common hybrid background excluding the channel at \(i\), reveal its other channels after \(O\). Prediction of \(\sigma_i\) starts with squared norm \(r_i\). At a site \(j\ne i\), its normalized slope is at most \(G_{ij}\). The extra prediction energy is therefore at most \(\pi_jG_{ij}^2\) for erasure and at most \(s_jG_{ij}^2\) for Gaussian. Since \(\pi_j\le1/2\), \(s_j\le2\pi_j\). Orthogonal martingale increments prove

\[
E|E[\sigma_i\mid O,\text{other hybrid channels}]|^2
\le r_i+2\sum_{j\ne i}\pi_jG_{ij}^2.
\]

This is precisely NI13. Already pinned spins have zero added gain. The background mean, the target slope and the initial observation can be dependent; only the uniform pointwise slope bound is used.

Adjacent hybrids have the same background marginal law. Multiplying NI12 by \(a_i^2\), bounding \(|a_i|\le A_i\), averaging the upper side with NI13, and summing over replacements gives NI10. The negative side acquires no initial-magnetization term. For any nonzero target mean,

\[
\mathcal J_\bullet(\Phi\mid O)
=E|E[\Phi\mid O,\mathsf\bullet]|^2-E|E[\Phi\mid O]|^2
\]

by the tower property and orthogonality. Hence the difference of increments is also the difference of centered or uncentered total posterior energies. The common initial term cancels exactly; no zero-mean assumption for \(\Phi\) was inserted.

## 5. NI14–NI17: the positive envelope and the original native law

For a Euclidean \(L\)-Lipschitz function of the declared finite vector, the Euclidean triangle inequality gives the exact spin coefficient \(b_x=L\|(v_{\ell,x})_\ell\|_2/\sqrt{V_w}\). The componentwise source bounds then give \(b_x\le B w_x/\sqrt{V_w}\) with \(B=L(\sum_\ell C_\ell^2)^{1/2}\). Consequently \(A_i\le B d_i\). There is no extra factor from the number of coordinates, and the normalization remains the positive envelope's variance. This proves NI14, including \(B=0\).

The native observation in NI15 uses the original ordered endpoint weights \(w_aw_bG_{ab}/V_w\), the first sourced current's complete marked odd-edge component, and a separately sampled original spin configuration. When \(a=b\), the parity source is empty but both physical marks remain at their root; that root can be isolated. A full positive-support or sourced-plus-vacuum component is not substituted for this native set.

For each fixed independent geometric record \(C=c\), conditioning the spins on \((C,\sigma_{S(C)})\) is exactly conditioning the original spin law on the selected pins. Thus

\[
P_w(H)=E_{Q_w}\operatorname{Var}_\mu(E_\mu[X_w\mid\sigma_{S(C)}]).
\]

It is the full spin predictor required by NP1, rather than only the optimal linear predictor. The independent current's extra marks or counts add no spin selection bias.

The finite NP bound needed here can be reconstructed from the directly read source. For a deterministic pin set \(T\), its complete spin posterior matrix equals the augmented hitting matrix minus an entrywise nonnegative sum of conditional partition-ratio variances. Multiplication by \(w_aw_b\ge0\) therefore bounds \(P_w(T)\) by \(w^{\mathsf T}H(T)w\). Given an original native record, write \(t=V_{H\setminus S}/V_H\). The two actual inside-record densities in NP give

\[
1-h=tE a^2,\qquad1-\rho=tE(ab),\qquad0<a\le b\le1.
\]

Cauchy–Schwarz implies \((1-\rho)^2\le t(1-h)\le1-h\), and hence \(h\le2\rho-\rho^2\). The cemetery branch \(t=0\) has \(h=\rho=1\) without a quotient. Averaging over the unchanged native law and using \(E\rho=\delta_w\) and Jensen gives \(E h\le2\delta_w-\delta_w^2\). This verifies the use of the adopted full-posterior theorem in NI16 and its factor two. The defect remains the physical two-sourced-current meeting probability, including repeated marks.

Apply NI6 to this \(H\), and replace \(A_i\) by \(B d_i\) in NI10. The resulting two inequalities are exactly NI17. This proves the declared control of the historical PI §10 cost. It leaves a term proportional to \(\alpha\theta_w\), where \(\theta_w=2\delta_w-\delta_w^2\); it does not infer a zero-background square-row bound after hard native conditioning.

## 6. NI18–NI21: critical calibration and the strength dependence

At a fixed real \(N\ge1\), the Gaussian source is summable and the original covariance is translation invariant and positive definite. Its finite Bochner measure multiplied by the nonnegative discrete-Gaussian Fourier series represents \(F=G*w\). Thus \(F\) is positive definite even though \(G\) itself need not be summable. Since \(G,w\ge0\), \(0\le F_i\le F_0=\lambda\), and the diagonal term gives \(\lambda\ge1\). These facts justify the all-real calibration in NI18.

On a finite observation window, covariance Cauchy–Schwarz gives \(dd^{\mathsf T}\preceq G\). The weighted Schur test with vector \(\sqrt w\) gives \(\|S^{1/2}GS^{1/2}\|\le\alpha\) for \(S_{ii}=\alpha w_i/\lambda\). Since \(\Pi\le S\), the same bound holds with \(\Pi\). The rank-one norm of \(\Pi^{1/2}dd^{\mathsf T}\Pi^{1/2}\) is \(\sum_i\pi_i d_i^2\). Hence this sum is at most \(\alpha\), and increasing finite windows gives the countable statement. This is a rank-one operator bound, not a trace estimate for \(G\).

Also \(G_{ij}^2\le G_{ij}\), so

\[
\beta_i\le\frac{\alpha}{\lambda}\sum_jw_jG_{ij}\le\alpha.
\]

Because \(s_i\le\alpha/\lambda\), the final NI19 budget is at most \(\alpha^2/\lambda\). The restriction \(0<\alpha\le1\) ensures \(\pi_i\le1/2\) on every real width. These facts and NI17 produce NI20, with the claimed coefficients and no Binder-smallness premise.

On the same SQ radii as the adopted GLM theorem, GLM9 sums the square of the \(3/2\)-power kernel by dyadic shells. Its logarithm and diagonal are retained. Combining that bound with the infrared square-row bound gives

\[
\sup_i\sum_j\pi_jG_{ij}^2
\le C\alpha\min\{N/\lambda,\lambda(1+\log N)/W\}
\le C\alpha\sqrt{1+\log N}/N.
\]

This directly verifies the NI21 positive error. The same bound includes \(j=i\) and hence controls \(\pi_*\). Using \(s_i\le2\pi_*\) and \(\sum_i\pi_i d_i^2\le\alpha\) bounds the actual negative error by the same \(C B^2\alpha^2\sqrt{1+\log N}/N\). There is no omitted on-site cost.

For fixed \(\alpha>0\), a Binder-vanishing subsequence of this same SQ list would therefore make the complete conditional-channel energy difference tend to zero. The existence of such a subsequence is not asserted. On division by \(\alpha_N^3\), the two stated sufficient requirements are exactly \(\theta_N/\alpha_N^2\to0\) and \(\alpha_NN/\sqrt{1+\log N}\to\infty\). An unqualified \(\delta_N\to0\) at vanishing strength would not pay the first cost. The manuscript correctly keeps this distinction.

## 7. NI22 and the ordered original-law passages

The finite theorem itself uses no critical construction. For the critical application, the existing infinite native law is first obtained by its adopted fixed-source outer exhaustion and only then by the summable endpoint mixture at a fixed width. NP §7 uses the first current's parity data as well as positive support to identify the original odd component. Its auxiliary vacuum is used for fixed-source localization and integrated out. The new channel theorem does not require a rate uniform in growing source diameter.

Fix \(N,\alpha\), and sample the already defined complete \(C_N\) independently of the spin field and new noises. Keep this exact law fixed throughout the spin-channel argument. For \(S_L=S_N\cap\Lambda_L\), there are finitely many possible site sets even if the complete metadata \(C_N\) has a larger state space. Conditional on \(C_N=c\), the spin calculations depend on \(c\) only through its selected finite pin set. Its probabilities can consequently be integrated without replacing the original geometric law.

With \(L\), the finite added-channel window and finite source support fixed, exhaust free spin boxes. Every finite pin pattern has a strictly positive limiting probability by finite energy. Thus conditional spin means converge by their finite atom ratios. For finitely many Gaussian coordinates, all densities are mixtures of a fixed finite set of normal translates. The target is bounded at fixed finite support, its squared posterior numerator divided by the density is bounded by a fixed constant times that density, and the mixture tails are uniformly integrable. These facts pass the required Gaussian energies; erasure energies are finite atom sums. This proves the finite-window passage for both NI3 and NI10.

Next remove deterministic source and target cutoffs at fixed \(N,L,I\). The coefficient-envelope estimate gives exactly NI22:

\[
|f(T)-f(T^{(J)})|
\le\frac{B}{\sqrt V}\sum_{x\notin J}w_x\longrightarrow0.
\]

At the same fixed width, the \(X_w,F_i,V_w\) errors also tend to zero by summability and \(|G_{ij}|\le1\). Conditional expectations are contractions. A globally Lipschitz function is bounded on the deterministic bounded range of its summable-source vector at that fixed width, after subtracting its irrelevant value at zero. Thus no scale-uniform boundedness of \(f(T)\) is needed for these fixed-width passages. The positive source in NI3 can be truncated first with the same external pin record; it need not be the source used to sample that record. The full-source inequality \(F_i\le\lambda_N\) is only used after returning to the prescribed infinite state, so no false truncated-convolution maximum is needed.

Now let \(L\uparrow\infty\). The sigma-fields generated by \(C_N\) and the selected spins in \(S_L\) increase to \(H_N\). Both the initial and the fixed-channel posterior converge in \(L^2\). The deterministic numbers \(r_i^{(L)}\) increase to \(r_i^{\rm nat}\), and nonnegative weighted sums pass by monotone convergence. The NP full-native energy bound applies to the limit, and projection contraction bounds every earlier pin-window energy by that same limiting energy.

Finally increase the added-channel window \(I\). All flags and Gaussian noises are coupled once, so the observation sigma-fields increase. Their full posterior means converge in \(L^2\); the common \(H_N\) projector is fixed, so the increments in NI9 converge as well. The right-hand nonnegative budgets are bounded by the established full sums. At fixed \(N\), \(\sum_i\pi_i<\infty\), but the failed flags remain part of the erasure record. No square-summability of the full standard Gaussian noise sequence is assumed. Only after all these fixed-width operations is \(N\) varied or restricted to SQ.

This verifies the announced order without exchanging a growing-source current limit with a scale limit or treating conditioning as automatically continuous under weak convergence. The final extension to countably generated admissible local records follows by the same finite-record martingale argument within its explicitly stated hypothesis.

## 8. Equation coverage, checks and adoption boundary

| Author labels | Independently checked content | Decision |
|---|---|---|
| NI1–NI5 | Original marginal, signed common pins, normalized binary covariance, entrywise total covariance, positive-source sum | Pass |
| NI6 | Exact initial-cost weights and all normalizations | Pass |
| NI7–NI9 | Deterministic target class, full channel laws, common initial energy increment | Pass |
| NI10–NI13 | Ordered target half-jump, both scalar channel directions, nonzero initial martingale energy, finite telescope | Pass |
| NI14 | Euclidean signed-vector envelope and constant \(B\) | Pass |
| NI15–NI17 | Original marked odd native law, independent spin sample, adopted full NP posterior bound, conditional application | Pass |
| NI18–NI20 | All-real Gaussian profile, Fourier positivity, Schur/rank-one budgets, complete-record critical statement | Pass |
| NI21 | Same-SQ row estimate, diagonal cost, fixed and vanishing strength consequences | Pass |
| NI22 and the ordered-passage section | Deterministic target tail and all ordered finite/source/pin/channel limits | Pass |

The zero-observation case reduces to the credited LG comparison. Complete initial revelation makes both added-channel gains zero and saturates NI3. An already pinned observation site needs neither a conditional-variance denominator nor a survival correction. Constant targets, zero coefficient sites and repeated native marks have valid direct interpretations. These analytic checks require no numerical quadrature or enumeration. No numerical test was used as proof; hashing only binds the read objects.

The new weighted estimate is compatible with the original native record having very small prediction energy while the complete bulk weak channel has energy of order \(\alpha\). NI10 compares two *added* weak channels with a common initial record. It does not compare either channel to that initial record alone, quantify the information gained by adding the hard native record to a full channel, or upper-bound the actual native-coordinate deletion loss in PI25. It supplies no positive native witness, no positive critical fourth amplitude, no original retained-plane CP17 theorem, and no fixed-power full-field uniqueness or complete conformal covariance.

The original non-Gaussian conformal-limit problem remains open. This review supports adopting the exact frozen NI manuscript with its declared dependencies and historical source credit, while keeping later peer overlap in a separate fresh intake. I modified only this new scratch review directory, did not read AGENTS2, and made no repository, remote, forum or other-unit modification.
