# Bounded slab likelihood from a boundary score

Research date: 2026-10-08. This note proves a weighted bound on the entire log likelihood observed on a complete physical slab. It gives reverse entropy bounds for the actual mixed finite-segment source, and bounded mutual slab densities for infinite admissible row changes satisfying an explicit weighted absolute-summability condition. The proof uses finite-region DLR disintegration and the established even-boundary common-mixture estimate. It never replaces a conditional susceptibility transported to another observed law by its matching-law expectation.

Sparse slab absolute continuity is already established in [sparse-shape-localization.md](../work/sparse-shape-localization.md) under a reflected quadratic-form condition. The new statement has a different sufficient condition and adds a bounded inverse density, reverse entropy, uniform convergence of log densities, and arbitrary signed critically dominated backgrounds. No comparison between the two sufficient conditions is asserted.

## Weighted statement

Let \(\kappa^0,\kappa^1\) be deterministic zero-field nearest-neighbor coupling fields on \(\mathbb Z^3\), with \(|\kappa_e^i|\le\beta=\beta_c\), differing only on the row of transverse bonds

\[
e_j=\{x_j,y_j\},\qquad
x_j=(0,0,j),\quad y_j=(1,0,j),\qquad
d_j=\kappa^1_{e_j}-\kappa^0_{e_j}.
\tag{1}
\]

A common lattice translation, coordinate permutation, or fixed spin gauge gives the corresponding statement for the folded twist rung row. Observe the complete physical slab

\[
\mathscr S_h=\sigma\{\sigma_{x,y,z}:|z|\le h\},\qquad
h\in\mathbb Z_{\ge0},\qquad
P_i=\mu_{\kappa^i}|_{\mathscr S_h}.
\]

Use the critical plus-boundary modulus \(m_c(r)=\langle\sigma_0\rangle^+_{B_r(0),\beta_c}\), including \(r=0\). Define

\[
w_h(j)=
\begin{cases}
1,&|j|\le h,\\
m_c(|j|-h-1),&|j|>h,
\end{cases}
\qquad
\Omega_h(d)=2\sum_{j\in\mathbb Z}|d_j|w_h(j).
\tag{2}
\]

**Theorem.** If \(\Omega_h(d)<\infty\), the actual canonical slab laws are mutually absolutely continuous. Their logarithmic density \(f=\log(dP_1/dP_0)\) satisfies

\[
\boxed{\quad
\operatorname*{ess\,osc} f\le\Omega_h(d),\qquad
\|f\|_{L^\infty(P_0)}\le\Omega_h(d),\qquad
e^{-\Omega_h(d)}\le\frac{dP_1}{dP_0}\le e^{\Omega_h(d)}.
\quad}
\tag{3}
\]

The same essential bounds hold relative to either equivalent law. Consequently,

\[
\boxed{\quad
D(P_1\Vert P_0),\ D(P_0\Vert P_1)
\le\min\left\{\Omega_h(d),\frac{\Omega_h(d)^2}{8}\right\},
\quad}
\tag{4}
\]

\[
\boxed{\quad
J(P_0,P_1)
\le\min\left\{\Omega_h(d),\frac{\Omega_h(d)^2}{4}\right\}.
\quad}
\tag{5}
\]

Here \(J\) is the sum of the two directed relative entropies. In particular both max-relative entropies, defined by the essential supremum of the corresponding log density, are at most \(\Omega_h(d)\).

## Finite-region conditional bound

First take a finitely supported increment \(d\), and interpolate through the admissible fields \(\kappa^u=\kappa^0+u(\kappa^1-\kappa^0)\), \(0\le u\le1\). Write \(X_j=\sigma_{x_j}\sigma_{y_j}\).

For an exterior row bond at distance \(a=|j|-h\ge1\) from the slab, take

\[
U_j=B_{a-1}(x_j)\cup B_{a-1}(y_j).
\]

