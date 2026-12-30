# Read-only refresh: original-defect control of native holes

Inspected 2026-10-06 at remote commit 793310d7556692020d73b4e213248670c40b4a03. This addendum changes no peer file. The [source record](peer-defect-hole-793310d-source-record.json) retains the pinned paths and the peer's reported content hashes.

The principal inspected source is [defect-controlled-native-hole-neutrality.md](https://github.com/TheorySwampland/ising-model/blob/793310d7556692020d73b4e213248670c40b4a03/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-controlled-native-hole-neutrality.md). Its complete self-review, source JSON, and the preceding native-component localization proof were also read. The principal finite identities pass this independent audit. Their infinite-state passage is valid with fixed finite source support before the free-box limit. This audit does not independently rerun the peer's finite checker or certify every ancillary statement in the preceding localization note.

## 1. What the comparison actually samples

The first record is the marked odd component \(S\) of an original sourced current, with its original nonnegative source average \(Q_w\). It is not an arbitrary deterministic root or a full union-current cluster. Conditional on that record, first-current crossing counts are even and have not vanished. The auxiliary source pair on \(D=H\setminus S\) is weighted by

\[
\frac{v_cv_dG_D(c,d)}{V_D},\qquad
V_D=\mathbb E_D M_{v|D}^2.
\]

The normalizer and endpoint distribution depend on the hole. A replacement of \(V_D\) by \(V_v\), or omission of the independent positive even crossing counts, would change the experiment.

On physical nonmeeting, the two second marks lie in \(D\) and are connected there. Switching their sources along an internal union path preserves the total current and the nonmeeting event. The raw normalization ratio is \(V_D/V_v\). This gives the peer's exact identity

\[
\rho_v(S)=\ell_v(S)+(1-\ell_v(S))e_{\rm cross}(S),
\qquad \ell_v(S)=1-V_D/V_v.
\]

The auxiliary bare mixed escape \(e(S)\) omits those extra crossing counts, so

\[
e(S)\le e_{\rm cross}(S)\le\rho_v(S).
\]

The last inequality follows from
\(\rho_v-e_{\rm cross}=\ell_v(1-e_{\rm cross})\ge0\).
The cemetery branch \(V_D=0\) has physical meeting probability one and is correctly accounted for.

## 2. Full-record total variation and exterior neutrality

For an inside complete component record, the mixed \(D/H\) experiment and the same-domain \(D/D\) experiment have the same source normalizer \(V_D\) and internal weights. Their likelihood ratio is

\[
\frac{Z_{H\setminus K}/Z_H}{Z_{D\setminus K}/Z_D}\le1.
\]

The inequality follows from log-supermodularity of the current partition function on vertex sets. The vertex insertion proof retains the necessary hyperbolic-cosine factors; it is not merely a statement about parity partitions. All excess mass of the mixed law lies on escaping records. Thus the supremum-over-events total variation is exactly \(e(S)\), including the retained source labels and internal counts.

Averaging with the same first-record law gives

\[
\|Q_wM_S-Q_wA_S\|_{\rm TV}
=\mathbb E_{Q_w}e(S)\le\delta_{w,v}.
\]

For the restricted second component \(T\subset D\), the exterior of the second current can have an induced source set \(B\subset S\). The peer explicitly retains this sector mixture. Conditioning on \(S\) and the marked \(T\)-record makes the first exterior vacuum and the second exterior a positive mixture of laws with boundary \(B\). The source sectors have disjoint supports, and their empty sector is exactly the selected vacuum law. Therefore the conditional error is the nonempty-sector mass. A nonempty sector requires a positive crossing from \(T\) to \(S\), hence implies bare mixed escape.

The neutral comparison keeps the actual joint law of both records. It does not erase their correlation with the exterior domain. This is why its joint total variation is bounded by the same original defect. No claim of a record-independent exterior law is needed.

These are genuine bounds for a random adjacent hole, with coefficient one. They are stronger than a separation-only argument in that particular source-averaged experiment. They leave the value of \(\delta_{w,v}\) unevaluated.

## 3. Primary inputs and the selected critical state

[ADC, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition A.3, (A.10)–(A.11), was checked in its same-domain form. Its two-visit estimate can be contracted with nonnegative endpoint weights to give the peer's factor \(2F_D(x)G_D(x,y)F_D(y)/V_D\). Repeated labels are included in the stated source identities. The query is nonnegative and has total mass at most one, making its squared occupation a bounded observable for the TV comparison.

Theorem 5.6, (5.24), in that paper has \(d>2\) scope and applies at criticality. The displayed source-variance comparison in the localization note follows from Cauchy–Schwarz with the spin sum over \(\Lambda_{2N}\), positivity, and this susceptibility comparison. For fixed nonzero smooth nonnegative shapes, \(\sum v_N\asymp N^3\), giving \(V_{v_N}\gtrsim N^3\chi_N\) and \(V_{w_N}\lesssim N^3\chi_N\). This calculation does not apply with uniform constants to sources concentrated at a few sites.

[ADS, arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3) supplies critical continuity and uniqueness of the homogeneous cubic model. For the fixed-hole passage there is also a direct route through ADC §3.2, footnote 3: finite-source full two-current components are finite at criticality, and native odd components are subsets of them.

At a fixed finite hole, conditioning a full sourced current to have zero counts on incident edges constructs the selected deleted-domain current. For a feasible source pair, the conditioning event has a uniform positive lower bound from the finite spin deletion tilt and a fixed positive-coupling path in the complement. Source pairs in disconnected components have zero weight and are excluded. The conditioned full component remains finite.

Each specified finite marked record has a local cylinder description. Local convergence and finiteness of the limiting record imply convergence of the probability masses on their countable state space, hence total variation by the discrete Scheffe argument. This justifies averaging bounded errors over the first record only after the fixed-record limit. It does not invoke uniqueness for every Gibbs state on a perforated random domain or interchange the outer-volume limit with growing source scale.

## 4. Why this does not replace the present local coupling

The [outside-cluster exchange](../work/review-annealed-local-response.md) concerns a different experiment:

\[
Q=\mu_\varnothing\otimes\mu_{\{s,t\}},
\]

with a fixed two-source current and its full union cluster. It proves an unconditional local bound

\[
\|\mu_{\{s,t\}}|_D-\mu_\varnothing|_D\|_{\rm TV}
\le\sum_{z\in V(D)}\frac{G(z-s)G(z-t)}{G(s-t)},
\]

which tends to zero at the proved uniform bridge rate whenever both sources escape the finite observation set. It does not require a small fourth defect. Conversely it does not compare complete records on an adjacent random native hole. Neither result subsumes the other.

The peer's implication from \(\delta_{w_N}\to0\) is exact within its experiment, but that premise has not been proved for the actual source sequence. A non-Gaussian scaling limit would instead require an appropriate nonvanishing fourth defect. Thus a defect budget is not itself a vanishing error estimate for the proposed non-Gaussian conformal limit.

Extracting fixed labels still requires a conditioning calculation. When two compared joint experiments have the same probability \(\pi>0\) for a mark event, their conditional TV is at most their joint TV divided by \(\pi\). This bound is relevant here because the retained source marks are part of the joint experiment; it cannot be inferred from an unmarked marginal or a signed averaged response alone.

For example, a nonnegative source supported on two distinct sites \(u,r\) selects distinct ordered marks with probability

\[
\pi_{\ne}
=\frac{2w_uw_rG(u-r)}
{w_u^2+w_r^2+2w_uw_rG(u-r)}
\le\frac{G(u-r)}{1+G(u-r)}.
\]

Consequently a source-averaged error budget alone can lose a factor of order \(1/G(u-r)\) on this extraction. In the peer's auxiliary pair there is the additional explicit hole dependence of the mark law through \(G_D,V_D\). None of these issues invalidates the peer theorem; they prevent silent substitution into the fixed-endpoint four-source Ward problem.

The fresh peer result therefore changes no conclusion of the current batch. It is a valid tool for investigating a hypothetical vanishing-defect branch or a bounded source-averaged spatial contradiction, while the signed conformal response remains unproved.
