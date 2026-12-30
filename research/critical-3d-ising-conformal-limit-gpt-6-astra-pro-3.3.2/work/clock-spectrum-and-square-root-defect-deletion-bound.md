# A positive clock spectrum and a square-root fourth-defect deletion bound

Unit Ising 3.3.2. Formation author: inverse_loss_frontier, with
polarized_loss_route's independent formation check of the variance
integral, bounded source comparison, and finite two-spin constant test.
Both roles are formation, not independent review. 2026-10-12 UTC.
This complete manuscript has passed whole independent review with zero required corrections.
The [full review, actual author acceptance and verified reception](review-clock-spectrum-and-square-root-defect-deletion-bound.md) preserve the completed local closure.

The quantitative comparison below improves the variance-scale
fourth-defect difference bound when the full fourth defect is small.
It holds for actual ordered ferromagnetic Ising models and complete
induced holes. A positive spectrum for the normalized Laplace gap
also gives an explicit finite-field refinement of CP. The final
specialization retains the original susceptibility row and states
precisely what the new pointwise comparison does and does not control.

## 1. Actual ordered models and the retained clock input

On a fixed finite vertex set, consider zero-field free Ising models
with finite couplings and nonnegative sources satisfying
\[
0\le J^{(0)}_e\le J^{(1)}_e,\qquad
0\le f^{(0)}_x\le f^{(1)}_x.
\]
Missing edges have coupling zero. Define, with each model's own
normalized zero-field expectation,
\[
\begin{split}
X_j&=\sum_xf^{(j)}_x\sigma_x,&
L_j(t)&=E_j e^{tX_j},\\
V_j&=E_jX_j^2,&
K_j&=3V_j^2-E_jX_j^4=-\kappa_{4,j}(X_j),\\
\Delta&=V_1-V_0,&
\delta K&=K_1-K_0.
\end{split}
\tag{CK1}
\]
The notation \(\delta K\) is a finite difference, not a standardized
critical Binder quantity. Both differences are nonnegative by the
retained actual ferromagnetic comparisons.

For \(v\ge0\), use the same normalized two-replica clock transform as CP:
\[
\Phi_j(v)
=L_j(e^{-i\pi/4}v)L_j(e^{i\pi/4}v)
=|L_j(e^{i\pi/4}v)|^2.
\tag{CK2}
\]
The normalized integer-character comparison and nonnegative source
coefficients give
\[
1\le\Phi_0(v)\le\Phi_1(v),\qquad
\Phi_1(v)-\Phi_0(v)\ge\frac{\delta K}{12}v^4.
\tag{CK3}
\]
For clarity, the last statement uses coefficient order, not merely
pointwise order of the transforms. The exponential clock series has
nonnegative physical-label coefficients, and each increases under
the actual coupling/source order. The global four-state rotation
eliminates powers not divisible by four. Its fourth coefficient is
\(K_j/12\). Every higher surviving coefficient difference is
nonnegative as well. Repeated physical labels are included before
the charges are combined. No coefficient sign for a higher Ursell
function or for \(\log\Phi_j\) is inferred.

For a strictly positive finite real source, CP's proved finite
Lee--Yang/Hadamard input gives
\[
L_j(t)=\prod_\ell(1+a_{j,\ell}t^2),\qquad
V_j=2\sum_\ell a_{j,\ell},\qquad
K_j=12\sum_\ell a_{j,\ell}^2,\qquad a_{j,\ell}>0.
\tag{CK4}
\]
Multiplicity is retained and \(\sum_\ell a_{j,\ell}<\infty\).
There is no quadratic exponential factor. Consequently
\[
\Phi_j(v)=\prod_\ell(1+a_{j,\ell}^2v^4),\qquad
0\le\log\Phi_j(v)
\le\min\left\{\frac{K_jv^4}{12},\sqrt2\,\|f^{(j)}\|_1v\right\}.
\tag{CK5}
\]
The first upper bound uses \(\log(1+x)\le x\); the second uses the
actual bounded spin variable in CK2.

