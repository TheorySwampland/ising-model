# Wick suppression and the connected fusion required by a common Ward amplitude

**Unit:** Ising 3.3.10.  
**Batch:** 09, 2026-10-09.  
**Author:** /root/ward_match.  
**Read baseline:** `96ba7624f113684ccb593facf70e3261f019304d`.  
**Status:** WM1–WM31 passed the full
[nonauthor review](review-ward-matching-response.md), including the
separate explicit review of the appended WM31. The author read the
original review completely and its supplemental §8 in full. No
mathematical correction to WM1–WM30 was required; the positive-radius
domain of the arbitrary radial term was clarified before WM31's
additional review. The unknown critical premises remain explicit.

## 0. Result and the unproved critical input

For the **same actual tensor** $Q^0$ in [CW1](trace-conformal-response.md),
the complete Wick contribution to its two-physical-leg response is small:

\[
 |\mathsf W_a(E;f,g)|\le C_{E,f,g}\mathfrak M^2\frac{a^5}{b_a^2}.
 \tag{WM1}
\]

The only critical bound used here is one fixed nonnegative bump's
normalized second moment, displayed in WM2 below. That premise is not
proved. The estimate holds on exactly the mesh set on which the premise
is supplied; no rescaled or intervening mesh is borrowed. For the target
$b_a=c a^{3-\Delta}$, it is $O(a^{2\Delta-1})\to0$ because
$\Delta>1/2$. A short proof of the needed uniform convolution estimate
is supplied directly, using positivity of the original two-point
function and covariances of integer-translated lattice boxes.

The remaining response is an **explicit signed matrix of near-diagonal
connected four-point differences**, with the original vertex and
plaquette centers. Under the additional target two-point limit and a
hypothetical common finite nonzero two-leg Ward amplitude, one concrete
local-translation test forces a nonzero limit of that matrix pairing.
This is a necessary fusion condition; neither the Ward identity nor the
amplitude has been established. In particular, an $a$-dependent
near-diagonal connected channel need not commute with a field limit.
It is not by itself a proof that a fixed Schwartz test has a
non-Gaussian limiting law.

No auxiliary Gaussian projection, positive local contact, RN
normalization, or SS zero/first-jet reassembly enters this estimate.

## 1. A one-bump premise gives a pointwise smooth source convolution

Let $\mu=\mu_{\beta_c}^{\mathrm f}$ be exactly the state in the full
problem, $\beta=\beta_c$, and
$G(u)=\mu(\sigma_0\sigma_u)$. Its lattice translation invariance,
cubic symmetry, spin-reversal symmetry and $0\le G(u)\le1$ are those
of the prescribed zero-field free state. Cubic symmetry follows already
in centered cubic free boxes and survives their limit; it is not a
continuum rotational-invariance input. The positivity needed below is
also immediate from the finite zero-field ferromagnetic expansion
reviewed in [moment-transfer.md, M10](moment-transfer.md).

Fix any mesh set $\mathcal A\subset(0,1/4]$, with $b_a\ne0$ at each
mesh, and one nonnegative real Schwartz function $\rho$ with
$\rho\ge1$ on $[-2,2]^3$. Assume only

\[
 \mathfrak M:=\sup_{a\in\mathcal A}
       \mu[\Phi_a(\rho)^2]<\infty,
 \qquad \Phi_a(f)=b_a\sum_x\sigma_x f(ax).
 \tag{WM2}
\]

As in the earlier one-bump theorem, any fixed nonnegative nonzero bump
can be accommodated by fixed boxes of a smaller size. To keep every
constant and mesh operation visible, the proof is written for WM2.
Only this second moment is used; higher moment convergence or a field
limit is not assumed.

### A translated lattice-box mass bound

Set $N=\lfloor1/a\rfloor$ and
$I_a=[-N,N]^3\cap\mathbb Z^3$. Positivity of $G$ gives

\[
 \mu\!\left[\left(b_a\sum_{x\in I_a}\sigma_x\right)^2\right]
 \le \mu[\Phi_a(\rho)^2]\le\mathfrak M.
 \tag{WM3}
\]

For any integer $w$, the corresponding sum over $w+I_a$ has the
same second moment by an exact lattice translation. Cauchy--Schwarz
therefore yields

