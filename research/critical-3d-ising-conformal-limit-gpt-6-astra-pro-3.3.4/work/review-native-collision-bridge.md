# Independent review of the native reserve collision bridge

Date: 2026-10-08 UTC. Batch 12. Reviewer: even12, not the author of the reviewed manuscript. **Verdict: PASS for NB1–NB33 with their stated source and conditional-probability boundaries.** No correction to the author's mathematical statements is required. The original fixed-power, full-mesh non-Gaussian conformal-limit problem remains open.

## 1. Exact manuscript binding and review scope

I read the complete [native-collision-bridge.md](native-collision-bridge.md), including its source and limitation sections, and independently recomputed the finite reserve argument, distance consequences, padding estimates, geometric construction, conditional law, and rarity estimate. The reviewed bytes are:

| Item | Identity |
| --- | --- |
| Bytes | 31159 |
| SHA-256 | `0c4a550d0f92fa537a6ad7e04942295789bb2abd6bb4c36c6a95e6fec7b73bc1` |
| Git blob | `7720226af97e672ba392740ca3f9dae32d933d9b` |
| Mathematical range | NB1–NB33, including NB9a and the unnumbered consequences in §§2, 3, 6, 7 |

The manuscript is an uncommitted new unit file at review time. The identities above bind this review to its exact contents; the historical sources below are separately bound to the fixed repository checkpoint. The author and reviewer have different research assignments. I did not edit the reviewed manuscript or infer validity from another unit's status.

The main affirmative conclusion is the genuine original-law lower interface
\[
\delta_H\ge E\operatorname{Cap}_{\rm res}(B),
\qquad
\operatorname{Cap}_{\rm res}(B)\ge q^{d_{\rm res}(B)}.
\tag{NR1}
\]
The complementary conclusion is conditional: susceptibility-order occupied branch mass does not imply useful reserve capacity uniformly over legal parity fibers. The construction is at the original critical coupling with full Gaussian endpoint weights in genuine finite free cubic boxes. Its explicitly small original probability is indispensable to its interpretation.

## 2. Actual source reading and retained inputs

For the original finite current setup I read §6 of the own-unit [ghost-critical-geometry.md](ghost-critical-geometry.md), including GG33–GG37, and the opening fixed-scale limit paragraph in §7. This is a scoped reread of the already retained switching and parity representation, not a claim to have reconstructed every earlier ghost theorem.

For the one non-elementary scale input in the conditional construction, I read §6 of unit 3.3.2's [review-collision-conditioned-branch-mass.md](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-collision-conditioned-branch-mass.md). It explicitly retains the non-strict all-real bound \(\chi_N\ge cN^{4/3}\), via its already adopted lower response/MMS comparison and infrared shell estimate. I checked the displayed reduction to that exponent. I did not reopen or independently audit the entire earlier source chain, CPB's conditional occupation theorem, WB's exploration theorem, or the defect transport and screen chains. None of those additional conclusions is needed for NR1 or the screening construction.

The complete local caches for these two scoped reads were independently checked against the remote tree at commit `c371505fb782c56d8dc9994101c4b30b297c3179`, tree `ec0e714d875241d8fac8bef13039330dafee4fa8`:

| Source | Bytes | Git blob | SHA-256 |
| --- | ---: | --- | --- |
| Own ghost-critical-geometry.md | 23288 | `9e5ec48820dd6140f3dfc435b22e4e8b6488d24b` | `77db68338157ccaba7ca9d1c090b46b0799e76b59814fa1873ee804209ce0305` |
| 3.3.2 review-collision-conditioned-branch-mass.md | 33311 | `1e97d83fd34dc0e193576ed41214d02aa00edcd5` | `e755b6787a5449dcf2caddcd00dfe78d7a3163ef6d30595be071e82c4928df20` |

