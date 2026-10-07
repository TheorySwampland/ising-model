# Independent proof review: actual deletion horizon

Date: 2026-10-07. Reviewer: peer-unit audit branch, independent of the author. Final target: [true-deletion-horizon.md](true-deletion-horizon.md), complete Sections 1–7 including H28–H35 and the self-contained Gaussian cutoff paragraph, 23314 bytes, SHA-256 `36812a069626c5c9a9a48b7edc33acd5848d0548ca25eac0e69e437d007e11bb`, Git blob `b3821c8aba4263f28fd7b7e0d9e748d979b0797a`.

The complete first six sections were independently reviewed before the final Section 7 addition; the additional section and the replaced Gaussian limit paragraph were subsequently read in full and independently reconstructed at scratch SHA-256 `8a38ba3522b4168f6321a84d70d1d339d8ae32b1036050aca9e8e61f46b4bb19`. A final exact diff against the unit manuscript found one change: the introductory provenance paragraph now identifies research batch 19, the published batch-18 parent, the unit and the review links. That changed paragraph was read. Every definition, proof, equation H1–H35, limit-order statement and limitation is byte-identical to the reviewed mathematical body. This review is bound to the final unit-file identity above and does not certify unseen future edits.

## Decision and source scope

The stated all-time lower loss, potential decay, expected hitting-time bound, sparse-source critical-Ising sharpness, and activity symmetrization are correct within their explicit scope. No mathematical repair was requested. The stronger normalized-defect contraction H24 remains unproved, as the manuscript states. The negative activity summand disproves only a proposed termwise ordering proof of H24, not H24 itself.

The complete pinned proof `research/critical-3d-ising-conformal-limit-2/msg/annealed-defect-deletion.md` was read from its exact materialized remote bytes at main `f245ef496b4de1c8fba44871c6b1f1f2afa9163c`, Git blob `be85bd3cfddb178eba4159f32a548f4b1445fdb7`. The complete-component quartic activity, nonnegative double-sum exchange, ordinary variance comparison, true-history square-variance telescoping, accepted-history distinction, and fixed-source finite-box limit order were reconstructed. This source actually proves annealed unnormalized defect contraction; the older unit-3.3.1 factor-four theorem is not substituted for it. It does not prove deterministic-domain fourth-defect monotonicity.

The new lower bounds require only exact one-site double-current occupancy and ordinary two-point GKS. Their one-site switching identity retains formal repeated endpoints and a marked isolated vertex. The sparse source uses the prescribed nearest-neighbor critical cubic model, its existing pointwise infrared/MMS two-point upper bound, and finite Lebowitz/Wick four-point domination. This review is a fresh full reading of the two named manuscripts and a reconstruction of their elementary mathematical inputs; it is not a fresh full primary-paper review of every earlier two-point theorem.

## H4–H10: exact lower loss and reciprocal recursions

For each remaining induced graph, summing the standard fixed-endpoint identity

\[
G_A(a,b)P^{a\triangle b,\varnothing}(a\leftrightarrow x)
=G_A(a,x)G_A(b,x)
\]

against the actual ordered source pair gives exactly \(Q(x\in K)=F_A(x)^2/V(A)\). The power is two and the denominator is the true current remainder variance. No domain partition tilt or fixed-root normalization is inserted.

H5 includes both the removed-coordinate contribution and the nonnegative decrease of every surviving-coordinate potential. Dropping only the latter gives

\[
E\Delta V\ge V(A)^{-1}\sum_xw_xF_A(x)^3\ge V(A)^2/W(A)^2.
\]

The last inequality is Jensen for the probability weights \(w_x/W(A)\). Combining it with the exact one-step defect identity proves \(\delta\ge V/W^2\). This is a source-dependent pinned lower bound and does not imply an order-one macroscopic Binder bound.

Since source mass decreases pathwise, \(v_{j+1}\le v_j-v_j^2/W^2\) holds for \(v_j=EV_j\). The reciprocal inequality increments by at least \(1/W^2\). A value zero is absorbed, and a value \(W^2\) forces the next value zero, so the proof divides only by legitimate positive values. H8 follows with the displayed exact constant.

