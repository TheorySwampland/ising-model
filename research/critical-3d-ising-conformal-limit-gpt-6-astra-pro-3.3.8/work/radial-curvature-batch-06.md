# Positive transfer spectrum, directional smoothing, and the amplitude boundary

Unit **Ising 3.3.8**. Batch 06. Author: **radius06**.
Date: 2026-10-09 UTC. Remote intake: `ba331f4cfc94aa2237281fbc65d2e5bcce6d911d`.

**Status.** Complete analytic draft, nonauthor review required. Section 2 proves
an original-model positive matrix hierarchy and distance-derivative estimate
for arbitrary signed plane sources. Section 3 applies the hierarchy to the
actual transversely Gaussian-smoothed two-point function, with no center
approximation. Sections 4--6 construct a comparison spin law showing that
coordinate reflection positivity, binary spins, uniform finite energy,
clustering, positive covariance, and an infrared majorant still permit a
nonconstant logarithmically periodic amplitude in the target exponent range.
That law is explicitly excluded from the prescribed nearest-neighbor Ising
model. No original-model pure-power amplitude, sign or summability of the
radial curvature, non-Gaussian scaling gap, or full-sequence field selection is
proved.

The positive-transfer principle and semigroup smoothing are classical tools;
their self-contained specialization below is a usable original-state estimate,
not a claim to have invented reflection positivity. The new scope test improves
the TP05 covariance example by retaining full coordinate reflection positivity
after a binary-spin, finite-energy realization. It diagnoses which proposed
extra inputs still cannot close the scalar amplitude argument.

## 1. Fixed target and inherited scalar obstruction

The repository AGENTS.md and the complete ENTRY.md, input/problem.md, and
input/README.md were read. AGENTS2.md was not read. The original target keeps
the fixed critical free state, fixed existential exponent and constant, all
real meshes, strong Schwartz-dual law convergence, every fixed real Schwartz
mixed moment, non-Gaussianity, all OS requirements, smooth separated kernels,
and every finite-image Möbius transformation, including special conformal
transformations. Other units are read-only.

Throughout Sections 1--3, write
\[
 G(x)=E_{\mu_{\beta_c}^{\mathrm f}}\sigma_0\sigma_x,
 \qquad g(u)=e^{-|u|^2},\qquad
 V_g(L)=E\left(\sum_xg(x/L)\sigma_x\right)^2,
\]
\[
 H(L)=\sum_xG(x)e^{-|x|^2/(2L^2)},\qquad
 \nu_L(x)=H(L)^{-1}G(x)e^{-|x|^2/(2L^2)},
 \qquad T_L(x)=|x|^2/(2L^2).
 \tag{RT1}
\]
These are auxiliary observations of the original state. The already fixed
reference normalizer \(\Gamma_\psi\) is unchanged.

The complete [TP05 proof](two-point-scale-response-batch-05.md) and its
[nonauthor review](../msg/review-two-point-scale-response-batch-05.md) were read,
including the radial-reference restriction and the comparison covariance's
declared lack of reflection positivity. Its proved identity is
\[
 \partial_{\log L}^2\log\sqrt{V_g(L)}
 =2\bigl(\operatorname{Var}_{\nu_L}T_L-E_{\nu_L}T_L\bigr)
       +O(e^{-cL^2}).
 \tag{RT2}
\]
The sufficient weighted-integrability condition on the parenthesized quantity
remains unproved. The present investigation does not repeat the already paid
Poisson-center estimate or reinterpret ordinary Laplace convexity as a sign
for the physical logarithmic curvature.

## 2. An original-state positive matrix hierarchy

Fix the first coordinate as the propagation direction and identify its planes
with \(\mathbb Z^2\). For finite real plane sources \(f,h\), define
\[
 C_{f,h}(n)=\sum_{x,y\in\mathbb Z^2}f(x)h(y)G(n,y-x),
 \qquad C_f(n)=C_{f,f}(n),\qquad n=0,1,2,\ldots .
 \tag{RT3}
\]
The sources can have either sign. A positive-source assumption is unnecessary.
Let \(K_n\) denote the kernel \(K_n(x,y)=G(n,y-x)\); matrix inequalities for
these infinite kernels always mean quadratic-form inequalities on finite
sources, and later on \(\ell^1\) sources by approximation.

### Theorem RT1: transfer measure and distance smoothing

For each finite family of plane sources there is a finite positive
matrix-valued measure on \([0,1]\) whose \(n\)-th moment is the matrix of
the corresponding \(C_{f_i,f_j}(n)\). In particular,
\[
 C_f(n)=\int_{[0,1]}\lambda^n\,d\rho_f(\lambda),\qquad \rho_f\ge0,
 \qquad \rho_f([0,1])=C_f(0).
 \tag{RT4}
\]
Here \(0^0=1\). The measure is unique. No density, spectral gap, continuum
Hamiltonian, or concentration near a particular energy is assumed.

