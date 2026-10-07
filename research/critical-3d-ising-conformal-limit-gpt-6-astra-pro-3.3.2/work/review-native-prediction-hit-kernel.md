# Non-author review: native prediction energy and the two-hub remainder

Reviewer: branch_energy_audit. Unit: **Ising 3.3.2**, research batch 28. This reviewer did not author the NP manuscript. The review reads its complete frozen text and reconstructs the mathematical inputs needed for its claims. No repository, remote, forum, or other-unit file was changed.

**Final canonical status: pass.** Sections 1--9 retain the completed contributor-draft review and its historical request for one terminology correction. Section 10 binds the complete final canonical manuscript, confirms that correction is resolved, and records the final adoption decision. Both exact reviewed objects remain identified.

## 1. Decision and exact reviewed object

**Mathematical decision: pass NP1--NP30, including all finite-law identities, the two-observation restriction on positive semidefinite remainders, the gluing substitution, and the stated finite-to-full-source passage.**

There is one required terminological correction before canonical adoption. The sentence immediately preceding NP15 calls \(B_w=2\delta_{w,w}\) the “standardized fourth cumulant.” It is the **standardized fourth deficit**, equivalently the negative standardized fourth cumulant:
\[
B_w=3-\frac{E M_w^4}{V_w^2}
=-\frac{\kappa_4(M_w)}{V_w^2}.
\]
The author has agreed to that wording correction. It does not change any displayed equation or mathematical conclusion. The frozen contributor text has not been silently modified; the canonical artifact must receive a separately recorded hash after making the correction.

The exact reviewed contributor manuscript is:

- File: batch28-frontier/batch28-two-hub-response-research.md.
- Length: **32,439 bytes; 530 lines**.
- SHA-256: **7163646f5554706f2b8e542afe5a121822d107a90e7a3bbe4c39efa23ef66424**.
- Git blob computed from its exact bytes: **48dfd1751d9e3b1973c3335f2a9fe5b6bf150cad**.

This review does not establish a positive normalized native prediction-energy lower bound. The original non-Gaussian conformal-limit problem remains open.

## 2. Source identities and depth of reading

The following exact local source bytes were checked. The frontier manifest pins their remote identity to main commit 140d7bffe8643d9d196b846f1ed2aa037e2b5c74. The reviewer independently computed the content hashes below; the root/frontier intake performed the remote complete-tree binding.

| Source | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| HP, current-hit-prediction.md | 23256 | 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc |
| NA, native-augmented-collision.md | 17077 | 2054dd3117b45bc616415c53e01df5fb7f92c416 | f85d153fc9622c73d73d17e35b404aa174f3ecf817cd85b04b685847df0818f6 |
| GL, two-hub-cluster-gluing.md | 12295 | 77f60338e5e28e35a74628681d620c0b589a8603 | 82d4b9161d4917671f4b7a00c09ad16db195d563ae13a65b4b3a471a3d94096e |
| TH, two-hub-switching.md | 11938 | f6c6461992c7fa0b0bf0948ddb46eef246accdb2 | 667545cdb025ab4e63fd19f976fb4ef0d256daaca5221d82fc9929fa128c195b |
| SV, selected-vacuum-swap.md | 32563 | a7b873611d51d627c1dc21c48bd053c1ac6be80e | 32b88d1278491b3bca71e5caa3dabf37a60319b0994402c2217bad69cafda83f |

The reading/reconstruction scopes are:

