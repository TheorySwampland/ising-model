# Replica deletion identity and monotonicity-free iteration

Ising 3.3.1. Research date: 2026-10-07. Inspected remote baseline: `24ec79bc14b0d014a86616548f0d9550ccb45df8`. Original obligation investigated: O3. No original O1--O5 obligation is completed.

## Research decision

The preceding two-source theorem gives a correct one-step law-level stability estimate, but no positive macroscopic response. This continuation investigates successive ACTUAL source-current deletions. The old `many-source-deletions.md` has an explicit qualification: its linear-in-step budget imports the unresolved CJN coupling-monotonicity assertion. That statement is not used here and is not declared repaired at its original strength.

A full replica-difference identity supplies an exact sixth-order balance for the expected fourth defect after one deletion. The ordinary scalar Lee--Yang sign of the sixth cumulant then gives an unconditional factor-four bound for the UNNORMALIZED fourth defect. Iteration yields a logarithmically growing deletion horizon with vanishing total source loss. This is weaker in step count than the qualified CJN-based statement, but requires neither deterministic-domain fourth-cumulant monotonicity nor a moment of the partition interaction ratio. The proof retains the real induced models and can pass through the fixed-source free-volume order in the original critical lattice.

[Source record](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/replica-deletion-iteration.json) | [Exact checker](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_replica_deletion_iteration.py) | [Self-review](../work/review-replica-deletion-iteration.md)

## 1. Original finite laws

Let H have finite vertex set Omega, free boundary, zero field and finite nonnegative pair couplings K_e. For induced A keep precisely its surviving interactions. Write Z_A(B) for its CURRENT partition with parity source B, Z_A=Z_A(empty), W_A=Z_A^2. The spin partition is 2^{|A|}Z_A; an empty graph has Z_empty=1.

Fix nonzero w>=0. In every remainder A retain w|A, and set

\[
 M_A=\sum_{x\in A}w_x\sigma_x,\quad
 V_A=E_A M_A^2,\quad D_A=3V_A^2-E_A M_A^4,\quad
 T_A=\kappa_{6,A}(M_A).
 \tag{1}
\]

Use V=V_H, D=D_H and delta=D/(2V^2). All global normalizers below refer to H. The finite Ising fourth-defect identity gives 0<=D_A<=2V_A^2. If no positive source remains, set V_A=D_A=T_A=0 and leave the deletion process absorbed there.

When V_A>0, Q_A chooses an ORDERED pair a,b with probability w_a w_b G_A(a,b)/V_A, draws one ab-sourced and one independent vacuum current, and keeps the full positive-support component of the marked a. Repeated a=b retains its mark. Each sampled component contains at least one positive source vertex. Let B_w(S) be the intrinsic raw connected weight of the same two-current experiment on S, summed against w_a w_b. Complete-component factorization gives

\[
 Q_A(S)=\frac{B_w(S)W_{A\setminus S}}{V_AW_A}.
 \tag{2}
\]

Both crossing current counts are zero. B_w(S) is independent of the ambient A. This is an inherited finite current factorization; see ADC Section 3 and Appendix A, and the source-packing records named below. No change in current temperature or multiplicity cutoff is made.

## 2. An exact identity for the complete replica difference

Let sigma,sigma' be independent original H spins. Given K sampled from Q_H, let tau,tau' be conditionally independent fresh free spins on H minus K, both extended by zero on K. Conditional independence is given the SAME deleted set; their annealed joint law is generally not a product.

**Theorem 1.** For every function F of the finite difference vector,

