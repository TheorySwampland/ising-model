# True-deletion horizon: an actual lower bound, its sparse-source sharpness, and an unproved stronger contraction

Research batch 19, 2026-10-07. Unit: Ising 3.3.2. The previous batch is published at `91c43611e02727505384054bbc1d41f7e1c51496`. This manuscript retains the actual critical model, original source weights and complete-component deletion. Its [independent review](review-true-deletion-horizon.md) and [root reconstruction](review-nineteenth-batch-root.md) record the scope; no scale-uniform non-Gaussianity conclusion is asserted.

## 1. Pinned premise and finite conventions

The sole annealed-contraction input is the fully inspected peer proof
`research/critical-3d-ising-conformal-limit-2/msg/annealed-defect-deletion.md`, at main commit `f245ef496b4de1c8fba44871c6b1f1f2afa9163c`, Git blob `be85bd3cfddb178eba4159f32a548f4b1445fdb7`. Its equations (4), (6), (7), and (13)–(17) supply the activity factorization, annealed unnormalized fourth-defect contraction, and the true-deletion upper loss bound. The finite two-point domain comparison is ordinary GKS. None of the arguments below assumes deterministic fourth-defect domain monotonicity.

Take a finite, free, zero-field ferromagnetic Ising graph with finite nonnegative couplings. Fix a nonzero nonnegative source `w`, restricting its original weights to every induced remainder without retuning. Put

\[
 W(A)=\sum_{x\in A}w_x,\qquad
 F_A(x)=\sum_{y\in A}G_A(x,y)w_y,\qquad
 V(A)=\sum_{x\in A}w_xF_A(x),
\]

with zero values at deleted coordinates. Here `W(A)` denotes source mass, **not** a current partition. Write the squared vacuum-current partition as `Z(A)^2` throughout this note. Let

\[
 D(A)=3V(A)^2-E_A M_{w,A}^4\ge0.
\]

At each nonextinct step, independently conditional on the entire past, draw the actual full positive-support sourced-plus-vacuum component `K` with law `Q_{w,A}` and delete every vertex of `K`. A repeated endpoint remains a marked vertex. The process is absorbed at source extinction. Denote the successive remainders by `A_j`, the corresponding quantities by `W_j,V_j,D_j`, and put

\[
 V=V_0>0,\qquad W=W_0>0,\qquad
 \delta=\frac{D_0}{2V^2},\qquad \gamma=\frac{V}{W^2}\in(0,1].
\tag{H1}
\]

The last upper bound follows from `0≤G_A≤1` and `w≥0`. The peer theorem gives

\[
 E[D_{j+1}\mid\mathcal F_j]\le D_j,\qquad
 E[V_j-V_{j+1}\mid\mathcal F_j]=\frac{D_j}{2V_j}
\tag{H2}
\]

when `V_j>0`, and

\[
 E\left[1-\frac{V_m}{V}\right]\le\min\{1,2m\delta\},\qquad
 P\left(V_m\le(1-a)V\right)
 \le\min\left\{1,\frac{2m\delta}{2a-a^2}\right\}.
\tag{H3}
\]

The actual history is generally not exchangeable. No accepted-history change of measure is made here.

## 2. Occupancy and a rigorous lower bound on cumulative variance loss

The exact one-site switching identity is

\[
 Q_{w,A}(x\in K)=\frac{F_A(x)^2}{V(A)}.
\tag{H4}
\]

Indeed, for fixed formal endpoints `a,b`, switching gives
`G_A(a,b) P_A^{a△b,∅}(a↔x)=G_A(a,x)G_A(b,x)`; summing with `w_aw_b/V(A)` proves (H4), also when some formal marks coincide.

For an arbitrary deterministic deletion `K⊆A`, GKS gives

\[
\begin{aligned}
 V(A)-V(A\setminus K)
 &=\sum_{x\in K}w_xF_A(x)
   +\sum_{x\in A\setminus K}w_x
       [F_A(x)-F_{A\setminus K}(x)]\\
 &\ge\sum_{x\in K}w_xF_A(x).
\end{aligned}
\tag{H5}
\]

