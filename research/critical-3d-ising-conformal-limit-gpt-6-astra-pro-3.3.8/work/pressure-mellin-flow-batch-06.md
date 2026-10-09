# Center-averaged pressure, ellipsoid order, and fractional Lee--Yang density

Unit **Ising 3.3.8**. Batch 06. Date: 2026-10-09 UTC.
Authors/contributions: **root** derived the exact fixed-center tensor
identity, ellipsoid order, thermodynamic identification, and local flux;
**magnetic06** proposed the pressure Mellin range and supplied the complete
Lee--Yang/Mellin justification in the
[contribution note](../msg/pressure-mellin-contribution-batch-06.md).
An independent nonauthor review is required for this manuscript.

**Status.** The main results below concern observations of the prescribed
original critical free Ising state. They prove an exact cross-scale order,
a positive covariance production budget, and a full-sequence extended-real
limit for fractional Lee--Yang root density. The limit is explicitly
identified with a Mellin integral of the uniform-field thermodynamic
pressure. Its finiteness is not assumed or proved at an unspecified
critical exponent. The fixed reference normalizer is retained throughout.
Neither its fixed pure-power amplitude nor full-sequence convergence of
the critical random field is established.

The deterministic average used here is an average of log partition
functions over one lattice cell. It is defined explicitly below; it is
not silently substituted for the moment generating function of a random
field. The thermodynamic limit is a limit at fixed bare field strength.
Its relation to a critical source at strength of order \(1/\Gamma_L\)
requires further, genuinely joint estimates.

## 1. Original state, real centers, and bare source strength

Let \(\mu_0=\mu_{\beta_c}^{\mathrm f}\) be the infinite-volume, zero-field,
unit-nearest-neighbor Ising state specified in the complete unit inputs,
which were read. All expectations below, unless a field is explicitly
shown, are under this same state. No change of Gibbs state, coupling,
reference source, or normalization exponent is made.

For a real positive definite symmetric matrix \(Q\), a lattice center
\(c\in\mathbb R^3\), and a real bare strength \(u\), set
\[
 g_{Q,c}(x)=e^{-(x-c)^TQ^{-1}(x-c)},\qquad
 Y_{Q,c}=\sum_{x\in\mathbb Z^3}g_{Q,c}(x)\sigma_x,
 \qquad B_{Q,c}=\sum_xg_{Q,c}(x)<\infty,
 \tag{PL1}
\]
\[
 Z_{Q,c}(u)=E_0e^{uY_{Q,c}},\quad
 p_{Q,c}(u)=\log Z_{Q,c}(u),\quad
 \bar p_Q(u)=\int_{[0,1]^3}p_{Q,c}(u)\,dc,\quad
 \mathcal V(Q)=\sqrt{\det Q}.
 \tag{PL2}
\]
The cell has volume one. Integer translation invariance makes every
quantity in PL2 periodic in each component of \(c\). Global spin reversal
makes \(p\) even in \(u\). For real \(u\), \(Z>0\), so this real logarithm
is unambiguous.

The tilted law is the actual source law
\[
 d\mu_h=Z_{Q,c}(u)^{-1}e^{\sum_xh_x\sigma_x}\,d\mu_0,
 \qquad h_x=u g_{Q,c}(x).
 \tag{PL3}
\]
Write \(m_h(x)=E_h\sigma_x\) and
\(C_h(x,y)=\operatorname{Cov}_h(\sigma_x,\sigma_y)\).
The ferromagnetic FKG inequality gives \(C_h(x,y)\ge0\).
It follows in finite volumes and passes to the indicated source law by
local convergence and the deterministic \(\ell^1\) source tail.
This is entrywise positivity of the actual covariance, with the actual
inhomogeneous field. No matrix sign of \(G-C_h\) is used.

All differentiations at a fixed positive definite \(Q\) are legitimate:
the source and its finitely many center, shape, or strength derivatives
are absolutely summable. Uniform bounds on compact sets of these real
parameters follow from a polynomial times a wider Gaussian. Spin moments
and fixed-order cumulants are bounded. Finite sums can therefore first be
differentiated and then exhausted. No analyticity of \(\Gamma_L\) or of
complex matrix parameters is needed.

For isotropic \(Q=L^2 I\), use \(Y_{L,c}\), \(p_{L,c}\), and
\(\bar p_L\). The already fixed reference is
\[
 \Gamma_L^2=E_0\left(\sum_x\psi(x/L)\sigma_x\right)^2,\qquad
 X_{L,c}=Y_{L,c}/\Gamma_L.
 \tag{PL4}
\]
Thus normalized magnetic strength \(\theta\) corresponds exactly to
bare strength \(u=\theta/\Gamma_L\). A derivative below at fixed \(u\)
does not hold \(\theta\) fixed.

