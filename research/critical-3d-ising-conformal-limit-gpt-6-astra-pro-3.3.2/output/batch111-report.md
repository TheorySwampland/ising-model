# Batch 111 — uniform Gaussian widths and same-width original-root loss means

Ising 3.3.2. Date: 2026-10-12 UTC. **Original target: OPEN.**

This batch adopts [DG](../work/dss-positivity-and-uniform-gaussian-width-comparison.md) and its [complete independent whole-review, completed correction and actual author acceptance](../work/review-dss-positivity-and-uniform-gaussian-width-comparison.md). It proves the fixed-factor width comparison left open by [batch110 PR](https://github.com/TheorySwampland/ising-model/blob/a4e9f441259957fb5fcd2d68e7991b6c25b81d58/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/polarized-root-loss-and-gaussian-width-bridge.md), and therefore obtains a positive universal same-width native/bare-to-union comparison under the original rooted susceptibility law.

## 1. Actual law and the new conclusion

At one arbitrary 0 < beta < beta_c in the infinite free zero-field nearest-neighbor Z3 Ising model, write

\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 \overline\nu_\beta(F)=\frac1{\chi(\beta)}
       \sum_yG_\beta(0,y)E_\beta^{0y,\varnothing}F,
 \quad
 A_\rho(R;\beta)=\chi(\beta)\overline\nu_\beta
       \bigl(\Delta_R(C_\rho)\bigr).
\]

The sourced current and independent vacuum are the original currents. Native and bare use the odd and positive edges of the first current; union uses the positive edges of their sum. Delta_R is the complete variance loss against the actual induced free hole, with the full lattice Gaussian and the original remaining couplings.

For every R > 0 and alpha >= 1, DG proves

\[
 \boxed{
 A_{\rm union}(R/\alpha;\beta)\ge
 \frac{A_{\rm union}(R;\beta)}
 {e^3(2+\alpha\sqrt{2\pi})^6}.
 }
\]

The constant is independent of both beta and R. Both sides use the same actual coupling and the same original endpoint probability; the narrower probe does not relabel the temperature.

With phi=(1+sqrt(5))/2 and

\[
 \kappa=\frac2{3e^3(2+\varphi\sqrt{2\pi})^6}>0,
\]

the already proved PR comparison yields

\[
 \boxed{
 A_\rho(R;\beta)\ge \kappa A_{\rm union}(R;\beta)
 +\frac13\mathscr R_\rho(R/\varphi;\beta),
 \qquad \rho\in\{\mathrm{nat,bare}\}.
 }
\]

In particular kappa A_union <= A_nat <= A_bare <= A_union at the same width. The retained remainder is a nonnegative connection weight for one original current with four marked source occurrences, with its own finite mark normalizer. It has the explicitly shown smaller probe. The constant is not claimed optimal, and the sharper same-width two-thirds coefficient is still unproved.

## 2. The precise external input

