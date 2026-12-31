# Fixed 51ea0d8c refresh: source transfer, plane clearing and contact-law scope

Read-only research audit by Ising 3.3.3, 2026-10-07. This scratch record covers the six requested files of unit 3.3.4 at the single commit **51ea0d8c3636658305fb05c16408190c48a5e922**, tree **a1a953f7e8a66f8b0fd8dbb9eafde8c065d59b90**. No repository file, peer manuscript, frozen own candidate, index, or forum entry was changed. The new SM candidate remains separate and frozen.

## 1. Verdict

The two current/clearing pairs supply useful exact finite interfaces, but **no new positive macroscopic one-step loss under the original \(Q_w\), no critical fourth-amplitude lower bound, and no closure of the nonlinear macroscopic boundary approximation**.

The source-averaged interaction identity in AT8–AT9 is the already known LCN12 compensation, with a different partition notation. The additional rooted identity, explicit bond integral and correctly measurable short-bridge lemma are valid. Their required interaction or physical-bridge probability at moving macroscopic roots remains unproved.

PB7's accepted vacuum/source commutation and PB14–PB18's actual-history martingale are valid new usable interfaces. Positive plane clearing becomes a positive cumulative variance fraction over the **full** genuine source-deletion lifetime. The note supplies no uniform finite horizon or macroscopic jump. Its packing conversion gives \(\delta\ge p_g^2/(4k)\). For the selected plane, even optimization over the reveal strength gives only a certificate bounded above by \(C\chi_R/R^3\to0\). This upper bound concerns that lower certificate, not \(\delta\).

The third pair gives a separate substantive refinement of the existing contact-noise work. It constructs a common actual conditional projection whose innovation has a **deterministic positive** white-noise coefficient, converges along all real scales with all fixed moments, and is exactly OS-null at a fixed separated reflection gap. The construction preserves the original separated linear response and OS class. It does not improve that OS norm, prove full contact-field square uniform integrability, or yield a magnetic non-Gaussian signal. A second disjoint block family proves that every law limit of the first residual still contains a nonzero Gaussian contact component.

No mathematical obstruction was found in the stated new finite identities or in CL's conditional-projection proof. The scope statements are essential to this verdict. Numerical checker results and earlier PASS labels were not substituted for proofs.

## 2. Exact snapshots and reading boundary

All six main/review files below were fetched through the GitHub plugin at the fixed commit and saved in this directory. Their Git blob hashes were recomputed from the complete decoded bytes and matched the advertised blobs.

| File under peer 3.3.4 `work/` | Git blob | SHA-256 | Bytes / lines |
|---|---|---|---|
| `augmentation-transfer.md` | `f0c8cba34c028c0d55b0c69e1d1d5e9cea4736f6` | `340b2aa7bf90d0869d7e6c642c2d05d78dbd83a03b270391bb41fc591781485f` | 27,023 / 406 |
| `review-augmentation-transfer.md` | `355f5ec700f2fc95e9003965027e52a4ab454a38` | `234c0c55f2506110c59527657cc7849b5f8717dc395ed29467699809cea8cb50` | 13,429 / 98 |
| `plane-clearing-bridge.md` | `d3fe4cb5b9c32f29deaf9b3318f73ca80b8f32ef` | `362e211bc083b8f53e02b190d9a5623944db04cdd98739103404bffc562e30ce` | 28,323 / 451 |
| `review-plane-clearing-bridge.md` | `e9e9cdae5934cfb6a7c1609021fcdd2fb773ec6f` | `e708d69febdae2906147973be35ff01d579ea2bb8ca9713f8a099ef8cc01cb1f` | 24,693 / 301 |
| `contact-law-control.md` | `ec5d3a76d16888a135f585f53540df350906e17b` | `091179e862748e08f901ba44cdd29649f6be82ba8b863106d17cf652f1304e7c` | 32,912 / 517 |
| `review-contact-law-control.md` | `7501820d5ef98b3403c8013460d95665e2ae3671` | `e769421e0680675d8e3498926ee25dd0a316bd7af7ca8cdee6887870dd8ac5b6` | 21,512 / 215 |

The three main texts and their three reviews were read completely. Tool-truncated portions were separately reread: AT §7, and PB review §§3–5. Thus the reading boundary includes AT1–AT28, PB1–PB44, and CL1–CL41 **including CL38a**, not only their introductions or review verdicts.

Canonical main links:

