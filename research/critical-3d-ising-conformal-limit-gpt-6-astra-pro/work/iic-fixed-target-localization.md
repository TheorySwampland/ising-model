# Fixed-target localization for one current IIC with a vacuum

Written 2026-10-07, unit **Ising 3.3.1**. Research checkpoint: [`fe57bfc53363cba0fb62087e1971d67d8dead930`](https://github.com/TheorySwampland/ising-model/commit/fe57bfc53363cba0fb62087e1971d67d8dead930). The original non-Gaussian conformal scaling-limit problem remains open.

For the prescribed three-dimensional critical free Ising state, a local switching comparison proves the global fixed-target identity for **one original current IIC plus an independent sourceless current**. The proof requires no assumed two-point power law. It also gives localization uniform in the finite remote partner, convergence of every fixed finite list of global membership indicators, and an optional inverse-radius return bound from this unit's existing reflected-current theorem. The finite one-visit identity and the reflection mechanism are inherited. No bibliographic priority claim is made.

## 1. Model and conclusions

All currents use the same zero-field nearest-neighbor critical coupling on `Z^3`, with finite free boxes exhausted first. Let `G(a,b)` be the prescribed infinite-volume spin two-point function, `mu_A` the original single-current law with even source set `A`, and `mu_{x infinity}` the local IIC law of Panis's Theorem 3.1. Write

\[
 Q^{A,B}=\mu_A\otimes\mu_B,
 \qquad Q^{x\infty,0}=\mu_{x\infty}\otimes\mu_\varnothing.
 \tag{IF1}
\]

Connections under `Q` are in the support of the **sum** of its two displayed currents. The law `Q^{x infinity,0}` is distinct from a product of two IIC currents. Every box radius below is a positive integer, with `Lambda_R={z: ||z||_infinity <= R}`.

Fix distinct vertices `x,y`. For all sufficiently large `R`, define

\[
 A_R^{xy}=\{x\leftrightarrow y\text{ using edges wholly in }\Lambda_R\},
 \qquad A^{xy}=\bigcup_R A_R^{xy},
 \qquad
 e_{xy}(R)=\mu_{xy}(C_x\not\subset\Lambda_R).
 \tag{IF2}
\]

The component in `e_{xy}` belongs to the **single short-source current**. It is not the component of the two-current union. The fixed short-source component is finite almost surely, and hence `e_{xy}(R)` tends to zero; a direct finite-box justification is given in Section 3.

**Theorem.** In the above state the following statements hold.

For every finite partner `p` distinct from `x,y`, put

\[
 c_p^{xy}=\frac{G(x,y)G(y,p)}{G(x,p)}\in(0,1].
\]

Then

\[
 Q^{xp,0}(A^{xy})=c_p^{xy},
 \qquad
 Q^{xp,0}(A^{xy}\setminus A_R^{xy})
 \le c_p^{xy}e_{xy}(R)\le e_{xy}(R).
 \tag{IF3}
\]

In particular the last localization error tends to zero **uniformly over all finite partners** `p` distinct from `x,y`. For the IIC law,

\[
 \boxed{Q^{x\infty,0}(A^{xy})=G(x,y),}
 \qquad
 \boxed{Q^{x\infty,0}(A^{xy}\setminus A_R^{xy})
 \le G(x,y)e_{xy}(R).}
 \tag{IF4}
\]

For each fixed finite set `F` of target vertices, the law of

\[
 \bigl(\mathbf1_{\{x\leftrightarrow y\}}\bigr)_{y\in F}
 \quad\text{under }Q^{xp,0}
\]

converges in total variation, as `|p|` tends to infinity, to the corresponding law under `Q^{x infinity,0}`. This is convergence on the finite space of target membership vectors.

There is a constant `C` depending only on the fixed critical model such that, whenever `x,y in Lambda_H` and `R >= 4H+4`,

\[
 G(x,y)e_{xy}(R)\le\frac C R,
 \qquad
 Q^{x\infty,0}(A^{xy}\setminus A_R^{xy})\le\frac C R.
 \tag{IF5}
\]

The rate in (IF5) is an optional consequence of an already published reflected-current bound. The qualitative assertions (IF3)–(IF4) and finite-list convergence do not depend on it.

Finally, if `C_x` now denotes the root component in the **IIC-plus-vacuum total current**, every fixed finite `F` satisfies

\[
 \boxed{E_{Q^{x\infty,0}}|C_x\cap F|=\sum_{y\in F}G(x,y).}
 \tag{IF6}
\]

The term for `y=x` is one. This is a finite-set first-moment identity and includes no asymptotic mass-growth claim.

## 2. Finite local switching with every normalizer retained

Let `L` be a finite **free box** containing `Lambda_{R+1}` and `x,y,p`. All source partitions below are positive. Let `Z_L^A` be the single-current partition with source set `A`, so `G_L(a,b)=Z_L^{ab}/Z_L^0`. The switching lemma gives

\[
 \boxed{Q_L^{xp,0}(A_R^{xy})
 =c_{L,p}^{xy}Q_L^{xy,yp}(A_R^{xy}),
 \qquad
 c_{L,p}^{xy}=\frac{G_L(x,y)G_L(y,p)}{G_L(x,p)}.}
 \tag{IF7}
\]

Here is the complete source-event check. Switching source sets `xy` and `yp` produces symmetric difference `xp` and an empty second source set. Its indicator on the latter side is `y <-> p` in the total current. On that side the first current already connects `x` to `p` in the finite graph. Thus `A_R^{xy}` forces the switching indicator. The local event depends only on the total current, which is unchanged by switching. Equality of the unnormalized masses followed by division by `Z_L^{xp} Z_L^0` proves (IF7).

At fixed total integer current, one can equivalently label its edge copies and switch their color allocations. No color-specific component, chosen backbone, mark, or pairing is treated as an invariant of that switch. The required invariant is only the displayed local total-current event.

The target in (IF7) consists of a short `xy` current and a second, generally **long**, `yp` current. If the entire `x` component of the short current stays inside `Lambda_R`, finite-graph parity forces it to contain `y`, and it supplies an `x-y` path inside that box. The second current can only add union edges. Therefore

\[
 c_{L,p}^{xy}
 \left[1-\mu_{L,xy}(C_x\not\subset\Lambda_R)\right]
 \le Q_L^{xp,0}(A_R^{xy})\le c_{L,p}^{xy}.
 \tag{IF8}
\]

GKS applied to `sigma_x sigma_y` and `sigma_y sigma_p` gives `0 < c_{L,p}^{xy} <= 1`. This proves the inequality with the actual source normalizer. In particular, (IF8) does not attempt to bound the whole two-current target support by the short-current support. It bounds failure of local connection using one sufficient short-current path.

## 3. Short-source finiteness and the free-box limit

The escape event in (IF8) is local. A path witnessing departure from `Lambda_R` can be stopped at its first crossing of the boundary, so the event depends only on the finite set of edges in and incident to that box. The assumption `Lambda_{R+1} subset L` includes every such edge.

For completeness, fix a finite nearest-neighbor path `gamma_xy` between `x` and `y`. For all sufficiently large free boxes containing that path, GKS gives

\[
 G_L(x,y)\ge g_{xy}:=(\tanh\beta_c)^{|\gamma_{xy}|}>0.
\]

The source-current/FK coupling in Panis v1 Proposition 2.5 bounds the increasing short-current escape event by critical FK conditioned on `x <-> y`. Free-domain monotonicity then gives

\[
 \mu_{L,xy}(C_x\not\subset\Lambda_R)
 \le\frac{\phi_{L,\beta_c}^{\rm free}
 (x\leftrightarrow\Lambda_R^c)}{G_L(x,y)}
 \le\frac{\phi_{\beta_c}(x\leftrightarrow\Lambda_R^c)}{g_{xy}}
 \longrightarrow0.
 \tag{IF9}
\]

Critical FK has no infinite cluster in this model: this is Panis Theorem 5.1, which recalls the continuity theorem. The bound (IF9) is uniform over the outer free boxes after the fixed path has been included. Its source `xy` is fixed; no uniform long-source return estimate is assumed.

Now keep `x,y,p,R` fixed and exhaust the lattice by finite free boxes `L`. Only local current events and spin normalizers occur in (IF8), so their usual fixed-source limits give

\[
 c_p^{xy}[1-e_{xy}(R)]
 \le Q^{xp,0}(A_R^{xy})\le c_p^{xy}\le1.
 \tag{IF10}
\]

The same local passage in (IF9) proves `e_{xy}(R) -> 0`. Nothing in this step passes a global component law through local weak convergence.

For a fixed `p`, let `R` increase in (IF10). The events increase to existence of a finite connection path. Continuity from below gives the first equality in (IF3), and subtracting (IF10) from that equality proves the uniform return bound in (IF3). Thus the familiar global finite-partner one-visit identity can be recovered within this local argument, without first passing a nonlocal event through the outer-box limit.

## 4. Identify the IIC value using only regular remote points

To identify the limiting value, it is enough to choose **one** suitable escaping sequence. No all-direction two-point ratio estimate is required as an input.

Panis v1 Definition 5.2, property P2, and Theorem 5.3 apply for `d >= 3`. At criticality they provide unbounded dyadic radii `r_j` with uniform regularity constants. Choose `p_j=2 r_j e_1`. For the fixed `x,y`, both translated vectors `p_j-x` and `p_j-y` eventually lie in the regular annulus `Ann(r_j/2,8r_j)`. P2 gives

\[
 \left|\frac{G(y,p_j)}{G(x,p_j)}-1\right|
 \le \frac{C|x-y|}{|p_j-x|}\longrightarrow0.
 \tag{IF11}
\]

Only this regular subsequence is used for the ratio. Keep `R` fixed and send `j` to infinity in (IF10). Panis Theorem 3.1 gives convergence for the local two-current event `A_R^{xy}`, with the same IIC law regardless of how the remote partner escapes. Therefore

\[
 G(x,y)[1-e_{xy}(R)]
 \le Q^{x\infty,0}(A_R^{xy})\le G(x,y).
 \tag{IF12}
\]

Finally increase `R`. Continuity from below proves the first equality in (IF4), and subtraction proves its return estimate. The limit order is finite free outer box first; the regular escaping source second for each fixed observation box; observation radius last.

The role of the regular subsequence is only to determine the number in (IF12). It does not change the IIC law or restrict the all-manner local convergence subsequently used for finite target lists. This proof imports neither an all-scale quantitative mixing rate nor an interpretation of a printed all-direction gradient prefactor.

## 5. Every fixed finite target list

Let `F subset Z^3 minus {x}` be fixed and finite, and consider partners `p` outside `F union {x}`. Write `B_F` for the vector of global membership indicators and `B_{F,R}` for the vector of their within-box versions. If `R` contains all the targets, a union bound and (IF3)–(IF4) imply

\[
 \begin{aligned}
 &\operatorname{TV}\!\left(
 \mathcal L_{Q^{xp,0}}(B_F),
 \mathcal L_{Q^{x\infty,0}}(B_F)\right)\\
 &\quad\le \eta_{p,F}(R)
 +\sum_{y\in F}\bigl(c_p^{xy}+G(x,y)\bigr)e_{xy}(R)
 \le\eta_{p,F}(R)+2\sum_{y\in F}e_{xy}(R),
 \end{aligned}
 \tag{IF13}
\]

where `eta_{p,F}(R)` is the TV distance between the two laws of `B_{F,R}`. For fixed `F,R`, that vector takes values in a finite space and every event of the vector is a local current event. Panis's local IIC theorem hence gives `eta_{p,F}(R) -> 0` along every escaping choice of `p`. Taking that limit first, then increasing `R`, proves the finite-list assertion. If `x in F`, its coordinate is the constant one and can be restored afterward.

Linearity of expectation applied to these finite indicators proves (IF6). Neither this step nor (IF13) asserts total-variation convergence of a full infinite current or its entire component.

## 6. Optional inverse-radius localization from the existing reflected screen

This section uses this unit's published [native-component-finite-volume-localization.md](native-component-finite-volume-localization.md), Section 2, (14). In a finite reflection-symmetric free graph, with `x,y` strictly on the same side of the fixed vertex plane `B`, that result states

\[
 G_L(x,y)\,Q_L^{xy,0}(C_x\cap B\ne\varnothing)
 \le 2G_L(x,\theta y).
 \tag{IF14}
\]

The component in (IF14) is the augmented short-source component. The theorem already retains its full source normalization and supplies the finite reflected calculation; no signed-boundary pointwise inequality is added here.

Fix integer `R >= 4H+4` with `x,y in Lambda_H`. For each of the six coordinate planes `z_i=epsilon R`, let `theta_{i,epsilon}` be its lattice reflection. Define `E_{i,epsilon}` to be the event that `x` has a path **wholly within** `Lambda_R` to that face. This is a fixed finite-edge cylinder.

For this one face, choose finite free boxes symmetric about its plane and eventually containing `Lambda_{R+1}`, the sources, and their reflection images. The event `E_{i,epsilon}` implies a hit of the finite graph's fixed plane, so (IF14) applies to it as an upper bound. Exhaust these boxes while keeping the face, sources, and cylinder fixed. Spin and local-current convergence yield

\[
 G(x,y)\,Q^{xy,0}(E_{i,\varepsilon})
 \le 2G(x,\theta_{i,\varepsilon}y).
 \tag{IF15}
\]

This limit is performed separately for each face. Each exhaustion reaches the same prescribed infinite free law, and only then are the six estimates summed. There is no identification of six different finite free-box experiments and no torus passage.

If the single short-source component leaves `Lambda_R`, a path stopped just before its first exit witnesses at least one of the six events. Adding an independent vacuum only enlarges support. Consequently

\[
 \begin{aligned}
 G(x,y)e_{xy}(R)
 &\le G(x,y)\sum_{i,\varepsilon}
 \mu_{xy}(E_{i,\varepsilon})\\
 &\le 2\sum_{i,\varepsilon}G(x,\theta_{i,\varepsilon}y)
 \le\frac C R.
 \end{aligned}
 \tag{IF16}
\]

For the last step, every reflected separation is at least `2R-2H` in one coordinate, and the native three-dimensional infrared upper bound is `G(a,b) <= C/(1+|a-b|)`. Combining (IF16) with (IF4) proves (IF5). For comparison, (IF3) also gives the finite-partner estimate

\[
 Q^{xp,0}(A^{xy}\setminus A_R^{xy})
 \le 2\frac{G(y,p)}{G(x,p)}
 \sum_{i,\varepsilon}G(x,\theta_{i,\varepsilon}y)
 \le\frac{C}{R\,G(x,y)}.
 \tag{IF17}
\]

The last inequality uses `c_p^{xy} <= 1`; it is uniform in `p` with `x,y` fixed. No all-direction ratio limit is used.

The new 3.3.3 [growing-odd-source-factorization.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-odd-source-factorization.md), (GO9), is a related alternative: its direct single-current reflection has coefficient one in place of the coefficient two inherited in (IF16). That improvement is not a dependency of the theorem here. Neither GO3 nor GO5 is used in the qualitative proof.

## 7. Attribution, versions, and research boundary

The original unit already records the augmented identity under its two-sided power-law hypothesis `c(1+|z|)^(-p) <= G(0,z) <= C(1+|z|)^(-p)`, `1 < p <= 3/2`: see [original-iic-mass.md](../../critical-3d-ising-conformal-limit/work/original-iic-mass.md), its hypothesis (H) and discussion after (3), and [iic-bridge-growth.md](../../critical-3d-ising-conformal-limit/work/iic-bridge-growth.md), the opening of its union occupation section. The latter explicitly states that its augmented localization is justified under (H). Existing one-visit and source-occupation identities are not being claimed as new. The addition here is the proof of (IF3)–(IF4) without that extra power-law hypothesis for the augmented fixed-target event.

The precise primary object is in Romain Panis, [arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Proposition 3.2(ii), equation (3.10): it concerns one IIC with one independent vacuum. That proposition starts with `d >= 4`, and its following discussion gives a dimension-three extension under `|z|G(0,z) -> 0`. Part (i) is one-endedness and is a different assertion. The locality warning is footnote 13, immediately after (6.5) in Section 6. The proof above obtains the needed uniform fixed-target localization through a **fixed short-source** law.

In the separately checked [v2](https://arxiv.org/html/2406.15243v2), the same identity and dimensional discussion appear in Proposition 3.3(ii), still (3.10). Its coupling is Proposition 2.6, and the locality warning is footnote 12; Theorem 3.1 retains its number. The proof here uses v1 Proposition 2.5, Theorem 3.1, Theorem 5.1, Definition 5.2 P2 and Theorem 5.3 as its explicitly located primary inputs. The finite switching convention is also given by Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Lemma 3.3 and (3.6)–(3.10).

The fixed targets in this note do not provide estimates for a number of targets growing during the limit. The finite-list TV is not full-component or full-current TV. The argument gives no one-endedness conclusion, no intersection or avoidance theorem for two independent IICs, no macroscopic variance-capture lower bound on the sequentially deleted domains, and no critical non-Gaussian fourth-defect lower bound. The original unit's original-single-IIC mass and two-IIC end results retain their separate hypotheses. Fixed pure-power normalization, uniqueness of the full field limit, non-Gaussianity, and full conformal covariance remain open obligations.

## 8. Verification and reproducible sources

The [source record](../input/sources/iic-fixed-target-localization.json) identifies the pinned repository inputs and primary locations. The [independent review](review-iic-fixed-target-localization.md) examines the finite source-event switch, normalization, free-box order, regular-subsequence argument, finite-list TV, and reflected rate. The [exact finite checker](../checks/check_iic_fixed_target_localization.py) is separate validation of finite identities. Finite enumeration, file hashes, and review labels are not inputs to the infinite-volume proof.
