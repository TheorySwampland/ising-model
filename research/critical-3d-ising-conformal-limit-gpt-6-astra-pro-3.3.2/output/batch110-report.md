# Batch 110 — original-root Gaussian component-loss width bridge

Ising 3.3.2. Date: 2026-10-12 UTC. **Original target: OPEN.**

This batch adopts [PR](../work/polarized-root-loss-and-gaussian-width-bridge.md) and its [complete independent review, completed scope correction and actual author acceptance](../work/review-polarized-root-loss-and-gaussian-width-bridge.md). It moves the component-loss comparison to the original rooted susceptibility endpoint law. The exact transport changes the probe profile, and an explicit Gaussian width increase pays that cost without changing the source law or temperature.

## 1. The proved comparison under the actual rooted law

Fix 0 < beta < beta_c in the genuine nearest-neighbor infinite free Ising model on Z3, and let w_R(x)=exp(-|x|^2/(2R^2)). The endpoint law is exactly

\[
 \overline\nu_\beta(F)=\frac1{\chi(\beta)}
        \sum_yG_\beta(0,y)E_\beta^{0y,\varnothing}F.
\]

The first current is sourced at 0 and y, the second is an independent original vacuum current. Repeated endpoints retain their root. C_nat and C_bare are the odd and positive-count components of the first current; C_union is the positive component of their sum. Every hole is the actual induced free complement with its original remaining couplings. Set

\[
 A_\rho(R;\beta)=\chi(\beta)\overline\nu_\beta
        \left(V_R-V_{\mathbb Z^3\setminus C_\rho}(w_R)\right).
\]

With phi = (1+sqrt(5))/2, the theorem is

\[
 \boxed{3A_\rho(\varphi R;\beta)
   \ge 2A_{\rm union}(R;\beta)+\mathscr R_\rho(R;\beta),
       \qquad\rho=\mathrm{nat,bare}.}
\]

The nonnegative remainder is a single-four-source-current all-marks-connected weight under the genuine polarized fourth prior. Thus the enlarged native or bare Gaussian mean retains at least two thirds of the smaller union mean. Both sides keep the same beta, chi and original endpoint law. The theorem is valid for every fixed positive R and every strictly subcritical beta; it assumes no scaling exponent or continuum limit.

## 2. How polarization restores the source law

ND's finite component factorization can be retained before summing a same-profile source. For every ordered quartet, with all physical repetitions kept as slots,

\[
 L_\rho(ab;cd)+L_\rho(ac;bd)+L_\rho(ad;bc)
   =K_4(a,b,c,d)+R_\rho(a,b,c,d),
\]

where L_rho(ab;cd)=G_ab E^{ab} d_(C_rho)(c,d), K4=-U4, and d_C is the full induced-hole covariance loss. The same exterior partition cancellation shows that L is invariant under exchanging the two source/probe pairs. The credited old union identity gives L_union=K4/2 in every channel.

Contract the quartet (0,y,z,t) against w_R(z)w_R(t), with y summed without a Gaussian factor. One channel is the original A_rho, and the other two are equal mixed channels B_rho. This gives

\[
 A_\rho(R)+2B_\rho(R)=2A_{\rm union}(R)+\mathscr R_\rho(R).
\]

The cross channel initially carries a different endpoint coefficient. Pair exchange and translation of the entire marked configuration by -t, with i=-t and j=z-t, restore the original rooted endpoint law exactly:

\[
 B_\rho(R)=\sum_yG_\beta(0,y)E_\beta^{0y,\varnothing}T_R(C_\rho),
 \qquad T_R(C)=\sum_{i,j}w_R(i)w_R(j-i)d_C(i,j).
\]

This is an exact change of labels on complete components and actual free holes. No unbounded inverse endpoint density is dropped. Its retained cost is the nonseparable Gaussian coefficient in T_R.

## 3. The width and the nonlocal passage

In each spatial coordinate, the quadratic form |i|^2+|j-i|^2 has matrix [[2,-1],[-1,1]], with least eigenvalue phi^(-2). Hence

