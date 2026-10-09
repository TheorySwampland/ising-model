# A positive first-colour affinity cost remains outside the exactly matched source sector

2026-10-09 UTC. Ising 3.3.4, audit_native. **Author-frozen analytic candidate, awaiting complete nonauthor review.** This scratch manuscript changes no repository or frozen manuscript. It combines the exact first-colour stopped experiment of N/TV with peer 3.3.1 P28 HG's independently reviewed second-colour Hellinger budget. Its new assertion is a positive same-H-family first-colour affinity cost on the complement of HG's exact source-matching certificates, without any late-likelihood or actual-detour cutoff.

The original three-dimensional critical non-Gaussian conformal scaling-limit problem remains open. The positive cost below is a necessary property on a hypothetical small-deficit branch, not an upper estimate or a positive deficit floor. The contribution and source-reading boundaries are in Section 8.

## 1. Three different measures and one actual stopping observation

Begin with a finite connected loopless free zero-field Ising graph with positive finite couplings. For the actual application use the original critical nearest-neighbour cubic free state and a fixed real full Gaussian width R. The surviving microscopic tangent is the original fixed t. Use a nonnegative nonzero source w, finite on a finite graph and summable for the fixed-R Gaussian. Write
\[
 X=\sum_xw_x\sigma_x,\quad V=E X^2,\quad
 \delta=\frac{3V^2-E X^4}{2V^2},\quad c=3-2\delta,\quad
 \pi_{ab}=\frac{w_aw_bG_G(a,b)}V.
 \tag{AF1}
\]
All four physical occurrences are retained; spin/source products use symmetric difference. Positive source weights have positive initial two-point denominators. Terms of zero prior mass are omitted. Lebowitz and the second-moment inequality give 0≤δ≤1 and 1≤c≤3.

The original completed generating law μ samples (a,b) from π, independent currents with sources (a△b,0), and the original synchronous fixed vertex/incident-edge NS policy. The next edge is chosen from the nominal residual sources S₁,S₂ and both parities are read on that same edge. Add an independent target pair (x,y) from π to form P. This is only an index used to express an original-law sum; its choice does not change the generating policy.

The first-colour comparison Q₁ samples its marks from
\[
 \frac{\chi_4(a,b,x,y)}c,\qquad
 \chi_4=\frac{w_aw_bw_xw_y g_G(abxy)}{V^2},
 \tag{AF2}
\]
then actual independent currents with sources (a△b△x△y,0). It still uses the original nominal initial sources (a△b,0) and the same query policy. This is N's proper stopped probability Q, renamed Q₁ here to distinguish colours.

The second-colour comparison P₂ has the **unchanged initial mark law π⊗π**, actual sources (a△b,x△y), and again the same nominal original policy. This is HG's probability \(\widehat P_2\). It does not have the χ₄/c mark prior.

Under all three experiments, T stops normally when the nominal sources are empty, or **before** observing the next queried edge if deleting it would separate x and y, whichever occurs first. Write E for this first-separation event. Its answer is never part of the retained observation. Query choices, stop flags and source states are functions of the actual prefix and retained marks. Both targets remain in one component at every retained prefix, including the separating pre-query terminal prefix.

N1–2 and HG4 prove the proper terminal likelihoods on this common space. With \(b_0=G_G(x,y)\), set
\[
 r_{j,k}=\frac{g_{H_k}(S_{j,k}\triangle x\triangle y)}{g_{H_k}(S_{j,k})},
 \quad a_k=\frac{r_{1,k}}{b_0},\quad L_{2,k}=\frac{r_{2,k}}{b_0}.
\]
Then
\[
 \frac{dQ_1}{dP}\bigg|_{\mathcal F_{k\wedge T}}=\frac{a_{k\wedge T}}c,
 \qquad \frac{dP_2}{dP}\bigg|_{\mathcal F_{k\wedge T}}=L_{2,k\wedge T},
 \tag{AF3}
\]
\[
 E_P a_T=c,\quad E_PL_{2,T}=1,\quad
 a_{k\wedge T}=E_P[a_T\mid\mathcal F_{k\wedge T}],\quad
 L_{2,k\wedge T}=E_P[L_{2,T}\mid\mathcal F_{k\wedge T}].
 \tag{AF4}
\]
Here \(a_0=g_G(abxy)/(G_G(a,b)b_0)\), whereas \(L_{2,0}=1\). The current sources in these formulas are the actual residual nominal sources of the unchanged record, not initial ratios substituted at a later time.

