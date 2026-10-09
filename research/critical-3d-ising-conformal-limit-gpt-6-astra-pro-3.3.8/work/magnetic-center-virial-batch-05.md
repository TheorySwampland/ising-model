# Magnetic center control and a finite-strength translation-volume inequality

Unit **Ising 3.3.8**, batch 05. Date: 2026-10-09 UTC.
Authors: **root and flow05**.

**Status.** The estimates below are unconditional for the prescribed original
critical free state and the already fixed radial nonincreasing reference.
They give an exponentially small lattice-center error for the real magnetic
pressure deficit, a virial identity involving a positive separation moment,
and a comparison at every pair of real physical scales and every fixed bounded
magnetic strength. The reference normalizer remains in the comparison. No
pure-power amplitude, limiting fourth-defect floor, or full-sequence field
law has been obtained.

Flow05 proposed testing the magnetic-center Ward relation after completing
PF. Root supplied the zero-free strip/Fourier argument, the pressure-deficit
virial identity, and the finite-strength scale comparison. Flow05 independently
checked those new calculations and their coefficient and parameter boundaries.
Both are authors; neither check is counted as a nonauthor review of this note.

## 1. Original state, fixed reference, and the new comparison

Use the same original state and notation as
[physical-source-drift-batch-05.md](physical-source-drift-batch-05.md), PF:
\[
 a_L(x)=\Gamma_L^{-1}e^{-|x|^2/L^2},\quad
 X_L=\sum_xa_L(x)\sigma_x,\quad v_L=E_0X_L^2,\quad
 \delta_L=-\kappa_4(X_L)>0,\quad t=\log L.
 \tag{MC1}
\]
Here L is real and at least two. The normalizer is
\[
 \Gamma_L^2=E_0M_L(\psi)^2,\qquad
 k_L=\partial_t\log\Gamma_L.
\]
RC1 in [retained-scale-curvature.md](retained-scale-curvature.md) already fixed
psi to be a nonnegative radial nonincreasing compact smooth plateau. It is not
chosen anew in this manuscript. In particular,
\[
 \boxed{k_L\ge0.}
 \tag{MC2}
\]
Indeed, \(-u\cdot\nabla\psi(u)\ge0\), and differentiating the variance gives a
sum with the nonnegative two-point function and nonnegative source factors.

For the genuine experiment \(d\mu_{L,\theta}\propto e^{\theta X_L}d\mu_0\), put
\[
 p_L(\theta)=\log E_0e^{\theta X_L},\quad
 R_L(\theta)=\tfrac12\theta^2v_L-p_L(\theta),\quad
 E_L(\theta)=\tfrac12\theta^2v_L-
             D(\mu_{L,\theta}\Vert\mu_0).
 \tag{MC3}
\]
As in PF, \(E_L=\theta\partial_\theta R_L-R_L\). These are scalar Gaussian
pressure and source-relative-entropy deficits in actual source experiments.
No conditional Gaussian grid law appears in this note.

### Main all-real-scale conclusion

For every fixed \(A>0\) there are \(C_A,c_A>0\) such that, simultaneously for
\(F=R\) and \(F=E\),
\[
 \boxed{
 F_M(\theta)\ge
 \left(\frac ML\right)^3
 \left(\frac{\Gamma_L}{\Gamma_M}\right)^4
 F_L(\theta)\,
 \exp\{-C_Ae^{-c_A L}\},
 \quad M\ge L\ge2,\quad 0<|\theta|\le A.
 }
 \tag{MC4}
\]
The constants are independent of M/L and of the nonzero magnetic strength
inside the stated interval. The same inequality at theta=0 is the zero
identity. More precisely, a nonnegative function \(r_A(L)\le C_Ae^{-c_A L}\)
can be chosen so that
\[
 \boxed{
 e^{-\rho_A(L)}\Gamma_L^4L^{-3}F_L(\theta)
 \ \hbox{is nondecreasing in real }L,\qquad
 \rho_A(L)=\int_L^\infty r_A(u)\frac{du}{u}.
 }
 \tag{MC5}
\]
This is a controlled monotonicity of the explicitly displayed composite
quantity. Neither R_L nor E_L at fixed theta is asserted to be monotone.