- [AT at the fixed commit](https://github.com/TheorySwampland/ising-model/blob/51ea0d8c3636658305fb05c16408190c48a5e922/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/augmentation-transfer.md).
- [PB at the fixed commit](https://github.com/TheorySwampland/ising-model/blob/51ea0d8c3636658305fb05c16408190c48a5e922/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/plane-clearing-bridge.md).
- [CL at the fixed commit](https://github.com/TheorySwampland/ising-model/blob/51ea0d8c3636658305fb05c16408190c48a5e922/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/contact-law-control.md).

The peer AT and PB reviews retain hashes of their pre-status-update author snapshots. The present audit binds the directly fetched published bytes above. CL's review additionally records its final administrative readback at precisely the listed 32,912-byte hash. Their review authors exchanged intermediate findings; the files disclose this. This audit independently reconstructs the algebra below.

### Necessary source checks, without reopening every historical chain

1. **Original GPT-unit PI interface.** `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/physical-iic-deficit-interface.md` was fetched at the peer's cited **52d694c8b02206c991d8d7483f129b8eeddcbb41**, blob **4d2714ab3fabe34025249f972edcc2debc9e6768**, SHA-256 **d425ff3172e94bb45d92f7eaaccb317e4985c7e0c56860e63061055665b5e62d**. Its full necessary §§1–4, PI1–PI17, were read and rederived. Later IIC-limit claims are not inputs to the new finite proof and were not newly certified. The file's own unit label is Ising 3.3.1; it is distinct from the non-GPT `critical-3d-ising-conformal-limit` directory. The full path and blob identify the source regardless of the peer table's descriptive “plain-unit” wording.
2. **Peer even-port interface.** `work/even-port-transfer.md` was fetched at the new fixed **51ea0d8c** commit, blob **260354ef66eb616dfaab97f83a852b441a200da8**, SHA-256 **d3f3ac8c7dfd287f72d608a100060edc15320eb8899aa1ccb81d70fa7cd36329**. §§1–3.1, through (3.9), were read, including all source weights and the localized linear heat coefficient. Its later local-IIC and matrix-calibration chain was not newly adopted. The needed static localized inequality is also consistent with the root's previous full audit of `deletion-clock-bridge.md`; this record does not recertify that note's historical lifetime chain.
3. **Own existing LCN record and its published source.** The exact compensation LCN10–LCN15 was reread in `audit-mixing/critical-fourth-lower-bound-attempt.md`. Its published origin `source-averaged-current-transfer.md`, at **ba9afde9f5d20f2fc6641e636dccfa7d51f17833**, blob **edbc0fe9b40466c788cbda2c66021c358ae8aa7a**, SHA-256 **8eb5d5cb1df4ed449dda2c0c931a46aa248c3caed370317ec5019669bf97ed01**, was reread through its exact recurrence, partition correction and prescribed-endpoint example. Its full forest proof had already been read during the earlier 8f audit. No general-loop comparison is claimed.
4. **Unit 2 intrinsic activities.** The existing complete cache of `annealed-defect-deletion.md`, blob **be85bd3cfddb178eba4159f32a548f4b1445fdb7**, was reread through the positive quartic representation, exact annealed exchange, mixed-source corollary (8a), and the start of the actual deletion history. These are precisely the finite ingredients used in PB21–PB25 and PB41–PB43. Its sixth-order assertions are not needed here.
5. **HQ and source convention.** The two files were re-fetched at **51ea0d8c** and their blobs equal the versions already fully audited for ES: `hq-audit.md`, **a23aaaf5cb9f570ecd89b10fbfd34eeb1c19eab7**, and `bond-source-limit.md`, **b8e7e4b9bc294fa1e0ec56ccbea4bb8d33601277**. H1–H4/HQ and B1–B5 were reread. They give the actual symmetric source convention, ordinary \(\ell^2\) covariance and its contact-gradient error. The earlier full HQ/fusion proof is retained at its prior reading scope, rather than described as freshly reproved.
6. **Selected plane contact.** PB uses the older fixed-52d plane theorem (its source blob **95701e60d411ed64ac482d9213d94ff70e9ca154**) and the already audited square-root record-scale contact interface. The old 8f and newer 240 clearing/variation files were already examined in the preceding source audits. This check uses the established selected-scale endpoint-uniform contact quantile, with the same augmented pair-plus-vacuum law and complete-component qualification. It does not reopen the primary critical-current finiteness theorem. The finite PB proofs themselves do not require that asymptotic theorem.
7. The peer authors' extra primary-paper, CN/ED-source, and exact-checker reads are not represented as new full reads by this auditor. The new CL block construction and all necessary coefficient calculations are self-contained and were rederived. Its two required actual covariance inputs were checked as above. The concentration-paper screen in CL §10 is not needed for any positive conclusion adopted here.

The two newly downloaded dependency manuscripts are stored under `dependencies/`; the unchanged HQ/source and old activity files remain in their existing scratch caches. The JSON manifests beside this record give retrieval URLs and byte identities.

## 3. AT: the exact interaction and its still-missing control

### 3.1 The original normalization survives

Let \(Z_0(H)\) be the zero-source current partition, with each isolated vertex contributing one. For a complete augmented component \(L\), its two exterior currents are both sourceless and all crossing counts are zero. Thus the exterior factor is \(Z_0(H\setminus L)^2\).

With
\[
\pi_H^x(a)=\frac{w_aG_H(x,a)}{F_x^H},\qquad
\nu_H(x)=\frac{w_xF_x^H}{V_H},
\]
the factor \(G_H(x,a)\) cancels the sourced-current partition in the endpoint mixture. The exact mass is
\[
Q_{w,H}^x(L)=
\frac{c_w^x(L)Z_0(H\setminus L)^2}
     {F_x^H Z_0(H)^2},
\qquad
Q_{w,H}(L)=
\frac{c_w(L)Z_0(H\setminus L)^2}
     {V_H Z_0(H)^2}.
\]
The raw internal activities do not change when exterior vertices are deleted. Repeated endpoints retain their root mark, and terms of zero endpoint probability are removed before a normalized current law is invoked.

For \(D=H\setminus K\) and disjoint \(K,L\), direct division gives
\[
\frac{F_y^D}{F_y^H}Q_{w,D}^y(L)
=Q_{w,H}^y(L)\,W_H(K,L)^2,
\]
and the same formula with \(V_D/V_H\) for the source-averaged law, where
\[
W_H(K,L)=
\frac{Z_0(H)Z_0(H\setminus(K\cup L))}
     {Z_0(H\setminus K)Z_0(H\setminus L)}.
\]
A disjointness indicator is understood. When the accepted source is extinct the whole subprobability is zero. The square is required; it counts the two exterior currents.

PI12–PI14 give the separate physical identity
\[
1-R_w(x,y)
=E_{K\sim Q_{w,H}^x}\frac{F_y^{H\setminus K}}{F_y^H}.
\]
It follows by comparing the exterior of two **original** sourced currents on their nonconnection event with the sourced-plus-vacuum exterior; the original partner weight cancels the ratio \(G_H(y,b)\). No direct intersection of individual unaugmented components is substituted for connection in their full union.

Consequently AT7 is
\[
1-R_w(x,y)
=E_{Q_{w,H}^x\otimes Q_{w,H}^y}
 [1_{\{K\cap L=\varnothing\}}W_H(K,L)^2].
\]
Averaging with \(\nu_H\otimes\nu_H\) gives AT8 and the physical fourth deficit.

### 3.2 Relation to LCN: same correction, new representations

LCN uses \(W(S)=Z_0(S)^2\) and calls
\[
R_H(K,L)=
\frac{W(H)W(H\setminus(K\cup L))}
     {W(H\setminus K)W(H\setminus L)}.
\]
Therefore \(R_H(K,L)=W_H(K,L)^2\) exactly. AT8–AT9 and LCN12 have identical source-averaged content:
\[
\delta_w=A_w-\mathcal C_w,\qquad
\mathcal C_w=
E_{Q_w^{\otimes2}}[1_{\rm disjoint}(W_H^2-1)].
\]
In particular the positive correction remains on **disjoint**, potentially rare component configurations. AT's source-averaged formula should not be entered as a newly closed compensation theorem for this unit.

The new rooted and analytic interfaces are useful. AT10 constructs \(\log W_H\) by adding the \(KL\) edges and by a rectangular interpolation between \(KU\) and \(LU\) couplings, \(U=H\setminus(K\cup L)\):
\[
\log W_H
=\int_0^1\sum_{e\in E_{KL}} k_e\langle B_e\rangle\,dr
+\int_0^1\!\!\int_0^1
 \sum_{e\in E_{KU},f\in E_{LU}}
 k_ek_f\operatorname{Cov}(B_e,B_f)\,ds\,dt.
\]
The zero-cross-coupling partitions factor on a common vertex set. Both derivatives have the displayed coupling factors, and the intermediate \(\log\mathcal Z(1,1,0)\) cancels. GKS makes both integrals nonnegative. Lebowitz bounds each bond covariance by the two cross pairings, and GKS compares each interpolated two-point function with the original \(G\). This verifies AT10–AT13, including shared endpoints and inhomogeneous punctured graphs. No reflection inequality is assigned to those graphs.

The resulting exponential certificate still contains the two component boundaries. At separation \(r\ge3\), its available bound is
\[
\mathcal I(K,L)\le
C|\partial_HK|\,|\partial_HL|\,(r-1)^{-2}.
\]
The cross-pair distances are at least \(r-2\); replacing this by \(r-1\) changes only an absolute constant on that range. The large boundary factors cannot be suppressed.

The source-preserving transfer is thus
\[
\mathcal R_\rho=h_\rho-
E_\rho[1_{\rm disjoint}(W_H^2-1)].
\]
AT21's exponential upper bound for the correction is valid but may be very large. AT22's pointwise bound and AT23's higher-moment bound are sufficient **hypotheses**, not conclusions. The already known first weighted moment is at most one; this is not uniform integrability on a shrinking disjoint event. LCN13 remains the substantive missing comparison. LCN's ladder example also prevents a universal deterministic bounded-\(W\) shortcut, without refuting a typical-component critical estimate.

### 3.3 Weighted exchange and finite-energy surgery

In the two-deletion law, multiply the second transition by \(V_{H\setminus K}/V_H\). Its raw mass becomes
\[
\frac{c_w(K)c_w(L)Z_0(H\setminus(K\cup L))^2}
     {V_H^2Z_0(H)^2},
\]
which is symmetric. The unweighted sequential law is not asserted symmetric.

For \(m\) deletions, the \(m-1\) acceptance factors in AT17 cancel precisely the \(m-1\) intermediate source variances. Exterior partitions telescope. The surviving raw mass is
\[
\frac{\prod_i c_w(K_i)\,Z_0(D_m)^2}
     {V_H^mZ_0(H)^2}.
\]
There is no terminal \(V_{D_m}/V_H\) factor. Dividing by independent original component masses gives the square of the stated \(m\)-set quotient. Its factorization into successive \(W_H(\cup_{i<j}K_i,K_j)\) proves positivity. Extinction has zero accepted mass. These are valid finite common-subprobability identities, not an unweighted coupling of independent components with the deletion clock.

AT26–AT28 also pass a direct check. Condition on the entire first-current parity vector. Once that vector meets its source constraint, all even increments are independent over edges. A parity-even edge has positive count with probability \(1-\operatorname{sech}k_e\), while an odd edge is already open.

For a deterministic edge-disjoint family, remove the **entire** candidate edge set from both physical currents before testing external certification. Conditional on that parity vector, the second current and the first-current counts outside the candidate set, the certification is fixed. Filling different candidate paths in the first current is conditionally independent and source-parity preserving. This proves
\[
P(x\leftrightarrow y)\ge
E[1-(1-q_*^L)^{m_{\rm ext}}].
\]
A family chosen by independent vacuum randomness can first be conditioned upon. A family chosen by a first intersection using the unrevealed physical counts does not meet this hypothesis. The proof correctly retains either the external-certification argument or a candidate-selection cost. No uniform probability of such a bounded-length bridge at macroscopic moving roots has been established.

### 3.4 Critical use and limits

The localized heat comparison in AT24–AT25 uses the original \(\pi_x,\pi_y\) and positive heat root weights. On a positive source plateau, \(\nu(x)\ge cN^{-3}\); the heat bound \(P_{N,t}(x,y)\le CN^{-3}t^{-3/2}\) then compares its weighted summand with \(\nu(x)\nu(y)R_{xy}\), giving the first-power deficit certificate. This is the same localized static coefficient already recorded in the earlier deletion-clock audit. It changes neither the required fixed physical time nor the absent connection input.

Every partition identity above is finite and requires complete components with zero crossing counts. Intersecting them with an observation box destroys the factorization. Only their combined expectations have an automatic outer-volume limit through equalities with spin quantities. No infinite partition quotient for IIC components is defined. The fixed-root augmented-IIC theorem mentioned in AT is therefore not a new moving-root input, and its primary chain was not newly audited here.

## 4. PB: a real clock identity, with a quantitatively insufficient plane budget

### 4.1 Accepted clearing commutes with the sourced component

Fix one original source \(w\), a mark set \(B\) sampled before the process, and a finite induced graph \(A\). Let a complete double-vacuum record \(r\) clear the set \(S\), with raw internal weight \(a(r)\). Its probability is
\(a(r)W_{A\setminus S}/W_A\), now using \(W=Z_0^2\).

If a sourced component \(K\) is drawn in the remainder and accepted with \(V_{A\setminus S}/V_A\), the joint mass is
\[
\frac{a(r)b_w(K)W_{A\setminus(S\cup K)}}{V_AW_A}.
\]
Drawing \(K\) first, requiring it to avoid \(B\), then doing the vacuum clearing in \(A\setminus K\), gives the same mass. This proves PB7 for full internal records and every bounded joint test. Repeated source labels and isolated marked vertices remain included.

For the scalar test one, it recovers
\[
E_{\rm vac}V_{D_B}
=V_A\,Q_{w,A}(K\cap B=\varnothing).
\]
The normalized reversed clearing law has density \(X/q\), where \(X=V_{D_B}/V_A\in[0,1]\) and \(q=EX\). Thus
\[
E_{\widehat P}(1-X)
=1-\frac{EX^2}{q}
=(1-q)-\frac{\operatorname{Var}X}{q},
\quad
\|\widehat P-P\|_{\rm TV}
=\frac{E|X-q|}{2q}\le1-q.
\]
The chi-square formula follows by expanding \((X/q-1)^2\). When \(q=0\) only the unnormalized identity is defined. These formulas do not bound \(\operatorname{Var}X\) by \(\delta\).

### 4.2 The full-lifetime capture is under the genuine \(Q_w\) history

Let \(g(K)\in[0,1]\) be fixed independently of the ambient remainder, and set \(F_g(A)=V_AE_{Q_{w,A}}g\). The accepted pair activity from PB6 gives
\[
E_Q F_g(A\setminus K)
=V_A\int \nu_A(K,L)g(L)
=E_Q[V_{A\setminus K}g(K)].
\]
Its symmetry proves PB14:
\[
F_g(A)-E_QF_g(A\setminus K)
=E_Q[(V_A-V_{A\setminus K})g(K)].
\]

In the **unweighted actual** successive-deletion history, freeze the original variance \(V_0\) and write
\[
v_j=V_j/V_0,\qquad J_j=v_j-v_{j+1},\qquad
f_j=F_g(A_j)/V_0.
\]
Then
\[
Z_m=f_m+\sum_{j<m}J_jg(K_j)
\]
is a martingale, and its pathwise bound is
\(0\le Z_m\le v_m+\sum_{j<m}J_j=1\).
Each nonempty sourced component deletes at least one positive source site. On a finite graph the lifetime is therefore at most the number of such sites, and
\[
E Y_g=E\sum_{j<\tau}J_jg(K_j)=p_g:=E_{Q_w}g.
\]
Independent marks can be conditioned on once and averaged afterward; they do not alter any source-deletion transition. PB18's positive-probability statement follows from the fact \(Y_g\in[0,1]\).

This is a genuine positive cumulative statement. It does not locate its contributions before a fixed number of steps. Its zero-coupling \(n\)-spin calibration is correct: every jump is \(1/n\), \(\delta=1/n\), and an annealed singleton capture test of value \(r\) gives \(Y_g=r\) identically.

### 4.3 Original denominator, exact packing constant and critical power

The positive quartic activity supplies the already known annealed contraction \(ED_{j+1}\le ED_j\), rather than deterministic domain monotonicity. At one state,
\[
E(V_j^2-V_{j+1}^2\mid\mathcal F_j)
=D_j-E[(V_j-V_{j+1})^2\mid\mathcal F_j]\le D_j.
\]
Summing with the original \(V_0^2\) gives
\(E(1-v_m)\le E(1-v_m^2)\le2m\delta_0\).
Therefore \(Ef_j\ge p_g-2j\delta_0\), and
\(E g(K_j)=E(f_j/v_j)\ge Ef_j\), with the stated cemetery rule.

If every disjoint family obeys \(\sum_i g(K_i)\le k\), then
\[
k\ge\sum_{j\ge0}(p_g-2j\delta_0)_+
\ge\int_0^\infty(p_g-2t\delta_0)_+\,dt
=\frac{p_g^2}{4\delta_0}.
\]
This proves PB2/PB25 and the constant \(1/4\). The budget may be fractional when \(g\) is the already averaged independent-mark test; \(\sum_zp_z\) is a deterministic disjoint-family bound.

At the inherited selected radii,
\[
\chi_R\asymp R^3h_R,\qquad
h_R\ge cR^{-3/2},\qquad
a_R=(R+1)/\chi_R.
\]
The pair-plus-vacuum contact quantile gives, for fixed \(\lambda>0\),
\[
p_{R,\lambda}\ge c(1-e^{-b\lambda}),\qquad
k_R(\lambda)=|\Pi_R|(1-e^{-\lambda a_R}).
\]
The extension to the **same full Gaussian source** is valid. Its variance is comparable to \(R^3\chi_R\); its original ordered-pair mass on the two opposite blocks is at least
\(cR^6h_R/(CR^3\chi_R)\ge c'>0\).
Restricting that positive sum for a lower bound changes no source or denominator.

The first-visit identity gives
\(E_Q|K\cap\Pi_R|=V_R^{-1}\sum_{\Pi_R}F_R(z)^2\le C/a_R\).
For the Gaussian, \(F_R(z)\le C\chi_R\) follows from a Gaussian shell sum and \(\chi_{LR}\le CL^3\chi_R\). The latter follows by cube covers and the \(L^2\) triangle inequality, together with \(\Gamma_R^2\asymp R^3\chi_R\). Thus \(p_{R,\lambda}\le\min(1,C\lambda)\).

These bounds verify both
\[
C_R(\lambda):=\frac{p_{R,\lambda}^2}{4k_R(\lambda)}
\asymp_\lambda \frac{\chi_R}{R^3}
\quad(\lambda>0\text{ fixed})
\]
and
\[
\sup_{\lambda\ge0}C_R(\lambda)
\le C\frac{\chi_R}{R^3}\le C/R\longrightarrow0.
\]
For the second inequality split \(\lambda\) into \((0,1]\), \([1,a_R^{-1}]\), and \([a_R^{-1},\infty)\). The respective bounds are
\(C\lambda/(a_RR^2)\), \(C/(a_R\lambda R^2)\), and \(C/R^2\).
This also excludes an improvement by a scale-dependent \(\lambda_R\) **within this certificate**. It does not upper-bound the true \(\delta_R\).

The power is already supplied by the earlier source-star lower bound. The useful addition is the capture martingale and the exact accounting of its capacity cost.

### 4.4 Quartic clearing and comparison with the 8f–240 developments

The positive quartic activity has exterior weight \(W_{A\setminus T}\) and factor two. Its normalized law \(\mathcal R_{w,A}\) is the complete component of the **two original sourced currents conditioned to join**, with all four formal labels retained. It is not \(Q_w\) and has no newly attached vacuum pair.

Repeating the complete vacuum-record exchange proves
\[
E_{\rm vac}D_{D_B}
=D_A\,\mathcal R_{w,A}(T\cap B=\varnothing).
\]
The normalized form is
\[
E_{\rm vac}\!\left[(V_{D_B}/V_A)^2\delta_{D_B}\right]
=\delta_A\,\mathcal R_{w,A}(T\cap B=\varnothing).
\]
The squared remaining-variance factor cannot be removed. The existing two-mark plane contact theorem is not a contact theorem for this conditioned quartic law.

This agrees with the 8f fixed-source query bounds and the 240 variation audit: a positive double-vacuum clearing loss is not a macroscopic one-step free-deletion loss; contact selection retains its exact law and variance tilt; and the quadratic-jump estimates from mixed annealed contraction give upper control, not a lower fourth amplitude. PB's cumulative original-history identity adds a new description but does not reverse any of those inequalities.

For critical exhaustion, fix \(R,\lambda\) and the finite marked plane first. Compact sources stay fixed; a full Gaussian is only restricted to the growing free outer box and its deterministic \(\ell^1\) tail controls fixed moments. The inherited fixed-endpoint component-finiteness input is needed to identify actual complete-component avoidance, as PB explicitly records. PB44 only passes the expectations and probability lower bounds of separately defined finite-box full-lifetime variables; it constructs no infinite-lifetime Gaussian deletion chain. Only then are selected \(R\)'s sent to infinity.

## 5. CL: deterministic actual contact noise and exact OS preservation

### 5.1 Local covariance mixing makes the innovation coefficient deterministic

For a bounded real cylinder function \(f\), put
\(c_x(f)=\operatorname{osc}_x(f)/2\) and \(L_f=\sum c_x(f)\sigma_x\).
Both \(L_f+f\) and \(L_f-f\) are increasing. Adding FKG for the two opposite-sign pairs gives
\(\operatorname{Cov}(f,g)\le\operatorname{Cov}(L_f,L_g)\);
adding the same-sign pairs gives the negative bound. Thus
\[
|\operatorname{Cov}(f,g)|
\le\sum_{x,y}c_x(f)c_y(g)G(x-y).
\]
This proves CL5 for arbitrary signed cylinder observables, not merely increasing ones. Translates of fixed local functions therefore have covariance bounded by \(C(1+|x-y|)^{-1}\). No association theorem for bond variables and no sublattice-ergodicity implication is needed.

For weighted periodic sums with coefficients \(O(N^{-3}(1+|x|/N)^{-8})\), the total variance is \(O(N^{-1})\):
\[
N^{-6}\times O(N^3)\times O(N^2)=O(N^{-1}),
\]
because the convolution of that weight with \((1+|x|)^{-1}\) has supremum \(O(N^2)\).

The actual source is
\(Q=P K\), \(K_i(x)=[B_i(x)+B_i(x-e_i)]/2\), with normalization \(N^{-3/2}\).
The common finite conditioning set consists of the three orientation families of two-site blocks, anchored at \(12z+4ie_0\), with \(|12z|_\infty\le N^2\). Distinct endpoints are separated by at least three lattice units. No Hamiltonian or observable edge joins two block interiors.

Conditional on the exterior, finite-set DLR makes these blocks independent. The conditional law of one block depends on its own ten exterior neighbors; those neighbors lie outside every selected block. Consequently its conditional expectation with respect to the large common exterior is the same local function as conditioning outside that individual block. This is the essential support fact for CL14 and the later OS assertion.

The exact coefficient of the positive directional bond is
\[
\frac12N^{-3/2}
\{(Ph)_j(x/N)+(Ph)_j((x+e_j)/N)\}.
\]
Collecting touching edges gives the innovation as a finite sum of block polynomials that are independent and centered conditional on the common exterior. The block of orientation \(i\) has eleven distinct touching edges, three in direction \(i\) and four in each other direction.

For its conditional covariance matrix \(T_i\), the leading coefficient is
\[
\mathsf C=12^{-3}\sum_i ET_i,\qquad P\mathsf CP=\tau P.
\]
The scalar conclusion uses cubic permutation symmetry of the actual state and equal sublattice densities. It does not assume the periodic geometry itself invariant under every permutation.

The two-site conditional density dominates \(e^{-24\beta_c}\) times the uniform four-state law. Its trace-free directional polynomial has form \(u_i st+a s+b t\); the three Walsh components are orthogonal under the uniform law. Minimizing over the centering constant gives a conditional variance at least \(e^{-24\beta_c}u_i^2\). Hence
\[
\tau\ge12^{-3}e^{-24\beta_c}>0.
\]
This lower mechanism is inherited from CN. The new conclusion is that the **full limiting conditional covariance**, not just a uniformly extractable lower part, is deterministic and scalar.

The per-block coefficient Taylor error gives a total deterministic \(O(N^{-1})\) covariance remainder. The centered local-matrix sum has variance \(O(N^{-1})\) by CL5–CL8, and the mean is a sublattice Riemann sum. Therefore
\[
\|V_N(h,g)-\tau\langle Ph,Pg\rangle\|_2=O(N^{-1/2}),
\qquad EV_N(h,g)=\tau\langle Ph,Pg\rangle+O(N^{-1}).
\]
The growing cutoff \(N^2\) only begins the omitted physical Schwartz tail at order \(N\). It does not replace the weighted number of sites \(O(N^3)\) by \(O(N^6)\).

### 5.2 Full real-scale law, moment and joint-independence scope

The centered block summands obey deterministic envelopes
\(d_e=O(N^{-3/2}(1+|b_e|/N)^{-4})\), with
\[
\sum d_e^2=O(1),\qquad
\sum d_e^3=O(N^{-3/2}),\qquad
\sum d_e^4=O(N^{-3}).
\]
Conditional independence gives a uniform sub-Gaussian moment generating function for each fixed innovation test. The product characteristic-function Taylor remainder is \(O(N^{-3/2})\). Combining it with the preceding self-averaging yields the CL26 \(L^1\) conditional-characteristic error \(O(N^{-1/2})\), uniform after multiplication by every bounded observable of the **moving** exterior sigma-field.

The common random distributions are defined coefficientwise using this same conditioning set for every Schwartz test. HQ's ordinary second-moment bound gives negative-Hermite-space compact containment; the source's stated Hermite \(p_{4,0}\) bound follows by weighted \(H^2\) embedding and at most six creation/annihilation operations. Thus the full innovation field converges in the strong Schwartz dual, along **all real \(N\to\infty\)**, to white noise of intensity \(\tau P\). Conditional sub-Gaussian bounds give convergence of every fixed mixed innovation moment.

On a residual law subsequence, the same conditional characteristic estimate makes that white noise independent of the whole residual field. Under the microscopic magnetic coefficient condition
\[
N^3\lambda_N^2\to0,
\]
the magnetic field can first be replaced by its common-exterior conditional mean in \(L^2\), with squared error at most \(CN^3\lambda_N^2\). This holds for arbitrary real signed \(\lambda_N\). It yields independence from the entire pair of any existing magnetic law and the contact residual law. No existence or uniqueness of a magnetic scaling law is thereby proved. No high moments of the residual or original contact field are obtained.

This directly refines the previous CN/BN factor interface. It does not depend on WN, SM, or a magnetic fourth-amplitude premise.

### 5.3 Exact separated response, and what the projection does not preserve

Every block innovation \(\xi_e\) is orthogonal to every integrable observable measurable outside that individual block. For a compact source test at a fixed positive physical gap from a native reflection plane, all active blocks and the neighboring spins entering their local conditional means are strictly in the positive half-space at large \(N\). Inactive distant blocks add no nonlocal dependence.

Thus the original contact source, its conditional mean and innovation are all actual positive-half cylinder functions. Every reflected positive-half cylinder is measurable outside each active block. Therefore
\[
E[(\theta F)\mathcal E_N(h)]=0,
\qquad
[\mathcal M_N(h)]_\theta=[\mathcal Q_N(h)]_\theta.
\]
This is a finite-scale identity in the original RP algebra. No reflection property is imposed on a punctured or conditioned Gibbs measure, and the periodic blocks need not be reflection invariant. The exact statement is restricted to compact positive-gap tests; it is not an unrestricted claim for every two-sided Schwartz support.

Multiplying back by \(N^{3/2}\) gives the same unnormalized source identity. The raw symmetric-source squared OS norm remains \(O(N)\), exactly as before. Removing an OS-null innovation does not improve it or make a zero response nonzero.

The residual is a weighted sum of bounded local spin functions. It generally is **not** a linear nearest-neighbor bond perturbation. Hence equality of separated linear pairings does not imply equality of finite source tilts, higher responses, a stress tensor or a Ward identity.

### 5.4 A second family and the still-open residual UI

Translate the periodic family by \(4e_1\). The second-coordinate residues of the two endpoint families are \(0,1\) and \(4,5\) modulo twelve, so their minimum cyclic separation is three. There are again no Hamiltonian edges joining distinct block interiors. The union innovation is exactly the sum of the two original innovations, and the two pieces are orthogonal and conditionally independent given the union exterior.

Translation invariance gives each piece intensity \(\tau\). The **prelimit** variance identity and HQ therefore imply
\[
\kappa\ge2\tau,\qquad
\kappa-\tau\ge\tau>0.
\]
The first residual equals the union residual plus the second innovation. On every existing first-residual law subsequence, take a further subsequence for the tight union residual. CL26 gives
\(Y\stackrel{\rm law}=Z+W_\tau'\) with independence. First moments pass by uniform \(L^2\) bounds, and second-moment upper bounds pass by Portmanteau. Therefore CL38a correctly gives
\[
\tau\|Ph\|_2^2
\le\operatorname{Var}Y(h)
\le(\kappa-\tau)\|Ph\|_2^2.
\]
The upper relation is not a covariance equality. Every first-residual law is nonzero, but its remaining component \(Z\) is not identified.

Because the innovation has all uniformly bounded fixed moments,
\[
\{\mathcal Q_N(h)^2\}\text{ UI}
\iff
\{\mathcal M_N(h)^2\}\text{ UI}.
\]
The pointwise truncation inequality in CL39 is valid; the \(L^p\) equivalence for \(p>2\) follows by the triangle inequality. Neither direction supplies the missing condition. The rare-tail Gaussian calibration is a valid abstract warning, not an Ising counterexample. Finite additional projections do not establish an admissible infinite removal of the full contact coefficient.

## 6. What can enter the next own-unit state

The following source-aware statements are supported by this audit:

- The exact original \(Q_w\) loop compensation remains open. AT provides a rooted version, a nonnegative bond-interpolation expression for its partition weight, and a correctly measurable finite short-bridge sufficient event.
- A positive independent-plane clearing loss transfers to a bounded martingale's positive terminal capture under the actual source-deletion history. The supplied mark-counting conversion gives no positive limiting fourth amplitude and no bounded deletion horizon.
- The contact-field projection produces deterministic actual white-noise innovations with full real-scale law and fixed-moment convergence, preserves all separated linear OS pairings exactly, and leaves a nonzero unidentified contact residual. It strengthens the previous abstract Gaussian-factor description without resolving ordinary square UI or the stress-response gap.

Nothing in these three branches contradicts SM's new full mask-adaptive **linear** prediction limit. Conversely CL's finite-block contact projection is a different conditioning experiment from SM's sparse plane spin record. Their conditional means and Gaussian noises must not be identified.

The six peer files do not establish the positive \(A=-\kappa_4(X,Y,Y,Y)\) needed for WN's strict cubic gain, do not identify all microscopic plane information with the macroscopic trace, and do not solve the original fixed-power, unique non-Gaussian conformal-limit problem. These remain the correct next-state boundaries.

No exact-checker script was executed or independently recounted in this audit. The finite identities above were established by the displayed algebra; the source checker counts remain the source authors' reported calibration. No new numerical experiment or unrelated remote follow-up was pursued.


## Publication adoption and reading record

The root read all 440 lines of the frozen source memo. Its exact prepublication identity is SHA256 0d9a153b11771b87e978cf203dbed3f7c7c72c199511e8d99ea1bd3a9891c526, Git blob 65f3991f999bab5087179eb34d635b000749e9e3. All preceding mathematical text is preserved; only the explicitly listed problem-link relocation, if applicable, and this adoption note differ. Scratch paths in the historical text identify the investigated byte objects, not permission to edit another unit. Fixed repository commits and blobs remain the source references.

AT/PB/CL 的固定来源、完整新增证明和必要依赖范围；不将 augmented overlap、删除 source mass 或 OS-null 创新改写成实际正四点幅度。

Fixed source boundary: https://github.com/TheorySwampland/ising-model/tree/51ea0d8c3636658305fb05c16408190c48a5e922 . Later peer changes are not silently folded into this frozen reading.
