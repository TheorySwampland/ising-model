# Nonparticipant review of sparse revelation for a forest edge source

Ising 3.3.3. Reviewer: new_unit_intake. Date: 2026-10-08 UTC. **Verdict: PASS**, for the complete frozen FSR1–FSR17 manuscript and exactly its finite forest, single-edge-source scope. No mathematical or attribution revision is required. This is one complete nonauthor review; source intake and identity authentication are not additional review acts.

The reviewed original is `forest-edge-source-sparse-revelation.md`, 14476 bytes, 242 LF, 0 CR, SHA256 `8c98a59bd9a782a79d4dfa7beb1356699191d7647e46a0467a42966c5fdc1daf`, Git blob `1f53c8372a0a8a733c703e8e6fb2777bd156f2ee`. Its author freeze has SHA256 `2dce2e2578a7773817daa449ee23bc63a818ae036f99e2c80a424259ef9dba6b`. The original and all sixteen freeze-bound objects remain unchanged.

The reviewer did not develop the FSR proof, did not read an unfrozen candidate, and supplied no mathematical suggestion before the author freeze. Published peer LB/AB were read while awaiting that freeze. The author is foundation_audit; transport_review's source-amplitude and final-constant contribution is author-side and cannot be counted as an independent review of this proof. Root arranged this review. The present reconstruction does not count an inherited channel theorem or a read peer review as a newly independent proof of those ancestors.

The result is

\[
 E_J\operatorname{Var}(E[m\mid q_J])\le t^2A/8,
 \qquad \operatorname{Var}(E[m\mid\text{BSC or Gaussian output}])\le t^2A/8.
\]

It applies to every finite free zero-field ferromagnetic forest with finite nonnegative edge couplings, an original nonnegative source on the two endpoints of one edge, any finite observation set, and the stated operator-admissible strengths. It does **not** establish the original cubic critical Gaussian-source budget, a vanishing-defect sequence, or a non-Gaussian conformal limit. The defect of every admitted source is at least one half.

## 1. Original law, source, and the exact allocation statistic

On a free tree, specifying a fair root spin and every edge increment parametrizes configurations bijectively. The weight factors over increments, so they are independent with means \(g_e=\tanh J_e\). Taking the product of two independent replicas preserves independent increments and replaces each mean by \(r_e=g_e^2\). Different forest components have independent fair roots. Thus FSR1 and FSR5 give the exact allocation law, with \(c_{xy}=G_{xy}^2=\prod_{[x,y]}r_e\); no random-current or approximate tree reduction is assumed.

For the adjacent source endpoints \(a,b\), write \(g=\tanh J_{ab}\), \(r=g^2\). Direct original-spin expectation gives

\[
 V=\alpha^2+\beta^2+2\alpha\beta g>0,
 \quad F_a=\alpha+g\beta,
 \quad F_b=\beta+g\alpha.
\]

Conditioning on the complete allocation and substituting \(\tau_x=q_x\sigma_x\) yields a free Ising forest with couplings \(J_e(1+q_xq_y)\). Its adjacent correlation on the distinguished edge is \(2g/(1+g^2)\) on agreement and zero on disagreement. Also the two conditional source squares have the same mean. Expanding the source square therefore gives, exactly,

\[
 m-1=\frac{2\alpha\beta g}{V(1+g^2)}(q_aq_b-g^2)
      =h(q_aq_b-r),
 \qquad
 \ell=h(1-r^2)=\frac{2\alpha\beta g(1-g^2)}V.
\]

This verifies FSR2 and FSR6 under the complete allocation, including observed vertices outside the source edge. If \(g=0\), \(\alpha=0\), or \(\beta=0\), the target is identically one. These cases are covered without dividing by a vanishing source response. Finite couplings ensure \(r<1\); infinite couplings are not part of the theorem even though the final constant is uniform over all finite values.

## 2. The joined output law and its denominator