For the new elementary critical-coupling comparison I freshly opened Beffara–Duminil-Copin's author-hosted [The self-dual point of the two-dimensional random-cluster model is critical for q ≥ 1](https://www.ihes.fr/~duminil/publi/FK_critical_point.pdf), reading Theorem 1 and the q = 2 discussion on its opening two pages. The PDF text extraction renders some weak inequalities as strict inequalities, but q = 2 lies in either displayed range. This was a theorem-statement check, not a rereading of the full planar proof. The independently retrieved text is cached in the batch scratch record `even12_native_bridge_primary_readback.json`. The proof of the three-dimensional padding estimate below uses only that critical value, the Ising/FK conversion, and ferromagnetic coupling monotonicity. It imports no two-dimensional crossing estimate.

## 3. Original law, physical marks, and unused reserve: NB1–NB4

The normalization in NB1 is correct:
\[
\sum_{a,b}w_aw_bG_H(a,b)=V_H>0.
\]
Summing the retained four-point switching identity against four endpoint weights cancels exactly the two pair normalizers and gives NB2. The law is that of two original sourced currents. There is no sourced-plus-vacuum component substitution. A pair with coinciding endpoints has empty source boundary but keeps both physical marks; the connection statements use reflexive connectivity. This is required, for example, for the diagonal contribution to the fourth cumulant. With a distinct two-point source, the two odd vertices belong to the same current component by the parity handshake constraint.

At a fixed complete current parity vector, the product current weight factorizes over edges. Summing the allowed even edge counts gives \(\cosh k_e\); summing the odd counts gives \(\sinh k_e\). Conditional on two even parities, both edge counts are zero with probability \(\cosh(k_e)^{-2}\). Thus the remaining union-support probability is
\[
1-\operatorname{sech}^2 k_e=\tanh^2 k_e=p_e.
\]
It is an independent edge family after the complete parity field is fixed. On odd-forced edges the auxiliary Bernoulli variable is irrelevant. The split in NB4 satisfies
\[
(1-p_e/2)\left(1-\frac{p_e}{2-p_e}\right)=1-p_e,
\]
and can be sampled independently on the fixed full edge universe. Conditional on marks, parities, and the entire first layer, the second layer remains independent. In particular any certificate distribution measurable from that data is independent of every reserve indicator used in its first and second moments.

Keeping every unmarked base component is mathematically consequential. A known open edge costs no additional reserve probability. The manuscript does not delete unmarked components when computing a lower connection bound, nor condition the reserve on the final component.

## 4. Certificate energy and contracted distance: NB5–NB16

For a fixed base, a minimal certificate becomes a simple edge path in the graph obtained by contracting every base component. Loops cannot be minimal and cycles can be deleted; parallel edges must be retained because they are distinct unobserved Bernoulli trials. Empty and nonexistent certificate families are treated correctly.

For the author's normalized indicator sum, independence gives
\[
E\frac{\mathbf1_{\{C\subseteq\mathcal B_1\}}}{\pi(C)}=1,
\quad
E\left[
\frac{\mathbf1_{\{C\subseteq\mathcal B_1\}}}{\pi(C)}
\frac{\mathbf1_{\{D\subseteq\mathcal B_1\}}}{\pi(D)}
\right]
=\prod_{e\in C\cap D}q_e^{-1}.
\tag{NR2}
\]
The overlap factor has the displayed sign and power. The ordinary nonnegative second-moment inequality therefore proves NB7. The Gram kernel is positive semidefinite, the finite simplex is compact, and every energy is at least one. These facts justify existence and the interval \([0,1]\) for NB8 without a measurable-selection issue. Pruning a redundant certificate only removes factors \(q_e^{-1}\ge1\) from intersections, so restricting the optimization to minimal certificates loses no possible lower bound.

Taking original expectations proves NB9. Applying Cauchy–Schwarz to \(\mathbf1_A\sqrt{\mathcal I_B}\) and \(\mathbf1_A/\sqrt{\mathcal I_B}\) proves NB9a with the actual original probability of \(A\), rather than a conditional or augmented-law probability. The formula is only asserted where certificate distributions exist.

For NB10, diagonal terms are at most \(q^{-L}\) and distinct-certificate terms are at most \(q^{-r}\), since \(0<q<1\). If a common required set has s edges, every intersection contains it, giving energy at least \(q^{-s}\). Neither the number of witnesses nor their average length can remove this common bottleneck. The disjoint-certificate expression stated after NB10 is the correct second-moment value; the separate independent-event expression can indeed be stronger.

