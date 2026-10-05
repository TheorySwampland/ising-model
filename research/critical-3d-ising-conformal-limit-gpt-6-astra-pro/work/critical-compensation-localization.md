# Localizing the unbounded current compensation by finite spin partitions

Research date: 2026-10-05. Read-only live baseline: `b1dc007ec7b05d9265eae84f8639e8364dd5ec91`. Original obligation investigated: O3. The predecessor remains read-only. All five complete CFT obligations remain open. The pending front-page synchronization is a separate batch; historical proof and evidence files are not rewritten.

The target of a size-independent reverse comparison A<=2 delta was examined, but this investigation supplies neither a proof nor a counterexample. The new result is a localization of its exact positive correction. A weighted two-cluster measure has both marginals dominated by the original one-cluster law. Consequently even an unbounded induced-partition ratio has a tail bounded by a rooted-cluster escape probability. At the exact three-dimensional critical free state this proves total-variation convergence of the weighted correction, not only of bounded current events. A second deduction brackets A, delta and the correction using only finite free/wired spin partition functions and second moments. The brackets are exterior-uniform and become sharp for each FIXED source. No radius bound uniform in growing source scale, fixed transfer factor, or nonvanishing critical fourth defect is obtained.

There is important pre-existing work. [The source-averaged current note](source-averaged-current-transfer.md) already gives the finite component recursion and exact compensation. [Critical rooted exhaustion](critical-rooted-exhaustion.md) already proves finite-source full rooted-current total-variation convergence. [Wired-source brackets](wired-source-brackets.md) already gives complete finite certificates for delta using a wired FK marked submeasure and parity/reliability observables. The present construction is a partition-only alternative, especially for the separate augmented probability A and its unbounded correction; it is not the first fixed-source thermodynamic limit or the first finite fourth-defect certificate. General analytic statements rely on the written proofs and the explicitly scoped inputs in [the source record](../input/sources/critical-compensation-localization.json).

## 1. The same source and the exact finite cluster weights

Let H be a finite free, zero-field pair-ferromagnetic Ising graph with finite nonnegative couplings. A nonzero nonnegative source w has finite support, M=sum_x w_x sigma_x, v_H=E_H M^2>0, and

\[
 \delta_H=-\kappa_{4,H}(M)/(2v_H^2).
 \tag{1}
\]

Choose an ordered endpoint pair (a,b) with probability w_a w_b G_H(a,b)/v_H, and independently choose a current with source a triangle b and a sourceless current. Let C be the COMPLETE union component of the marked a. A repeated pair a=b still has a marked vertex. Denote its vertex-set law by pi_H. Draw C_1,C_2 independently with this same law and put A_H=P(C_1 intersects C_2). The original physical delta_H uses two sourced currents, whereas A_H uses four currents. Their distinction and the repeated marks are never discarded.

For S subset H put Z_0(S)=2^(-|S|)Z_spin(S), W(S)=Z_0(S)^2 and v(S)=E_S(sum_(x in S)w_x sigma_x)^2 in the FREE INDUCED graph. Set W(empty)=1 and v(empty)=0. All retained couplings are inherited unchanged. Let b_w(S) be the nonnegative unnormalized spanning connected pair-current weight, with the source pair averaged by w_a w_b in its first current and empty source in its second. Set b_w(empty)=0. The established finite component decomposition is

\[
 W(S)v(S)=\sum_{\varnothing\ne T\subseteq S}b_w(T)W(S\setminus T),\qquad
 \pi_H(S)=\frac{b_w(S)W(H\setminus S)}{W(H)v_H}.
 \tag{2}
\]

The first equality is also a triangular recurrence for b_w. Each b_w(S) depends only on the induced graph S and the restricted source, not on the exterior. Zero source weight on S makes b_w(S)=0. Source endpoints in different connected components give no contribution.

For disjoint, nonempty S,T define

\[
 R_H(S,T)=\frac{W(H)W(H\setminus(S\cup T))}
 {W(H\setminus S)W(H\setminus T)},
\]
\[
 \nu_H(S,T)=\frac{b_w(S)b_w(T)W(H\setminus(S\cup T))}{W(H)v_H^2}
           =\pi_H(S)\pi_H(T)R_H(S,T).
 \tag{3}
\]