\[
 0\le b_a^2\sum_{x\in I_a}\sum_{y\in w+I_a}G(y-x)
       \le\mathfrak M.
 \tag{WM4}
\]

For every displacement $u$ with $\lVert u-w\rVert_\infty\le N$,
its multiplicity in this double sum is

\[
 \prod_{i=1}^3(2N+1-|u_i-w_i|)\ge(N+1)^3\ge a^{-3}.
\]

All summands are nonnegative. Consequently, **uniformly in the integer
center $w$**,

\[
 \boxed{\qquad
 \sum_{\lVert u-w\rVert_\infty\le N}G(u)
                  \le\mathfrak M\frac{a^3}{b_a^2}.
 \qquad}
 \tag{WM5}
\]

The center is arbitrary, and the right side is at the original mesh.
This step needs no pointwise critical power law, comparison of
coordinate directions, susceptibility at another scale, or
continuum isotropy.

### The continuous convolution

For a real Schwartz $f$, define a smooth function of the **physical**
variable $z\in\mathbb R^3$:

\[
 F_{a,f}(z):=b_a\sum_{u\in\mathbb Z^3}G(u)f(z-au).
 \tag{WM6}
\]

At a vertex $z=ax$, translation invariance identifies it exactly as
$F_{a,f}(ax)=\mu[\sigma_x\Phi_a(f)]$. No value of a spin at a
nonlattice point is being defined. Away from vertices WM6 is only a
convenient deterministic interpolation of that convolution.

Write

\[
 \mathcal W(h)=\sum_{k\in\mathbb Z^3}
           \sup_{t\in k+[0,1)^3}|h(t)|.
\]

For fixed $z,k$, the lattice sites $u$ with $z-au\in k+[0,1)^3$
lie in a cube of side $1/a$. Choose an integer nearest its center.
Since $a\le1/4$, every such site is within $N$ in max norm of that
integer center: its distance is at most $1/(2a)+1/2\le\lfloor1/a\rfloor$.
WM5 thus applies to each of these cubes. After taking absolute values,
partitioning the $u$-sum by $k$, and using $G\ge0$, one obtains for
every fixed multi-index $\alpha$

\[
 \boxed{\qquad
 \sup_{z\in\mathbb R^3}|\partial^\alpha F_{a,f}(z)|
 \le \mathfrak M\frac{a^3}{|b_a|}
                         \mathcal W(\partial^\alpha f).
 \qquad}
 \tag{WM7}
\]

At a fixed mesh, the sum and each differentiated sum converge locally
uniformly, since $G\le1$ and $f$ is Schwartz. This justifies the
termwise derivative; the global uniform bound is then WM7. Each
$\mathcal W(\partial^\alpha f)$ is controlled by a continuous Schwartz
seminorm, for example with any polynomial weight exponent greater
than three. Under the target pure power,

\[
 \|F_{a,f}\|_{C_b^k}
       \le C_{k,f}\mathfrak M c^{-1}a^\Delta.
 \tag{WM8}
\]

The interpolation is useful precisely because all actual component
centers can be retained. It does not impose regularity on the original
unsmeared two-point function.

## 2. The actual tensor and its exact two-leg split

Retain without rescaling the original local tensor:

\[
 \begin{split}
 Q^0_{ii}(x)&=\frac\beta2
                 (1-\sigma_{x-e_i}\sigma_{x+e_i}),\\
 Q^0_{ij}(x+(e_i+e_j)/2)&=\frac\beta2
       (\sigma_{x+e_i}\sigma_{x+e_j}
                    -\sigma_x\sigma_{x+e_i+e_j}),\quad i<j.
 \end{split}
 \tag{WM9}
\]

For each mesh, let $E^a$ be any deterministic symmetric coefficient
array on these actual grids, supported in a fixed physical compact
set, uniformly bounded, and satisfying
$\sum_i E^a_{ii}(ax)=0$ at **every vertex**. Define

\[
 \begin{split}
 T_a^0(E^a)={}&\sum_x\sum_i E^a_{ii}(ax)Q^0_{ii}(x)\\
 &+2\sum_x\sum_{i<j}
 E^a_{ij}(a(x+(e_i+e_j)/2))
 Q^0_{ij}(x+(e_i+e_j)/2).
 \end{split}
 \tag{WM10}
\]

