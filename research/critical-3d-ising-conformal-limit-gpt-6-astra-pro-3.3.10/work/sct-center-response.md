# Recentring the actual SCT shell: odd center moments and the remaining even fusion channel

Ising 3.3.10, batch 10, 2026-10-09 UTC.  
Author: /root/sct_center. Read baseline:
a5e4a5118f81f0ed28e674a1a84bed1549aa22c9.  
Status: SR1-SR34 and the complete manuscript passed
[nonauthor review](review-sct-center-response.md).
The author read the complete 313-line review and its independent
reconstructions. No mathematical correction was requested or made;
only status and review-provenance text changed after the reviewed
draft 1824cf3f0f527957111234efb302911d5e580bed.
No signed SCT vanishing or common Ward amplitude is claimed.

The two-spin midpoint cancellation SC30 has a useful quantitative
extension. At the **actual** midpoint of each external spin pair,
the common-center SCT coefficient is replaced exactly by its even
part. Because the SCT strain is odd, this even part contains only
odd powers of the displacement of the pair midpoint. The leading
coefficient has size O(1), rather than the SCT shell's O(R);
the next term has size O(R^-2), rather than O(R^-1).

Integer translation invariance then factors every retained odd
Taylor term into an explicit source-pair center moment and a response
kernel depending only on the external relative lattice displacement.
The pair-dependent midpoint has not been silently replaced by one
common center. Its dependence has been summed exactly.

There is also a new unconditional original-state comparison:
for a bounded displacement d, the corrected-minus-continuous
**recentered** shell has L2 norm at most
C |p| |d| sqrt(a) R^-1/2. This pays the stencil interface for each
such actual profile. It does not, by absolute summation over source
pairs, prove a corresponding normalized two-field estimate.

The remaining first center-derivative response includes both a cutoff
similarity field and an additional annular vector field. The latter
has an explicitly nonzero strain and cannot be deleted because the
interior derivative of the SCT generator is a similarity.

## 1. Original tensor, actual centers, and the two response kernels

Throughout, mu is exactly the critical free NN Ising state specified
in the problem, beta = beta_c, b_a is real and nonzero, and

\[
\Phi_a(f)=b_a\sum_{y\in\mathbb Z^3}\sigma_y f(ay).
\tag{SR1}
\]

No normalization premise is needed for the finite-mesh identities.
When an asymptotic statement invokes the existing M0 hypothesis, its
mesh set and sufficiently-small-mesh restriction remain those of
SC2 and SC31. In particular, no new mesh is interpolated.

Write s_ii = 0 and s_ij = (e_i+e_j)/2 for i < j. The actual component
grids are Gamma_ij^a = a(Z^3+s_ij). On them retain

\[
\begin{split}
Q^0_{ii}(ax)&=\frac\beta2
 (1-\sigma_{x-e_i}\sigma_{x+e_i}),\\
Q^0_{ij}(a(x+s_{ij}))&=\frac\beta2
 (\sigma_{x+e_i}\sigma_{x+e_j}
  -\sigma_x\sigma_{x+e_i+e_j}).
\end{split}
\tag{SR2}
\]

The notation in SR2 gives physical arguments to the existing
observables; it does not change their spin endpoints.
Set

\[
\widetilde Q_{ii}(ax)
 =Q^0_{ii}(ax)-\frac13\sum_kQ^0_{kk}(ax),
\qquad
\widetilde Q_{ij}=Q^0_{ij}\quad(i<j).
\tag{SR3}
\]

For every smooth pointwise-tracefree symmetric profile H, its actual
raw contraction is

\[
T_a^0(H)=\sum_{i\le j}\nu_{ij}
 \sum_{u\in\Gamma_{ij}^a}H_{ij}(u)\widetilde Q_{ij}(u),
\qquad
\nu_{ii}=1,\quad \nu_{ij}=2\ (i<j).
\tag{SR4}
\]