Define nu_H to be zero on intersecting pairs. Induced-partition log-supermodularity gives R_H>=1. One way to check its direction is to insert the vertices of S: the reciprocal deletion ratio is the expectation of an even spin polynomial with nonnegative coefficients (Section 3), and GKS domain comparison increases the retained even-monomial expectations when T is present. Edges from S to T contribute additional cosh factors at least one and additional nonnegative even-monomial terms, so removing these edges does not reverse the insertion-cost comparison. Thus the deletion ratio for S in H is no larger than that in H\T, exactly R_H>=1. This uses ordinary spin correlation monotonicity, not fourth-cumulant coupling monotonicity.

The finite switching/deletion identity gives

\[
 \nu_H(\text{all pairs})=1-\delta_H,\qquad
 \xi_H:=\nu_H-\mathbf1_{S\cap T=\varnothing}\pi_H\otimes\pi_H\ge0,
 \qquad \xi_H(\text{all pairs})=A_H-\delta_H.
 \tag{4}
\]

These are the identities of the preceding source-averaged note, rederived by applying (2) on H\S and smearing ADC Lemma A.1/(A.7). No claim is made that nu_H is the law of the two original sourced clusters themselves: it is a positive measure with the correct total non-meeting mass and the explicitly displayed weights.

## 2. The weighted marginal identity and a tail that does not use sup R

Summing (3) over the second cluster and using (2) on H\S proves

\[
 \boxed{\sum_T\nu_H(S,T)=\pi_H(S)\frac{v(H\setminus S)}{v_H}\le\pi_H(S).}
 \tag{5}
\]

The other marginal satisfies the same statement by symmetry. The inequality follows from GKS, w>=0, and retaining only the source outside S. It does not require an upper bound for R_H.

Let Omega be any finite vertex buffer and e_H(Omega)=pi_H(C not subset Omega). Since 0<=xi_H<=nu_H, (5) and the union bound imply

\[
 \boxed{\begin{aligned}
 \nu_H\{S\not\subseteq\Omega\ \text{or}\ T\not\subseteq\Omega\}&\le2e_H(\Omega),\\
 \xi_H\{S\not\subseteq\Omega\ \text{or}\ T\not\subseteq\Omega\}&\le2e_H(\Omega).
 \end{aligned}}
 \tag{6}
\]

The absence of a uniform bound on R is substantive even for bounded-degree, fixed-coupling graphs. In a two-row ladder with L rungs, take S and T to be its two full rows. Expanding only the rung interactions in the product of the two zero-field path models gives R_H(S,T)>=cosh(K)^(2L)=(1-tanh(K)^2)^(-L). The retained expansion terms have nonnegative expectations. Both row connected weights are positive for a source positive on the rows. Thus the pointwise factor can grow exponentially even on pairs with positive weight, while (6) stays valid. This is not a counterexample to a fixed comparison between A and delta.

Thus the correction outside a finite set is bounded by TWO one-cluster escape probabilities, even if its likelihood factor R_H-1 is extremely large on rare disjoint pairs. For the unweighted augmented meeting probability, the omitted part is at most

\[
 1-[1-e_H(\Omega)]^2\le2e_H(\Omega).
 \tag{7}
\]

This is a bound on the weighted tail itself. Merely cutting off R, or proving local convergence of unweighted events, would not justify it. The subtraction in (4) cannot be truncated without also bounding its positive omitted mass: omitting it overestimates delta_H. An exact three-vertex negative control is retained by the checker.

An additional finite statistical consequence clarifies what is being estimated. The positive subprobability nu_H can be sampled without the possibly unbounded factor R_H: draw S from pi_H; retain the sample with probability v(H\S)/v_H; when retained and this variance is positive, draw T from the same-source pair-current cluster law on the FREE DELETED graph H\S. The resulting (S,T) has exactly law nu_H, by (2). Zero complementary variance means rejection. There is no replacement of that deleted model by a spin-conditioned model, and this observation is not an efficient large-volume sampler or a lower bound on its rejection probability.

## 3. Deletion ratios are local spin observables and have finite boundary brackets

For any finite S in H set r_H(S)=Z_0(H\S)/Z_0(H). Deleting all edges touching S and summing its now-isolated spins gives the exact identity

\[
 \boxed{r_H(S)=E_H\exp\left[-\sum_{e:\ e\cap S\ne\varnothing}
                                  K_e\sigma_{e_-}\sigma_{e_+}\right].}
 \tag{8}
\]

