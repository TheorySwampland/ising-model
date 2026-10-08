# Review of the junction depth-plane response

Research date: 2026-10-08. Independent actual-file review of [junction-plane-response.md](junction-plane-response.md), including every equation (1)–(22). The reviewer did not contribute to the source derivation. The complete source passes: no mathematical correction or scope change is required.

The review treats the accepted canonical relocation identity, allocation lattice condition and order, signed-state local stability, straight-step profile, and critical bulk infrared bound as inputs. Their relevant statements were read to check coordinates and normalization; no old proof, verifier, numerical scan, or transfer construction was rerun.

## Geometry and response

Equations (1)–(5) retain the physical geometry. Folding through \(y=1/2\) places every signed bond on a rung at depth zero and leaves identical positive open layers. The selected physical energy is precisely \(X_z=\alpha_{0,1,z}\). The sharp field in (2) agrees with the two plateau conventions of the accepted junction theorem.

Translating the original threshold rightward raises its rung field and gives the right-plateau mean \(M_r(x-1)\). The compensated transverse reflection gives \(M_r(1-x)=-M_r(x)\). Sending the observation to either transverse infinity gives an all-positive or all-negative rung plane. Reversing one layer in the latter case identifies the limiting means as \(\pm G_c(0,2r+1,0)\), with the separation \(2r+1\) fixed by the actual physical pair. Thus the transverse variation sums to exactly \(2g_r\), with the stated orientation.

For fixed depth, \(\alpha_{r,x,z}\) is a bounded local two-spin observable even when its sites are not adjacent. Applying the accepted finite relocation identity directly to this observable gives

\[
sR_r(x,z)=m_r(x,z)-m_r(x,z-1).
\]

Allocation association supplies the sign. Finite longitudinal telescoping, followed by the two canonical plateau limits, gives \(\sum_zR_r(x,z)=d_r(x)/s\). Nonnegative summation then gives the exact plane mass \(2g_r/s\). No differentiation of an infinite source or infinite-plane Markov factorization enters this argument.

The three checks in (10) are consistent: the central-column mass is \(2a/s\), its complement has mass \(2(g_0-a)/s\), and deleting only the pin removes \(v_0=2b/s\). Hence the last mass is \(2(g_0-b)/s\). The inference \(g_0\ge a>b\) uses positivity and the already accepted strict endpoint inequality.

## Tail and transport

Equations (11)–(13) pass without an interchange of signed series. For \(I_M=\{1-M,\ldots,1+M\}\), the retained transverse mass is

\[
\frac{M_r(-M)-M_r(1+M)}s
=\frac{2M_r(-M)}s.
\]

Subtracting it from \(2g_r/s\) gives (12). The rectangle formula subtracts the finite telescoped rectangle mass from the same total. Each longitudinal bracket is between zero and \(d_r(x)\), so the claimed strip limits also follow from summability of \(d_r\). These arguments provide exact tails and convergence. The later addendum reviewed below supplies a uniform transverse-tail modulus, but no explicit power law or new longitudinal-tail rate.

For an upward relocation by \(h\ge1\), the changed rung fields decrease and the relocated mean is \(m_r(x,z-h)\). In an ordered allocation coupling, the mismatch probability is half the mean difference. Summing its \(h\)-term telescoping expansion gives

\[
\frac{s}{2}\,h\sum_{x,z}R_r(x,z)=h g_r.
\]

This proves (14)–(15). Every coupling has each mismatch probability at least the corresponding difference of one-site probabilities. A single coupling ordered on all countably many allocation coordinates attains all those lower bounds simultaneously. Tonelli therefore proves the optimal weighted cost (16), including an infinite value. Finite expected cost on one depth plane implies finitely many disagreements there almost surely. Reversing order gives the stated extension to negative \(h\).

Finally,

\[
\sum_{r=0}^{R}g_r
\le K_{\rm IR}\sum_{r=0}^{R}\frac1{2r+1}
\le K_{\rm IR}\left[1+\frac12\log(2R+1)\right],
\]

which verifies the constant and cutoff in (17). The statement remains about allocation coordinates over whole depth planes, not about an ordered physical-spin coupling.

## Conditional discrepancy

Conditioning the allocation FKG law on its pin gives stochastic order of the two conditional allocation marginals. Passing from finite free laws is legitimate because the limiting pin probabilities are \((1\pm b)/2>0\). The complete ordered coupling used in (18) is therefore available.

For a binary pin of mean \(b\), the difference of its conditional means of an observable \(Y\) is \(2\operatorname{Cov}(X_1,Y)/v_0\). It follows that

