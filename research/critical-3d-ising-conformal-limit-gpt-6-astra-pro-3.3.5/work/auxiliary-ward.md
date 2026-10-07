# Exact Ward identity in the Ising auxiliary field

Status: exact finite-dimensional identity and a conditional continuum reduction, 2026-10-07. No stress tensor or symmetry-restoration estimate is asserted. All use of a trial scaling dimension is explicit.

## Smooth representation

Use the notation of [auxiliary-field.md](auxiliary-field.md) and [auxiliary-response.md](auxiliary-response.md): on a finite free graph, \(B=bI+\beta A>0\), \(C=B^{-1}\), and

\[
 p(\phi)\propto e^{-U(\phi)},\qquad
 U(\phi)=\tfrac12\phi^TC\phi-\sum_x\log(2\cosh\phi_x).
 \tag{1}
\]

The joint representation \(\phi=B\sigma+\zeta\), \(\zeta\sim N(0,B)\), has exactly the prescribed Ising spin marginal. The action is smooth and has Gaussian tails, since its positive quadratic part dominates the at-most-linear \(\log\cosh\) term. It is therefore legitimate to perform continuous changes of the auxiliary variables, without performing an illegal infinitesimal change of a \(\{-1,1\}\)-valued spin.

## Exact linear change of variable

For a real matrix \(M\) indexed by the finite vertex set, define

\[
 \mathcal D_M F=(M\phi)\cdot\nabla_\phi F,
 \qquad
 W_M=(M\phi)\cdot(C\phi-\tanh\phi)-\operatorname{tr}M.
 \tag{2}
\]

For every smooth \(F\) of polynomial growth together with its first derivative,

\[
 \boxed{\mathbb E[\mathcal D_M F]=\mathbb E[F W_M].}
 \tag{3}
\]

**Proof.** Integrate the divergence of \(F(M\phi)e^{-U}\) over \(\mathbb R^{|V|}\). The tail estimate above removes the boundary term. Its three terms are \(\mathcal D_MF\), \(F\operatorname{tr}M\), and \(-F(M\phi)\cdot\nabla U\). Rearrangement gives (3). In particular \(\mathbb EW_M=0\).

For \(m=b+6\beta\), a trial \(\Delta\), and \(w_a=(c/m)a^{3-\Delta}\), set

\[
 Y_a(f)=w_a\sum_x\phi_x f(ax).
 \tag{4}
\]

The operator \(\mathcal D_M\) is a derivation. Consequently its product identity has no multi-flip remainder:

\[
 \mathbb E\left[W_M\prod_{r=1}^nY_a(f_r)\right]
 =\sum_{r=1}^n\mathbb E\left[Y_a(M^Tf_r)\prod_{s\ne r}Y_a(f_s)\right].
 \tag{5}
\]

For a characteristic-function probe it gives

\[
 \mathbb E[W_Me^{iY_a(f)}]
 =i\mathbb E[Y_a(M^Tf)e^{iY_a(f)}].
 \tag{6}
\]

These are algebraic response identities, not claims that \(W_M\) vanishes. An integration-by-parts identity exists for a nonsymmetric law as well.

## Coupling part and potential part

For a symmetric matrix \(H\), including matrices with diagonal entries, write

\[
 Q_H=\tfrac12\bigl(\phi^TCHC\phi-\operatorname{tr}(CH)\bigr).
\]

Set \(H_M=MB+BM^T\). Matrix multiplication and cyclicity of trace yield

\[
 \boxed{W_M=Q_{H_M}-\sum_x(M\phi)_x\tanh\phi_x.}
 \tag{7}
\]

Indeed \(CH_MC=CM+M^TC\) and \(\operatorname{tr}(CH_M)=2\operatorname{tr}M\). The diagonal-source convention here is only a finite matrix identity. If a varying diagonal is interpreted as a variation of the physical Ising partition function, its deterministic spin constant must be subtracted as in the auxiliary-parameter identity of [auxiliary-response.md](auxiliary-response.md).

The first term in (7) can be checked against the exact conditional coupling formulas of that note. The second term is the local potential contribution to the field change. It cannot in general be discarded or identified with a spatial divergence by a continuum chain rule.

## Translation and rotation of the quadratic kernel

On the infinite lattice let \(T_j^\pm f(x)=f(x\pm e_j)\), \(X_jf(x)=ax_jf(x)\), and

\[
 D_{j,a}=\frac{T_j^+-T_j^-}{2a},\qquad
 B=bI+\beta\sum_j(T_j^++T_j^-).
\]

These formulas act algebraically on finitely supported sequences. They obey

\[
 [D_{i,a},B]=0,\qquad [X_i,B]=-2\beta a^2D_{i,a}.
 \tag{8}
\]

For \(i\ne j\), the skew operator

\[
 M_{ij}=X_iD_{j,a}-X_jD_{i,a}
\]

therefore satisfies

\[
 [M_{ij},B]=0.
 \tag{9}
\]

**Proof.** Shift operators commute. The only nonzero commutators with \(X_i\) are \([X_i,T_i^+]=-aT_i^+\) and \([X_i,T_i^-]=aT_i^-\), which give (8). Applying (8) to the two terms in \(M_{ij}\) gives \(-2\beta a^2D_iD_j+2\beta a^2D_jD_i=0\).

For constant translations on a periodic lattice, or for the formal uncut rotation above, \(M^T=-M\) and \(H_M=[M,B]=0\). Thus the quadratic auxiliary kernel alone has an exact linear symmetry of this kind. This does not provide ordinary continuous rotations of the Ising spin law. The local \(\log\cosh\) part need not have that symmetry, and the lattice operators need not realize the continuum rotation Lie algebra exactly. For a compact cutoff, use the skew matrix \(M_\chi=(\chi M+M\chi)/2\). Its commutator is supported near the cutoff in the finite-range matrix \(H_{M_\chi}\); no uncut infinite sum of \(W_M\) is used.

