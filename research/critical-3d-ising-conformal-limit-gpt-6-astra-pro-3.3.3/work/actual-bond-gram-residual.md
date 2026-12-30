# Actual bond Gram residuals and a necessary window for finite-source approximation

2026-10-07, Ising 3.3.3. GR1–GR26 have passed the [complete non-author review](review-actual-bond-gram-residual.md). This continues ES and GP; the frozen candidate and adoption edits are identified in that review. The actual Schur residual is not known to have a positive lower mass, and the source approximation premise remains open. The deductions below use the actual critical Ising reflection Gram. No continuum spin law, power exponent, OPE, tensor rotation law, or auxiliary Gaussian field is assumed.

There are two concrete conclusions. A finite source of genuine centered bonds can approximate the joint primitive at the ES susceptibility coefficient budget only if a specified positive Schur residual of the actual joint bond spectrum is very small on a larger frequency window. The necessary estimate is obtained from the actual positive Gram, not by reversing the HQ Dirichlet upper bound. Separately, scalar-bond sources with normal-only or tangentially symmetric filters cannot improve the anisotropic primitive approximation at all, by exact lattice-reflection orthogonality.

No positive lower bound on the Schur residual is known here. Thus the necessary estimate does not disprove ES30, and the primitive has not been approximated at the required cost. General anisotropic signed bond filters remain possible.

## 1. Fixed sources and the one native Hilbert space

