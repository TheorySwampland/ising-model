# Local Perron affinity and physical gluing in a free cylinder

Research date: 2026-10-08. The polynomial Perron overlap extends to arbitrary local transverse coupling changes in one fixed free cylinder. Reflection symmetry and equal pressures are unnecessary. This permits successive actual line positions in the same cylinder, whose free-boundary pressures generally differ. A separate entrywise settling estimate below justifies replacing sufficiently long blocks by Perron projectors inside an arbitrary positive product, with an explicit error.

## General local comparison

Put \(\beta=\beta_c\), \(K=K_{\rm IR}\ge1\), and let \(W\subset\mathbb Z^2\) be any nonempty finite transverse set, with \(A=|W|\). There are free transverse boundaries and positive longitudinal couplings \(\beta\). Write

\[
L=\lceil2KA\rceil,\qquad
M_W=K^2\left(\mathfrak h_{L-1}+\frac{28}{9}\right),
\qquad
\mathfrak h_{L-1}=\sum_{n=1}^{L-1}\frac1n.
\tag{1}
\]

Let two transverse coupling fields \(\kappa_0,\kappa_1\) satisfy \(|\kappa_i(e)|\le\beta\), and put

\[
\delta_e=\kappa_1(e)-\kappa_0(e),\qquad
V(s)=\sum_{e\subset W}\delta_e\sigma_e(s),\qquad
b=\sum_{e\subset W}|\delta_e|.
\tag{2}
\]

Only finitely many terms occur. The straight interpolation remains critically dominated. Set

\[
\begin{gathered}
D_i(s)=\exp\!\left(\sum_{e\subset W}\kappa_i(e)\sigma_e(s)\right),
\qquad Q=e^V,\qquad D_1=D_0Q,\\
B_W(s,t)=\exp\!\left(\beta\sum_{u\in W}s_ut_u\right),\\
T_i=D_i^{1/2}B_WD_i^{1/2},
\qquad S_i=B_W^{1/2}D_iB_W^{1/2}.
\end{gathered}
\tag{3}
\]

Both symmetric transfer conventions are positive definite and entrywise positive. Their common Perron eigenvalue is \(\Lambda_i\); write \(\psi_i,\chi_i\) for the respective normalized positive Perron vectors. Define

\[
p=\log\frac{\Lambda_1}{\Lambda_0},\qquad
a_\psi=\langle\psi_0,\psi_1\rangle,\qquad
a_\chi=\langle\chi_0,\chi_1\rangle.
\]

Then

\[
\boxed{\quad
a_\chi\ge e^{-b^2M_W},
\qquad
a_\psi\ge
\frac{\cosh(p/2)}{\cosh(b/2)}\,e^{-b^2M_W}.
\quad}
\tag{4}
\]

For a change on one transverse bond, \(V=\delta\sigma_e\), there is the exact bridge

\[
\boxed{\quad
\cosh(\delta/2)\,a_\psi
=\cosh(p/2)\,a_\chi.
\quad}
\tag{5}
\]

In particular, a full sign flip has \(|\delta|=2\beta\) and obeys

\[
a_\chi\ge e^{-4\beta^2M_W},\qquad
a_\psi\ge\operatorname{sech}\beta\,e^{-4\beta^2M_W}.
\tag{6}
\]

These are polynomial lower bounds in \(A\), uniformly over the background sign field, the changed bond, and the free transverse shape. No equality of \(\Lambda_0\) and \(\Lambda_1\) is imposed.

## Pressure-normalized endpoint identity

Let \(G_W\) be the positive critical cylinder two-point function and

\[
g_W(n)=\max_{a,c\in W}G_W((a,0),(c,n)).
\]

The [free-cylinder separator estimate](cylinder-perron-affinity.md) gives

\[
g_W(n)\le K/n,\qquad
g_W(n)\le (K/L)\,2^{1-\lfloor n/L\rfloor}\quad(n\ge L),
\qquad
\sum_{n\ge1}n\,g_W(n)^2\le M_W.
\tag{7}
\]