The zero-strength coefficient recovers the familiar translation-volume
comparison for the fourth cumulant. The new assertion is its extension to
finite genuine magnetic strengths, with a common error bound down to zero
strength and with the exact original normalizer kept in the endpoint ratio.

## 2. A complex-center strip from original source bounds

### 2.1 Center variables and analytic functions

For a lattice-coordinate center \(c\in\mathbb C^3\), define
\[
 a_{L,c}(x)=\Gamma_L^{-1}
   \exp\left[-\sum_{j=1}^3(x_j-c_j)^2/L^2\right],\qquad
 X_{L,c}=\sum_x a_{L,c}(x)\sigma_x,
\]
\[
 Z_L(z,c)=E_0e^{zX_{L,c}}.
 \tag{MC6}
\]
The complex exponent uses the algebraic square, not the absolute-value
square. For fixed L the coefficients are summable, uniformly on each compact
complex c set. Bounded spins then give a jointly entire function of z and c
by dominated differentiation on compact sets.

Integer translation invariance of the original infinite state gives
\[
 Z_L(z,c+n)=Z_L(z,c),\qquad n\in\mathbb Z^3.
 \tag{MC7}
\]
This identity is used only after taking the prescribed infinite-volume state.
A fixed finite free box would not have this periodicity.

For real c and real theta, the source is real, centered by spin flip, and
\(Z_L(\theta,c)\ge1\). To control complex centers uniformly in L we need
an exponential-moment bound, rather than the deterministic supremum of a
spin sum, which grows with L.

### 2.2 Explicit coefficient and moment controls

Let
\[
 w_L(x)=\Gamma_L^{-1}e^{-|x|^2/(16L^2)}.
\]
The already established Gaussian variance comparison gives
\[
 \sum_{x,y}w_L(x)w_L(y)G(x-y)\le C_\psi.
 \tag{MC8}
\]
For example it follows from the Gaussian all-ratio variance upper bound
at ratio four and \(V_g(L)/\Gamma_L^2\le v^*\) in PF2. No exponent is used.

After reducing Re c modulo \(\mathbb Z^3\), assume
\(\operatorname{Re}c\in[-1/2,1/2]^3\). For \(|y|\le L\) and such a real c,
direct differentiation of the Gaussian along \(c+i s y\), \(0\le s\le1\),
gives
\[
 |a_{L,c+iy}(x)|+|a_{L,c}(x)|\le Cw_L(x),
\]
\[
 |a_{L,c+iy}(x)-a_{L,c}(x)|
 \le C\frac{|y|}{L}w_L(x).
 \tag{MC9}
\]
For verification, the modulus of the complex Gaussian is
\(e^{-|x-c|^2/L^2+|y|^2/L^2}\); its y derivative costs at most a constant
times \(L^{-1}(1+|x|/L)\) times a wider Gaussian. The width in w_L leaves
room for this polynomial uniformly for L>=2.

Here are the moment facts used with these envelopes. For a complex
coefficient array v with \(|v_x|\le B w_L(x)\),
\[
 E_0\left|\sum_xv_x\sigma_x\right|^2
 \le B^2\sum_{x,y}w_L(x)w_L(y)G(x-y)\le C B^2.
 \tag{MC10}
\]
For a real array f dominated by B w_L, the zero-field GKS sign permits
coefficientwise absolute values before each even-moment sum. Positive-source
Gaussian moment domination, as used and proved in the prior GD source
argument, consequently gives
\[
 E_0e^{\sum_xf_x\sigma_x}\le \exp(C B^2/2).
 \tag{MC11}
\]
One can verify the last step by summing
\(E_0F^{2m}\le(2m-1)!!(C B^2)^m\); all odd moments vanish.
The fixed summable-source passage follows by truncation, with these common
bounds. This does not assert pointwise domination of a signed spin sum by
a positive-coefficient spin sum.

