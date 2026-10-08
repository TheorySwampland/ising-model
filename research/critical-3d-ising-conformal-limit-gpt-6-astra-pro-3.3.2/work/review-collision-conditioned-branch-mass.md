# Independent review of collision-conditioned occupied branch mass

Ising 3.3.2, 2026-10-07 UTC. Reviewer: frontier_intake. This is a non-author review of the CPB contribution written by occupied_proof_review after an owner-proposed route. I did not supply or derive the CPB contribution before receiving its frozen manuscript. I have read its complete 450 lines, reconstructed the arguments below, and independently checked the exact input contents used in this review. No unit, remote ref, or Forum content was modified.

## 1. Verdict and exact manuscript binding

**Pass, within the stated hypotheses and scope, for CPB1–CPB26.** I found no mathematical correction required in the frozen contribution. The new conclusion is a lower bound of order \(\chi_R\) for the conditional mean of a complete, everywhere-positive-weighted occupied branch count under the original self-source four-mark collision law. The ordinary two-point bubble cannot uniformly upper-bound that specified conditional statistic. The proof retains the probability of the collision event in every unconditional statement.

The reviewed contribution is:

| Field | Exact value |
| --- | --- |
| Scratch file | batch29-collision-conditional-branch-research.md |
| Complete bytes / lines | 28815 / 450 |
| Git blob | 8bf5f0cf915912748f7c65153bd331e7cefe19ed |
| SHA-256 | e529c0a974e64f15c779c6f36d2cb07f7cbc41055ce059cd6e7639bb90774658 |
| Read extent | Entire manuscript, including all source and limitation sections |

The claim depends on the already adopted critical state, infrared estimate, current convergence and double-vacuum screen, together with the particular positive-source fourth-kernel results identified below. These inputs are not replaced by generic positivity assumptions or by the status of a unit. No primary Ising theorem is proved afresh by this review.

The result does **not** establish a hard-window branch lower bound, a susceptibility-scale lower tail under the collision Palm law, a native odd-current branch or capacity estimate, or a scale-independent Binder deficit. It does not prove a non-Gaussian conformal scaling limit.

## 2. Exact source identity and actual reading scope

The eight source snapshots are in batch29-collision-branch-inputs, and their author-provided ledger is batch29-collision-branch-input-bindings.json. I independently read the ledger and recomputed the bytes, line counts, SHA-256 and Git blob hashes of all eight snapshots. Every value matched the ledger; every snapshot also equaled its referenced original local materialization byte for byte. The frozen CPB manuscript hash was independently recomputed as well.

For the repository paths below, the prefixes are:

- P331 = research/critical-3d-ising-conformal-limit-gpt-6-astra-pro.
- P332 = research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2.
- Pdef = research/critical-3d-ising-conformal-limit-defect.

