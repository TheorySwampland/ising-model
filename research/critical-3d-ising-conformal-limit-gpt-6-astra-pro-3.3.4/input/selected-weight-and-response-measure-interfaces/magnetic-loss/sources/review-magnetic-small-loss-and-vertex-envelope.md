# Independent review of the further magnetic-row deductions

Date: 2026-10-12 UTC. Unit: **Ising 3.3.2**. Reviewer:
`even_source_review`. Formation author of D1–D8:
`magnetic_envelope_review`. The reviewer did not form D, M, LNR, EFNR,
ZCC, or the Defect fourth-order comparison.

**Conclusion.** The complete canonical D manuscript and all its displayed
formulas D1–D8 are accepted at the stated scope. No mathematical correction
was required. The small-loss disjunction concerns the original finite
measure, and the cosh integral retains the same complete current component
and its actual cardinality. All passages are first at fixed strictly
subcritical parameters. The remaining scale-dependent row in D8 has no
proved small upper bound. The fixed-parameter inverse-amplitude decay is
not a non-Gaussianity theorem or a solution of the original scaling-limit
problem.

## 1. Exact target and source reading

The accepted [canonical target](magnetic-small-loss-and-vertex-envelope.md)
has **7459 bytes, 123 LF**, SHA256
`7ed6de584db92d1a31a74331801acd1ded4b270056800d95fd6cacada095f1a9`,
Git blob `a7ce6bd19d29859b790f7ce2e1350d34bf918acb`.
After its preparation by root, the reviewer read its complete text and
the complete byte-derived diff from the frozen draft. Only the opening
publication/review paragraph and the relative M1 link changed. Every
formula D1–D8 and every paragraph of its mathematical proof are unchanged.

The initially fully read frozen draft is
`intake/magnetic_envelope_review/further-magnetic-row-deductions.md`:
**7388 bytes, 120 LF**, SHA256
`031d127f837ebf2ae9a1fd3e7bb2cb550b62f76d65a231aec0b35252af481660`,
Git blob `5d4473733e52fd4770d55311da6da501eb699479`.
The byte identities were independently calculated with `uv run`.

The reviewer also read the following sources:

* Complete M1–M21 in
  `intake/lnr_route/monotone-magnetic-loss-envelope.md`, 12994 bytes,
  382 LF, SHA256
  `ad044c4009e10ccea3186f17190bd0c89903b0cd1fa5f327d7d4138e7d22f2c6`,
  Git blob `3b153b32d1ea42c0cfc5caf912ac801714f447cd`.
  D directly uses M1–M16; the optional Lee–Yang refinement M17–M21 is not
  needed for D1–D8.
* Complete own LNR, `work/log-normalizer-inverse-deletion-loss.md`.
  The local materialization is 12660 bytes and includes one additional
  terminal LF; removing only that LF yields the credited Git blob
  `cb700ef91476b08e23c8a2c00dae50aa509c39f6`.
* Complete own EFNR,
  `work/exterior-field-normalizer-loss-and-subcritical-response.md`.
  The 25010-byte local materialization likewise has one additional terminal
  LF; removing it yields Git blob
  `33db3c7b16e49cdc48149081f70bf2f6e1fd7d93`.
* Complete materialized Defect `work/signed-energy-product.md`, including
  its finite-group positivity proof and fourth-order comparison (16).
  Removing its single materialization LF yields Git blob
  `4b31d0e121b4678328a042b8ca4518afc62bb4b0`.
  Only the stated fourth-order consequence is used here.