## 2. Exact tensor virial and ellipsoid order

At a fixed \(Q\), let \(A=A^T\) and denote by \(D_A\) its shape derivative
with tangent
\[
 \dot Q=2Q^{1/2}A Q^{1/2}.
 \tag{PL5}
\]
The strength \(u\) and the physical lattice center \(c\) are held fixed.
Set \(v_x=Q^{-1/2}(x-c)\). The positive separation expression is
\[
 W_{A,Q,c}(u)=
 \sum_{x,y}h_xh_y C_h(x,y)
           (v_x-v_y)^TA(v_x-v_y),\qquad
 \bar W_{A,Q}(u)=\int_{[0,1]^3}W_{A,Q,c}(u)\,dc .
 \tag{PL6}
\]
For \(A\succeq0\) and real \(u\), \(W_{A,Q,c}(u)\ge0\).
All sums converge at each fixed \(Q,u\); a uniform large-\(u\)
quadratic upper bound would not by itself justify the Mellin integrals
later in the proof.

### Theorem PL1: center-averaged virial

For every such \(Q,A\) and \(u>0\),
\[
 u\partial_u\{(D_A-\operatorname{tr}A)\bar p_Q(u)\}
       =\bar W_{A,Q}(u),
 \tag{PL7}
\]
\[
 \boxed{\quad
 (D_A-\operatorname{tr}A)\bar p_Q(u)
       =\int_0^u\bar W_{A,Q}(s)\,\frac{ds}{s}.
 \quad}
 \tag{PL8}
\]
Consequently the function
\[
 F_Q(u)=\frac{\bar p_Q(u)}{\sqrt{\det Q}}
 \tag{PL9}
\]
is increasing in the Loewner order: for \(0<Q_0\preceq Q_1\),
\[
 F_{Q_0}(u)\le F_{Q_1}(u)\qquad(u>0).
 \tag{PL10}
\]
This includes noncommuting \(Q_0,Q_1\). In particular
\(L^{-3}\bar p_L(u)\) is nondecreasing for every real \(L>0\),
at each fixed bare strength \(u>0\).

**Proof.** Regard \(p\) first as a function of its source coordinates.
Its first two source derivatives are \(m_h\) and \(C_h\).
The source derivatives following from PL5 are
\[
 D_Ah_x=2(v_x^TAv_x)h_x,\qquad
 \partial_{b_i}h_x=2(v_x)_i h_x,
 \tag{PL11}
\]
where the latter varies the center as \(c+Q^{1/2}b\) at this fixed \(Q\).
In particular
\[
 \operatorname{tr}(A\nabla_b^2h_x)
       =[4v_x^TAv_x-2\operatorname{tr}A]h_x .
\]
Introduce
\[
 J_A=\sum_{x,y}h_xh_y C_h(x,y)v_x^TAv_x,\qquad
 K_A=\sum_{x,y}h_xh_y C_h(x,y)v_x^TAv_y.
\]
Symmetry of \(C_h\) gives \(W_A=2J_A-2K_A\). The chain rule gives
\[
 u\partial_u D_Ap=D_Ap+2J_A,
\]
\[
 \mathcal A_A:=
 \operatorname{tr}(A\nabla_b^2p)
 =2D_Ap-2\operatorname{tr}A\,u\partial_up+4K_A .
\]
Subtracting these identities proves the exact fixed-center formula
\[
 u\partial_u\{(D_A-\operatorname{tr}A)p_{Q,c}(u)\}
       =W_{A,Q,c}(u)+\tfrac12\mathcal A_A .
 \tag{PL12}
\]
The physical center in \(D_A\) has been held fixed throughout. This
avoids the extra center transport term that would arise if \(c/L\)
were instead held fixed away from zero.

At fixed \(Q,A\),
\(\mathcal A_A=\operatorname{tr}(Q^{1/2}A Q^{1/2}\nabla_c^2p)\).
Its integral over a period cell is zero, by periodicity and integration
by parts. This proves PL7 at each fixed \(u\). Since \(p=O(u^2)\)
and \(W_A=O(u^2)\) near zero, integrating PL7 in \(du/u\) proves PL8
with no integration constant.

Along a differentiable positive definite path,
\(\partial_t\log\mathcal V(Q_t)=\operatorname{tr}A_t\).
For an increasing path, \(A_t\succeq0\), so PL8 proves that PL9 has
nonnegative derivative. The linear path between \(Q_0,Q_1\) is positive
definite and increasing; its
\(A_t=\tfrac12Q_t^{-1/2}(Q_1-Q_0)Q_t^{-1/2}\) is positive semidefinite.
Integration proves PL10 without simultaneous diagonalization. \(\square\)