| Source | Repository path and pin | Bytes / lines; Git blob; SHA-256 |
| --- | --- | --- |
| OC | P331/work/critical-collision-occupation-budget.md at 995e3259167d8cbda3e8b6b28ae0d73178d0737a | 12855 / 382; c63824888ac55f4063728e43da1e10a592d3295f; 7c41d07541d86e864e59c92872ba75f2538e3f90132b910a8f10ebecf20f87d9 |
| PC | P331/work/positive-source-clock-and-defect-adoption.md at 2031bf161d8620f4025ae10eba535b5b85d5a195 | 12381 / 293; 3571a9631fc76917a80bf74ad92fb48e89237c91; f7c44e4cdaa8b8fe6e3a6ad11da616aa42fbce76fe639607e67eda2a3e3dc0aa |
| MS | P331/work/ordinary-fold-mesoscopic-source-separation.md at 2031bf161d8620f4025ae10eba535b5b85d5a195 | 13754 / 314; 7561d5417e1bf8fe1140139ada40ab6290694c3d; 8dfb8091e30cbc05bdde1a392386517c14d1dee7418305b2feeb40c2d5ba1414 |
| CL | Pdef/work/current-localization.md at 124453281b0ab0f722675717893e5a2ae3d5ed6f | 12496 / 311; 6474e76899df1989d1ba200a30d3453a69f452e6; 1be17bb95e4c65308afcbf2a59c63c1dbc598c7de6693fc2405253719c7bb243 |
| WB | P332/work/weighted-occupied-branch-domination.md at 7a89aed09edef496e26dbd331c6c40e4c0036704 | 28495 / 546; eceef2ccac6342183095c8312586b92c7fc0f007; 3a4e2fd22d41f6480f75c1de4f8a6fb31b9d67b296f2cb888ec1a3cbf63af455 |
| NP | P332/work/native-prediction-hit-kernel.md at 7a89aed09edef496e26dbd331c6c40e4c0036704 | 33729 / 532; fe778f350455c9d04d3357d7e81571d00ab7e121; 3992a70e7c5bd9f0bd165ef1d6d81c19a0b47c735bf3fab46c5000f36b77ca70 |
| SV | P332/work/selected-vacuum-swap.md; matching entry in the published 7a89aed09edef496e26dbd331c6c40e4c0036704 baseline | 32563 / 448; a7b873611d51d627c1dc21c48bd053c1ac6be80e; 32b88d1278491b3bca71e5caa3dabf37a60319b0994402c2217bad69cafda83f |
| SG | P332/work/review-susceptibility-growth-adoption.md; matching entry in the published 7a89aed09edef496e26dbd331c6c40e4c0036704 baseline | 8468 / 164; 22771a99697143861cf82558d14db4f56ecc305f; 1bbadb9814e272441096295fc158815b0e71328d513f84c28a67d9243356c67a |

Publication evidence for WB/NP was inspected in the owner's retained batch28-full-readbacks.json: the commit is 7a89aed09edef496e26dbd331c6c40e4c0036704, both complete-content comparisons are true, and their blob/byte/SHA identities equal the freshly hashed snapshots. The SV/SG entries were also checked against batch28-published-baseline.json. This reviewer did not perform another remote fetch of these unchanged files. The publication evidence is stated separately from the fresh local byte verification.

OC, PC, MS, CL, WB and SG were read completely during this review. I reconstructed OC's actual-law normalization and sharper-seed occupation proof; PC's positive-cone fourth-root comparison; MS6–MS8; CL's source-monotonicity switch including repeated labels; WB's entire finite exploration and exponential theorem; and SG's non-strict susceptibility lower bound. Other statements in these sources, although read, are not thereby adopted as premises of CPB.

For NP, the present fresh read covered its complete Section 7; the only needed fact is the already credited twofold SV argument in Section 7.2. I authored the preceding batch's NP contribution, which already received a separate non-author review. I therefore do not present this source check as a new independent review of NP's projection or two-hub theorems. Those theorems are not CPB premises. The old fixed-finite-source transformation itself is independently reconstructed below from SV.

For SV, the present fresh read covered the finite current definitions at the start of Section 2, the complete screen statement and scope in Section 3, and complete Section 9, including SV34 and the exact count kernels. It did not re-audit the unused surplus-selection estimates. The reflected screen, local count convergence and primary correlation inequalities retain their existing own-unit input status.

The previous frontier intake inspected the primary DLQ Lemma 3.3 statement and proof with its first-source inclusion hypothesis. In this review I freshly rebuilt the corresponding step from the complete fixed CL manuscript; I did not reopen that primary paper or the primary GHS, DSS, MMS, infrared or Duminil-Copin–Panis papers. The complete retained derivations that use those named inputs were checked in the explicit scopes above. SG identifies its two original susceptibility sources at 21bffd256553e5c1d07b0ba5a71c80418b238a84, with blobs 4e52753101323f8d104c95965d2e9829aebdff97 and 291f4e8547cb2201c2b0be9a8de993ea032d4d8b; only the non-strict result is needed.

## 3. Physical source law, coincidences and normalization

For fixed \(R\), \(f_R\) has finite support. In a containing connected free box, the sum of
\[
f_R(a)f_R(b)f_R(c)f_R(d)G_n(a,b)G_n(c,d)
\]
over four independent ordered marks is exactly \(V_{n,R}^2\). Thus CPB5 is a probability law. Conditional on the marks, its currents are the two original independent current laws with source sets \(\{a\}\triangle\{b\}\) and \(\{c\}\triangle\{d\}\). In particular, the experiment has no auxiliary vacuum color.

