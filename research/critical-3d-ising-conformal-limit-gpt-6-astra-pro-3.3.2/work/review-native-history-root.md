# Independent reconstruction of relative deletion and native-history forgetting

Research date: 2026-10-06 UTC. Reviewer: root, independent unit 3.3.2. Mathematical checkpoint: `ddff5bbf64b1068af6b1abfe727342a64bf02927`. Both new amplitude manuscripts were read completely: `batch16-amplitude-relative-deletion-potential.md` through RD21 and all prose, and `batch16-amplitude-native-history-forgetting.md` through NH28 and all prose. The final source manifest records the two subsequent literal clarifications, their exact hashes and the independent interaction review. The original fixed-power, full-sequence non-Gaussian conformal-limit problem remains open.

## 1. Verdict

The refined deletion potential, the window-independent first-exit comparison, the complete revealed-future comparison and the actual-history averaged forgetting theorem are valid in their stated domains. The principal new cancellation occurs twice: first in the exact exit sum of the covariance in the child deleted graph, then in the weighting by the actual IIC history probability. Neither cancellation gives a uniform lower bound on an arbitrary growing-history amplitude.

The whole-record statement includes only the explored trail and the integer counts that the exploration tests. It does not compare the untested current field. The history theorem reopens an old subset while retaining the same sampled past and all other deletions; it does not replace that past by a different exploration process.

## 2. Retain the deleted factors through the interpolation

For finite disjoint edge sets \(B,K\), finite-volume differentiation of a spin expectation with respect to one coupling gives

\[
\partial_sG_s(x,z)=\langle\sigma_x\sigma_z\sigma_u\sigma_v\rangle_s-G_s(x,z)G_s(u,v).
\]

GKS and the Lebowitz upper bound sandwich this derivative between zero and \(G_s(x,u)G_s(z,v)+G_s(x,v)G_s(z,u)\), also at repeated labels. Every interpolating coupling is bounded by the original \(B\)-deleted graph. Integration of the finitely many coupling changes therefore preserves that graph on both factors:

\[
G^B(x,z)-G^{B\cup K}(x,z)
\le J\sum_{uv\in K}\big[G^B(x,u)G^B(z,v)+G^B(x,v)G^B(z,u)\big].
\tag{HR1}
\]

This is first a finite free-graph inequality. Fixed-object exhaustion precedes division by \(G(x-z)>0\), and only then is the far endpoint sent to infinity. The existing native local IIC and fixed-shift ratio give

\[
a_B(x)-a_{B\cup K}(x)
\le J\sum_{uv\in K}\big[G^B(x,u)a_B(v)+G^B(x,v)a_B(u)\big].
\tag{HR2}
\]

No derivative of an infinite-volume limiting amplitude is used. Positivity of \(a_B(x)\) is unnecessary for this additive inequality. It is required exactly where a conditional IIC law or a relative potential is formed.

## 3. Exact exit summation removes the old window factor

For a finite observation domain \(S\ni x\), every edge of \(K\) must avoid \(E(S)\cup\partial_E S\). Thus neither endpoint of a \(K\)-edge can lie in \(S\), and no such edge is ever tested before exit. The two conditioned experiments use the same deterministic prefix family and the same parity count kernels.

The vacuum quotient \(q_B(K,L)\ge1\) comes from integrating nonnegative mixed derivatives of the finite zero-field spin log partition. It is not an FKG assertion for current zero-edge events. Comparing only the positive loss of the two normalized prefix probabilities gives the exact previously established inequality

\[
\operatorname{TV}(p^{B\cup K},p^B)
\le a_B(x)^{-1}\sum_\eta r_\eta^B
\left[a_{B\cup L_\eta}(v_\eta)-a_{B\cup K\cup L_\eta}(v_\eta)\right].
\tag{HR3}
\]

Applying HR2 to each child graph and using \(a_{B\cup L_\eta}(u)\le a_B(u)\) leaves a deleted covariance to sum. At each finite exterior endpoint \(u\), the ordinary finite-target first-exit decomposition is

\[
\sum_\eta r_\eta^B G^{B\cup L_\eta}(v_\eta,u)=G^B(x,u).
\tag{HR4}
\]

If \(u=v_\eta\), the source pair cancels and its residual correlation is one. The finite identity therefore includes the endpoint-coincidence terms. HR4 is not a far-endpoint asymptotic and has no flux loss. Inserting it before infrared domination gives precisely RD14. For \(B=\varnothing\), the bound is \(C|K|/(1+d(x,K))\), independent of the size of \(S\).

