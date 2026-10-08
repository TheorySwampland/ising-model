# Exact nearest-neighbor star reduction for the virial sector

Status: proved finite-lattice algebra and DLR identity; proved conditional vanishing theorem for mixed spin insertions. No stress tensor, scaling limit, scale covariance, or full conformal covariance is constructed here.

Date: 2026-10-09, Asia/Shanghai. Repository baseline: `b8490728fd7e6368fde0f9ba0a750b19ee18b92c`. Other units were read-only. Source scope is recorded in [virial-source](../input/virial-source.md).

## 1. The new statement and its role

Every globally spin-flip even, cubic-polar vector observable supported on the seven-point nearest-neighbor star

\[
\mathsf S=\{0,\pm e_1,\pm e_2,\pm e_3\}
\]

is a sum of finitely many lattice translation differences of **bilinear** observables and a single-site conditional-expectation residual. This is an exact identity at every fixed finite \(\beta>0\), including \(\beta_c\). In particular it applies both to the tetrahedral vector constructed in unit 3.3.3 and to the lattice probe in Meneses et al.

The dynamical content is stronger than a quotient by total lattice derivatives alone. That older quotient has four nonzero polar multiplets on this star. The single-site Ising conditional law removes all four, with the external-spin contact term kept explicit.

A consequence, under two clearly stated spin estimates, is the following: every bounded-coefficient family in this entire star sector has zero dimension-two insertion against every fixed product of smeared magnetization fields. The proof uses a scalar four-spin inequality and summation by parts; it needs no matching between naive smooth discretizations, no differentiation of a fused spin correlation, and no operator-spectrum assumption.

This is a finite-sector result. A hypothetical virial current could require larger or growing support, cutoff-dependent coefficients not covered by the bound, or a current construction beyond this sector. The complete target also requires existence, the prescribed normalization, non-Gaussianity, the full OS package, and global Möbius covariance.

## 2. Complete algebra on the star

Write

\[
c=\sigma_0,\qquad
d_i=\sigma_{e_i}-\sigma_{-e_i},\qquad
s_i=\sigma_{e_i}+\sigma_{-e_i},\qquad
p_i=\sigma_{e_i}\sigma_{-e_i}.
\tag{2.1}
\]

The letter \(c\) in this section is the center spin, not the field-normalization constant used below. Whenever \(i,j,k\) occur together they are distinct coordinate indices.

Define six vector families:

\[
\begin{aligned}
A_{0,i}&=c\,d_i,&
A_{1,i}&=c\,d_i(p_j+p_k),&
A_{2,i}&=c\,d_i p_jp_k,\\
A_{3,i}&=c\,d_i s_js_k,&
B_{0,i}&=d_i(s_j+s_k),&
B_{1,i}&=d_i(s_jp_k+s_kp_j).
\end{aligned}
\tag{2.2}
\]

### Proposition 2.1: six multiplets are complete

Every function of the seven spins with the stated spin-flip and polar cubic transformation rules is a unique linear combination of the six vector families (2.2). Thus the space of equivariant vector-valued functions has dimension six; equivalently the corresponding polar isotypic subspace of scalar functions has dimension eighteen.

**Proof.** Every function on a finite spin set has a unique Walsh expansion. On an axis pair the reflection-even algebra has basis \(1,p_i,s_i\), and its reflection-odd part is one-dimensional, spanned by \(d_i\). Oddness under reflection of the \(i\)-axis therefore forces a factor \(d_i\). Evenness under each transverse reflection leaves a function of \(1,p_j,s_j\), \(1,p_k,s_k\), and the center spin. Invariance under interchange of \(j,k\) selects the symmetric square.

The even part of that symmetric square has basis

\[
1,\quad p_j+p_k,\quad p_jp_k,\quad s_js_k,
\]

while the odd part has basis \(s_j+s_k\), \(s_jp_k+s_kp_j\). Since \(d_i\) is spin-flip odd, global evenness requires multiplication of the first four by \(c\), and no \(c\) for the last two. Coordinate permutations then determine the other components with the same six coefficients. Independence follows from the Walsh basis. ∎