The event \(E_4\) means all four physical marked locations lie in the complete union component of \(a\). It is not the event that four distinct source vertices exist, nor an event defined after removing equal marks. The current four-point identity is consequently
\[
D_{n,R}=2V_{n,R}^2Q_{n,R}(E_4).
\]
This verifies the factor of two and the distinction between \(\delta_{n,R}\) and the normalized fourth deficit \(D_{n,R}/V_{n,R}^2\).

Every all-equal tuple contributes \(f_R(x)^4/V_{n,R}^2\) to the probability of \(E_4\): each two-point factor is one, both source boundaries are empty, and connectivity of the physical mark to itself is reflexive. Hence CPB7 is valid without any off-diagonal collision estimate. If two or three marks coincide instead, they remain physical observations in exactly the same formula; their source boundaries are reduced only by symmetric difference. No diagonal subtraction is permitted or used.

For all sufficiently large real \(R\), a fixed positive core contains at least \(cR^3\) lattice sites with \(f_R\ge m>0\), so the conditioning event has positive probability. This positivity is used at fixed scale, never as a positive scale-independent amplitude.

## 4. The reused finite branch theorem really applies to these two currents

I independently reconstructed the finite WB argument rather than transferring its Gaussian source-plus-vacuum mass theorem. Conditional on both source marks and both parity graphs, the integer count distributions factor over edges. If either parity is odd, the union edge is forced occupied. If both parities are even, each color has probability \(1/\cosh\beta\) of count zero, so the union is occupied with probability
\[
p=1-\cosh^{-2}\beta=\tanh^2\beta.
\]
The remaining such edges are independent. Nothing in this calculation requires one current to have empty source boundary.

The WB exploration assigns every incident edge a unique first inspection time. Every nonroot discovered vertex has a distinct already inspected occupied parent, so its fresh degree is at most five. When its fresh degree is at least two, its two predictably selected fresh edges both open with conditional probability at least \(q=p^2\). Forced edges keep their algorithmic inspection time even when their status was already known from the parity conditioning. No random edge is queried twice, and the final random candidate set is not asserted independent.

Writing \(T_v\) for candidate weight, \(Y_v\) for successful weight and \(J_v=\sum_{z\in K}v_zk_z\), the complete-edge count gives
\[
J_v\ge3M_v-\tfrac12(\mathsf D_{H,v}+\mathsf G_{H,v}),
\qquad
J_v\le M_v+4T_v+5v_a.
\]
The first inequality includes closed component-boundary edges among inspected ambient edges; it retains missing ambient degrees. The second uses the nonroot bound five and root bound six. It follows that
\[
T_v\ge \tfrac12M_v-\tfrac18(\mathsf D_{H,v}+\mathsf G_{H,v})
-\tfrac54v_a.
\]
Successful candidates are genuine occupied-degree-at-least-three vertices, because the two fresh occupied edges differ from the parent. Thus \(L_v\ge Y_v\).

For a predictable trial weight \(s\in[0,m]\), the conditional success probability bound gives
\[
E[e^{-sI/m}\mid\mathcal F]
\le \exp[-q(1-e^{-1})s/m].
\]
The concavity of \(1-e^{-x}\) supplies this estimate uniformly on the bounded weight interval. Multiplying conditional factors through the finite stopped exploration proves
\[
E\exp[(\kappa T_v-Y_v)/m]\le1,
\qquad \kappa=q(1-e^{-1}).
\]
Combining the pointwise inequalities gives CPB9 with \(\alpha=\kappa/2\). Its constants, gradient coefficient, ambient boundary term and root coefficient agree with WB. The theorem can first be averaged over parities and marks and then used under the original \(Q\). It does not condition the exploration on its final cluster or on \(E_4\).

## 5. Conditioning, the logarithm and the positive observer

For every event \(E\) with \(\delta=Q(E)>0\),
\[
E[e^{X_v/m}\mid E]\le\delta^{-1}.
\]
Jensen gives \(E[X_v\mid E]\le m\log(1/\delta)\), which is exactly CPB11 after rearrangement. This reasoning does not require any positive conditional probability on an individual parity fiber. In particular, replacing this single logarithm by an expectation of fiber logarithms would be a different and potentially unusable bound; the draft does not do so.