There is no $a^3$ multiplying this raw tensor. The coefficient arrays
need not have derivative bounds for the present estimate. In
particular they include both continuous $\mathcal C(v)$ sampled at
its actual centers and the corrected discrete strain $E^a[v]$ of CW.
The exact conventions of the earlier tensor are unchanged.

### Vacuum term

Cubic symmetry gives $G(2e_i)$ independent of $i$, while coordinate
reflection gives $G(e_i-e_j)=G(e_i+e_j)$. Therefore

\[
 \mu[Q^0_{ii}]=q_\beta\quad\hbox{independent of }i,
 \qquad \mu[Q^0_{ij}]=0\quad(i<j),
 \qquad \mu[T_a^0(E^a)]=0.
 \tag{WM11}
\]

The last equality uses trace zero at the same vertex before summing.
It does not discard an unknown scalar trace fluctuation or relocate a
plaquette component.

### Connected four-point function with two smeared legs

Set $F_f=F_{a,f}$, $F_g=F_{a,g}$ for brevity and define, for lattice
vertices $r,s$,

\[
 \begin{split}
 C_a(r,s;f,g):={}&\mu[\sigma_r\sigma_s\Phi_a(f)\Phi_a(g)]
        -G(s-r)\mu[\Phi_a(f)\Phi_a(g)]\\
       &-F_f(ar)F_g(as)-F_g(ar)F_f(as).
 \end{split}
 \tag{WM12}
\]

It is exactly

\[
 C_a(r,s;f,g)=b_a^2\sum_{y,z}
        u_4(r,s,y,z)f(ay)g(az),
 \tag{WM13}
\]

where $u_4$ is the fourth joint cumulant of the zero-mean original
spins, with all repeated labels retained. Absolute convergence at a
fixed mesh follows from bounded spins and Schwartz summability. For
example
$C_a(r,r;f,g)=-2F_f(ar)F_g(ar)$; a repeated-spin cumulant is not zero.
No normal ordering of the physical spins is tacitly assumed.

For a physical center $z$ and relative half-displacement $h$, write

\[
 R_a(z,h)=F_f(z+h)F_g(z-h)+F_g(z+h)F_f(z-h).
 \tag{WM14}
\]

This is an even smooth function of $h$, so its first $h$-derivative
at zero vanishes identically. Define the following two symmetric
matrices on the actual component grids:

\[
 \begin{split}
 \mathfrak W_{ii,a}(ax)
  &=-\frac\beta2\left\{R_a(ax,ae_i)
                  -\frac13\sum_{k=1}^3R_a(ax,ae_k)\right\},\\
 \mathfrak W_{ij,a}(z)
  &=\frac\beta2\left\{
      R_a\left(z,\frac a2(e_i-e_j)\right)
       -R_a\left(z,\frac a2(e_i+e_j)\right)\right\},
 \\[-1mm]
 &\hspace{52mm} z=a(x+(e_i+e_j)/2),\quad i<j,
 \end{split}
 \tag{WM15}
\]

and

\[
 \begin{split}
 \mathfrak C_{ii,a}(ax;f,g)
  &=-\frac\beta2\left\{C_a(x-e_i,x+e_i;f,g)
       -\frac13\sum_{k=1}^3C_a(x-e_k,x+e_k;f,g)\right\},\\
 \mathfrak C_{ij,a}(z;f,g)
  &=\frac\beta2\left\{C_a(x+e_i,x+e_j;f,g)
                    -C_a(x,x+e_i+e_j;f,g)\right\},\\[-1mm]
 &\hspace{52mm} z=a(x+(e_i+e_j)/2),\quad i<j.
 \end{split}
 \tag{WM16}
\]

Both diagonal matrices are pointwise tracefree. Let
$\langle E,A\rangle_a$ mean exactly the vertex sum plus twice the
$i<j$ plaquette sum in WM10. Substitution of WM12 into WM9, with
WM11, gives the exact finite-mesh identity

\[
 \boxed{\quad
 \mu[T_a^0(E^a)\Phi_a(f)\Phi_a(g)]
  =\underbrace{\langle E^a,\mathfrak W_a\rangle_a}_{\mathsf W_a(E^a;f,g)}
     +\langle E^a,\mathfrak C_a(f,g)\rangle_a.
 \quad}
 \tag{WM17}
\]

