# Sixteenth batch: quantitative current locality and the normalization boundary

Research date: 2026-10-06 UTC. Independent unit 3.3.2. This is the root's integration review of the new proofs and their separately written analytical reviews. It is an internal mathematical reconstruction, not external certification. The original critical three-dimensional Ising problem remains open.

## 1. The original target remains the decision criterion

The model is the unit-coupling, zero-field, nearest-neighbor Ising model on \(\mathbb Z^3\), in the prescribed infinite-volume critical free state. The target is one exponent \(\Delta_\sigma\in(1/2,1)\) and one constant \(c>0\) such that

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]

converges as the full real mesh \(a\downarrow0\), in \(\mathcal S'\) and in all real Schwartz mixed moments. The resulting law must be non-Gaussian, satisfy the required scalar OS package, have smooth separated correlations with \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\), and obey the required covariance under every allowed Möbius transformation, including special conformal maps. The complete target and admissible stopping boundary remain in [problem.md](../input/problem.md) and [ENTRY.md](../ENTRY.md).

No original obligation is marked solved in this batch. The new quantitative current results concern particular current laws and scale hierarchies. They do not identify an exponent, construct a fixed-power spin field, prove uniqueness of all subsequential field laws, or supply a persistent non-Gaussian witness.

The source checkpoint at the beginning of this batch is \(\texttt{ddff5bbf64b1068af6b1abfe727342a64bf02927}\), tree \(\texttt{b172d64142e391e1b6202a0d8b838ce5ebc47de2}\). All 317 own-unit files there agree with the previously published batch at \(\texttt{bfe620bfd789c0d0b9aac7b5f316db4e8df96658}\). A bounded later source check at \(\texttt{03a9bfc31af54729b01497f79235d6822eb4cde6}\) adds the five source-resolved transport files and changes no own-unit file. Publication uses its separately checked fresh parent; an intervening repository change is not automatically a mathematical input.

## 2. Complete joint current mixing

The principal theorem is [quantitative-current-mixing.md](quantitative-current-mixing.md), with the complete [interaction review](review-quantitative-current-mixing.md) and [root reconstruction](review-quantitative-current-mixing-root.md). For fixed \(1\le t\le s\), take \(s\) independent original current colors, the first \(t\) with one source in \(\Lambda_n\) and its partner outside \(\Lambda_N\), and the remaining colors vacuum. Coincidences between different colors are allowed. Let \(L_n\) contain all integer counts on the local edges and \(O_N\) all integer counts on edges with both endpoints outside \(\Lambda_N\). Then, for \(N\ge N_s\) and \(1\le n\le N^{1/600}\),

\[
\operatorname{TV}\!\left(\mathcal L(L_n,O_N),
\mathcal L(L_n)\otimes\mathcal L(O_N)\right)
\le \frac{C_s}{\sqrt{\log N}}.
\tag{BS1}
\]

The same rate controls the local marginal under arbitrary far-endpoint changes and its convergence to the corresponding original product current-IIC law. The IIC itself satisfies the joint estimate. A bounded one-layer radius adjustment includes crossing edges. The statement concerns the whole exterior sigma-algebra, not only the covariance of one local event with one exterior event.

Its new geometric estimates are

\[
\mu^{uy}(\operatorname{Ann}(n,m)\text{ crossed})
\le C(1+n)^2/m,\qquad
\mu^{xu}(\operatorname{Ann}(M,N)\text{ crossed})
\le CM^3/N
\tag{BS2}
\]

in their different stated geometries. The first has \(u\) in the allowed regular intermediate set and \(y\) remote; the second has both sources in \(\Lambda_M\). Neither asserts that a source-forced connection is rare. The proof extends folded-path switching to arbitrary even source sets while retaining the folded event on both sides. It retains the original \(G(x,u)\) denominator in the outer estimate and sums the boundary convolution before bounding it.

Regular annuli and a finite two-mark calculation give variance \(O(1/K)\), with \(K\asymp\log N\). Original occupation reweighting and the intermediate-source mixture have a common positive good submeasure. This yields full joint TV directly. Finite-volume calculations use their own finite-volume spin normalizers on fixed intermediate sets. Finite count projections and an \(L^1\) martingale approximation then give the full exterior statement without taking a weak limit of a nonlocal occupation or good event.

The regularization layers use \(m=N^{1/12}\), \(M=N^{1/4}\) and the strict margin \(1/600<1/576\). These exponents are conservative proof choices. This is not the first quantitative local current-IIC result in the unit: [full-taylor-ghost-annulus.md](full-taylor-ghost-annulus.md) already proves a complete odd-source local result on larger windows, and the retained pair-current audits have their own larger local ranges. The present gain is the full local/exterior joint record and the quantitative original sourced-current cuts. No priority or larger-window claim is made.

## 3. Finite deletion, sampled histories, and the exact amplitude interface

[mixing-normalization-interface.md](mixing-normalization-interface.md), independently audited in section 11 of the [interaction review](review-quantitative-current-mixing.md), keeps the zero-count normalization exactly. For a deterministic finite deleted edge set \(B\), let

\[
d_B=\mu^0(D_B),\qquad
a_B(x)=\frac{\mu^{x\infty}(D_B)}{d_B}.
\]

Here \(D_B\) means that every count on \(B\) is zero. If the root and all endpoints of \(B\) lie in the allowed inner box and \(y\notin\Lambda_N\), then

\[
\left|\frac{G^B(x,y)}{G(x,y)}-a_B(x)\right|
\le\min\!\left\{1,\frac{C}{d_B\sqrt{\log N}}\right\},
\qquad d_B\ge e^{-\beta_c|B|}.
\tag{BS3}
\]

This includes disconnected-root cases, where \(a_B(x)=0\); it does not form a conditional law in a zero-probability sector. For \(|B|\le(1/2-\epsilon)\beta_c^{-1}\log\log N\), fixed \(0<\epsilon<1/2\), the error is at most \(C(\log N)^{-\epsilon}\), subject also to the support-radius condition. The bound is for an actual deletion ratio, not for a replacement normalizer.

Disintegrating BS1 gives

\[
\mathbb E_L\operatorname{TV}
\big(\mathcal L(O_N\mid L),\mathcal L(O_N)\big)
\le C_s/\sqrt{\log N}.
\tag{BS4}
\]

Any history determined by those local counts inherits the average. Under the original IIC law, a single event \(D_B\) with probability \(p=d_Ba_B(x)>0\) instead retains the correct conditional cost \(C/(2p\sqrt{\log N})\), capped at one. A local sampled prefix is not the whole intervening path history.

The separate [relative-deletion proof](relative-deletion-potential.md) and [native-history proof](native-history-forgetting.md), with [interaction](review-native-history-forgetting.md) and [root](review-native-history-root.md) reviews, address a different record: the complete revealed backbone continuation. They retain the deleted covariance in the potential, sum the first-exit identity before bounding it, and average with the actual prefix probability \(r_\delta a_{H_\delta}(X_\delta)\). This removes an artificial free-cut factor and cancels the near-history reciprocal before summing restored old edges.

The stronger [finite-source reflection argument](finite-source-reflection.md), with [independent review](review-finite-source-reflection.md), gives for a possible old core with \(m\) edges and endpoints in \(\Lambda_n\),

\[
\mathbb E_{\rm actual\ history}\operatorname{TV}
\le \min\!\left\{1,
\frac{12m(\beta_c+2)C_{\rm IR}}{1+2R-n}
\left[(1+t)^m+2mt(1+t)^{m-1}\right]\right\},
\quad t=\tanh\beta_c,
\tag{BS5}
\]

Here \(R>n\ge1\), \(m=|K_0|\ge1\), \(K_0\subset E(\Lambda_n)\) is the deterministic possible old core, and \(K_\delta\subset H_\delta\cap K_0\), with the retained conditional-law positivity conditions of that proof. Fixed cores have a logarithmically integrable rate. The exponential core-size cost remains; a whole grown history cannot be erased at no cost. The underlying sampled past is retained, rather than replaced by a newly generated past.

Finally, a bounded edge-parity observable gives the adjacent-source correlation ratio without needing uniform integrability of the integer count. Its current-IIC limit is one by translation symmetry and the reciprocal identity. It gives a quantitative microscopic ratio; summing it over a macroscopic path does not produce a bounded scale increment.

## 4. The quantitative annular interface

The [complete odd annular estimate](complete-odd-annular-bound.md), OA17–OA24, retains the single-current exterior modulus, the actual odd Taylor denominator \(H_{N,u}(z)\), all occurrence collisions and the far-event subprobability. The additional IP8 consequence of the new mixing proof compares the complete exterior under near-root changes with the same far endpoint. Its observation convention matches OA17 after the one-layer shift.

The [annular supplement](quantitative-annular-deficit.md), independently reconstructed in [review-quantitative-annular-deficit.md](review-quantitative-annular-deficit.md), also uses the retained quadratic exterior comparison. Its original single-current source-component tail and source denominator obey

\[
\rho_H(S)\le CH^3/S,\qquad g_*(H)\ge cH^{-2},
\qquad \rho_H(S)/g_*(H)\le CH^5/S.
\tag{BSA1}
\]

The first bound follows from BS2 with inner radius \(2H\): both sources lie in \(\Lambda_H\), so a root component leaving \(\Lambda_S\) necessarily crosses that annulus. The second source denominator belongs to the quadratic comparison and remains in the five powers of \(H\). The signed corrector \(2U-U^2\) costs the variance \(C/L_q\), not its square root. Thus the exact modulus satisfies

\[
\mathfrak m_h(S)\le C_\gamma
\left[h/m+1/\log(H/m)+H^5/S\right]
\tag{BSA2}
\]

when \(m\ge6h\), \(H\ge2m\), \(S\ge C H\), and \(H/2\ge m^\gamma\), for fixed \(\gamma>2\). Choose \(\nu<b<a/2<1/10\), \(2<\gamma<a/b\), \(m=\lceil S^b\rceil\) and \(H=\lfloor S^a\rfloor\). For every fixed \(0\le\nu<1/10\), this proves

\[
\mathfrak m_h(S)\le C_\nu/\log S,
\qquad 1\le h\le S^\nu,\quad S\ge S_\nu.
\tag{BSA3}
\]

The constants need not remain bounded at \(\nu=1/10\). This is the same single-current, crossing-edge exterior used in OA17. It is a different comparison from the product joint mixing in BS1.

Substitution into OA24 closes the previously qualitative pair-response input along sufficiently separated growing annuli. For example, \(\kappa=1/4\), common buffer \(s=\lceil D^{1/16}\rceil\), \(\nu=1/12\), and regular radii between \(D^{1/1024}\) and \(D^{1/256}\) permit \(L\asymp\log D\) and yield

\[
\overline{\mathcal D}_{N,u}^z(D)
\le C_Z\left[(\log D)^{-1}+D^{-1/8}
+D^{-63/256}/L^2\right].
\tag{BSA4}
\]

This is the actual far-event subprobability contribution, uniformly in the original Gaussian scale \(N\), \(u\), and \(0<z\le Z\). It sums every odd source order with the original denominator. The complementary near-source event must still be handled in its own decomposition. Enlarging to the common buffer retains its full area cost; the proportional-buffer \(L^{-2}\) gain cannot also be attached to that area term.

The positive annular deficit is not the signed source-position covariance of the Gaussian scale derivative. A vanishing modulus or a vanishing positive deficit alone does not supply a convergent logarithmic primitive.

## 5. A local vacuum can be replaced under the actual selected law

Two distinct results now control vacuum-color information.

First, [vacuum-cycle-localization.md](vacuum-cycle-localization.md), with [independent review](review-vacuum-cycle-localization.md), identifies the exact conditional all-count coloring kernel when the ordered sources, selected index and entire original total are fixed. Its TV error is the explicit missing cycle-image fraction

\[
\delta_R=1-2^{-(\dim H_\infty-\dim H_R)}.
\]

The error requires a vacuum odd component to reach the boundary. Complete Taylor summation yields a logarithmically integrable \(D_N\)-weighted bound. With the retained Binder lower estimate, a fixed template also has convergence of the conditional-kernel TV averaged under the actual selected law, \(\mathbb E_{\mathcal R}\delta_R\), for suitable \(R=N^\alpha\), \(\alpha>3/4\); the stated growing-template restriction is \(\alpha>3\gamma+3/4\). This is not a sourcewise or pointwise-in-base uniform estimate. The complete total/source base is fixed exactly. This theorem does not mix that base.

Second, [selected-vacuum-swap.md](selected-vacuum-swap.md), with complete [radial](review-selected-vacuum-swap.md) and [root](review-selected-vacuum-swap-root.md) reviews, allows a different comparison. Its base \(Y\) is the full ordered source list, selected occurrence, entire sourced current and original vacuum exterior. It replaces only a finite local vacuum template by a fresh vacuum marginal. Both joint laws have exactly the same actual selected \(Y\)-marginal.

The original selected density is \(\rho_I=c_I(T)-2\). It changes under the raw vacuum swap. On the far event, the identical wired exterior gives

\[
\rho_I=\widehat K-1-M_B,\qquad
\Delta\rho_I=-\Delta M_B.
\tag{BS6}
\]

The proof keeps this signed density change and bounds the complete raw nonroot mass by a two-switch occurrence sum. It sums all even Taylor orders with their actual factorials before using \(D_N/W_N=1/M_N\), where \(M_N(z)=\langle e^{z f_N\cdot\sigma}\rangle\), \(f_N\) has variance one, \(D_N(z)=z^2-zM_N'(z)/M_N(z)\), and \(W_N=M_ND_N\). The original MGF denominator remains in place. For \(0<z\le Z\), a fixed template and \(s=d=\lfloor N^{1/3}\rfloor\) give

\[
D_N(z)\operatorname{TV}(Q_{N,z},Q^{\rm ind}_{N,z})
\le C_Zz^4N^{-1/3}.
\tag{BS7}
\]

For radius \(N^\gamma\) and \(O(N^{3\gamma})\) endpoints, \(0\le\gamma<1/6\), the rate is \(N^{2\gamma-1/3}\). Complete source-order and radial-score weights are retained by broadening only the numerator majorant. These errors are integrable in \(dN/N\).

The theorem does not establish ordinary unweighted selected-TV convergence. Using only the retained lower bound for \(D_N\), the guaranteed majorants for its arm and nonroot terms have no common vanishing buffer regime. This is a limitation of that bound, not a lower bound on the actual TV distance. The fixed-source all-count parity-tilt argument used for the infinite-volume passage has constants depending on its finite parity chain; those constants never enter the growing Taylor sums.

The same swap bounds its actual selected net fractional surplus loss. It does not control every individual partner connection that can cancel in that net change. More importantly, when a local test equals one, the comparison is identically zero because the base is exactly preserved. Consequently BS7 does not control the remaining source-position covariance under the separate pair-Palm law, where both original colors may have nonempty source sets.

## 6. Reflected two-current locality and the source attribution

[reflected-two-current-locality.md](reflected-two-current-locality.md) fully reconstructs the old peer finite screen. The [amplitude review](review-reflected-two-current-locality.md) and root's full read independently check the signed-ghost calculation, squared boundary law, nonnegative Walsh coefficients, diagonal repeated-source case and the finite first-face passage.

The resulting new deduction is

\[
\mathbf P^{0,0}(0\leftrightarrow\partial\Lambda_r)
\le4d\,G(2re_1).
\tag{BS8}
\]

It gives \(C/r\) in dimension three. A good-only swap of complete double-vacuum components meeting a fixed template then gives full local/exterior integer-count TV for one vacuum current, with rate \(C|A_{\rm loc}|/(R-s-1)\). At fixed \(R\) the map is determined by finitely many counts; an infinite-component swap is not assumed in order to prove its validity.

BS8 is a deduction from the retained finite peer proof and this batch's reconstruction. It is not attributed to the Duminil-Copin–Panis single-current theorem. In four dimensions its \(C/r^2\) implication is stronger than the \(C\log r/r^2\) upper bound displayed in arXiv:2510.23423v2. It does not contradict that paper's proved lower bound, but would exclude the positive logarithmic enhancement conjectured there. That distinction is recorded explicitly. The primary's theorem statements were read by root; the branches that read its full section 6 are named in their ledgers.

## 7. A real-model obstruction to source-uniform Gaussian convolution monotonicity

[native-gaussian-convolution-obstruction.md](native-gaussian-convolution-obstruction.md), with [amplitude](review-native-gaussian-convolution.md) and [root](review-gaussian-convolution-root.md) reviews, constructs nonnegative sources \(g_D\) in the same prescribed critical homogeneous model for which

\[
\frac{B(g_D)}{B(P_{2D}*g_D)}\longrightarrow0.
\tag{BS9}
\]

Here \(P_{2D}\) is the actual Gaussian convolution kernel. The proof uses the retained native \(D^{3/4}\log D\,B_D\to\infty\), a five-part classification of repeated sample indices, deterministic selection of a source with the resulting Binder bound, and a pointwise Gaussian lower envelope after convolution. The Lee–Yang representation gives a uniform comparison of the normalized MGF deficit with \(z^4B\), and hence the claimed strict MGF order on fixed bounded nonzero tilts.

No simulated source sample is used as proof. The construction uses a probability-method existence argument and retains every collision contribution. Source shape, number of peaks and their positions vary with \(D\). Thus it rules out the proposed source-uniform normalized convolution monotonicity route in the actual Ising model. It does not disprove a specialized statement along one fixed centered Gaussian family, the original conformal-limit conjecture, or a fixed macroscopic-profile limit.

## 8. Finite contact-transport certificates are adopted at their proved scope

The complete [contact-transport audit](review-contact-transport.md) and [source-resolved audit](review-source-resolved-transport.md), independently checked in [review-transport-adoption.md](review-transport-adoption.md), adopt two sets of peer finite identities.

The first constructs a dominated disjoint subcoupling of the original sourced-plus-vacuum full marked components, observed through their vertex sets. Completing the residual gives an intersecting-family/Hall lower certificate for physical contact. It includes the bounded dual and TV stability, while showing why a source-mass/count-only certificate vanishes for the specified fixed smooth source family.

The source-resolved version keeps the four original endpoints and both original total components. It gives source-pair transport costs below the exact switching contact probability, an averaged certificate stronger than its source-forgetting contraction, and a symmetric fourth-cumulant certificate. Trees, repeated endpoints and appropriate disk-boundary pairings have their stated exactness. A strictly positive finite \(K_4\) gap shows that optimal coupling contact need not equal physical switching contact in general. Full marked-law TV bounds, vertex log-supermodularity and source-preserving domain comparison are separately reconstructed.

These are genuine finite certificates and localization interfaces. Their actual critical geometric positive lower limit is still missing. Neither the source archives nor a successful finite checker run would establish that missing limit. The peer scripts and their reported JSON outputs are preserved as source evidence; they were not executed or certified in this batch.

## 9. The surviving primitive is explicit

For one fixed nonnegative Gaussian Schwartz probe, put

\[
V_f(R)=\sum_{x,y}f(x/R)f(y/R)G(x-y).
\]

The original full-sequence pure-power target necessarily implies

\[
R^{-(6-2\Delta)}V_f(R)\longrightarrow
c^{-2}\iint f(u)f(v)|u-v|^{-2\Delta}\,du\,dv\in(0,\infty).
\tag{BS10}
\]

Full-sequence lattice dilation gives the covariance's exact homogeneity. Translation invariance and \(2\Delta<3\) exclude additional contact terms, since derivatives of the diagonal delta have degrees at least three. Thus BS10 does not silently drop a contact contribution.

Writing \(R=e^\tau\), this requires a finite real limit of

\[
\log V_f(e^\tau)-(6-2\Delta)\tau
=C+\int_{\tau_0}^{\tau}
\left[\partial_s\log V_f(e^s)-(6-2\Delta)\right]\,ds.
\tag{BS11}
\]

Absolute integrability would suffice; a genuine signed cancellation could also suffice. Neither is proved. The current mixing theorem does not even identify this integrand with its bounded test. Its \(1/\sqrt{\log R}\) rate is nonintegrable in \(dR/R\).

The separate normalized single-Gaussian MGF route retains the exact [pair-Palm flow](pair-palm-signed-flow.md):

\[
\partial_{\log N}\log M_N(z)
=-z^2\operatorname{Cov}_{\Pi_{N,z}}
\big(a_N(U),b_{U,s}\mathbf1_{\mathsf F_{U,d}}\big)
+\varepsilon_N(z),
\tag{BS12}
\]

with the already proved summable near and nonroot replacement error, for example at \(s=d=\lfloor N^{1/3}\rfloor\) and fixed \(0<z\le Z\). Here \(a_N\) is centered under the actual source-position marginal, and \(b\) reads the sourced exterior. This is a comparable-scale source statistic. The local vacuum replacements preserve its relevant base, and the fixed-pair current comparisons do not automatically survive its selection weights. A Cauchy estimate for this signed primitive remains missing even before fixed-power amplitude and all mixed-probe uniqueness are addressed.

The research boundary is therefore precise: the previously qualitative current locality and several selected local costs have become quantitative; the remaining work needs an estimate acting on the actual source-position/sourced-exterior base at comparable scales, with a convergent signed primitive. Persistent non-Gaussianity and the full OS/conformal hierarchy remain additional obligations after that.

## 10. Review and preservation policy

The [master source record](../input/sixteenth-batch-sources.json) maps all author proofs, root and branch reviews, exact source archives, historical freezes, root reading scopes and canonical paths. Every main author proof was read completely by root and independently reconstructed in at least one separately written review. The report review checks the scope of the assembled claims; it does not replace the underlying proof reviews.

Four existing overview files receive additive updates: README, status, source audit and checks index. The old latest README heading becomes a retained-batch heading. All 313 other baseline own-unit files remain byte-identical. Every peer file remains untouched; a source archive is a new exact copy inside this unit. Unavailable historical author drafts are described by metadata only, never represented as preserved full text. The selected-swap initial and wording freezes and the PM-only historical review are actual separately saved full texts.

Primary checks use explicit versions and declared proof ranges. In particular Panis 2406.15243v1 section 5, ADC 1912.07973v4 regular-scale/concentration arguments and DCP 2404.05700v2 folding proof were inspected at proof level. The amended finite arguments retain the corrected event complements, labeled-strand weights, source ratios, selected-scale rank and \(\chi_{4p}\) diagonal range. The subscription-only “certified exponents” article was screened only at abstract level and is not adopted. No complete literature-exhaustiveness claim is made.

All new mathematical work is analytical. No finite-current enumeration, mathematical executable, critical simulation or numerical scaling extrapolation was run. The new artifact checker verifies bytes, Git blobs, JSON, declared local links and the permitted write scope. It does not certify mathematical truth. Publication uses a fresh base tree and a nonforced expected-parent update, followed by exact changed-file readback and preservation checks for all outside paths.