Write \(\Delta_nK_n=K_{n+1}-K_n\). For integers \(k\ge1\) and
\(n>m\ge0\), put \(r=n-m\) and
\[
 b_{r,k}=\frac{r^r k^k}{(r+k)^{r+k}}.
 \tag{RT5}
\]
Then the exact original-state matrix inequality is
\[
 \boxed{\quad
 0\preceq(-1)^k\Delta_n^kK_n
       \preceq b_{n-m,k}K_m,
 \qquad
 b_{r,k}\le\left(\frac{k}{er}\right)^k.
 \quad}
 \tag{RT6}
\]
Consequently, uniformly over every transverse displacement \(z\in\mathbb Z^2\),
\[
 \boxed{\quad
 |\Delta_n^kG(n,z)|
 \le b_{n-m,k}G(m,0)
 \le\left(\frac{k}{e(n-m)}\right)^kG(m,0).
 \quad}
 \tag{RT7}
\]
For example, choosing \(m=\lfloor n/2\rfloor\), \(n\ge2\), gives
\[
 |\Delta_n^kG(n,z)|\le(2k/e)^k n^{-k}G(\lfloor n/2\rfloor,0).
 \tag{RT8}
\]
This is a distance gain relative to an actual shorter-distance correlation,
not an absolute bound using an assumed critical exponent.

For two finite signed plane sources, the same theorem gives
\[
 |(-1)^k\Delta_n^k C_{f,h}(n)|
 \le b_{n-m,k}\sqrt{C_f(m)C_h(m)}.
 \tag{RT9}
\]
The sign in RT6 is an operator sign; no sign for each off-diagonal kernel
entry is asserted.

### Proof from the original nearest-neighbor transfer matrix

First restrict the transverse plane to a finite square \(W\), with free
transverse boundary. A plane configuration is
\(\alpha\in\{-1,1\}^W\), and let
\(U_W(\alpha)=\sum_{\{x,y\}\subset W,\,x\sim y}\alpha_x\alpha_y\).
The transfer matrix in the first direction is
\[
 \mathsf T_W(\alpha,\gamma)
 =\exp\left\{\frac{\beta_c}{2}U_W(\alpha)
       +\beta_c\sum_{x\in W}\alpha_x\gamma_x
       +\frac{\beta_c}{2}U_W(\gamma)\right\}.
 \tag{RT10}
\]
It factors as \(\mathsf D_W\mathsf B_W\mathsf D_W\), where
\(\mathsf D_W\) is a positive diagonal matrix and
\[
 \mathsf B_W=
 \bigotimes_{x\in W}
 \begin{pmatrix}e^{\beta_c}&e^{-\beta_c}\\e^{-\beta_c}&e^{\beta_c}\end{pmatrix}.
 \tag{RT11}
\]
Each two-by-two factor has the two strictly positive eigenvalues
\(2\cosh\beta_c\) and \(2\sinh\beta_c\). Thus \(\mathsf T_W\) is
positive definite as an operator. Positivity of its individual entries alone
would not suffice for this conclusion.

Let \(\Lambda_W>0\) be its Perron eigenvalue and \(\varphi_W\) its positive
unit eigenvector. Since \(\mathsf T_W\) is symmetric positive definite,
\(\mathsf P_W=\mathsf T_W/\Lambda_W\) is a positive contraction. A finite
cylinder with free ends has boundary vector
\(b_W(\alpha)=e^{\beta_c U_W(\alpha)/2}\). Sending both end distances to
infinity in its transfer expression projects each end onto \(\varphi_W\).
For the diagonal plane observable \(A_f(\alpha)=\sum_xf(x)\alpha_x\),
the exact infinite-cylinder correlation is therefore
\[
 C^{W}_{f,h}(n)
 =\left\langle A_f\varphi_W,
                  \mathsf P_W^n A_h\varphi_W\right\rangle.
 \tag{RT12}
\]
The spectral resolution of \(\mathsf P_W\) proves the finite-
\(W\) matrix-valued version of RT4.

The passage to the specified state uses free boundaries throughout. Finite
free two-spin correlations increase when ferromagnetic edges or vertices are
added, by the finite-volume GKS correlation monotonicity. Consequently their
limit on any increasing exhausting family of finite regions is the same
supremum. Taking first free-cylinder length and then transverse width is a
cofinal way to compute that supremum. It therefore gives precisely the
two-point function of \(\mu_{\beta_c}^{\mathrm f}\), without replacing the
state by a torus limit, choosing a pure phase, or requiring an unproved
boundary-decay estimate. Linear combinations for signed sources pass after
this finite list of individual two-point limits.

For a finite source family, the total masses of the matrix measures are
uniformly bounded: each diagonal is at most \(\|f_i\|_1^2\), and each
off-diagonal total variation is bounded by the geometric mean of the two
diagonal masses. Compactness on \([0,1]\) gives a weakly convergent
subsequence. Every matrix quadratic form remains a positive measure, and
every monomial moment converges to the required original-state correlation.
Polynomials are dense in \(C[0,1]\), so these moments determine every matrix
entry uniquely. This proves RT4, including the uniqueness and compatibility
for overlapping finite source families. No choice of that spectral subsequence
enters the original correlation or any later field limit.

