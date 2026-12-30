# Independent review of the additional IT monotonicity proof source

Unit **Ising 3.3.10**, 2026-10-12 UTC. Reviewer: **/root/batch24_integration**. Review object: the complete source-adoption candidate [MS](it-monotonicity-source-addendum.md), all 72 LF and MS1–MS5, together with the complete 341 LF of its operative peer AM59 source. **Verdict: scoped PASS, no mathematical R1.** The precise reviewed bytes, direct-reading depth, reconstructed proof and exclusions are below.

This is one independent review of this additional proof-source adoption. It is **not** a new IT mathematical review vote, an IID review vote, a review of the peer's eighth-energy application, or a retrospective claim that the printed CJN proof has been audited. The reviewer did not contribute to MS or AM59. The reviewer's earlier IT review and subsequent navigation work are separate roles and do not increase the vote count here. At this report's freeze, the MS author's complete reception of this report is still pending.

## 1. Frozen objects and exact scope

The entire target MS candidate has **7,590 UTF-8 bytes / 72 LF**, Git blob **2a67928200d595e246d2ef0d6d4cf8f18b681238**, SHA256 **26657235e2e7966435fad21cc7d2247bcc872f28160ffdfa14de7a14279a3c30**. Its local initial-freeze mirror is byte-for-byte identical. This review binds those complete bytes, including the pending source-adoption status; the reviewer has not changed them.

The operative AM59 main, [all-order-coupling-monotonicity.md][AM], at the recorded immutable commit **6b7e5da0cef605f91d518621e50f480cf9ab9e24**, has **23,307 bytes / 341 LF**, Git blob **46c8717eda97e0b68b39a30870c454fee9cbeb36**, SHA256 **67ee0dfe71695629221c9cadc630db5b735a9b0b2cc8bb8dcbbdd1548c09a25e**. I verified these identities from the complete locally retained bytes and independently checked the finite proof AM1–AM21. I read the later application and provenance sections as part of that complete file, but did not adopt or adjudicate the unseen premises of AM22.

The canonical [IT main][IT] remains **21,602 bytes / 290 LF**, Git blob **45a20db26c280f154ae5a694d0a7eafa8b69ae7d**, SHA256 **2d0bc8657061ade19c0dd61389e19b04e73a9f9d9d1dfffd12c443a29e3e56aa**. Its sole existing [review](batch26-native-temperature-review.md) remains **25,809 bytes / 298 LF**, Git blob **21cd1312cfa04866cc505339f80a0f1bbfa26e52**, SHA256 **c3e3e26130e66a7ada23ebefefeb1a2fd7705df333efccc09cf1aa96d06e3d57**. Neither historical object is revised or receives a second vote through this report.

## 2. Actual direct reading and source-depth ledger

I actually read all **72 LF** of MS and all **341 LF** of AM59 in full, with every line displayed and no elision. The finite proof was reconstructed from those mathematical contents, not inferred from a peer PASS or a title. The current IT identity was freshly checked; the operative contiguous passages **LF 1–58, 197–228 and 265**, totaling **91 LF**, were freshly read for this source adoption. They contain the fixed Gaussian source, IT2–IT5, IT24–IT27, and the fixed-source/all-real-scale order.

I had previously read and reviewed the entire IT mathematical manuscript in the earlier IT task and had freshly read the complete 290 LF canonical IT again during the separate IID review. Those completed earlier reads remain historical evidence on the same identity. The present 91 LF reading is not described as a new complete IT audit, and this report does not reopen the Gram, heat-kernel or nonlinear-integration dependencies.

The peer's first review has **16,696 bytes / 158 LF**, Git blob **59fd8cd1be681e6952b6a29482f25beafc605b04**, SHA256 **a853f711633973792b442e471c4f7169981d2e00aa67e13efdbc6536e463a7fb**. I freshly checked its identity only; I did **not** freshly read its text or use its verdict as a premise. MS records the author's own complete reading of that peer review. That is an attributed author reception, not this reviewer's reading and not an extra vote for MS, IT or IID.

