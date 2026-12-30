# Targeted second review of BQ11–BQ23

Date: 2026-10-08 UTC. Reviewer: geometry12, a non-author of the BQ manuscript.

**Verdict: TARGETED PASS.** The finite six-label estimate, matching constant, positive-source contraction, Gaussian bulk integrability, six-cycle bound, scalar Binder mass, pure-spin sixth-sign use and interpolation in BQ11–BQ23 are valid in the stated scope. I found no mathematical correction necessary in these parts.

This is a targeted second review. It is not a whole-manuscript approval of BQ0/BQ39. The complete regression, Appell and Schur arguments in §§5–9 are assigned to the coordinating review. Their correctness is neither inferred from this verdict nor a premise of the calculations below.

## 1. Exact manuscript and actual reading

The reviewed manuscript is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/binder-sensitive-full-quintic-response.md, the accompanying [BQ proof](binder-sensitive-full-quintic-response.md) when this review is read inside the unit's work directory.

- Byte length: **38,236**; lines: **614**.
- SHA256: **51f9b9eced6821b1084f6d1d0a03c668f31bdf25dfa7f5d7df939c27dd2f1114**.
- Git blob computed from its exact bytes: **e924da41d2f4e0a1f485041a6b4169311b9685c2**.
- This is the final version with the two SB18 references corrected to SB17–SB19. The cited square budget itself was not altered.
- Actual manuscript reading: lines 1–310 and 538–614; §§1–4 and §§10–12 read completely. The BQ11–BQ23 proof and the changed source references were read back in the final byte version. The opening lines of §5 were seen for orientation; its proof and §§6–9 were not independently audited here.

The repository source snapshot is commit **c371505fb782c56d8dc9994101c4b30b297c3179**, tree **ec0e714d875241d8fac8bef13039330dafee4fa8**. I used the existing GitHub-plugin source caches and independently recomputed their byte counts, SHA256 and Git blobs against the complete fixed tree. A cache identity check is not counted as reading its unexamined portions.

The exact identities and actual depths of the five mathematical source texts used in this targeted review are recorded in §9. No other unit was edited. No mathematical checker or numerical fit is used as a proof premise.

## 2. Finite NK bound, including its coefficient 2

Keep six distinct formal labels even if their physical sites coincide. First suppose their vertices are distinct in a finite zero-field pair-ferromagnet. Write S_A for a spin product moment. Finite switching supplies the pair recursion
\[
 S_{1\cdots6}\le \sum_{j=2}^6G_{1j}S_{\widehat{1j}},
\]
and GKS gives
\[
 S_{1\cdots6}\ge G_{12}S_{3456}.
\]
Consequently
\[
 0\le D_0:=S_6-G_{12}S_{3456}\le
 A_1:=\sum_{j=3}^6G_{1j}S_{\widehat{1j}}.
\]
Define A_2 by interchanging 1 and 2. Let W_without denote the sum of the twelve perfect-matching products avoiding edge 12. Four-point Wick domination gives
\[
 0\le A_1,A_2\le W_{\rm without}.
\]
For A_1, each of the four root partners has three complement pairings, and a matching avoiding 12 is counted exactly once by its edge at 1. The same argument applies to A_2.

For
\[
 C_0=\sum_{\{i,j\}\subset\{3,4,5,6\}}
 G_{ij}(S_{12kl}-G_{12}G_{kl}),
\]
GKS makes each summand nonnegative, and the four-point Wick bound gives
\[
 S_{12kl}-G_{12}G_{kl}\le G_{1k}G_{2l}+G_{1l}G_{2k}.
\]
The six choices of the outer pair, with two cross-pairings for each, give the same twelve matchings exactly once. Thus \(0\le C_0\le W_{\rm without}\).

