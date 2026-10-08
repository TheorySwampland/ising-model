# Complete non-author review of self-source total-odd occupation

Review date: 2026-10-08 UTC. Unit Ising 3.3.2. Reviewer: branch_energy_audit. I did not author SO. My earlier SB/PA authorship, OL/WB contributions, and separate BG/BL non-author reviews are disclosed; none is counted as independent review of itself here. Before the SO manuscript arrived I read the peer even-component chain and independently checked its finite coloring and joining mechanism, including the repeated-mark caveat. The present review is based on a complete actual read of SO and the source scopes stated below, not only that preparation.

Verdict on the complete frozen SO author manuscript and the actual final canonical manuscript: PASS, with no required mathematical correction. The proof establishes a conditional mean of total-current odd-edge vertex occupation in the prescribed self-source experiment. It does not establish a native first-current mass, positive quantile, collision second moment, Binder amplitude or solution of the original conformal-limit problem. Section 9 records the complete final readback and exact editorial binding.

## 1. Exact manuscript, sources and review depth

I fetched and completely read the frozen author manuscript, Git blob 8d2eb476f104d024d722545607df9b6143cd9a32: 23,503 UTF-8 bytes / 294 LF, SHA-256 76dc7f1b0c6962ab1817c3c84ddc9a6a995f2f0564f56a6a9ae9a3ada57cd57c. Its complete identity was independently recomputed.

All nine repository inputs listed by the author were actually fetched and hashed at commit 33f097f5ef7352f2e0bbcc09f4285fcc7e42d25a. Their returned complete identities match the manuscript, including the revised EC review. The following is this reviewer's actual fresh reading scope, rather than a copy of the author's scope:

| Input | Exact Git blob | Bytes / LF | Fresh mathematical reading |
| --- | --- | --- | --- |
| EC | a6fb1ffd23f61bc497d38ae3ff9131dcc761cc63 | 17042 / 297 | Complete manuscript |
| EC review | 3154c26f2af55bc0aff1b022feef8dc96d121908 | 12696 / 132 | Complete current review |
| OC | c63824888ac55f4063728e43da1e10a592d3295f | 12855 / 382 | Complete manuscript, including OC12 and OC14 |
| CPB | 103f4784270a30ebbe45a6638dee668dc3a416f9 | 29371 / 450 | Lines 1--88, 219--379 and 423--450 |
| SV | a7b873611d51d627c1dc21c48bd053c1ac6be80e | 32563 / 448 | Lines 26--98, 108--131 and complete section 9, lines 377--398 |
| SG | 22771a99697143861cf82558d14db4f56ecc305f | 8468 / 164 | Complete adoption note, with the non-strict section 3 proof reconstructed |
| MS | 7561d5417e1bf8fe1140139ada40ab6290694c3d | 13754 / 314 | Complete section 2, lines 86--145 |
| SC | 440d8d44244fcecfae0be17ece6f5d2b2bf9a54b | 13361 / 268 | Lines 1--166, through 7c, and 235--268 |
| SM | c979d46cbec1fa60fd524d72a55d55d31984e2a8 | 22621 / 349 | Lines 1--95, through SM6 |

For exact SHA-256 binding, the nine rows respectively have digests 111fb52d234f1bd1ceb6abedc31cf4e470349d3fbdc94662345f6e82fae6bf1c; 71ffe96b85ea01f41fcfe4a7d00e22a688b1f68bfb6592038d6186babede7684; 7c41d07541d86e864e59c92872ba75f2538e3f90132b910a8f10ebecf20f87d9; 5ea80c239911b3dc499b6a05f27de7f877c09ab4668341d08dd0e93035c50de1; 32b88d1278491b3bca71e5caa3dabf37a60319b0994402c2217bad69cafda83f; 1bbadb9814e272441096295fc158815b0e71328d513f84c28a67d9243356c67a; 8dfb8091e30cbc05bdde1a392386517c14d1dee7418305b2feeb40c2d5ba1414; ae85992fb50fd14ac09e8fe4b1958af2cd7fe5d5e7f5dab17cbbbe81d1cfd28b; and 38c157fcd538edac84f5ffe906a6ee1e164426a96bb7244f1793af0f892f3f07.

