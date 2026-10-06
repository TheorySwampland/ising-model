# Independent full audit of quantitative critical current mixing

Research date: 2026-10-06 UTC. Reviewer: interaction_batch16, independent unit 3.3.2. The author manuscript and all repository units remain read-only. This review follows a complete read and independent reconstruction of the author proof, with fresh primary-source checks of the regular-scale and concentration inputs. The review is mathematical evidence within the collaboration, not external certification.

## 1. Decision, frozen version, and exact scope

**Pass.** The final manuscript `batch16-amplitude-quantitative-current-mixing.md`, SHA256 `16f5264942b8601483867e43b642baf0a625faf605345ffb7b29898eda179c6b`, has 30,797 bytes / 413 lines, Git blob `8d0be7f535acafa29eb83295af7add58c5e5c9f1`. Its full original text was read at SHA256 `a8453968d0796684be94d1fdd4e6e25d18c70a5eb155514f98dce96aa90bc92a` (30,713 bytes / 413 lines); the sole intervening sentence correction in section 7 was then read directly. That correction specifies preservation of the common weight of each labeled allocation, followed by summation restoring the exact current factorials. It does not assert preservation of numerical current-pair weights under a partial-strand flip.

The proof establishes, at exactly β_c in the prescribed free nearest-neighbor Ising state on Z³, full local/exterior integer-count joint TV, far-endpoint local TV, and their local-IIC counterparts, bounded by C_s/√log N for a fixed number s of independent original current colors and 1≤n≤N^{1/600}. Each sourced color has one source pair; coincidences between different colors are allowed. The exterior in the main statement consists of edges with both endpoints outside Λ_N. Including crossing edges is obtained with the stated bounded radius shift.

The arbitrary-source reflection identity in section 4 is more general than the theorem's source-pair law. The theorem does not claim arbitrary multiple-pair sources within a single color, uniformity in a growing number of colors, a near-critical rate, or transfer through arbitrary selection densities. The logarithmic rate is not integrable in dN/N. No conclusion about the full critical spin-field scaling limit follows from it alone.

The main checkpoints are:

| Author step | Independent conclusion |
|---|---|
| PM4–PM6 | The critical lower bound and the abundance/gradient argument have the stated d=3 scope. |
| PM7–PM9 | The labeled folded-path involution allows arbitrary even sources, including the plane; the source denominator is retained. |
| PM11–PM14 | Both annular bounds concern the actual original sourced currents; their witness geometry avoids any forced-source-arm substitution. |
| PM15–PM17 | The second moment is controlled by selected-scale rank; the same-scale sum uses χ_{4p}, and all needed source ratios remain present. |
| PM18–PM20 | The full reweighted measure and the mixture share a positive good submeasure; this gives full joint TV, not merely a rectangle estimate. |
| PM21–PM28 | Both regularization layers close, including the strict exponent inequality 1/600<1/576. |
| PM29–PM30 | Finite count projections and their increasing sigma-algebras justify both IIC passages. |

## 2. Primary-source checks and the dimension restriction

The following primary material was freshly read in this review:

* Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4): the complete Corollary 5.8 proof, complete Proposition 5.9 proof, Definition 5.11, and complete Theorem 5.12 proof (HTML 880–994); the full regular-set setup and Proposition 6.6 proof, including the displayed occupation definition and both scale cases (1083–1159); Lemma A.1 with its full finite component proof and Proposition A.3 with its complete proof (1404–1425 and 1451–1477).
* Panis, [arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1): the entire section 5 (612–802), including the precise good event, normalized occupation weights, qualitative three-dimensional annular step, and both endpoint regularizations. The complete section 2.1 and local-IIC Theorem 3.1 proof were already read in this branch; their exact prescribed current limits remain the IIC input.

The Duminil-Copin–Panis single-current paper [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2) was already completely read in this branch through its folded-current Lemmas 2.2–2.4 and the corresponding definitions. The new arbitrary-source identity is checked directly below; no source-free statement is silently promoted to a sourced theorem.

