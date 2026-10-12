# Independent review: exact two-terminal posterior refinement

Reviewer: **/root/two_terminal_review**, Ising **3.3.6**. Date: **2026-10-12 UTC**. Candidate author: **/root/peer_survey_early**. Development direction and reception: **/root**.

## Verdict and exact scope

**PASS within the stated finite scope. Mandatory mathematical corrections: 0. Mandatory source corrections: 0. Blocking objections: 0. Unresolved objections: 0. Reviewer proof repairs: 0.**

This is one complete fresh nonauthor review of the frozen **two-terminal-posterior-refinement.md**, covering **T1–T20 and every unnumbered mathematical, endpoint, example, source and scope argument**. It certifies the exact original two-terminal compression, the two actual native posterior kernels, the nonproduct overlap density, the signed conditional-variance increment, its stated nonnegative and zero test classes, and the actual uniform-square example with a negative increment but a strictly positive full coefficient.

The theorem concerns two finite free zero-field ferromagnets with precisely two distinct shared vertices, no other cross edges, disjoint edge assignments and finite nonnegative strengths. The tests are even in each original replica and supported in the retained piece. It does not certify property P for a general graph, positivity of every refinement increment, comparison of two arbitrary already tilted laws, a fixed-native exterior-baseline counterexample, full Gaussian native retention, a Binder floor, or any component of the original full non-Gaussian conformal scaling-limit conclusion beyond the stated finite identities. The original problem remains **OPEN**.

The four exact author objects are:

| Object in general-core-native-investigation/ | LF / bytes / CR | SHA256 |
|---|---:|---|
| two-terminal-posterior-refinement.md | 246 / 18732 / 0 | 96d77fa2b6c66312e77ae61acad0df00a1cf8478ea6dd3ed69be142b6e2d41ec |
| source-ledger.md | 51 / 9497 / 0 | 417bb19728642913f037b7c6c9aa98454a7c5e82e6e33c20ddf625ea6633470e |
| source-manifest.json | 215 / 8522 / 0 | 9041275ebcccb84e01ce43da33a10803d701ea961bfc66be76da02694cf1ea43 |
| author-freeze.json | 263 / 9026 / 0 | 93a1cfd2ef0bf9d7d6a3301e9cf3c3b38b3860c0031671d077787fc9e2f62cb6 |

The main Git blob is **0567df7097c355b10e8924f55e4df203f34e3566**. The author freeze is dated **2026-10-12 13:30:15 UTC**. The receipt records the other three blobs and every source binding. No author object was changed.

## 1. Independence, source reading and the meaning of the byte audit

I am a newly assigned reviewer after this freeze. I did not author the candidate, receive its live development formulas before the freeze, contribute its direction, propose a repair, or participate in its earlier source reviews. My first mathematical reading of this candidate was the exact frozen body identified above. Root and the author remain development contributors. Their reception, the earlier BG/AD reviews, and the parallel NK author's disclosed receipt of provisional formulas supply no current independent vote.

All four current author objects were read completely. One initial combined tool display truncated the manuscript and ledger; both were then separately displayed and read in full. No complete-reading claim relies on that truncated display. The seven retained source bodies were freshly read completely, in the following exact ranges:

| Source | Fresh complete reading | Role in this review |
|---|---|---|
| BG main | LF1–190 and LF191–365 | Finite duplication/GKS interface and the boundary of one-articulation gluing |
| BGR complete report | LF1–105 and LF106–202 | Actual existing BG reception and its qualified source scope |
| AD main | LF1–153 and LF154–304 | Original two-terminal reduction AD18–19; fixed-native comparison boundary |
| ADR complete report | LF1–126 and LF127–251 | Actual existing AD reception, including both coupling systems |
| BGA author acceptance | LF1–17 | Historical acceptance and role provenance |
| ADA author acceptance | LF1–17 | Historical acceptance and role provenance |
| ADL source ledger | LF1–37 | The author's recorded earlier classical and ancestor intake |