\[
 \boxed{
 E_{Q_H}E_{H\setminus K}^{\otimes2}F(\tau-\tau')
 =E_H^{\otimes2}\left[
 \frac{(M_H(\sigma)+M_H(\sigma'))^2}{2V}
 F(\sigma-\sigma')\right].}
 \tag{3}
\]

The weight is nonnegative and has mean one. This is an equality of FULL finite difference-field laws, not merely a covariance identity or a formula for the overlap sigma_x sigma'_x. It does not identify the individual deleted-spin law, the hole distribution conditional on the original replicas, or the full joint law of hole and field.

### Proof, including the connected-count factor

Put P={x:sigma_x=sigma'_x}. On P let xi_x=sigma_x=sigma'_x; on its complement let eta_x=sigma_x=-sigma'_x. This is a bijection between replica pairs and (P,xi,eta). The interaction energy becomes

\[
 2\sum_{e\subset P}K_e\xi_{e_-}\xi_{e_+}
 +2\sum_{e\subset\Omega\setminus P}K_e\eta_{e_-}\eta_{e_+}.
 \tag{4}
\]

Crossing terms cancel exactly. Also M(sigma)+M(sigma')=2M_P(xi), and the difference vector is zero on P and 2eta outside P.

Expand the positive-region spin sum with its M_P^2 insertion into a single current at 2K. For a connected spanning current on S with boundary a triangle b, fair independent coloring of all its individual edge copies has 2^{|S|-1} feasible vertex-parity classes. Its incidence matrix has rank |S|-1 over F_2. Therefore the fraction of colorings with first boundary a triangle b and second boundary empty is 2^{1-|S|}. Equivalently, if C_w^{2K}(S) is the source-summed connected single-current weight at 2K,

\[
 B_w(S)=2^{1-|S|}C_w^{2K}(S).
 \tag{5}
\]

This includes a one-vertex component, whose rank is zero, and all repeated source marks. The binomial coloring of a fixed integer total is exactly the convolution of two K-current weights; it is not an independent unconditioned bond model.

Decompose the expanded current on P at the component S of its first source mark. Its complement in P carries a vacuum 2K current. Writing Z_spin for the unnormalized spin partition, this gives

\[
 \sum_{\xi\in\{-1,1\}^{P}}M_P(\xi)^2 e^{2\sum_{e\subset P}K_e\xi_e}
 =\sum_{\varnothing\ne S\subset P}
 2^{2|S|-1}B_w(S)Z_{\mathrm{spin},P\setminus S}(2K).
 \tag{6}
\]

Indeed the factors are 2^{|P|} from the spin sum, 2^{|S|-1} from (5), and 2^{-|P\setminus S|} when converting the remaining current partition to a spin partition. These factors must not be replaced by a single-copy partition.

Insert (6) into the right side of (3). Its source-square prefactor is 2/V. After fixing S, summing P minus S and the remaining xi,eta variables reconstructs two independent K-Ising replicas on H minus S; the difference is padded by zero on S. The coefficient is

\[
 \frac{4^{|S|}B_w(S) Z_{\mathrm{spin},H\setminus S}(K)^2}
 {V Z_{\mathrm{spin},H}(K)^2}
 =\frac{B_w(S)W_{H\setminus S}}{VW_H}=Q_H(S).
 \tag{7}
\]

The first equality uses exactly the cancellation of the two spin/current powers of two. This proves (3) for each difference-vector atom and hence for every F. All graphs are finite and all power series are absolutely summable. QED.

### Real-field form and scalar generating function

For an arbitrary REAL field vector h, possibly signed, let f_A(h)=E_A exp(sum_{x in A}h_x sigma_x). Apply (3) to F(z)=exp(sum h_x z_x). The two original tilted replicas have fields h and -h. Their source means cancel and each source variance is Var_{H,h}(M). Consequently

\[
 \boxed{
 E_{Q_H} f_{H\setminus K}(h)^2
 =f_H(h)^2\frac{\operatorname{Var}_{H,h}(M)}{V}.}
 \tag{8}
\]

The field is restricted on each genuine remainder. It is not a random-domain reweighting of Q_H. Real f_H(h)>0, so division by it causes no zero issue. Formula (8) does not assert that each individual squared ratio is at most one for signed h.

For h=tw and f(t)=E_H exp(tM), the identity is

\[
 \boxed{
 E_{Q_H}f_{H\setminus K}(t)^2
 =\frac{f(t)f''(t)-f'(t)^2}{V}.}
 \tag{9}
\]

This unnormalized entire-function identity also follows by finite replica factorization. It is preferable to introducing a branch of log f at complex zeros.

## 3. Sixth-order balance and an annealed fourth-defect bound

Set V_K=V_{H\setminus K}, D_K=D_{H\setminus K} and ell_K=1-V_K/V. GKS gives 0<=ell_K<=1. The t^2 coefficient in (9) reproduces the known switched identity E_Q ell_K=delta.

The t^4 coefficient gives

\[
 E_Q[E_{H\setminus K}M^4+3V_K^2]
 =\frac{E_HM^6-V E_HM^4}{2V}.
 \tag{10}
\]

Here f_A(t)^2 has t^4 coefficient (E_A M^4+3V_A^2)/12, and (f f''-f'^2)/V has coefficient (E M^6-V E M^4)/(24V). Substituting E M^4=3V^2-D and E M^6=15V^3-15VD+T_H yields the exact balance

\[
 \boxed{
 E_Q D_K=D+6V^2E_Q\ell_K^2-\frac{T_H}{2V}.}
 \tag{11}
\]

Only the ORDINARY SCALAR sixth-cumulant sign is needed. The Lee--Yang theorem for a nonnegative weighted source, recorded explicitly in Newman--Wu Section 1, puts all zeros of f on the imaginary axis. Its symmetric product representation (published Proposition 13) is f(z)=exp(Bz^2) product_j(1+r_j z^2), with B>=0, r_j>=0 and sum r_j<infinity. For a bounded finite-spin source B=0, but that refinement is unnecessary here. Taking the sixth logarithmic coefficient gives

\[
 T_H=240\sum_j r_j^3\ge0.
 \tag{12}
\]

This invokes a scalar Lee--Yang sign, not the disputed coupling-monotonicity theorem or positivity of a sixth-order tensor. Zero source coefficients are included by the weighted-source theorem or its finite continuous limit.

Since ell_K^2<=ell_K and E ell_K=D/(2V^2), (11) proves

\[
 \boxed{0\le E_{Q_H}D_{H\setminus K}\le4D_H.}
 \tag{13}
\]

The upper estimate is on the original CURRENT-AVERAGED UNNORMALIZED defect. It is not D_{H\setminus S}<=D_H for every S, nor E delta_{H\setminus K}<=4delta_H with changing variance denominators. The factor four is not asserted optimal. Tests showing smaller ratios do not upgrade (13) to factor one.

## 4. Actual successive deletion without a monotonicity hypothesis

Starting at A_0=H, whenever V_{A_j}>0 sample K_{j+1} from Q_{A_j}, with its own true G-weighted source pairs and its own V_{A_j}. Delete it to obtain A_{j+1}. If no source remains, set K_{j+1}=empty and keep the process absorbed. Write V_j=V_{A_j}, D_j=D_{A_j}, and ell_j=1-V_j/V. This process is unweighted and is not generally exchangeable.

Conditionally on the full past F_j, (13) gives E[D_{j+1}|F_j]<=4D_j. Hence

\[
 E D_j\le4^jD.
 \tag{14}
\]

For Delta_j=V_j-V_{j+1}>=0, the known one-step identity gives 2V_j E[Delta_j|F_j]=D_j when V_j>0. Consequently

\[
 E[V_j^2-V_{j+1}^2\mid F_j]
 =D_j-E[\Delta_j^2\mid F_j]\le D_j.
 \tag{15}
\]

At an absorbed state both sides are zero. Summing (14)--(15), and using 1-x<=1-x^2 on [0,1], proves the unconditional budget

\[
 \boxed{
 E\ell_m\le E[1-(V_m/V)^2]
 \le B_m(\delta):=\min\{1,\tfrac23(4^m-1)\delta\}.}
 \tag{16}
\]

Because ell_j is nondecreasing along every path, for 0<a<1,

\[
 \boxed{
 P(\max_{j\le m}\ell_j\ge a)
 \le\min\{1,\tfrac{2(4^m-1)\delta}{3(2a-a^2)}\}.}
 \tag{17}
\]

These estimates are uniform in the finite graph, couplings and nonnegative source. In particular, on any sequence delta_N->0, EVERY choice m_N with 4^{m_N}delta_N->0 has vanishing mean cumulative loss. Taking

\[
 m_N=\left\lfloor\frac{(1-\eta)\log(1/\delta_N)}{\log4}\right\rfloor,
 \qquad0<\eta<1,
 \tag{18}
\]

gives B_{m_N}(delta_N)<=2delta_N^eta/3, once m_N>=0. This logarithmically growing horizon is proved WITHOUT CJN. The old m_N delta_N->0 horizon in `many-source-deletions.md` remains qualified; it is not recovered by (16).

A further exact compensated drift may be useful without discarding the sixth term. Let Y_j=D_j-6(V-V_j)^2. Equations (11),(15) give

\[
 E[Y_{j+1}\mid F_j]
 =Y_j-12(V-V_j)E[\Delta_j\mid F_j]-T_{A_j}/(2V_j)\le Y_j
 \tag{19}
\]

before absorption, with equality after absorption. Thus Y_j is a supermartingale. It need not be nonnegative, so no hitting-probability bound is inferred by applying Markov directly to it.

### Accepted, exchangeable packing is a separate experiment

Let nu_k be the sequential subprobability with an extra acceptance factor V_{A_j}/V at each step. Complete-component factors telescope to

\[
 \nu_k(K_1,\ldots,K_k)
 =\frac{\prod_iB_w(K_i)W_{A_k}}{V^kW_H},
 \tag{20}
\]

on disjoint nonempty components. It is exactly exchangeable. Put p_k=nu_k(1), L_k=integral nu_k ell_k, and e_k=integral nu_k D_k/(2V^2). Applying (13) inside this genuine subprobability gives e_k<=4^kdelta. The exact recurrences are p_{k+1}=p_k-L_k and L_{k+1}=L_k-integral nu_k ell_k^2+e_k. Therefore

\[
 \boxed{
 L_k\le(4^k-1)\delta/3,\qquad
 p_k\ge\max\{0,1-(4^k-1-3k)\delta/9\}.}
 \tag{21}
\]

The sharp inherited p_2=1-delta is retained. In fact (11) gives the additional exact calibration p_3=1-3delta-2E_Q ell_K^2+T_H/(4V^3)>=1-5delta. The general geometric-series bound (21) is deliberately coarser. Neither the unweighted process nor the accepted components are asserted independent. For p_k>0, each marginal of nu_k/p_k is within 1-p_k in TV of Q_H, by exchangeability and domination of its first unnormalized marginal by Q_H. This is marginal control only.

## 5. Field stability for the complete deleted union

Apply Lemma 2 of the inspected `two-source-deletion-stability.md` ONCE, to H minus A_m with envelope w. For clarity, its finite construction nests the original and free-deleted FK configurations. Within an original cluster of w-mass A, the original sign selects a surviving child sign of mass B_i with probability B_i/A, or a fresh sign with the remaining deleted-mass probability. Both full spin marginals are correct; its envelope squared error is exactly V-V_{A_m}, and all probes |h_x|<=w_x have no larger squared error.

Select that coupling conditionally on the entire deletion history. The upper spin field always has the original H law, so it is independent of that history. The lower law is the genuine free A_m field. After the ORIGINAL sqrt(V) normalization,

\[
 \boxed{
 W_2^2\left(\mathcal L_H(M_w/\sqrt V),
 E\mathcal L_{A_m}(M_{w|A_m}/\sqrt V)\right)
 \le B_m(\delta).}
 \tag{22}
\]

The same joint coupling covers history-dependent signed probes with one deterministic envelope w, and fixed Hilbert coefficients whose norms are bounded by w. For r probes with |h_i|<=b_iw, squared vector cost is at most (sum b_i^2)B_m(delta). Ordinary Wick bounds and telescoping products give fixed-degree moment error O(sqrt(B_m(delta))) with fixed envelope constants. No Gaussianity of the original field is needed.

For independent n-spin equal sources, the process deletes one uniformly selected remaining site per step until exhaustion. The exact loss is min(m,n)/n and D_m=2max(n-m,0). This verifies all normalizations but also shows that (16)'s exponential-in-step constant is not optimal in that subclass. Full spin total variation can remain one after a single deletion because of parity; (22) is not a TV theorem.

## 6. Fixed-lattice passage and a limitation that remains

All finite statements apply to every actual critical free outer box with the same original nearest-neighbor couplings. Fix source scale N and finite w_N=f(./N), then exhaust outer boxes H_R. Their second, fourth and sixth spin moments converge, so the RHS of (11),(16) and (22) has the stated limiting original normalizer whenever it only involves original moments. For (11), the entire identity also controls the corresponding finite-box averaged quantities; it does not presuppose a unique infinite random-domain current law.

For fixed N and fixed integer m, (22) supplies directly a limsup bound on the finite-box distances by B_m(delta_{N,infinity}). Fresh deleted finite-source variables are bounded at fixed N, so subsequential deleted-law limits exist and preserve the same bound. A whole-current or optimizer limit is unnecessary. Only after this order may m=m_N and N vary. Thus a hypothetical delta_{N,infinity}->0 admits a diverging number of ACTUAL fresh-domain deletions, as in (18), whose total normalized source loss and deleted-field distance tend to zero.

There is also a one-step law identification not requiring a deleted-domain limit. Suppose some original normalized finite vector of probes, including U_N=M_{w_N}/a_N, converges jointly with a uniformly integrable U_N^2, with E U_N^2->v>0. For independent original copies X_N,X_N', (3) implies that the annealed deleted REPLICA DIFFERENCE vector converges to the law defined by

\[
 E F(Z)=E\left[\frac{(U+U')^2}{2v}F(X-X')\right].
 \tag{23}
\]

For example a uniform fourth-moment bound ensures the required uniform integrability. The proof is bounded continuous test convergence with a truncated source-square weight, followed by uniform integrability. If the joint limit is centered Gaussian, the sum and difference are independent and (23) reduces to the usual difference of independent Gaussian copies. This does not identify the annealed single deleted field in a non-Gaussian tangent or establish any original tangent itself.

The new iteration is a necessary behavior on a vanishing-defect branch, not a contradiction to it. No estimate shows that logarithmically many of these dependent components must remove a fixed fraction of the actual critical covariance. Volume counting, independent-cluster collision bounds and microscopic trace one do not supply that missing spatial fact. The direct original positive-response/capacity problem remains active. Fixed pure-power normalization, full sequence convergence, the final OS requirements and full conformal covariance remain separate obligations.

## 7. Evidence and maintenance

The new checker hashes the unchanged integer-current oracle before import. On eight finite fixtures it independently computes complete two-replica spin laws, induced spin moments and the current-derived Q_A on every nonextinct induced remainder. It compares the full difference-vector laws, real signed-field identities, sixth balances, actual unweighted remainder Markov chains and accepted subprobabilities. Integer current multiplicities are summed through zero/positive-even/odd classes, not cut off. Adjacent transpositions separately check accepted-history exchangeability. No current law is defined from the sixth identity being tested.

The all-size bounds and all-field law identity are proved above, not extrapolated from the finite checks. The scalar sixth sign is a classical Lee--Yang input, not a consequence of a finite test count. The old qualified CJN theorem is left qualified. Evidence is written proof, self-review and independently organized finite exact calculation, not independent mathematical or formal certification.

Only five new Ising 3.3.1 files are selected for this batch. All peer units and previous checker files remain read-only. Ordinary Git failed local DNS. The full-checkout consistency command and central generated views remain unrun; no partial inventory is substituted. Publication and final read-back are recorded only after actual operations.