The same-pin preliminary intake also completely read defect/msg/residue-parity-response.md, blob 5c9e2b7fdcea9a915bf354df057632968a55bdd6, 17,285 bytes / 274 LF, SHA-256 60dc6b8a50a03ab007465fc31aae7aa1ba58330a35042003f994d488d7ed1b9b, and defect/work/four-charge-flow.md, blob 6dae6c82f0f152dc4317c6bfa8c5041bafcda2f5, 9,825 bytes / 144 LF, SHA-256 385b8ebab8a23d019e5981ab8c82784d48fc61462b1cfaec20844cfb3bc29908. Their disjoint-profile global geometry is not transplanted as a premise of SO.

The needed FSS primary normalization and infrared statements were freshly inspected in the original PDF https://math.caltech.edu/SimonPapers/65.pdf, printed pages 81 and 85--86. Each interaction pair is counted once and J is inverse temperature. The scalar sum rule gives beta_c <= I(3)/2 = G_SRW(0)/6. I reconstructed the normalization from the lattice Laplacian symbol and the stated infrared bound. The available screenshot calls returned image placeholders rather than image content, so I do not claim a visual page audit or a complete reading of the 18-page paper. Its infrared theorem is an imported primary result, not reproved here.

OC's sharper arbitrary-label localization and positive-cone scalar fourth-root comparison retain their credited CL/PC inputs and historical primary audits. I checked the exact OC derivation and how it is used in this original law; I did not newly audit all DLQ/GHS/DSS primary arguments behind that chain. Similarly, the retained double-vacuum screen and local integer-current convergence in SV/CPB, and the MMS, infrared and Duminil-Copin--Panis inputs in SG, keep their explicitly credited adoption scope. No review label is used as a replacement for those assumptions and proofs.

## 2. Original laws and repeated physical marks

SO1--SO4 use one fixed nonzero nonnegative compact smooth profile, sampled at real R. The original experiment sums four ordered marks with correlation density
f_R(a)f_R(b)f_R(c)f_R(d)G_H(a,b)G_H(c,d)/V_H^2.
The two currents are independent conditional on those marks, with boundaries a triangle b and c triangle d. There is no additional vacuum in this target experiment. K is the full positive-union component of the first physical mark, and E_4 requires all four physical locations to be in it, whether or not their source parities cancel.

The arbitrary-label four-point switching identity consequently gives delta_H=D_H/(2V_H^2). The all-equal tuples keep a physical root, have both current boundaries empty, and satisfy E_4 with probability one. Their kernel value is two; every other four-point kernel is nonnegative. This proves D_H>=2 sum_x f_R(x)^4. The positive core contains at least c_f R^3 lattice vertices for all large real R, whereas W_R<=C_f R^3 by compact support and boundedness. Since |X_R|<=W_R, M_{4,H}<=W_R^4. These prove SO8 uniformly in every containing finite box, without a standardized fourth-deficit lower bound.

For the auxiliary experiment, the tuple mass is product_i f_R(x_i) g_S/M_{4,H}, where S is the symmetric difference of the four physical singletons. The sourced current normalizers cancel against g_S, just as G_ab G_cd cancels them in the original pair experiment. Every repeated tuple is included in the expansion of the fourth spin moment. This proves the normalization in SO9, including S empty.

Here is the fixed-total-current comparison without relying on distinct sources. Replace each edge of total multiplicity k_e by k_e labelled copies. If M=sum_e k_e, the binary incidence matrix of this multigraph has rank |V(H)|-c(k), with isolated vertices included in c(k). The solutions with prescribed first-color boundary A form an affine coset of its cycle space whenever A has even cardinality in each support component. There are exactly 2^(M-|V(H)|+c(k)) such solutions. For each edge, summing these labelled choices reproduces binomial(k_e,n_{1,e}), and hence exactly the original weight J_e^{k_e}/(n_{1,e}!n_{2,e}!) after summation.

For the auxiliary pair A=S is always feasible when boundary k=S. On E_4, the first original pair contributes exactly two physical occurrences to the marked component and zero outside; reducing any coincidences modulo two still gives even cardinality in each component. Its boundary is therefore feasible too. The same holds for the second pair. Thus the original and auxiliary unnormalized weights agree on E_4, jointly with the ordered marks and the entire total-current record. The only mixture normalizers are V_H^2 and M_{4,H}.