Theorem 5.12 of ADC explicitly assumes d>2. Its last step compares R^d volume with R² susceptibility growth; this gives the factor R^{2-d}. The concentration proof uses that regular-scale input and a finite same-domain two-mark bound, with no additional d≥4 step. Panis Lemma 5.4 explicitly retains the concentration statement in d≥3. By contrast, ADC Lemma 6.7's original quantitative annular-cut estimate is stated for d≥4. The new manuscript replaces that geometric estimate; it does not use it as a three-dimensional premise.

The native spatial infrared and sliding susceptibility inequalities are retained foundational results, not newly re-proved in this review. The author has separately retained their full proof audit and Fourier normalization correction. No bubble-convergence, four-dimensional intersection theorem, or peer double-vacuum reflected screen is needed for PM3.

## 3. The critical correlation and regular-scale reconstruction

At β_c the correlation length is infinite. Simon–Lieb iteration across a fixed cube would force exponential decay if its boundary correlation sum were below one. Thus that sum is at least one. For a displacement z choose a cube radius 3||z||∞. MMS bounds its boundary covariances by G(z), while the number of outgoing nearest-neighbor edges is O((1+||z||∞)²). This yields G(z)≥c(1+||z||∞)^{-2}, with the true critical coupling absorbed into c. This is precisely the critical specialization of ADC Corollary 5.8; it does not assert the unknown anomalous exponent.

Together with G(z)≤C(1+||z||∞)^{-1}, one has χ_R≥cR, χ_r≤Cr², and for R≥r^γ with γ>2,

\[
 \chi_R/\chi_r\ge c(R/r)^{(\gamma-2)/(\gamma-1)}.
 \tag{IP1}
\]

The exponent follows by subtracting logarithms: the difference between log(R/r²) and the right-hand power is [log R-γ log r]/(γ-1), which is nonnegative. Constants may depend on the fixed γ.

The author's block counting is valid. For a fixed inner dilation C_0, sliding susceptibility bounds χ_{C_0p}/χ_p uniformly. Choose a fixed but sufficiently long dyadic block so that the logarithm of this fixed threshold per unit block length is below half the growth rate in (IP1). An upper bound on the growth of every full block then forces a positive fraction of blocks to have χ_{Dp}≥χ_{C_0p}+χ_p. Taking block starts ensures a bounded number of endpoint losses only. MMS converts this into annular correlation comparability, and a sufficiently large fixed C_0 covers the author's wider annulus Ann(p/2,8p).

For the gradient, the positive spectral sequence is the sum of the axial and off-axis covariances. The individual off-axis sequence is not declared to have a positive spectral measure. Log-convexity of the sum gives the displayed absolute finite-difference bound in the manuscript. On a regular annulus the axial ratios are bounded, so the relative gradient is O(1/p). Near pairs can be joined through a comparable annulus; for pairs whose separation is already a fixed fraction of p, annular comparability gives the same relative estimate directly. This also makes the finite coordinate shifts harmless.

The printed general prefactor in ADC (5.45) has the inverted correlation ratio relative to what follows from (5.49) and the MMS off-axis lower bound. The author correctly uses only the reconstructed regular-annulus consequence, on which the relevant ratios are bounded. The printed formula is not an extra premise.

Annular comparability and its lower estimate in terms of χ_p give χ_{2p}-χ_p≥cχ_p. For a∈Λ_p and ||b||∞≥Cp, MMS and sliding susceptibility give G(b)≤C' C^{-1}χ_p/p³, whereas G(a)≥cχ_p/p³. Increasing the fixed C proves the stated factor-1/2 scale decay. Greedy thinning of the regular radii preserves their logarithmic count and provides the required fixed geometric separation.

## 4. Arbitrary-source folding, with the exact count algebra