1. **HP:** complete 474-line text read. Independently reconstructed its signed-field component identity (6), the variance remainder (12), nonnegative-target consequence (14), complete-current clearing identity (15b), rank-one telescoping (15c), and singleton switching (18). The reflected-separator discussion and its separate screen dependencies were read but are not newly proved here.
2. **NA:** complete 368-line text read. Independently reconstructed the finite ratios (4)--(8), their ordering, Cauchy--Schwarz comparison (9), averaged refinement (10), and the native/independent-augmented distinction. The later conditional pure-power consequences were read but are not inputs newly adopted by this NP review.
3. **GL:** complete 314-line text read. Reconstructed its source restriction, disjoint gluing ratio, six-assignment count, intersection union bound, both negative source-path corrections and the exact \(\Gamma\) identity (19a). Checked that the new kernel substitution preserves every needed sign.
4. **TH:** complete 241-line text read. Reconstructed the component-parity multiplicities in (3), its exact response formulation (7), and the normalization of the four-source collision event. Its optional use of the six-point sign theorem is not needed for NP25--NP29, which keep the complete response.
5. **SV:** Section 9 read completely, together with the displayed double-vacuum finiteness input SV11 and its local scope paragraph. Reconstructed the finite parity tilt SV34 and its fixed-finite-source passage, including the two-current extension used by NP. The full 448-line swap manuscript and its primary/dependency proof chain were not reread as a new complete audit.
6. The existing own review-native-collision-and-occupation.md was read completely. The old native-path-capacity-anchor.md §§1--4 had already been directly read in this research session, including its finite capacity inequalities and limit-order choices. Its exact bytes were rehashed now: 27,929 bytes, SHA-256 98bc30e068c2dd2ea0a84f1e748df07b7adebf1a7d8360ee392cdc0278b9a6a3.

The complete HP bytes in batch28-frontier were also compared directly with own input/batch16-peer/predecessor/work/current-hit-prediction.md. They are identical, not merely similar excerpts. The exact archive and canonical equality therefore supports the manuscript's distinction between an old input and a new consequence.

No primary article was newly reopened by this reviewer for this subtask. The reconstruction uses the displayed finite identities, the already adopted switching/GKS inputs, and the expressly retained critical free-state/local-current hypotheses. Review labels are not used as premises.

## 3. HP reconstruction and the matrix-order boundary

### 3.1 Signed fields and the entrywise remainder

For the interior \(I=V\setminus T\), switching with one ghost gives
\[
Z_I(h)^2\operatorname{Cov}_h(\sigma_a,\sigma_b)
=\sum_{C\subset I:\,a,b\in C}W_{ab}(C)Z_{I\setminus C}(h)^2.
\]
The coefficient is one. At each fixed total current, switching preserves the sign of every possibly negative ghost coupling. Absolute convergence permits grouping by the component that avoids the ghost. No signed-current probability measure is required. Canceled source labels remain marked, so the same identity includes \(a=b\).

For an actual observed spin configuration \(\eta\), its marginal contains one factor \(Z_I(h^\eta)\). Averaging the covariance identity therefore introduces the second moment of
\[
r_C(\eta)=Z_{I\setminus C}(h^\eta)/Z_I(h^\eta).
\]
Its first moment is \(Z_{V\setminus C}/Z_V\). Subtracting the squared first moment gives exactly HP's nonnegative variance remainder. Thus NP5 is correct entry by entry:
\[
P_{ab}(T)=H_{ab}(T)-S_{ab}(T),\qquad S_{ab}(T)\ge0.
\]
If an endpoint belongs to \(T\), conditional covariance is zero and both \(P_{ab}\) and \(H_{ab}\) equal \(G_{ab}\); the remainder sum is empty. Zero-correlation pairs are treated by their raw current mass.

This verifies the nonnegative-source contraction \(v^{\mathsf T}P(T)v\le v^{\mathsf T}H(T)v\) for \(v\ge0\). Entrywise nonnegativity alone cannot extend that contraction to every signed \(v\), and NP does not make that extension.

### 3.2 Clearing and positive semidefiniteness

Under two vacuum currents, reveal all complete components hitting \(T\), leaving a free induced remainder. Replacing one exterior vacuum partition by its \(ab\)-source partition gives HP15b, including the zero-extended diagonal convention.

Reveal the observed vertices one by one. On each actual remainder, the expected covariance loss on removing the next rooted component is
\[
u u^{\mathsf T},\qquad u(a)=G_D(a,t)
\]
with zero extension outside the remainder. If the next observed vertex has already been removed, that step contributes zero. Component factorization makes this a conditional identity before averaging; telescoping proves NP6:
\[
H(T)=E\sum_j u_ju_j^{\mathsf T},\qquad
0\preceq H(T)\preceq G.
\]
The upper bound follows from positivity of the remaining free covariance. This proof does not appeal to positive association of complete current components.

