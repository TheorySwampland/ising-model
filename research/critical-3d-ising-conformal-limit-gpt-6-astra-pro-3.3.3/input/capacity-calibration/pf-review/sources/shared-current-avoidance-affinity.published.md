# Shared sourced-current avoidance and the remaining augmented collision budget

Research date: 2026-10-08 UTC. Unit identity: **Ising 3.3.3**. This is a scratch continuation draft, not a numbered repository batch. Author: `foundation_audit`; the exact replay is separately implemented by the research lead. Neither author is an independent reviewer of this draft.

## 1. Finite result and its limit

For the unchanged positive-source Ising current mixture, let `delta` be the physical two-sourced-current meeting probability and let `A` be the collision probability of **two independent complete sourced-plus-vacuum components**. The old exact augmentation formula expresses `1-delta` as the independent noncollision measure weighted by a squared partition ratio. This note identifies the square-root weight as a third, actual experiment: two complete components sharing the first **sourced** current.

The identification holds for the entire ordered disjoint-component subprobability law, not just its mass. If `nu_2`, `nu_3`, and `nu_4` denote the physical two-current, shared-source three-current, and independent four-current avoidance laws defined below, then

\[
\boxed{\nu_3(S,T)=\sqrt{\nu_2(S,T)\nu_4(S,T)}}.
\tag{SC1}
\]

Consequently, writing `rho` for the shared-source collision probability and `epsilon_C=rho-delta`,

\[
\boxed{A=\delta+2\epsilon_C-\mathcal D_C,\qquad
\mathcal D_C\ge \frac{\epsilon_C^2}{1-\delta}\ge0}
\quad(\delta<1).
\tag{SC2}
\]

The extra event `epsilon_C` is not paid by the fourth defect in this note. Equation SC2 is a finite comparison with that event retained, not a proof of the existing open bound `A<=2 delta`, of an averaged original-graph prediction budget, or of the non-Gaussian conformal scaling limit. The exact representation does not require the new TC coefficient-positivity theorem; it results from complete-component factorization on the original source law. The TC continuation prompted this application but is not a hidden additional hypothesis.

## 2. Currents, physical marks, and internal component weights

Let `G` be a finite graph with zero field and finite couplings `J_e>=0`. Write `G[U]` for an induced graph, abbreviate its vacuum current partition function by

\[
 Z_U=\sum_{\partial n=\varnothing\ {\rm on}\ G[U]}\omega_U(n),
 \qquad \omega_U(n)=\prod_{e\in E(U)}\frac{J_e^{n_e}}{n_e!},
 \qquad Z_\varnothing=1.
\tag{SC3}
\]

All components in this note use the **full positive support** `{e:n_e>0}`. They do not use only odd edges. Fix a nonzero vector `w>=0`, set `X=sum_x w_x sigma_x`, and put

\[
 V=E_GX^2>0,\quad
 V_U=E_{G[U]}\Big(\sum_{x\in U}w_x\sigma_x\Big)^2,
 \quad V_\varnothing=0,\quad
 \delta=\frac{3V^2-E_GX^4}{2V^2}.
\tag{SC4}
\]

The physical ordered mark law is

\[
 \pi_w(a,b)=\frac{w_aw_b G_G(a,b)}V.
\tag{SC5}
\]

An ordered pair is sampled with this law, then its current has boundary `{a} triangle {b}`. If `a=b`, the boundary is empty but the actual marked vertex `a` remains. Terms with zero source weight or zero pair correlation have zero mass and are omitted. Equivalently, the joint mark/current law is the unnormalized expression `w_a w_b omega(n)/(V Z_G)` on its source sector; this expression introduces no division by a zero pair correlation.

For nonempty `U`, define the full internal marked-component weight

\[
 B_w(U)=\sum_{a,b\in U}w_aw_b
 \sum_{\substack{\partial m_1=\{a\}\triangle\{b\}\\
                  \partial m_2=\varnothing\ \text{on }G[U]}}
 \omega_U(m_1)\omega_U(m_2)
 1_{\{C_a(m_1+m_2)=U\}},
 \qquad B_w(\varnothing)=0.
\tag{SC6}
\]