This identity extends the center calculation in the
[MC05 proof](magnetic-center-virial-batch-05.md) in two relevant ways:
the periodic center average removes the center term exactly at every
strength, and a shape derivative gives a genuine order for ellipsoids.
The covariance in PL6 is \(C_h\), the Hessian of pressure itself.
The positive pressure production is available without a deficit or a
small-field expansion.

## 3. Fractional Lee--Yang root density and its positive budget

At each \(Q,c\), the even entire function \(Z_{Q,c}(z)\) has the paired
Lee--Yang product
\[
 Z_{Q,c}(z)=\prod_j(1+\lambda_j(Q,c)z^2),
 \qquad \lambda_j>0,\qquad
 2\sum_j\lambda_j=\operatorname{Var}_0Y_{Q,c}<\infty .
 \tag{PL13}
\]
Zeros are counted with multiplicity; \(\lambda_j\) is the inverse
square of the positive imaginary zero height. No Gaussian exponential
factor is present at a fixed \(Q,c\).

Here are the points required for the original infinite source. For a fixed
finite positive source, first take finite free volumes. The finite
multivariate Lee--Yang theorem and Hurwitz's theorem place all zeros
of the limiting scalar moment generating function on the imaginary
axis. Sites with zero field are handled by positive approximations and
another Hurwitz passage; the value at zero is always one. Then exhaust
the Gaussian source itself. The deterministic tail tends to zero in
\(\ell^1\), so the moment generating functions converge uniformly on
compact subsets of the complex plane. The same zero restriction passes.
Moreover \(|Z(z)|\le e^{B_{Q,c}|z|}\).

The classical paired factorization can be obtained either by order-one
Hadamard factorization (the remaining linear exponential is constant
by evenness) or by the Lee--Yang factorization with a possible
nonnegative quadratic Gaussian factor. In the latter form, positivity
of the real product and \(Z(u)\le e^{B_{Q,c}u}\) force that quadratic
coefficient to be zero. Expansion at zero then gives the sum in PL13.
The [complete contribution proof](../msg/pressure-mellin-contribution-batch-06.md)
provides the two limiting passages, the primary factorization reference,
and the no-Gaussian-factor argument explicitly. The order-one bound is
only asserted at a fixed source, and not for an unspecified scaling limit.

Fix a real number
\[
 1<p<2,\qquad q=p/2,\qquad
 C_p=\frac{\pi}{p\sin(\pi p/2)}>0.
 \tag{PL14}
\]
Integration by parts followed by the beta integral gives
\[
 \int_0^\infty\log(1+t^2)t^{-p-1}\,dt
 =\frac2p\int_0^\infty\frac{t^{1-p}}{1+t^2}\,dt=C_p .
\]
Every summand in \(\log Z(u)\) from PL13 is nonnegative for \(u>0\).
Tonelli therefore proves
\[
 \int_0^\infty p_{Q,c}(u)u^{-p-1}\,du
       =C_p\sum_j\lambda_j(Q,c)^q .
 \tag{PL15}
\]
Both sides are finite at each fixed \(Q,c\). Near zero boundedness and
symmetry give \(p(u)\le B_{Q,c}^2u^2/2\); at infinity \(p(u)\le B_{Q,c}u\).
These bounds also hold uniformly for centers and shapes in compact
sets. No extra high-zero tail assumption is needed for this finite-source
statement. The open interval \(1<p<2\) pays both endpoints.

Define the original-model density
\[
 \mathcal M_p(Q)=
 \frac1{\sqrt{\det Q}}\int_{[0,1]^3}\sum_j\lambda_j(Q,c)^q\,dc
 =\frac1{C_p}\int_0^\infty F_Q(u)u^{-p-1}\,du .
 \tag{PL16}
\]
The second expression also establishes measurability without choosing
individual zero labels continuously in \(Q,c\).

### Theorem PL2: order and exact covariance production

For \(0<Q_0\preceq Q_1\),
\[
 0<\mathcal M_p(Q_0)\le\mathcal M_p(Q_1)<\infty .
 \tag{PL17}
\]
For every differentiable increasing path \(Q_t\), \(0\le t\le1\),
with \(A_t\) as in PL5,
\[
 \boxed{\quad
 \mathcal M_p(Q_1)-\mathcal M_p(Q_0)
 =\frac1{pC_p}\int_0^1\frac{dt}{\sqrt{\det Q_t}}
       \int_0^\infty \bar W_{A_t,Q_t}(s)s^{-p-1}\,ds .
 \quad}
 \tag{PL18}
\]
The right side is nonnegative and finite. Thus this is an actual
source-covariance budget, not an assumed integrability condition.