Conditional Markov inequality similarly yields CPB12. It is an upper tail for the additive deficit \(X_v\), not a lower tail for \(M_v\) itself. Boundedness in each finite graph justifies both steps before any limiting argument.

For \(h_R(z)=\exp(-\|z-Rz_0\|_1/R)\), neighboring values have ratio between \(e^{-1/R}\) and \(e^{1/R}\). Hence, for each endpoint \(z\),
\[
|h_R(u)-h_R(z)|\le(e^{1/R}-1)h_R(z).
\]
Summing at most six neighbors gives CPB13, pointwise on every complete component. The coefficient after absorbing this gradient is
\[
\alpha_R=\frac{\kappa}{2}
-\frac{3\kappa}{4}(e^{1/R}-1).
\]
For \(R\ge4\), \(6(e^{1/R}-1)\le2\), and therefore \(\alpha_R\ge\kappa/4=\alpha/2\). The observer is used in both the mass and its gradient, including outside the positive core. A compact indicator would not satisfy the same absorption estimate.

The finite missing-degree term is at most the deterministic \(d_{n,R}\) in CPB15. At fixed \(R\), summability of \(h_R\) and escape of the free boundary imply \(d_{n,R}\to0\). The bound \(\sum h_R\le C(1+R)^3\) is uniform in the noninteger center \(Rz_0\), by three one-dimensional geometric sums. Conditional expectation preserves this deterministic boundary estimate without introducing a factor \(\delta^{-1}\). Since \(h_R(a)\le1\), the root term is at most \(5\kappa/4\). These observations prove CPB16 exactly.

The alternative random variable described after CPB16 is indeed bounded above by \(X_{h_R}\): subtracting the two leaves a sum of nonnegative terms from the gradient upper bound, the boundary upper bound and \(1-h_R(a)\). Its asserted conditional tail comparison is therefore valid.

## 6. The logarithmic loss is negligible for the stated critical input

Finite free-volume ferromagnetic monotonicity gives \(V_{n,R}\le V_R\). The compact-source bound is \(V_R\le C_fR^3\chi_R\). Together with the actual critical infrared estimate \(\chi_R\le CR^2\), this yields \(V_{n,R}\le C_fR^5\). Combining with the \(c_fR^3\) diagonal numerator gives
\[
\delta_{n,R}\ge c_fR^{-7},\qquad
\log(1/\delta_{n,R})\le C_f+7\log R.
\]
The exponent seven is therefore correct. This estimate is uniform over containing outer boxes, including without any finite-box lower susceptibility theorem.

At fixed \(R\), finite-spin moment convergence yields \(V_{n,R}\to V_R>0\), \(D_{n,R}\to D_R>0\) and \(\delta_{n,R}\to\delta_R>0\). The diagonal bound already guarantees the positivity of the limiting denominator and deficit. Identification with an infinite-current event is a later, distinct argument.

I also reconstructed the needed non-strict estimate in SG. In its retained notation, with \(X=\chi_{4n}\), the primary lower response input and the MMS upper comparison imply
\[
cn^3\le X^2+nXJ_{4n}.
\]
The infrared shell split gives \(J_{4n}\le C\sqrt X\): the inner contribution is \(Cr\), and the outer contribution is \(CX/r\), with \(r\) chosen of order \(\sqrt X\); the case when the inner region already covers the sum is harmless. Since \(X\le Cn^2\), the \(X^2\) term is also at most \(CnX^{3/2}\). Thus \(X\ge cn^{4/3}\), giving \(\chi_R\ge cR^{4/3}\) at all sufficiently large real radii after fixed-ratio comparison and integer rounding.

Only this non-strict result is used. Critical susceptibility divergence without a rate would not by itself make \(\log R=o(\chi_R)\). No pure-power asymptotic, exponent identification, positive amplitude, or strict susceptibility refinement is silently substituted.

## 7. Reconstructing the identical-source OC input