Fix one coordinate vertex plane H and a finite reflection-symmetric nearest-neighbor graph. There are no edges directly joining the strict halves. Fix all plane-edge counts and every total m_e on a reflected edge pair. Give those m_e strands distinct labels. Each allocation of them to the two sides has weight β_c^{m_e}/m_e!, and summing allocations with a given pair of counts yields β_c^{m_e}/(n_e!n_{θe}!). This is the required factorial identity.

On folded connection of v to H, choose a simple labeled path to its first plane point using only the fixed folded total. Flipping the side assignments along that path is an involution because the total and the path are unchanged. Each physical interior vertex has either zero or two parity toggles. The two physical vertices v and θv each have one. At the plane endpoint the two incident changes cancel modulo two. Thus the source change is exactly the symmetric difference with the distinct pair {v,θv}; arbitrary existing sources, including those on H, are preserved elsewhere.

This proves the equality with the folded event retained on both source sectors in PM7. The one-sided-source assumption of the earlier FS identity was used to make its right event automatic; it is unnecessary for this retained-event identity. Dropping the event only gives an inequality and retains g_A in the denominator.

For each ordinary first-face event, its stopped path lies in the folded support. A separate reflection-symmetric free exhaustion bounds this fixed support cylinder. The limit is taken at fixed sources, v and face. Combining the six limiting face bounds does not assert a single finite graph symmetric about six separated planes, or continuity of an infinite folded event.

For A={a}△{b}, the exact numerator is the four-occurrence correlation with v and θv inserted. Ordinary four-spin domination gives PM9. If an occurrence coincides with a source, its spin square is one; the three pairing terms still dominate it. This diagonal convention matters for the outer witness v=u. It is explicitly retained in the proof.

## 5. The two actual sourced annular bounds

For the inner cut, take u∈A_y(p), m≤p≤M/2, y outside Λ_N, and r=⌊m/(8d)⌋. With m≥C_0(1+n), each witness v on the inner boundary has r≥2n+2. Its reflection obeys

\[
 ||v||_\infty,||\theta v||_\infty\le p/d,\quad
 ||u-v||_\infty,||u-\theta v||_\infty\ge cp,\quad
 ||v-\theta v||_\infty\ge cr.
 \tag{IP2}
\]

The definition of A_y(p) gives both ratios G(v,y)/G(u,y) and G(θv,y)/G(u,y) bounded by a fixed constant: their error is O(p/|y|), and |y|≥N≥C_0M. After using PM9, its three remaining correlation factors are each O(1/m). The boundary has O((1+n)²) vertices, so the actual µ^{uy} inner crossing probability is O((1+n)²/m). The points v and θv are separated from u and y. This is an unforced approach to a source-free inner region; the original current still has its forced path from u to y.

For the outer cut, x,u lie in Λ_M and the first-face reflection is taken at radius N. Uniformly for v∈∂Λ_M, all distances from θv to x,u,v are at least cN. The resulting bound is

\[
 \frac{C}{N}\left[M^2+
       \frac{\sum_{v\in\partial\Lambda_M}(G(x,v)+G(u,v))}{G(x,u)}\right].
 \tag{IP3}
\]

Each surface convolution is O(M): sum (1+max(|j|,|k|))^{-1} on a translated two-dimensional square and then over six faces. This includes a center located on the face and the term G(u,u)=1. The lower bound G(x,u)≥cM^{-2} gives O(M³/N). This retains the source denominator and avoids an invalid uniform O(1/M) estimate at all individual face points.

The vacuum versions follow directly from PM8 with empty A, with costs O((1+n)²/m) and O(M²/N). At no point is current connectivity assumed monotone after arbitrary edge deletion. The entire deleted-backbone comparison and its denominator are avoided by these original-current estimates.

## 6. Finite two-mark estimate and concentration, independently reconstructed