Thus, if `W(A)>0`, exact occupancy and Jensen yield

\[
\begin{aligned}
 E_Q[V(A)-V(A\setminus K)]
 &\ge\frac1{V(A)}\sum_{x\in A}w_xF_A(x)^3\\
 &\ge\frac{V(A)^2}{W(A)^2}.
\end{aligned}
\tag{H6}
\]

For the second inequality use the probability weights `w_x/W(A)` and their mean `V(A)/W(A)`. In particular, (H2) and (H6) recover the pinned-GHS lower bound

\[
 \boxed{\delta\ge\gamma=V/W^2.}
\tag{H7}
\]

This one-step inequality is an existing local mechanism, not a newly proved scale-independent Binder bound.

**Proposition 1 (all-time lower loss for the actual history).** For every integer `m≥0`,

\[
 \boxed{
 E V_m\le\frac{V}{1+m\gamma},\qquad
 E\left[1-\frac{V_m}{V}\right]
 \ge\frac{m\gamma}{1+m\gamma}.}
\tag{H8}
\]

**Proof.** Since `W_j≤W`, (H6) and Jensen give, for `v_j=E V_j`,

\[
 v_{j+1}\le v_j-\frac{E V_j^2}{W^2}
             \le v_j-\frac{v_j^2}{W^2}.
\]

If a term vanishes, all subsequent terms vanish. Otherwise `v_j<W^2` and

\[
 \frac1{v_{j+1}}
 \ge\frac1{v_j(1-v_j/W^2)}
 \ge\frac1{v_j}+\frac1{W^2}.
\]

The exceptional `v_j=W^2` case forces `v_{j+1}=0`. Summing the reciprocal inequality proves (H8). All quantities are finite and the absorbing convention removes every zero denominator. ∎

For reference, the exact profile in (H6) can retain more information than its Jensen simplification. A separate pointwise consequence of GKS and (H4) is

\[
 E[F_{A\setminus K}(x)]
 \le F_A(x)\left(1-\frac{F_A(x)^2}{V(A)}\right).
\tag{H9}
\]

This follows because a deleted `x` has zero remaining potential and a surviving `x` has potential at most `F_A(x)`. On the true history, `V_j≤V`, so Jensen and the reciprocal-square recursion imply

\[
 E F_{A_m}(x)
 \le\frac{F_{A_0}(x)}{\sqrt{1+2mF_{A_0}(x)^2/V}}.
\tag{H10}
\]

If the initial potential is zero the conclusion is immediate. For a positive scalar `y`, the recursion `y'≤y(1-y²/V)` gives `1/(y')²≥1/y²+2/V`, using `(1-r)^{-2}≥1+2r` for `0≤r<1`; extinction again covers equality. The moment bound `F_A(x)^2≤V(A)` is Cauchy–Schwarz. Summing (H10) against `w_x` is an optional profile-sensitive survival estimate; it is not asserted to dominate (H8).

## 3. Optional stopping controls the same scale

Set `s_K=Σ_{x∈K}w_x`. From (H4) and Jensen,

\[
 E[s_K\mid A]
 =\frac{\sum_xw_xF_A(x)^2}{V(A)}
 \ge\frac{V(A)}{W(A)}.
\]

Since `0≤s_K≤W(A)`,

\[
 W(A)^2-[W(A)-s_K]^2\ge W(A)s_K.
\]

Consequently

\[
 W_j^2+\sum_{i<j}V_i
\quad\text{is a nonnegative supermartingale.}
\tag{H11}
\]

For `0<a<1`, let `τ_a=min{j: V_j≤(1-a)V}`. Every nonextinct component contains a positive source mark, so at least one positive source vertex disappears at every nonextinct step. Hence `τ_a` is bounded by the initial finite number of positive source vertices. Stopping (H11) gives

\[
 \boxed{E\tau_a\le\frac{W^2}{(1-a)V}
                  =\frac1{(1-a)\gamma}.}
\tag{H12}
\]