I consumed the complete AM bytes retained from the root's recorded GitHub-plugin retrieval. I did not independently perform a new remote retrieval in this review. I did not freshly open the printed Shlosman or CJN papers, obtain either complete proof, read AM's author source JSON or second review, or inspect the older eighth-energy and printed-CJN audit files. The Shlosman/CJN attribution remains the bounded attribution recorded in AM and IT; no literature-priority audit or comprehensive validation of those papers is claimed.

The earlier temperature terminology note was identity-checked only in this review: **1,435 bytes / 15 LF**, Git blob **cc1b5df0d3ad36583353d7d0a80ce5b1631b24f8**, SHA256 **214ffe0651bf789bb525731ba2bafacc7281a7c8862fe2afe23eca621fa40919**. Its previously read correction remains separate. The reviewed mathematical direction is decrease of inverse temperature, hence physical heating.

## 3. Finite model, labelled occurrences and MS1–MS2

The operative theorem is for a finite set of physical spins, zero external field, finite pair interactions \(J_{xy}\ge0\) on distinct pairs, and normalized Gibbs expectations. An absent edge is exactly \(J_{xy}=0\). Coupling differentiation concerns a distinct physical pair \(u,v\). Field variables later introduced in the proof are generating variables for derivatives at zero; they do not turn the adopted theorem into a nonzero-field or random-field assertion.

Every cumulant input is a labelled occurrence. Distinct labels may map to the same physical spin. Thus an even list of length \(2m\) remains a list of length \(2m\) under a physical collision. Partitions, odd subsets, root averages and product-rule multiplicities are all over these labels. AM's sign convention is
\[
 U_J(B)=(-1)^{|B|/2+1}\kappa_J(B).
\]
In particular the four-spin quantity in MS5 is literally \(-\kappa_4\), including all coincident labels. The theorem does not say that every such quantity or derivative is strictly positive.

For MS1, all source coefficients are fixed and nonnegative. The zero source is allowed in this finite statement and gives zero deficit. The later IT Gaussian source is nonzero; its strict positivity and the validity of IT's denominators remain part of the existing IT argument. MS does not replace those arguments with a claim of strict monotonicity.

## 4. Current-series normalization and the base sign

AM3 uses \(2^{-|H|}\) in the spin partition. Expanding each edge exponential and averaging the independent fair spins leaves exactly the even-degree current sums, with no power of two:
\[
 Z_H(0)=\sum_{\partial n=\varnothing}w_J(n),\qquad
 Z_H(0)G_H(x,y)=\sum_{\partial n=\{x\}\triangle\{y\}}w_J(n).
\]
The products of exponential series give absolute convergence for finite couplings. Every weight is nonnegative, including at a zero coupling with \(0^0=1\). This supplies \(S_1\), the two-point sign, without using domain monotonicity or a higher Ursell inequality.

When \(x=y\), the parity sources cancel but the observable is \(\sigma_x^2=1\). Correspondingly \(G_H(x,x)=1\). This is a repeated physical occurrence, not a reason to discard the two labels. The same issue is retained in the component measure below.

## 5. Ghost switching, complete components and MS3

For nonnegative real physical fields, attach one ghost vertex with edge coupling \(h_x\). The normalized zero-field ghost partition equals the normalized physical-field partition: the two ghost-spin choices are interchanged by simultaneous physical spin flip. The representations of the physical mean by a spin–ghost two-point function and of the physical two-point function by the same physical pair follow with this normalization.

At a fixed total current \(N=n^1+n^2\), label all edge copies. A red/blue coloring has common weight \(\prod_e\widehat J_e^{N_e}/N_e!\); summing the \(\prod_e\binom{N_e}{n^1_e}\) colorings of a fixed split recovers exactly \(w(n^1)w(n^2)\). If the union connects \(r\) to the ghost, choose a labelled path using the total graph and an ordering independent of its colors. Flipping the colors on that path toggles both currents' parities at \(r,g\), and is an involution.

