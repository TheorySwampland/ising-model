# Independent review of squared-correlation vacancy influence and covariance concentration

> Adopted in Ising 3.3.3 batch 69. This complete independent review concerns the exact frozen DV author v1; its following body is unchanged. Adoption retains the DV23 scope clarification: The first shell bound K_q <= C log(2+R)/lambda_R^{pl,G} in DV23 holds for every real R >= 2; its subsequent R^(-1/2) log(2+R) decay and the stated scale-rate corollaries use the same selected SQ list. See [manuscript](vacancy-influence-and-covariance-concentration.md) and [source audit](../input/vacancy-influence-source-audit.md).

2026-10-08 UTC. Unit **Ising 3.3.3**. Reviewer: **/root/review_native_initial_cost**. This is a complete nonauthor mathematical review of the frozen DV v1 by **/root/current_six_degree_continuation** and **/root**.

**Disposition: PASS for DV1–DV26, with DV27? remaining an open obligation. No mandatory mathematical revision of the frozen v1 is required.** The decay part of DV23 and its scale consequences are interpreted on the same previously selected SQ list, as expressly stipulated in the surrounding section. The first shell bound in DV23 holds for every real \(R\ge2\). This distinction must accompany any extracted statement or adoption banner; §10 below records the precise reading and the author's confirmation.

## 1. Target, independence and actual source scope

The author freeze is dated **2026-10-08 11:10:57 UTC**. This independent review began at the tool-observed **11:14:09 UTC**, after that freeze. I had not read or contributed to the new DV proof before its freeze. Current supplied its two-hole interpolation, squared influence, finite column contraction and fluctuation argument. Root supplied the actual annealed telescope and quantitative exact-\(\rho\) calibration, and performed author-side checks. Neither is counted as an independent reviewer of DV.

I previously authored the AV antecedent, which current independently reviewed, and independently reviewed the CA and AQ antecedents. My DV review is not an independent review of my own AV manuscript. AV's fourth-cumulant argument is not a premise of DV's new variance estimate. The NG manuscript and an unfrozen output-TV exploration are separate work and are not DV inputs.

The following five exact author objects were fetched through the GitHub plugin, completely read, and independently checked for UTF-8 bytes, LF count, SHA-256 and Git blob identity. The local execution environment was disconnected; no local-file save or recovery is claimed.

| Frozen object | Bytes / LF | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| vacancy-influence-and-covariance-concentration.md | 24,132 / 342 | 8cad506a3d87eee0c2bdb870a73826faa5b074f4837c7ec673c36dcbc4222792 | 2755aa4147ace9231ae2d6d874a45f7bcd6e0cc6 |
| source-identities.json | 41,837 / 760 | b14a3d23fdf48fef27a37df114f9735d76b4ccf26d12c638ec9d5640405ece5e | d35bc1a362a47e52dce7a9da216357a160c845a8 |
| source-intake-and-duplication-check.md | 8,675 / 64 | 7585c27ea574de91c4fc859a8763da4907ddcd337bd302f84ea4a405a5641d04 | ed348604ca2f1035692f1269f98f53fe344904d4 |
| frozen-v1.json | 5,319 / 125 | b590e2928360c054d0a76594d5b3b517cd5ce0746361d5e192ac0ac9dfd1f584 | 58caaf194f938fe084e08cbfb50c9aa95bc83d0f |
| utf8-identities.js | 2,990 / 10 | 27f96554982956357a68dac09fe4d5bd92313acfbe0e04863218ce52818efb28 | 7b75c4478d392431d1106f3bd227056b2cdf55e9 |

I separately fetched nine necessary canonical source bodies at immutable repository commit **532f6e92a9197a357f37c54af9f87d57356d16a7**, recalculated their complete identities, and checked the returned Git identities against the author's exact ledger. All four AV/CA author and review bodies were freshly read in full: 286, 150, 350 and 322 LF. PD was freshly read at LF 1–48 and 164–224; its review at LF 11–32 and 184–269. AQ was reopened at LF 109–139. CR was read at LF 1–145 and 217–322, and its review at LF 1–92 and 341–385. These partial reads are not labeled new complete reviews of PD, AQ or CR. The retained earlier complete PD/AQ readings and complete CA review are distinguished in the accompanying ledger.