This equals the original Q0 contraction. No a^3 is inserted. The
diagonal subtraction occurs at one common vertex; an off-diagonal
observable remains at its plaquette center. Cubic symmetry gives
mu[tilde Q_ij] = 0 for every component.

Fix r in Z^3 and put m_r = ar/2. We use two original-state kernels.
The full two-spin response kernel is

\[
B^{\rm M}_{ij,a}(u;r)
 =\mu[\widetilde Q_{ij}(u)\sigma_0\sigma_r].
\tag{SR5}
\]

The connected angular kernel B^C is the unsmeared version of WM16:

\[
\begin{split}
B^{\rm C}_{ii,a}(ax;r)
 &=-\frac\beta2\left[
 u_4(x-e_i,x+e_i,0,r)
 -\frac13\sum_k u_4(x-e_k,x+e_k,0,r)\right],\\
B^{\rm C}_{ij,a}(a(x+s_{ij});r)
 &=\frac\beta2\left[
 u_4(x+e_i,x+e_j,0,r)
 -u_4(x,x+e_i+e_j,0,r)\right].
\end{split}
\tag{SR6}
\]

Here u4 is the ordinary four-variable cumulant of the original spins,
including repeated labels. The difference B^W = B^M - B^C is exactly
the corresponding two-cross-pair Wick contribution. Vacuum terms
are absent because of SR3. Superscript X below may be M, C, or W.
No claim is made that any of these kernels has a continuum limit.

For a compact smooth tracefree profile H in a relative physical
coordinate w, define

\[
\mathscr L^{\rm X}_{a,r}(H)
 =\sum_{i\le j}\nu_{ij}
  \sum_{u\in\Gamma_{ij}^a}
 H_{ij}(u-m_r)B^{\rm X}_{ij,a}(u;r).
\tag{SR7}
\]

The relative coefficient grids are Gamma_ij^a - m_r. Thus the
half-lattice coset of the pair midpoint is retained in this
definition; it is not replaced by the vertex grid.

## 2. Exact evenness at the pair midpoint and recentering

The lattice automorphism x -> r-x preserves the NN graph and mu.
It exchanges the two external spins. As in the explicit SC30
endpoint check, it maps the diagonal unordered spin pair at x to
the same component at r-x. For a plaquette it uses the new anchor
r-x-e_i-e_j, so its physical center is ar-u and its component sign
is unchanged. The same transformation commutes with the cumulant
partition formula. Hence, separately for all three kernels,

\[
B^{\rm X}_{ij,a}(ar-u;r)
  =B^{\rm X}_{ij,a}(u;r),\qquad
\mathscr L^{\rm X}_{a,r}(H)
  =\mathscr L^{\rm X}_{a,r}\left(
       \frac{H(\,\cdot\,)+H(-\,\cdot\,)}2\right).
\tag{SR8}
\]

Every grid Gamma_ij^a is preserved by u -> ar-u:
the corresponding integer anchor is r-x-2s_ij. This verifies
SR8 for every external r, including its different parity classes.
No retained-sublattice symmetry is being used.

Fix p in R^3. Let F_R denote either the continuous or the corrected SCT profile
at zero, as fixed in SH6-SH10:

\[
\begin{gathered}
K_p(w)=2(p\cdot w)w-|w|^2p,\qquad
v_R(w)=\chi(|w|/R)K_p(w),\\
F_R^0=\mathcal C(v_R),\qquad F_R^a=\mathcal E^a(v_R),\\
u_i=v_i-\frac{a^2}{24}\partial_i^2v_i,\quad
D_{a,i}h(w)=\frac{h(w+ae_i/2)-h(w-ae_i/2)}a,\\
\mathcal E^a(v)_{ij}
 =\frac{D_{a,i}u_j+D_{a,j}u_i}{2}
  -\frac{\delta_{ij}}3\sum_kD_{a,k}u_k.
\end{gathered}
\tag{SR9}
\]