Zero source coefficients follow by adding the same positive constant
to both finite profiles and passing it to zero. The finite
transforms and moments converge, and the bounds in CK5 have common
finite constants. The all-zero profile has \(V=K=0,\Phi=1\).
No motion of individual Lee--Yang zeros under coupling order is used.

## 2. The variance is a positive clock integral

For every \(a>0\), integration by parts after \(u=v^2\) gives
\[
\begin{split}
\int_0^\infty\frac{\log(1+a^2v^4)}{v^3}\,dv
&=\frac12\int_0^\infty\frac{\log(1+a^2u^2)}{u^2}\,du\\
&=\int_0^\infty\frac{a^2}{1+a^2u^2}\,du
=\frac{\pi a}{2}.
\end{split}
\]
The boundary terms vanish at both zero and infinity. Positive Tonelli
and CK4 therefore prove
\[
\boxed{\qquad
V_j=\frac4\pi\int_0^\infty
             \frac{\log\Phi_j(v)}{v^3}\,dv.
\qquad}
\tag{CK6}
\]
CK5 supplies an integrable majorant of the form
\(\min\{A v,Bv^{-2}\}\), which also pays the zero-source passage.

Subtracting the two finite integrals is legitimate. Define the
nonnegative finite measure on \(v>0\)
\[
d\omega_{10}(v)
=\frac4\pi\log\!\left(\frac{\Phi_1(v)}{\Phi_0(v)}\right)
             \frac{dv}{v^3},\qquad
\omega_{10}((0,\infty))=\Delta.
\tag{CK7}
\]
Both normalizers in CK2 remain present. This is a spectral measure
for the comparison of the actual transforms. It is not a random
current law, and it is not a signed difference of zero-counting
measures.

## 3. Exact interpolation of the full normalized Laplace gap

Put \(B_j(t)=t^2V_j/2-\log L_j(t)\). CP's complete positive integral
identity is
\[
B_j(t)=\frac1\pi\int_0^\infty
 \frac{r^2}{1+r^2}\log\Phi_j(|t|/\sqrt r)\,dr.
\]
Subtracting and setting \(v=|t|/\sqrt r\), for \(t\ne0\), gives
\[
\begin{split}
\frac{2(B_1(t)-B_0(t))}{t^2}
 &=\int_0^\infty\frac{t^4}{v^4+t^4}\,d\omega_{10}(v),\\
\boxed{\quad
\frac{2\log(L_1(t)/L_0(t))}{t^2}
 &=\int_0^\infty\frac{v^4}{v^4+t^4}\,d\omega_{10}(v).
\quad}
\end{split}
\tag{CK8}
\]
The second equality uses the exact mass in CK7, not an estimate on
the full denominator. At \(t=0\), the second quotient has continuous
extension \(\Delta\). In particular it lies between zero and
\(\Delta\), recovering the scalar comparison with its actual
normalization.

There is also a precise regularity statement. For \(x>0\), set
\[
P_{10}(x)
=\frac{2\log(L_1(x^{1/4})/L_0(x^{1/4}))}{\sqrt x}.
\]
Then for every integer \(n\ge0\),
\[
(-1)^nP_{10}^{(n)}(x)
=n!\int_0^\infty\frac{v^4}{(v^4+x)^{n+1}}\,d\omega_{10}(v)
\ge0.
\tag{CK9}
\]
On a compact subinterval of \(x>0\), the differentiated kernels
are uniformly bounded by a constant times the finite measure.
Thus \(P_{10}\) is completely monotone in this fourth-power field
variable. Derivatives at \(x=0\) are not asserted finite; this
statement does not produce general high-order cumulant signs.
If \(\Delta=0\), CK7--CK8 give equality of the two transforms.

## 4. A dimension-free square-root defect comparison