### The ordinary derivative quotient

Let \(\tau_zF\) translate every spin in \(F\) by \(z\). A total lattice derivative means a finite sum of terms \((1-\tau_z)F\). In the algebra of finite spin observables, the quotient by these terms has one basis vector for each translation orbit of finite spin subsets: a Walsh polynomial is a derivative precisely when its coefficient sum vanishes in each orbit. This follows by choosing one representative in each orbit and telescoping the coefficient differences.

The first and fifth families in (2.2) are derivatives. Explicitly,

\[
A_{0,i}=(1-\tau_{-e_i})(\sigma_0\sigma_{e_i}),
\tag{2.3}
\]

and, for \(i\ne j\),

\[
\begin{split}
d_i s_j={}&(1-\tau_{-e_i-e_j})(\sigma_{e_i}\sigma_{e_j})\\
&+(1-\tau_{-e_i+e_j})(\sigma_{e_i}\sigma_{-e_j}).
\end{split}
\tag{2.4}
\]

Equation (2.4) also shows that these are total derivatives, not necessarily derivatives only in the component direction \(i\). Splitting a diagonal translation into coordinate translations gives bilinear primitives supported at graph distance at most two from the center.

The classes of \(A_1,A_2,A_3,B_1\) are independent in the derivative quotient. One may check this directly by their Walsh supports: \(A_2\) has degree six; the quartic sets of \(A_1,A_3,B_1\) have different squared-distance multisets. The \(A_1\) sets contain a unique collinear triple; the \(A_3\) sets are the one-center tetrahedra; the \(B_1\) sets lie on the six-point octahedron and have one opposite pair. Within each of these types, the inversion-related sign choices are not integer translates. Their signed orbit sums therefore survive. Consequently the derivative subspace inside this six-multiplet space is exactly \(\operatorname{span}\{A_0,B_0\}\).

## 3. The exact conditional projection

Let \(P_0\) be conditional expectation over the center spin given all other spins in the zero-field nearest-neighbor Ising measure. Its action is pointwise in the six neighboring spins:

\[
P_0c=m_0:=\tanh\bigl(\beta(s_1+s_2+s_3)\bigr).
\tag{3.1}
\]

No infinite-volume limit is used to obtain (3.1); it holds in any volume where the center has all six neighbors, and hence in the prescribed infinite-volume Gibbs state.

Set

\[
t=\tanh(2\beta),\qquad
\alpha=\frac{\tanh(4\beta)}8+\frac{\tanh(2\beta)}4
=\frac{t(2+t^2)}{4(1+t^2)},
\]

\[
\gamma=\frac{\tanh(4\beta)}8-\frac{\tanh(2\beta)}4
=-\frac{t^3}{4(1+t^2)}.
\tag{3.2}
\]

For finite \(\beta>0\), \(0<t<1\) and \(\gamma\ne0\).

### Proposition 3.1: conditional action matrix

The two neighbor-only families satisfy \(P_0B_r=B_r\). The other four satisfy

\[
\begin{pmatrix}
P_0A_{0,i}&P_0A_{1,i}&P_0A_{2,i}&P_0A_{3,i}
\end{pmatrix}
=
\begin{pmatrix} B_{0,i}&B_{1,i}\end{pmatrix}
\begin{pmatrix}
\alpha&\alpha+\gamma&\gamma&2(\alpha+\gamma)\\
\gamma&\alpha+\gamma&\alpha&2(\alpha+\gamma)
\end{pmatrix}.
\tag{3.3}
\]

**Proof.** If \(d_i=0\), every relevant expression vanishes. Otherwise the \(i\)-pair is opposite, so \(s_i=0\). The remaining conditional magnetization is \(\tanh\beta(s_j+s_k)\), where each \(s\) is \(0\) or \(\pm2\). Checking whether one or both transverse pairs are aligned gives the exact identity

\[
d_i\tanh\beta(s_j+s_k)=\alpha B_{0,i}+\gamma B_{1,i}.
\tag{3.4}
\]