A minimum zero/one-cost ambient path is a path in the complete contracted graph. A point mass on its certificate has energy \(q^{-d_{\rm res}}\), proving NB12 and NR1. All unmarked components participate in this distance. On \(\{d_{\rm res}\le r\}\), \(q^{d_{\rm res}}\ge q^r\), which gives NB13. Substituting the real threshold in NB14 gives exactly \(\delta_H^\varepsilon\); integer rounding cannot reverse this implication. NB15 is direct Markov on the nonnegative capacity.

For each fixed real N, the full Gaussian source is summable. Expanding a fixed magnetic moment produces an absolutely summable series whose spin correlations are bounded in absolute value by one. Finite-volume local convergence and dominated convergence give the moment limit, and the variance has a positive limit. Hence \(\delta_H\to\delta_N\) and NB16 follows by limsup from NB9. This requires no convergence of the exposed base itself and no uniform interchange of outer-box size with N. The manuscript keeps these limits in the correct order.

## 5. The conditional padding really is subcritical: NB17–NB18

Removing the edges between horizontal planes decreases finite ferromagnetic magnetization in a nonnegative field. Taking volume and then positive-field limits gives \(\beta_c(\mathbb Z^3)\le\beta_c(\mathbb Z^2)\). The primary q = 2 critical value and \(p_{\rm FK}=1-e^{-2\beta}\) give \(\beta_c(\mathbb Z^2)=\tfrac12\log(1+\sqrt2)\). Consequently
\[
5\tanh^2\beta_c(\mathbb Z^3)
\le5(\sqrt2-1)^2
=15-10\sqrt2<1.
\]
The last inequality is exact because \(\sqrt2>7/5\). This applies to the conditional double-even padding, and then also to its first half-layer. It does not stochastically dominate the full critical current support by subcritical independent percolation: the parity-forced edges have been left arbitrary until the special fiber is specified.

## 6. Screening, mass exploration, and branches: NB19–NB21

For NB19, take an occupied connection and stop the segment after its last visit to \(S_1\) and before its first subsequent visit to \(S_2\). Every edge of this segment is a padding edge: a forced edge has both endpoints in one seed set, which is impossible on this chosen interior segment. Loop erasure leaves a self-avoiding padding path with at least the ambient seed distance D edges. Summing over m starting vertices and the bound \(6\cdot5^{j-1}\) on length-j self-avoiding paths gives precisely
\[
m\sum_{j\ge D}6\cdot5^{j-1}p^j
=\frac{6m}{5(1-5p)}(5p)^D.
\tag{NR3}
\]
The same calculation with \(2m\) starts proves the stated arm bound. The absence of other forced components is essential to this upper bound and is explicitly imposed only in this section's special configuration.

For NB20, every forced edge has both endpoints among the 2m initially discovered seed vertices. The complete union meeting the seeds is therefore exactly the union of their independent-padding clusters. A root has at most six fresh edge trials and every later discovered vertex at most five. Fresh edges can be exposed in a deterministic order, with unused independent trials added to reach those upper degrees. Cycles, previously discovered vertices, and shared seed clusters reduce the number of new discoveries. This gives a valid domination by the stated forest; it does not assume that actual lattice seed clusters are mutually independent.

The exponential-moment recursion is also correct. For h close enough above one,
\[
s=\frac{h}{(1-p+ph)^5}>1,
\quad
s(1-p+ph)^5=h.
\]
The root-only truncated progeny has moment s, at most h. Recursion and induction keep every finite-generation nonroot moment at most h; monotone convergence gives the infinite-generation bound. The special six-offspring root then has moment at most \(s(1-p+ph)^6\). Exponential Markov applied to 2m independent dominating roots gives NB20 with constants depending only on the fixed p. No volume-dependent tail constant enters.