The same result follows by stopping first at `τ_a∧m` and then using monotone convergence. Before `τ_a`, every `V_i>(1-a)V`, which is the exact lower bound on the stopped sum used here.

Conversely, (H3) implies

\[
 P(\tau_a\le m)\le\frac{2m\delta}{2a-a^2},
\tag{H13}
\]

and summing `P(τ_a>m)` over `m` up to order `1/δ` gives `Eτ_a≳_a1/δ` on a branch `δ→0`. These upper and lower expected hitting-time scales are compatible precisely with (H7). A supermartingale alone does **not** justify replacing a stopped sum `EΣ_{j<τ}D_j` by `D_0Eτ`: the stopping indicator can correlate with `D_j`. No such optional-stopping shortcut is used.

## 4. What the lower bound says at the critical macroscopic source scale

For the prescribed critical cubic model, first retain the original fixed Gaussian source shape

\[
 w_N(x)=\exp[-|x|^2/(2N^2)].
\]

The same statements hold for a fixed nonzero compact nonnegative test profile `f`, with `w_N(x)=f(x/N)`, when `f` is bounded and positive on an interior ball. The retained source/susceptibility comparison gives

\[
 W_N\asymp N^3,\qquad V_N\asymp N^3\chi_N,
 \qquad \gamma_N\asymp\frac{\chi_N}{N^3}.
\tag{H14}
\]

Here `χ_N=Σ_{|x|≤N}G_c(x)` with a fixed norm. For a compact profile these comparisons follow by retaining an interior source ball for the lower bound, using a containing ball for the upper bound, and fixed-ratio susceptibility comparison. For the Gaussian source, retaining its interior ball gives the lower bounds and summing Gaussian shells with the retained susceptibility comparison gives the upper bounds. This paragraph invokes the previously established critical two-point comparisons; it does not prove a power law.

The Gaussian has finite source mass for each fixed `N`. To apply the finite theorems, first truncate the source and use containing finite free boxes. At fixed `N`, fixed source truncation, and fixed deletion horizon, remove the outer-volume cutoff by subsequence. Next remove the source truncation by subsequence. The initial `W,V,D` converge because the Gaussian tail is summable: the magnetization truncation error is deterministically at most the omitted source mass, so all fixed source moments converge. The finite normalized deletion statistics `(V_j/V_0)_{j≤m}` lie in the compact cube `[0,1]^{m+1}` and have subsequential joint limits. Applying (H7)–(H8) before these limits and using bounded continuous functions of this finite vector passes exactly their scalar inequalities. Only subsequently may `N` and `m_N` grow. This statement does not identify a unique infinite Gaussian deletion history, or a limiting random deleted domain; no such identification is needed. The fixed Gaussian shape remains the original target; the sparse sources of Section 5 do not replace it.

The forced loss in (H8) becomes order one at

\[
 m_N\asymp\frac{N^3}{\chi_N}.
\tag{H15}
\]

Conditionally on a two-sided `G_c(x)\asymp|x|^{-p}` law, this is `m_N\asymp N^p`. To contradict vanishing loss from (H3) using this same lower bound, one would need simultaneously `m_Nδ_N→0` and `m_Nγ_N≳1`, hence `δ_N/γ_N→0`. But (H7) already excludes that premise. In particular, a hypothetical slowly vanishing dense-source defect, such as `δ_N≈1/log N` in a regime where `γ_N` decays polynomially, is not contradicted.

The reflected source-capture theorem controls the chance that a sampled component reaches a remote buffer uniformly over sources. It does not turn the upper occupancy bound or the source mass into a new lower per-step macroscopic loss. Criticality and susceptibility remain fully present in (H14)–(H15); the quantifier mismatch is exactly between a `1/δ_N` deletion horizon and a `N³/χ_N` occupation-driven loss scale.

## 5. The horizon is sharp for sources in the same actual critical Ising state

This is a source-uniform sharpness statement inside the original nearest-neighbor critical cubic model. It is not an independent-spin replacement, and it is not a fixed smooth macroscopic test profile.