The two scalar equations determining its coefficients are \(\alpha-\gamma=\tanh(2\beta)/2\) and \(\alpha+\gamma=\tanh(4\beta)/4\).

Multiplication by \(p_j+p_k\) maps each of \(B_0,B_1\) to \(B_0+B_1\); multiplication by \(p_jp_k\) exchanges them; multiplication by \(s_js_k\) maps each to \(2(B_0+B_1)\). These use only \(s_jp_j=s_j\) and \(s_j^2=2(1+p_j)\). This proves every column of (3.3). ∎

Define the four contact residuals

\[
E_{\ell,i}=A_{\ell,i}-P_0A_{\ell,i}
=(\sigma_0-m_0)g_{\ell,i},\qquad \ell=0,1,2,3,
\tag{3.5}
\]

where \(g_{\ell,i}=A_{\ell,i}/\sigma_0\) depends only on the neighbors. For every integrable observable \(F\) independent of \(\sigma_0\),

\[
\langle E_{\ell,i}F\rangle=0.
\tag{3.6}
\]

### Theorem 3.2: exact derivative plus contact decomposition

The six-multiplet star space is the direct sum of its two-multiplet derivative part and the four-multiplet kernel of \(P_0\). In explicit form,

\[
\begin{aligned}
A_{1,i}&=-\frac2{t^2}A_{0,i}+\frac1t B_{0,i}
+E_{1,i}+\frac2{t^2}E_{0,i},\\
A_{2,i}&=-\left(1+\frac2{t^2}\right)A_{0,i}+\frac1t B_{0,i}
+E_{2,i}+\left(1+\frac2{t^2}\right)E_{0,i},\\
A_{3,i}&=-\frac4{t^2}A_{0,i}+\frac2t B_{0,i}
+E_{3,i}+\frac4{t^2}E_{0,i},\\
B_{1,i}&=-\frac{4(1+t^2)}{t^3}A_{0,i}
+\frac{2+t^2}{t^2}B_{0,i}
+\frac{4(1+t^2)}{t^3}E_{0,i}.
\end{aligned}
\tag{3.7}
\]

**Proof.** The first column of (3.3), together with (3.5), solves for \(B_1\) because \(\gamma\ne0\). Substituting it into the remaining three columns gives (3.7). The four residuals are independent because their center-spin Walsh terms are the four independent \(A_\ell\). The restriction of \(P_0\) to \(\operatorname{span}\{A_0,B_0\}\) is injective, since its determinant in the neighbor-only basis \((B_0,B_1)\) is \(-\gamma\). The asserted sum is therefore direct. ∎

### Contact is not an ordinary algebra ideal

The kernel of conditional expectation is a linear space with the restriction in (3.6). Multiplication by a factor containing \(\sigma_0\) creates an explicit contact. It is incorrect to quotient by an ordinary ideal generated by \(\sigma_0-m_0\): at finite \(\beta\),

\[
(\sigma_0-m_0)\frac{\sigma_0+m_0}{1-m_0^2}=1,
\tag{3.8}
\]

so that ideal would be the entire local algebra. Equations (3.5)–(3.6), rather than such an ideal, specify the admissible operation.

## 4. Identification of the existing probes

The tetrahedral vector of the pinned unit 3.3.3 note is exactly

\[
T_i=\sum_{\varepsilon\in\{\pm1\}^3}\varepsilon_i
\sigma_0\sigma_{\varepsilon_1e_1}
\sigma_{\varepsilon_2e_2}\sigma_{\varepsilon_3e_3}
=A_{3,i}.
\tag{4.1}
\]

The vector in Meneses et al., Eq. (2.1), with their unnormalized centered difference, obeys the hard-spin identity

\[
O_i^{\mathrm{lat}}
=\sigma_0d_i\sum_{\nu=1}^3d_\nu^2
=8A_{0,i}-2A_{1,i}.
\tag{4.2}
\]

This follows from \(d_i^3=4d_i\) and \(d_\nu^2=2(1-p_\nu)\). It agrees with their Appendix B, Eqs. (B.3)–(B.4).

The new comparison is the exact contact identity

