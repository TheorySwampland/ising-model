# Complete independent review of the B10 logistic source covariance manuscript

Unit: Ising 3.3.6. Reviewer: energy contributor. **PASS**, all LC1–LC25 and the stated finite, critical, and source scopes.

Reviewed main file: [batch10-logistic-source-covariance.md](../work/batch10-logistic-source-covariance.md).

- Complete mathematical freeze: `1e7231e2339dbfd3033a29d404cfc7c7a1db847b5ce05595c615839e2a5c9fe8`.
- No mathematical or scope revision was requested by this review.
- Final canonical main-file SHA256: `2790daebf75a00e3621ee14eaf165ef44d1c224a680c0045a66d2f135fe9df97`. The author changed only the header and final review/provenance metadata; LC1–LC25 and their proofs remain unchanged. The canonical file hash and metadata were checked before this binding.

The reviewer did not participate in this manuscript's development. Earlier development of the LD input and earlier independent review of the physical chain input are disclosed below as shared background; neither substitutes for this complete review. The reviewer independently reconstructed the new dominant-source argument, residual, signed run-reward limit, covariance counterexample, and fixed weak-channel comparison from the manuscript's actual spin law. No numerical model test or generic graph sweep was performed.

## 1. Source identity and dominance

LC1 retains the original independent Ising replicas, original source X, original normalization C, and actual conditional allocation functions m,d. For every odd bounded h the bit is normalized, and global allocation symmetry gives a fair output. The parity of m and fg and the oddness of d imply
\[
E(m\mid Y=y)=1,\quad E(d\mid Y=y)=yb_h,
\quad E(fg\mid Y=y)=1-\delta.
\]
Subtracting the product of the two conditional means gives exactly LC2. No posterior association or lattice condition is smuggled into this equality.

When \(w_o\ge\sum_{x\ne o}w_x\), the deterministic spin inequality \(X\sigma_o\ge0\) proves \(q_od\ge0\) after conditioning on q. Since \(Edq_o=F_o^2/C\), it gives \(E|d|=s_o\), including equality/tie cases. The one-coordinate pinning law preserves the reviewed allocation lattice condition, so opposite monotonicities of f and g imply \(\delta\ge s_o^2\). It follows that every odd bounded h, not only increasing ones, has \(|b_h|\le s_o\) and nonpositive source covariance. The LD lower signal then gives \(\delta\ge4A/81\) in this class. A largest atom dominates the other atom for every source supported on at most two sites, regardless of the ferromagnetic background graph.

For LC9, the finite conditional spin Hamiltonian at fixed complete q has doubled couplings within each color and no coupling between colors. The color variance containing o is at least \(w_o^2\); the opposite color's source variance is at most the variance on the whole deleted-o graph with doubled couplings. Their difference is Cd with sign q_o. This verifies the stated sufficient condition and its inclusion of deterministic dominance. It does not require or imply any infinite-volume uniqueness or disintegration statement at doubled coupling; the manuscript correctly leaves this criterion finite.

## 2. Failure-of-dominance residual

