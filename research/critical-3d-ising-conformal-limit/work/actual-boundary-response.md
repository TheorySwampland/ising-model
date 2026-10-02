# Actual boundary response and positive innovation

Written 2026-10-02. For a cubical boundary in the prescribed nearest-neighbor Ising model, the averaged response to one boundary spin is comparable, with constants independent of the cube, to the actual conditional covariance with its inward neighbor. This comparison integrates the true exterior law. Optimizing the boundary innovations then gives a positive quadratic lower bound for prediction and identifies the nonlinear regression residual that prevents a direct covariance substitution.

The note also determines the positive capacities of a bulk cube and its boundary. The exact six-reflection majorant is uniformly too large to certify the existing flux comparison, even after optimizing nonnegative weights. No white-endpoint exclusion or absolute sharpness-flux contraction is proved. The model and ultimate objective remain those of [the entry](../ENTRY.md) and [the complete problem](../input/problem.md).

## Setting

The response argument works at any finite \(\beta>0\) in the infinite-volume free state \(\mu_\beta^{\mathrm f}\). Criticality enters only in the geometric comparison. Let \(D\subset\mathbb Z^3\) be a finite cube, let \(B=\partial_{\rm ext}D\), and denote the unique neighbor of \(b\in B\) inside \(D\) by \(u_b\). Fix

\[
M=\sum_{x\in D}w_x\sigma_x,\qquad w_x\ge0,\qquad
m_M=\mathbb E[M\mid\sigma_B],\qquad
P_M(B)=\operatorname{Var}(m_M).
\tag{1}
\]

For each \(b\in B\), write \(\eta=\sigma_{B\setminus\{b\}}\) and define

\[
\begin{gathered}
\widehat m_b=\mathbb E[\sigma_b\mid\eta],\qquad
\xi_b=\sigma_b-\widehat m_b,\qquad
v_b=1-\widehat m_b^2,\\
a_b(\eta)=\frac{m_M(\eta,b=+1)-m_M(\eta,b=-1)}2,\qquad
I_b(M)=\mathbb E[a_bv_b].
\end{gathered}
\tag{2}
\]

Monotonicity gives \(a_b\ge0\), and binary conditional averaging gives

\[
I_b(M)=\operatorname{Cov}(M,\xi_b)
=\mathbb E\operatorname{Cov}(M,\sigma_b\mid\eta).
\tag{3}
\]

The actual conditional response on the inner layer is

\[
Q_b(M)=\mathbb E\operatorname{Cov}(M,\sigma_{u_b}\mid\sigma_B)\ge0.
\tag{4}
\]

The conditional covariance in (4) is computed in the finite-domain Gibbs law with the observed boundary spins, then averaged under their actual marginal. Its nonnegativity follows from conditional FKG. It is not defined using free-domain correlations.

## Leaf comparison

Put

\[
t=\tanh\beta,\qquad
d_*=\frac{\sinh(2\beta)}{\cosh(10\beta)+\cosh(2\beta)}>0.
\]

For every cube, every target in (1), and every \(b\in B\),

\[
\boxed{
d_*Q_b(M)\le I_b(M)\le\frac{t}{1-t^2}Q_b(M).
}
\tag{5}
\]

First work in a finite free box containing \(D\), \(B\), and all their neighbors. Condition on \(\eta\) and integrate the spins outside \(D\cup\{b\}\). Since \(B\) separates \(D\) from its exterior, the resulting law has the form

\[
\text{constant}\times
\exp\!\left(
\beta\sum_{\substack{x\sim y\\x,y\in D}}\sigma_x\sigma_y
+\sum_{x\in D}H_x(\eta)\sigma_x
+\beta\sigma_{u_b}\sigma_b+h_b(\eta)\sigma_b
\right).
\tag{6}
\]