\[
T_i-2A_{1,i}=E_{3,i}-2E_{1,i},
\qquad
T_i+O_i^{\mathrm{lat}}=8A_{0,i}+E_{3,i}-2E_{1,i}.
\tag{4.3}
\]

Thus the two probes differ, up to sign, by a derivative and a controlled single-site contact. Their failure to be total lattice derivatives remains correct: the DLR residual is indispensable. Also, (2.4) involves transverse derivatives. Integrating one component around one periodic direction does not erase every derivative term, consistent with the spin-two-divergence contamination discussed in Meneses et al.

### An exact consequence for the measured one-point function

For the Meneses probe, (3.7) gives the particularly simple identity

\[
O_i^{\mathrm{lat}}
=\left(8+\frac4{t^2}\right)A_{0,i}
-\frac2t B_{0,i}-2E_{1,i}-\frac4{t^2}E_{0,i}.
\tag{4.4}
\]

Suppose the lattice is periodic in direction \(i\), and the sites being averaged are bulk spins with all six nearest neighbors. Let a bar denote the normalized sum over this periodic direction. Define the diagonal-bond difference

\[
L_{ij}(x)=\sigma_{x+e_i}\sigma_{x+e_j}
-\sigma_x\sigma_{x+e_i+e_j},\qquad j\ne i.
\tag{4.5}
\]

Periodicity and (2.4) give the exact operator identity

\[
\overline{B_{0,i}}=\sum_{j\ne i}(1-\tau_{-e_j})\overline{L_{ij}},
\qquad \overline{A_{0,i}}=0.
\tag{4.6}
\]

Taking an expectation removes the DLR residuals, even with inhomogeneous boundary conditions elsewhere. Thus

\[
\boxed{\quad
\langle\overline{O_i^{\mathrm{lat}}}\rangle
=-\frac2{\tanh(2\beta)}
\sum_{j\ne i}(1-\tau_{-e_j})\langle\overline{L_{ij}}\rangle.
\quad}
\tag{4.7}
\]

This is a statement about the actual finite nearest-neighbor model, not an assumed scaling law. Its derivation does not require the bubble or moment hypotheses of the next section. It identifies the measured one-point function with transverse differences of bilinear correlations.

There is also a precise conditional implication for operator matching. Assume a continuum matching scheme has controlled local limits or expansions for the bilinear primitives, commutes finite translation differences with passage to the limit, and treats the exact DLR residuals as contact terms. Then the coefficient of this probe in the quotient by derivatives and contact terms is zero. In such a scheme, nonzero overlap with an independent virial class cannot follow merely from Appendix B's non-total-derivative property. This does not assert a complete matching theorem, unconditionally revise a numerical spectrum bound, or classify every possible vector current; it identifies an exact relation that a consistent matching must preserve.

The continuum distinction is already recognized in Meneses et al., Eq. (1.5) and the closing paragraph of Appendix A.1 before A.1.1. The new input here is the exact hard-spin DLR identity for their chosen lattice observable; it does not rely on replacing that observable by its naive smooth-field expression.

## 5. Dimension-two insertion theorem

Return to the exact critical free-boundary infinite-volume measure in the problem. Let

\[
\Phi_a(f)=c_\Phi a^{3-\Delta}\sum_x\sigma_x f(ax),
\qquad c_\Phi>0,\quad 0<\Delta<1.
\tag{5.1}
\]

The following are hypotheses, not conclusions of this note:

**Spin decay.** For some \(q>1\),

\[
0\le G(x):=\langle\sigma_0\sigma_x\rangle
\le C(1+|x|)^{-q}.
\tag{5.2}
\]

**Moment control.** For every fixed finite list of real smooth compactly supported test functions and every fixed moment order, the corresponding moments of (5.1) are bounded uniformly as \(a\downarrow0\). Uniform even moments suffice. The theorem remains valid with Schwartz test functions when these moment bounds hold; the estimates below use their rapid decay.

Let \(V^{(a)}_i\) be an arbitrary linear combination of the six families (2.2), with coefficients uniformly bounded in \(a\). For \(h\in C_c^\infty\), define the dimension-two insertion

