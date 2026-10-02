# Angular conformal Ward identity and contact removal

The [current source-transport theorem](current-source-transport.md) expresses the fourth-order equation as a centered directional occupation minus a pivotal loss, and gives a separate all-even-order pairing-mixture formula. These exact identities specify the remaining current cancellation; they do not prove it.

Written 2026-10-02. For an existing Euclidean and scale-covariant Ising field with Riesz covariance, translation invariance gives an exact differential identity for the full angular correlation hierarchy on the logarithmic cylinder. Radial time reversal conjugates its translation operator to the negative of the special-conformal operator. The remaining Ward defect is translation invariant, vector covariant, and homogeneous of degree \(1-n\Delta\).

The Ising pairing bound rules out a defect supported only on collision sets: every geometric first-order Ward identity valid at separated points extends to the whole moment distribution. This does not prove that the separated-point defect vanishes, or that its classical derivative is locally integrable. At four points, the missing identity becomes three independent shape equations for the limiting random-current connection probability. The real special-conformal orbit has a uniform Wick bound, but the available analyticity does not turn that bound into constancy.

## Setting

Assume an existing field limit of the exact critical Ising model whose full law is Euclidean invariant, including reflections, and exactly scale covariant with dimension \(\Delta\). Assume its full covariance is

\[
C(x-y)=A|x-y|^{-2\Delta},
\qquad A>0,\qquad \tfrac12<\Delta<1.
\tag{1}
\]

These are conditional hypotheses, not a construction of the limit or its power normalization. The [correlation-measure theorem](correlation-measure.md) supplies a locally integrable density for each even moment distribution, with

\[
0\le S_n(x)
\le G_n(x):=
\sum_{\pi\in\mathcal P_2(n)}
\prod_{\{i,j\}\in\pi}A|x_i-x_j|^{-2\Delta}.
\tag{2}
\]

The [higher-point analyticity theorem](higher-point-analyticity.md) supplies its real-analytic representative on

\[
\operatorname{Conf}_n(\mathbb R^3)
=\{(x_1,\ldots,x_n):x_i\ne x_j\text{ for }i\ne j\}.
\]

The almost-everywhere bound (2) consequently holds at every separated configuration. Odd moments vanish. The full distribution, rather than only its separated-point restriction, obeys translation, orthogonal, and dilation covariance. In particular,

\[
S_n(\lambda x_1,\ldots,\lambda x_n)
=\lambda^{-n\Delta}S_n(x_1,\ldots,x_n).
\tag{3}
\]

The full-covariance qualification in (1) matters. A tangent with an additional covariance atom has the contact contractions described in [the contact decomposition](contact-moment-decomposition.md); the contact-free conclusions below are not assertions about that more general setting.

## Cylinder operator

For nonzero insertion points, write \(x_i=e^{t_i}\omega_i\), with \(\omega_i\in S^2\), and define

\[
\mathcal C_n(t,\omega)
=e^{\Delta\sum_i t_i}
S_n(e^{t_1}\omega_1,\ldots,e^{t_n}\omega_n).
\tag{4}
\]

The domain retains the restriction that the insertion points are distinct. Formula (4) concerns correlation functions; it does not assume pointwise random field values. The sphere-trace construction and its relation to the complete punctured field are established separately in [the radial reversal note](kelvin-reversal-route.md).

View the spherical gradient \(\nabla_{S^2,i}\) as a tangent vector in \(\mathbb R^3\). For a scalar function in polar coordinates,

\[
\partial_{x_{i\mu}}
=e^{-t_i}
\left[\omega_{i\mu}\partial_{t_i}
+(\nabla_{S^2,i})_\mu\right].
\tag{5}
\]

Conjugating this identity by the factor in (4) gives the cylinder translation operator

\[
\mathcal P_\mu
=\sum_i e^{-t_i}
\left[\omega_{i\mu}(\partial_{t_i}-\Delta)
+(\nabla_{S^2,i})_\mu\right],
\qquad
\boxed{\mathcal P_\mu\mathcal C_n=0.}
\tag{6}
\]