This proves both law identities in SO10 and
2 M_{4,H}/D_H<=C_f R^9.
In particular, the auxiliary joining probability is D_H/(2M_{4,H}), not delta_H. If all marks coincide, their parity can be empty but E_4 still contains the marked root. If two distinct locations each occur twice, E_4 is their physical connection event and is not erased. These cases are covered by the same coloring argument.

## 3. Even support and the exact subcritical comparison

At fixed auxiliary endpoint tuple and total parity b, boundary b=S. All compatible total multiplicities therefore have the same feasible coloring count formula. Their unnormalized weight is, up to a constant,
2^c(k) product_e (2 beta_c)^{k_e}/k_e!.
For each forced odd edge, summing positive odd counts yields sinh(2 beta_c), independent of the extra even support. For an extra occupied even edge the sum is cosh(2 beta_c)-1; for zero multiplicity it is one. This derives SO11 exactly. The factor 2^(-|V(H)|) is constant, not a missing source weight.

The conditional edge probabilities are v/(1+v) or v/(2+v), according as adding that edge preserves or decreases the support component count. The first equals 1-sech(2 beta_c), and the second equals tanh^2 beta_c. The forced odd edges enter that conditional connectivity test but never become edges of the even-only graph being bounded.

I independently reconstructed EC's analytic threshold rather than accepting its review verdict. Its monotone Pólya paths have uniform mass 2/[(n+1)(n+2)] on the level-n compositions. In the orthant average, an outward coordinate-one edge has 2^(1+1_{b>0}+1_{c>0}) signed versions and the inverse factor in each version's flow. This handles zero transverse coordinates correctly. Summing squared flows gives
E_N=(N^3+12N^2+29N+6)/[8N(N+1)^2(N+2)^2].
Its difference from 1/[3N(N+1)] is the nonnegative
(N-1)^2(5N+14)/[24N(N+1)^2(N+2)^2],
equal to 1/288 at N=2. Therefore the total flow energy is at most 95/288. Finite-network Thomson and the killed-walk identity G_killed(0)=6 resistance, followed by monotone convergence, give G_SRW(0)<=95/48.

Combining that result with the stated FSS bound yields beta_c<=95/288<1/3. In cosh(2/3)-1 the first term is 2/9 and subsequent successive ratios are at most 1/27, so cosh(2 beta_c)<=16/13 and p_even<=3/16. This verifies SO12 with no numerical critical-temperature input.

Averaging the full conditional edge bound preserves it under any partial edge revelation. Sequential uniforms consequently couple the even occupied graph below independent Bernoulli(3/16) on its original lattice edges. Independently filling the omitted odd edges gives a full product graph dominating the even-only graph. No quotient degree bound or conditional-E_4 association is assumed.

The product exploration is dominated by root offspring Bin(6,3/16) and later offspring Bin(5,3/16). With s=16/15 and a=81/80, r_*=a^5/s is the displayed rational number and is at most 499/500. If total progeny is at least n>=2, the first n-1 offspring counts sum to at least n-1. Exponential Markov gives a r_*^(n-1)<=2 exp(-n/500); n=1 is immediate. This proves SO13 uniformly in endpoints, parity, box and root. Previously discovered vertices and missing edges reduce the actual exploration.

For z in the joined K, every even edge reachable from z lies in that same full positive-support component. Thus the finite full-box even component equals its internal component. Dropping E_4 and z in K in the auxiliary numerator, applying the bound, then dividing by D_H/(2M_{4,H}) gives exactly 4M_{4,H} exp(-n/500)/D_H. This is SO14. The rare joining cost is retained before the polynomial bound is used.

## 4. Local window, the empty-odd exception, and expectation discard

The source-positive window Omega_R has at most C_f R^3 vertices. Union bounding SO14 only over these vertices gives C_f R^12 exp(-L_R/500). Since L_R>=10000 log R, this is at most C_f R^-8. Using n=L_R bounds the stronger event with size at least L_R, hence certainly the failure of the stated size-at-most-L_R good event. This proves SO15 and the probability part of SO6 with their integer convention.

