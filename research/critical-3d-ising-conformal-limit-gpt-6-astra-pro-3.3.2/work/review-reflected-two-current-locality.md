# Third audit of the reflected screen, its double-vacuum arm, and full-count locality

Research date: 2026-10-06 UTC. Reviewer: amplitude_batch16, independent unit 3.3.2. This review concerns the actual critical nearest-neighbor Ising current law. It was requested because the diagonal specialization of a retained peer theorem has a stronger four-dimensional consequence than a recent primary upper bound. Peer files and repository files were read only.

**Finding.** The finite reflected screen and its diagonal specialization pass independent reconstruction. The direct first-face-cylinder limit gives a double-vacuum arm bound \(4dG(2re_1)\), hence \(C_dr^{2-d}\) for \(d\ge3\). A finite, good-event-only color swap then proves the stated joint total-variation bound for the complete local and exterior integer counts of one original vacuum current. No blocker was found in the frozen RS1–RS22 manuscript. These are deductions from the retained peer finite proof; they are not attributed as existing theorems of the recent primary paper. The original fixed-power, full-sequence, non-Gaussian conformal-limit problem remains open.

## 1. Exact manuscripts and actual reading scope

The reviewed final manuscript is:

* radial's batch16-radial-review-reflected-two-current-screen.md, 21,467 bytes, 387 lines; SHA256 34c4e1a1350773ec2a16696bdc07e2848ebdb2a9c3a186287882869670bcfcb8; Git blob 005a3442b6238373e374bbc8f9914d07a91bd2b3.

The whole preceding 387-line version was read, and every modified paragraph of the final section 9 was then read completely. This review is bound to the final bytes above. The change replaced the limiting full-component involution by the fixed-target-radius involution reconstructed in section 7 below; its conclusions and other sections did not change.

The following original source texts were also read completely, including their limitations:

| Original text | Immutable source | Adopted scope here |
|---|---|---|
| predecessor work/current-hit-prediction.md, 474 lines | commit 52f0157c128abeb6454e63df2eb7f0e2f3dd578a; blob 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | finite conventions (1)–(5), signed-field identity (6)–(7), component prediction decomposition; the diagonal label remains marked |
| predecessor work/reflected-current-screen.md, 375 lines | same commit; blob 0ec822d8f03d4e0daa243ae7cb2a19d7eabbf706 | full finite reflection argument (1)–(15a), particularly the averaged Walsh comparison and three component sums |
| Pro work/native-component-finite-volume-localization.md, 369 lines | commit b9f89a746ec93a45897366370e86a1d2cbf63a2c; blob 7884d5518d30a644b4882b25fff05251cf61dc5a | reconstructed inherited screen (10)–(14), finite source normalization, variance and sliding-infrared calculation (17)–(21) |
| Pro input/sources/native-component-localization.json | blob bc60fdba0939ff01838ab29786897266de304f39 | complete source manifest, identifying the exact predecessor versions |

The scratch copies are named batch16-radial-source-current-hit-prediction.md, batch16-radial-source-reflected-current-screen.md, batch16-radial-source-native-component-localization.md and batch16-radial-source-localization-manifest.json. Their Git blob identities are checked in the accompanying source ledger.

The additional nonlinear prediction, white-tangent and FK transport claims in those old texts were read as context. They are not needed for this review's new diagonal or full-count deductions. Their every external prerequisite is not being recertified here. The screen uses ordinary finite switching and GKS, not an unverified claim about cumulant monotonicity.

## 2. Normalize the original current experiment before specializing the labels

For a finite graph with nonnegative finite couplings, use

\[
Z_U(h)=2^{-|U|}\sum_{\sigma_U}
\exp\left(\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right).
\tag{SC1}
\]

At zero field this is exactly the sourceless integer-current partition, not the even-parity partition. Thus changing the vertex set introduces no leftover factor of two.

Keep the labels \(x,y\), but set the first current's source set to \(\{x\}\triangle\{y\}\). Write \(W_{xy}(C)\) for the internal two-current sum on the induced graph \(C\), with respective boundaries \(\{x\}\triangle\{y\}\) and \(\varnothing\), with connected positive union on \(C\), and with both labels in \(C\). Isolated marked singletons are allowed; in particular \(W_{xx}(\{x\})=1\).