At finite transverse width, the spectral calculus gives
\[
 (-1)^k\Delta_n^k\mathsf P_W^n
 =\mathsf P_W^n(1-\mathsf P_W)^k.
\]
For \(0\le\lambda\le1\),
\[
 0\le\lambda^n(1-\lambda)^k
 \le b_{n-m,k}\lambda^m.
 \tag{RT13}
\]
Indeed the maximum of \(\lambda^r(1-\lambda)^k\) is achieved at
\(\lambda=r/(r+k)\), giving RT5. The alternative estimate follows from
\(1-\lambda\le-\log\lambda\) and
\(\sup_{u\ge0}e^{-ru}u^k=(k/(er))^k\); endpoint values follow by limits.
Insert RT13 into RT12 and take the just-established state limit. This proves
RT6. Cauchy--Schwarz for its positive quadratic form proves RT9.

Finally \(Q_{n,k}(z)=(-1)^k\Delta_n^kG(n,z)\) is a positive-definite
translation-invariant kernel on the transverse lattice, by RT6. Its two-by-two
principal matrix at \(0,z\) gives \(|Q_{n,k}(z)|\le Q_{n,k}(0)\).
The upper operator bound at a one-site plane source gives
\(Q_{n,k}(0)\le b_{n-m,k}G(m,0)\). This proves RT7--RT8. All assertions
extend to real \(\ell^1\) plane sources by truncation, since each fixed
correlation kernel and each of its fixed finite differences is uniformly
bounded. \(\square\)

Two useful exact consequences are
\[
 0\preceq K_{n+1}\preceq K_n,\qquad
 C_f(n)^2\le C_f(n-1)C_f(n+1)\quad(n\ge1).
 \tag{RT14}
\]
The second follows by Cauchy--Schwarz in RT4. These are classical transfer
constraints now available at the same original state as RT2.

## 3. What the transfer hierarchy does and does not control radially

For every real transverse width \(R>0\), define the original observable
\[
 \mathcal C_R(n)
 =\sum_{z\in\mathbb Z^2}e^{-|z|^2/(2R^2)}G(n,z).
 \tag{RT15}
\]
It has a positive \([0,1]\) moment measure, exactly at the lattice level:
\[
 \mathcal C_R(n)=\int_{[0,1]}\lambda^n\,d\varrho_R(\lambda).
 \tag{RT16}
\]
To see this without a center-sampling error, the transverse Gaussian sequence
\(h_R(z)=e^{-|z|^2/(2R^2)}\) has a strictly positive smooth periodic Fourier
transform, by Gaussian Poisson summation. Its positive square root is smooth
on the fixed torus. Its real even Fourier coefficients form an \(\ell^1\)
source \(f_R\), and Parseval gives
\(\sum_x f_R(x)f_R(x+z)=h_R(z)\). Thus
\(\mathcal C_R(n)=C_{f_R}(n)\), and RT4 applies. This auxiliary square-root
source need not be pointwise nonnegative; RT1 was deliberately proved for
signed sources.

In particular, for every real \(R>0\), all integers \(n>m\ge0\), and every
\(k\ge1\),
\[
 0\le(-1)^k\Delta_n^k\mathcal C_R(n)
 \le b_{n-m,k}\mathcal C_R(m).
 \tag{RT17}
\]
The constants do not depend on \(R\), so the width can be chosen in any
declared way before using this fixed-width inequality. All compared terms in
RT17 nevertheless use that same \(R\).

The isotropic transform appearing in RT2 is the diagonal two-parameter value
\[
 H(L)=\sum_{n\in\mathbb Z}e^{-n^2/(2L^2)}\mathcal C_L(|n|).
 \tag{RT18}
\]
Changing \(L\) here changes the transverse measure \(\varrho_L\) as well as
the longitudinal Gaussian. RT17 does not compare the measures at two
different transverse widths. Treating \(\varrho_L\) as a fixed measure when
differentiating RT18 would discard part of the physical scale derivative.

Even for one fixed source, the continuous transfer interpolation
\(\mathcal C_R(t)=\int_{(0,1]}\lambda^t\,d\varrho_R\), \(t>0\), illustrates
the issue. If it is nonzero, put \(E=-\log\lambda\) under its normalized
tilted measure. Ordinary differentiation gives
\[
 \partial_t^2\log\mathcal C_R(t)=\operatorname{Var}_t E\ge0,
 \qquad
 \partial_{\log t}^2\log\mathcal C_R(t)
 =t^2\operatorname{Var}_t E-tE_tE.
 \tag{RT19}
\]
The latter has no general sign. The real variable in RT19 is a canonical
transfer interpolation, not a newly defined physical mesh or a continuum
correlator. Positivity of transfer energy does not remove the second term.

The following comparison proves that adding this kind of reflection-positive
structure, even with several further original-model properties, cannot alone
establish a pure-power conclusion from RT2.

## 4. A reflection-positive mass mixture with oscillatory amplitude

Everything from this section through Section 6 is a **comparison construction**,
not a modification of the original state. Use different covariance symbols to
keep that distinction explicit.