The superscript 0 here indicates the continuous profile, not a
different physical tensor. Both profiles are smooth and odd in w,
and both have trace zero pointwise. The corrected SCT has its
constant -a^2 p/12 in the interior before the difference is taken;
the difference kills that constant and the traceless strain is
exactly zero in the inner ball.

For a common physical shell center c, which may be any real vector,
and external spins at y and y+r, set

\[
d_{a,y,r,c}=a(y+r/2)-c,\qquad
(\mathcal P_dF)(w)=\frac{F(w+d)-F(w-d)}2.
\tag{SR10}
\]

Integer translation by y in the original state, followed by SR8,
gives the exact identity

\[
\boxed{\quad
\left\langle T_a^0(F_R(\,\cdot-c)),\,
                    \sigma_y\sigma_{y+r}\right\rangle_{\rm X}
 =\mathscr L^{\rm X}_{a,r}(\mathcal P_{d_{a,y,r,c}}F_R).
\quad}
\tag{SR11}
\]

For X = M, the left side is its literal expectation. For X = C or
W it means the respective unsmeared connected or Wick contraction
of SR5-SR6 translated by y. To check the sign, after translating
the spins by -y, a coefficient is
F_R(u+ay-c) = F_R((u-m_r)+d). Its even part in u-m_r is
[F_R(w+d)+F_R(-w+d)]/2, which is exactly SR10 because F_R is odd.

The common center c itself need not be a lattice inversion center.
Only m_r and the original pair midpoint a(y+r/2) enter an inversion,
and their doubled coordinates divided by a are always integers.
Recentring changes coefficients in one and the same state. It
introduces neither a translated Gibbs law nor a spin at a nonlattice
point.

## 3. Only odd center derivatives remain, with a sharper radius budget

Assume R >= 1, 0 < a <= R/100, and |d| <= r0 <= R/4.
The already established SH10 profile estimates, including every
fixed derivative, give

\[
\|\partial^\gamma F_R\|_\infty
 \le C_\gamma |p|R^{1-|\gamma|},
\qquad
\operatorname{supp}F_R
 \subset\{R-a/2\le |w|\le2R+a/2\}.
\tag{SR12}
\]

The a/2 enlargement can be omitted for F_R^0.
Taylor's formula in the single real parameter multiplying d yields,
for every integer N >= 1,

\[
\mathcal P_dF_R
 =\sum_{k=0}^{N-1}
   \frac{(d\cdot\nabla)^{2k+1}}{(2k+1)!}F_R
   +\mathcal R_{N,d}F_R,
\tag{SR13}
\]

where the exact remainder is

\[
\mathcal R_{N,d}F_R(w)
 =\frac1{2(2N)!}\int_0^1(1-t)^{2N}
 \left[(d\cdot\nabla)^{2N+1}F_R(w+td)
      +(d\cdot\nabla)^{2N+1}F_R(w-td)\right]dt.
\tag{SR14}
\]

For example, the first remainder is cubic in d, with derivative
order three and the correct bound 1/3! times the supremum of that
directional derivative. No second center derivative remains.
Every term in SR13, including the remainder, is an even tracefree
profile. This cancellation uses the external pair inversion,
rather than regularity of the microscopic relative stress pair.

Differentiating SR14 and using SR12 proves

\[
\begin{split}
\|\partial^\gamma\mathcal P_dF_R\|_\infty
 &\le C_\gamma |p|\,|d|R^{-|\gamma|},\\
\|\partial^\gamma\mathcal R_{N,d}F_R\|_\infty
 &\le C_{\gamma,N}|p|\,|d|^{2N+1}R^{-2N-|\gamma|}.
\end{split}
\tag{SR15}
\]

For the first line one may directly use
P_dF = (1/2) int_{-1}^1 (d dot grad)F(w+td) dt.
Their supports lie in
R-|d|-a/2 <= |w| <= 2R+|d|+a/2, and hence in R/2 <= |w| <= 3R.
At any of the actual translated component grids there are
O(a^-3 R^3) sites in this enlarged region, uniformly in the grid
translation. Consequently,

