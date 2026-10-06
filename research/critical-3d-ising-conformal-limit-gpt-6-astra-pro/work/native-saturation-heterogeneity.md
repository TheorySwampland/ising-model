# Native saturation: query heterogeneity, fully averaged sharpness, and a seed-budget obstruction

Research date: 2026-10-06. Inspected baseline: `47de2859e1ed346810938bc983b4fdd9d62414cd`; publication of the separately checked boundary-window result is `ef12b2cc7853ac3d63b89d550e0f0f504164c25d`. Original obligation investigated: O3. No original obligation is completed.

The new native-saturation budget is an upper bound controlled by the original fourth defect. This note tests a possible converse: whether about the inverse defect many native seeds must produce a macroscopic variance loss. That converse is false for general finite Ising graphs, even with unit source weights. An exact query-quantile criterion identifies the missing hypothesis. A second result makes the inherited constant 2/3 sharp after complete same-source averaging, not just on a fixed total-current allocation fiber.

[Source record](../input/sources/native-saturation-heterogeneity.json) | [Exact checker](../checks/check_native_saturation_heterogeneity.py) | [Check report](../output/native-saturation-heterogeneity-checks.json)

## 1. Retained experiment and its exact transform

Use a finite zero-field free ferromagnetic Ising graph H and a nonzero deterministic nonnegative source w. Let M be its spin sum, V=E M^2, and

\[
\delta=\frac{3V^2-E M^4}{2V^2}.
\]

The law Q chooses ordered marks (a,b) with probability w_a w_b G(a,b)/V, samples the original sourced parity graph, and keeps the marked component C. Repeated marks cancel from the parity boundary but remain marked vertices. The two independent native components have intersection probability theta. The pinned second-unit pairing theorem gives (2/3)delta <= theta <= delta.

For a fresh independent sourceless parity graph eta and k independent original Q-seeds C_i, set S_k=sat_eta(union_i C_i). The same eta is used for the whole union. Define ell(S)=1-V_(H minus S)(w)/V, where the numerator is the fresh free induced-graph variance, and b_k=E ell(S_k). These are precisely the conventions of [native-parity-saturation.md](native-parity-saturation.md).

