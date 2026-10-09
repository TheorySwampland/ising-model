# Bounded primary check: fixed local odd insertion and a remote source

Ising 3.3.1; scratch author investigation, 2026-10-09. No repository, peer, remote, or earlier frozen draft was changed. This is a literature intake plus the explicitly derived elementary consequences below, not an independent review or a solution of O1–O5. The preceding CK/IN intake remains frozen. No new research route is opened.

## 1. Exact primary inputs and reading boundary

**P:** Romain Panis, *The incipient infinite cluster of the FK-Ising model in dimensions d≥3 and the susceptibility of the high-dimensional Ising model*, [arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2), dated 27 November 2025. The model is zero-field ferromagnetic nearest-neighbor Ising with unit bonds; current laws are free finite-volume limits. The coupling used here is exactly the original lattice βc.

For fixed d≥3, s, n and ε>0, Theorem 2.5 supplies N and β0<βc. Uniformly for β∈[β0,βc], t≤s, xi∈Λn and yi∉ΛN, the product law

\[
\mathbf P_\beta^{x_1y_1,\ldots,x_ty_t,\varnothing,\ldots,\varnothing}
\]

has additive inner–outer mixing error ≤ε and inner-event error ≤ε when the remote endpoints are replaced arbitrarily outside ΛN. There is one source pair per nonempty color. Theorem 3.1 consequently gives the direction-independent local current limit as all remote endpoints tend to infinity. No explicit three-dimensional N(ε,n,s) rate is provided. No arbitrary multisource single-color statement is asserted here.

**A:** Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), Theorem 6.4 and §6.2. Its logarithmic mixing rate is for d≥4. The discussion identifies a qualitative d=3 extension; P supplies its proof. The older author-hosted PDF numbers this theorem 5.4; this note uses v4 numbering.

Actual full/selected reading, not a whole-literature audit:

| Input | Actual scope |
|---|---|
| P official HTML | §1.1, §2, §3.1, §5 fully read through their cached LaTeX-aware text extractions: respectively 188, 349, 220, 740 LF |
| P backbone input | §4.2 extraction LF 1–181: Definition 4.5 and Proposition 4.6, plus adjacent context; the rest of the 598-LF extraction was not read |
| A official v4 PDF | Full Theorem 6.4/discussion; full §6.2 proof; Definition 5.11 and Theorem 5.12/proof. Exact extracted LF 1753–1834, 1943–2001, 2022–2347 |
| Earlier author-hosted A PDF | Selected web-rendered theorem/discussion only; superseded here by the pinned arXiv v4 |

P §5 combines regular-scale concentration with switching and a backbone/remainder decomposition. Its decisive three-dimensional replacement is Lemma 5.6: qualitative critical FK nonpercolation controls the remainder after fixed inner scales are chosen. A Proposition 6.6 and Theorem 5.12 were read at their actual proof scopes. Their earlier infrared/gradient inputs, ADCS15, and the original backbone/coupling references were not recursively re-audited in this task. We rely on the stated published P theorem, with this explicit dependency boundary.

P Proposition 3.3, also encountered in the full §3.1 read, remains d≥4; its suggested d=3 extension has an extra decay premise. Neither that proposition nor any high-dimensional susceptibility theorem is used below. P's near-critical susceptibility average is not substituted for the present fixed-βc experiment.

## 2. The single-color fixed-odd-insertion consequence

The rest of this note is an author derivation from P, not a quotation of an asserted theorem there. Write t=tanh βc∈(0,1). For the moment the graph is the full lattice. Let A be a fixed finite odd set, a a fixed vertex, and choose a fixed finite edge set τ with

\[
\partial\tau=A\mathbin\triangle\{a\},\qquad m=|\tau|.
\tag{LM1}
\]

Such τ exists by pairing the finitely many vertices of the even set on the right by finite paths and reducing edge multiplicities modulo two. Repeated spin labels are always reduced by symmetric difference. For a current n put ηe=ne mod 2 and

