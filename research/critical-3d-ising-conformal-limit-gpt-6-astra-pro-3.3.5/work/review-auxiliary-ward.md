# Independent review of the auxiliary Ward route

Reviewed on 2026-10-07 by the literature/auxiliary-field route, independently of the author of [auxiliary-ward.md](auxiliary-ward.md). The reviewed objects are that note and [check/auxiliary_ward.py](../check/auxiliary_ward.py). The review does not supply a continuum symmetry-restoration estimate.

## Verdict and revisions already incorporated

The finite-dimensional Ward identity, its decomposition into coupling and potential responses, the infinite-lattice rotation commutator on a finite-support core, and the explicit nonlinear defect are correct. The conditional reduction through Eq. (15) is correct with the hypotheses now stated there.

The initial review requested three clarifications: use a skew cutoff for the formal rotation; specify the macroscopic moment bounds used in Hölder's inequality; and require \(\Delta<2\) when taking the error in Eq. (15) to zero. The version reread for this report incorporates all three. No further mathematical correction is required within the note's declared scope. A small bibliographic correction remains available: the Capponi et al. link can target the directly verified [PDF of arXiv:1612.07721v1](https://arxiv.org/pdf/1612.07721v1); the corresponding HTML endpoint did not provide a readable article during this audit.

## 1. Finite-dimensional identities

For \(B>0\), \(C=B^{-1}\), and
\[
U(\phi)=\tfrac12\phi^TC\phi-\sum_x\log(2\cosh\phi_x),
\]
the bound \(\log(2\cosh t)\le |t|+\log2\) gives Gaussian tails in every fixed finite volume. Integrating the divergence of \(F(M\phi)e^{-U}\), with the growth assumptions in the note, gives
\[
\mathbb E[(M\phi)\cdot\nabla F]
=\mathbb E\left[F\{(M\phi)\cdot(C\phi-\tanh\phi)-\operatorname{tr}M\}\right].
\tag{R1}
\]
The sign of the Jacobian term is negative. The identity with \(F=1\) gives \(\mathbb EW_M=0\), not \(W_M=0\) as a random variable.

For \(Y_a(f)=w_a\sum_x\phi_xf(ax)\),
\[
(M\phi)\cdot\nabla Y_a(f)=Y_a(M^Tf).
\]
The ordinary product and exponential chain rules are valid in these continuous auxiliary variables. They prove Eqs. (5) and (6), including the transpose and the factor \(i\), without a spin-flip product error.

For \(H_M=MB+BM^T\), direct multiplication gives
\[
CH_MC=CM+M^TC,
\qquad \operatorname{tr}(CH_M)=2\operatorname{tr}M.
\]
Since a real scalar equals its transpose,
\[
\tfrac12\phi^T(CM+M^TC)\phi=(M\phi)\cdot C\phi.
\]
These formulas prove Eq. (7). Allowing a diagonal in \(H_M\) is legitimate here as finite matrix algebra. It does not remove the deterministic diagonal-spin constant when interpreting the same source as a physical Ising coupling derivative; the note correctly refers that convention to [auxiliary-response.md](auxiliary-response.md).

## 2. Rotation commutator and its exact domain

With \(T_i^\pm f(x)=f(x\pm e_i)\), \(X_if(x)=ax_if(x)\), and \(D_i=(T_i^+-T_i^-)/(2a)\), direct substitution gives
\[
[X_i,T_i^+]=-aT_i^+,
\qquad [X_i,T_i^-]=aT_i^-,
\qquad [X_i,B]=-2\beta a^2D_i.
\tag{R2}
\]
All shifts commute, so \([D_i,B]=0\). For \(i\ne j\), \([X_i,D_j]=0\), which also proves
\[
M_{ij}^T=-M_{ij},\qquad M_{ij}=X_iD_j-X_jD_i.
\]
The commutator is
\[
[M_{ij},B]
=[X_i,B]D_j-[X_j,B]D_i
=-2\beta a^2D_iD_j+2\beta a^2D_jD_i=0.
\tag{R3}
\]
This is an identity of finite-range operators on finitely supported sequences on the infinite lattice. It does not establish a globally defined uncut random variable \(W_{M_{ij}}\), an exponentiated continuous rotation of the infinite spin measure, or the usual continuum rotation Lie algebra. Restricting coordinates to a finite periodic box creates a seam; restricting to a free box creates boundary terms. The note does not omit these qualifications.

For a real finite-support multiplier \(\chi\), a boundary-safe skew cutoff is
\[
M_\chi=\tfrac12(\chi M+M\chi).
\]
When \([M,B]=0\),
\[
H_{M_\chi}=[M_\chi,B]
=\tfrac12\bigl([\chi,B]M+M[\chi,B]\bigr).
\tag{R4}
\]
Here \([\chi,B]_{xy}=(\chi_x-\chi_y)B_{xy}\). Thus the finite-range coupling source is supported where the cutoff varies, enlarged by the finitely many stencils in (R4). The coefficient \(Q_{H_{M_\chi}}\) still contains \(C\phi\); it is exponentially local rather than strictly supported at the boundary. No estimate that discards that response follows from support alone.

To reproduce the uncut generator in all rows meeting an external test support, choose the plateau of \(\chi\) to include that support and the nearest-neighbor sites used by the stencil. This explains the cutoff choice without taking an infinite trace.

## 3. Nonlinear defect and microscopic roughness

On the four-site periodic line set \(\phi=(0,L,2L,0)\), \(L=\log2/2\). The two nonzero contributions are
\[
\tanh L\,\frac{2L-0}{2}=\frac L3,
\qquad
\tanh(2L)\,\frac{0-L}{2}=-\frac{3L}{10}.
\]
Their sum is \(L/30\), so \(W_D=-L/30\) because the quadratic kernel commutes with the periodic central derivative and \(\operatorname{tr}D=0\). A constant extension in transverse periodic directions multiplies this value by the transverse volume. This proves a failure of an exact microscopic continuous linear symmetry. It is compatible with both \(\mathbb EW_D=0\) and ordinary discrete translation invariance.

The independent Gaussian field in \(\phi=B\sigma+\zeta\) has \(\operatorname{Var}(\zeta_x-\zeta_y)=2(b-\beta)\) for a nearest-neighbor bulk pair. The cross term with \(B\sigma\) vanishes by independence and centering, giving Eq. (11). Consequently the defect cannot be estimated by first assuming that neighboring auxiliary fields have small differences. Taylor expansions in this route are justified on smooth test functions; they are not justified on microscopic field configurations by the auxiliary representation itself.

## 4. Eq. (15): precise hypotheses and what the cutoff proves

Writing \(q=\Delta/3-1/2\), the transpose of Eq. (12) is
\[
M_a^T=-\tfrac12\sum_j(V_jD_j+D_jV_j)+q\,\operatorname{diag}(\operatorname{div}v).
\]
Apply the central-difference expansion separately to \(D_jf\) and \(D_j(v_jf)\). Their continuum terms combine to
\[
-v\cdot\nabla f+\left(\frac\Delta3-1\right)(\operatorname{div}v)f,
\]
with a uniform \(O(a^2)\) remainder on a common compact support. The remainder has \(O(a^{-3})\) potentially nonzero entries. The representation gives \(\sup_{x,a}\|\phi_x\|_p<\infty\) for fixed \(b,\beta,p\), so Minkowski's inequality proves
\[
\|Y_a(M_a^Tf-T_vf)\|_p\le C a^{2-\Delta}.
\tag{R5}
\]
For a product of \(n\) probes, \(\sup_a\|Y_a(f_r)\|_n<\infty\) for each member and (R5) with \(p=n\) give the stated expectation error by Hölder. For passage to a limiting Ward identity, convergence of the mixed moments involving each \(T_vf_r\) is also required. The numerical exponent makes \(\Delta<2\) necessary for this particular error estimate to vanish; the target interval \((1/2,1)\) satisfies it. These conditions are now explicit in the reviewed note.

The exact cutoff statement is the following: if two finite matrices satisfy
\[
(M-N)_{xy}=0\quad\text{whenever }f_r(ax)\ne0
\quad\text{for at least one }r,
\]
then \((M-N)^Tf_r=0\) for every \(r\), and Eq. (5) implies
\[
\mathbb E\left[(W_M-W_N)\prod_rY_a(f_r)\right]=0.
\tag{R6}
\]
It equates these inserted expectations. It does not equate the two random variables or make a cutoff annulus vanish separately.

The vanishing assumption used to infer Euclidean or conformal symmetry should be imposed for cutoffs of the relevant geometric generators near a given probe list. Vanishing for every arbitrary compact vector field would be a much stronger assertion. The phrase “required generators” in the reviewed version allows the appropriately restricted interpretation.

The estimates in this section are formulated for compactly supported tests. Any use of a uniform statement on the full Schwartz class must also control its tails; it is not supplied merely by the exact support statement (R6).

## 5. Infinite volume and normalization

At fixed mesh, a compact cutoff has finitely many nonzero matrix rows and columns. Its trace is a finite deterministic number. The infinite-volume Ward expression uses the prescribed spin state and the auxiliary construction of [auxiliary-field.md](auxiliary-field.md), rather than a formal infinite product density or an infinite normalization determinant.

The exponential row-tail bound on \(C=B^{-1}\) and the uniform local \(L^p\) bounds give an \(L^p\) definition of \((C\phi)_x\). Finite-volume inverse kernels converge on fixed rows; the remaining tails are bounded uniformly. Therefore the finite sum defining \(W_M\) and all fixed polynomial insertions pass to the fixed-mesh thermodynamic limit. Finite-volume determinant normalization is already accounted for in the normalized probability identity (R1), and no infinite determinant is needed. The resulting constants may depend on the mesh and cutoff. This reasoning does not interchange the thermodynamic and scaling limits or prove a uniform Ward-defect estimate.

## 6. Reproducible check and its scope

The checker was executed successfully with
\[
\texttt{uv run --no-project check/auxiliary\_ward.py}
\]
from the research-unit context; the script's deterministic report is [auxiliary_ward.json](../check/auxiliary_ward.json). It uses exact rational arithmetic for \(B=7I+A\), \(a=1\), \(\beta=1\), tests 27 delta-function inputs and three rotation components on the full reachable output stencil, and verifies 27,783 matrix elements. The four-site calculation also uses exact rational values of \(\tanh(k\log2/2)\), yielding \(1/30\) and \(-1/30\).

The evaluated cube contains every site reachable by either two-stencil composition from the selected source cube. This is a meaningful independent implementation check. The algebraic proof (R2)–(R3), rather than a finite list of tested inputs, establishes the infinite-core operator identity for all coordinates and parameters. Neither the checker nor this review supplies an estimate on Eq. (15)'s nonlinear insertion as \(a\downarrow0\).