Exact scaling also gives common radial-time stationarity,

\[
\mathcal C_n(t_1+s,\ldots,t_n+s;\omega)
=\mathcal C_n(t;\omega),
\qquad
\sum_i\partial_{t_i}\mathcal C_n=0.
\tag{7}
\]

Use the special-conformal convention

\[
K_\mu
=\sum_i\left[
2x_{i\mu}x_i\cdot\nabla_i
-|x_i|^2\partial_{i\mu}
+2\Delta x_{i\mu}
\right].
\tag{8}
\]

Since \(x_i\cdot\nabla_i=\partial_{t_i}\), its conjugate is

\[
\mathcal K_\mu
=\sum_i e^{t_i}
\left[\omega_{i\mu}(\partial_{t_i}+\Delta)
-(\nabla_{S^2,i})_\mu\right],
\qquad
\mathcal K_\mu\mathcal C_n
=e^{\Delta\sum_i t_i}(K_\mu S_n)(x).
\tag{9}
\]

Let \((\mathscr R F)(t,\omega)=F(-t,\omega)\). Directly from (6) and (9),

\[
\boxed{\mathscr R\mathcal P_\mu\mathscr R
=-\mathcal K_\mu.}
\tag{10}
\]

The Kelvin-transformed moment has cylinder function \(\mathscr R\mathcal C_n\): inversion sends \(e^t\omega\) to \(e^{-t}\omega\), and its primary weight is \(e^{-2\Delta t}\). Thus (10) is the full angular version of the reversal criterion. Translation invariance of \(\mathcal C_n\) supplies special-conformal invariance of its reversed hierarchy; it does not identify that hierarchy with the original one. Equation (7) concerns common time shifts and does not supply reversal.

## Defect algebra

On the whole configuration space define

\[
\begin{aligned}
P_\nu&=\sum_i\partial_{i\nu},\\
D&=\sum_i x_i\cdot\nabla_i+n\Delta,\\
M_{\alpha\beta}
&=\sum_i(x_{i\alpha}\partial_{i\beta}
-x_{i\beta}\partial_{i\alpha}),\\
W_\mu&=K_\mu S_n.
\end{aligned}
\tag{11}
\]

Polynomial coefficients make these well-defined operators on the moment distributions. On separated configurations, \(W\) also has a classical analytic representative. The operator identities are

\[
\begin{aligned}
[P_\nu,K_\mu]&=2\delta_{\mu\nu}D+2M_{\mu\nu},\\
[D,K_\mu]&=K_\mu,\\
[M_{\alpha\beta},K_\mu]
&=\delta_{\beta\mu}K_\alpha
-\delta_{\alpha\mu}K_\beta,\\
[K_\mu,K_\nu]&=0.
\end{aligned}
\tag{12}
\]

Because \(P S_n=D S_n=M S_n=0\), they imply

\[
\begin{aligned}
P_\nu W_\mu&=0,\\
DW_\mu&=W_\mu,\\
M_{\alpha\beta}W_\mu
&=\delta_{\beta\mu}W_\alpha
-\delta_{\alpha\mu}W_\beta,\\
K_\mu W_\nu&=K_\nu W_\mu.
\end{aligned}
\tag{13}
\]

In particular,

\[
\boxed{
W(x_1+a,\ldots,x_n+a)=W(x),\qquad
W(\lambda x)=\lambda^{1-n\Delta}W(x),\qquad
W(Rx)=R W(x)
}
\tag{14}
\]

for \(R\in O(3)\), with the distributional meaning when necessary. The orthogonal statement follows directly from (8), so includes reflections as well as the infinitesimal rotations in (13).