Finite-graph feasibility and lifetime are immediate from the cylinder argument: toggling two connected targets preserves component parity before every allowed deletion, so the same feasible answer support remains available, and T≤|E(G)|. The critical version uses the fixed-source finite-lifetime and terminal-cylinder results already proved in N and HG/KS. In particular both changed processes terminate almost surely at a finite nominal prefix; finite-cylinder cancellation alone is not being used to assert terminal mass. No finite expected query count or full-current absolute continuity is assumed.

For reference, the response-selected probability K/m of peer IP is a fourth, different object. Its relation to the present Q₁ is only
\(K=cQ_1|_E\), hence K/m=Q₁(·|E) when m>0. No selected-law conditional answer kernel is inserted into AF3.

## 2. Original deletion, normal completion and source overlap

Let
\[
 l=E_\mu\left(1-\frac{V_{H_\tau}(w)}V\right),\quad
 d=P(E),\quad m=cQ_1(E).
\]
The actual ordinary deletion budget and the normal terminal likelihood give
\[
 0\le d\le l\le\delta,\quad
 m=c-1+l=2-2\delta+l,\quad 0\le m\le2,
 \tag{AF5}
\]
\[
 a_T=\frac{G_{H_\tau}(x,y)}{b_0}\le1\quad\hbox{on }E^c,
 \quad E_P[a_T;E^c]=1-l,\quad E_P[a_T;E]=m.
 \tag{AF6}
\]
These are N3–4 and its normal-mass check, with the original completed P record restored only to compute the covariance sum. Once a pair is separated, its final covariance is zero. Thus no success conditioning is hidden in (1−l). All quantities remain finite even if an information sum were initially allowed to be extended-valued.

Define two initial overlap statistics under the actual P₀=π⊗π:
\[
 A=E_{P_0}\sqrt{a_0}-1,\qquad
 B=E_{P_0}\min(c-1,a_0-1).
 \tag{AF7}
\]
GKS gives a₀≥1, and source summation gives E a₀=c. Hence
\[
 0\le A\le\sqrt c-1,\quad
 A\ge\frac{B}{\sqrt c+1}\ge\frac{B}{\sqrt3+1}.
 \tag{AF8}
\]
For the nontrivial inequality, put y=a₀−1≥0. If y≤c−1, then
\(\sqrt{1+y}-1=y/(\sqrt{1+y}+1)\ge y/(\sqrt c+1)\).
If y≥c−1, monotonicity gives the same lower bound with c−1 in place of y. Integrate. This also includes c=1: then E a₀=1 and a₀≥1 force A=B=0. If c>1, A and B are strictly positive for each fixed source, although no scale-uniform statement follows without the next hypothesis.

Only for the uniform corollary, use exactly the same H family and initial-prior estimate as N5/TV5–6. Those adopted results give a fixed β_H>0 with
\[
 B\ge\beta_H\quad\hbox{when }0<\delta\le1/2\hbox{ on that family}.
 \tag{AF9}
\]
One explicit choice, retained from TV, is β_H=(2A_p)⁻¹ with A_p=(2·3ᵖC_p)^{1/(p−1)} for any fixed 1<p<2 and E(a₀/c)ᵖ≤C_p. Consequently A≥α_H:=β_H/(√3+1)>0. This source estimate concerns the initial likelihood only. Nothing here asserts that H meets every possible vanishing-deficit sequence, or upgrades an H-family conclusion to all real scales.

## 3. Exact first-colour affinity telescope

At a retained query, let p₁,k and q₁,k be the actual first-colour odd probabilities under P and Q₁, conditional on their common prefix. Define the unhalved squared Hellinger distance
\[
 h_{1,k}^2=(\sqrt{q_{1,k}}-\sqrt{p_{1,k}})^2
 +(\sqrt{1-q_{1,k}}-\sqrt{1-p_{1,k}})^2.
 \tag{AF10}
\]
Set it to zero after stopping. A common nonseparating bridge has the same forced bit under both laws, hence h₁,k²=0. The second-colour conditional kernel is unchanged between P and Q₁, and remaining colours are independent given the queried prefix. Therefore the affinity of the two-bit answer is exactly 1−h₁,k²/2. Queried integer magnitudes, if retained, have the same conditional law given their parities and contribute affinity one.