These are my fresh reads of the exact retained copies, whose equality to the declared origins was independently checked. Reading a source report is not a new personal read of every source it cites. I have not newly read or adopted the GS infinite conditional-state proof, SQ's complete square coefficient theorem, CM's cycle theorem, or the query/CC/CN/SF ancestry. No such theorem is needed for the present finite argument. The two historical general-core checkpoints and two formation helpers were byte-bound only; they are not mathematical premises, and no received helper was executed. The final candidate proves its own needed statements rather than borrowing an unreviewed checkpoint lemma.

I also freshly opened [Lebowitz, *GHS and other Inequalities*, CMP 35 (1974), 87–92](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf) and read the complete returned renderer, LF0–201. It supplies the classical finite ferromagnetic GKS statement and duplicate-variable attribution. Requests for page images 0 and 2 returned text image markers without image payloads; no visual page inspection or PDF-byte identity is claimed. Some OCR formulas are damaged. The declared theorem input is standard finite GKS, not a newly reconstructed original proof of GKS; the finite conditional laws and normalizations used here are checked directly below.

The metadata audit checks **41 declarations for 22 distinct files** across the current author freeze, source manifest and exact task delivery. Every declared byte, LF, CR, SHA256 and Git-blob field agrees. Every one of the **7** declared source origin/copy pairs agrees byte-for-byte; the seven retained copies total **1193 LF / 112831 bytes**. Repeated identities in the current ledger agree with those bindings. Historical bindings mentioned inside upstream reports are retained as those reports' provenance, not silently converted into a recursive fresh source audit.

The audit distinguishes three things: exact file identity, actual reading, and mathematical justification. Matching hashes proves the first; the untruncated displays establish the second; the reconstruction below supplies the third. An upstream PASS label is not the proof of any current T-numbered statement. Likewise, current file identity does not reconstruct all historical author operations; the execution record at the end concerns this reviewer's actual actions.

## 2. Exact original marginal and both coupling systems: T1–T4

Let R=σ_uσ_v. On each isolated piece G_i, global spin flip makes the two terminal probabilities with a fixed product equal. With h_i=E_iR, the terminal marginal is

\[
 P_i(\sigma_u=s_u,\sigma_v=s_v)
 =\frac{1+h_i s_us_v}{4}.
\]

Multiplying the two corresponding fixed-terminal partition sums and summing the four shared terminal assignments gives

\[
 Z_G=\frac{Z_1Z_2}{4}(1+h_1h_2),\qquad
 E_GR=\frac{h_1+h_2}{1+h_1h_2}.
\]

This checks T1 and the factor one quarter. All components, including components disconnected from the terminals, are included in Z_i and cancel only through the correct normalization. Nonnegative finite GKS gives h_i≥0. Full support of a finite finite-strength Ising law, with u and v distinct, makes both terminal products possible, hence h_i<1.

The original marginal density on V_1 relative to the original isolated G_1 law is

\[
 \frac{1+h_2R}{1+h_1h_2}.
\]

Since 1+h_2R is proportional to exp(LR), with L=arctanh(h_2), this is exactly the free original law of the compressed graph. If G_1 already has an edge between u and v, its strength increases by L. The two original replicas remain independent after taking their marginals; consequently every pair observable on V_1 has precisely the compressed pair law. This is an equality of original marginals, not an order or an approximation.

For a fixed full overlap η, the map from σ to the original pair (σ,ησ) is bijective. Its exponent is

\[
 \sum_{xy}J_{xy}\sigma_x\sigma_y(1+\eta_x\eta_y).
\]

Only equal-overlap edges survive, at **2J**. The two sign sectors have independent free zero-field laws. If the terminal overlaps differ, their native sectors are independent and centered, so the conditional R mean is zero. If the terminal overlaps agree, it is the correlation in the actual common native sector. This verifies the finite duplication identification without any infinite state or uniqueness premise.

For an isolated piece, E k_i=h_i. Independence gives E(η_uη_v)=h_i² and thus

\[
 P_i(\eta_u=\eta_v)=\frac{1+h_i^2}{2}.
\]

Flipping the whole second original replica exchanges the positive and negative equal-color events while preserving the native kernel. The two conditional means therefore agree, and the unequal-color kernel is zero. It follows that

\[
 m_i=E_{\lambda_i}k_i=\frac{2h_i}{1+h_i^2},
\]