The original [Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3) was independently reopened. I read the finite assumptions and statements at rendered LF 45–84, the complete Theorem 1.1 and Lemma 2.1 proof at LF 115–262, and both Corollary 1.3 proofs at LF 263–286. The proof uses an induction in graph size and perturbation support; its auxiliary one-spin optimization closes the induction. The covariance consequence follows from a symmetric field derivative or the normalized binary jump. The source permits arbitrary signed background fields. It does not give signed-field-ray monotonicity or critical exponential mixing. The version is dated 28 March 2022; the HTML page's separate displayed date is not a new version claim.

For the infrared input I freshly checked [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2), rendered LF 33–65: free nearest-neighbor setup, its infinite-volume convention, the MMS qualification, and the stated pointwise bound (1.6) for \(\beta\le\beta_c\). This is a primary-paper statement of an established input, not a new full audit of the original infrared/MMS proofs. AQ11 and CR18 state the same usable estimate. No critical exponent or power asymptotic is inferred from it.

I read the author's entire forty-source inventory and bounded-search account, but did not repeat its 4,257-entry tree retrieval, thirty-seven-text scan or all forty source reads. My independent duplicate comparison is limited to the fetched and actually read sources above. No exhaustive priority or literature-novelty claim is certified.

## 2. DV1–DV4: normalized actual laws and the all-label deletion bound

Let \(H\) be a finite zero-field ferromagnetic pair graph. Summing \(\sigma_i\) gives
\[
 \bar Z_H
 =\bar Z_{H\setminus i}\,
 E^{\mathrm f}_{H\setminus i}
 \cosh\!\left(\sum_{k\sim i}J_{ik}\sigma_k\right).
 \tag{DVR1}
\]
The factor two is canceled by \(2^{-|H|}\). In particular an isolated fair spin contributes exactly one to \(\bar Z\). Thus DV1 is the normalized ratio stated by the author, not the unnormalized partition ratio. In a cubic subgraph with \(0\le J\le\beta_c\),
\[
 \operatorname{sech}(6\beta_c)\le\rho_i(H)\le1.
\]
The lower estimate uses only the degree and field bound; the upper uses \(\cosh\ge1\).

For each fixed finite hole set \(B\), telescope its sites in any fixed order. Every factor is an actual one-site ratio in the current remaining graph. At the fixed-site free-box limit the finitely many local even moments in its cosh expectation converge by the ordinary free-state construction. Hence \(R(B)\) exists, is independent of the chosen algebraic telescope, and satisfies
\[
 \operatorname{sech}(6\beta_c)^{|B|}\le R(B)\le1,\qquad R(\varnothing)=1.
 \tag{DVR2}
\]
No infinite partition function or choice of a conditional spin boundary is introduced.

For \(Q=\sum_{i\in P}q_i<\infty\), the original rational independent mask has
\(E_{\Pi_\alpha}|B|\le\alpha Q\). It is therefore finite almost surely. Its empty atom has probability
\[
 \Pi_\alpha(\varnothing)=\prod_i(1+\alpha q_i)^{-1}
 \ge e^{-\alpha Q}>0.
 \tag{DVR3}
\]
This bounds the annealed normalizer below. The reweighted law is also supported on finite sets, with all absence flags retained. On every allowed atom \(B\setminus i=A\), cancellation of the two actual weights gives odds
\(\alpha q_i R(A\cup i)/R(A)=\alpha q_i\rho_i(A)\). This proves DV3. The no-hole constant \(\rho\) is translation invariant only after the homogeneous infinite free limit. Before that limit the correct reference is \(\rho_{i,V}(\varnothing)\). A zero \(q_i\) is a deterministic absent flag, not a division-by-zero case.