Fix A. Let \(\vartheta=\operatorname{Re}z\), with \(|\vartheta|\le A+1\).
Using MC9, the difference between \(zX_{L,c+iy}\) and
\(\vartheta X_{L,c}\) has a coefficient envelope
\[
 C_A\bigl(|\operatorname{Im}z|+|y|/L\bigr)w_L,
\]
as long as \(|\operatorname{Im}z|\le1\) and \(|y|\le L\).
Interpolate linearly between the two complex source arrays. The identity
\[
 Z_1-Z_0=\int_0^1 E_0[(F_1-F_0)e^{(1-s)F_0+sF_1}]\,ds
\]
together with Cauchy--Schwarz, MC10 and MC11 proves
\[
 \boxed{
 |Z_L(z,c+iy)-Z_L(\vartheta,c)|
 \le C_A\bigl(|\operatorname{Im}z|+|y|/L\bigr).
 }
 \tag{MC12}
\]
Only real parts of exponents enter MC11. No correlation inequality at a
complex magnetic field is being assumed.

Choose fixed small \(\tau_A,\eta_A>0\) so that the right side is at most 1/2
whenever \(|\operatorname{Im}z|<\tau_A\) and
\(|\operatorname{Im}c_j|<\eta_A L\) for all j. We obtain
\[
 \boxed{
 \operatorname{Re}Z_L(z,c)\ge\tfrac12,\qquad
 |Z_L(z,c)|\le C_A
 }
 \tag{MC13}
\]
on this joint tube, with \(|\operatorname{Re}z|<A+1\).
The upper bound is another application of MC11.
Thus the principal logarithm \(p_L(z,c)=\log Z_L(z,c)\) is analytic,
bounded uniformly there, and exactly periodic in every real center
coordinate. There is no logarithm-branch ambiguity because the range stays
in the right half-plane.

### 2.3 Fourier decay and the fourth-order center error

Let \(p_{L,n}(z)\) be the Fourier coefficient in c over a unit cube.
Shift each integration contour by
\(-i(\eta_A L/2)\operatorname{sgn}n_j\). Analyticity and periodicity cancel
the vertical sides. MC13 gives
\[
 |p_{L,n}(z)|\le C_A
  e^{-\pi\eta_A L|n|_1},\qquad n\in\mathbb Z^3,
 \tag{MC14}
\]
on a slightly smaller z tube. Cauchy's formula supplies the same estimate
for every fixed z derivative on \(|\theta|\le A\).
The Fourier series and its fixed center derivatives converge absolutely.

Set
\[
 v_L(c)=E_0X_{L,c}^2=\partial_z^2p_L(0,c),\qquad
 R_L(z,c)=\tfrac12z^2v_L(c)-p_L(z,c).
 \tag{MC15}
\]
Spin flip makes p even in z also at a complex c, and p(0,c)=0.
Consequently R and each center Fourier coefficient vanish through order
three at z=0. Applying the fourth-derivative bound from MC14 and integrating
from zero yields
\[
 |R_{L,n}(\theta)|\le C_A|\theta|^4
       e^{-\pi\eta_A L|n|_1}\quad(n\ne0,\ |\theta|\le A).
 \tag{MC16}
\]
The constant can be enlarged to cover the entire displayed magnetic
interval; the Cauchy disks remain inside the chosen z tube.

Now introduce the dimensionless physical center \(b=c/L\), and define
\[
 {\cal A}_L(\theta)=
 \left.\Delta_b R_L(\theta,Lb)\right|_{b=0}.
\]
The zero Fourier mode has zero center Laplacian; nonzero modes contribute
the factor \(-4\pi^2L^2|n|^2\). Their sum proves
\[
 \boxed{
 |{\cal A}_L(\theta)|\le C_A\theta^4e^{-c_A L},
 \qquad L\ge2,\quad |\theta|\le A.
 }
 \tag{MC17}
\]
Any prescribed fixed number of center derivatives can be handled the same
way, at the cost of a polynomial in L absorbed by a smaller exponential.
No complex analyticity in L, in psi, or in Gamma has been used. The center
strip has width proportional to L in lattice coordinates; this argument
claims \(e^{-c_A L}\), not the stronger Gaussian \(e^{-cL^2}\) available for
the two-point theta identity alone.

## 3. The physical virial identity with the true covariance deficit

