# Scale obstruction for the maximum two-cut-edge inverse certificate

Unit Ising 3.3.2. Formation author: /root/inverse_loss_frontier.
2026-10-12 UTC. Complete independent review, actual author acceptance,
and subsequent verification are closed; see the [complete reception record](review-maximum-two-cut-edge-certificate-scale-obstruction.md).
This manuscript does not claim that the original inverse loss diverges.
Root assigned the original-response frontier and authorized this separate
successor directory. Root supplied no formula or proof step below.

## 1. Original parameters and the exact expression being tested

Retain the original full Gaussian and critical normalization:
\[
w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
C=E_{\beta_c}^{\rm f}X_w^2,\quad\lambda=C/W,\quad
\beta=\beta_R(s)=\beta_c-s/(6\lambda)\in(0,\beta_c),
\]
\[
V=E_\beta^{\rm f}X_w^2,\quad\rho=V/C\in(0,1],\quad
F_x=\sum_z w_zG_\beta(x,z),\quad
\chi=\sum_yG_\beta(0,y),\quad D_\chi=\chi/\lambda.
\tag{ORX1}
\]
Here R is real and at least one, and s>0 is fixed. Write S for the
complete positive-support union component of the physical root 0 in
the independent currents with sources empty and 0 triangle y. All
positive even counts and the physical root at y=0 remain. Their actual
source normalizers are retained in
\[
\nu=\lambda^{-1}\sum_yG_\beta(0,y)P^{\varnothing,0\triangle y},
\qquad Q=\nu/D_\chi.
\]
At these fixed subcritical parameters S is finite almost surely.

For each deterministic finite S containing 0 let D=Z^3 minus S, with
the full induced free Ising law at beta. Put X_D=sum_{z in D}w_z sigma_z.
For two cut edges p--a and q--b with distinct a,b in D, set
\[
\theta_{pa,qb}=\tanh^2\beta\,G_S(p,q),\qquad
B_{pa,qb}(S)=\frac{\theta_{pa,qb}}{1+\theta_{pa,qb}G_D(a,b)}
                  \operatorname{Cov}_D(X_D^2,\sigma_a\sigma_b),
\]
\[
b_S=\max_{pa,qb}B_{pa,qb}(S),\qquad
T_S=\sum_{(u,v):\{u,v\}\cap S\ne\varnothing}w_uw_vG_\beta(u,v),
\quad \ell_S=(T_S+b_S)/C,
\quad \mathcal B=\nu(\ell_S^{-1/2}).
\tag{ORX2}
\]
The maximum is zero if its finite index set is empty. Internal endpoints
p,q may coincide. Both the free-hole covariance and its displayed
denominator are the actual quantities, not Gaussian replacements.

The [companion frozen OR report](../input/batch128-source-index.json) constructs this particular expression as
a proposed inverse upper interface using its finite two-cut-edge loss
comparison. OR is still author formation at this report's formation time.
No independent acceptance of OR is used here: all bounds on the exact
expression ORX2 are proved directly below. A lower bound on mathcal B
is never asserted to be a lower bound on mathcal J=nu[(Delta_S/C)^(-1/2)].

## 2. The full Gaussian potential attains its maximum at the root

For every fixed beta<beta_c,
\[
0\le F_x\le F_0\quad(x\in\mathbb Z^3).
\tag{ORX3}
\]
Here is a direct proof which does not assume radial monotonicity of the
lattice correlation. G_beta is summable and positive definite. Indeed,
for every finitely supported complex c,
sum_{x,y} c_x conjugate(c_y) G_beta(x,y) is the expectation of the
squared modulus of sum_x c_x sigma_x. Consequently its continuous
Fourier transform is nonnegative. One can verify this last statement
without a measure-representation theorem by taking c_x=exp(i k.x) on
a growing cube, dividing the squared expectation by the cube size, and
using summability to pass each displacement and then its tail.

The Fourier transform of w is also nonnegative: it is the periodization
of the positive Euclidean Gaussian transform. Explicitly, for k in
[-pi,pi]^3,
\[
\widehat w(k)=(2\pi)^{3/2}R^3
   \sum_{n\in\mathbb Z^3}e^{-R^2|k+2\pi n|^2/2}>0.
\]
The Fourier coefficient of the right side at x is w_x, by the ordinary
Gaussian integral after partitioning Euclidean space into the translated
torus cubes. All sums are absolutely convergent. Since F=w*G_beta,
\[
F_0-F_x=(2\pi)^{-3}\int_{[-\pi,\pi]^3}
  \widehat w(k)\widehat G_\beta(k)[1-\cos(k\cdot x)]\,dk\ge0.
\]
The nonnegative lower sign follows from GKS and w>=0. This establishes
ORX3 for every real R>0 without a continuum radial comparison.

