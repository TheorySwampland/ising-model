# Complete-total allocation cannot preserve capacity record by record

2026-10-08 UTC. Ising 3.3.3 continuation; author scratch, pending a complete nonauthor review. The present calculation concerns the actual critical cubic model, full original Gaussian source and actual two-point capacity. All repository/unit files remain read-only during this branch.

There are positive-probability complete-total records whose augmented component has uniformly positive actual capacity, but whose first-current positive component has conditional mean capacity $O(R^{-1})$. This remains true after summing **every feasible physical marked pair on that same record with its original source weight**. The record probabilities are exponentially small in $R^3$. Thus the result excludes a uniform recordwise capacity comparison; it does not refute an unconditional original-law comparison or establish a positive critical fourth amplitude.

The allocation mechanism itself is inherited from CI18–20. The failure of fixed-total and fixed-source-sector comparisons for other current observables is already explicit in unit 2's four-current-switch note and review. Actual-critical positive-cylinder passage is already explicit in peer 3.3.1 P25, BI27–30. The increment here is their precise application to the *original two-current* law with actual $G,F$ capacity, complete feasible-source contraction, and an explicit capacity-loss/record-probability pair. No repository-wide priority claim is made.

## 1. Unchanged model, source and capacity

Fix the prescribed infinite free critical nearest-neighbor zero-field Ising state on $\mathbb Z^3$, at $J=\beta_c>0$. For each real $R\ge1$, use

\[
 w_i=e^{-|i|_2^2/(2R^2)},\quad G_{ij}=E\sigma_i\sigma_j,
 \quad F_i=\sum_jG_{ij}w_j,\quad
 \lambda=F_0,\quad V=\sum_iw_iF_i.
 \tag{AC1}
\]

The source is never cut down to the observation cube. The original law $\mathcal Q_R$ draws ordered physical marks with probability $w_aw_bG_{ab}/V$, then an $a\triangle b$-sourced current $n_1$ and an independent vacuum current $n_2$. Put

\[
 C=C_a(n_1+n_2),\qquad T=C_a(n_1).
 \tag{AC2}
\]

Both components use positive integer-current support. They are not odd-edge components. If $a=b$, the boundary cancels but the marked vertex remains. Define the actual positive capacity of a finite set by

\[
 \operatorname{Cap}_R^F(A)=
 \sup_{b\ge0,\ b\ne0,\ \operatorname{supp}b\subseteq A}
 \frac{(\sum_i b_iF_i)^2}{V\sum_{i,j}b_iG_{ij}b_j},
 \qquad \operatorname{Cap}_R^F(\varnothing)=0.
 \tag{AC3}
\]

This is the existing RC/IB/PT/CI capacity. It is bounded by one by covariance Cauchy–Schwarz. We do **not** replace it by the generally larger nonlinear conditional-spin prediction; the tree equality in PC is not a cubic-graph identity.

The adopted all-real-scale Gaussian and infrared inputs are

\[
 \lambda w_i\le F_i\le\lambda,\qquad
 V\asymp\lambda R^3,\qquad
 G(0,z)\le C/(1+|z|_\infty).
 \tag{AC4}
\]

RC5 states the first two comparisons for all real $R\ge1$, without SQ. IB3 records the actual infrared bound; summing it against $w$ gives $\lambda\le C R^2$. Consequently

\[
 \tau_R:=\lambda^2/V\le C/R.
 \tag{AC5}
\]

No SQ subsequence, power-law exponent hypothesis, Gaussianizing branch or changed coupling is needed here. These are adopted original-model estimates, not claims of a new infrared proof.

Two elementary deterministic capacity facts will be useful. Nonnegative correlations, $G_{ii}=1$, and ordinary Cauchy–Schwarz give, for every finite $A$,

\[
 \operatorname{Cap}_R^F(A)
 \le V^{-1}\sum_{i\in A}F_i^2\le\tau_R|A|.
 \tag{AC6}
\]

Indeed $b^TGb\ge\sum b_i^2$ for nonnegative $b$, while

\((b\cdot F)^2\le(\sum b_i^2)(\sum_{i\in A}F_i^2)\).

Let $r=\lfloor R\rfloor$, $K_R=[-r,r]^3\cap\mathbb Z^3$, and $m=|K_R|=(2r+1)^3$. The trial charge $b=w\mathbf1_{K_R}$ gives