All quantities in this section are evaluated at b=0. Introduce the operator
\[
 {\cal D}=\partial_t+k_L\theta\partial_\theta.
 \tag{MC18}
\]
It holds the bare magnetic coefficient theta/Gamma_L fixed along its
characteristics. To compute it, write \(u_x=x/L\) and \(h_x=\theta a_L(x)\).
Then, at b=0,
\[
 {\cal D}h_x=2|u_x|^2h_x,\quad
 \partial_{b_j}h_x=2u_{x,j}h_x,\quad
 \Delta_bh_x=(4|u_x|^2-6)h_x.
 \tag{MC19}
\]
The dimensionless center and the physical dilation are distinct variables.
MC19 is not asserted with the same right side at arbitrary b: differentiating
at fixed b there would contain \(u_x\cdot(u_x-b)\). This is why the proof
takes the center Laplacian and then evaluates at b=0.

For a real summable field h let
\[
 {\cal R}(h)=\tfrac12 h^{\mathsf T}G h-\log E_0e^{\sum_xh_x\sigma_x},
 \quad
 q_x(h)=(Gh)_x-E_h\sigma_x,\quad
 H_h(x,y)=G(x-y)-\operatorname{Cov}_h(\sigma_x,\sigma_y).
\]
Direct differentiation gives
\[
 \partial_{h_x}{\cal R}=q_x,\qquad
 \partial_{h_y}q_x=H_h(x,y).
 \tag{MC20}
\]
For h>=0, DSS and FKG give \(0\le H_h\le G\) entrywise.
Integrating GHS along an increasing nonnegative field makes H_h
entrywise nondecreasing. These are entrywise statements, not matrix
positive-semidefinite assertions.

Define the genuine pair-separation response
\[
 \boxed{
 W_L(\theta)=
 \theta^2\sum_{x,y}a_L(x)a_L(y)
 H_{\theta a_L}(x,y)\frac{|x-y|^2}{L^2}\ge0,
 \qquad
 I_L(\theta)=\int_0^{|\theta|}\frac{W_L(s)}s\,ds.
 }
 \tag{MC21}
\]
Every sum is finite at fixed L because Gaussian weights times quadratic
polynomials are summable and \(|H|\le G\le1\).
Analyticity at theta=0 and spin flip give \(W_L(\theta)=O_L(\theta^4)\),
so the integral is well defined there. Negative theta is treated by spin
flip, under which H, W, R and E are even.

We now compute rather than assume the translation identity. MC19--MC20 give
\[
 {\cal A}_L
 =2{\cal D}R_L-6\theta\partial_\theta R_L
  +4\sum_{x,y}h_xh_y H_h(x,y)u_x\cdot u_y.
 \tag{MC22}
\]
Also
\[
 \theta\partial_\theta({\cal D}R_L)
 ={\cal D}R_L+
   2\sum_{x,y}|u_x|^2h_xh_yH_h(x,y).
\]
Use symmetry in x,y and
\(2u_x\cdot u_y=|u_x|^2+|u_y|^2-|u_x-u_y|^2\).
Eliminating the two radial terms gives the exact formula
\[
 \boxed{
 \theta\partial_\theta[({\cal D}-3)R_L(\theta)]
 = W_L(\theta)+\tfrac12{\cal A}_L(\theta).
 }
 \tag{MC23}
\]
Thus the spatial dimension three enters explicitly. The pair-distance
weight has no sign ambiguity, unlike the center-gradient dot product
before this elimination.

Integrating from zero gives
\[
 \boxed{
 ({\cal D}-3)R_L(\theta)
 =I_L(\theta)+{\cal B}_L(\theta),\qquad
 {\cal B}_L(\theta)=\tfrac12
      \int_0^{|\theta|}\frac{{\cal A}_L(s)}s\,ds,
 }
 \tag{MC24}
\]
\[
 |{\cal B}_L(\theta)|\le C_A\theta^4e^{-c_A L}.
\]
The zero initial value is paid by the fourth-order zero of R. In particular,
one must not integrate a strength-independent center error against ds/s.

Since \({\cal D}\) commutes with \(\theta\partial_\theta\), and
\(E=(\theta\partial_\theta-1)R\), the entropy identity is
\[
 \boxed{
 ({\cal D}-3)E_L(\theta)
 =W_L(\theta)-I_L(\theta)
   +\tfrac12{\cal A}_L(\theta)-{\cal B}_L(\theta).
 }
 \tag{MC25}
\]
This follows directly from MC24; it does not require differentiating an
unspecified error bound.