Each edge is included ONCE, including edges with both ends in S. The factors of two cancel because Z_0 divides by 2 at every spin. Formula (8) is a bounded local observable for a fixed finite S in the nearest-neighbor lattice. Its positive lower bound exp(-sum_(e touching S)K_e) is independent of the exterior. No infinite-volume partition function is required to define its limit.

The boundary order cannot be justified by calling the negative exponential in (8) an increasing spin observable. Instead insert S into its deleted complement. For a configuration tau on H\S define

\[
 J_S(\tau)=2^{-|S|}\sum_{\sigma_S}
       \exp\left[\sum_{e:\ e\cap S\ne\varnothing}
                         K_e\sigma_{e_-}\sigma_{e_+}\right].
 \tag{9}
\]

Then r_H(S)^(-1)=E_(H\S) J_S. Expanding exp(K sigma_i sigma_j)=cosh(K)[1+t_e sigma_i sigma_j] and summing the S spins kills every edge subset with odd degree at any vertex in S. Surviving terms have nonnegative coefficients, and their remaining spin monomials have even total degree by the parity of graph boundaries. This is the exact positive-polynomial property needed for comparison. Hidden vertices of the complement are not deleted.

Let Lambda be an induced inner graph and B a subset of its vertices containing every vertex incident to an edge leaving Lambda in any permitted extension H. Fix Omega subset Lambda\B containing supp w. Use two auxiliary spin models on Lambda: free boundary, and all spins of B fixed plus. Write v^- = E_Lambda^f M^2 and v^+ = E_Lambda^{B+} M^2. The latter is the RAW EVEN SECOND MOMENT, not the central variance in the plus state. Define deletion ratios in these same two models by

\[
 r_\Lambda^f(S)=2^{|S|}\frac{Z_\mathrm{spin}^f(\Lambda\setminus S)}
                                    {Z_\mathrm{spin}^f(\Lambda)},\qquad
 r_\Lambda^+(S)=2^{|S|}\frac{Z_\mathrm{spin}^{B+}(\Lambda\setminus S)}
                                    {Z_\mathrm{spin}^{B+}(\Lambda)},
 \quad S\subseteq\Omega.
 \tag{10}
\]

Every removed spin is unpinned. Partition functions with hard pins sum only the unpinned spins; an equivalent Z_0 divides by 2 for each such spin. Boundary-boundary edge constants cancel between numerator and denominator.

**Finite ratio order.** For every compatible zero-field free extension H,

\[
 \boxed{0<v^-\le v_H\le v^+,\qquad
        0<r_\Lambda^+(S)\le r_H(S)\le r_\Lambda^f(S).}
 \tag{11}
\]

To prove the second order, condition the FK representation of H\S on its exterior: the boundary partition on B lies between free and fully wired. For an even spin product, Edwards--Sokal identifies its expectation with the event that every FK component contains an even number of marked vertices. This event is increasing under coarsening the cluster partition. Fully wired B with its common sign fair gives the same EVEN moments as fixing it plus. Standard FK domain/boundary comparison therefore orders every even monomial on Lambda\S between its free and B+ values. Apply this to the positive polynomial (9), and invert its strictly positive expectation. Its couplings involve only Lambda because S avoids B. The variance order follows by the same even two-point comparison and w>=0. This uses ordinary FK/spin monotonicity, never stochastic monotonicity of current odd edges or CJN cumulants.

## 4. Partition-only certificates, uniform over every compatible exterior

All quantities in this section are finite spin partition functions, source second moments and the recurrence (2). Put F_Omega={nonempty subsets of Omega}, with ordered pairs throughout, and define

\[
 p_S^- = b_w(S)[r_\Lambda^+(S)]^2/v^+,\qquad
 p_S^+ = b_w(S)[r_\Lambda^f(S)]^2/v^-,\qquad
 m^- = \sum_{S\in F_\Omega}p_S^-,\quad e=1-m^-.
 \tag{12}
\]

Equation (11) gives p_S^-<=pi_H(S)<=p_S^+ and 0<=m^-<=1. In particular e_H(Omega)<=e. Define the positive no-meeting sums

\[
 n^- = \sum_{\substack{S,T\in F_\Omega\\S\cap T=\varnothing}}
 \frac{b_w(S)b_w(T)[r_\Lambda^+(S\cup T)]^2}{(v^+)^2},\qquad
 n^+ = \sum_{\substack{S,T\in F_\Omega\\S\cap T=\varnothing}}
 \frac{b_w(S)b_w(T)[r_\Lambda^f(S\cup T)]^2}{(v^-)^2}.
 \tag{13}
\]