For positive real numbers \(A\ge B\),
\(\log(A/B)\ge(A-B)/A\). CK3 and CK5 yield, when \(K_1>0\),
\[
\log\frac{\Phi_1(v)}{\Phi_0(v)}
\ge\frac{\delta K}{12}\,v^4
                  \exp\!\left(-\frac{K_1v^4}{12}\right).
\tag{CK10}
\]
Integrating with CK7 and using
\[
\int_0^\infty v e^{-kv^4}\,dv
=\frac{\sqrt\pi}{4\sqrt k}\qquad(k>0)
\]
proves
\[
\boxed{\qquad
0\le\delta K\le\sqrt{12\pi}\,\sqrt{K_1}\,\Delta.
\qquad}
\tag{CK11}
\]
If \(K_1=0\), ordered fourth comparison implies \(K_0=0\), so
the displayed conclusion is zero and needs no division.

The finite difference can be sharpened by following an actual
ordered parameter path. Interpolate both \(J\) and \(f\) linearly
between their endpoints. Finite normalized moments are
differentiable along this path; \(V,K\) are nondecreasing.
Apply CK11 to a path segment of length \(h>0\), divide by \(h\),
and send \(h\) to zero. Wherever \(K>0\),
\[
K'\le\sqrt{12\pi}\sqrt K\,V',\qquad
(\sqrt K)'\le\sqrt{3\pi}\,V'.
\]
If the upper source is nonzero, comparison with independent spins
gives \(K\ge2\sum_x f_x^4>0\) on every interior path point with a
nonzero profile. Start the integration at a positive interior
parameter and pass it to zero if necessary. If both profiles
vanish identically, the conclusion is immediate. Hence
\[
\boxed{\qquad
0\le\sqrt{K_1}-\sqrt{K_0}
\le\sqrt{3\pi}\,(V_1-V_0).
\qquad}
\tag{CK12}
\]
This is a comparison along genuine finite ferromagnetic/source
models. It is not obtained by interpolating arbitrary moment
tuples or arbitrary zero products.

Equivalently, the lower model retains the pointwise defect
\[
K_0\ge
 \left(\sqrt{K_1}-\sqrt{3\pi}\,\Delta\right)_+^2,
\qquad
\delta K\le
 K_1-\left(\sqrt{K_1}-\sqrt{3\pi}\,\Delta\right)_+^2.
\tag{CK13}
\]
When \(K_1\ll V_1^2\), the scale \(\sqrt{K_1}\Delta\) in CK11
improves the older \(V_1\Delta\) comparison. No optimality of
\(\sqrt{3\pi}\) for actual Ising models is asserted.

## 5. A finite-field quantitative refinement

Define for \(A\ge0\)
\[
\mathsf H(A)
=\frac2\pi\int_0^\infty\frac{e^{-A/r^2}}{1+r^2}\,dr
=e^A\operatorname{erfc}(\sqrt A),\qquad \mathsf H(0)=1.
\tag{CK14}
\]
To check the second identity, set \(z=1/r\), represent
\((1+z^2)^{-1}=\int_0^\infty e^{-u(1+z^2)}du\), and use
positive Tonelli. The integral becomes
\[
\frac{\sqrt\pi}{2}e^A
\int_A^\infty e^{-s}s^{-1/2}\,ds
=\frac\pi2 e^A\operatorname{erfc}(\sqrt A)
\]
before multiplication by \(2/\pi\). These formulas include
\(A=0\) by direct evaluation or dominated convergence.

Insert CK10 into the difference of CP's positive integrals.
For every real \(t\), with \(A=K_1t^4/12\),
\[
\boxed{\quad
B_1(t)-B_0(t)
\ge\frac{\delta K\,t^4}{24}\,
                    \mathsf H(K_1t^4/12)\ge0.
\quad}
\tag{CK15}
\]
Consequently the actual full ratio satisfies
\[
\left(\frac{L_0(t)}{L_1(t)}\right)^2
\ge
\exp\!\left[
 -t^2\Delta+
 \frac{\delta K\,t^4}{12}\mathsf H(K_1t^4/12)
\right].
\tag{CK16}
\]
This refines CP's lower bound. It is still a lower bound on the
squared ratio, not an upper bound.