The primary proof of ADC Proposition A.3 has mixed variable labels in some of its displayed deletion ratios. The intended inequality can be reconstructed without relying on those labels as follows. Work on a finite graph. Let a,u,b be the three source locations, let C be the complete component of v in a pair total, and put X={u∉C}. Under the double-vacuum reference define

\[
 \alpha_C=\frac{G_{\Gamma\setminus C}(a,u)}{G_\Gamma(a,u)},\qquad
 \beta_C=\frac{G_{\Gamma\setminus C}(u,b)}{G_\Gamma(u,b)},
 \qquad 0\le\alpha_C,\beta_C\le1,
 \tag{IP4}
\]

with the numerator set to zero if one of its vertices has been removed. On X, a current with sources a,u cannot have a in C; similarly for u,b. Decomposition by the full original component C, including both zero crossing counts and both exterior partitions, gives

\[
 \begin{aligned}
 P^{au,ub}(X)&=E^{0,0}[\mathbf1_X\alpha_C\beta_C],\\
 P^{au,0}(X)&=E^{0,0}[\mathbf1_X\alpha_C],\qquad
 P^{0,ub}(X)=E^{0,0}[\mathbf1_X\beta_C].
 \end{aligned}
 \tag{IP5}
\]

At a fixed component record the internal coefficient is the same vacuum-vacuum coefficient in all three expressions. The exterior ratio for each sourced color is its corresponding factor in (IP4). This verifies both normalizers directly. Since αβ≥α+β-1,

\[
 P^{au,ub}(v\leftrightarrow u)
 \le P^{au,0}(v\leftrightarrow u)
      +P^{0,ub}(v\leftrightarrow u)
      -P^{0,0}(v\leftrightarrow u).
 \tag{IP6}
\]

Switch a first marked visit u under P^{ab,0}; its prefactor is G(a,u)G(u,b)/G(a,b). Apply (IP6), drop the last nonnegative term, and use the exact one-mark switching formula in the first two terms. This gives precisely the two three-correlation diagrams of A.11, hence PM16. When v=u, the exact one-mark formula also handles the diagonal directly. All these steps are finite same-domain identities. There is no connectivity comparison between different current domains and no dimension restriction.

For the regular-set lower bound, the author's narrower MMS wedge is valid. After rotating y to have y_1=||y||∞, its z satisfy z_1-a_1≥Σ_{j>1}|z_j-a_j| for every a∈Λ_{p/d}. Apply the coordinate-cone MMS inequality to y-z and y-a. It gives G(z,y)≥G(a,y), so the wedge lies in A_y(p). It has cp³ vertices after fixed rounding. Regular comparability and the susceptibility increment give G(x,z)≥cχ_p/p³ there, while A_y(p) bounds G(x,y)/G(z,y). Consequently A_{xy}(p)≥cχ_p.

For selected radii p_i<p_j, the first bracket in PM16 is ≤1+C p_i/p_j by the true far-source ratio and the regular gradient at p_j. The second is ≤C G(p_je_1)/G(p_ie_1). Apply the factor-1/2 decay at each successive selected radius; this gives C2^{-(j-i)}. Here i and j are ranks in the selected list. The sparse dyadic labels themselves are not substituted for the number of regular radii between them. The geometric separation also gives p_i/p_j≤2^{-(j-i)}.

On the same scale, order the two far-source correlations. PM16 is then at most C G(u,v)a_{xy}(v). The u-sum is bounded by χ_{4p}, not automatically χ_{2p}; sliding susceptibility and A_{xy}(p)≥cχ_p control it by C A_{xy}(p). After summing v, the normalized same-scale second moment is O(1). Summing the rank-exponential off-diagonal errors over K² scale pairs yields E U_i²≤1+C/K. Independence of the t original-current/auxiliary-vacuum pairs gives E U²=∏_i E U_i² and E(U-1)²≤C_s/K for fixed s.