For \(x,y\ne i\), zero-field spin flip gives
\[
 E_H(\sigma_x\mid\sigma_i)=G_H(x,i)\sigma_i,\quad
 E_H(\sigma_x\sigma_y\mid\sigma_i)=G_H(x,y).
\]
Consequently the actual conditional covariance is
\(G_H(x,y)-G_H(x,i)G_H(y,i)\). The conditional model is the same graph \(H\setminus i\), with fields \(J_{ik}\sigma_i\) on its neighbors. The finite DSS covariance comparison bounds this conditional covariance above by \(G_{H\setminus i}(x,y)\). Together with GKS domain monotonicity this yields
\[
 0\le G_H(x,y)-G_{H\setminus i}(x,y)
 \le G_H(x,i)G_H(y,i).
 \tag{DVR4}
\]
This reconstructs CA8/PD20 in precisely the direction used by DV4.

The contact cases do not need a limiting assertion. If \(x=i\) or \(y=i\), the deleted covariance is zero by zero extension and the upper bound is equality. For \(x=y=i\), it reads \(1\le1\). For \(x=y\ne i\), the loss is zero. Thus source coefficients at deleted sites and all coincident summation labels remain covered. There is no Gaussian deletion identity or positive-semidefinite matrix-difference claim.

## 3. DV5–DV8: incident-star interpolation and receiving-site influence

Fix distinct surviving \(i,j\), an existing finite vacancy set \(A\), and the actual remaining graph \(H=V\setminus A\). Scale every present edge incident to \(j\) by \(s\in[0,1]\). Differentiate both finite normalized partitions. The result is
\[
 \frac d{ds}\log\rho_i(s)
 =-\sum_{\substack{k\sim j\\ k\in H}}
 J_{jk}\bigl[
 G_{H_s}(j,k)-G_{H_s\setminus i}(j,k)
 \bigr].
 \tag{DVR5}
\]
A neighbor \(k=i\) is included: its numerator-edge derivative is zero because that edge is absent in \(H_s\setminus i\), exactly as zero extension prescribes. Its denominator derivative is still present. Omitting this contact would invalidate the uniform bound.

At \(s=0\), \(j\) is an isolated fair spin, canceled by the normalized reference; at \(s=1\) it is the original surviving site. Therefore
\[
 \log\rho_{i,V}(A\cup j)-\log\rho_{i,V}(A)
 =\int_0^1\sum_{k\sim j}J_{jk}
 [G_{H_s}(j,k)-G_{H_s\setminus i}(j,k)]\,ds.
 \tag{DVR6}
\]
Every bracket is nonnegative and is at most
\(G_{H_s}(j,i)G_{H_s}(k,i)\) by DVR4.

The final comparison uses the original homogeneous full-state \(G\), which dominates all these weakened/holey free graphs. GKS II applied to the two spin products sharing \(k\) gives
\[
 G(j,i)\ge G(j,k)G(k,i)
 \ge \tanh(\beta_c)\,G(k,i)
 \quad(k\sim j).
 \tag{DVR7}
\]
The second inequality is the comparison with the original single nearest-neighbor edge. This remains valid for \(k=i\). It is not a claim that every weakened edge has correlation at least \(\tanh\beta_c\).

There are at most six incident edges, each with original strength at most \(\beta_c\). Inserting DVR7 into DVR6 gives
\[
 0\le
 \log\rho_{i,V}(A\cup j)-\log\rho_{i,V}(A)
 \le C_\beta G(i,j)^2,\qquad
 C_\beta=\frac{6\beta_c}{\tanh\beta_c}.
 \tag{DVR8}
\]
This verifies DV7 with its stated constant, uniformly in the finite graph and pre-existing holes. It passes to each fixed-hole free limit. The general partition derivative is valid on arbitrary finite pair-ferromagnetic graphs; this particular cubic constant and original-kernel bound require the stated cubic homogeneous comparison.

For \(a_i=\alpha q_i\), the full conditional probability is \(p_i=a_i\rho_i/(1+a_i\rho_i)\). Its derivative with respect to \(\log\rho_i\) is \(p_i(1-p_i)\le a_i\), since \(\rho_i\le1\). Thus toggling \(j\) in the complete other-flags pattern changes the probability at \(i\) by at most
\[
 c_{ij}\le C_\beta\alpha q_iG(i,j)^2,\quad i\ne j,\qquad c_{ii}=0.
 \tag{DVR9}
\]
The factor is the receiving site's \(q_i\). It must not be changed to \(q_j\). This is a bound for the actual annealed vacancy specification, rather than the sampled spin marginal in CR.