## 3. Every single two-port contribution has the same absolute ceiling

For the true hole, deletion and source restriction give
\[
0\le F_D(a):=E_D(\sigma_aX_D)\le F_a\le F_0.
\]
The ordinary fourth-cumulant sign, including repeated physical marks,
and the second GKS inequality give
\[
0\le\operatorname{Cov}_D(X_D^2,\sigma_a\sigma_b)
=2F_D(a)F_D(b)-K_D(a,b;w)\le2F_0^2,
\quad K_D=-\kappa_{4,D}(\sigma_a,\sigma_b,X_D,X_D)\ge0.
\]
These statements first hold for finite holes, with no division by a
possibly zero source correlation, and pass by summable source truncation.
Since 0<=theta<1 and G_D(a,b)>=0, their consequence is
\[
0\le B_{pa,qb}(S)\le2F_0^2,\qquad 0\le b_S\le2F_0^2.
\tag{ORX4}
\]
This ceiling does not depend on how many candidate pairs are placed in
the maximum. It remains true in the favorable distinct-complement-
component case where the mixed fourth cumulant vanishes exactly. No
estimate on the size of that fourth cumulant can remove ORX4 for this
particular maximum construction.

## 4. The source touch under the original endpoint probability

The accepted EFNR18 one-visit identity passes at fixed beta and every
fixed endpoint, by its complete-component construction. Summing its
nonnegative terms over the unweighted endpoint gives exactly
\[
Q(x\in S)=\frac1\chi\sum_y
 G_\beta(0,x)G_\beta(x,y)=G_\beta(0,x).
\tag{ORX5}
\]
The second equality uses translation invariance and chi<infinity.
There is no Gaussian endpoint tilt. In a finite box the intermediate
quantity is G_H(0,x) chi_H(x)/chi_H(0), not simply G_H(0,x); it is the
fixed-subcritical infinite limit which has the exact last expression.

The ordered touch has the exact deterministic decomposition
\[
T_S=2\sum_{x\in S}w_xF_x-
             \sum_{x,z\in S}w_xw_zG_\beta(x,z).
\]
Thus, using Tonelli, ORX3 and ORX5,
\[
E_Q T_S\le2\sum_x w_xF_xG_\beta(0,x)
           \le2F_0^2,\qquad
E_Q(T_S+b_S)\le4F_0^2.
\tag{ORX6}
\]
This actual expectation bound will be used only to give a lower bound
on the displayed certificate. It does not pay an inverse upper bound.

## 5. The resulting lower bound on the certificate

The physical-root diagonal gives T_S>=1, so ell_S>=1/C and its inverse
square root is bounded above by sqrt(C) at fixed parameters. Jensen's
inequality for the convex function t^(-1/2) therefore applies and gives
\[
\boxed{\quad
\mathcal B
=D_\chi E_Q\sqrt{\frac C{T_S+b_S}}
\ge \frac{D_\chi\sqrt C}{\sqrt{E_Q(T_S+b_S)}}
\ge\frac{D_\chi\sqrt C}{2F_0}.
\quad}
\tag{ORX7}
\]
No normalization of the finite measure to mass one has been silently
performed: D_chi is displayed explicitly in both equalities and bounds.

The same expression is a legitimate limit of its finite original rows.
For a fixed finite S all candidate cut pairs are present eventually,
and their covariance entries converge by bounded nonnegative summable
source expansions; 1+theta G_D is at least one. The finite maximum and
touch therefore converge. The bound sqrt(C) on the inverse observable
passes expectations through EFNR20's total variation on complete finite
components. The endpoint terms are dominated by sqrt(C)G_beta(0,y)/lambda,
which is summable. This uses fixed beta,R,s first; it is not a limit
uniform in a moving random hole or in beta approaching beta_c.

## 6. The original row mass cannot erase the scale cost

For completeness, a finite four-spin calculation gives the needed
susceptibility lower bound on the actual nearest-neighbor lattice:
\[
\chi(\beta)\ge\frac1{6(\beta_c-\beta)},\qquad
D_\chi\ge\frac1s\quad\hbox{at }\beta=\beta_R(s).
\tag{ORX8}
\]
This is the ordinary mean-field susceptibility lower bound, not a new
critical exponent claim. Its proof here keeps the factor six explicit.
On a free finite lattice box H, differentiate chi_H(0) with respect
to its common nearest-neighbor coupling. GKS and the fourth-cumulant
sign yield
\[
0\le\frac d{d\beta}\chi_H(0)
\le\sum_{\{a,b\}\in E(H)}
       [G_H(0,a)\chi_H(b)+G_H(0,b)\chi_H(a)]
\le6\chi(\beta)^2.
\]
The edges here are unordered, and each vertex occurs in at most six
edge-end incidences. Finite quantities are bounded by their infinite
translation-invariant counterparts. On every compact subcritical
interval chi is finite and monotone. Integrating the finite inequality
and passing the two endpoint susceptibilities through free exhaustion
shows that chi is locally Lipschitz and chi'<=6chi^2 almost everywhere.
Hence (1/chi)' >= -6 almost everywhere.