For free-volume exhaustion the finite sets A_y(p_i) and the chosen regular radii are kept fixed from the infinite correlation function. Only the finite correlations defining a_Γ,A_Γ,δ_Γ,U_Γ are substituted. The manuscript's instruction to keep the finite list of intermediate vertices fixed provides this interpretation; reselecting A_y by a finite-volume threshold would introduce unnecessary membership-limit questions. The finite diagram sums and their positive denominators converge, so their bounds give a limsup second-moment estimate. No convergence of the nonlocal occupation U_Γ is needed.

## 7. Shared good mass gives full joint TV

At fixed finite totals, choose the subcurrent k_i using the totals and intermediate sources alone. Realize it with deterministic labeled strands. A color flip along those strands preserves the common labeled weight; summing allocations restores the original factorial coefficients. The final manuscript's corrected sentence has this exact meaning.

Because k_i is zero on local edges, the first local record stays fixed. Because k_i equals the total on exterior edges, the original first exterior record becomes the second exterior record. Its boundary change is (x_iy_i,0)→(x_iu_i,u_iy_i), with the correct normalized prefactor a_{x_i y_i}(u_i). An arbitrary joint local/exterior count test transforms in exactly the same way as a rectangular test.

Expand U into its nonnegative intermediate-mark terms. On the good event a subcurrent with boundary u_i,y_i forces u_i into the original x_i,y_i component, so its occupation indicator is present. After the switch, multiplying by the occupation coefficient gives exactly δ_Γ. Thus the good parts of the U_Γ-reweighted original projection and the independent-branch mixture are one and the same positive submeasure. Both full measures have mass one. Their distance is therefore at most the common missing mass, not a separately guessed conditional normalization. The distance from the original projection to its U_Γ reweighting is at most one half of E|U_Γ-1|.

The deterministic construction of the good subcurrent also passes. Under no outer crossing, the first-color components meeting Λ_N^c avoid both first-color sources in Λ_M. Under no inner crossing, the second-color components meeting Λ_m^c avoid the local window and include its source pair u_i,y_i. The sum of those two restricted currents has the required boundary, vanishes locally, equals the total outside, and is bounded by the total edgewise. Vacuum colors satisfy the same assertion with empty boundary. Thus the switched missing mass is bounded by the actual annular probabilities in section 5, giving PM20 with K^{-1/2}+(1+n)²/m+M³/N.

The infinite-law passage uses only finite projections of the desired count record. All intermediate source sums are finite at the fixed radii. Annular crossings can be witnessed by stopped finite paths, so they are finite support cylinders. Their limits are bounded through the separate reflected free exhaustions. The variance is handled through its finite diagram limsup. Neither the global good event nor the global occupation needs a weak limit. Finally, for λ=P+Q, martingale approximation of d(P-Q)/dλ on the increasing finite edge sigma-algebras gives the full TV norm. This proves the stated measurable-exterior assertion.

## 8. The two regularizations and the IIC limit

At the first layer m_L=L^{1/12}, M_L=L^{1/4}, and n≤L^{1/48}. The three error terms are O((log L)^{-1/2}), O(L^{-1/24}), and O(L^{-1/4}). Regular-scale abundance with γ=5/2 applies because M_L/2≥m_L^{5/2} on a tail. Rounding only changes fixed constants.

If the far endpoints are regular, every smaller A_y is the full annulus. The factor 1/G(x,y) cancels from the normalized δ weight. The remaining G(u,y) is within relative error C M_L/L of G(0,y), uniformly in the selected annuli. The product over a fixed number of colors therefore gives the common δ_0 array in PM23 with total variation O_s(M_L/L). The mixture's local factors are the same for both far endpoint arrays, so their local TV diameter is O_s((log L)^{-1/2}).

For arbitrary far endpoints at the second layer, all intermediate u belong to regular annuli outside m_N. Apply that diameter statement at L_0=⌊m_N/2⌋. The inner-window requirement is n≤L_0^{1/48}≈cN^{1/576}; the strict choice 1/600<1/576 makes it valid uniformly on a sufficiently large N-tail. This is the only additional exponent loss in that step.