\[
 \operatorname{Cap}_R^F(K_R)\ge c_0>0
 \qquad(R\ge1).
 \tag{AC7}
\]

To verify this with the original full source, set $V_b=b^TGb\le V$ and $H_b=b\cdot F\ge\lambda\sum_{K_R}w_i^2$. Since $V\le\lambda\sum_iw_i$, the trial quotient is at least

\[
 \frac{H_b^2}{V^2}\ge
 \left(\frac{\sum_{K_R}w_i^2}{\sum_iw_i}\right)^2\ge c_0.
\]

The last ratio is uniformly positive: $w_i^2\ge e^{-3}$ on $K_R$, $m\ge cR^3$, and $\sum_iw_i\le CR^3$. Only the trial charge, not $w,F,G,V$, has been restricted to the cube.

## 2. Two genuine complete-total records

Choose a nearest-neighbor Hamiltonian snake $v_0,\ldots,v_{m-1}$ through $K_R$. For example, run an alternating-direction snake through each $xy$ layer and reverse the entire two-dimensional order on alternating $z$ layers. Consecutive layers then meet at identical $xy$ coordinates. This gives every vertex once and uses only physical cubic bonds.

All other cubic interactions remain present at $J$. They carry zero current in the special records, which is a conditioning event, not a deletion of those interactions from $G$ or the Ising model.

In the repeated-source record $\mathcal E_R^0$, the union component is $K_R$, the total count is two on each snake edge, and it is zero on every other internal edge and every edge leaving $K_R$. The physical marks are not fixed: include *all* pairs consistent with this record. Its total boundary is empty, so these are precisely $a=b\in K_R$.

In the adjacent-source record $\mathcal E_R^1$, the first snake edge has total count one, all later snake edges have count two, and all other internal/crossing counts vanish. The total boundary is $\{v_0,v_1\}$, so the complete feasible marked-pair sum consists of exactly the two orientations $(v_0,v_1)$, $(v_1,v_0)$. These are distinct physical marks. In both records $C=K_R$.

Both events leave all exterior currents unrestricted and vacuum on the induced complement. They are finite-cylinder events together with finitely many allowed physical marks; zero crossing counts guarantee that the specified set really is the complete component.

## 3. Exact conditional allocation and source contraction

For a fixed complete record $(a,b,K,N)$, the already established CI18 allocation law is proportional to

\[
 \mathbf1_{\{0\le k\le N,\ \partial k=a\triangle b\}}
 \prod_{e\in E(K)}{N_e\choose k_e}.
 \tag{AC8}
\]

The common factor is $\prod_eJ^{N_e}/N_e!$; both exterior currents have vacuum boundary on $G\setminus K$. Conditional independence of edge colors is not generally asserted. In the specific snake records, parity across each path cut proves it directly.

For $\mathcal E_R^0$, every first-color count on a snake edge must be zero or two. These choices have equal binomial weight and are independent. This is exactly the old CI20 doubled-path mechanism, now a support record inside the unchanged cubic model.

Given the root $a=v_j$, the first-current component is the interval of consecutive retained edges to either side of $v_j$. Hence

\[
 E[|T|\mid\mathcal E_R^0,a=v_j]
 =1+\sum_{d=1}^{j}2^{-d}+\sum_{d=1}^{m-1-j}2^{-d}
 =3-2^{-j}-2^{-(m-1-j)}<3.
 \tag{AC9}
\]

After multiplication by the original source-pair probability, the factor $G_{aa}=1$ cancels the sourced normalization just as for any pair. The remaining interior/exterior factor is independent of the repeated root. Thus its conditional law is exactly

\[
 \mathcal Q_R(a=v_j\mid\mathcal E_R^0)
 =\frac{w_{v_j}^2}{\sum_{i\in K_R}w_i^2}.
 \tag{AC10}
\]

In particular AC9 remains less than three after the full feasible source sum. Fixing the endpoint root $v_0$ instead gives $E|T|=2(1-2^{-m})$, but this extra conditioning is not needed for the theorem.

For $\mathcal E_R^1$, parity forces $k=1$ on the first edge. Every remaining path edge again independently has $k=0$ or $2$, equiprobably. The two allowed orientations have identical original weight $w_{v_0}w_{v_1}$; they produce the same set $T$. Therefore

