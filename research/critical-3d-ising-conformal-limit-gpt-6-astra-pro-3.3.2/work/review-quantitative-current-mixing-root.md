# Independent reconstruction of quantitative current mixing

Research date: 2026-10-06 UTC. Reviewer: root, independent unit 3.3.2. Root read the complete 413-line first freeze of batch16-amplitude-quantitative-current-mixing.md and checked the subsequent single-sentence correction distinguishing labeled-allocation weights from integer-count weights. Reviewed final author manuscript: 30,797 bytes; SHA256 16f5264942b8601483867e43b642baf0a625faf605345ffb7b29898eda179c6b; Git blob 8d0be7f535acafa29eb83295af7add58c5e5c9f1. The first freeze had SHA256 a8453968d0796684be94d1fdd4e6e25d18c70a5eb155514f98dce96aa90bc92a. This audit concerns the stated critical theorem, not an extension to a varying inverse temperature.

## 1. Verdict and exact gain

The new theorem passes independent reconstruction. For a fixed number of original current colors, with one source of each sourced color in \(\Lambda_n\) and its partner outside \(\Lambda_N\), it gives full joint total variation between the local and entire exterior count record and the product of their actual marginals. It also gives uniform local total variation under arbitrary changes of the far endpoints. Both errors are \(C_s/\sqrt{\log N}\) for \(n\le N^{1/600}\), on a sufficiently large tail. The same local comparison and joint-mixing estimate pass to the original product IIC law.

The argument is specific to the prescribed critical, homogeneous, free nearest-neighbor Ising model in three dimensions. It preserves the actual two-point partition in each color. The number of colors is fixed, and there is at most one geometrically separated source pair in each sourced color. All integer counts are observed, including the whole exterior sigma-algebra; this is stronger than a bound only on products of one local and one exterior event.

The rate is not integrable in logarithmic scale. It supplies neither the fixed pure-power spin-field normalization nor an estimate of the actual signed source-position primitive. A local IIC limit, even with this new quantitative window, remains a different object from the full critical magnetization-field limit.

## 2. Primary proof reading and the dimension check

Root freshly read all of Panis 2406.15243v1 section 5, including its regular-scale definition, occupation reweighting, good subcurrent construction, and both endpoint-regularization steps. The original theorem 2.4 and the local IIC construction in theorem 3.1 were also checked. The new annular argument replaces the two places where that three-dimensional proof uses qualitative FK nonpercolation. It does not insert a full-lattice current estimate into a randomly deleted graph.

Root also freshly read the following complete proof scopes in the primary sources:

* Duminil-Copin–Panis 2404.05700v2, the folded-current construction, Lemma 2.3 and its entire proof, with the definitions and elementary switching lemma it uses;
* Aizenman–Duminil-Copin 1912.07973v4, Corollary 5.8, Proposition 5.9, Definition 5.11 and Theorem 5.12, including their displayed proofs;
* the same ADC version, the full setup and proof of Proposition 6.6, equations (6.16)–(6.30).

The finite two-mark visit inequality and sliding infrared theorem are retained foundational inputs, with their existing own-unit proof audits and the author's new complete primary reads specified in the source ledger. Root checked their precise finite-domain and all-ratio formulations as used below; this audit does not claim a new reconstruction of every earlier transfer-matrix, switching or critical-state theorem. In particular the \(d=4\) intersection-clustering theorem is not an input. Neither is the separate peer double-current reflection screen audited elsewhere in this batch.

The lower correlation bound needed for the outer cut is only \(G(z)\ge c(1+|z|_\infty)^{-2}\). At criticality the Simon–Lieb boundary sum cannot be below one, since iterating such an inequality would give positive inverse correlation length. Applying MMS on a cube of radius \(3|z|_\infty\) bounds each boundary summand by a constant times \(G(z)\). There are \(O(|z|^2)\) summands. This reconstructs the required critical specialization of ADC Corollary 5.8. No assumed exponent or two-sided pure power enters.

## 3. Arbitrary-source reflection is a finite combinatorial identity

The original printed reflected switching lemma places all sources in one half. Its underlying allocation argument does not require that restriction when the folded-hit event is retained on both sides.

To verify this explicitly, split an arbitrary even source set as \(A_L\triangle A_H\triangle A_R\), fix the counts \(n_0\) on the plane, and fix the folded total multigraph \(M\). If the right color, reflected to the left, is represented by \(N\subset M\), its boundary has the form \(\theta A_R\triangle D\), where \(D\) is a subset of the plane. The left color has boundary \(A_L\triangle A_H\triangle\partial n_0\triangle D\). The folded total boundary is therefore