\[
\mathbb E D_{r,x,z}=\frac{R_r(x,z)}{v_0},
\qquad
\mathbb E N_r=\frac{2g_r}{sv_0}=\frac{g_r}{b}.
\]

This verifies (19), its exact optimal-cost interpretation, the forced pin disagreement, and the two stated column counts. The coupling inequality and a countable union bound give (20), with total variation in its usual supremum-event convention. Substituting the exact transverse response tail gives the factor \(1/b\) in (21). The bound concerns the entire allocation configuration on the observed set, including an infinite set.

Under any chosen ordered coupling, \(\alpha^+=Q+D\) and \(\alpha^-=Q-D\). Expanding their two covariances cancels the \(Q,Q\) and \(D,D\) terms and leaves exactly

\[
2\operatorname{Cov}_\Gamma(D_a,Q_c)
+2\operatorname{Cov}_\Gamma(Q_a,D_c).
\]

Thus (22) has the correct factors and agrees with the existing conditional covariance difference on the selected column. Neither term has a supplied sign, and the source correctly avoids summing this identity without an additional absolute-convergence argument.

## Scope conclusion

The new result is an exact positive response mass at the actual fixed critical junction, together with its full-plane optimal allocation transport and conditional-discrepancy consequences. It is stronger than an integrated softened-parameter plane response. The source correctly retains the missing axial mass-spreading estimate and the missing control of the signed half-diagonal covariance sum. Plane summability alone gives neither \(k^2K_k\to0\) nor the native second inverse-gap endpoint, and no connectivity of the planar discrepancy set is established.

All equations (1)–(22) pass the independent review. No correction was requested, and no source, navigation file, or canonical theorem was edited during this review.

## Uniform transverse-tail addendum

The subsequently inserted source equations (12a) and (21a), and their complete accompanying argument, also pass a separate actual-file check. The original equations are unchanged.

For the two endpoints \(p=(-M,-r,0)\) and \(q=(-M,1+r,0)\), the union \(U=B_M(p)\cup B_M(q)\) lies in \(x\le0\), uniformly in \(r\). Every negative plateau bond has both endpoints at a common \(x\ge1\). Therefore the plateau and homogeneous ferromagnet agree on every edge incident to \(U\), including its crossing edges. This is the precise local-agreement hypothesis of the accepted common-mixture bound; agreement only on internal edges would not have sufficed.

Their \(\{p,q\}\)-marginals have total variation at most

\[
m_U^+(p)+m_U^+(q)\le2m_c(M).
\]

The second inequality follows separately at each endpoint from ferromagnetic plus-boundary domain monotonicity, since \(U\) contains its radius-\(M\) ball. It does not require the two balls to overlap. The spin product has oscillation two, so the expectation difference is at most \(4m_c(M)\). Its nonnegative orientation is already supplied by the monotone plateau profile. This proves the first bound of (12a) uniformly over all depths.

Substitution into the exact tail (12) gives \(8m_c(M)/s\). Substitution into (21) gives \(4m_c(M)/b\) and permits the displayed supremum over \(r\). Critical uniqueness supplies \(m_c(M)\to0\). These constants, domains, and limit statements pass. The addendum gives a quantitative modulus in terms of finite-volume plus magnetization, while assuming no power law for that modulus and no longitudinal-tail rate. No further source correction was requested.

## Canonical promotion review

**PASS.** The complete saved [canonical theorem](../work/junction-plane-response.md), equations (1)–(15), and the new continuation paragraph in [junction-conditional-response.md](../work/junction-conditional-response.md#scope-and-review) were read after promotion. The compact consolidation preserves the reviewed physical fold and signs, plateau profile, two telescopes, exact plane and column masses, common-mixture transverse modulus, rectangle identity, optimal weighted allocation transport, infrared depth sum, conditional mismatch cost and total-variation estimate, and discrepancy covariance identity.

In particular, the quantitative tail retains agreement on crossing edges, both factors from the two-spin observation, and depth uniformity. The conditional total-variation statement still observes an entire infinite allocation subset. The transport statement retains its extended-nonnegative interpretation and does not claim a physical-spin order. The canonical endpoint paragraph preserves the missing axial spreading and signed half-diagonal estimates.

The continuation pointer states the exact mass \(2G_c(0,2r+1,0)/\sinh(2\beta_c)\), the conditional coupling and transverse modulus, and the discrepancy–common-field representation at their proved scope. Its explicit limitation agrees with the theorem. No mathematical or editorial correction is required. This promotion check adds no mathematics and reruns no prior proof, verifier, or numerical scan.