\[
\mathcal V_a(h)=a\sum_xh(ax)V^{(a)}_i(x).
\tag{5.3}
\]

### Theorem 5.1

Under (5.2) and moment control, for every fixed \(n\ge0\) and tests \(f_1,\ldots,f_n\),

\[
\left|\left\langle\mathcal V_a(h)\prod_{r=1}^n\Phi_a(f_r)\right\rangle\right|
\le C\bigl(R_q(a)+a^{1-\Delta}\bigr)\longrightarrow0,
\tag{5.4}
\]

where

\[
R_q(a)=
\begin{cases}
a^{q-1},&1<q<3/2,\\
\sqrt{a\log(1/a)},&q=3/2,\\
\sqrt a,&q>3/2.
\end{cases}
\tag{5.5}
\]

The constant is uniform over bounded coefficient families. It can depend on the fixed \(\beta_c\), the coefficient bound, and the test functions.

### Proof: the bilinear derivative term

By (3.7), the derivative part is a finite sum \(D_i=\sum_\rho k_\rho(1-\tau_{z_\rho})Q_\rho\), with bilinear \(Q_\rho\) and fixed translations. Summation by parts gives

\[
a\sum_xh(ax)(1-\tau_z)Q(x)
=a\sum_x\bigl(h(ax)-h(a(x-z))\bigr)Q(x).
\tag{5.6}
\]

The weight has an additional factor \(a\). Its total sum is zero, so \(Q\) can be centered exactly.

The ferromagnetic four-spin Lebowitz inequality and GKS positivity give

\[
0\le\operatorname{Cov}(\sigma_u\sigma_v,\sigma_r\sigma_s)
\le G(u-r)G(v-s)+G(u-s)G(v-r).
\tag{5.7}
\]

The upper bound follows by expanding the two-copy inequality quoted in DTW, Eq. (33), with the two pairs \(\{u,v\}\), \(\{r,s\}\); each odd-copy expectation vanishes at zero field. Subtracting the right side of that two-copy inequality gives twice the covariance in (5.7), minus twice its two cross-pair products. GKS supplies the lower bound. Both inequalities pass from finite free-boundary boxes to the prescribed state.

For fixed local offsets, (5.2) implies a bound \(C(1+|x-y|)^{-2q}\) for the primitive covariance. Consequently the variance of (5.6) is bounded by

\[
C_h a^4 a^{-3}\sum_{|z|\le C_h/a}(1+|z|)^{-2q}
\le C_h R_q(a)^2.
\tag{5.8}
\]

For Schwartz weights the same conclusion follows by a summable dyadic decomposition, or by bounding the convolution of the rapidly decaying weights. Cauchy–Schwarz and the assumed fixed even moments bound the mixed insertion by \(C R_q(a)\).

### Proof: the exact contact term

It suffices to handle one translated residual

\[
E_x=(\sigma_x-m_x)g_x,
\tag{5.9}
\]

with bounded \(g_x\) independent of \(\sigma_x\). Write, for every external field,

\[
\Phi_a(f_r)=F_{r,x}+\sigma_x\delta_{r,x},
\quad
\delta_{r,x}=c_\Phi a^{3-\Delta}f_r(ax),
\tag{5.10}
\]

where \(F_{r,x}\) omits the site \(x\) and is independent of \(\sigma_x\). Conditional expectation gives the exact formula

\[
\begin{split}
\left\langle E_x\prod_{r=1}^n\Phi_a(f_r)\right\rangle
={}&\sum_{\substack{S\subset\{1,\ldots,n\}\\ |S|\ \mathrm{odd}}}
\left(\prod_{r\in S}\delta_{r,x}\right)\\
&\times\left\langle g_x(1-m_x^2)
\prod_{r\notin S}F_{r,x}\right\rangle.
\end{split}
\tag{5.11}
\]

There is no unproved contact matching in this formula. The expectation on the right is uniformly bounded by Hölder and moment control; deleting a single spin from each field changes it by at most \(O(a^{3-\Delta})\). After summing with \(a h(ax)\), a term with \(|S|=k\) is

