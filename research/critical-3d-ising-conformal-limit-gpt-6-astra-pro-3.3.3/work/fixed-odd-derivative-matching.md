# Fixed odd polar fields at first-derivative normalization

Written 2026-10-06. This note classifies **fixed raw local spin-odd observables** at the normalization of a first derivative of the target spin field. A nonzero translation-orbit coefficient forces non-tightness. If all orbit coefficients vanish, the field is a lattice divergence; the established fixed-local odd-field projection then identifies its whole leading scaling family with a fixed linear combination of derivatives of the spin field. No rate in the projection theorem is needed.

The result combines two existing mechanisms, rather than claiming them anew: the finite-energy characteristic-function proof in [the fixed-local contact note](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/local-vector-contact.md), and the fixed odd projection in [the older local-odd note](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit/work/local-odd-projection.md), Eqs. (1), (13), (14). The [3.3.2 factorial proof](https://github.com/TheorySwampland/ising-model/blob/02205c798de8f64aed5977e230c160452046092f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-odd-field-projection.md), §§4,10, supplies an alternative construction and explicit strong-distribution bookkeeping. The core odd projection predates that concurrent proof.

## 1. Model, normalization, and the exact additional assumption

Work in the prescribed critical free nearest-neighbor zero-field Ising state on \(\mathbb Z^3\). Fix \(c>0\) and

\[
\frac12<\Delta<1,\qquad
d_a=c\,a^{3-\Delta},\qquad
\Phi_a(f)=d_a\sum_x\sigma_x f(ax).
\tag{1}
\]

All meshes \(a>0\) are real. Fix one nonnegative \(\psi\in C_c^\infty\) that is at least one on a unit cube. The only additional scaling assumption for the matching branch is

\[
\boxed{\sup_{0<a\le a_0}\mathbb E\Phi_a(\psi)^2<\infty.}
\tag{B}
\]

No limiting covariance, lower variance bound, field limit, or two-sided power law is assumed. Assumption (B) is not proved here for a target exponent. A candidate target limit with its required second-moment convergence supplies it.

Set
\[
b_a=\left[\mathbb E\left(\sum_x\sigma_x\psi(ax)\right)^2\right]^{-1/2},
\qquad
X_a(f)=b_a\sum_x\sigma_x f(ax),\qquad
\lambda_a=d_a/b_a.
\tag{2}
\]
Then \(\lambda_a^2=\mathbb E\Phi_a(\psi)^2\), so (B) is exactly boundedness of \(\lambda_a\).

For each fixed local spin-odd observable \(F\), the established native projection gives
\[
L(F)=\lim_{|y|\to\infty}\frac{\mathbb E[F\sigma_y]}{G(y)},\qquad
L(\sigma_z)=1,\qquad L(\tau_zF)=L(F),
\tag{3}
\]
and, with \(R_F=F-L(F)\sigma_0\),
\[
b_a\sum_x f(ax)\tau_xR_F\longrightarrow0
\quad\text{in every finite }L^p.
\tag{4}
\]
This is a full-mesh conclusion for every fixed Schwartz test. It uses the actual critical current IIC and fixed-window mixing theorem, not a continuum conformal premise.

The same proofs give, for any fixed \(s>3\), fixed finite \(p\), and fixed local odd \(F\),
\[
\left\|b_a\sum_x g(ax)\tau_xF\right\|_p
 \le C_{p,F,s}\,p_s(g),\qquad
p_s(g)=\sup_u(1+|u|)^s|g(u)|,
\tag{5}
\]
uniformly in sufficiently small \(a\). Indeed, parity toggles compare every even product of the local monomials with the anchor-spin product; ordinary spin pairing and the reference-test block comparison then give (5). Overlapping supports and repeated sites are included. For arbitrary finite \(p\), use a larger even moment. Equation (5) is the continuity needed below for a test that changes with the mesh.

## 2. Translation-orbit data and theorem

Let \(V\) be a fixed real local spin-odd observable. Its Walsh expansion has only nonempty odd sets. Choose one representative \(A_{\mathcal O}\) from each of its finitely many represented translation orbits and write
\[
V=\sum_{\mathcal O}\sum_z c_{\mathcal O}(z)\sigma_{A_{\mathcal O}+z},
\qquad
d_{\mathcal O}=\sum_zc_{\mathcal O}(z).
\tag{6}
\]
Every coefficient function has fixed finite support. A nonempty finite set has no nonzero translation period, so the coefficient coordinates are unambiguous once representatives are fixed. Define
\[
\mathcal V_a(f)=\frac{d_a}{a}\sum_x f(ax)\tau_xV.
\tag{7}
\]
There is no centering term: spin-flip symmetry makes every translate of \(V\) centered.

**Theorem.**

1. If \(d_{\mathcal O}\ne0\) for some orbit, then for every nonzero real Schwartz \(f\), some \(C_f>0\), and every fixed \(t\ne0\),
   \[
   \operatorname{Var}\mathcal V_a(f)\ge C_f a^{1-2\Delta},
   \qquad
   \left|\mathbb E e^{it\mathcal V_a(f)}\right|
   \le \exp[-C_f t^2a^{1-2\Delta}]
   \longrightarrow0
   \tag{8}
   \]
   for all sufficiently small \(a\) (the characteristic-function threshold may depend on \(t\)). Thus there is no tight scalar mesh subsequence. This branch uses only finite temperature and the finite-range Gibbs specification; it does not use (B) or the odd projection.

2. If every \(d_{\mathcal O}=0\), then \(V\) has an exact decomposition
   \[
   V=\sum_{j=1}^3(\tau_{e_j}-I)F_j
   \tag{9}
   \]
   with fixed local spin-odd \(F_j\). Under (B), for every real Schwartz \(f\) and every finite \(p\),
   \[
   \boxed{
   \left\|\mathcal V_a(f)+\sum_{j=1}^3M_j(V)\Phi_a(\partial_jf)\right\|_p
   \longrightarrow0,
   \qquad M_j(V)=L(F_j).
   }
   \tag{10}
   \]
   These coefficients are independent of the decomposition. Their intrinsic formula is
   \[
   \boxed{
   M_j(V)=
   \sum_{\mathcal O}L(\sigma_{A_{\mathcal O}})
      \sum_z z_j c_{\mathcal O}(z).
   }
   \tag{11}
   \]
   The field-valued error converges in law to zero in strong \(\mathcal S'\). In particular, this branch is tight under (B).

For a vector, apply this componentwise and write \(M_{ij}=M_j(V_i)\). Every joint subsequential limit of \((\Phi_a,\mathcal V_{a,1},\mathcal V_{a,2},\mathcal V_{a,3})\) therefore has the form
\[
\left(\Phi,\ \sum_jM_{1j}\partial_j\Phi,\
                 \sum_jM_{2j}\partial_j\Phi,\
                 \sum_jM_{3j}\partial_j\Phi\right)
\tag{12}
\]
whenever all components have zero orbit sums. All fixed mixed smeared moments have the same identification. No uniqueness of the spin limit is inferred.

## 3. Finite-energy proof of the non-tight branch

Put \(\alpha_a=d_a/a=c\,a^{2-\Delta}\). The coefficient of a translated monomial \(\sigma_{A_{\mathcal O}+y}\) in the smeared polynomial is exactly
\[
k_{\mathcal O,a}(y)
=\alpha_a\sum_zc_{\mathcal O}(z)f(a(y-z))
=\alpha_a d_{\mathcal O}f(ay)+O_f(a\alpha_a),
\tag{13}
\]
uniformly in \(y\). Fixed support and bounded first derivatives give the uniform error.

Choose an orbit with nonzero sum whose degree \(q=|A_*|\) is maximal among such orbits. All strictly higher-degree orbit sums vanish; their smeared coefficients are consequently \(O_f(a\alpha_a)\). Choose an open physical cube on which \(|f|\ge\varepsilon>0\), and retain a family of fixed-size lattice blocks \(Q_y=y+Q\) inside it, at one sufficiently large fixed lattice spacing. Arrange that there are no nearest-neighbor interaction edges between blocks and that no translate of any monomial support in \(V\) meets two blocks. Their number satisfies
\[
c_f a^{-3}\le m_a\le C_f a^{-3}.
\tag{14}
\]

Condition on all spins outside these finitely many blocks. The nearest-neighbor DLR specification makes their spin configurations conditionally independent. Each block-dependent polynomial has a coefficient for \(\sigma_{A_*+y}\) of the form
\[
\widehat c_{a,y}=\alpha_a d_*f(ay)+O_f(a\alpha_a).
\tag{15}
\]
Indeed, after fixing exterior spins, any extra contribution to that degree-\(q\) monomial must come from a strictly higher-degree monomial. There are only boundedly many such translated supports containing \(A_*+y\), and each has the smaller coefficient just identified. Thus
\[
|\widehat c_{a,y}|\ge c_f\alpha_a.
\tag{16}
\]
This step prevents higher-degree, zero-orbit terms from canceling the selected coefficient after conditioning.

A block has a fixed number \(M_Q\) of internal and incident interaction edges. Its conditional Gibbs density relative to uniform spins is at least \(p_*=\exp(-2\beta_cM_Q)>0\), uniformly in the exterior configuration. Taking the infimum over constant shifts and using Walsh orthogonality under uniform spins gives
\[
\operatorname{Var}(P_{a,y}\mid\sigma_{\rm out})
 \ge p_*|\widehat c_{a,y}|^2\ge c_f\alpha_a^2.
\tag{17}
\]
Every coefficient in a block is \(O_f(\alpha_a)\), and only a fixed number occur; hence each block polynomial has range at most \(C_f\alpha_a\).

Let \(P'_{a,y}\) be a conditional independent copy. Since \(\alpha_a\to0\), for each fixed \(t\) and small enough \(a\), \(|t(P_{a,y}-P'_{a,y})|\le1\). Therefore
\[
\begin{aligned}
\left|\mathbb E[e^{itP_{a,y}}\mid\sigma_{\rm out}]\right|^2
&=\mathbb E[\cos(t(P_{a,y}-P'_{a,y}))\mid\sigma_{\rm out}]\\
&\le1-\tfrac12t^2\operatorname{Var}(P_{a,y}\mid\sigma_{\rm out})
 \le1-c_ft^2\alpha_a^2.
\end{aligned}
\tag{18}
\]
Multiply over the conditionally independent blocks and average. Equations (14), (17), and (18) give a variance lower bound \(c_f\alpha_a^2a^{-3}\) and a characteristic-function bound \(\exp(-c_ft^2\alpha_a^2a^{-3})\), which are (8).

For Schwartz \(f\), all lattice sums are absolutely convergent at fixed \(a\). Only finitely many monomial translates meet each retained block, so the remaining infinite exterior contribution is a well-defined constant under the conditioning. No compact-support reduction or thermodynamic/mesh interchange is needed.

A tight subsequence would have a weakly convergent further subsequence. Its characteristic function would be zero at every nonzero \(t\) and one at zero, contradicting continuity at zero. This establishes non-tightness rather than merely divergent variance. The argument applies to odd or even nonconstant monomials; its use of spin-even observables in the predecessor was not essential. For this normalization it works throughout \(1/2<\Delta<2\); the theorem keeps the target interval.

## 4. Exact divergence and matching without a rate

If \(d_{\mathcal O}=0\), then
\[
\sum_z c_{\mathcal O}(z)\tau_z\sigma_{A_{\mathcal O}}
=\sum_z c_{\mathcal O}(z)(\tau_z-I)\sigma_{A_{\mathcal O}}.
\tag{19}
\]
Telescoping each fixed translation along a finite nearest-neighbor path proves (9). All primitives remain odd, and their supports and coefficients are fixed. Conversely, every difference \((\tau_{e_j}-I)F_j\) has zero coefficient sum in each orbit. Thus this is an exact equivalence of finite Walsh polynomials.

For
\[
h_{a,j}(u)=\frac{f(u-ae_j)-f(u)}a,
\tag{20}
\]
absolute summation and reindexing give
\[
\mathcal V_a(f)
=d_a\sum_{j,x}h_{a,j}(ax)\tau_xF_j.
\tag{21}
\]
For every \(s>3\),
\[
p_s(h_{a,j}+\partial_jf)
 \le C_f a,\qquad h_{a,j}\longrightarrow-\partial_jf
 \text{ in }\mathcal S.
\tag{22}
\]
The constant can be taken to be a fixed Schwartz seminorm involving second derivatives.

Write \(\mathcal R_{F,a}(g)=b_a\sum_xg(ax)\tau_x[F-L(F)\sigma_0]\). Equations (21) and (22) yield the exact error decomposition
\[
\begin{aligned}
\mathcal V_a(f)+\sum_jL(F_j)\Phi_a(\partial_jf)
={}&\lambda_a\sum_j\mathcal R_{F_j,a}(-\partial_jf)\\
&+\lambda_a\sum_j\mathcal R_{F_j,a}(h_{a,j}+\partial_jf)\\
&+\sum_jL(F_j)\Phi_a(h_{a,j}+\partial_jf).
\end{aligned}
\tag{23}
\]
The first line tends to zero by the fixed-test projection (4) and boundedness of \(\lambda_a\). The last two lines are \(O_f(a)\) in every fixed finite \(L^p\), by (5), (B), and (22). This proves (10).

The gain of one power of \(a\) in (21) is exact. No assertion of an \(o(a)\) error in the fixed-local projection has been made. Applying that projection directly to \(V\), and then multiplying its \(o(1)\) residual by \(a^{-1}\), would not prove (10).

The same bounds give one common Schwartz covariance seminorm for the error field, involving finitely many derivatives of its test. Its characteristic functionals tend pointwise to one by (10), so the strong-dual Schwartz-space Lévy theorem gives the stated law convergence to zero. Assumption (B) supplies strong-\(\mathcal S'\) tightness of \(\Phi_a\) by the existing compactness argument; continuity of distributional differentiation and the error conclusion give tightness in this branch and (12). Uniform higher moments and Hölder give the mixed-moment assertion. These are statements about coupled errors at each mesh and joint limits in law, not \(L^p\) convergence to an uncoupled limit field.

## 5. Intrinsic coefficient and cubic symmetry

For a fixed odd \(F_j\), let \(q_{j,\mathcal O}(z)\) be its coefficient function on orbit \(\mathcal O\), inserting zeros for missing orbits. Equation (9) means
\[
c_{\mathcal O}(z)=
 \sum_j[q_{j,\mathcal O}(z-e_j)-q_{j,\mathcal O}(z)].
\]
All sums are finite. Multiplying by \(z_k\) and summing gives
\[
\sum_z z_kc_{\mathcal O}(z)=\sum_zq_{k,\mathcal O}(z).
\tag{24}
\]
Translation invariance and linearity of \(L\) now prove (11) and \(M_k(V)=L(F_k)\).

Changing the representative to \(A_{\mathcal O}+w\) changes the first moment by \(-w_kd_{\mathcal O}=0\), and leaves \(L(\sigma_{A_{\mathcal O}})\) unchanged. This proves representative independence. Equation (24) proves independence from every choice of primitives, including any added finite lattice curls.

Let \(R\) be a signed permutation matrix and define \(T_R\sigma_A=\sigma_{RA}\). Use the natural polar convention
\[
T_RV_i=\sum_kR_{ki}V_k.
\tag{25}
\]
For example \(V_i=\sigma_{e_i}-\sigma_{-e_i}\) has this transformation law. The critical state is invariant under this lattice symmetry and \(G(Rx)=G(x)\), so (3) implies \(L(T_RF)=L(F)\). Formula (11) then gives
\[
M_j(T_RV_i)=\sum_\ell R_{j\ell}M_{i\ell}.
\]
Combining with (25) says \(MR^{\mathsf T}=R^{\mathsf T}M\) for every signed permutation \(R\). Commutation with coordinate sign changes eliminates all off-diagonal entries; commutation with coordinate permutations makes the diagonal entries equal. Consequently
\[
\boxed{M_{ij}=\kappa\delta_{ij},\qquad
 \kappa=\frac13\sum_i\sum_{\mathcal O}
 L(\sigma_{A_{\mathcal O}})\sum_z z_i c_{i,\mathcal O}(z).}
\tag{26}
\]
Thus a fixed raw tight odd polar field at this normalization is asymptotically \(\kappa\,\partial_i\Phi_a\). The coefficient may be zero. This conclusion uses only lattice cubic symmetry, not an assumed continuum rotation group.

## 6. Checks, a genuine non-tight polar example, and Ward scope

The contact already computed in this unit has
\[
V_i=\sigma_0 b_i(0)=\sigma_{e_i}-\sigma_{-e_i}.
\]
Its only orbit is that of one spin, with coefficients \(+1\) and \(-1\) at \(\pm e_i\). Equation (11) gives \(M_{ij}=2\delta_{ij}\). Thus (10) agrees with the exact central-difference calculation and its sign: the contact limit is \(2\partial_i\Phi\).

Polar symmetry and vanishing spin amplitude alone do not force the tight branch. Consider the fixed cubic odd observable
\[
W_i=\sigma_0(\sigma_{e_i}-\sigma_{-e_i})
       \sum_{j\ne i}(\sigma_{2e_j}+\sigma_{-2e_j}).
\tag{27}
\]
It obeys (25) and is odd under spin flip. Each of its eight monomials is a three-point right triangle with leg lengths one and two. Translation preserves the unique right-angle vertex and the directed short leg. Hence a positive-short-leg triangle cannot be translated into a negative-short-leg triangle; the eight supports lie in distinct translation orbits. Their orbit sums are \(\pm1\). Equation (8) therefore excludes every nonzero-test tight subsequence at the first-derivative normalization. Nevertheless inversion invariance of \(L\) gives \(L(W_i)=0\), and its ordinary spin-normalized field vanishes. This checks that the tightness hypothesis in the descendant conclusion is substantive.

For a fixed even polar vector \(B_i\), the co-located observable \(\sigma_0B_i\) is an odd polar vector, so the theorem applies to its raw normalization (7). If that raw field is tight under (B), it must be a derivative contribution of the stated form. Its coefficient is the orbital first moment weighted by the actual-model amplitudes \(L\), not a Gaussian contraction coefficient.

This does **not** classify every lattice Ward contact. It does not prove that a Ward defect has a fixed raw representative, that its indicated normalization is tight, or that individually divergent terms may be considered separately before cancellations. If an exact finite combination of fixed local terms is the relevant insertion, apply the theorem to that combined observable. Subtractions with mesh-dependent coefficients, growing supports, nonlocal conditional regressions, or contact-renormalized products require estimates outside this result. Nor does the theorem determine the required Ward coefficient or show cancellation of the remaining source-measure response.

The new implication is limited and concrete: once a fixed raw spin-odd polar insertion is tight at the first-derivative normalization, the native odd projection plus the exact translation-divergence algebra identifies its only possible leading field. The original pure-power, non-Gaussian and conformal-limit obligations remain open.
