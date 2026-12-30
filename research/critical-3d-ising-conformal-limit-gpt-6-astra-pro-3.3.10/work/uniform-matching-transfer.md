# Uniform collapse of the actual finite-obstacle matching certificate

**Unit:** Ising 3.3.10. **Batch:** 34. **Transfer authors:** `/root` and `/root/batch24_integration`. **Status:** scoped transfer adopted after the complete sole noncontributor review by `/root/native_response_continuation` and actual full reception by both transfer authors; no mathematical R1. The uniform matching theorem adopted below is the work of Ising 3.3.8, batch 41; this note checks its exact application to our original-vacuum, fresh-FK, retained-source certificate. It claims no new discovery of that theorem. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Actual model, source and certificate

Fix the homogeneous, zero-field, nearest-neighbor Ising model on $\mathbb Z^3$ at its actual critical inverse temperature $\beta_c\in(0,\infty)$. Write $E$ for unordered lattice edges, $G_E$ for the original free critical two-point function, and $\varphi_H$ for the canonical free $q=2$ FK law on a spanning edge subgraph $H\subset E$. Every vertex remains present. In a common full-edge configuration space, edges absent from $H$ are fixed closed. No wired quotient graph is included in this notation.

For every real $R>0$, use the full original Gaussian and its actual variance:
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
 V_R=G_E(w_R,w_R)
     =\sum_{x,y}w_R(x)G_E(x,y)w_R(y)>0.
 \tag{UMT1}
\]
The source is summable; no power law for $V_R$ is assumed. For a deterministic finite $O\subset\mathbb Z^3$, put
\[
 K(O)=\{\{x,y\}\in E:x\in O\text{ or }y\in O\},\qquad
 H(O)=E\setminus K(O),\qquad z_{R,O}=w_R\mathbf1_{O^c}.
 \tag{UMT2}
\]
Thus $O$ is isolated in the spanning graph and has zero retained source. This is exactly [MCD1–MCD3](matching-certificate-decay.md), not an induced-graph source with its normalizer recomputed.

For a finite even vertex set $A$ and a fresh FK configuration $\omega$ on $H$, enumerate every $A$-odd cluster $C_1,\ldots,C_r$. The number $r$ is finite and even. All zero-mass odd clusters are included. For a summable source $f\ge0$, define
\[
 m_A^H(\omega;f)
 =2\min_{\mathcal P}\sum_{\{i,j\}\in\mathcal P}
     M_f(C_i)M_f(C_j),\qquad M_f(C)=\sum_{x\in C}f(x),
 \tag{UMT3}
\]
where $\mathcal P$ runs over perfect matchings of these clusters; set the cost to zero when $r=0$.