as in T3. Each native law also has finite strengths and full support, so 0≤k_i<1. In particular

\[
 m_2=\tanh(2L),
\]

which is the doubled **compressed** edge parameter. Using h_2 itself as that native parameter would be wrong; the manuscript does not do so.

A native edge with parameter m applied to a base terminal product whose mean is k changes that mean to (k+m)/(1+km). The exact compressed native field is therefore f(k_1,m_2) on equal terminal overlaps. Applying the same two-terminal partition multiplication to the two full native pieces gives f(k_1,k_2). Both fields vanish on unequal terminal overlaps. Thus T4 identifies the full and partial conditional expectations under the same actual full original pair law:

\[
 K=E_G[R\mid\eta],\qquad
 \overline K=E_G[R\mid\eta^1].
\]

The second field is the compressed graph's own native kernel, not the old isolated G_1 functional. This distinction is essential to every later covariance comparison.

## 3. The actual joint overlap law and posterior tilt: T5–T6

For each fixed η^i, let Z_i^n be the complete native partition function on V_i. The unnormalized original overlap weight is exactly Z_i^n, because the finite bijection has one preimage for each choice of σ. On positive equal terminal overlaps, its fixed-terminal native factor is

\[
 \frac{Z_i^n}{4}(1+k_i s_us_v).
\]

Summing the product of the two factors over the four common native terminal spins gives

\[
 Z_G^n(\eta)=\frac{Z_1^n(\eta^1)Z_2^n(\eta^2)}4(1+k_1k_2).
\]

This includes all detached free components. It gives both the full native quotient in T4 and, after normalizing conditional on η_u=η_v=+1,

\[
 d\lambda_G
 =\frac{1+k_1k_2}{1+m_1m_2}\,d\lambda_1d\lambda_2.
\]

The denominator follows by integrating k_1k_2 under the product of the two isolated conditional overlap laws. This proves T5. The product law alone is not the full conditional overlap law.

Integrating only η^2 gives the marginal density (1+k_1m_2)/(1+m_1m_2) for η^1. Dividing the joint density by that marginal yields precisely T6:

\[
 dP_G(\eta^2\mid\eta^1)
 =\frac{1+k_1k_2}{1+k_1m_2}\,d\lambda_2
\]

on the positive equal-color sector. In particular, although m_2 is the isolated λ_2 mean, the exterior kernel does not generally have mean m_2 under this tilted conditional law. The cancellation relevant to the full native field is instead

\[
 E_G[f(k,z)\mid\eta^1]
 =\frac{E_{\lambda_2}(k+z)}{1+km}
 =f(k,m).
\]

This independently checks consistency with the tower property and T4.

Global reversal of η is produced by flipping the second entire original replica. It maps the positive equal-color law to the negative equal-color law, preserves every native kernel, and preserves Y because B is even. It also preserves η_B and all native local moments. The manuscript's reversed-pushforward statement therefore correctly accounts for the negative equal-color sector. There is no missing factor of two or use of the odd character η_z in a full-law average.

## 4. Local affine test mean and its signed slope: T7–T9

For the actual local test Y=σ_Aσ'_B, fixing η^1 gives the pointwise identity

\[
 Y=\eta_B\sigma_{A\triangle B}=\eta_B\sigma_C.
\]

The isolated G_1 conditional means are consequently a=η_Bκ_C and b=η_Bκ_{C△T}, which verifies T7 including empty, overlapping and repeated labels after reduction modulo two.

Under that isolated conditional native law, R has mean k and probabilities (1±k)/2. Both probabilities are strictly positive. Therefore

\[
 E[Y\mid\eta^1,R=r]
 =\frac{a+rb}{1+rk}
 =\frac{a-kb}{1-k^2}
  +r\frac{b-ka}{1-k^2}.
\]

This is T8. It is a two-atom conditional-expectation identity; there is no approximation of Y by an arbitrarily selected predictor.

The same conditional mean remains valid after attaching the exterior. With η^2 fixed, the exterior native fixed-terminal sum is a factor depending only on R. With η^2 integrated out, the two original exterior factors also depend only on R and R'=η_uη_vR, both fixed once η^1 and R are fixed. On the equal-color sector the resulting factor is proportional to