The unnormalized avoidance mass of a separating vertex set \(B\) is

\[
K_{xy}(B)=
\sum_{\substack{C\subset V\setminus B\\x,y\in C}}
W_{xy}(C)\left(\frac{Z_{V\setminus C}}{Z_V}\right)^2.
\tag{SC2}
\]

Each actual full component has zero count in both colors on every crossing edge, so its complement contributes two current partitions. With \(g=G_V(x,y)\), the unnormalized hit mass is \(H_{xy}=g-K_{xy}\). At \(x=y\), the source set becomes empty but the marked vertex remains. Consequently \(g=1\) and \(H_{xx}\) is the probability of a positive-support component hit in two original independent vacuum currents. Neither a source normalizer nor a square root is missing.

This checks the precise distinction between the single-current folded estimate and the present double-current screen. It also rules out interpreting the latter as an estimate merely for odd edges of one color.

## 3. The signed-field component formula has factor one, including on the diagonal

The needed finite formula, inherited from current-hit-prediction.md (6), is

\[
Z_D(h)^2\operatorname{Cov}_{D,h}(\sigma_x,\sigma_y)
=
\sum_{\substack{C\subset D\\x,y\in C}}
W_{xy}(C)Z_{D\setminus C}(h)^2.
\tag{SC3}
\]

Here \(h\) may have mixed signs. Introduce a ghost vertex \(g_*\) with coupling \(h_i\) on edge \(ig_*\). All resulting power series converge absolutely, bounded by the same finite-graph series with \(|h_i|\). At a fixed complete total current, switching colors preserves the sign contributed by each possibly negative ghost coupling: that sign depends only on the total count. The usual finite switching bijection is therefore an algebraic identity of signed sums. It is not being applied to a signed probability law.

The product \(Z_D(h;\{x,y\})Z_D(h)\), with repeated spin occurrences canceled, has color sources \(\{x\}\triangle\{y\},\varnothing\). The product \(Z_D(h;\{x\})Z_D(h;\{y\})\) has sources \(\{x,g_*\},\{y,g_*\}\). Switching identifies the latter with the former restricted to connection of \(x\) to \(g_*\). Their difference retains precisely ghost avoidance. If \(x=y\), these assignments are respectively \(\varnothing,\varnothing\) and \(\{x,g_*\},\{x,g_*\}\). The spin difference is \(Z_D(h)^2(1-m_x(h)^2)\), with coefficient one.

On ghost avoidance, the full marked component \(C\) is contained in \(D\); all its crossing counts, including ghost edges, vanish. Its internal coefficient is the original nonnegative \(W_{xy}(C)\). Summing the exterior signed currents gives the positive square \(Z_{D\setminus C}(h)^2\). Absolute convergence permits this grouping and proves (SC3).

Deleting \(C\) restricts the original field to its complement. No field generated by a removed spin is inserted. The normalizations in (SC1) also agree with fixing the ghost spin: averaging that ghost gives the same partition by simultaneous spin reversal.

## 4. Reconstruct the reflection and the averaged Walsh inequality

Assume \(V=D\sqcup B\sqcup\theta D\), where \(\theta\) preserves couplings, fixes \(B\) pointwise and there are no edges directly joining \(D\) and \(\theta D\). Both marked labels lie in \(D\). These are geometric assumptions; there is no dimension restriction.

For boundary spins \(\eta\), set

\[
q_\eta=2^{-|B|}e^{H_B(\eta)},\quad
h_i^\eta=\sum_{b\in B}J_{ib}\eta_b,\quad
Z(\eta)=Z_D(h^\eta).
\]

The boundary marginal and the reflected predictor are exactly

\[
Z_V=\sum_\eta q_\eta Z(\eta)^2,\qquad
\mu_B(\eta)=q_\eta Z(\eta)^2/Z_V,\qquad
Q=E_{\mu_B}[m_x(\eta)m_y(\eta)]=G_V(x,\theta y).
\tag{SC4}
\]