For H9, the surviving potential is at most the old potential, and it is zero whenever its site is deleted. This yields the stated conditional cubic decrement. Replacing the changing variance denominator by the larger original \(V\), then Jensen, gives the deterministic mean recursion used in H10. Cauchy–Schwarz ensures \(F_A(x)^2\le V(A)\), including every punctured graph. The reciprocal-square increment is at least \(2/V\); no expectation of an inverse random potential is used.

## H11–H15: stopping and the actual macroscopic limitation

Exact occupancy gives the removed source mass mean at least \(V(A)/W(A)\). For its realization \(s\in[0,W(A)]\), the loss of squared mass is \(2W(A)s-s^2\ge W(A)s\). Consequently the stated process \(W_j^2+\sum_{i<j}V_i\) is a nonnegative supermartingale.

Before \(\tau_a\), every \(V_i>(1-a)V\). Bounded stopping in a finite-source graph, or truncation and monotone convergence, therefore yields \(E\tau_a\le W^2/[(1-a)V]\). The upper loss bound gives the lower hitting-time order \(1/\delta\) by summing survival probabilities. The manuscript correctly rejects the invalid replacement \(E\sum_{j<\tau}D_j\le D_0E\tau\); the stopping indicator is correlated with the defect.

For the original fixed Gaussian shape and compatible dense compact profiles, \(\gamma_N\asymp\chi_N/N^3\). The final Gaussian paragraph was separately read after removal of an unspecified historical finite-history approximation claim. Its argument is now self-contained: at fixed \(N,m\), first exhaust free volume at finite source cutoff by subsequence, then remove the source cutoff by subsequence. The deterministic omitted Gaussian mass bounds the spin-sum error, so original \(W,V,D\) converge. The finite vector \((V_j/V_0)_{j\le m}\) lies in \([0,1]^{m+1}\), and bounded continuous passage retains H7–H8. This constructs only subsequential bounded-statistic laws, not a unique infinite Gaussian history or a limiting whole random domain. The amended text explicitly retains those limits. H8 forces order-one loss only at \(m_N\asymp1/\gamma_N\). To combine that mechanism with vanishing upper loss would require \(\delta_N/\gamma_N\to0\), already impossible by the one-step bound. This precisely quantifies why the two estimates are compatible. No positive macroscopic non-Gaussian response is extracted by choosing a larger deletion count.

## H16–H23: sharpness in the original critical model

The sparse construction does not replace the lattice or its coupling by independent spins. Choose the source points at pairwise distances for which the actual critical covariance is at most \(\epsilon_n=n^{-6}\). Every containing finite free box has smaller correlations, and every induced remainder has smaller correlations again. Thus H17 is uniform over all outer boxes and all deletion histories, including wildly shaped holes. No infinite random-domain current law is needed to prove those inequalities.

A genuine current component removes at least its positive source mark. Exact occupancy bounds the expected number removed by \([1+(k-1)\epsilon_n]^2\le1+3k\epsilon_n\). Since there are at most \(n\) nonextinct steps, the failure probability for one-at-a-time source removal is at most \(3n^2\epsilon_n\). On its complement the remaining source count equals \(n-j\), and the uniform covariance bounds yield H19. All covariance normalizers here are the original finite-box \(V_0\), followed by their actual free-state limit.

The fourth-moment coefficients were independently counted. The all-equal and two-pair labels give \(3n^2-2n\); three-one labels give \(8S_2\); two-one-one labels give \(12(n-2)S_2\); all-distinct labels give \(24S_4\). Thus

\[
D_0=2n+16S_2+12S_2^2-24S_4
\]

is exact. Positivity and four-point pairing give the stated \(8n^2\epsilon_n+6n^4\epsilon_n^2\) error. Dividing by \(2V_0^2\) yields \(\delta_n=1/n+O(n^{-6})\), uniformly in outer volume. It follows that \(m\delta_n\to t>0\) gives actual expected normalized loss tending to \(t\) along \(m=\lfloor tn\rfloor\). The order \(m\delta\to0\) is therefore sharp in the class of arbitrary nonnegative finite sources of this same critical model.