For \(A>0\), the change of variable \(z=\sqrt A/r\) gives
\[
0<\mathsf H(A)\le\frac1{\sqrt{\pi A}},\qquad
\sqrt A\,\mathsf H(A)\longrightarrow\frac1{\sqrt\pi}.
\]
CK11 therefore also verifies that the exponent in CK16 is
nonpositive. The same constant in CK11 can be recovered from
CK15 at large \(t\), but no infinite-field evaluation was needed
to prove CK11 or CK12.

## 6. Source-only comparison and actual constant limits

For comparison, varying only the source on a fixed graph admits
a smaller known-interface constant. Let \(F_i=E(\sigma_iX_f)\)
and \(q_i=-\kappa_4(\sigma_i,X_f,X_f,X_f)\).
The retained fourth-cumulant matrix comparison, used explicitly
in SX, gives
\[
0\le q_i\le\sqrt{2K}\,F_i.
\]
Along an increasing nonnegative source path,
\(V'=2\sum_i f_i'F_i\) and \(K'=4\sum_i f_i'q_i\).
Thus the same integration argument yields
\[
\sqrt{K(f_1)}-\sqrt{K(f_0)}
\le\sqrt2\,\bigl(V(f_1)-V(f_0)\bigr).
\tag{CK17}
\]
A single independent spin, for which \(V=f^2\) and \(K=2f^4\),
attains the constant \(\sqrt2\). This is a deduction from the
already retained SX interface, not a new fourth-matrix theorem.

That source-only constant cannot be used for arbitrary coupling
changes. Take two actual zero-field Ising spins with equal
source coefficients one and their only edge \(J\ge0\).
Writing \(g=\tanh J\), their exact moments give
\[
V(g)=2+2g,\qquad
K(g)=4+16g+12g^2,\qquad
\lim_{g\downarrow0}
\frac{\sqrt{K(g)}-\sqrt{K(0)}}{V(g)-V(0)}=2.
\tag{CK18}
\]
Therefore a universal Ising constant in CK12 must be at least
two. The currently proved general constant here is
\(\sqrt{3\pi}\). This finite two-spin calculation establishes a
necessary constant range only; it is not a counterexample to
CK12, an optimality proof, or a statement about a critical
infinite-volume law.

## 7. Fixed summable-source free limits and arbitrary holes

The preceding comparisons pass to any countable locally finite
free graph with fixed finite nonnegative couplings and fixed
nonnegative summable sources in the stated order.

Take a common increasing finite exhaustion and restrict both
models and profiles. Every fixed spin moment converges in its
free state; deterministic source tails pass \(V,K\) and the
complex normalized transforms at each fixed argument. If
\(W=\|f^{(1)}\|_1\), then throughout the exhaustion
\(K_j\le2W^4\) and CK5 is dominated by the same
\(\min\{Av^4,Bv\}\). Hence CK6--CK8 pass by dominated convergence
with the integrable weight \(v^{-3}\). The log ratios are
well-defined since \(\Phi_j\ge1\). The bounds
CK11--CK13 and CK15--CK17 also pass through the convergent
bounded-source moments and real transforms. No infinite
Lee--Yang zero product or differentiated infinite coupling
path is required.

For CK9, first obtain the exact limiting finite-measure
representation CK8. On compact \(x>0\) intervals, differentiation
is then justified directly by its finite measure, as in the
finite case.

A deterministic induced hole \(C\), finite or infinite, is
included by putting both models on the same graph: in model
zero cut every edge incident to \(C\) and set its source to zero.
The retained vertices have exactly the original induced free
couplings. The deleted spins are isolated and have zero source,
so their normalized transform is one. The lower model's
\(L,V,K\) are exactly those of the genuine free complement.
A common exhaustion treats an arbitrary fixed infinite hole
by its induced complements.