This definition retains all ordered repeated marks. It can vanish on a disconnected set or on a set carrying no source weight; such terms cause no difficulty.

Let `Q_w` be the original experiment with `(n_1:a triangle b, n_2:empty)` on `G`, the two currents conditionally independent, and mark law SC5. Its complete marked component is `C=C_a(n_1+n_2)`. Its distribution satisfies

\[
 q(S):=Q_w(C=S)=\frac{B_w(S)Z_{G\setminus S}^2}{VZ_G^2}.
\tag{SC7}
\]

Here and below `Z_{G\setminus S}` means `Z_{V(G)\setminus S}`. To prove SC7, condition on the complete component. Both currents are zero on every edge leaving `S`. The two marks lie in `S`; for distinct marks this follows from the first current's source parity, and for repeated marks it follows from the retained physical root. The first current inside has the given pair boundary, the second is vacuum, and both exterior currents are vacuum. Summing the interior produces `B_w(S)`, and summing the two independent exterior currents gives `Z_{G\setminus S}^2`. Conversely these pieces glue to exactly the component event. In particular,

\[
 Z_U^2V_U=\sum_{\varnothing\ne S\subseteq U} B_w(S)Z_{U\setminus S}^2.
\tag{SC8}
\]

This recurrence and SC7 are old inputs from the source-averaged transfer and cyclic-augmentation notes; they are restated to specify the normalization.

## 3. Three actual avoidance laws

Each of the following experiments first samples two independent ordered pairs `(a,b)` and `(c,d)` with law SC5. The physical marks are never resampled after observing a component.

**Two currents.** Sample independent `n_1` with boundary `a triangle b` and `n_3` with boundary `c triangle d`. Put

\[
 S_2=C_a(n_1+n_3),\qquad T_2=C_c(n_1+n_3).
\]

These two complete components are disjoint exactly on physical nonmeeting. The fixed-source four-point switching identity, including repeated mark occurrences, gives

\[
 -\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
 =2G_G(a,b)G_G(c,d)
   P^{a\triangle b,c\triangle d}(a\leftrightarrow c).
\]

Contracting all four labels against `w` therefore identifies the meeting probability as `delta`. Define `nu_2(S,T)=P(S_2=S,T_2=T,S_2 cap T_2=empty)`. For disjoint nonempty `S,T`, with `R=G\setminus(S cup T)`,

\[
 \boxed{\nu_2(S,T)=\frac{B_w(S)B_w(T)Z_R^2}{V^2Z_G^2}.}
\tag{SC9}
\]

Indeed, both currents vanish on all edges leaving either component. On `S`, their sectors are `(a triangle b,empty)`; on `T`, their sectors are `(empty,c triangle d)`. Exchanging the two color names in the latter internal sum gives exactly `B_w(T)`. Both currents on `R` are vacuum. Summing all physical marks inside their respective components proves SC9, without any conditioning on a fixed four-point boundary or a fixed total current.

**Four currents.** Take two independent `Q_w` experiments and let their complete components be `S_4,T_4`. Define

\[
 A=P(S_4\cap T_4\ne\varnothing),\qquad
 \boxed{\nu_4(S,T)=q(S)q(T)1_{\{S\cap T=\varnothing\}}.}
\tag{SC10}
\]

Thus `nu_4` has mass `1-A`.

**Three currents sharing the first sourced color.** Retain the two sourced currents of the first experiment and insert an independent vacuum `n_2` on all of `G`. Define

\[
 S_3=C_a(n_1+n_2),\qquad T_3=C_c(n_1+n_3),\qquad
 \rho=P(S_3\cap T_3\ne\varnothing).
\tag{SC11}
\]

The joint raw mark/current weight is exactly