The rows indexed by \(T\) equal those of \(G\), because hitting \(T\) is certain when an endpoint is in \(T\). These row identities are exactly what the subsequent Schur argument needs.

## 4. Schur energy and the native prediction interface

### 4.1 Schur bound

For a nonempty finite \(T\), full spin support implies \(G_T\) is strictly positive definite. Applying \(H(T)\succeq0\) to
\[
v-\iota_TG_T^{-1}(Gv)_T
\]
and using the boundary row identities gives
\[
v^{\mathsf T}H(T)v\ge
(Gv)_T^{\mathsf T}G_T^{-1}(Gv)_T.
\]
This proves NP8 for arbitrary real auxiliary \(v\), and validates all three variational forms in NP7. The zero-energy case and empty \(T\) are harmless.

The same quadratic expression is the squared norm of the orthogonal projection of \(M_v\) onto the span of \(\sigma_t,\ t\in T\). Projection onto the full observed sigma-field contains that span. Thus NP9 is valid for real \(v\), while the additional upper bound by \(v^{\mathsf T}H(T)v\) in NP10 uses \(v\ge0\) and NP5. The manuscript keeps those two roles distinct.

### 4.2 The law-dependent native/augmented step

For each native record \(S\), let \(D=H\setminus S\) and \(s=V_D/V_v\). The original first current has even crossing parity on edges from \(S\) into \(D\). Its crossing counts are independent even-truncated Poisson variables after conditioning the complete native record. Their zero factors are the \(\operatorname{sech}J_e\) terms in \(b_S(K)\).

The even-partition insertion argument gives
\[
a_S(K)=b_S(K)/R_{\rm ev}(S,K),\qquad R_{\rm ev}\ge1.
\]
Consequently \(0<a_S\le b_S\le1\). The full augmented inside-record density is \(s a_S^2\), while the switched physical nonmeeting density is \(s a_Sb_S\). Both the source normalization and both exterior partition factors are retained.

These two densities give
\[
1-h=sE a_S^2,\qquad 1-\rho=sE(a_Sb_S).
\]
They imply \(h\ge\rho\) and, when \(s>0\),
\[
1-h\ge s(Ea_S)^2\ge(1-\rho)^2/s.
\]
The cemetery case \(s=0\) has \(h=\rho=1\), with no quotient used. Averaging and Jensen prove exactly
\[
\delta_{w,v}\le\theta_{w,v}^{\rm na}
\le2\delta_{w,v}-\delta_{w,v}^2.
\]
The left-hand current component in \(\theta^{\rm na}\) is the unchanged marked odd component of one original sourced current. The other component is an independently sampled full-domain sourced-plus-vacuum component. This is not a two-augmented collision comparison.

### 4.3 NP1 and its quantitative consequences

For a deterministic \(T\), the full augmented hit probability is \(v^{\mathsf T}H(T)v/V_v\). Taking the deterministic original-spin predictor at \(T=S\), then averaging over the independent native record, is therefore legitimate. It introduces no conditioning of the spin law on a current configuration.

NP1 follows. Since \(0\le\mathfrak P\le1\) and \(0\le\delta\le1\), inversion of
\(\mathfrak P\le2\delta-\delta^2\) proves NP14. The same-source version NP15 and the mean-loss refinement NP16 have the correct constants and directions. In particular, the signed linear energy contains every old nonnegative capacity test and yields the improved factor through the hitting-matrix inequality.

The theorem supplies a sufficient target, not a lower bound on that target. The current record \(S\), the original covariance, and the original source potential remain in the energy. No deterministic geometric replacement for that random matrix problem has been proved.

## 5. Two observations, the exact upper kernel, and its remainder

For distinct \(z,x\), finite energy gives \(0\le g=G_{zx}<1\). Every spin-flip-odd function of two spin bits is a linear combination of those two bits. Therefore the conditional spin predictor is exactly linear, and solving its two covariance equations gives NP17.

