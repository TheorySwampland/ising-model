# An amplitude score and the conformal contact action

**Unit:** Ising 3.3.7. **Batch:** 006. **Author:** root.  
**Date:** 2026-10-09 UTC. **Snapshot:** 4c5ab3950fe35f0e3679c61fe2e936183966ab2c.  
**Status:** complete mathematical draft, independent review pending. The original non-Gaussian conformal-limit problem remains open.

## 1. Outcome and distinction

The approved lattice-ward manuscript constructs the translation contact from the exact one-spin conditional score. Its contact does not contain the primary weight. The new scalar score below supplies the missing amplitude action with a smaller Boolean error. Combined with the translation score, it realizes the infinitesimal primary contact formula, including the dilation and special-conformal source operators, for any freely chosen weight.

This freedom is a substantive boundary: the formula does not establish a symmetry of the original law, determine a scaling dimension, or construct a metric stress tensor. The unrenormalized insertion retains nondegenerate diverging contact noise. Moreover, the tempting interpretation that all conditional magnetizations can be simultaneously rescaled by this local score is incompatible with any joint spin law, already at first order on two neighboring cubic stars.

All state-dependent statements use the specified infinite-volume critical free, zero-field, unit nearest-neighbor Ising state on the full cubic lattice. The conditional algebra, variance coercivity and finite compatibility obstruction hold at every finite positive inverse temperature, in the stated zero-field nearest-neighbor specification. Nothing is inferred from another unit's unpublished theorem.

## 2. A local amplitude score

Write, as in lattice-ward.md,
\[
 m_x=\tanh\!\left(\beta\sum_{y\sim x}\sigma_y\right),\qquad
 v_x=1-m_x^2,\qquad
 \eta_x=\sigma_x-m_x,\qquad
 s_x=\eta_x/v_x.
 \tag{AC1}
\]
Let \(\delta_xF=(F(\sigma^{x,+})-F(\sigma^{x,-}))/2\), and put
\[
 \boxed{\tau_x=m_xs_x=1-\sigma_xs_x.}
 \tag{AC2}
\]
The coefficient \(m_x\) is independent of \(\sigma_x\). The exact conditional law therefore gives
\[
 E[\tau_xF]=E[m_x\delta_xF],\qquad E\tau_x=0.
 \tag{AC3}
\]
In particular \(\tau_x\) is orthogonal to every integrable observation measurable without spin \(x\). It is even under global spin reversal and depends only on the closed nearest-neighbor star.

There is a precise one-site statistical interpretation. Keeping the outside configuration fixed, the normalized binary family
\[
 p_{x,\varepsilon}(\sigma_x\mid\sigma_{x^c})
       =\tfrac12(1+\sigma_x e^\varepsilon m_x)
 \tag{AC4}
\]
exists for all sufficiently small \(|\varepsilon|\), uniformly in the outside pattern at fixed finite \(\beta\). Its logarithmic derivative at zero is \(\tau_x\). Section 5 shows why these separately normalized conditional families do not fit together into a joint model when imposed at every site.

Fix \(c>0\) and \(1/2<\Delta<1\), without assuming they are the unknown constants in a proved scaling limit. Use exactly the target-type spin smearing
\[
 \Phi_a(f)=ca^{3-\Delta}\sum_xf(ax)\sigma_x,\qquad 0<a\le1.
 \tag{AC5}
\]
For real Schwartz \(g\), the amplitude insertion is the well-defined fixed-mesh random variable
\[
 T_a(g)=\sum_xg(ax)\tau_x.
 \tag{AC6}
\]
Every such sum is absolutely convergent at a fixed mesh; no uniform operator bound as \(a\to0\) is asserted.

### Proposition AC1: amplitude contact

For real Schwartz \(f_1,\ldots,f_n,g\), \(U_a=(\Phi_a(f_1),\ldots,\Phi_a(f_n))\), and \(F\in C_b^2(\mathbb R^n)\),
\[
 \boxed{
 E[T_a(g)F(U_a)]
 =\sum_iE[\Phi_a(gf_i)\partial_iF(U_a)]
       +O(a^{3-2\Delta}).
 }
 \tag{AC7}
\]
The constant depends only on the fixed tests, \(c,\beta,n\) and the Hessian bound of \(F\), and is uniform over all real meshes. The estimate itself is valid for any fixed \(\Delta<3/2\), with the displayed error exponent.