\[
 \frac{w_aw_bw_cw_d}{V^2Z_G^3}
 \omega_G(n_1)\omega_G(n_2)\omega_G(n_3),
 \quad (\partial n_1,\partial n_2,\partial n_3)
 =(a\triangle b,\varnothing,c\triangle d).
\tag{SC12}
\]

The marginal of `S_3` is `Q_w`; the two components are not independent, and `T_3` has not been declared a `Q_w` marginal. In particular SC11 shares the **sourced** `n_1`, not the vacuum. Its avoidance law is `nu_3(S,T)=P(S_3=S,T_3=T,S_3 cap T_3=empty)`.

For fixed disjoint nonempty `S,T`, the exact factorization is

\[
 \boxed{\nu_3(S,T)=
 \frac{B_w(S)B_w(T)Z_RZ_{G\setminus S}Z_{G\setminus T}}
      {V^2Z_G^3}.}
\tag{SC13}
\]

Here is the full source and domain check. The component event `S_3=S` forces `n_1,n_2` to vanish on the boundary of `S`; `T_3=T` forces `n_1,n_3` to vanish on the boundary of `T`. Consequently `n_1` has no positive edge between any two of `S,T,R`. Its sectors on those three sets are respectively `a triangle b`, empty, and empty. Inside `S`, colors `1,2` give `B_w(S)`. Inside `T`, colors `1,3` give `B_w(T)` after reversing their order. The remaining pieces are exactly one vacuum `n_1` on `R`, a vacuum `n_2` on `G\setminus S`, and a vacuum `n_3` on `G\setminus T`. Their partitions are the last three factors in SC13. The second current may have positive edges between `T` and `R`, and the third may have positive edges between `S` and `R`; these edges are retained in the respective larger exterior partition functions. No false factorization into three separately induced regions is made. Every permitted collection of these pieces glues to the stated event, proving the identity.

SC9, SC10, and SC13 give SC1 term by term, including terms with `B_w(S)B_w(T)=0`.

## 4. Partition ratio, affinity, and the exact extra event

For disjoint nonempty `S,T`, put

\[
 r(S,T)=\frac{Z_GZ_{G\setminus(S\cup T)}}
               {Z_{G\setminus S}Z_{G\setminus T}}.
\tag{SC14}
\]

All denominators are positive, even on disconnected or zero-coupling graphs. The standard GKS domain comparison implies

\[
 r(S,T)\ge1.
\tag{SC15}
\]

For completeness, the requisite vacuum partition comparison can be seen by inserting vertices. The ratio for inserting a vertex `v` into a graph `U` is the product of the `cosh J_vx` factors times a sum over even subsets `D` of its old neighbors of `prod_{x in D} tanh J_vx` times the old even-spin correlation `E_U sigma_D`. Under enlargement of `U`, each old correlation increases by GKS, new terms are nonnegative, and additional hyperbolic factors are at least one. Thus each insertion ratio increases with its old domain. Insert the vertices of `S` first into `G\setminus(S cup T)` and then in the same order into `G\setminus S`. The comparison of the products is exactly SC15. Direct `S`--`T` edges and all their hyperbolic factors are included. This is the partition log-supermodularity argument already used in the cited old notes, not an additional current domination theorem.

Equations SC9--SC14 now say, as subprobability measures on ordered disjoint pairs,

\[
 \boxed{\nu_2=r^2\nu_4,\qquad \nu_3=r\nu_4.}
\tag{SC16}
\]

Taking masses yields

\[
 1-\delta=\sum\nu_4r^2,\qquad
 1-\rho=\sum\nu_4r,\qquad
 1-A=\sum\nu_4.
\tag{SC17}
\]

The first and last identities, and their difference

\[
 A-\delta=\sum\nu_4(r^2-1),
\tag{SC18}
\]

are exactly the existing fully augmented correction in `source-averaged-current-transfer.md`, equation (10), and `cyclic-augmentation.md`, equation (1), with the old squared ratio denoted there by `R`. The new middle identity identifies its square-root moment with the actual three-current law SC12; SC9 also explicitly identifies the squared-ratio law with actual physical avoidance components.

Since `1<=r<=r^2`,