For the mixture Q=Σδ L_u⊗O_u, the actual outer factors O_u are left intact. The local diameter d_N gives

\[
 \|Q-Q_{\rm loc}\otimes Q_{\rm ext}\|_{\rm TV}\le d_N.
 \tag{IP7}
\]

Both marginal distances from the original joint law are bounded by e from PM20. Tensor-product variation then gives 3e+d_N for the actual joint law. Two arbitrary far endpoint arrays have local mixtures in the same convex hull, whose diameter remains d_N, giving 2e+d_N. No pointwise outer source-response estimate is required for these conclusions.

For IIC passage, N,n and the near endpoints are fixed first. Each finite count projection is a probability on a countable discrete space; atom convergence to a probability implies TV convergence by finite-set approximation. Panis's local current-IIC theorem supplies these limits. Apply this first to a finite exterior projection of the joint law and its product marginals, then exhaust all exterior edges through (IP7)'s finite-measure argument. An infinite IIC arm event is not passed by weak convergence. The IIC's forced infinite connection is fully compatible with the local/exterior count comparison.

## 9. An additional quantitative near-source response of the full exterior

The same proof also gives the quantitative version of the other endpoint response. This is a corollary of the audited mixture, recorded here without changing the author's frozen manuscript. Keep one arbitrary far endpoint array y outside Λ_N, and take x,x' in (Λ_n)^t. Then, under the geometry of PM20 with sufficiently large fixed separation constants,