### Explicit nonlinear defect

Consider a four-site periodic line, lattice spacing one, with central derivative \((D\phi)_x=(\phi_{x+1}-\phi_{x-1})/2\). Set \(L=\tfrac12\log2\) and \(\phi=(0,L,2L,0)\). Since \(\tanh L=1/3\) and \(\tanh 2L=3/5\),

\[
 \sum_x\tanh\phi_x(D\phi)_x=L/30\ne0.
 \tag{10}
\]

The quadratic kernel commutes with \(D\), so \(W_D=-L/30\) at this configuration. This is a counterexample to *exact* invariance under the continuous linear lattice derivative, not to continuum translation invariance. Discrete translation invariance of the graph remains intact. The same field pattern can be extended constantly in transverse periodic directions to give a three-dimensional finite-lattice example.

Moreover the true auxiliary law does not make microscopic nearest-neighbor differences small: for neighboring bulk vertices,

\[
 \mathbb E(\phi_x-\phi_y)^2
 =\mathbb E((B\sigma)_x-(B\sigma)_y)^2+2(b-\beta)
 \ge2(b-\beta)>0.
 \tag{11}
\]

This follows from independent Gaussian noise with covariance \(B\). A smooth-field Taylor expansion of the potential along neighboring vertices has no vanishing-increment justification here. Likewise a truncation of \(\log\cosh\phi\) to a finite polynomial is not an exact replacement by a \(\phi^4\) model.

## Trial geometric generator and conditional limit

For \(v\in C_c^\infty(\mathbb R^3;\mathbb R^3)\), let \(V_j\) multiply by \(v_j(ax)\), and define

\[
 M_a(v,\Delta)=\frac12\sum_j(V_jD_{j,a}+D_{j,a}V_j)
 +\operatorname{diag}\left[\left(\frac\Delta3-\frac12\right)\operatorname{div}v(ax)\right].
 \tag{12}
\]

For compactly supported smooth \(f\), elementary central-difference expansion gives

\[
 M_a(v,\Delta)^Tf
 =T_vf+O(a^2),\qquad
 T_vf=-v\cdot\nabla f+\left(\frac\Delta3-1\right)(\operatorname{div}v)f.
 \tag{13}
\]

The error is uniform on a common compact support. The representation \(\phi=B\sigma+\zeta\) gives \(\sup_x\|\phi_x\|_{L^p}<\infty\) for each finite \(p\), uniformly in finite boxes. Hence the error in (4) has

\[
 \|Y_a(M_a^Tf-T_vf)\|_{L^p}\le C_{p,f,v}a^{2-\Delta}.
 \tag{14}
\]

For each finite probe list of length \(n\), assume, conditionally, \(\sup_a\|Y_a(f_r)\|_{L^n}<\infty\) for every member; the target full moment limit would supply these bounds. Equations (5), (14), and Hölder's inequality imply

\[
 \mathbb E\left[W_{M_a}\prod_rY_a(f_r)\right]
 =\sum_r\mathbb E\left[Y_a(T_vf_r)\prod_{s\ne r}Y_a(f_s)\right]
 +O(a^{2-\Delta}).
 \tag{15}
\]

If \(\Delta<2\), the full joint law and moment limit exists for the probes including \(T_vf_r\), and the left side tends to zero for the required generators and every probe list, then the error vanishes and the limiting moments satisfy the corresponding geometric Ward identities. The target range \(1/2<\Delta<1\) meets this restriction and the stronger auxiliary-transfer restriction \(\Delta<3/2\). A rotation has \(\operatorname{div}v=0\); for a special conformal vector field \(v_\ell(x)=2(\ell\cdot x)x-|x|^2\ell\), \(\operatorname{div}v_\ell=6\ell\cdot x\), so (13) has the scalar-primary weight appropriate to the trial \(\Delta\). Those are tests of a putative symmetry, not assumptions that the magnetization is already a primary field.

Changing \(M\) in rows outside all external compact test supports leaves the right side of (5) unchanged, hence leaves the inserted left side unchanged exactly. This permits a separate cutoff for each probe list. At fixed mesh, finite-box exhaustion of the identity is justified by the auxiliary representation, the exponential bound on \(B^{-1}\), and finite moments. No thermodynamic/mesh-limit interchange is asserted.

## Remaining estimate

The auxiliary route has removed a specific formal obstacle: a continuous change of variable is now available inside an exactly equivalent representation of the fixed spin model. It has not proved that the inserted quantity in (15) vanishes, decomposes into a renormalized symmetric stress divergence with controlled contacts, or has an improvable trace. The quadratic commutator cancellation (9) leaves the nonlinear defect (10); equation (11) prevents an unjustified pointwise chain-rule estimate. The next useful target is an estimate for that defect after insertion against macroscopic spin/auxiliary probes, with thermal mixing and the physical coupling contacts fixed by the exact response identities.

The continuous-field lattice Ward structure is consistent with Capponi et al., *Renormalisation of the scalar energy-momentum tensor with the Wilson flow*, [arXiv:1612.07721v1](https://arxiv.org/html/1612.07721v1), §3, where a lattice breaking term and operator mixing are retained. Its numerical scalar-theory results are not used to prove a limit for the present Ising representation. The finite calculations in this note are derived above and checked in [auxiliary_ward.py](../check/auxiliary_ward.py).