It maps source pairs
\[
 (\{u\}\triangle\{r\},\varnothing)
 \longleftrightarrow
 (\{u\}\triangle\{g\},\{r\}\triangle\{g\}).
\]
Every coloring on the right has an \(r\)-to-ghost path already in its second current. Consequently subtracting the product of means leaves precisely the source-plus-vacuum current pairs whose complete root component avoids the ghost. This argument also holds for \(u=r\).

If \(u\ne r\), parity forces the two source vertices into the same current component. If \(u=r\), the marked root remains present even though its parity sources cancel. Once its complete component is \(C\), every crossing current edge, including its ghost edges, has count zero. The induced pair of currents on \(C\) contributes \(W_{ur}(C)\); the unrestricted vacuum currents on the augmented complement contribute exactly \(Z_{\Lambda\setminus C}(h)^2\). This proves AM8 with no missing normalization factor.

After multiplication by \(Z_\Lambda(h)^2\), the two sides are entire in the finitely many physical fields. Equality on the nonnegative real orthant extends by the one-variable identity theorem successively in each coordinate. Division is legitimate near zero and at real fields. Therefore differentiating MS3 at zero is justified without signed current weights.

Substitution of the zero-field partition ratios gives
\[
 \omega_{ur}(C)=\frac{W_{ur}(C)Z_{\Lambda\setminus C}(0)^2}{Z_\Lambda(0)^2},
 \qquad
 \sum_C\omega_{ur}(C)=G_J(u,r).
\]
This positive measure has total mass \(G_J(u,r)\), and is not normalized by that mass. Zero-correlation channels therefore cause no division. In the repeated-root singleton channel, \(W_{rr}(\{r\})=1\); retaining it is essential. MS3 records the correct measure and full-complement ratio.

## 6. Even-partition differentiation and the factor \(2^{|\pi|}\)

For each occurrence use its own auxiliary field coordinate, adding all coordinates at a common physical site. Differentiation in distinct auxiliary labels then gives the repeated-spin cumulant literally. With complement observables extended by zero on \(C\),
\[
 D_C(B)=U_\Lambda(B)-U_{\Lambda\setminus C}(B),\qquad
 \partial_B\log R_C^2(0)=2(-1)^{|B|/2}D_C(B)
\]
for an even nonempty block. Odd derivatives vanish by global spin flip. There is no field dependence of the measure \(\omega_{ur}\).

The exponential derivative formula sums over partitions of the derivative labels. Each surviving block supplies one factor two, and the product of block signs is \((-1)^{|L|/2}\). The conversion from the \((|L|+2)\)-point cumulant to \(U_\Lambda(u,r,L)\) has exactly the same sign. Thus
\[
 U_\Lambda(u,r,L)=\sum_C\omega_{ur}(C)\mathcal P_C(L),
 \qquad
 \mathcal P_C(L)=\sum_{\pi\in\mathcal E(L)}2^{|\pi|}\prod_{B\in\pi}D_C(B).
\]
The empty polynomial is one and recovers the total mass of the component measure. This is an algebraic identity even when a highest-order deletion difference is signed.

The examples in AM13 have the correct labelled multiplicities: three pair partitions at order four; fifteen \((2,4)\) partitions and fifteen three-pair partitions at order six. Physical collisions neither remove labels nor divide these counts. Selecting the unique block containing one distinguished occurrence \(v\) yields AM14 with a factor \(2D_C(B)\) and the unchanged polynomial on its complement.

## 7. Deletion comparisons and the induction's order restriction

At order \(2j\), the upper comparison \(D_C(B)\le U_\Lambda(B)\) uses only the sign \(S_j\) in the induced complement. If a label lies in \(C\), the complement cumulant is zero because that argument is the zero random variable.