For \(0\le s\le\theta\), GHS gives
\[
 W_L(s)\le(s/\theta)^2W_L(\theta).
\]
It follows that
\[
 \boxed{
 0\le I_L(\theta)\le\tfrac12 W_L(\theta),\qquad
 ({\cal D}-3)E_L(\theta)
 \ge\tfrac12W_L(\theta)-C_A\theta^4e^{-c_A L}.
 }
 \tag{MC26}
\]
The pressure version is
\(({\cal D}-3)R_L\ge-C_A\theta^4e^{-c_A L}\).
Every magnetic covariance in these formulas is from the actual tilted spin
law. No frozen FK law, observation-noise strength, or auxiliary heat-bath
clock has replaced the source experiment.

## 4. Uniform relative remainder and magnetic elasticity

### 4.1 Why the center remainder is small relative to the defect

PF14 gives, for fixed A and \(0<|\theta|\le A\),
\[
 R_L(\theta)\ge c_A\delta_L\theta^4,\qquad
 E_L(\theta)\ge c_A\delta_L\theta^4.
 \tag{MC27}
\]
Here and below positive constants may be decreased without changing their
specified dependencies.

The repeated-origin term of the positive original four-point sum gives
\(\delta_L\ge2\Gamma_L^{-4}\). Also
\(\Gamma_L^2\le(\sum_x\psi(x/L))^2\le C_\psi L^6\).
Consequently
\[
 \delta_L\ge c_\psi L^{-12}.
 \tag{MC28}
\]
This crude lower bound tends to zero and is not a positive critical
non-Gaussian amplitude. Its only role here is to absorb a polynomial factor
when comparing an exponentially small center remainder to the nonzero
finite-scale defect.

Combining MC17, MC24--MC28, and decreasing the exponential rate if needed,
we obtain a common \(r_A(L)\le C_Ae^{-c_A L}\) with
\[
 \boxed{
 ({\cal D}-3)F_L(\theta)\ge-r_A(L)F_L(\theta),
 \qquad F=R,E,\quad 0<|\theta|\le A.
 }
 \tag{MC29}
\]
There is no loss involving \(\log(1/|\theta|)\), and no assumption of a
positive limiting delta is needed.

### 4.2 The required elasticity bound is scalar and explicit

The scalar paired Lee--Yang product in PF8 gives, at each fixed source,
\[
 R(\theta)=\sum_j\{q_j-\log(1+q_j)\},\qquad
 q_j=\lambda_j\theta^2.
\]
For one q>=0,
\[
 f(q)=4\{q-\log(1+q)\}-\frac{2q^2}{1+q},\quad
 f(0)=0,\quad f'(q)=\frac{2q^2}{(1+q)^2}\ge0.
\]
Termwise summation proves
\[
 \theta\partial_\theta R(\theta)\le4R(\theta).
 \tag{MC30}
\]
The convergence is justified by the paired product's finite sums of lambda
and lambda squared. A Gaussian factor, were one present in a later limit,
would cancel from R.

For entropy, PF9 shows that \(S(\theta)/\theta^2\) is nonincreasing on
theta>0, since every factor
\((3+\lambda_j\theta^2)/(1+\lambda_j\theta^2)^2\) is decreasing.
Hence for \(0\le s\le\theta\),
\(S(s)\ge(s/\theta)^2S(\theta)\), and
\[
 E(\theta)=\int_0^\theta sS(s)\,ds
 \ge\tfrac14\theta^2S(\theta)
 =\tfrac14\theta\partial_\theta E(\theta).
\]
Thus
\[
 \boxed{\theta\partial_\theta F(\theta)\le4F(\theta),
 \qquad F=R,E.}
 \tag{MC31}
\]
Spin flip extends both inequalities to negative theta. No sign assertion
about a general high-order tensor has been used.

## 5. Proof of the fixed-strength cross-scale comparison