The manuscript explicitly excludes identifying these increasingly separated spikes with one fixed smooth shape \(f(x/N)\). Accordingly the sharpness example is an information boundary for source-uniform estimates, not a counterexample to the original conformal-limit objective or to a possible dense-source improvement. Its order of limits fixes the finite support and horizon, exhausts outer free boxes, and only then changes \(n\). Bounded deletion statistics permit subsequences without assuming a unique full infinite history.

## H24–H27: unresolved ratio contraction and exact obstruction

Multiplying the difference in H26 by \(V(A)Z(A)^2/2\) gives one quartic activity sum minus the disjoint root-quartic activity sum. For \(U_S>0\), the root identity expands the first sum with denominator \(U_S\). The remaining \(U_S=0\) terms are exactly the displayed nonnegative extinction term. Swapping the two nonempty disjoint sets and averaging produces the factor \(1/2\) and

\[
[c(S)-c(K)](1/U_S-1/U_K).
\]

When a double-sum coefficient is nonzero, both remaining variances are positive because the other disjoint set contains a positive source mark. The condition \(b(S)>0\Rightarrow a(S)>0\) follows by even positive counts on a connected spanning tree and a repeated positive mark, as stated. Thus no hidden division by zero occurs.

For the edge with \(\tanh K=1/10\), the squared current partition is \(100/99\), the connected double-vacuum weight is \(1/99\), and the odd-even weight is \(10/99\). With source weights \((2,1)\), these give \(a(S)=5/11\). Its total fourth defect is \(1062/25\); subtracting singleton activities after multiplication by half the squared current partition gives \(b(S)=49/11\). The isolated source of weight three has \(a=9\), \(b=81\), \(c=9\). Substitution gives exactly \(-8/33\) for the unordered pair. The negative term does not establish that the complete sum is negative.

If the unresolved ratio inequality were eventually proved, iterating it would improve the loss coefficient from two to one. The sparse example shows that it could not extend the source-uniform order of the vanishing-loss horizon. This implication is correctly stated conditionally.

## H28–H32: the surviving-pair response and its exact normalization

The deterministic decomposition H28 is exact: first split the original covariance sum into pairs with both endpoints in the hole, exactly one in the hole, and both outside; then subtract the latter sum in the induced remaining graph. The factor two occurs only for the ordered cross pairs. The pure surviving-pair difference is nonnegative by ordinary two-point GKS and at most the full variance loss. It follows that the statistic \(C_A(K)/V(A)\) lies in \([0,1]\).

The already proved one-deletion identity gives \(E_Q\Delta V/V=\delta_A\). Moreover,

\[
\sum_{x\in K}w_xF_A(x)\le J_A(K)
\le2\sum_{x\in K}w_xF_A(x).
\]

Exact occupancy, with the same actual pair-source law as H4, turns the normalized expectation of the single sum into \(s_A\). This proves the manuscript's displayed bound and its sharper accompanying interval \(s_A\le\delta_A-\Gamma_A\le2s_A\). Inserting the component activity expression for \(Q\) gives H31 with denominator \(V(A)^2Z(A)^2\): precisely one variance factor normalizes the current source law and one normalizes the physical loss. The squared vacuum partition belongs to the two original currents. No extra current, conditioned contact probability or changed coupling is required.

For H32, the earlier row decomposition splits the loss into the removed-row sum and the surviving-row decrease, so \(\delta_A=s_A+R_A\). At zero field spin-flip symmetry gives the exact pinned identity

\[
\kappa_3^{x+}(M_w)
=\kappa_4(\sigma_x,M_w,M_w,M_w)+2F_A(x)^3.
\]