Let
\[
 \omega_{\mathrm{lat}}(p)=2\sum_{j=1}^3(1-\cos p_j),\qquad
 Q=[-\pi,\pi]^3,
\]
\[
 C_s(x)=\int_Q\frac{e^{ip\cdot x}}{s+\omega_{\mathrm{lat}}(p)}
                       \frac{dp}{(2\pi)^3},\qquad s>0.
 \tag{RT20}
\]
This is the massive lattice Green covariance. Choose parameters
\[
 \frac12<a<1,\qquad 0<\eta<1,\qquad \xi>0,
 \qquad w(s)=s^{-a}[1+\eta\cos(\xi\log s)]\quad(0<s<1).
 \tag{RT21}
\]
Define
\[
 Z=\int_0^1w(s)C_s(0)\,ds,\qquad
 \mathcal G(x)=Z^{-1}\int_0^1w(s)C_s(x)\,ds.
 \tag{RT22}
\]
Here \(Z\) is a scalar normalizing constant for this comparison covariance;
it is unrelated to any original partition function.

### Positivity and reflection positivity

The adjacency operator \(\mathsf A\) of the cubic lattice has norm at most
six. For \(s>0\),
\[
 C_s(x)=\sum_{j\ge0}(s+6)^{-j-1}(\mathsf A^j)_{0,x}>0.
 \tag{RT23}
\]
The sum is norm-convergent and at least one walk reaches every \(x\).
Fourier positivity also gives \(C_s(x)\le C_s(0)\). In dimension three,
\(C_s(0)\le\int_Q\omega_{\mathrm{lat}}(p)^{-1}dp/(2\pi)^3<\infty\),
because the only singularity is comparable to \(|p|^{-2}\). Since \(a<1\),
\(0<Z<\infty\). Thus \(\mathcal G(0)=1\), \(0<\mathcal G(x)\le1\),
and \(\mathcal G\) is a positive-definite, translation-invariant, cubic
symmetric covariance with an integrable positive spectral density.

Its reflection positivity can be checked directly, including both kinds of
coordinate reflection. Write \(p=(p_1,q)\), let
\(A=s+2\sum_{j=2}^3(1-\cos q_j)>0\), and define \(E>0\) by
\(\cosh E=1+A/2\). The one-dimensional Fourier integral is
\[
 \int_{-\pi}^{\pi}\frac{e^{ip_1 n}}{A+2-2\cos p_1}\frac{dp_1}{2\pi}
 =\frac{e^{-E|n|}}{2\sinh E}.
 \tag{RT24}
\]
For example, this follows by substituting the right side into its
second-difference equation and checking the unit source at \(n=0\);
the decaying solution is unique. For reflection through the plane \(x_1=0\),
and coefficients supported on \(x_1\ge0\), the reflected covariance form is
\[
 \int_{[-\pi,\pi]^2}\frac1{2\sinh E}
 \left|\sum_{x_1\ge0,\,x_\perp}c_x
                       e^{-Ex_1}e^{iq\cdot x_\perp}\right|^2
                       \frac{dq}{(2\pi)^2}\ge0.
 \tag{RT25}
\]
For the bond plane \(x_1=1/2\), with \(x_1\ge1\), replace \(x_1\) by
\(x_1-1/2\) in that square. Integration against the positive mass weight
in RT22 preserves both forms. Cubic symmetry and integer translation give
every coordinate site or bond plane.

The covariance is also reflection positive through every diagonal lattice
plane \(x_i\pm x_j=m\), \(m\in\mathbb Z\), \(i\ne j\). To check this
without an unproved rotational-continuum argument, approximate \(C_s\) by its
massive Gaussian measures in finite reflection-invariant regions with zero
outside values. The nearest-neighbor quadratic action has no edge from one
open half directly to the other: an edge changes \(x_i\pm x_j\) by at most
one, so such a passage must visit the integer plane. Conditional on all plane
variables, the two open halves are independent and reflected copies.
Consequently the reflected square is
\(E|E(F\mid\phi_{\mathrm{plane}})|^2\ge0\). Increasing symmetric regions
converges to RT20, as is also seen by its killed-walk resolvent expansion.
Thus their covariance reflection forms pass to \(C_s\), and positive mass
integration passes them to \(\mathcal G\). This claim concerns lattice
reflection symmetries; arbitrary Euclidean reflection planes are not asserted.

Let \(\phi\) be the centered stationary Gaussian field with covariance
\(\mathcal G\). Covariance reflection positivity implies reflection positivity
for every square-integrable cylinder observation of this Gaussian field.
Here is a direct verification of the required passage. For a finite collection
of sites in one half-space, let \(A\) be its ordinary covariance matrix and
\(B\) its reflected covariance matrix. By RT25, \(B\succeq0\). For a finite
linear combination of characters, the reflection Gram matrix has entries
\[
 e^{-u_i^TAu_i/2}\,e^{u_i^TBu_j}\,e^{-u_j^TAu_j/2}.
 \tag{RT26}
\]
The middle matrix is positive: expand its exponential and use tensor powers
of the Gram representation of \(B\). Multiplication by the positive diagonal
factors preserves that property. Characters span a dense subspace of the
finite-dimensional Gaussian \(L^2\), by Fourier uniqueness, and the reflected
bilinear form is continuous by ordinary Cauchy--Schwarz. This proves the full
cylinder reflection inequality, even when sites on the reflection plane make
the joint Gaussian vector degenerate.

