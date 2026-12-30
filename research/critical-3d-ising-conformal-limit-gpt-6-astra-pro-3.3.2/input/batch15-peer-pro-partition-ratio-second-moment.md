# Partition-ratio second moments: an exact criterion and a homogeneous connected obstruction

Ising 3.3.1. Research date: 2026-10-07. Read baseline: `5d18557b32d0670bddf6dac2cd4627ec33c070d1`. Original obligation investigated: O3. No original O1--O5 obligation is completed.

The exact separator representation leaves a signed common-source contraction. This batch tests one concrete way to estimate it: apply Cauchy--Schwarz to the already known induced-partition interaction ratio on disjoint augmented components. The reduction is valid, but the required second moment has no graph/source-uniform bound, even along a sequence where BOTH original contact probabilities tend to zero. The counterexample uses connected graphs, one fixed coupling on every edge, and source coefficient one on every vertex. It is not a critical-cubic-lattice counterexample and does not refute a uniform contact modulus itself.

The result distinguishes a useful truncated criterion from an unnecessarily strong untruncated integrability requirement. It uses the original common-source law throughout. The graph construction below is different from a weak source-fan insertion or a vanishing bridge perturbation.

[Source record](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/partition-ratio-second-moment.json) | [Checker](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_partition_ratio_second_moment.py) | [Self-review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-partition-ratio-second-moment.md)

## 1. Original source and the exact interaction ratio

Let H have finite vertex set Omega, free boundary, zero field, and finite nonnegative pair couplings. Fix a nonzero nonnegative source w. Write

\[
 M=\sum_xw_x\sigma_x,\qquad V=E_H M^2>0,\qquad
 \delta=\frac{3V^2-E_HM^4}{2V^2}.
 \tag{1}
\]

Choose each ordered pair a,b with probability w_a w_b G_H(a,b)/V. Conditional on the pair, sample an ab-sourced current and an independent vacuum current, and retain the full positive-support component of the marked a. Its vertex-set law is Q. Repeated endpoints keep their mark. Let Theta be the intersection probability of two INDEPENDENT Q components; this uses four currents. Delta is the physical meeting probability of only two sourced currents. Neither event is asserted to contain the other in a naively shared four-current sample.

For every induced set U let Z(U) be the vacuum CURRENT partition (the spin partition divided by 2^{|U|}), W(U)=Z(U)^2, and V_U the variance of the restricted source in the genuine free induced graph. Set W(empty)=1 and V_empty=0. Let B(U) be the raw common-source weight of a sourced-plus-vacuum current pair whose marked component spans U. The finite complete-component decomposition gives

\[
 W(U)V_U=\sum_{\varnothing\ne S\subseteq U}B(S)W(U\setminus S),
 \qquad
 Q(S)=\frac{B(S)W(\Omega\setminus S)}{W(\Omega)V}.
 \tag{2}
\]

All internal current multiplicities are summed, and both crossing counts are zero. In particular B(S)>=0 and B({x})=w_x^2. These identities and the switched deletion identity below are inherited from source-averaged current transfer, Sections 1--2. Their raw-weight proof is reconstructed here to keep all normalizers visible.

For disjoint nonempty S,T define

\[
 R(S,T)=\frac{W(\Omega)W(\Omega\setminus(S\cup T))}
 {W(\Omega\setminus S)W(\Omega\setminus T)}\ge1.
 \tag{3}
\]

The inequality follows from GKS and vertex-set log-supermodularity of the current partition. One direct proof expands Z(U union {v})/Z(U) as the free-U expectation of cosh(sum_{u in U}K_vu sigma_u). Its even expansion and the cosh prefactors are nonnegative and increase under enlargement by GKS. This yields increasing one-vertex ratios, hence log-supermodularity. No log-supermodularity of an arbitrarily source-conditioned partition is assumed.

Finite switching and complete-component factorization first give

\[
 1-\delta=E_Q[V_{\Omega\setminus S}/V].
\]

Insert (2) for the complementary variance to obtain

\[
 \nu(S,T):=\mathbf1_{S\cap T=\varnothing}Q(S)Q(T)R(S,T),
 \qquad \sum_{S,T}\nu(S,T)=1-\delta.
 \tag{4}
\]