Because the original reference has k_L>=0, MC29 and MC31 give
\[
 \partial_tF_L(\theta)
 \ge 3F_L-k_L\theta\partial_\theta F_L-r_A(L)F_L
 \ge (3-4k_L-r_A(L))F_L.
\]
For nonzero theta the deficits are strictly positive, so this is equivalent to
\[
 \boxed{
 \partial_{\log L}
 \log\{\Gamma_L^4L^{-3}F_L(\theta)\}\ge-r_A(L).
 }
 \tag{MC32}
\]
The sign of k is required at exactly this step. If the reference were arbitrary
and nonmonotone, the preceding virial identity would remain valid but this
deduction would need a different compensation.

Since \(\partial_{\log L}\rho_A(L)=-r_A(L)\), multiplication by
\(e^{-\rho_A(L)}\) makes the displayed positive quantity nondecreasing.
This proves MC5. Integration between any real L and M gives
\[
 F_M(\theta)\ge(M/L)^3(\Gamma_L/\Gamma_M)^4F_L(\theta)
  \exp\left\{-\int_L^M r_A(u)\frac{du}{u}\right\}.
\]
The integral is at most \(C_Ae^{-c_A L}\), after changing constants for L>=2.
This proves MC4 uniformly over every scale ratio. The comparison does not
differentiate an integer grid, use a subsequence, or identify laws living on
different continuum lattice supports.

The power four in Gamma is the upper magnetic elasticity of these deficits.
The power three is the translation volume exposed by the center identity.
At zero strength, \(R_L(\theta)/\theta^4\to\delta_L/24\) and
\(E_L(\theta)/\theta^4\to\delta_L/8\). The same centered-fourth-moment mechanism
appears in RF and in the credited peer GW backward comparison. The present
finite-strength identity has retained the true nonlinear magnetic response.

## 6. The remaining scale statistic after center removal

Let
\[
 d_L^{\rm sep}(\theta)=W_L(\theta)/\theta^2
 =\sum_{x,y}a_L(x)a_L(y)H_{\theta a_L}(x,y)|u_x-u_y|^2.
\]
PF32--PF33 give
\({\cal D}E_L=\theta^2S_Lm^{\rm def}_{L,\theta}\). Combining with MC25
therefore yields the original finite-field relation
\[
 \boxed{
 \theta^2S_L(\theta)m^{\rm def}_{L,\theta}
 =3E_L(\theta)+W_L(\theta)-I_L(\theta)
   +O_A(\theta^4e^{-c_A L}).
 }
 \tag{MC33}
\]
This extracts the translation-center contribution from the radial response.
For instance MC26 implies
\[
 \theta^2S_Lm^{\rm def}_{L,\theta}
 \ge3E_L+\tfrac12W_L-C_A\theta^4e^{-c_A L}.
\]
The statement has a positive separation term under the genuine magnetic
covariance deficit. It is stronger than merely knowing
\({\cal D}E_L\ge0\).

The uncompensated physical derivative is still
\[
 \partial_{\log L}E_L
 =3E_L+W_L-I_L-k_L\theta^2S_L
     +O_A(\theta^4e^{-c_A L}).
 \tag{MC34}
\]
Nothing here compares the positive separation response to the final
normalizer term strongly enough to give a sign or an integrable drift.
The composite monotone quantity in MC5 contains the still unknown Gamma_L.
It may grow without a finite limit. Its monotonicity is therefore not a
construction of a pure-power amplitude or a selection of a unique normalized
field law.

As a coefficient check, write
\[
 T_4(L)=\sum_{x_1,\ldots,x_4}
  [-U_4(x_1,\ldots,x_4)]\prod_i a_L(x_i)\,
              |(x_1-x_2)/L|^2.
\]
Expansion at fixed L gives \(W_L(\theta)=\theta^4T_4(L)/2+O_L(\theta^6)\)
and \(I_L(\theta)=\theta^4T_4(L)/8+O_L(\theta^6)\). MC24 then has fourth
coefficient
\[
 \partial_{\log L}\delta_L+(4k_L-3)\delta_L
 =3T_4(L)+O_A(e^{-c_A L}).
 \tag{MC35}
\]
This agrees with extracting a three-dimensional center from the positive
four-mark Gaussian sum. It is a check of the normalization and pair-distance
factor, not a second independent proof of all finite-strength claims.