### The leading amplitude and its explicit coefficient

Define the Gaussian-source variance of this comparison field by
\(V_{\mathcal G}(L)=\sum_{x,y}g(x/L)g(y/L)\mathcal G(x-y)\).
For complex \(z\) with \(\operatorname{Re}z<3/2\), put
\[
 J(z)=\int_{\mathbb R^3}e^{-|q|^2/2}|q|^{-2z}\,dq
       =4\pi\,2^{1/2-z}\Gamma(3/2-z),
\]
\[
 A_0=J(a)B(1-a,a),\qquad
 A_1=J(a-i\xi)B(1-a+i\xi,a-i\xi).
 \tag{RT27}
\]
Then, along every real \(L\to\infty\),
\[
 \boxed{\quad
 V_{\mathcal G}(L)=\frac{L^{3+2a}}{8Z}
   \left[A_0+\eta\operatorname{Re}\{L^{-2i\xi}A_1\}\right]
        +O(L^3).
 \quad}
 \tag{RT28}
\]
The bracket is positive, bounded away from zero, and nonconstant periodic in
\(\log L\).

To prove the formula, first for \(u>0\) extend the mass integral to infinity.
The omitted tail has absolute value at most \((1+\eta)/a\), uniformly in
\(u\). Euler's beta integral gives
\[
 \int_0^1\frac{w(s)}{s+u}\,ds
 =u^{-a}B(1-a,a)
   +\eta\operatorname{Re}\{u^{-a+i\xi}B(1-a+i\xi,a-i\xi)\}
   +O(1).
 \tag{RT29}
\]
All powers use the real logarithm of \(u\). The real parts of both beta
arguments are positive, since \(0<a<1\).

Near \(p=0\), \(\omega_{\mathrm{lat}}(p)=|p|^2+O(|p|^4)\) and
\(\omega_{\mathrm{lat}}(p)/|p|^2=1+O(|p|^2)\). Substituting it in the
complex powers of RT29 changes them by \(O(|p|^{2-2a})\). Hence the spectral
density of \(\mathcal G\) has the two homogeneous terms obtained by replacing
\(u\) with \(|p|^2\), with a bounded remainder near zero. Away from zero
the remainder can still be taken bounded on the fixed torus.

The exact Gaussian Fourier sum is
\[
 \widehat g_L(p)=\pi^{3/2}L^3
         \sum_{m\in\mathbb Z^3}e^{-L^2|p+2\pi m|^2/4}.
 \tag{RT30}
\]
In the integral \(V_{\mathcal G}=\int_Q|\widehat g_L|^2\widehat{\mathcal G}
dp/(2\pi)^3\), all terms except the central Gaussian cost
\(O(L^6e^{-cL^2})\), since the spectral density is integrable and the
noncentral Gaussian factors are uniformly exponentially small on the
fundamental cell. The bounded spectral remainder costs \(O(L^3)\).
For each homogeneous term, substitute \(q=Lp\) and extend the resulting
Gaussian integral from \(LQ\) to \(\mathbb R^3\); the tail is exponentially
small after any fixed polynomial factor. The Fourier prefactor is
\(\pi^3/(2\pi)^3=1/8\). This proves RT28 and RT27.

The gamma integral proves the formula for \(J\). None of the gamma factors
in RT27 is zero or a pole in the stated range, so \(A_1\ne0\). Also
\(|J(a-i\xi)|\le J(a)\) and
\(|B(1-a+i\xi,a-i\xi)|\le B(1-a,a)\) by their positive integral
representations. Thus the bracket in RT28 is at least \((1-\eta)A_0>0\).
Its oscillatory coefficient is nonzero. The variance-root exponent is
\(3/2+a\in(2,5/2)\), corresponding to
\(\Delta=3/2-a\in(1/2,1)\), exactly the open exponent interval in the
original target. Nevertheless there is no fixed positive pure-power amplitude
for this comparison covariance.

### The same obstruction can be imposed on the already fixed reference