**Proof.** Integrate PL10 against the positive Mellin weight to prove
PL17. Strict positivity follows from the positive variance of the
source, for example its diagonal zero-field covariance contribution.
For PL18 first integrate the derivative in PL8 along the path at each
fixed \(u\). The derivative of the volume factor is already included.
The resulting integrand is nonnegative. Tonelli then permits integrating
over \(u,t,s\) in either order. The remaining inner integral is
\(\int_s^\infty u^{-p-1}du=s^{-p}/p\), proving PL18.
Finite endpoint values in PL16 pay finiteness of the production.
In particular there is no need to integrate a bound on the unaveraged
center Hessian over all strengths; that Hessian was averaged to zero
before this interchange. \(\square\)

In isotropic notation the formula reads
\[
 \mathcal M_p(M)-\mathcal M_p(L)
 =\frac1{pC_p}\int_L^M\frac{dr}{r^4}
       \int_0^\infty\bar W_{I,r^2 I}(s)s^{-p-1}\,ds ,
 \qquad 0<L\le M .
 \tag{PL19}
\]
All scale endpoints are real. At this stage a limit at large scale
exists in \((0,\infty]\) just by monotonicity. The next section identifies
that limit without guessing its finiteness.

## 4. Fixed-strength thermodynamic identification

For a finite cube \(\Lambda_m=\{1,\ldots,m\}^3\), write
\[
 Z^{\mathrm f}_{\Lambda_m}(h)=
 \sum_{\sigma\in\{-1,1\}^{\Lambda_m}}
 \exp\left\{\beta_c\sum_{\substack{\{x,y\}\subset\Lambda_m\\x\sim y}}
                 \sigma_x\sigma_y+h\sum_{x\in\Lambda_m}\sigma_x\right\}.
\]
Define the uniform-field pressure difference by the thermodynamic limit
\[
 \phi(h)=\lim_{m\to\infty}
 \frac{\log Z^{\mathrm f}_{\Lambda_m}(h)
             -\log Z^{\mathrm f}_{\Lambda_m}(0)}{m^3}.
 \tag{PL20}
\]
Here \(h\) is the coefficient of \(\sigma_x\) in the Gibbs exponent;
there is no additional factor \(\beta_c\) in this convention.
The following proof supplies the elementary existence and approximation
facts used below, so no field exponent or critical mixing theorem is
hidden in PL20.

Deleting \(N_e\) edges from any finite graph changes \(\log Z\) by at most
\(\beta_c N_e\), uniformly in all its real external fields. The difference
of a field and zero-field log partition function changes by at most
\(2\beta_c N_e\). These statements follow by bounding the deleted
interaction pointwise between \(-\beta_c N_e\) and \(\beta_c N_e\).

If a cube of side \(N\), a multiple of \(m\), is tiled by cubes of side
\(m\), at most \(3N^3/m\) edges are deleted. Thus its pressure per site
differs from the side-\(m\) pressure by at most \(3\beta_c/m\).
For general \(N\), the leftover strip occupies an \(O(m/N)\) fraction.
The bound per site
\[
 \left|m^{-3}\log Z^{\mathrm f}_{\Lambda_m}(h)\right|
       \le\log2+3\beta_c+|h|
\]
controls that strip. Letting \(N\to\infty\) and then \(m\to\infty\)
makes the limsup and liminf equal. Comparing multiples of a fixed \(m\)
with the resulting limit also shows
\[
 \left|
 \frac{\log Z^{\mathrm f}_{\Lambda_m}(h)
             -\log Z^{\mathrm f}_{\Lambda_m}(0)}{m^3}
       -\phi(h)\right|\le\frac{6\beta_c}{m}.
 \tag{PL21}
\]
The bound is uniform in \(h\). Spin reversal, convexity, and the
deterministic bound on magnetization pass from finite boxes to give
\[
 \phi(0)=0,\quad \phi(h)=\phi(-h),\quad
 0\le\phi(h)\le |h|,\quad
 |\phi(h)-\phi(k)|\le|h-k|.
 \tag{PL22}
\]
Differentiability of \(\phi\) at zero is not a premise.

### Theorem PL3: local pressure limit for a slow Gaussian source

For every fixed \(u>0\) and every fixed \(Q_*>0\),
\[
 \lim_{L\to\infty}
 \frac{p_{L^2Q_*,c}(u)}{L^3}
 =\int_{\mathbb R^3}\phi\!\left(u e^{-y^TQ_*^{-1}y}\right)\,dy .
 \tag{PL23}
\]
The limit is along all real \(L\), uniformly for \(c\) in a bounded
set. In particular, after center averaging and dividing by volume,
\[
 \lim_{L\to\infty}F_{L^2Q_*}(u)
 =P_\infty(u):=\int_{\mathbb R^3}\phi(u e^{-|y|^2})\,dy<\infty .
 \tag{PL24}
\]
This right side does not depend on the fixed ellipsoid \(Q_*\).