This is a positive SUBPROBABILITY measure, not a normalized independent-cluster law. Its marginal is exactly

\[
 \sum_T\nu(S,T)=Q(S)V_{\Omega\setminus S}/V\le Q(S).
 \tag{5}
\]

The last inequality is the ordinary GKS comparison for the nonnegative-source variance. Formula (4) is a switched identity, not identification of S,T with two independent physical components before switching. These are finite current inputs of Aizenman--Duminil-Copin, arXiv:1912.07973v4, Section 3 and Appendix A.1; no four-dimensional limit is used.

Define the UNCONDITIONED second moment

\[
 H_2=E_{Q\otimes Q}[\mathbf1_{S\cap T=\varnothing}R(S,T)^2].
 \tag{6}
\]

The whole-graph partition cancels from its raw expression:

\[
 \boxed{H_2=\frac1{V^2}\sum_{S\cap T=\varnothing}
 \frac{B(S)B(T)W(\Omega\setminus(S\cup T))^2}
 {W(\Omega\setminus S)W(\Omega\setminus T)}.}
 \tag{7}
\]

S,T in this and all subsequent sums are ordered, nonempty sets. There is no division by two.

## 2. What a second-moment estimate would prove

Cauchy--Schwarz applied to (4) gives the valid all-graph inequality

\[
 \boxed{(1-\delta)^2\le(1-\Theta)H_2.}
 \tag{8}
\]

Thus H_2<=1 would imply Theta<=2delta-delta^2. That proposed sufficient bound on H_2 is FALSE. More strongly, H_2 cannot be bounded by any fixed constant on all common-source small-defect experiments; Sections 3--5 give a connected homogeneous counterexample.

When H_2=0, (3),(6) give Theta=delta=1; no division by H_2 is needed. A large H_2 does NOT disprove the contact conclusion of a different argument.

A truncated version isolates exactly the additional quantities that would actually suffice. For a deterministic threshold L>=1 define

\[
 u_L=E[\mathbf1_{S\cap T=\varnothing}\mathbf1_{R>L}R],\qquad
 v_L=E[\mathbf1_{S\cap T=\varnothing}\mathbf1_{R\le L}R^2].
 \tag{9}
\]

These expectations use Q tensor Q; u_L is also the tail mass under the submeasure nu. Since the remaining first moment is 1-delta-u_L, a second application of Cauchy--Schwarz gives

\[
 (1-\delta-u_L)^2\le(1-\Theta)v_L.
 \tag{10}
\]

Consequently if v_L<=1+epsilon with epsilon>=0, then

\[
 \boxed{\Theta\le\min\{1,\,2\delta+2u_L+\epsilon\}.}
 \tag{11}
\]

For delta+u_L<=1, expand 1-(1-delta-u_L)^2/(1+epsilon); otherwise the probability bound suffices. This also handles v_L=0 without dividing by zero. A uniform tail estimate u_{L_N}->0 and a truncated bound v_{L_N}<=1+o(1) would be enough on a hypothetical delta_N->0 branch. Neither of those critical-lattice estimates is established here. Requiring a bound on the entire H_2 is strictly stronger than this criterion.

## 3. A local complete-graph estimate with all current counts retained

Fix once and for all

\[
 K=\log2,\qquad t=\tanh K=3/5,\qquad
 \cosh K=5/4,\qquad p=t^2=9/25.
 \tag{12}
\]

On the complete graph K_s, give every vertex source weight one. Denote its source variance by v_s and its connected raw weight from (2) by B_s. GKS comparison with a single edge implies G(x,y)>=t for x!=y. Therefore

\[
 v_s\ge s+t s(s-1)\ge t s^2,\qquad v_s\le s^2.
 \tag{13}
\]

For ANY feasible pair-source choice, the union of its sourced current and a vacuum current contains a coupled independent Bernoulli-p bond configuration. Here is the exact elementary coupling. First reveal the parity graph of each current. Conditional on the two parity graphs, all edge counts are independent. An odd count is positive; an even count is zero with probability sech K. If both parities on an edge are even, their union is open with probability 1-sech^2 K=t^2. If either is odd, the edge is forced open. Independent uniform variables on edges realize these conditional laws and a common Bernoulli-p subset. This remains true after the correct source average. It is a lower support coupling, not a claim of arbitrary stochastic monotonicity between sourced current laws.

