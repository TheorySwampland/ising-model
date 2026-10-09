# A further original-law affinity sector: complementary sources at the queried edge

2026-10-09 UTC. Ising 3.3.4, audit_native. **Author-frozen analytic candidate, awaiting complete nonauthor review.** This is a new scratch continuation after frozen AF and RA. It changes no existing manuscript, original query policy, current law or peer file.

The whole second-colour affinity budget of peer HG also pays a first-colour sector whose sources need not match: on the actual query component, or a genuine one-vertex side containing the query and both targets, their projected difference may be exactly the two endpoints of the queried edge. A bounded coordinate transformation pays this sector at all source odds and all actual detour lengths. The remaining unmatched occupation is thereby restricted to the complement of a strictly larger union of certificates. No estimate for the frequency of these certificates, the size of a query core, or the total remaining occupation is claimed.

## 1. Unchanged original laws and the additional certificate

Use exactly AF/RA's original generating law μ, marked original law P, proper first-colour comparison Q₁ with initial χ₄/c, and second-colour comparison P₂ with the unchanged initial π⊗π. The original nominal sources begin at (a△b,0), and both parities are queried synchronously according to the original fixed vertex and incident-edge orders. T stops normally or immediately before a queried deletion first separates x and y. The response-selected K/m law is not substituted for Q₁.

At an actual retained nonbridge query e=uv in the current graph H, write S₁,S₂ for its feasible nominal residual boundaries, b₀=G_G(x,y), and
\[
 r_j=\frac{g_H(S_j\triangle xy)}{g_H(S_j)},\qquad
 h_j^2=(\sqrt{q_j}-\sqrt{p_j})^2+
        (\sqrt{1-q_j}-\sqrt{1-p_j})^2.
 \tag{EA1}
\]
Here p_j is the original colour-j odd probability and q_j is its genuine target-source-changed probability, conditional on the same prefix. These are the local kernels in the respective P/Q₁ and P/P₂ comparisons. All spin/source labels reduce modulo two; physical marks retain their multiplicities.

The microscopic tangent is the fixed t∈(0,1). The following local proof needs only that this actual queried edge has tangent t; the critical application uses the fixed original t on every surviving edge. In finite graphs all relevant even correlations on a positive connected graph are strictly positive. The fixed-prefix critical extension is stated in Section 7.

Let C be the query component. Define an **endpoint-complementary certificate** by either of two actual conditions:

1. The targets lie in C and \((S_1\triangle S_2)\cap C=\{u,v\}\).
2. There is a genuine one-vertex decomposition C=H₀∪H₁ with intersection {z}, no cross-edge between its exclusive sides, and e and both targets lie in H₀. Project each source to H₀ by the exact parity convention
\[
 T_j=(S_j\cap(V(H_0)\setminus\{z\}))\triangle
 \bigl(\{z\}\ \hbox{if }|S_j\cap(V(H_0)\setminus\{z\})|
       \hbox{ is odd, else }\varnothing\bigr).
 \tag{EA2}
\]
Then require \(T_1\triangle T_2=\{u,v\}\).

The source at the attachment z is assigned by this parity, not copied from its global membership. Sources may have arbitrary cardinality and nonzero charges outside H₀. Only an actual factorization of the undeformed residual graph is allowed. A choice of a certificate uses the prefix and the target pair; it observes no later answer. Existence defines one yes/no event and is not counted with certificate multiplicity.

For the whole-component certificate set H₀=C and T_j=S_j∩C. In the one-vertex case, H₀−e is still connected: an alternate simple u–v path in C−e cannot profitably leave H₀ through the sole attachment z and return through the same vertex. Thus e is a nonbridge in the certified side as well. Positive component/source factors outside this side cancel separately within each colour's source ratio and conditional parity kernel, by the credited HG20a/AD factorization. They need not be equal between colours.

## 2. Exact reciprocal coordinates for the two colours