\[
A_L\triangle\theta A_R\triangle A_H\triangle\partial n_0.
\tag{QR1}
\]

On a folded hit, choose a labeled path from \(v\) to its first plane endpoint \(\alpha\), using only \(M\). Toggle its strand allocations. The two half boundaries change by \(\{v,\alpha\}\) and \(\{\theta v,\alpha\}\). The physical plane toggles cancel, so the original source set becomes \(A\triangle\{v,\theta v\}\). Because \(v\) lies strictly on one side, \(v\ne\theta v\). Existing sources, including plane sources, are handled by symmetric difference.

For each reflected edge pair, every labeled allocation has the same factor \(\beta_c^{m_e}/m_e!\). Counting the allocations gives \(\binom{m_e}{n_e}\) and hence the correct product \(1/(n_e!n_{\theta e}!)\). The operation preserves the common labeled weight. It need not preserve the weight of an individual integer-count allocation; the final author sentence now makes that distinction explicit.

The folded total and chosen path are unchanged, so this gives a bijection in both directions. Consequently

\[
Z_\Gamma^A[\mathsf F_{v,H}]
=Z_\Gamma^{A\triangle\{v,\theta v\}}[\mathsf F_{v,H}]
\le Z_\Gamma^{A\triangle\{v,\theta v\}}.
\tag{QR2}
\]

For arbitrary sources the event on the right need not be automatic, and it is not dropped as an equality. An original path stopped at its first hit of the plane is contained in the fold. Each cube first-face event is a fixed support cylinder; use a separate reflection-symmetric exhaustion for each face, pass that cylinder, and only then combine the face estimates in the common infinite free state. This yields PM8 without a nonlocal folded-event limit.

At a source pair \(a,b\), the resulting four-spin numerator is bounded by its three pairings:

\[
G(v,\theta v)
+\frac{G(a,v)G(b,\theta v)+G(a,\theta v)G(b,v)}{G(a,b)}.
\tag{QR3}
\]

Repeated occurrences are kept before applying this inequality. If \(v=b\), for example, the exact numerator is \(G(a,\theta v)\), which appears among the three nonnegative pairing contributions. Thus the outer boundary sum can include a source on that boundary.

## 4. The two annular bounds retain the actual source ratios

For the inner cut, \(u\in\mathbb A_y(p)\), \(p\ge m\), and both \(u,y\) lie outside the inner region. A crossing from \(\partial\Lambda_n\) to distance \(m\) gives a first-face witness at a smaller radius \(r=\lfloor m/(8d)\rfloor\). If \(m\ge C(1+n)\), reflection of the witness vertex \(v\) satisfies

\[
v,\theta v\in\Lambda_{p/d},\qquad
|u-v|,|u-\theta v|\ge cp,\qquad
|v-\theta v|\ge cm.
\tag{QR4}
\]

The definition of \(\mathbb A_y(p)\) therefore bounds both \(G(y,v)/G(y,u)\) and \(G(y,\theta v)/G(y,u)\), uniformly in the far endpoint \(y\). Each remaining correlation in QR3 is at most \(C/m\) by the spatial infrared bound. Six faces and \(O((1+n)^2)\) starting vertices give

\[
\mu^{uy}(\operatorname{Ann}(n,m)\text{ crossed})
\le C(1+n)^2/m.
\tag{QR5}
\]

For the outer cut, start from \(v\in\partial\Lambda_M\) with both source positions \(x,u\) inside \(\Lambda_M\), and reflect through a face at radius \(N\). Every correlation involving \(\theta v\) in QR3 costs \(C/N\). The remaining surface sums obey

\[
\sum_{v\in\partial\Lambda_M}G(x,v)\le CM,\qquad
\sum_{v\in\partial\Lambda_M}G(u,v)\le CM,
\tag{QR6}
\]

uniformly in the centers. Each face is two dimensional, and the sum of \(1/(1+|v-u|)\) over it is \(O(M)\), including a coincident point. A pointwise substitution \(G(u,v)\le C/M\) would be false near \(u\) and is not used.

Using \(G(x,u)\ge cM^{-2}\) gives the actual sourced-current bound

\[
\mu^{xu}(\operatorname{Ann}(M,N)\text{ crossed})
\le C M^3/N.
\tag{QR7}
\]

Vacuum colors have the simpler bounds \(C(1+n)^2/m\) and \(CM^2/N\). The inner estimate concerns an unforced approach of a sourced current into the inner region. It does not say that the connection between its two sources is small. The outer estimate has both sources inside the inner outer-cut radius. These geometric hypotheses are exactly those needed after the mixing switch.