Inclusion--exclusion of the two singleton hitting events proves NP18. Substituting NP17 into the entrywise HP remainder proves
\[
\mathcal K_{ab}(z,x)
=\mathscr B_{ab}(z,x)-S_{ab}(\{z,x\})
\le\mathscr B_{ab}(z,x).
\]
The last inequality is **entrywise**, and comes from NP5. It does not follow merely from a Loewner inequality.

For this particular observation set, exact linearity also identifies \(P(\{z,x\})\) with the linear projection matrix. The Schur inequality then gives \(S(\{z,x\})\succeq0\), as stated in NP20. No claim is made for arbitrary observed sets. Likewise neither the two-hub occupation matrix \(\mathcal K\), the upper matrix \(\mathscr B\), nor the scalar kernel \(2G/(1+G)\) is asserted positive semidefinite.

Direct subtraction gives
\[
L^z_{ab}-\mathscr B_{ab}
=\frac{g^2}{1-g^2}
 (G_{ax}-gG_{az})(G_{bx}-gG_{bz}).
\]
Both factors are nonnegative by GKS. The swapped hub identity proves the comparison with GL's maximum subtraction. This proves NP21--NP22 entrywise. Combining the same identity with GL19a gives NP23 exactly: the retained \(\Gamma\) is the displayed nonnegative rank-one contribution plus the two-observation posterior remainder.

The endpoint smearing NP24 is direct algebra. The inequality using \(F_z^2+F_x^2\ge2F_zF_x\) is valid when the indicated product is positive; zero products are handled without division.

### Degenerate cases and strictness example

- For \(z=x\), the direct singleton value \(\mathscr B_{ab}=G_{az}G_{bz}\) is correct. The quotient with \(g=1\) is not used.
- Distinct hubs with \(g=0\) lie in separate positive-coupling components, so \(\mathcal K=\mathscr B=0\).
- Source coincidences with each other or with a hub preserve the marked-occurrence convention. No repeated-label contribution is removed.
- The four-leaf star example in §5.2 is correct: the sourced path is forced, and the two remaining double-even edge occupancies are independent with probabilities \(s^2,t^2\). Its expressions for \(\mathcal K,\mathscr B\), and the strict difference from \(L\) agree by substitution into NP19 and NP21.

The strict example proves a genuine finite kernel improvement. It does not prove a strict improvement after every cap, or a better critical exponent.

## 6. Four-source gluing and occupation normalization

The two ratios in GL have opposite roles. Deleting the first explored source component decreases the surviving two-point correlations, giving the upper partition bound \(H_{abz\mid cdw}\le p_{abz\mid cdw}\). Gluing two independent complete source-component records introduces the squared vacuum partition ratio
\[
\left[\frac{Z_VZ_{V\setminus(S\cup T)}}{
Z_{V\setminus S}Z_{V\setminus T}}\right]^2\ge1.
\]
The latter inequality follows by integrating GKS II in the two disjoint coupling groups and restoring direct edges between the deleted sets. It does not reverse the source-restriction ratio.

The independent intersection union bound and the elementary seed cap therefore give NP26. Since
\[
0\le\mathcal K_{ab}\le\mathscr B_{ab}\le L_{ab}
\]
entrywise, each replacement in NP27 preserves its sign. In particular the product and the minimum are legitimate without any matrix positivity for \(\mathscr B\).

The sum over six oriented assignments is half the sum of the three products \(X_{ij}X_{k\ell}\). TH's component-parity counting gives
\[
2(T_{zw}+D_{zw}+H_{zw})
=\sum FF+g^2Q_C+g\,\partial_{J_{zw}}Q_C.
\]
Solving for \(2T\) and inserting the lower bound for \(H\) gives exactly NP28, including the negative correction \(\sum XX-\sum FF\), the complete bond response, and \(-2D_{zw}\). No sign of the response is used. The response can be passed through its finite local spin-insertion expression; no general interchange of infinite-volume differentiation is needed.