Let `μ_c` be its unique critical zero-field state. The retained pointwise infrared/MMS bound implies `G_c(x)≤C/(1+|x|)`, in particular `G_c(x)→0`. For each integer `n≥2` choose `n` sites `x_1,…,x_n` on one lattice axis, spaced far enough that

\[
 G_c(x_i-x_j)\le\varepsilon_n=n^{-6}\quad(i\ne j).
\tag{H16}
\]

For example one may take spacing `R_n≥C'n^6` with a sufficiently large fixed constant. Define the source to be `1` at these sites and `0` elsewhere. All lattice couplings stay equal to the original critical coupling. The supporting radius is of order `nR_n`; only the source changes.

In every finite outer free box containing these sites, and in **every induced remainder** of that box, GKS compares surviving two-point correlations with `G_c`. If `k` source sites remain, therefore,

\[
 k\le V(A)\le k[1+(k-1)\varepsilon_n],\qquad
 1\le F_A(x_i)\le1+(k-1)\varepsilon_n
\tag{H17}
\]

at every surviving source site. These are deterministic bounds, uniform in the deleted geometry, not a presumed law of an infinite random punctured domain.

Let `J` be the number of source sites removed in the next component. It satisfies `J≥1` before extinction. By exact occupancy,

\[
 E[J\mid A]
 =\frac{\sum_{i:x_i\in A}F_A(x_i)^2}{V(A)}
 \le[1+(k-1)\varepsilon_n]^2
 \le1+3k\varepsilon_n,
\]

where `nε_n≤1`. Thus

\[
 P(J\ge2\mid A)\le E[J-1\mid A]\le3k\varepsilon_n.
\tag{H18}
\]

There are at most `n` nonextinct steps. A conditional union bound proves that, with probability at least `1-3n²ε_n`, every one of these steps removes exactly one source vertex. On this event, `k_j=n-j` for `0≤j≤n`, and (H17) gives

\[
 \frac{1-j/n}{1+(n-1)\varepsilon_n}
 \le\frac{V_j}{V_0}
 \le(1-j/n)[1+(n-j-1)\varepsilon_n]
\]

for `j<n`, with both sides zero at `j=n`. In particular,

\[
 P\left(\max_{0\le j\le n}
 \left|\frac{V_j}{V_0}-(1-j/n)\right|>n\varepsilon_n\right)
 \le3n^2\varepsilon_n.
\tag{H19}
\]

Since all ratios lie in `[0,1]`, the expectation of the displayed maximum is at most `nε_n+3n²ε_n`.

The initial fourth defect can be evaluated without an independence assumption. Put

\[
 S_2=\sum_{i<j}G_c(x_i-x_j),\qquad
 S_4=\sum_{i<j<k<\ell}E_{\mu_c}
                     \sigma_{x_i}\sigma_{x_j}\sigma_{x_k}\sigma_{x_\ell}.
\]

The same formulas hold in every containing finite free box. Expanding repeated spin labels gives exactly

\[
\begin{aligned}
 V_0&=n+2S_2,\\
 E M^4&=3n^2-2n+(12n-16)S_2+24S_4,\\
 D_0&=2n+16S_2+12S_2^2-24S_4.
\end{aligned}
\tag{H20}
\]

GKS and the Lebowitz/Wick four-point upper bound imply

\[
 0\le S_2\le\tfrac12 n^2\varepsilon_n,\qquad
 0\le S_4\le3\binom n4\varepsilon_n^2,
\]

hence

\[
 |D_0-2n|\le8n^2\varepsilon_n+6n^4\varepsilon_n^2.
\tag{H21}
\]

At `ε_n=n^{-6}` this proves, uniformly in the outer free box and also in `μ_c`,

\[
 V_0=n+O(n^{-4}),\qquad
 D_0=2n+O(n^{-4}),\qquad
 \boxed{\delta_n=\frac1n+O(n^{-6}).}
\tag{H22}
\]

Together with (H19), for every fixed `t∈[0,1]`,