The update of AF3 and conditional expectation under P give
\[
 E_P[\sqrt{a_{(k+1)\wedge T}}\mid\mathcal F_{k\wedge T}]
 =\sqrt{a_{k\wedge T}}
  (1-\tfrac12\mathbf1_{\{k<T\}}h_{1,k}^2).
 \tag{AF11}
\]
The initial quantity is random and not generally one. Summing a finite number of steps yields
\[
 E_P\sum_{k<n\wedge T}\sqrt{a_k}\,h_{1,k}^2
 =2(E_P\sqrt{a_0}-E_P\sqrt{a_{n\wedge T}}).
\]
AF4 gives almost sure terminal convergence. Square-root uniform integrability follows directly from
\[
 E_P[\sqrt{a_{n\wedge T}};\sqrt{a_{n\wedge T}}>K]
 \le K^{-1}E_Pa_{n\wedge T}=c/K.
\]
The nonnegative sum increases. Passing these two sides by uniform integrability and monotone convergence proves
\[
 \boxed{\quad
 \mathcal H_1:=E_P\sum_{k<T}\sqrt{a_k}\,h_{1,k}^2
 =2(E_{P_0}\sqrt{a_0}-E_P\sqrt{a_T})<\infty.
 \quad}
 \tag{AF12}
\]
This is an affinity **decrease after the initial marks**, not the squared Hellinger distance between two probability laws with a common initial distribution. Equivalently it is √c times the post-mark affinity decrease for Q₁ versus P. No c factor is silently discarded. The general conditional-affinity telescope is standard; HG's precise second-colour use is credited below.

Separate the terminal normal and separating parts and apply Cauchy–Schwarz to each. AF5–6 imply
\[
 E_P\sqrt{a_T}
 \le\sqrt{(1-d)(1-l)}+\sqrt{dm}
 \le1-d+\sqrt{dm},
 \tag{AF13}
\]
where the last inequality uses l≥d. All zero-mass cases are included: an integral on a null event is zero, with no quotient by d, m, l or δ. Therefore
\[
 \boxed{\quad
 \mathcal H_1\ge
 2[1+A-\sqrt{(1-d)(1-l)}-\sqrt{dm}]
 \ge2[A+d-\sqrt{dm}].
 \quad}
 \tag{AF14}
\]
This is the new first-colour global lower account. It is stronger than merely observing that Q₁ and P have different terminal mass on E: the strict initial affinity margin A is retained explicitly.

## 4. The exact sector already paid by the second colour

Use the squared Bernoulli Hellinger h₂,k² between P and P₂ in HG9, with the same unhalved convention. HG4–14 prove, in the actual original experiment and at every fixed critical R,
\[
 \boxed{\quad
 E_P\sum_{k<T}\sqrt{L_{2,k}}\,h_{2,k}^2
 =H^2(P_2,P)\le2l.
 \quad}
 \tag{AF15}
\]
This complete second-colour chain is a peer result, not a new theorem of this manuscript. Its proof uses the common normal-completion measure of mass 1−l, the proper stopped probability P₂, and the exact conditional-affinity telescope. In particular the coefficient and the square-root late-likelihood weight are essential.

Define a predictable **matched certificate** for a nonbridge query and a currently connected target pair as either of the following actual graph conditions.

1. Both targets lie in the query component C and S₁∩C=S₂∩C.
2. That component has a genuine one-vertex decomposition C=H₀∪H₁, H₀∩H₁={z}, no cross-edge between exclusive sides, and the query edge and both targets lie in H₀. The two sources projected to H₀ agree, where
\[
 S_j^0=(S_j\cap(V(H_0)\setminus\{z\}))\triangle
 \bigl(\{z\}\ \hbox{if }|S_j\cap(V(H_0)\setminus\{z\})|
       \hbox{ is odd, else }\varnothing\bigr).
 \tag{AF16}
\]
This is HG20–20a's certificate, including its parity assignment at z; copying the global z membership to both sides would be wrong. The common projected source may be nonempty, and the outside sources may differ. Targets equal to z and repeated physical marks are allowed. Certificates only define a yes/no event and are never counted with multiplicity. In the countable fixed-prefix space the corresponding subset is measurable. No artificially deleted edge or infinite block-tree decomposition is introduced.

Let I_match,k be the indicator that at least one such certificate is present; classify cost-zero common bridges, diagonal targets and connected targets in another component arbitrarily, since their first-colour h² is zero. On every nonzero matched term, HG20 gives exactly
\[
 r_{1,k}=r_{2,k},\quad p_{1,k}=p_{2,k},\quad q_{1,k}=q_{2,k},
 \quad\sqrt{a_k}h_{1,k}^2=\sqrt{L_{2,k}}h_{2,k}^2.
 \tag{AF17}
\]
Its proof cancels each colour's untouched component or articulation-side factor **within that colour**; the two outside factors need not equal one another. This identity is fully credited to HG and its AD input.