The tested integer counts have a product of Poisson factorial weights conditioned on the prescribed parity of each tested edge. Their hyperbolic normalizer is the same under both experiments. Different prefix records have disjoint supports, so appending those counts preserves, rather than merely bounds, the prefix TV. An exterior current configuration would not share this kernel and is not appended.

## 4. First-hit inequality and the complete revealed future

A source-at-infinity current is odd at its root and even at every other fixed vertex. This is a local parity statement. After each traversed odd edge is removed, the active endpoint retains the parity needed for continuation. The locally finite graph has finitely many edges in any finite box, so the resulting edge-simple trail leaves every finite box. This constructs the infinite record directly from the existing IIC measure.

The event of first hitting a fixed \(u\) is a disjoint union over countably many finite first-hit prefixes. For a finite collection of these prefixes, all tested edges fit into one finite graph with pair sources \(\{x,u\}\). Each prefix is a valid complete first-target exploration in that graph. Summing its positive unnormalized coefficient and exhausting gives at most \(G^B(x,u)\). Taking the supremum over finite collections avoids any exchange involving a nonlocal hitting event. Since the terminal amplitude is at most \(a_B(u)\),

\[
\mathcal Q_x^B(\tau_u<\infty)\le
G^B(x,u)a_B(u)/a_B(x).
\tag{HR5}
\]

For \(u=x\), the right side is exactly one. A finite union gives the potential for hitting \(V(K)\).

Stop the two compared backbones at their first visit to \(V(K)\). Domains \((x+\Lambda_M)\setminus V(K)\) give consistent, increasing first-exit observations of this stopped record. Their sigma-algebras generate the stopped record. Uniform finite-observation TV extends by finite-measure approximation to the generated sigma-algebra. On the non-hit event, that record already is the complete future. The two remaining hit probabilities are bounded by HR5. This proves RD20 without a nonlocal weak-limit passage. It also shows why the bound cannot extend to the entire current field: that field could directly inspect the forced zeros on the erased set.

The remote full-future corollary is understood only when \(a_K(x)>0\), now explicitly repeated in the final manuscript. When the remote potential is at most one half, HR2 itself supplies the required lower bound \(a_K(x)\ge1/2\). In the complementary case the trivial probability upper bound one gives the stated constant. No law conditioned on a null event is introduced.

## 5. Average with the original history before estimating

For a native first exit of \(\Lambda_R\), write \(H_\delta\) for all tested edges, \(X_\delta\) for the exit point and \(p_\delta=r_\delta a_{H_\delta}(X_\delta)\). The finite current factorization proves that the actual residual current law is the IIC rooted at \(X_\delta\), conditioned on the zero set \(H_\delta\). Bounded residual cylinder tests identify this conditional law; a monotone-class argument gives the full law. Thus the argument compares the true future conditional on the sampled history, not merely a process having the same single-step transition masses.

If \(K_\delta\subset H_\delta\cap K_0\) and \(B_\delta=H_\delta\setminus K_\delta\), multiply every relative potential in RD20 by \(p_\delta\) first. The two \(B_\delta\)-denominators leave a ratio \(a_H/a_B\le1\); the \(H_\delta\)-denominator cancels exactly. The numerator amplitudes are at most one. Consequently the average complete-future error is at most

\[
(J+2)\sum_{uv\in K_0}\big[S_u(R)+S_v(R)\big],\qquad
S_u(R)=\sum_\delta r_\delta G^{B_\delta}(X_\delta,u).
\tag{HR6}
\]

This cancellation is uniform in the size and geometry of the retained \(B_\delta\). It does not amount to a uniform deterministic comparison at each history.

## 6. Fixed-source concatenation and local parity transport

Restoring \(K_\delta\) into the \(H_\delta\)-deleted spin graph gives the exact high-temperature ratio with common cosh factors cancelled. Its denominator is at least the empty-subset term. For each fixed \(F\subset K_0\), the resulting numerator has residual source \(\{X_\delta,u\}\triangle\partial F\). Concatenating the removed odd trail, whose boundary is \(\{0,X_\delta\}\), gives the fixed source

\[
A(u,F)=\{0\}\triangle\{u\}\triangle\partial F.
\tag{HR7}
\]

The algorithm on this fixed-source current starts at the labelled point zero, may stop for lack of an available odd edge, and does not automatically stop at another source. In particular \(0\) need not belong to \(A(u,F)\). The event of exactly following a prescribed valid history remains defined and has its exact partition-factor weight. For fixed \(F\), these history events are disjoint and each forces an odd path outside \(\Lambda_R\). Only after this identification is the indicator \(F\subset K_\delta\) dropped. This justifies NH18 and preserves both the moving history law and the fixed finite source normalization.