The accepted GT5 divergence lambda_R->infinity implies chi(beta_c)=infinity:
C_R<=W_R chi(beta_c) follows from w<=1 and the nonnegative convolution
sum. Further, G_beta increases to the critical free G as beta increases
to beta_c. This follows by writing the free correlation as the supremum
over finite boxes, using each finite-box correlation's continuity in
beta, and interchanging the two suprema. Monotone summation gives
chi(beta)->infinity. Integrate the reciprocal inequality from beta to
b<beta_c and let b increase to beta_c to obtain ORX8. No unproved
uniform lower bound on rho is needed.

## 7. All-real-scale consequence and the necessary size of a replacement

Use only the already accepted GT5 and GT29 source facts
\[
\lambda_R\le L R^2,\qquad F_0\le2^{3/2}\rho\lambda_R.
\]
Here L is the fixed finite constant in GT5. The elementary full Gaussian
bound W_R>=e^(-3/2)R^3 holds for real R>=1: restrict to the integer cube
with coordinate absolute values at most floor(R). Every retained weight
is at least e^(-3/2), and its number of sites is at least R^3.
Consequently ORX7 gives
\[
\boxed{\quad
\mathcal B\ge
\frac{D_\chi}{\sqrt{32L e^{3/2}}\,\rho}\sqrt R
\ge\frac1{s\sqrt{32L e^{3/2}}}\sqrt R.
\quad}
\tag{ORX9}
\]
This holds along every admissible original all-real tail, for any fixed
s>0. It is an obstruction to the maximum two-cut-edge expression being
a bounded upper certificate. It is not an obstruction to a bounded true
inverse row, a stronger jointly restored response, or the original goal.

More generally let a nonnegative proposed extra score h_S obey
h_S<=A_R F_0^2 pointwise, with deterministic A_R>=0. Without assuming
that it is a valid loss lower bound, the exact same calculation shows
\[
\nu\!\left(\sqrt{\frac C{T_S+h_S}}\right)
\ge\frac{D_\chi\sqrt C}{\sqrt{2+A_R}\,F_0}
\ge\frac{D_\chi\sqrt R}
            {\sqrt{8L e^{3/2}(2+A_R)}\,\rho}.
\tag{ORX10}
\]
Thus a uniform bound for such an expression requires 2+A_R to grow
at least proportionally to R on a fixed-s tail. For a sum of at most m_R
individual two-port scores, the algebraic ceiling is A_R=2m_R. This
statement supplies no permission to sum their loss lower comparisons:
that joint restoration inequality remains unproved. Taking a maximum
over an arbitrarily large family still has A_R=2 and cannot meet the
necessary scale requirement.

## 8. Source roles, exact scope and the remaining route

The direct paid proofs used here are [GT](https://github.com/TheorySwampland/ising-model/blob/4c14d330620cd5d8a42b44c25f04377767e7d44c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-component-small-loss-and-finite-amplitude-hybrid.md) and [EFNR](../input/batch128-source-index.json), whose complete main
bodies and actual author acceptances were personally read in the
immediately preceding OR formation work. The present work reread GT
1-109 and 548-578, and EFNR183-224, at their same byte identities.
The [OR source record](../input/batch128-source-index.json) states the whole-read scope and the exact extra
terminal LF in the EFNR clone; its exact accepted 333-LF body is used
for this fresh passage reread. No ancestor reading is inherited from
the reference lists, and no new primary-paper or remote fetch is claimed.

The elementary susceptibility argument is proved here from the finite
fourth-order bound. No arbitrary high-order Ursell monotonicity or
event-filtered positive-semidefinite kernel is used. The full Gaussian
maximum proof uses actual translation invariance and positive definiteness,
not a local-hole Fourier transform. OC, OT, the fifth-occupation candidate
and the physical-FK law are not new mathematical inputs of ORX1-10.

This result rules out continuing solely by improving the same-hole
fourth-cumulant estimate inside one maximized two-port restoration.
A useful successor must control a genuinely collective response beyond
the ceiling ORX4, with its actual original event mass and normalization.
That collective lower comparison, the original small-loss window at the
required scale, the actual joint remainder and the non-Gaussian conformal
limit are still unpaid. No mathematical program or numerical probe was
run. Only the new intake/original_loss_response_successor/ is written;
the frozen OR and every other predecessor remain unchanged.