**Proof.** The details are given for \(Q_*=I\); a fixed positive
definite \(Q_*\) changes only the Gaussian constants in the same estimates.
Truncate the source to a cube of radius \(RL\). For any source vectors
\(h,\tilde h\), under any probability law on binary spins,
\[
 |\log Ee^{h\cdot\sigma}-\log Ee^{\tilde h\cdot\sigma}|
       \le\sum_x|h_x-\tilde h_x|.
 \tag{PL25}
\]
After division by \(L^3\), the omitted Gaussian tail has limsup bounded
by a constant times \(u\int_{|y|_\infty>R-1}e^{-|y|^2}\,dy\),
uniformly in bounded \(c\). This tends to zero as \(R\to\infty\).

For a source supported in this finite cube \(\Lambda\), condition the
original infinite-volume Gibbs state on its exterior. The conditional
density has the free finite-volume Hamiltonian plus the crossing-edge
energy, of absolute value at most \(\beta_c|\partial_E\Lambda|\).
Both its field and zero-field normalizers therefore compare to their
free analogues within this bound. Their logarithmic ratio differs by
at most \(2\beta_c|\partial_E\Lambda|\), uniformly in the exterior
configuration. Averaging the exponential ratios over that exterior
preserves the same two-sided bound. Consequently the original
log moment generating function and the free finite-box log partition
ratio differ by \(O_\beta(R^2L^2)\).
This comparison uses the original DLR rule and does not require a
correlation-length or boundary-decay estimate.

Partition the box into cubes of integer side \(m\), with \(m\to\infty\)
and \(m/L\to0\). The leftover strip has \(O_R(mL^2)\) sites. Its field
can be removed at cost \(O_R(umL^2)\) by PL25. Cutting between the
complete cubes, and detaching the strip, deletes
\(O_R(L^3/m+L^2)\) edges. The field log ratio changes by at most twice
\(\beta_c\) times this number. On each complete cube replace the
source by its value at one chosen point. The bounded gradient of
\(e^{-|y|^2}\) and PL25 give a total error \(O_R(umL^2)\).

The resulting independent constant-field cube pressures can be
replaced using PL21, with total error \(O_R(\beta_c L^3/m)\).
Their normalized sum is a Riemann sum for
\(\int_{[-R,R]^3}\phi(u e^{-|y|^2})\,dy\), using the Lipschitz
property in PL22. Bounded shifts \(c/L\to0\) cause a uniform vanishing
error. For example \(m=\lfloor\sqrt L\rfloor\) pays every mesoscopic
error for every sufficiently large real \(L\).
Finally let \(R\to\infty\), using both the source tail and
\(\phi(ug)\le ug\). This proves PL23. The linear change of variables
\(y=Q_*^{1/2}z\) gives PL24 after division by \(\sqrt{\det Q_*}\).
\(\square\)

There is also a useful uniform shape consequence. PL10 and PL24 imply
for every fixed \(Q>0\)
\[
 F_Q(u)\le P_\infty(u):
\]
compare \(Q\) to \(L^2Q\) and let \(L\to\infty\).
If \(\lambda_{\min}(Q)\ge r^2\), then \(r^2I\preceq Q\), so
\[
 F_{r^2I}(u)\le F_Q(u)\le P_\infty(u).
 \tag{PL26}
\]
Thus the same limit holds whenever \(\lambda_{\min}(Q)\to\infty\),
with no bounded aspect-ratio requirement. This is a thermodynamic
shape statement about PL9; it does not assert rotational or conformal
invariance of a critical field law.

## 5. Full-sequence density limit and the equation-of-state endpoint

### Theorem PL4: exact Mellin identification, with its finiteness quantifier

For every fixed \(1<p<2\),
\[
 \boxed{\quad
 \lim_{\lambda_{\min}(Q)\to\infty}\mathcal M_p(Q)
 =\mathcal M_p^\infty
 =\frac{p\sin(\pi p/2)}{\pi}
       \left(\frac{\pi}{p}\right)^{3/2}
       \int_0^\infty\phi(h)h^{-p-1}\,dh .
 \quad}
 \tag{PL27}
\]
This is equality in \((0,\infty]\). In particular it covers every
real isotropic \(L\to\infty\) and every sequence of ellipsoids all of
whose principal lengths tend to infinity. The finiteness condition is
exactly
\[
 \mathcal M_p^\infty<\infty
 \quad\Longleftrightarrow\quad
 \int_0^1\phi(h)h^{-p-1}\,dh<\infty .
 \tag{PL28}
\]
There is no claim that PL28 is known at any guessed critical exponent.

