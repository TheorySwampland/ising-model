# Complete Gaussian-noise remainder against smooth cylinder tests

Unit **Ising 3.3.10**, batch 08. Author: root / Lacia.
Date: 2026-10-09 UTC. Status: GC1–GC26 passed the complete
[nonauthor review](review-gaussian-cylinder-response.md) by
/root/conditional_ward. The author read the review in full.
The requested clarification that \(Z_a\) is deterministic and real was
incorporated and read back; no mathematical correction was required.
The full original critical Ising scaling-limit problem remains open.

## 0. Result and scope

The complete conditional Gaussian component of degree at least two of
the actual CW Ward insertion has a vanishing pairing with every fixed
smooth cylinder function whose first two derivatives are bounded.
This includes arbitrary bounded original-spin multipliers and does not
require the spin moment premise (M). Its conditional variance nevertheless
has order \(a^{-5}\), uniformly in the original spin configuration, for
each fixed nonzero compact vector field.

The object removed is an orthogonal component in the **original joint
Ising/Gaussian coupling**. It is not a newly defined physical stress or
an admissible counterterm depending only on the auxiliary field.
The degree-zero and degree-one response remains. In particular this
result does not prove full weak Ward cancellation.

The exponential version with exact removal of the total Gaussian source
factor is developed independently in
[conditional-gaussian-ward.md](conditional-gaussian-ward.md).
The present argument supplies a broader test class and an exact covariance
interpolation formula. Gaussian smoothing of the low-degree terms is
kept explicitly.

## 1. Actual model, matrices, and conditional projection

Use precisely the original zero-field critical free NN state \(\mu\).
Fix \(\lambda>6\beta\), where \(\beta=\beta_c\), and the already established
exact lift
\[
 B=\lambda I+\beta N,\quad C=B^{-1},\quad
 \phi=m+\xi,\quad m=B\sigma,\quad
 \xi\sim N(0,B)\ \hbox{independent of }\sigma,\quad
 \psi=C\phi=\sigma+C\xi .
 \tag{GC1}
\]
The Neumann series gives a summable convolution kernel for \(C\), with
\[
 \|C\|_{\ell^\infty\to\ell^\infty},
 \ \|C\|_{\ell^2\to\ell^2}\le(\lambda-6\beta)^{-1},
 \qquad |m_x|\le\lambda+6\beta=:\alpha .
 \tag{GC2}
\]
The same fixed \(\lambda\) is used at every mesh.

For \(v\in C_c^\infty(\mathbb R^3;\mathbb R^3)\), take the actual
fourth-order corrected edge stencil of CW2–CW6:
\[
 \begin{split}
 u_{a,i}(z)&=v_i(z)-a^2\partial_i^2v_i(z)/24,\\
 M_{x,x+e_i}&=u_{a,i}(a(x+e_i/2))/(2a),\qquad M^T=-M,\\
 \omega_{a,x}&=\tfrac23(M1)_x,\quad
 D=\operatorname{diag}\omega_a,\quad
 \kappa=\tfrac32-\Delta,\quad K=M-\kappa D .
 \end{split}
 \tag{GC3}
\]
Let \(L=L_{\rm tf}=[M,B]-H_{\omega_a}\), where the actual trace matrix is
\[
 H_{\omega_a}=\frac{\beta}{2}\sum_i
      (D_i^\ell)^T\operatorname{diag}\omega_a\,D_i^\ell,\qquad
 (D_i^\ell f)(x)=f(x+e_i)-f(x-e_i).
 \tag{GC4}
\]
There is no factor \(a^{-1}\) in \(D_i^\ell\). The candidate insertion is
\[
 \mathcal Q_L=\tfrac12\{\psi^TL\psi-\operatorname{Tr}(CL)\},\quad
 \mathcal A_K=(\psi-\tanh\phi)^TK\phi-\operatorname{Tr}K,\quad
 J=Z_a\mathcal Q_L-\mathcal A_K,\qquad |Z_a|\le Z_0.
 \tag{GC5}
\]
These are the original CW/FT objects. Each \(K,L\) has finite support at
a fixed mesh; \(C\) is the infinite inverse, not a finite-box inverse.
The coefficient \(Z_a\) is deterministic and real, as in CW.