\[
\begin{split}
\|\mathcal P_dF_R\|_{1,a}
 &\le C|p|\,|d|a^{-3}R^3,\\
\|\mathcal R_{N,d}F_R\|_{1,a}
 &\le C_N|p|\,|d|^{2N+1}a^{-3}R^{3-2N}.
\end{split}
\tag{SR16}
\]

The norm includes the same off-diagonal factor two as SR4.
These are coefficient estimates. The first improves the original
O(|p| a^-3 R^4) shell count by |d|/R. For N = 1 the remainder has
R^1 in its coefficient count. It has not been asserted that a
coefficient count provides a mesh-uniform fusion response.

## 4. An unconditional actual-state comparison of the recentered profiles

There is a useful estimate for the physical random variables
associated with this recentering. The existing, reviewed ordinary
traceless variance theorem D11 states, for every finite array on
the actual grids with diagonal trace zero at each vertex,

\[
\|T_a^0(H)\|_{L^2(\mu)}
 \le C\left(\sum_{i\le j}\nu_{ij}
       \sum_{u\in\Gamma_{ij}^a}|H_{ij}(u)|^2\right)^{1/2}.
\tag{SR17}
\]

This is an original-mu bound, uniform over all finite signed arrays;
it is not a scalar-trace bound. Only this already established
theorem is used in the present section.

For delta F_R = F_R^a - F_R^0, SH10 gives
||partial^gamma delta F_R||_infty <=
C_gamma |p| a^2 R^-1-|gamma|.
The same odd Taylor argument therefore gives, for any real center m,

\[
\boxed{\quad
\left\|T_a^0\!\left(
 (\mathcal P_dF_R^a-\mathcal P_dF_R^0)(\,\cdot-m)\right)\right\|_2
 \le C|p|\,|d|\sqrt a\,R^{-1/2}.
\quad}
\tag{SR18}
\]

For every N >= 1, it also gives

\[
\boxed{\quad
\left\|T_a^0\!\left(
 (\mathcal R_{N,d}F_R^a-\mathcal R_{N,d}F_R^0)
 (\,\cdot-m)\right)\right\|_2
 \le C_N|p|\,|d|^{2N+1}\sqrt a\,R^{-2N-1/2}.
\quad}
\tag{SR19}
\]

Indeed the first coefficient difference has size
O(|p| |d| a^2 R^-2), while the second has size
O(|p| |d|^(2N+1) a^2 R^(-2N-2)). Multiply each by the square root
of the O(a^-3 R^3) support count and use SR17. All diagonal traces
are exactly zero before applying SR17. The estimates are uniform
in the shift m; no movement of a plaquette observable is involved.

At the same centers,

\[
\|T_a^0((\mathcal P_dF_R)(\,\cdot-m))\|_2
 \le C|p|\,|d|a^{-3/2}R^{3/2}.
\tag{SR20}
\]

The first-center-derivative correction similarly costs
C |p| |d| sqrt(a) R^-1/2, and its odd derivative of order 2k+1
costs C_k |p| |d|^(2k+1) sqrt(a) R^(-2k-1/2).
These follow from the same displayed derivative estimates.

SR18-SR19 may be paired with **any** original-spin record H_a whose
absolute value is at most one. No M0 assumption is used. In
particular they apply to a single external spin pair. They are
estimates of physical random variables, so they do not separately
assert a bound for the connected kernel SR6.

There is a genuine limitation on their direct use after smearing.
The triangle inequality over O(a^-6) external pairs introduces
|b_a|^2 a^-6 = c^2 a^-2Delta at the target power. Thus the
sqrt(a) comparison in SR18 does not by itself give a vanishing
normalized two-field sum. The already proved **common-profile**
comparison SH12, paired with the M0-controlled fourth field moment,
still pays the full two-field corrected-to-continuous replacement
at every fixed R. SR18 is the sharper individual recentered-profile
interface; the two uses must not be interchanged.