**Proof.** Set \(d_{x,i}=ca^{3-\Delta}f_i(ax)\). The endpoint chord gives, at either realized endpoint,
\[
 \delta_xF(U_a)=d_x\cdot\nabla F(U_a)+R_x,\qquad
 |R_x|\le \|D^2F\|_\infty |d_x|^2.
 \tag{AC8}
\]
Insert this in AC3, multiply by \(g(ax)\), and sum. Since \(|m_x|\le1\), the error is bounded by a constant times
\[
 \sum_x|g(ax)||d_x|^2=O(a^{3-2\Delta}).
 \tag{AC9}
\]
In the main term replace \(m_x\) by \(\sigma_x-\eta_x\). The \(\sigma_x\) term is the right side of AC7. For each remaining term use the exact identity
\[
 E[\eta_x\partial_iF(U_a)]
       =E[v_x\delta_x(\partial_iF(U_a))],\qquad
 |\delta_x(\partial_iF(U_a))|
       \le\|D^2F\|_\infty|d_x|.
 \tag{AC10}
\]
Summing \(|g||d_{x,i}||d_x|\) costs at most
\(\sqrt n\sum_x|g||d_x|^2\) times the Hessian bound. This proves AC7. All interchanges hold first at fixed absolutely summable sources; Schwartz Riemann-sum bounds are uniform in real \(a\). No variance or limiting-field assumption entered. \(\square\)

An exact quadratic instance is useful for checking the normalization. For any fixed real \(\ell^1\) source \(b\), \(Y_b=\sum_xb_x\sigma_x\), and real \(\ell^1\) weight \(h\),
\[
 E\!\left[\left(\sum_xh_x\tau_x\right)Y_b^2\right]
 =2\sum_xh_xb_x(Gb)_x-2\sum_xh_xb_x^2.
 \tag{AC11}
\]
Indeed only one occurrence of spin \(x\) contributes in AC3; the repeated pair \(\sigma_x^2\) is constant. Equivalently
\(E[\eta_x\sigma_y]=v_0^{\rm av}\mathbf1_{x=y}\), but the direct contact computation avoids needing its value. For \(h\equiv1\) the summed identity also makes sense whenever the right-hand sums converge, although the unweighted random sum of \(\tau_x\) is not defined by this observation.

## 3. The primary contact for an arbitrary chosen weight

Retain the approved displacement score
\[
 A_j(x)=\frac{\sigma_{x+e_j}-\sigma_{x-e_j}}2,\quad
 \rho_j(x)=s_xA_j(x),\quad
 Q_a(v)=a^{-1}\sum_{x,j}v_j(ax)\rho_j(x).
 \tag{AC12}
\]
For a Schwartz vector field \(v\), let \(\vartheta\in\mathbb R\) be an arbitrary fixed number and define
\[
 \boxed{
 {\cal Q}^{(\vartheta)}_a(v)
       =Q_a(v)+\frac{\vartheta}{3}T_a(\operatorname{div}v).
 }
 \tag{AC13}
\]
The smearing exponent \(\Delta\) and the contact weight \(\vartheta\) are separate parameters. Choosing \(\vartheta=\Delta\) gives the intended primary weight, but the conditional construction does not single out that choice.

Define the first-order source operator
\[
 {\cal T}^{(\vartheta)}_v f
   =v\cdot\nabla f+
                (1-\vartheta/3)(\operatorname{div}v)f.
 \tag{AC14}
\]

### Theorem AC2: full infinitesimal primary contact

For the fixed tests and \(F\) of Proposition AC1,
\[
 \boxed{
 E[{\cal Q}^{(\vartheta)}_a(v)F(U_a)]
  =-\sum_i E[
       \Phi_a({\cal T}^{(\vartheta)}_v f_i)
       \partial_iF(U_a)]
       +O(a^{2-2\Delta}).
 }
 \tag{AC15}
\]
The bound is uniform over all real \(0<a\le1\), and over \(\vartheta\) in a fixed compact set. It does not assert that either side tends to zero.