On the good event, every even component meeting K intersect Omega_R is a connected graph with at most L_R vertices, hence has intrinsic and lattice diameter at most L_R-1. If the total odd graph is nonempty, every even component of connected K meets an odd edge: otherwise it has no outgoing occupied edge of either parity and would be the whole K, contradicting a nonempty odd graph.

Select one odd-edge endpoint in each even component meeting Omega_R. Distinct components give distinct representatives. Every representative receives at most L_R local vertices and lies within L_R-1 of one of them, hence lies in U_R. This proves the assignment bound when odd edges exist, even if there are very large even components elsewhere outside the observed window.

When B(k) is empty, K itself is one even component. If it meets the window, the good event gives |K|<=L_R; otherwise its local occupation is zero. Thus the indicator term in SO16 is exactly the necessary correction. Four coincident marks with an isolated joined physical root show why simply assuming a nonempty odd graph would be wrong. The stated inequality handles this event rather than excluding it through a false source argument.

On the bad event, local occupation is deterministically at most |Omega_R|<=C_f R^3. Multiplying by the actual probability bound gives the entire discarded expectation at most C_f R^-5, proving SO17. The same logic works for a bounded compact source mass because it is at most W_R<=C_f R^3. This is a deterministic envelope at the fixed source, not an unproved moment estimate or uniform integrability assertion.

## 5. Fixed-source localization and the full parity record

The required passage is first at fixed real R. It cannot follow merely from local convergence of binary support or from the peer theorem with four disjoint profiles.

For any fixed finite even source set A, select a finite edge set F_A with that boundary. SV34 weights an original vacuum parity eta by
t^(|F_A|-2|eta intersect F_A|)/g_A,
where t=tanh beta_c. The finite parity expansion gives expectation one and g_A>=t^|F_A|>0. The density is bounded at this fixed A. After tilting, toggle parity on F_A and resample only those finitely many integer counts using their required parity-truncated factorial kernels. The finite expansion identifies the original sourced-current law; bounded local cylinder convergence passes this operation to the prescribed infinite law. Empty source sets need no modification.

Apply that operation independently to two vacuum currents, with the product of the two bounded local densities. The retained vacuum screen SV11, followed by a countable union over possible roots, says their union has only finite components almost surely. Bounded absolute continuity preserves this event. Altering finitely many edges can join only finitely many of these finite components, so cannot create an infinite one. This reconstructs the twofold argument used in CPB section 7. No bound uniform in source separation, tuple or R is asserted or needed from this operation.

At a fixed marked tuple, record the complete finite component K of the first mark, all four physical marks, and the total-current category 0, positive even, or odd on every internal lattice edge. A consistent record specifies the internal connected positive support and zero counts in both colors on every crossing edge. Its atom is therefore determined by finitely many count variables. Local integer-current convergence passes these category events: on the finite product of discrete count spaces their indicators are bounded continuous functions, or equivalently they can be passed by a finite-count truncation and local count tightness.

There are countably many such complete records. Under the limiting actual sourced pair their masses sum to one by the localization just proved. Passing a finite family with arbitrarily high limiting mass proves total-variation convergence of this complete category record. In particular, this is stronger than convergence of individual fixed-edge observations.

At fixed R there are finitely many possible ordered tuples because f has compact support. Their original endpoint probabilities converge with finite spin moments, so the finite mixture also converges in record total variation. E_4 is determined by the record; its probability converges to the strictly positive D_R/(2V_R^2). Conditioning at that fixed positive probability preserves total variation. Constants or convergence rates need not be uniform as R grows.

The refinement from CPB's binary support to the three categories is sufficient: it determines B(k), even components, their possibly distant finite sizes, and the empty-odd event. The good-event indicator and the tail events are bounded functions of this complete record. The observed counts in Omega_R or U_R and the compact f_R mass are bounded at fixed R by deterministic finite lattice counts or W_R. Thus SO14--SO17 and their expected local masses pass to the actual law before R is varied. No independent infinite parity-conditioned product law or simultaneous outer-box/scale limit is introduced.

## 6. Matching the occupation input and absorbing the error

The source profile, positive-core choice, core window, original four ordered endpoint density, two sourced currents and physical joining event in OC1--OC12 agree exactly with SO1--SO3. OC12 gives the fixed-R outer liminf of the conditional mean of |K intersect Omega_R|, not a high-probability bound and not an experiment with retuned sources.