The proof uses only the size of a transverse separator, so it does not require a reflection-compatible \(W\).

In the stationary cylinder with transverse field \(\kappa_0\), change the field to \(\kappa_1\) on \(N\) consecutive slices. Its actual partition ratio is

\[
H_N=\mu_{\kappa_0}\exp\!\left(\sum_{z=1}^NV(\sigma_z)\right)
=\left\langle\chi_0,
\left(\frac{S_1}{\Lambda_0}\right)^N\chi_0\right\rangle.
\tag{8}
\]

This identity is a direct finite transfer multiplication followed by removal of the free longitudinal ends. It does not use spatial symmetry. Consequently

\[
h_N=e^{-Np}H_N
=\left\langle\chi_0,
\left(\frac{S_1}{\Lambda_1}\right)^N\chi_0\right\rangle
=\int_{(0,1]}\lambda^N\,d\nu(\lambda),
\tag{9}
\]

where \(\nu\) is a probability measure with atom \(a_\chi^2>0\) at one. Thus \(h_0=1\), \(h_N\downarrow a_\chi^2\), and

\[
\mathcal E_k=\log\frac{H_{k+2}H_k}{H_{k+1}^2}
=\log\frac{h_{k+2}h_k}{h_{k+1}^2}\ge0.
\tag{10}
\]

For the upper bound, retain the middle \(k\) changed slices and interpolate the two additional endpoint slices independently. Each covariance contains two transverse bond energies at longitudinal separation \(k+1\). The signed energy comparison, with the positive cylinder as comparison graph, gives

\[
0\le\mathcal E_k
\le
2\sum_{e,f}|\delta_e\delta_f|\,g_W(k+1)^2
=2b^2g_W(k+1)^2.
\tag{11}
\]

The positive sign in (10) comes from the transfer moment measure, not from a sign assumption on the interpolating energy covariance. The comparison is first made in finite free cylinders and then passed to their fixed-width limits.

The ratios \(h_{n+1}/h_n\) increase to one. Summing their logarithmic increments and then using nonnegative summation yields the exact identity

\[
-2\log a_\chi
=-\log h_\infty
=\sum_{k\ge0}(k+1)\mathcal E_k
\le2b^2M_W.
\tag{12}
\]

This proves the first part of (4). Unequal pressures disappear from the second difference and are retained explicitly in (9).

## Physical slice bridge

The vector correspondence is

\[
\chi_i=\Lambda_i^{-1/2}B_W^{1/2}D_i^{1/2}\psi_i.
\]

Using first the left Perron equation for \(T_0\), and then the right equation for \(T_1\), gives both exact forms

\[
a_\chi
=e^{-p/2}\langle\psi_0,e^{V/2}\psi_1\rangle
=e^{p/2}\langle\psi_0,e^{-V/2}\psi_1\rangle.
\tag{13}
\]

They involve no commuting of a diagonal perturbation past a transfer matrix. Adding the two identities after moving their scalar factors gives

\[
\boxed{\quad
a_\chi\cosh(p/2)
=\langle\psi_0,\cosh(V/2)\psi_1\rangle.
\quad}
\tag{14}
\]

Since \(|V|\le b\) and all Perron coordinates are positive, (14) proves the second part of (4). For one bond, \(\cosh(V/2)=\cosh(\delta/2)\) pointwise, proving (5). The stationary physical slice laws are \(\pi_i(s)=\psi_i(s)^2\), so \(a_\psi\) is their full-spin Hellinger affinity.

The elementary pressure bound \(|p|\le b\) follows from \(e^{-b}D_0\le D_1\le e^bD_0\) and the Perron comparison, consistently with the factor in (4). It does not require the free boundary to be translation invariant.

## Actual moving line