These identities constrain the defect but do not annihilate it. Common translation leaves all relative coordinates unchanged. For every even \(n\ge2\) in the target interval, the degree \(1-n\Delta\) is negative; decay under a common dilation is therefore compatible with a nonzero defect. The last identity in (13) is an integrability condition along commuting special-conformal flows, not a Laplace or other elliptic equation. No boundary uniqueness theorem follows from (13).

The Riesz two-point function has zero defect, by direct substitution in (8). Odd moments vanish. The first possible nonzero defect is consequently at four points.

## Contact removal for a geometric Ward operator

Let \(v\) be a smooth vector field on \(\mathbb R^3\), and put

\[
\mathcal V=\sum_i v(x_i)\cdot\nabla_i,
\qquad
a_v=\frac{\Delta}{3}\sum_i\operatorname{div}v(x_i),
\qquad
L_v=\mathcal V+a_v.
\tag{15}
\]

This includes translations, rotations, dilations, and (8). For the last case,
\(v(x)=2x_\mu x-|x|^2e_\mu\) has \(\operatorname{div}v=6x_\mu\). Only boundedness and a Lipschitz bound for \(v\) on the compact set under consideration enter the following argument; a polynomial conformal field needs no global cutoff here.

Choose \(\chi\in C^\infty([0,\infty))\) with \(0\le\chi\le1\), \(\chi=0\) on \([0,1]\), and \(\chi=1\) on \([2,\infty)\). Define

\[
\chi_\epsilon(x)
=\prod_{i<j}\chi(|x_i-x_j|/\epsilon).
\tag{16}
\]

It is smooth even at collisions, since each radial factor is constant near zero. Let the test \(f\) have support in \(B_R^n\), and let

\[
D_\epsilon
=\{x\in B_R^n:\min_{i<j}|x_i-x_j|\le\epsilon\}.
\]

The collision estimate from (2) is

\[
\int_{D_\epsilon}S_n(x)\,dx
\le C_{n,R,A,\Delta}\epsilon^{3-2\Delta}.
\tag{17}
\]

For completeness, in each Wick pairing a constrained pair either is itself matched, giving the integral \(\int_{|z|\le\epsilon}|z|^{-2\Delta}dz=O(\epsilon^{3-2\Delta})\), or belongs to two different matched pairs. In the second case integrate its two partners first; those integrals are uniformly bounded on \(B_R\), leaving a volume cost \(O(\epsilon^3)\). A finite sum over pairings and constrained pairs proves (17).

The derivative of a pair factor along \(\mathcal V\) is

