# Geometric score fluctuations and a weakly invisible noise sector

Unit **Ising 3.3.10**, batch 07. Author: root / Lacia.
Date: 2026-10-09. Status: GS1–GS26 passed the complete
[nonauthor review](review-geometric-score-fluctuation.md) by
/root/trace_conformal. The author read the review in full; no mathematical
revision was required.
The original three-dimensional critical scaling-limit problem remains open.

## 0. Result and its use

The actual compressible auxiliary score \(\mathcal A_K\) from CW/FT has
ordinary second moment of order \(a^{-5}\) for every fixed nonzero smooth
compact vector field. The complete candidate Ward insertion
\(\mathcal J^{Z,\Delta}=Z\mathcal Q_{\rm tf}-\mathcal A_K\) has the same
order for every uniformly bounded deterministic choice of \(Z\).
The lower bound is uniform even after conditioning on the entire
original spin configuration. An explicit mixed-site Gaussian projection
proves that deterministic quadratic counterterms and arbitrary sums of
onsite functions cannot cancel this part.

That obstruction concerns an ordinary norm. The projection is conditional
auxiliary noise: its pairing with every original-spin observable is zero,
and its actual characteristic-source pairing is
\(O(|b_a|^3a^{-4})\), which vanishes throughout the target exponent window.
It is therefore possible for the same sector to have a divergent ordinary
variance and a vanishing tested response. The full \(\mathcal J\)
response is not estimated by this projection result.

This extends the onsite higher-Hermite residual method in
[auxiliary-chain-response.md, AC19](auxiliary-chain-response.md) to ordered
pairs and to the actual geometric deformation. The exact Ising auxiliary
lift, finite conditional action, corrected deformation stencil, and
ordinary traceless-tensor variance are prior inputs. Their attributions
and independent reviews are retained below.

## 1. Same original law and a strictly independent noise component

Throughout \(\mu\) is exactly the specified zero-field critical free NN
state on \(\mathbb Z^3\). Set \(\beta=\beta_c\), fix \(\lambda>6\beta\), and put
\[
 B=\lambda I+\beta N,\qquad C=B^{-1},\qquad
 \alpha=\lambda+6\beta,\qquad
 \phi=B\sigma+\xi,\quad \xi\sim N(0,B)\ \hbox{independent of }\sigma.
 \tag{GS1}
\]
Thus \(\psi=C\phi=\sigma+\eta\), with \(\eta\sim N(0,C)\) independent of
\(\sigma\). All these fields are in the existing exact lift of \(\mu\);
no new continuous Gibbs state is selected.

Choose once and for all \(0<\rho<\lambda-6\beta\). On an enlargement of
this same coupling write
\[
 \xi=\sqrt\rho\,G+\zeta,\qquad
 G_x\ \hbox{iid }N(0,1),\qquad
 \zeta\sim N(0,B-\rho I),
 \tag{GS2}
\]
where \(G,\zeta,\sigma\) are independent. This is constructive:
\(B-\rho I\) is realized by independent NN-edge Gaussians with coefficient
\(\sqrt\beta\), plus independent vertex Gaussians of variance
\(\lambda-\rho-6\beta>0\). In particular its one-site variance is
\(\lambda-\rho\). Condition on
\(\mathcal B=(\sigma,\zeta)\), and write
\[
 A_x=(B\sigma)_x+\zeta_x,\qquad
 \phi_x=A_x+\sqrt\rho G_x .
 \tag{GS3}
\]
The remaining \(G_x\) are independent. The deterministic conditional means
\(m_x=(B\sigma)_x\) satisfy \(|m_x|\le\alpha\) for every spin configuration.