The variance and source-potential comparisons used by OC can be verified independently from MS6–MS8. If
\[
A_m=\operatorname{Var}\!\left(\sum_{x\in\{0,\ldots,m-1\}^3}\sigma_x\right),
\]
then \(A_m\le m^3\chi_m\), whereas \(A_{4m}\ge(2m)^3\chi_{2m}\). Partitioning the \(4m\)-cube into 64 translated \(m\)-cubes and applying the \(L^2\) triangle inequality gives \(A_{4m}\le64^2A_m\), hence \(\chi_{2m}\le512\chi_m\). Iteration gives the needed fixed-dilation comparisons. A compact source upper envelope and a fixed positive cube then give \(V_R\asymp_fR^3\chi_R\); for \(z\) in the smaller positive core, direct summation gives \(F_R(z)\ge c_f\chi_R\). These are infinite translation-invariant estimates, used after the fixed-scale free-box limit.

The sharper CL input, including repeated labels, is
\[
\mathcal T_{n,R,z}\ge\tfrac12F_{n,R}(z)J_{n,R}(z),
\qquad
J_{n,R}(z)=K_{4,n}(f_R,f_R,f_R,\mathbf1_z)\ge0.
\]
I checked why its source-monotonicity application is legal. After the prescribed switch, the first current has source set \(a\triangle z\), which is contained in the target set \(\{a,z\}\). The second source list is \(b,c,d,z\), with parity reduction only for its boundary. For each of the three physical occurrences \(i=b,c,d\), the relevant connection to \(z\) equals connection to \(\{a,z\}\) under the first pair-source law. Source monotonicity compares this to the vacuum first-current law. In both ensembles, the sum of the three occurrence indicators is \(1+2\mathbf1_F\), where \(F\) is the event that all four marked locations \(b,c,d,z\) are connected. This identity follows from source parity in the component of \(z\), and continues to hold when marks coincide.

Summing the three comparisons gives the required all-connected probability comparison. The four-point current identity converts it to the sharper shifted fourth deficit. This argument retains the first-source inclusion required by DLQ; it does not assume unrestricted monotonicity of a general current event. The further GHS product lower bound in CL was read but is not needed to establish CPB19 or the susceptibility-order OC conclusion.

Normalizing the occupation under the actual CPB law gives, exactly,
\[
D_{n,R}C_{n,R}
=2\sum_{z\in\Omega_R}\mathcal T_{n,R,z}
\ge\sum_{z\in\Omega_R}F_{n,R}(z)J_{n,R}(z).
\]
This confirms both factors of two and shows that OC and CPB use the same endpoint distribution. At fixed \(R\), every source and core sum is finite, so the spin expressions on the right pass to the critical state before a scale limit.

The source comparison in PC is also sufficient in its actual restricted form. The pointwise nonnegative fourth kernel makes \(D(a)^{1/4}\) monotone on nonnegative sources. The retained DSS-based positive-semidefinite fixed-pair matrices give the nonnegative-cone Hessian formula
\[
\nabla^2D(a)=12\sum_{i,j}a_i a_jD^{ij}\succeq0.
\]
Consequently \(D\) is convex on that cone. Homogeneity of degree four and convexity of its sublevel set make \(D^{1/4}\) subadditive there. This is not an assertion of a norm on arbitrary signed sources.

For two fixed nonzero nonnegative smooth profiles with positive cores, the PC coverings by translated Gaussian profiles and translated positive-core cubes bound each fourth-root functional by a fixed multiple of the other, uniformly in the large scale. Translation invariance is used only for infinite-state translated sources. The summable coefficients in those coverings have scale-uniform sums; fixed-scale \(\ell^1\) limits justify any infinite covering. In particular, for the fixed bump \(0\le\varphi\le\min(f,1)\) supported inside the core,
\[
D(\varphi_R)\ge c_{f,\varphi}D(f_R).
\]
This scalar comparison changes no current sampling law.

Using \(F_R(z)\ge c_f\chi_R\) on the core, nonnegativity of the fourth kernel, the inequality \(\varphi_R\le1_{\Omega_R}\), and then \(\varphi_R\le f_R\), gives
\[
\sum_{z\in\Omega_R}F_R(z)J_R(z)
\ge c_f\chi_R K_4(f_R,f_R,f_R,\varphi_R)
\ge c_f\chi_R D(\varphi_R)
\ge c'_f\chi_RD_R.
\]
Since \(D_R>0\), the limiting form of CPB19 proves \(\liminf_n C_{n,R}\ge c_f\chi_R\). The sharper seed is essential to this proof; the four-two-point product seed alone does not supply this cancellation of the original \(D_R\).

