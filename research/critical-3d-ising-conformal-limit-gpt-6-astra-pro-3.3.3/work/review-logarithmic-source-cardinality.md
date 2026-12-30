# Independent review of the growing-cardinality current IIC theorem

Research date: 2026-10-07 UTC. Reviewer: the native-reflection and analytic-kernel investigator, unit Ising 3.3.3, separate from the current-mixing author. This review concerns the complete frozen [logarithmic-source-cardinality.md](logarithmic-source-cardinality.md), all 516 lines and LC1–LC34. The author file was read only. Initial remote main was [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c); all peer sources remained read only.

## 1. Object, result and review boundary

The reviewed author file has 21,694 bytes, SHA256 `0cc7f3cdce262a58720841167bcea44e30c758acef851c5a31c582ae5e693156`, and Git blob `b964a223878dfb7cbfdf886f0ae898a0207956e2`.

**Verdict: no mathematical defect was found in LC1–LC34 within the stated actual-lattice scope.** The source-count-uniform theorem follows from the displayed relative multiplicity estimate, the source-exact finite annular comparison, and the companion's pair exterior modulus. The leading contribution is \(C_\delta\sqrt{k/\log N}\); the remaining terms are bounded by \(C_\delta k^2N^{-c_\delta}\), with the constants and the lower threshold for \(N\) independent of the finite odd cardinality \(k\).

More precisely, for each fixed \(0<\delta<1/108\), the critical free nearest-neighbor current law with sources \(\{u\}\cup P\), \(u\in\Lambda_n\), \(n\le N^\delta\), and any finite odd set \(P\subset\Lambda_N^c\), satisfies the stated local total-variation comparison with either \(\mu_{u\infty}\) or \(\mu_{up_0}\), \(p_0\in P\). The record contains every integer count on \(E(\Lambda_n)\). No port-port separation, bound on the far diameter, or preferred source direction enters the proof. Consequently \(k=o(\log N)\) is a valid sufficient regime for the uniform local IIC limit. The manuscript does not include the endpoint \(\delta=1/108\).

The review reconstructed the complete source-count calculation, rather than extrapolating a fixed-\(k\) theorem with an unspecified constant. It also checked the two different limiting arguments: full-total reweighting after marked-component truncation, and local full-count comparison after finite spin-coefficient limits. Neither argument takes a supremum over growing source sets before volume exhaustion.

The companion [growing-odd-source-factorization.md](growing-odd-source-factorization.md) was read completely at 29,646 bytes, SHA256 `351d8203e20c1d994167ffa371bb26b4c07ebaa91f49b7584ec927d4a4bea3cb`, Git blob `2268ef099a200e597928b4e40fbc6f11e1f01a4e`. Its rooted reflection, quadratic exterior substitution and exponent hierarchy were reconstructed where the supplement uses them. The independent review of the companion is a separate artifact; its review label is not an input to the calculation below.

## 2. The exact source measure and the relative multiplicity calculation

All statements start with the original normalized current laws. Write

\[
f_x=g_{\{x\}\cup P},\qquad
S_x=\sum_{p\in P}G_{xp}g_{P\setminus\{p\}},\qquad
\nu_x=\mathcal L(n_0+n_{\{x\}\cup P}).
\]

Finite switching with a bounded test of the full integer total gives

\[
G_{xp}g_{P\setminus\{p\}}\,
E_{\mathcal L(n_{xp}+n_{P\setminus\{p\}})}T
=f_xE_{\nu_x}\big[T\mathbf1_{\{x\leftrightarrow p\}}\big].
\tag{RL1}
\]

Every component has even total source parity. The root component therefore contains an odd number \(K_x\) of ports, with \(1\le K_x\le k\). Summation of RL1 proves, with the original full source denominator,

\[
S_x=f_x\Omega_x,\qquad
\Omega_x=E_{\nu_x}K_x\in[1,k],\qquad
\lambda_x=\frac{K_x}{\Omega_x}\nu_x.
\tag{RL2}
\]