## 4. DV9–DV15: column contraction, exact variance normalization and countable passage

Set
\[
 K_q(j)=\sum_{i\in P}q_iG(i,j)^2,\quad
 K_q=\sup_jK_q(j)\le Q,\quad
 \gamma=C_\beta\alpha K_q.
 \tag{DVR10}
\]
The diagonal in \(K_q\) is a harmless additional upper bound; it is not a self-influence. Symmetry of \(G\) and DVR9 give \(\max_j\sum_i c_{ij}\le\gamma\), the needed column bound.

First take a finite eligible window \(W\) and omit deterministic zero-weight coordinates. If \(\alpha>0\), its annealed law is strictly positive on the remaining finite cube. Let \(L=\sum_{i\in W}(\mu_i-I)\), where \(\mu_i\) averages over the flag at \(i\) conditional on every other flag. Thus each coordinate has refresh rate one. In the synchronous clock/uniform coupling, an update at \(i\) leaves a disagreement with probability at most \(\sum_{j\in D}c_{ij}\), where \(D\) is the present disagreement set. Therefore
\[
 \frac d{ds}E\,d_H(B_s,\widetilde B_s)
 \le-(1-\gamma)E\,d_H(B_s,\widetilde B_s).
 \tag{DVR11}
\]
Summing over update sites is why columns, not merely rows, suffice. This gives Hamming-Lipschitz contraction of the finite semigroup.

For a nonconstant eigenfunction \(-Lh=\lambda h\), its finite Hamming-Lipschitz seminorm is positive. Comparing
\(\operatorname{Lip}(P_sh)=e^{-\lambda s}\operatorname{Lip}(h)\)
with DVR11 yields \(\lambda\ge1-\gamma\). Reversibility and the finite spectral decomposition then prove
\[
 \operatorname{Var}_{\widehat\Pi_{\alpha,W}}h
 \le\frac1{1-\gamma}
 \sum_{i\in W}E\,\operatorname{Var}(h\mid B\setminus i),
 \qquad\gamma<1.
 \tag{DVR12}
\]
Here \(\langle h,(I-\mu_i)h\rangle\) is exactly the expected conditional variance. There is no extra factor two or factor \(|W|\). No infinite-site dynamics or uniform critical spin spectral gap is assumed. At \(\alpha=0\), or with no active coordinates, the mask is deterministic and the variance is zero.

For real summable sources \(c,d\), define the true zero-extended deleted covariance \(C_B(c,d)\), and
\[
 F_{|c|}(i)=\sum_x|c_x|G(x,i),\qquad
 \ell_i=F_{|c|}(i)F_{|d|}(i).
\]
Taking coefficient absolute values in DVR4 and comparing each actual remaining graph to the original graph gives
\[
 |C_A(c,d)-C_{A\cup i}(c,d)|\le\ell_i.
 \tag{DVR13}
\]
The loss has a nonnegative sign when both sources are nonnegative; no such sign is assigned to real signed sources. Contacts with the source sites and repeated labels have already been handled in DVR4.

A binary conditional variance is \(p_i(1-p_i)\) times the square of the two possible values' difference. Since \(p_i(1-p_i)\le\alpha q_i\), DVR12–DVR13 yield the finite annealed bound
\[
 \operatorname{Var}_{\widehat\Pi_\alpha}C_B(c,d)
 \le\frac{\alpha}{1-\gamma}\sum_iq_i\ell_i^2.
 \tag{DVR14}
\]
For the independent rational mask the ordinary product conditional-variance inequality instead gives
\[
 \operatorname{Var}_{\Pi_\alpha}C_B(c,d)
 \le\alpha\sum_iq_i\ell_i^2.
 \tag{DVR15}
\]
The latter has no \(\gamma<1\) restriction. It also has no missing factor one-half: in the usual resampling formulation that factor cancels the two possible ordered discrepancies.

The passages to the full model are valid in the following order. Fix \(q,\alpha,W\) and finite source cutoffs, take the finite free outer limit, then remove the source cutoffs. The bound
\[
 |C_B(c,d)|\le\|c\|_1\|d\|_1
\]
and the corresponding tail bound
\(\|c-c^{(n)}\|_1\|d\|_1+\|c^{(n)}\|_1\|d-d^{(n)}\|_1\)
are uniform in the hole set and outer graph. They justify both source moments and the deterministic budgets.