The two half partitions explain the square. Conditional independence and the reflection identify the final covariance directly, without taking a square root.

For an induced \(U\subset D\), define \(p_U(\eta)=Z_U(h^\eta)/Z_U(0)\). Expanding only the edges from \(U\) to \(B\) gives

\[
p_U(\eta)=
\prod_{e\in E(U,B)}\cosh J_e
\sum_{F\subset E(U,B)}
\left(\prod_{e\in F}\tanh J_e\right)
\langle\sigma_{\partial_U F}\rangle_{U,0}
\eta_{\partial_B F}.
\tag{SC5}
\]

This is multiplication of the cosh prefactor by the sum. Every Walsh coefficient is nonnegative. In the expansion of \(p_D\), retain the same subsets \(F\subset E(U,B)\). Domain GKS increases each retained zero-field spin moment, the additional cosh factors are at least one, and every additional summand is nonnegative. Hence both \(p_U\) and \(p_D-p_U\) have nonnegative Walsh coefficients.

Products of Walsh monomials use symmetric difference of their index sets, preserving coefficient nonnegativity. All moments under the bare nonnegative zero-field boundary Ising weight \(q_\eta\) are nonnegative. It follows that

\[
\sum_\eta q_\eta p_U(\eta)(p_D(\eta)-p_U(\eta))\ge0.
\]

Take \(U=D\setminus C\), \(r_C=Z_U(h^\eta)/Z_D(h^\eta)\), and \(r_{C,0}=Z_U(0)/Z_D(0)\). Multiplying out the squared boundary weight from (SC4) gives

\[
E_{\mu_B}r_C^2\le r_{C,0}E_{\mu_B}r_C.
\tag{SC6}
\]

This is an averaged inequality. A pointwise monotonicity claim for arbitrary signed boundary fields would not follow from GKS and is not used. The bare boundary weight and the actual squared boundary marginal also are not interchanged.

## 5. The three component sums imply the asserted screen

Put \(g_0=G_D(x,y)\). Using the same coefficients \(W_{xy}(C)\) in all three identities,

\[
\begin{aligned}
g-Q&=\sum_CW_{xy}(C)E r_C^2,\\
K_{xy}(B)&=\sum_CW_{xy}(C)(E r_C)^2,\\
g_0&=\sum_CW_{xy}(C)r_{C,0}^2.
\end{aligned}
\tag{SC7}
\]

The first identity is conditional covariance and (SC3). For the second, removing \(C\) changes only one half partition, so
\(E_{\mu_B}r_C=Z_{V\setminus C}/Z_V\); (SC2) applies. The third is the ordinary zero-field component decomposition inside \(D\).

Equations (SC6)–(SC7), then weighted Cauchy–Schwarz, give

\[
0\le g-Q
\le\sum_CW_{xy}(C)r_{C,0}E r_C
\le\sqrt{g_0K_{xy}(B)}.
\tag{SC8}
\]

If \(g_0>0\), GKS gives \(g_0\le g\), and thus

\[
H_{xy}(B)
\le g-\frac{(g-Q)^2}{g_0}
\le2Q-\frac{Q^2}{g}
\le2G_V(x,\theta y).
\tag{SC9}
\]

If \(g_0=0\), every \(r_{C,0}>0\), so the last nonnegative sum in (SC7) forces every participating \(W_{xy}(C)\) to vanish. Then \(g-Q=K=0\) and \(H=Q=g\). No division is performed in this case. Source assignments with \(g=0\) also are handled as zero unnormalized masses.

For coincident labels \(g=g_0=1\) exactly, so

\[
\mathbf P_V^{\varnothing,\varnothing}
(C_x\cap B\ne\varnothing)
\le2G_V(x,\theta x)-G_V(x,\theta x)^2.
\tag{SC10}
\]

The finite theorem therefore does have the claimed diagonal strength. The proof did not specialize a statement restricted to distinct sources.

## 6. Pass original first-face cylinders, not an infinite plane event

Fix a coordinate face at distance \(r\) from the origin. Choose a free finite exhaustion symmetric about its vertex plane. Each domain obeys the finite geometry of section 4, and domain GKS bounds its reflected covariance by the prescribed infinite free covariance.