* A fresh read of lines 1–170 of the published [ZCC manuscript](https://github.com/TheorySwampland/ising-model/blob/34a52b18a51842d9b1ecde276df4c6f42626d4ab/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/zero-field-complete-component-response.md),
  returned Git blob `8eb785064936b2f29383ca6025a00cf3a0e805c0`.
  This includes ZCC1–ZCC12 with their proofs and ZCC13's displayed local
  construction. The directly needed positive activity factor ZCC3 and
  complete-component identity ZCC7 were checked in full context. No whole
  ZCC reading or new review of all its ancestors is claimed.

This review verifies D's new deductions and their exact use of the
displayed predecessor statements. It does not add an independent review
vote to the full upstream proof graph. Source identities and normalizers
are mathematical inputs; a predecessor's status label is not an input.
No peer or canonical source file was modified. No numerical search or
mathematical test program was used for acceptance.

## 2. The original measure and admissible parameters

The finite measure is exactly

\[
 \nu_R^s(F)=\lambda_R^{-1}\sum_yG_{\beta_R}(0,y)
 E_{\beta_R}^{\varnothing,\{0\}\triangle\{y\}}F(C_0^{12}),
 \qquad \nu_R^s(1)=D_R(s).
\]

The current pair, its source normalizers, its complete positive-support
root component, the repeated root when `y=0`, and all positive even counts
are unchanged. The loss is the full induced-hole variance loss divided by
the original critical `C_R`. LNR7 gives

\[
 C_R^{-1}\le r\le1,\qquad
 D\le\mathcal J=\nu(r^{-1/2})\le\sqrt{C_R}D<\infty.
\]

These inequalities apply at each actual `s>0`, real `R>=1`,
`0<beta_R<beta_c`. Finiteness of `D` uses the fixed-subcritical
susceptibility. Nothing here supplies a bound uniform as `R` grows.
The critical `delta` and actual subcritical `epsilon` have their original
common normalization `2 C_R^2`. M15's raw fourth-order comparison gives
`epsilon <= delta`; monotonicity of separately standardized deficits is
not used.

The asserted strict positivity of the actual `epsilon` is valid. At zero
couplings the independent-spin fourth deficit of the same finite source
is `2 sum_x w_x^4`. The Defect fourth-order comparison, summed with
nonnegative weights, gives that lower bound at `beta_R`. Fixed-scale
summable-source convergence passes it to the infinite Gaussian source.
Thus the bound is strictly positive at every fixed parameter triple.

## 3. Small-loss disjunction and its precise scale meaning

For `0<delta<=1/4`, the chosen finite amplitude
`u=delta^(-1/2)` is at least two. The lower response LNR12 gives

\[
 q_R(s,u)\ge a_s=(s+4/3)^{-1}.
\]

Since M8 also gives `q<=D`, one has `D>=a_s`. Consequently the logarithm
`log(4D/a_s)` in D1 is positive and the displayed `eta` is well defined.
This argument uses a finite amplitude at each scale, even along a family
where the amplitudes diverge.

M16 is

\[
 a_s\le c_{\rm G}\sqrt\delta\,\mathcal J+\mathcal T,
 \qquad c_{\rm G}=\sqrt{\pi/2}.
\]

If the first alternative in D2 fails, the first right-hand term is
strictly less than `a_s/4`, so `T>3a_s/4`. Splitting the same finite measure
at `r<eta` gives

\[
 \mathcal T\le\nu(r<\eta)+D e^{-3\eta^2/(2\epsilon)}
 =\nu(r<\eta)+a_s/4.
\]

It follows that `nu(r<eta)>a_s/2`. The strict sign in the second alternative
is correct. If the first inequality holds with equality, the first
alternative already applies. The splitting inequality remains valid when
`eta>1`; in that case the manuscript correctly declines to interpret it
as information on a small-loss sector.

On a fixed-`s` family with `delta -> 0` and
`sqrt(delta) J -> 0`, one has `D <= J = o(delta^(-1/2))`. Eventually,

\[
 \log(4D/a_s)\le\tfrac12\log(1/\delta)+O_s(1).
\]

Combining this with `epsilon <= delta` proves D3. The first alternative
in D2 then fails eventually, and at least `a_s/2` units of the original
finite measure lie below a loss threshold tending to zero. Dividing by
`D` gives only `a_s/(2D)` for the normalized probability row. Since `D`
may grow, no positive limiting probability was proved. The quantifier is
conditional on the specified fixed-`s` family; neither existence of such
a family nor unconditional decay of the critical deficit is asserted.

## 4. The vertex cosh bound retains the actual full ratio

To prove D4, first isolate the vertices of a deterministic `C` while
leaving the induced graph on `H\C` unchanged. Its normalized Laplace
transform is exactly

\[
 L_{H\setminus C}(b_{H\setminus C})
       \prod_{x\in C}\cosh b_x.
\]

Restore the missing nonnegative couplings and compare coordinate
magnetizations at the common nonnegative field `t b`, `0<=t<=1`, using
GKS. Integrating their nonnegative difference against `b` proves D4.
Both log Laplace transforms start at zero, so their different zero-field
partition functions have already been divided out. There is no missing
zero-field partition prefactor.

Equivalently, the exact ZCC3 expansion has the cosh factors and a
nonnegative activity polynomial. GKS domain comparison and its additional
nonnegative terms give `Xi_H >= Xi_(H\C)`. ZCC7 already retains this
cosh factor in the same complete-component ratio. It is an inherited
factor, with no new priority claim in D.

At the homogeneous field `v/sqrt(C_R)`, squaring the reciprocal ratio
gives precisely `sech(v/sqrt(C_R))^(2N)`, where `N=|C|>=1`. The M3
comparison and D5 both bound this same full ratio on every deterministic
component. Taking their minimum is valid before averaging. The field,
hole, zero-field current law, and component have not changed; replacing
`N` by an augmented FK mass would not be this calculation.

## 5. Fixed-subcritical passage and the integrated certificate

Insert the deterministic minimum into the exact finite covariance
identity EFNR14 and integrate the actual homogeneous field. Substitution
`v=t sqrt(C_R)` gives the factors `1/u` and `1/lambda_R` in D6.
The current measure is zero-field and independent of the integration
variable. Its endpoint row still carries its actual factor `G_beta(0,y)`.

The outer-volume passage is legitimate at fixed `beta_R,R,u`.
EFNR20 gives total variation of complete finite component vertex sets.
On each fixed component set, `N` is unchanged and the genuine hole loss
converges. Source moments through order four converge, so the finite
`epsilon` also converges. Both kernels and their minimum are bounded by
one. A finite collection of component sets, then its controlled tail,
passes the expectation; the summable majorant `G_beta(0,y)` passes the
endpoint row. The finite field interval adds no uniform-in-amplitude
requirement. Only after these fixed-parameter statements have been
established may `u` or `R` vary.

For `epsilon>0`, split the pointwise integral at
`b_epsilon(r)=sqrt(3r/epsilon)`. Below that point M5 gives
`exp(-r v^2/2)`, whose integral on the whole positive line is
`sqrt(pi/2)/sqrt(r)`. Above that point the M3 kernel is the constant
`exp(-A)`, `A=3r^2/(2 epsilon)`. For positive numbers `x,y`,
`min(x,y)<=sqrt(xy)`, giving exactly

\[
 \min\{e^{-A},\operatorname{sech}(v/\sqrt{C_R})^{2N}\}
 \le e^{-A/2}\operatorname{sech}(v/\sqrt{C_R})^N.
\]

Extending this second integral to the whole positive line is an upper
bound. Substitution `y=tanh(t)` verifies its constant:

\[
 \begin{split}
 c_N&=\int_0^1(1-y^2)^{N/2-1}\,dy\\
 &=\tfrac12 B(1/2,N/2)
 =\frac{\sqrt\pi\,\Gamma(N/2)}{2\Gamma((N+1)/2)}
 \le\frac\pi2.
 \end{split}
\]

The bound follows also pointwise from `N>=1`, and the integral is finite
including `N=1`. Thus the second pointwise contribution is exactly bounded
by `sqrt(C_R) c_N exp(-3r^2/(4 epsilon))`. Integrating against the original
`nu` proves D8 with all constants as written. Tonelli applies to these
nonnegative functions. The new row is finite since `c_N<=pi/2` and
`nu(1)=D<infinity`; the first row is finite by LNR7.

For the abstract case `epsilon=0`, the unfrozen kernel is `exp(-r v^2)`.
Its full integral has the sharper coefficient `sqrt(pi)/2`, and the
displayed larger first coefficient remains valid with the second term
defined to be zero. Since `r>=C_R^(-1)>0` at fixed parameters, this
convention is also consistent with the pointwise zero-error limit.

## 6. Original-scale cost and remaining obstruction

Let the bracket in D8 be

\[
 B_R(s)=c_{\rm G}\mathcal J_R(s)
 +\sqrt{C_R}\,\nu_R^s\!\left(
 c_{|C|}e^{-3r(C)^2/(4\epsilon_R(s))}\right).
\]

It is finite at each fixed `R,s`; for example it is bounded by
`sqrt(C_R) D (c_G+pi/2)`. Consequently D8 gives `q<=B_R/u` for all finite
positive amplitudes. Fixed-`R` decay of this form does not itself supply
new macroscopic smallness: bounded magnetization already gives
`q<=sqrt(C_R)/(u lambda_R)` at that fixed scale. The analytic addition is
the explicit combined current-loss/cardinality coefficient, whose
scale-dependent size is still unpaid.

At the original diagnostic amplitude `u_R=delta_R^(-1/2)`, the actual
lower response requires

\[
 a_s\le c_{\rm G}\sqrt{\delta_R}\,\mathcal J_R(s)
 +\sqrt{\delta_R C_R}\,
 \nu_R^s\!\left(c_{|C|}e^{-3r(C)^2/(4\epsilon_R(s))}\right).
\]

This is precisely the bracket compatibility stated in D. In particular,
if the first term tends to zero on a fixed-`s` family, the second has lower
limit at least `a_s`. Proving a conflicting small upper bound would require
new joint information about the full deletion loss and this same complete
component's cardinality, under the original unnormalized row. D2 describes
one necessary small-loss sector on that family; it does not control the
second term from above.

The accepted result is therefore a valid finite-parameter improvement of
the response certificate and a precise necessary geometric alternative.
It supplies no uniform inverse-loss upper bound, no unconditional
susceptibility-amplitude statement, no positive critical Binder floor,
and no fixed-power, unique full-mesh non-Gaussian conformal limit.