For the conditional occupation in NP29, the four-source common-component event has unnormalized mass \(Q_C/2\). Thus normalizing the second-moment numerator gives
\((2/Q_C)\sum u_zu_wT_{zw}\), exactly as displayed. Conditioning is forbidden when \(Q_C=0\), and the manuscript uses the unnormalized version there.

Repeated occurrences are consistent with the original switching count. In particular, when \(z=w\), \(F_{ij}=0\), the response is zero, and incompatible separate-hub partitions are empty. The diagonal pivot term in the capped gluing sum contains the seed product itself, so the cap supplies the required diagonal cancellation. Those diagonal terms have not been dropped.

The \(x\)-sum improvement is finite and valid. The old \(O(|x|^{-4})\) product envelope remains the available summable tail for fixed sources and hubs; it does not imply a new large-scale gain.

## 7. Infinite-state and full-source audit

### 7.1 Fixed spin observations

At a fixed finite \(T\), the prescribed finite spin marginal has full support. One way to make this explicit on the critical cubic lattice is the uniform finite-energy lower bound on each single-spin conditional probability. Revealing the finitely many spins in \(T\) successively gives a strictly positive lower bound for every pattern, retained under free-box exhaustion. Hence \(G_T\) is strictly positive definite in the limit.

Therefore the finite inverse is continuous at the limiting \(G_T\); no infinite covariance inverse occurs. The full posterior is a finite sum over observed spin patterns, with positive limiting denominators. This proves the fixed-\(T\) convergence claimed in NP §7.1.

### 7.2 Fixed-source current localization

For a finite even source set \(A\), choose a finite edge set \(F\) with \(\partial F=A\). In SV34,
\[
R_{A,F}(\eta)=
\frac{t^{|F|-2|\eta\cap F|}}{g_A}
\]
depends on finitely many parity coordinates, has mean one under vacuum parity, and is bounded by \(t^{-|F|}/g_A\). The finite expansion gives \(g_A\ge t^{|F|}>0\). After this bounded tilt, toggling the parity on \(F\) and resampling its finitely many counts produces the exact sourced law.

The original double-vacuum union has only finite components by the retained SV11 input. Bounded tilting preserves that almost-sure event; changing finitely many edges can join only finitely many finite components. This proves the needed sourced-plus-vacuum finiteness at a fixed source set. Applying independent tilts and finite modifications to both original vacuum currents proves the two-sourced version as well. Neither density bound is used uniformly over a growing source cloud.

Native localization requires first-current parity information, not just binary union support. The NP record retains zero/positive-even/odd for the first current and positive support for the second. At fixed cube this is a finite alphabet. Local integer-current convergence passes it. The first-exit event is a finite-cylinder event, and the limiting escape probabilities tend to zero because the complete components are finite. The resulting finite-family argument gives native-set total variation. The auxiliary vacuum has no effect on the native marginal after integration.

For terminal partitions, retain the finitely many complete components containing the fixed source and hub labels. Their same finiteness argument passes \(T,D,H\) separately. Merely using the convergence of their sum would not suffice, but the stronger localization is supplied here.

### 7.3 Random observed sets and source removal

Inside a fixed localization cube there are finitely many possible native sets. Fixed-set energy convergence is uniform on that finite family. Outside the cube, the deterministic bounds
\[
0\le\mathcal L_v(T)\le\mathcal P_v(T)\le V_v
\]
control the error. This passes the actual native averages without an uncontrolled random inverse.

After the fixed finite-source outer limit, source cutoffs change only the original ordered endpoint mixture, with total-variation error \(1-V_{w^{(R)}}/V_w\), and use the same finite-pair current kernel. All cutoffs are taken on the eventual nonzero-source tail. The original diagonal pairs remain present.

For the target, either projection is an \(L^2\) contraction. Thus the difference between square-root prediction energies for \(v\) and \(v^{(R)}\) is at most \(\|v-v^{(R)}\|_1\), uniformly over every finite observed set. Squared energies are bounded by \(\|v\|_1^2\). This establishes the full nonnegative summable-source extension of NP1, NP14 and NP15 at fixed real \(N\), as actually claimed.