\[
 E[|T|\mid\mathcal E_R^1]
 =2+\sum_{d=1}^{m-2}2^{-d}
 =3-2^{-(m-2)}<3.
 \tag{AC11}
\]

These are complete contractions at the given $(K,N)$; source marks outside $K$ cannot have this marked component, and different source multisets are deliberately not identified with this fiber.

Combining AC5–7 with AC9–11 proves the announced conditional capacity loss:

\[
 \boxed{
 \operatorname{Cap}_R^F(C)=\operatorname{Cap}_R^F(K_R)\ge c_0,
 \qquad E[\operatorname{Cap}_R^F(T)\mid\mathcal E_R^s]
 \le3\tau_R\le C/R,\quad s=0,1.
 }
 \tag{AC12}
\]

The constants are independent of real $R\ge1$. In particular no fixed $c>0$ can make

\[
 E[\operatorname{Cap}_R^F(T)\mid C,N]
 \ge c\operatorname{Cap}_R^F(C)
 \tag{AC13}
\]

hold almost surely at every sufficiently large scale under the original law, even with the complete feasible marked-pair sum inside the conditioning. The same failure holds with the physical marks also revealed, by the uniform root bound in AC9. This is a conditional, not an averaged, assertion.

There is also an exponential conditional tail. For any integer $k\ge1$, the two truncated geometric extensions in AC9 are dominated by independent untruncated variables $L,U$ with $P(L\ge d)=2^{-d}$. Thus

\[
 \mathcal Q_R(|T|\ge k\mid\mathcal E_R^0)
 \le P(1+L+U\ge k)=\frac{k+1}{2^k}.
 \tag{AC14}
\]

For $\mathcal E_R^1$, the corresponding bound is one for $k\le2$ and $2^{-(k-2)}$ for $k\ge2$. Truncation can only lower either tail. Since $\operatorname{Cap}(T)\le\tau_R|T|$, take $k=\lceil\eta/\tau_R\rceil$ to obtain

\[
 \mathcal Q_R(\operatorname{Cap}_R^F(T)\ge\eta\mid\mathcal E_R^s)
 \le C\exp(-c\eta R),\qquad \eta>0, s=0,1.
 \tag{AC15}
\]

Bounds larger than one are harmless, and a threshold exceeding $m$ has probability zero. No positive-probability macroscopic separation of the two physical source marks is claimed for these records.

## 4. Exact original probabilities and critical passage

Begin in a genuine finite free outer box $H\supset K_R$, using the restricted Gaussian source on $H$. Write $Z_H=\sum_{\partial n=\varnothing}\prod_eJ^{n_e}/n_e!$, the **integer-current** partition function, and

\[
 p_H(K_R)=Z_{H\setminus K_R}/Z_H.
 \tag{AC16}
\]

This ratio is the probability that a vacuum current has zero counts on every edge touching $K_R$. It includes every removed vertex and every incident edge; it is not a parity partition ratio with hyperbolic factors dropped.

For one original pair, the product of the marked-pair weight and the two normalized current weights has denominator $V_HZ_H^2$: $G_H(a,b)=Z_{ab,H}/Z_H$ cancels $Z_{ab,H}$. Each count-two edge has two parity-feasible allocations, each of raw weight $J^2/2$, so their summed factor is $J^2$. The first count-one edge of the adjacent record has only the forced first-color allocation, of weight $J$. Summing all feasible marks now gives the exact formulas

\[
 \begin{aligned}
 \mathcal Q_{R,H}(\mathcal E_R^0)
 &=\frac{\sum_{i\in K_R}w_i^2}{V_H}
       J^{2(m-1)}p_H(K_R)^2,\\
 \mathcal Q_{R,H}(\mathcal E_R^1)
 &=\frac{2w_{v_0}w_{v_1}}{V_H}
       J^{2m-3}p_H(K_R)^2.
 \end{aligned}
 \tag{AC17}
\]

There is no remaining $G_{ab}$ factor and no missing orientation factor. A single fixed repeated root replaces the first numerator by $w_a^2$; a single ordered adjacent pair removes the factor two in the second numerator.