The comparison does not need to rely on a special observation source. Let
\(f\) be any **prespecified** nonzero real Schwartz function, use the Fourier
convention \(\widehat f(q)=\int e^{-iq\cdot u}f(u)\,du\), and put
\[
 I_f(z)=\int_{\mathbb R^3}|\widehat f(q)|^2|q|^{-2z}\,dq,
 \qquad \operatorname{Re}z<3/2.
 \tag{RT28a}
\]
The integral is finite and continuous on vertical lines in this half-plane;
\(I_f(a)>0\). The same spectral calculation gives
\[
 \begin{split}
 V_{\mathcal G,f}(L)
 =\frac{L^{3+2a}}{(2\pi)^3 Z}\bigl[
 &B(1-a,a)I_f(a)\\
 &+\eta\operatorname{Re}\{L^{-2i\xi}
       B(1-a+i\xi,a-i\xi)I_f(a-i\xi)\}\bigr]+O_f(L^3).
 \end{split}
 \tag{RT28b}
\]
For its discrete source sum, Poisson summation is
\(\widehat f_L(p)=L^3\sum_{m\in\mathbb Z^3}\widehat f(L(p+2\pi m))\).
Every noncentral summand is uniformly \(O_{f,N}(L^{-N})\) on the torus for
every fixed \(N\), after summing \(m\ne0\). Its cross terms against the
central summand therefore cost at most \(C_{f,N}L^{6-N}\), since the
spectral density is integrable and \(\widehat f\) is bounded. Choose
\(N\ge3\). The bounded spectral remainder costs \(O_f(L^3)\) by Parseval,
and the Schwartz tail after \(q=Lp\) has an arbitrarily high polynomial
bound. This proves RT28b. In particular for \(f=g\),
\(|\widehat g(q)|^2=\pi^3e^{-|q|^2/2}\), recovering the factor in RT28.

By continuity,
\(B(1-a+i\xi,a-i\xi)I_f(a-i\xi)\) tends to the strictly positive number
\(B(1-a,a)I_f(a)\) as \(\xi\downarrow0\). Therefore, for every fixed
finite family of nonzero Schwartz sources, one may choose one sufficiently
small \(\xi>0\) so that all their leading oscillatory coefficients are
nonzero. In particular the family may contain the **already fixed** compact
reference \(\psi\) and \(g\). The reference is not changed to fit the
comparison. The selected comparison has no fixed pure-power amplitude for
that same \(\Gamma_\psi\), as well as for the Gaussian probe. No angular
symmetry assumption on \(f\) is needed for this comparison calculation:
the leading spectral mixture is explicitly isotropic at small momentum.

## 5. A binary-spin, finite-energy realization preserves the obstruction

The comparison can retain more than Gaussian covariance positivity. Let
\(q\in(0,1)\), take independent variables \(\varepsilon_x\in\{-1,1\}\)
with \(E\varepsilon_x=q\), independent also of \(\phi\), and put
\[
 \tau_x=\varepsilon_x\operatorname{sgn}\phi_x.
 \tag{RT31}
\]
Values at \(\phi_x=0\) are irrelevant because each marginal is a
nondegenerate variance-one Gaussian. This gives a single stationary binary
spin law, with global spin-flip symmetry and cubic symmetry.

The elementary two-Gaussian sign formula gives
\[
 \mathcal K(x):=E\tau_0\tau_x
 =\frac{2q^2}{\pi}\arcsin\mathcal G(x)
                         +(1-q^2)\mathbf1_{x=0}.
 \tag{RT32}
\]
For completeness, if \((X,Y)\) are standard Gaussians of correlation
\(r\), write \(Y=rX+\sqrt{1-r^2}Z\) with \((X,Z)\) rotationally
invariant in the plane. The angular measure where the two linear forms have
opposite signs is \(\arccos(r)/\pi\). Thus
\(E[\operatorname{sgn}X\operatorname{sgn}Y]
 =1-2\arccos(r)/\pi=2\arcsin(r)/\pi\), including endpoints by limits.
The separate diagonal term in RT32 is necessary because \(\varepsilon_0^2=1\).

### Uniform finite energy and full coordinate reflection positivity

The variable \(\varepsilon_x\) is independent of the entire Gaussian field
and all noise variables at sites different from \(x\). Conditional on those
objects, the chance that \(\tau_x=+1\) is either \((1+q)/2\) or
\((1-q)/2\). Taking further conditional expectation onto the observed spins
outside \(x\) proves
\[
 \boxed{\quad
 \frac{1-q}{2}\le
 P(\tau_x=+1\mid\tau_{x^c})
 \le\frac{1+q}{2}\quad\hbox{almost surely}.
 \quad}
 \tag{RT33}
\]
The same bound holds for the minus sign. This is a uniform finite-energy
property for the actual comparison spin law, rather than just a nonzero
finite-dimensional density.

The independent product noise is reflection positive through both site and
bond planes. Through a bond plane its two halves are independent; through a
site plane condition on the noise on that plane and use independence of the
two open halves. The product of two reflection-positive laws is reflection
positive: check finite sums of tensor-product observations using the Schur
product of their reflection Gram matrices, then pass by \(L^2\) density.
Finally the local map \((\phi_x,\varepsilon_x)\mapsto\tau_x\) commutes with
every reflection and maps a half-space observation to an observation on that
same half-space. The reflected square inequality for \(\tau\) follows by
pullback. Thus RT31 is fully reflection positive for all coordinate site and
bond planes, for every bounded cylinder observation, not just at the two-point
level. The same product and pullback argument preserves the diagonal lattice
plane reflections proved after RT25.

### The nonlinear correction is summable