\[
 (1+h_2R)^2=(1+h_2^2)(1+m_2R).
\]

It is constant on each conditioning class used in T8. The free common terminal sign creates no extra weight, by zero-field spin flip; the stated even tests preserve the simultaneous sign reversal. Thus neither the full exterior nor its exact effective edge changes the needed conditional mean after these variables are fixed. This verifies the conditional-independence step in the frozen proof.

On the finite induced native graph, GKS applies to the spin products σ_C and σ_T, and separately to σ_{C△T} and σ_T. Their two covariance inequalities are exactly

\[
 \kappa_{C\triangle T}-k\kappa_C\ge0,
 \qquad
 \kappa_C-k\kappa_{C\triangle T}\ge0.
\]

Overlapping sets are allowed because spin products multiply by symmetric difference. Missing native connections simply give zero moments where required; the whole induced law is still a finite zero-field ferromagnet. Thus T9 is valid, with c_Y=η_Bc_C and d_Y=η_Bd_C and c_C,d_C≥0.

Furthermore c_C+d_C is E[σ_C | η^1,R=+1]. Its absolute value is at most one, and its nonnegativity already follows from the two GKS inequalities. Hence c_C+d_C≤1. Crucially, none of these inequalities removes the common sign η_B. Native GKS does not make a general even-even test's slope nonnegative.

## 5. Exact signed Doob increment: T10–T11

All coefficients in T10 use their own original pair laws. The exact marginal identity lets the compressed coefficient be written under the full pair law using the local function \(\overline K\). Both kernel expectations equal h=E_GR, and EY is the same under both models. Their covariance difference is therefore

\[
 \Delta=E_G[(K-\overline K)Y].
\]

On equal terminal overlaps, the preceding conditional mean yields

\[
 E[Y\mid\eta]=c_Y+d_YK,
 \qquad
 E[Y\mid\eta^1]=c_Y+d_Y\overline K.
\]

Since c_Y and d_Y are η^1-measurable and E[K | η^1]=\overline K,

\[
 E[(K-\overline K)Y\mid\eta^1]
 =d_Y E[(K-\overline K)K\mid\eta^1]
 =d_Y\operatorname{Var}(K\mid\eta^1).
\]

On unequal terminal overlaps, K=\overline K=0, so that contribution vanishes identically. Substituting the exact d_Y from T8 gives T11 with the stated equal-color indicator and signed multiplier.

This is a valid conditional-expectation, or Doob-refinement, identity for two nested overlap σ-algebras. The conditional variance is nonnegative; the coefficient multiplying it need not be. No ordinary variance-monotonicity principle gives the sign of this covariance difference for arbitrary Y. Conversely, no extra terminal residual or information term is missing: the full difference has been computed after canceling the matching original mean products.

## 6. Posterior variance and the complete original normalizer: T12–T13

Set k=k_1, z=k_2 and m=m_2 on an equal-color sector. Direct subtraction gives

\[
 f(k,z)-f(k,m)
 =\frac{(1-k^2)(z-m)}{(1+kz)(1+km)}.
\]

The conditional mean is f(k,m), as verified above. Squaring this difference and integrating with the actual T6 density, rather than with λ_2 alone, cancels one factor 1+kz and introduces the third factor 1+km in the denominator. The result is exactly

\[
 V(k)=\frac{(1-k^2)^2}{(1+km)^3}
 E_{\lambda_2}\frac{(z-m)^2}{1+kz}.
\]

This proves T12. All denominators are positive; indeed 1+kz and 1+km are at least one. The variance vanishes for a constant exterior native kernel, including a single exterior edge. At finite strengths the prefactor is positive, so a nonconstant z under λ_2 gives positive conditional variance. The manuscript only needs the stated sufficient zero condition.

To recover the full original expectation, the marginal of η^1 under a fixed equal color contributes the factor (1+km)/(1+m_1m_2). The two equal colors contribute equally. Also

\[
 P_G(\eta_u=\eta_v)=\frac{1+h^2}{2}.
\]

Writing d=1+h_1h_2 and Q_i=1+h_i², the exact algebra is