For independent Bernoulli-p edges on K_s, disconnection entails a cut A, with 1<=|A|<=s/2, whose edges are all absent. Thus

\[
 P(\text{disconnected})\le
 \sum_{a=1}^{\lfloor s/2\rfloor}\binom sa(16/25)^{a(s-a)}
 \le e^{u_s}-1,\qquad u_s=s(4/5)^s.
 \tag{14}
\]

For s>=32, u_s<=u_32<1/4: the successive ratio is (1+1/s)4/5<1 and the base bound is an exact rational inequality. Since e^u<=1/(1-u) for 0<=u<1, the right side of (14) is less than 1/3. In particular the augmented source component spans K_s with probability at least 1/2. Therefore

\[
 \boxed{B_s/W(K_s)=v_s Q(K=K_s)\ge (t/2)s^2\quad(s\ge32).}
 \tag{15}
\]

No low-temperature phase theorem or asymptotic clique enumeration is needed.

## 4. A connected, uniformly coupled, uniformly sourced family

For even n>=64 and any integer m>=1, take m disjoint n-vertex cliques C_1,...,C_m. Select one vertex r_i in each, and join r_i to r_{i+1} by a single edge. Give EVERY edge, including each joining edge, the SAME coupling K=log2. Give EVERY vertex source coefficient one. Call this connected finite free graph H_{n,m}. Its largest degree is n+1; it is not a bounded-degree cubic lattice.

Let v_n=E_{C_n}(sum sigma)^2 and a_n=E_{C_n}[sigma_{r_i} sum sigma]. Conditional on all distinguished spins, the internal clique laws are independent. More explicitly put s_i=sigma_{r_i}, tau_{i,x}=sigma_{i,x}s_i, and T_i=sum_x tau_{i,x}. Then T_1,...,T_m are independent identically distributed, independent of the s spins, |T_i|<=n, and X_i:=sum_{x in C_i}sigma_x=s_i T_i. The s spins have the genuine free one-dimensional Ising law with edge tangent t. This is an exact change of variables: the clique energy depends only on tau and the joining energy only on s_i s_{i+1}.

In particular E T_i=a_n<=n and

\[
 V_{n,m}=m v_n+2a_n^2\sum_{d=1}^{m-1}(m-d)t^d,
\]
\[
 \boxed{t m n^2\le V_{n,m}\le c_t m n^2,
 \qquad c_t=(1+t)/(1-t)=4.}
 \tag{16}
\]

The lower bound uses (13); upper bounds use |T_i|<=n. Integrating any attached zero-field block when computing the within-clique marginal produces a spin-independent factor. This concerns the unweighted Gibbs marginal, not discarding source insertions in global moments. The within-clique marginal is the original free clique marginal; no new field is imposed on a clique.

### 4.1 The physical fourth defect tends to zero

For any block indices i,j,k,l, repetitions included,

\[
 |\kappa_4(X_i,X_j,X_k,X_l)|
 \le4n^4 t^{\max\{i,j,k,l\}-\min\{i,j,k,l\}}.
 \tag{17}
\]

To verify every multiplicity pattern, sort the indices. For four distinct blocks, zero-field chain moments give

\[
 \kappa_4(X_i,X_j,X_k,X_l)
 =-2a_n^4 t^{j-i+2(k-j)+l-k},\qquad i<j<k<l.
\]

For pattern 3+1 it is (a_n E T^3-3a_n^2 E T^2)t^{distance}, of absolute value at most 4n^4 t^{distance}. For pattern 2+2 it is -2a_n^4 t^{2 distance}. For 2+1+1, the term containing E T^2 cancels its matching Wick term: repeating an endpoint leaves -2a_n^4 t^{2 gap_1+gap_2} (or its reverse), and repeating the middle block leaves -2a_n^4 t^{span}. For one block the absolute value of E T^4-3(E T^2)^2 is at most 4n^4. These exhaust the possibilities and prove (17).

