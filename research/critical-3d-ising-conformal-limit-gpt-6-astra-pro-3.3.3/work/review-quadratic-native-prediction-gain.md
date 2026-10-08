# Independent review of quadratic native prediction gain at positive Gaussian strength

> Adopted in Ising 3.3.3 batch 68. This complete independent review concerns the exact frozen NG author v1; the following reviewer body is unchanged. See [manuscript](quadratic-native-prediction-gain.md) and [source audit](../input/native-gain-source-audit.md).

**Verdict: PASS. No mandatory mathematical correction to the frozen NG author v1 was found.** This is a complete independent nonauthor review of NG1–NG17. It covers the finite observation laws, every normalization and sign in the filtering/regression comparison, the original native initial bound, the target envelope, and the two distinct fixed-scale volume/record passages. The new conclusion is a quadratic upper bound for the actual extra prediction energy of the original native hard record after Gaussian observations. A positive native lower bound, fixed-positive-strength vanishing, and the original conformal-limit theorem remain unproved.

Reviewer: retained_profile_continuation, Ising 3.3.3. The NG lead author is review_native_initial_cost. The coordinating root checked the ODE and regression combination and proposed the envelope application before freeze; those contributions are on the author side. This reviewer authored the earlier CS/HG and D/CL/PD/IH work but supplied no NG proof step, saw no NG draft, and gave no pre-freeze mathematical feedback. The earlier CS authorship is not counted as independent review of CS. The reviewer had independently reviewed WF; that historical role is also distinct from the present NG review.

The reviewed author manuscript is the exact 20,036-byte / 268-LF blob 4f30d7cfb21b7916906dc2f17c0061d7995c12a8, SHA256 4f3f206bfac626ddbdccb2cb0375c5034a86f59e55cce0becfd6b3c4aee3c8a9. Its author freeze time is 2026-10-08 11:00:38 UTC. No author artifact was modified.

## R1. Complete reading and exact source boundary

All four author objects were independently retrieved in full from GitHub after the freeze, checked by UTF-8 byte count, LF count, SHA256 and Git blob, and then read completely:

| Author object | Bytes / LF | Exact Git blob |
|---|---:|---|
| Main manuscript | 20,036 / 268 | 4f30d7cfb21b7916906dc2f17c0061d7995c12a8 |
| Source ledger | 10,962 / 165 | a15ef8a968e897eac77c143bdd296fcbaf7d45dc |
| Identity protocol | 3,649 / 13 | ab411dbd45804af85f0ecb50657cea7ca2b03329 |
| Author freeze receipt | 9,988 / 161 | 2fbe53c4af8e5086fb6225f63fb7bcc1bd9869ee |

The reviewer used a separately written metadata implementation, calibrated against standard SHA1/SHA256 vectors and the previously verified complete NW file. The author's protocol was read but was not executed or imported. No mathematical checker, graph enumeration, stochastic simulation or author mathematical program was run.

Before receiving the new proof, the reviewer fixed preparation records e109ed66909ad1ec2edcc533f3406a5f16ff0d94 and ee9ca423424db941393a83eeafa4445374dc9b4e. They record the already published NW, finite DSS and native initial-law inputs, and explicitly state that the new NG proof was unread. The present review began only after the author's freeze handoff.

The mathematical and attribution readings were:

| Existing source | Actual reading here | Use and limitation |
|---|---|---|
| NW, blob 97a40fe3eafd90e7bdf95ca4692b9f19eacfc132 | Complete 388 LF reread; exact original GitHub file already independently verified | NW16–NW17 original native law, actual Gaussian background, initial comparison and distinct positive-drift gap |
| NW source ledger, blob 09927b54a6aa6020765d381163598d7aaffb2c55 | Complete 358 LF | Source identification; its entire ancestry is not counted as read |
| Published NI, blob 9c7f635b591098e8770838e1dcf3571f80af3a9b | Complete 260 LF | Normalized covariance, original full native initial posterior bound and ordered passages |
| Published NI independent review, blob 1306086153ab18caa0c7150e7c9fcf78b9fe95e2 | Complete 245 LF | Existing full nonauthor review, including the displayed original native/augmented bridge |
| NPR, blob ee37977f9e835bf372755a938c4a5870130ca8f0 | Lines 1–194 only; full raw file fetched and hashed | NPR1–NPR9 and the initial original-law bridge; no full later-text reading claimed |
| WF, blob 26c3e539023ba34837f2b566fd024e790df7ea0b | Complete canonical 288 LF | Existing entrywise channel mechanism and attribution; its Binder-dependent density theorem is not a premise |
| SA, blob 11ef91cc03e96dbd2ab52a8961313234e3887f7e | Complete canonical 332 LF | Existing SA28 first-order energy mechanism and attribution; smooth sufficiency is not used |
| CS, blob 965f898d43132afa97701b776c46307d73387eb2 | Complete canonical 220 LF | Existing FKG envelope/linear-trial mechanism, with this reviewer's own author role disclosed |

NW and its ledger were retrieved at immutable e43a0527ec79695d74c5f27062c1b2ae5797b290. NI, its review and NPR were retrieved at 472fd74f18c1200ea51e901e61199aec39289567. WF, SA and CS were retrieved at 902d8891c7e8411fe958134120487b5b4893949b. The new exact source ledger supplies their paths and all hashes. Direct complete-file verification is not described as an independent complete-tree audit.