For the lower comparison, if a label lies in \(C\), \(D_C(B)=U_\Lambda(B)\ge0\) by \(S_j\). If all labels are retained, first set all couplings crossing \(C,C^c\) to zero. The retained marginal is exactly the induced-complement law; internal couplings on \(C\) may remain. Restore the crossing couplings along a finite straight path. The already established \(M_j\) makes its integrated derivative nonnegative. This proves the lower deletion sign only when that order's monotonicity is available.

In particular, before proving \(M_m\), the induction has \(S_j\) for \(j\le m\) but \(M_j\) only for \(j<m\). Hence every factor and polynomial of total derivative order at most \(2m-2\) is nonnegative. The difference of order \(2m\) need not have a lower sign yet. AM and MS use only its upper bound. I found no circular invocation of that missing lower sign.

This argument uses zero extension for an actually deleted observation. It does not set a retained isolated spin to zero or assume that its coincident-spin cumulants vanish.

## 8. Marked-block bound and the two averages in MS4

Let \(A\) have \(2m\) occurrence labels and append \(u,v\). For a root occurrence \(r\in A\), the derivative list in the component identity is \(\{v\}\sqcup(A\setminus\{r\})\). A block containing \(v\) is \(\{v\}\sqcup S\), with \(S\subseteq A\setminus\{r\}\) odd. The remaining polynomial has at most \(2m-2\) labels and is nonnegative by the preceding section.

Replacing only the marked-block difference by its upper bound \(U_\Lambda(v,S)\) is consequently legitimate. That quantity is independent of \(C\). Summing the remaining polynomial against the **same** measure \(\omega_{ur}\) is another exact component identity and gives \(U_\Lambda(u,A\setminus S)\), including when no derivative labels remain. Thus AM17 is
\[
 U_\Lambda(u,v,A)\le
 2\sum_{\substack{S\subseteq A\setminus\{r\}\\ |S|\ {\rm odd}}}
 U_\Lambda(v,S)\,U_\Lambda(u,A\setminus S).
\]
Both factors on the right have positive even order at most \(2m\). No sign of the left side was used.

For each fixed odd \(S\subseteq A\), exactly \(2m-|S|\) root occurrences are absent from \(S\). Averaging the preceding valid scalar bound over all \(2m\) roots gives coefficient \((2m-|S|)/m\). Interchanging the extra occurrences \(u,v\) and relabelling the odd subset by its complement gives coefficient \(|S|/m\) on the same product. Averaging these two scalar bounds yields coefficient one. This is exactly MS4/AM19.

The root counting concerns occurrences, including coincident physical roots. The argument neither contracts a graph edge nor differentiates a domain comparison.

## 9. Exact coupling derivative and simultaneous induction

For a distinct physical pair, finite partition differentiation gives
\[
 \partial_{J_{uv}}\log Z(h)
 =\kappa_{2,h}(\sigma_u,\sigma_v)+M_u(h)M_v(h).
\]
Differentiate in the \(2m\) labelled fields of \(A\). At zero field, the product rule leaves exactly odd subsets \(S\): each mean is odd, so its even-order field derivatives vanish. The derivative of the covariance is the \((2m+2)\)-point cumulant.

In the product term the two cumulant sign factors multiply to \((-1)^{m+3}\). Multiplication by the sign \((-1)^{m+1}\) defining \(U_J(A)\) therefore makes the product positive and the higher cumulant negative. The exact identity is
\[
 \partial_{J_{uv}}U_J(A)
 =\sum_{\substack{S\subseteq A\\ |S|\ {\rm odd}}}
 U_J(v,S)U_J(u,A\setminus S)-U_J(u,v,A).
\]
The finite partition is analytic and nonzero near each real parameter point. All derivatives commute, including at \(J_{uv}=0\); one-sided monotonicity on the nonnegative domain follows from these derivatives.

MS4 now proves \(M_m\). Only afterwards does the established \(S_m,M_m\) pair supply every order-\(2m\) deletion sign. The component polynomial at total derivative order \(2m\) then has nonnegative factors, proving \(S_{m+1}\). At \(m=1\), the only smaller polynomial needed in the marked-block argument is the empty one. Starting from the current-series \(S_1\), this gives \(M_1\), then \(S_2\), then \(M_2\), and continues for each finite \(m\).