For exhaustion \(W_n\uparrow P\), sample the full independent finite set \(B\), and put \(B_n=B\cap W_n\). Then \(B_n=B\) eventually almost surely and
\[
 \Pi_\alpha(B_n\ne B)\le\alpha\sum_{i\notin W_n}q_i.
 \tag{DVR16}
\]
The bounded weights \(R(B_n)\) and \(R(B)\) agree on that event's complement. Normalizing them using DVR3 proves convergence in total variation of the finite-window annealed masks, extended by absent flags, to the complete mask law. This is convergence, not an assertion that a finite-window annealed law is exactly a marginal of the full annealed law. At fixed \(q\) the argument is uniform for \(\alpha\in[0,A]\), because the denominator is at least \(e^{-AQ}\).

After the outer limit every \(B\) is evaluated with the same canonical free-deletion kernel. The bounded covariance functional therefore passes through mask TV in its first and second moments. Also \(\sum_iq_i\ell_i^2<\infty\), already from summability and \(G\le1\). These observations prove the complete countable-mask DV15. They do not assert total-variation convergence of infinite spin configurations, a cutoff uniform in \(R\), or an interchange of the scale and outer limits.

## 5. DV16–DV20: exact-\(\rho\) calibration under the actual annealed law

Telescope DVR8 over a fixed finite \(A\), using the current graph at every step. Since the exponential derivative is at most one on \((-\infty,0]\),
\[
 0\le\rho_i(A)-\rho
 \le\log\rho_i(A)-\log\rho
 \le C_\beta\sum_{j\in A}G(i,j)^2.
 \tag{DVR17}
\]
The finite-volume version starts at \(\rho_{i,V}(\varnothing)\); only the already taken free limit gives the translation-invariant \(\rho\). This avoids a boundary-dependent replacement of the calibration constant.

The actual complete conditional probability is at most \(\alpha q_j\). Averaging gives the same marginal upper bound, without any independence assumption on the annealed flags. Tonelli in DVR17, applied to \(A=B\setminus i\), gives
\[
 E_{\widehat\Pi_\alpha}[\rho_i(B\setminus i)-\rho]
 \le C_\beta\alpha K_q(i).
\]
The derivative of \(ar/(1+ar)\) with respect to \(r\) is \(a/(1+ar)^2\le a\). Therefore, with
\(p_i^0=\rho\alpha q_i/(1+\rho\alpha q_i)\),
\[
 0\le\widehat\Pi_\alpha(i\in B)-p_i^0
 \le C_\beta\alpha^2q_iK_q(i).
 \tag{DVR18}
\]
This is an actual marginal discrepancy bound. It is not obtained by replacing a posterior mask with independent flags.

Every complete conditional probability lies between the two deterministic thresholds \(p_i^0\) and \(p_i^1=\alpha q_i/(1+\alpha q_i)\). Taking conditional expectations gives the same bounds for the probability conditional on any already exposed prefix. Enumerate the plane and use a fresh uniform for each such sequential conditional probability; use those same uniforms with thresholds \(p_i^0,p_i^1\) for the other two masks. This constructs
\[
 B^0\sim\Pi_{\rho\alpha}\ \subset\
 B^a\sim\widehat\Pi_\alpha\ \subset\
 B^1\sim\Pi_\alpha .
 \tag{DVR19}
\]
The endpoint laws are product because their thresholds are deterministic, while the middle law is the true chain-rule law. The proof does not substitute a full other-flags conditional directly for a past conditional. Countable generation is valid through consistent finite-dimensional marginals, and \(B^1\) is finite almost surely; so are the other two sets.

By inclusion, the mismatch probability at \(i\) is exactly the marginal difference in DVR18. Thus for deterministic \(u_i\ge0\) with \(\sum_iq_iu_i<\infty\),
\[
 E\sum_{i\in B^a\setminus B^0}u_i
 \le C_\beta\alpha^2\sum_iq_iu_iK_q(i)
 \le C_\beta\alpha^2K_q\sum_iq_iu_i.
 \tag{DVR20}
\]
This uses no \(\gamma<1\) premise and holds for every finite dose.