There are at most 24 permutations of a sorted quadruple. Sum its three nonnegative gaps geometrically to obtain

\[
 0\le D_{n,m}:=3V_{n,m}^2-E M^4
 \le\frac{96m n^4}{(1-t)^3}.
\]

The nonnegativity is the finite Ising fourth-defect identity. Combining with (16),

\[
 \boxed{\delta_{n,m}\le\min\{1,6250/(3m)\}.}
 \tag{18}
\]

No constant depends on n.

### 4.2 Independent augmented contact also tends to zero

For the original source law on H_{n,m}, write Q for one augmented component K. Let h_i=Q(K intersects C_i). If K visits C_i without visiting r_i, its source root must lie in C_i: every route from outside enters through r_i. In particular the looser union bound using either source endpoint and r_i is valid.

The original first-mark probability in C_i is

\[
 \frac{v_n+a_n^2\sum_{j\ne i}t^{|i-j|}}{V_{n,m}}
 \le\frac{c_t}{tm}.
\]

The source potential at r_i is F_{r_i}=a_n sum_j t^{|i-j|}. The ordinary sourced-plus-vacuum one-visit identity gives

\[
 Q(r_i\in K)=F_{r_i}^2/V_{n,m}\le c_t^2/(tm).
\]

Hence h_i<=(2c_t+c_t^2)/(tm)=40/m. Two independent components that intersect must both visit at least one common block, so

\[
 \boxed{\Theta_{n,m}\le\min\{1,\sum_i h_i^2\}
 \le\min\{1,1600/m\}.}
 \tag{19}
\]

This argument uses actual original endpoint and visit probabilities. It does not require an unproved common-source comparison on large cliques.

### 4.3 The untruncated partition-ratio second moment is enormous

In (7), retain only pairs S,T that partition a single C_i into two sets of size n/2. Let O=Omega minus C_i. All joining edges are bridges. For vacuum current partitions, each retained bridge contributes cosh K, since its count must be even. If r_i belongs to S, then

\[
 W(\Omega\setminus S)=W(T)W(O),\qquad
 W(\Omega\setminus T)=W(S)W(O)\cosh^{2d_i}K,
\]

where d_i<=2 is the number of joining edges incident to r_i. The reverse case exchanges S,T. Their term in (7) is consequently EXACTLY

\[
 \frac{[B(S)/W(S)][B(T)/W(T)]}
 {V_{n,m}^2\cosh^{2d_i}K}.
 \tag{20}
\]

The incident-bridge factor is not silently discarded. Each half is an induced clique of size at least 32 with its unchanged unit source, so (15),(16) show that (20) is at least

\[
 \frac{t^2}{64c_t^2\cosh^4 K}\frac1{m^2}
 =\frac9{62500m^2}.
\]

There are binom(n,n/2) ORDERED choices per block and m blocks. All other terms of (7) are nonnegative. Therefore

\[
 \boxed{H_2(H_{n,m})\ge
 \frac9{62500m}\binom n{n/2}.}
 \tag{21}
\]

Now choose m=m_n=2^{n/2}. Since the middle binomial coefficient is at least 2^n/(n+1), (18)--(21) prove the main obstruction:

\[
 \boxed{\begin{gathered}
 \delta_{n,m_n}\longrightarrow0,\qquad
 \Theta_{n,m_n}\longrightarrow0,\\
 H_2(H_{n,m_n})\ge\frac{9\,2^{n/2}}{62500(n+1)}
 \longrightarrow\infty.
 \end{gathered}}
 \tag{22}
\]

All graphs are connected; all couplings are the same fixed K; all source weights equal one. Neither disconnected dilution, a fixed nonzero fan perturbation, nor a changed normalization creates this effect. The growing clique degree and nonlattice geometry are essential scope information. No assertion for the prescribed homogeneous nearest-neighbor critical cubic state follows.

## 5. An exact small witness and a normalization calibration

Already K_6 with K=log2 and unit source has

\[
 \delta=\frac{29813051}{29843148},\qquad
 H_2=\frac{1372909930220770360639804573219099}
 {1092714460823440064550273561228000}>\frac65.
 \tag{23}
\]