## 5. Exact factorization into source-pair center moments

Let f and g be compact smooth sources with both supports in B(c,r0),
and define their actual discrete center moments, for a multi-index
alpha, by

\[
M_{\alpha,a}^{f,g,c}(r)
 =b_a^2\sum_{y\in\mathbb Z^3}
       [a(y+r/2)-c]^\alpha f(ay)g(a(y+r)).
\tag{SR21}
\]

These quantities are explicit source data. They contain no unknown
correlation and depend on neither R nor the shell profile.
For odd |alpha| define the centered response kernel

\[
H_{\alpha,a,R}^{\rm X}(r)
 =\mathscr L^{\rm X}_{a,r}(\partial^\alpha F_R).
\tag{SR22}
\]

It depends only on the external relative displacement r, including
its actual midpoint coset. In particular it has no residual
dependence on the absolute external y. Also
H_alpha(-r) = H_alpha(r): exchanging the two spin labels and
translating by r returns precisely the centered kernel in SR22.
The coefficient partial^alpha F_R is even because |alpha| is odd.

Write A^M_{a,R,c}(f,g) for
mu[T_a^0(F_R(. - c)) Phi_a(f) Phi_a(g)], and write A^C for the
corresponding WM16 fused pairing and A^W = A^M - A^C.
Summing SR11 and then SR13 gives the exact finite-mesh formula

\[
\boxed{\quad
A^{\rm X}_{a,R,c}(f,g)
 =\sum_{\substack{1\le|\alpha|\le2N-1\\|\alpha|\ {\rm odd}}}
       \frac1{\alpha!}\sum_{r\in\mathbb Z^3}
          M_{\alpha,a}^{f,g,c}(r)
          H_{\alpha,a,R}^{\rm X}(r)
       +E_{N,a,R,c}^{\rm X}(f,g).
\quad}
\tag{SR23}
\]

Its remainder is explicitly

\[
E_{N,a,R,c}^{\rm X}
 =b_a^2\sum_{y,r}f(ay)g(a(y+r))
 \mathscr L^{\rm X}_{a,r}
       (\mathcal R_{N,d_{a,y,r,c}}F_R).
\tag{SR24}
\]

The factor 1/alpha! follows by expanding
(d dot grad)^j/j!, not by a choice of unordered external pairs.
The original sum over all ordered y,r is retained. Hence the
formula allows f = g, repeated external sites, arbitrary real
signs, and the original factor two on off-diagonal components.

For N = 1 the full explicit term is

\[
D^{\rm X}_{a,R,c}(f,g)
 =\sum_{j=1}^3\sum_r
 M_{e_j,a}^{f,g,c}(r)H_{e_j,a,R}^{\rm X}(r).
\tag{SR25}
\]

This is one family of even shell kernels in the relative source
coordinate r, paired with known center moments. It is not a new
unknown for each absolute source midpoint.

As a consistency check, if reflection in c swaps the two sampled
sources, with a legal half-lattice center c, every odd moment in
SR21 is zero after the appropriate y change of variables, and the
full response is zero by SR11. The general formula does not assume
that symmetry or permit choosing a different common c for each r.

At any fixed mesh SR21-SR24 also make sense for Schwartz f and g:
the source sums, including every fixed polynomial center weight,
converge absolutely. Each kernel has a crude finite bound given by
bounded spins and the compact coefficient count, uniform over its
center translation. The compact support assumption is needed for
the uniform radius-localized estimates below, rather than for the
finite-mesh algebra.

## 6. A precise even-shell criterion and the order of limits

This section isolates a new **unproved sufficient estimate** for
the actual fusion channel. It is stated explicitly rather than
being inferred from M0 or the coefficient gains in SR16.

Fix a nonnegative integer ell. For each r let