For a rectangular transverse \(W\), a straight axis-parallel twist line can be represented by a dual path in each slice from its transverse position to the free boundary. Move the line by one dual edge and add that edge to the path modulo two. Exactly one crossed primal transverse bond changes sign. Repeating this construction along a finite transverse nearest-neighbor walk gives signed slice fields \(\kappa_0,\ldots,\kappa_m\), all on the same \(W\), with one-bond differences at successive positions. The paths may retain closed components, so the actual sign fields and the common spin coordinates remain explicitly fixed. Returning to the same transverse position alone need not restore the initial sign field: a traversed closed dual loop can remain. A retraced or palindromic walk does restore the field, as does any walk whose accumulated dual chain vanishes modulo two.

Equations (5)–(6) apply at every step. Boundary-dependent plateau pressures \(\log\Lambda_i\) are retained. At a slice where the path changes, the corresponding transverse connector is part of the actual three-dimensional twist geometry.

For sharp changes between full-strength slice fields, the exact product uses \(S_i=B_W^{1/2}D_iB_W^{1/2}\). For example, with \(\kappa_0\) outside consecutive plateaus of fields \(\kappa_1,\ldots,\kappa_m\) and lengths \(n_1,\ldots,n_m\), their partition ratio, divided by the individual plateau pressure factors, is exactly

\[
\mathcal R
=
\frac{H_{\rm path}}
{\prod_{i=1}^m(\Lambda_i/\Lambda_0)^{n_i}}
=
\left\langle\chi_0,
\prod_{i=1}^m
\left(\frac{S_i}{\Lambda_i}\right)^{n_i}
\chi_0\right\rangle.
\tag{15}
\]

The displayed order fixes one longitudinal orientation; reversing it gives the same scalar by transpose. A naive product of the \(T_i\) conventions instead puts geometric-mean transverse weights at transitions, unless the needed interface factors are included. Formula (15) avoids that change of physical model.

Every normalized factor \(S_i/\Lambda_i\) is a positive operator of norm one. Their product is a norm contraction, and its entries are positive. Consequently \(0<\mathcal R\le1\) for these unit Perron exterior vectors, even without a dwell assumption.

## Uniform settling and arbitrary positive boundary

The [Newman comparison for finite slice observables](../work/critical-modulus.md), applied with the positive cylinder, also gives a uniform spectral estimate. If \(v\perp\psi_i\) is a normalized eigenvector of \(T_i/\Lambda_i\) with eigenvalue \(\lambda\), the fixed-width slice function \(f=v/\psi_i\) is bounded and centered. Its covariance satisfies

\[
\lambda^{2n}
=\operatorname{Cov}(f(\sigma_0),f(\sigma_{2n}))
\le W(f)^2g_W(2n).
\]

Here \(W(f)\) is the finite Walsh weight in the cited comparison. Taking \(2n\)-th roots and using (7) removes this possibly large but fixed prefactor. Hence

\[
0<\lambda\le\rho_W:=2^{-1/L}.
\]

The two transfer conventions are isospectral, so, with \(P_i=\chi_i\chi_i^{\mathsf T}\),

\[
\left\|\left(S_i/\Lambda_i\right)^n-P_i\right\|_{2\to2}
\le\rho_W^n.
\tag{16}
\]

An elementary coordinate bound turns (16) into an entrywise estimate. There are at most \(2A\) transverse bonds. Thus \(D_i\in[e^{-2\beta A},e^{2\beta A}]\) pointwise. Each one-spin factor of \(B_W^{1/2}\) has positive entries, and therefore

\[
e^{-2\beta A}B_W\le S_i\le e^{2\beta A}B_W
\]

entrywise. Since \(B_W(s,t)\in[e^{-\beta A},e^{\beta A}]\), every entry of \(S_i\) lies in \([e^{-3\beta A},e^{3\beta A}]\). The Perron equation then gives

\[
\frac{\max_s\chi_i(s)}{\min_s\chi_i(s)}\le e^{6\beta A},
\qquad
\min_s\chi_i(s)\ge e^{-6\beta A}2^{-A/2}.
\tag{17}
\]