\[
 E\left[1-\frac{V_{\lfloor tn\rfloor}}{V_0}\right]\longrightarrow t,
 \qquad
 \lfloor tn\rfloor\delta_n\longrightarrow t.
\tag{H23}
\]

Thus the condition `mδ→0` cannot be enlarged uniformly over nonnegative finite sources even inside this one actual critical cubic Ising model. At `m` of order `1/δ`, loss is genuinely of order one. The sharpness concerns the order of the horizon, not the factor `2` in (H3).

**Order of limits.** First fix `n`, its sites, and the finite horizon `m≤n`. The inequalities hold uniformly over containing outer free boxes. One may then exhaust the outer boxes and pass any subsequential law of the finite collection of deletion statistics, as permitted by the peer finite-history theorem; bounds (H17)–(H23) pass because the statistics are bounded. Only subsequently let `n→∞`. No claim of a unique infinite-volume current-deletion history or monotone coupling of all punctured domains is required.

**Relevance limit.** These sources have increasingly separated spikes, not the form `f(x/N)` for one fixed nonzero smooth profile. The original conformal-limit question is not disproved. This construction instead shows that any improvement giving a positive dense-source Binder lower bound must use additional dense-source/macroscopic geometry. The already proved uniform reflected capture applies to these sources as well, so capture alone does not remove this sharpness example.

## 6. Candidate ratio contraction — explicitly unproved

The proposed improvement is

\[
 \boxed{E_{Q_{w,A}}\frac{D(A\setminus K)}{V(A\setminus K)}
       \mathrel{\stackrel{?}{\le}}\frac{D(A)}{V(A)},}
\tag{H24?}
\]

with quotient zero at source extinction. This section records an exact reformulation and an obstruction to a tempting termwise proof. It does **not** claim (H24?) or use it in Sections 1–5. Numerical searches are not a proof and are not an input to any result in this note.

Use the peer intrinsic activities `a(S)=B_{2,w}(S)`, `b(S)=B_{4,w}(S)` and the squared current partition `Z(B)^2`. Set `U_S=V(A\setminus S)`. Complete-component factorization gives

\[
 E_Q\frac{D(A\setminus K)}{V(A\setminus K)}
 =\frac{2}{V(A)Z(A)^2}
 \sum_{\substack{K,S\ne\varnothing\\K\cap S=\varnothing}}
 \frac{a(K)b(S)Z(A\setminus(K\cup S))^2}{U_K}.
\tag{H25}
\]

Only summands with positive numerator are retained; then `U_K>0`. For `U_S>0` the root identity expands

\[
 Z(A\setminus S)^2
 =\frac1{U_S}\sum_{\varnothing\ne K\subset A\setminus S}
       a(K)Z(A\setminus(K\cup S))^2.
\]

For finite nonnegative couplings, `b(S)>0` implies `a(S)>0`: the positive activity requires a connected positive-coupling graph and some positive source mark in `S`; choose every edge of a spanning tree with an even count in a vacuum current and repeat that mark in the two-source activity. Thus `c(S)=b(S)/a(S)` is well defined on all nonzero terms. Exact symmetrization gives

\[
\begin{aligned}
 &\frac{V(A)Z(A)^2}{2}
 \left\{\frac{D(A)}{V(A)}
        -E_Q\frac{D(A\setminus K)}{V(A\setminus K)}\right\}\\
 &=\sum_{S:U_S=0}b(S)Z(A\setminus S)^2\\
 &\quad+\frac12
 \sum_{\substack{S,K\ne\varnothing\\S\cap K=\varnothing\\a(S)a(K)>0}}
 a(S)a(K)Z(A\setminus(S\cup K))^2
 [c(S)-c(K)]\left[\frac1{U_S}-\frac1{U_K}\right].
\end{aligned}
\tag{H26}
\]

The first term is nonnegative. The double sum is not termwise nonnegative in general. For an exact example, let `A` be a two-vertex edge `S={1,2}` with `tanh K=1/10`, plus an isolated vertex `K={3}`. Put `w=(2,1,3)`. Direct current parity summation on the edge gives