\[
\mathcal V\chi(|x_i-x_j|/\epsilon)
=\frac{\chi'(|x_i-x_j|/\epsilon)}{\epsilon}
\frac{(v(x_i)-v(x_j))\cdot(x_i-x_j)}{|x_i-x_j|}.
\tag{18}
\]

It vanishes unless \(\epsilon\le|x_i-x_j|\le2\epsilon\). A compact Lipschitz constant \(L\) for \(v\) bounds its absolute value by \(2L\|\chi'\|_\infty\). Hence

\[
|\mathcal V\chi_\epsilon|\le C_{n,v,R},
\qquad
\operatorname{supp}(1-\chi_\epsilon)
\cup\operatorname{supp}(\mathcal V\chi_\epsilon)
\subset D_{2\epsilon}
\tag{19}
\]

on the test support. The cancellation in (18) is geometric: a common smooth vector field is tangent to every collision diagonal. Estimating the separate coordinate derivatives by \(O(\epsilon^{-1})\) would unnecessarily lose one power.

Writing \(\operatorname{div}\mathcal V=\sum_i\operatorname{div}v(x_i)\), the distributional adjoint gives

\[
\begin{aligned}
&\langle L_vS_n,f\rangle
-\langle L_vS_n,\chi_\epsilon f\rangle\\
&\quad=
\int S_n\left[
(1-\chi_\epsilon)
\{-\mathcal V f+(a_v-\operatorname{div}\mathcal V)f\}
+f\mathcal V\chi_\epsilon\right]dx.
\end{aligned}
\tag{20}
\]

Equations (17)–(19) therefore prove

\[
\boxed{
\left|\langle L_vS_n,f\rangle
-\langle L_vS_n,\chi_\epsilon f\rangle\right|
\le C_f\epsilon^{3-2\Delta}\longrightarrow0.
}
\tag{21}
\]

Since \(\chi_\epsilon f\) has compact support inside the distinct-point configuration space, the second pairing in (21) equals the integral of the classical separated-point defect against \(\chi_\epsilon f\). Consequently,

\[
\boxed{
(L_vS_n)|_{\operatorname{Conf}_n}=0
\quad\Longleftrightarrow\quad
L_vS_n=0\text{ as a distribution on }(\mathbb R^3)^n.
}
\tag{22}
\]

In particular a conformal Ward defect supported only on contact sets must vanish. More generally (21) recovers the actual distributional defect from its separated-point values through these cutoffs.

This conclusion does not assert that the separated-point derivative \(L_vS_n\) is locally integrable, or that the cutoff integrals converge absolutely. It does not give a general classification of singular distributions arising from differentiation. Its precise content is the weak recovery (21) and the absence of a contact-supported defect when the separated-point defect is zero. No pointwise derivative estimate was used.

The same geometric argument needs only local integrability to obtain qualitative convergence: the right side of (20) is bounded by a constant times the mass of a shrinking collision neighborhood. With (2), the quantitative exponent is \(3-2\Delta\), and this part of the argument works throughout \(0<2\Delta<3\). The stricter target interval is not needed for contact removal itself.

## Tetrahedral vertex equation

Consider four points forming a nondegenerate tetrahedron, and put

\[
s_{ij}=|x_i-x_j|^2\qquad(i<j).
\tag{23}
\]

The six squared lengths give local Euclidean coordinates for such a configuration modulo orthogonal motion and translation. Explicitly, after anchoring \(x_4=0\), the Gram matrix of \(x_1,x_2,x_3\) is

\[
G_{ab}(s)=\frac{s_{a4}+s_{b4}-s_{ab}}2,
\qquad1\le a,b\le3,\qquad s_{aa}=0.
\tag{24}
\]

Nondegeneracy means \(G(s)>0\), an open condition on six independent variables. A smooth local choice of a Gram square root reconstructs a representative. Orthogonal invariance, including reflections, therefore gives a single-valued analytic function \(F\) on this open tetrahedral length domain with \(S_4(x)=F(s)\).

Define four commuting vertex Euler operators and their weighted versions by

\[
\mathcal L_i=\sum_{j\ne i}s_{ij}\partial_{s_{ij}},
\qquad E_i=\mathcal L_i+\Delta,
\qquad i=1,\ldots,4,
\tag{25}
\]

where \(s_{ij}=s_{ji}\) denotes the same coordinate. Scale covariance gives

\[
\sum_i E_iF
=4\Delta F+2\sum_{i<j}s_{ij}\partial_{s_{ij}}F=0.
\tag{26}
\]

For the vector field in (8), the infinitesimal squared-distance change is

\[
\delta s_{ij}=2b\cdot(x_i+x_j)s_{ij}.
\tag{27}
\]

Combining the derivative contribution with the primary weight yields

\[
\boxed{\quad (K_\mu S_4)(x)
=2\sum_{i=1}^4x_{i\mu}E_iF(s).\quad}
\tag{28}
\]

The four columns \((1,x_i)\in\mathbb R^4\) are independent for a nondegenerate tetrahedron. Equations (26) and (28) prove

\[
\boxed{\quad KS_4=0
\quad\Longleftrightarrow\quad
E_iF=0\quad(i=1,\ldots,4).\quad}
\tag{29}
\]

Thus similarity covariance supplies one linear combination of four vertex equations; three independent equations remain. This is a statement on a dense open set of separated configurations. If the equations are proved there, the smoothness of \(KS_4\) extends its vanishing to every separated four-point configuration, including planar ones. Equation (22) then extends the Ward identity distributionally through collisions.

The two usual cross ratios are

\[
u=\frac{s_{12}s_{34}}{s_{13}s_{24}},
\qquad
w=\frac{s_{14}s_{23}}{s_{13}s_{24}}.
\tag{30}
\]

They satisfy \(\mathcal L_i u=\mathcal L_i w=0\). The four vertex directions have rank four in the six logarithmic length variables: a linear relation would require \(a_i+a_j=0\) for every edge of the complete four-vertex graph, forcing every \(a_i=0\). Thus \(\log u,\log w\) span the two-dimensional space of invariant logarithmic coordinates. Since

\[
E_i\big[(s_{12}s_{34})^{-\Delta}H(s)\big]
=(s_{12}s_{34})^{-\Delta}\mathcal L_iH(s),
\tag{31}
\]

the local solution of all four vertex equations has the form

\[
F(s)=(s_{12}s_{34})^{-\Delta}\mathcal G(u,w).
\tag{32}
\]

This local characterization does not assume that arbitrary vertex rescalings remain inside the tetrahedral domain. Only small rescalings in its open interior enter the differential statement.

## Current probability as the shape target

Let \(u_4\) denote the fourth cumulant density. The Wick fourth moment \(G_4\) is conformally covariant, because each of its pair factors is. Hence

\[
KS_4=K u_4.
\tag{33}
\]

The [separated-current limit](lattice-higher-point-convergence.md#a-pointwise-current-consequence) identifies the analytic function

\[
p_{12\mid34}(s)
=\frac{-u_4(s)}{2A^2(s_{12}s_{34})^{-\Delta}},
\qquad 0\le p_{12\mid34}\le1.
\tag{34}
\]

The pairing label in (34) is fixed; changing that label changes the covariance prefactor as well as the connection-probability representation. No symmetry under arbitrary relabelling of this single normalized channel is assumed.

Applying (29)–(31) to the scale-covariant function \(u_4\) gives the exact criterion

\[
\boxed{\quad
KS_4=0
\quad\Longleftrightarrow\quad
\mathcal L_i p_{12\mid34}=0
\quad(i=1,\ldots,4)
\quad}
\tag{35}
\]

on the nondegenerate tetrahedral domain. Scale invariance already gives \(\sum_i\mathcal L_i p_{12\mid34}=0\). The other three equations are the missing fourth-order content.

Equivalently, the probability must be locally invariant under vertex rescalings

\[
s_{ij}\longmapsto e^{\eta_i+\eta_j}s_{ij}
\tag{36}
\]

for small \(\eta\) that retain a nondegenerate tetrahedron. Similarity invariance leaves five independent dimensionless length variables. Equations (35) reduce them locally to the two ratios in (30).

The existing sign \(u_4\le0\), the bound \(0\le p\le1\), analyticity, and the equalities between different covariance-normalized channels do not establish (35). In particular, a bound or sign for a correlation value supplies no sign or vanishing for its derivative along (36). This identifies an estimate in the actual Ising current hierarchy; it is not a comparison-process construction. Proving the fourth-order identity alone would still leave the higher-order Ward identities required by the full problem.

## Real orbit bound and the infinity endpoint

For a separated configuration \(x\), define

\[
k_b(x)=\frac{x-b|x|^2}{D_b(x)},
\qquad
D_b(x)=1-2b\cdot x+|b|^2|x|^2.
\tag{37}
\]

An insertion has a finite image precisely when \(D_b(x)>0\). Thus the admissible parameter domain removes only the finite set \(\{x_i/|x_i|^2:x_i\ne0\}\). Put

\[
\mathcal F_{n,x}(b)
=\prod_iD_b(x_i)^{-\Delta}
S_n(k_bx_1,\ldots,k_bx_n).
\tag{38}
\]

For even \(n\), the real Wick bound is uniform over every admissible \(b\):

\[
\boxed{\qquad
0\le\mathcal F_{n,x}(b)\le G_n(x).
\qquad}
\tag{39}
\]

Indeed,

\[
|k_bx_i-k_bx_j|^2
=\frac{|x_i-x_j|^2}{D_b(x_i)D_b(x_j)},
\tag{40}
\]

so the weight in (38) cancels every transformed pair factor in each Wick matching. Odd orders are identically zero.

The local group law \(k_{b+h}=k_h\circ k_b\), together with its primary-weight composition, also gives

\[
\partial_{b_\mu}\mathcal F_{n,x}(b)
=\prod_iD_b(x_i)^{-\Delta}
W_\mu(k_bx_1,\ldots,k_bx_n).
\tag{41}
\]

In particular the derivative at zero is the original defect. Local correlation analyticity gives a holomorphic germ near each admissible real parameter, but (39) bounds only real parameters.

There is a precise infinity endpoint when all \(x_i\ne0\). Write \(I(x)=x/|x|^2\), fix a unit vector \(e\), and let \(R_e z=z-2e(e\cdot z)\). As \(r\to\infty\),

\[
k_{re}(x_i)
=-\frac e r+\frac{R_e I(x_i)}{r^2}+O(r^{-3}),
\qquad
D_{re}(x_i)^{-\Delta}
=r^{-2\Delta}|x_i|^{-2\Delta}(1+O(r^{-1})).
\tag{42}
\]

The errors are uniform over the fixed finite tuple. Translation invariance removes the first term, scale covariance removes the common factor \(r^{-2}\), and orthogonal invariance removes \(R_e\). Smoothness at the remaining distinct tuple then proves

\[
\boxed{\quad
\lim_{r\to\infty}\mathcal F_{n,x}(re)
=\prod_i|x_i|^{-2\Delta}
S_n(Ix_1,\ldots,Ix_n).
\quad}
\tag{43}
\]

The endpoint is independent of \(e\). It is the Kelvin-transformed correlation, whose equality with \(\mathcal F_{n,x}(0)=S_n(x)\) is precisely the missing symmetry. Thus the infinity endpoint can be identified, but it cannot be prescribed to equal the value at zero using similarities alone.

## Remaining gap

Equations (10), (13), (22), (35), and (39) use the full Euclidean hierarchy and the actual Ising pairing bound. They provide exact angular identities, compatibility conditions, removal of a contact-only obstruction, a concrete four-point current target, and bounded real conformal orbits. They do not prove that those orbits are constant.

The bounded real-analytic orbit in (38) is not known to be harmonic, nor to have a globally bounded entire continuation in complex conformal parameters. The existing [shifted-cut calculation](conformal-cut-defect.md) shows why the rotation argument's endpoint-norm identification cannot simply provide that continuation for special-conformal flow. Local analyticity and the real bound (39) therefore do not furnish a Liouville argument. Likewise, the algebraic conditions (13) do not reduce the separated-point defect to contact data.

Proving the actual identities (35), and their higher-order counterparts, requires information on angular dependence or on the conformal response that has not been obtained here. Once all separated-point scalar Ward identities are established, (22) removes contact ambiguity and the [finite Möbius lemma](conformal-bridge.md#finite-möbius-lemma) supplies exactly the required finite transformation domains. Neither that implication nor this note constructs the limit, proves uniqueness, or supplies non-Gaussianity.

## Review

The parent researcher and two further independent reviewers read the complete note and passed it without a required correction. Their analytic checks covered the cylinder operators and commutator signs, the contact cutoff and weak recovery argument, the tetrahedral vertex equation and current criterion, the real conformal-orbit derivative, and the Kelvin infinity endpoint. This certification is conditional on the linked covariance, pairing, analyticity, and current-limit inputs, which are not re-proved here. No numerical calculation or comparison process is used as evidence for the Ward identities.
