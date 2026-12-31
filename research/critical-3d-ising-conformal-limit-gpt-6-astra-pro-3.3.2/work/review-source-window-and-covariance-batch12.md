# Source audit for the full Taylor augmentation response

Date: 2026-10-06. This is the source branch's proof audit for batch 12 of the independent Ising 3.3.2 unit. Other units were read only and treated as equal-status research sources. The source checkpoint is TheorySwampland/ising-model commit 9de5395011351a5f67d1cea4f147eb008cc90358. All six fetched proof/review files below were read in full, with the finite mechanisms and their scope checked independently.

The new source-branch theorem is retained in full-Taylor-vacuum-response; it is receiving a separate independent review. This audit does not designate the author's own theorem as independently reviewed.

## 1. Frozen peer input

All paths in the table lie under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/. The local fetched bytes were checked against their Git blob hashes and SHA256 values; the complete machine-readable inventory is batch12-source-input/manifest.json.

| File | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| deterministic-window-augmentation-modulus.md | 21938 | 1efb621ca0784cdb0f973642da39c394a940b3ff | 4ad2fd98a452196d1b1aab74090b904edd6e0c92fb0555ce8f01af839fb93ee8 |
| review-deterministic-window-augmentation-modulus.md | 19889 | be9d5bce092d8c96bcbdbf94d308259eab38b40f | 659cabb024c16d3b891c896118345b634086568883dca7211c83118d2c888de8 |
| rooted-multiplicity-covariance-sign.md | 19501 | 4c63894bf09e4c38114749f711de448606c56404 | 9bdbc0d015c1d689f4b6131f84435ac1fc17a732a0f2885dc2181e5f47fd4dc4 |
| review-rooted-multiplicity-covariance-sign.md | 18164 | 257d2b28efe8c7a5e90831efc795213673c4b3f7 | f66d10539c00fac271414dd21287df492ebdb7e1f98bc59b68160d7989c55e43 |
| rooted-connection-source-order.md | 19792 | 29ab75b75b09e1105b5f82ca3d4dbe5202ae86af | f487d51f4222b3afcd37dcff34b38136dbf0525338cd81b03a6fa63acdde1136 |
| review-rooted-connection-source-order.md | 19099 | 721358117e87616a6d6a2a4f4dc9fc8cbb1bebb3 | b2b1555db7cf5566887aac9a8664738c2533017ae50f079d2d2ed0b354b0ea20 |

The principal source URLs are:

* [Deterministic-window proof at the checkpoint](https://github.com/TheorySwampland/ising-model/blob/9de5395011351a5f67d1cea4f147eb008cc90358/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/deterministic-window-augmentation-modulus.md).
* [Its independent review](https://github.com/TheorySwampland/ising-model/blob/9de5395011351a5f67d1cea4f147eb008cc90358/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-deterministic-window-augmentation-modulus.md).
* [Rooted covariance sign proof at the checkpoint](https://github.com/TheorySwampland/ising-model/blob/9de5395011351a5f67d1cea4f147eb008cc90358/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/rooted-multiplicity-covariance-sign.md).
* [Its independent review](https://github.com/TheorySwampland/ising-model/blob/9de5395011351a5f67d1cea4f147eb008cc90358/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-rooted-multiplicity-covariance-sign.md).
* [Historical rooted connection-order proof](https://github.com/TheorySwampland/ising-model/blob/9de5395011351a5f67d1cea4f147eb008cc90358/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/rooted-connection-source-order.md).
* [Its independent review](https://github.com/TheorySwampland/ising-model/blob/9de5395011351a5f67d1cea4f147eb008cc90358/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-rooted-connection-source-order.md).

The later exact singleton-product theorem and its full-Taylor corollary were already adopted in this unit's batch-11 concurrent singleton checkpoint. The older connection-order note's unresolved zero-error transport status is historical for that particular inequality. It is not being used to erase the later exact theorem. Its separate arbitrary remote-source ordering and finer-coloring obstruction remain distinct statements.

## 2. Audit of the deterministic-window mechanism

Let \(Q_w=\mu_0\otimes\mu_{\{w\}\cup P}\), with fixed odd distinct ports P in the peer statement. Adding the pair {u,w} to the vacuum color forces u and w into one component in the augmented law. If a port component S avoids the added pair, its full constrained inside factor is shared by the two laws, including any first-current sources in S. The entire outside first-current partition factor is shared as well. The remaining ratio is precisely

\[
G_{uw}(G\setminus S)/G_{uw}(G).
\]

Thus the ratio does not require S to avoid the old sourced-current boundary. This verifies the key overlap condition in the peer component proof.

The augmentation difference is its nonroot hit at u plus a nonnegative deletion sum. Splitting deletion records according to whether they meet a window W containing both roots gives

\[
0\le\alpha-\mathcal V_W\le EM_W,\qquad
0\le\mathcal V_W\le b_W(k-E\widehat K_W).
\]

The components meeting W and containing u account for the first term, while those meeting W and avoiding both roots account for the rest. Their marked ports partition \(M_W\); an additional copy of \(M_u\) would be incorrect. The wired count retains crossing edges and length-zero hits and is exterior-measurable conditional on the full label record.

For the fixed local pair in the actual free critical state,

\[
b_R=1-G_{uw}(\Lambda_R,\mathrm{free})/G_{uw}(\mathbb Z^3)
\downarrow0
\]

by the state prescription and GKS. The finite-list nonroot bound has the explicitly retained factor \(\binom{k}{2}\), and the chosen \(R=m^{\kappa/4}\) makes its boundary term vanish for \(0<\kappa<1/3\). The source list is fixed before free-box exhaustion. The augmented total law is the original other-root law conditioned on u↔w, with denominator at least \(G_{uw}^2\); no arbitrary three-current finiteness theorem is needed.

The exterior minorization has two independently checkable proofs. The mixed-domain switch keeps the exterior counts of the large current fixed and places the pair-source path entirely inside W. The exterior-parity proof fixes all exterior counts and writes the two inside completions as source sectors T and \(B\triangle T\). Spin GKS yields

\[
Z_{B\triangle T}(W)Z_0(W)\ge Z_B(W)Z_T(W).
\]

This proves the full exterior measure minorization with coefficient \(g_B(W)/g_B(G)\), including source overlap and zero atom weights. Total variation is defined as the supremum over events, so the deficit has no extra factor two.

The source-color distinction is essential. A vacuum score has mean \(G_{uw}\), while a sourced-color score moving a root has mean \(f_w/f_u\). The latter common-domain coefficient is \(G_{uw}(W)f_w/f_u\). Reversing the roots makes the product of those two coefficients \(G_{uw}(W)^2\), tending to a fixed number below one. That argument cannot give an exterior coupling coefficient tending to one for both rooted sourced-current laws.

The peer's two normalized rooted covariances therefore sum to \(\alpha_u+\alpha_w\), but no individual sign follows. The new full-Taylor proof remedies the individual estimate by the actual Gaussian profile theorem and the exact conditional source-list reweighting. It does not assert a fixed-arbitrary-port rooted translation theorem.

## 3. Audit of the finite negative covariance

For the five-cycle u-w-a-b-c-u with ports {a,b,c}, the source-current parity sectors are H={uw,wa,bc} and its complement {ab,cu}; the vacuum sectors are empty and the full cycle. All current counts have been integrated by their complete cosh/sinh sums.

Conditional on both edge parities, an edge with either odd color is present. If both are even, the total-support probability is \(t_e^2\), since the probability that both counts vanish is \(\cosh^{-2}J_e\). The positive-even counts are therefore essential.

With \(x=t_{uw}\), \(y=t_{wa}\), \(z=t_{ab}\), \(r=t_{bc}\), and \(s=t_{cu}\), put \(\lambda=xyr\), \(\nu=zs\), and \(\mathscr D=(1+\lambda\nu)(\lambda+\nu)\). The full-vacuum sector forces both the four-source connection and u↔w. In the empty-vacuum, H-complement sector the three optional edges form a triangle after the forced pairs are contracted. Its exact events are

\[
\mathcal C=R\ \text{or}\ (X\text{ and }Y),\qquad
I=X\ \text{or}\ (Y\text{ and }R).
\]

Directly splitting on R recovers the joint probability with coefficient \(x^2+y^2-2x^2y^2\). It gives

\[
\delta_u
=\frac{2\nu}{\mathscr D}
\left[(1-q)p_C-r^2(1-x^2)(1-y^2)\right].
\]

At \(x=y=r=1/2\), \(z=s=1/10\), the exact event probabilities are \(100/2403\), \(2278/2403\), and \(75/2403\), so

\[
\delta_u=-95150/5774409<0.
\]

The new source-branch checker independently recomputes this value through the complete normalized parity/support law. On the same law, the new vacuum-score covariance is positive:

\[
\operatorname{Cov}(\Psi_e^0,K_u)=2303/641601>0.
\]

This is a useful distinction between the two observables, not a contradiction. The exact decomposition has

\[
G_{uw}=134/267,\quad t=1/2,\quad
EM_w=50/2403,\quad
\sum_j\Gamma_j=17/2403,
\]

and checks \(\operatorname{Cov}(\Psi,K)=(G_{uw}-t)EM_w+G_{uw}\sum_j\Gamma_j\).

On a tree each color has a unique parity sector. The total support is a product of forced edges and independent even-even Bernoulli edges. The peer positive path example then gives \(2pq(1-p)>0\). This tree argument does not carry over to a cycle-sector mixture.

### Series and induced-domain scope

The complete series reduction was also checked. At a source-free degree-two internal path vertex, each color's parity is constant along the path. Summing the path counts contributes a parity-independent normalization times an effective edge with \(t_{\mathrm{eff}}=\prod_i t_i\). Given two even path parities, the path's full connection probability is \(\prod_i t_i^2=t_{\mathrm{eff}}^2\). Both the parity law and conditional connectivity kernel are therefore preserved. A parity-only reduction would not suffice.

The induced rectangle of width two and height L has five retained arcs of lengths \(1,1,L,2,L\). Its omitted middle vertices prevent chords. With common t, the effective five-cycle has \(x=y=t\), \(r=t^2\), \(z=s=t^L\). Its sign condition

\[
4t^{2L}<\frac{t^4}{1+t^2+t^4}
\]

holds at some finite L for every \(0<t<1\). The homogeneous example \(t=1/2,L=4\) and its rational negative value were checked algebraically from the displayed formulas; no new enumeration of that larger domain was run.

The three pendant source paths are surely connected because their sourced parity is odd and their vacuum parity even. Their full cosh/sinh factors cancel from the normalized core law. Their vertical columns have mutual horizontal distance at least two, so the construction is induced in the cubic lattice. Increasing their lengths moves all ports far from the roots and from each other while preserving the covariance.

Choosing the common coupling \(\beta_c(\mathbb Z^3)\) requires only its positivity and finiteness. The resulting domains exhaust a thin cycle with rays. They do not exhaust the complete cubic lattice by free boxes. Neither covariance monotonicity under filling the missing edges nor the full-lattice critical nonroot estimate is established for those thin domains. The negative example therefore refutes only the proposed general finite-graph or finite-induced-domain sign.

## 4. Historical source-order proof and what was not imported

The full historical source-order proof and review were read. Their proposed ordering compares \(Q^{up,B}(u\leftrightarrow w)\) with \(Q^{up,0}(u\leftrightarrow w)\) when B lies away from the target. The primary partial monotonicity does not cover that source geometry.

The conditional theta-graph obstruction was checked: after fixing the first current to the edge up and fixing the other two colors' total to K_{2,3}, there are four equally weighted two-color assignments. The sourced union hits w in one and the vacuum union in two. Conditioning only on the full three-color total instead admits thirteen assignments and restores counts ten versus six. The negative finer fiber cannot disprove the unconditioned comparison.

The enlarged-target correction and its exact weighted switch are sound. Its nonroot error becomes \(f_uE[K_u\mathbf1_{\{M_w>0\}}]\) in one common all-source ensemble. Retaining the positive root union-bound slack cancels the K_u coefficient on that event, leaving coefficient one:

\[
(K_u-1)-K_u=-1.
\]

The subsequent two-switch bound retains the root exclusion and removes two selected ports before passing to spin correlations. Repeated-source extensions are not obtained merely by treating a parity set as a label list; the current batch's proof handles those labels explicitly.

The historical finite checker and report were not fetched or replayed in this audit. Their scope and the independent review's hand computations were read as part of the complete texts, without certifying their reported enumeration anew. They are not premises of the new sign or full-Taylor theorem.

The later exact singleton-product result had already strengthened the relevant compensated transport inequality, as recorded by this unit in batch 11. No historical “open” sentence was promoted to a present obstruction against that later result.

## 5. Primary source check and reading depth

The following primary pages were reopened for the present audit. They are distinct from the peer review labels.

| Primary source | Passages read in the current source branch | Use |
|---|---|---|
| [Aizenman–Duminil-Copin, 1912.07973v4](https://arxiv.org/html/1912.07973v4) | Sections 3.1–3.2, including full finite switching formula, current normalization, and footnote 3's critical double-current passage | Confirms the retained fixed-finite-source input and its two-current scope; no 4D Gaussian theorem or 3D quantitative mixing is imported. |
| [Panis, 2406.15243v1](https://arxiv.org/html/2406.15243v1#S2.SS1) | Section 2.1 definitions, Lemma 2.3, finite-even-source weak-limit statement; Theorem 2.4 statement was also read | Uses only the fixed-source current setup. The qualitative IIC/mixing theorem is not promoted to a growing-source or rare-source-normalized estimate. Its long mixing proof was not reread here. |
| [Duminil-Copin–Lis–Qian, 2107.12880v2](https://arxiv.org/html/2107.12880v2#S3.SS2) | Section 3.2, Lemmas 3.2–3.3 and their component-factorization proofs | Added sources must lie in one connection target. The present added pair lies in the target. No planar crossing, RSW, or conformal statement is imported. |
| [Ding–Song–Sun, 2107.09243v3](https://arxiv.org/html/2107.09243v3) | Finite-model hypotheses, Theorem 1.1 statement, Corollary 1.3, both complete proofs of that corollary in Section 3 | Checks the allowance of arbitrary signed conditional fields. The complete main theorem proof remains the earlier batch-10 audit, not a fresh full-proof reading in this branch. |

For the first primary entry, the continuity theorem underlying critical finiteness is a retained previously audited input. The present source branch has not newly reread its entire original proof. Its use is confined to the fixed finite marks and prescribed free state, followed by explicit count and source-tail estimates. The finite pair-in-target argument and the new local parity resampling identity are proved directly in the current file.

The peer's discussion of the one-arm literature, including 2510.23423v2, was read within the peer proof and review. That full primary article was not independently audited by this branch, and no one-arm bound from it is used. The root branch separately checked the relevant current statement. The root's new free-boundary deficit proof uses a mixed-domain marked-visit identity instead of substituting a plus-boundary exponent.

## 7. Own-unit input retained in the new proof

The complete own-unit positive-tilt-source-multiplicity proof was reread, including repeated labels, the m(m-1) Taylor cancellation, the internal-window term, the simultaneous sourced-color/list tilt, the fixed-N ℓ¹ passage, and the all-lattice Gaussian convolution maximum. The relevant profile proof was reread through its field interpolation and full spatial estimate, equations PR1–PR19. It keeps the sign and linear-response subtraction in

\[
\partial_s\rho_u
=\frac{\sum_x\dot f_x(C_{zf}(u,x)-G_{ux})
+(1-\rho_u)\dot\ell_u}{\ell_u}.
\]

The positive-field comparison is entrywise, with the actual means; it is not upgraded to a rank-one Loewner inequality.

The even-source surplus and its earlier independent review remain the frozen batch-11 inputs. The current note rederives the Palm weight \(\pi_x=z f_xm_x\) directly from one occurrence removed from the full even Taylor list. It does not substitute \(\mu_N(x)\) for that Palm mass. Two-label components cancel before the resulting nonnegative surplus is considered.

The native Gaussian estimate \(V_N\asymp N^3\chi_N\), the infrared bound, the complete positive Fourier/Poisson envelope, and \(0\le k_N\le3\) retain their prior proof status. Only their displayed directions are used. In particular no susceptibility exponent, non-Gaussian anchor, or fixed amplitude is inferred from them.

## 8. New exact check and the remaining scale requirement

The new checker batch12-source-vacuum-parity-check.py was executed once with uv run. It uses three fixed five-cycle fixtures:

* The heterogeneous negative rooted-connection example.
* The same graph with two extra labels at the root, preserving the reduced boundary while shifting the marked count.
* A homogeneous cycle with \(t_e=3/5\).

For each it integrates the complete current counts into parity weights and conditionally independent t_e² support probabilities. It checks normalization, the component-deletion gain, and both forms of the local vacuum-score identity. It performs no current-count cutoff, random search, or critical simulation. Its report contains the exact rational values and the script SHA256 9a2a6fce4672058acca69647fc6c63e03bd2b6e965077af46ab03fab48103f7b.

The complete-Taylor covariance theorem retains the explicit error

\[
z^2\left[N^{-1}
+\frac{R^2\chi_N}{N^3}
+\frac{R^3}{N^3}
+b_R\right].
\]

The root-authored boundary theorem, reviewed independently in batch12-source-review-boundary-deficit.md, proves \(b_R\le C(\chi_R/R^2)^2\). At \(R=\sqrt N\) this gives the combined budget \(N^{-1}+a_N+a_{\sqrt N}^2\). Under the stated variance regular variation with index \(3+\alpha<5\), it is logarithmically integrable. Existence of that regular variation remains open.

The even-surplus vacuum response has an absolute weighted bound of order \(z^4\) times this local window budget. Its division by \(B_Nz^4\) remains a separate requirement. For comparison, the already retained conditional two-sided power-envelope capacity bound is \(B_N\ge cN^{1-p}\) for \(1<p\le3/2\). The square-root-window budget in the same envelope is of order \(N^{1-p}\), so those estimates alone only give a bounded quotient, not a vanishing one. No additional native capacity growth is assumed.

None of these local estimates supplies the signed integral of \(\nu_{N,z}(q_N-k_N)\), the independent centered variance primitive, a persistent non-Gaussian defect, or the full conformal limit. The record preserves the proved local advance and the exact normalization scale at which further geometry or cancellation is needed.

