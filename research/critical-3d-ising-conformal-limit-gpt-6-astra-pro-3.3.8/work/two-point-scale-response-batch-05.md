# Two-point center separation, scale response, and a radial amplitude bridge

Unit: **Ising 3.3.8**. Batch 05. Author: curvature05.
Date: 2026-10-09 UTC.

**Status.** Sections 2--5 give unconditional identities and estimates for the
prescribed original critical free state. In particular, every fixed physical
scale derivative of the Gaussian center-sampling error is exponentially small,
and covariance between two different Gaussian widths is determined by the
variance at their root-mean-square width, up to such an error. Section 6 is a
conditional radial Tauberian bridge with a complete proof: it transfers a
Gaussian pure-power amplitude to the already fixed compact reference when its
autocorrelation is radial. Section 7 proves that the additional spatial and
spectral positivity identities still allow persistent scale oscillation in a
comparison covariance. No original-model curvature decay, fixed exponent,
non-Gaussian gap, or full-sequence field selection is proved.

## 1. Source scope and the fixed reference

The repository AGENTS.md and this unit's ENTRY.md, input/problem.md, and
input/README.md were read completely. Other units are read-only. The target
continues to include fixed pure powers, every real mesh, strong Schwartz-dual
convergence, every fixed real Schwartz mixed moment, non-Gaussianity, the
complete OS requirements, and all finite-image Möbius transformations.

Keep
\[
 G(z)=E_{\mu_{\beta_c}^{\mathrm f}}[\sigma_0\sigma_z],\qquad
 M_L(f)=\sum_x\sigma_x f(x/L),\qquad
 \Gamma_\psi(L)^2=E M_L(\psi)^2.
 \tag{TP1}
\]
The observation source used below is
\[
 g(u)=e^{-|u|^2},\qquad V_g(L)=E M_L(g)^2,\qquad
 H(L)=\sum_zG(z)e^{-|z|^2/(2L^2)},\qquad
 c_0=(\pi/2)^{3/2},\quad D=L\partial_L.
 \tag{TP2}
\]
This does not replace the fixed reference normalizer by a new field convention.
A normalized correlation will explicitly divide by \(V_g\); the original
normalizer remains \(\Gamma_\psi\).

The main unconditional assumptions used below are consequences of the original
state:
\[
 G(0)=1,\quad 0\le G(z)\le1,\quad G(-z)=G(z),\quad
 \sum_{i,j}a_i a_j G(x_i-x_j)\ge0.
 \tag{TP3}
\]
Translation invariance, spin covariance positivity, and the zero-field
ferromagnetic two-point sign suffice. No finite-volume replacement,
susceptibility power law, angular scaling limit, or spectral density is assumed.

The complete prior proofs read for this task were this unit's
[retained-scale-curvature.md](retained-scale-curvature.md),
[curvature-batch-02.md](curvature-batch-02.md), and
[batch-04 report](../output/batch-04.md). The first of these explicitly permits
and fixes a radial nonnegative compact smooth reference in RC1. Section 6 below
requires that choice, or the slightly weaker condition of radial
autocorrelation. It cannot recover an arbitrary nonradial source from a single
radial heat transform.

Two equal-status peer antecedents need explicit credit:

- Unit 3.3.7,
  [scale-density.md](https://github.com/TheorySwampland/ising-model/blob/b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/scale-density.md),
  blob b0354a4e162e9373efef280f10a35c5fbd24708a, was read completely.
  Its Section 2 already proves the constant-one dyadic Gaussian susceptibility
  bound from the positive torus spectrum and Poisson summation; Section 3
  compares the actual Gaussian variance with that susceptibility.
- Unit 3.3.5,
  [growing-scale-defect-propagation.md](https://github.com/TheorySwampland/ising-model/blob/b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/growing-scale-defect-propagation.md),
  blob 4e50b2a2418e11e5469f9fcc0b0396da0227aafa, Sections 1--2 and the
  beginning of Section 3 were read. GW4 already extends the constant-one bounds
  to every real dilation ratio, including \(V_g(bL)\le b^6 V_g(L)\).
  These bounds are antecedents, not new claims of this manuscript. Its separate
  critical sliding input GW4a--GW4b is not needed below.

The new work here is the derivative-controlled center separation, its
nonnegative alias formula, the simultaneous physical and spectral radius
response, the exact two-width reduction, and the radial reference bridge.
Only the elementary spectral/Poisson argument from the peers is used, and it
is reproduced in the conventions of TP2.

## 2. Two positive radius laws and an exact dimension budget

By positive definiteness, there is a finite positive torus measure \(\mu\), of
mass one, with
\[
 G(z)=\int_Q e^{ip\cdot z}\,\mu(dp),\qquad Q=[-\pi,\pi)^3.
\]
Use this half-open fundamental cell to define its periodic extension
\(\mu^\#\) on \(\mathbb R^3\). This is a locally finite positive measure, not
necessarily a Lebesgue density. Gaussian Poisson summation gives exactly
\[
 H(L)=(2\pi)^{3/2}L^3 Z(L),\qquad
 Z(L)=\int_{\mathbb R^3}e^{-L^2|p|^2/2}\,\mu^\#(dp).
 \tag{TP4}
\]
The integral includes every translated torus cell. Discarding these spectral
aliases would destroy the exact identities below.

Define probability measures and their dimensionless radii:
\[
 \nu_L(z)=H(L)^{-1}G(z)e^{-|z|^2/(2L^2)},\quad
 T_L(z)=|z|^2/(2L^2),
\]
\[
 d\zeta_L(p)=Z(L)^{-1}e^{-L^2|p|^2/2}\,d\mu^\#(p),\quad
 S_L(p)=L^2|p|^2/2.
 \tag{TP5}
\]
All finite radius moments exist. For the spatial sum this follows from
\(G\le1\); for the spectrum it follows from the locally bounded mass per
fundamental cell. Differentiation is legitimate on each compact positive
scale interval.

The spatial and spectral derivatives of TP4 give
\[
 D\log H=2E_{\nu_L}T_L=3-2E_{\zeta_L}S_L.
\]
Consequently,
\[
 \boxed{E_{\nu_L}T_L+E_{\zeta_L}S_L=\tfrac32.}
 \tag{TP6}
\]
This is a balance between two actual positive laws of the original covariance.
It is not a reflection-positivity assumption, a critical exponent, or a
continuum approximation.

For completeness, TP4 and positivity give the previously established
all-ratio inequality
\[
 1\le H(bL)/H(L)\le b^3,\qquad L>0,\ b\ge1.
 \tag{TP7}
\]
The lower bound is spatial termwise monotonicity. For the upper bound,
\(Z(bL)\le Z(L)\). TP7 has an exact exponential-moment consequence in both
representations:
\[
 \boxed{
 E_{\nu_L}e^{qT_L}\le(1-q)^{-3/2},\qquad
 E_{\zeta_L}e^{qS_L}\le(1-q)^{-3/2},
 \quad 0\le q<1.}
 \tag{TP8}
\]
Indeed the first expectation is \(H(L/\sqrt{1-q})/H(L)\), and the second is
\[
 (1-q)^{-3/2}H(\sqrt{1-q}\,L)/H(L).
\]
There is no lower-scale cutoff in this argument. For example,
\[
 E T_L^j,\ E S_L^j\le j!\,2^{j+3/2}
 \tag{TP9}
\]
for every integer \(j\ge0\). These budgets justify the uniform fixed-order
relative heat-transform jets used below.

Writing \(m_T=E T_L\), \(m_S=E S_L\), direct differentiation of the
probabilities in TP5 gives
\[
 Dm_T=2(\operatorname{Var}_{\nu_L}T_L-m_T),\qquad
 Dm_S=2(m_S-\operatorname{Var}_{\zeta_L}S_L).
\]
Thus
\[
 \boxed{
 \operatorname{Var}_{\nu_L}T_L-m_T
 =\operatorname{Var}_{\zeta_L}S_L-m_S.}
 \tag{TP10}
\]
A variance by itself is nonnegative; the difference in TP10 has no established
sign.

The same spatial measure gives a direct physical-scale change of law. For
\(b\ge1\),
\[
 \frac{d\nu_{bL}}{d\nu_L}(z)
 =\frac{H(L)}{H(bL)}e^{(1-b^{-2})T_L(z)}.
 \tag{TP11}
\]
If \(1\le p<(1-b^{-2})^{-1}\), with the upper endpoint interpreted as infinity
when \(b=1\), TP8 proves the native bound
\[
 E_{\nu_L}\left(\frac{d\nu_{bL}}{d\nu_L}\right)^p
 \le[1-p(1-b^{-2})]^{-3/2}.
 \tag{TP12}
\]
In the reverse direction, the density is at most \(b^3\). This comparison
concerns the source-pair separation law TP5 on the same displacement lattice.
It is not an assertion of absolute continuity between field laws at different
continuum meshes, nor a current or FK configuration-law comparison.

## 3. The Gaussian center error and every physical derivative are exponentially small

### 3.1 Exact positive alias formula

Put \(z=x-y\) in the original two-spin sum. Completing the square gives
\[
 V_g(L)=\sum_zG(z)e^{-|z|^2/(2L^2)}
       \sum_{y\in\mathbb Z^3}e^{-2|y+z/2|^2/L^2}.
\]
Poisson summation in the center variable is exact:
\[
 \sum_y e^{-2|y+z/2|^2/L^2}
 =c_0L^3\sum_{n\in\mathbb Z^3}
     e^{-\pi^2L^2|n|^2/2}e^{i\pi n\cdot z}.
 \tag{TP13}
\]
For a real frequency \(\xi\), define
\[
 H_\xi(L)=\sum_zG(z)e^{-|z|^2/(2L^2)}e^{i\xi\cdot z}.
\]
The product of the positive definite sequences \(G(z)\) and the lattice
Gaussian has a nonnegative Fourier density. More explicitly its density at
\(\xi\) is the integral against \(\mu\) of the positive periodized Gaussian.
Together with \(G\ge0\), this proves
\[
 0\le H_\xi(L)\le H(L)\qquad(\xi\in\mathbb R^3).
 \tag{TP14}
\]
In particular the imaginary part is zero, by \(G(-z)=G(z)\).

Summing TP13 first in \(z\) therefore yields an alias expansion with no
negative terms:
\[
 \boxed{
 V_g(L)=c_0L^3\left[
 H(L)+\sum_{n\ne0}e^{-\pi^2L^2|n|^2/2}H_{\pi n}(L)\right].}
 \tag{TP15}
\]
Hence, if
\[
 a(L)=\log\frac{V_g(L)}{c_0L^3H(L)},\qquad
 \vartheta(L)=\sum_{n\ne0}e^{-\pi^2L^2|n|^2/2},
\]
then
\[
 \boxed{0\le a(L)\le\log(1+\vartheta(L)).}
 \tag{TP16}
\]
Individual shifted center sums in TP13 can lie below their continuum
integral. Positivity in TP16 follows only after summing their phases against
the original positive definite covariance. Entrywise positivity alone would
not justify it.

### 3.2 Uniform derivative estimate

For every fixed integer \(j\ge0\), there is \(C_j<\infty\) such that
\[
 \boxed{|D^j a(L)|\le C_j e^{-cL^2},\qquad L\ge2,}
 \tag{TP17}
\]
where one can use \(c=\pi^2/8\), independent of \(j\).

To prove this, \(D^j e^{-T_L}\) is a degree-\(j\) polynomial in \(T_L\)
times the same Gaussian. Thus TP9 implies
\[
 |D^j H_\xi(L)|\le C_jH(L)
\]
uniformly in \(\xi\). The same estimate for \(H\), followed by differentiation
of the reciprocal, gives
\[
 |D^j(H_\xi/H)|\le C_j.
\]
Each derivative of the other factor in TP15 is a polynomial in
\(L^2|n|^2\) times \(e^{-\pi^2L^2|n|^2/2}\). Its sum over \(n\ne0\) is
bounded by \(C_j e^{-\pi^2L^2/4}\). The Leibniz rule therefore bounds all
derivatives of \(e^{a(L)}-1\) by that quantity. Since \(e^a\ge1\),
differentiating its logarithm proves TP17. All operations are at the actual
real observation scale; no changing grid is differentiated.

Define the actual Gaussian slope
\[
 k_g(\log L)=D\log\sqrt{V_g(L)}.
\]
Equations TP6, TP10, and TP17 give the two complementary original-state
response formulas
\[
 \boxed{
 k_g=\tfrac32+m_T+\tfrac12Da
     =3-m_S+\tfrac12Da,}
 \tag{TP18}
\]
\[
 \boxed{
 k_g'=2(\operatorname{Var}_{\nu_L}T_L-m_T)+\tfrac12D^2a
     =2(\operatorname{Var}_{\zeta_L}S_L-m_S)+\tfrac12D^2a.}
 \tag{TP19}
\]
The prime in TP19 is differentiation in \(\log L\).

The center contribution to the variance has now been removed through all
fixed physical derivatives, with an error integrable against every polynomial
in \(\log L\). In particular,
\[
 \int_2^\infty(1+\log L)
 \left|k_g'(\log L)
 -2(\operatorname{Var}_{\nu_L}T_L-E_{\nu_L}T_L)\right|
 \frac{dL}{L}<\infty.
 \tag{TP20}
\]
This is an unconditional estimate. The signed radial statistic remaining in
TP20 is not known to have a finite weighted integral.

The sharp range of the corrected slope
\(\widetilde k_g=\tfrac32+m_T=3-m_S\) is
\[
 \tfrac32\le\widetilde k_g\le3,\qquad
 D\widetilde k_g\ge
 -2\min\{\widetilde k_g-\tfrac32,\,3-\widetilde k_g\}.
 \tag{TP21}
\]
The last inequality follows separately from each nonnegative variance in
TP10. For the actual \(k_g\), the same inequalities have the TP17 error.
The already-known Fourier source bound \(V_g(bL)\le b^6V_g(L)\) also gives
the exact upper bound \(k_g\le3\). These inequalities impose a one-sided
response constraint, not a sign for the physical curvature.

At endpoints, TP7 and TP16 imply, uniformly over every \(b\ge1\), \(L\ge2\),
\[
 b^3e^{-C e^{-cL^2}}\le \frac{V_g(bL)}{V_g(L)}
 \le b^6.
 \tag{TP22}
\]
The upper endpoint is the known exact result; the exponentially accurate
\(b^3\) lower endpoint comes from extracting the actual center volume.

### 3.3 The meaning for the original source-pair marks

There is an actual probability on pairs of lattice positions,
\[
 {\mathbb P}_L(x,y)=V_g(L)^{-1}
 G(x-y)e^{-(|x|^2+|y|^2)/L^2}.
 \tag{TP23}
\]
Let \(Z=x-y\) and \(C=(x+y)/2\). Given \(Z=z\), the center \(C\) lies on
\(\mathbb Z^3+z/2\) with density proportional to \(e^{-2|C|^2/L^2}\).
The marginal of \(Z\) differs from \(\nu_L\) in total variation by at most
\(C e^{-cL^2}\), because the shifted theta multiplier in TP13 differs from
one uniformly in its parity.

For every fixed \(Q<\infty\), every multi-index \(\alpha\), and every bounded
function \(F\) on the displacement lattice,
\[
 \boxed{
 \sup_{|q|\le Q}
 \left|\partial_q^\alpha\left[
 E_{{\mathbb P}_L}(F(Z)e^{iq\cdot C/L})
 -E_{\nu_L}F\,e^{-|q|^2/8}\right]\right|
 \le C_{\alpha,Q}\|F\|_\infty e^{-cL^2}.}
 \tag{TP24}
\]
Indeed the Poisson transform of the center numerator is
\[
 c_0L^3e^{-|q|^2/8}
 \sum_n e^{-\pi^2L^2|n|^2/2+\pi L n\cdot q/2}e^{i\pi n\cdot z}.
\]
The nonzero terms and every fixed \(q\) derivative are exponentially small,
uniformly in \(z\) and in bounded \(q\). Dividing by the corresponding theta
denominator and using the marginal comparison proves TP24.

Thus the center's fixed polynomial moments and bounded-frequency
characteristic function become those of an independent Gaussian with
covariance \(I/4\), with exponentially small errors. This is a statement
about the positive two-source position marginal TP23. There is no
total-variation comparison between a discrete center and a continuous
Gaussian, and no Gaussian assertion about the spin field itself.

## 4. Root-mean-square consistency for two different widths

For arbitrary \(L,M\ge2\), define
\[
 C_g(L,M)=E[M_L(g)M_M(g)],\qquad
 S=\sqrt{(L^2+M^2)/2},\quad
 R=\frac{LM}{\sqrt{L^2+M^2}},\quad
 \eta=\frac{M^2}{L^2+M^2}.
\]
Here \(S\) is a physical observation width, whereas \(R\) is the width of the
center sum after completing the square. They are not grid spacings.

With \(x=y+z\),
\[
 |x|^2/L^2+|y|^2/M^2
 =|z|^2/(L^2+M^2)+|y+\eta z|^2/R^2.
\]
Poisson summation therefore gives another exact positive expansion:
\[
 C_g(L,M)=\pi^{3/2}R^3
 \sum_{n\in\mathbb Z^3}e^{-\pi^2R^2|n|^2}
                   H_{2\pi\eta n}(S).
 \tag{TP25}
\]
Its nonzero terms are nonnegative by TP14, and their relative sum is at most
\(\sum_{n\ne0}e^{-\pi^2R^2|n|^2}\). Comparing the zero mode with TP15 at width
\(S\) proves
\[
 \boxed{
 C_g(L,M)=
 \left(\frac{2LM}{L^2+M^2}\right)^3
 V_g\!\left(\sqrt{\frac{L^2+M^2}{2}}\right)
 [1+\varepsilon(L,M)],}
 \tag{TP26}
\]
\[
 |\varepsilon(L,M)|\le C e^{-c\min(L,M)^2}.
 \tag{TP27}
\]
Constants in the value estimate are uniform over every ratio \(M/L>0\).
For every fixed ratio range \(B^{-1}\le M/L\le B\) and fixed integers \(i,j\),
\[
 |(L\partial_L)^i(M\partial_M)^j\varepsilon(L,M)|
 \le C_{i,j,B}e^{-c_B\min(L,M)^2}.
 \tag{TP28}
\]
For TP28, differentiate TP25. Frequency derivatives introduce powers of
\(z\) times bounded derivatives of \(\eta\); spatial moments are controlled
by TP9 at \(S\). On the stated ratio range, all remaining factors are
polynomial in \(\min(L,M)\), and the nonzero Gaussian modes absorb them.
The denominator correction is handled as in TP17. No uniform derivative
claim over unbounded ratios is needed or asserted.

This exact two-width relationship is stronger than comparability of
normalizers: all cross-width covariance is fixed by the same scalar curve
\(V_g\), apart from the identified lattice-center error.

For example, suppose a ratio limit has been proved,
\[
 V_g(bL)/V_g(L)\longrightarrow b^{2\kappa}
 \quad\hbox{for every fixed }b>0.
 \tag{TP29}
\]
Then the normalized same-center covariance obeys
\[
 \frac{C_g(L,bL)}{\sqrt{V_g(L)V_g(bL)}}
 \longrightarrow
 \left(\frac{2b}{1+b^2}\right)^{3-\kappa}
 =\operatorname{sech}(\log b)^{\,3-\kappa}.
 \tag{TP30}
\]
TP30 is conditional on TP29. A slowly varying factor cancels in TP30, so
stationarity of this limiting normalized covariance by itself cannot fix
the amplitude.

## 5. What translation has removed from the curvature target

The batch-02 contact reconstruction removed the short cell covariance from
the original compact-source curvature up to a weighted-integrable error.
TP19 is a different original-state decomposition for the Gaussian source:
translation alone removes the center volume and leaves a single
separation-radius balance.

If \(t=\log L\), define
\[
 B(t)=\operatorname{Var}_{\nu_{e^t}}T_{e^t}
                     -E_{\nu_{e^t}}T_{e^t}.
\]
The unconditional content is
\[
 k_g'(t)=2B(t)+O(e^{-c e^{2t}}).
 \tag{TP31}
\]
In particular an estimate on \(B\) would not need to pay for a center
sampling error or an additional changing-grid correction. All dependence
on the original long-distance two-point function remains in \(B\).

The sufficient condition
\[
 \int^\infty(1+t)|B(t)|\,dt<\infty
 \tag{TP32}
\]
would give a fixed Gaussian exponent and positive Gaussian amplitude by the
same two-integration argument as RC13--RC16. TP32 remains unproved and is
not presented as a new criterion replacing that earlier work. The actual
new estimate is TP17, which derives TP31 from the exact original covariance,
and the explicit positive-law description of its surviving term.

The positive inverse-square-scale variance
\(\partial_a^2\log\sum_zG(z)e^{-a|z|^2}\) is not \(B(t)\). The second term
\(-E T\) in TP19 is indispensable. Omitting it would incorrectly assert a
sign for the physical logarithmic curvature.

## 6. A complete radial bridge to the fixed compact reference

### 6.1 Precise hypothesis

Let \(\psi\) be the already fixed nonnegative, nonzero, compact smooth
reference, and suppose its autocorrelation is radial:
\[
 F_\psi(v)=\int_{\mathbb R^3}\psi(u)\psi(u+v)\,du
         =f_\psi(|v|).
 \tag{TP33}
\]
A radial \(\psi\), as explicitly chosen in RC1, satisfies this condition.
Cubic symmetry alone does not imply TP33. If the fixed reference is
nonradial and has nonradial autocorrelation, the theorem below applies only
to radial observations; it does not silently change that normalizer.

Assume, for some \(\rho>0\),
\[
 H(bL)/H(L)\longrightarrow b^\rho
 \qquad\hbox{for every fixed }b>0.
 \tag{TP34}
\]
No pure-power amplitude is assumed in TP34. Then
\[
 \boxed{
 \frac{\Gamma_\psi(L)^2}{L^3H(L)}
 \longrightarrow
 \mathcal A_\psi(\rho):=
 \frac{\rho}{2^{\rho/2}\Gamma(1+\rho/2)}
 \int_0^\infty f_\psi(r)r^{\rho-1}\,dr
 \ \in(0,\infty).}
 \tag{TP35}
\]
Consequently,
\[
 \frac{\Gamma_\psi(L)^2}{V_g(L)}
 \longrightarrow\mathcal A_\psi(\rho)/c_0.
 \tag{TP36}
\]
This proves a limit of the ratio of these two normalizers, not merely upper
and lower bounds.

### 6.2 Proof of the radial measure limit

Consider the locally finite measures on \([0,\infty)\)
\[
 \omega_L=\frac1{H(L)}
       \sum_zG(z)\delta_{|z|/L}.
\]
For every \(s>0\),
\[
 \int e^{-sr^2}\,d\omega_L(r)
 =\frac{H(L/\sqrt{2s})}{H(L)}
 \longrightarrow(2s)^{-\rho/2}.
 \tag{TP37}
\]
The measures are uniformly bounded on every compact set: on \([0,R]\),
\(e^{-r^2/2}\ge e^{-R^2/2}\), while its integral against \(\omega_L\) is
one. Thus every scale sequence has a vaguely convergent subsubsequence.
Laplace tails are uniformly controlled by
\[
 \int_{r>A}e^{-sr^2}\,d\omega_L
 \le e^{-sA^2/2}
       \frac{H(L/\sqrt{s})}{H(L)},
\]
whose ratio remains bounded by TP34. Hence every vague limit has all the
Laplace transforms in TP37.

These transforms uniquely determine a locally finite positive measure
with finite Gaussian Laplace integrals. One direct proof multiplies the
measure by \(e^{-r^2}\), pushes it under \(u=e^{-r^2}\), and uses its
moments on \([0,1]\). They are precisely the transforms at positive
integers; polynomial approximation determines the finite pushed measure.
The displayed tail bound excludes an extra mass at infinity.

The unique measure is
\[
 d\omega_\rho(r)
 =\frac{\rho}{2^{\rho/2}\Gamma(1+\rho/2)}
      r^{\rho-1}\,dr.
 \tag{TP38}
\]
Its transform is checked by the substitution \(v=sr^2\) in the gamma
integral. Thus \(\omega_L\) converges vaguely to \(\omega_\rho\) along the
full real scale axis. This proves the needed Tauberian statement directly;
no unverified Tauberian hypothesis about an angular measure is used.

### 6.3 The compact-source quadrature and the amplitude constant

If \(\psi\) is supported in the ball of radius \(R_\psi\), write the
original covariance as
\[
 \Gamma_\psi(L)^2
 =\sum_zG(z)\sum_y\psi(y/L)\psi((y+z)/L).
\]
The inner sum vanishes when \(|z|>2R_\psi L\). On the remaining displacement
set, Poisson summation and uniform Schwartz seminorms give, for each fixed
\(N\),
\[
 \sum_y\psi(y/L)\psi((y+z)/L)
 =L^3 F_\psi(z/L)+O_{\psi,N}(L^{3-N})
\]
uniformly in \(z/L\). Also
\[
 \sum_{|z|\le2R_\psi L}G(z)
 \le e^{2R_\psi^2}H(L).
\]
Therefore
\[
 \frac{\Gamma_\psi(L)^2}{L^3H(L)}
 =\int f_\psi(r)\,d\omega_L(r)+O_{\psi,N}(L^{-N}).
 \tag{TP39}
\]
The function \(f_\psi\) is continuous and compactly supported, so TP38
proves TP35. Its constant is positive because \(f_\psi(0)=\|\psi\|_2^2>0\)
and continuity gives a positive interval; nonnegativity and compact
support give finiteness.

In particular, if a Gaussian pure-power statement has been proved,
\[
 \sqrt{V_g(L)}=A_g L^\kappa(1+o(1)),
 \qquad A_g>0,\quad \rho=2\kappa-3>0,
 \tag{TP40}
\]
then TP15 implies TP34 and
\[
 \boxed{
 \Gamma_\psi(L)
 =A_g\sqrt{\mathcal A_\psi(2\kappa-3)/c_0}\,
       L^\kappa(1+o(1)).}
 \tag{TP41}
\]
This is the promised connection to the fixed reference used in the original
pure-power question. It does not identify \(\kappa\), and does not normalize
an angular two-point kernel to \(|x-y|^{-2\Delta_\sigma}\).

If only TP34 is known, a slowly varying factor in \(H\), and hence in both
normalizers, remains. The theorem transfers that factor together with the
profile constant; it does not remove it.

## 7. A covariance satisfying both positivity structures can still oscillate

The old positive-Laplace comparison example did not by itself verify a
positive lattice spectrum. To test the additional identities TP4--TP10,
construct instead, for \(0<\alpha<3/2\), \(0<\eta<1\), and \(\omega>0\),
\[
 \mathcal G(z)=c_\alpha
 \int_0^1 u^{\alpha-1}[1+\eta\cos(\omega\log u)]e^{-u|z|^2}\,du,
 \tag{TP42}
\]
where
\[
 c_\alpha^{-1}=\alpha^{-1}
                  +\eta\alpha/(\alpha^2+\omega^2).
\]
The weight is strictly positive. Every lattice Gaussian
\(e^{-u|z|^2}\) is positive definite, as follows from its positive Gaussian
Fourier transform. Positive integration preserves this property. Hence
\(\mathcal G\) is a stationary covariance with
\[
 \mathcal G(0)=1,\quad 0<\mathcal G(z)\le1,
\]
and it is radial and nonincreasing in \(|z|\). It satisfies TP3 and thus
every unconditional identity in Sections 2--4. It can be realized as the
covariance of a stationary Gaussian lattice field. It is not asserted to be
the covariance of the prescribed nearest-neighbor Ising state, or to satisfy
all Ising inequalities or reflection positivity.

Let \(H_{\mathcal G}\) and \(V_{\mathcal G}\) be the transforms defined in
TP2. Put \(a=(2L^2)^{-1}\). Gaussian Poisson summation, followed by the
positive \(u\) integral, gives
\[
 H_{\mathcal G}(L)
 =c_\alpha\pi^{3/2}
 \int_0^1u^{\alpha-1}[1+\eta\cos(\omega\log u)]
                 (u+a)^{-3/2}\,du+O(1).
 \tag{TP43}
\]
The error is bounded uniformly as \(a\downarrow0\): the omitted Poisson
terms are bounded by a constant times
\((u+a)^{-3/2}e^{-c/(u+a)}\) when \(u+a\) is small, and by a uniform
constant on the rest of \(0<u<1\). Their integral against \(u^{\alpha-1}\)
is finite uniformly.

Substitute \(u=av\) in the principal integral. Replacing its upper limit
\(1/a\) by infinity changes the result by \(O(1)\), since
\(\alpha<3/2\). Euler's beta integral then gives
\[
 \boxed{
 V_{\mathcal G}(L)
 =c_\alpha\pi^3 2^{-\alpha}L^{6-2\alpha}
 \left[
 B(\alpha,\tfrac32-\alpha)
 +\eta\,\Re\!\left\{
 (2L^2)^{-i\omega}
 B(\alpha+i\omega,\tfrac32-\alpha-i\omega)\right\}
 \right]+O(L^3).}
 \tag{TP44}
\]
The beta integral conditions are met because both real parts are positive.
The complex beta coefficient is nonzero: its two gamma numerator factors
have no zeros and its denominator is \(\Gamma(3/2)\).
The beta integral and this zero-free gamma fact were checked directly at
[NIST DLMF 5.12.1 and 5.12.3](https://dlmf.nist.gov/5.12)
and [DLMF 5.2(i)](https://dlmf.nist.gov/5.2).

The leading bracket in TP44 stays positive, since the modulus of the complex
beta integral is at most its positive real counterpart and \(\eta<1\).
It is nonconstant and periodic in \(\log L\). Thus no fixed positive
pure-power amplitude exists for this covariance. For instance
\(\alpha=3/4\) places the power of \(\sqrt{V_{\mathcal G}}\) at \(9/4\),
inside the target scaling range, while leaving the amplitude oscillatory.

This new comparison is used only to test the logical strength of the
simultaneous spatial and spectral radius identities, the exponentially
accurate center separation, and the RMS consistency. It is not a
counterexample to the original Ising problem. The extra information needed
to exclude this behavior must use properties of that exact model beyond
TP3.

## 8. Remaining estimate and verification record

The useful new reduction of the scalar problem is now explicit:
the Gaussian center and all of its physical derivatives cost only
\(e^{-cL^2}\), while the actual residual is
\(\operatorname{Var}_{\nu_L}T_L-E_{\nu_L}T_L\).
The all-ratio bounds, positive exponential moments, and TP10 restrict that
residual but do not prove its weighted integrability or enough signed
cancellation for a constant amplitude.

If a scalar amplitude is obtained from this route, TP41 transfers it to the
already fixed radial-autocorrelation reference. It does not supply angular
isotropy, full field-law uniqueness, a non-Gaussian witness, clustering,
off-diagonal regularity, or special-conformal covariance. Those remain the
original problem's independent requirements.

The derivations are analytic and do not use a fitted critical parameter or
a numerical covariance. No old checker was rerun. A nonauthor review should
check in particular: the nonnegative alias step TP14--TP16, the factor of
two in TP19, the third power in TP26, and the radial condition and gamma
factor in TP35. The DLMF read checks the special-function identities used in
TP44; it is not a proof of a critical-model estimate.

Read identities at the local batch-04 publication are:

| Fully read own source | Git blob | SHA256 |
| --- | --- | --- |
| ENTRY.md | c411bc3b5a7f939a50d693eaf7897f673f6dc794 | 471b2d52640ec38dbb82e64e6c6eefd8a5f4031ec5de36b70b9b58c6d0868b0e |
| input/problem.md | 30a1064c0386821a8a3653fa52eb0e8791b92a76 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 |
| input/README.md | ae0f26ac702bcf51efb3c8ceb0fb68e19135efc8 | 0bfd120b79892c607e5faab144f4ba86888522cf0c81abeeaf0bad13ec1c9238 |
| retained-scale-curvature.md | bab269c5f52f72b9d95ba7b04d0d0f6a11fff5bd | 21a6cb3c8fdf99a6aeeb369ba61b9cf767d2c49593a7e89a4f1b9e367ef8ac32 |
| curvature-batch-02.md | 315179bcacbc349ab591648ecab7b11cc0d6ad59 | 75fee78c6ba3e3609e6354988a54176f3b3e8ff9500e792c38bd8727a70d5f58 |
| output/batch-04.md | d8ecce9a8af9c2f5408e05bc901edff91f45d35a | 515e1df2517071bedfb309c9b2585c8905b5d815fc3e22c6584055aaaebbd45e |

Remote peer intake is fixed at b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9.
The complete scale-density proof was read; the growing-scale proof was read
only through the scope specified in Section 1. Its unneeded critical sliding
ancestry was not independently re-audited or promoted into a new assumption.