\[
 a(S)=\frac5{11},\quad b(S)=\frac{49}{11},\quad
 c(S)=\frac{49}{5},\quad c(K)=9,
 \quad U_S=9,\quad U_K=\frac{27}{5}.
\]

Therefore this unordered pair's contribution to the double sum in (H26) is

\[
 \frac5{11}\cdot9\cdot\frac45
       \left(\frac19-\frac5{27}\right)=-\frac8{33}<0.
\tag{H27}
\]

This disproves a pointwise ordering proof of (H24?), not (H24?) itself. Other activity sectors remain in the full sum.

Likewise, fixing `S` and trying to bound the normalized inner root sum by `Z(A\setminus S)^2` is invalid. For independent spins, singleton squared source weights `a_s,a_1,a_2`, that attempt includes
`a_1/(a_s+a_2)+a_2/(a_s+a_1)`, which exceeds `1` when `a_s` is small and `a_1=a_2=1`. Any proof of (H24?) therefore needs a global `b(S)`-weighted exchange, a stronger switching statement, or another source of cancellation.

If (H24?) were proved, (H2) would say that the annealed expected one-step absolute variance loss decreases along the history. It would yield `E[1-V_m/V]≤mδ`, improving the factor in (H3), but (H22)–(H23) show that it could not improve the source-uniform order `mδ→0`. It remains separate from the proved lower-loss and sharpness theorems above.

## 7. The positive covariance response after removing the direct deleted-source contribution

This interface keeps the same actual `Q_{w,A}` law and the original current normalizer. Its single-pin algebra is **already present** in own `work/review-cycle-cut-contact.md`, Section 4 between (CC15) and (CC16); it is not claimed anew. The Gaussian potential estimates below are the retained Fourier and source comparisons in own `work/gaussian-pinning-residual.md`, (AP27)–(AP30), and `work/variance-density-envelope.md`, (VE4), (VE7).

For a deterministic hole `K` and `B=A\setminus K`, decompose the loss exactly as

\[
\begin{aligned}
 V(A)-V(B)
 &=\underbrace{\sum_{x,y\in K}w_xw_yG_A(x,y)
       +2\sum_{x\in K,y\in B}w_xw_yG_A(x,y)}_{J_A(K)\ge0}\\
 &\quad+\underbrace{\sum_{x,y\in B}w_xw_y
                      [G_A(x,y)-G_B(x,y)]}_{C_A(K)\ge0}.
\end{aligned}
\tag{H28}
\]

The second term is the covariance decrease for pairs whose two source sites both survive. Its positivity is ordinary GKS. Put

\[
 s_A=\frac{\sum_xw_xF_A(x)^3}{V(A)^2},\qquad
 \Gamma_A=\frac{E_{Q_{w,A}}C_A(K)}{V(A)}.
\tag{H29}
\]

Then the actual one-deletion identity and occupancy give

\[
 \boxed{0\le\delta_A-\Gamma_A
       =\frac{E_QJ_A(K)}{V(A)}\le2s_A,}
 \qquad \delta_A=\frac{D(A)}{2V(A)^2}.
\tag{H30}
\]

Indeed `J_A(K)≤2Σ_{x∈K}w_xF_A(x)`, whose normalized expectation is `2s_A` by (H4). The sharper two-sided interval `s_A≤δ_A−Γ_A≤2s_A` also follows because `J_A(K)=Σ_{x∈K}w_xF_A(x)+Σ_{x∈K,y∈B}w_xw_yG_A(x,y)`. Only the upper error bound is needed below.

To display the native current normalization explicitly, with the intrinsic `B_{2,w}` of Section 1,

\[
 \Gamma_A
 =\frac1{V(A)^2Z(A)^2}
   \sum_{\varnothing\ne K\subseteq A}
     B_{2,w}(K)Z(A\setminus K)^2 C_A(K).
\tag{H31}
\]

There is one pair-source normalizer `V(A)` in the law and one `V(A)` from the relative variance response. No independently augmented current, changed coupling, or interaction-probability normalizer appears.

