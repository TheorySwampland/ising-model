# Independent review of the strength-uniform Binder cubic extension

Publication note: the entire frozen 109-line independent review is reproduced unchanged below, with only this note added. Frozen SHA256 79590328ec497d4e41a8484071c4688de977c7767d23706f57b13eae0fa342e1; Git blob 77f22602d0977982e73a1019b6ce404b674ffd6f; 11,260 bytes. The adopted [author text](strength-uniform-binder-cubic.md) changes only status and historical cache/provenance wording.

2026-10-07 UTC. Unit Ising 3.3.3. Reviewer: root. Author: audit_current_mixing. The complete 211-line frozen author manuscript and all of FA1–FA8 were read and independently reconstructed. The author file and every peer source were left unchanged.

**Decision: accepted; no mandatory mathematical or source correction found.** The result removes BCU's lower observation-strength restriction on exactly its original susceptibility record set. It retains the same Gaussian bulk target, rational independent Bernoulli probabilities, original covariance normalization, complete mask-adaptive cubic class and complete linear elimination. It does not supply any positive amplitude or an all-real-scale Binder-sensitive theorem.

## 1. Exact identities and source scope

Author: audit-mixing/factorial-strength-extension/strength-uniform-binder-cubic.md; 15,933 bytes / 211 lines; SHA256 1a73639aaa38e07d79a1f6fa18a1f58366df1a799824e7c73087c070b0121d03; Git blob 1addca65fd23b6675731b0f8ba7598402c1b319d.

Root read both complete peer texts at fixed 23d8f4eb6433e3a8f78d2b8a796b7cb9e176c735:

| Source in Ising 3.3.1 | Exact identity | Review scope |
|---|---|---|
| work/full-mask-far-row-factorial-budget.md | 9,790 bytes / 277 lines; SHA256 f89e8d1899603dacf1f209f5ca1abf093f7c26bb6f2f57134346609193c4e196; blob 9697bc826cd3bc51b40f279da1c8e077bfb47168 | All FB1–FB14, finite/countable proof, source attribution and limits. |
| work/review-full-mask-far-row-factorial-budget.md | 12,654 bytes / 168 lines; SHA256 40ba346801fa18ba77a5e0161c9a5aa67a2f708294cfa856ce5dadaf9cdbc09e; blob 598be03f9ad443d352e9c6f6755f73c36b0c23da | Complete review, including the separately retained FC good-mask limitation and upstream scope. |

The peer dates its work 2026-10-08 in Asia/Shanghai; this note's date is UTC. No inconsistency in the fixed commit identity is inferred from that timezone difference.

Root authored and previously read back all 304 frozen BCU lines, read its complete non-author review, and reviewed the exact publication-only diff when publishing 995e3259167d8cbda3e8b6b28ae0d73178d0737a. The 311-line published BCU is 20,540 bytes, SHA256 87bed7a10439cc52be6fe743a9c71caaa49107313a3eb27f0ea75d17fc6050c1, blob fe18197ec4188a365584950d4d4101d1eaa21055. Its complete good-mask section, BCU18–BCU23, was directly reread for this extension. The fetched published copy matches the local published file exactly. The new author itself reread all 311 published lines.

The existing FC, DS, Gaussian-potential and strict-susceptibility source chains remain in force. This review does not relabel a prior historical primary audit as a new full paper reading. The new peer input used here is the explicit independent-Bernoulli factorial estimate and its original-mask application. Its elementary calculation is reconstructed below rather than inferred from peer acceptance labels.

## 2. Exact factorial remainder and the countable endpoint

For independent bits ξ_j and weights 0≤a_j≤1/s, put Z=Σa_jξ_j, b_j=e^(sa_j)−1 and A=Σp_jb_j. A finite product gives exactly

\[
H_2=e^{sZ}-1-\sum_j\xi_jb_j
=\sum_{|J|\ge2}\prod_{j\in J}\xi_jb_j\ge0.
\tag{RFA1}
\]