Thus every displayed comparison applies to the full deletion
loss
\(\Delta_C(f)=V_H(f)-V_{H\setminus C}(f|_{H\setminus C})\)
and its actual fourth-defect difference. Empty holes, full
holes, zero couplings and repeated physical source labels
require no change of normalization.

## 8. The literal original Gaussian loss and susceptibility row

Fix the original admissible real \(R\ge1,s>0\), with
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
C_R=E_cX_{w_R}^2,\quad \lambda_R=C_R/W_R,\quad
\beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c).
\]
Use every subcritical quantity below at this same \(\beta\).
For each genuine original source-plus-vacuum component \(C\), put
\[
\begin{split}
r_C&=\Delta_{\beta,C}(w_R)/C_R,\\
\epsilon&=K_{\beta,R}/(2C_R^2),\qquad
\epsilon_C=K_{\beta,\mathbb Z^3\setminus C}(w_R|_{\mathbb Z^3\setminus C})
                     /(2C_R^2),\\
k_C&=\epsilon-\epsilon_C,\qquad
c_{\rm sq}=\sqrt{3\pi/2}.
\end{split}
\]
Here \(k_C\) is the same nonnegative normalized fourth loss in
the original DL budget. CK12--CK13 give, pointwise in the
complete induced hole,
\[
\boxed{\quad
0\le\sqrt\epsilon-\sqrt{\epsilon_C}\le c_{\rm sq}r_C,\qquad
0\le k_C\le
 \epsilon-\left(\sqrt\epsilon-c_{\rm sq}r_C\right)_+^2
\le\sqrt{6\pi}\sqrt\epsilon\,r_C.
\quad}
\tag{CK19}
\]
For example, on the actual event
\(r_C\le a\sqrt\epsilon/c_{\rm sq}\) with \(0\le a\le1\),
the complement retains
\(\epsilon_C\ge(1-a)^2\epsilon\).
This is a quantitative preservation statement for the same
subcritical raw fourth defect, not a comparison of two
separately standardized Binder ratios.

At normalized Gaussian amplitude \(u\), CK16 becomes
\[
\boxed{\quad
\mathcal R_{u w_R/\sqrt{C_R}}(C)^2
\ge
\exp\!\left[
 -u^2r_C+\frac{k_Cu^4}{6}
                       \mathsf H(\epsilon u^4/6)
\right].
\quad}
\tag{CK20}
\]
The exact full numerator and denominator are those of EFNR/CP.

The original finite row measure remains
\[
\nu(A)=\lambda_R^{-1}\sum_yG_\beta(0,y)
 E_\beta^{\varnothing,\{0\}\triangle\{y\}}
             \mathbf1_A(y,C_0^{12}),\qquad
\nu(1)=D_\chi=\chi_\beta/\lambda_R.
\]
The component is its complete positive union component,
including all positive even counts and the physical root
when \(y=0\). At this fixed subcritical parameter it is finite
almost surely. No endpoint density, source law, or row mass
is altered. The deterministic pointwise CK19 may be integrated
over any event in this actual measure. In particular,
\[
\nu\!\left(k_C\mathbf1_A\right)
\le\sqrt{6\pi}\sqrt\epsilon\,
      \nu\!\left(r_C\mathbf1_A\right).
\tag{CK21}
\]
All these integrals are finite since the same fixed row has
finite mass and \(0\le r_C\le1,\ 0\le k_C\le\epsilon\).