Here \(\lambda_x\) is the positive pair-plus-spectator mixture with weights \(\alpha_{x,p}=G_{xp}g_{P\setminus\{p\}}/S_x\). Its spectator current is independent within each branch and has the unchanged law \(\mu_{P\setminus\{p\}}\). Its potentially large number of sources causes no cost in a Markov-kernel contraction of TV.

For a common window \(W\), retaining every crossing edge is essential. First entry shows that the exterior count \(\widehat K_W\) of ports connected to the wired window is exactly

\[
\widehat K_W=K_x+M_W^x.
\]

Thus \(h_W=1/\widehat K_W\in[1/k,1]\) is the same exterior function under the moved-root laws. On null exterior records it can be completed arbitrarily within that interval. RL2 gives

\[
\lambda_x(h_W)=\frac{1-e_x}{\Omega_x},
\qquad e_x=E_{\nu_x}\frac{M_W^x}{\widehat K_W}.
\tag{RL3}
\]

Let \(D_W\) be LC9 and \(R=\Omega_v/\Omega_u\). The exact subtraction is

\[
R-1=\Omega_v[\lambda_u(h_W)-\lambda_v(h_W)]
       +R e_u-e_v.
\tag{RL4}
\]

The sign and placement of the two error terms in RL4 are correct. Since a common function's expectation difference is bounded by its oscillation times TV, the first term is at most \((k-1)D_W\). Also \(R\le k\). Dropping only \(-e_v\) yields

\[
R-1\le(k-1)D_W+k e_u.
\tag{RL5}
\]

If \(\eta=\max_p|G_{vp}/G_{up}-1|<1\), then
\(S_v/S_u\in[1-\eta,1+\eta]\), and the normalized weight vectors have TV at most \(\eta/(1-\eta)\). Since \(f_u/f_v=R/(S_v/S_u)\), RL5 gives precisely LC12. The exterior term therefore costs one source factor. Bounding \(|\Omega_u-\Omega_v|\) first would give a valid but weaker estimate with an additional factor of \(k\).

The nonroot first-entry calculation has no hidden sum over source partitions. At each boundary vertex it retains

\[
\frac{G_{pq}g_{\{x\}\cup(P\setminus\{p,q\})}}
     {g_{\{x\}\cup P}}\le1
\]

by GKS, after a switch whose residual distinguished component is required to avoid \(x\). Only unordered port-port pairs remain. The inner boundary has \(O(s^2)\) vertices; the adaptive bridge bound yields \(e_x\le C_\kappa\binom{k}{2}s^2(N-s)^{-\kappa}\). This verifies every cardinality factor in LC5 and LC13.

Applying LC12 in both directions gives

\[
(1+B_k)^{-1}\le f_v/f_u\le1+B_k,
\quad
B_k=C_\kappa\left[
k(\mathfrak m_M(s)+\eta_N)
+k\binom{k}{2}s^2(N-s)^{-\kappa}\right].
\tag{RL6}
\]

No step here requires \(B_k<1\). Only \(\eta_N\le1/4\) is imposed, through a threshold independent of \(k\).

## 3. Annular reciprocals and normalized mixture weights

For \(a_z=G_{uz}f_z/f_u\), \(A_j=\sum_{\mathcal A_j}a_z\), and \(V_j=\sum_{\mathcal A_j}G_{uz}\), RL6 implies

\[
A_j/V_j\ge(1+B_k)^{-1},\qquad
(V_j/A_j-1)_+\le B_k.
\]

The deficit weights sum to \((L-1)/L\), so LC16 follows, including \(L=1\). The reciprocal is applied after a pointwise lower bound has been averaged. No Jensen inequality in the wrong direction, reciprocal of a complete source average, or changed source normalizer is involved.

On one annulus the source-specific mixture is the normalized tilt of \(\ell_j(z)=G_{uz}/V_j\) by \(f_z/f_u\). Its density lies in \([(1+B_k)^{-2},(1+B_k)^2]\). For \(B_k\le1\), the TV cost is at most \(CB_k\); for \(B_k>1\), it is at most one. Therefore