I checked the cancellation in the sixth cumulant rather than assuming its coefficient. The zero-field moment formula is
\[
 \kappa_6=S_6-\sum_{\{a,b\}}G_{ab}S_{\widehat{ab}}+2W_6.
\]
In the sum over pairs, edge 12 appears once, A_1 and A_2 give eight further choices, and C_0 accounts for the six remaining choices after subtracting twice the Wick contribution containing 12. Those two copies cancel the corresponding part of \(2W_6\). Therefore exactly
\[
 \kappa_6=D_0-A_1-A_2-C_0+2W_{\rm without}.
\]
The lower bound uses \(D_0\ge0\); the upper uses \(D_0-A_1\le0\). They give
\[
 -W_{\rm without}\le\kappa_6\le2W_{\rm without}.
\]
In particular, for every formal edge e,
\[
 |\kappa_6|\le2\sum_{M:e\notin M}\prod_{ab\in M}G_{ab}.
\]
This proves BQ11 with the stated coefficient and requires no pointwise sixth-cumulant sign.

### Repeated physical positions: finite leaf calibration

There is a direct finite reduction that avoids a limiting argument. Attach a separate leaf \(\tau_j\) to the original site of each formal occurrence, with the same finite coupling \(J>0\). Summing the leaves multiplies the original partition function by the constant \((2\cosh J)^6\), so the original spin marginal is unchanged. Given the original spins, the leaves are independent and
\[
 E[\tau_j\mid\sigma]=t\sigma_{x_j},\qquad t=\tanh J>0.
\]
For each subset A of formal labels,
\[
 E\prod_{j\in A}\tau_j=t^{|A|}E\prod_{j\in A}\sigma_{x_j}.
\]
Every term in a six-label moment-cumulant expansion, every six-label Wick product and every expression above therefore carries exactly the common factor \(t^6\). Apply the distinct-vertex result to the leaves and divide by \(t^6\). The same argument transfers the pure-spin sign used later. This retains all physical coincidences and works on the original finite law without a coupling-derivative premise.

## 3. Matching coefficient 144 and the sixty cycles

For fifteen arbitrary nonnegative matching weights b_M set
\[
 t=\min_e\max_{M:e\notin M}b_M.
\]
For every edge e there is a matching avoiding e with weight at least t. Thus the family of matchings of weight at least t has no common edge.

A pairwise-intersecting family of perfect matchings on six vertices has a common edge. To verify the particular finite fact needed here, choose two distinct intersecting matchings. They share exactly one edge e. On the other four vertices they induce two distinct pairings. A third matching avoiding e cannot intersect both: every edge from one of those four-vertex pairings meets every edge of the other pairing at a vertex, so one matching cannot contain one edge of each. Hence every matching in an intersecting family must contain e.