From the positive mass integral,
\[
 0\le\widehat{\mathcal G}(p)
 \le C\omega_{\mathrm{lat}}(p)^{-a}
 \le C'\omega_{\mathrm{lat}}(p)^{-1},\qquad p\ne0.
 \tag{RT34}
\]
In dimension three, \(a<1\) makes this spectral density belong to
\(L^{3/2}(Q)\): near zero its \(3/2\)-power is bounded by
\(C|p|^{-3a}\), which is integrable. Fourier interpolation between
\(L^1(Q)\to\ell^\infty(\mathbb Z^3)\) and Parseval
\(L^2(Q)\to\ell^2(\mathbb Z^3)\) therefore gives
\(\mathcal G\in\ell^3(\mathbb Z^3)\).

The ratio \((\arcsin u-u)/u^3\) extends continuously at zero and is bounded
on \([0,1]\). Consequently
\[
 \mathcal K(x)=b\mathcal G(x)+R(x),\qquad
 b=2q^2/\pi>0,\qquad R\ge0,\qquad R\in\ell^1(\mathbb Z^3).
 \tag{RT35}
\]
At every real \(L\ge1\), Cauchy--Schwarz bounds the Gaussian center overlap
\(\sum_yg(y/L)g((y+x)/L)\) by \(\sum_yg(y/L)^2\le CL^3\), uniformly
in \(x\). Hence
\[
 V_{\mathcal K}(L)=bV_{\mathcal G}(L)+O(L^3)
 =\frac{bL^{3+2a}}{8Z}
      [A_0+\eta\operatorname{Re}\{L^{-2i\xi}A_1\}]+O(L^3).
 \tag{RT36}
\]
The binary-spin source therefore has exactly the same nonconstant leading
amplitude. The summable remainder also shows that \(\mathcal K\) has a
nonnegative integrable spectral density bounded by
\(C/\omega_{\mathrm{lat}}(p)\); its bounded remainder can be absorbed in
that majorant because \(\omega_{\mathrm{lat}}\le12\).

For every fixed real Schwartz \(f\), the same remainder argument uses
\(\sum_y|f(y/L)f((y+x)/L)|\le\sum_y|f(y/L)|^2\le C_fL^3\).
Thus \(V_{\mathcal K,f}(L)=bV_{\mathcal G,f}(L)+O_f(L^3)\).
The reference-source obstruction established after RT28b survives the binary
and finite-energy realization without changing \(\psi\).

The comparison law clusters for bounded cylinder observations under large
translations. Indeed the integrable Gaussian spectral density gives
\(\mathcal G(x)\to0\). Covariance blocks between two fixed translated
Gaussian vectors then vanish, so their joint Gaussian law converges to the
product law. The threshold map has null discontinuity sets for their
marginals. Adding independent noise and taking finite spin functions gives
the stated cylinder clustering. This does not invoke clustering of the
original critical Ising field or any field scaling limit.

### An explicit exclusion from the original state

Choose the noise parameter small enough that
\(q^2<\tanh\beta_c\), possible because \(\beta_c>0\). For any nearest
neighbor \(e\), RT32 gives
\[
 E\tau_0\tau_e\le q^2<\tanh\beta_c.
 \tag{RT37}
\]
In the prescribed ferromagnetic Ising state, finite-volume GKS monotonicity
compares that edge with the graph consisting of the single edge, and gives
\(G(e)\ge\tanh\beta_c\). Thus RT31 cannot be the prescribed state.
In particular its uniform finite energy is not the exact six-neighbor
conditional identity
\(E[\sigma_x\mid\sigma_{x^c}]=\tanh(\beta_c\sum_{y\sim x}\sigma_y)\).
No DLR assertion for that specification is made for the comparison.

## 6. Consequence for the curvature route

The law RT31 simultaneously has binary spins, zero mean, global spin reversal,
translation and cubic symmetry, positive covariance entries, positive spectrum,
full coordinate site and bond reflection positivity, uniform finite energy,
diagonal lattice reflection positivity, cylinder clustering, and an infrared
majorant. Its Gaussian-source variance
still has the oscillatory asymptotic RT36 in the target exponent interval.
Choosing the frequency as after RT28b makes the already fixed reference
variance oscillate as well.
This is a strict strengthening of the TP05 logical boundary. It is not a
counterexample to the original problem, whose exact model was excluded in
RT37. No assertion of all Ising correlation inequalities, random-current
switching, or ordinary FK representation is included in this property list.

In particular, all unconditional TP05 identities apply to its covariance,
whereas a fixed positive pure-power amplitude does not exist. Thus the
weighted-integrability condition on the radial statistic in RT2 cannot follow
from that list of properties alone. If it did, the already proved
two-integration argument would contradict RT36. This inference needs only the
variance asymptotic; it does not differentiate the unspecified \(O(L^3)\)
remainder. No asymptotic derivative claim is hidden in the argument.

For the original state, RT6--RT9 and RT17 remain valid new-to-this-batch
cross-distance estimates. They can be used for signed plane sources and
uniform transverse widths, and retain explicit powers for each fixed
longitudinal finite difference. They do not supply a comparison of the
transverse spectral measures \(\varrho_R\) under changing \(R\), or an
ordering/cancellation of the full radial variance-minus-mean balance.