The exact signed-part identity
\(E|d|=Eq_od+2E(q_od)_-=s_o+2\rho_o\)
is correct. With \(W=X\sigma_o\), the independent replica \(W'\) has the same law, and convexity of the negative part gives
\[
\rho_o\le C^{-1}E(WW')_-
=\frac{2EW_+EW_-}{C}
=\frac{2(F_o+\varepsilon_o)\varepsilon_o}{C}.
\]
This confirms the factor 2 in LC10. Squaring the bound on \(|b_h|\) and subtracting \(\delta\) gives LC11 with both factors 4 as stated. The deterministic bound on \(\varepsilon_o\) follows from \(W\ge w_o-\sum_{x\ne o}w_x\). The manuscript makes no unsupported claim that this error is small for a diffuse macroscopic source.

## 3. Actual path law and all reward moments

Independent tree edge spins give the exact overlap stay probability \(p=(1+t^2)/2\), with an independent fair initial sign. Conditional on q, a same-color run has coupling 2J and a change of color deletes the conditional edge. Summing its conditional source variance gives
\[
A_t(\ell)=\ell+2\sum_{j=1}^{\ell-1}(\ell-j)a^j
=\frac{1+a}{1-a}\ell-\frac{2a}{(1-a)^2}(1-a^\ell).
\]
Since \((1+a)/(1-a)=\chi^2\), this is LC14. The identity \(XX'=P_+^2-P_-^2\), where \(P_\pm\) are the two color source sums, gives the signed reward LC15 with the original C. Cross-run spin correlations vanish; no replacement source or allocation law is introduced.

The geometric law is \(P(L=\ell)=rp^{\ell-1}\), on positive integers. Direct differentiation of its generating function yields the four moment expressions immediately before LC17. In particular,
\[
pa=t,\qquad
Ea^L=\frac{t(1+t)}{1+t^2},\qquad
Ea^{2L}=\frac{2t^2}{1+t^2},
\]
and independently simplifying gives
\[
\operatorname{Cov}(L,a^L)=-\frac{a}{2}
=-\frac{t}{1+t^2},\qquad
\operatorname{Var}(a^L)
=\frac{t^2(1-t)^2}{(1+t^2)^2}.
\tag{LR1}
\]
These are the original manuscript's formulas, and both are correct.

For an explicit independent check of the final variance, write
\(\alpha=\chi^2\), \(\beta=2a/(1-a)^2\). Then
\[
\operatorname{Var}A_t(L)
=\alpha^2\frac p{r^2}
+2\alpha\beta\operatorname{Cov}(L,a^L)
+\beta^2\operatorname{Var}(a^L).
\]
With common denominator \((1-t)^6\), the numerator is
\[
2(1+t)^2(1+t^2)-8t^2(1+t)^2+16t^4
=2(1-t)^2(1+4t+5t^2).
\]
This proves LC17 exactly. At t=9/10 it is 173000; at t=1/2 the two quantities in (LR1) are respectively −2/5 and 1/25. These are algebraic substitutions, not numerical evidence replacing the proof.

**Rejected review objection, not a manuscript revision.** During handoff the coordinator suggested replacing the two formulas in (LR1) by \(-t/(1+t)\) and \(t^2(1-t^2)/(1+t^2)\). Independent reconstruction above disproved that suggestion under the manuscript's stated p,r,a. The author had kept the original formulas. The coordinator then explicitly withdrew the objection, identifying a dropped factor in that separate hand calculation. The original mathematical freeze is unchanged; this incident must not be reported as correction of an author error.

## 4. Random time, endpoint remainder, and absolute first moment

Successive pairs of complete runs give iid \((S_j,R_j)\) with \(ES=2/r\), \(ER=0\), and \(\operatorname{Var}R=2\operatorname{Var}A_t(L)\). The renewal law of large numbers gives \(K_N/N\to r/2\). The manuscript's comparison with the deterministic reward index \(\lfloor rN/2\rfloor\) is valid even though S and R are dependent: on the event that the index difference is at most \(\epsilon N\), it is bounded by maxima over deterministic forward and backward blocks of iid centered rewards. Kolmogorov's inequality controls each block by a constant times \(\epsilon/\zeta^2\). Sending N to infinity and then \(\epsilon\) to zero proves the \(o_P(\sqrt N)\) replacement without an invalid stopping-time independence assumption.

At the right endpoint the current run's age has geometric tail. After conditioning on its age and the last flip, the immediately preceding run is controlled by a geometric tail in the independent edge sequence, with only left-boundary truncation. The unfinished two-run cycle thus has uniformly bounded second moment at every fixed t<1. The linear reward bound \(A_t(\ell)\le\chi^2\ell\) proves that its contribution is \(o_P(\sqrt N)\). The initial global sign is independent and does not change the centered Gaussian limit. This verifies the complete finite-path treatment in LC18.

The variance after dividing by \(C_N\sim\chi N\) is
\[
\frac{r\operatorname{Var}A_t(L)}{\chi^2}
=\frac{1+4t+5t^2}{1-t^2}=v_t.
\]
The previously reviewed actual-chain limits for \(N\delta_N\) and \(N\operatorname{Var}m_N\), combined with \(Ed_N^2=\delta_N+\operatorname{Var}m_N\), give bounded second moments of \(\sqrt N d_N\). This supplies uniform integrability for its absolute first moments, so the Gaussian mean absolute value gives LC19. Distributional convergence alone would not justify this step; the manuscript supplies the needed bound.

## 5. Strict counterexample and its exact limitations

At t=9/10, LC19's limit is \(1730/(541\pi)\). The rational comparison with \(\pi<22/7\) is strict, since 12110>11902. It follows that every sufficiently long finite path at that fixed coupling has \((E|d_N|)^2>\delta_N\). The argument needs no claimed smallest N.

Because d is odd and increasing, \(h=\operatorname{sign}d\), with sign zero equal to zero, is a legitimate odd increasing bit kernel and attains \(b_h=E|d|\). LC2 therefore gives positive source covariance at both outputs. For each fixed counterexample path, bounded convergence of \(d\tanh(\lambda d)\) preserves the strict inequality at some finite \(\lambda\). The manuscript correctly identifies this as a logistic function of the nonlinear predictor d, not the fixed weak aligned linear probe.

The implication to the harmonic candidate follows from \(m>0\), \(Em=1\), and Cauchy–Schwarz:
\((E|d|)^2\le E(d^2/m)\). Then \(E(fg/m)=1-E(d^2/m)\), whereas \(Efg=1-\delta\). Both LC21 and LC22 follow with the stated inequality directions. These examples do not rule out all finite constant comparisons.

## 6. The weak linear logistic comparison

For nonnegative aligned T, association gives \(B(s)=E[d\mathbf1_{\{T>s\}}]\ge0\). Global spin flip gives the odd tail identity. Bounding \(\operatorname{sech}^2\) by one yields
\[
b_\theta\le2\theta\int_0^\infty B(s)\,ds
=\theta E(dT)=\theta\sqrt A.
\]
Thus LC23's upper bound holds for all \(\theta\ge0\); its lower bound is exactly the reviewed LD estimate. No pointwise assertion \(dT\ge0\) is used.

On the path, the explicit uniform strengths \(u_i^2=B_t^{-1}\) are admissible by row sums of \(t^{2|i-j|}\). The boundary estimate for F is summable at fixed t, so \(\sum F_i^4=\chi^4N+O_t(1)\) and \(NA_N\to\chi^2/B_t\). The stated deficit limit gives the exact quotient in LC24. Expanding or multiplying the factorization
\((1-t)^2(t^2+6t+1)\)
verifies its upper bound 4/3. Squaring the logistic upper bound at \(\theta=1/3\) proves LC25's 4/27. Hence the covariance of this particular weak channel is strictly negative on sufficiently long paths, despite the stronger bounded-channel counterexample on the same physical family.

## 7. Dependencies, critical scope, and verdict

The earlier physical chain calibration is fixed at SHA256 `8831558b282cbebf3a339511e27538a0ab5684cd4ef49a675d4a8fa30a86f751`. The reviewer had previously completed its nonparticipant audit; the present review checked its precise original normalization and reused only the already established limits rather than performing redundant tests. The LD input is fixed at `dbf46ddfff7b5d4b496f5cc8bcca1b26245a5cd292d33a255e0c8016f48c236c`; the reviewer developed that earlier result, which is disclosed as shared foundation, not participation in the new logistic manuscript.

Dominance for a fixed nonnegative summable source is pointwise and persists in the prescribed critical free state. The allocation pinning inequality is inherited from the already reviewed actual law, and the fixed finite observation-window consequence uses the reviewed LD theorem. The doubled-coupling deleted-vertex criterion is correctly restricted to finite volume. The connected path counterexample omits surrounding cubic edges and uses a coupling different from the prescribed critical full-lattice experiment; it is not a refutation of the original three-dimensional proposition or of the particular open weak-channel claim.

All LC1–LC25 have passed full independent review. No mathematical revision or additional test was requested. The final canonical metadata binding is recorded above; the review is frozen.