Work on the certified side, put D=H₀−e, and T=T₁. The certificate gives T₂=T△uv. Abbreviate
\[
 a=g_D(T),\quad b=g_D(T\triangle uv),\quad
 a'=g_D(T\triangle xy),\quad b'=g_D(T\triangle uv\triangle xy).
 \tag{EA3}
\]
All four numbers are positive on the feasible connected side. Set
\[
 N=a+tb,\quad N'=a'+tb',\quad
 M=b+ta,\quad M'=b'+ta'.
\]
The original and changed odd probabilities and source ratios are exactly
\[
 p_1=\frac{tb}{N},\quad q_1=\frac{tb'}{N'},\quad r_1=\frac{N'}N,
\]
\[
 p_2=\frac{ta}{M},\quad q_2=\frac{ta'}{M'},\quad r_2=\frac{M'}M.
 \tag{EA4}
\]
The common single-edge factor (1+tG_D(u,v)) cancels from each spin-normalized ratio. The other-side source factor has already canceled within its colour. Therefore no uncontrolled ratio of the two outside source partition functions occurs in EA4.

For positive a,b,
\[
 t\le\frac{b+ta}{a+tb}\le t^{-1}.
\]
For example M−tN=(1−t²)b≥0 and N−tM=(1−t²)a≥0. Apply this also to a′,b′. It gives
\[
 \boxed{\quad t^2\le\frac{r_1}{r_2}
 =\frac{M/N}{M'/N'}\le t^{-2}.\quad}
 \tag{EA5}
\]
This bound uses neither a lower source partition correlation nor a bound on b/a, a′/a, a detour length, or a late likelihood. The reciprocal relation between probabilities can also be written
\[
 p_2=\frac{t^2(1-p_1)}{p_1+t^2(1-p_1)},\qquad
 q_2=\frac{t^2(1-q_1)}{q_1+t^2(1-q_1)}.
 \tag{EA6}
\]
In general p₁ and p₂ differ, so HG's exact source-matching identity is not being asserted on this new sector.

## 3. Uniform Hellinger comparison without a probability cutoff

Here is the elementary normalization estimate used below. If D₀ is invertible and u,v are unit Euclidean vectors, then
\[
 \left\|\frac{D_0u}{\|D_0u\|}-
             \frac{D_0v}{\|D_0v\|}\right\|
 \le\frac{2\|D_0\|}{s_{\min}(D_0)}\|u-v\|.
 \tag{EA7}
\]
Indeed add and subtract D₀v/||D₀u||. The norm of the resulting difference is at most
\((\|D_0(u-v)\|+|\|D_0u\|-\|D_0v\||)/\|D_0u\|\),
which is at most the displayed right side. Applying the same argument to D₀⁻¹ gives the reverse comparison with its identical condition number. No differentiability or limiting source-odds assumption is required. The factor two is a safe explicit bound; no optimality is claimed.

The first-colour square-root probability vectors, in even/odd order, are
\[
 U=\frac{(\sqrt a,\sqrt t\sqrt b)}{\sqrt N},\qquad
 V'=\frac{(\sqrt {a'},\sqrt t\sqrt {b'})}{\sqrt {N'}}.
\]
Their squared Euclidean distance is h₁². Swap the two coordinates of both second-colour vectors, an isometry that preserves their distance. The resulting vectors are
\[
 \frac{(\sqrt t\sqrt a,\sqrt b)}{\sqrt M}
 =\frac{D_tU}{\|D_tU\|},\qquad
 \frac{(\sqrt t\sqrt {a'},\sqrt {b'})}{\sqrt {M'}}
 =\frac{D_tV'}{\|D_tV'\|},
 \quad D_t=\operatorname{diag}(\sqrt t,t^{-1/2}).
 \tag{EA8}
\]
The condition number of D_t and D_t⁻¹ is t⁻¹. EA7 in both directions proves
\[
 h_1^2\le4t^{-2}h_2^2,\qquad h_2^2\le4t^{-2}h_1^2.
 \tag{EA9}
\]
Combine this with EA5. With \(K_t=4t^{-3}\ge1\), the useful weighted comparison is
\[
 \boxed{\quad
 \sqrt{r_1/b_0}\,h_1^2\le
 K_t\sqrt{r_2/b_0}\,h_2^2.
 \quad}
 \tag{EA10}
\]
This is pointwise on every endpoint-complementary certificate, with the original b₀ in both weights. The reverse weighted comparison holds with the same constant but is not needed. Repeated targets give a′=a,b′=b, zero Hellinger costs and r₁=r₂=1, consistently with all formulas. Positive finite-coupling source sectors suffice; the elementary vector estimate also covers zero coordinates whenever the total vectors remain nonzero.

## 4. A real original-law payment for the enlarged union

Let I_eq,k be HG/AF's union of exact projected-source-matching certificates, and I_end,k be the new endpoint-complementary union. Write
\[
 I_{+,k}=\mathbf1_{\{I_{\rm eq,k}=1\ \mathrm{or}\ I_{\rm end,k}=1\}}.
\]
On an exact match, HG gives r₁=r₂ and h₁²=h₂², hence EA10 with constant one. On an endpoint-complementary certificate EA10 holds with K_t. Thus the union itself obeys the same K_t bound, even if two different certificates happen to be available; their costs are not added.

The complete independently reviewed peer HG14 budget is
\[
 E_P\sum_{k<T}\sqrt{r_{2,k}/b_0}\,h_{2,k}^2\le2l\le2\delta.
\]
Nonnegative summation of EA10 on the predictable union therefore proves
\[
 \boxed{\quad
 \mathcal H_{1,+}:=E_P\sum_{k<T}I_{+,k}
      \sqrt{r_{1,k}/b_0}\,h_{1,k}^2
 \le2K_t l\le2K_t\delta.
 \quad}
 \tag{EA11}
\]
The same payment holds after any common earlier stopping time or any additional predictable mask in [0,1]. It is an unnormalized actual-law payment and does not divide by the mass of the selected sector.

To display the original occupation rather than a changed-law shorthand, the independent target prior cancels only to the square-root weight:
\[
 \mathcal H_{1,+}=
 \frac1V E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
 \sum_{x,y\in C(e_k)}w_xw_y I_{+,k}^{xy}
 \sqrt{G_G(x,y)r_{1,k}^{xy}}\,h_{1,k}^{xy\,2}.
 \tag{EA12}
\]
Targets in another residual component have no query response; cross-component targets have already stopped. A connected pair at a nonbridge query has not separated earlier. These are the same exact history-to-original-law identifications as AF23. All records are retained in the original μ average. This is not a rare-prefix pointwise obstruction or a resampled independent probe.

EA11 pays an additional affinity sector, not the corresponding sum of linear TV increments or KL increments without their own conversion hypotheses. In particular small affinity costs cannot alone be summed as a bound for local |q−p|. The existing retained lower-likelihood argument in RA is used only for a **lower** bound on the remaining occupation, as follows.

## 5. What remains outside the enlarged paid sector

Define the remaining first-colour affinity by the nonnegative summands with 1−I_+. AF12 proves the whole affinity chain is finite. AF14 and EA11 therefore give
\[
 \boxed{\quad
 \mathcal H_{1,\rm rest}\ge
 2[1+A-\sqrt{(1-d)(1-l)}-\sqrt{dm}-K_tl]
 \ge2[A-\sqrt{2\delta}-K_t\delta].
 \quad}
 \tag{EA13}
\]
Here A=E√a₀−1, d=P(E)≤l≤δ and m≤2 are precisely AF's original quantities. Only for the same-H corollary use A≥α_H>0. The rest still has a positive limiting affinity cost on a hypothetical δ→0 sequence in that H family. EA13 has no H premise before making this uniform assertion.

The stronger retained conclusion follows without changing the stopping policy or flags in RA. Let σ, M,η,ρ,s,Ω,ε_* be exactly RA2–9, where
\[
 \varepsilon_*=cMd+c\eta+e_\Omega+h(s)+\frac{cMl}{1-\rho}.
\]
Use EA11 in place of RA3 in the same already proved retained affinity lower bound. The rest now satisfies
\[
 \mathcal H_{\rm rest}^\sigma
 \ge2A-2\sqrt{c/M}-\varepsilon_*-2K_tl.
\]
Define \(\mathfrak U_{\rm rest}^\sigma\) by RA14 with 1−I_+ in place of 1−I_match. RA15–16 retain the same pointwise and ordinary-deletion proofs for this smaller predictable mask. Consequently
\[
 \boxed{\quad
 \mathfrak U_{\rm rest}^\sigma\ge
 \frac{\sqrt{c\eta}}2
 [2A-2\sqrt{c/M}-\varepsilon_*-2K_tl]_+-t^{-2}l.
 \quad}
 \tag{EA14}
\]
This step does not assume a finite mean lifetime and does not subtract two infinite transverse occupations.

Keep RA19's fixed same-H choices ρ=1/2, M=48/α_H², η=α_H/12, and its paid macro-mark and prospective-clock tails e_Ω,h(s)≤α_H/8. Then
\[
 \mathcal H_{\rm rest}^\sigma\ge
 \alpha_H-(9M+2K_t)\delta,
\]
\[
 \boxed{\quad
 \mathfrak U_{\rm rest}^\sigma\ge
 \frac{\sqrt{2\eta}}2[\alpha_H-(9M+2K_t)\delta]_+
 -t^{-2}\delta.
 \quad}
 \tag{EA15}
\]
The positive floor of RA21 follows with the sole change of its first small-deficit threshold to α_H/[2(9M+2K_t)]. Thus the original retained four-macro-mark, clock, likelihood and covariance sector must carry a positive transverse occupation outside **both** exact source matching and endpoint-complementary projected-source certificates, if that same-H small-deficit branch exists. This is a refinement of the missing upper-estimate target, not a solution of it.

## 6. Actual nominal source difference, and the scope of the enlargement

Let D_k=S₁,k△S₂,k. If the next queried edge is e=uv and its actual parity answers are ξ₁,ξ₂∈{0,1}, the original update is exactly
\[
 D_{k+1}=D_k\triangle
       \bigl(\{u,v\}\ \hbox{if }\xi_1\ne\xi_2,
                        \hbox{ else }\varnothing\bigr).
 \tag{EA16}
\]
This follows by taking the symmetric difference of the two nominal boundary updates. It keeps the entire original query rule: the next origin is the first charged vertex in S₁∪S₂, not necessarily a vertex of D. The proof does not assume either source has two points.

For a nonbridge, the query component stays connected after deletion. If its current difference is {u,v}, unequal answers make its two residual sources equal immediately afterwards; equal answers leave their difference {u,v}. In a fixed actual one-vertex certificate, the projection in EA2 is linear for symmetric difference over F₂, so its projected difference has the same endpoint-toggle update when the query lies on that side. A query at the attachment is included in this statement.

This does **not** make the union of equality and endpoint-complementarity an invariant class. The just-queried edge disappears. A subsequent query may have other endpoints, and a source mismatch at the endpoints of a previously deleted edge need not be complementary for the next query. Conversely a differing answer from a matched source state creates a two-endpoint difference at the deleted edge. No deterministic frequency, return time, total charge count or paid transport of all source differences is inferred from EA16.

The sector is strictly larger than exact matching as a local statement. For a finite positive plaquette graph with the original fixed-order NS rule, take its least vertex u and its first incident neighbour v as the generating physical pair. The first query is e=uv, a nonbridge, and the sources are {u,v} and empty. They cannot agree on any genuine query side containing e, because both generating endpoints lie in that side and their projected difference remains {u,v}. They are endpoint-complementary. Choose the target pair (u,v) too. On D=G−e let γ=G_D(u,v)∈(0,1). Then a=γ,b=1,a′=1,b′=γ, so
\[
 p_1=\frac t{\gamma+t},\qquad q_1=\frac{t\gamma}{1+t\gamma},
 \qquad p_1-q_1=\frac{t(1-\gamma^2)}{(\gamma+t)(1+t\gamma)}>0.
 \tag{EA17}
\]
The source and target pair priors have positive mass for a positive source. This proves that the additional certificate can pay a nonzero response rather than merely relabeling a zero-cost case. It is a finite actual-policy witness to strict enlargement, not a claim of uniform frequency or macro-separated mass in the critical model. No finite enumeration is used.

## 7. Fixed-source critical scope and remaining unpaid quantities

At a fixed critical physical tuple and actual finite queried prefix, the proper P, Q₁ and P₂ probabilities and positive feasible source normalizers are the inherited N/HG/KS objects. The new local EA3–10 calculation uses finite-dimensional edge reweighting and genuine component or one-vertex factorization. For an actual certificate, finite source-connecting paths and the nonbridge alternate path are eventually contained in true free outer boxes. The separator persists in the containing subgraphs. Positive free-state correlation convergence then passes these equalities and inequalities to the fixed prefix, as in HG20a/AD's declared passage.

No infinite block-tree selection is made. Multiple certificates define one measurable subset of the countable prefix space. The full Gaussian four-mark mixture is formed at a fixed real R; its source is unchanged and summable. HG's exact second-colour chain has mass-one stopped likelihood and finite total affinity budget. Multiplying it by the deterministic K_t and a predictable indicator, and summing nonnegative terms by Tonelli, proves EA11 directly in the actual critical law. There is no passage of an unbounded occupation through changing outer volumes, no source-uniform tilt constant and no expected-lifetime hypothesis.

The H-family premise enters only the strict lower corollaries in EA13 and EA15. None proves an intersection with an arbitrary Gaussianizing sequence or an all-real-scale fourth-deficit floor. The original fixed normalization, unique full-scale field and moment convergence, OS and full conformal covariance obligations remain open.

The still-unpaid sector may have a projected source difference containing more than two vertices, two vertices not equal to the current query endpoints, or no relevant one-vertex certificate. EA16 alone gives no small expected duration of these sectors. The local comparison does not require a small core, and it proves no probability that the actual query core is small. It is an additional uniform actual-law affinity payment with a precisely stated residual obligation.

## 8. Provenance and verification boundary

The direct mechanism adopted from peer 3.3.1 is HG's complete second-colour probability and weighted Hellinger chain, plus its exact one-vertex source projection. Its main `work/ns-second-color-hellinger-budget.md` was read completely at pinned commit `608d4b0c7548a225b38057faef6b4ed588ec7d8a`: blob `e7c8dd1d54f662859b484a0c81d77db00bc7a813`, SHA-256 `244287ab76a3dd4840fbd7e79225af827cfe029bb85e046d41090518cd7c8f1f`, 22,287 bytes/534 LF. The complete HG review section and final scope, LF180–265 of `work/review-p28-query-information-payments.md`, were read; its exact full-file blob is `6b7ca927b25bf61ca461c37290d848c1c580fe32`. AF's source ledger retains the full reading distinction. No HG theorem is adopted from the P28 report alone.

Own AF v2 and RA remain at their independent freezes. RA has received audit_scale's complete nonauthor PASS; its exact review is a separate source identity. EA13–15 reuse their explicitly proved first-colour lower accounts and original retained conversion, with the displayed increased payment constant. No prior source is reread merely to claim an additional review vote, and no new whole ADS/DSS or other primary-paper audit is asserted.

Audit_native derived the complementary-source coordinate swap, normalization comparison, all-prefix payment, exact source-difference update and the stated combination. Root requested investigation of the actual nominal source difference after the already paid matching sector; root did not supply these new proof steps. A proposal summary was sent to root after the derivation, before this freeze. Root's formation contribution to the unrelated uniform-coupling CW obstruction does not apply here.

Exact direct paths, versions and actual reading scopes are in `next-batch-endpoint-complementary-affinity-sources.json`. The finite plaquette witness is checked algebraically in EA17, not by a program. No mathematical checker, simulation, symbolic run, old enumeration or other numerical experiment was executed. Source hashes and tree comparisons are provenance operations only. All prior frozen and peer files are unchanged.