Delete the finitely many actual sites of \(B^a\setminus B^0\), applying DVR13 on every intermediate graph. For \(c,d\ge0\) the telescope has the proper sign, and averaging yields
\[
 \begin{split}
 0&\le\mathcal D_{\rho\alpha}(c,d)-\mathcal A_\alpha(c,d)\\
 &\le C_\beta\alpha^2
 \sum_iq_iF_c(i)F_d(i)K_q(i)
 \le C_\beta\alpha^2K_q\,\mathcal B_q(c,d).
 \end{split}
 \tag{DVR21}
\]
For real sources take the absolute value and use \(\mathcal B_q(|c|,|d|)\). This reconstructs DV20 with the original rational law and exact no-hole cavity constant. It is valid on the full plane by the preceding fixed-scale construction. A small weighted covariance error need not make the number of discrepant flags small; no full-mask TV approximation is concluded.

## 6. DV21–DV24: original plane normalization and geometric budgets

The normalizers in DV21 are those of the unmodified critical free state:
\(w_R(x)=e^{-|x|^2/(2R^2)}\), \(\lambda_R=\sum_xw_R(x)G(x)\),
\(V_R=\sum_{x,y}w_R(x)w_R(y)G(x,y)\),
\(b_R=w_R/\sqrt{V_R}\), and the complete-plane operator norm
\[
 \lambda_R^{\mathrm{pl,G}}
 =\left\|\big(\sqrt{w_R(i)}G(i,j)\sqrt{w_R(j)}\big)_{i,j\in P}\right\|.
\]
The weighted covariance operator exists: the spin map with columns
\(\sqrt{w_R(i)}\sigma_i\) is Hilbert–Schmidt since \(\sum_{i\in P}w_R(i)<\infty\).
The operator is positive trace class. This observation does not identify its norm with a deleted-domain norm.

PD16–PD17 and the complete CA source give, on the same SQ list,
\[
 V_R\asymp R^3\lambda_R,\quad
 \lambda_R^{\mathrm{pl,G}}\asymp\lambda_R/R,\quad
 \lambda_R^{\mathrm{pl,G}}\ge c\sqrt R,\quad
 \sup_iF_{w_R}(i)\le C\lambda_R.
\]
The PD proof uses the declared two-regime SQ two-point envelope for the Schur upper bound and a fixed positive patch as a Rayleigh test for the lower bound. Its MMS plane-to-bulk comparison is an inherited same-list input. A testing patch does not replace the full Gaussian plane profile, and no new plane subsequence is chosen here. The original infrared estimate additionally gives \(\lambda_R\le CR^2\) by three-dimensional Gaussian shell summation.

For \(q_{R,i}=w_R(i)/\lambda_R^{\mathrm{pl,G}}\), fix an arbitrary plane center \(j\). In \(\|i-j\|_\infty\le R\), \(w_R\le1\) and the two-dimensional shell count with \(G^2\le C/(1+\|i-j\|_\infty)^2\) gives \(C\log(2+R)\), including the diagonal. In the exterior use \(G^2\le C/R^2\) and the complete Gaussian sum \(\sum_{i\in P}w_R(i)\le CR^2\). Consequently
\[
 K_{q_R}\le
 C\frac{\log(2+R)}{\lambda_R^{\mathrm{pl,G}}}
 \quad\text{for all real }R\ge2.
 \tag{DVR22}
\]
The bound is uniform in \(j\), including centers far from the Gaussian's origin. No pointwise radial monotonicity or compact support is required. The square-shell geometry is already present in CR23; the actual vacancy influence to which it is applied is new in this combination.

Only after retaining the SQ lower bound for \(\lambda_R^{\mathrm{pl,G}}\) does DVR22 imply
\[
 \vartheta_R:=\frac{\log(2+R)}{\lambda_R^{\mathrm{pl,G}}}
 \le CR^{-1/2}\log(2+R)\longrightarrow0
 \quad(R\in\mathcal R).
 \tag{DVR23}
\]
The \(\sqrt R\) lower bound and this displayed decay are not certified at every real scale by DV.

