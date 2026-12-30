# Independent review: fixed-source two-current component exhaustion

Publication note: the entire frozen 137-line review is reproduced unchanged below, with only this note added. Frozen SHA256 757459b24ef0f3af6e9a264aa9951ac05eeb7b28dfa7890c7011116e048df8bd; Git blob c2c3c6e74fbdce1cf8ae8278b149cc21ae0e6365; 16,407 bytes. The adopted [author text](../../../../../../../work/fixed-source-current-exhaustion.md) explicitly says the limiting conditioning probability is positive, as RFE5 already requires, and otherwise only changes publication/provenance text.

2026-10-07. Ising 3.3.3; non-author review by audit_old_unit. The frozen author file is ../../audit-mixing/entropy-probe/fixed-source-current-exhaustion.md, 15,673 bytes / 208 lines, SHA256 618f19f20468e875162aef14c7c852471690b0d0d558ba8ee1ec864d1641b535, Git blob 088a8084785629df317602c52ef7d553634b21e4. All author lines and FE1–FE18 were read and independently reconstructed. The author file was not changed.

**Verdict:** FE1–FE18 and the stated fixed-mesh applications pass, with no required mathematical correction. The quantitative comparison is for exactly two currents and fixed even source sets. The exponential path-length constant is essential. The result does not supply a uniform estimate for moving macroscopic sources or an improved fourth-deficit/occupation budget. The absence of infinite components and fixed-source connectivity-event passage are correctly credited as prior results.

## RFE1. Source sets, normalization, and parity change of measure

On a finite free graph, the normalized spin partition sum equals the sourceless current partition sum: there is no factor depending on the number of vertices in a deleted graph. For an even parity configuration η, edgewise summation gives cosh(J) on even edges and sinh(J) on odd edges. The common product of cosh(J)'s cancels in the ratio, giving FE5.

If γ_A is a finite edge set with parity boundary A, symmetric difference ξ↦ξ△γ_A is a bijection from source-empty parity graphs to source-A parity graphs, provided H contains γ_A. This is guaranteed in FE3 since V(γ_A)⊂Λ_h⊂Λ_L and H is induced there. Repeated edges in chosen paths must first be canceled modulo two; the author expressly makes this convention.

The exact parity weight ratio is
\[
 \prod_{e\in\gamma_A}t^{(\xi\triangle\gamma_A)_e-\xi_e}
 =\prod_{e\in\gamma_A}t^{1-2\xi_e}.
 \tag{RFE1}
\]
Its vacuum expectation is Z_H^A/Z_H^0=g_H(A). Since 0<t<1, it lies between r_A and r_A^{-1}; attainment of either endpoint in the constrained parity space is not needed. Consequently g_H(A)≥r_A. The spin representation gives g_H(A)≤1, and positivity here also follows from the same path comparison. Thus the exact density and bounds are
\[
 D_{H,A}=\frac{\prod_{\gamma_A}t^{1-2\xi_e}}{g_H(A)},
 \qquad r_A\le D_{H,A}\le r_A^{-2}.
 \tag{RFE2}
\]
These agree with FE6–7, including A=∅ and the empty path choice r_A=1. The two colors are independent, so the two densities multiply; their product is bounded above by r_A^{-2}r_B^{-2}. No source-normalization factor is omitted.

Conditional on the complete parity graph, different edge counts are independent. Even parity has zero-count probability 1/cosh(J); odd parity has strictly positive count with probability one. Therefore η∪ω, with independent Bernoulli parameters 1−1/cosh(J), has exactly the full-current support law. On odd edges the auxiliary Bernoulli is immaterial. It is legitimate to use the same ω for ξ and ξ△γ, since the parity-dependent density is independent of this auxiliary decoration. This comparison couples supports; it does not assert that the two full integer-current laws have been coupled identically.

The deterministic inclusion FE9 is valid even when shifted edges are removed rather than added. Every extra edge has both endpoints in K. A path from a mark in M in the enlarged support can traverse a newly added edge only between vertices of K; its other segments lie in vacuum support components meeting K. With isolated marked vertices retained as singleton components, every such path lies in the union of those vacuum components. Applying the density bound followed by a union bound gives FE10 exactly. Omitting the density would not be a valid stochastic domination argument.