\[
B_\tau(\eta)=t^{m-2|\eta\cap\tau|},\qquad
t^m\le B_\tau\le t^{-m}.
\tag{LM2}
\]

This is a bounded function of finitely many parity bits. In a finite free box containing A,a,y,τ, summing the integer multiplicities at fixed parity gives the parity weight (cosh βc)^|E|t^|η|. The involution η↦η△τ maps source {a,y} to A△{y}. Hence, with g(B)=〈σB〉,

\[
\frac{g(A\triangle\{y\})}{G(a,y)}
=\frac{Z^{A\triangle\{y\}}}{Z^{\{a,y\}}}
=\mathbf E^{ay}B_\tau(\eta).
\tag{LM3}
\]

Take the free outer-volume limit with y fixed. All spin insertions and τ are fixed and finite, and Bτ is bounded local, so the same identity holds for the infinite-volume pair current used by P. Now take |y|→∞. Theorem 3.1 yields

\[
\frac{g(A\triangle\{y\})}{G(a,y)}
\longrightarrow L_{A;a}:=\mathbf E^{a\infty}B_\tau,
\qquad t^m\le L_{A;a}\le t^{-m}.
\tag{LM4}
\]

The limit is independent of the direction or sequence of remote y and independent of the chosen τ, since the left side of LM3 is independent of τ. Theorem 2.5 gives uniformity over all remote y outside a sufficiently large box, with A,a,τ fixed. More explicitly, if the total-variation distance of the τ-parity marginals is at most ε, the difference of the two expectations is at most (t^−m−t^m)ε. This is a fixed-local-operations modulus; it is not a uniform error bound when m or the supporting window grows.

Any fixed local spin observable O that is odd under global spin flip has a finite Fourier expansion O=ΣA odd cAσA. Thus 〈Oσy〉/G(a,y) converges to ΣA cA LA;a. For a signed observable this constant may have either sign or vanish. The positive lower bound in LM4 concerns a single feasible odd monomial, not an arbitrary odd linear combination.

This argument handles three fixed local sources plus one remote source **within one current** through a bounded local change of a pair-current law. It does not handle two independently remote sources within that same color: the required toggle would then grow with their separation.

## 3. Fixed finite edge deletions, including the conditioning denominator

Let F be a fixed finite set of lattice edges, H=Z³\F, and a lie in its unique infinite component. The coupling on surviving edges stays βc; no retuning or new critical hypothesis is made. Denote the free correlation functions on H by gH and GH. Let

\[
D_F=\{\eta_e=0\text{ for every }e\in F\}.
\tag{LM5}
\]

Parity summation in finite boxes proves that the parity marginal of the H current with sources {a,y} is exactly the full-lattice pair-current parity law conditioned on DF. This is a statement about parity, not the false identification of “even multiplicity” with “zero multiplicity.” Indeed the full integer-current event ne=0 on F has probability (cosh βc)^−|F| times the parity event DF. Since conditional even multiplicities on F are independent of the remaining edges at fixed parity, either conditioning gives the same law on the surviving-edge parities.

Here is a uniform-in-y positive denominator with F,a fixed. Choose a finite cube B containing F,a such that a and every boundary vertex of B belong to one component of H restricted to B. This is possible because the finite defect is inside a smaller cube, the outer lattice shell is connected, and a has a finite H-path to that shell. Set M=|E(B)|. For y outside B, condition on all parity bits outside E(B) in a finite ambient box. The required parity boundary inside B is {a}△b, where b is the set of vertices incident to an odd number of occupied crossing edges. Its cardinality is even. It is supported on a and the boundary of B, hence has a T-join using H∩E(B). Choose one such internal parity configuration; it avoids F.

Every internal parity weight is at most 1, there are at most 2^M configurations, and the chosen configuration has weight at least t^M. Equivalently, the deterministic refill that keeps the exterior and replaces the interior by this chosen T-join has at most 2^M preimages; no injectivity of this refill is assumed. Consequently, for every feasible exterior configuration,