\[
O\bigl(a^{k(3-\Delta)-2}\bigr).
\tag{5.12}
\]

The leading single-contact term is \(O(a^{1-\Delta})\); every higher odd contact is smaller. For \(n=0\) the contact expectation is zero exactly. This proves (5.4). ∎

If the spin input has \(q=2\Delta_\sigma\) with \(\Delta_\sigma\in(1/2,1)\), then the required strict condition \(q>1\) is met. A pointwise continuum limit alone is not silently substituted for a uniform lattice bound. The later one-bump corollary below supplies this bound from a full-mesh normalized variance and MMS, or supplies the weaker bubble budget directly on an arbitrary mesh sequence. At the infrared-bound threshold \(q=1\) without that additional normalization information, (5.8) is only bounded and this proof does not exclude a dimension-two bilinear descendant.

### A weaker hypothesis stated entirely in lattice data

The power-law assumption is sufficient but stronger than the proof needs. Define the truncated bubble

\[
\mathcal B(R)=\sum_{\substack{z\in\mathbb Z^3\\ |z|\le R}}G(z)^2.
\tag{5.13}
\]

In (5.7), summing a product of two shifted copies of \(G\) and using \(2uv\le u^2+v^2\) gives, without a pointwise power law,

\[
\left\|a\sum_xh(ax)D_i(x)\right\|_2^2
\le C_h a\,\mathcal B(C_h/a).
\tag{5.14}
\]

The fixed shifts of the bilinear primitives are absorbed by enlarging \(C_h\). All means cancel in (5.6). Hence \(\mathcal B(R)=o(R)\) suffices for the derivative contribution.

For a general spin normalization \(\Psi_a(f)=b_a\sum_x\sigma_xf(ax)\), the contact proof gives

\[
\left|\left\langle a\sum_xh(ax)E_x
\prod_{r=1}^n\Psi_a(f_r)\right\rangle\right|
\le C_{n,h,f}\,\frac{|b_a|}{a^2},
\tag{5.15}
\]

provided \(|b_a|\le1\) and the fixed moments are uniformly bounded. More precisely the finite sum has terms \(a^{-2}|b_a|^k\) with odd \(k\ge1\). The intrinsic sufficient package is thus

\[
\boxed{\quad \mathcal B(R)=o(R),\qquad b_a=o(a^2),
\qquad\text{uniform fixed spin moments}.\quad}
\tag{5.16}
\]

It yields the same vanishing mixed-insertion conclusion for the entire bounded-coefficient star sector. The rates in Theorem 5.1 specialize this package to the original pure-power normalization. This was the first intrinsic gap formulation. The subsequent argument below reduces its bubble and fixed-moment inputs to a single normalized variance bound, so they should no longer be listed as independent missing hypotheses in that setting.

### One-bump corollary: no separate bubble or higher-moment assumption

Let \(\mathcal A\) be any set of meshes tending to zero, and let \(b_a\ne0\) be real. Suppose one fixed nonnegative smooth compactly supported bump \(f_0\), bounded below by a positive constant on a cube, satisfies

\[
\sup_{a\in\mathcal A}
\left\langle\left(b_a\sum_x\sigma_x f_0(ax)\right)^2\right\rangle<\infty,
\qquad
\frac{a^{5/2}}{|b_a|}\longrightarrow0,\quad
\frac{|b_a|}{a^2}\longrightarrow0.
\tag{5.17}
\]

Then every bounded-coefficient family \(V^a\) in the six-dimensional star space satisfies, for every fixed compact vector test \(h\) and every fixed finite family of Schwartz spin tests,

\[
\left|\left\langle
a\sum_{x,i}h_i(ax)V_i^a(x)\prod_r\Psi_a(f_r)
\right\rangle\right|
\le C\left[
\frac{a^{5/4}}{\sqrt{|b_a|}}+\frac{|b_a|}{a^2}
\right]\longrightarrow0.
\tag{5.18}
\]