## RFE2. The coincident-label vacuum screen

I read the full 375-line plain reflected-current-screen note and then separately reread the necessary component construction and signed-field identity, equations (1)–(7), in current-hit-prediction. Its source set is A_xy={x}△{y}; it explicitly defines W_xx({x})=1. The normalized partition convention is the same as FE1.

The underlying identity, including x=y, is
\[
 Z_I(h)^2\operatorname{Cov}_{I,h}(\sigma_x,\sigma_y)
 =\sum_{C\subset I,\ x,y\in C}W_{xy}(C)Z_{I\setminus C}(h)^2.
 \tag{RFE3}
\]
Its signed-ghost proof is algebraic: absolute convergence permits grouping by the fixed total current, switching preserves the sign of the ghost-edge product, and the ghost-disconnected component has no ghost edges. On the diagonal the switch subtracts the two {x,ghost}-source partition sums from two empty-source sums, giving the variance identity with coefficient one. Thus it does not lose the marked root when the parity source cancels.

For a reflected finite graph, write r_C(η)=Z_{D\setminus C}(h^η)/Z_D(h^η). The source's coefficientwise boundary-polynomial comparison proves E r_C²≤r_C,0 E r_C. The three component sums then give
\[
 g-Q=\sum_C W_{xy}(C)E r_C^2
 \le\sqrt{\left(\sum_CW_{xy}(C)r_{C,0}^2\right)
                 \left(\sum_CW_{xy}(C)(Er_C)^2\right)}
 =\sqrt{g_0K}.
 \tag{RFE4}
\]
The averaged boundary law here has weight proportional to q_η Z_D(h^η)^2. The comparison is not a pointwise inequality for arbitrary signed fields. Reflection and conditional independence give Q=G_V(x,θy).

For x=y, g=g_0=1 and Q=E m_x²∈[0,1]. Hence 1−Q≤sqrt(K), so the hitting probability H=1−K obeys
\[
 H\le2Q-Q^2\le2G_V(x,\theta x).
 \tag{RFE5}
\]
This is precisely a bound for the component of the retained vertex in two vacuum currents. No zero source correlation is divided out, and no additional vacuum current is introduced.

For an arbitrary finite free outer graph H, component avoidance in the fixed inner cube has FE13. Adding isolated exterior vertices does not alter normalized partition functions. Increasing a coupling outside the fixed induced inner cube leaves the coefficients W unchanged and changes a partition ratio by logarithmic derivative
\[
 G_{H\setminus S}(u,v)-G_H(u,v)\le0;
 \tag{RFE6}
\]
the first term is zero when an endpoint is deleted. GKS monotonicity justifies the sign. Avoidance mass decreases and G_H increases, so unnormalized hitting mass increases. Embedding H in a sufficiently large common even torus and adding its missing edges therefore bounds the original hitting mass from above by the torus mass. The six offset reflections use their distant companion planes in this same torus. A union bound and RFE5 control escape.

Critical uniqueness passes the finitely many reflected spin covariances to the prescribed free state. This is the inherited nearest-neighbor critical-state input, not an assumption on a scaling tangent. The actual pointwise infrared bound G(x,y)≤C/(1+|x−y|_∞) gives C/L for every root in K when L≥2h+2. For real L, the external planes have coordinates ±(floor(L)+1); their reflected root distances are at least of order L. Combining with RFE2 proves the stated C|K|t^{-2|γ_A|-2|γ_B|}/L bound, uniformly in the containing free outer graph.

## RFE3. Local integer counts and the actual limiting current law