This establishes the complete finite proof mechanism asserted in MS2–MS4, including the fourth-order monotonicity actually needed by IT. There is no induction limit in \(m\), imported all-order sign, or assumed higher-order monotonicity.

For completeness, the read AM21 coincident-extra-pair identity is consistent: a formal factor \(e^{t\sigma_u^2}=e^t\) has field-independent logarithmic derivative one. Applying the same positive-order field product rule gives \(U_J(u,u,A)=\mathcal C_{uu}(A)\). No physical self-interaction is added. The examples \(\kappa_2=1,\kappa_4=-2,\kappa_6=16\) of a repeated spin are also consistent with the marked singleton component. These checks do not add a strictness assertion.

## 10. MS5 is the exact ordered positive-source expansion

Finite cumulants are multilinear. For four copies of the unchanged source,
\[
 -\kappa_{4,\Lambda,J}(U_w,U_w,U_w,U_w)
 =\sum_{x_1,x_2,x_3,x_4\in\Lambda}
    w_{x_1}w_{x_2}w_{x_3}w_{x_4}
    U_{\Lambda,J}(x_1,x_2,x_3,x_4).
\]
The sum is over four ordered labels. There is no division by a multiplicity factorial, removal of coincident positions, or replacement by a distinct-site sum. Its coefficients are fixed and nonnegative.

The finite derivative in each coupling is therefore a finite nonnegative linear combination of the order-four derivatives just proved. For \(0\le J\le\widetilde J\), integrate the nonnegative directional derivative along \(J+t(\widetilde J-J)\), \(0\le t\le1\), to obtain the comparison. The uniform nearest-neighbor path \(J_e=\beta\) is a special case. Endpoints at zero coupling are allowed. Neither the coefficients nor the source normalization change with \(\beta\).

This verifies MS5 and the finite MS1 conclusion. A normalized ratio of moments or deficits would have additional denominator derivatives and does not follow from this expansion.

## 11. Fixed-source free limits require no derivative interchange

Fix a nonnegative \(w\in\ell^1(\mathbb Z^3)\), and write \(S_w=\|w\|_1\). For a finite truncation \(F\), put \(U_F=\sum_{x\in F}w_x\sigma_x\) and \(\delta_F=\sum_{x\notin F}w_x\). In every state and every free box,
\[
 |U_w|\le S_w,\qquad |U_w-U_F|\le\delta_F,\qquad
 |U_w^k-U_F^k|\le kS_w^{\,k-1}\delta_F
\]
for \(k=2,4\). The same estimates apply when the full source is first restricted to a box containing \(F\).

For each fixed finite \(F\), the free-box spin-moment limits used in IT pass both the second and fourth source moments. At zero field,
\[
 D(w)=3\langle U_w^2\rangle^2-\langle U_w^4\rangle.
\]
The displayed deterministic bounds give a uniform truncation error at most \(16S_w^3\delta_F\) for this expression. Thus both endpoint deficits converge for the full summable source after finite-source truncation and free-box limits. This quantitative bound is a review check of bounded moment passage, not a scale-uniform relative error claim.

For the same finite box and the same restricted source, MS5 already gives
\[
 D_{\Lambda,\beta}(w)\le D_{\Lambda,\beta_*}(w)
 \qquad(0\le\beta\le\beta_*).
\]
Passing its two endpoints in the preceding order gives the infinite-free-state comparison. There is no derivative to pass through the limit. No absolute continuity, differentiability, rate of free-volume convergence or temperature-uniform derivative bound is invoked.

At every fixed real \(R\ge1\), the full Gaussian \(w_R\) is nonnegative and summable, so this applies to the exact IT1 source. Only after that passage may the family range over all real \(R\). A growing-scale uniform box cutoff is not needed for this statement. The source and its normalization remain fixed during each such temperature comparison.