For each sign choice +/- also put

\[
 a^\pm=\sum_{\substack{S,T\in F_\Omega\\S\cap T\ne\varnothing}}p_S^\pm p_T^\pm,
 \qquad
 d^\pm=\sum_{\substack{S,T\in F_\Omega\\S\cap T=\varnothing}}p_S^\pm p_T^\pm.
 \tag{14}
\]

These definitions do not divide by the retained mass m^-, by a separation probability, or by a plus-centered variance. Combining (3)--(7), (11)--(14) gives the three exterior-uniform intervals

\[
 \boxed{a^-\le A_H\le\min\{1,a^++1-(m^-)^2\},}
 \tag{15}
\]
\[
 \boxed{\max\{0,1-n^+-2e\}\le\delta_H\le\min\{1,1-n^-\},}
 \tag{16}
\]
\[
 \boxed{\max\{0,n^--d^+\}\le A_H-\delta_H
              \le\min\{1,n^+-d^-+2e\}.}
 \tag{17}
\]

For (15) the omitted probability is at most (7) with 1-e_H>=m^-. For (16), the total nu_H lies between n^- and n^++2e. For (17), its retained correction is nu_H(F_Omega^2)-the disjoint product mass, bounded between n^--d^+ and n^+-d^-. Its omitted correction is nonnegative and at most 2e. Intersect with the trivial interval [0,1]. These arguments prove the displayed intervals without assuming their intermediate lower estimates are positive.

A fully finite sufficient certificate of a proposed reverse factor c is, for example,

\[
 \min\{1,a^++1-(m^-)^2\}
 \le c\max\{0,1-n^+-2e\}.
 \tag{18}
\]

If verified, it proves A_H<=c delta_H in EVERY compatible exterior, including the critical limit. This is a sufficient test, not a statement that it succeeds for c=2 or uniformly for growing sources. The formulas can be computationally expensive: subset enumeration is exponential, and connected weights must be computed without uncontrolled cancellation. The accompanying implementation uses exact rationals for rational tanh K, not floating subtractions or current-multiplicity truncation. No exact numerical value or interval enclosure of beta_c is supplied here.

## 5. The critical infinite-state correction exists without a missing mass

Fix w once and for all, with finite support on the nearest-neighbor Z^3 lattice at EXACT beta_c. The pre-existing critical-rooted argument uses ADS Proposition 1.1, Corollaries 1.4--1.5, and Theorems 2.3 and 3.1: critical magnetization vanishes, the spin state is unique, and the sum of free and plus sourceless currents has no infinite component. Proposition 1.1 gives the required vanishing long-range-order premise from zero magnetization. The theorem's measure is free TIMES plus. Uniqueness identifies their local parity laws and parity-conditioned multiplicities, so it applies to two free currents. To introduce fixed sources a,b, choose a finite path gamma and tilt the sourceless odd law by product_(e in gamma) t_e^(1-2 eta_e), normalized by G(a,b), then toggle gamma. This density is bounded for the fixed path. Two such fixed changes and tilts cannot turn a graph with only finite components into one with an infinite component. Marked source averages are over finitely many endpoints. These are precisely the hypotheses needed here, not a uniform radius-tail theorem as the source grows.

For completeness, local parity characters equal bounded local spin expectations with factors exp(-2 sum K sigma sigma), giving unique cylinder limits under free-box exhaustion. Every possible finite rooted decorated cluster is specified by finitely many internal and outgoing edge states. No-infinite-component implies total mass one on that countable family. Pointwise convergence of its atoms therefore implies total-variation convergence. This reconstructs the relevant content of [critical-rooted exhaustion](critical-rooted-exhaustion.md), rather than independently discovering it:

\[
 \pi_{H_L}\longrightarrow\pi_\infty\quad\hbox{in }\ell^1,
 \qquad \pi_\infty(C\text{ finite})=1.
 \tag{19}
\]

For a fixed finite S, equation (8) gives an exhaustion-independent local limit r_infinity(S)>0. Also v_(H_L)->v_infinity>0 by finite-source spin convergence. Define, on nonempty finite lattice subsets,