For a finite edge set F and integer vector k≥0, fixing these counts removes the F-edge couplings from the remaining current sum and changes the parity source by ∂k. Dividing by the original source partition function yields
\[
 P_H^A(n_F=k)=
 \left(\prod_{e\in F}\frac{J^{k_e}}{k_e!}\right)
 \frac{\left\langle\sigma_{A\triangle\partial k}
       e^{-\sum_{e\in F}J\sigma_e}\right\rangle_H}{g_H(A)}.
 \tag{RFE7}
\]
This matches FE15, including the sign of the removed-interaction exponential and the single denominator g_H(A). Its numerator is a finite spin observable. Free-box convergence supplies pointwise limits and the denominator is uniformly at least r_A.

Differentiating the current partition function with respect to one edge coupling gives
\[
 E_H^A n_e=J\,\frac{g_H(A\triangle\partial e)}{g_H(A)}
 \le J/r_A.
 \tag{RFE8}
\]
The same fixed source/path bound applies to each edge in a given finite F. Markov's inequality gives tightness of the vector in the countable space N^F. Its pointwise limiting masses therefore sum to one, and countable-space Scheffé convergence gives total variation. The limiting finite-dimensional distributions are consistent, and finite products of the two independent colors converge in TV as well. This constructs the standard free finite-source current limit; it is not a limit of the density-comparison coupling.

The source constraint itself is local at each lattice vertex since there are finitely many incident edges. It survives these finite-count limits. Thus the reconstruction also respects the specified parity sets. No count or path variable escapes to an infinite value on a fixed edge.

## RFE4. Complete records, truncation, and all limit orders

For fixed L containing all marks, the first-exit event from Λ_L is determined by the finite set F_L of edges with at least one endpoint in Λ_L. Any path to the exterior has a first crossing, whose prefix is contained in this finite set. If no marked component exits, all its vertex sets and both colored counts on all internal edges are also determined by F_L. This proves the asserted measurability of the cemetery-truncated record R_M,L, not just of the escape indicator.

The same deterministic map is used for finite and infinite currents. Data processing gives FE17 from finite-count TV. Passing the escape indicator at fixed L yields the identical FE3 bound for the infinite law. Letting L tend to infinity shows the marked components are finite almost surely. For a fixed pair A,B, apply the same argument separately with M={x} to each x∈Z³ and take a countable union; hence all components are finite. The constants may depend on x, which is harmless for this almost-sure assertion.

The complete record space is countable: finite lattice vertex sets, finite edge sets, finite nonnegative integer count vectors, and a finite marked partition. Couple a record with its own truncation; they disagree only on escape. Therefore
\[
 \operatorname{TV}(\mathcal L_H(R_M),\mathcal L_\infty(R_M))
 \le P_H(\mathrm{escape}_L)
   +\operatorname{TV}(\mathcal L_H(R_{M,L}),\mathcal L_\infty(R_{M,L}))
   +P_\infty(\mathrm{escape}_L).
 \tag{RFE9}
\]
First exhaust H at fixed sources, paths, marks and L; then send L→∞. This gives FE18 and FE4. It does not require convergence of any optimizer, any macroscopically growing mark set, or an exchange of scale and outer volume.

The proof uses two vacuum currents only as an intermediate comparison law for the two original sourced currents. There is no screen here for three or more independent currents. If M is empty the record is deterministic, regardless of the chosen sources. If K is empty every conclusion is immediate.

## RFE5. Application sectors and the occupation qualification

I checked the current-localization definitions of T_z and its source mixture, the two-hub definitions and switching identity, and the hub-occupation volume statement. T_z and T_zw are originally in sectors (ab,cd), with weight G_ab G_cd. The partition masses D_zw,H_zw are in sectors (C,∅), where C=ab△cd, with weight g(C). These are different probability laws. FE applies separately to each because all their source sets and physical marks are fixed and finite.

An all-five/all-six-connected event or any specified marked partition is a function of the appropriate complete record. Finite switching equalities then pass with their convergent spin normalizers. No identification of differently sourced probability laws is needed or valid. Repeated occurrences are recovered from their fixed locations even when the underlying mark set has repeated vertices removed and the parity source has canceled.