For a real \(A\), let
\[
\begin{split}
 a_0(A)&=E_G\tanh(A+\sqrt\rho G),\\
 a_1(A)&=E_G[G\tanh(A+\sqrt\rho G)],\\
 R_A(G)&=\tanh(A+\sqrt\rho G)-a_0(A)-a_1(A)G,\\
 v_\rho(A)&=E_G[R_A(G)^2].
\end{split}
\tag{GS4}
\]
As in AC19, \(R_A\) is orthogonal to both \(1\) and \(G\).
Moreover \(0<v_\rho(A)\le1\) at every finite \(A\): zero variance would
make the bounded, nonconstant analytic function tanh affine.
Dominated convergence makes \(v_\rho\) continuous. Consequently
\[
 q_*:=\inf_{|m|\le\alpha}
 E_{Z\sim N(0,\lambda-\rho)}v_\rho(m+Z)>0 .
 \tag{GS5}
\]
Indeed the expectation is positive for each \(m\), continuous by bounded
convergence, and attains a positive minimum on this compact interval.
Thus \(E[v_\rho(A_x)\mid\sigma]\ge q_*\), uniformly in \(x\) and in the
entire spin configuration. No spin mixing or critical correlation
estimate is used in GS5.

## 2. An ordered-pair projection that survives quadratic and onsite changes

Let \(M\) be a finite real matrix with zero diagonal; it need not be skew
in this section. Define
\[
 V_M=\sum_{x\ne y}M_{xy}\tanh\phi_x\,\phi_y,\qquad
 \mathcal P_M=\sqrt\rho\sum_{x\ne y}
                M_{xy}R_{A_x}(G_x)G_y .
 \tag{GS6}
\]
Conditional on \(\mathcal B\), the family
\(\{R_{A_x}(G_x)G_y:x\ne y\}\) is pairwise orthogonal. Disjoint pairs
factor through a centered variable. Pairs sharing an endpoint also
factor through a centered variable, or through
\(E[R_A(G)G]=0\). In particular the reversed pair \((y,x)\) is
orthogonal, even when both entries of a skew matrix occur. Its squared
norm is \(v_\rho(A_x)\).

The only term in \(V_M\) that pairs with \(R_{A_x}(G_x)G_y\) is its
\((x,y)\) term, and
\[
 E_G[V_M R_{A_x}(G_x)G_y\mid\mathcal B]
       =\sqrt\rho\,M_{xy}v_\rho(A_x).
 \tag{GS7}
\]
Here \(E[\tanh(A+\sqrt\rho G)R_A(G)]=v_\rho(A)\) and
\(E[(A_y+\sqrt\rho G_y)G_y]=\sqrt\rho\). This checks both the
orientation and coefficient of the projection.

Let \(Q\) be any deterministic finite quadratic polynomial in finitely
many \(\phi\) and \(\psi=C\phi\) coordinates, and let
\(U=\sum_{x\in J}u_x(\phi_x)\) be any finite sum of square-integrable onsite
functions. Constants and linear terms are allowed. Conditional on
\(\mathcal B\), \(Q\) lies in the closed Gaussian chaoses of degree at
most two. Although a \(\psi_x\) uses infinitely many \(G\) coordinates,
\(C\) has summable rows and square-summable rows; finite-coordinate
approximations converge in every fixed Gaussian \(L^p\). Its quadratic
terms still belong to that closed degree-at-most-two space. Every
\(R_{A_x}(G_x)G_y\) has total degree at least three and is orthogonal to
that space. It is also orthogonal to every onsite term: if the term is
at \(x\), \(E G_y=0\); if at \(y\), \(E R_{A_x}=0\); all other cases
factor.

It follows that \(\mathcal P_M\) is the conditional orthogonal
projection of \(F=V_M+Q+U\) onto this finite orthogonal family. In particular
\[
\begin{split}
 E_G[\mathcal P_M^2\mid\mathcal B]
   &=\rho\sum_{x\ne y}|M_{xy}|^2v_\rho(A_x),\\
 \operatorname{Var}(F\mid\mathcal B)
   &\ge \rho\sum_{x\ne y}|M_{xy}|^2v_\rho(A_x),\\
 \boxed{\ \operatorname{Var}(F\mid\sigma)
   \ge \rho q_*\sum_{x\ne y}|M_{xy}|^2.\ }
\end{split}
\tag{GS8}
\]
The last step is conditional total variance over \(\zeta\), followed by
GS5. It holds for almost every original spin configuration. The
unconditional variance has the same lower bound. Taking global
\(L^2\) limits also preserves the unconditional distance lower bound
against the closure of this quadratic-plus-onsite class.