The threshold family therefore contains two edge-disjoint matchings, each of weight at least t. Choosing an edge attaining the min-max also gives an avoiding sum of at most 12t. Consequently
\[
 \left(\min_e\sum_{M:e\notin M}b_M\right)^2
 \le144t^2
 \le144\sum_{\{M,M'\}:M\cap M'=\varnothing}b_Mb_{M'}.
\]
If \(t=0\), the selected avoiding sum is zero and the inequality is immediate.

Two edge-disjoint perfect matchings have a simple six-cycle as their union. There is no two-cycle because they share no edge, and two disjoint cycles of even length cannot fit into six vertices without a two-cycle. Each unoriented six-cycle has one unordered pair of alternating matchings. There are \(5!/2=60\) such cycles. Thus the squared NK coefficient is \(2^2\cdot144=576\), with sixty unordered cycle terms. BQ12 and the coefficient used in BQ17 are correct.

## 4. The source must be summed before the minimum

All objects in this section use the original positive Gaussian weights w, full bulk sum W, \(\lambda=F_0\), \(\mu=w/W\) and \(k=(W/\lambda)G\).

For each fixed forbidden edge e, multiply BQ11 by \(w_x\) and sum its root occurrence x. A matching containing root edge 0i has source-contracted weight
\[
 b_M=F_iG_{jk}G_{\ell m}.
\]
The bound for the absolute envelope
\[
 H_5(i_1,\ldots,i_5)=\sum_xw_x|\kappa_6(x,i_1,\ldots,i_5)|
\]
therefore holds for every e. Only at this stage take the minimum and apply the matching lemma to these new nonnegative weights. This step is valid for H_5 itself, which is stronger than first replacing it by the absolute value of a signed contraction.

The two root edges in a pair of disjoint matchings have different formal partners. Removing the root from their six-cycle leaves a five-vertex path, with F at both endpoints and four G edges. Hence
\[
 H_5^2\le576\lambda^2
       \sum_{\text{60 paths}}\prod_{\text{4 edges}}G,
\]
using \(F_i\le\lambda\). Since \(d_5=W^2H_5/\lambda^3\), the powers cancel exactly:
\[
 d_5^2\le576\sum_{\text{60 paths}}\prod_{\text{4 edges}}k.
\]
No W, \(\lambda\), path orientation or source-probability factor is missing from BQ14.

The two normalization identities needed later are
\[
 \int d_5\,d\mu^5
 =\frac{1}{W^3\lambda^3}\sum_{x_0,\ldots,x_5}
       \left(\prod_{j=0}^5w_{x_j}\right)|\kappa_6(x_0,\ldots,x_5)|,
\]
and
\[
 A_5=W\lambda^6\int d_5^2\,d\mu^5.
\]
Both follow directly from the five factors \(w/W\) in the observation tensor measure. These are deterministic tensor sums, not Bernoulli expectations; coincident physical positions keep their separate formal weight factors.

## 5. Bulk row integrability and the six-cycle Hölder bound

The relevant imported geometric premise is the SB/SQ bound BQ5, on the specified sequence only. Together with \(W\asymp R^3\), it implies
\[
 \sup_x\sum_y\mu_y k(x,y)^{3/2}\le M<\infty
\]
with M independent of R along that sequence.

Here is the shell exponent check. On \(|x-y|_\infty\le R\), the factor from the kernel raised to \(3/2\) is \(R^{9/4}(1+r)^{-9/4}\), the shell has at most \(C(r+1)^2\) sites, and \(\mu_y\le CR^{-3}\). Thus the contribution is at most
\[
 CR^{-3/4}\sum_{r=0}^{\lfloor R\rfloor}(r+1)^{-1/4}
 \le C.
\]
The maximum with 1 in BQ5 costs only a constant at the outermost shell. Outside that radius the kernel bound is constant and \(\sum\mu=1\). This proof includes the onsite atom and centers anywhere in the Gaussian tail. It is a bulk three-dimensional counting argument; no plane source or compact replacement has entered.

Raise the five-path estimate to power \(3/2\). The finite-sum inequality gives a factor depending only on sixty. For each path, successively integrate its four leaves using the row bound for \(k^{3/2}\); the cost is at most \(M^4\). The last root has probability mass one. Therefore
\[
 \int d_5^3\,d\mu^5\le C.
\]
This proves BQ15–BQ16. It does not require a uniformly square-integrable covariance kernel.

For BQ17, after summing six w factors, a six-cycle of G contributes
\[
 \lambda^6\int\prod_{\text{cycle edges}}k\,d\mu^6.
\]
Define
\[
 T_3(x,y)=\int k(x,z)k(z,t)k(t,y)\,d\mu_zd\mu_t.
\]
Apply Hölder with three factors
\[
 (k(x,z)^{3/2}k(z,t)^{3/2})^{1/3},\quad
 (k(z,t)^{3/2}k(t,y)^{3/2})^{1/3},\quad
 (k(x,z)^{3/2}k(t,y)^{3/2})^{1/3}.
\]
Their product has exponent one on each of the three original edges. The integral of each cubed factor is at most \(M^2\): for the first and second, integrate one edge and then the other, using symmetry where a column occurs; for the third, the two variables separate. Hölder gives \(T_3(x,y)\le M^2\).

Symmetry gives \(T_3(y,x)=T_3(x,y)\). A six-cycle cut across opposite vertices is therefore
\[
 \int T_3(x,y)T_3(y,x)\,d\mu_xd\mu_y
 =\int T_3(x,y)^2\,d\mu_xd\mu_y\le M^4.
\]
All entries are nonnegative, so Tonelli justifies the decompositions before finiteness has been proved. Combining this with the sixty-cycle bound gives
\[
 A_6\le576\cdot60\,M^4\lambda^6.
\]
BQ17 has the right normalization and allows every repeated physical position.

## 6. Sign-free mass and its Binder interpolation

Let \(\mathcal R_6=\mathcal W_6-S_6\ge0\), using ordinary Wick domination. The cumulant identity with \(U_4=-\kappa_4\) is
\[
 \kappa_6=-\mathcal R_6+\sum_{\{a,b\}}G_{ab}U_4(\widehat{ab}).
\]
The coefficient is one on each of the fifteen choices of the pair. Indeed, in \(\sum_{\{a,b\}}G_{ab}\mathcal W_4(\widehat{ab})\), each six-label Wick matching is counted three times, once for each distinguished edge; these three copies produce exactly the usual moment-cumulant coefficient two after subtracting \(\mathcal W_6\).

All fifteen products \(G\,U_4\) are nonnegative. Contracting the absolute-value bound with the same six w factors gives
\[
 \sum w^{\otimes6}|\kappa_6|
 \le (15V^3-EX^6)+15VD.
\]
The repaired scalar estimate at order six is
\[
 0\le15V^3-EX^6\le15VD.
\]
I reread its bounded-source product and occupancy proof in gaussian-detection-repair.md §§2–3. For m=3 the occupancy coefficient
\[
 \frac{\binom32}{3!}S_1S_2=\frac12S_1S_2
\]
becomes \(15VD\) after multiplication by \(6!\), with \(S_1=V/2\), \(S_2=D/12\). Thus the coefficient 30 in BQ19 is correct:
\[
 \sum w^{\otimes6}|\kappa_6|\le30VD.
\]
This reasoning uses a scalar positive-source Lee–Yang inequality, but no pointwise sixth-sign assumption and no actual-Ising-spectator higher-point upper inequality.

The normalization from §4 yields
\[
 \int d_5\,d\mu^5\le
 \frac{30VD}{W^3\lambda^3}
 =60\delta\left(\frac{V}{W\lambda}\right)^3
 \le60\delta.
\]
Finally,
\[
 \int d_5^2
 =\int d_5^{1/2}d_5^{3/2}
 \le\left(\int d_5\right)^{1/2}
      \left(\int d_5^3\right)^{1/2}
 \le C\delta^{1/2}.
\]
The exponent and factors in BQ18–BQ20 are correct.

## 7. Pure-spin sign, Lee–Yang coefficient and the exponent 3/4

The fresh primary reading is CJN, arXiv:2207.12247v2, definitions (1)–(4), the displayed alternating sign (6), and the weighted-source statements (13)–(18). Equation (4) is a finite zero-field Ising law with nonnegative pair couplings. Equation (6) explicitly covers arbitrary lists of sites. Its order-six case gives
\[
 \kappa_6(\sigma_{x_0},\ldots,\sigma_{x_5})\ge0.
\]
Only this established pure-spin statement is adopted. The original Shlosman proof, the complete CJN combinatorial proof, CJN coupling monotonicity and its Griffiths–Simon extensions were not independently audited for this review.

Repeated physical sites are also covered by the finite leaf argument in §2. That verification does not rely on CJN Remark 1's assertion that all cumulants vanish at zero coupling: with repeated copies of a single site, that literal assertion is not true. Neither BQ nor this review needs it.

For a finite nonnegative source, evenness and the deterministic bound \(|X|\le W\) give an entire function \(M(z)=Ee^{zX}=F(z^2)\) with
\[
 |F(\zeta)|\le e^{W|\zeta|^{1/2}}.
\]
Weighted Lee–Yang places its zeros on the negative real axis in the \(\zeta\) variable. Since its order is below one, its Hadamard product has genus zero and no nonconstant exponential polynomial:
\[
 M(z)=\prod_j(1+b_jz^2),\qquad b_j>0,\quad\sum_jb_j<\infty.
\]
This is the bounded setting reconstructed in the unit's repair. No Gaussian factor at a scaling limit is being assumed absent.

Taking logarithmic coefficients gives
\[
 \sum_jb_j=V/2,\quad
 D=12\sum_jb_j^2,\quad
 \kappa_6(X)=\frac{6!}{3}\sum_jb_j^3=240\sum_jb_j^3.
\]
The elementary bound \(\sum b_j^3\le(\sum b_j^2)^{3/2}\) yields
\[
 \kappa_6(X)\le\frac{240}{12^{3/2}}D^{3/2}
 =\frac{10}{\sqrt3}D^{3/2}
 =\frac{40}{\sqrt6}\delta^{3/2}V^3.
\]
All constants in BQ22 are correct.

The pointwise pure-spin sign is essential for the next equality:
\[
 \sum w^{\otimes6}|\kappa_6|=\kappa_6(X).
\]
A scalar Lee–Yang sign alone would not justify taking the absolute value before contracting. Here it is justified by the separate established input. The mass bound is therefore
\[
 \int d_5\,d\mu^5
 \le\frac{40}{\sqrt6}\delta^{3/2}
       \left(\frac{V}{W\lambda}\right)^3
 \le C\delta^{3/2}.
\]
Using the same \(L^1\)-\(L^3\) interpolation as in §6 gives
\[
 \int d_5^2\,d\mu^5\le C\delta^{3/4},
 \qquad
 A_5\le CW\lambda^6\delta^{3/4}.
\]
This proves the targeted strengthened budget BQ23.

The sign is never applied here to a source after arbitrary polynomial regression, an energy insertion, a mixed-field covariance or a cumulant with a polynomial argument. Those extensions would need separate arguments. The main manuscript states this scope correctly.

## 8. Limits and exact relevance to the original problem

For the targeted finite identities and sign estimates, first fix the finite source and formal spin sites and exhaust the outer free graph. Fixed-order moments converge. Next remove the source cutoff at fixed R: the Gaussian weights are positive and summable, and the discarded source has deterministic absolute value bounded by the discarded coefficient mass. Fixed-order cumulants and their contractions consequently converge. Equivalently, their finitely many partition terms give a summable absolute envelope bounded by a fixed constant times the product of source coefficients.

The finite inequalities thus pass before R varies. BQ4–BQ5 and the row integrability are used only for the actual infinite-volume covariance on the stated SB/SQ sequence. No finite-box lower susceptibility estimate, all-scale record property or uniform growing-degree passage has been assumed.

None of BQ11–BQ23 uses a mask parameter. Their constants are therefore independent of the observation strength. The subsequent conversion into an exact full-mask projection response is outside this targeted review. Even when that conversion is approved by the coordinating review, these are upper implications from a small fourth deficit. They supply no positive lower deficit, full posterior approximation theorem, full conformal scaling limit or non-Gaussianity proof.

## 9. Source identities and actual depth

All five repository records below have independently matched the fixed tree's byte length and Git blob. SHA256 was recomputed locally from the exact byte sequence.

### R1. Same-unit scalar repair

Source: [work/gaussian-detection-repair.md in Ising 3.3.4](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md).

- 12,247 bytes.
- SHA256: d8119733217ec92d8f1391115229e0d54c41573e9e4f56e5b676f3b22fbb250d.
- Git blob: c8033128742b87b2667aa6690c7bfe916492bdbe.
- Actual targeted read: lines 42–160, containing §§2–4 and the §5 fixed-source/infinite-state passages and Gaussianity discussion. The product and scalar occupancy algebra were independently recomputed above.
- The repair's non-author review was not newly reread for this targeted task. Its approval label is not a premise. Newman–Wu's full primary paper was not newly reread; the precise bounded-source reconstruction was checked from this repair and the weighted-source statement was also directly seen in CJN.

### R2. SB bulk geometry

Source: [3.3.3 work/square-root-scale-binder-cubic.md](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-scale-binder-cubic.md); cache observation12_square-root-scale-binder-cubic.md.

- 24,761 bytes.
- SHA256: e23bb590476602c9f656b9aeaf8c5a309a06536a4839b2d01203e6120028b826.
- Git blob: b8d267416c47a9aa9f248b79839e96772333d1fd.
- Actual read: lines 1–175, §§1–3 and the heading of §4. For this review the adopted portion is SB6–SB12: the conditional quasirecord construction, its global bulk kernel bound and the unchanged Gaussian covariance normalization.
- I reconstructed the shell/inside-outside/Fourier-positive convolution calculations in this excerpt. The earlier logarithmic bubble lower bound, MMS theorem and infrared theorem remain the established inputs explicitly invoked there; their original full proofs were not newly audited here.
- SB17–SB19 and the later mask estimates were not checked by this targeted review. The coordinator's correction of their source numbering in BQ is reflected in the manuscript hash.

### R3. Prior source-first contraction

Source: [plain-pro work/fifth-residual-six-point-budget.md](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fifth-residual-six-point-budget.md); cache observation12_fifth-residual-six-point-budget.md.

- 20,617 bytes.
- SHA256: 61e62357c2bef4891d7bd362a3dcf627abe66fd0b9e11c85540f4cb12c6450c0.
- Git blob: b62514f71c2db74982970636fdd9c6e978971597.
- Actual read: §3, lines 111–162, FS9–FS12; headings and search matches elsewhere used only for orientation. This confirms the prior source-first matching contraction and its distinct-feature/path bookkeeping.
- Its complete residual/cubic-correction and mask proofs were not read in this targeted review. The earlier NK source cited by FS was not separately fetched; its needed finite content was independently reconstructed from BQ and QF.

### R4. QF finite matching proof

Source: [3.3.3 work/full-mask-quintic-budget.md](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-mask-quintic-budget.md); cache observation12_full-mask-quintic-budget.md.

- 28,840 bytes.
- SHA256: e070c5cc12f0d69ef53183910ae53efaf72d813ee41da28812f84aa1df198e47.
- Git blob: d4e250af3923263c178a0e95be082bd9a2d4b8be.
- Actual read: §2, lines 76–152, QF8–QF13, plus heading/search orientation elsewhere. QF8–QF12 were rederived independently in §§2–4 of this review.
- No QF Appell/Schur proof or its non-author review is claimed read here.

### R5. Earlier Binder-sensitive quintic precedent

Source: [plain-pro work/quintic-rooted-spatial-control.md](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/quintic-rooted-spatial-control.md); cache observation12_quintic-rooted-spatial-control.md.

- 19,954 bytes.
- SHA256: 1b1107983d4f8026343059eb4cfd2d8b12c365dcc776327c0591b0b5e7d1d55d.
- Git blob: e044d4e3a2dda1f215a90e20d97ec33945c1c5e3.
- Actual read: §1, lines 9–39, and §4, lines 144–194, plus heading/search orientation. These excerpts establish the credited earlier use of the pure-spin sign and the \(D^{3/2}\) scalar mass for compact-source additive Gaussian observations.
- Its full spatial theorem, source comparison and posterior consequences were not audited here. No claim that its observation law equals the BQ rational Bernoulli mask is made.

### P1. Fresh primary sign statement

Primary URL: https://arxiv.org/html/2207.12247v2.

The search tool was directly opened at that version. Displayed lines 30–189 were read; the adopted scope is definitions (1)–(4), sign (6), and weighted-source formulae (13)–(18). The repeated-site wording beside Theorem 1 and the opening random-current definitions were also seen, but that derivative theorem and the unexamined combinatorial proof are not adopted.

The returned search-tool JSON, not a copy of the entire publisher HTML, is saved as geometry12-bq-CJN-primary.json:

- 23,264 bytes.
- SHA256: 4576ef1fab52354dbd80451f6eb1d7370f31576b5169c1519ec5df87dc291b90.
- Synthetic Git blob for this local JSON only: c1762034ca6da4199cf428400b51451bf9338237.
- This is a statement/scope check. It is not a full new proof audit of the Shlosman sign theorem.

An additional machine-readable scratch copy of the byte identities is geometry12-bq-source-identities.json; every identity needed for the public review is already reproduced above. This review's reading-depth statements are its own; the source cache author's broader reading ledger is not inherited as reviewer reading.

## 10. Review disposition

No mathematics in BQ11–BQ23 needs modification. The final cited source numbering SB17–SB19 is consistent with the coordinator's correction; this review does not independently approve that later four-point square budget.

The usable targeted output is the exact original bulk bound
\[
 A_5\le CW\lambda^6\delta^{3/4},
 \qquad A_6\le C\lambda^6,
\]
on the inherited SB/SQ sequence, with the sign-free alternative
\(A_5\le CW\lambda^6\delta^{1/2}\). The proof keeps full Gaussian tails, every formal coincidence and the original spin law. The remainder of the BQ manuscript still belongs to its separate complete non-author review.