The internal-edge sum counts each unoriented edge once. The fields \(H_x\) come from the conditioned spins in \(B\setminus\{b\}\). Include every bond from \(b\) other than \(bu_b\), including bonds to conditioned boundary spins, in the exterior factor \(Z_{\rm ext}^{\eta}(s)\). Then

\[
h_b(\eta)=\tfrac12\log
\frac{Z_{\rm ext}^{\eta}(+1)}{Z_{\rm ext}^{\eta}(-1)},
\qquad |h_b(\eta)|\le5\beta.
\tag{7}
\]

Changing \(s\) changes at most five bond terms, each by at most \(2\beta\). The same ratio bound holds after summing over exterior configurations. Thus \(b\) is exactly a leaf of the remaining graph, with a bounded field.

For fixed \(\eta\), its conditional mean is affine in the inward spin:

\[
\begin{aligned}
\mathbb E[\sigma_b\mid\sigma_D,\eta]
&=\tanh(h_b+\beta\sigma_{u_b})=c_b+d_b\sigma_{u_b},\\
d_b&=\frac{\sinh(2\beta)}{\cosh(2h_b)+\cosh(2\beta)},
\qquad d_*\le d_b\le t.
\end{aligned}
\tag{8}
\]

Set \(C_b=\operatorname{Cov}(M,\sigma_{u_b}\mid\eta)\) and \(r_b=\operatorname{Var}(\sigma_{u_b}\mid\eta)\). The law (6) is ferromagnetic, so \(C_b\ge0\). Equation (8) gives

\[
\operatorname{Cov}(M,\sigma_b\mid\eta)=d_bC_b,\qquad
\operatorname{Cov}(\sigma_{u_b},\sigma_b\mid\eta)=d_br_b,\qquad
I_b(M)=\mathbb E[d_bC_b].
\tag{9}
\]

Integrating \(D\setminus\{u_b\}\) in (6) gives a two-spin Ising law on \((u_b,b)\), with the same coupling \(\beta\) and two scalar fields. Its reverse conditional slope therefore satisfies

\[
\alpha_b
=\frac{\operatorname{Cov}(\sigma_{u_b},\sigma_b\mid\eta)}{v_b}
=\frac{d_br_b}{v_b},\qquad 0\le\alpha_b\le t.
\tag{10}
\]

Conditional means given the binary spin \(b\) are affine in that spin. The conditional covariance formula gives exactly

\[
\begin{aligned}
\mathbb E[\operatorname{Cov}(M,\sigma_{u_b}\mid\sigma_B)\mid\eta]
&=C_b-
\frac{\operatorname{Cov}(M,\sigma_b\mid\eta)
\operatorname{Cov}(\sigma_{u_b},\sigma_b\mid\eta)}{v_b}\\
&=C_b(1-d_b\alpha_b).
\end{aligned}
\tag{11}
\]

Since \(1-t^2\le1-d_b\alpha_b\le1\), equations (9)–(11) give

\[
(1-t^2)\mathbb E C_b\le Q_b(M)\le\mathbb E C_b,\qquad
d_*\mathbb E C_b\le I_b(M)\le t\mathbb E C_b.
\]

This proves (5).

For the infinite free state, keep \(D\) fixed while exhausting the finite free boxes. Every quantity in (2)–(4) is a function of finitely many spin probabilities. Finite energy bounds the required probabilities away from zero at this fixed finite set, so these quantities converge. The factorization (6) also passes to the limit: conditional odds for \(b\) at any fixed \(\sigma_D,\eta\) determine \(h_b\), and (7) holds uniformly in the exhaustion. No uniqueness assumption is needed.

## Positive innovation score

Let

\[
K=\operatorname{Cov}(\xi_B),\qquad
D_v=\operatorname{diag}(\mathbb E v_b),\qquad
I=(I_b(M))_{b\in B},\qquad Q=(Q_b(M))_{b\in B}.
\]