The following complete published source objects were fetched at the single fixed commit [c3f887a7934a827d2c85c051f08d11357a605a7a](https://github.com/TheorySwampland/ising-model/tree/c3f887a7934a827d2c85c051f08d11357a605a7a), with their complete bytes and Git blob hashes checked. Their exact metadata are retained in the [companion review](review-actual-bond-gram-residual.md#fixed-dependency-metadata).

| Own work file | Git blob | Used content |
|---|---|---|
| even-sector-spectral-certificate.md | ca8a8764cc94f48bd1d0d29e3d53e33605649809 | ES1–ES19, the actual positive native transfer and the three-dimensional fifth-power bounds; ES24–ES30 identify the finite-source coefficient budget under investigation. |
| green-source-budget.md | 28d98ffdbae0e5bd92e02c5e2148ced24a48e045 | GP3–GP13 actual susceptibility bounds, GP14–GP20 positive Poisson multiplier and primitive. Its Dirichlet barrier is retained with its original scope. |
| square-root-plane-contacts.md | 77a199ed444beac95363118679e9e1748b455c94 | SQ9–SQ19, particularly the selected-radius consequence \(\chi_{R_j}\ge cR_j^{3/2}\). |

The complete GP derivation and the relevant ES primitive and coefficient sections were reread for this continuation; SQ was reread during the immediately preceding fixed 240 audit. Their already attributed HQ, DF, primary lattice inequalities, and OS constructions remain the source inputs, not new results of this note. This note introduces no new remote dependency.

Let \(\mathcal H_\theta\) be the actual site-reflection OS Hilbert space of cylinder observables whose primitive spins all have normal coordinate \(t\ge1\), with
\[
\langle F,H\rangle_\theta=E[(\theta\overline F)H],
\qquad \theta(t,z)=(-t,z).
\]
The positive transfer \(0\le T\le I\) and tangential unitaries \(U_z\), \(z\in\mathbb Z^2\), commute in this one space. Write their joint spectral coordinates as
\[
T=\lambda,\quad 0\le\lambda\le1,\qquad
U_z=e^{ip\cdot z},\quad p\in[-\pi,\pi]^2.
\tag{GR1}
\]
The point \(\lambda=0\), corresponding to \(E=\infty\), is allowed. No operator from a different native normal is multiplied into this calculus.

Let \(o=(1,0,0)\), and let \(b_i\) be the centered forward nearest-neighbor bond from \(o\) in direction \(i\), where \(i=0\) is normal and \(i=1,2\) are tangential:
\[
b_i=\sigma_o\sigma_{o+e_i}-G(e_i).
\]
In particular, \(b_0\) uses times 1 and 2, not a bond touching the reflection plane. Set
\[
k_i=\tfrac12(I+U_{-e_i})b_i\quad(i=1,2),\qquad
q=k_1-k_2,\qquad s=k_1+k_2.
\tag{GR2}
\]
Both \(s\) and \(b_0\) are centered. All three vectors \(q,s,b_0\) are genuine even spin-product vectors in \(\mathcal H_\theta\). The \(q\) here is exactly the ES/GP seed.

## 2. Three inverse multipliers, with different targets

Put
\[
u=1-\lambda,\qquad
w(p)=4\sin^2(p_1/2)+4\sin^2(p_2/2),\qquad
\rho=(u^2+w)^{1/2}.
\]
The actual half-space Poisson multiplier from GP is
\[
\alpha(p)=e^{-\omega(p)},\qquad
\cosh\omega(p)=1+\tfrac12w(p),\qquad
\eta=1-\lambda\alpha(p).
\tag{GR3}
\]
It satisfies
\[
\alpha_0:=5-\sqrt{24}\le\alpha\le1,\qquad
w=\frac{(1-\alpha)^2}{\alpha}.
\]
Writing \(v=1-\alpha\), one has \(\eta=u+\lambda v\), \(\eta\ge u\), and \(\eta\ge v\). Consequently
\[
\eta^2\le2\rho^2,\qquad
\rho^2\le(1+\alpha_0^{-1})\eta^2.
\tag{GR4}
\]
These comparisons are global on the joint compact spectral domain.

The three already established actual OS vectors are
\[
a_N=u^{-2}q,\qquad a_J=\rho^{-2}q,\qquad a_P=\eta^{-2}q.
\tag{GR5}
\]
Here \(a_N\) is the normal ES14 primitive, \(a_J=a_{\rm joint}\), and \(a_P\) is GP17. Their inverses are interpreted on the actual \(q\)-spectral measure; ES removes the relevant zero atoms and proves square integrability.

The exact bounded relations are
\[
a_P=\frac{\rho^2}{\eta^2}a_J,\qquad
a_J=\frac{u^2}{\rho^2}a_N,\qquad
a_P=\frac{u^2}{\eta^2}a_N.
\tag{GR6}
\]
The first multiplier is bounded and bounded away from zero. The latter two are contractions, but their inverses need not be bounded: \(|p|\gg u\) is permitted. Thus the joint targets are weaker than the normal target.

Changing from \(a_N\) to \(a_J\) or \(a_P\) does remove the singularity in a region with tiny normal energy and larger tangential frequency. It does not remove the inverse-square singularity in a joint low-frequency region with \(u\) and \(|p|\) comparable. For example, as \(u,v\downarrow0\) with \(u/v\to1\), \(\rho^2/\eta^2\to1/2\); on \(p=0\) it equals one. It is not a multiplier converging uniformly to one, or to zero, near the joint origin.

Boundedness in GR6 is an OS statement. It does not imply that applying these multipliers to a finite bond source preserves finite support or a controlled physical coefficient mass. The necessary estimates below are proved directly for each target, so that no such preservation is assumed.

## 3. The positive Schur residual of the actual four-spin Gram

Let \(\mathsf E\) be the joint spectral projection measure of \(T,U\), and take the vector list
\[
v_0=q,\qquad v_1=s,\qquad v_2=b_0.
\]
Define the finite positive matrix-valued measure
\[
M_{ij}(A)=\langle v_i,\mathsf E(A)v_j\rangle_\theta.
\tag{GR7}
\]
Its entries are joint spectral transforms of the actual reflected centered four-spin covariances. No signed current is introduced.

Choose the common dominating finite measure
\(\tau=M_{00}+M_{11}+M_{22}\).
If it is zero, every vector under discussion is zero and the conclusions are immediate. Otherwise its density matrix is positive semidefinite \(\tau\)-almost everywhere. Write it in blocks as
\[
\frac{dM}{d\tau}=
\begin{pmatrix}
d&c^*\\
c&D
\end{pmatrix},
\qquad D\in\mathbb C^{2\times2},\qquad
\kappa=d-c^*D^\dagger c.
\tag{GR8}
\]
\(D^\dagger\) is its Moore–Penrose inverse. Positivity gives \(D\ge0\), \(c\in\operatorname{Ran}D\), and \(0\le c^*D^\dagger c\le d\), including when \(D\) is singular. To check the range assertion, a vector in \(\ker D\) can be inserted in the quadratic form together with an arbitrary scalar; positivity forces its scalar cross term to vanish. Minimizing on \(\operatorname{Ran}D\) gives the last inequality.

The inverse is a measurable matrix function, for example by the pointwise limit of \(D(D+\varepsilon I)^{-2}\). No uniformly bounded inverse is asserted. Define
\[
d\mu_*=\kappa\,d\tau.
\tag{GR9}
\]
Then \(0\le\mu_*\le\mu_q:=M_{00}\). The measure is independent of the choice of common dominating measure, since all terms in the Schur density scale by the same density factor. Its dependence on the specific companion vectors \(s,b_0\) is retained.

For every scalar \(a\in\mathbb C\) and vector \(b\in\mathbb C^2\), the exact completed square is
\[
\begin{pmatrix}\overline a&b^*\end{pmatrix}
\begin{pmatrix}d&c^*\\c&D\end{pmatrix}
\begin{pmatrix}a\\b\end{pmatrix}
=\kappa|a|^2+
(b+D^\dagger ca)^*D(b+D^\dagger ca).
\tag{GR10}
\]
This proves the pointwise lower bound even at singular \(D\). Integrating gives, for every spectral coefficient vector whose combined vector belongs to \(\mathcal H_\theta\),
\[
\|f_0q+f_1s+f_2b_0\|_\theta^2
\ge\int |f_0|^2\,d\mu_*.
\tag{GR11}
\]
For the unbounded inverse multipliers in GR5, the formula follows first with joint cutoffs and then by their already established OS convergence. The nonnegative right side passes by monotone truncation or Fatou. There is no need to assume that the minimizing coefficients \(D^\dagger cf_0\) are physical finite sources.

One interpretation is useful but limited: \(\mu_*\) is the portion of \(q\) left after allowing arbitrary joint spectral regression against the two actual vectors \(s,b_0\). That regression class is larger than finite-source filters with a physical coefficient budget. Thus \(\mu_*=0\) would not by itself construct a low-cost finite approximation.

## 4. Physical finite bonds control the coefficient of \(q\) only on a small momentum box

Take any finite real source of centered nearest-neighbor bonds with all primitive spins at times \(t\ge1\), and collect identical physical edges before measuring its mass:
\[
b=\sum_e c_e b_e,\qquad
\mathsf B(b)=\sum_e|c_e|.
\tag{GR12}
\]
Orient each physical edge in a positive coordinate direction. Every such source can be written
\[
b=\sum_{i=0}^2g_i(T,U)b_i,\qquad
g_i(\lambda,p)=\sum_{\substack{n\ge0\\z\in\mathbb Z^2}}
\gamma_i(n,z)\lambda^n e^{ip\cdot z},
\qquad
\sum_{i,n,z}|\gamma_i(n,z)|=\mathsf B(b).
\tag{GR13}
\]
The sums are finite. The normal powers are nonnegative because the seed bonds start at time 1 and every primitive endpoint must remain in the positive half. In particular
\(|g_i|\le\sum_{n,z}|\gamma_i(n,z)|\) on the joint spectral domain. This inequality would not hold for negative powers of \(T\), which are not allowed here.

On the box
\(\Omega=\{|p_1|,|p_2|\le\pi/2\}\),
the symmetric-edge averaging factors
\[
\zeta_i(p)=\tfrac12(1+e^{-ip_i})
\]
satisfy \(|\zeta_i|\ge1/\sqrt2\). Using GR2, the finite source therefore has the exact local spectral decomposition
\[
b=Hq+Js+Kb_0,
\qquad
H=\tfrac12(g_1/\zeta_1-g_2/\zeta_2),\quad
J=\tfrac12(g_1/\zeta_1+g_2/\zeta_2),\quad K=g_0,
\tag{GR14}
\]
and, uniformly on \(\Omega\),
\[
|H|\le2\mathsf B(b).
\tag{GR15}
\]
GR14 is used only after restriction by the joint projection onto \(\Omega\). There is no inversion of \(\zeta_i\) on the full torus, where it has zeros, and no claim that these quotients are finite physical filters.

This is the point at which the actual collected edge coefficients matter. An arbitrary large cancellation in an uncollected symmetric profile does not defeat GR15: it is proved from the collected oriented physical-edge polynomials \(g_i\).

## 5. An exact necessary residual window

For \(X=P,J\), use \(h_P=\eta\), \(h_J=\rho\), and define
\[
\Phi_X(t)=\int_{\{0<h_X\le t\}}h_X^{-4}\,d\mu_*.
\tag{GR16}
\]
These functions are finite: \(\mu_*\le\mu_q\), and the inverse primitives already exist. The upper input currently available only gives \(\Phi_X(t)\le Ct\), by ES/GP fifth-power integration.

Fix a small numerical \(t_0>0\), for example \(t_0=1/8\). Each event \(\{\rho\le t_0\}\) or \(\{\eta\le t_0\}\) lies in \(\Omega\). For \(\eta\), this follows from \(\alpha\ge1-\eta\) and
\(w=(1-\alpha)^2/\alpha\); for \(\rho\), it follows directly from \(w\le\rho^2\).

Let
\[
t_B=\min\{t_0,[8(1+\mathsf B(b))]^{-1/2}\}.
\]
On \(h_X\le t_B\), the target coefficient \(h_X^{-2}\) is at least \(8(1+\mathsf B(b))\), while GR15 bounds \(|H|\) by \(2\mathsf B(b)\). Applying GR11 to the error, and discarding its nonnegative contribution outside this small region, proves
\[
\boxed{\quad
\|a_X-b\|_\theta^2\ge\tfrac14\Phi_X(t_B),
\qquad X=P,J.
\quad}
\tag{GR17}
\]
For the normal primitive, \(u\le\eta\), so the same argument gives the additional exact bound
\[
\boxed{\quad
\|a_N-b\|_\theta^2
\ge\tfrac14\int_{\{0<\eta\le t_B\}}u^{-4}\,d\mu_*
\ge\tfrac14\Phi_P(t_B).
\quad}
\tag{GR18}
\]
Its inverse is indeed the normal inverse \(u^{-2}\); it has not been replaced by the Poisson multiplier. The normal zero atom has zero \(\mu_q\)-mass by ES17 and therefore zero \(\mu_*\)-mass.

These are actual Gram inequalities with an unknown positive measure on the right. They are not a numerical lower bound on the actual error, do not assert \(\mu_*\ne0\), and do not reverse the HQ majorant.

### 5.1 Consequence of the susceptibility coefficient budget

Suppose, only for this implication, that at some sufficiently large integer radii \(R\) one has finite actual bond sources with
\[
\|a_X-b_R\|_\theta\le C_{\rm err}/R,
\qquad
\mathsf B(b_R)\le C_{\rm B}\frac{R^2}{\chi_R}.
\tag{GR19}
\]
Here \(X\) may be \(P,J\), or \(N\); the constants are fixed. The infrared bound gives \(\chi_R\le C_{\rm IR}R^2\) after adjusting a fixed constant. Choose a fixed \(c_0>0\), depending only on those constants, so that
\[
\varepsilon_R=c_0\frac{\sqrt{\chi_R}}R\le t_0,\qquad
\varepsilon_R^{-2}\ge8\mathsf B(b_R).
\tag{GR20}
\]
For example, decrease \(c_0\) below both \(t_0/\sqrt{C_{\rm IR}}\) and \([8(C_{\rm B}+1)]^{-1/2}\). The proof of GR17 works directly with this window, without any comparison of \(\chi\) at different radii. It yields
\[
\boxed{
\begin{array}{ll}
\Phi_P(\varepsilon_R)\le 4C_{\rm err}^2R^{-2},
&X=P\ \text{or}\ N,\\[2pt]
\Phi_J(\varepsilon_R)\le 4C_{\rm err}^2R^{-2},
&X=J.
\end{array}}
\tag{GR21}
\]
The corresponding unweighted residual mass is at most
\[
\mu_*\{h_X\le\varepsilon_R\}
\le C\,\chi_R^2R^{-6},
\tag{GR22}
\]
where \(h_X=\eta\) for the normal implication as well. The zero point has no residual mass.

The necessary window in GR21 is \(\sqrt{\chi_R}\) times larger than \(1/R\). The desired joint primitive estimate would only demand a second-power upper bound on its full primitive measure at a generic small joint radius. A low-cost approximation imposes stronger control of this particular residual on GR20; it is not merely another notation for that desired estimate.

### 5.2 The selected SQ windows

On the deterministic SQ radii \(R_j\), SQ14 and SQ19 imply
\(\chi_{R_j}\ge cR_j^{3/2}\).
If GR19 holds there, then \(\varepsilon_{R_j}\ge c'R_j^{-1/4}\). Choose one fixed \(d>0\) so that
\[
r_j=dR_j^{-1/4}\le\varepsilon_{R_j}.
\]
Monotonicity of \(\Phi_X\) and GR21 give
\[
\boxed{\quad
\Phi_X(r_j)\le C r_j^8,\qquad
\mu_*\{h_X\le r_j\}\le C r_j^{12}.
\quad}
\tag{GR23}
\]
For a normal approximation use \(X=P\) in this display. These are upper bounds only at these selected radii and their corresponding joint windows. SQ does not supply a bounded ratio between consecutive \(R_j\), so this argument gives no estimate at arbitrary intermediate \(\varepsilon\).

The exponents in GR23 concern the Schur residual, not the whole \(q\)-measure. They do not prove the target sixth-power upper bound on \(\mu_q\), and do not prove that the approximation premise holds.

### 5.3 The restricted single-seed class

If the candidate is a finite translate filter of \(q\) alone,
\(b=H(T,U)q\) with nonnegative normal powers, its actual error norm is the scalar integral against \(\mu_q\). The physical-edge argument leading to GR15 still applies: its two tangential edge polynomials are \(\zeta_1H\) and \(-\zeta_2H\). Hence GR17–GR23 hold with \(\mu_*\) replaced by the full \(\mu_q\).

Consequently, signed cutoff or acceleration schemes that only recombine translates of this same seed would need the eighth-power primitive and twelfth-power \(q\) upper bounds at the selected SQ windows to satisfy GR19. This is much more restrictive than the intended second/sixth-power target. It is a precise necessary statement, not a claim that the actual Ising measure violates it.

General bond sources evade this restricted conclusion only through their two other actual channels and the associated Schur cancellation. Whether those channels can do so at the stated coefficient cost remains unproved.

## 6. One concrete source family cannot help: symmetric scalar-bond filters

Let \(\mathscr R\) exchange the two tangential coordinates. The cubic Ising state and the native reflection form are invariant, so it induces a unitary involution on \(\mathcal H_\theta\), preserving the null quotient. It commutes with \(T\), exchanges \(U_1,U_2\), and satisfies
\[
\mathscr R q=-q,\qquad
\mathscr R s=s,\qquad
\mathscr R b_0=b_0.
\tag{GR24}
\]
Each inverse multiplier in GR5 is invariant under this exchange. Thus all three primitives lie in the negative eigenspace of \(\mathscr R\).

If \(g(T,U)\) is a finite filter invariant under the tangential exchange, then \(g(T,U)s\) and \(g(T,U)b_0\) lie in the positive eigenspace. This includes all normal-only filters and the isotropic Poisson filters from GP, as well as their OS limits when defined. Such sources are orthogonal to every primitive in GR5. More generally, for a negative-sector candidate \(b_-\) and any such positive-sector addition \(b_+\),
\[
\boxed{\quad
\|a_X-b_--b_+\|_\theta^2
=\|a_X-b_-\|_\theta^2+\|b_+\|_\theta^2.
\quad}
\tag{GR25}
\]
This strictly rules out improving the approximation by appending these symmetric scalar-bond sources. It is an identity for the actual reflection Gram, not an auxiliary-model example or an HQ comparison.

There is no loss in first projecting any finite actual candidate by
\((I-\mathscr R)/2\): the target is unchanged, the error decreases, and the physical coefficient mass cannot increase, since \(\mathscr R\) only permutes physical centered edges. In the small-box decomposition GR14, its \(q\) coefficient is then exchange-symmetric, while the \(s,b_0\) coefficients are exchange-antisymmetric. Thus any useful cancellation from the latter channels must use an anisotropic spatial filter. No estimate here controls its required moments or support.

### 6.1 Why the fixed-momentum symmetry alone gives no extra mass power

The joint cross measures between \(q\) and either \(s\) or \(b_0\) are antisymmetric under \(p_1\leftrightarrow p_2\). Their restrictions to the fixed locus \(p_1=p_2\) therefore vanish. On that locus the Schur residual equals the \(q\)-measure.

However, the actual \(q\) tangential marginal is already absolutely continuous. Its Fourier coefficients are
\(\langle q,U_zq\rangle_\theta\), and the separated actual \(Q\)-\(Q\) estimate gives
\[
|\langle q,U_zq\rangle_\theta|
\le C(1+|z|)^{-5}.
\]
These coefficients are summable on \(\mathbb Z^2\), so the marginal has a continuous density. In particular \(\mu_q\), and hence \(\mu_*\), assigns zero mass to \(p_1=p_2\). Symmetry at that exact momentum set supplies no bound on its neighborhoods and does not establish GR21 or a positive residual lower bound.

This also separates the role of spin flip from the tangential symmetry. All three companion vectors here are in the even spin-flip sector. The odd magnetic orthogonality of ES does not separate them. The further tangential reflection rules out GR25's symmetric source family, but not arbitrary anisotropic signed filters.

## 7. The susceptibility refinement does not estimate the Schur cancellation

The actual GP bounds, with primitive endpoints separated by order \(R\), give
\[
\|T^Rq\|_\theta^2\le CR^{-5},\qquad
\|T^Rb_i\|_\theta^2\le C\chi_R^2R^{-6},
\qquad
|\langle T^Rq,T^Rb_i\rangle_\theta|
\le C\chi_RR^{-11/2}.
\tag{GR26}
\]
Replacing \(b_i\) by \(s\) or by any fixed finite bond stencil preserves the second and third bounds, changing constants. The last scale is exactly the product of the two norm bounds in the first two expressions. The susceptibility factor therefore improves the available size of the full-bond side and its mixed response, but supplies no lower bound on the relative correlation needed for a small Schur residual.

An elementary positive-matrix check illustrates the missing inference. For fixed positive diagonal entries \(A,B\), every matrix
\[
\begin{pmatrix}
A&\theta\sqrt{AB}\\
\theta\sqrt{AB}&B
\end{pmatrix},
\qquad 0\le\theta\le1,
\]
obeys the same diagonal bounds and mixed Cauchy–Schwarz bound. Its first Schur residual is \(A(1-\theta^2)\), ranging from \(A\) to zero. This is only an algebraic check on what upper bounds imply, not a construction of a competing Ising state or a spectral lower bound for the actual model.

The exact joint Schur measure in §3 keeps more information than these scale-size estimates. Neither GP3–GP4 nor their current proof controls \(c^*D^\dagger c/d\) on \(\{d>0\}\), gives a lower bound for the companion spectral matrix, or estimates the finite-source coefficient cost of the spectral regression. Pointwise covariances with each fixed bond are not enough to test an unrestricted scale-dependent approximating family.

## 8. Outcome of the bounded exploration

This exploration supplies the actual necessary Gram conditions GR17–GR23 and the exact exclusion GR25. It does not provide a low-cost approximant. The distinction between normal and joint primitives is useful—the normal condition is stronger—but replacing one by the other does not eliminate the joint low-frequency pole or the necessary residual window.

The remaining concrete issue for a successful signed-source scheme is to control the actual anisotropic bond-channel regression: it must remove almost all of the relevant \(q\) component, in the quantitative window GR20, while being realizable by finite positive-half sources with the required physical coefficient budget. Vanishing of the abstract Schur residual alone would not give that coefficient control. Conversely, no presently established lower mass for \(\mu_*\) is available to exclude the general scheme.

The earlier GP result remains a deterministic obstruction to one upper-certificate method. The present result is an actual Gram necessary condition with an unknown nonnegative right side; these statements have different logical force and are kept separate. No estimate here proves \(\mu_*\) positive, improves the full joint fifth-power mass to sixth power, gives a positive separated continuum response, or closes F, SG4b, non-Gaussianity, or SCT.

No finite Ising checker or numerical spectrum was run, since the proposed conclusions are exact spectral and symmetry deductions and make no numerical lower-bound claim. The original ES/GP scratch and their published objects were not edited. The complete non-author review approves the stated actual Gram deductions and conditional necessary estimates, without upgrading any missing lower bound or approximation premise.