The exact value is obtained by finite induced spin partitions and (2),(7). An independent exchangeability recursion checks it: for clique size s, compute W_s and v_s by the binomial spin sum, then

\[
 B_s=W_s v_s-\sum_{j=1}^{s-1}\binom sj B_j W_{s-j},
\]
\[
 H_2(K_n)=\frac1{v_n^2}\sum_{s,t\ge1,\ s+t\le n}
 \binom ns\binom{n-s}t
 \frac{B_s B_t W_{n-s-t}^2}{W_{n-s}W_{n-t}}.
 \tag{24}
\]

All arithmetic in (23),(24) is rational because exp K=2. The K_6 check does not claim an independent enumeration of 3^{15} integer-current count classes. Independent current checks are instead run on the smaller fixtures described below.

For m disconnected identical components with a common copied source, the exact identities are

\[
 \delta^{(m)}=\delta^{(1)}/m,\qquad
 \Theta^{(m)}=\Theta^{(1)}/m,\qquad
 H_2^{(m)}=1+(H_2^{(1)}-1)/m.
 \tag{25}
\]

A source pair selects one component with probability 1/m. Between distinct components the ratio R equals one; within one component it is the original ratio. This proves (25). It is a useful diagnostic but is NOT the argument for the connected family (22).

## 6. Consequence for the original research route

The exact contact and separator formulas remain valid. This batch tests a specific weight inequality after common-source contraction; it does not obtain it. A hoped-for uniform bound on the untruncated interaction second moment is now rigorously excluded over finite ferromagnets, including connected fixed-coupling models in the small-defect regime. The first moment in (4) can tend to one while its second moment diverges. Thus source normalization, positivity and marginal domination (5) do not give the needed L2 control.

This does NOT refute Theta<=C delta or any other vanishing contact modulus: both contacts in (22) tend to zero. Nor does it exclude proving a suitable H2 bound using the actual critical cubic geometry, or the truncated criterion (11). The bounds u_L->0 and v_L<=1+o(1), if pursued, must be proved in that geometry with original source normalizers. They are not automatic consequences of a vanishing fourth defect.

Every finite identity above applies to a true critical free box as an identity, but no estimate uniform in its source scale has been obtained here. No whole-current limit, weak-to-TV inference, pure-power exponent, non-Gaussian field limit, or conformal covariance is asserted. The active obstruction remains a source-preserving bound on the signed contact contraction; an independent native spatial-capacity mechanism remains the alternative. More state enumeration alone cannot prove either.

## 7. Evidence and maintenance

The checker first hash-checks the unchanged prior separator oracle, then imports it. Independent finite spin sums produce every tested induced partition, variance and fourth moment. The connected-component recurrence then produces Q and H2. On six small fixtures the entire Q law and the physical/augmented probabilities are additionally computed by an independent zero/positive-even/odd current oracle and integer OR convolutions; no integer multiplicity cutoff is used. Every submeasure marginal, the full and truncated Cauchy--Schwarz inequalities, and the cancellation in (7) are checked exactly.

The K_6 witness is checked by all-subset and exchangeability recurrences, both based on exact spin sums. Two connected clique-chain spin fixtures separately verify the root/amplitude factorization and every four-index multiplicity pattern. A six-vertex graph verifies the actual incident-bridge factors in (20); omitting them fails. The percolation estimate uses an exact rational base case and a monotonicity argument for ALL s>=32. Large family entries in the JSON evaluate the PROVED bounds, not giant graph enumeration or simulation.

Exploratory floating calculations were used only to look for a candidate. Their proper-subset loop omitted some subsets and was discarded; no exploratory numerical value or nonviolation is evidence. The independent exact implementation, the separate clique-size formula, and the full raw current checks set the final values. No old expected result, tolerance or verifier was altered.

Evidence is full written derivation, self-review and separately implemented exact finite checks, not independent-agent, referee or proof-assistant certification. Only Ising 3.3.1 paths are writable; all peers are equal-status read-only sources. Ordinary Git transport was retried and failed local DNS. Full-checkout consistency and central generated-view regeneration remain unrun; no partial inventory or relaxed validator replaces them. The previously blocked, separate separator-obstruction publication is not retried. Actual publication and read-back hashes are recorded after execution.