**Proof.** The complete approved lattice-ward theorem LW2/LW31–33 gives
\[
 E[Q_a(v)F(U_a)]
   =-\sum_i E\!\left[
       \Phi_a\!\left(\sum_jD_j^a(v_jf_i)\right)
       \partial_iF(U_a)\right]+O(a^{2-2\Delta}),
 \tag{AC16}
\]
where \(D_j^ah(u)=[h(u+ae_j)-h(u-ae_j)]/(2a)\).
Its error is obtained directly by multiplying AC8 by \(a^{-1}A_j(x)v_j(ax)\); it uses \(|A_j|\le1\). Exact lattice summation by parts supplies the displayed finite difference.

Combine AC16 with AC7 at \(g=\operatorname{div}v\). It remains to replace the finite difference by the ordinary derivative. The already approved MMS and infrared estimates imply
\[
 G(z)\le C(1+|z|_\infty)^{-1},\qquad
 \|\Phi_a(h)\|_2\le C a^{1/2-\Delta}{\cal N}(h),
 \tag{AC17}
\]
for a fixed continuous Schwartz seminorm \({\cal N}\).
For clarity, the second bound can be obtained without any continuum assumption. For a Schwartz majorant of \(|h(a\cdot)|\), split the convolution with \((1+|z|_\infty)^{-1}\) at radius \(a^{-1}\). The near part is at most \(Ca^{-2}\|h\|_\infty\); the far part is at most \(a\sum_y|h(ay)|\le Ca^{-2}{\cal N}(h)\). The outer source sum is at most \(Ca^{-3}{\cal N}(h)\). Multiplication by \(c^2a^{6-2\Delta}\) gives the squared bound. The first bound follows by averaging the MMS inequality inside a cube of radius \(\lfloor |z|_\infty/3\rfloor\) and applying \(\chi_R\le CR^2\).

Taylor's integral formula gives
\[
 {\cal N}(D_j^ah-\partial_jh)
       \le C_h a^2
 \tag{AC18}
\]
uniformly for real meshes. Thus its contribution to AC16 is
\(O(a^{5/2-\Delta})\|\nabla F\|_\infty\).
Together with the amplitude error \(O(a^{3-2\Delta})\), this is bounded by \(O(a^{2-2\Delta})\) for \(1/2<\Delta<1\). Combining the derivative and divergence terms yields AC14–15. \(\square\)

## 4. Dilation and special conformal transformation

The source operators in AC14 have the following forms:

| Vector field \(v(u)\) | \({\cal T}^{(\vartheta)}_v f\) |
| --- | --- |
| Translation \(b\) | \(b\cdot\nabla f\) |
| Rotation \(Bu\), \(B^{\mathsf T}=-B\) | \((Bu)\cdot\nabla f\) |
| Dilation \(u\) | \(u\cdot\nabla f+(3-\vartheta)f\) |
| Special conformal \(2(b\cdot u)u-|u|^2b\) | \([2(b\cdot u)u-|u|^2b]\cdot\nabla f+2(3-\vartheta)(b\cdot u)f\) |

These are direct differentiations: the last divergence is \(6b\cdot u\).
The differential source operators obey
\[
 [{\cal T}^{(\vartheta)}_v,
       {\cal T}^{(\vartheta)}_w]
       ={\cal T}^{(\vartheta)}_{[v,w]},
 \quad [v,w]=v\cdot\nabla w-w\cdot\nabla v.
 \tag{AC19}
\]
Expanding the two first-order operators proves this from
\(\operatorname{div}[v,w]
 =v\cdot\nabla\operatorname{div}w
  -w\cdot\nabla\operatorname{div}v\).
On cylinder observations, the induced derivations
\(-\sum_i\Phi({\cal T}_v f_i)\partial_i\) have the opposite commutator sign with this convention; no sign identification of the two representations is implicit.

