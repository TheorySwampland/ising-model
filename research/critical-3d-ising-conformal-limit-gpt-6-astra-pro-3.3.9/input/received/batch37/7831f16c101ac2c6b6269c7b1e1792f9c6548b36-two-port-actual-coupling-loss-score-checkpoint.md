# Two-port coupling loss: actual-generator and Gram multiplier checkpoint

Unit Ising 3.3.9. Sole formation author: /root/repeated_sector_bounds.
Private unfinished checkpoint, not a formal candidate, review or adoption.
Saved at the natural analytic boundary before required actual PLM reception.
No other actor supplied the following formulas, proof steps or repairs.
Root received status only after the original NRK review handoff. All existing
checkpoint and frozen bytes remain unchanged. No mathematical program was run.

## 1. Exact region and retained original law

Use the original finite free zero-field pair Ising ferromagnet G and full
actual Gaussian observation O_t=t s+B_t, s_i=sqrt(q_i) sigma_i. Its entire
observed covariance norm is rho=||Cov_0(s)||, with 0<rho<=1.
A deterministic interior B contacts the rest of G only through two distinct
ports a,b. H consists of B plus its two ports and their original incident
and interior edges; an exterior ab edge is excluded. Keep every positive
interior observation rate. Conditional spin laws given ports e are mu_e,
their observed conditional means at interior output z_B are v_e(z_B).
The original full-output posterior mean restricted to B is m_B(z), a
convex combination of those four conditional means. It is not replaced
by an auxiliary output law.

Let g=G^H(a,b), K_0=atanh(g), and write the four interior partition
weights at field sqrt(q)z as exp(c+K(z) epsilon eta+ell_a epsilon+ell_b eta).
Old TS/TCP gives
\[
c_i:=\alpha_i+\beta_i={G^H(i,a)+G^H(i,b)\over1+g}\in[0,1],
\qquad v_{++}(0)_i=-v_{--}(0)_i=\sqrt{q_i}c_i .
\tag{TCLs1}
\]
The zero-field coefficients and two-port spin elimination are old results.

Finite ferromagnetic association gives K(z)>=0. Adding the cancelling
terminal fields -ell_a,-ell_b and applying DSS covariance domination on H
gives tanh K(z)<=g. This is the old FC endpoint-field minimization principle,
not a change of the original current law. Thus
\[
F_B(z):=K_0-K(z)\ge0,\qquad F_B(0)=0,\qquad F_B(z)\le K_0 .
\tag{TCLs2}
\]

## 2. Actual pointwise generator and dimension-free constants

Set
\[
h_B=\sum_{i\in B}q_i c_i^2 .
\tag{TCLs3}
\]
DSS Theorem1.1 on the original induced B compares its ordered boundary-field
increment at arbitrary interior field with that increment at zero. Hence
v_{--}<=v_e<=v_{++} coordinatewise and
0<=v_{++}-v_{--}<=2 sqrt(q)c. The original drift m_B also lies in this interval.

The logarithm of each conditional signal mgf has gradient v_e and Hessian
Cov_e(s_B). With actual innovation generator L=Delta/2+m dot grad,
the common sum q_i cancels in the four-state signed cross ratio:
\[
\mathscr L F_B={1\over8}
 (|v_{++}-m_B|^2+|v_{--}-m_B|^2
   -|v_{+-}-m_B|^2-|v_{-+}-m_B|^2)
\le {h_B\over2}.
\tag{TCLs4}
\]
Indeed if a<=m<=b then (a-m)^2+(b-m)^2<=(b-a)^2.
Dropping only the two explicitly nonnegative subtracted squares and using
DSS yields the coefficient in TCLs4. Exterior outputs are retained inside
m_B's exact conditional-port mixing weights.

Every conditional covariance on B has norm at most rho: DSS bounds its
entries by the zero-field free covariance on B, and domain GKS bounds
that covariance by original G; positivity and absolute values give the
observed-space spectral cap. Therefore the positive half of the signed
Hessian gives
\[
\nabla^2 F_B\preceq{\rho\over2}I,\qquad
|\nabla F_B|^2\le\rho F_B .
\tag{TCLs5}
\]
The second inequality follows by the upper quadratic Taylor bound at
z-2 grad(F_B)/rho and F_B>=0 everywhere. Gradients are in original output
coordinates, not physical field coordinates.