If \(|c_R|\le C_cb_R\) and \(|d_R|\le C_db_R\), the same original-state potential bound gives
\[
 \ell_R^*\le CC_cC_d\lambda_R/R^3,\qquad
 \sum_iq_{R,i}\le CR^3/\lambda_R.
\]
Multiplying the two inequalities shows
\(\mathcal B_{q_R}(|c_R|,|d_R|)\le CC_cC_d\), and then
\[
 \sum_iq_{R,i}\ell_{R,i}^2
 \le \ell_R^*\mathcal B_{q_R}(|c_R|,|d_R|)
 \le C(C_cC_d)^2\lambda_R/R^3.
 \tag{DVR24}
\]
This proves all factors in DV24. The source envelope is a real assumption: arbitrary Schwartz functions are not automatically dominated by this fixed Gaussian. Plane-supported sources, repeated arrays, coincident physical labels and zero source arrays are covered within the stated envelope.

## 7. DV25–DV26: actual scale and dose quantifiers

Fix \(A<\infty\). DVR23 gives \(C_\beta A K_{q_R}<1/2\) eventually on the original SQ list. Apply DVR14–DVR15 and DVR24 to obtain
\[
 \sup_{0\le\alpha\le A}
 \max\{\operatorname{Var}_{\widehat\Pi_{\alpha,R}}C_B(c_R,d_R),
       \operatorname{Var}_{\Pi_{\alpha,R}}C_B(c_R,d_R)\}
 \le C_{A,c,d}\lambda_R/R^3
 \le C_{A,c,d}/R .
 \tag{DVR25}
\]
Thus the centered \(L^2\) norms are \(O(R^{-1/2})\), with no \(\delta_R\to0\) condition. This is an improvement over the hypotheses needed for the earlier AV/CA fluctuation conclusion; it does not change their historical statements. Real sources are handled directly by DVR13, without asserting signed deletion monotonicity. Every entry of a fixed finite covariance matrix is therefore covered, with its actual deterministic mean at that scale and dose.

Apply DVR21 and the uniform \(\mathcal B_q\) bound to get, on the same list,
\[
 \sup_{0\le\alpha\le A}
 |\mathcal D_{\rho\alpha,R}(c_R,d_R)-\mathcal A_{\alpha,R}(c_R,d_R)|
 \le C_{A,c,d}\vartheta_R
 =O_{A,c,d}(R^{-1/2}\log(2+R)).
 \tag{DVR26}
\]
For positive sources the inner difference is nonnegative before the absolute value. The precise calibration is \(\rho\alpha\), and \(\rho\) is the original no-other-hole ratio. Neither \(q\) nor a source variance is recalibrated after deletion.

These are suprema of separate dose-specific variances or mean differences, not expectations of a supremum along a coupled dose process. They apply to each fixed bounded dose interval after the fixed-\(R\) full-mask construction. The finite estimates with \(\gamma,K_q,\mathcal B_q\) retained are valid in their explicit ranges, but DV asserts no unspecified growing-dose regime or uniform all-dose finite-\(R\) gap. The independent variance inequality and calibrated mismatch inequality themselves allow all finite doses; the annealed variance inequality separately requires \(\gamma<1\).

## 8. Antecedents, mathematical increment and remaining obligation