\[
 w_R(i)w_R(j-i)\le w_{\varphi R}(i)w_{\varphi R}(j).
\]

Entrywise nonnegativity of d_C gives T_R(C)<=Delta_(phi R)(C); ordinary profile monotonicity also gives Delta_R(C)<=Delta_(phi R)(C). All three terms in A_rho+2B_rho are therefore bounded by A_rho(phi R), proving the two-thirds theorem including its remainder. No positive-semidefinite comparison of covariance differences is used.

The threshold phi is optimal for this termwise Gaussian envelope: lattice approximations to its least-eigenvalue direction make any narrower fixed-width coefficient ratio unbounded. This does not certify optimality for actual averaged Ising losses, whose kernels have additional structure.

The infinite proof uses ND's already paid complete-component and fixed-hole passage at each fixed subcritical coupling. The mixed loss sum with one constant coefficient is bounded by chi W_R; it does not require a constant-source infinite variance. The polarized fourth normalizer is bounded by chi V_R+2chi W_R S_R, where S_R=sum_x w_R(x)G(0,x). These positive summable bounds pay the unweighted endpoint and all probe tails. The original four-source remainder is passed as an actual connection event, with its own moment denominator.

## 4. The exact remaining estimates

Under the original LNR schedule beta=beta_R(s)=beta_c-s/(6lambda_R), the finite measure remains nu_R^s=(chi/lambda_R) overline_nu_beta and the variance denominator remains the critical C_R. The equivalent comparison is

\[
 \nu_R^s(\Delta_R(C_\rho)/C_R)
 \ge\frac23\nu_R^s(\Delta_{R/\varphi}(C_{\rm union})/C_R)
   +\frac{\mathscr R_\rho(R/\varphi;\beta_R(s))}{3\lambda_RC_R}.
\]

The smaller probe still uses beta_R(s), C_R and the original row. It is not silently evaluated at beta_(R/phi)(s). Keeping beta fixed while assigning the enlarged width its own LNR label would instead require s'=s lambda_(phi R)/lambda_R.

Two concrete routes remain. One could control the actual signed transport excess X_rho=B_rho-A_rho; the exact budget gives 3A_rho=2A_union+R_rho-2X_rho. Alternatively, a uniform lower bound for A_union(R/phi;beta_R(s))/A_union(R;beta_R(s)) would convert the new theorem into a same-width first-mean comparison. Neither estimate is proved in this batch. Coefficient examples showing that same-width termwise comparison fails are not counterexamples to actual averaged comparisons.

Even a same-width first-mean theorem would not by itself bound the original inverse-loss row nu_R^s(r_union^(-1/2)). Its small-loss distribution, M's saturated sector and D's joint loss/cardinality term remain unestimated. The positive critical Binder floor, fixed normalization exponent and amplitude, full-law uniqueness and full non-Gaussian OS/Mobius/SCT hierarchy remain open.

## 5. Review and publication boundary

polarized_loss_route formed PR, with root's pair-exchange and eigenvalue feedback disclosed as formation. polarized_independent_review read the entire v1, identified one overstrong fixed-endpoint scope sentence, and then reread the complete corrected v2. All displayed formulas and the theorem remained unchanged. The final independent verdict is PASS with zero remaining required corrections. The author subsequently read the entire report and explicitly accepted it. Root then read all of v2, the complete report, full correction record and actual author acceptance.

The canonical review preserves the complete original review, correction and acceptance, and a reversible exact map of status/link edits. Verification was analytic; identity bookkeeping and exact source correspondence support the proof chain without claiming a formal checker or numerical experiment. The deeper source ancestry retains its disclosed adoption scope.

[Batch109](https://github.com/TheorySwampland/ising-model/commit/dc6a6f516a9ce0f60e74960741ea5f6bef78e5cb) was published and its complete proof, review and formation records read back at the actual commit. This batch changes only the existing Ising 3.3.2 directory. Publication and published-body verification are claimed in chat only after the actual non-forced main update and exact readback.
