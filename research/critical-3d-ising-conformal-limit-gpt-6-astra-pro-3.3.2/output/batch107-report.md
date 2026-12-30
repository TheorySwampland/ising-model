# Batch 107 — a growing upper-coupling window in genuine free boxes

Ising 3.3.2. Date: 2026-10-12 UTC. **Original target: OPEN.**

This batch adopts [HF](../work/growing-upper-coupling-free-box-window.md)
and its [complete independent review and original-author acceptance](../work/review-growing-upper-coupling-free-box-window.md).
It supplies a specified simultaneous window for actual finite free boxes
at coupling beta_c + delta_N. Here beta is inverse temperature or coupling:
positive delta_N is on the ordered side and corresponds to physical
temperature below T_c. No infinite homogeneous supercritical state is
identified by this finite-box result.

## 1. Concrete result

Let N tend to infinity through all positive real scales. Fix a nonzero
nonnegative smooth compact profile psi and retain the full critical
normalization

\[
 \Gamma_N^2=E_c\left(\sum_x\psi(x/N)\sigma_x\right)^2
 \asymp N^3\chi_{\lfloor N\rfloor}.
\]

The previously established local energy/current theorem supplies an
eventual deterministic h(R) tending to infinity. Put

\[
 H(N)=\inf_{r\ge N}h(r),\qquad
 u_N=\max\{1,s_N\}=o(H(N)),\qquad s_N\ge0,
\]
\[
 \delta_N=s_N/N^2,\qquad
 L_N=(H(N)/u_N)^{1/4},\qquad R_N=\lceil NL_N\rceil.
\]

Then R_N/N tends to infinity and the actual local likelihood at the
**box** scale is paid:

\[
 \frac{\delta_NR_N^2}{h(R_N)}
 \le4\sqrt{u_N/H(N)}\longrightarrow0.
\]

For the genuine zero-field free Ising measure on
D_R = {x: |x|_infinity < R}, with every internal edge at beta_c + delta_N,
the fields

\[
 Y_N(f)=\Gamma_N^{-1}\sum_{x\in D_{R_N}}f(x/N)\sigma_x
\]

have the same finite-probe transforms and every fixed signed Schwartz
mixed moment as their full critical counterparts, with vanishing
difference. A weighted Sobolev compactness argument gives tightness in
strong S'. Thus every already convergent critical subsequence has its
same field limit under these free-box measures. The theorem does not
identify distinct critical subsequences or determine a fixed power for
Gamma_N.

For example s_N = sqrt(H(N)) gives

\[
 \delta_NN^2\to\infty,\qquad
 R_N/N\sim H(N)^{1/8},\qquad
 \delta_NR_N^2\asymp H(N)^{3/4}=o(H(N)).
\]

This improves the previously read sufficient finite free-box condition
delta_N N^2 tending to zero. The window can be ineffective because the
critical energy-collapse modulus is not assigned an unproved rate.

## 2. The boundary bridge and its exact costs

The local infinite-state coupling tilt and the actual free box are
different measures. The bridge uses the finite high-temperature record
of one sourced current's odd-edge component. For an inside record
(a,b,C,xi), its probability is proportional to

\[
 w_aw_b t^\xi
 \frac{Z_{\rm ev}(H\setminus C)}{Z_{\rm ev}(H)V_H(w)}.
\]

The credited vertex-insertion/GKS comparison gives inside-record
domination. HF proves that it remains valid when the source has mass
outside the box: outside marks contribute to the exit event and to the
actual full normalizer. Consequently the total variation distance
between full and deleted native parity records equals the original exit
probability, and the free box captures at least that complementary
fraction of the variance. The restricted source must be nonzero.

Let epsilon be the square root of the actual local spin chi-square
divergence, alpha the source-uniform TV error for the local marked
current law after the parity map, and e the original critical native
exit probability. Then HF9 and HF11 give

\[
 \|Q^{\rm f}_{R,\delta,w1_D}-Q_{c,w}\|_{\rm TV}
 \le e+2\alpha,
 \qquad
 1-e\le V^{\rm f}_{R,\delta}(w)/V_c(w)
       \le1+\sqrt2\,\epsilon.
\]

P331's credited compact-source screen pays e by C N/(R-N).
HF restores every fixed full Gaussian or nonnegative Schwartz source
through its actual mark-normalizer ratio and proves e = O_r(L^(-1/2))
for L = R/N tending to infinity. This is not uniform over changing
summable sources with uncontrolled tails.

The spin proof is separate. The critical free-box correlation is the
lower endpoint, and the locally increased-coupling correlation is the
upper endpoint; both the critical full and increased-coupling free-box
correlations lie between them. The credited Defect all-even raw Wick
increment theorem pays deletion, while the true likelihood pays the
upper increment. For a fixed nonnegative Schwartz envelope r and
H_N(r) = V_c(r_N)/Gamma_N^2, HF19 gives