The indices in each subset are distinct. Thus the second-power strength factor is obtained from a genuine factorial remainder. The ordinary remainder e^(sZ)−1−sZ would contain a one-index contribution and is not interchangeable with RFA1.

Convexity on [0,1] gives b_j≤(e−1)sa_j, hence Σξ_jb_j≤(e−1)sZ and A≤(e−1)sα. The scalar inequality 1+(e−1)x≤e^x/2 holds at x=3 and has positive difference derivative thereafter. When sh≥3, the event Z≥h therefore implies H_2≥e^(sh)/2.

Independence gives EH_2=∏(1+p_jb_j)−1−A. The product is at most e^A, and the Taylor coefficients satisfy e^A−1−A≤A²e^A/2 for A≥0. Markov's inequality cancels the two factors 1/2 and yields

\[
P(Z\ge h)\le A^2e^{A-sh}
\le(e-1)^2s^2\alpha^2e^{-sh/2},
\quad 0<\alpha\le h/[2(e-1)].
\tag{RFA2}
\]

For countably many sites, EZ<∞ implies Z<∞ almost surely, and Σξ_jb_j<∞ almost surely. The nonnegative subset expansions of H_2 increase under exhaustion and their expectations remain bounded by A²e^A/2. Their limit is exactly RFA1 with the full sums. Monotone convergence proves the same expectation identity/bound; the pointwise threshold estimate applies directly to the limit. This covers Z=h without assuming that it is the union of finite strict-threshold events. No assumption Σp_j<∞ is needed for this abstract lemma.

## 3. The original full-mask event has the missing strength powers

The observation probabilities remain π_x=(αw_x/λ)/(1+αw_x/λ). Using only π_x≤αw_x/λ and the actual global potential F_z≤λ, every far row Z_z has mean at most α. With L=ceil(N^(1/12)), s=L/C0, C0≥K from the original infrared bound, every far covariance weight is at most 1/s. Take h=η/4 and a fixed α0≤η/[16(e−1)], also small enough for the existing good-mask constants.

The condition sh≥3 is then satisfied on one sufficiently large real-N tail independent of α. RFA2 bounds every far-row probability by Cα²L²e^(−cL). The bit ξ_z at the candidate root does not occur in its far row, so the selected-root union bound retains exactly Σ_zπ_z≤αW/λ. Its far contribution is therefore

\[
C\alpha^3\frac{WL^2}{\lambda}e^{-cL}.
\tag{RFA3}
\]

For the near event, count ordered triples consisting of a selected root and two other distinct selected sites in its L-ball. The original independent probabilities give at most C(αW/λ)(αL³/λ)². Relaxing the remaining neighbor sum to include repeats only enlarges that nonnegative bound; it does not change the already assigned distinct-index probabilities.

Outside this near failure, there is at most one selected near neighbor. Its covariance is at most 1−η. If every selected-root far row is at most η/4, the full off-diagonal row is at most 1−3η/4, strictly below q0=1−η/2. Thus

\[
P(\mathsf G^c)\le C\alpha^3
\left[\frac{WL^6}{\lambda^3}+\frac{WL^2}{\lambda}e^{-cL}\right].
\tag{RFA4}
\]

This is the same unforced full-mask event used in BCU. No feature deletion, conditioning on a forced tuple, or alteration of a mask bit is introduced. It holds also on every finite observation restriction. In the application Σπ_x<∞, so the full mask is finite almost surely, separately from the more general countable lemma.

The scale powers are exactly WL⁶/λ³≤CN^(−1/2) and WL²/λ≤CN^(11/6), using W≤CN³ and λ≥cN^(4/3). They use the same real-scale threshold for all positive α≤α0. This verifies FA6 with its claimed supremum in α.

## 4. The good-mask calculation genuinely precedes the old strength floor

It is necessary to reopen the proof, because subtracting an old bad-event upper bound from an upper bound on the total would be invalid. The author does reopen BCU18–BCU23, and root independently checked those exact lines.