One can verify it directly from the first three pinned raw moments; the unpinned odd moments vanish, the pinned mean is \(F_A(x)\), and the pinned second moment is the unpinned variance. Pinning \(\sigma_x=+1\) introduces nonnegative fields on its remaining neighbors, so GHS makes this third cumulant nonpositive. Summing with \(w_x\) gives \(-D(A)+2\sum_xw_xF_A(x)^3\), proving exactly the factor \(1/(2V(A)^2)\) in H32. The pinned site contributes a deterministic constant to the pinned spin sum and therefore causes no third-cumulant correction. The manuscript correctly retains the distinction between the row response \(R_A\), which includes the cross term, and \(\Gamma_A\), which counts only pairs with both sites surviving. This pin identity is explicitly attributed to the existing cycle-cut review; the new result is its connection to the present loss decomposition.

## H33–H35: Gaussian cutoff, relative error and stopped histories

The positive lattice-Gaussian Fourier transform and positive covariance spectral measure imply \(F_N(x)\le F_N(0)\). The retained susceptibility shell comparison gives \(F_N(0)\le C\chi_N\), while retaining Gaussian weights on a source ball gives \(V_N\ge cN^3\chi_N\). Since \(\sum wF^3\le\|F\|_\infty^2\sum wF\), these bounds prove

\[
s_N\le\|F_N\|_\infty^2/V_N
\le C\chi_N/N^3\le C/N.
\]

Combining with H30 proves H33 with the true initial variance normalization. The last bound is absolutely integrable in logarithmic scale. It supplies no positive lower bound for the fourth defect or for the surviving-pair response.

The final Gaussian paragraph in Section 4 and the additional passage in Section 7 were both read. At fixed \(N,m\), finite source truncation makes every source moment and finite-history statistic a finite experiment. Outer free volumes can first be exhausted by subsequence. The deterministic Gaussian tail bounds the omitted spin sum in absolute value, so removing the cutoff gives the original \(W_N,V_N,D_N\). Compactness of the bounded variance-history vector and the appended statistic \(C_A(K)/V(A)\in[0,1]\) then permits a second subsequence and bounded continuous passage. In particular the limit defining the scalar expected response need not identify a unique infinite random-domain history. Every such limit lies in the same interval \([\delta_N-C/N,\delta_N]\); the manuscript's stated ambiguity bound follows. This review does not silently assert consistency of different horizons or a unique infinite Gaussian deletion process.

For the relative integral in H34, the source statements AP5–AP6 in `work/gaussian-pinning-residual.md` were read, together with their definitions and preceding hypotheses. They assert \(P_N\asymp\chi_N/N^3\) and \(\int P_N/B_N\,dN/N<\infty\), with \(B_N=2\delta_N\). Thus H30 and the sharper susceptibility estimate above imply a common bound \((\delta_N-\Gamma_N)/\delta_N\le C P_N/B_N\). This is a direct consequence of an already retained relative projection estimate; it does not independently reproduce every historical proof of AP6 or improve its lower-bound input. The final manuscript explicitly restricts integration of selected responses to measurable choices, while allowing the common integrable majorant to express the selection-independent conclusion. No unproved measurability of an arbitrary choice of subsequential laws is assumed.

At any genuine induced remainder, GKS bounds its potential by the original full-state Gaussian potential. On the event \(V(A)\ge(1-a)V_N\), the same algebra therefore gives \(s_A\le C\chi_N/[(1-a)N^3]\). The original Gaussian comparison \(\gamma_N\asymp\chi_N/N^3\) yields H35. These are pointwise finite-experiment inequalities before passage to limits; a slightly altered threshold handles the possible discontinuity of the stopped event. The response and source-removal error remain normalized by the current remainder variance where required. The bound does not compare an actual deletion count with a change in Gaussian scale, and the manuscript makes no such claim.

No numerical fit or simulation is used by this review. All new formulas and the finite calibration above were checked algebraically. The reviewed result provides a correct critical-model limitation, exact deletion estimates, and an original-Gaussian response decomposition with an integrable source-removal error. The original positive limiting fourth defect, full-sequence scale law, fixed pure-power amplitude, and conformal covariance remain open.
