# Complete nonauthor review of the forest square-root defect bound

Reviewer: root, Ising 3.3.3. Date: 2026-10-08 UTC.

**PASS, zero required mathematical or source corrections.** This review covers the complete frozen FD manuscript, FD1–FD13 and all limiting, degeneracy and scope statements. It is one complete nonauthor review of the new comparison. It does not independently recertify the whole earlier tree-threshold asymptotic or prove a linear or weak-observation budget.

The reviewed main body is exactly 12303 bytes / 185 LF / 0 CR, SHA256 **238afa0a015c456f4ad9a4426ef07615e1a9d6078f4932fe0cdd32922127190d**, Git blob **f18b57ec1858485cad5df94b0553c813ff60f67a**. The author freeze has SHA256 **0dbe3e1bf017ec88f390099f89476e3d66c834fde2ae02995321e40e424ec817** and binds eight payload objects. Every payload identity and the freeze identity were independently recomputed. No mathematical program was run.

## 1. Review role and source depth

foundation_audit authored the new three-pairing summation and square-root argument. Root requested a broad-source investigation, had earlier suggested an inherited source-path representation subsequently identified in peer336 T3–T15, received the FD candidate formula before freeze, and requested a self-contained frozen note. Root did not contribute the new quartet identity, its full-source summation or the Jensen comparison, and did not send the author a mathematical correction. The earlier source-path suggestion and pre-freeze announcement are disclosed; this review does not pretend that contact began only at the final frozen file.

Root read the entire 185-LF main manuscript, its complete 116-LF source ledger and 88-LF author freeze. For the direct ancestor, root read query-even-mode.md LF 1–232 at blob e62a8bab400d111baa5b38b9b420a122568458d1, which includes all T3–T15 and their source-normalization discussion. Root also selected tree-threshold-appendix.md LF 440–472 at blob dea0b68b5099ec6776154a55102e3f0f0e6ecc21, including A24–A25, to verify the quoted prior asymptotic constants and their conversion. An earlier 36-LF author intake memo had already been read. The other source bodies were authenticated as full byte objects, not newly read in full by root. The author's complete six-body reading and the earlier reviewers' work are their own source acts; they are not transferred to this reviewer.

The new theorem is checked below by reconstructing the exact finite law and the new finite combinatorial summation. The earlier threshold asymptotic is contextual evidence, not a proof premise for FD2. No old checker, graph scan or moment-recursion code was read or executed for this review.

## 2. Actual forest allocation and the fixed source prior

For each free tree component the spin root is fair, and the spin edge products are independent with means g_e=tanh J_e. With an independent replica, allocation edge products η_e=q_xq_y remain independent, with means g_e² and plus probabilities p_e=(1+g_e²)/2. Distinct component roots are independent and fair.

Conditioning on the entire allocation gives the first replica edge coupling J_e(1+η_e). Therefore its conditional pair correlation along P_ab is exactly

\[
 \prod_{e\in P_{ab}}\frac{2g_e}{1+g_e^2}
       \mathbf1_{\{\eta_e=1\}}
 =G_{ab}\prod_{e\in P_{ab}}\xi_e,\qquad
 \xi_e=\frac{1+\eta_e}{1+g_e^2}.
\]

Both sides vanish across a zero-coupling edge. No division by G_ab is used. A diagonal pair contributes the empty product one. Across distinct tree components the original and conditional correlations are zero.

The original ordered source prior

\[
 \pi(a,b)=w_aw_bG_{ab}/V
\]

is a probability measure because V is exactly the sum of its nonnegative numerator. It is never changed when the auxiliary connector parameter s is introduced. Replica symmetry identifies the even target with E[X²/V|q], hence

\[
 m=\sum_{a,b}\pi(a,b)\prod_{e\in P_{ab}}\xi_e .
\]

This verifies the inherited path representation with every original source term, including repeats. The hypothesis w≥0 is essential for the positive probability average used later.