For completeness, OC's sharper localization gives D_H C_H>=sum_{Omega_R}F_H(z)q_H(z). The spin quantities converge at fixed R. In the original infinite state F_R(z)>=c_f chi_R on the core. Choose a fixed nonzero bump h supported inside that core with 0<=h<=min(f,1). The retained scalar fourth-root comparison gives D(h_R)>=c D(f_R); the nonnegative fourth kernel gives K_4(f_R,f_R,f_R,h_R)>=D(h_R). Consequently the limiting response sum is at least c_f chi_R D_R. This is the OC12 mechanism. The h-source appears only in a scalar cumulant comparison and never replaces the actual current source law.

CPB24 and the refined category-record passage identify that same outer liminf with the actual conditional expectation. This proves SO18. Combining it with SO16--SO17 and bounding the empty-odd probability by one gives exactly
E_hat |B_K intersect U_R| >= [c_f chi_R-C_f R^-5]/L_R-1.
The order of subtraction and division in SO19 is correct.

I separately reconstructed the non-strict growth consequence in SG section 3. With q(k)=G(k e_1), MMS shell comparison gives chi_N comparable to sum_{k<=N}(k+1)^2 q(k). The infrared estimate and a radial split imply J_N=sum_{k<=N}(k+2)q(k)<=C sqrt(chi_N), with the direct bound handling a proposed cutoff beyond N. The retained Duminil-Copin--Panis denominator gives
q(n)>=c/[chi_{4n}+nJ_{4n}].
For X=chi_{4n}, a restricted inner cube gives q(n)<=C X/n^3. Therefore c n^3<=X^2+C n X^(3/2). Since X<=C n^2, the first term is at most a constant times the second, and X>=c n^(4/3). Taking n=floor(N/4) and then real radii establishes the non-strict all-scale chi_R>=c R^(4/3). This uses precisely the adopted primary hypotheses; it does not freshly reprove those primary theorems or need SG's strict refinement.

That lower bound makes chi_R/log R diverge. Since L_R is comparable to log R, it absorbs both the discarded R^-5 term and the subtractive constant one. This gives the SO7 count lower bound. For all sufficiently large real R, L_R<rR; the discrete enlargement U_R is then contained in the radius-2rR core cube. On this set f_R>=m, so O_{f_R}>=m |B_K intersect U_R|, proving the weighted lower bound. The same count lower bound for the containing fixed hard core window follows by set inclusion.

## 7. Upper means, bubble comparison and the original normalizer

The upper scale is the retained first-moment identity, not a new second-moment cancellation. Under the original four-source law, D E_hat M_f=2 sum_z f_z T_z. The self-source specialization of SC7a reads
2T_z=4F_z q_z-6 E_z^{00}[(V-V_{H minus C_z})^2],
with the loss expectation nonnegative. Also q_z>=0 and sum_z f_z q_z=D. These give SO20 in finite volume and then in the actual fixed-R law by the same bounded-source record and spin convergence.

For each z with f_R(z)>0, all source displacements lie inside a cube of radius C_f R. Positivity and boundedness therefore give F_R(z)<=||f||_infinity chi_{C_f R}. MS7 yields the required fixed-dilation comparison in the original infinite translation-invariant state. Its proof uses the L2 triangle inequality on 64 translated cubes and positive correlations, not current-domain monotonicity: A_(4m)<=64^2 A_m and A_(4m)>=(2m)^3 chi_(2m), while A_m<=m^3 chi_m, giving chi_(2m)<=512 chi_m. Iteration and integer rounding cover all sufficiently large real R.

Thus E_hat M_{f_R}<=C_f chi_R. Both O_{f_R}<=M_{f_R} and m |B_K intersect U_R|<=M_{f_R} hold pointwise, proving the two upper bounds in SO7. The required potential bound is imposed only at positively weighted source vertices in the infinite original state; it is not a spurious finite-box lower bound near a free boundary.

For SO21, the ordinary bubble inside a cutoff M is at most C(1+M) by the three-dimensional infrared bound. Outside, G(x)^2<=C G(x)/M. Fixed-dilation comparison gives B_(AR)<=C_A[M+chi_R/M]. Taking M comparable to sqrt(chi_R), without requiring M<=AR, yields B_(AR)<=C_A sqrt(chi_R). Combining with the proved odd mean lower bound gives the ratio at least c sqrt(chi_R)/log R, which diverges by the non-strict growth estimate. This is a ratio of the specified conditional mean to a deterministic bubble, not a pathwise comparison or a statement about pivots or intersections.