Finally \(h_R\ge e^{-3r}\) on \(\Omega_R\). Thus CPB20, CPB16 and the preceding occupation lower bound yield CPB21, with only the \(O(1)+7\log R\) subtraction. The susceptibility lower bound absorbs that subtraction and proves CPB2. Up to this point no infinite-current connectivity identification is necessary.

## 8. The complete-record limit identifies a real collision Palm law

I reconstructed the fixed-source transformation directly, with its original limited purpose. For finite even \(A\), choose a finite edge set \(F\) with \(\partial F=A\). The high-temperature parity expansion gives
\[
E_{\mu_0}t^{|F|-2|\eta\cap F|}=g_A,\qquad
0<g_A,\qquad
\frac{t^{|F|-2|\eta\cap F|}}{g_A}\le\frac{t^{-|F|}}{g_A},
\quad t=\tanh\beta_c.
\]
The lower bound \(g_A\ge t^{|F|}\) is uniform along the containing finite exhaustion for this fixed \(F\). Tilt by this bounded finite-local density, toggle parity on \(F\), and resample only its finitely many edge counts from the correct parity-truncated Poisson kernels. The exact finite expansion gives the original sourced current law. Bounded local convergence passes the equality to the chosen infinite current law.

Starting from two independent vacuum currents, applying the transformation separately to the two colors preserves independence of the resulting fixed-source currents. The product of two bounded densities preserves the event that the original double-vacuum union has only finite components. Resampling or toggling finitely many edges can merge only finitely many original finite components into each affected component. It therefore cannot create an infinite component. Empty source sets require no modification. This proves the qualitative two-source union finiteness already stated in NP Section 7.2 from SV34 and the retained screen.

No source-uniform constant emerges here, and the proof never uses one. The transformation constants do not enter the logarithmic probability estimate or the susceptibility lower bound.

For a fixed ordered tuple, a complete root record comprises its finite component vertex set, all internal binary union-support statuses, and the four physical marks; every crossing edge has count zero in both colors. Each particular record event depends on finitely many local current counts. Its probability passes by retained local current convergence. This can equivalently be formulated using the finite open/closed alphabet on those edges; the count kernels ensure the corresponding finite-alphabet convergence. Merely recording component vertices would not determine the branch degree.

There are countably many such finite records, and their limiting probabilities sum to one by the just-proved component finiteness. Pointwise convergence of these record probabilities therefore implies convergence in total variation: first cover all but an arbitrarily small limiting mass by finitely many records, pass that finite collection, then control both complement masses. This is the needed tightness argument for the nonlocal complete component, rather than an unsupported appeal to local weak convergence of connectivity events.

At fixed \(R\), the source support and hence the list of ordered source tuples are finite. Their weights converge by spin-moment convergence and \(V_R>0\). The mixture of record laws consequently converges in total variation under exactly \(Q_R\) in CPB23. The condition \(E_4\) is record-measurable because all four physical marks must belong to \(K\). Thus \(Q_R(E_4)=\delta_R>0\), and conditioning preserves record total-variation convergence at this fixed scale.

The relevant functions are bounded at fixed \(R\):
\[
|K\cap\Omega_R|\le|\Omega_R|,\qquad
0\le L_{h_R}\le M_{h_R}\le\sum_zh_R(z)<\infty.
\]
Their conditional expectations therefore converge, proving CPB24 and the existence of the outer limit in CPB2. The argument permits constants depending on \(R\); it gives no joint outer-box/scale rate.

The optional passage of the full exponential inequality is also valid. For a fixed \(R\), the full gradient density is summable. A fixed observer collar is eventually inside the outer graph; its remaining contribution is bounded by a deterministic summable tail. The boundary term tends to zero and every exponential is bounded above by \(\exp(\alpha\sum h_R)\), independently of the record and outer box at that fixed \(R\). Thus the unconditioned and then conditioned exponential inequalities pass. No infinite-volume conditional edge-product assertion is needed.