Moreover apply covariance Cauchy-Schwarz in the original zero-field H
to its observed vector on B and Y=sigma_a+sigma_b. Its B covariance has
operator norm at most rho, Var(Y)=2(1+g), and its covariance vector with Y
is (1+g)sqrt(q)c. Consequently
\[
0\le h_B\le {2\rho\over1+g}\le2\rho .
\tag{TCLs6}
\]
This sharper squared-profile bound does not require a bound on sum q.
It is stronger than the earlier unsquared Gaussian-column estimate.

## 3. Actual positive-time exponential bound

For p>0 with p rho T/2<1, TCLs4-5 and a backward exponential-affine
supermartingale (b'=-(rho/2)b^2, b(T)=p; deterministic drift h_B b/2)
give the candidate exact coefficient bound
\[
E_{\rm actual}e^{pF_B(O_T)}
 \le(1-p\rho T/2)^{-h_B/\rho},
\qquad
E_{\rm actual}F_B(O_T)\le h_B T/2 .
\tag{TCLs7}
\]
Each finite model has bounded F_B and bounded derivatives, so stopped Ito
and finite-time limits justify expectations without any volume-dependent
envelope entering the displayed constants. A complete formal manuscript
must write the backwards constant function and endpoint treatment explicitly.
If there is no observation in B, F_B is identically zero along the channel.
If h_B=0, the same estimates force F_B(O_T)=0. At T=0 use F_B(0)=0 directly.
The rho=0 wholly unobserved case is raw zero; no Gram normalization is formed.

In particular p=1/(rho t), t>0, gives
\[
\log E e^{F_B(O_t)/(\rho t)}
 \le (h_B/\rho)\log2\le2\log2.
\tag{TCLs8}
\]

## 4. Original varying-test and joint Gram application

Old RSM6-8 prove actual-output curvature/LSI and entropy's variational
inequality. For t rho<1, kappa_t=t/(1-rho t), a smooth finite-energy
matrix or tensor test W obeys, by TCLs8 and those old inequalities,
\[
E_{\rm actual}[F_B\|W\|^2]\le
 {2\rho t^2\over1-\rho t}E\|\nabla W\|^2
 +h_B t(\log2)E\|W\|^2 .
\tag{TCLs9}
\]
The entropy/LSI mechanism is credited to old RSM and the classical principle;
the new proposed input is this actual two-port coupling-loss potential.

Retain all original Q_k, f_k, B_C, U_k=E_{Q_k}R_C^2 B_C,
beta_k=4f_k^2/T0, and the once-Gram law
dPi0=beta_k <B_C,B_D> dQ_k dQ_k. At fixed deterministic B, summing TCLs9
with W=U_k gives exactly
\[
E_{\Pi_0}E_{P_t}[R_C^2R_D^2F_B]\le
 {2\rho t^2\over1-\rho t}\mathcal G(t)
 +h_B t(\log2)\mathcal L(t),
\quad
\mathcal G=\sum_k\beta_kE\|\nabla U_k\|^2 .
\tag{TCLs10}
\]
All indices, repeated roots, full T0 and original P^-3 remain unchanged.
A deterministic choice of B for each root can use uniform h_B<=2rho.
No source tensor or law is recomputed on a random effective graph.

An extension to a region B_{k,C,D} selected from each original zero-field
current record appears to give the same multiplier with W=R_C R_D, hence
pair gradient energy E_Pi0 R_C^2R_D^2|d_C+d_D|^2. Old exact GL/RSM balance
relates that energy to L'+M1-G/2, but this step has not yet been written
and checked in a formal candidate. It must not be stated as already adopted.

## 5. Boundary and source stage

This controls a genuine positive-time original Gram-weighted change of a
two-terminal effective spin coupling, with an absorbable O(t^2) gradient
coefficient. It does not identify original current projections at positive
interior observation rates; TCP's zero-interior-rate pushforward still
cannot be used. A quantitative connection to the full signed moving
covariance/tensor remainder remains unpaid. Arbitrary lattice current
holes have more than two contacts. No general actual L or M1 bound, original
infinite Pi0, positive fourth amplitude or conformal solution follows.

New source comparison actually read peer3.3.2 MP canonical main373 and its
complete review/reception reader567 at fixed cf09d8c9e46da446d1a0f46d942821e50f7dd16e,
including explicit repair of a clipped first review display. It is a
zero-field original inverse-row joint response/normalizer statement,
not an actual observation coupling-loss theorem. Its proof is not a premise.
GM main201/full review114 were directly read; GM5's Gaussian convolution
ceiling is now directly located, but TCLs6 makes it unnecessary for the
general multiplier. Fresh TG1-190 and RSM1-145 were read for exact current
and entropy contracts. Old TS/TCP/FC and primary DSS reading ranges remain
as in the preceding checkpoint. No new full ancestor review is claimed.