For two source paths, Eξ_e=1 and Eξ_e²=p_e^{-1}. Independence therefore gives E m²=E_{\pi\otimes\pi}B and Var(m)=E(B−1). This step alone would not give the asserted defect bound: B can be arbitrarily large on individual long overlaps.

## 3. The exact deficit connector identity

Let d=E[XY/V|q]. The same conditional path formula contains the additional q_a for the first endpoint; whenever its path term is nonzero the two endpoint q signs coincide. In the product of two such path terms, all allocation edges on P∪Q are forced plus. If the paths are in the same tree, the unforced edges between their source roots are precisely their shortest connector. Averaging the root-sign product supplies ∏_K g_e². If the paths belong to distinct components, independent fair component roots make this expectation zero. Thus

\[
 Ed^2=E_{\pi\otimes\pi}(BH_r).
\]

The color identity used to identify this with the physical deficit can also be reconstructed directly. Write P=(X+Y)/2 and Q=(X−Y)/2. Conditional on the complete allocation, the σ interactions across opposite q colors vanish, so the plus and minus spin systems are independent and have zero means. It follows that

\[
 E(fg)=\frac4{V^2}E(P^2Q^2)
 =\frac{EX^4-V^2}{2V^2}=1-\delta .
\]

Here f=2E[P²|q]/V and g=2E[Q²|q]/V. Since m=(f+g)/2 and d=(f−g)/2, this proves δ=Ed²−Var(m), with no change of replica law.

If the paths share any edge they meet, so H_r=1. If they do not meet they share no edge, so B=1. Shared-vertex but no shared-edge paths have both values one. For paths in different components B=1 and H_r=0. In every case (B−1)(H_r−1)=0. Subtracting the last two identities consequently gives

\[
 \delta=E_{\pi\otimes\pi}H_r,\qquad 0\le\delta\le1 .
\]

This is precisely the earlier T14 mechanism, correctly attributed. It is not a new definition of the physical deficit.

## 4. The undivided quartet formula

The crucial new use of the old identities is FD8. It must be checked before the source average, since changing to an arbitrary distribution of long paths would lose the result.

For four labelled terminals in one tree, their minimal connecting subtree has four possibly empty terminal arms and a possibly empty central path. This description remains valid when terminals coincide or lie at an internal branch: append only formal zero-length arms at that vertex. These formal labels change no physical edge, coupling or probability. After relabelling terminal positions, one partition joins the two terminals on each side of the central path, and the other two cross it.

Let A_0 be the product of correlations on the four arms, and along the central path put z=∏g_e, R=∏p_e^{-1}, S=∏s_e=z²R. For a nonempty central path the within-side partition has W=A_0, B=1 and connector values H_r=z²,H_s=S. Each crossing partition has W=A_0z², common-edge factor R, and H_r=H_s=1. Therefore

\[
 \sum_{\gamma}W_\gamma(B_\gamma-1)
 =2A_0z^2(R-1)
 =2A_0(S-z^2)
 =2\sum_\gamma W_\gamma(H_{s,\gamma}-H_{r,\gamma}) .
\]

The factor two is the number of crossing partitions, not an ordered-pair multiplicity inserted afterward. The formula has no correlation denominator. If A_0 or z vanishes because of a zero edge, it remains the same identity.

When the central path is empty, every partition's two paths meet and no positive-length common arm is shared within that partition. The correlation products have R=S=z=1, and both sides vanish. This includes one marked vertex, a four-way branch, and terminal coincidences with zero-length arms. For example, two copies of each of two vertices have two singleton within-side paths and two identical crossing paths; the same nonempty-central-path calculation applies.

If the terminals span multiple forest components, every partition with nonzero W pairs within components. Its two paths then lie in different components and have B=1,H_r=H_s=0. The terms with zero W contribute zero by the manuscript's convention. Thus the same undivided identity holds on arbitrary forests.

These cases verify FD8 for every ordered quadruple, not only for four distinct leaves.

## 5. Full source symmetrization and the square-root bound