\[
 \delta\le\rho\le A.
\tag{SC19}
\]

There is also a direct coupling for the first inequality. In SC12 the physical event `N={a in T_3}` has probability `delta`, because its two sourced currents have exactly their original law and the vacuum is irrelevant. Since `a in S_3`, it is a subset of the shared collision event. Hence

\[
 \boxed{\epsilon_C:=\rho-\delta
 =P(S_3\cap T_3\ne\varnothing,\ a\notin T_3).}
\tag{SC20}
\]

This is the complete-positive-component counterpart of the older odd-union remainder `epsilon_T`. In their common three-current construction the old odd union is contained in `S_3`; therefore `epsilon_T<=epsilon_C`. The new identity is not a uniform improvement of the old stopping-core estimate.

The nonnegative square remainder is

\[
 \boxed{\mathcal D_C=
 \sum_{S\cap T=\varnothing}
 (\sqrt{\nu_2(S,T)}-\sqrt{\nu_4(S,T)})^2
 =\sum\nu_4(r-1)^2
 =2\rho-A-\delta.}
\tag{SC21}
\]

This proves the equality in SC2. In particular `rho >= (A+delta)/2`, a lower bound on the extra collision rather than a payment of it.

If `delta<1`, both avoidance masses are positive: SC16 with finite positive `r` shows that `nu_2` and `nu_4` have the same zero sets and vanish in total simultaneously. Let `P_2=nu_2/(1-delta)` and `P_4=nu_4/(1-A)`. Their normalized Hellinger affinity, with the convention `Aff(P,Q)=sum sqrt(PQ)`, is exactly

\[
 \boxed{\operatorname{Aff}(P_2,P_4)
 =\frac{1-\rho}{\sqrt{(1-\delta)(1-A)}}\le1.}
\tag{SC22}
\]

No existence of a pointwise density beyond the finite component space is needed. Equivalently, under the original physical experiment conditioned on nonmeeting, put `h(S,T)=1-r(S,T)^{-1}`. Then `0<=h<1` and

\[
 \boxed{\begin{aligned}
 \epsilon_C&=(1-\delta)E_{P_2}h,\\
 \mathcal D_C&=(1-\delta)E_{P_2}h^2,\\
 A-\delta&=(1-\delta)E_{P_2}(2h-h^2).
 \end{aligned}}
\tag{SC23}
\]

Jensen proves `D_C>=epsilon_C^2/(1-delta)`, yielding the useful finite comparison

\[
 \boxed{A\le1-\frac{(1-\rho)^2}{1-\delta}
 =\delta+2\epsilon_C-\frac{\epsilon_C^2}{1-\delta}.}
\tag{SC24}
\]

Equality in this upper comparison holds exactly when `r` is constant on the positive avoidance support. If `delta=1`, the same-support observation gives `A=rho=1` and `epsilon_C=D_C=0`; all measure identities remain valid, while the divided expressions SC22--SC24 are unnecessary.

The coordinates in SC23 are shared **set labels**, not one unchanged component record across experiments. In `nu_2`, the first set is `C_a(n_1+n_3)`; in `nu_3`, it is `C_a(n_1+n_2)`. Adding the vacuum can change that first set. Thus `h=1-1/r` is a Radon--Nikodym difference on the common ordered-set space, and its moment identities do not assert that it is the conditional probability of the extra event in SC20 given the original two-current components. SC20 supplies a genuine global event; no unsupported recordwise coupling is inserted.

## 5. Exact small graphs and repeated marks

On one edge with `exp J=2` and `w=(1,1)`, `tanh J=3/5`, `Z_G=5/4`, `V=16/5`, and the complete `Q_w` components have probabilities `1/5,1/5,3/5` for the two singletons and the full edge. The only disjoint ordered pairs are the two different singletons, with `r=5/4`. Therefore

\[
 \delta=\frac78,\quad A=\frac{23}{25},\quad
 \rho=\frac9{10},\quad \epsilon_C=\frac1{40},\quad
 \mathcal D_C=\frac1{200}.
\tag{SC25}
\]