The polynomial vector fields in this table are not Schwartz. Consequently AC13 does not define a square-integrable random insertion for them. The precise statement is instead the absolutely convergent contact functional
\[
 \begin{split}
 {\cal C}^{(\vartheta)}_a(v;F)
  ={}&a^{-1}\sum_{x,j}v_j(ax)E[\rho_j(x)F(U_a)]\\
     &+\frac{\vartheta}{3}\sum_x
           (\operatorname{div}v)(ax)E[\tau_xF(U_a)] .
 \end{split}
 \tag{AC20}
\]
Absolute convergence follows from AC3 and the analogous \(\rho\) contact:
each expectation is bounded by
\(\|\nabla F\|_\infty\sum_i|d_{x,i}|\).
Polynomial weights times Schwartz tests are summable at every fixed mesh.
The error sums involve the equally summable products
\(|v|\,|f|^2\) and \(|\operatorname{div}v|\,|f|^2\).
The proof of AC15 therefore applies verbatim to AC20 for every vector field in the table, with \(v_jf_i\) still Schwartz.

This defines the actual contact functional without claiming an unweighted infinite random sum. Equivalently it is obtained by first multiplying \(v\) by a smooth compact cutoff and then sending the cutoff radius to infinity at fixed mesh inside each contact expectation.

For an existing field limit with the needed moment control, the right side is the ordinary infinitesimal scalar-primary action of weight \(\vartheta\) on smearing functions. Conformal invariance would require its expectation to vanish for the conformal vector fields, and subsequently enough domain and regularity control to integrate the identities. Neither property follows from AC15 or AC20.

## 5. The conditional amplitude path is not a joint Gibbs deformation

The obstruction here concerns AC4 imposed at every site, not the legitimate single global tilt by a finite sum of \(\tau_x\).

### Theorem AC3: first-order conditional incompatibility

On a finite cubic region containing the full stars of two neighboring sites, there is no differentiable family of strictly positive joint spin laws whose single-site conditional means have derivative \(m_x\) at zero at every site and agree at zero with the specified finite-\(\beta\) nearest-neighbor conditional means. In particular the common conditional prescription \(m_x(\varepsilon)=e^\varepsilon m_x\) is incompatible for every \(\beta>0\).

**Proof.** For a differentiable strictly positive joint density \(p_\varepsilon\) on a finite spin space, let \(V=\partial_\varepsilon\log p_\varepsilon|_0\). The half log-odds derivative of its \(x\)-conditional is \(\delta_xV\). A conditional mean derivative \(\dot m_x=m_x\) would require
\[
 \delta_xV=\frac{m_x}{1-m_x^2}
          =\frac12\sinh(2\beta S_x),\qquad
 S_x=\sum_{z\sim x}\sigma_z.
 \tag{AC21}
\]
Discrete differences at distinct sites commute. For neighbors \(x,y\), AC21 would therefore imply
\[
 \frac12\sinh(2\beta)
 \cosh\!\left(2\beta\sum_{z\sim x,\ z\ne y}\sigma_z\right)
 =
 \frac12\sinh(2\beta)
 \cosh\!\left(2\beta\sum_{z\sim y,\ z\ne x}\sigma_z\right).
 \tag{AC22}
\]
The two five-neighbor sets are disjoint. Choose their spin sums to be \(5\) and \(3\). Then AC22 would say \(\cosh(10\beta)=\cosh(6\beta)\), which is false for \(\beta>0\). Every such finite pattern has positive probability. This proves the obstruction. \(\square\)

The same calculation is a four-configuration conditional-odds compatibility test; it also rules out imposing that local conditional prescription on an infinite strictly positive specification. It does not rule out a different, compatible action perturbation whose conditional derivatives contain additional terms. For example the ordinary temperature derivative has half log-odds derivative \(S_x\), and its neighbor cross-differences both equal one.

For completeness, \(\tau_0\) itself is not a pointwise divergence of finite local translation-covariant currents. Write \(C=\cosh(2\beta)\). From
\[
 \tau_0=\frac12\sigma_0\sinh(2\beta S_0)
            -\frac12\cosh(2\beta S_0)+\frac12
 \tag{AC23}
\]
its constant Walsh coefficient is \((1-C^6)/2<0\). Every finite local spatial divergence has zero coefficient in the empty-set translation orbit, by the already proved orbit criterion LW8. This obstruction does not address divergence identities modulo contact-null fields or renormalized continuum currents.

## 6. Positive scalar contact noise