Set

\[
c_\beta=12\beta+\log2,\qquad
\eta_i=e^{c_\beta A}\rho_W^{n_i}.
\]

Equation (16) bounds each entrywise error by \(\rho_W^{n_i}\), whereas every entry of \(P_i\) is at least \(e^{-c_\beta A}\). Therefore, whenever \(\eta_i<1\),

\[
\boxed{\quad
(1-\eta_i)P_i
\le (S_i/\Lambda_i)^{n_i}
\le(1+\eta_i)P_i
\quad\text{entrywise}.
\quad}
\tag{18}
\]

This is a proved entrywise comparison, so multiplication by the other nonnegative factors preserves both inequalities. For any nonzero nonnegative boundary vectors \(\ell,r\), define

\[
Z=\left\langle\ell,
\prod_{i=1}^m(S_i/\Lambda_i)^{n_i}r\right\rangle,
\qquad
Z_{\rm P}
=\langle\ell,\chi_1\rangle
\left(\prod_{i=1}^{m-1}\langle\chi_i,\chi_{i+1}\rangle\right)
\langle\chi_m,r\rangle.
\]

Then \(Z_{\rm P}>0\) and

\[
\boxed{\quad
\prod_{i=1}^m(1-\eta_i)
\le\frac{Z}{Z_{\rm P}}
\le\prod_{i=1}^m(1+\eta_i).
\quad}
\tag{19}
\]

No commutativity is required. For \(\eta_i\le1/2\),

\[
\left|\log Z-\log Z_{\rm P}\right|
\le2\sum_{i=1}^m\eta_i.
\tag{20}
\]

A concrete sufficient dwell condition for this error to be at most \(0<\varepsilon\le1\) is

\[
n_i\ge
\frac{L}{\log2}
\left[c_\beta A+\log\frac{2m}{\varepsilon}\right].
\tag{21}
\]

The integer lengths may be rounded upward. This scale is \(O_{\beta,K}(A^2+A\log(m/\varepsilon))\) and is uniform in the actual signed slice fields.

For the physical path in (15), take \(\ell=r=\chi_0\). If every successive pair, including the closing pair, differs by at most one bond flip, (6), (19), and (21) give

\[
0\le-\log\mathcal R
\le4\beta^2M_W(m+1)+\varepsilon.
\tag{22}
\]

More precisely, \(-\log\mathcal R\) differs by at most \(\varepsilon\) from the sum of the \(m+1\) adjacent negative log overlaps. This is an actual pressure-subtracted kink cost of order \(m\log A\), with a controlled interaction error. It applies to retraced or palindromic transverse walks and to every other sign-field sequence satisfying the stated closing condition and dwell times. Equal neighboring fields have overlap one and need no flip cost. The arbitrary-boundary form (19) also permits different Perron fields at the two ends, with their overlaps retained explicitly.

## Scope

The local affinity theorem is independent of the settling estimate. It gives polynomial overlaps for arbitrary neighboring line positions in a fixed free cylinder, including unequal plateau pressures. The entrywise argument supplies an explicit sufficient dwell time for arbitrary nonnegative boundary vectors. The separately proved [projected gluing theorem](cylinder-signed-gap-gluing.md) uses Perron boundary data directly to reduce the sufficient dwell scale to \(O(A\log A)\) for a bounded error per kink; its proof controls the complete noncommuting product through a recursive residual estimate.

All partition products here retain finite free transverse boundary and explicit plateau pressure subtraction. The result does not identify these slice laws with growing restrictions of infinite-width states, remove the dwell requirement, or bound a generic fixed-angle line tension after the transverse width tends to infinity. It proves controlled interactions between widely separated actual kinks, rather than replacing noncommuting factors by projectors without an error estimate.

The complete note passed the [independent actual-file review](cylinder-local-affinity-review.md), including unequal-pressure normalization, the exact physical bridge, the sign-field closing condition, and the arbitrary-boundary entrywise product estimate.