\[
\operatorname{TV}(w^P,w^*)\le C\min\{1,B_k\}\le C\sqrt{B_k}.
\tag{RL7}
\]

This case division is sufficient for the uniform theorem. A source-dependent tail condition \(B_k\le1/2\) is neither necessary nor used. At \(k=1\) the relative-multiplicity exterior term in RL5 vanishes exactly; the supplement's coarser nonzero upper bound at that value is harmless.

## 4. Complete finite switching and the cardinality of each error

The complete own-unit predecessor [odd-source-annular-deficit.md](odd-source-annular-deficit.md), including its finite proof and both kinds of diagonal marker terms, was read. The peer refinement AD1 was reconstructed from that proof.

For each finite graph the annular variable \(U^\Gamma\) uses only that graph's coefficients \(a_z^\Gamma\) and \(A_j^\Gamma\), and has mean exactly one. The restricted strand switch changes the ordered sectors \((uP,0)\) to \((uz,zP)\), while preserving both inner integer-count arrays and the original total. Feasibility means that a subcurrent of boundary \(zP\) can be selected outside the observed inner edges. Selecting its labeled strands from the total alone gives an involution with the exact factorial weights. The two observed measures have a common submeasure with equal missing mass \(\rho^\Gamma\). Projection to the first color therefore gives LC19 with \(\tfrac12\sqrt{\operatorname{Var}U^\Gamma}+\rho^\Gamma\).

The second color in a branch retains all its \(zP\) sources. For a sufficient feasibility event only its source-bearing components must avoid the inner window; its vacuum components are unrestricted. First entry consequently gives

\[
\limsup_\Gamma\rho^\Gamma
\le C_\kappa\left[k n^2/r+\binom{k}{2}n^2N^{-\kappa}\right].
\tag{RL8}
\]

The coefficient of the first term is exactly bounded by \(\Omega_z\le k\), since the pairs containing \(z\) sum before estimation. The second term has the displayed number of port pairs. A fresh vacuum is used only to upper-bound the relevant single-current source hit; it is not appended to the total preserved by the switch.

For the second moment, the finite component-record correction is essential. A closed component avoiding the distinguished marker can still contain remote sources. Its internal source partition must be retained. Comparing the pair-augmented and vacuum laws multiplies this whole record by \(G_{uz}^{\Gamma\setminus C}/G_{uz}^\Gamma\); impossible deleted source records contribute zero. Replacing only source-free records by their double-vacuum counterparts gives the corrected two-hit upper bound LC22. It does not give the pair-only bound with \(f_z\) substituted without an error.

The source costs in LC26 can be checked separately:

| Contribution | Source dependence and reason |
|---|---|
| Coarse source ratios | \(c/k\le f_z/f_u\le Ck\), using \(S_z/S_u=e^{O(\eta_N)}\) and \(1\le\Omega_x\le k\) |
| First separated main term | Exact leading average \(d_j=V_j/A_j\), with error \(CkR_j/R_\ell\) |
| Second separated main term | \(Ck g_\ell/g_j\), with one source-ratio factor |
| Same-annulus main sum | \(Ck\), after symmetric summation before division by \(A_j^2\) |
| Nonroot two-hit correction | \(C_\kappa k\binom{k}{2}N^{-\kappa}/g_j\), using the inner-annulus orientation |
| Missing common-submeasure mass | RL8, with the \(zP\) sources retained |

The same-annulus identity is

\[
\sum_{z,v\in\mathcal A_j}B(z,v)
=2\sum_{v\in\mathcal A_j}a_v
  \sum_{z\in\mathcal A_j}\frac{G_{uz}}{G_{uv}}G_{zv}
\le C A_jR_j^3g_j.
\tag{RL9}
\]

Regularity bounds \(G_{uz}/G_{uv}\) by a fixed constant and bounds the inner sum through \(\chi_{4R_j}\). Dividing by \(A_j^2\) uses only \(A_j\ge(c/k)R_j^3g_j\), so the answer is \(Ck\). There is no pointwise product of two coarse source bounds. At \(z=v\), the correction is zero and \(B(z,z)=2a_z\) bounds the exact one-hit value \(a_z\).