\[
 \|\mathcal L_{P_{x,y}}(O_N)-\mathcal L_{P_{x',y}}(O_N)\|_{\rm TV}
 \le2e(n,m,M,N)+C_s n/m.
 \tag{IP8}
\]

Indeed both mixtures have the same outer branch laws P_{u,y} and the same intermediate sets, which depend on y and the chosen scales only. In each normalized weight the factor 1/G(x_i,y_i) cancels. On the regular intermediate annulus, G(x_i,u_i)/G(x_i',u_i)=1+O(n/p_i), uniformly. Applying the same estimate to the normalizing annular sum gives
\(\|\delta(\cdot,x,y)-\delta(\cdot,x',y)\|_{\rm TV}\le C_s n/m\).
Project PM20 onto the exterior for both original laws and use convexity. This proves (IP8) for the full exterior sigma-algebra with every integer count retained.

With m=N^{1/12}, M=N^{1/4}, and n≤N^{1/600}, (IP8) is at most C_s/√log N. It is a local near-source displacement estimate on the original independent-color law. It gives no bound for accumulating N/n such moves across the whole Gaussian source cloud, and no passage through a surplus-selection normalizer is implied.

## 10. Scope of the completed review

No further change is requested after the one labeled-allocation sentence correction. This review independently confirms its mathematical content. The author has already recorded the inconsistent good-event complement and crossed H/F labels in Panis, the conditioned-FK equality and radius issue in its outer-cut display, and the relevant gradient-prefactor issue in ADC. The proof uses the corrected finite identities and fresh original-current bounds instead of these printed forms.

The genuinely new geometric input is the arbitrary-source folded-path identity applied to a source-free inner witness and to a properly normalized outer witness. Its errors are polynomial. The remaining C_s/√log N cost comes from the second moment of a K≈log N occupation average. That rate alone is not absolutely integrable in logarithmic scale. Neither the source-position covariance of RP20 nor the pure-power amplitude primitive has been bounded by this review.

No mathematical program, simulation, finite-count cutoff or numerical source experiment was used. Only text, finite identities, analytic inequalities and source-byte checks were needed. Exact primary URL versions and read ranges, the author freeze history, the final decision, and the optional exterior-response corollary are retained in the accompanying source ledger.

## 11. Separate complete audit of the normalization interface

At the parent's request this section additionally audits the complete frozen `batch16-amplitude-mixing-normalization-interface.md`, SHA256 `b3979bcdae51781b08c96b466cf247b400ceff0b794302a495c93ee61ad40d78`, 10,856 bytes / 171 lines, Git blob `3e9b71f5c6c75e0b6823219a5e987f4b24328a5b`. **Pass.** Every line and NI1–NI16 was read and reconstructed. The PM review in sections 1–10 is unchanged by this addition. The existing finite-deletion and original conditional-IIC identities were already checked in the interaction branch's full RD/NH review, with their positivity conditions retained.

### 11.1 Original finite deletion and all denominator costs

For a deterministic finite set B of deleted edges, zero-count restriction gives

\[
 \mu^{xy}(D_B)=\frac{Z^B_{\{x\}\triangle\{y\}}}{Z_{\{x\}\triangle\{y\}}}
 =\frac{Z^B_0}{Z_0}\frac{G^B(x,y)}{G(x,y)}
 =d_B\frac{G^B(x,y)}{G(x,y)}.
 \tag{IP9}
\]

All vertices remain; the original source pair is retained. The fixed local zero-count event passes under the local current limit. With its entire support and x in the allowed inner window, PM29 therefore gives an error C/[d_B√log N] in the finite-deletion ratio. GKS and the local IIC limit put both that ratio and a_B(x) in [0,1], so the truncation at one is legitimate even when a_B=0.

The exact spin expression for d_B is the partition ratio Z_0^B/Z_0, equal to the expectation of exp(-β_cΣ_{e∈B}σ_e) in the original state. Its pointwise lower bound is e^{-β_c|B|}. The resulting exponential edge-count cost and the support-radius constraint are distinct and both remain in NI3–NI5. For |B_N|≤(1/2-ε)β_c^{-1}log log N, the stated (log N)^{-ε} follows by exponent arithmetic. It is a rate for an actual fixed deterministic deletion or an explicitly constrained deterministic family, without an implicit lower bound on its IIC survival amplitude.

### 11.2 Actual averaged histories and a single conditioned history

Disintegrating the two equal-marginal joint measures over the countable local count record gives NI6 exactly: one half of the signed total-variation norm is the average of the conditional exterior TV norms. Applying the measurable map H=h(L_n) preserves the bound. The first-exit backbone example is covered only because its inspected-edge record is local; its crossing edges are included by increasing the inner radius. This does not identify the immediate full continuation with the much more distant exterior O_N, and does not erase an arbitrary old set.

For D_B with p=P(D_B) in (0,1), write ν_D,ν_{D^c} and ν for its two conditional exterior laws and the unconditional exterior law. The exact identities are

\[
 \nu=p\nu_D+(1-p)\nu_{D^c},\qquad
 \nu_{D^c}-\nu=-\frac p{1-p}(\nu_D-\nu).
 \tag{IP10}
\]

Their averaged conditional variation is thus 2p||ν_D-ν||_TV. This verifies the factor two in NI8. When p=1 the difference is zero; p=0 does not define a conditional probability. Substituting p=d_Ba_B(x) gives NI9 with its exact positivity condition a_B(x)>0 and its retained denominator. It is mathematically different from the native average in NI7, where no reciprocal rare-history mass appears.

### 11.3 Bounded source insertion and the nearest-neighbor ratio

For an edge e={x,x+e_j}, removing one count in the finite current sum gives

\[
 E_{\mu^{xy}}(n_e/\beta_c)
 =\frac{Z_{\{x\}\triangle\{y\}\triangle\{x\}\triangle\{x+e_j\}}}
        {Z_{\{x\}\triangle\{y\}}}
 =\frac{G(x+e_j,y)}{G(x,y)}.
 \tag{IP11}
\]

The n_e=0 term vanishes and every target current has one preimage after a count is inserted, so there is no missing factorial or coupling factor. Given its parity and the other counts, the edge count has weights β_c^k/k! in the indicated parity class. Its conditional mean divided by β_c is t or t^{-1}, with t=tanh β_c. Hence the right side of (IP11) equals the expectation of the bounded local parity function h_e. Pass this bounded identity through finite-volume local convergence together with the spin correlation ratio. This is a valid passage without a new uniform-integrability claim for n_e.

The original local IIC limit is covariant under lattice translations and invariant under symmetries fixing its root: both facts follow by applying the symmetry to a far-endpoint sequence and using the endpoint-independent local limit. Thus E_{µ^{x∞}}h_e is one positive constant r_* for all roots and adjacent orientations. The reciprocal ratio, rooted at x+e_j and using the opposite adjacent direction, converges to the same constant. Since the two finite ratios have product one, r_*²=1 and positivity gives r_*=1.

For equal-mass probabilities, a bounded real test has expectation difference at most its oscillation times TV. Here osc(h_e)=t^{-1}-t. Apply PM29 after translation with a fixed inner radius and an outer radius comparable to ||y-x||∞. This proves NI11 with that exact oscillation and the stated uniform directional scope. On a path staying at distance at least N from y, each ratio is within O(1/√log N) of one. For N sufficiently large this is less than one half, so the logarithm of each ratio has the same bound up to a fixed factor. Summing the path increments gives NI12. An O(N)-step path would incur O(N/√log N); no bounded scale increment follows.

### 11.4 Fixed power, contact terms, and the necessary primitive

The necessary condition in NI13 also passes. For the original proposed normalization, the exact lattice identity is

\[
 \Phi_a(f(\lambda\,\cdot))
 =\lambda^{\Delta-3}\Phi_{\lambda a}(f).
 \tag{IP12}
\]

Full-sequence convergence and the required moment convergence give this dilation covariance to the limiting covariance distribution. The target also requires translation invariance. Its off-diagonal covariance is the prescribed |u-v|^{-2Δ}. Since 2Δ<3, this is locally integrable. Any other translation-invariant extension differs by a finite linear combination of derivatives of a delta distribution in the difference variable. Such terms have homogeneity 3+k, k≥0, and cannot have the required degree 2Δ<3. Thus the homogeneous extension is unique; an unseen contact variance is not being dropped.

For a fixed nonzero nonnegative Gaussian Schwartz probe, the specified covariance integral is finite and strictly positive. With a=1/R the exact lattice second moment is c²R^{-(6-2Δ)}V_f(R). Its required limit is the above covariance integral. This gives the constant c^{-2} and the exponent in NI13 without a continuum replacement of the lattice variance.

Gaussian summability gives absolute convergence of V_f(R) and its scale derivative on compact positive R intervals. Since V_f(R)>0, the logarithm is differentiable and the fundamental theorem of calculus gives NI15 exactly. Fixed-power normalization of this one probe requires a finite real limit of that signed primitive. Absolute integrability is sufficient but is not logically necessary; a separately proved cancellation can also suffice. NI16 is its exact telescoping counterpart on dyadic radii.

The three limitations in the interface are correctly separated. PM compares widely separated windows under fixed-source current laws. The normalization derivative concerns comparable-scale source changes under its own weighted spin law. There is no established density bound identifying it with the bounded local/exterior test in PM. In addition, 1/√log N is itself nonintegrable in dN/N, even if such an identification were supplied. No sign or cancellation has been inferred from an absolute TV bound.

The interface therefore records useful quantitative finite-deletion and sampled-history results, together with a valid bounded source-ratio test, while leaving the original pure-power primitive and all field-limit obligations open. Its conclusions are compatible with the separate selected-vacuum theorem SV: that theorem has a summable D_N-weighted error but retains its total/source base, while PM and NI describe original independent current laws and fixed local conditioning. No identity equating these different probability laws is asserted.