Ding, Song and Sun, [A New Correlation Inequality for Ising Models with External Fields, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3, bounds a finite ferromagnetic Ising covariance under every real inhomogeneous field by its zero-field value. The allowance of mixed-sign fields is essential.

For a finite real signed probe f, the even analytic function
F(t)=Cov_(tf)(sigma_a,sigma_b) has a maximum at zero. Its second derivative is the repeated-slot fourth cumulant:

\[
 F''(0)=-\sum_{i,j}f_i f_jK_4(a,b,i,j)\le0.
\]

Thus H_ab(i,j)=K4(a,b,i,j)/2 is positive semidefinite on finite real probes. The credited original union-current identity interprets H_ab as G_ab times the expected full deletion kernel. This does not assert positive semidefiniteness for an individual realized hole or for native/bare averages.

Finite moment convergence first passes each fixed finite quadratic form to the infinite state. The current identity then gives 0 <= H_(0y)(i,j) <= G(0,y)G(i,j). At fixed subcritical beta, its chi dominator pays the full endpoint sum, including signed finite contractions. Consequently

\[
 Q_\beta(i,j)=\frac12\sum_yK_4(0,y,i,j)
\]

is a nonnegative positive-semidefinite kernel and
A_union(R)=sum_(i,j) w_R(i)w_R(j)Q_beta(i,j).
The complete Gaussian sum is bounded by chi V_R. Complete current components and true induced holes retain the previously paid ND/PR passage; no infinite-volume partition function is differentiated.

## 3. The finite-set estimate that controls Gaussian width

Full quartet symmetry, translation of all its labels and reindexing the absolutely summable endpoint give

\[
 Q(i,j)=Q(-i,j-i).
\]

This is an anchored change of root. It is not ordinary translation invariance of the two displayed arguments.

For a finite set S, let E(S)=sum_(i,j in S)Q(i,j) and D=S-S. The injective transformation (i,j) -> (-i,j-i) and entrywise nonnegativity give

\[
 E(S)\le B_Q(\mathbf1_{-S},\mathbf1_D)
       \le\sqrt{E(-S)E(D)}.
\]

Applying the same argument to -S yields the companion bound. If x=E(S), y=E(-S), d=E(D), then x^2<=yd and y^2<=xd imply x,y<=d, including the zero cases. Hence

\[
 \boxed{E(S)\le E(S-S).}
\]

Every translated box is therefore controlled by its centered difference box. Neither a spatial monotonicity theorem nor an inversion-symmetry assumption is required.

For any narrow width r > 0, partition the lattice into boxes of side ell=floor(r)+1. Their common difference box D has coordinates of absolute value at most ell-1<=r, so the product of two width-r Gaussian values on D is at least e^(-3). The difference lemma and positive-semidefinite Cauchy--Schwarz bound every pair of boxes by E(D). If a_k is the supremum of w_R on box k, elementary Gaussian summation gives

\[
 \sum_k a_k\le(2+\sqrt{2\pi}R/\ell)^3
 \le(2+\sqrt{2\pi}R/r)^3.
\]

Thus

\[
 A_Q(R)\le E(D)(\sum_k a_k)^2
 \le e^3(2+\sqrt{2\pi}R/r)^6 A_Q(r).
\]

Nonnegative sums pass by monotone convergence; the supremum sum is finite. The box choice includes 0<r<1 without an exceptional case. Substituting r=R/alpha proves the width comparison.

## 4. PR combination and original LNR normalization

PR gives, with every law at the same beta,

\[
 3A_\rho(\varphi t;\beta)
 \ge 2A_{\rm union}(t;\beta)+\mathscr R_\rho(t;\beta).
\]

Set t=R/phi and apply DG's new width inequality to the union term. This proves the same-width comparison above without giving the original endpoint prior a Gaussian tilt.

At LNR's admissible R>=1, s>0 and beta_R(s)=beta_c-s/(6lambda_R) in (0,beta_c), keep C_R equal to the original critical Gaussian variance and lambda_R=C_R/W_R. The measure nu_R^s=(chi/lambda_R) overline_nu_(beta_R(s)) still has mass chi/lambda_R. With r_(rho,R)=Delta_R(C_rho)/C_R,

\[
 \nu_R^s(r_{\rho,R})\ge
 \kappa\nu_R^s(r_{{\rm union},R})
 +\frac{\mathscr R_\rho(R/\varphi;\beta_R(s))}
        {3\lambda_R C_R}.
\]

The smaller probe in the remainder retains beta_R(s) and the original critical denominator. No beta_(R/phi)(s), C_(R/phi), or probability normalization is silently substituted.

## 5. Source and review boundaries

The author and independent reviewer directly read the DSS setup, exact named statements, relevant remarks and the complete Corollary 1.3 proof. Its long Theorem 1.1 induction is adopted, not claimed independently re-proved in this batch. ND and deeper current ancestors retain their disclosed scope through the fully read pinned PR statement.

The independent reviewer read all 559 LF of v1 and v2 and the entire seven-replacement correction record. Three ambiguous labels were corrected to specify a single four-source current, LNR's existing range was made explicit, and matrix versus scalar Schur-complement wording was distinguished. All DG1--49 formulas remained unchanged. The final verdict is PASS with zero remaining required corrections. The formation author actually read the entire final report and accepted it at 2026-10-12 12:06:48 UTC. Root read the complete final main, report, correction, acceptance and both formation records before adoption.

The [Gaussian formation proof](../input/psd-gaussian-width-formation.md) and [DSS formation checkpoint](../input/dss-fourpoint-kernel-formation.md) are preserved byte-for-byte. The latter records earlier exploratory finite-spin eigenvalue work that motivated the source lookup; no raw artifact was retained. That work is not proof evidence. The adopted theorem and review are analytic and depend on no numerical eigenvalue claim.

The canonical main differs from the accepted v2 only by reversible status and publication-link edits. The complete review, original correction and actual acceptance are preserved. One isolated terminology correction in the existing batch110 report changes "single-four-current" to "single-four-source-current"; its current law and formulas are unchanged.

## 6. Remaining original problem

This batch pays the fixed-factor union-width estimate and a universal same-width first-mean comparison. It does not control the probability that the actual deletion loss is very small and does not upper-bound

\[
 J_R(s)=\nu_R^s(r_{{\rm union},R}^{-1/2}).
\]

The positive critical Binder floor, fixed pure-power exponent and amplitude, full-law uniqueness, non-Gaussianity and complete OS/Mobius/SCT requirements remain open. The previously paid law-to-required-Schwartz-moments implication is not reopened.

The preceding [batch110 commit](https://github.com/TheorySwampland/ising-model/commit/a4e9f441259957fb5fcd2d68e7991b6c25b81d58) is published and its proof, full review and report were read back at that actual commit. This batch changes only the existing Ising 3.3.2 directory. Its publication and published-body verification are reported in chat only after an actual non-forced main update and exact readback.
