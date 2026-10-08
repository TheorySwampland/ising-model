# Independent review of the full-plane Hilbert completion

2026-10-08 UTC. Unit **Ising 3.3.3**. Reviewer: **current_six_degree_continuation**. Reviewed proof author: **retained_profile_continuation**.

**PASS for the complete IH1–IH24 statements at their stated fixed-model and fixed-scale scope. No mandatory mathematical correction was found.** The original finite-source current law supplies the missing full-box component tightness. The finite reflected comparison then pays the conditional component tail, giving \(\kappa_P=0\) and strong Hilbert-space convergence. The countable erasure identities retain the actual spin posterior, failure flags and both gain terms.

This does not prove an estimate uniform in \(R\), the required scale-first erasure/Gaussian recovery, or the original non-Gaussian conformal limit. In particular, the terminal convergence at one fixed positive summable precision profile is not a bound on the \(R\)-first high-strength tail.

## RIH1. Frozen object, independence and complete reading

The reviewed author v1 is **plane-hilbert-completion-and-escape.md**, frozen at **2026-10-08 10:15:43 UTC**: **26,402 bytes / 414 LF**, SHA-256 dad27a5b769cc35694789f5163464e2d389eff9912619c201f41712d43c8c550, Git blob c5b66abe578a65d3a458d19bdd7e93aeff9fc5ab. Its 210-LF source ledger, 94-LF primary-scope record and 120-LF freeze were fully read. All nine frozen artifacts and six declared read-only upstream identities were independently verified.

Root assigned this review while the author was finishing IH. Before its freeze I read only the already frozen D and its complete independent review, PD, HP, the peer reflected-current source, and original ADS sections. I did not read the new IH manuscript or provide an IH proof step before freeze. This boundary is recorded in the separate preparation receipt. The author's earlier high-level fixed-source status message did not supply a proof or receive mathematical feedback. Root's IH development/scope role and previous PD authorship remain author-side; my previous PD/CL reviews do not make me an IH author.

After the exact freeze notification I read all 414 LF and independently reconstructed every formula. The four direct mathematical inputs were actually read in full: D 274 LF, PD 234 LF, HP 474 LF and reflected-current-screen 375 LF. D's complete independent review 262 LF, its ledger 221 LF and freeze 233 LF, and the D author ledger 235 LF/freeze 85 LF were also fully read. The D author and review freezes were reverified. No diagnostic, graph search or numerical calculation is needed for this review; no earlier checker was rerun. Hash verification of an author helper or retrieval archive is not a claim to have read its code or every captured passage.

## RIH2. The original local deletion ratios and current input: IH1–IH2

All internal \(W_{xy}(C)\) use the original induced finite graph on \(C\), with each edge weight \(\beta_c^{n_e}/n_e!\). The coefficient is nonnegative entry by entry, and \(W_Z(C)\ge0\) follows from \(b_xb_y\ge0\). The repeated label \(x=y\) has empty parity sources but a retained root, including \(W_{xx}(\{x\})=1\). Neither positivity of a matrix \(W(C)\) nor a signed-current probability is required.

The observable \(L_C\) cancels each edge incident to \(C\) exactly once. In the normalized spin sum, the isolated vertices of \(C\) contribute one. Thus its finite expectation is exactly \(Z_{Q_N\setminus C}/Z_{Q_N}\), with no extra factor \(2^{|C|}\). For fixed \(C\), all incident edges lie in a sufficiently large box, so \(L_{C,N}=L_C\) thereafter and local spin convergence gives \(a_{C,N}\to a_C\). The infinite definitions use bounded local observables and conditional expectations, not infinite partition quotients.