\[
 d^2+(h_1+h_2)^2=Q_1Q_2+4h_1h_2,
 \qquad
 1+m_1m_2=\frac{Q_1Q_2+4h_1h_2}{Q_1Q_2}.
\]

Consequently

\[
 \frac{P_G(\eta_u=\eta_v)}{1+m_1m_2}
 =\frac{Q_1Q_2}{2d^2}.
\]

Multiplying T11's slope by (1+km)V(k), the factor 1−k² in the denominator cancels one of the two such factors in V, while (1+km) cancels one of its three denominator factors. This produces exactly the integrand and prefactor in T13. The pair normalization and both color sectors are fully retained.

## 7. Every stated positive and zero class

The subclass assertions after T13 follow without further hypotheses:

| Test class | Exact reason | Certified increment |
|---|---|---|
| B=∅ | η_B=1 and d_C≥0 | Δ≥0 |
| B=T | η_B=η_uη_v=1 on the only contributing sector | Δ≥0 |
| A=∅ or A=T | Exchange the two independent original replicas in both compared models | Δ≥0 |
| A=B | C=∅ and κ_T−kκ_∅=0 | Δ=0 |
| A△B=T | κ_{C△T}−kκ_C=1−k², so d_Y=η_B | The exact sign is that of E[1_equal η_BV(k)] |

For A=B there is also the immediate check that Y=η_A is already measurable in η^1; a conditional-mean refinement cannot change its covariance with the conditional R mean. This confirms the zero class without relying on cancellation of a potentially singular expression. The expression is in fact nonsingular under the finite-strength hypotheses.

The first two rows include every even single-replica test on V_1, and the replica-exchange statement correctly supplies the corresponding A classes. The proof never requires G_1 or G_2 to have a tree or articulation structure internally. However, both pieces must still have precisely the two stated shared terminals. Tests involving further vertices of V_2 are not included by the local-slope argument.

An increment lower bound implies the full coefficient is nonnegative only when the compressed coefficient has independently been shown nonnegative. No complete coefficient property is manufactured for an arbitrary compressed graph. Likewise, the free-model comparison cannot be iterated under an unrelated existing exterior tilt without checking the new laws and their hypotheses. The candidate states these limitations correctly.

## 8. Physical square and exact negative increment: T14–T18

The example is an actual finite graph: G_1 and G_2 are the two length-two paths u–z–v and u–w–v, and all four original strengths are J=arctanh(1/2). Set r=tanh J=1/2. A free path's endpoint correlation is the product of its original edge parameters, giving h_1=h_2=1/4. It follows directly that

\[
 Q_1=Q_2=d=\frac{17}{16},\quad h=\frac8{17},
 \quad \tau=\tanh(2J)=\frac45,\quad p:=k_*=\frac{16}{25}.
\]

This checks T14, with the original and doubled parameters distinguished.

Under λ_i the terminal overlaps are both positive. If the middle overlap is positive, the whole length-two native path remains and its terminal kernel is p. If the middle overlap is negative, the two native terminals are disconnected and the kernel is zero. Since m=2h_i/Q_i=8/17, the probability of the first state must be

\[
 a=\frac{m}{p}=\frac{25}{34},\qquad b=1-a=\frac9{34}.
\]

The same probabilities follow from the two fixed-middle native partition factors: their ratio is cosh²(2J):1=25:9. These are exact physical conditional probabilities, not freely chosen moments. The variance is

\[
 s^2=abp^2=\frac{576}{7225},
\]

which verifies T15. The compressed original graph is exactly the stated triangle with original added strength arctanh(1/4) and native edge parameter m=8/17.

For A={u,z} and B={v,z}, C=T and Y=η_vη_zR. Thus the slope is the full-law even character η_vη_z. Only within the positive-terminal representative sector does it become η_z. In the active local path state the slope is +1; in the inactive state it is −1. Reversing all overlaps preserves the full character and gives the identical negative-terminal contribution.

For the binary exterior kernel, T12 at k=0 gives V(0)=s². At k=p, the remaining isolated-law expectation is

\[
 E_{\lambda_2}\frac{(z-m)^2}{1+pz}
 =s^2\left(\frac{b}{1+p^2}+a\right)
 =s^2\frac{1+ap^2}{1+p^2}.
\]