For an independent query C define r(C)=Q(C' intersects C). The finite vacancy factorization gives

\[
E_\eta\ell(\operatorname{sat}_\eta(A))=Q(C\cap A\ne\varnothing).
\]

To recall its scope, fixing the complete even components touching A, with union S and internal weight W, gives even weight W Z_even(H minus S). The weight of a sourced configuration avoiding A is the same quantity times V_(H minus S)(w). Summing and dividing by Z_even(H)V proves the identity. The background is independent of A. Conditioning on the query C then yields

\[
 b_k=E_Q[1-(1-r(C))^k],\qquad E_Qr=\theta,
 \qquad \tfrac23\delta\le\theta\le\delta.                 \tag{1}
\]

This transform and its finite inequalities are inherited inputs, not new discoveries. No assertion about arbitrary successive deletions, changed source laws, or CJN coupling monotonicity is used.

## 2. Exact inverse-defect quantile criterion

Consider any sequence of these experiments with delta_N>0 and delta_N -> 0. Fix s>0, put k_N=ceil(s/delta_N), and R_N(C)=r_N(C)/delta_N. Then

\[
 \boxed{\left|b_{k_N,N}-E_{Q_N}(1-e^{-sR_N})\right|
       \le \frac{2\delta_N}{s}.}                         \tag{2}
\]

Consequently the following are equivalent: b_(k_N,N) -> 0 for one fixed s>0; R_N -> 0 in Q_N-probability; and b_(k_N,N) -> 0 for every fixed s>0. A positive liminf of b_(k_N,N) is equivalent to the existence of epsilon,p>0 such that

\[
 \liminf_N Q_N(r_N(C)\ge\epsilon\delta_N)\ge p.          \tag{3}
\]

**Proof.** Uniformly for 0<=r<=1 and integer k>=1,

\[
 0\le e^{-kr}-(1-r)^k\le 1/k.
\]

For r<=1/2, use -log(1-r)-r <= r^2/[2(1-r)] <= r^2 and 1-e^{-x}<=x. The difference is at most k r^2 e^{-kr} <= 4/(e^2 k) < 1/k. For r>1/2 it is at most e^{-k/2} <= 1/k, since sup_(x>0) x e^{-x/2}=2/e<1. The endpoint r=1 is covered by the second case. If k=ceil(s/delta), the additional exponent-rounding difference is at most r exp(-sr/delta) <= delta/(es). Also 1/k<=delta/s. This proves (2).

For any epsilon>0, E(1-e^{-sR}) >= (1-e^{-s epsilon})P(R>=epsilon). Conversely convergence of R to zero in probability implies convergence of this bounded expectation to zero. For positive liminf, (3) gives an immediate lower bound. In the reverse direction use E(1-e^{-sR}) <= (1-e^{-s epsilon})+P(R>epsilon), and choose epsilon small relative to that positive liminf. This proves every quantifier above. No common probability space is required. QED.

Although E R_N lies between 2/3 and 1, its mean alone does not give (3). Uniform integrability of R_N would suffice: a positive fraction of its mean would then remain in a fixed bounded interval away from zero, forcing a positive probability there. A convenient stronger sufficient hypothesis is E r_N^2 <= C delta_N^2. Indeed the already proved saturation lower bound gives, for every such finite experiment,

\[
 b_{\lceil s/\delta\rceil}
 \ge \frac{4s}{9(1+sC)}.                                 \tag{4}
\]

Use b_k>=k theta^2/[theta+(k-1)E r^2], theta>=2delta/3, theta<=delta, k>=s/delta and k-1<s/delta. Neither uniform integrability nor this second-moment bound has been proved for the prescribed critical source sequence. Even a positive inverse-defect loss would not itself prove a fixed positive lower bound on delta; it is only a calibrated amplification step.

## 3. A native path computation and fully source-averaged sharpness

Let P_m be the path on vertices 1,...,m, with unit source weight at every vertex and uniform finite coupling K_m=atanh(t_m), where

\[
 t_m=1-m^{-3},\qquad m\ge2.
\]

Write Y_m for the source sum, v_m=E Y_m^2 and delta_m^path for its fourth defect. On a free path,

\[
 v_j(t)=j+2\sum_{d=1}^{j-1}(j-d)t^d,\qquad v_0(t)=0.
                                                               \tag{5}
\]

Every two-point function on P_m is t_m^{|a-b|}. Hence t_m^{m-1} <= v_m/m^2 <= 1, so v_m/m^2 -> 1. Independent edge-spin variables have probability (1+t_m)/2 of being +1. With probability [(1+t_m)/2]^(m-1) -> 1 all spins align; thus E Y_m^4/m^4 -> 1 and delta_m^path -> 1.

A forest has only the empty sourceless parity graph. The parity graph with two distinct path marks is exactly their joining interval; coincident marks give the marked singleton. Conditional native ordered endpoints have the original probability

\[
 Q_m^{path}(a,b)=t_m^{|a-b|}/v_m.                         \tag{6}
\]

This law is uniformly asymptotic, in density ratio, to two independent uniform vertices because t_m^{m-1}->1 and v_m/m^2->1. For a query interval with endpoints a<=b its exact native hit probability is

\[
 h_m(a,b)=1-\frac{v_{a-1}(t_m)+v_{m-b}(t_m)}{v_m}.       \tag{7}
\]

The two missed possibilities put both new endpoints strictly to the left or strictly to the right. Repeated endpoints and singleton queries are included. Uniformly over a,b, after writing x=a/m and y=b/m, (7) tends to

\[
 h(x,y)=1-x^2-(1-y)^2=2y-y^2-x^2,\qquad 0\le x\le y\le1.
\]

The ordered pair (x,y) has limiting density 2 on this triangle. Direct polynomial integration gives

\[
 E h=\frac23,\qquad E h^2=\frac{22}{45}.                  \tag{8}
\]

In particular theta_m^path -> 2/3 whereas delta_m^path -> 1. Therefore

\[
 \boxed{\theta_m^{path}/\delta_m^{path}\longrightarrow2/3.}       \tag{9}
\]

This proves sharpness of the universal marked-odd-component comparison after summing all current multiplicities and the entire same-source endpoint law. There is no conditioning on a fixed total current, a single source channel, or distinct marks. Every member has finite coupling. The coupling varies with m; (9) is not a sharpness assertion restricted to one fixed temperature, the full cubic graph, or full-current-support intersection.

## 4. Uniform-source Ising counterexample to inverse-defect amplification

Take the disjoint union H_m of P_m above and n_m=m^3 isolated spins, with unit source weight at EVERY vertex. Let X_m be the full source sum. Define

\[
 V_m=n_m+v_m,\qquad p_m=v_m/V_m,\qquad
 \delta_m=\frac{n_m+\delta_m^{path}v_m^2}{V_m^2}.          \tag{10}
\]

The fourth-cumulant formula is exact, by independence of components; each isolated spin contributes 2 to the negative fourth cumulant. It follows that

\[
 V_m\sim m^3,\quad p_m\sim m^{-1},\quad \delta_m\sim m^{-2}.
                                                               \tag{11}
\]

The original native law chooses the path sector with probability p_m and each dust singleton with probability 1/V_m. A dust query has r=1/V_m, and a path query has r=p_m h_m. Consequently, for EVERY integer k>=1,

\[
 \boxed{b_{k,m}=\frac{n_m}{V_m}\left[1-(1-V_m^{-1})^k\right]
       +p_m E_{Q_m^{path}}\left[1-(1-p_m h_m)^k\right]
       \le p_m+\frac{k}{V_m}.}                           \tag{12}
\]

This is the actual expected fresh-graph variance loss from the inherited experiment: the sourceless parity background is empty on H_m, so saturation does nothing, and (1) applies directly. It is not a surrogate random-set model.

For k_m=ceil(s/delta_m), with any fixed s>0, (11)-(12) show b_(k_m,m) -> 0. More precisely,

\[
 \boxed{m\,b_{\lceil s/\delta_m\rceil,m}\longrightarrow1+s.}    \tag{13}
\]

For the dust term, k_m/V_m -> 0 and m k_m/V_m -> s. The inequalities kz-binomial(k,2)z^2 <= 1-(1-z)^k <= kz show that its contribution after multiplication by m tends to s. For the path term, k_m p_m -> infinity, m p_m -> 1, and h_m converges in distribution to h(x,y)>0 almost surely under the triangle density. Splitting into h_m<=epsilon and its complement proves E(1-p_m h_m)^(k_m) -> 0. Thus its contribution tends to 1. This proves (13) without a simulation or a zero-temperature substitution.

The query moments also follow exactly from the sector decomposition:

\[
 \theta_m=\frac{n_m}{V_m^2}+p_m^2 E h_m,\qquad
 q_{2,m}:=E r_m^2=\frac{n_m}{V_m^3}+p_m^3 E h_m^2.
\]

Equations (8),(11) yield

\[
 m^2\theta_m\to\frac23,\qquad
 m^3q_{2,m}\to\frac{22}{45},\qquad
 \frac{q_{2,m}}{\theta_m^2}\sim\frac{11}{10}m.            \tag{14}
\]

Under Q_m, R_m=r_m/delta_m tends to zero in probability: the path sector has probability p_m->0 and the dust value 1/(V_m delta_m)->0. Nevertheless E R_m=theta_m/delta_m -> 2/3. The positive mean is carried by rarer path queries with larger rescaled hit probability. Uniform integrability is exactly what fails here.

There is a wider obstruction to choosing a fixed power solely from the defect. Replace n_m by floor(m^(2+epsilon)), where 0<epsilon<2. Then V_m~m^(2+epsilon), p_m~m^(-epsilon), delta_m~m^(-2epsilon). For any prescribed alpha>0 choose epsilon also satisfying 2 alpha epsilon < 2+epsilon. Equation (12) implies

\[
 b_{\lceil\delta_m^{-\alpha}\rceil,m}\longrightarrow0.          \tag{15}
\]

Thus no fixed inverse power of delta alone is a graph-uniform guarantee of macroscopic loss. This corollary varies the graph family with alpha; it does not assert failure for every alpha in the single n_m=m^3 family.

## 5. Scope, verification, and return to the original obstruction

The examples have maximum degree two and can be embedded as finite nearest-neighbor subgraphs of Z^3. They have uniformly unit source weights, and the individual normalized source coefficient 1/sqrt(V_m) tends to zero. They are nevertheless DISCONNECTED models with deleted ambient edges, and their positive coupling K_m tends to infinity. They are not the specified critical nearest-neighbor model or its finite-box approximations. Equations (13)-(15) refute only a general implication from finite saturation identities and the size of delta. They neither refute critical native meeting nor prove any CFT failure.

The checker uses independent integer spin enumeration on each path, direct original-endpoint intersection sums, and a separate Markov recursion for the union of deleted path sites and the number of distinct dust sites. The latter computes fresh induced-graph variances after deletion and checks (12) against (1). It covers six finite path sizes, 83 interval identities and 18 seed-union levels. Polynomial integrals verify (8). General quantifiers, the exponential approximation, and all-size limits rest on the written proof. No independent-agent review or proof-assistant certification is claimed.

These are two useful auxiliary outcomes: a sharp universal constant at the fully averaged level, and an exact failed-converse mechanism. They supply no positive critical-scale defect. The boundary route still needs bounded r^3 m_r^2/chi_r from [the one-window theorem](boundary-window-boundedness-equivalence.md). The native challenger still needs an actual critical geometric lower estimate at the unchanged source law. Increasing the number of seeds or using a bounded first moment cannot replace that estimate. A proposed amplification step must now state and prove its query-quantile or other nonconcentration input. The original O1-O5 obligations remain open.