For NB21, each internal path vertex already has two distinct forced incident edges. Choosing one nonpath incident edge at each of at least \((m-2)/2\) vertices of a common lattice color produces distinct edges, because every lattice edge has only one endpoint of that color. Those edges are even in both prescribed currents. Chords between two vertices of the same path are allowed: although both endpoints are already in the component, opening the chord still raises the selected vertex's occupied degree to at least three. The first-layer trials are independent Bernoulli(\(p_0\)). If their number is k, then
\[
k\ge(m-2)/2,\quad
\frac{p_0(m-2)}4\le\frac{kp_0}2,
\]
so the lower-tail estimate \(P(X<EX/2)\le e^{-EX/8}\) gives the displayed \(e^{-p_0(m-2)/16}\). The two paths are handled by a union bound; no independence between the two branch counts is required. All chosen vertices are interior to H in the later construction.

## 7. Susceptibility sizing and legal path parities: NB22–NB30

The retained non-strict source estimate is used only through
\[
cN^{4/3}\le\chi_N\le CN^2.
\]
With \(x=\chi_N^{1/3}\), the chosen odd integer satisfies \(x+1\le\ell_N<x+3\). Thus \(\ell_N^3\asymp\chi_N\). The upper estimate gives \(\ell_N/n=O(N^{-1/3})\to0\), and the lower estimate gives \(\chi_N/n\ge cN^{1/3}\to\infty\). This justifies both fitting the cubes within the displayed geometry and neglecting the tails relative to their cube masses. It uses no exact susceptibility exponent, no slowly varying correction assumption, and no replacement of the infinite critical susceptibility by a finite-box one.

The odd-sided Hamiltonian construction is valid. On one horizontal layer, traverse successive rows in opposite first-coordinate directions. Because the side length is odd, this layer path goes from its lower two-dimensional corner to its upper corner. At the next height reverse the previous layer's traversal, so the layers join along one vertical edge. The final layer has the original orientation because the number of layers is odd, giving the upper three-dimensional corner. All vertices are used once.

The negative tail adds n new vertices and the positive tail adds \(n-\ell_N+1\). The attachment vertices have already been counted in the cube. Therefore
\[
|S_i|=\ell_N^3+n+(n-\ell_N+1)
=\ell_N^3+2n-\ell_N+1.
\tag{NR4}
\]
Each tail lies outside the cube except at its attachment, and the two tails are in disjoint first-coordinate intervals. The two complete paths occupy disjoint second-coordinate slabs separated by \(2n-\ell_N+1\ge n\). Every mark has the stated macroscopic limit. Their divided coordinates, as well as those of all path vertices, stay in a fixed bounded region, giving the positive uniform Gaussian weight bound. The larger true free box contains all lateral edges used in the branch proof.

The parity event is legal for the original experiment. A simple path has odd boundary exactly at its two endpoints; setting every other parity to zero gives no extra source. The specified pattern has positive current weight because all finitely many couplings are positive. The two endpoint correlations and Gaussian weights are positive, so the ordered pair event also has positive original probability. No finite multiplicity cutoff or endpoint-profile substitution appears.