Let $D_R$ be the number of full-lattice edges touching $K_R$. For side $s=2r+1$, $D_R=3s^3+3s^2\le6m$. The normalized spin representation $Z_H=2^{-|H|}\sum_\sigma e^{J\sum_{E(H)}\sigma_u\sigma_v}$, with spins in $K_R$ summed first, gives

\[
 Z_H/Z_{H\setminus K_R}\le e^{JD_R},
 \qquad p_H(K_R)\ge e^{-JD_R}>0.
 \tag{AC18}
\]

This is the already used positive-cylinder/free-hole mechanism in P25 BI29–30, now with the raw mass of AC17. It is uniform in the outer box for each fixed $R$, not uniform in growing $R$.

The reverse partition estimate makes the rarity explicit. Keeping all crossing counts zero gives $Z_H\ge Z_{H\setminus K_R}Z_{K_R}$. Keeping just even counts on the Hamiltonian path inside $K_R$ gives $Z_{K_R}\ge(\cosh J)^{m-1}$. Thus

\[
 p_H(K_R)\le(\cosh J)^{-(m-1)}.
 \tag{AC19}
\]

Set $q_J=J/\cosh J<1$. Its strict inequality requires no numerical value of $\beta_c$, since $\cosh J-J\ge1+J^2/2-J>0$. Since $V_H\ge\sum_{K_R}w_i^2$, AC17 yields

\[
 \begin{aligned}
 0<\mathcal Q_{R,H}(\mathcal E_R^0)&\le q_J^{2(m-1)},\\
 0<\mathcal Q_{R,H}(\mathcal E_R^1)&\le
 \frac{2w_{v_0}w_{v_1}}{JV_H}q_J^{2(m-1)}.
 \end{aligned}
 \tag{AC20}
\]

The second prefactor is at most $1/J$, by $2w_{v_0}w_{v_1}\le w_{v_0}^2+w_{v_1}^2\le V_H$. In particular both probabilities are at most $C_J e^{-c_J R^3}$. The path-partition estimate AC19 and the no-numeric-$\beta_c$ exponential bound were independently supplied by root on the author side and adopted here; this is an author contribution, not independent review evidence.

For the actual critical statement, first fix finite physical source marks and $K_R$, and take the outer free exhaustion. The required current cylinder probabilities converge by the adopted FE fixed-source theorem; in particular the local vacuum zero-count probability has a limit $p(K_R)\ge e^{-JD_R}$. No infinite partition function is introduced. Each cylinder forces $C=K_R$, so there is no hidden nonlocal escape event in its identification. Next sum finite source cutoffs; at fixed $R$, $w\in\ell^1$, $0\le G_H\le1$, and $V_H\to V>0$, so dominated convergence gives the original full Gaussian mixture. This is the established finite-marks, free-outer-volume, then full-source-cutoff order.

Equivalently, the restricted-$w|H$ notation in AC17 yields the same limit because the fixed-$R$ omitted pair mass is bounded by its summable deterministic Gaussian tail. It is a notational shortcut justified by that order, not an interchange of $R\to\infty$ with outer exhaustion. Formulas AC17–20 pass with $V,p(K_R)$. The positive lower bound AC18 proves both record events have positive probability for every fixed $R$, including in the infinite original law. The conditional allocation and source weights involve finitely many interior counts and marks, so AC8–15 pass as well. No four-current finiteness claim is needed.

## 5. What is still unpaid in an annealed repair

The records above contribute at most their exponentially small probabilities to an average capacity, because capacity is at most one. Therefore AC12 does **not** show that

\[
 E_{\mathcal Q_R}\operatorname{Cap}_R^F(T)
 \ge c\,E_{\mathcal Q_R}\operatorname{Cap}_R^F(C)
 \tag{AC21}
\]

is false. No proof of AC21 is obtained either. It must use probability-weighted compensation between records and, potentially, between source multisets. The unit 2 fixed-four-current/sector obstruction already establishes the analogous need for its distinct meeting observable.

A precise obstruction to one natural allocation trial can be seen without changing the law. Given a complete finite record and a deterministic probability charge $\nu$ on $K$, let $\pi_i=P(i\in T\mid\mathcal R)>0$, $\pi_{ij}=P(i,j\in T\mid\mathcal R)$, and use $\mu_i=\nu_i\mathbf1_{\{i\in T\}}/\pi_i$ with the existing kernel $K_R^F(i,j)=VG_{ij}/(F_iF_j)$. Its mean mass is one and its mean energy is exactly