Put \(v_*=\operatorname{sech}^2(6\beta)>0\). Orthogonality in AC3 and the star support imply
\[
 E[\tau_x\tau_y]=0\quad\text{if }|x-y|_1>1,\qquad
 E\tau_x^2=E[m_x^2/v_x]\le v_*^{-1}.
 \tag{AC24}
\]
Thus finite real \(h\) satisfies
\[
 E\left(\sum_xh_x\tau_x\right)^2
       \le7v_*^{-1}\sum_xh_x^2.
 \tag{AC25}
\]
This finite covariance range is not an independence statement.

### Proposition AC4: uniform coercivity

In every zero-field nearest-neighbor cubic Gibbs state at finite positive \(\beta\),
\[
 \boxed{
 \operatorname{Var}\!\left(\sum_xh_x\tau_x\right)
 \ge \kappa_\tau\sum_xh_x^2,\qquad
 \kappa_\tau=\frac{\sinh^{12}(2\beta)}8v_*^6>0.
 }
 \tag{AC26}
\]

**Proof.** In AC23 the highest-degree coefficient on the six open neighbors of a center is
\(-\frac12\sinh^6(2\beta)\). Every other term has degree at most six, and the other degree-six supports include the center and five neighbors.

Condition on all odd spins. At an odd center \(x\), the stated six-neighbor coefficient remains the coefficient of
\(\prod_{z\sim x}(\sigma_z-m_z)\) in the conditionally centered expansion on the even sublattice. The term containing \(\sigma_x\) has degree at most five in the remaining spins. Distinct odd centers have different six-neighbor sets; their open stars share at most two sites. At an even center the entire observation is linear in the unfixed even spins. Hence no other center changes the coefficient just identified.

The even spins are conditionally independent, with variances at least \(v_*\). Distinct centered products are orthogonal. Conditional Bessel and total variance therefore yield
\(\frac14\sinh^{12}(2\beta)v_*^6
\sum_{x\ {\rm odd}}h_x^2\).
Conditioning on even spins yields the same bound on the other half. Averaging the two bounds proves AC26. \(\square\)

In the critical free state define
\[
 \lambda_\tau=\sum_{|z|_1\le1}E[\tau_0\tau_z].
 \tag{AC27}
\]
Large-box indicator weights in AC25–26 give
\(\kappa_\tau\le\lambda_\tau\le7v_*^{-1}\).
For real Schwartz \(g\), let
\[
 \Psi_a^\tau(g)=a^{3/2}\sum_xg(ax)\tau_x.
 \tag{AC28}
\]
Then for all finite Schwartz test families, along the full real mesh, this field converges jointly with the three analogous \(\rho\) fields to four independent white noises, with intensities \(\lambda_\tau,\lambda_\rho,\lambda_\rho,\lambda_\rho\). Every fixed mixed moment converges. This statement is restricted here to finite Schwartz families; a strong distribution-space convergence theorem is not needed for the contact conclusion.

**Proof of the stated limit.** The complete conditional-score proof in LW23–29 extends by replacing its three opposite-parity multipliers \(A_j(x)\) with the four multipliers \(m_x,A_1(x),A_2(x),A_3(x)\), all bounded by one. Here are the steps to make that application explicit.

For \(X_h=\sum_x(h_x^0\tau_x+\sum_jh_x^j\rho_j(x))\), put
\(b_x=\sum_{j=0}^3|h_x^j|\). Exact conditioning gives
\(E[X_hF]=\sum_xE[K_x^{\rm raw}\delta_xF]\),
where \(K_x^{\rm raw}=h_x^0m_x+\sum_jh_x^jA_j(x)\).
The single-site variation of \(X_h\) is at most
\(C_\beta\sum_{y\in S_x}b_y\). The chord expansion for a twice differentiable scalar test gives a Stein remainder bounded by
\(C_\beta\|\varphi''\|_\infty\|b\|_\infty\|b\|_2^2\).
Its coefficient is
\(\Gamma_h=\sum_xK_x^{\rm raw}\delta_xX_h\), with
\(E\Gamma_h=EX_h^2\).
Every term of \(\Gamma_h\) is a bounded local observation times a coefficient \(h_x^jh_{x+z}^k\) with \(z\) in a fixed star. If \(\|b\|_2\) is bounded and \(\|b\|_\infty\to0\), those coefficients have bounded absolute sum and vanishing maximum. The approved critical tail-triviality argument LW23 gives
\(\|\Gamma_h-EX_h^2\|_2\to0\).
The characteristic-function ODE consequently gives a Gaussian limit whenever the variance converges.