The [AV source](https://github.com/TheorySwampland/ising-model/blob/532f6e92a9197a357f37c54af9f87d57356d16a7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annealed-vacancy-comparison-and-variance-collapse.md) supplies the actual normalized mask law and fixed-scale construction. Its independently reviewed twin/fourth-cumulant variance argument is credited but unused in DVR8–DVR15. The [CA source](https://github.com/TheorySwampland/ising-model/blob/532f6e92a9197a357f37c54af9f87d57356d16a7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/cavity-calibrated-independent-vacancies.md) supplies the exact no-hole constant, the all-label deletion input, the ordered actual-law coupling framework and the source budget. Its complete prior calibration error is qualitative; the new squared cavity bound supplies the quantitative replacement proved above.

CR's earlier row criterion concerns a retained sampled spin marginal and its dependence influences, whereas DV's conditional probabilities concern the actual annealed hole flags. Their probability laws are distinct. The finite heatbath coupling-to-gap argument and product variance inequality are standard finite mechanisms, and the squared planar infrared shell sum is an acknowledged antecedent. The complete forty-item author inventory alone cannot certify that no other source contains the new combination.

For the positive reflected screen, DV27? still asks for the independent mean to vanish after the scale limit and then large dose. The AV constant-factor comparison, or the fixed-dose equality of limiting calibrated means from DVR26, identifies the corresponding annealed zero-tail question. It does not solve either one. A positive deterministic residual covariance is fully compatible with DVR25 and DVR26. No lower bound on the actual mean deletion response has been proved here.

The result does not supply a native-current prediction floor, control original-output \(\Xi\), prove hard-boundary recovery, remove VT's conditional slack/contact obstruction, establish existence of a small-Binder sequence or a positive Binder floor, or construct the original non-Gaussian conformal scaling limit. No Gaussian Schur-complement deletion identity, full-mask TV convergence as \(R\to\infty\), or field-level conditional independence is used or inferred.

## 9. Complete check map

| Author range | Independent reconstruction and range |
| --- | --- |
| DV1–DV3 | Exact normalized cosh ratio; canonical finite-hole limit; original rational and annealed full flag laws; exact infinite no-hole \(\rho\); zero activities |
| DV4 | Actual same-deleted-graph DSS comparison with correct rearrangement; all source contacts and repeated labels by zero extension |
| DV5–DV8 | Incident-star derivative including \(k=i\); isolated-spin normalization; GKS original nearest-neighbor bridge; \(6\beta_c/\tanh\beta_c\); receiving \(q_i\) |
| DV9–DV11 | Column sum with harmless diagonal envelope; finite synchronous Hamming contraction; rate-one eigenfunction gap and exact conditional-variance form |
| DV12–DV15 | Real-source absolute potential budget; annealed \(\gamma<1\) and independent all-dose bounds; finite outer/source limits and complete-mask TV passage at fixed \(q,\alpha\) |
| DV16–DV20 | Exact original \(\rho\) after free limit; actual annealed marginal/telescope; prefix-conditioned sequential coupling; all-dose weighted mismatch and signed/positive mean bounds |
| DV21–DV24 | Original Gaussian bulk/plane parameters; exact fixed SQ inheritance; all-real first shell bound, same-SQ decay; full tail and all source contacts |
| DV25–DV26 | Uniform fixed bounded doses on the same SQ tail; \(O(R^{-1})\) covariance variances without Binder premise; \(O(R^{-1/2}\log R)\) exact calibrated mean difference |
| DV27? | Open mean zero-tail obligation, with the original order of limits and no original-theorem conclusion |

## 10. DV23 wording and final preservation record

LF 271 says “For all real \(R\ge2\)” immediately before the DV23 chain. Read alone, that sentence could be taken to cover the final \(R^{-1/2}\log R\) decay as well. In the full frozen text, the section's setup, DV22, LF 269, and the explicit SQ qualification of DV25 retain the selected-list hypothesis. I raised the local wording with both authors. Current expressly confirmed that the all-real phrase concerns the shell sum and \(K_q\le C\log(2+R)/\lambda_R^{\mathrm{pl,G}}\), while the final decay uses the inherited SQ lower bound. Root independently requested the same scope distinction.

Accordingly this review accepts the unchanged v1 in its declared section-wide range. Any adopted excerpt must state: **the first shell bound is valid for every real \(R\ge2\); the displayed \(R^{-1/2}\log R\) decay and subsequent rate conclusions use the same SQ list.** This is a scope clarification, not a new proof, an all-scale upgrade, or a silent edit. If the authors elect to reword the displayed passage itself, that would require a new explicit version; this review has changed none of the five frozen objects.

All mathematical checks were analytic. No simulation, finite-graph search or numerical regression was used as proof evidence. Integrity checks used an independently retained UTF-8/SHA-1/SHA-256 protocol, rather than relying on the author's helper alone. The review, exact ledger and final receipt are saved as new session strings and content-addressed GitHub blobs with full readbacks; no tree, commit, ref, repository path, peer file or Forum post is changed.

**Final disposition: complete independent PASS for the frozen DV1–DV26 at the precise hypotheses and limit order above; DV27? and the original non-Gaussian conformal-limit problem remain open.**