The projection \(\mathcal P_M\) itself depends on the chosen independent
Gaussian realization and the background \(\mathcal B\). It is an
analysis device on the joint coupling; it is not claimed to be a
function of \(\phi\) alone, nor an admissible physical counterterm.
Offsite nonlinear counterterms outside the specified class are not
excluded by GS8.

## 3. Apply the bound to the actual CW/FT geometric deformation

Fix \(0\ne v\in C_c^\infty(\mathbb R^3;\mathbb R^3)\), with the corrected
stencil of [trace-conformal-response.md, CW2–CW6](trace-conformal-response.md):
\[
\begin{split}
 u_{a,i}(z)&=v_i(z)-\frac{a^2}{24}\partial_i^2v_i(z),\\
 M_{x,x+e_i}&=\frac{u_{a,i}(a(x+e_i/2))}{2a},\qquad
 M_{x+e_i,x}=-M_{x,x+e_i},\\
 \omega_{a,x}&=\frac23(M1)_x,\quad
 D=\operatorname{diag}\omega_a,\quad
 \kappa=\frac32-\Delta,\quad K=M-\kappa D .
\end{split}
\tag{GS9}
\]
It is the same finite matrix at every real mesh \(a\). The exact finite
edge sum gives \(\operatorname{Tr}K=0\). No zero row sum is asserted.

Let \(H=[M,B]\), and let \(H_{\omega_a}\) be the actual trace matrix
CW14. For a finite symmetric \(L\) write
\[
 \mathcal Q_L=\tfrac12\{\psi^{\mathsf T}L\psi-\operatorname{Tr}(CL)\},
 \qquad L_{\rm tf}=H-H_{\omega_a},\qquad
 \mathcal Q_{\rm tf}=\mathcal Q_{L_{\rm tf}} .
 \tag{GS10}
\]
The CW27 score and Ward candidate are
\[
\begin{split}
 \mathcal A_K&=(C\phi-\tanh\phi)^{\mathsf T}K\phi-\operatorname{Tr}K,\\
 \mathcal J^{Z,\Delta}_a(v)&=Z\mathcal Q_{\rm tf}-\mathcal A_K .
\end{split}
\tag{GS11}
\]
CW/FT and the exact conditional action AC20 establish that
\(\mathcal A_K\) is the derivative at zero of the genuine positive
density of the finite linear pushforward \(\phi\mapsto e^{sK}\phi\).

The offsite nonlinear part of \(\mathcal A_K\) is \(-V_M\);
the rest is quadratic, constant, or the onsite function
\(\kappa\sum_x\omega_{a,x}\phi_x\tanh\phi_x\).
The offsite nonlinear part of \(\mathcal J\) is \(+V_M\).
All of \(Z\mathcal Q_{\rm tf}\) is in the allowed quadratic class.
Therefore GS8 gives, for every deterministic finite real \(Z\), even
if it is chosen separately for each mesh,
\[
\begin{split}
 \operatorname{Var}(\mathcal A_K\mid\sigma)&\ge \rho q_*\|M\|_{\rm HS}^2,\\
 \operatorname{Var}(\mathcal J^{Z,\Delta}_a(v)\mid\sigma)
                  &\ge \rho q_*\|M\|_{\rm HS}^2 .
\end{split}
\tag{GS12}
\]
Their conditional projections are respectively \(-\mathcal P_M\)
and \(+\mathcal P_M\). No choice of \(Z\) or of an additional
deterministic quadratic/onsite correction removes this lower bound.

Both orientations of every edge contribute to
\[
 \|M_a\|_{\rm HS}^2
 =\frac1{2a^2}\sum_{x,i}
       |u_{a,i}(a(x+e_i/2))|^2,\qquad
 a^5\|M_a\|_{\rm HS}^2\longrightarrow
             \tfrac12\int_{\mathbb R^3}|v(z)|^2\,dz>0 .
 \tag{GS13}
\]
This is an ordinary Riemann-sum limit for a uniformly compact smooth
family and holds over all real \(a\downarrow0\). In particular
the lower bound is \(c_v a^{-5}\) for all sufficiently small \(a\).
It does not use (M), a scaling limit, or a continuum stress.