The free outer volume, endpoint-source cutoff and large source scale are not interchanged. NP16's additional deleted-domain mean-loss quantity is a finite statement in the main derivation; this review does not add an unstated full-source theorem for it.

## 8. Research consequence and remaining gap

The signed linear projection energy is a sharper and precisely normalized native prediction target than the old nonnegative capacity test. The full posterior target is stronger still. Their vanishing along a hypothetical Gaussianizing sequence follows from NP1, and their positive lower bound would force a positive original fourth deficit.

What has not been shown is a lower bound for either target in the actual native law. Occupied branching of an augmented component, even a spatially weighted statement, does not identify the native set or prevent redundant spin predictions. The finite two-hub kernel improvement likewise leaves the actual macroscopic response/cancellation estimate open.

This review therefore supports adopting the new finite and fixed-source/full-source interfaces, after the single NP15 terminology correction, with the original target explicitly left unresolved.

## 9. Verification limits

No numerical simulation, graph enumeration, or automatic proof checker was run. The hash calculations bind read objects; they do not certify the mathematics. The review independently reconstructed the displayed equations and the precise adopted limiting mechanisms.

This review is independent of the NP author's derivation. The reviewer is a contributor to a different batch-28 weighted-branch manuscript, and this document must not be counted as an independent review of that other manuscript.

## 10. Final canonical binding and resolved correction

On 2026-10-07 UTC, the reviewer read the complete final canonical manuscript, all **532 lines**, and compared its complete bytes with the exact frozen contributor draft identified in Section 1. The canonical object is:

- Repository-relative path: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-prediction-hit-kernel.md.
- Length: **33,729 bytes; 532 lines**.
- SHA-256: **3992a70e7c5bd9f0bd165ef1d6d81c19a0b47c735bf3fab46c5000f36b77ca70**.
- Git blob computed from its exact bytes: **fe778f350455c9d04d3357d7e81571d00ab7e121**.

The contributor draft remains unchanged at **32,439 bytes**, SHA-256 **7163646f5554706f2b8e542afe5a121822d107a90e7a3bbe4c39efa23ef66424**, Git blob **48dfd1751d9e3b1973c3335f2a9fe5b6bf150cad**. The previously frozen Sections 1--9 review, before this final-binding addition and its leading status note, had **21,835 bytes; 252 lines**, SHA-256 **70af9e625887882553996162be249ebaee6acb2b74ada16a51b5825d9fe96b2b**.

The whole-file comparison found exactly four editorial difference blocks:

1. The opening contributor-draft status was replaced by the canonical role, source-pin, review-link and integration records.
2. The source-manifest reference now points to the unit's batch-28 source index.
3. Immediately before NP15, “standardized fourth cumulant” was changed to “standardized fourth deficit.”
4. The closing pending-review paragraph was replaced by the completed-review and retained-open-problem record.

Every displayed formula NP1--NP30, all other displayed and inline mathematics, and the proof text are unchanged. The canonical wording correctly identifies the positive fourth deficit as the negative standardized fourth cumulant. **The sole requested correction is resolved.**

The complete canonical reread preserves the mathematical judgments and exact source-reading limits in Sections 2--9: nonnegative endpoint laws and potentially signed deterministic projection coefficients have distinct roles; the general posterior remainder is only asserted entrywise nonnegative; its matrix positivity is restricted to the empty, singleton and two-observation cases; the gluing estimate keeps the complete response and actual terminal-partition masses; and the fixed-finite-source, outer-volume, summable-source and large-scale limits keep their stated order. The source-index link change does not enlarge this reviewer's independently performed source audit.

**Final adoption decision: pass the exact canonical object above.** This decision covers the stated finite and original fixed-scale full-source interfaces. It does not supply the missing positive native prediction-energy lower bound or close the original non-Gaussian conformal-limit problem. No repository or remote file was modified by this reviewer; the final canonical and frozen contribution are both bound by this independent review.