The matched part of the first-colour affinity chain is consequently paid with no other restriction:
\[
 \boxed{\quad
 \mathcal H_{1,\rm match}:=
 E_P\sum_{k<T}I_{\rm match,k}\sqrt{a_k}h_{1,k}^2\le2l.
 \quad}
 \tag{AF18}
\]
In particular no upper cutoff on L₂, no lower bound on a parity probability, and no finite actual-detour cutoff is needed for this **affinity** statement. HG's cutoffs remain substantive for its different linearly weighted KL conclusion; they have not been removed from that theorem.

## 5. A strict cost outside all of those certificates

Define the complement by its nonnegative summands,
\[
 \mathcal H_{1,\rm unmatch}=
 E_P\sum_{k<T}(1-I_{\rm match,k})\sqrt{a_k}h_{1,k}^2.
 \tag{AF19}
\]
AF12 proves that the whole affinity sum is finite, so in this case its splitting is ordinary finite addition. Combining AF14 and AF18 yields
\[
 \boxed{\quad
 \mathcal H_{1,\rm unmatch}
 \ge2[1+A-\sqrt{(1-d)(1-l)}-\sqrt{dm}-l]
 \ge2[A+d-\sqrt{dm}-l]
 \ge2[A-\sqrt{2\delta}-\delta].
 \quad}
 \tag{AF20}
\]
The final estimate uses d≤δ, m≤2 and l≤δ. A negative right side may be replaced by zero. The exact formula does not presuppose a small deficit or an H-family envelope.

On precisely the same small-deficit H family as AF9, let α_H=β_H/(√3+1). Then
\[
 \boxed{\quad
 \mathcal H_{1,\rm unmatch}\ge
 2[\alpha_H-\sqrt{2\delta}-\delta].
 \quad}
 \tag{AF21}
\]
For example, α_H≤√3−1<1; if 0<δ≤α_H²/32, then √(2δ)≤α_H/4 and δ≤α_H/32, so AF21 is at least α_H. Along any hypothetical δ→0 sequence inside that H family,
\[
 \liminf\mathcal H_{1,\rm unmatch}\ge2\alpha_H>0,
 \qquad \mathcal H_{1,\rm match}\le2\delta\longrightarrow0.
 \tag{AF22}
\]
Thus HG's uncut matched certificate sector cannot carry the first-colour affinity discrepancy required by that branch. This conclusion does not say that most query times, most physical currents, or most separating response records have unmatched sources. A positive information-weighted occupation can coexist with very different unweighted frequencies.

## 6. Its exact original-law weight, and what has not yet been converted

The first-colour affinity expectation can be written without a changed-history average. Under P the target prior is wₓwᵧb₀/V. Multiplication by √aₖ gives
\[
 \frac{w_xw_yb_0}V\sqrt{\frac{r_{1,k}}{b_0}}
 =\frac{w_xw_y}V\sqrt{b_0r_{1,k}}.
\]
Therefore the complement in AF19 is exactly
\[
 \boxed{\quad
 \mathcal H_{1,\rm unmatch}
 =\frac1V E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
 \sum_{x,y\in C(e_k)}w_xw_y
 (1-I_{\rm match,k}^{xy})\sqrt{G_G(x,y)r_{1,k}^{xy}}
 h_{1,k}^{xy\,2}.
 \quad}
 \tag{AF23}
\]
All terms come from the actual original completed μ record. A currently connected target pair has not separated earlier because only edges disappear; at a nonbridge query it does not separate at that step. Connected targets in another component have unchanged query kernel and zero cost. These facts justify replacing the target-dependent early stop by the displayed actual connected-target sum. Nonnegative summation uses Tonelli, and AF12 separately establishes its finiteness.

AF23 is not TV's transverse occupation \(\mathfrak U\) or \(\mathfrak W\). For Bernoulli laws, h²≤2|q−p|. With the original weighted TV increment J=r₁|q−p|, this only gives the local comparison
\[
 \sqrt{b_0r_1}\,h_1^2\le
 2\sqrt{b_0/r_1}\,J.
 \tag{AF24}
\]
The late factor √(b₀/r₁) has no uniform bound in this uncut statement. Thus AF21 is not yet a lower bound for uncut \(\mathfrak U_{\rm unmatch}\), and AF18 is not a payment for the sum of first-colour TV increments. Long sequences of small local discrepancies prevent replacing a quadratic affinity cost by an unweighted linear sum. A separate bounded-likelihood stopping argument may combine this theorem with LB/RB; that extension is deliberately not asserted here.

Nor is the complement certified simply by saying S₁≠S₂ globally: a one-vertex projection can match although the global boundaries differ. The complement is relative to the full union of actual certificates in AF16, with its local response weight retained.

## 7. Fixed-source critical passage and edge cases