Writing \(X_h=\sum_x\eta_x K_x^{\rm raw}/v_x\), opposite-parity conditioning and the elementary two-point Hoeffding bound followed by Cauchy–Schwarz give
\[
 Ee^{tX_h}\le
       \exp(t^2v_*^{-2}\|b\|_2^2),\qquad t\in\mathbb R.
 \tag{AC29}
\]
Thus all fixed powers are uniformly integrable. Finite-range covariance makes the variance limit a Riemann sum. Cubic reflections set the summed \(\tau\)-\(\rho_j\) covariance to zero; permutations and reflections give the previously proved \(\lambda_\rho I\) vector block. These facts prove the joint Gaussian statement and all mixed moments. Approximation at each fixed \(\ell^1\) source justifies every sum. \(\square\)

The same joint exponential calculation as LW29 gives separation from any fixed finite family of slow spin sources whose coefficients are \(\ell^1\) at each fixed scale and whose \(\ell^2\) norms tend to zero. Mixed-moment separation also requires separate uniform integrability of the spin moments. The target coefficients satisfy the stated \(\ell^2\) condition for \(\Delta<3/2\); existence or moment convergence of the spin field is not inferred.

For nonzero real Schwartz vector \(v\) and fixed \(\vartheta\),
\[
 a^{5/2}{\cal Q}^{(\vartheta)}_a(v)
 =\sum_j\Psi_a^{\rho_j}(v_j)
     +a\,\frac{\vartheta}{3}
         \Psi_a^\tau(\operatorname{div}v)
 \ \Longrightarrow\
 N\!\left(0,\lambda_\rho\sum_j\|v_j\|_2^2\right).
 \tag{AC30}
\]
The scalar amplitude term is smaller by a factor \(a\), so it cannot cancel the leading contact noise. The limit has no atom at zero. For each fixed \(M\), the probability
\(P(|{\cal Q}^{(\vartheta)}_a(v)|\le M)\) tends to zero by comparison with shrinking intervals after multiplying by \(a^{5/2}\). Hence this unrenormalized primary-contact insertion is not tight. This uses the actual Gaussian limit, not divergent variance alone.

## 7. Source, failure and next condition

The new deductions are AC7, the arbitrary-weight primary contact AC15/20, the exact compatibility obstruction AC21–22, and the scalar contact coercivity and joint finite-test limit AC26–30. The underlying conditional-score method and vector contact are explicitly inherited from the fully reviewed lattice-ward.md, especially LW3–5, LW8, LW19, LW23–34. Root reread that complete manuscript for this deduction. The spatial upper bound AC17 uses the already audited MMS/sliding source scope in cluster-compensation.md, CC8–9, and the critical free-state infrared consequence in local-noise.md, LN1–2. No stronger pointwise exponent is assumed.

The comparison with a conditional likelihood is proved here by differentiating the binary law; it uses no general statistical theorem. The source differential operators and their commutator are direct calculus identities. No numerical test or new finite scan is needed for these analytic arguments. The separate nonauthor review must check all coefficients, source domains, conditional compatibility and the full six-neighbor variance proof.

Three failed inferences are retained explicitly:

1. Adding the chosen weight term does not determine the physical scaling dimension: AC13 works for every \(\vartheta\).
2. Separately normalized one-site amplitude changes are not a consistent global Gibbs deformation; AC22 gives an exact finite obstruction.
3. Correct primary contacts do not eliminate the ultraviolet contact sector or prove a stress-tensor Ward identity; AC30 quantifies the surviving noise.

A useful next input would identify a compatible variation of the actual couplings or lattice geometry whose renormalized local insertion has the contact AC15 and whose expectation vanishes for conformal vector fields after the necessary trace and improvement analysis. The current construction does not provide that variation or limit. The fixed pure-power spin normalization, full-mesh spin law and moments, non-Gaussian amplitude, full OS/clustering, smooth separated kernels and finite Möbius covariance remain open.