## 5. Regular-scale abundance and concentration

The reconstruction of regular scales is valid in three dimensions. The lower and upper covariance bounds imply \(\chi_R\ge cR\) and \(\chi_r\le Cr^2\). For \(R\ge r^\gamma\), \(\gamma>2\), this gives a positive lower bound proportional to \(\log(R/r)\) for the total logarithmic susceptibility growth. Divide the interval into fixed, sufficiently long dyadic blocks. The sliding inequality bounds each block's growth from above; a block that fails \(\chi_{Dp}\ge\chi_{C_0p}+\chi_p\) has a fixed smaller upper bound. Choosing \(D\) sufficiently large forces a positive fraction of good blocks. MMS, the regular-annulus gradient proof and sliding susceptibility then give the four required regular properties.

The positive spectral sequence used in the gradient step is \(G(je_1)+G((j,z_\perp))\). Its log-convexity gives the one-step axis-direction estimate; MMS and regular-scale comparability convert it to the relative gradient bound. Positivity of the individual off-axis spectral measure is not assumed. Enlarging the annulus from the printed ADC radius \(4p\) to the required \(8p\) changes fixed dilation constants in this same proof. It does not introduce a new density hypothesis.

For \(\mathbb A_y(p)\), the wedge with first coordinate between \(3p/2\) and \(2p\), and other coordinates of magnitude at most \(p/(8d)\), has \(cp^3\) vertices. The coordinate cone form of MMS gives \(G(a,y)\le G(z,y)\) for every \(a\in\Lambda_{p/d}\) and every wedge vertex \(z\). Annular comparability and the susceptibility increment then give \(A_{xy}(p)\ge c\chi_p\). This verifies the denominator used in the same-scale second moment.

For separated selected radii \(p_i<p_j\), the finite two-mark switching bound gives the two brackets in PM16. The first is \(1+O(p_i/p_j)\), by \(\mathbb A_y\) and the regular gradient at \(p_j\). The second is \(O(2^{-(j-i)})\), using the regular far/near decay once for each selected radius. The index is the rank in the selected list. The printed dyadic-label shorthand cannot be used to assume regularity at every intervening integer.

On a common scale, order the two correlations to the far endpoint, apply PM16, and sum \(G(u-v)\). The difference \(u-v\) lies in \(\Lambda_{4p}\), and the bound is \(\chi_{4p}\le C\chi_p\le CA_{xy}(p)\). This gives a bounded normalized diagonal block, including \(u=v\). The off-diagonal errors sum to \(O(K)\). Thus each normalized occupation average has variance \(O(1/K)\). Independence across the fixed number of colors yields

\[
E(U-1)^2\le C_s/K.
\tag{QR8}
\]

This concentration calculation uses finite same-domain switching and the regular-scale properties just proved. It uses no positive power of \(d-3\) and no finite bubble diagram.

## 6. The common positive submeasure gives full TV

In each finite free volume use its own two-point functions to normalize \(U_\Gamma\), \(a_\Gamma\), \(A_\Gamma\), and \(\delta_\Gamma\). Then \(EU_\Gamma=1\) exactly. The current law reweighted by \(U_\Gamma\) is a probability law and differs from the original by at most \(\tfrac12 E|U_\Gamma-1|\) in TV.

For fixed totals and intermediate marks, the good event is the existence of a subcurrent \(k_i\) that is zero on the local edges, equals the total on the exterior edges, and has boundary \(\{u_i,y_i\}\) in each sourced pair. Choose labeled strands deterministically from the total. Their exchange changes \((x_i y_i,\varnothing)\) into \((x_i u_i,u_i y_i)\); the local first-color record is retained and the original exterior record becomes the second-color exterior. The normalizer ratio is exactly \(a_{x_i y_i}(u_i)\).

This finite bijection proves equality of the good restrictions as positive measures on the joint record space, not just an upper bound on rectangular probabilities. Equality can equivalently be proved on rectangles and extended to the generated sigma-algebra. On the switched side, absence of the two annular crossings constructs the required subcurrent by taking complete components meeting the appropriate outer regions. QR5 and QR7 therefore bound the missing mass by \(C_s((1+n)^2/m+M^3/N)\).

The two full probability measures contain that same good submeasure. Their TV distance is bounded by its missing mass. Combining with QR8 gives the actual mixture estimate

\[
\|P-Q\|_{\rm TV}
\le C_s\left(K^{-1/2}+(1+n)^2/m+M^3/N\right)=e.
\tag{QR9}
\]