For the diagonal part the subtracted average in WM15--WM16 does not
change its contraction because the coefficient trace is zero. For the
off-diagonal part, both pairs in each plaquette have the *same*
physical midpoint, and their half-displacements are precisely those
in WM15. The scalar vacuum coefficient multiplies
$\mu[\Phi_a(f)\Phi_a(g)]$ and cancels by WM11. These are all terms in
the fourth-moment expansion.

## 3. Suppression of every Wick term in the two-leg response

The cancellation can now be estimated before summing the raw tensor.
For fixed $z$, the Hessian in $h$ of WM14 is a sum of products of
at most two derivatives of $F_f,F_g$. Taylor's integral formula and
its exact evenness give

\[
 |R_a(z,h)-R_a(z,0)|
  \le C|h|^2\|F_f\|_{C_b^2}\|F_g\|_{C_b^2}.
 \tag{WM18}
\]

Consequently every component of WM15 is bounded by

\[
 \sup_z|\mathfrak W_{ij,a}(z)|
  \le C_{\beta,f,g}\mathfrak M^2\frac{a^8}{b_a^2}.
 \tag{WM19}
\]

There are $O_E(a^{-3})$ components in the fixed physical support of
$E^a$, and the arrays are uniformly bounded. Multiplying WM19 by
that count, including the fixed off-diagonal factor two, proves WM1.
For the actual compact-vector strain and the target pure power this
reads

\[
 \boxed{\quad
 \mu[T_a^0(\mathcal C(v))\Phi_a(f)\Phi_a(g)]
 =\langle\mathcal C(v),\mathfrak C_a(f,g)\rangle_a
                         +O(a^{2\Delta-1}).
 \quad}
 \tag{WM20}
\]

The error estimate is uniform for bounded coefficient arrays with a
common compact support and for bounded Schwartz families of $f,g$.
It holds on any mesh set carrying WM2. This includes all real meshes
if WM2 is established there, but does not turn a subsequence premise
into a full-sequence one.

The gain $a^2$ in WM18 comes from the actual midpoint symmetries;
the gain $a^{2\Delta}$ is the product of the two WM8 source
convolutions. Dividing by the raw $a^3$ site volume leaves the
positive exponent $2\Delta-1$. No continuum stress tensor,
conformal symmetry, auxiliary-field Gaussianity, or a critical
pointwise $G(u)\asymp |u|^{-2\Delta}$ estimate was used.

This theorem concerns the *fully Wick part* of the physical fourth
moment. It does not bound the connected matrix WM16 or its sign.
A Gaussian reference with exactly the same $G$, used only to compute
that Wick part, therefore gives a vanishing response in this raw
normalization. The reference measure is not being identified with the
Ising measure or its scaling limit.

## 4. An explicit nonzero source test forces connected fusion

This section is conditional on additional statements that are targets,
not consequences of Sections 1--3. Suppose along the same meshes:

1. the physical two-point moments converge with the required kernel
   $S_2(x,y)=|x-y|^{-2\Delta}$;
2. there is one fixed finite $Z_T\ne0$ for which the two-leg Ward
   response holds for every required compact smooth $v$ and pair
   $f,g$:

\[
 \begin{split}
 Z_T\mu[T_a^0(\mathcal C(v))\Phi_a(f)\Phi_a(g)]
  &+\mu[\Phi_a(L_v^\Delta f)\Phi_a(g)]\\
  &+\mu[\Phi_a(f)\Phi_a(L_v^\Delta g)]\longrightarrow0,\\
 L_v^\Delta f&=v\cdot\nabla f+
                       \frac{3-\Delta}{3}(\operatorname{div}v)f.
 \end{split}
 \tag{WM21}
\]

This is the two-leg member of the same raw-tensor hierarchy in CW29
and the current open-estimate ledger. No characteristic bound is being
differentiated without a moment premise. With WM2, WM20 and the two
assumptions just stated imply

\[
 \boxed{\quad
 \langle\mathcal C(v),\mathfrak C_a(f,g)\rangle_a
        \longrightarrow-\frac{\mathcal B_v(f,g)}{Z_T},
 \quad}
 \tag{WM22}
\]

where

\[
 \mathcal B_v(f,g)=
 \iint |x-y|^{-2\Delta}
  \{(L_v^\Delta f)(x)g(y)+f(x)(L_v^\Delta g)(y)\}\,dx\,dy.
 \tag{WM23}
\]