At fixed mesh, all endpoint and finite hub sums have finitely many terms, so convergence is termwise. For a positive limiting mixture normalizer, the finite tuple probabilities converge and mixture TV follows by a finite sum. An occupation with finite hub weight is bounded, so its first and second moments pass; its conditional mean passes when the **limiting** collision probability is strictly positive. Finite-volume positivity alone, with limiting probability zero, would not be enough. The author's positive-probability qualification is accepted in this limiting-law sense.

Consequently FE legitimately removes the separate nonlocal-current-event liminf/limsup qualifications in those fixed-mesh applications. It does not improve the size of their conditional occupation, their second-moment estimates, or the fourth-deficit lower certificate. Infinite hub sums still require a separate uniform-integrability argument for a two-sided expectation limit.

## RFE6. Source identities, direct reading, and provenance limits

The following byte identities were independently recomputed:

| File and fixed source | Bytes / Git blob | Reading and use in this review |
|---|---|---|
| Plain reflected-current-screen.md at 2031bf161d8620f4025ae10eba535b5b85d5a195; cache ../../audit-mixing/entropy-probe/refresh-2031/reflected-current-screen.md | 17,037 / 0ec822d8f03d4e0daa243ae7cb2a19d7eabbf706 | Full 375 lines read; finite reflection, component comparison, common-torus and critical-state passage independently reconstructed. Later white-sequence assertions are not new FE inputs. |
| Plain white-source-occupation.md; exact cache ../latest18/dependencies/white-source-occupation.md | 18,206 / 61fdeddfa35fc7f014c18f5e737ce4c904ee103a | Complete unconditional free-graph screen (7)–(11) reread and reconstructed. Later white-tangent claims are not adopted here. |
| Plain current-hit-prediction.md; cache ../latest18/dependencies/current-hit-prediction.md | 23,256 / 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | Definitions and complete signed-ghost component identity (1)–(7) reread, including W_xx({x})=1. The rest of this older cache is not a newly audited source for FE. |
| Unit 2 native-pairing.md at the same 2031bf pin; cache ../../audit-mixing/entropy-probe/refresh-2031/native-pairing.md | 19,542 / 9686faa3fef15cace6315cd5a62e7932700eb72d | Full note read; exact-critical-state (9)–(12) and no-escape argument rechecked for provenance. The earlier pairing comparison is not needed to prove FE. |
| Defect work/current-localization.md at 2031bf | 12,496 / 6474e76899df1989d1ba200a30d3453a69f452e6 | Read full note; rechecked source definitions, normalized occupation (14)–(17), and the volume qualification. Its distinct finite lower-bound theorem is not newly certified by this FE review. |
| Defect msg/two-hub-switching.md at 2031bf | 11,475 / 4ef629b37cfe47771fe551b2ddcfe45e24b28e12 | Read full note; rechecked the differently sourced terminal partitions (1)–(4) and volume passage. Its U6 sign input and response estimates are not FE premises. |
| Defect msg/hub-occupation-upper.md at 2031bf | 4,570 / fcb9f7d4f31434ce450f19203ff104cdba454f5a | Read full 121 lines; checked that (4) is a fixed-scale limsup of the same two-hub masses and that FE changes identification, not its bound. |

I also directly opened the primary ADC v4 HTML, https://arxiv.org/html/1912.07973v4, and read §3.2 footnote 3 and the paragraph around (3.10)–(3.11): web source turn236view0, lines 331–344. It explicitly places the finite-source infinite-volume extension in the two-current setting for β≤β_c and attributes the critical nonpercolation assertion to critical continuity. This independently confirms the prior-result attribution; no four-dimensional Gaussian scaling theorem is imported into three dimensions. The same primary was checked at Proposition 5.2 and (5.36)–(5.37) for the already inherited uniqueness/pointwise infrared interfaces. The historical proofs of critical continuity and infrared bounds were not newly re-proved in this review.

The screen itself gives the quantitative argument needed by FE, so the review does not use the quoted absence of infinite paths circularly to prove its tail. The explicit density/path constant and full-count TV formulation are the candidate's additional work; qualitative component finiteness and fixed-source connectivity-event convergence are already present in the cited primary/Unit 2 sources.

No numerical test is used as proof. No peer file, frozen author file, published unit document or index was edited.