The event that a positive path first exits the fixed cube through this face is a cylinder of finitely many support indicators. In the corresponding finite reflected volume it is contained in the entire plane-hit event. Equation (SC10) thus bounds its probability by \(2G(2re_i)\).

There is a direct way to identify the cylinder limit. For a finite edge set \(F\),

\[
\begin{aligned}
&G_\Gamma(x,y)\,
\mathbf P_\Gamma^{xy,\varnothing}
((n_1+n_2)|_F=0)\\
&\qquad=
\left\langle\sigma_{\{x\}\triangle\{y\}}
e^{-\sum_{e\in F}J_e\sigma_e}\right\rangle_\Gamma
\left\langle e^{-\sum_{e\in F}J_e\sigma_e}\right\rangle_\Gamma.
\end{aligned}
\tag{SC11}
\]

This follows by deleting the edges \(F\) in each current partition while retaining all vertices. Inclusion–exclusion gives every fixed zero/positive support pattern. The spin observables on the right are local. Their free limits identify the fixed support cylinder of the actual limiting pair-current law. At \(x=y\), the right side is a square and the left normalizer is one.

Take a separate symmetric exhaustion for each of the \(2d\) faces, pass its fixed cylinder, and only then sum in the common infinite free state. A single finite box need not be symmetric about both parallel faces. No weak continuity of an infinite plane-hit event is claimed. One obtains

\[
\mathbf P^{\varnothing,\varnothing}
(0\leftrightarrow\partial\Lambda_r)
\le4d\,G(2re_1)
\le C_dr^{2-d}\qquad(d\ge3).
\tag{SC12}
\]

The last inequality is the retained spatial infrared bound. Exact first-boundary versus first-exterior conventions change only an integer shift; RS uses the first cube-boundary event consistently and includes a spare unit in its later joint-TV radius.

The finite-source contraction is also correct. For nonzero \(w\ge0\) supported in \(\Lambda_N\), use the actual ordered-pair law \(w_xw_yG(x,y)/V_w\). Summing the unnormalized screen before dividing by \(V_w\), and retaining diagonal pairs, gives

\[
\mathbf P_w(C_x\text{ exits the open cube of radius }R)
\le \min\left(1,\frac{12(\sum_xw_x)^2q(2(R-N))}{V_w}\right).
\tag{SC13}
\]

Here \(R\ge2N\), \(q(r)=G(re_1)\), and MMS controls each reflected covariance. The Pro argument (19)–(20), reconstructed from positivity and the retained sliding infrared theorem, gives
\(V_w\ge c(\sum w)^2\chi_N/N^3\) and
\(q(s)\le C\chi_N/(sN^2)\) for \(s\ge N\).
Consequently (SC13) is at most \(\min(1,CN/(R-N))\). This is a source-averaged outer localization bound; it does not bound the forced arm of a source whose partner is outside the proposed local window.

## 7. Full integer-count joint TV follows from a fixed-radius involution

Let \(n,n'\) be independent original vacuum currents. Let \(A\subset\Lambda_s\) be all endpoints of the finite local edge set, \(T=n+n'\), and \(C_A\) the union of the positive-support components of \(T\) meeting \(A\). Define

\[
\mathsf G_R=\{C_A\subset\Lambda_R\}.
\]

On this event exchange the two colors on every edge of these complete components; on its complement do nothing. The total is unchanged, hence the selected components and the decision to swap are unchanged. This is an involution.

At a vertex in a swapped component, all incident positive counts belong to that component, so exchanging the counts preserves the even boundary of each color. Every crossing total count is zero. At each swapped edge \(e\),
\(J_e^{n_e+n'_e}/(n_e!n'_e!)\) is unchanged. Thus the involution preserves the exact product current law in every finite volume containing the edges meeting \(\Lambda_R\).