\[
 \sum_{i,j\in K}\nu_i\nu_jK_R^F(i,j)
                  \frac{\pi_{ij}}{\pi_i\pi_j}.
 \tag{AC22}
\]

The usual NB/CI Cauchy argument lower-bounds mean capacity by the reciprocal of this energy, when finite. This is an inherited trial principle, not a newly paid estimate. On the old doubled-path endpoint record, the ratio in AC22 equals $2^{\min(i,j)}$ in path coordinates. No uniform allocation-only comparison to the energy of $\nu$ follows. A useful original-law bound would have to control such losses *jointly with their original record weights*. AC20 controls the particular records constructed here, not every low-retention record. We have not proved the required averaged energy bound, an adequate exhaustive bad-record classification, or a compensating source-switch estimate.

PT's already published upper budget $E\operatorname{Cap}_R^F(T)\le2\delta_R-\delta_R^2$ and CI's upper two-visit inheritance do not provide that missing lower bound. New SMC improves the native mass/capacity information on the same SQ list; it still allows vanishing capacity bounds. Its mass statement uses a fixed enlarged $B_{LR}$ and the unchanged $w_R$, and cannot be silently substituted for CI's $B_R$ mean or turned into a new source $w_{LR}$. Nothing here resolves the original positive-amplitude/non-Gaussian/conformal-limit gap.

## 6. Source boundaries, credit and exact finite checks

The companion source manifest preserves bytes, Git blobs, fixed refs and actual reading ranges. CI, RC, IB, FE and PT were previously read in full during this continuation; their relevant portions were reused here, with CI18–20 and RC5/IB3 directly rechecked. This author note is not a new independent review of those sources.

At fixed 74cbd4b46942c393345d1d760e64bcfbc5b38af8, the SMC main and its existing review were read in full. The bounded unit 2 intake read native-pairing-counterexample, cyclic-augmentation, native-energy-independence, overlap-hierarchy-obstruction, critical-block-augmentation, four-current-switch and its review, and native-capacity in full. The native-energy paper is about conditional energy/spin independence, not this capacity transfer. The nonlinear-overlap obstruction concerns full replica information, while its cooled-block companion distinguishes that information from augmented meeting. The four-current paper and review contain the relevant already published fixed-total and fixed-sector failure. Their scope is not converted into a two-current actual-$G$ capacity theorem. No unlisted ancestor chain was reaudited for this deduplication.

At fixed 78f6b73a64659dce9db4ea8d816ecd09305727e4, peer 3.3.1 ns-terminal-information-obstruction, blob de338be1aa1d19192a825378e0b218f2b631e655, was read at raw LF 265–342, including all BI27–30 and the explicit limitations. It treats a changed four-source current law and a six-query containment inference. Its positive-critical-cylinder method is credited here, without claiming a full read or a new review of its other results.

The new author script check_cubic_allocation_capacity.py uses exact Fraction arithmetic on the **full 2×2×2 cubic spin interaction**, including all 12 positive bonds, for three rational $e^J$ and two restrictions of Gaussian sources $w_i=z^{|i|^2}$. It sums all 256 spin states for each coupling and all candidate allocations of the fixed total without any current-series truncation. Positive capacity is optimized by enumerating its positive stationary faces; no tree covariance substitutes for the cyclic cube covariance.

The initial execution passed all assertions; a second execution after adding explicit tail-count and partition-enumeration metadata also passed. There are 6 source/graph fixtures, 216 distinct-set capacity calculations and their deterministic upper bounds, 6,912 marked-component calculations, and 12 vacuum partition comparisons. The allocation enumeration has 2,187 repeated-record and 1,458 adjacent-record candidates, of which 128 and 64 are legal. The report checks 486 tail-probability comparisons over 9 integer thresholds per fixture, verifies the summed raw allocation coefficients, and evaluates the resulting original-source record-probability coefficients with positivity checks. It enumerates 768 primary cube spin configurations and 627 additional deleted-graph configurations for the partition comparisons. These are author checks, not an independent review, critical simulation, numerical estimate of $\beta_c$, proof of the infinite-volume passage, or test of AC21. Those analytic claims have the proofs and explicit limitations above.