**Proof.** For each \(u>0\), PL10 and PL24 give
\(F_{L^2I}(u)\uparrow P_\infty(u)\). Monotone convergence in PL16
therefore gives its isotropic full-sequence limit, even if it is
infinite. Tonelli and \(h=u e^{-|y|^2}\) then give
\[
 \begin{split}
 \int_0^\infty P_\infty(u)u^{-p-1}\,du
 &=\int_{\mathbb R^3}e^{-p|y|^2}\,dy
                  \int_0^\infty\phi(h)h^{-p-1}\,dh\\
 &=\left(\frac{\pi}{p}\right)^{3/2}
                  \int_0^\infty\phi(h)h^{-p-1}\,dh .
 \end{split}
\]
These equalities hold for nonnegative integrands without a prior
integrability assertion. They prove the constant in PL27.
The large-field integral is finite since \(\phi(h)\le h\) and \(p>1\).
This proves PL28. Strict positivity follows already from PL17.

For a fixed \(Q\), repeat the monotone convergence argument along
\(L^2Q\), using PL24, to get the same limit and hence
\(\mathcal M_p(Q)\le\mathcal M_p^\infty\).
The lower bound
\(\mathcal M_p(r^2I)\le\mathcal M_p(Q)\) whenever
\(\lambda_{\min}(Q)\ge r^2\) completes the squeeze.
If the common limit is infinite the latter lower bound alone proves
divergence along every such sequence. \(\square\)