This proof handles all counts, including arbitrary large even counts. It neither reduces the record to parity nor truncates the current distribution. On \(\mathsf G_R\), the new first local record is \(n'_{\rm loc}\), because every positive local edge is in \(C_A\). The new first exterior record is \(n_{\rm ext}\), because all changed positive edges lie inside \(\Lambda_R\).

For the infinite law keep this same target \(R\) fixed. The good event is determined by the counts on the finitely many edges meeting \(\Lambda_R\): explore from \(A\) using internal edges and test the absence of a positive edge exiting the explored component. The map changes only this finite set. Its composition with any bounded cylinder test is again a bounded cylinder test. Local count convergence therefore passes product-law preservation to the infinite free current law; equality on cylinders extends to the full measure by a monotone-class argument.

Let \(n^*\) be the new first current. The record
\((n^*_{\rm loc},n^*_{\rm ext})\) has the original joint law. The record
\((n'_{\rm loc},n_{\rm ext})\) has the product of the original two marginals by independence of \(n,n'\). These two records agree on \(\mathsf G_R\). The coupling inequality proves

\[
\begin{aligned}
&\left\|\mathcal L_{\mu_0}(n_{\rm loc},n_{\rm ext})
-\mathcal L_{\mu_0}(n_{\rm loc})\otimes
\mathcal L_{\mu_0}(n_{\rm ext})\right\|_{\rm TV}\\
&\qquad\le\mathbf P^{0,0}(\mathsf G_R^c)
\le\min\left(1,\frac{C|A|}{R-s-1}\right)
\qquad(d=3,\ R>s+2).
\end{aligned}
\tag{SC14}
\]

The last step is an endpoint union bound, translation and (SC12). Total variation is \(\sup_E|P(E)-Q(E)|\). Bounded covariance tests introduce only a factor two, absorbed in RS22's constant.

The exterior sigma-algebra may contain every integer count outside the cube. The argument compares full laws before applying an arbitrary exterior measurable function; it does not infer full-law TV by weak convergence of a sequence of finite-record TV statements. There is no need to assume first that every infinite-volume component is finite, nor to construct an infinite product of weights or take a cutoff radius to infinity. This fixed-\(R\) proof was suggested during this audit and is included in the final reviewed section 9.

## 8. Literature check and use boundary

The primary comparison is van Engelenburg–Garban–Panis–Severo, [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), section 1.2, Theorems 1.13–1.14, and section 6. I read those statements and every displayed section 6 proof, including Lemma 6.1 and both lower-bound calculations; parsed HTML lines 310–333 and 1812–1961. Imported backbone and domain-selection lemmas were not all independently reread and are not premises of (SC12).

Their double-current theorem has order \(r^{2-d}\) for \(d>4\). In \(d=4\) the stated bounds are \(c/[r^2(\log r)^4]\) and \(C\log r/r^2\). Their \(r^{-2}\) high-dimensional FK-Ising arm is a different event. The present \(C/r^2\) consequence improves the displayed four-dimensional upper bound and would exclude the positive logarithmic correction discussed there, but it does not contradict the proved lower bound. Its source is the finite peer argument audited above, with a new diagonal and cylinder deduction, not an assertion already in that primary theorem.

The new comparison can be tensored with an independent spectator law and then pushed through measurable maps. A surplus reweighting whose density reads the original total connectivity is an additional operation. It can change under the swap, so neither (SC14) nor ordinary data processing proves selected-law factorization.

Likewise, a sourced-plus-vacuum component with a distant second source has a forced macroscopic arm. Two arbitrary nonempty color source sets do not satisfy the vacuum boundary preservation used in section 7. The small double-vacuum escape probability cannot replace that sourced event. RS correctly keeps the remaining source-position covariance
\(\operatorname{Cov}_{\Pi_{N,z}}(a_N(U),b_{U,s}\mathbf1_{\mathsf F_{U,d}})\)
outside its conclusion.

**Audit result:** pass RS1–RS22 at the frozen hash in section 1. The result supplies actual vacuum full-count locality and an actual one-source-pair outer localization estimate. It proves neither a pure-power spin covariance amplitude nor full-sequence scaling convergence, positive limiting fourth defect or conformal covariance. No mathematical program, source simulation, current cutoff or finite-graph oracle was run for this review. Metadata hashing is recorded separately.