Using the already established complete EFNR/CP row identity,
CK20 also gives the actual finite-amplitude lower certificate
\[
\nu\!\left(
 \exp[-u^2r_C+(k_Cu^4/6)\mathsf H(\epsilon u^4/6)]
\right)
\le S_{\rm loc}(u).
\tag{CK22}
\]
This is stronger than the bare Gaussian lower kernel, but a
small upper estimate on the response still needs separate
proof. In particular, CK19 is an upper bound on \(k_C\);
putting that upper bound into the positive \(k_C\) term in
CK20 would not preserve a lower-bound deduction.

The published original sixth budget DL28--DL29 uses
\[
\mathcal S_6(R,s)=\frac1{\lambda_R C_R^2}\sum_y
 \kappa_{6,\beta}(\sigma_0,\sigma_y,X_{w_R},X_{w_R},X_{w_R},X_{w_R})
 =12\nu(r_C^2)+4\nu(k_C).
\]
Its nonnegative row is absolutely summable at the same fixed
subcritical parameter, with the already proved majorant
\(16V^2G_\beta(0,y)\). CK21 therefore yields
\[
12\nu(r_C^2)\le\mathcal S_6(R,s)
\le12\nu(r_C^2)+4\sqrt{6\pi}\sqrt\epsilon\,\nu(r_C).
\tag{CK23}
\]
This retains the actual original \(D_\chi\) mass. It is an
upper comparison with the first and second loss moments;
it does not reverse those moments into inverse control.

## 9. Exact sources, bounded comparison, and remaining work

The direct analytic input is the complete CP author-v1:
[clock-positive-integral-scalar-deletion-bound.md](../input/batch124-source-index.json),
21,296 bytes / 522 LF, Git blob
d672225695cf09bb814de8f6e96ecfd10dbc0a0b,
SHA-256
348d1db2ce2f2d7b89e2bc8a03998af8d8b78c45cc0f703500d27983943c6d62.
Its separate complete independent report, actual author
acceptance and reception check have finished. The author of
this successor also formed CP; that role is disclosed and
does not provide an independent review.

CP's finite normalized clock premise is the complete retained
[Defect signed-energy-product source](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md), immutable pin
070dcdf05c3784093e896738009e50a0c6670f56,
actual blob 4b31d0e121b4678328a042b8ca4518afc62bb4b0,
11,241 bytes / 303 LF, SHA-256
2a3c6eef0db2f492692cfa6b7361482433ebbaad7b013b422488c223f8add4f5.
The original literal CR is preserved in its local snapshot.
Its entire normalized comparison and replica proof were
actually read for CP and retained here. Its comparison of
integer characters, not an unproved general Ursell theorem,
pays CK3. CP separately supplies the complete proved finite
real-source product and all its stated source boundaries.
No new primary-paper claim or fresh full reading of its
recursive ancestors is made here.

For bounded comparison, the present author newly read the
complete old ED body, all 234 LF, at
[intake/root_legacy_overlap/fourth-cumulant-deletion-difference-bound.md](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-deletion-difference-bound.md):
20,069 bytes, blob 7c643681a59e23402ec7e63d1f915867ab496899,
SHA-256
a071d4880678f850d1ecbd8c52d9b98e1a7f5db38c4fde28035518ac6acdbbe9.
Its fourth-tensor Hilbert--Schmidt estimate retains the full
covariance-operator scale. It does not give CK12's scalar
small-defect Lipschitz constant.

