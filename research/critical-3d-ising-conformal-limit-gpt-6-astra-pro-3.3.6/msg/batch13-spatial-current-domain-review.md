# Batch 13 complete nonparticipant review: the reflected current domain

**Reviewer:** Batch 13 cycle contributor. **Unit:** Ising 3.3.6. **Date:** 2026-10-09 UTC.

**Verdict: PASS.** This review covers the complete frozen [spatial manuscript](../work/batch13-spatial-current-domain.md), Sections 1–8 and SD1–SD35. Its 24,407 bytes have SHA256 **3aff986c0398e6912a85508c92e3994ed63aee57425d315be9773381a18fa7b1**, verified directly before and after the mathematical reading. No manuscript change is required. The small initial range in SD23 is covered explicitly in Section 6 below.

The new conclusions are the common-domain source identity, the quantitative susceptibility and bubble retention, preservation of the original Gaussian variance, and the stated conditional consequences for boundary response. The positive boundary-response comparison SD33 or SD34 remains unproved. This review supplies no positive normalized reflected flux or continuum-limit conclusion.

## 1. Independence and complete review scope

I did not participate in forming the spatial argument. The coordinator assigned its complete manuscript after its stated mathematical freeze, while I was developing a separate finite-graph precision argument. I read all of the frozen manuscript and its development note, then reconstructed the deterministic domain statements, both limit passages, all quantitative bounds, and the final implications.

After the first complete reading, the coordinator relayed the author's observation that SD23 permits integers \(4\le n\le7\), whereas SD22 was derived for \(n\ge8\). The relayed observation proposed either a trivial-constant treatment or a narrowed statement. I checked the former against the actual quantifiers. This is a post-freeze scope check, not prior participation in the proof. The original manuscript remains unchanged.

The actual read boundary of the retained local sources is recorded here. All listed byte hashes were recomputed. Reading their inputs for this new use is not counted as another independent review of the old results.

| Retained file | Read scope and exact use | SHA256 |
| --- | --- | --- |
| [B11 global observers](../work/batch11-spatial-global-observers.md) | Complete Sections 1–3: GO6–GO7, the sliding proof through GO15, and the pointwise/source tails through GO18. Only the displayed physical tail, Gaussian, and scale comparisons enter SD. | ae91d66afb3af76438ad4ba5e76dfdab04c6bb6251fee23a99250deff8918081 |
| [B12 reflected flux](../work/batch12-spatial-reflected-flux.md) | Complete Sections 1–7 and RF1–RF21: the original ordered-edge functional, norm convention, accepted bubble lower bound, and exact flux/growth implication. | f5dc52ec013655c0d2a986280a1ade803af520f760b1c03113592d0313c33a08 |
| [B12 reflected-flux review](batch12-spatial-reflected-flux-review.md) | Complete review, including boundary endpoints and the positive-quadratic spectral repair. | 885d4ccc0cda34e47e73dfb6bdbb5f226acf798d835706b715d33471a201a4db |
| [B10 spatial response](../work/batch10-spatial-response-bridge.md) | Complete Sections 1–2, including the full positive-definite mass argument SP4–SP6. This supplies fixed-dilation comparison for \(G^2\). | 2248a84855dd6701be418bc702c27ccd382d76c7f1eec271f9d3fb4cc6df2ad3 |
| [Gaussian source](../work/weak-observation-gaussian-source.md) | Complete Sections 1–2: the source, \(F_R\le\lambda_R\), and the original variance comparison. | 0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939 |
| [B11 growth criterion](../work/batch11-spatial-growth-criterion.md) | Complete Sections 1–6 and HG1–HG16; used to verify the all-pairs-of-scales meaning of the still-open growth condition. | edbae054deece1a4550a0482307f4ae37c8a88bb7da5b22d1c0e9515a0ff08e0 |