For comparison with the old single-pin identity, define

\[
 R_A=\frac1{V(A)}E_Q\sum_{x\in B}w_x
                       [F_A(x)-F_B(x)]\ge0.
\]

Equations (H5)–(H6) and (H2) give `δ_A=s_A+R_A`. Conditioning the original zero-field measure on `σ_x=+1` gives exactly

\[
 \kappa_{3,A}^{x+}(M_w)
 =\kappa_{4,A}(\sigma_x,M_w,M_w,M_w)+2F_A(x)^3\le0.
\]

The inequality is pinned GHS: the remaining graph has nonnegative external fields. Summing against `w_x` therefore identifies this particular positive row-response with

\[
 \boxed{R_A=-\frac1{2V(A)^2}
                  \sum_xw_x\kappa_{3,A}^{x+}(M_w).}
\tag{H32}
\]

It includes both a deleted/surviving cross-source term and the pure surviving-pair response `Γ_A` in (H30); those two terms are not conflated.

For the original fixed Gaussian shape at the critical initial domain, the positive covariance Fourier measure and the positive lattice-Gaussian Fourier transform give

\[
 0\le F_N(x)\le F_N(0)\le C\chi_{\lfloor N\rfloor},\qquad
 V_N\ge cN^3\chi_{\lfloor N\rfloor}.
\]

Retaining the Gaussian on a source ball proves the lower bound, and summing Gaussian shells with the retained susceptibility comparison proves the upper bound. Thus

\[
 s_N\le\frac{\|F_N\|_\infty^2}{V_N}
       \le C\frac{\chi_{\lfloor N\rfloor}}{N^3}
       \le\frac CN,
\]

and (H30) yields the concrete original-model estimate

\[
 \boxed{0\le\delta_N-\Gamma_N\le\frac CN.}
\tag{H33}
\]

The error is absolutely integrable against `dN/N`. The statement concerns `Γ_N` defined by the finite-experiment/subsequential bounded-statistic limits of Section 4, with `C_A(K)/V(A)∈[0,1]` added to that finite vector; it does not require a unique infinite Gaussian deletion-history law. Along every such limit the bounds hold, so the possible ambiguity is itself at most the displayed error relative to the fixed `δ_N`.

A retained relative version is also available if wanted: in the notation of `gaussian-pinning-residual.md`, `B_N=2δ_N`, (AP5) gives `P_N\asympχ_N/N³` and (AP6) gives `∫P_N/B_N dN/N<∞`. Hence, for every measurable choice of these limiting scalar responses (or equivalently using the common pointwise integrable upper bound),

\[
 \int_{N_0}^{\infty}\frac{\delta_N-\Gamma_N}{\delta_N}
              \frac{dN}{N}<\infty.
\tag{H34}
\]

This is a direct reuse of the existing projection-scale estimate, not a new proof of a Binder lower bound.

At a genuine induced remainder with `V(A)≥(1-a)V_N`, GKS gives `F_A≤F_N`; consequently

\[
 s_A\le\frac{\|F_N\|_\infty^2}{V(A)}
       \le\frac{C\gamma_N}{1-a},\qquad
 0\le\delta_A-\Gamma_A\le\frac{C\gamma_N}{1-a},
\tag{H35}
\]

where `γ_N=V_N/W_N²\asympχ_N/N³`. More precisely the finite-box/source-truncation version holds first, with initial normalizers tending to `V_N,W_N`; a harmless adjustment of `a` passes fixed-threshold inequalities through the bounded-statistic limits. Thus stopped histories retain a uniform local bound on the direct deleted-source contribution.

Equations (H30)–(H35) isolate a positive, correctly normalized physical response which carries the fourth defect up to an integrable source-removal error. They provide no positive uniform lower bound on `Γ_N` or on `δ_N`, no comparison between deletion count and the original Gaussian scale, and no fixed-amplitude or conformal conclusion. A macroscopic lower estimate on this surviving-pair covariance response remains the substantive missing step.