Condition on the whole original spin configuration. Let
\[
 J_0=E_\xi J,\qquad \ell=E_\xi\nabla_\phi J,\qquad
 P_1J=\ell^T\xi,\qquad
 R=J-J_0-P_1J .
 \tag{GC6}
\]
All gradients have square-summable coefficients. Gaussian integration
by parts gives
\[
 E_\xi[J\,\xi^Th]=\ell^TBh
       =E_\xi[(\ell^T\xi)(\xi^Th)]\qquad(h\in\ell^2).
 \tag{GC7}
\]
Thus \(J_0+P_1J\) is exactly the orthogonal projection onto conditional
Gaussian degree zero and one, and \(R\) is the entire remaining component.
In particular \(E_\xi R=0\). The projection coefficients depend on
\(\sigma\); neither the projection nor \(R\) is asserted to be
\(\phi\)-measurable.

For fixed \(a\), \(J\) is a smooth function of finitely many Gaussian
linear forms: the finitely many \(\phi_x,\psi_x\) used in GC5.
Adjoining finitely many source forms still gives a finite-dimensional
Gaussian space. A nonredundant orthonormal basis of that space justifies
all integration by parts below even if the displayed list of forms is
linearly dependent. Equivalently, summable-kernel finite-coordinate
approximations converge in each required Gaussian Sobolev norm.

## 2. Second-order covariance interpolation