\[
\begin{split}
\mathcal B_{a,R,r}^{\rm X}(\ell)
 :=\sup_H|\mathscr L^{\rm X}_{a,r}(H)|,\qquad
& H(-w)=H(w),\quad \operatorname{tr}H(w)=0,\\
& \operatorname{supp}H\subset\{R/2\le|w|\le3R\},\\
& \max_{|\gamma|\le\ell}
          R^{|\gamma|}\|\partial^\gamma H\|_\infty\le1 .
\end{split}
\tag{SR26}
\]

The supremum is over smooth real symmetric profiles. It is finite
at each mesh by the finite site count. Absolute values can also be
used to handle complex sources; no complex test norm is needed
for the real profile in SR23. This norm keeps the signed angular
tensor contraction inside each response, while restricting the
profile to the **even** shell sector.

Define the nonnegative, source-weighted norm

\[
V_{a,R}^{\rm X}(f,g;\ell)
 =|b_a|^2\sum_{y,r}|f(ay)g(a(y+r))|\,
                      \mathcal B_{a,R,r}^{\rm X}(\ell).
\tag{SR27}
\]

Its sum uses the actual source pairs, not a hypothetical continuum
kernel. It is a sufficient control and can lose cancellations
between distinct external pairs. In particular no necessity claim
is made for boundedness of V.

All profiles in SR24 are even and lie in the annulus of SR26.
Using the complete rescaled derivative estimates in SR15 gives

\[
\begin{split}
|A^{\rm X}_{a,R,c}(f,g)|
 &\le C_\ell |p|r_0 V_{a,R}^{\rm X}(f,g;\ell),\\
|E_{N,a,R,c}^{\rm X}(f,g)|
 &\le C_{\ell,N}|p|r_0^{2N+1}R^{-2N}
                     V_{a,R}^{\rm X}(f,g;\ell).
\end{split}
\tag{SR28}
\]

These follow by dividing each nonzero profile by the right-hand
amplitude in SR15. The derivative bounds for every fixed ell
were retained precisely so this normalization is valid. There is
no hidden estimate of a microscopic relative stress derivative.

Let A be any mesh set accumulating at zero. Suppose, as an
additional actual-kernel premise, that for the fixed compact
source pair

\[
\limsup_{\substack{a\downarrow0\\a\in\mathcal A}}
 V_{a,R}^{\rm C}(f,g;\ell)\le C_{f,g}R^\kappa
\quad\hbox{for all sufficiently large }R .
\tag{SR29}
\]

For every integer N with 2N > kappa, SR28 proves

\[
\lim_{R\to\infty}\limsup_{\substack{a\downarrow0\\a\in\mathcal A}}
 |E_{N,a,R,c}^{\rm C}(f,g)|=0.
\tag{SR30}
\]

Thus the original two-external-leg fused SCT condition is
equivalent to the finite sum of the odd center-derivative terms
in SR23, under precisely SR29 and 2N > kappa. In particular,
if kappa < 2, it is equivalent to

\[
\boxed{\quad
\lim_{R\to\infty}\limsup_{\substack{a\downarrow0\\a\in\mathcal A}}
\left|\sum_{j,r}
 M_{e_j,a}^{f,g,c}(r)H_{e_j,a,R}^{\rm C}(r)\right|=0.
\quad}
\tag{SR31}
\]

Neither inner limits nor convergence of individual r terms are
required. The proof is the exact subtraction SR23 followed by
SR28 at each fixed R. A norm decaying to zero in SR27 is the
stronger direct sufficient condition in the first line of SR28.

When M0 and a^5/b_a^2 -> 0 are additionally available, SC20-SC27
already give A^M - A^C -> 0 at each fixed R. Hence SR30-SR31 may
then be used for the full physical two-field SCT condition.
They do not alter its natural order: mesh first, radius second.

The new norm SR29 has **not** been obtained from M0. The actual
variance estimate SR20 diverges as a^-3/2 at fixed R. Even a
proposed pointwise angular fusion budget of order a^(2Delta)
would leave a^(2Delta-3) after a raw volume sum, and the extra
factor 1/R in SR16 would not cure that fixed-R mesh divergence.
The recentering gain is a radius gain; it is not the missing
microscopic fusion normalization.