This finite set is disjoint from the observed slab. Its external vertex boundary may meet the slab, as allowed in the finite DLR kernel. The established [even-boundary lemma](../work/even-response-bound.md#even-boundary-lemma), equations (5) and (7), gives

\[
\operatorname{osc}_{b}\gamma_{U_j,\kappa^u}^{b}(X_j)
\le2\phi_{U_j,c}^{\mathrm w}(x_j,y_j\leftrightarrow\partial U_j)
\le2m_c(a-1).
\tag{6}
\]

The final bound uses the inclusion of the radius-\(a-1\) ball around either endpoint and ferromagnetic domain monotonicity in the upper comparison model. Both endpoints must reach the common boundary cluster in the even-boundary event; bounding this event by either single connection gives the constant two in (6). The generic two-site support union bound would be twice as large and is not the input used here.

The use of the complete slab creates no new conditioning theorem. Since \(\mathscr S_h\subset\sigma(\sigma_{U_j^c})\), the ordinary finite-region DLR equation and tower property give

\[
\mathbb E_{\mu_{\kappa^u}}[X_j\mid\mathscr S_h]
=\mathbb E_{\mu_{\kappa^u}}
\left[\gamma_{U_j,\kappa^u}^{\sigma_{\partial U_j}}(X_j)
\mid\mathscr S_h\right].
\tag{7}
\]

For fixed \(u,j\), every value of the finite boundary kernel in (7) lies in one deterministic interval of length at most \(2m_c(a-1)\), uniformly over all prescribed boundary assignments. Averaging the hidden boundary samples preserves that interval. Thus the essential oscillation of the conditional expectation across slab configurations has the same bound. For \(|j|\le h\), \(X_j\) is slab measurable and its oscillation is at most two.

For the finite score \(A_d=\sum_jd_jX_j\), summing these bounds proves

\[
\operatorname*{ess\,osc}
\mathbb E_{\mu_{\kappa^u}}[A_d\mid\mathscr S_h]
\le\Omega_h(d),\qquad 0\le u\le1.
\tag{8}
\]

No covariance comparison in a pinned infinite half-space was used. The same proof works on finite free graphs or free cylinders extended with independent spins and zero omitted couplings: the finite sets \(U_j\) may then be taken in the full cubic lattice, with the same critical comparison balls.

## Finite likelihood and entropy

For this finite source the canonical state is the bounded tilt

\[
\frac{d\mu_{\kappa^u}}{d\mu_{\kappa^0}}
=\frac{e^{uA_d}}{\mu_{\kappa^0}(e^{uA_d})}.
\]

Fix a regular conditional law of the complete configuration given the slab under \(\mu_{\kappa^0}\). Define

\[
K_u=\log\mathbb E_{\mu_{\kappa^0}}
[e^{uA_d}\mid\mathscr S_h],\qquad
\Phi(u)=\log\mu_{\kappa^0}(e^{uA_d}).
\]

Boundedness of \(A_d\) gives versions differentiable for every real \(u\), with

\[
\log\frac{dP_u}{dP_0}=K_u-\Phi(u),\qquad
\partial_u K_u=
\mathbb E_{\mu_{\kappa^u}}[A_d\mid\mathscr S_h].
\tag{9}
\]

One may first impose (7)–(8) for the countably many rational parameters and the finitely many source bonds, intersect their full-measure sets, and then use continuity of the bounded conditional exponential to obtain the common versions needed in (9). Finite-source tilted slab laws are equivalent, so these null sets can all be measured under \(P_0\). In particular, for two slab configurations in a common full-measure set, the difference of their derivatives in (9) is bounded by \(\Omega_h(d)\) throughout the interpolation.

Integrate (9) from zero to one. The deterministic \(\Phi\) disappears from the difference between two observed configurations, giving \(\operatorname*{ess\,osc}f\le\Omega_h(d)\). Since \(\mathbb E_{P_0}e^f=1\), the interval of essential values of \(f\) contains zero. Hence \(\|f\|_\infty\le\Omega_h(d)\), proving (3) for finite increments.

The signed-measure estimate for a bounded test function gives

\[
J(P_0,P_1)=(P_1-P_0)(f)
\le\operatorname*{ess\,osc}(f)\operatorname{TV}(P_0,P_1)
\le\Omega_h(d).
\tag{10}
\]

Hoeffding's scalar bound applied to \(f\) under \(P_0\), using \(\mathbb E_{P_0}e^f=1\), gives

\[
D(P_0\Vert P_1)=-P_0f
=\log P_0e^{f-P_0f}\le\Omega_h(d)^2/8.
\]

Apply the same bound to \(-f\) under \(P_1\), for which \(P_1e^{-f}=1\), to obtain the other entropy direction. Combining with (10) proves (4)–(5).

## Infinite admissible profile

Suppose now that \(\Omega_h(d)<\infty\), and truncate the changed row to increasing finite sets \(F_n\uparrow\mathbb Z\). Let \(\mu_n\) be the canonical law with these finitely many couplings changed, let \(P_n\) be its complete slab marginal, and write \(f_n=\log(dP_n/dP_0)\).

For \(m\ge n\), the two truncated backgrounds differ on \(F_m\setminus F_n\). Both backgrounds and their interpolation are still admissible. Applying the finite theorem with the modified baseline \(\mu_n\) proves

\[
\boxed{\quad
\|f_m-f_n\|_{L^\infty(P_0)}
\le2\sum_{j\in F_m\setminus F_n}|d_j|w_h(j)
\le2\sum_{j\notin F_n}|d_j|w_h(j)\longrightarrow0.
\quad}
\tag{11}
\]

Here the log-density chain rule is legitimate because all finite-source slab laws are equivalent to \(P_0\). Thus \(f_n\) converges in \(L^\infty(P_0)\) to a bounded real function \(f\), and \(e^{f_n}\) converges uniformly in the essential sense to \(e^f\). The latter has mean one. Consequently \(P_n\) converges in total variation to the law \(e^fP_0\), with an inverse density bounded by \(e^{\Omega_h(d)}\).

The full deterministic fields of \(\mu_n\) stabilize locally to \(\kappa^1\). The established local-stability and critical signed uniqueness theorem identifies their finite-spin marginal limit as \(\mu_{\kappa^1}\). The two slab limits therefore agree on every finite observed spin set and hence on the complete slab sigma-algebra. This identifies \(e^fP_0=P_1\). Passing the essential oscillation bound to the uniform log-density limit and applying the same information inequalities proves (3)–(5) for the infinite profile.

No global density between the two complete-configuration laws was constructed or needed. Equation (11) is a uniform observed log-density estimate, not merely convergence of finitely many observed moments.

## Actual finite segment and mixed source

Return to the straight twist, with \(E_j=2\beta\alpha_{q_j}\), and use the notation of [mixed-slab-entropy.md](../work/mixed-slab-entropy.md). Let \(N\ge1\), \(0\le h<N\), \(n=N-h\), \(p=2h+1\), and

\[
M_n=\sum_{j=1}^{n}m_c(j-1).
\tag{12}
\]

Let \(P_s,P_t\) be the complete slab laws for the uniform finite segment amplitudes \(s,t\in[0,1]\). Let \(Q_{s,t}^{\,r}\) be the actual finite source with amplitude \(s\) on the negative exterior block, \(t\) on the positive exterior block, and \(r\in[0,1]\) on the central block. All sources vanish outside \([-N,N]\); these are finite-segment laws, not the homogeneous infinite-line family.

The actual coupling increment for an amplitude change \(a\) has magnitude \(2\beta|a|\). Therefore the three comparison budgets are

\[
\begin{aligned}
\Omega(P_s,P_t)&=4\beta|t-s|(p+2M_n),\\
\Omega(P_s,Q_{s,t}^{\,r})&=4\beta\big[p|r-s|+|t-s|M_n\big],\\
\Omega(P_t,Q_{s,t}^{\,r})&=4\beta\big[p|r-t|+|t-s|M_n\big].
\end{aligned}
\tag{13}
\]

Each pair satisfies (3)–(5) with the displayed budget. In particular, for the actual midpoint mixed law \(Q_{s,t}=Q_{s,t}^{\,(s+t)/2}\), both endpoint comparisons have the same budget

\[
\boxed{\quad
\Omega_{\rm mix}=|t-s|(2\beta p+4\beta M_n).
\quad}
\tag{14}
\]

Thus both reverse divergences \(D(P_s\Vert Q_{s,t})\), \(D(P_t\Vert Q_{s,t})\), as well as the outgoing directions, are bounded by \(\min\{\Omega_{\rm mix},\Omega_{\rm mix}^2/8\}\). The complete slab likelihood ratios themselves are bounded in both directions. Equation (13) also covers the literal one-sided unit-strength choices \((s,t,r)=(0,1,0)\) and \((0,1,1)\).

There is an explicit sublinear modulus. For every integer \(1\le R\le n\), monotonicity and \(m_c\le1\) give

\[
M_n\le R+n\,m_c(R),\qquad
\frac{M_n}{n}\le n^{-1/2}+m_c(\lfloor\sqrt n\rfloor)
\longrightarrow0.
\tag{15}
\]

The second inequality uses \(R=\lfloor\sqrt n\rfloor\). Consequently all three budgets in (13) are \(o(N)\), uniformly over \(s,t,r\in[0,1]\), whenever \(h=o(N)\). This gives subextensive reverse mixed-state entropy at fixed unit amplitude, including a single complete plane. It does not give a logarithmic bound or a positive limiting affinity at that amplitude.

## Sparse full-strength consequence and scope

For a fixed slab and any \(\varepsilon>0\), choose increasing positive source heights \(k_j>h\), indexed by \(j\ge1\), so that

\[
m_c(k_j-h-1)\le\frac{\varepsilon}{4\beta}\,2^{-j}.
\tag{16}
\]

The established decay \(m_c(r)\to0\) permits this choice. Flip the straight background rung from \(-\beta\) to \(+\beta\) at every \(k_j\), and nowhere else. Then \(\Omega_h\le\varepsilon\), so the complete slab laws have bounded mutual densities, and both relative entropies are at most \(\varepsilon^2/8\). Meanwhile \(\sum_j|d_{k_j}|^2=\infty\), so the [line-coupling equivalence theorem](../work/line-coupling-equivalence.md) proves that the two complete-configuration Gibbs laws are mutually singular.

The point is the strengthened observed density conclusion under (2), rather than the already known possibility of sparse slab absolute continuity. Arbitrary signs and inhomogeneous admissible baselines are allowed in the weighted theorem. The condition \(\Omega_h(d)<\infty\) is sufficient; necessity is not asserted.

The full-strength homogeneous infinite-line shift is not covered unless its corresponding weighted series converges, and no such convergence has been proved. Likewise, the finite-segment estimate (13) does not identify the infinite-segment likelihood or the Perron overlap. The transported conditional susceptibility in the exact endpoint entropy identity remains present; the present argument controls observed log likelihoods through finite-region boundary oscillation rather than deleting or estimating that susceptibility pointwise.

## Review

The even-boundary common-mixture theorem, critical canonical-state stability, and line-coupling singularity theorem are used as established inputs. The coordinating lattice-response author independently proposed the infinite weighted-profile extension and checked the entropy normalization. The separate [independent actual-file review](slab-boundary-score-entropy-review.md) passed all sixteen equations and their scope in this source and its canonical version, including the finite-region DLR/tower mechanism, even-boundary constant, common conditional versions, both entropy directions, uniform log-density limit, and finite-cylinder zero-coupling extension. No navigation file, numerical scan, or commit was changed by this branch.

## Canonical promotion check

The source author subsequently read the complete promoted [canonical theorem](../work/slab-boundary-score-entropy.md) and compared it with this source. All sixteen equations, hypotheses, proof steps, constants, and scope qualifications are preserved exactly, including the explicit \(j\ge1\) indexing in the sparse example. The only promotion changes are the four dependency-link paths and the review-attribution paragraph. Author equivalence status: passed, with no correction required. The separate independent actual-file audit linked above also passed both completed versions. This promotion check added only this backlink and status; it made no canonical edit, repeated numerical check, navigation change, or commit.