Conditional on this event, there are exactly two forced paths and all other edges have the independent padding in NB3. NB19 then gives NB28 uniformly over larger containing boxes. The first-layer forest upper bound and the path branch lower bound give NB30 because \(m_N\asymp\chi_N\), \(w_N\le1\), and \(w_N\ge c_w\) on the two forced paths. The error terms \(e^{-cm_N}\) can be combined into \(Ce^{-c'\chi_N}\). The two root components need not be assumed distinct for NB30; that distinction follows later from the capacity conclusion. Passing to the full support preserves the branch lower bound and uses the forest estimate at p for the upper mass bound.

## 8. Capacity is small on that fiber, including contracted geometry: NB31–NB32

NB7 holds separately on every fixed parity fiber. Its conditional expectation and NB28 give
\[
E[\operatorname{Cap}_{\rm res}(B)\mid\mathcal F_{N,H}]
\le C\chi_N\rho^n.
\tag{NR5}
\]
Markov at \(\varepsilon_N=(\chi_N\rho^n)^{1/2}\), combined with NB30, proves NB32. A connected base has capacity one, so the low-capacity event forces the two root components to be distinct for large N. The logarithmic padding-arm screen is also valid: \(\chi_N\le CN^2\) and \(A>3/|\log\rho_0|\) make its union-bound error tend to zero.

A direct recomputation makes clear that retaining every unmarked base component does not weaken this particular calibration. Combining the pointwise distance bound with NR5 gives, for r at least zero,
\[
P\{d_{\rm res}(B)\le r\mid\mathcal F_{N,H}\}
\le C\chi_N\rho^n q^{-r}.
\tag{NR6}
\]
For any fixed \(a\in(0,|\log\rho|/|\log q|)\), the choice \(r=an\) gives
\[
P\{d_{\rm res}(B)\le an\mid\mathcal F_{N,H}\}
\le C\chi_N
e^{-(|\log\rho|-a|\log q|)n}\longrightarrow0.
\tag{NR7}
\]
This is a direct consequence of the manuscript's NB12 and NB28, not an extra typical-parity hypothesis. Even the complete contracted distance can grow linearly on these rare fibers while the specified mass and branch properties hold. This strengthens the interpretation of the calibration but changes no unconditioned conclusion.

## 9. Original rarity is explicit: NB33

The sourced parity weight is proportional to \(t^{|\zeta|}\), with \(t=\tanh\beta_c\). A plaquette toggle has zero parity boundary. When the selected plaquettes are edge-disjoint and avoid the specified path edges, toggling a subset gives distinct valid patterns and adds four edges per chosen plaquette. The sum of their relative weights is exactly \((1+t^4)^J\). Restricting the parity normalizer to this family gives an upper probability bound \((1+t^4)^{-J}\) for the specified path parity.

The two currents are independent conditional on the ordered endpoint pairs, so their probability factors and yields exponent 2J. The ordered pair probability is at most one, proving NB33 under the actual original law. Sharing vertices between plaquettes would not alter the parity argument, but vertex-disjoint choices are available in the proposed subbox. For example, take spaced horizontal plaquettes in a positive-volume part of the region with first coordinate between 2n and 3n and stack them at distinct integer heights. This gives \(J\ge cn^3\), lies entirely away from the two paths, and stays in every stated containing H.

Hence the positive-probability fibers used for calibration have original probability at most \(e^{-c_\beta N^3}\). The expectation over them cannot be used as a positive-probability witness in NB9 or NB9a. Conditioning on this rare event also cannot replace conditioning on the collision event in the peer CPB theorem. The manuscript states both restrictions explicitly and correctly.

## 10. Adoption map and unresolved input

| Manuscript claims | Review result |
| --- | --- |
| NB1–NB4 | Pass. Original two-source normalization, repeated physical marks, exact parity support, independent reserve. |
| NB5–NB10, NB9a | Pass. Base-measurable overlapping certificates, intersection energy, finite capacity, original-law expectation. |
| NB11–NB16 | Pass. Complete contraction, distance/probability implications, fixed-N outer-volume order. |
| NB17–NB18 | Pass. Exact coarse planar critical comparison only; conditional padding parameter is strictly below the cubic self-avoiding-path threshold. |
| NB19–NB21 | Pass. Two-seed screening, exploration forest, independent lateral branch trials. Additional forced components are correctly excluded only for this calibration. |
| NB22–NB27 | Pass with the explicitly retained non-strict critical susceptibility input. Real-scale rounding, exact vertex count, endpoint separation, and full Gaussian profile are correct. |
| NB28–NB32 | Pass. Conditional small collision/capacity alongside susceptibility-order occupied branch mass; no typical-fiber assertion. |
| NB33 and §7 | Pass. Legal plaquette toggles prove the required original-probability rarity and preserve the scope boundary. |

No numerical test is needed for these analytic claims, and I did not add one. The finite identities and exact inequalities above resolve the concrete verification risks. The manuscript can be adopted as an original-law lower-bound interface and an explicitly conditional geometric obstruction.

What is still missing is an event of probability bounded below under the actual original endpoint and parity law, together with uniformly bounded reserve intersection energy, or another argument that forces a nonzero four-point amplitude. Susceptibility-order branch statistics alone do not supply that event. This review does not adopt any positive Binder limit, fixed pure-power normalization, full-sequence uniqueness, stress-tensor existence, or complete conformal covariance claim.