The resulting direction choice is to retain the transfer hierarchy as a
regularity tool, while seeking amplitude input in the exact nearest-neighbor
conditional or current structure. Merely appending reflection positivity,
clustering, or a finite-energy constant to TP3 would repeat a route now
excluded by a realized spin law. The fixed pure-power normalization, angular
normalization of the limiting two-point function, full-sequence field-law and
moment selection, non-Gaussianity, and full Möbius covariance remain open.

## 7. Source, attempt, and verification record

The exact own TP05 main read has SHA256
`fc421bccf5ba23079d0e48f1f74df3e2c1d02cacd4c162ed654c4bd9795598ab`
and Git blob `83d66debbf7ea1c9f3c2835690b296813972484e`. Its entire main
and nonauthor review were read; a truncated combined output was supplemented
by a separate read of the omitted radial-bridge passage. Only its original
two-point interface and proved curvature/center result are adopted here.

Primary material actually inspected in this branch:

- J. Fröhlich, R. Israel, E. H. Lieb and B. Simon, *Phase Transitions and
  Reflection Positivity. I. General Theory and Long Range Lattice Models*,
  Commun. Math. Phys. **62** (1978), 1--34,
  [author-hosted scan](https://math.caltech.edu/SimonPapers/93.pdf),
  DOI [10.1007/BF01940327](https://doi.org/10.1007/BF01940327).
  Section 2's classical perturbation statement and proof, and Section 3's
  classical bond/site reflection construction were read. Its moment-problem
  discussion, Proposition 3.2 and proof, was also read as ancestry for the
  transfer perspective. The lattice operator in RT10--RT13 and the exact
  free-state passage are proved above, without importing a phase transition
  theorem, a correlation exponent, or that paper's interaction classification.
  The `www.math.caltech.edu` mirror initially returned 502; removing `www`
  retrieved the scan. A parallel IHES preprint request failed and supplied no
  premise.
- [NIST DLMF 5.12.1 and 5.12.3](https://dlmf.nist.gov/5.12), including
  the positive-real-part assumptions, were inspected for RT29 and the beta
  factors in RT27.
- [NIST DLMF 5.2(i)](https://dlmf.nist.gov/5.2), including Euler's gamma
  integral and the absence of gamma zeros, was inspected for the radial
  integral and nonvanishing oscillatory coefficient. These special-function
  identities do not establish an Ising asymptotic.

The initial reflection-positivity search also located M. Biskup's survey
[arXiv:math-ph/0610025v2](https://arxiv.org/abs/math-ph/0610025), whose
Section 5.1 definition and nearest-neighbor factorization were inspected for
orientation. No technical conclusion in this manuscript relies solely on
that secondary source; the classical primary source and the explicit proofs
above fix the used scope. Unrelated planar-transfer and generic web summaries
were not used.

At the pinned peer intake, the headers, principal statements, and mechanism
of unit 3.3.7's `amplitude-contact.md` (blob
`c1b9ab50931f29b7a77005dda6abb386dd967237`), `cubic-amplitude.md`
(`da57e9bb192330b04a005d5d354158bcd190455e`), and
`spatial-compensation.md` (`ea5d3140c8e71b1b6b1d58efec5c799d04b5de90`)
were read to check the candidate direction. They concern, respectively,
local primary contact actions with freely chosen weight, the first-order
response of a local fast force, and the quenched spatial spectrum of ordinary
FK covariance. Their proofs and ancestry were not newly audited in full and
none of their theorems is a premise here. This is explicitly a limited
priority/scope intake, not a report of three complete independent reviews.

The failed inferences retained from this investigation are:

1. Positive matrix entries do not imply a positive transfer operator. RT11's
   tensor factorization is the step that establishes the needed spectral sign.
2. A transfer Laplace transform is convex in propagation distance; its
   logarithmic-distance curvature still contains the negative energy-mean term
   in RT19. The sign cannot be carried over unchanged.
3. Varying the isotropic observation scale changes the transverse spectral
   measure in RT18. Fixed-width complete monotonicity cannot differentiate
   through that change as though the measure were fixed.
4. The TP05 Gaussian-mixture covariance did not prove reflection positivity.
   The Green mixture RT22 does, and the extra binary and finite-energy
   realization still leaves its nonconstant amplitude.
5. The nonlinear sign operation cannot be dismissed without a remainder
   estimate. The strict \(a<1\) range gives \(\mathcal G\in\ell^3\), which
   pays the arcsine correction by an actual \(\ell^1\) bound.
6. The construction does not verify the exact nearest-neighbor conditional
   rule or all Ising inequalities. RT37 deliberately proves it is outside the
   original model. It therefore restricts a method, not the truth of the target.

The work is analytic. New mathematical programs executed: **zero**. Old
checkers rerun: **zero**. No simulated critical sample, fitted exponent,
floating-point spectral positivity check, or asymptotic numerical extrapolation
is used. A nonauthor review should particularly check the free-cylinder
cofinal passage, the signed-source matrix order, the \(1/8\) Fourier factor,
the \(L^{-2i\xi}\) phase, full Gaussian-to-spin reflection positivity,
the separate diagonal noise term, and the strict integrability threshold
\(a<1\) that pays the binary nonlinear remainder.