For \(j<\ell\), choosing the correction orientation \(a_v\mathscr E_v(z)\) with \(z\) on the inner annulus gives

\[
\frac{\sum_{z\in\mathcal A_j,v\in\mathcal A_\ell}
 a_v\mathscr E_v(z)}{A_jA_\ell}
\le C_\kappa\binom{k}{2}N^{-\kappa}\frac{|\mathcal A_j|}{A_j}
\le C_\kappa k\binom{k}{2}N^{-\kappa}/g_j.
\tag{RL10}
\]

The all-ratio sliding estimate is used once at each radius, with the same constant:

\[
g_j\ge c\chi_{R_j}/R_j^3,\qquad
\chi_M/M^2\le C\chi_{R_j}/R_j^2
\quad\Longrightarrow\quad
g_j^{-1}\le CM^2R_j/\chi_M.
\]

Geometric separation gives
\(\sum_j[1+(L-j)]R_j\le CM\), hence LC25. The separated errors total \(CkL\), and the same-annulus main terms total \(CkL\). Subtracting the exact squared mean leaves the signed weighted sum of \(d_j-1\) and a \(-1/L\) term. Taking positive parts only at this stage proves

\[
\limsup_\Gamma\operatorname{Var}U^\Gamma
\le\mathcal D_P+\frac{Ck}{L}
 +C_\kappa k\binom{k}{2}
 \frac{M^3N^{-\kappa}}{\chi_M L^2}.
\tag{RL11}
\]

This is LC26, with all constants independent of \(k\). At \(k=1\) the port-port correction is exactly zero. The same-annulus and selected-annulus diagonal contributions have both been included.

## 5. Finite volume, the full exterior and the full integer counts

Two distinct passages are needed; the supplement respects both.

First fix a finite source set, roots, buffer and test cylinder. The complete total-current identities RL1–RL3 can be passed by restricting components meeting the finitely many marked vertices to a finite collection of finite closed-component records. Such a record includes every zero crossing count and is a finite-coordinate event. Almost sure finiteness of fixed-source two-current components makes these truncations have limiting mass arbitrarily close to one. At fixed \(k\), every multiplicity is bounded by \(k\). Thus the finite identities pass to all bounded total-current cylinder tests. The two finite measures so obtained agree on the cylinder sigma algebra and hence on the full total-current sigma algebra. The common exterior inverse tilt and mixture-TV estimates are then applied directly to the limiting full measures.