Remove \(ab\), and let \(U,W\) be the free-half posterior means of its endpoint allocation bits, including the independent erasure masks in each half. Under the product reference law they are independent and separately symmetric about zero. A fair root remains fair in each half, so multiplying by \(1+r q_aq_b\) is exactly the normalized change of the latent law on joining the edge.

Conditional expectation of that density gives the actual output density \(1+rUW\). Applying the same tilt to the root product gives

\[
 E(q_aq_b\mid O_L,O_R)=\frac{r+UW}{1+rUW},
 \qquad
 E(m\mid O_L,O_R)-1=\frac{\ell UW}{1+rUW}.
\]

The masks carry no information by themselves: \(E(m\mid J)=1\). Other forest components are independent of the target and contribute no information. Integrating the squared centered posterior against the **actual** output measure therefore cancels only one of the two denominator factors:

\[
 \mathcal E_m
 =\ell^2 E_0\frac{U^2W^2}{1+rUW}
 =\ell^2 E_0\frac{U^2W^2}{1-r^2U^2W^2}
 \le\frac{\ell^2}{1-r^2}(E_0U^2)(E_0W^2).
\]

The second equality is sign averaging in the product reference law. Its use is legitimate even when either message vanishes. This independently verifies FSR7–FSR8. The proof never treats the joined actual outputs as independent and never bounds a detached inverse normalizer.

## 3. Binary symmetric information combination and edge contraction

For a fair input \(Q\), let two channels be conditionally independent given \(Q\), with each output experiment symmetric under sign reversal. If their individual posterior messages are \(B_1,B_2\), the product of their separate output marginals is a valid reference law. The actual joint output density is \(1+B_1B_2\), and its posterior is \((B_1+B_2)/(1+B_1B_2)\). Under the product reference, the messages are independent and symmetric.

Fix \(x=B_1^2,y=B_2^2\). The contribution after averaging message signs is

\[
 \frac12\left[\frac{(\sqrt x+\sqrt y)^2}{1+\sqrt{xy}}
       +\frac{(\sqrt x-\sqrt y)^2}{1-\sqrt{xy}}\right]
 =\frac{x+y-2xy}{1-xy}\le x+y,
\]

for \(xy<1\). The difference is \(xy(2-x-y)/(1-xy)\ge0\). At \(x=y=1\), agreeing messages determine the input while conflicting messages have zero true mass, giving contribution one. Hence the corner also satisfies the required upper bound. Combining outputs preserves symmetry, and the combined experiment remains conditionally independent of any remaining channel given the input. Finite induction proves the subadditivity used in FSR9.

For a child edge of allocation correlation \(r_e\), conditional expectation through the edge sends the child's posterior message \(B\) to the parent's message \(r_eB\). Both endpoint priors are fair, so the unconditional marginal of the child's output is unchanged in this calculation. Thus its mean-square contribution contracts by \(r_e^2\), not by \(r_e\). All child subtrees are independent conditional on the parent. A reveal at the parent, independent of the latent tree, contributes exactly one when present; otherwise the child channels combine. Consequently

\[
 I_v\le p_v+(1-p_v)\sum_zr_{vz}^2I_z
      \le p_v+\sum_zr_{vz}^2I_z.
\]

Induction from the finite leaves gives FSR10. Applying it separately to the two free halves yields

\[
 E_0U^2\le tS_a,\quad E_0W^2\le tS_b,
 \qquad S_a=\sum_{x\in I\cap L}u_x^2c_{ax}^2,
 \quad S_b=\sum_{y\in I\cap R}u_y^2c_{by}^2.
\]

The summands contain \(c_{ax}^2=G_{ax}^4\). Arbitrary degrees, nonuniform couplings, remote observation vertices, zero probabilities, and empty observation halves cause no change to this argument.

## 4. Operator normalization, original response budget, and the constant

The allocation covariance is positive semidefinite, and the diagonal of \(M\preceq\mathrm{Id}\) gives \(u_i^2\le1\). Thus every reveal probability \(tu_i^2\) is allowed. Deleting the distinguished edge does not change the marginal allocation law within a half, so \(M_L\) is also its free-half weighted covariance matrix. For every real vector \(v\) on the observed part of that half,