The original free vacuum high-temperature law on $E$ induces, for each finite $K$, the actual marginal
\[
 q_K(B)=\frac{t^{|B|}\langle\sigma_{\partial B}\rangle_{E\setminus K}^{\rm f}}
 {\displaystyle\sum_{B'\subset K}t^{|B'|}
       \langle\sigma_{\partial B'}\rangle_{E\setminus K}^{\rm f}},
 \qquad B\subset K,\qquad t=\tanh\beta_c.
 \tag{UMT4}
\]
Here $\partial$ is the mod-two boundary and $\sigma_A=\prod_{a\in A}\sigma_a$. The denominator is at least its empty term one, and these probabilities sum to one. In finite boxes, summing the outside edge set with boundary $\partial B$ gives its partition function times $\langle\sigma_{\partial B}\rangle_{E\setminus K}^{\rm f}$; cancellation proves UMT4. Fixed even spin moments and the finite sum then pass it to the actual free state, as in MCD24. This is a vacuum law, not the marked source-current law.

The full raw certificate is
\[
 \mathcal C(O;w_R)=\sum_{B\subset K(O)}q_{K(O)}(B)
       E_{\varphi_{H(O)}}m_{\partial B}^{H(O)}(\omega;z_{R,O}).
 \tag{UMT5}
\]
The FK experiment in each expectation is fresh and independent of the vacuum label. Neither sampled law is reweighted by the source.

## 2. The precise imported theorem

The source is unit 3.3.8's [UG41 main](https://github.com/TheorySwampland/ising-model/blob/2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/uniform-parity-matching-collapse-batch-41.md), at the indicated immutable pin. Its [complete nonauthor review](https://github.com/TheorySwampland/ising-model/blob/2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-uniform-parity-matching-collapse-batch-41.md) and [formation/reception record](https://github.com/TheorySwampland/ising-model/blob/2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-uniform-parity-matching-collapse-batch-41.md) were actually read in full. The pending header of that main is its preserved historical freeze; its formation appendix records subsequent actual author reception. No peer file is changed here.

For nonzero $w\ge0$ in $\ell^1(\mathbb Z^3)$, write
\[
 W=\sum_xw(x),\quad w_* =\sup_xw(x),\quad
 V=G_E(w,w),\quad F_* =\sup_x(G_Ew)(x),\quad
 \lambda(w)=F_*^2/V,\quad\epsilon(w)=w_*W/V.
 \tag{UMT6}
\]
Set $\tau=e^{-12\beta_c}$, $C_{\rm lin}=2/\tau$, $\zeta=\tau/4$, $\kappa=\tau(1-\log2)/4$, and $p_M=\varphi_E(|C_E(0)|>M)$. The ordinary full critical FK cluster is finite almost surely, so $p_M\downarrow0$. UG5 gives, for all integers $m,M\ge1$,
\[
 \begin{split}
 \mathfrak U(w)
 &:=\sup_{H\subset E}\sup_{A\text{ finite even}}
       \frac{E_{\varphi_H}m_A^H(\omega;w)}{V}\\
 &\le\min\left\{1,
 C_{\rm lin}m\lambda(w)+2M\epsilon(w)
       +\sqrt{3(e^{-\kappa m}+p_M/\zeta)}\right\}.
 \end{split}
 \tag{UMT7}
\]
Both suprema are of deterministic fresh-law expectations: $H,A$ are fixed before FK sampling. There is no cardinality, location or geometry restriction on the finite even set $A$, and no restriction to history-generated $H$.

The operative ingredients have been checked analytically. [PMB37](https://github.com/TheorySwampland/ising-model/blob/2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/linear-parity-matching-budget-candidate.md), read in full, proves $E_Hm_A\le C_{\rm lin}|A|F_*^2$ by a reciprocal odd-cluster bound and two exact-cluster free-exterior factorizations; the fractional marked-vertex counts supply the essential linear, rather than quadratic, factor. For large $|A|$, conditionally closed disjoint stars supply singleton odd clusters. Graph domination bounds the expected number of odd clusters with more than $M$ vertices by $|A|p_M$; Markov controls an exceptional large count. On the good event every large odd cluster can be paired with a different singleton, and every remaining pair has a member of mass at most $Mw_*$. The opposite members are distinct clusters, so their total mass is at most $W$; this gives $2Mw_*W$. On the bad event, finite GHS, fair FK signs and conditional Jensen give $E_H(\sum_C M_w(C)^2)^2\le3V^2$, paying the square-root term in UMT7. Zero-mass odd clusters remain present throughout. These are UG/PMB's attributed proofs, not new methods claimed by this transfer.

## 3. Full Gaussian ratios through every real scale

Use the notation of [PB18, PB25–PB31](https://github.com/TheorySwampland/ising-model/blob/2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/pinned-prefix-budget-batch-18.md): for real $N\ge4$,
\[
 g_N(x)=e^{-|x|^2/N^2},\quad A_N^2=G_E(g_N,g_N),\quad
 \Gamma_N=\sum_xg_N(x)G_E(0,x),\quad
 N=\sqrt2R,\quad w_R=g_N,\quad V_R=A_N^2.
 \tag{UMT8}
\]
This is an exact change of parameter, not an asymptotic identification. PB's source $g_N/A_N$ has variance one; UMT6 and $\mathfrak U$ are invariant under multiplication of the source by a positive scalar.

The Gaussian Fourier transform is nonnegative by Poisson summation. The adopted full original covariance density is nonnegative and bounded almost everywhere by $C/\mathcal E(k)$, where $\mathcal E(k)=2\sum_j(1-\cos k_j)$; it represents the full covariance, with no missing zero atom. Thus $F_*(g_N)=\Gamma_N$. The exact self-convolution satisfies
\[
 (g_N*g_N)(z)=e^{-|z|^2/(2N^2)}
       \sum_xe^{-2|x-z/2|^2/N^2}\ge c_GN^3g_N(z),
 \qquad c_G=e^{-3/2}(3/4)^3.
\]
Indeed the box $|x_i-z_i/2|\le N/2$ contains at least $(N-1)^3\ge(3N/4)^3$ lattice points and the summands there are at least $e^{-3/2}$. Positivity gives $A_N^2\ge c_GN^3\Gamma_N$. The Fourier envelope $\widehat g_N(k)\le CN^3e^{-N^2|k|^2/8}$ and the infrared density bound give $\Gamma_N\le C'N^2$. Finally $\sum g_N\le(1+N\sqrt\pi)^3\le C_1N^3$, where $C_1=(1/4+\sqrt\pi)^3$. Therefore, with the same positive constant $c_{\rm eff}$ as PB,
\[
 \lambda(g_N)\le\frac1{c_{\rm eff}N},\qquad
 \epsilon(g_N)\le\frac{C_1}{c_G\Gamma_N}\longrightarrow0.
 \tag{UMT9}
\]
The final limit uses only $\sum_xG_E(0,x)=\infty$ and $g_N\uparrow1$, by nonnegative monotone convergence. Critical susceptibility divergence follows from the classical divergence below criticality and GKS domination by the critical free correlations. The absence of an infinite ordinary critical FK cluster supplies $p_M\downarrow0$ independently. Neither fact asserts a power exponent. The classical sources are [ADCS, Theorem 1.2, Corollaries 1.4–1.5 and §3.3](https://arxiv.org/pdf/1311.1937v3), together with the exact FK conventions in [Panis v2 §1.1](https://arxiv.org/html/2406.15243v2#S1.SS1). For the finite GHS input only [CJN Theorem 3.6, printed p. 27](https://arxiv.org/pdf/1205.6610) is used. Their complete papers are not newly audited here. PB needs only the classical almost-everywhere infrared density; no DSS thermal-flow theorem, assigned axis value or Euclidean-tangent result is a premise of this transfer.

For $R\ge2\sqrt2$ define the common bound
\[
 \delta_R:=\inf_{m,M\in\mathbb N,\ m,M\ge1}
 \min\left\{1,
 \frac{C_{\rm lin}m}{c_{\rm eff}\sqrt2R}
 +\frac{2C_1M}{c_G\Gamma_{\sqrt2R}}
 +\sqrt{3(e^{-\kappa m}+p_M/\zeta)}\right\}.
 \tag{UMT10}
\]
UMT7–UMT9 imply $\mathfrak U(w_R)\le\delta_R\le1$. For each fixed $m,M$, let real $R\to\infty$ in the displayed bound, and then let $m,M\to\infty$. This proves $\delta_R\to0$ through all real $R$, without a tail rate for $p_M$, a sequence of selected radii, or an unproved lower amplitude for $V_R$.

## 4. Uniform transfer to all finite vertex obstacles

For a fixed configuration, the list of $A$-odd clusters depends on $H,A,\omega$ and not on the source. A minimizing matching for the full source $w_R$ exists because the list is finite. Evaluating the retained-source cost on that matching and using $0\le z_{R,O}\le w_R$ gives
\[
 m_A^{H(O)}(\omega;z_{R,O})
 \le m_A^{H(O)}(\omega;w_R),\qquad
 m_A^H(\omega;cf)=c^2m_A^H(\omega;f)\quad(c>0).
 \tag{UMT11}
\]
No zero-mass odd cluster is removed to make this comparison. Isolated vertices in $O$ have zero retained mass and are already included in UMT3. For every $B\subset K(O)$, the graph and label meet UMT7 exactly. Divide by the full $V_R$, take the fresh FK expectation, and then average the true probabilities UMT4. Consequently
\[
 \boxed{\quad
 0\le\sup_{O\subset\mathbb Z^3\text{ finite}}
       \frac{\mathcal C(O;w_R)}{V_R}
 \le\delta_R\longrightarrow0 .\quad}
 \tag{UMT12}
\]
The empty obstacle has zero certificate. All other finite sizes, shapes, positions and disconnected sets are allowed. This controls the whole raw minimum over all odd-cluster matchings and every vacuum label, not merely a truncated sector. No property of random interlacements has been used.

## 5. Random selection before the fresh FK experiment

Let $\mathcal F_{\rm fin}$ be the countable set of finite subsets of $\mathbb Z^3$, with its discrete sigma algebra. For each $O\in\mathcal F_{\rm fin}$, $\varphi_{H(O)}$ is a probability on the same countable-product edge space. For every measurable event $D$ of that space, the map $O\mapsto\varphi_{H(O)}(D)$ is measurable because its domain is countable. This defines a probability kernel for sampling the fresh deleted-graph FK configuration after choosing $O$.

For each $R$, let initial information $\mathcal G_R$ contain a measurable, a.s. finite $O_R$ and a measurable finite even $A_R$. Require the actual conditional kernel
\[
 \mathcal L(\omega_R\mid\mathcal G_R)=\varphi_{H(O_R)}.
 \tag{UMT13}
\]
Then UMT7, UMT10 and UMT11, applied at every fixed value of the countable pair $(O_R,A_R)$, give
\[
 \boxed{\quad
 \frac{E[m_{A_R}^{H(O_R)}(\omega_R;z_{R,O_R})\mid\mathcal G_R]}{V_R}
 \le\delta_R\quad\text{a.s.}\quad}
 \tag{UMT14}
\]
Connection events are countable unions of finite path events; cluster masses are nonnegative countable sums, and for each finite label only finitely many matchings enter. Thus the cost is measurable. Its deterministic bound by $(\sum w_R)^2$ is finite at fixed $R$, so the conditional expectation and subsequent averaging are defined. The bound is uniform over all such pre-FK choices.

In the actual obstacle experiment, select $O_R$ from any external random obstacle and independent seed, before sampling the original vacuum. Sample $B_R\subset K(O_R)$ with the unchanged conditional law $q_{K(O_R)}$ and put $A_R=\partial B_R$; then sample fresh FK by UMT13. Conditional on the information selecting $O_R$, the mean cost is exactly UMT5. Hence for every probability law $\Pi_R$ on $\mathcal F_{\rm fin}$,
\[
 0\le\frac{E_{\Pi_R}\mathcal C(O_R;w_R)}{V_R}
 \le\delta_R\longrightarrow0.
 \tag{UMT15}
\]
This permits an obstacle-dependent choice of any a.s. finite window or finite shape, made after seeing the obstacle but before the new FK experiment. It imposes no moment, cardinality, localization or intensity assumption on $\Pi_R$; the law may vary arbitrarily with $R$. Independence here specifies the original vacuum and the fresh conditional FK sampling, not the false assertion that a deleted-graph FK sample is unconditionally independent of its random graph.

UMT14 also bounds a cost whose finite label was selected by another pre-FK rule. If selection used the same vacuum sample, the conditional vacuum law given $O_R$ can differ from UMT4; such a cost is not automatically the original $\mathcal C(O_R;w_R)$ or its response lower certificate. No expectation of a samplewise supremum, no selection of $H,A$ from the same fresh FK sample, and no matching with an infinite marked set is concluded by UMT12–UMT15.

## 6. Limit order, significance and source depth

UMT7 is established first for each fixed free graph, finite labels and finite source support. In a monotone free exhaustion, the partition of that finite marked/source set stabilizes using finite path witnesses. The minimum matching need not be monotone in the bonds; stabilization and fixed-source domination pass its expectation. Next remove source cutoffs at fixed summable source: the fixed finite list of odd clusters and matchings gives convergence, with $(\sum w)^2$ and $(\sum w)^4$ dominating costs and the second moment of cluster-square mass. UMT4 uses a fixed finite $K$ throughout its canonical limit. Only after those laws and inequalities exist does UMT7 take deterministic suprema, and only afterward do UMT9–UMT10 take the all-real scale limit. UMT15 averages an already uniform finite-$R$ bound; no growing random domain is exchanged with a finite-volume or source limit.

The transfer closes the route through this unmodified finite-obstacle raw matching certificate, including its obstacle-adaptive pre-FK finite choices, under the original full Gaussian. It needs no extra variance amplitude. The earlier fixed-window theorem in [RWM32](random-window-matching-decay.md) remains correct in its frozen conditional scope; UMT12–UMT15 import a stronger obstruction by a different, geometry-free argument due to UG41.

The original physical comparison, adopted in MCD5, is
\[
 0\le\mathcal C(O;w_R)
 \le G_E(z_{R,O},z_{R,O})-G_{H(O)}(z_{R,O},z_{R,O}).
 \tag{UMT16}
\]
Its direction gives no vanishing upper bound for the actual retained-endpoint variance loss. Positive native macroscopic response, fourth-deficit bounds, a fixed-power full scaling limit, non-Gaussianity and conformal covariance remain unproved here. No forthcoming response manuscript or probability lemma is a premise.

The transfer author `/root/batch24_integration` actually read UG main 369 LF, its review 422 LF and formation 162 LF in full, and PMB37 312 LF in full. PB18 was read only at 1–145, 408–563 and 665–746, totaling 383 LF; these include the complete operative Gaussian proof PB25–PB31. HC13 1–112 and plain-3 native-momentum 56–190 were checked only for the inherited density scope. Own MCD was newly read at 1–90 and 219–288; earlier whole-file reception is not relabeled as a new full read. The exact immutable source identities and bounded primary displays are retained in the accompanying source records. Neither peer reviewer histories nor root's separate report read are counted as this author's personal reads. The original UG theorem, its source review and this transfer's future review are separate objects.

**Review boundary:** the sole [complete transfer review](../msg/batch34-uniform-matching-transfer-review.md) by `/root/native_response_continuation` covers all UMT1–UMT16, the actual vacuum normalization, fresh conditional kernel, retained-source domination, all-real Gaussian ratios, fixed-source limits and the distinction between raw certificate and physical response. It gives scoped PASS with no mathematical R1 and binds the exact initial candidate, 16,923 B / 177 LF, blob `d3361d376febd4e8907c7e2049d3b7d4d65276e3`, SHA256 `1a4f0d99802130b83e7d3067326584d39b04f344a15fd8bc85ed1362c2f1b1df`. The review itself is 33,083 B / 221 LF, blob `9111fe02d4f011b080349d5ed84b09c652b3bbfb`, SHA256 `ab05dfdc30af10b45133047ca90d5b2fe24a8d6280836d046d14eb99e1a9e107`; both transfer authors actually read and accepted its entire Sections 1–12 and handoff. Only this header and footer status text changed afterward, with an exact reversible byte record; mathematics is unchanged. Author reception and documentation integration add no independent vote. No batch-34 publication is preasserted.