At zero field the parity marginal of one current has weight \(t^{|\omega|}\). For any finite parity chain \(\gamma\) with \(\partial\gamma=A\), the exact finite-volume change of variables gives

\[
g_A E_{\mu^A}F(\omega)
=E_{\mu^0}\!\left[t^{|\gamma|-2|\omega\cap\gamma|}F(\omega\triangle\gamma)\right].
\tag{HR8}
\]

The density is a bounded positive finite-coordinate function, so cylinders pass by local convergence and equality extends to all nonnegative measurable parity tests. This statement changes parity; it does not assert an independent integer-current regeneration.

Choose \(\gamma=\gamma_{0u}\triangle F\), where the coordinate path \(\gamma_{0u}\) has at most \(3n\) edges in the old core. A path in \(\omega\triangle\gamma\) exiting \(\Lambda_R\) has, after its last changed edge, a path in \(\omega\) from one of at most \(3n+2m+1\) fixed core vertices. The original coefficient \(t^{|F|}\) cancels the possible \(F\)-part of the density bound, leaving at most \(t^{-3n}\). Summing the \(2^m\) fixed subsets and the \(2m\) endpoint occurrences yields precisely

\[
E_\delta\operatorname{TV}(\mathcal Q_{X_\delta}^{H_\delta},\mathcal Q_{X_\delta}^{B_\delta})
\le 2m(J+2)2^m t^{-3n}(3n+2m+1)\eta_0(R-n).
\tag{HR9}
\]

A rule depending also on the exact past tested counts is covered by refining each history with its common factorial count kernel. At fixed \(F\), the refined current events remain disjoint. Their full nonnegative count sum reproduces the same bound. No uniformity over a count cutoff is needed.

## 7. Single-current arm and the allowable core growth

Root freshly read the full relevant reflected-current construction and switching proof in Duminil-Copin–Panis, arXiv:2404.05700v2, section 2.2, Lemmas 2.3 and 2.4, as well as the needed definitions and elementary switch in section 2.1. The finite vacuum specialization has a direct all-strand involution: fold at one vertex plane, fix the plane counts and the folded total, choose a path reading only that total, and exchange the two half colors on that path. Only the two reflected root parities change. Every pair-source configuration has the folded plane connection. The finite folded vacuum probability is therefore the ordinary reflected two-point correlation.

For the original single-current positive support, a path stopped at its first plane hit is contained in that fold. For each of the six cube faces separately, pass the fixed cube-first-exit cylinder through a symmetric free exhaustion. All six bounds then concern the same native infinite-volume measure. The infrared bound gives \(\eta_0(r)\le6G(2re_1)\le C/(1+r)\). No simultaneous symmetry of a finite box about two distinct parallel planes, no infinite folded-event continuity and no double-current theorem is used in HR9.

For fixed \(n,m\), HR9 is \(O(R^{-1})\) and summable in logarithmic radius. For a complete old cube, \(|E(\Lambda_n)|=6n(2n+1)^2=24n^3+O(n^2)\). Thus \(n\le c(\log R)^{1/3}\), with \(24c^3\log2<1\), leaves a positive inverse-power margin after all lower-order terms in the prefactor are included. The logarithm of the prefactor in NH26 contains the necessary plus sign in the final revision. A polynomially large erased volume is not controlled by this bound.

## 8. Exact remaining obligation

The result controls the influence of a spatially old core after the actual average over the past. It does not supply a stationary law for a growth shell, a contraction between comparable scales or a scalar normalization recursion. In particular, the current radius and all intervening deleted edges can still affect the next shell at order one. The fallback flux bound in NH28 keeps the exact radial correlations but is only bounded under the available infrared estimate; no summable rate is inferred from it.

The fixed pure-power requirement still needs a finite real limit of \(\int_{N_0}^{N}(k_R-\kappa_0)\,dR/R\) at one fixed \(\kappa_0\in(2,5/2)\). The full field additionally needs a determining mixed-probe limit, a persistent non-Gaussian witness and the required OS and Möbius properties. HR9 supplies none of those missing implications by itself.

The proof is accepted with these boundaries. Root's full new-manuscript reads, the separately attributed interaction review, the exact final byte versions, retained native IIC input and the primary source scopes are recorded in the batch manifest. No mathematical executable, simulated current, finite-count truncation or fitted exponent was used.