\[
 (v\cdot(u_xc_{ax})_x)^2
 \le \operatorname{Var}(q_a)\operatorname{Var}\left(\sum_xv_xu_xq_x\right)
 =v^TM_Lv\le\|v\|_2^2.
\]

This is covariance Cauchy–Schwarz followed by a principal-submatrix bound. It requires no membership of \(a\) in the observation set and no inverse covariance. Taking the Euclidean dual norm proves \(S_a\le1\), and likewise \(S_b\le1\), exactly FSR12.

Original-spin correlation factorization gives \(G_{bx}=gG_{ax}\) on the \(a\)-half. Therefore \(F_x=F_aG_{ax}\) there; on the other half \(F_y=F_bG_{by}\), and unrelated components have zero response. It follows that

\[
 A=A_L+A_R,\qquad
 A_L=F_a^4S_a/V^2,\quad A_R=F_b^4S_b/V^2.
\]

The original source, variance, and response are retained throughout. Write

\[
 k=\frac{\ell^2}{1-r^2}
 =\frac{4\alpha^2\beta^2g^2}{V^2}\frac{1-g^2}{1+g^2}.
\]

The inequalities \(F_a^2\ge4g\alpha\beta\) and \(F_b^2\ge4g\alpha\beta\), together with \((1-g^2)/(1+g^2)\le1\), give \(k\le\min(F_a^4,F_b^4)/(4V^2)\). Because both \(S_a,S_b\le1\),

\[
 kS_aS_b\le\tfrac14\min(A_L,A_R)\le A/8.
\]

Combining this with the actual two-half variance and the two reconstruction bounds proves FSR4 with the stated \(1/8\). This checks FSR3 and FSR11–FSR15, including every zero-response case. The constant is a valid universal upper-bound constant; no optimality claim is needed or made.

## 5. The noisy observations are bounded by the same reveal experiment

Fix all output coordinates other than the one being replaced, calling that common background \(H\). For binary \(Q\), put \(x=E(Q\mid H)\), \(v=1-x^2\), and \(b=\operatorname{Cov}(Z,Q\mid H)\). For \(v>0\), binary regression gives \(E(Z\mid H,Q)=E(Z\mid H)+(b/v)(Q-x)\). Independent new channel noise is also independent after conditioning on \(H,Q\). Thus the gain for the target is \((b/v)^2\) times the gain for \(Q\). If \(v=0\), all gains vanish.

For a BSC of squared reliability \(s\), direct averaging with its two actual conditional output probabilities gives gain \(sb^2/(1-sx^2)\). Since \(1-sx^2\ge v\) for \(s\le1\), this is at most \(sb^2/v\), the gain of revelation with probability \(s\). At \(s=1\) this is exactly complete revelation, including the deterministic-input case handled separately.

For the Gaussian channel \(O_z=zQ+B_z\), the endpoint is sufficient and has the same information as \(\sqrt{s}Q+N\) at time \(s\). Its posterior mean is \(\tanh(\operatorname{atanh}x+O_z)\) for \(|x|<1\), and its innovation equation is \(d\widehat Q_z=R_zdW_z\), where \(R_z=1-\widehat Q_z^2\). Boundedness justifies expectation and differentiation. With \(g(z)=E(R_z\mid H)\), one obtains

\[
 g'(z)=-E(R_z^2\mid H)\ge-g(z),\qquad g(0)=v.
\]

Hence the binary gain is \(v-g(s)\le v(1-e^{-s})\), and the target gain is at most \((1-e^{-s})b^2/v\). This is revelation with probability \(1-e^{-s}\le s\).

For adjacent hybrid experiments, \(H\) has the same marginal distribution because the prior and every other channel are unchanged. Averaging the conditional comparison and using total variance proves the unconditional comparison. A finite sequence of replacements covers all coordinates even when allocation bits are dependent. Independent reveals can then be coupled monotonically in their probabilities, so their explained variance increases with those probabilities. Setting \(Z=m\), \(s_i=tu_i^2\) proves FSR16.