Finally SO22 is simply conditional expectation with the unchanged actual probability delta_R=D_R/(2V_R^2). The auxiliary denominator M4 disappears when returning to the original law; it is not substituted for V_R^2. The R^-8 structural event does not turn delta_R into a scale-independent lower bound.

## 8. Result boundary and review status

Total odd parity means parity of n_1+n_2. An edge counted here has opposite parities in the two original currents. The counted vertices may belong to attached vacuum odd components and are not identified with the first current's native odd component, native branches, pivots or prediction-energy sets.

SO6 is a high-probability local structural comparison. SO7 is only a mean conclusion obtained from a mean occupation lower bound. The argument does not promote that mean to a positive quantile or prove a conditional second moment. It does not bound far even components, long odd chains, total current multiplicity, source-scale diameter or source-scale tightness. The unconditioned collision factor remains explicit.

Multiplying the source by one deterministic positive scalar cancels from the original endpoint density and its conditional law, scales only the weighted observer mass, and leaves the count statement unchanged. This verifies the final invariance observation without choosing or establishing the original problem's pure-power normalization.

The logarithmic loss, critical averaged-B negative-part budget, native energy lower event, positive Binder amplitude and complete non-Gaussian conformal-limit conjunction remain open. No claim made by the manuscript oversteps those boundaries.

No numerical experiment, sampled graph test or count cutoff was needed as evidence. The review reconstructed the finite weights, exact rational thresholds, category-record limit and every SO1--SO22 consequence directly under their credited source hypotheses. Repository operations in this review were read-only. No frozen manuscript or source file was changed. The verdict covers both the exact raw object in section 1 and the actual canonical object completely reread and bound in section 9.

## 9. Complete final canonical readback and exact binding

After completing the raw proof review, I fetched and completely reread the actual canonical manuscript, intended for work/self-source-total-odd-occupation.md: Git blob fe5f9d83bfc8a0b9c00ec1a26f246e1ae544a701, 24,186 UTF-8 bytes / 294 LF, SHA-256 34c099a14521cb9250e3de4ddf7e611354c96a01b5b11b690a316c31a300ed3a. The entire manuscript was read, including its author-specific source scope and both revised provenance paragraphs; this was not only a display comparison.

I separately fetched and fully read the exact binding object, Git blob 6641ff40bb31c18e1a10fc4fa83c6d569d8d6155, 3,212 UTF-8 bytes / 33 LF, SHA-256 17691a9a0967221e4080ca70510a0526c10e785d112f521f410b16f2ed460d39. Its complete identity and both manuscript identities were independently recomputed from the actual returned contents.

The binding specifies exactly two replacements. The opening paragraph identifies batch 35, preserves frontier_intake's authorship, discloses the coordinating investigator's contribution, names this separate non-author reviewer and adds review/source navigation. The last paragraph retains the frozen author's no-write history at that earlier stage, records the subsequently preserved raw blob, and adds the final review/source navigation. Each old and new paragraph occurs exactly once in its respective text.

Applying these two replacements to the exact raw text produced the entire actual canonical text byte for byte. Applying their inverse in reverse order recovered the entire frozen raw text byte for byte. Independently extracted complete display lists each contain 25 blocks and are identical in order and bytes; all 22 SO tags are likewise identical. There is no bracket, constant, source-law, theorem, source-pin, limit-order or result-boundary modification hidden in the editorial transition.

The final canonical mathematics is therefore exactly the mathematics reconstructed in sections 2--7 above, with the same adopted-input boundaries and the limitations in section 8. The complete actual final read found no further issue. This final review binds both manuscripts and the exact binding object; it is not an additional independent review of my earlier SB/PA or OL/WB work.

The linked batch35-source-index.json, future assembled tree, publication commit, report overviews and remote readback are outside this proof-review scope. The review does not certify objects that were not provided and read. All actions undertaken for this review remained read-only; no remote object, ref, tree, Forum message, source file or manuscript was written by this reviewer during this task.