These retained unit sources are at the published checkpoint [009526ef8b64a2f777a3fdf6db9b485290c2c8dd](https://github.com/TheorySwampland/ising-model/commit/009526ef8b64a2f777a3fdf6db9b485290c2c8dd).

The fixed primary version [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2) was reopened. The actual read scope includes the model and sharp length, Theorems 1.2–1.3 with the latter's displayed derivation, the bubble-divergence argument, and the complete Ising current proof in Section 2. In particular, the current normalization, finite-source weak-limit statement, reflected involution of Lemma 2.3, six-direction definition, and all factorization and comparison steps of Lemma 2.5 were read. Their finite-source existence and critical sharpness statements remain credited inputs; no separate proof of their cited existence theorem is claimed. No Griffiths–Simon extension is used. The old RF positive-quadratic repair, rather than the primary off-axis positive-measure shorthand, remains the accepted spectral interface.

For the optional logarithmic consequence after SD24, I also read both complete texts in the [saved peer archive](../input/batch12-spatial-peer-bubble.json), at fixed intake commit b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9. The Ising 3.3.3 author text has SHA256 3ee408346c6e3a7f8882b1a16e6b8a5f4cb12cc6a6f82d516772c6e71fc33669 and Git blob fc7b6a9e885b49b49d32bb7dbfece789aa22b1da; its review has SHA256 eb0e9f21c17d3082131113f2e1d7cc3785827ce571db237daff74fa3b6529b25 and Git blob 1ac8e108bdd66cf4eb26aabae48a1ec70af15276. These identifiers were recomputed from the full archived bytes. Only H2, with proof H5–H15, is used here. The peer review discloses development participation; it is not an additional nonparticipant vote. The annular and matrix conclusions are outside this review's adopted dependency.

## 2. The physical law and common six-direction graph

The manuscript fixes one critical, free, zero-field, nearest-neighbor law on the full cubic lattice. Its \(G\), \(\chi\), and \(B\) are always observations of this law. By contrast, the kernel \(K_n\) is explicitly an ordinary finite free Ising correlation on the realized induced set \(S_n\), multiplied by endpoint-survival indicators. These two objects are not conflated.

For each of the six planes, folding keeps all edge multiplicities from both half-spaces and omits edges lying in the plane. A plane vertex already reaches the plane. Every point of the outer cube boundary lies on at least one of the six planes, so the common surviving set lies in \(\Lambda_{n-1}\). The six graphs are functions of the same current; no product of their probabilities is introduced.

The finite search construction in Section 3 is sufficient. Fix \(k\ge4n+4\) and determine plane connectivity using physical current edges in \(\Lambda_k\). Its survivor set \(S_{n,k}\) is finite and depends on only finitely many integer coordinates. There is no need for this search cube to be invariant under any of the reflections. Reflection symmetry is used later for a different purpose, on an outer finite graph for a single switching identity.

Here are independent checks of the two deterministic assertions on the event \(S_{n,k}=S\).

**Every physical crossing edge has count zero.** If \(u\in S\), \(v\notin S\), and \(u\sim v\), then \(u\in\Lambda_{n-1}\) forces \(v\in\Lambda_n\). Thus \(v\notin S\) witnesses failure in at least one direction \(\zeta\). A positive physical edge \(uv\) appears on the interior side of that fold, possibly ending at its plane. Its presence would connect \(u\) to the plane together with \(v\). This contradicts \(u\in S\). All such edges are within the finite search.

**Any change of internal counts preserves the set.** Fix the entire configuration outside \(E(S)\). In a given folded graph, every vertex of \(S\) is outside the plane-connected set. Each modified physical edge has both endpoints strictly inside the corresponding half-space, because \(S\subset\Lambda_{n-1}\); it is therefore an edge between two such unreachable vertices in that fold. Adding any of these edges cannot attach an unreachable component to the plane-connected set. Removing them cannot destroy a preexisting path from another vertex to the plane, since such a path cannot pass through an originally unreachable vertex. Thus the whole plane-reachable set is unchanged for this direction, and the same deterministic statement holds for each of the other five directions.

The second assertion permits arbitrary nonnegative internal counts, not just changes preserving internal parity or a particular cluster partition. That freedom is exactly what source insertion needs. The argument does not assume that the six avoidance conditions remain independent after a modification.

## 3. The partition functions and exact source insertion

For a fixed possible \(S\), crossing edges contribute count zero and hence weight one. The event constraint depends only on the remaining outside counts by the preceding stability result. If all sources lie in \(S\), the source parity required outside \(S\) is empty for both the vacuum and the two-source ensembles. Therefore the same nonnegative exterior factor \(W_{\Lambda,k}(S)\) occurs:

\[
Z_\Lambda^\varnothing[S_{n,k}=S]
=Z_S^\varnothing W_{\Lambda,k}(S),\qquad
Z_\Lambda^{\{a,b\}}[S_{n,k}=S]
=Z_S^{\{a,b\}}W_{\Lambda,k}(S).
\]

The internal correlation is precisely \(Z_S^{\{a,b\}}/Z_S^\varnothing\). Multiplying it by the vacuum probability cancels the internal vacuum normalizer, leaving the full two-source event numerator divided by \(Z_\Lambda^\varnothing\). Summing over the possible sets containing both endpoints and multiplying and dividing by \(Z_\Lambda^{\{a,b\}}\) proves SD16. No outside probability or partition-function ratio has been dropped.

The factorization remains valid for disconnected \(S\); an internal two-source numerator may then vanish. The vacuum denominator is always positive. When \(a=b\), source parity is empty, and the formula reduces to endpoint survival, as it should.

The infinite-volume proof keeps the necessary order of limits. With \(n,k\) fixed, the event and the finite-domain correlation are bounded functions of finitely many discrete current coordinates. The canonical weak-limit input therefore applies on any outer free exhaustion. Its spin two-point function converges to the same prescribed \(G\). This yields the fixed-search infinite-law identity.

Only after that passage does \(k\) grow. Each plane hit has a finite path witness, even if its surrounding cluster is infinite. Thus \(S_{n,k}\) decreases to \(S_n\). Since all these sets belong to the same finite \(\Lambda_{n-1}\), they eventually equal \(S_n\) for each realization. The finite-domain kernel and endpoint indicators consequently stabilize pointwise and are bounded. Bounded convergence proves SD5 for both the vacuum and canonical two-source laws.

This establishes an equality without treating the unbounded-search event as a cylinder event. It requires neither stochastic monotonicity of currents in volume nor absence of infinite current clusters.

## 4. Reflected probabilities and the direction of the limit

Fix one plane and a finite free domain symmetric about it. Both \(a,b\in\Lambda_{n-1}\) lie strictly on its interior side. For distinct endpoints, every finite current with sources \(\{a,b\}\) has a positive physical path joining them. If that path reaches the plane, both endpoints do; otherwise it stays on the interior side and joins them in the folded graph. Consequently the event that at least one endpoint reaches the plane is the event that \(b\) does.

Apply the reflected involution at \(b\). The changed source set is \(\{a,\theta b\}\). These two points are on opposite sides, so their physical connecting path is forced to cross the plane. Thus the changed event restriction costs nothing, giving the finite equality SD17 with the full source normalizer. For \(a=b\), the same step changes the vacuum source set into \(\{a,\theta a\}\), directly proving the coincident version.

For the infinite law, fix a finite search event first. It is contained in the full plane-hit event of every sufficiently large reflection-symmetric outer graph. The finite equality therefore supplies an upper bound for its weighted probability. Pass to the canonical weak limit at that fixed search, then increase the search. The resulting statement is

\[
G(a,b)\,\mathbf P^{\{a,b\}}
[a\text{ or }b\text{ hits this plane}]
\le G(a,\theta b).
\]

That is exactly the direction in SD18. An equality was not passed through a limit in which a source path might escape. Different directions may use different symmetric exhaustions because the limiting canonical current law is the same. There is no invocation of an unavailable finite domain symmetric under all six offset planes.

The complement of simultaneous endpoint survival in \(S_n\) is the union of the six plane-hit events. Combining their upper bounds with SD5 gives SD6. Separately, ordinary free-volume GKS gives \(0\le K_n(a,b)\le G(a,b)\) for each realized set, including endpoints outside the set by its zero extension. SD19 is the coincident-endpoint specialization followed by cubic symmetry.

## 5. Retained physical estimates and the two mass losses

The pointwise inequality in SD12 follows from the GO sliding estimate and its inward MMS comparison, with fixed Euclidean/cube norm inclusions. The latter comparison uses a ball whose radius is a fixed positive fraction of \(|z|\), all of whose sites have correlation at least \(G(z)\); it gives \(G(z)\le C\chi_E(|z|)/|z|^3\). Sliding down to the reference radius \(r\) yields the displayed \(1/(r^2|z|)\) bound. No correlation exponent or rotational invariance enters this step.

For SD13, the retained source proof uses the positive spectral measure of \(G\) and the nonnegative Fourier series of the discrete Gaussian to obtain \(F_R(a)\le F_R(0)=\lambda_R\). The lower bound follows by pairing \(x\) and \(-x\) in the source convolution and using \(\cosh\ge1\). Summing against the original weights places \(C_R\) between constant multiples of \(R^3\lambda_R\). The positive-definite mass lemma gives \(\lambda_R\asymp\chi(R)\) by a Gaussian shell sum. Applied to the positive-definite function \(G^2\), the same lemma gives SD14 for every fixed dilation. This does not give the still-unproved bubble anti-concentration inequality.

For \(x\in\Lambda_r\), \(1\le r\le n/4\), each reflected point has a coordinate of magnitude at least \(2n-r\), so the manuscript's weaker lower distance \(n\) is safe. SD6 and SD12 give the uniform loss SD20. Multiplication by the \(O(r^3)\) cube volume gives SD7.

For the square loss, the deterministic order is crucial:

\[
G(x)^2-g_n(x)^2\le2G(x)\bigl(G(x)-g_n(x)\bigr).
\]

After expectation and summation, SD20 gives \(C\chi(r)^2/(r^2n)\). Ordinary Cauchy–Schwarz has exactly the required direction,
\(\chi(r)^2\le|\Lambda_r|B(r)\le Cr^3B(r)\), and proves SD8. No reverse Cauchy–Schwarz assumption appears. The kernel is not replaced by its expectation before squaring.

## 6. One domain, all interior dyadic scales, and its internal cluster

Each mass loss is a nonnegative random variable, so Markov's inequality and a two-event union bound prove SD22. The randomness for different radii has never changed: every sum uses the same realized \(S_n\).

For \(n\ge8\) and \(L\ge4\), every permitted \(2^j\le n/L\) lies in SD22's range. Summing its actual radius-dependent errors gives
\[
\frac C{\eta n}\sum_{j=0}^J2^j
\le\frac{2C}{\eta L}.
\]
The constant absorbs two. This is the reason SD23 has no factor counting the number of dyadic scales; replacing the summands by a common largest error would have introduced an unnecessary logarithm.

The written statement also allows \(4\le n\le7\). There \(4\le L\le n\le7\) and \(0<\eta<1\). Enlarge the single absolute constant in SD23 to at least \(8\). Then \(1-C/(\eta L)\le0\), and its probability lower bound is automatically true. Thus the frozen statement is valid on this finite initial range even though the stated derivation by SD22 covers \(n\ge8\). This routine constant enlargement is fully compatible with the manuscript's scale-independent constants and requires no changed theorem.

For SD24, choose \(L\) after \(\varepsilon\), fix \(\eta=1/2\), and let \(r=2^J>n/(2L)\). The fixed-dilation bound gives
\(B(n)\le B(2Lr)\le C_{2L}B(r)\). On the retained event, \(\mathcal B_n\ge B_n^{\rm in}(r)\ge B(r)/2\). This proves the stated high-probability lower comparison with a constant depending on \(\varepsilon\), and with an allowed finite starting threshold. The deterministic upper comparison is \(\mathcal B_n\le B(n)\). Its expectation is therefore comparable with \(B(n)\) for all sufficiently large \(n\).

The credited divergence implies divergence in probability: for any fixed mass threshold, first make the error probability arbitrarily small using SD24, then let \(n\) grow so that its deterministic lower threshold exceeds that mass. The stronger logarithmic version retains the earlier peer attribution. Its imported Hardy proof has uniformly bounded row and column Schur sums for weights \((k+1)^{-1/2}\), sums the native unsquared lower inequality, and transfers the resulting axial square mass using the lower MMS comparison on \(\ell^1\) shells. It concerns the same full-lattice critical \(B(n)\); no finite random-domain lower bound was borrowed from that peer.

Finally, SD25 uses two new independent vacuum currents on the finite graph \(S_n\), conditional on this graph. Finite switching changes both empty source sets into \(\{0,x\}\) on their connection event; the latter source pair forces a connection. Its exact normalized weight is
\((Z_{S_n}^{\{0,x\}})^2/(Z_{S_n}^\varnothing)^2\). The case \(x=0\) has value one. Summation gives the conditional mean cluster size \(\mathcal B_n\). These currents are auxiliary currents on the realized graph, not substitutes for the current which generated it.

## 7. The complete Gaussian source and the original denominator

All source weights are positive and summable. The deterministic kernel order makes each term of the difference nonnegative, so Tonelli proves SD26 with the full original \(C_R\). The random-domain variance is an ordinary finite free variance, not a posterior variance or a spin conditional expectation given the generating current.

Take \(D=\Lambda_{n/4}\) and \(n\ge8R\), \(R\ge1\). For \(a,b\in D\), the normal coordinate of \(a-\theta b\) has magnitude at least \(2n-n/4-n/4=3n/2\). The physical tail at reference scale \(R\) bounds every reflected term by \(C\lambda_R/(R^2n)\). The sum of the original Gaussian weights is \(O(R^3)\); hence the complete inner contribution is
\[
C\lambda_R R^4/n
\le C(R/n)C_R.
\]
Both endpoints of this inner region lie in \(\Lambda_{n-1}\), as required for SD6.

For pairs with either endpoint outside \(D\), dropping the nonnegative retained kernel and allowing double counting gives at most
\(2\lambda_R\sum_{a\notin D}w_R(a)\). This uses the bound on the full convolution \(F_R(a)\); it does not truncate the other endpoint's source.

If \(a\notin D\), its Euclidean norm exceeds \(n/4\). Splitting the Gaussian exponent in half gives
\[
e^{-|a|^2/(2R^2)}
\le e^{-n^2/(64R^2)}e^{-|a|^2/(4R^2)}.
\]
The remaining lattice sum is \(O(R^3)\), uniformly for real \(R\ge1\). Dividing this tail by the original lower comparison \(C_R\ge cR^3\lambda_R\) leaves \(Ce^{-n^2/(64R^2)}\), which is at most \(C'R/n\) in the allowed range. This proves SD10. The pathwise order \(C_{n,R}\le C_R\) and one more Markov inequality prove SD30. No random normalization has entered any step.

## 8. Boundary-response implications and the remaining gap

In SD31 every physical boundary edge has both endpoints in \(\Lambda_n\), since its inside endpoint belongs to \(\Lambda_{n-1}\). The factor \(\beta_c\) is the original nearest-neighbor current coupling. Critical sharpness supplies the stated fixed lower bound on each finite domain containing the origin.

For the upper bound SD32, a boundary endpoint \(y\) fails some directional avoidance condition. Sum over all possible failed directions, enlarge \(S_n\) to the corresponding directional survivor set intersected with \(\Lambda_{n-1}\), and apply free-volume GKS. The stronger origin indicator may be replaced by the enlarged-domain indicator. The retained directional comparison applies to this exact expression. Summing and using cubic symmetry gives \(6\beta_c\mathcal F_n\), with RF2's ordered internal-edge convention and its plane-adjacent terms intact. This is an upper bound on expected boundary response; it is not a lower bound on it.

If SD33 held, SD24 would give \(\mathbf E\Phi_n\ge cB(n)\). Combining this with SD32 yields \(\mathcal F_n\ge c'B(n)\), and the retained RF theorem supplies its uniform strict relative susceptibility-growth conclusion. The manuscript correctly keeps all these implications conditional. It does not reverse SD32 and does not assert that SD33 is equivalent to a flux lower bound.

SD34 is another sufficient condition. The event in that display may overlap the zero-bubble event, but SD24 with \(\varepsilon=p/2\) removes that possibility at a probability cost of at most \(p/2\). The two useful events therefore intersect with probability at least \(p/2\), on which \(\Phi_n\ge a c_{p/2}B(n)\). Its expectation gives the stated lower bound. In fact the deterministic \(\mathcal B_n\le B(n)\) also makes this sufficient for some SD33 constant; no such positive-probability premise is proved.

For SD35, note the exact zero convention: if \(0\in S_n\), the \(x=0\) bubble term equals one, whereas if \(0\notin S_n\), both \(\mathcal B_n\) and \(\Phi_n\) vanish. On the good event of SD24, a ratio greater than \(t\) implies \(\Phi_n>t c_\varepsilon B(n)\). Markov and SD32 then give
\[
\mathbf P[\Phi_n/\mathcal B_n>t]
\le\varepsilon+
\frac{6\beta_c\mathcal F_n}{t c_\varepsilon B(n)}.
\]
Along the stipulated sequence the second term vanishes for each fixed \(\varepsilon>0\); only then let \(\varepsilon\) decrease. Thus the claimed convergence in probability is valid and coexists with divergence in probability of the retained internal bubble.

## 9. Final scope and verification record

The novel retention theorem survives the six-direction dependence, full partition functions, unrestricted internal parity changes, nonlocal-event limit issue, original Gaussian denominator, and simultaneous dyadic scale quantifiers. The only explicit clarification needed in this review is the harmless finite initial range of SD23.

The remaining physical assertion is a boundary response of order the retained bubble on these same current-generated finite domains. Internal bubble mass alone does not prove it; neither an independent full-lattice cluster factor nor the sharpness constant can be multiplied in to obtain it. Sections 7–8 of the manuscript maintain this distinction.

No graph enumeration, current truncation, simulation, numerical checker, or repeat of a previously settled computational gate was run for this review. The code used here only read files and recomputed byte and Git-blob hashes. This new review file is the only file written in the review task. The mathematical manuscript, retained proofs, peer archive, and navigation files remain unchanged.

This is one complete post-freeze nonparticipant review of SD1–SD35. It establishes no pure-power normalization, all-mesh Schwartz-moment or distributional limit, non-Gaussian continuum law, full OS package, smooth separated kernels, or Möbius covariance.