The diagonal innovation estimate in [the positive-cone screen](positive-cone-boundary-screen.md#boundary-innovation) has the following optimized form:

\[
\boxed{
P_M(B)\ge I^{\mathsf T}K^{-1}I
\ge d_*^2Q^{\mathsf T}K^{-1}Q.
}
\tag{12}
\]

The optimizing score coefficients and the entries of \(K^{-1}\) are nonnegative. The matrix \(K\) depends only on the actual boundary marginal.

Conditional centering gives

\[
\operatorname{Cov}(\xi_b,\sigma_c)
=\mathbf1_{\{b=c\}}\mathbb E v_b.
\tag{13}
\]

For \(b\ne c\),

\[
K_{bc}=-\mathbb E[\xi_b\widehat m_c]\le0.
\tag{14}
\]

For the sign, condition on all boundary spins except \(b\). Ferromagnetic monotonicity makes \(\widehat m_c\) increasing in \(\sigma_b\), so its covariance with that spin is nonnegative. Finite energy gives \(v_b\ge\operatorname{sech}^2(6\beta)>0\).

If \(c^{\mathsf T}Kc=0\), the centered variable \(\sum_b c_b\xi_b\) vanishes almost surely. Taking its covariance with each \(\sigma_d\) in (13) forces \(c_d=0\). Thus \(K\) is positive definite.

A positive definite symmetric matrix with nonpositive off-diagonal entries has entrywise nonnegative inverse. To see this directly, choose \(s\ge\max_bK_{bb}\) and put \(A=s\operatorname{Id}-K\). The matrix \(A\) is entrywise nonnegative, and its Perron eigenvalue is \(s-\lambda_{\min}(K)<s\). Hence

\[
K^{-1}=s^{-1}\sum_{j\ge0}(A/s)^j
\]

is entrywise nonnegative.

Take \(c=K^{-1}I\ge0\) and \(Z=c^{\mathsf T}\xi_B\). Since \(Z\) is measurable with respect to \(\sigma_B\),

\[
\operatorname{Cov}(m_M,Z)=I^{\mathsf T}K^{-1}I
=\operatorname{Var}Z.
\]

Cauchy–Schwarz proves the first inequality in (12), including the zero case. This score attains the optimum over the linear span of the innovations. The componentwise bound \(I\ge d_*Q\ge0\) and entrywise nonnegativity of \(K^{-1}\) prove the second inequality.

## Nonlinear residual

Let \(G_B=\operatorname{Cov}(\sigma_B)\), which is positive definite by finite energy, and define

\[
\zeta=\xi_B-D_vG_B^{-1}\sigma_B.
\]

The free state is invariant under global spin flip, so \(\mathbb E\sigma_B=0\). Equation (13) shows that \(\zeta\) is orthogonal to every boundary spin. The exact regression decomposition is therefore

\[
\boxed{K=D_vG_B^{-1}D_v+\operatorname{Cov}(\zeta).}
\tag{15}
\]

In the order of positive semidefinite matrices, this gives

\[
K^{-1}\preceq D_v^{-1}G_BD_v^{-1}.
\tag{16}
\]

The direction in (16) is insufficient for a lower bound in (12). Replacing \(K^{-1}\) there by the right side would require a reverse comparison on the response vector, or another estimate of the nonlinear residual.

Here \(\zeta\) measures the part of the boundary innovations outside the linear span of the boundary spins. The cube prediction screen controls bulk conditional means; it does not assert that this boundary residual is small.

## Positive capacity

Now set \(\beta=\beta_c\) and use the prescribed critical free state. Write

\[
G(x-y)=\mathbb E[\sigma_x\sigma_y],\qquad
q(n)=G(ne_1),\qquad
\chi_N=\sum_{|z|_\infty\le N}G(z),\qquad
h_N=\sum_{k=0}^N(k+2)q(k).
\]

Let \(I_N=\{|x|_\infty\le N\}\), \(D_N=\{|x|_\infty<2N\}\), and \(B_N=\partial_{\rm ext}D_N\), for integer \(N\ge2\). For a finite set \(A\), define

\[
\operatorname{Cap}_+(A)
=\sup_{\substack{a\ge0\\a\not\equiv0}}
\frac{(\sum_{x\in A}a_x)^2}
{\operatorname{Var}(\sum_{x\in A}a_x\sigma_x)}.
\]

With constants independent of \(N\) and the weights,

\[
\boxed{
\operatorname{Cap}_+(I_N)\asymp\frac{N^3}{\chi_N},
\qquad
\operatorname{Cap}_+(B_N)\asymp\frac{N^2}{h_N}.
}
\tag{17}
\]

For the bulk upper bound, put \(W=\sum_xw_x\) and compare \(M_w\) with the unweighted spin sum over \([-3N,3N]^3\). Its covariance with \(M_w\) is at least \(\chi_NW\), while its variance is at most \(CN^3\chi_N\). Cauchy–Schwarz gives

\[
\operatorname{Var}M_w\ge c\frac{\chi_N}{N^3}W^2.
\tag{18}
\]

Uniform weights on \(I_N\) give the reverse capacity bound, since their variance is at most \(|I_N|\chi_{2N}\le CN^3\chi_N\). These estimates use the [fixed-factor susceptibility comparison](susceptibility-bound.md#radial-sum-comparison).

For the boundary upper bound, take the sum \(T_*\) over the six enlarged plane squares

\[
F_{i,s}=\{z:z_i=s,\ |z_j|\le4N\text{ for }j\ne i\},
\qquad i=1,2,3,\quad s=\pm2N.
\]

Retain multiplicity at intersections, which is at most three. Every \(b\in B_N\) lies on one corresponding square, which contains its centered planar diamond of radius \(N\). The MMS lower inequality gives

\[
\operatorname{Cov}(\sigma_b,T_*)
\ge c\sum_{k=0}^N(k+1)q(k)\ge c'h_N.
\tag{19}
\]

Every covariance row on the union of enlarged squares is at most \(Ch_N\). For a row vertex at normal distance \(a\) from one square, the first nonempty \(\ell^\infty\) shell has at most \(C(a+1)^2\) sites, and subsequent shells have at most \(C(k+1)\) sites. MMS bounds the row by

\[
C\left[(a+1)^2q(a)+\sum_{a<k\le CN}(k+1)q(k)\right]
\le C'h_{\lfloor CN\rfloor}\le C''h_N.
\]

The first term is bounded using monotonicity of \(q\); the last step is the [fixed-factor comparison for \(h_N\)](annular-growth-refinement.md#a-necessary-white-noise-boundary-budget). There are \(O(N^2)\) vertices, counting multiplicity, so \(\operatorname{Var}T_*\le CN^2h_N\). For \(T_a=\sum_{b\in B_N}a_b\sigma_b\), \(a_b\ge0\), and \(A=\sum_ba_b\), equation (19) and Cauchy–Schwarz give

\[
\operatorname{Var}T_a\ge c\frac{h_N}{N^2}A^2.
\tag{20}
\]

Uniform weights give the reverse bound, because \(|B_N|\asymp N^2\) and the same row estimate gives \(\operatorname{Var}T_{B_N}\le CN^2h_N\). This proves (17).

Optimizing both nonnegative linear targets does not avoid positive linear decorrelation. The separation between \(I_N\) and \(B_N\) gives \(\operatorname{Cov}(M_w,T_a)\le q(N)WA\). Equations (18) and (20) imply

\[
\sup_{w,a\ge0}\operatorname{Corr}(M_w,T_a)^2
\le C\frac{N^5q(N)^2}{\chi_Nh_N}
\le C\delta_N^2,\qquad
\delta_N=\frac{N^3q(N)}{\chi_N}.
\tag{21}
\]

Both targets in the supremum are nonzero. The last inequality uses \(\chi_N\le CNh_N\). Along a hypothetical pure-contact tangent, \(\delta_N\to0\). Equation (21) concerns linear observations of boundary spins; it is distinct from the full nonlinear predictor in (12).

## Reflection barrier

For \(w\ge0\) supported in \(I_N\), denote the exact six-reflection upper expression by

\[
U_M=2\sum_{i=1}^3\sum_{s=\pm2N}
\operatorname{Cov}(M,\theta_{i,s}M).
\]

The [reflected-current screen](reflected-current-screen.md) gives \(P_M(B_N)\le U_M\). For every reflected pair \(x,y\in I_N\), however, \(|x-\theta_{i,s}y|_1\le10N\). MMS gives the uniform lower bound on this upper expression

\[
U_M\ge12q(10N)W^2.
\tag{22}
\]

Equation (20) for uniform boundary weights gives \(\operatorname{Var}T_{B_N}\ge cN^2h_N\). The [refined pointwise estimate](annular-growth-refinement.md#a-necessary-white-noise-boundary-budget) gives \(q(10N)\ge c/(Nh_N)\). Consequently

\[
\boxed{
\inf_{\substack{w\ge0\\W>0}}
\frac{U_M\operatorname{Var}T_{B_N}}{W^2}
\ge cN\longrightarrow\infty.
}
\tag{23}
\]

The actual prediction criterion in [the positive-cone note](positive-cone-boundary-screen.md#exact-finite-size-criterion) would require

\[
\frac{P_M(B_N)\operatorname{Var}T_{B_N}}{W^2}
<\left(\frac{\tanh\beta_c}{\beta_c}\right)^2.
\]

Thus substituting \(U_M\) cannot certify that criterion for any choice of nonnegative weights, including weights depending on \(N\). The same obstruction remains if one hypothetically obtained the stronger response lower scale \(W^2/|B_N|\): the [strict pointwise lower bound](annular-growth-refinement.md) gives

\[
\inf_{\substack{w\ge0\\W>0}}
\frac{U_M|B_N|}{W^2}
\ge cN^2q(10N)\longrightarrow\infty.
\tag{24}
\]

Equations (23)–(24) compare bounding expressions. They do not lower-bound the actual predictor by \(U_M\), and do not rule out a better prediction upper bound.

## Remaining comparison

The critical finite-size criterion constrains the free responses

\[
R_b(w)=\tanh\beta_c\sum_{x\in D_N}w_xG_{D_N}^{\mathrm f}(x,u_b).
\]

It does not directly constrain the actual conditional responses \(Q_b(M)\) in (4). The response lemma (5) identifies the actual quantity measured by the innovations, while (15) isolates the additional nonlinear cost in optimizing them.

For a white-endpoint contradiction, one sufficient new statement would be a nonvanishing lower bound, for some nonnegative target in the inner cube, on

\[
\frac{Q(M)^{\mathsf T}K^{-1}Q(M)}{\operatorname{Var}M}.
\tag{25}
\]

The [uniform positive-cone screen](positive-cone-boundary-screen.md#uniform-positive-target) and (12) force (25) to vanish uniformly along a hypothetical white tangent. Neither free critical flux, the capacity estimates, nor optimization of the available scores proves the required lower bound. All identities above use the actual critical law; no worst-boundary or free-boundary substitution closes this step.

## Review

The leaf comparison, optimized innovation score, residual decomposition, capacity estimates, and uniform reflection barrier received independent algebraic checks before drafting. Four independent reviewers, the coordinating agent, and the research lead then read the complete note and passed equations (1)–(25) without mathematical correction. Their checks included the actual boundary marginal, the five-bond exterior field bound, fixed-set volume passage without uniqueness, matrix inverse direction, enlarged-plane geometry, and the distinction between the reflection majorant and actual prediction. Equation tags, mathematical delimiters, and local link targets were also checked.