## 4. A matching upper bound from the actual finite-action identity

For completeness an exact score second-moment formula supplies the
matching order without expanding spin correlations. Fix a mesh and a
finite active set \(I\) containing all rows and columns of \(K\).
The original conditional action is
\[
 S_I(z)=\tfrac12 z^{\mathsf T}C_{II}z+(c^{\rm out})^{\mathsf T}z
                         -\sum_{x\in I}\log(2\cosh z_x).
 \tag{GS14}
\]
Here \(C_{II}\) is the restriction of the infinite inverse; the exterior
linear coefficient is retained. Its quadratic confinement justifies
integration by parts, with polynomial moments, first conditionally on
the outside and then in the original law.

For a smooth finite vector field \(h\), its adjoint divergence is
\(\delta h=\nabla S_I\cdot h-\operatorname{div}h\). Two integrations by
parts give
\[
 E[(\delta h)^2\mid\phi_{I^c}]
 =E\!\left[h^{\mathsf T}(\nabla^2S_I)h+
       \sum_{i,j}(\partial_jh_i)(\partial_ih_j)
                      \,\middle|\,\phi_{I^c}\right].
 \tag{GS15}
\]
To verify the derivative order, begin with
\(E[(\delta h)^2]=E\sum_i h_i\partial_i(\delta h)\).
The differentiated \(\nabla S_I\) gives the Hessian term. Integrating
the remaining \(S_jh_i\partial_i h_j\) once in \(j\) gives
\((\partial_jh_i)(\partial_i h_j)+h_i\partial_{ji}h_j\);
the latter cancels the derivative of \(-\operatorname{div}h\).

Use \(h=K\phi\) on \(I\). Then \(\delta h=\mathcal A_K\),
\(E\mathcal A_K=0\), and
\[
 E\mathcal A_K^2
 =E\!\left[(K\phi)^{\mathsf T}
       (C-\operatorname{diag}\operatorname{sech}^2\phi)(K\phi)\right]
                                      +\operatorname{Tr}(K^2).
 \tag{GS16}
\]
The finite \(I\)-restriction is understood in the quadratic form.
The trace term is \(\operatorname{Tr}(K^2)\), which may be negative;
it is not \(\operatorname{Tr}(K^{\mathsf T}K)\).
The Hessian is bounded above by \(C\), and
\(E\phi_x^2\le\alpha^2+\lambda\). Every row of the actual \(K\) has at
most seven entries. Cauchy–Schwarz thus gives
\[
 E\mathcal A_K^2
 \le C_{\lambda,\beta}\sum_x\Big(\sum_y|K_{xy}|\Big)^2
                                      +\|K\|_{\rm HS}^2
 \le C_{\lambda,\beta}\|K\|_{\rm HS}^2
 \le C_{v,\Delta,\lambda,\beta}a^{-5}.
 \tag{GS17}
\]
The first inequality is an upper bound only; it does not posit a
positive Hessian or a log-concavity property.

To control the quadratic tensor piece, the entries of \(L_{\rm tf}\)
are uniformly bounded, have fixed finite range, and occur at
\(O_v(a^{-3})\) rows. This follows from the actual coefficient
differences in CW5 and the bounded \(\omega_a\); the \(a^{-1}\)
constant-flow part cancels in \([M,B]\). Moreover
\[
 S_{\rm tf}:=\tfrac12\sigma^{\mathsf T}L_{\rm tf}\sigma
            =T_a^0(E^a[v]),\qquad
 \mu S_{\rm tf}=0,\qquad \mu S_{\rm tf}^2\le C_v a^{-3}.
 \tag{GS18}
\]
The zero mean uses the same cubic state: the three diagonal means of
\(Q^0\) agree, the trace of \(E^a\) vanishes at each vertex, and each
off-diagonal mean is zero. The variance bound is precisely the already
proved ordinary traceless estimate D11; no scalar trace susceptibility
is invoked.