The proof does not take a weak limit of \(U_\Gamma\) or of the full good event. At fixed radii, its variance upper bound is a finite sum of spin diagrams and therefore has the required limiting upper bound. The annular crossing bounds concern finite cylinders. The projected original and mixed count laws also converge at fixed source positions. This proves QR9 first for every finite exterior projection.

To extend to the entire exterior, put \(\lambda=P+Q\) and approximate the signed density \(d(P-Q)/d\lambda\) by its conditional expectations on increasing finite count sigma-algebras. Their \(L^1(\lambda)\) convergence identifies the full TV norm as the supremum of the projected norms. This is a direct measure argument, not an inference from alpha mixing or from continuity of an infinite connectivity event.

## 7. Two endpoint layers and the IIC limit

For a regular far endpoint scale \(L\), take \(m=L^{1/12}\) and \(M=L^{1/4}\), with integer rounding. Regular-scale abundance with \(\gamma=5/2\) gives \(K\ge c\log L\). For \(n\le L^{1/48}\), the cut errors are \(O(L^{-1/24}+L^{-1/4})\).

When each far endpoint lies in a regular annulus, \(\mathbb A_y\) is the full selected annulus. The factor \(G(x,y)^{-1}\) cancels between \(a\) and \(A\). The remaining far-endpoint covariance is relatively constant over the intermediate window, with error \(CM/L\). The mixture weights are therefore close to the same weights proportional to \(G(x,u)\). QR9 gives TV diameter \(C_s/\sqrt{\log L}\) for this whole family of regular-endpoint local laws.

For arbitrary endpoints beyond \(N\), first use the mixture at \(m_0=N^{1/12}\), \(M_0=N^{1/4}\). Every intermediate source is itself on a regular annulus. Apply the preceding regular-endpoint result at \(L_0=\lfloor m_0/2\rfloor\). The inequality

\[
1/600<1/(12\cdot48)=1/576
\tag{QR10}
\]

leaves the necessary asymptotic margin for \(n\le L_0^{1/48}\), including rounding and all fixed constants. All local factors of the mixture, across every arbitrary far-endpoint array, consequently have diameter \(d\le C_s/\sqrt{\log N}\).

If \(Q=\sum\delta_u L_u\otimes O_u\), this diameter gives
\(\|Q-Q_{\rm loc}\otimes Q_{\rm ext}\|_{\rm TV}\le d\).
Both true marginals differ from their mixture counterparts by at most \(e\). Therefore

\[
\|P-P_{\rm loc}\otimes P_{\rm ext}\|_{\rm TV}
\le3e+d,\qquad
\|P_{\mathbf y,{\rm loc}}-P_{\mathbf y',{\rm loc}}\|_{\rm TV}
\le2e+d.
\tag{QR11}
\]

The outer factors need no separate endpoint-stability estimate. Their actual mixture marginal is retained throughout.

At fixed radii, send every far endpoint to infinity in the original local current sense. A finite count vector has countably many possible values; atom convergence with limiting mass one implies TV convergence. The local comparison passes directly. For the joint IIC bound, first keep a finite exterior projection, pass that countable-space limit, then exhaust the exterior with the same signed-density argument. Thus the original product IIC law, with its forced infinite source connection, satisfies the stated full-count bound.

## 8. What this closes and what remains

The new theorem supplies a quantitative growing-window version of local endpoint stability and a genuine joint-TV mixing estimate for the specified current products. It removes the qualitative annular crossing step in the critical three-dimensional proof. It also permits actual averaged conditional-TV estimates for a local record versus the complete remote count record, by disintegration.

Those consequences still involve windows far smaller than the source separation and a nonintegrable \(1/\sqrt{\log N}\) error. Conditioning on an individual rare deleted-edge history retains its actual probability in the denominator. Averaging over local histories does not authorize further conditioning on the whole intervening explored annulus. An arbitrary many-source single color or the complete surplus-selected source ensemble is not covered by this theorem without a separate argument.

For the original Gaussian probe, fixed pure-power normalization requires a finite signed logarithmic primitive of the scale derivative at one fixed exponent; full spin-field convergence requires determining mixed-probe limits and a persistent non-Gaussian witness. Neither follows from QR11. The rate may be summable on a very sparse chosen sequence, but that alone cannot fill the intervening scale intervals or produce a fixed pure-power amplitude.

The final proof is accepted with these explicit boundaries. No mathematical executable, source sampling, simulation or integer-count cutoff was used. The separate author ledger preserves the exact primary versions, complete and partial reading scopes, and the one-sentence weight clarification.