The result concerns squared posterior means under actual output laws. It is not a Blackwell or simulation assertion, and imposes no pair-Ising property on a conditioned allocation. The proof uses no unproved covariance ceiling. FSR §6 includes the necessary argument itself; adopting its corollary does not require declaring all of exploratory ER independently reviewed here.

## 6. Source restriction and bounded attribution check

For \(D=\alpha^2+\beta^2\), \(B=2\alpha\beta\), one has \(D\ge B\ge0\), \(X^2=D+B\sigma_a\sigma_b\), and therefore

\[
 EX^4=D^2+B^2+2gDB,
 \qquad 2V^2-EX^4=D^2-B^2+2gDB+2g^2B^2\ge0.
\]

This proves FSR17 and \(\delta\ge1/2\). A large tree or a distant observation set does not dilute this two-endpoint source defect. It would be incorrect to combine this theorem with an unproved general-source extension to claim the original small-defect bound.

The complete published LB/AB main bodies and their complete reviews were read at the fixed peer336 commit `ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2`. LB8–LB11 already provides the original one-active-edge source, the actual output denominator, and irrelevant-block cancellation. AB3–AB4 and AB7–AB12 extends the source over many independent edge blocks and preserves the normalized average and BSC variance; its decreasing defect comes from independent-block cumulant dilution. Those mechanisms and examples remain attributed to their published sources. They do not contain the arbitrary connected-branch reconstruction/operator step checked above, while their general multiblock source is outside the one-edge restriction of FSR. This is a bounded comparison of these exact bodies, not an exhaustive repository or literature priority claim.

The complete frozen ER application and its complete postfreeze attribution were also read. To verify the indicated channel ancestors directly, this review additionally read EG lines 76–195 and LG lines 75–127 at the exact archived bodies for commit `142478613bc44351228b7a413802d3fe02075fb2`. EG5 and LG §3 contain the binary regression; EG6 and EG10a, repeated in LG §3, contain the bounded scalar filter and exponential explained-variance bound; EG §6 and LG §4 use common-background channel replacement. FSR accurately treats these as inherited mechanisms. The FSR-specific content being reviewed is their limited sparse-revelation application together with the forest reconstruction and original source-amplitude contraction.

The independently authenticated WS and WA mains were previously read in full by this reviewer during the preceding MP review and supply retained target/normalization context. This review does not freshly read or adopt the complete GA/DL bodies or the complete EG/LG manuscripts and reviews. The author ledger's larger reading scope is the author's scope, not the reviewer's. In particular, no new source review is implied by authenticating every author-packet file.

For nonadjacent endpoint sources, the conditional correlation contains path agreement indicators; for a general source it sums over many such paths. Neither is the single affine edge statistic used here. Cycles remove independent broadcast increments. No general-source forest estimate, cyclic-graph estimate, original critical-cubic weak-observation budget, critical limit passage, or conformal claim follows from this finite theorem. The manuscript expressly retains these open steps.

## 7. Evidence and decision

The analytic reconstruction covers the complete 242-LF candidate, all FSR1–FSR17, including the stated degenerate cases and source limitation. No mathematical program, graph scan, simulation, exact-enumeration checker, or checker replay was used or needed. There are zero required corrections. The sixteen author-freeze payload identities and the author-freeze body identity match; two additional channel-ancestor source identities also match their immutable archived pins. These nineteen input-object identity validations are provenance checks, not mathematical tests.

The adjacent `read-scope.json` records exact semantic ranges and separates this task's reading from retained prior reading and unread bodies. The adjacent `source-identity-evidence.json` records input identities and the local-source provenance. Two complete ancestor files are copied byte-for-byte in this reviewer packet solely to preserve the exact partial-read references. `freeze.json` binds this review and its evidence. The candidate and all other unit files were read only.

**Final verdict: PASS** for the finite forest theorem and its noisy-channel corollary at the stated single-edge-source scope. This adds one nonauthor review of FSR and no independent review of ER or the peer sources.