Expanding in the independent \(\eta=\psi-\sigma\sim N(0,C)\) gives
\[
 \mathcal Q_{\rm tf}
 =S_{\rm tf}+\sigma^{\mathsf T}L_{\rm tf}\eta+
     \tfrac12\{\eta^{\mathsf T}L_{\rm tf}\eta-\operatorname{Tr}(CL_{\rm tf})\}.
\]
The last two terms are conditionally centered and orthogonal, so
\[
 E\mathcal Q_{\rm tf}^2
 =\mu S_{\rm tf}^2+
   \mu[\sigma^{\mathsf T}L_{\rm tf}CL_{\rm tf}\sigma]
       +\tfrac12\operatorname{Tr}(CL_{\rm tf}CL_{\rm tf})
 \le C_v a^{-3}.
 \tag{GS19}
\]
For the middle term use \(\|C\|\sum_x(\sum_y|L_{xy}|)^2\);
for the last use \(\|C\|^2\|L\|_{\rm HS}^2/2\).
This includes all auxiliary quadratic fluctuations.

Combining GS12–GS19 proves, for \(|Z_a|\le Z_0<\infty\),
\[
\boxed{\begin{split}
 c_v a^{-5}&\le E\mathcal A_K^2\le C_v a^{-5},\\
 c_v a^{-5}&\le E(\mathcal J_a^{Z_a,\Delta}(v))^2
                                         \le C_{v,Z_0}a^{-5},\\
 \|a^{5/2}(\mathcal J_a^{Z_a,\Delta}(v)+\mathcal A_K)\|_2
                                         &\le C_v|Z_a|a .
\end{split}}
\tag{GS20}
\]
The \(\Delta,\lambda,\beta\) dependence of constants is fixed.
Both variables in the first two lines have zero unconditional mean.
For a fixed finite mesh the first line is the Fisher information of
the actual finite pushforward at time zero. No uniform finite-time
relative-entropy, total-variation lower bound, central limit theorem,
or critical mass gap is inferred from it.

## 5. The divergent projection has a vanishing characteristic response

First, \(E[\mathcal P_M\mid\mathcal B]=0\). Hence for every bounded
original-spin observable \(H(\sigma)\),
\[
 E[H(\sigma)\mathcal P_M]=0 .
 \tag{GS21}
\]
This exact statement also holds for bounded \(\mathcal B\)-measurable
multipliers. It concerns the analysis projection, not the full score.

For real Schwartz \(f\), write \(f_a(x)=f(ax)\) and keep the exact
auxiliary source
\[
 Y_a(f)=b_a f_a^{\mathsf T}C\phi,\qquad
 t_x=b_a\sqrt\rho\,(Cf_a)_x .
 \tag{GS22}
\]
Conditional on \(\mathcal B\), its random part is \(\sum_x t_xG_x\);
\(t\in\ell^2\), so the formula is well defined. For \(x\ne y\),
independence and the one-dimensional Gaussian derivative give
\[
 E_G[R_{A_x}(G_x)G_y e^{iY_a(f)}\mid\mathcal B]
 =e^{iY_{\mathcal B}}\,
   i t_y\,e^{-\frac12\sum_{z\ne x}t_z^2}
                    E_G[R_{A_x}(G_x)e^{it_xG_x}].
 \tag{GS23}
\]
Here \(Y_{\mathcal B}=b_a f_a^{\mathsf T}C A\); fixed-mesh Schwartz
summation and the existing inverse-kernel bounds justify its almost
sure definition. Approximation by finite source supports also proves
GS23 directly.