\[
\mathbf P^{ay}(D_F\mid\eta_{E\setminus E(B)})\ge(t/2)^M,
\qquad \mathbf P^{ay}(D_F)\ge q_*:=(t/2)^M>0.
\tag{LM6}
\]

The bound survives the outer-volume limit and then the IIC limit. Thus q∞:=Pa∞(DF)≥q*. Finite components of H inside B cause no problem: the chosen internal configuration has no sources there. The assumption that a lies in the infinite component is essential; if a is isolated from all sufficiently remote y, GH(a,y)=0 and the proposed normalized ratio is undefined.

Suppose A is fixed odd and τ can be chosen inside H with ∂τ=A△{a}. Then LM3 applied on H, followed by the conditional representation, gives

\[
\frac{g_H(A\triangle\{y\})}{G_H(a,y)}
=\frac{\mathbf E^{ay}[B_\tau\mathbf1_{D_F}]}{\mathbf P^{ay}(D_F)}
\longrightarrow
L^H_{A;a}:=\frac{\mathbf E^{a\infty}[B_\tau\mathbf1_{D_F}]}{q_\infty}.
\tag{LM7}
\]

Again t^|τ|≤LH≤t^−|τ| and convergence is uniform over sufficiently remote endpoints with all local data fixed. For example, if the joint local parity marginals on F∪τ differ by at most ε in total variation, the difference of the corresponding conditional expectations is at most 2t^−|τ|ε/q*. This bound explicitly exhibits the fixed-deletion conditioning loss.

The existence of τ⊂H is precisely the even-parity condition for A△{a} in every component of H. If it fails, then for all sufficiently remote y in the infinite component at least one component has an odd number of sources in A△{y}; the numerator is identically zero in the free state. These zero cases must not be assigned a positive LM4 coefficient.

The finite-deletion argument is our deduction, not an unqualified assertion that P states a uniform theorem on all finitely deleted graphs. It covers each fixed graph from the actual NS finite-deletion family separately. It does not supply a common cutoff or constant for the random family along an increasing transcript.

## 4. What this says about the three-local/one-remote U4 term

There is a useful simplification on the undeleted lattice. Apply LM4 with A={z},a=0, and call the positive limiting ratio ℓz. Translation invariance and replacement of y by y−z give ℓzℓ−z=1. Reflection and the direction-independent limit give ℓz=ℓ−z. Hence

\[
\lim_{|y|\to\infty}\frac{G(z,y)}{G(0,y)}=1
\quad\text{for each fixed }z.
\tag{LM8}
\]

Use this unit's nonnegative convention U4=Wick−g4 throughout the formulas below. The opposite convention was used in an early author message; that message is superseded by this explicit definition. For fixed w,x,c (including repeated labels, interpreted algebraically) and remote v, LM4 and LM8 imply

\[
\frac{U_4(w,x,c,v)}{G(c,v)}
\longrightarrow
G(w,x)+G(w,c)+G(x,c)
-L_{\{w\}\triangle\{x\}\triangle\{c\};c}.
\tag{LM9}
\]

On a fixed deleted H the correct expression retains the singleton ratios:

\[
\frac{U_{4,H}(w,x,c,v)}{G_H(c,v)}
\longrightarrow
G_H(w,x)+G_H(w,c)L^H_{\{x\};c}
+G_H(x,c)L^H_{\{w\};c}-L^H_{\{w\}\triangle\{x\}\triangle\{c\};c},
\tag{LM10}
\]

whenever c is in the infinite component, with feasible/zero cases handled as above. Finite deletion breaks translation and reflection symmetry, so replacing these singleton coefficients by 1 would be unjustified.

LM9–LM10 establish a ratio limit, not its vanishing or its Wick value. In particular the unknown local odd coefficient remains. Full-Gaussian δ→0 does not, by this argument, identify that coefficient at one fixed local insertion or permit exchanging a growing local window with the remote-endpoint limit.