For separated compact probe supports this is an ordinary smooth-kernel
integral. Integration by parts gives, on those supports,

\[
 \begin{split}
 \mathcal B_v(f,g)=-\iint f(x)g(y)\big[&
   v(x)\cdot\nabla_x S_2(x,y)+v(y)\cdot\nabla_y S_2(x,y)\\
 &+\tfrac\Delta3
   \{\operatorname{div}v(x)+\operatorname{div}v(y)\}S_2(x,y)
                         \big]dx\,dy.
 \end{split}
 \tag{WM24}
\]

There is a simple explicit nonzero test. Choose nonzero nonnegative
$f,g\in C_c^\infty$ with

\[
 \operatorname{supp}f\subset B_{1/8}(0),\qquad
 \operatorname{supp}g\subset B_{1/8}(4e_1).
\]

Choose a smooth scalar cutoff $\chi=1$ on $B_{1/4}(0)$, zero outside
$B_{1/2}(0)$, and set $v=e_1\chi$. On the probe supports,
$L_v^\Delta f=\partial_1 f$ and $L_v^\Delta g=0$. Thus

\[
 \begin{split}
 \mathcal B_v(f,g)
 &=2\Delta\iint f(x)g(y)(x_1-y_1)
                            |x-y|^{-2\Delta-2}\,dx\,dy<0,\\
 -\mathcal B_v(f,g)
 &\ge 2\Delta\,\frac{15}{4}
        \left(\frac{17}{4}\right)^{-2\Delta-2}
                          \left(\int f\right)\left(\int g\right)>0.
 \end{split}
 \tag{WM25}
\]

The actual strain is supported in the intervening annulus, with a
positive physical distance from both probes. This test moves one
probe locally while holding the other fixed. Its nonzero value is
calculated from the required two-point kernel, not obtained from
positive raw stress contact or from a field OPE. In particular the
same finite $Z_T$ in WM21 would force a nonzero **signed** connected
four-point fusion pairing in that annulus.

The sign of $Z_T$ is not supplied by WM25. Nor does this calculation
show that such a common coefficient exists, is bounded away from zero,
or works on higher source degrees.

## 5. The exact fusion budget and a regularity obstruction

Define an explicitly normalized signed matrix, still on its actual
component grids,

\[
 \widehat{\mathfrak C}_{ij,a}=a^{-2\Delta}\mathfrak C_{ij,a},
 \qquad
 \mathscr K_{ij,a}=a^{-3}\mathfrak C_{ij,a}
                 =a^{2\Delta-3}\widehat{\mathfrak C}_{ij,a}.
 \tag{WM26}
\]

Then the raw pairing in WM22 is exactly

\[
 \langle\mathcal C(v),\mathfrak C_a\rangle_a
       =a^3\langle\mathcal C(v),\mathscr K_a\rangle_a.
 \tag{WM27}
\]

The angle brackets on the right retain the same sum and off-diagonal
factor two; the displayed $a^3$ is only an algebraic rewriting.
WM22 specifies a necessary weak limit of this **smeared connected
fusion matrix**. It does not posit a local continuum OPE or an
unsmeared stress limit.

For the witness WM25, let $K$ be a fixed compact set containing all
its strain component centers. The nonzero limit in WM22 implies,
for all sufficiently small meshes,

\[
 \begin{split}
 a^3\sum_{z\in K,\,i\le j}
       |\widehat{\mathfrak C}_{ij,a}(z;f,g)|
         &\ge c_{v,f,g,Z_T}a^{3-2\Delta},\\
 \sup_{z\in K,\,i\le j}
       |\widehat{\mathfrak C}_{ij,a}(z;f,g)|
         &\ge c'_{v,f,g,Z_T}a^{3-2\Delta}.
 \end{split}
 \tag{WM28}
\]

Here the sums range over the appropriate component grids. For the first
inequality, bound the signed pairing by $2\|\mathcal C(v)\|_\infty$
times the unsigned sum and use its nonzero limit. The second follows
because the number of actual centers in $K$ is $O(a^{-3})$.
These are conditional lower bounds for the specified fusion channel,
not lower bounds for an ordinary stress covariance.

There is also a concrete obstruction to a tempting closure. Suppose
that the values

\[
 a^{-2\Delta}C_a(r,s;f,g)
\]