## 9. Bubble comparison and what remains multiplied by the deficit

For fixed \(A>0\), the actual infrared estimate gives an inner bubble bound \(C(1+M)\). Outside the \(M\)-ball, \(G^2\le(C/M)G\). Fixed-dilation comparison bounds the remaining susceptibility at radius \(AR\) by \(C_A\chi_R\); for \(A\le1\), monotonicity suffices. Therefore
\[
\mathcal B_{AR}\le C_A(M+\chi_R/M)
\]
for \(M\ge1\). If \(M\) exceeds \(AR\), the exterior sum is simply empty. Taking \(M\) of order \(\sqrt{\chi_R}\) proves CPB25 and the bound \(C_A\sqrt{\chi_R}\).

Combining with the just-proved conditional branch mean yields
\[
\frac{E_{\widehat Q_R}L_{h_R}}{\mathcal B_{AR}}
\ge c_{f,A}\sqrt{\chi_R}\longrightarrow\infty.
\]
This excludes a uniform ordinary-bubble upper bound for this exact conditional weighted occupied-degree statistic. It is a statement in the actual critical same-source experiment, with the specified full observer. It does not automatically transfer to hard-window branches, native odd branches, intersections or pivotal counts.

The unconditional identity remains
\[
E_{Q_R}[1_{E_4}L_{h_R}]
=\delta_R E_{\widehat Q_R}L_{h_R}
\ge c_f\delta_R\chi_R.
\]
Multiplying by \(2V_R^2\) gives \(c_fD_R\chi_R\) on the right. CPB26 retains exactly this amplitude. Neither the conditional mean nor its ratio to the bubble lower-bounds \(\delta_R\) by a positive constant. Vanishing normalized fourth deficit remains compatible with the result.

## 10. Claim-by-claim audit map

| Claims | Audit outcome and necessary restriction |
| --- | --- |
| CPB1–CPB3 | Pass. Full positive exponential observer; identical fixed compact source; conditional mean; ordinary-bubble comparison for this statistic. |
| CPB4–CPB7 | Pass. Four independent ordered mark sums; repeated physical marks; exact factor two; diagonal contribution used only to control conditioning cost. |
| CPB8–CPB12 | Pass. Original finite two-current product support after parity conditioning; complete-edge WB exploration; Jensen and conditional Markov after averaging; natural logarithm retained. |
| CPB13–CPB16 | Pass. Pointwise gradient absorption; actual finite missing-degree error; bounded root term; outer limit at fixed observer scale. |
| CPB17–CPB18 | Pass with retained actual critical inputs. Uniform polynomial diagonal probability and non-strict all-scale susceptibility lower bound; no pure-power asymptotic. |
| CPB19–CPB21 | Pass. Same-law OC normalization; sharper shifted-fourth-deficit seed and restricted scalar source comparison; only conditional occupation mean imported. |
| CPB22–CPB24 | Pass. Old SV34 twofold transformation; fixed finite marks; complete binary support record; fixed-scale positive conditioning probability; full-record total variation. |
| CPB25–CPB26 | Pass. Actual infrared bubble bound and fixed dilation; original collision/deficit amplitude retained in the unconditional mass. |

## 11. Remaining gaps and review independence

The main new argument is the event-conditioned WB budget, the positive observer that absorbs its own gradient, and its combination with the already proved identical-source OC occupation theorem. The finite branch exploration, sharper localization, scalar fourth-root source comparison, susceptibility bounds and fixed-source SV transformation retain their original credit. The paper's source and limitation sections make this division correctly.

OC supplies a conditional mean, so this argument cannot give a high Palm probability of susceptibility-order branch mass without a further lower-tail or moment argument. A high-probability additive comparison against the random component mass is insufficient by itself. Likewise, because branches can lie outside the core and can be carried by positive even edges, no hard-window or native odd-current conclusion follows.

The fixed-source law passage is qualitative and ordered: outer free exhaustion at each fixed real \(R\), then \(R\to\infty\). It does not establish a source-uniform arm estimate, simultaneous limit, Palm tightness across scales, almost surely nonzero Palm limit, negative moments, or the missing Binder amplitude.