Here the normalized affinity is one even though the unnormalized square remainder is positive. This illustrates why the two notions must be distinguished. It also shows on a forest that the shared full-component collision is strictly greater than physical meeting. Repeated physical marks are essential parts of these exact mixtures.

For the uniform triangle with `exp J=2` on all three edges and `w=(1,1,1)`,

\[
 Z_G=\frac{19}{8},\quad G(i,j)=\frac{15}{19}\ (i\ne j),\quad
 V=\frac{147}{19},\quad E X^4=\frac{1299}{19}.
\]

The internal component weights are `B(singleton)=1`, `B(pair)=3`, and `B(full)=1917/64`; SC7 gives probability `100/2793` for each singleton, `192/2793` for each pair, and `1917/2793` for the full set. A disjoint pair consists either of two distinct singletons, with `r=38/25`, or of a singleton and its complementary pair, with `r=19/10`. Thus, listing the zeroth, first, and second `r` moments against `nu_4`,

\[
 (1-A,1-\rho,1-\delta)
 =\left(\frac{58400}{2600283},\frac{5440}{136857},
        \frac{512}{7203}\right).
\tag{SC26}
\]

It follows that

\[
 \begin{aligned}
 \delta&=\frac{6691}{7203},&
 A&=\frac{2541883}{2600283},&
 \rho&=\frac{131417}{136857},\\
 \epsilon_C&=\frac{4288}{136857},&
 \mathcal D_C&=\frac{5216}{371469},&
 \operatorname{Aff}(P_2,P_4)^2&=\frac{289}{292}<1.
 \end{aligned}
\tag{SC27}
\]

The varying ratio makes the Cauchy--Schwarz inequality in SC24 strict.

The companion `check_shared_current_avoidance.py`, written separately by the research lead, checks these formulas through direct current events and separately enumerated spin moments. On each edge with `exp J=a/b`, all integer-current counts are summed in the three classes zero, positive even, and odd, with exact masses `1`, `cosh J-1`, and `sinh J`. After multiplication by `2ab`, these are the integers `2ab`, `(a-b)^2`, and `a^2-b^2`. There is no current-count cutoff. Five fixed fixtures cover the single edge, uniform and nonuniform triangles, a nonuniform square, and a disconnected zero-edge case, retaining repeated source marks. The report `shared-current-avoidance-checks.json` records direct-event, partition, spin-moment, and conditional-prediction checks. These finite checks verify the formulas on the fixtures and do not replace the arbitrary-graph derivation or constitute independent mathematical review.

## 6. Connection to the actual original-graph prediction term

Let the spin sample used for prediction be independent of the component geometry, and write

\[
 P_G(C)=E_G[E_G(X\mid\sigma_C)^2],\qquad
 \bar b_C=E_{Q_w}P_G(C)/V.
\]

The already credited deterministic hard-pin hit bound gives `bar b_C<=A`. The already credited deletion identity and DSS comparison give `bar b_C>=delta`. Therefore the new exact remainder yields

\[
 \boxed{\delta\le\bar b_C\le
 \delta+2\epsilon_C-\mathcal D_C
 \le\delta+2\epsilon_C-\frac{\epsilon_C^2}{1-\delta}}
 \qquad(\delta<1).
\tag{SC28}
\]

The upper bound still uses two **independent fully augmented** components as a comparator. SC11 has not replaced their law. On the single edge, the tree Markov property gives `bar b_C=A=23/25>delta`; direct conditioning in the uniform triangle gives `bar b_C=881243/902139>delta`. Thus coefficient-one prediction is already false on these small graphs. Neither example challenges a fixed larger-constant averaged budget.

If the actual stopping core `A_beta` is contained in the original full component, monotonicity of projection under the same spin law gives `b_G=E P_G(A_beta)/V<=bar b_C`. Combining with the existing SPC8 interface `delta+p b_G>=p kappa_U/4` yields only