For general Schwartz sources, the identities in Section 5 remain
valid, but SR29 for compact sources alone does not justify
truncating the sources uniformly in the outer shell problem.
A separate uniform response bound in weighted Schwartz seminorms,
or an explicit estimate of the source tail crossing the shell,
is needed. A fixed-mesh absolute tail estimate with a negative
power of a cannot be used after the inner limsup.

## 7. The leading center derivative contains an essential annular term

Both C and E^a are translation-invariant linear operators on the
smooth vector profile and therefore commute with ordinary physical
derivatives exactly. Write chi_R(w) = chi(|w|/R) and

\[
\begin{split}
L_{p,d}(w)&=(d\cdot\nabla)K_p(w)\\
 &=2(p\cdot d)w+2(p\cdot w)d-2(d\cdot w)p,\\
W_{R,p,d}(w)&=((d\cdot\nabla)\chi_R(w))K_p(w).
\end{split}
\tag{SR32}
\]

The first field is the sum of a dilation and a rotation:
its rotation matrix is 2(d p^T - p d^T). It has zero conformal
strain in both the continuous and the corrected affine stencil.
The second field is supported in the actual annulus and obeys
||partial^gamma W||_infty <=
C_gamma |p| |d| R^(1-|gamma|).
For either superscript epsilon = 0 or a one has the exact formula

\[
\boxed{\quad
(d\cdot\nabla)F_R^\epsilon
 =\mathcal E^\epsilon(\chi_R L_{p,d})
  +\mathcal E^\epsilon(W_{R,p,d}),\qquad
\mathcal E^0=\mathcal C .
\quad}
\tag{SR33}
\]

Each term is a tracefree annular coefficient profile of size
O(|p| |d|). The first is a cutoff similarity response. The second
records the displacement of the cutoff itself. No scalar
approximation to the discrete trace was inserted.

The second term is not an identically vanishing strain. For a
concrete check take p = d = e1 and w = r e2 with r/R in (1,2).
At that point W is zero but
partial_1 W_1 = -r chi'(r/R)/R, while the other diagonal
derivatives are zero. Therefore

\[
\mathcal C(W_{R,e_1,e_1})_{11}(r e_2)
 =-\frac{2r}{3R}\chi'(r/R).
\tag{SR34}
\]

Every nonconstant cutoff has a point s in (1,2) with chi'(s)
nonzero. At w = sR e2 this coefficient is nonzero. The corrected
coefficient differs there by O(a^2/R^2); at the nearest actual
vertex on any shifted grid its additional sampling error is
O(a/R). Thus the annular piece has an actual nonzero sampled
diagonal coefficient for all sufficiently small a/R. This is a
coefficient-level witness, not a claimed nonzero Ising expectation.

Consequently the facts that the interior derivative of K_p is a
similarity and that its uncut strain is zero do not pay SR31.
One would need actual signed responses for the cutoff similarity
piece **and** the annular W piece in SR33. If a canonical compact
Ward theorem were supplied, a vector field supported away from
the external probes would have no source contact, but that Ward
theorem is precisely additional input. It has not been assumed
to turn SR33 into a vanishing response.

## 8. Higher external degrees and the remaining research target

The exact pair symmetry used in SR8 belongs to a response with
two external spins. In the SC19 fixed-degree partition it applies
to each |K| = 2 fused term after its two source sums are retained;
the other external fields keep the true scalar moment multiplying
that term. Under M0 these remaining fixed moments are bounded.

For |K| >= 4, a generic external configuration is not fixed by
inversion about any pair midpoint. Translation still moves the
whole configuration, but it cannot turn its response into an
even function of the stress center. Thus SR13's cancellation of
every even center order is not available for the full six-variable
or higher fused kernel. The generic four-field SCT problem still
contains the |K| = 4 term in SC23. It has not been replaced by a
sum of two-leg kernels.