## 12. What is actually supplied to IT

The adopted conclusion is the unnormalized comparison in IT24,
\[
 D_\beta(w_R)\le D_{\beta_*}(w_R)=D_*,
\]
with the same complete Gaussian source and the same homogeneous free nearest-neighbor family. In the IT23–IT27 step, replacing \(D_s\) by this terminal upper bound has the correct direction in the denominator \(D_s^{2/3}\). The already established IT lower response can therefore use the constant \(c/(R^5D_*^{2/3})\) across the fixed interval. The additional proof source supplies precisely the same monotonicity input formerly adopted from the CJN theorem statement.

It supplies no monotonicity of \(\varepsilon_\beta=D_\beta/V_\beta^2\). The threshold argument still separately uses the monotonicity of \(V_\beta\), the value of \(D_*\), and the condition \(V_a>(D_*/\varepsilon_0)^{1/2}\). Nothing in MS changes IT's two max branches, the permitted interval \(0\le h\le\beta_*\), or its separate Coulomb-amplitude and small-deficit premises.

The direction \(\beta\mapsto\beta-h\) is decrease of inverse temperature and physical heating. The historical terminology correction remains a separate note; this review does not alter old IT bytes. No iid or correlated deletion law is introduced into this coupling comparison.

## 13. Exclusions, attribution and the original problem

AM59's finite root-current and marked-partition proof is sufficient for the adopted source. Its AM22 eighth-energy application refers to a different frozen manuscript with further hypotheses, constants, norms, normalizers and limit claims. Reading those references in the AM main is not reading those premises. This review neither adopts nor validates that application, the old Gram or positive-time budgets, or the separate audit of printed CJN auxiliary arguments.

The peer manuscript credits the theorem statements to Shlosman and Camia–Jiang–Newman and identifies its own recorded authors for the alternative finite proof. MS retains that attribution and makes no priority claim. The proof checked here stands on the finite current expansion, path-coloring bijection, analytic differentiation, finite partitions and induction actually displayed in AM. No inaccessible primary proof is silently supplied by a citation.

This additional source does not establish a nonzero limiting normalized deficit, native-capacity response, correlated-obstacle comparison, random-field version, uniform relative source budget, positive-time flow estimate, or Gaussian-observation extension. It does not prove fixed pure-power normalization, full all-real-mesh field convergence, all Schwartz mixed moments, non-Gaussianity, the complete scalar OS package, separated-point regularity, or Möbius/special-conformal covariance. The original joint problem remains **OPEN**.

## 14. Adoption decision and completion boundary

**PASS for the complete 7,590-byte / 72-LF MS candidate identified in Section 1.** All MS1–MS5 have been checked against the exact finite AM proof and the exact IT fixed-source use. I found no missing sign, normalization, occurrence factor, induction premise, coupling endpoint condition, or required derivative interchange in this scope. There is no R1 or requested mathematical revision.

The complete operative AM main was read and AM1–AM21 were independently reconstructed; the direct IT passages and all newly claimed reading depths are specified above. The author's own source reading, peer review, this source-adoption review and the older IT/IID reviews remain separate records. This report contributes one noncontributor source-adoption verdict and zero new IT or IID mathematical votes.

The reviewer wrote only this review file in the unit. The target MS note remains at its pending candidate freeze until its author actually receives the entire report and performs any separately recorded status-only update. The reviewer did not edit the MS main, IT main or review, AM peer files, navigation, other units or remote repository state. Code was used only for file identity and text handling; no numerical experiment, graph enumeration, symbolic proof computation or simulation substitutes for the mathematical checks above.

[AM]: https://github.com/TheorySwampland/ising-model/blob/6b7e5da0cef605f91d518621e50f480cf9ab9e24/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/restart-2026-10-12-0118/all-order-coupling-monotonicity.md
[IT]: https://github.com/TheorySwampland/ising-model/blob/2fd24faa576655fa8f5a339dbb06c2e4ee870736/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-temperature-response.md