The complete retained published DL body is
[sources/dl-published.md](https://github.com/TheorySwampland/ising-model/blob/09c566f084176504afbe206c912168f7fc8f3d99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/sixth-cumulant-complete-deletion-loss-budget.md), pin
09c566f084176504afbe206c912168f7fc8f3d99,
27,024 bytes / 440 LF, blob
77b0a145a133f2b2e9c3c5d2c8269356c4e2b13e,
SHA-256
b4a20af2e1ee43ee497a6ab079219308ab35942d8bae5e81093649be530d20c1.
The author formed and completely read that manuscript and
its final review; this is retained reading, not a fresh
publication fetch. DL's elementary
\(0\le K-K_C\le6V\Delta_C-3\Delta_C^2\)
and its same-profile or original-row sixth budgets differ
from CK12 and the pointwise small-loss retention in CK19.

The complete retained SX author body is
[original-susceptibility-row-sixth-cumulant-bound.md](../input/batch124-source-index.json),
20,065 bytes / 339 LF, blob
637cceb5f4bd935d672106b37c62968fbc9a573b,
SHA-256
1bf26b9ee05a60236b632c5d766d5b20a1aed9ce77904e2da8902716779358e2.
Its full independent review and actual author reception are
separately retained; root reported publication at
388e0d5856a451fe6857237ffcade012a7a1a895 with only the disclosed
status additions. Here its actually read full author body is
the exact interface for CK17 and the bounded comparison.
Its mixed sixth-cumulant contraction and actual squared-loss
row bound are not a deterministic coupling Lipschitz theorem.
No new fresh whole canonical SX display is claimed.

The whole LNR and EFNR direct row definitions were actually
read and retained at their exact source snapshots used in
CP and EG. LNR is [sources/lnr-published.md](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/log-normalizer-inverse-deletion-loss.md), immutable pin
070dcdf05c3784093e896738009e50a0c6670f56, 12,659 bytes / 197 LF,
actual blob cb700ef91476b08e23c8a2c00dae50aa509c39f6, SHA-256
e2c69d9a4b54dcf585b8074c82b970531b73657bfc18b878781b12e69812a9c8.
EFNR is [sources/efnr-general-source-dedup.md](https://github.com/TheorySwampland/ising-model/blob/388e0d5856a451fe6857237ffcade012a7a1a895/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md), immutable pin
388e0d5856a451fe6857237ffcade012a7a1a895, 25,009 bytes / 333 LF,
actual blob 33db3c7b16e49cdc48149081f70bf2f6e1fd7d93, SHA-256
c8126f562d72a7341afd45f45f0af11d6b9d439f934aaf87f99af11d5ece74e9.
Their original critical \(C_R\), magnetic
\(\lambda_R\), admissible \(\beta_R(s)\), and complete
component convention are unchanged in Section 8. The
finite-moment/free-hole passage in Section 7 is proved here;
the later expectation simply uses that already constructed
actual finite row.

Polarized_loss_route independently formed the same direct
variance-integral estimate, read ED/DL/SX in full for bounded
overlap, and supplied the actual two-spin lower constant
and source-only comparison. Its feedback is author-side
formation and is not a review vote. Any broader analytic
product examples from its separate formation memo are not
actual Ising laws and are not used as proof inputs here.
The complete formation memo was then actually read by this author,
all 369 LF without a truncated span, at
[intake/polarized_loss_route/clock_defect_successor/clock-defect-increment-formation-and-constant-scope.md](../input/batch124-source-index.json),
22,925 bytes, blob ce19770c9ba0cb1ab1764a81851f492011e5a732,
SHA-256
211729b5990ab66d7acb25c9085ff0d2d9d81aa6757e3b489d35e66195d1a3f8.
This additional actual reading does not turn formation into
independent review. Its non-Ising information-class sharpness
construction is outside the actual-model conclusions adopted here.

The comparison and exact spectrum are analytic. No graph
search, simulation, or symbolic mathematical program was
used as proof. This author's writes are confined to the
authorized intake scope. No peer or frozen predecessor was
edited, and no repository-wide priority claim is made.

CK19 does not upper-bound the probability of small \(r_C\).
It says that those actual holes, if present, preserve most
of the full fourth defect at the stated scale. CK22 retains
an upper-estimation task for the actual localized response.
Neither bound supplies a scale-uniform original inverse
moment, the original joint cardinality/loss remainder, or
the required magnetic contradiction. There is no conclusion
here of a positive critical Binder floor, a fixed scaling
exponent, full-mesh uniqueness, a non-Gaussian continuum
field, or conformal covariance. The original problem remains
open.