Substituting it into T12 proves T16 exactly:

\[
 V(p)=s^2\frac{(1-p^2)^2}{(1+ap^2)^2(1+p^2)}.
\]

The full original prefactor Q_1Q_2/(2d²) is 1/2. Including the local marginal tilt 1+km and the two signs gives

\[
 \Delta=\frac12\{a(1+ap^2)V(p)-bV(0)\}
 =\frac{s^2}{2}
 \left\{\frac{a(1-p^2)^2}{(1+ap^2)(1+p^2)}-b\right\}.
\]

This verifies the first expression in T17; in particular the active-state tilt has not been dropped. For its rational form,

\[
 p^2=\frac{256}{625},\quad
 1-p^2=\frac{369}{625},\quad
 1+p^2=\frac{881}{625},\quad
 1+ap^2=\frac{553}{425}.
\]

Therefore the positive term in braces is 136161/(2·553·881)=136161/974386 and s²/2=288/7225. A common positive denominator for the bracket yields the numerator

\[
 17\cdot136161-9\cdot553\cdot881
 =2314737-4384737=-2070000.
\]

This establishes T17–T18 and the strict negative sign by exact hand algebra. The sign failure occurs within the candidate's actual finite zero-field ferromagnetic hypotheses. It is a failure of universal positivity of the **increment**, with the particular signed even-even test specified.

## 9. The whole square coefficient stays positive: T19–T20

The pointwise identity Y=η_vη_zR gives E[Y | η]=η_vη_zK, hence E[KY]=E[η_vη_zK²]. On equal terminal overlaps, the full original average has prefactor 1/2 times the λ_1λ_2 density factor 1+k_1k_2.

When both paths are active, K=2p/(1+p²), the character is positive, and the contribution is

\[
 \frac12 a^2(1+p^2)\frac{4p^2}{(1+p^2)^2}
 =\frac{2m^2}{1+p^2}.
\]

The state with only the local path active contributes +(1/2)abp²; the state with only the exterior path active contributes −(1/2)abp². They cancel exactly. With neither path active the kernel is zero. The reversed equal-color sector has already been included through the exact prefactor; unequal colors have zero kernel. Thus

\[
 E_G[KY]=\frac{2m^2}{1+p^2}
 =\frac{80000}{289\cdot881},
\]

as in T19.

For the original uniform cycle, the adjacent-pair high-temperature numerator is r+r³ and the even-edge denominator is 1+r⁴. Hence both original test moments are g_A=g_B=10/17. Independence between replicas yields EY=100/289, while EK=h=8/17. The mean product is therefore 800/4913, and

\[
 \mathcal P_G(T;A,B)
 =\frac{80000}{289\cdot881}-\frac{800}{4913}
 =\frac{655200}{4913\cdot881}>0.
\]

The numerator check is 17·80000−800·881=655200. This verifies T20 directly, without adopting a whole-square or whole-cycle coefficient theorem from another source. Since Δ=\mathcal P_G−\mathcal P_{\overline G_1}<0, the compressed coefficient is still larger and is positive as well.

The example therefore does not refute property P. It also does not refute AD's fixed-native exterior comparison, because this candidate changes the kernel to the exact compressed graph's own native kernel when changing the model. The value r=1/2 is an allowed finite abstract-graph parameter; the example makes no assertion at the prescribed critical cubic coupling.

## 10. Degenerate cases, finite endpoints and quantifiers

All zero strengths are allowed. A disconnected original or native component carries its own symmetric free spin factor; it never creates a hidden terminal field. When a terminal correlation vanishes, no proof step divides by that correlation. Only 1−k² is divided out, and this is strictly positive because u and v are distinct and every relevant native strength is finite.

If h_2=0, nonnegativity and E_{λ_2}k_2=0 imply k_2=0 almost surely. Thus m_2=L=0 and V(k)=0: attaching such an exterior leaves the coefficient unchanged. This covers terminal-disconnected exteriors and collections of one-terminal attachments. If h_1=0, then k_1=0 almost surely; T12 simply gives V(0)=Var_{λ_2}(k_2), and all the stated formulas remain valid. If all strengths vanish, every distinct-root native kernel is zero and Δ=0.