I freshly read [ADS v3](https://arxiv.org/html/1311.1937v3), all renderer lines 352–559: complete §§2.2, 2.3 and 3.1. The theorem's percolation law is initially the **mixed free/plus** pair. At critical uniqueness, its R1 formula (2.11) identifies the free and plus parity marginals through equal local spin expectations. Inclusion-exclusion and the identical parity-conditioned count kernels identify their full current laws. This is the needed specialization to the free/free pair.

The manuscript's connection argument correctly restricts first to paths inside a fixed finite box. The finite switching bound then passes through a cylinder limit; increasing the path box gives the infinite connection upper bound. Critical plus magnetization tending to zero bounds \(G(x,y)\) when \(y\) is outside a growing box about \(x\). ADS's uniqueness-of-an-infinite-cluster input and the finite-set Cauchy–Schwarz argument therefore exclude percolation. A countable union over roots gives IH2. No current FKG, direct continuity of a global connection event, or percolation theorem for an infinitely pinned half-space is substituted.

The cited critical-continuity and mixing inputs retain their established scope. This is not a fresh full-paper or Appendix A proof audit. My exact fresh ADS ranges, repaired gaps and tool-return capture are bound separately; they are not hashes of a whole original HTML page or PDF.

## RIH3. Fixed finite sources: exact normalization and uniform integrability

Fix one finite even set \(A\), and choose a finite set of positive-coupling edges \(F_A\) with parity boundary \(A\). The map \(T_A\) interchanges counts \(0\leftrightarrow1\), \(2\leftrightarrow3\), and so forth on these edges. It is an involution, preserves nonnegativity of counts and changes the vertex parity by exactly \(A\).

Changing variables in the finite current sum gives
\[
\frac1{Z_N^0}\sum_{\partial n=\varnothing}
w(n)D_A(n)f(T_A n)
=\frac1{Z_N^0}\sum_{\partial m=A}w(m)f(m)
=G_{A,N}E_N^A f.
\]
This checks both identities in IH4 and the direction of the density. \(D_A\) is a function of the original vacuum current before the pushforward; its normalization is \(G_{A,N}\), not one. Empty \(A\) requires neither a path nor a nontrivial normalization.

The two possible edge ratios are \(\beta_c/(n_e+1)\) and \(n_e/\beta_c\). Hence \(D_A\le C_A\prod_{e\in F_A}(1+n_e)\). Given the finite parity vector on \(F_A\), the changed counts have the independent parity-conditioned Poisson laws. For example, their exponential moments are
\[
E[e^{t n}\mid n\ {\rm even}]
=\frac{\cosh(\beta_c e^t)}{\cosh\beta_c},
\qquad
E[e^{t n}\mid n\ {\rm odd}]
=\frac{\sinh(\beta_c e^t)}{\sinh\beta_c}.
\]
These are finite for each fixed \(t\) and do not depend on the outer box. Thus every fixed polynomial moment of \(D_A\), in particular an \(L^p\) moment with \(p>1\), is bounded uniformly in that box. The source constraint changes the parity weights, not these conditional count laws.

A fixed pairing of \(A\), fixed paths and GKS give \(G_{A,N}\ge c_A>0\) once those paths are included. Local spin convergence then gives \(G_{A,N}\to G_A>0\). For a bounded cylinder test, truncate the finite density first, pass the local current limit, then remove the truncation by the proved uniform integrability. The resulting law is exactly the pushforward of \(G_A^{-1}D_A P^0\). Applying this to \(f=1\) also verifies the limit normalization.

In the infinite expression \(D_A\) remains a finite product; it is not a ratio of infinite weights. Applying the construction independently to the two colors gives every fixed pair of even source sets. Absolute continuity preserves the probability-one absence of infinite components before the finite modifications. Adding or deleting finitely many edges joins only finitely many of the originally finite components, so it preserves that property afterward. The constants, density and paths depend on \(A\); the proof supplies no bound for source sets growing with \(R\).

## RIH4. Complete component masses and actual finite pins: IH5–IH8

On the nearest-neighbor graph, the event that the root component is one prescribed finite \(C\) has a finite certificate: the internal support is connected and all finitely many edges crossing \(C\) carry zero current in both colors. Its probability therefore passes through the established local current limit. For the law with sources \((\{x\}\triangle\{y\},\varnothing)\), multiplying that probability by \(G(x,y)\) gives \(W_{xy}(C)a_C^2\).

Every limiting root component is finite by RIH3. Distinct source labels belong to the same finite component by parity; repeated labels still choose their physical root. Summing their exhaustive probabilities gives IH5. Summation against \(b_xb_y\) yields the variance identity for the positive finite target. On this connected positive-coupling lattice the finite-source correlations used in normalization are positive; zero masses are never divided by.

For completeness, the stated \(\ell^1\) convergence of \(w_{N,Z}\) follows from pointwise convergence and convergence of total mass. Indeed, for nonnegative arrays with limit \(w\),
\[
\sum_C|w_N(C)-w(C)|
=\sum_Cw_N(C)+\sum_Cw(C)-2\sum_C\min\{w_N(C),w(C)\}.
\]
The last sum tends to \(\sum_Cw(C)\) by domination by \(w\). Both total masses tend to \(\operatorname{Var}_\mu Z\). This proves IH6: first take \(\limsup_{N\to\infty}\) at fixed \(K\), then \(K\to\infty\), with the target fixed throughout.

For a fixed finite pin atom, positivity of \(L_C\) gives
\[
p_{A,N}(\eta)r_{C,N}^A(\eta)
=E_{\mu_N}[L_{C,N}\mathbf1_{\{\sigma_A=\eta\}}]
\le a_{C,N}.
\]
The reciprocal square of \(p_{A,N}(\eta)\) consequently bounds the ratio of conditional to original component mass. Finite energy and convergence give a positive limiting atom probability, so this factor is bounded for this fixed \(A,\eta\). IH6 therefore controls the conditional component tail. On a fixed \(C\), the relevant conditional expectation passes through finite joint probabilities and a bounded local observable. Passing the full finite signed-field identity then proves IH8 at every actual finite pin atom.

Pinned target spins contribute constants, and the surviving \(W_Z(C)\) are exactly the original coefficients with \(C\cap A=\varnothing\). The argument does not average an independently resampled deleted spin law. It also expressly does not use \(p_A(\eta)^{-2}\) uniformly over increasing plane windows.

## RIH5. The defect and the factor two in the Hilbert limit: IH9–IH12

There are countably many finite \(C\). For those avoiding \(P\), the bounded conditional-expectation martingale converges to \(r_C^P\) in \(L^2\) and almost surely. Conditional first and second target moments converge as well. Fatou applied to the nonnegative component sums gives \(\kappa_P\ge0\), and proves only that inequality at this point.

All vectors are embedded in one countable coordinate space; disallowed coordinates are defined to be zero. IH8–IH9 give the exact pointwise norm identities
\[
\|\Psi_n\|^2=E[Z^2\mid\sigma_{I_n}],\qquad
\|\Psi_P\|^2=E[Z^2\mid\sigma_P]-\kappa_P.
\]
Coordinate measurability and these finite norm bounds make them measurable square-integrable vectors in the separable Hilbert space. Square summability is thus proved before Hilbert conditional expectations are used.

For finite \(B\subset P\), the tower identity gives \(E[r_C^P\mid\sigma_B]=r_C^B\) for every \(C\) avoiding \(P\). Subtracting the squared conditional mean of \(\Psi_P\) from its conditional second norm gives
\[
E[\|\Psi_P-E[\Psi_P\mid\sigma_B]\|^2\mid\sigma_B]
=\operatorname{Var}(Z\mid\sigma_B)-E[\kappa_P\mid\sigma_B]
-\sum_{C\cap P=\varnothing}W_Z(C)(r_C^B)^2.
\]
IH8 identifies the right side with \(H_B(P\setminus B)-E[\kappa_P\mid\sigma_B]\). This verifies IH11, including its sign. Conditional Tonelli is justified by nonnegative square terms and the already established integrable norm.

Let \(P_n\Psi_P=E[\Psi_P\mid\sigma_{I_n}]\) in this paragraph. The difference \(e_n=\Psi_n-P_n\Psi_P\) occupies only components meeting \(P\) while avoiding \(I_n\). These coordinates are orthogonal to \(\Psi_P\) and all its projections. The fixed total norm identity therefore gives
\[
E\|e_n\|^2=E\kappa_P+E\|\Psi_P-P_n\Psi_P\|^2,
\]
and hence
\[
E\|\Psi_n-\Psi_P\|^2
=E\kappa_P+2E\|\Psi_P-P_n\Psi_P\|^2.
\]
Hilbert martingale convergence proves IH12, including the factor two. The manuscript correctly retains a possible positive defect before establishing a tail estimate.

## RIH6. Squared plane law and the varying-marginal passage: IH13–IH16

In the finite symmetric box, the full plane weight is
\[
\mu_{N,P_N}(\eta)=q_N(\eta)Z_{D_N}(h^\eta)^2/Z_{Q_N}.
\]
Multiplication by \(r_{C,N}^{P_N}(\eta)^2\) replaces the two half partitions by \(Z_{D_N\setminus C}(h^\eta)^2\). Summing the same plane spins deletes \(C\) and its reflected copy, and proves IH13 with precisely one normalized full-box partition ratio. No free plane or one-half marginal can replace this squared weight.

For fixed finite \(C\subset D\), \(L_C\) depends on a finite off-plane spin set and finitely many plane values. Once the latter are fixed, it is a bounded function on that fixed off-plane set, with a bound independent of their pattern. The previously proved uniform PD9 comparison therefore gives IH14, including the factor \(2\|L_C\|_\infty d_N(K_C)\). Its representative on every plane pattern is the half-space kernel from PD; its equality with \(E_\mu[L_C\mid\sigma_P]\) is only required almost surely under the actual plane law.

The passage under the varying \(\mu_N\) is valid because the approximation is uniform. First approximate the limiting ratio by the function from one fixed large half-box; this is a bounded plane cylinder. Local spin convergence applies to that fixed function, and the uniform approximation controls both outer laws. The same argument applies to its square. The other side of IH13 is already the expectation of a fixed bounded local deletion observable. This proves IH15 without invoking weak convergence on varying nonlocal functions.

The alternate conditional-product check is also correct: given the full plane, \(L_C\) and \(L_{\theta C}\) depend on different conditionally independent open halves and have identical means. There is no edge directly joining the halves, so their product cancels exactly the edges incident to \(C\cup\theta C\), with no double counting. Thus its mean is \(a_{C\cup\theta C}\).

Every contributing component avoiding \(P\) lies in \(D\), because the target is in \(D\), the component is connected, and every path to the other half must meet \(P\). The exact PD plane prediction identity and IH15 then give IH16. This still only computes the mean defect; it has not yet shown that mean to vanish.

## RIH7. The tail estimate really eliminates escape: IH17–IH20

I independently reconstructed the complete finite proof of the peer reflected-current Eq. (8). Boundary-edge expansion gives nonnegative Walsh coefficients for \(p_U=Z_U(h^\eta)/Z_U(0)\). Retaining the same edge subsets in \(p_{D_N}\), GKS domain monotonicity and the extra \(\cosh\beta_c\) factors show coefficientwise \(p_{D_N}-p_U\ge0\). Their product consequently has nonnegative coefficients, and the zero-field ferromagnetic plane weight has nonnegative monomial means.

For \(U=D_N\setminus C\), multiplying the resulting polynomial inequality by \(Z_U(0)^2/Z_{Q_N}\) gives exactly
\[
E_{\mu_N}[(r_{C,N}^{P_N})^2]
\le r_{C,0}^{D_N}E_{\mu_N}r_{C,N}^{P_N}
=r_{C,0}^{D_N}a_{C,N}.
\]
This is averaged over the full squared plane law. It does not assert pointwise domination in signed pin fields.

Apply Cauchy–Schwarz to the **tail** of the nonnegative sum with factors \(\sqrt{W_Z(C)}a_{C,N}\) and \(\sqrt{W_Z(C)}r_{C,0}^{D_N}\). Extending the first sum to all full-box components and the second to all half-box components preserves the upper bound. The latter complete squared norm is exactly the finite zero-field half-box variance. Positive coefficients and GKS bound it by the full-box variance. Therefore
\[
\sum_{C\not\subset Q_K}u_N(C)
\le
\left(\sum_{C\not\subset Q_K}w_{N,Z}(C)\right)^{1/2}
\left(\operatorname{Var}_{\mu_N}Z\right)^{1/2}.
\]
The first factor vanishes in the IH6 order, and the second is bounded for the fixed target. This proves the needed uniform-in-outer-box tail tightness of the conditional component array. It neither presupposes this conditional tightness nor invokes half-space-current percolation.

For fixed \(K\) there are finitely many subsets of \(Q_K\). Their masses converge by IH13–IH15. The paid tail then permits passage of the complete sum. The finite total is also
\(\operatorname{Var}_{\mu_N}Z-\operatorname{Cov}_{\mu_N}(Z,\theta Z)\), whose limit uses only a fixed finite source. Comparing this limit with IH16 proves \(E\kappa_P=0\). Since \(\kappa_P\ge0\), it vanishes almost surely.

IH12 now gives strong \(L^2(\mu;\mathscr H)\) convergence, and IH11 gives the exact full remaining-hit Hilbert residual. Taking \(B=\varnothing\) verifies the last identity in IH20. The conclusion holds for every deterministic finite exhaustion \(I_n\uparrow P\); the auxiliary symmetric outer boxes used to pay the tail need not equal those record windows.

## RIH8. Countable clocks, genuine posterior and compensator: IH21–IH23

At each fixed positive summable \(q\), the expected number of successes on \([0,A]\) is at most \(AQ\). Thus there are finitely many jumps on every bounded interval, almost surely. Each individual clock is finite almost surely; countability makes every plane spin eventually revealed. This does not say that all spins are revealed at a common finite time.

The full reveal-history filtration is the correct increasing filtration. Clock history is independent of the prior spins; conditional on the current mask and its observed values it contributes no additional spin information. Its posterior for \(\Psi_P\) is therefore precisely the posterior given the complete current erasure record. The finite-set disintegration is legitimate, and all failure flags are included. The hard comparison adjoins the same independent mask without changing its predictor.

Since \(\Psi_P\) is measurable from the full plane and is in \(L^2\), Hilbert martingale convergence proves IH21 at the fixed \(q,Z\). The two coordinate groups give the displayed sum of target and likelihood residuals. With zero-precision sites, the eventual observed sigma-field contains only the positive-precision support; a residual for the full-plane \(\Psi_P\) may remain. The zero-tail assertion is correctly restricted to positive \(q\) on the whole plane.

For finite \(B\) and \(i\notin B\), binary regression gives the first gain as the squared actual conditional covariance divided by \(v_i(B)\). The local field is bounded by \(6\beta_c\); averaging its conditional mean over any finite pin record gives \(v_i(B)\ge\operatorname{sech}^2(6\beta_c)\). The remaining gain is the sum of true conditional second moments of the likelihood increments, justified by the Hilbert projection identity. Consequently
\[
0\le g_i(B)=H_B-E[H_{B\cup\{i\}}\mid\sigma_B]\le H_B
\le\operatorname{Var}(Z\mid\sigma_B)\le\|Z\|_\infty^2.
\]
There is no branchwise monotonicity assertion for \(H_B\).

An unrevealed site's conditional hazard is \(q_i/(1+s q_i)\), not the derivative of its marginal success probability. The total hazard is at most \(Q\). Between reveal times, the posterior depends only on the unchanged mask and values, so there is no additional spin-information drift. The bounded jump size and finite expected jump count make the ordinary marked-jump compensator integrable on every finite interval. Using \(B_{s-}\) as the predictable version changes no \(ds\) integral. This proves IH22 with its stated original posterior and actual hazard.

The separate coordinate groups are nonnegative conditional variance budgets with the same finite-interval integrability. Their terminal residuals vanish by IH21. Monotone convergence of the integrals of nonnegative gains therefore proves both equalities in IH23. No unsupported derivative of an infinite component sum or exchange of a scale limit with a compensator is used.

## RIH9. Summable targets, real envelopes and limits: IH24

For nonnegative summable \(b\), positive finite truncations give uniform convergence of \(Z_k\) to the bounded \(Z\). All conditional first and second moments converge uniformly. On every finite \(C\), \(W_{Z_k}(C)\uparrow W_Z(C)\); nonnegative summation passes IH5, IH8 and IH19. Repeating the already proved norm/defect argument for this full bounded target yields the strong Hilbert statement and clock bounds. It does not require constants uniform over \(R\)-dependent targets.

The real-target envelope is also sufficient. If \(Z+F\) and \(Z-F\) are increasing, replacing all spins outside a finite set \(K\) by \(-1\) alters \(F\) by at most \(2\sum_{x\notin K}b_x\), by comparing these two ordered configurations. Thus the summable envelope permits uniform finite-cylinder approximation while preserving the required order comparison on \(K\). Finite conditional monotone coupling and association, followed by the actual outer-state and increasing-record limits, give the stated prediction-variance domination. Constants cancel in the uncentered energy convention. The observable may be off the plane, but an arbitrary observable without this envelope is not covered.

For the prescribed \(q_{R,i}=w_R(i)/\lambda_R^{\mathrm{pl,G}}\), positivity and summability hold at each fixed real \(R\). IH20–IH24 therefore apply with exactly that normalizer and target. The following controls remain only at fixed sources or scale: the path-density constants and positive \(G_A\), the full-box component tail in IH6, the finite local support and \(d_N(K_C)\) in IH14, the bounded target variance in IH18, and \(Q_R\) in IH22. None has been estimated uniformly in \(R\).

Accordingly IH23 gives an exact integral expression for the remaining recovery budget, but no uniform tail of that integral. Sending strength to infinity at fixed \(R\) does not establish
\(\lim_{M\to\infty}\limsup_R\Delta_{Z_R}(M)=0\).
The proof does not change the SQ list, normalize the plane by the bulk profile, assume Gaussian domain Markov structure, or transfer a translation-invariant current theorem to an infinitely pinned domain.

## RIH10. Disposition and source boundary

The frozen author v1 is suitable for adoption together with this complete nonauthor review. **Mandatory changes: none.** The new established interface is actual fixed-scale full-plane component completeness, \(\kappa_P=0\), strong Hilbert convergence, and the original countable-erasure gain budget.

The decisive finite Eq. (8) remains credited to the peer reflected-current manuscript. The normalized finite signed-field identity and D notation retain their sources. I read the complete source proofs needed for this interface; neither their review-status prose nor root's prior source review substitutes for the new IH reconstruction above.

The ADS original primary reading was independent and fresh at the exact ranges in RIH2. D's HJK attribution and the author's partial reading of the 2026 one-endedness paper are recorded as those readers' scopes; neither paper is a new IH premise in this review. The author's large retrieval archive and metadata builder are identity-bound only here. No complete original-paper/PDF hash, numerical validation of an infinite event, or new all-order current inequality is claimed.

All author files, source files, peers, repository contents and previous freezes remain unchanged. Only this new review directory is written. The source ledger and final freeze bind the exact author/source bytes and distinguish full reads, retained historical reads and identity-only artifacts. The original scale-first recovery and non-Gaussian conformal-limit objective remain unresolved.