For completeness, the two additional inputs are proved separately with no circular dependency. [Moment transfer](moment-transfer.md) uses lattice translates of \(f_0\), positivity and the Ising pairing inequality to bound all fixed Schwartz spin moments. [The normalization-to-bubble bridge](bubble-from-spin-normalization.md) uses the positive pair count
\(\chi(C/a)\le C a^3/b_a^2\), together with the real-space IR split
\(\mathcal B(R)\le C\sqrt{\chi(R)}\). Combining these with (5.14)–(5.15) proves (5.18). Fixed changes of support radius are justified on the same mesh, so no control between a sparse sequence's meshes is assumed.

For the target \(b_a=c_\Phi a^{3-\Delta_\sigma}\), \(1/2<\Delta_\sigma<1\), this gives the same-sequence rate
\[
O\!\left(a^{(2\Delta_\sigma-1)/4}+a^{1-\Delta_\sigma}\right).
\tag{5.19}
\]
If the variance bound holds for every sufficiently small mesh, MMS further yields the actual-lattice bound \(G(x)\le C(1+|x|)^{-2\Delta_\sigma}\), and hence the stronger rates of Theorem 5.1 with \(q=2\Delta_\sigma\). These conclusions remain conditional on (5.17)'s variance bound; that bound, the existence of the target exponent, and the actual virial representation are not established here.

## 6. What follows, and what does not

Theorem 5.1 excludes a nonzero dimension-two insertion with nonzero mixed spin matrix elements obtained from a bounded-coefficient family on the nearest-neighbor star, under its stated spin hypotheses. It controls overlapping external smearing and not merely insertions whose supports are separated.

It does **not** assert that the raw random distribution (5.3) tends to zero in probability or in \(L^2\). Two contact residuals have exactly zero covariance when their centers are farther apart than one lattice edge, but their short-distance fluctuations can remain large under dimension-two normalization. The mixed-spin result uses the small contact coefficient in (5.10), not a fictitious positive random-field norm after contact subtraction.

Nor does the result classify all virial operators. The first local supports not covered by this theorem occur beyond the graph-radius-one star; graph radius two is a concrete next finite sector to inspect. No claim is made that a nonzero class exists there. Uniform control for growing support and mixing coefficients is a separate problem, as is identifying the actual conformal-breaking insertion with an admissible family.

For the original Ward route, the next useful estimate is therefore more specific than a universal discretization-matching axiom: construct the actual lattice vector remainder and either reduce it into the controlled star sector with a vanishing error, or quantify the first larger-support quotient that it occupies. A proved Euclidean-invariant spin field alone supplies neither this representation nor the required trace/Weyl response. The present theorem deliberately avoids assuming either.

## 7. Continuation record

The independent root review is recorded in [the finite check](../check/star_quotient_review.py) and [its result](../check/star_quotient_review.json). It verifies polar multiplicity six, basis rank six, 110592 covariance identities under the cubic group, the conditional matrix at three exact rational values of \(t\), and the conditional contact identity. These finite checks support the explicit arithmetic; the symbolic proof above establishes the identities for every \(\beta>0\). The one-direction identity (4.6) follows directly by summing the two terms in (2.4); no asymptotic fit is involved. The contact estimate (5.11), the rates (5.5), and the intrinsic bubble formulation (5.16) were derived jointly after the finite-star identity was found; the distinction between a contact kernel and an ordinary algebra ideal is essential.

The earlier unit 3.3.3 tetrahedral non-derivative theorem remains correct. The new result adds the actual single-site Gibbs equation, which was not included in that algebraic quotient. The current conclusion should be recorded as a conditional finite-sector virial exclusion, not as a proof of scale implying conformal invariance for the target lattice model.

The one-bump strengthening (5.17)–(5.19) was added after root identified a missing link between normalized spin variance and the bubble budget. The virial_source and conformal_bridge branches independently checked the full-mesh and arbitrary-subsequence implications; deformation independently proved the Schwartz moment transfer. Root checked all three arguments and integrated the corollary. [The independent interface audit](../msg/bubble-interface-audit.md) records the distinct proofs and source checks.