admit a function $U_a(z,h)$ with
$z=a(r+s)/2$, $h=a(r-s)/2$, for every pair in WM16. At a plaquette center, $U_a(z,0)$ is merely
the extension's common value; it does not denote a spin at a
nonlattice site. At a vertex it may be required to match the actual
repeated-spin cumulant. Assume, uniformly over a fixed compact collar
and sufficiently small $|h|$,

\[
 |U_a(z,h)-U_a(z,0)|\le C|h|^\gamma,
                  \qquad \gamma>3-2\Delta.
 \tag{WM29}
\]

Only the values at the actual pair endpoints are required to agree;
this is an explicit additional regularity assumption, not an
interpolation theorem. The common value at $h=0$ cancels in each
diagonal trace difference and each plaquette difference. It follows
that

\[
 \sup_{z,i\le j}|\mathfrak C_{ij,a}(z)|\le C a^{2\Delta+\gamma},
 \qquad
 |\langle E^a,\mathfrak C_a\rangle_a|
                   \le C_E a^{2\Delta+\gamma-3}\longrightarrow0.
 \tag{WM30}
\]

Combining WM30 with WM1 would contradict WM21 for WM25 if the target
$S_2$ limit also held. In particular, a uniformly $C^2$ extension in
the relative displacement which is even in $h$ has zero first
relative derivative at $h=0$, and satisfies WM29 with $\gamma=2$.
Since $2\Delta-1>0$, such a closure cannot carry the required Ward
amplitude. The same conclusion follows from a uniformly even
$C^{1,\alpha}$ extension when $\alpha>2-2\Delta$.

At the borderline $\gamma=3-2\Delta\in(1,2)$, this counting leaves an
order-one budget. That exponent is deduced from WM16 and the raw site
count; it is **not** an assumed spin-2 OPE exponent or a proof that the
Ising channel has that regularity. A sufficiently large signed fusion
response can only be sought beyond the overly regular closure just
excluded.

### Arbitrary radial fusion can be subtracted exactly

The regularity obstruction can be restricted to an anisotropic
remainder. Let the normalized pair values used in WM16 admit the
decomposition

\[
 \begin{gathered}
 a^{-2\Delta}C_a(r,s;f,g)
   =U_a\left(\frac{a(r+s)}2,\frac{a(r-s)}2\right),\\
 U_a(z,h)=S_a(z,|h|)+V_a(z,h),\qquad
 |V_a(z,h)-V_a(z,0)|\le C|h|^\gamma,\quad
                              \gamma>3-2\Delta .
 \end{gathered}
 \tag{WM31}
\]

Here $S_a$ is an arbitrary scalar function of the center and relative
radius, allowed to depend on the mesh, sources and component-center
grid. Its finite values need have **no uniform bound or radial
regularity**. It only needs to be defined at the actual positive
radii; neither $S_a(z,0)$ nor $U_a(z,0)$ is required, and divergence as
the mesh or radius tends to zero is allowed. The same $S_a(z,|h|)$
must be used for all compared directions at a given center. Only the
remainder $V_a$ has the displayed regularity bound. At a nonvertex center, the value
$V_a(z,0)$ is again just an extension value, not a physical spin
observable.

The radial contribution disappears from WM16 **exactly**. At a
diagonal vertex all three compared half-displacements have length
$a$, hence the radial term is
$S_a(z,a)-\frac13\sum_{k=1}^3S_a(z,a)=0$.
At a plaquette center the two compared half-displacements
$a(e_i-e_j)/2$ and $a(e_i+e_j)/2$ both have length $a/\sqrt2$,
so their radial values also agree exactly. The remaining
$V_a(z,0)$ cancels for the same reason as in WM29.

Thus WM31 implies the very same bounds in WM30, with the constant
depending only on the regularity budget of $V_a$ and not on any size
of $S_a$. In particular, arbitrary rough scalar radial fusion cannot
carry the nonzero anisotropic response required by WM22. A uniformly
even $C^2$, or even $C^{1,\alpha}$ with $\alpha>2-2\Delta$, bound is
only needed on $V_a$ to obtain the corresponding obstruction.

This is an exact statement about the displayed correlation matrix.
It does not assume the actual connected Ising kernel is radial,
change the physical tensor, improve its scalar trace, or claim that
a thermal scaling field has been identified. It also does not
manufacture a preferred radial subtraction: the conclusion applies
to any proposed decomposition satisfying the stated common-center
condition.