\[
 \pi_\infty(S)=b_w(S)r_\infty(S)^2/v_\infty,
\]
\[
 \nu_\infty(S,T)=\mathbf1_{S\cap T=\varnothing}
       b_w(S)b_w(T)r_\infty(S\cup T)^2/v_\infty^2,
 \qquad
 \xi_\infty=\nu_\infty-\mathbf1_{S\cap T=\varnothing}\pi_\infty\otimes\pi_\infty.
 \tag{20}
\]

Finite support means finitely many vertices, not bounded cardinality across all possible clusters. In particular (20) is a countable sum, with no formal infinite partition function.

**Weighted convergence theorem.** Extend finite-volume measures by zero outside H_L. Then

\[
 \boxed{\|\nu_{H_L}-\nu_\infty\|_{\ell^1}\to0,\qquad
        \|\xi_{H_L}-\xi_\infty\|_{\ell^1}\to0.}
 \tag{21}
\]

Indeed, on pairs contained in any fixed buffer Omega there are finitely many atoms, and (8) gives their convergence. The tail of nu_(H_L) is at most 2 pi_(H_L)(C not subset Omega) by (6). Equation (19) makes its limsup at most 2 pi_infinity(C not subset Omega), which tends to zero as Omega increases. The same bound for nu_infinity follows by nonnegative Fatou on the countable tail. Finite core convergence and these two tails prove the first statement of (21). The product laws converge in ell1 by (19), and restriction to disjoint pairs is a contraction, so the second statement follows. This proves uniform integrability of the WEIGHTED correction in exactly the topology needed; local convergence of R alone was not sufficient.

Taking totals in (21) gives the actual critical identity

\[
 \boxed{\delta_\infty=A_\infty-
 \sum_{S\cap T=\varnothing}\pi_\infty(S)\pi_\infty(T)
 \left[\frac{r_\infty(S\cup T)^2}{r_\infty(S)^2r_\infty(T)^2}-1\right],}
 \tag{22}
\]

where the sum is nonnegative and finite, A_infinity=P_(pi_infinity tensor pi_infinity)(intersection), and delta_infinity is the ORIGINAL fixed-source spin fourth defect. Its tail outside Omega is at most 2 pi_infinity(C not subset Omega). Finite second moments of the cluster radius or cardinality are unnecessary.

Finally (15)--(17) apply directly to this infinite state by taking each exterior H_L to infinity. For sharpness choose Lambda to be exhausting lattice boxes and B their usual inner vertex boundaries, so the pinned boundary recedes to infinity. For fixed Omega, increasing these Lambda makes the free and plus spin laws converge to the unique critical state; arbitrary extra pins kept near Omega would not have this property. Equation (8), or (10) with its local observable, shows that every finite list r_Lambda^f(S), r_Lambda^+(S) converges to r_infinity(S), and v^-,v^+ converge to v_infinity. Then enlarge Omega. Rooted finiteness makes e vanish and all three bracket widths tend to zero. Thus the intervals are complete for each FIXED source, in the ordered or appropriately diagonal two-limit sense. They need not be monotone before taking running intersections.

## 6. Original-target boundary and checks

For w_(N,x)=f(x/N), the required non-Gaussianity needs a positive lower defect independent of N. Neither (19) nor (21) supplies such a bound, or allows setting Lambda and Omega to fixed multiples of N. The correction identity does not prove A<=2delta; unrestricted searches performed during this investigation supplied no certified resolution of that question. The positive complete-graph compensation and the fixed-endpoint path obstruction remain unchanged. This batch localizes the quantity needing a reverse estimate; it does not estimate its growing-source amplitude.

The earlier wired-FK/parity brackets remain useful and may be computationally superior. The present partition-only intervals trade explicit parity/reliability observables for exponentially many induced-subset partition sums, and separately certify A and its correction. Both constructions keep the actual free deleted model, the original source normalization, and the even wired second moment. No all-plus centered variance, source renormalization after escape, or truncated unbounded factor is substituted.

The checker verifies exact row marginals, all finite buffer tail bounds, independent five-state current sums, finite free/pinned deletion-ratio orders, insertion-polynomial coefficients and their values, and the three exterior intervals on paths, cycles, overlapping loops and an eight-vertex cubic cell. It includes the false centered-plus denominator and false omission of the correction tail as exact negative controls. Cube computations certify only their listed finite identities. They are not a critical simulation, a proof of the general factor two, or a source-scale lower bound. General infinite-state claims use the written argument and the audited ADS/current inputs. No independent-agent, formal, full-history or literature-priority certification is claimed.