Multiply the quartet identity by w_{x_1}w_{x_2}w_{x_3}w_{x_4}/V² and sum over all ordered quadruples. A permutation of the four formal positions is a bijection even when some vertex values coincide. Each of the three left partition sums is exactly Var(m); each of the three right sums is exactly E_{\pi\otimes\pi}(H_s−H_r). Thus the common factor three cancels and

\[
 \operatorname{Var}(m)=2(\delta_s-\delta),\qquad
 \delta_s=E_{\pi\otimes\pi}H_s .
\]

No factor from unordered endpoint pairs is missing, and no diagonal source marks have been discarded. The endpoint prior remains computed from the original correlations G at the original couplings J. In particular δ_s is not claimed to be a Binder deficit in a modified Ising model.

For 0≤g≤1,

\[
 g^2\le\frac{2g^2}{1+g^2}\le g,
\]

where the second inequality is g(1−g)²≥0. Along the retained full connector this gives H_r≤H_s≤√H_r, also for empty connectors and for the specified disconnected value zero. Concavity of the square root, under the unchanged probability π⊗π, therefore yields

\[
 \delta\le\delta_s\le E\sqrt{H_r}\le\sqrt\delta .
\]

Combining the two exact steps proves FD2. The complete common-edge product was re-paired before bounding; no linear truncation of that product is being used. No graph-size, degree, source-support or coupling-dependent constant survives.

The argument includes δ=0 and δ=1 without division. Finite nonzero sources have positive diagonal contributions to the deficit, but the theorem does not require a positive uniform floor. Consequently any sequence with δ_n→0 satisfies E(m_n−1)²→0 in its own original law. It is unnecessary to couple the different finite models on one probability space for that assertion.

## 6. Color and observation consequences

Under global reversal of the second replica, m is even and d is odd. Hence Cov(m,d)=0, Em=1 and Ed=0. The color densities satisfy

\[
 \operatorname{Var}(f)=\operatorname{Var}(g)
 =\operatorname{Var}(m)+Ed^2
 =\delta+2\operatorname{Var}(m)
 \le4\sqrt\delta-3\delta .
\]

This checks the coefficient and mean normalization in FD13. These are allocation likelihood densities; no extra source-mark or colored-current record is implicitly being observed.

For an independently randomized channel of q, its even posterior is a conditional expectation of m and L² contraction gives the same upper bound. There is no factor t² from this argument. It therefore does not pay Ct²A, a uniform sparse-mask Taylor remainder, or Cδ. In particular a bound of order √δ does not establish the still-open existence of any finite universal linear constant on forests.

The quoted earlier binary-threshold constants in A25 give

\[
 \frac{\operatorname{Var}(m_h)}{\delta_h}
 \longrightarrow
 \frac{(23-10\sqrt2)/7}{(3+6\sqrt2)/14}
 =\frac{16\sqrt2-18}{3}>1 .
\]

The selected source lines explicitly have δ_h→0. This is a verification of the quoted old formula and algebraic conversion, not a fresh proof or replay of its asymptotic derivation. It is compatible with FD2 and rules out a constant one, not all finite linear constants.

## 7. Actual-model boundary and adoption

The source is general within the finite forest theorem. It is substantially broader than the FSR single-edge source, whose physical δ is at least one half. It includes the known broad leaf-source collapse examples. No smoothness, homogeneity or incident-coupling bound is needed here.

The graph hypothesis remains essential to the proof: free tree spin-edge products are independent, and every quartet has a single central-path description. The original critical cubic graph has cycles. Replacing its law or its source normalization by a spanning tree is not a permitted inference from FD2. No full critical Gaussian-source, non-Gaussian amplitude or conformal-limit claim has been proved by this argument.

Adopt the frozen FD manuscript unchanged with this review. Retain T3–T15, the source-color identities and the threshold/chain examples as prior peer336 results. The complete positive quartet average and its square-root comparison are the new successor calculation; no whole-repository or literature priority conclusion is claimed.

Evidence counts: **one** complete nonauthor FD review; **zero** required corrections; **zero** mathematical programs, scans or checker replays. Eight frozen payload matches and the freeze identity are file authentication only. No source-copy operation or prior review is counted as an additional independent mathematical review.