The explicit next two-leg estimates are now:

1. obtain a mesh-uniform, polynomial-in-R bound such as SR29 for
   the even original angular fusion sector;
2. pay the signed first center kernel SR31, retaining both actual
   pieces of SR33, or retain finitely more odd derivatives if the
   established polynomial growth requires them;
3. separately control the higher connected external blocks and,
   for the original full test class, the Schwartz source tails.

The recentering mechanism does not supply a common finite nonzero
Z_T, the fixed pure power, a full real-mesh limit, normalized S2,
non-Gaussianity for a fixed Schwartz test, or the complete scalar
OS and Möbius conclusions. In particular, nonzero microscopic
connected fusion is still distinct from the required fixed-test
non-Gaussian criterion.

## 9. Source, failure, and collaboration record

The author read AGENTS.md, the owned ENTRY.md, input/problem.md,
and input/README.md completely. AGENTS2.md was not opened.
The actual reading baseline is recorded at the top.

| Source | Read scope and mathematical use |
|---|---|
| shell-cancellation-response.md | Read completely, SC1-SC31 and all prose. Exact physical tensor, fixed-degree partition, already paid Wick blocks, actual inversion, and the fixed-R/outer-R interface. |
| ward-matching-response.md | Read completely, WM1-WM31 and all prose. Definition of the original connected angular matrix, distinction from fixed-Schwartz non-Gaussianity, and the already paid two-leg Wick response. |
| conformal-shell-phase.md | Read Sections 1-2 completely, SH1-SH13. Exact correction, trace, support and every fixed profile derivative, and the prior common-profile comparison. The later six-cap proof was not adopted anew. |
| diagonal-shear-variance.md | Read Sections 4-5 completely, D8-D12. The actual arbitrary-array ordinary traceless variance theorem D11 is the input to SR17-SR20. |
| review-diagonal-shear-variance.md | Read completely. Verified the stated original-model and signed-array scope and the already audited reflection/line-estimate source chain; no new spectral theorem is asserted here. |
| open-estimate.md | Read the complete current Section 15. Used to preserve the exact open obligations and avoid repeating already paid Gaussian, phase, and cross-block interfaces. |

No new external critical estimate or continuum stress theorem is
imported. All new identities and radius estimates are derived above.
The existing D11 source chain is retained rather than represented
as a new proof of its primary-source Ising estimate.

Failure record:

* A one-sided translation estimate would retain an O(d^2/R)
  correction. Pair inversion gives the sharper odd expansion, but
  still does not supply its unknown response amplitudes.
* Recentring every pair and declaring it zero would lose exactly
  the center moments and kernels in SR23. They are kept explicitly.
* The ordinary raw variance and a coefficient 1/R gain do not
  repair a negative power of a in the required mesh-first order.
* The individual-profile comparison SR18 cannot be absolutely
  summed over normalized source pairs without paying their count.
* The affine interior of the first derivative does not justify
  dropping the annular cutoff-shift field; SR34 checks the obstruction.
* No generic four-external-leg inversion was assumed, and no
  compact-source estimate was silently extended to Schwartz tails.

The branch sent the symmetric center-difference route to root
before receiving root's suggestion to examine the similarity
decomposition. Root then suggested keeping coefficient gains
separate from actual fusion control and checking both the affine
piece and the moving cutoff. The exact source-center factorization,
the original-state comparison SR18-SR19 and the explicit annular
coefficient witness were subsequently derived here and reported.
This coordination is disclosed so a later review is not described
as blind.

No numerical experiment or old checker was run. No other unit,
navigation file, repository rule, or concurrent manuscript was
modified. The authored research files are this manuscript and its
designated message handoff. Root subsequently assigned the separate
nonauthor CF review. The completed SR review by /root/fusion_current
is recorded above; its entire text was read back by the author.
Publication remains with root.