Because \(R_A\) annihilates \(1,G\),
\[
 |E[R_A(G)e^{itG}]|
 \le\tfrac12t^2 E[|R_A(G)|G^2]
 \le\tfrac{\sqrt3}{2}t^2 .
 \tag{GS24}
\]
The estimate is uniform in \(A,t\), uses \(\|R_A\|_2\le1\) and
\(EG^4=3\), and does not require small \(t\).
Thus for every \(\mathcal B\)-measurable \(H\) with \(|H|\le1\),
\[
 |E[H\mathcal P_M e^{iY_a(f)}]|
 \le C_\rho |b_a|^3
        \sum_{x\ne y}|M_{xy}|\,|(Cf_a)_x|^2|(Cf_a)_y| .
 \tag{GS25}
\]
For the actual stencil GS9, \(\sum_{x,y}|M_{xy}|\le C_v a^{-4}\).
The \(\ell^1\) kernel norm of \(C\) bounds \(\|Cf_a\|_\infty\) uniformly.
Consequently
\[
 \boxed{\quad
 |E[H\mathcal P_{M_a(v)}e^{iY_a(f)}]|
       \le C_{v,f,\lambda,\beta}|b_a|^3a^{-4}
       =O(a^{5-3\Delta})\longrightarrow0 .
 \quad}
 \tag{GS26}
\]
This bound is uniform over bounded families in the indicated source
seminorms and needs no original moment premise (M).
Multiplying by the usual Gaussian deconvolution
\(e^{q_a^G(f)/2}\) leaves the vanishing bound, because
\(q_a^G(f)=O(b_a^2a^{-3})\to0\) in the required range.

There is no contradiction between GS20 and GS26.
The former is an ordinary norm at a microscopic density tangent;
the latter tests a particular orthogonal component against a smooth
macroscopic phase. Estimating the complete \(\mathcal J\) by
Cauchy–Schwarz at its ordinary norm would discard this cancellation.
The residual \(\mathcal J-\mathcal P_M\) has not been bounded in the
required weak topology; it contains further nonlinear sectors.

## 6. Failure record, provenance, and next estimate

The following attempted shortcut is ruled out: select \(Z\) or add
quadratic and onsite auxiliary corrections so that the complete
geometric Ward score tends to zero in ordinary \(L^2\). GS12 already
precludes it for every nonzero fixed \(v\), even before a critical
correlation estimate is used. This does not rule out a weak Ward theorem,
an offsite nonlinear improvement, or a different construction of the
physical stress.

The matching large score norm also explains why a crude density
\(L^2\) estimate is not a free consequence of exact finite deformation.
It does not by itself disprove any particular finite-time density
bound: the order of time and mesh limits would require separate control.

The next relevant estimate remains weak cancellation of the **complete**
CW insertion, with a common finite nonzero \(Z_T\), followed by the
separate signed conformal connecting-region estimate. GS26 pays only
one explicitly identified auxiliary-noise sector. Scalar trace OS,
the original normalization premise (M), the non-Gaussian field limit,
and complete special-conformal covariance remain open.

At the read baseline c7096116896b587e2d19d4882a231cc704618627,
the following previously reviewed inputs were used:

- G1–G5 and AC19/AC20: the exact original HS coupling, locality of the
  inverse kernel, onsite residual method, and full conditional action.
  Their own sources credit the earlier exact lift of peer unit 3.3.5;
  this note does not claim that construction anew.
- CW1–CW16 and CW24–CW28: the actual \(Q^0\), corrected full-strain
  matrix, trace subtraction, geometric score and complete residual.
- D11: the same original traceless-tensor ordinary variance bound.

Root had read/reviewed these manuscripts in their original batches;
this batch read AC §3 and the conditional action, CW's definitions,
trace matrices and complete score formulas again at their actual text.
No new external theorem is adopted for the projection or the
integration-by-parts covariance; their proofs are displayed here.
The literature screen did not supply an additional result used in GS.

No numerical checker is needed for this Gaussian conditional argument.
The nonauthor review should verify ordered-pair orthogonality including
reversed pairs, the uniform-in-\(\sigma\) lower bound, the nonlocal
quadratic-chaos scope, the \(\operatorname{Tr}(K^2)\) sign, all three
powers in GS20/GS26, and the distinction between the projection and
the complete physical Ward insertion.