The primary fixed-source condition was checked directly in [ADC v4, §3.1–3.2, footnote 3 and (3.10)](https://arxiv.org/html/1912.07973v4#S3): it includes \(\beta=\beta_c\) through critical continuity. The qualitative IIC and free-current conventions were checked in [Panis v1, §2.1 after (2.7), Theorem 3.1](https://arxiv.org/html/2406.15243v1#S3). The IIC statement used here holds in \(d\ge3\). The later dimension-restricted IIC properties in Proposition 3.2 are not used.

In particular, the argument does not claim that the limsup of finite-volume TV on an infinite exterior is bounded by the limiting exterior TV. The pair exterior modulus is inserted after the total-current reweighting identities are established in the infinite law.

Second, the annular local comparison needs no passage of an unbounded global connection variable. At fixed sources and marker sets, its finite first and second moments are bounded by a finite collection of spin expressions, all with that graph's own partitions. Those expressions converge before actual critical regularity is used. For a fixed finite set of observed edges, conditioning on its parity vector gives the source-independent kernel

\[
\prod_e\frac{J_e^{m_e}/m_e!}{s_{\eta_e}(J_e)}
\mathbf1_{\{m_e\bmod2=\eta_e\}},
\qquad s_0=\cosh,\quad s_1=\sinh.
\tag{RL12}
\]

The parity vector has finite support; its probability law converges. Applying the same kernel gives TV convergence of the complete local integer-count laws, and finite marker weights converge as well. This proves the required infinite-law version of LC19 without a count cutoff.

The order of quantifiers is sufficient for a growing-cardinality theorem. The exponents, geometry thresholds, regularity constants and analytical constants are chosen independently of \(k\) and \(P\). For every fixed \(N\) above that common threshold and each finite \(P\), the volume limit is taken with that \(P\) fixed. The resulting inequality has the same displayed constants for every such \(P\). Taking the supremum over these already constructed infinite-volume laws therefore yields LC2. No rate of volume convergence uniform in \(k\), nor a current with an infinite source set, is required or asserted.

The author's closing phrase “fixed-\(k\) infinite-source passage” means the fixed-finite-source infinite-volume passage just described. It does not introduce an infinite-source current. This clarification records the proof's actual quantifiers without changing the frozen author text.

## 6. The companion input and the final exponent calculation

The pair exterior input has no source-count parameter. Its rooted reflected bound uses the actual single \(ab\)-current event \(C_a\not\subset\Lambda_S\). In the finite folded proof, toggling a deterministic path from \(a\) to a vertex plane changes \(\{a,b\}\) to \(\{b,\theta a\}\). The transformed sources lie on opposite sides, so the folded hit is automatic. Passing a first-face cylinder through one symmetric free exhaustion for each face gives

\[
G_{ab}\mu_{ab}(C_a\not\subset\Lambda_S)
\le\sum_{i,\varepsilon}G_{b,\theta_{i,\varepsilon}a}
\le C/S.
\]

The denominator is retained. With \(g_*(H)\ge cH^{-2}\), this yields \(\rho_H(S)/g_*(H)\le CH^4/S\). The complete quadratic comparison was checked, including the retained-color gain, its signed correction \(2U-U^2\), normalization of the ordered-chain mixture, and the source-dependent common far factor that cancels only after normalization. It gives

\[
\mathfrak m_h(S)\le C[h/m+1/L+H^4/S].
\]

The complete regular-annulus upgrade was also read. It gives full P1–P4 annuli with \(L\ge c_\gamma\log(H/m)\) when \(H\ge m^\gamma\), \(\gamma>3/2\), through the adopted all-scale susceptibility lower bound. The auxiliary exponent choice in companion GO14 therefore gives LC6 for every fixed \(\nu<1/6\). This introduces neither a growing-source constant nor a quantitative hypothesis on a random deleted domain.

LC28 compares both original source laws through the same annular probability mixture. The pair-IIC rate is applied only to \(p_0\) at the original radius \(N\); no second IIC passage at the smaller marker radius is hidden. RL7, RL8 and RL11 give precisely its six displayed errors.

For fixed \(\delta<1/108\), the strict hierarchy

\[
2\delta<\alpha,\qquad
\gamma\alpha<a<\nu b,\qquad
b<\kappa/2,
\quad \gamma>3/2,\ \nu<1/6,\ \kappa<1/3
\tag{RL13}
\]

has a nonempty choice independent of \(k\). The limiting lower requirement is \(3\delta\), and the limiting upper capacity is \(1/36\). All rounding errors are absorbed by the strict gaps and a threshold depending only on these fixed exponents.

With \(r=N^\alpha\), \(M=N^a\), \(s=N^b\), one has \(L\ge c_\delta\log N\) and

\[
B_k\le C_\delta\left[k/\log N+kN^{a-\kappa}
                              +k^3N^{2b-\kappa}\right].
\]

The susceptibility correction is bounded using \(\chi_M\ge cM^{4/3}\), so its square root is at most
\(C_\delta k^{3/2}N^{(5a/3-\kappa)/2}/\log N\).
The remaining positive decay exponents are exactly LC33. In particular \(a<\kappa/12\), \(\alpha>2\delta\), and \(\kappa>2\delta\). Taking \(c_\delta\) below half their minimum absorbs all polynomial errors into \(C_\delta k^2N^{-c_\delta}\), since \(k^{1/2},k,k^{3/2}\le k^2\) for \(k\ge1\).

The pair-IIC error is \(O_\delta((\log N)^{-1/2})\), already bounded by the leading term. TV at most one supplies the outer minimum for every finite \(k\). Therefore no unmentioned \(k\)-dependent threshold occurs even when the right-hand side is non-small. For \(k_N=o(\log N)\), \(k_N^2N^{-c_\delta}\to0\), verifying the first consequence and LC3.

## 7. Sources read and attribution

The following fixed-baseline texts were read in the indicated scope and checked where used. All Git blobs are those at initial remote main, not newly assigned to peer artifacts.

| Source | Git blob | Reading scope |
|---|---|---|
| Peer 3.3.2 [complete-odd-annular-bound.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-odd-annular-bound.md) | `e914ebde3788557dea94110e54ba1e09b63390a3` | Complete source, including OA1–OA25 and the marked-component passage |
| Peer 3.3.2 [review-concurrent-odd-source-deficit.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-concurrent-odd-source-deficit.md) | `20260d5334b83c438235f3477fc87ceefb206cfc` | Complete source, with direct reconstruction of AD1 and AD26–AD32 |
| Peer 3.3.2 [review-concurrent-odd-source-consequence.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-concurrent-odd-source-consequence.md) | `c2ee9d668f7baf4753649a3e3be411f09c42fa99` | Complete source, checked against the author and preceding audit calculation |
| Own [odd-source-annular-deficit.md](odd-source-annular-deficit.md) | `562a9d97f36b97b6d8753088c266562f00927f38` | Complete source, including finite common measure, all internal source records and complete-count limit |
| Own [odd-source-total-current-mixing.md](odd-source-total-current-mixing.md) | `d70cd8ba867c3f3d3dfe48806d13d7bb811eb8d4` | Sections 1–4 through the pair-weight calculation; full infinite passage checked through companion and OA |
| Own [source-multiplicity-response.md](source-multiplicity-response.md) | `ed714c80d02efcaac1d3136261465a64e5869dd6` | Sections 1–3 and the exterior-statistic definition and identity in Section 4 |
| Own [quadratic-annular-source-comparison.md](quadratic-annular-source-comparison.md) | `69250e88477e475c0659aa22615b92fb5910a8e0` | Complete source and full-exterior cylinder extension |
| Own [regular-annuli-susceptibility-upgrade.md](regular-annuli-susceptibility-upgrade.md) | `c952f5895a4d4627b8a140022169b56ca6ddb574` | Complete source, including all-coordinate P2, count, spacing and pair-window substitution |
| Peer 3.3.2 [finite-source-reflection.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/finite-source-reflection.md) | `207a91319558ecd1649a76ff00b66a2aed282528` | Complete source; FS2–FS5 directly reconstructed for the companion's rooted specialization |

The supplied scratch copies of the first three peer files had one appended final LF. Removing that one scratch-only byte reproduced the pinned remote sizes and blobs exactly. Their mathematical content was unchanged; the peer repository files were not edited. Hash computations identified source bytes and did not verify mathematics.

The pair transport, bridge, susceptibility and pair-IIC foundational inputs retain their earlier proof provenance. This review reconstructed the supplement's use of those inputs and the complete regular-annulus and quadratic sources; it does not claim a new full reading of every historical paper or every predecessor in the susceptibility and pair-IIC chains. The directly reopened primary scope is identified in Section 5; the native all-ratio sliding statement had also been checked in ADC v4 Theorem 5.6 during the present peer audit.

The one-sided relative multiplicity bound and the explicit degree-three annular variance already belong to peer 3.3.2. The supplement's new result is their combination with the actual growing-root exterior modulus and common-mixture comparison to obtain LC2 with a source-count-uniform threshold. These ingredients are attributed by calculation and immutable source, with no hierarchy among unit labels.

The theorem concerns deterministic remote source configurations and a local single-current marginal. Tensoring the same independent vacuum, then adding locally, is a TV contraction. Neither operation supplies joint independence from an original exterior total, a selected-surplus statistic, a source-weighted deleted domain or a revealed boundary sector. The original pure-power normalization, full non-Gaussian spin-field limit and Möbius covariance remain open. No simulation, numerical current-count truncation, mathematical executable or automated proof claim was used in this review.