## 5. Absolute mixing and the separate outer-insertion boundary

Theorem 2.5 (2.8) is an absolute additive estimate, not a relative error multiplied by P(E)P(F). Nevertheless a limited same-color insertion is a legitimate derived consequence. Let Q be its single-pair current parity law, f an inner observable with 0≤f≤1, and υ a finite edge set entirely in the outer region with ∂υ={b,c}. Set W=Bυ and j=|υ|. The parity toggle maps the pair source to its symmetric difference with {b,c}. Since f is unchanged by this outer toggle, the changed-source law satisfies the exact finite-volume identity

\[
\mathbf E_{\rm changed}f=\frac{\mathbf E_Q[fW]}{\mathbf E_Q W}.
\tag{LM11}
\]

The same identity survives the fixed-source free outer-volume limit. By layer-cake integration of (2.8) over the events {f>s} and {W>z},

\[
|\operatorname{Cov}_Q(f,W)|\le\varepsilon\operatorname{osc}(W),
\qquad
|\mathbf E_{\rm changed}f-\mathbf E_Qf|
\le\varepsilon\frac{\operatorname{osc}(W)}{\mathbf E_QW}
\le\varepsilon(t^{-2j}-1).
\tag{LM12}
\]

Here EW≥t^j and osc(W)≤t^−j−t^j. No future conditioning or color splitting is used. This provides a uniform statement for outer insertions whose toggle size is bounded in advance. It does not provide a rate for the full four-macroscopic-source law: when b and c separate on a growing scale, every such connecting toggle can grow, and LM12 exposes rather than removes the normalization loss. The theorem does not give a usable comparison between its required separation N(ε,n,s) and this growing j. Fixed local finite-deletion conditioning introduces its additional fixed denominator q*; it does not improve this loss. This section is a scope calculation, separate from the fixed-local ratio theorem LM1–LM10.

## 6. Exact next bottleneck for the original NS experiment

The usable primary input is a qualitative fixed-local ratio theorem, valid without the extra IM-H/IP-H branch assumptions and therefore also on that branch. The derived finite-deletion extension uses the same zero-field free correlations at the original βc. It neither changes the four-Gaussian-mark law nor conditions on a future NS event.

For the k=1 allocation term, if w,x,c0 and the deleted set truly remain fixed while v0 escapes, LM10 gives a legitimate asymptotic coefficient. To turn this into a payment under the actual original NS law, one still needs a legitimate control of that coefficient/Wick contrast and of the error after integrating the actual evolving source/deletion configuration and query time. The proof supplies no domination uniform in the toggle size, deleted history, or local source count. A one-pair-per-color mixing theorem cannot be read as an unrestricted two-pairs-in-one-color theorem. The extensions proved here are the strictly three-fixed-local/one-remote ratio and the separately quantified bounded-size outer insertion of LM11–LM12.

The task therefore has a positive, narrow answer: there is a proved critical three-dimensional source-mixing/IIC input, and it gives the fixed odd insertion ratio needed for a correctly ordered local limit. It does not yet give an annealed original-NS capture or cumulative information bound. No conclusion is drawn about the absence of stronger literature: this was two directed searches followed by the two relevant primaries, not an exhaustive search.

## 7. Provenance and storage

Mathematical authorship of LM1–LM10 and the fixed-deletion denominator argument: native, derived during this bounded task. Root proposed the precise outer-positive-toggle scope question leading to LM11–LM12; the layer-cake and parity-toggle calculation was reconstructed by native, so this final scope calculation is a joint author contribution. Panis and ADC retain attribution for their published results. This document is not a claim of literature novelty. No independent-review status is attached.

The companion JSON records exact cached bytes/hashes, actual line scopes, and the two search queries. Neither full downloaded HTML/PDF nor unread references are counted as full-paper reading. Canonical incorporation, if desired, requires root's adoption and the normal review procedure; none was performed here.