\[
 \left|E_\nu\prod_{i=1}^{2m}Y(f_i)
        -E_c\prod_{i=1}^{2m}X(f_i)\right|
 \le H_N(r)^m\left[
 \sqrt{(4m-1)!!}\,\epsilon
 +m(2m-1)!!\,e\right].
\]

Odd total degrees vanish. The entire-transform estimate retains its
explicit exponential amplitude cost. Bounded epsilon gives tightness;
identification with a critical subsequence additionally requires both
epsilon and each fixed-envelope e to vanish. HF's simultaneous schedule
pays both. A fixed box/source ratio alone leaves a boundary error.

The transported geometric object contains the ordered marks and all
internal odd edges of the native component. It is distinct from LNR's
positive support of a sourced current plus a vacuum current. The proof
does not claim whole-space integer-current TV convergence across
different finite edge spaces.

## 3. Additional window on the zero-residue branch

Under the already adopted direction-uniform G_c(x) = o(1/|x|), let
B(R) be the sum of G_c(z)^2 for |z| at most a fixed geometric multiple
of R. Then 1 <= B(R) = o(R). HF proves the quadratic trace bound

\[
 T_R\le C B(R)/R.
\]

Thus b(R) = sqrt(R/B(R)) tends to infinity and any local strength
s_R = o(b(R)) pays every fixed spin likelihood order. The additional
full integer-current and Bernoulli correction is also paid:

\[
 \sum_e d_e^2=O(s_R^2/R)=o(1/B(R))=o(1).
\]

The free-box schedule may therefore use the tail infimum of
max{h(R),b(R)}. Neither budget is assumed to dominate the other.
At the source-variance coupling scale 1/lambda_R, with lambda_R
comparable to chi_R, this trace estimate instead leaves
R^3 B(R)/lambda_R^2. Its vanishing does not follow from zero residue;
the displayed sufficient argument has not paid that larger scale.

## 4. Review, source scopes, and earlier publication

Formation author thermal_frontier derived the manuscript after root
suggested the free-boundary bridge and the smaller zero-residue trace.
The independent reviewer magnetic_envelope_review read the complete
final v4, checked HF1--28 and its direct inputs, and required two scope
clarifications already incorporated in that version. The original
author then read and accepted the entire final review. Root read the
mathematical body, final clarifications, complete review and acceptance,
and checked the mechanical canonical correspondence. Root's formation
role is disclosed and supplies no independent review vote.

| Canonical file | Bytes / LF | Git blob |
| --- | --- | --- |
| HF | 26741 / 682 | 4b5d8b43f4bfac1e6010df8b04f6fe68e7f70ddf |
| Complete review and original-author acceptance | 33590 / 691 | 048e78c1330ba6e645680953576d643e7e9131d6 |

The review wrapper preserves the entire original review and acceptance,
their exact identities and the three status-only canonical replacements.
LHC/GLH's critical energy-collapse ancestry and P331's reflection/sliding
ancestry remain adopted at their declared scopes. The comparison with
3.3.7 TW concerns its actual finite free-box model. The already paid
3.3.8 homogeneous subcritical cooling window is credited separately.
The author/reviewer source table distinguishes full readings from
operative-passage checks; no entire upstream chain is recertified.

[Batch106](https://github.com/TheorySwampland/ising-model/commit/80e2969926265851f53d26d7af094d17e7e9d9b9)
was actually published by a nonforce update from parent
88413f83097045695d4604fdbc3aa7f959d2d713. Its verified root tree is
1e9db5392fa10afd72daaef76bb89706f843e7a6 and own tree is
e1339a5539835401686f517329e20d468a5845f5. All six new mathematical,
review, audit and report bodies were fetched completely at the actual
commit and matched prepared bytes; readback completed at
2026-10-12 09:11:53 UTC. Its full tree comparison preserved all peers,
shared entries and undeclared own files. This paragraph records that
completed prior event, not a future batch107 publication claim.

The current batch changes only the two linked research/review files,
this report and three own navigation entries. Its validation is the
complete analytic independent review and exact publication checks;
no numerical experiment could certify the required infinite-volume or
simultaneous-scale argument.

## 5. Remaining original problem

The exact source-variance thermal scale on the zero-residue branch,
an actual non-Gaussian lower floor, fixed exponent and amplitude,
uniqueness of the full critical law through all real scales, and the
required complete OS/Mobius hierarchy remain open. The already paid
implication from the correct full law to the required Schwartz moments
is retained. HF improves a finite-model comparison without changing
those original quantifiers. The geometric research continues on the
actual sourced currents and complete deletion loss.