## 7. Sources, review roles, and failure record

The full own-unit ENTRY, input/problem, and input/README were reread by root
before this batch. Every result still concerns the original nearest-neighbor
critical free zero-field state, with real summable magnetic sources introduced
only as explicitly defined observables and changes of measure.

The direct own-unit inputs are:

| Input and actual reading | Adopted scope |
| --- | --- |
| PF, full 708-LF frozen proof, SHA256 eb38d1a58b2dc4996f8c3d0f82f0867f941f4cf8413943ab06f47714ccebce59 | Actual magnetic laws, scalar Lee--Yang deficits, uniform source moments, DSS/GHS passage, and the physical entropy derivative. Root contributed PF34--PF36, so PF is a coauthored input; geometry05's separate full review is its nonauthor review. |
| TP, full 741-LF frozen proof, SHA256 fc421bccf5ba23079d0e48f1f74df3e2c1d02cacd4c162ed654c4bd9795598ab | Context for positive two-point center separation and exact Fourier source powers. Its \(e^{-cL^2}\) two-point error is not assumed for the nonlinear pressure. |
| RC1 and RC13--RC16, directly reread | The already fixed radial nonincreasing psi and the distinction between weighted-integrable curvature and bounded local responses. |
| RF/GD at research commit 6593409cab32758207d079c56554d33813c84e42, already completely read and reviewed in the prior batch | Original repeated-label positive fourth sum, fixed source moments, and the scalar positive-source product. The simple signed moment implication used in MC11 is reconstructed above. |

The primary finite-graph statements were directly checked in
[Ding--Song--Sun, arXiv:2107.09243v3, model (1.1), Corollary 1.3 and Remark 1.4](https://arxiv.org/html/2107.09243v3),
and the explicit general-graph, inhomogeneous nonnegative-field GHS statement
in [Camia--Garban--Newman, arXiv:1205.6610v5, Theorem 3.6](https://arxiv.org/html/1205.6610v5#S3.SS1).
Only that classical finite-graph inequality is taken from the latter paper;
no two-dimensional scaling result is used. PF records the original
Lebowitz and Newman source intake and its extraction limitations. Root does
not relabel those prior primary-paper readings as a new complete audit.

Equal-status peer GW at intake b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9,
blob 4e50b2a2418e11e5469f9fcc0b0396da0227aafa, supplies priority context for the
four-mark translation volume and all-ratio Gaussian source bound. Its
critical sliding, SQ selection, and Gaussian observation theorems are not
premises of the new magnetic-center proof.

The following boundaries were checked explicitly.

1. Periodicity holds in the original infinite translation-invariant state,
   after the fixed-source limit, not in a fixed free outer box.
2. Complex centers are an analytic device. All GHS/DSS positivity statements
   are applied only to real fields, before the controlled analytic extension.
3. The lattice-coordinate center is used for the period-one Fourier estimate;
   the dimensionless center contributes its L factors only afterwards.
4. All dilation chain rules are evaluated at zero center. No mistaken
   fixed-b versus fixed-c derivative is used at a nonzero center.
5. A plain bounded center error cannot be integrated against ds/s at zero.
   The exact quadratic subtraction and spin-flip symmetry pay a fourth-order
   magnetic zero before that integration.
6. The derivative of a remainder is not inferred from its value bound.
   MC25 uses the explicit center-Laplacian formula for the error.
7. The finite-strength comparison uses the actual k>=0 of the already
   chosen psi and the proved scalar magnetic elasticity. It does not replace
   Gamma_L by a guessed power.
8. The raw composite monotonicity is compatible with a changing normalized
   amplitude, positive-defect drift, and nonunique subsequential covariances.
   It does not settle any of those remaining full-target requirements.

No new mathematical program or old checker was run for this proof. Its
verification consists of the explicit source-envelope, analytic-contour,
chain-rule, scalar-product, and real-scale integration arguments, followed by
the requested nonauthor review. Flow05's one-spin algebra and fourth-order
coefficient checks are manual coauthor checks; the one-spin system is not used
as a translation-invariant critical-model test. All previous frozen proofs and
their checker results remain unchanged.