An equivalent equation-of-state form can be obtained without asserting
uniqueness of a Gibbs state at a nonzero field. The convex Lipschitz
function \(\phi\) is locally absolutely continuous. Write
\(m_{\rm th}(h)=\phi'(h)\) at its almost-everywhere points of
differentiability. Evenness and convexity give \(0\le m_{\rm th}\le1\)
on the positive axis and
\(\phi(h)=\int_0^h m_{\rm th}(s)\,ds\).
Tonelli, rather than an integration by parts with unproved endpoint
decay, gives the extended-real identity
\[
 \int_0^\infty\phi(h)h^{-p-1}\,dh
       =\frac1p\int_0^\infty m_{\rm th}(h)h^{-p}\,dh .
 \tag{PL28a}
\]
Thus PL27 also identifies the density with
\((\pi/p)^{3/2}\sin(\pi p/2)/\pi\) times the latter magnetization
integral. Here magnetization denotes the almost-everywhere pressure
derivative just defined; no additional magnetic-state selection is
being imported.

This identifies a full-sequence observable that involves the complete
positive-source Lee--Yang zero family, beyond any one fixed low-order
cumulant. The permitted infinite limit is material. For example, under
the additional and unproved equation-of-state assumption
\[
 \phi(h)\sim A h^r\quad(h\downarrow0),\qquad A>0,\quad1<r<2,
 \tag{PL29}
\]
PL28 is finite for \(p<r\) and infinite for \(p\ge r\).
At \(p=r\) the divergence is logarithmic in the integration variable
near zero. PL27 alone gives no rate in \(L\), and does not permit
replacing that divergence by a claimed multiple of \(\log L\).
Logarithmic corrections to PL29 can change its endpoint decision.

## 6. Strict local flux in the prescribed model

The production is already strictly positive for actual nearest-neighbor
interactions. A quantitative elementary lower bound makes its scale
size explicit.

For an edge \(\{x,y\}\), condition the field law PL3 on all other spins.
The two-spin conditional law has weights
\(\exp\{\beta_c\sigma_x\sigma_y+a\sigma_x+b\sigma_y\}\).
For \(0<u\le2\), both \(|a|\) and \(|b|\) are at most \(2+5\beta_c\).
Its covariance is
\[
 \frac{4(e^{2\beta_c}-e^{-2\beta_c})}{Z_{\mathrm{pair}}^2}
 \ge d_\beta,\qquad
 d_\beta:=\frac{1-e^{-4\beta_c}}4 e^{-20\beta_c-8}>0 ,
 \tag{PL30}
\]
because \(Z_{\mathrm{pair}}\le4e^{11\beta_c+4}\).
The two conditional means are increasing functions of every exterior
spin, by ferromagnetic monotonicity of the two-spin law. FKG for the
exterior marginal makes their covariance nonnegative. The conditional
covariance decomposition therefore gives \(C_h(x,y)\ge d_\beta\)
for every nearest-neighbor pair under this actual source law.

For \(Q=L^2I\), average its nearest-neighbor Gaussian overlap exactly:
\[
 \int_{[0,1]^3}\sum_x
 g_{L,c}(x)g_{L,c}(x+e_j)\,dc
 =\left(\frac{\pi}{2}\right)^{3/2}L^3e^{-1/(2L^2)} .
\]
There are six ordered neighbors. Thus, for \(1\le u\le2\),
\[
 \bar W_{I,L^2I}(u)\ge
 6d_\beta\left(\frac{\pi}{2}\right)^{3/2}
                    u^2L e^{-1/(2L^2)} .
 \tag{PL31}
\]
Insert this restriction of the strength integral into PL19. For all
real \(M\ge L\ge1\),
\[
 \boxed{\quad
 \mathcal M_p(M)-\mathcal M_p(L)
 \ge \frac{a_{\beta,p}}2(L^{-2}-M^{-2}),\qquad
 a_{\beta,p}=
 \frac{6d_\beta(\pi/2)^{3/2}e^{-1/2}}{pC_p}
                  \frac{2^{2-p}-1}{2-p}>0 .
 \quad}
 \tag{PL32}
\]
This lower bound is integrable over large logarithmic scales. It proves
strict production from the original finite-range interaction. It does
not provide critical long-distance production or a non-Gaussian
scaling floor.

## 7. The exact interface with the fixed reference normalizer

Let \(\lambda_j^{\rm norm}(L,c)\) be the roots for \(X_{L,c}\) in PL4.
The exact scaling of the entire function gives
\[
 \lambda_j(L,c)=\Gamma_L^2\lambda_j^{\rm norm}(L,c),\qquad
 \bar J_p(L):=\int_{[0,1]^3}
            \sum_j(\lambda_j^{\rm norm}(L,c))^{p/2}\,dc,
\]
\[
 \boxed{\quad
 \mathcal M_p(L)=\Gamma_L^p L^{-3}\bar J_p(L).
 \quad}
 \tag{PL33}
\]
Hence for every real \(M\ge L>0\),
\[
 \bar J_p(M)\ge
       (M/L)^3(\Gamma_L/\Gamma_M)^p\bar J_p(L),
 \tag{PL34}
\]
with the additional explicit gain from PL32 available after division
by \(\Gamma_M^p M^{-3}\).
This power \(p\in(1,2)\) differs from the fourth magnetic elasticity
power in MC05; it results from integrating the entire pressure over
all positive strengths, with both Mellin endpoints paid.

There is a simple uniform lower bound on \(\bar J_p(L)\), useful for
stating the scope precisely. Since the fixed \(\psi\) is compact and
nonnegative, choose a finite \(C_\psi>0\) with
\(\psi(y)\le C_\psi e^{-2|y|^2}\).
For \(c\in[0,1]^3\), \(L\ge2\),
\[
 e^{-|x-c|^2/L^2}
 \ge e^{-2|c|^2/L^2}e^{-2|x|^2/L^2}.
\]
Entrywise \(G\ge0\) and the preceding pointwise comparisons give
\[
 v_{L,c}:=\operatorname{Var}_0X_{L,c}
       \ge e^{-3}C_\psi^{-2}=v_*>0.
\]
Since \(q=p/2<1\),
\(\sum_j(\lambda_j^{\rm norm})^q
 \ge(\sum_j\lambda_j^{\rm norm})^q=(v_{L,c}/2)^q\).
Therefore
\[
 \bar J_p(L)\ge (v_*/2)^{p/2}\quad(L\ge2).
 \tag{PL35}
\]
For example, if the actual equation-of-state Mellin integral in PL28
is finite, PL33--PL35 imply the unconditional-in-\(L\) consequence
under that stated additional integrability assumption,
\[
 \Gamma_L\le C^\Gamma_{p,\psi} L^{3/p}\quad(L\ge2),\qquad
 C^\Gamma_{p,\psi}
 =\left[\frac{\mathcal M_p^\infty}{(v_*/2)^{p/2}}\right]^{1/p}.
 \tag{PL36}
\]
No finiteness assumption in PL36 is discharged by PL27 alone.

There is also a direct pressure comparison which retains an
equation-of-state endpoint even when its Mellin integral diverges.
PL13 implies
\(\prod_j(1+\lambda_j u^2)\ge1+u^2\sum_j\lambda_j\), first for
finite products and then by monotone passage on the real axis.
The uniform variance lower bound just proved, together with PL26,
therefore yields the original-model inequality
\[
 \boxed{\quad
 \log(1+\tfrac12v_*\Gamma_L^2u^2)
       \le\bar p_L(u)\le L^3P_\infty(u),
       \qquad L\ge2,\ u>0 .
 \quad}
 \tag{PL37}
\]
In particular, if the additional uniform small-field estimate
\(P_\infty(u)\le A u^r\) holds for \(0<u\le u_0\), with
\(A,u_0>0\) and \(1<r\le2\), choose
\(u=(A L^3)^{-1/r}\) in PL37. This gives
\[
 \Gamma_L\le
       \sqrt{\frac{2(e-1)}{v_*}}A^{1/r}L^{3/r},
 \qquad L\ge\max\{2,(A u_0^r)^{-1/3}\}.
 \tag{PL38}
\]
For example the hypothesis follows from
\(\phi(h)\le A_0h^r\) on the same interval, with
\(A=A_0(\pi/r)^{3/2}\).
This is an endpoint implication from a pointwise pressure estimate;
it does not require \(\mathcal M_r^\infty<\infty\).
The needed original small-field bound is still a stated hypothesis.
PL38 supplies only an upper growth bound, with no matching lower bound
or fixed pure-power amplitude.

Conversely, if a fixed power \(\Gamma_L\asymp L^\kappa\) were known
and \(\kappa p<3\), PL17 and PL33 force
\(\bar J_p(L)\ge cL^{3-\kappa p}\).
Thus these fractional root moments need not be uniformly bounded,
even though the normalized variance remains comparable to one.
Under PL29 the candidate endpoint \(p=r\) already has infinite
thermodynamic Mellin density. One cannot select a critical exponent
or fixed amplitude by assuming both Mellin endpoints are harmless.

For the target range \(\kappa=3-\Delta_\sigma\in(2,5/2)\), the algebraic
value \(p=3/\kappa\) lies in \((6/5,3/2)\), inside PL14.
This locates a possible interface for further work; it does not prove
an equation-of-state exponent, hyperscaling, or equality of independent
critical exponents. The missing estimate is quantitative control of
the joint regime \(L\to\infty\), \(u\downarrow0\), together with the
corresponding tails of the normalized zero family. The fixed-\(u\)
thermodynamic limit cannot be substituted into that regime without
such a bound.

## 8. Sources, proof ancestry, and retained failures

The complete problem, entry, and input README were read in this batch.
The source intake is the fixed remote commit
**ba331f4cfc94aa2237281fbc65d2e5bcce6d911d**. Peer units are read-only.
No peer theorem is a premise of PL1--PL38.

The own-unit inputs are:

- [PF05](physical-source-drift-batch-05.md), including its actual
  positive-source law, Lee--Yang convention, and finite-to-infinite
  passages. Root contributed to that proof in batch 05; its separate
  nonauthor review remains the independent review of that input.
- [MC05](magnetic-center-virial-batch-05.md), root/flow05 coauthored,
  with its [full nonauthor review](../msg/review-magnetic-center-virial-batch-05.md).
  PL12 is rederived at fixed physical center and for a matrix shape
  tangent. The nonlinear zero-free-strip error estimate in MC05 is
  not required after the exact period-cell average.
- [magnetic06's contribution](../msg/pressure-mellin-contribution-batch-06.md),
  a coauthor contribution, not an independent review. Its proof and
  primary Newman/DLMF source checks support PL13--PL15. The present
  manuscript also spells out the precise passages used.

The thermodynamic pressure facts PL20--PL25 are proved here by the
finite-range edge bound, tiling, the original DLR identity, and source
Lipschitz continuity. No small-field equation of state, critical
susceptibility estimate, or finite-volume mixing rate is imported.
A targeted primary-domain search for slowly varying Ising pressure
located no specific theorem used here; unrelated abstracts were not
adopted. The proof is analytic and needs no new numerical checker.

The following failed shortcuts are retained explicitly.

1. Center averaging a logarithm is not taking the logarithm of a
   center mixture. PL2 fixes which quantity is proved monotone.
2. Holding a dimensionless center fixed in a physical scale derivative
   generates an extra transport term. PL11--PL12 instead hold the
   lattice center fixed before taking its period average.
3. Pointwise positivity of \(G-C_h\) does not establish its matrix
   positivity. The present proof only needs FKG positivity of \(C_h\)
   and a nonnegative separation quadratic form.
4. A quadratic large-strength covariance bound is insufficient for a
   \(p<2\) Mellin integral. PL18 first removes the center term at fixed
   strength, and then uses nonnegative production plus finite endpoint
   pressures. The contribution note supplies an alternative first-
   derivative domination, not a false second-derivative tail estimate.
5. Bounded individual sources exclude a Gaussian factor at each
   finite \(Q\), but do not exclude such a factor in a scaling limit.
6. The deterministic boundary bound proves only the fixed-strength
   thermodynamic approximation. Its \(L^2\) surface cost is not a paid
   error at a vanishing critical source strength.
7. The limit in PL27 may be infinite. A full-sequence extended-real
   density limit is not full-sequence selection of the normalized
   random field or of its fixed moments.
8. The positive local flux in PL32 has only an integrable \(L^{-2}\)
   logarithmic-scale tail. It cannot replace critical separation
   control or the missing pure-power amplitude estimate.

New mathematical programs run for PL1--PL38: **zero**. Old checkers
rerun for this manuscript: **zero**. Required independent review
should check the fixed-center derivative convention, noncommuting
matrix path, Mellin endpoint and Tonelli order, the infinite-state
boundary comparison before tiling, the universal shape squeeze, the
extended-real quantifier, and the conditional scope of PL36.