\[
 \boxed{(1+p)\delta+2p\epsilon_C-p\mathcal D_C
 \ge\frac p4\kappa_U.}
\tag{SC29}
\]

An additional theorem paying `epsilon_C` or the exact combination `2epsilon_C-D_C` would be needed to use this as a positive critical defect certificate. It would also remain necessary to lower-bound the capacity of the actual stopping core; a complete-component capacity bound has the wrong inclusion direction for that purpose.

The factor-two augmented conjecture is equivalently `2epsilon_C-D_C<=delta`; writing it this way does not solve or rename it. The older four-current corridor obstruction rules out proving a uniform augmented/physical comparison separately at every total-current coefficient: its source-averaged fixed-total ratio is `(L+3)/3`, unbounded in the corridor length, and even a fixed four-leaf source-multiset sum can have unbounded ratio. The nonnegative Taylor coefficients of the TC transport slack do not remove that source-sector obstruction.

Nor does the concurrent response-height/cycle result provide the missing payment. Its rare legal original-law prefixes have large residual source ratios; a positive raw numerator does not bound the denominator left after prefix weighting. The new peer P24 terminal-fragment budget concerns fixed original test marginals under the ordinary record law and does not transfer them to SC12 or a response-biased source law. None of these different laws is substituted here.

## 7. Sources, deduplication, and scope

The following old sources were read in full at main commit `544dd1b0ef02e31d46094f32e09abb2e2819636d`; their blobs specify precisely the evidence used.

| Source | Blob | Use here |
|---|---|---|
| unit 3.3.1 `work/source-averaged-current-transfer.md` | `edbc0fe9b40466c788cbda2c66021c358ae8aa7a` | Internal component weights, original law, old squared-ratio correction |
| unit 2 `msg/cyclic-augmentation.md` | `a598280c5119f379e211bc7fbc05d1ff354c64ee` | Existing factor-two open target and its old exact correction |
| unit 2 `msg/four-current-switch.md` | `2481c267ac3820755968a3e304c482826babfa70` | Fixed-total and fixed-source-sector obstruction |
| unit 2 `msg/four-current-switch-review.md` | `330e780eae420155b1e47b54c87c0200f1c81495` | Audit of that exact obstruction |
| unit 2 `msg/native-augmented-collision.md` | `2054dd3117b45bc616415c53e01df5fb7f92c416` | Older first-odd native/independent full comparison, including even crossing factors |
| unit 3.3.1 `work/source-cluster-collision.md` | `c7a751dc3f1f1d6d0ebea038ee4ec78cb8d7648a` | Original physical meeting and deletion identities; fully augmented distinction |
| unit 3.3.1 `work/full-overlap-versus-augmented-meeting.md` | `724e4e43977b4aa49bb749fc4feaabce8a5068b5` | Nonlinear spin-overlap obstruction does not refute the augmented target |

The current-unit `work/stopped-core-capacity-and-odd-union-remainder.md` supplies the SPC interface and its different odd-union remainder. The complete pinned response-height/cycle draft and review were also read: main blob `5ec7d83fb4d4006a296903558e04a773675be2ee`, review blob `fe5f6eef5556cb3f785cdc3652f7f54f705768d4`. They impose no conflicting hypothesis on SC1--SC29. P24's exact source-marginal scope is used only as a boundary reported by the separate full-source intake; no P24 theorem enters the proof above.

Relative to these inspected sources, the new content is the actual shared-source three-current law SC13, its pointwise geometric-mean identity SC1/SC16, the normalized affinity SC22, and the exact extra-event moment decomposition SC20--SC24. The component recursion, squared-ratio correction, log-supermodularity, hard-pin domination, deletion identity, and open factor-two target are credited old results. No literature-wide novelty claim is made.

This note is entirely finite-volume. It does not assert complete-record convergence for this newly coupled three-current law, uniform source-scale control, a positive defect floor, a native or stopping capacity floor, full-mesh convergence, non-Gaussianity, or special conformal covariance. The original non-Gaussian conformal scaling-limit problem remains open.