## 6. Failure record and scope

1. **The bump bound is still an input.** WM7 does not prove WM2,
   choose a valid $\Delta$, or obtain the original pure power. The
   proof is meshwise and does not strengthen a sparse mesh premise.
2. **Pairing bounds do not estimate the signed fusion matrix.** The
   exact four-point split removes every Wick term in this two-leg
   test, but WM16 remains a genuine connected response. Positivity of
   $G$, or the known sign of some scalar cumulants, gives no common
   tensor amplitude through the angular differences in WM16.
3. **A microscopic Taylor expansion of the spins is invalid.** The
   Taylor expansion in WM18 acts only on the deterministic convolution
   of a smooth source with $G$. In particular no difference of
   original spins has been treated as an $O(a)$ variable.
4. **No center relocation is hidden.** Both diagonal and off-diagonal
   cancellations are at their own actual midpoints. Comparing
   plaquette and vertex observables directly would introduce a new
   problem and was not used.
5. **Fusion need not commute with a field limit.** A nonzero WM22 can
   coexist logically with vanishing connected four-point tests at
   fixed separated physical locations if their fusion is not uniform.
   To turn it into the problem's fixed-Schwartz non-Gaussian criterion
   requires additional control of that interchange. WM22 alone does
   not do so.
6. **Too much near-diagonal regularity destroys the channel.** WM29
   identifies an actual failure condition for a proposed closure.
   The target only asks for smooth kernels away from coincidence; it
   does not assert WM29, so this is no contradiction to the target.
7. **The coefficient remains unconstructed.** WM25 makes the
   two-leg source response nonzero *if its target kernel limit is
   available*. It does not supply $Z_T\ne0$, solve compact-vector
   Ward, or pay the signed SCT shell. Higher external legs and
   growing-shell budgets belong to the concurrent shell branch.

## 7. Source and collaboration record

The full `AGENTS.md`, owned `ENTRY.md`, `input/problem.md`, and
`input/README.md` were read. The full current open-estimate §14 was
read. `AGENTS2.md` and other units were not read or modified in this
branch.

The complete owned [CW manuscript](trace-conformal-response.md),
[CG manuscript](conditional-gaussian-ward.md), and
[SS manuscript](spin-score-response.md) were read. A truncated combined
CW/CG display was completed with the missing initial and final text
before claiming a complete read. Their role was to fix the actual
raw tensor, geometric source convention and already-paid interfaces,
and to avoid circularly treating CG/SS reassembly as Ward evidence.
Only CW1, CW29 and the unchanged target source operator are mathematical
interfaces used here. The quantitative bounds WM5--WM8 and WM18--WM20
are derived in this note from WM2.

The complete [one-bump moment manuscript](moment-transfer.md) was read,
including its elementary finite-current positivity and pairing proof.
The present covariance-of-translated-box argument is written in full;
no higher pairing theorem or external critical estimate is adopted.
No external paper is used as an additional input to the WM proof,
and no numerical test or old checker was run. The author's separate
SC review subsequently opened the versioned MMS source for SC's
original and optional proofs; that precise reading range is recorded
in [review-shell-cancellation-response.md](review-shell-cancellation-response.md),
not adopted as a premise of WM1–WM31.

The two-leg Wick mechanism was developed independently in this branch
before root reported that the concurrent shell branch had found a
related estimate. Root then divided work: this manuscript retains the
meshwise convolution proof and explicit nonzero two-leg fusion test;
the shell branch investigates higher external legs and the SCT shell
budget. That subsequent coordination means an ensuing cross-review
will not be described as blind. The main calculations, assumptions
and center conventions remain fully displayed for independent
reconstruction.

After the original WM1–WM30 review, this author proposed the exact
radial subtraction in WM31 and root authorized its addition. The
reviewer requested the explicit positive-radius-only domain for the
arbitrary scalar term; that clarification was included before the
separate WM31 review. Both review stages and the original frozen
versions are preserved in the linked review. Only status and
provenance text changed after the supplemental approval.

The full non-Gaussian conformal scaling limit, all real-mesh law and
Schwartz moment convergence, scalar OS including clustering, and all
finite-admissible Möbius transformations remain unproved.