This review used analytic reconstruction and source-content hashing only. No numerical experiment or automated proof certificate substitutes for a proof step. The frozen contribution was not changed. A later canonical copy needs an explicit byte/difference binding before this verdict is attached to a different manuscript identity.


## 12. Final canonical reread and dual binding

Final non-author canonical check by frontier_intake, 2026-10-07 UTC. Sections 1–11 above reproduce the complete frozen original review verbatim. Their historical description of the scratch manuscript remains visible; this section supplies the final canonical identity and records the later editorial changes. The original scratch review itself remains unchanged.

I read the complete final canonical manuscript, all 450 lines, after canonicalization. I also inspected the complete full-text diff against the frozen author manuscript and independently applied all three inverse replacements from batch29-canonical-proof-bindings.json. Each replacement occurred exactly once; the reversed final content recovered the original author manuscript byte for byte.

| Bound item | Complete bytes / lines | Git blob | SHA-256 |
| --- | --- | --- | --- |
| Original author manuscript, batch29-collision-conditional-branch-research.md | 28815 / 450 | 8bf5f0cf915912748f7c65153bd331e7cefe19ed | e529c0a974e64f15c779c6f36d2cb07f7cbc41055ce059cd6e7639bb90774658 |
| Original independent review, batch29-collision-conditional-branch-review.md | 28950 / 274 | 4b6c7f475b667a187c906da31ed34e85f5f4f653 | d7570f27cd29fe758260c5e146e857289dea0d0f877b52275fa646fc43c765f2 |
| Final canonical proof, work/collision-conditioned-branch-mass.md | 29371 / 450 | 103f4784270a30ebbe45a6638dee668dc3a416f9 | 5ea80c239911b3dc499b6a05f27de7f877c09ab4668341d08dd0e93035c50de1 |

The final canonical repository path is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/collision-conditioned-branch-mass.md. The complete bytes, line count, SHA-256 and Git blob in the final row were independently recomputed from that canonical file. This is a content binding; a subsequent batch-29 publication commit is to be recorded by the publication process.

The three edits are confined to provenance and review presentation:

1. The opening paragraph names the coordinating investigator and occupied_proof_review as the authors of the candidate route and its proof, and frontier_intake as the separate reviewer. The scratch manuscript's word “owner”, and the corresponding historical phrase in the preserved original review, mean the coordinating research agent /root. They do not assign a mathematical contribution to the human repository Owner. The canonical clarification is accurate.
2. The WB source paragraph now states the actual shared WB/NP publication commit 7a89aed09edef496e26dbd331c6c40e4c0036704 and links the batch-28 publication receipt. These are the same content identities already checked in Section 2 of the original review; no input theorem or source version changed.
3. The closing paragraph replaces the scratch-ledger presentation and pending-review wording with canonical links to the batch source index and the separate non-author review. The mathematical contribution and its credited inputs retain their previous scope.

In addition to reading the whole final text, I independently compared every display-math block: all 36 blocks are byte-identical. The 26 numbered blocks CPB1–CPB26 appear in the same order and are unchanged. More strongly, the entire text of Sections 1–9 is byte-identical. The complete inverse-replacement recovery verifies that no additional change is hidden in Section 10 or elsewhere.

**Final canonical verdict: pass for CPB1–CPB26 at SHA-256 5ea80c239911b3dc499b6a05f27de7f877c09ab4668341d08dd0e93035c50de1.** The complete mathematical review in Sections 3–11 applies unchanged. The final manuscript preserves the real physical four-mark law, the single logarithmic conditioning cost, the full positive observer, the finite boundary terms and fixed-scale limit order, the retained same-source occupation premise, and the complete occupied-support record construction.

The conclusion remains the susceptibility-order conditional mean and its divergence relative to the ordinary bubble for that specified statistic. There is no new hard-window conclusion, Palm lower-tail theorem, native odd-current capacity bound, positive Binder amplitude, or conformal-limit closure. This reread introduces no new primary-source audit and does not change the source-reading boundaries recorded above. The final canonical manuscript was only read, not edited, by this reviewer.