On the good event, the complete linear regression coefficients satisfy |b|≤(I−C_B)^(−1)F≤λ/(1−q0); their signs are unrestricted. The residual at each distinct unordered triple S is −U_X(S)+Σ_{ℓ∈B}b_ℓU(ℓ,S). The complete cubic Schur lower bound then controls the increment by a model constant times the sum of its squared residuals. The good indicator is discarded only from the resulting nonnegative sums after the coefficient bound is applied.

The source part contributes Cα³Vδ^(8/13). For regression indices outside S, the exact second moment splits into the square of the mean and Σ_{ℓ∉S}π_ℓ(1−π_ℓ)U(ℓ,S)². These yield, respectively, Cα⁵Vδ^(8/13) and Cα⁴λ². The last estimate uses the four-label square bound including all physical repeats; the repeated outside index is selected with a single probability π_ℓ.

Regression indices inside S are treated separately, using U(i,i,j,k)=2G_ijG_ik and the weighted bubble bound. They give Cα³WN²/λ. Every feature bit is counted once. The three-part square inequality covers cross terms without any independence claim involving the good event. No step uses α≥N/λ.

After dividing by α³V and using V comparable to Wλ, the true good-mask bound is therefore

\[
\frac{E[1_{\mathsf G}\Delta_B]}{\alpha^3V}
\le C\left[(1+\alpha^2)\delta^{8/13}
+\alpha\frac\lambda W+\left(\frac N\lambda\right)^2\right]
\tag{RFA5}
\]

for every positive α≤α0 on the same BCU record scales. In particular the repeated outside index leaves αλ/W, which vanishes uniformly in that interval, rather than a reciprocal-α error.

On bad masks, Δ_B≤V. Combining RFA4 and RFA5 proves FA8 exactly. Its remaining terms satisfy αλ/W≤CN^(−1), (N/λ)²≤CN^(−2/3), WL⁶/λ³≤CN^(−1/2), and WL²e^(−cL)/λ≤CN^(11/6)e^(−cN^(1/12)). On a common fixed tail the last is at most CN^(−1/2). This proves FA3 uniformly for the full interval 0<α≤α0.

The peer's caution about FC is correct and compatible with this theorem. FC's coarser general-target calculation has a genuine α²N/λ term; the factorial lemma alone does not remove it. BCU uses a separately proved same-Gaussian-source tensor budget and separately treats each collision. This review accepts the combination with BCU, not an unproved all-strength statement for arbitrary different targets.

## 5. Complete class, limits and final boundary

All covariance and source parameters are those of the original critical infinite free state. The finite spin/current identities are inherited through fixed finite source/observation free-box limits, then the Gaussian source through its deterministic summable tail. The source-dependent spatial record bounds are applied only in that original infinite state, without a finite-box susceptibility lower assumption.

At fixed N and α, couple finite observation restrictions to one full independent mask. Its selected set is finite almost surely, so the polynomial spaces and the original-covariance good indicator eventually agree exactly. Since 0≤Δ_B≤V, dominated convergence passes the inequalities to the complete class. Arbitrary mask-dependent coefficients are covered by the direct sum of these finite-mask projection problems; no coefficient smoothness or norm bound is added.

The common N threshold and the resulting inequality are uniform in positive α after this construction. This permits any strength sequence α_N∈(0,α0], however rapidly it decreases. It does not assert a uniform rate of free-box convergence or interchange a zero-strength endpoint with that limit.

The susceptibility record set remains exactly the one in BCU. The all-real scope of the bad-mask lemma does not make the Binder-sensitive tensor estimates all-real. Nor is intersection with an arbitrarily prescribed Gaussianizing sequence guaranteed. A positive normalized cubic-gain lower bound on these same records would imply a positive Binder lower bound, but none is provided. Complete posterior tails, fixed-power field convergence and SCT remain open.

No numerical checker was used to certify the asymptotic estimate. Exact author/source identities, direct mathematical reconstruction and the previously published BCU proof supply the verification.