Here is the precise Gaussian identity needed. For the moment condition
on a fixed \(\sigma\). Take \(r\) real sources \(f_p^a\in\ell^1\),
also in \(\ell^2\), and set
\[
 X_p=b_a\sum_x\sigma_x f_p^a(x),\qquad
 W_p(\xi)=b_a(f_p^a)^TC\xi,\qquad Y_p=X_p+W_p.
 \tag{GC8}
\]
The application is \(f_p^a(x)=f_p(ax)\), \(f_p\in\mathcal S(\mathbb R^3)\).
Write \(D_fJ\) for the derivative under \(\phi\mapsto\phi+\varepsilon f\).
Take \(F\in C_b^2(\mathbb R^r;\mathbb C)\).
With an independent copy \(\xi'\), put
\[
 \xi_t=t\xi+\sqrt{1-t^2}\xi',\quad 0\le t\le1,\qquad
 \mathcal H(t)=E_{\xi,\xi'}[J(\xi)F(X+W(\xi_t))].
 \tag{GC9}
\]
For \(0\le t<1\), covariance differentiation gives
\[
 \begin{split}
 \mathcal H'(t)
 &=b_a\sum_p E[(D_{f_p^a}J)(\xi)\,
                         \partial_pF(X+W(\xi_t))],\\
 \mathcal H''(t)
 &=b_a^2\sum_{p,q}E[(D_{f_p^a}D_{f_q^a}J)(\xi)\,
                         \partial_{pq}F(X+W(\xi_t))].
 \end{split}
 \tag{GC10}
\]
There is no \(1/2\) in these cross-covariance derivatives. To verify this
directly in a finite orthonormal Gaussian basis, the covariance of the
two copies is \(tI\). The derivative of its joint density is
\(\sum_j\partial_{z_j}\partial_{z'_j}\) of that density: Fourier
transformation gives \(-\sum_j k_jk'_j\) on both sides.
Two integrations by parts give the first formula. Applying the same
identity once more gives the second. In the original coordinates each
source derivative contracts \(B(Cf_p^a)=f_p^a\), yielding exactly GC10.

One can first use smooth compact cutoffs and a smooth approximation of
\(F\). The actual \(J\) and its derivatives have polynomial growth in the
finite Gaussian forms; \(F\), its first derivatives and its second
derivatives are bounded. Gaussian domination removes the cutoffs.
Mollification converges on compact sets, with uniform derivative bounds,
and Gaussian tails remove the remaining restriction. This proves GC10
for the stated \(C_b^2\) class.

At \(t=0\),
\[
 \mathcal H(0)=J_0 E_\xi F(X+W),\qquad
 \mathcal H'(0)=b_a\sum_p(\ell^Tf_p^a)
                           E_\xi\partial_pF(X+W).
 \tag{GC11}
\]
A separate first Gaussian integration by parts shows that the second
term is exactly \(E_\xi[(P_1J)F(X+W)]\). Therefore
\[
 \boxed{\ 
 E_\xi[R F(Y)]
 =b_a^2\sum_{p,q}\int_0^1(1-t)
 E_{\xi,\xi'}[(D_{f_p^a}D_{f_q^a}J)(\xi)
                 \partial_{pq}F(X+W(\xi_t))]\,dt .
 \ }
 \tag{GC12}
\]
The Hessian bound below is independent of \(t\). Hence the integral is
absolutely convergent up to \(t=1\). The coupling in GC9 and dominated
convergence give \(\mathcal H(t)\to\mathcal H(1)\).
Taylor's integral formula on \([0,s]\), followed by \(s\uparrow1\),
proves GC12 without differentiating a degenerate density at \(t=1\).

This is a second-order Price/Mehler covariance formula. The limited
classical input has also been checked against Voigtlaender's published
Theorem 1 and its Fourier proof; the proof required here is displayed
above. The general distribution-valued theorem and its other applications
are not assumptions about the Ising field.

## 3. The complete actual Hessian costs only the coefficient mass

For any deterministic real \(f,g\), direct differentiation gives
\[
 D_fD_g\mathcal Q_L=f^TCLCg
 \tag{GC13}
\]
and
\[
 \begin{split}
 D_fD_g\mathcal A_K
 ={}&(Cf)^TKg+(Cg)^TKf\\
 &-\sum_x\big\{
  \tanh''(\phi_x)f_xg_x(K\phi)_x
  +\tanh'(\phi_x)[f_x(Kg)_x+g_x(Kf)_x]\big\}.
 \end{split}
 \tag{GC14}
\]
Both quadratic cross terms must be retained when \(K\) is compressible.
The trace constants have zero derivatives.

For a finite matrix \(A\), let \(|A|_1=\sum_{x,y}|A_{xy}|\).
Uniformly in the entire original spin configuration,
\(E_\xi|\phi_y|\le\alpha+\sqrt\lambda\).
Since \(\tanh'\) and \(\tanh''\) are bounded, GC2 and GC13–GC14 imply
\[
 \boxed{\
 \sup_\sigma E_\xi|D_fD_gJ|
 \le C_{\lambda,\beta}\|f\|_\infty\|g\|_\infty
                    (|K|_1+|Z_a|\,|L|_1).
 \ }
 \tag{GC15}
\]
For example the nonlinear first term costs
\[
 \sum_x|f_xg_x|E_\xi|(K\phi)_x|
 \le(\alpha+\sqrt\lambda)\|f\|_\infty\|g\|_\infty |K|_1.
\]
The terms with \(Kf\) or \(Kg\) obey the same estimate. The quadratic
\(C\)-legs use its summable rows. No spin correlation, inverse spin
covariance, or derivative of a macroscopic test is needed in this bound.

For the actual stencil and every \(0<a\le1\),
\[
 |K|_1\le C_v a^{-4},\quad |L|_1\le C_v a^{-3},\quad
 \|K\|_{\rm HS}^2\le C_v a^{-5},\quad
 \|L\|_{\rm HS}^2\le C_v a^{-3}.
 \tag{GC16}
\]
Here \(K\) has at most seven entries in every row and column,
\(|M_{xy}|\le C_v/a\), and \(\omega_a=O_v(1)\).
For \(L\), the constant-flow \(a^{-1}\) terms cancel in \([M,B]\);
the remaining entries are bounded differences of smooth edge profiles.
The trace matrix in GC4 also has uniformly bounded entries and fixed
range. All active rows lie in a fixed physical compact collar and
number \(O_v(a^{-3})\). These facts prove each estimate in GC16.

Combining GC12–GC16 gives the main bound. For any measurable
\(H_a(\sigma)\) with \(|H_a|\le1\),
\[
 \boxed{\ 
 |E[H_a R F(Y_a(f_1),\ldots,Y_a(f_r))]|
 \le C_{v,\lambda,\beta,\Delta,Z_0}|b_a|^2a^{-4}
       \sum_{p,q}\|f_p\|_\infty\|f_q\|_\infty
                                      \|\partial_{pq}F\|_\infty .
 \ }
 \tag{GC17}
\]
The \(1/2=\int_0^1(1-t)\,dt\) is absorbed into \(C\).
The bound is uniform over arbitrary bounded original-spin records;
records depending on the auxiliary Gaussian noise are not included.
For \(b_a=c a^{3-\Delta}\), \(1/2<\Delta<1\),
\[
 |b_a|^2a^{-4}=c^2a^{2-2\Delta}\longrightarrow0 .
 \tag{GC18}
\]
The actual rate only uses \(\Delta<1\); no new exponent is inferred.
No (M), limit law, positivity of \(Z_a\), or nonzero Ward amplitude
has been assumed.

The argument even covers mesh-dependent \(\ell^1\) source arrays whose
supremum norms remain bounded. This is a statement about their tested
noise remainder, not about convergence or tightness of their spin fields.
For fixed Schwartz sources, all source sums in GC8 are legitimate at
each real mesh.

## 4. This same complete remainder still has conditional variance \(a^{-5}\)

The lower bound follows from the **same** independent-noise construction
and ordered-pair projection proved in GS1–GS13. Choose
\(0<\rho<\lambda-6\beta\), write
\(\xi=\sqrt\rho\,G+\zeta\), and condition further on
\(\mathcal B=(\sigma,\zeta)\). With the notation of GS4–GS7,
\[
 \mathcal P_M=\sqrt\rho\sum_{x\ne y}M_{xy}R_{A_x}(G_x)G_y,\qquad
 E_G\mathcal P_M^2
     =\rho\sum_{x\ne y}|M_{xy}|^2v_\rho(A_x).
 \tag{GC19}
\]
It is the projection of \(J\) onto that orthogonal family.
Conditional on \(\mathcal B\), \(J_0+\ell^T\xi\) is constant plus linear
in \(G\). It has zero projection onto every
\(R_{A_x}(G_x)G_y\), whose total Gaussian degree is at least three.
Thus \(R\) has exactly the same projection \(\mathcal P_M\).
GS5 gives a fixed \(q_*>0\), uniformly in \(\sigma\), after averaging
over \(\zeta\). Consequently
\[
 E_\xi[R^2\mid\sigma]\ge\rho q_*\|M\|_{\rm HS}^2.
 \tag{GC20}
\]
This argument does not identify the two different conditional Gaussian
decompositions; it uses the displayed linearity after the second
conditioning. That distinction is essential.

A matching **conditional** upper bound can be proved without an
original-spin stress variance estimate. The gradient formulas are
\[
 \nabla_\phi\mathcal Q_L=CL\psi,\qquad
 \nabla_\phi\mathcal A_K
 =CK\phi+K^T(\psi-\tanh\phi)
                  -\operatorname{diag}(\tanh'\phi)K\phi.
 \tag{GC21}
\]
Uniformly in \(\sigma\),
\[
 E_\xi\phi_x^2\le\alpha^2+\lambda,\qquad
 E_\xi\psi_x^2=1+C_{xx}\le1+\|C\|.
\]
Finite row/column degrees, GC2, and Cauchy–Schwarz give
\[
 \sup_\sigma E_\xi\|\nabla_\phi J\|_{\ell^2}^2
 \le C_{\lambda,\beta}
       \{\|K\|_{\rm HS}^2+Z_a^2\|L\|_{\rm HS}^2\}.
 \tag{GC22}
\]
For clarity, the \(K^T\) term is bounded column by column using at most
seven summands and the uniform one-site second moment of
\(\psi_x-\tanh\phi_x\). The \(CK\phi\) term uses the \(\ell^2\) operator
norm of \(C\), followed by the corresponding row estimate. The \(L\)
term uses its fixed range in the same way.

First-order covariance interpolation applied to \(J\) with itself gives
the conditional Gaussian Poincaré bound
\[
 \operatorname{Var}_\xi J
 =\int_0^1E[(\nabla J)(\xi)^TB(\nabla J)(\xi_t)]\,dt
 \le\|B\|\,E_\xi\|\nabla J\|_2^2 .
 \tag{GC23}
\]
The equality follows from the same density differentiation proof as
GC10. Its upper bound uses Cauchy–Schwarz and the identical two
Gaussian marginals, not any convexity of the auxiliary Ising action.
Orthogonal projection gives \(E_\xi R^2\le\operatorname{Var}_\xi J\).

For every fixed nonzero \(v\), the exact all-real-mesh Riemann sum is
\[
 a^5\|M_a\|_{\rm HS}^2
 \longrightarrow\tfrac12\int_{\mathbb R^3}|v|^2>0 .
\]
Together with GC16 and GC20–GC23 it proves, for sufficiently small \(a\),
\[
 \boxed{\quad
 c_v a^{-5}\le E_\xi[R^2\mid\sigma]\le C_{v,Z_0}a^{-5}
 \quad\hbox{uniformly in }\sigma .
 \quad}
 \tag{GC24}
\]
This strengthens the scope of the old strong-fluctuation diagnostic:
the entire conditionally high-degree remainder, after removing all
degree-zero and degree-one terms, still carries that fluctuation.
The original GS attribution and its proof are used for the lower
projection; GC21–GC23 give the additional uniform conditional upper
bound.

## 5. What remains after the removal

Define the finite Gaussian covariance matrix
\[
 Q_{pq}=b_a^2(f_p^a)^TCf_q^a,\qquad
 (\mathsf P_QF)(x)=E_{Z\sim N(0,Q)}F(x+Z).
 \tag{GC25}
\]
The matrix can be singular; no inverse is taken.
Let \(J_1(f)=\ell^Tf\).
GC6, GC11 and one Gaussian integration by parts yield
\[
 \begin{split}
 E[H_aJ F(Y)]
 =\mu\!\left[H_a\left\{
 J_0\,(\mathsf P_QF)(X)
 +b_a\sum_pJ_1(f_p^a)(\mathsf P_Q\partial_pF)(X)
 \right\}\right]+\mathcal E_a,\\
 |\mathcal E_a|\le\hbox{the right side of GC17}.
 \end{split}
 \tag{GC26}
\]
This is the usable general-cylinder reduction. It explicitly keeps the
Gaussian smoothing of the low-degree terms. Although
\(Q_{pq}=O(b_a^2a^{-3})\to0\) for sampled Schwartz sources, multiplying a
crude smoothing error by an unbounded microscopic \(J_0\) or \(J_1\)
need not give a vanishing bound. GC26 therefore does not silently
replace \(\mathsf P_QF\) by \(F\).

For \(F(x)=\exp(i\sum_p t_px_p)\), the heat factor is explicit and
can be divided out. The exact local source transform in CG supplies
the resulting original-spin formula. For general \(C_b^2\), an inverse
heat operator is neither assumed bounded nor applied.

There is also no conclusion that the spin limit is Gaussian. The
Gaussian variables here were auxiliary from GC1, and \(J_0,J_1\)
retain nonlinear dependence on the original interacting spins.
The low-degree weak response, a common finite nonzero \(Z_T\), and the
signed SCT connecting-region estimate remain separate missing inputs.

## 6. Provenance, failures, and review targets

The actual lift, \(C\)-kernel estimates, corrected stencil, trace matrix,
and candidate insertion are existing G/AC/CW/FT results of this unit.
Their original sources and nonauthor reviews retain their attribution.
Root re-read GS in full and CW1–CW14 in the current batch; definitions
beyond that use the previously reviewed same CW/FT interfaces.
No different Ising state or continuum field theory was substituted.

The covariance-differentiation identity was checked against Felix
Voigtlaender, *A General Version of Price's Theorem*, Journal of
Theoretical Probability 34 (2021), 1474–1485,
[DOI 10.1007/s10959-020-01017-w](https://doi.org/10.1007/s10959-020-01017-w).
Root read the publisher's Theorem 1, Corollary 1, and the Fourier proof
in §4. The attempted arXiv v2 PDF fetch failed with DisabledError.
The classical interpolation formula is credited to this established
method, while GC13–GC26 concern the actual Ising deformation. The
needed smooth-function case is proved here, with the singular endpoint
handled by the explicit coupling. No claim of reading Price's 1958
paper, McMahon's 1964 paper, or the cited textbooks is made.

Failed shortcut: estimate \(R\) by its ordinary norm and a global
Taylor error in the full source noise. The source variance is
\(O(b_a^2a^{-3})\), whereas \(\|R\|_2\asymp a^{-5/2}\);
that route loses the local source contractions and does not pay the
target window. GC12 instead pairs the Hessian of the complete score
with the actual source directions, costing \(|K|_1=O(a^{-4})\).

The nonauthor review should check the conditional projection with
correlated \(B\), the absence of a \(1/2\) in GC10, the \(t=1\) endpoint,
all terms of the actual Hessian, uniformity in \(\sigma\), the two
different Gaussian conditionings in the lower bound, and preservation
of the smoothing and first-degree terms in GC26.
No numerical checker is needed for this analytic Gaussian argument.