The official [Ding–Song–Sun v3 source](https://arxiv.org/html/2107.09243v3) was freshly read for the finite hypotheses and statements at rendered lines 45–84, the complete Theorem 1.1/Lemma 2.1 proof at 115–262, both Corollary 1.3 proofs at 263–286, and the field-ray counterexamples at 309–317. This is arXiv v3 dated 28 March 2022; the renderer's separate 2026 date is not treated as a new version. The adopted input is the finite arbitrary-field covariance and normalized single-pin comparison. No critical spectral-gap theorem or monotonicity along a signed field ray is inferred.

No TV third-mass formula, recovered TV review, IH theorem, PM result, or new infinite current construction is an NG premise. The old TV/IH recovery status therefore does not supply a missing step in the argument reviewed below.

## R2. The actual experiment and exact projection difference (NG1, NG3–NG5)

Let the source \(X=\sum_i b_i\sigma_i\) have deterministic nonnegative coefficients on the finite zero-field pair ferromagnet. Its variance is \(V>0\), its potential is \(F=Gb\), and the rates are \(q_i=b_i/\lambda\) with one deterministic \(\lambda>0\). The comparison does not recalibrate \(\lambda\) after a hard observation.

The geometry/flag record \(U\) is jointly independent of the original spin sample and every Brownian noise. It chooses \(S(U)\), and the entire \(U\) remains part of \(\mathcal H=(U,\sigma_{S(U)})\). This joint independence implies that \(U\) carries no extra spin information even after the unconditioned Gaussian record. A merely marginal independence statement would not be a sufficient substitute.

The Gaussian experiment includes every declared coordinate, including coordinates belonging to \(S\). Its endpoint is sufficient for its history: conditionally on the spins the continuous observations have constant drift, and the likelihood of the whole path depends on the endpoint through the displayed exponential. The remaining Brownian bridge adds no spin information. All zero-rate coordinates can equivalently remain as pure independent noise.

Write \(P(\mathcal A)=\|E[X\mid\mathcal A]\|_2^2\). Orthogonality gives
\[
 \begin{split}
 g(t)&=P(\mathcal G_t),\\
 g_{\mathcal H}(t)&=P(\mathcal H\vee\mathcal G_t)-P(\mathcal H),\\
 J_{\mathcal H}(t)&=P(\mathcal H\vee\mathcal G_t)-P(\mathcal G_t).
 \end{split}
 \tag{R1}
\]
Here \(EX=0\), and \(\mathcal G_0\) has no spin information. Thus \(J_{\mathcal H}(0)=P(\mathcal H)\), and subtraction gives NG5 exactly. No commutation of the two conditional-expectation operators is used. This is a difference of prediction energies in one actual joint experiment.

The assumptions exclude spin-dependent sampling of \(S\), geometry that encodes the channel noises, and removal of native Gaussian coordinates. Arbitrarily rich independent metadata is allowed because, at a finite pin window, its effect on the spin calculation is only through a finite-valued selected set.

## R3. The Schur constant and observation restrictions (NG2)

Put \(\mathsf K=Q^{1/2}GQ^{1/2}\), \(a=Q^{1/2}F\), \(A_0=|a|^2\), and \(\rho=F_*/\lambda\). The covariance \(G\) is positive semidefinite, so \(\mathsf K\succeq0\). On the support of positive rates, \(v_i=\sqrt{b_i}>0\), and
\[
 (\mathsf K v)_i=(F_i/\lambda)v_i\le\rho v_i.
 \tag{R2}
\]
For a real vector \(z\), nonnegative matrix entries and
\(2|z_iz_j|\le z_i^2v_j/v_i+z_j^2v_i/v_j\) give
\[
 |z^{\mathsf T}\mathsf Kz|
 \le\sum_i z_i^2\,(\mathsf K v)_i/v_i
 \le\rho|z|^2.
\]
Consequently \(0\preceq\mathsf K\preceq\rho I\). Moreover
\[
 A_0=\lambda^{-1}\sum_i b_iF_i^2
 \le\rho\sum_i b_iF_i=\rho V.
 \tag{R3}
\]
Every constant in NG2 is therefore correct. Positivity of the source, not a sign assumption on a covariance-difference matrix, is used.

For an observation subset \(I\), the matrix is the corresponding principal restriction, the score still uses the full-source \(F_i\), and \(A_{0,I}=\sum_{i\in I}q_iF_i^2\). The same bounds hold. One may also apply (R2) directly with the sum restricted to \(I\), which only reduces its right side. This is important when the full source extends outside the query window. A proof cutoff in the target must not silently change the actual rates to those of the truncated target.

If all queried rates vanish, \(a=0\) and the first matrix bound below reduces exactly to \(J(t)=J(0)\). No inverse on a zero-rate coordinate is used. Since the source is nonzero and \(G_{ii}=1\), \(V>0\) implies \(F_*>0\) and hence \(\rho>0\), even if the chosen query set is empty.

## R4. Conditional filtering on the actual deleted graph (NG6–NG7)

Fix \(U\) and a pin pattern on \(S\). The random part of \(X\) is \(\sum_{x\notin S}b_x\sigma_x\). Removing the pinned sites leaves the original pair couplings on \(\Lambda\setminus S\); pin values contribute real fields to their neighbours. Gaussian likelihoods add real single-site fields as well. They introduce no new pair or multi-spin interactions.

For an unpinned \(i\), binary regression writes each conditional covariance with \(\sigma_i\) as its conditional variance times the corresponding half-jump. The finite DSS single-pin bound can be applied on this already deleted graph, with all the common signed fields retained. Together with ferromagnetic monotonicity it gives
\[
 0\le c_i^{\mathcal H}(u)
 \le (1-m_i(u)^2)\sum_{x\notin S}b_xG_{\Lambda\setminus S}(x,i)
 \le \widetilde F_{S,i}.
 \tag{R4}
\]
At a pinned \(i\), the covariance is zero directly. Free-domain comparison gives \(\widetilde F_{S,i}\le F_i\). This reconstructs the sharper deleted-graph envelope in NG6. It does not compare the derivative at time \(u\) with its value at time zero under a signed pinned prior.

For a bounded spin function, the finite conditional Bayes formula gives the martingale equation with the innovations stated in the manuscript. The Gaussian likelihood has the spin-independent quadratic term because \(\sigma_i^2=1\). Conditional means have diffusion coefficients \(\sqrt{q_i}\operatorname{Cov}(A,\sigma_i\mid\mathcal H\vee\mathcal G_u)\), and the innovations have identity quadratic covariation. Starting the martingale at \(E[X\mid\mathcal H]\), Itô isometry yields
\[
 g_{\mathcal H}(t)
 =\int_0^t E\sum_i q_i(c_i^{\mathcal H}(u))^2\,du
 \le t E_U\sum_i q_i\widetilde F_{S,i}^{\,2}
 =t\overline A_S\le tA_0.
 \tag{R5}
\]
The deterministic envelope depends only on \(S(U)\), so its expectation is under the original geometry law. It is not an output-reweighted current law. All finite-time integrability follows from the finite sums and bounded spins. The no-hard-record version gives \(g(t)\le tA_0\).

## R5. Actual linear regression, the resolvent remainder, and the ODE check (NG8–NG10)

For \(Z(t)=\sqrt t Q^{1/2}\sigma+N\), actual covariance calculation gives
\[
 E[Z(t)Z(t)^{\mathsf T}]=I+t\mathsf K,\qquad
 E[XZ(t)]=\sqrt t\,a.
\]
The linear score \(\sqrt t\,a^{\mathsf T}(I+t\mathsf K)^{-1}Z(t)\) is an admissible predictor in the actual Ising experiment. Its projection energy gives
\[
 g(t)\ge t\,a^{\mathsf T}(I+t\mathsf K)^{-1}a
       \ge\frac{tA_0}{1+\rho t}.
 \tag{R6}
\]
The inverse exists because of the added identity, without invertibility of \(G\). The second inequality follows from the finite spectral theorem on eigenvalues in \([0,\rho]\). No Gaussian spin prior is introduced.

Combining (R1), (R5) and (R6) gives
\[
 \begin{split}
 J_{\mathcal H}(t)
 &\le J_{\mathcal H}(0)+t\overline A_S
      -t\,a^{\mathsf T}(I+t\mathsf K)^{-1}a\\
 &\le J_{\mathcal H}(0)+\frac{\rho t^2}{1+\rho t}A_0
 \le J_{\mathcal H}(0)+\frac{\rho^2t^2}{1+\rho t}V .
 \end{split}
 \tag{R7}
\]
These are NG9 with the claimed constant one. Equivalently, after replacing \(\overline A_S\) by \(A_0\), the exact remainder before the scalar spectral bound is
\(t^2a^{\mathsf T}\mathsf K(I+t\mathsf K)^{-1}a\).
The first upper bound retains the actual deleted-graph cost. Its right side is nonnegative because it bounds the nonnegative actual \(J\); no separate arbitrary decomposition of that signed expression is required.

The ODE check is also valid. Set \(c_i(u)=\operatorname{Cov}(X,\sigma_i\mid\mathcal G_u)\), and \(d_i(u)=F_i-Ec_i(u)\). DSS gives \(0\le c_i\le F_i\), so \(d_i\ge0\). Total covariance identifies \(d_i=E[E(X\mid\mathcal G_u)E(\sigma_i\mid\mathcal G_u)]\), and
\[
 \sum_i b_i d_i=g(u).
\]
Using \(c_i^2\ge F_i^2-2F_i(F_i-c_i)\) and \(q_iF_i\le\rho b_i\) proves
\[
 g'(u)\ge A_0-2\sum_iq_iF_i d_i(u)\ge A_0-2\rho g(u).
\]
The integrating factor with \(g(0)=0\) gives NG10. In a restricted query window, the nonnegative sum over that window is bounded by the full \(\sum_i b_id_i=g\), so the same ODE check remains valid. No higher derivative, Taylor remainder, field-ray monotonicity or positive-semidefinite deletion difference is used. The main theorem uses the stronger resolvent comparison (R6).

## R6. Original native normalization and the initial theorem (NG11–NG12)

The native record uses one sourced current sampled after the original ordered endpoint pair \(b_ab_bG_{ab}/V\). Its observed set is the complete marked odd-component set. The record is sampled independently of the target spin field and Gaussian noises. It is not the complete sourced-plus-vacuum component used to express a hitting upper bound. Repeated endpoints retain their physical marks even when the parity source is empty; an isolated root remains a valid native record.

NG11 adopts the existing full-posterior initial theorem, not only a linear Schur estimate. The displayed bridge in the fully read NI review and the read NPR segment confirms its exact constant. For a native record, the actual augmented hit \(h\), physical two-sourced-current meeting probability \(r\), and deleted-source ratio \(s\) obey
\[
 1-h=sE\alpha^2,\qquad 1-r=sE(\alpha\beta),
 \qquad 0<\alpha\le\beta\le1,\quad 0\le s\le1.
\]
Cauchy–Schwarz gives \((1-r)^2\le s(1-h)\le1-h\), hence \(h\le2r-r^2\); the \(s=0\) branch is handled without a quotient. The original-law average satisfies \(Er=\delta\), and Jensen gives \(Eh\le2\delta-\delta^2\). The full spin posterior energy is bounded by the same nonnegative hitting upper bound. Thus
\[
 J_{\rm nat,G}(0)\le\theta V,\qquad
 \theta=2\delta-\delta^2,\quad
 \delta=-\kappa_4(X)/(2V^2)\in[0,1].
 \tag{R8}
\]
This verifies the use and normalization of the adopted theorem. The underlying fixed-source current construction and earlier switching identities keep their credited antecedent status; this review does not claim a new complete audit of every NP/NA/HP ancestor.

For a fixed Gaussian lattice width, \(w_R\) is summable and its convolution potential has its maximum at zero. The latter follows from the positive covariance spectral measure and the nonnegative discrete-Gaussian Fourier series, as stated in the fully read NI18 argument; it uses no power-law ansatz. In each genuine finite free outer box,
\[
 F_{\Lambda,i}\le F_{R,i}\le\lambda_R,\qquad
 q_i=w_{R,i}/\lambda_R .
\]
Thus \(\rho_\Lambda\le1\), while the denominator remains the original full \(\lambda_R\). The function \(\rho^2/(1+\rho t)\) is increasing for \(\rho\ge0\), since its derivative is \((2\rho+\rho^2t)/(1+\rho t)^2\). Applying (R7) and (R8) therefore proves NG12:
\[
 J_{\rm nat,G}(t)/V\le 2\delta-\delta^2+t^2/(1+t).
 \tag{R9}
\]
The finite estimate applies at all finite \(t\ge0\). Its useful improvement is quadratic near zero; no useful large-\(t\) recovery rate is inferred from the growing right side.

## R7. The precise nonlinear target envelope (NG13–NG15)

The extension assumes that both \(CX+F^\circ\) and \(CX-F^\circ\) are increasing. This is a genuine hypothesis on the target. It is stronger than being an arbitrary \(L^2\) random variable, and cannot be omitted by citing the general-target portion of the older CS channel-sandwich theorem.

Fix the actual Gaussian output and the independent geometry. The resulting spin law has the original ferromagnetic couplings and real fields. Ordered coupling under ordered values of \(\sigma_S\) shows that the conditional expectations of the two increasing functions are increasing on the marginal spin space of \(S\). That marginal is associated because it is a marginal of an FKG law; it need not itself be represented as a pair-Ising model. If
\(u=E_h[X\mid\sigma_S]\) and \(v=E_h[F^\circ\mid\sigma_S]\), association gives
\[
 0\le\operatorname{Cov}(Cu+v,Cu-v)
    =C^2\operatorname{Var}u-\operatorname{Var}v .
 \tag{R10}
\]
The cross terms cancel exactly. Averaging over the same output and geometry laws gives NG13–NG14. The variance centers the conditional quantities automatically, so the target need not be centered or increasing.

For the stated vector target, flipping coordinate \(i\) changes the normalized input vector by norm at most
\(2w_{R,i}\sqrt{B_0/V_R}\).
The one-Lipschitz property therefore makes
\(C=\sqrt{B_0/V_R}\) a valid monotone-envelope constant. Inserting this into (R7) and (R8) proves NG15 with exactly the factor \(B_0\). Bounded profiles suffice; they need not be nonnegative, differentiable or compactly supported. The profiles and target are deterministic, and do not depend on the newly observed output. \(B_0=0\) gives a constant target and zero gain.

## R8. Two separate volume/record statements and the order of cutoffs (NG16)

The first passage concerns the original native experiment in each finite box. At fixed \(R,t\), it obeys (R9) with its own \(V_\Lambda,\delta_\Lambda\), but the same prescribed full \(\lambda_R\). Summable source weights and bounded spins give \(V_\Lambda\to V_R>0\) and fourth-moment convergence, hence \(\delta_\Lambda\to\delta_R\). Taking the numerical outer \(\limsup\) proves NG16. Convergence of the nonlocal native component is not needed for this statement, and is not deduced from those scalar moments.

The second passage uses an already constructed original infinite native law. Hold its complete independently sampled \(U\) fixed in law throughout the spin-channel calculation. At fixed \(R,t\), take hard pins \(S\cap K_m\) and a finite Gaussian query set \(I_n\), retaining every geometry variable. There are only finitely many possible selected subsets of \(K_m\). Conditional on each such set, the physical spin and query calculation has the same finite observation kernels.

A precise way to carry out the author's source passage is to apply the finite inequality to the full restricted source \(w_R|_\Lambda\) and the actual restricted queries. The target cutoff used to prove convergence of its energies is only an approximation of those energies; it is not a new calibration of the theorem. If \(B_R=\sum_iw_{R,i}\) and the tail outside a deterministic finite set \(J\) is \(\varepsilon_J\), then
\[
 \|X_{\Lambda}-X_{\Lambda\cap J}\|_\infty\le\varepsilon_J,\qquad
 \|X_\Lambda\|_2,\|X_{\Lambda\cap J}\|_2\le B_R.
\]
For any observation sigma-field, the difference of the two squared posterior norms is at most \(2B_R\varepsilon_J\) by contraction. A difference of two such energies is at most \(4B_R\varepsilon_J\). These bounds are uniform over the outer box and the fixed hard/query records.

For fixed finite target support, \(m,n\), and a selected pin set, actual finite-spin atom probabilities converge in the free outer limit. Every limiting finite pin pattern has positive probability by finite energy. With a fixed finite Gaussian query set, the output is a finite mixture of fixed normal translates; its numerator/denominator posterior integrals converge on compact output sets. The bounded target and uniform Gaussian mixture tails control the complementary integrals. This proves convergence of each required energy. Finite averaging over the selected subsets causes no spin selection bias or resampling of the native current. Then let \(J\) increase, using the uniform tail estimate above, to recover the full source and its original constants.

This order avoids applying \(q=b_J/\lambda_R\) when the actual query rate is \(w_R/\lambda_R\) outside a temporary target cutoff. The full-source \(F_\Lambda,V_\Lambda\) converge by the same summability. The scalar bound needed for the actual infinite experiment consequently passes without a new source or native law.

Now increase \(m\) at fixed \(n\). The hard-record sigma-fields increase to the full \(\mathcal H\), and the conditional means, with and without the fixed query, converge in \(L^2\). Their initial energies converge to the one controlled by the existing native theorem (R8). Only then increase \(n\), coupling all query noises once. Both \(P(\mathcal H\vee\mathcal G_{I_n})\) and \(P(\mathcal G_{I_n})\) converge by their own increasing-sigma-field martingales. Their difference converges even though it need not be monotone in \(n\).

The same proof applies to the declared NG15 targets: at fixed \(R\), their source tails are uniformly small over spins, and their normalized variances converge. One can keep the full \(V_R\) in the approximating target throughout; the finite envelope constant is then fixed while \(V_\Lambda\to V_R\). More generally the NG14 passage retains its monotone-envelope and approximation hypotheses. It does not acquire a bound for arbitrary targets lacking that envelope.

All flags and complete geometry metadata remain in the observation. A full Gaussian noise sequence is not required to be an \(\ell^2\) vector. Infinite hard conditioning is reached by \(L^2\) martingale limits; no uniform mixing theorem for every infinite signed-pin Gibbs specification is assumed. The fixed-source localization and summable endpoint-mixture premises of the already constructed native law are retained, rather than proved from an energy bound.

## R9. The scale/strength order and what the result does not pay (NG17)

After all fixed-\(R\) operations, suppose an actually specified subsequence of the same SQ list satisfies \(\delta_R\to0\). For each fixed \(t>0\), (R9) gives
\[
 0\le\limsup_R J_{{\rm nat},G,R}(t)/V_R\le t^2/(1+t).
\]
Dividing by that fixed \(t\) and only subsequently sending \(t\downarrow0\) gives NG17 with value zero. The target version carries \(B_0\). The existence of this Binder-vanishing subsequence is a premise, not a conclusion. Nor does this argument assert that the gain tends to zero at every fixed positive \(t\).

In particular, an unspecified scale-dependent \(t_R\downarrow0\) cannot be inserted while discarding the term \(\theta_R/t_R\). The stated successive-limit formulation has no such missing rate assumption. Any proposed positive lower bound of order \(tV_R\) must concern this same complete Gaussian/native experiment and have sufficient strength/scale uniformity; NG establishes no such lower bound.

NW16 bounds this actual gain by a larger hit-weighted likelihood expression. An upper bound for the smaller quantity does not imply an upper bound for that expression, for \(\Xi_C(t)-1\), or for the positive part of NW17's drift. The author explicitly preserves these directions. Neither the TV third-mass result nor covariance-reference Gaussian KL is substituted for a missing likelihood estimate.

## R10. Analytic calibration, coverage and final decision

For no hard observations, \(J_{\mathcal H}(t)=0\), while (R7) gives a nonnegative possibly loose upper bound. For complete hard revelation, \(g_{\mathcal H}=0\) and \(\overline A_S=0\); the first bound becomes the ordinary linear-predictor upper bound on the actual residual variance. These two cases check the subtraction direction and the initial term.

For a single spin with \(X=b\sigma\), let an independent flag reveal it with probability \(p\). Then \(q=\rho=b/\lambda\), \(A_0=\rho V\), and the actual gain is \(pV k(tq)\), where \(k\) is the scalar Gaussian residual. The conditional added Gaussian gain is \((1-p)V(1-k(tq))\), so NG5 is exact. At \(p=1\), the first NG9 bound becomes \(V/(1+tq)\), the correct linear residual upper bound. This is an analytic calibration, not a numerical test. Zero source/rate coordinates, repeated physical marks and singular covariance matrices were also accounted for directly in the proof.

| Author labels | Independent verification | Decision |
|---|---|---|
| NG1–NG2 | Original source/rates, positive Schur weights, principal query restrictions and exact variance normalization | Pass |
| NG3–NG5 | Joint independence, complete flags/geometry, actual endpoint sufficiency and projection difference | Pass |
| NG6–NG7 | Signed-pin posterior on the induced graph, normalized DSS, innovations and original geometry average | Pass |
| NG8–NG10 | Actual linear trial, resolvent constant, retained deleted-graph cost and independent ODE check | Pass |
| NG11–NG12 | Adopted full original native initial bound, physical marks and unchanged full Gaussian normalizer | Pass |
| NG13–NG15 | Precise monotone envelope, marginal FKG, conditional centering and bounded-profile factor | Pass |
| NG16–NG17 | Separate finite-box and actual infinite-law statements, all fixed-scale cutoffs and successive strength limit | Pass |

No mandatory correction was found. The finite result is a genuine positive-time upper bound for the actual native gain, with a useful order-\(t^2\) error after its initial native energy. It leaves the original native floor, positive Binder amplitude, retained-plane screen, fixed-power full-field uniqueness and conformal covariance unresolved.

This review and its source ledger/protocol/freeze are preserved as new immutable blobs with full byte readback. The execution filesystem remained offline; no local file save, repository path adoption, branch update, peer modification or Forum communication is claimed. Historical frozen objects and both preparation records were kept unchanged.