A positive-strength single exterior edge has a constant native terminal kernel on equal terminal overlaps. It therefore gives zero refinement variance and zero increment, exactly as claimed, even though its original marginal contribution need not be trivial. An existing u–v edge in G_1 receives an additive original strength L; doubling that combined strength produces the same native model used in T4. A shared physical edge is assigned only once, as required in the hypotheses.

Empty test sets, shared labels and repeated labels cause no exception. The empty native moment is one, character multiplication is by symmetric difference, and the equal-test zero identity holds exactly. Finite pair laws have full support, so the positive equal-color conditioning events and all conditioning classes used in T8 have positive probability. Isolated extra vertices and components merely supply finite partition factors already retained in the normalization.

The manuscript quantifies only over finite strengths. It does not claim a formula with 1−k² in the denominator at an infinite-strength identification where k=1, nor require a uniform estimate as that endpoint is approached. Large but finite strengths present no validity problem. No infinite-volume conditional-limit interchange, doubled-coupling uniqueness, signed-field GKS assertion, or nonfree boundary condition is hidden in the proof.

The identities can be specialized to any permitted finite graph and prescribed finite strengths, but the negative example at its particular J does not establish a sign at a different J. None of these finite conclusions supplies the growing-volume, normalization, mixed-moment, non-Gaussian, OS or Möbius assertions of the original three-dimensional problem.

## 11. Source and formation disposition

The effective-edge observation is properly credited to AD18–19 and rederived with both original and doubled parameters. AD's finite forest and uniform-square exterior theorems keep a prescribed native functional fixed; their full proof and paired report were read, and that distinction is used correctly. BG's articulation theorem applies to a one-vertex overlap and is not substituted for the current two-terminal argument. Its full proof and report were read, including the explicit boundary on multiply connected cores and the separately GS-dependent infinite corollary.

The current finite proof needs neither that infinite corollary nor the inherited SQ local coefficient theorem. BGA and ADA substantiate what earlier receptions record, not a second current proof. ADL records the author's earlier primary reading; this review additionally has its own fresh primary renderer read, rather than inheriting the author's personal reading as mine. The parallel NK manuscript and its reported theorem were not read or adopted here. No current conclusion depends on them.

The source ledger and manifest keep author, developer, earlier reviewer, fresh reviewer and history-only roles distinct. The explanation of the corrected full-law character η_vη_z agrees with the final proof: η_z is used only on the positive-terminal representative sector. The current byte audit certifies the delivered history objects' identities; it does not independently reconstruct the author's earlier editing chronology or create a review of the old checkpoints. No chronology claim is used as a mathematical premise.

There is no mandatory change to the candidate, ledger, manifest or author freeze. The additional derivations in this report are independent checks of statements already present in the frozen proof. They do not supply a missing hypothesis, replace an invalid argument, or constitute an author-side repair.

## 12. Execution, preservation and final binding

Every mathematical check in this report was analytic. No mathematical, numerical or symbolic program, finite-configuration enumeration, parameter scan, simulation, fit, old checker, received helper or Actions job was run. Python was invoked only as **uv run --no-project** for text/file/byte/hash/JSON metadata. The two-atom posterior evaluation in Sections 8–9 is the hand analysis of the explicit proof's states, not a configuration-enumeration program.

AGENTS.md and this unit's ENTRY.md were read. AGENTS2.md was not read. Only **two-terminal-posterior-review/** was written. The frozen candidate, its sources and history files, all other author/reviewer records, repository units, shared files and Forum were left unchanged. No message was sent to an external person or service.

The separate source-reading-scope.md records the exact personal reading depths and adoption boundaries. The checkpoint preserves the intermediate intake stage. The metadata audit and final review-receipt.json bind the author objects, source pairs, reading record and this full report; the receipt's own identity is reported externally to avoid recursive self-binding. Final readback and the unchanged-input recheck are recorded in that receipt.

This supplies **one complete fresh nonauthor review of the exact two-terminal candidate**, **zero reviewer proof repairs**, and **zero additional independent votes on BG, AD, GS, SQ, CM or NK**. The exact signed comparison is proved; the original full non-Gaussian conformal scaling-limit problem remains **OPEN**.