The finite theorem uses only actual finite Gibbs/current laws. At fixed critical physical marks and a finite queried prefix, the inherited N/HG/KS finite-source construction supplies positive feasible finite-deletion normalizers. The original nominal query process and both changed processes have finite lifetimes almost surely, and terminal cylinder sums give AF3–4 directly on their countable terminal spaces. The affinity identities are then proved in those actual infinite-volume probabilities. They are not obtained by interchanging an unbounded cost with an outer-box limit.

HG's component and actual one-vertex factorization passes at fixed prefix through the same free-exhaustion argument as AD: the separator persists, the finite source-connecting paths are eventually present, and the relevant positive normalizers converge. No new infinite block decomposition is required. The match indicator is a function of the actual prefix correlations and actual graph certificate. It does not inspect future parity answers.

Only after each fixed tuple law is constructed is the full Gaussian four-mark mixture taken at the fixed real R. Its first changed mass is c<∞, its second changed mass is one, and w∈ℓ¹. The affinity square-root integrability follows from AF4 as shown, while all cost summands are nonnegative. There is no expected lifetime requirement and no scale-uniform terminal moment claim. Afterwards R may vary; AF21 retains exactly the stated H-family quantifier.

If x=y, both source toggles vanish and both local costs are zero. If a=b, the original nominal process stops immediately; a₀=L₂,₀=1 on that mark branch, whereas the normalized Q₁/P density is a₀/c=1/c. Coincident marks in other patterns are handled by symmetric difference and all keep their original prior mass. If l=0, then d=0 and P₂=P by HG, so its matched contribution vanishes. The formulas AF12–20 involve no division by l, d, m or δ and remain algebraically valid. They do not assert the existence of a nonzero actual finite ferromagnetic source with δ=0. All spin-source ratios are evaluated only on feasible positive-mass retained prefixes.

## 8. Contribution and precise reading boundary

The peer source is fixed at main commit `608d4b0c7548a225b38057faef6b4ed588ec7d8a`. HG, `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-second-color-hellinger-budget.md`, was freshly read in full: all 534 LF, HG1–26 including HG20a, all proofs, critical passage and contribution text. Its exact blob is `e7c8dd1d54f662859b484a0c81d77db00bc7a813`, SHA-256 `244287ab76a3dd4840fbd7e79225af827cfe029bb85e046d41090518cd7c8f1f`, 22,287 bytes. The cached file is `native-next-peer331-p28-HG.md`.

Its complete HG review and final source/conclusion segment, LF180–265 of `work/review-p28-query-information-payments.md`, was freshly read. That whole cached review has blob `6b7ca927b25bf61ca461c37290d848c1c580fe32`, SHA-256 `e15ba6c00d35fde76708b6352768965e7da6676c74fc8c41958598cb90fba5a0`, 47,425 bytes/265 LF, at `native-next-peer331-p28-review.md`. LF1–92 were also read as surrounding navigation/context; its remaining SM/VQ/RP portions are not claimed as complete fresh proof readings. The P28 report was read in full for navigation; mathematical adoption here rests on HG's complete main proof and the complete HG review section, not on that report alone.

HG's authors are peer 3.3.1 root (main second-colour probability, affinity and payment) and p26_native (one-vertex projected-source extension). Peer p26_review supplies its complete nonauthor review. Their proper P₂ construction, whole affinity budget and exact matching identities are adopted in AF15–18. The standard affinity chain is not claimed as a new general method.

Own N-v2 and TV are earlier native-authored and independently reviewed inputs, kept at their original freezes. They provide the proper Q₁/P experiment, original deletion/response masses and the same-H initial overlap B. Their current source identities and the HG/report identities are recorded in `next-batch-unmatched-source-affinity-sources.json`. NS/SP/KS and AD's older critical/localization ancestry remain exactly at the declared prior reading depth. No new full ADS, DSS or other primary-paper audit is claimed; no new primary theorem is required for the combination.

The new analytic steps are the explicit post-mark first-colour affinity decrease AF12, its terminal normal/separation lower account AF13–14, the strict initial square-root margin from B, the subtraction of HG's **uncut** matched affinity sector, and AF20–23's necessary original-law unmatched occupation. Audit_native developed these steps. Root selected the research direction and requested a scope-complete freeze after receiving the derivation, but did not supply these proof steps and is eligible to review this manuscript independently. This attribution is separate from root's formation contribution to the uniform-coupling CW obstruction UC, which is a different manuscript.

No mathematical program, simulation, graph enumeration or old checker was run. Hashing, byte and tree comparisons are provenance checks only. No claim of a positive critical fourth-deficit amplitude, an all-real-scale transfer, a fixed pure-power normalization or a conformal field limit follows from this manuscript.
