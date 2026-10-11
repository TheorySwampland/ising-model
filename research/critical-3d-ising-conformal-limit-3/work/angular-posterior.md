# Quadratic information growth and forced posterior cancellation

Written 2026-10-12. This note concerns the actual Gaussian posterior of the local response in [angular response](angular-response.md), under the explicitly retained field-limit, full-law similarity, and Riesz-covariance hypotheses. It supplies no proof that the critical Ising limit satisfies those hypotheses.

Two quantitative conclusions are new here. First, a nonconformal candidate must have angular Fisher information at least \(cL^2\) in its degree-\(L\) spherical record; the preceding result only forced divergence. Second, in the actual Ising posterior, the scalar and transport pieces of the microscopic response separately have squared norms at least \(cL^2\), even when the combined response vanishes. Their opposite quadratic components therefore cannot be discarded by local DLR centering. No subquadratic upper bound for the combined response is obtained.

The general Gaussian projected-score bridge, its disappearing lattice remainder, and fixed-record strong convergence are inherited from [projected Ward score](../../critical-3d-ising-conformal-limit/work/projected-ward-score.md). The scalar Gaussian DLR projection estimate in [DLR score smoothing](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-smoothed-projection.md) is also retained within its one-source scope. Neither is recast here as a new estimate.

## Setting

Let \(\Psi\) be the compactified candidate law on \(S^3\), with covariance

\[
Q(h,k)=\iint h(u)k(v)|u-v|^{-2\Delta}\,dV(u)dV(v),
\qquad 0<\Delta<3/2.
\tag{1}
\]

Assume its full Euclidean law is translation, rotation, and scale invariant with dimension \(\Delta\). The target range remains \(1/2<\Delta<1\). Let \(\Gamma\) be the independent conformally invariant Gaussian field with covariance \(Q\), fix \(\varepsilon>0\), and put

\[
\zeta=\Psi+\varepsilon\Gamma.
\tag{2}
\]

The Gaussian characteristic functional is nowhere zero, so conformity of \(\zeta\) is equivalent to conformity of \(\Psi\). Both fields have the same full-law similarity symmetries. All assertions below keep this single noise level fixed.

Let \(\Pi_L\) project onto the complete spherical harmonic blocks of degree at most \(L\). Whiten those blocks using their covariance \(Q\), as in [the information note](conformal-rigidity.md). Write \(X_L\) for the whitened signal, \(Z_L=X_L+\varepsilon\xi_L\) for the noisy record, and \(B_L\) for the skew matrix of the chosen sphere rotation. Let \(s_L\) and \(I_L=\mathbb E s_L(Z_L)^2\) be its angular score and information. At each fixed cutoff, the actual lattice quantities satisfy \(I_{a,L}\to I_L\) by the inherited Gaussian projection theorem and moment bounds.

## A quadratic lower bound from one fixed defect

**Quantitative alternative.** Under the preceding assumptions, exactly one of the following holds:

\[
\begin{aligned}
&I_L=0\quad\text{for every }L,
&&\text{if the candidate law is conformally invariant};\\
&I_L\ge cL^2\quad\text{for all sufficiently large }L,
&&\text{otherwise},
\end{aligned}
\tag{3}
\]

where the positive constant in the second line may depend on the candidate law and \(\varepsilon\). No ergodicity, OS assumption, or new Ising inequality is needed for this implication.

Consequently the sufficient bound from the preceding batch can be weakened from uniform boundedness to

\[
\boxed{\qquad
\liminf_{L\to\infty}\frac1{L^2}
\limsup_{a\to0}I_{a,L}=0.
\qquad}
\tag{4}
\]

Even a subquadratic subsequence would suffice. The covariance bound still gives only \(O(L^5)\), so (4) remains unproved for the target model.

### Fixed annular witness

Let \(J\) be the sphere generator used in the Ward criterion, and define

\[
\mathcal W(h)=i\,\mathbb E[\zeta(Jh)e^{i\zeta(h)}].
\tag{5}
\]

If the candidate is nonconformal, some real smooth \(h\) has \(\mathcal W(h)\ne0\). Indeed, vanishing for every source integrates to invariance under this rotation, which together with the existing spatial rotations generates \(SO(4)\).

The witness can be chosen to have a compact annular Euclidean source. Cut a smooth spherical witness off in caps of radius \(r\) about the two poles. The removed function has \(L^2\) norm \(O(r^{3/2})\), and its \(J\)-derivative has norm \(O(r^{1/2})\). The kernel in (1) defines a bounded operator on \(L^2(S^3)\), since \(2\Delta<3\), so these cutoffs converge in both \(Q\) and the \(J\)-graph \(Q\) norms. The estimate

\[
|\mathcal W(h)-\mathcal W(g)|
\le \sqrt{1+\varepsilon^2}\,\|J(h-g)\|_Q
+(1+\varepsilon^2)\|Jh\|_Q\|h-g\|_Q
\tag{6}
\]

preserves a nonzero response for a sufficiently small fixed cutoff. Fix such a witness and denote its Euclidean source by \(f\in C_c^\infty(\mathbb R^3\setminus\{0\})\).

### Exact dilation amplification

Set \(k=3-\Delta\) and

\[
S_\lambda f(x)=\lambda^{-k}f(x/\lambda),\qquad \lambda\ge1.
\tag{7}
\]

Let \(h_\lambda\) be its spherical source. In Euclidean source coordinates, the chosen sphere generator is

\[
D_v=-\frac12(P+K),\qquad
P=\partial_1,\qquad
K=(2x_1x-|x|^2e_1)\cdot\nabla+2kx_1.
\tag{8}
\]

The exact intertwining formulas are

\[
PS_\lambda=\lambda^{-1}S_\lambda P,
\qquad KS_\lambda=\lambda S_\lambda K.
\tag{9}
\]

Full-law translation invariance makes the \(P\)-response vanish. Full-law scaling preserves the joint source law in (9). Therefore

\[
\boxed{\quad
\mathcal W(h_\lambda)=\lambda\mathcal W(h),
\qquad
\|h_\lambda\|_Q=\|h\|_Q,
\qquad
\|Jh_\lambda\|_Q\le C\lambda.
\quad}
\tag{10}
\]

This is amplification of a single fixed smooth response. No new defect is selected independently at each scale.

### Harmonic cost of the amplified witness

Put \(s=3/2-\Delta>0\). The harmonic eigenvalues of the kernel in (1) are

\[
q_\ell=q_0\,
\frac{\Gamma(3-\Delta)\Gamma(\ell+\Delta)}
{\Gamma(\Delta)\Gamma(\ell+3-\Delta)}
\asymp (1+\ell)^{-2s}.
\tag{11}
\]

The spectral formula is the specialization \(n=3\), kernel exponent \(2\Delta\), of [Dolbeault–Zhang, §1, formula (2)](https://www.ceremade.dauphine.fr/~dolbeaul/Preprints/Fichiers/DZ2016-14.pdf). In particular, \(Q\) is equivalent to the \(H^{-s}\) norm on spherical sources.

For completeness, the growth of ordinary Sobolev norms is explicit. In the north chart \(U(y)=P(y/|y|^2)\), the source in (7) is

\[
h_\lambda(U(y))=\lambda^k a_\lambda(\lambda y),\qquad
a_\lambda(z)=2^{-k}(|z|^{-2}+\lambda^{-2})^k
f(z/|z|^2).
\tag{12}
\]

The profiles \(a_\lambda\) have fixed annular support and uniformly bounded derivatives. Rescaling this chart gives

\[
\|h_\lambda\|_{H^m(S^3)}\le C_m\lambda^{m+s}
\qquad(m\ge0).
\tag{13}
\]

The operator \(J\) preserves every harmonic block, and its norm on degree \(\ell\) is at most \(\sqrt{\ell(\ell+2)}\). Applying (11) and (13) to the harmonic tail, for \(L\ge\lambda\), yields

\[
\begin{aligned}
\|(1-\Pi_L)h_\lambda\|_Q
&\le C_m(\lambda/L)^{m+s},\\
\|J(1-\Pi_L)h_\lambda\|_Q
&\le C_m\lambda(\lambda/L)^{m+s-1}.
\end{aligned}
\tag{14}
\]

Take \(m=2\). Equations (6), (10), and (14) give

\[
|\mathcal W(h_\lambda)-\mathcal W(\Pi_Lh_\lambda)|
\le C\lambda(\lambda/L)^{1+s}.
\tag{15}
\]

Let \(d=|\mathcal W(h)|>0\). Choose a fixed \(A\) large enough that \(CA^{-1-s}\le d/2\), and then set \(\lambda=L/A\). For every sufficiently large integer \(L\),

\[
|\mathcal W(\Pi_Lh_{L/A})|\ge dL/(2A).
\tag{16}
\]

The characteristic cylinder \(e^{i\zeta(\Pi_Lh_{L/A})}\) is a function of \(Z_L\) and has modulus one. Differentiating its expectation under rotation and applying score duality gives

\[
|\mathcal W(\Pi_Lh_{L/A})|
=|\mathbb E[s_L(Z_L)e^{i\zeta(\Pi_Lh_{L/A})}]|
\le \sqrt{I_L}.
\tag{17}
\]

This proves (3), with \(c=d^2/(4A^2)\). The source depending on \(L\) is used only after passing to the limiting finite record at each fixed \(L\). No uniform lattice convergence for a mesh-dependent source is assumed.

## The exact posterior covariance term

The Gaussian observation itself identifies where an upper bound must improve. For any centered finite-dimensional signal \(X\) with covariance \(\Sigma\), skew \(B\), and \(Z=X+\varepsilon\xi\), the complete-data angular score is

\[
S=\varepsilon^{-2}(Z-X)^TBX
=\varepsilon^{-2}Z^TBX.
\]

The observed score is \(\mathbb E[S\mid Z]\). Gaussian independence and total variance give the exact identity

\[
\boxed{
I_B=
\varepsilon^{-2}\operatorname{tr}(B\Sigma B^T)
-\varepsilon^{-4}
\mathbb E\!\left[
Z^TB\,\operatorname{Cov}(X\mid Z)\,B^TZ
\right].
}
\tag{18}
\]

For the whitened limiting record, \(\Sigma=I\), and the first term is of order \(L^5\). Thus the unproved upper estimate is a lower estimate for the displayed *weighted posterior covariance*. The weaker sufficient target (4) would follow if that second numerator were at least

\[
\varepsilon^2\operatorname{tr}(B_LB_L^T)-o(L^2)
\tag{19}
\]

along a subsequence. This is not supplied by an unweighted prior covariance bound or by the finite-range covariance of the raw DLR defects.

The actual posterior density relative to the spin state is proportional to

\[
\exp\left\{
\varepsilon^{-2}z\cdot\sum_xq_x\sigma_x
-\frac1{2\varepsilon^2}
\left|\sum_xq_x\sigma_x\right|^2
\right\}.
\tag{20}
\]

Its added pair coupling is \(-q_x\cdot q_y/\varepsilon^2\). It is nonlocal and need not be ferromagnetic. The original DSS or FKG inequalities have therefore not been applied to this posterior. Equation (18) remains exact without such an assumption.

## An unavoidable native quadratic component

Write the microscopic response as its transport and scalar pieces,

\[
\mathcal A_{a,R}=\mathcal T_{a,R}+\mathcal S_{a,R},\qquad
\mathcal S_{a,R}=-\frac12\sum_xm_R(ax)(r_x-1),
\tag{21}
\]

with the local densities \(r_x\) and cutoff coefficients \(m_R\) defined in [angular response](angular-response.md). For a fixed weight \(w\), put
\(D_{a,w}=\sum_xw(ax)(r_x-1)\).
For a real source \(f\), let \(X=\Phi_a(f)=\sum_xq_x\sigma_x\) and add independent scalar noise of variance \(\varepsilon^2\). A single-site flip changes \(X\) by \(-2q_x\sigma_x\). Applying the exact DLR identity to the quadratic observable, with no Taylor remainder, gives

\[
\boxed{
\mathbb E[D_{a,w}(Z^2-\mathbb EZ^2)]
=-4\operatorname{Cov}(\Phi_a(wf),\Phi_a(f))
+4b_a^2\sum_xw(ax)f(ax)^2.
}
\tag{22}
\]

The same formula applies to a scalar linear combination of a vector observation record, with its corresponding scalar Gaussian variance. In particular,

\[
\left\|\mathbb E[\mathcal S_{a,R}\mid Z_{\mathrm{record}}]\right\|_2^2
\ge
\frac{
\left[
2\operatorname{Cov}(\Phi_a(m_Rf),\Phi_a(f))
-2b_a^2\sum_xm_R(ax)f(ax)^2
\right]^2}
{\operatorname{Var}(Z^2)}.
\tag{23}
\]

For fixed \(R\), the diagonal term tends to zero as \(a^{3-2\Delta}\). The numerator therefore tends to \(4Q(m_Rf,f)^2\).

This is already a nonzero obstruction in one fixed smooth mode. On a region where the spherical cutoff equals one,

\[
m_R(x)=(\Delta-\tfrac32)x_1.
\tag{24}
\]

A nonnegative compact annular source supported in \(x_1>0\) has \(Q(m_Rf,f)<0\). Its scalar posterior response consequently does not vanish. Finite spherical harmonic approximations retain this nonzero value. For cutoff removal, \(x_1=u_1/(1-u_4)\) belongs to \(L^2(S^3)\); bounded smooth approximation of the source and \(m_R\to(\Delta-\tfrac32)x_1\) in \(L^2(S^3)\) justify the weighted \(Q\) passage.

The total limiting angular score has zero pairing with every quadratic polynomial of \(Z_L\), because its covariance is \((1+\varepsilon^2)I\) and rotations preserve that covariance. Consequently the transport component has the exact opposite surviving quadratic projection. Centering the local defects does not remove either component.

## Separate posterior bounds must grow with the cutoff

The preceding obstruction can be made quantitative at the same quadratic scale as (3), using actual nonnegative sources in a finite harmonic record. Fix an integer \(p\ge8\). Let \(U_n\) be the Chebyshev polynomial defined by
\(U_n(\cos\theta)=\sin((n+1)\theta)/\sin\theta\).
For a fixed \(\kappa>0\), to be chosen below, set

\[
\begin{aligned}
u_n&=(\sin(\kappa/n),0,0,\cos(\kappa/n)),\\
h_n(u)&=
\left(\frac{1+u\cdot u_n}{2}\right)^p
\left(\frac{U_n(u\cdot u_n)}{n+1}\right)^{2p},
\qquad L_n=2pn+p.
\end{aligned}
\tag{25}
\]

This is a nonnegative spherical polynomial of degree at most \(L_n\). If \(\theta\) is the distance from \(u_n\), its exact expression simplifies to

\[
h_n(u)=
\left(\frac{\sin((n+1)\theta)}
{2(n+1)\sin(\theta/2)}\right)^{2p}
\le C_p(1+n\theta)^{-2p}.
\tag{26}
\]

The factor in (25) therefore cancels the unwanted antipodal peak exactly. Normalize by \(\widehat h_n=h_n/Q(h_n,h_n)^{1/2}\). Its coefficient vector in the whitened degree-\(L_n\) record is a unit vector, and its Euclidean source \(f_n=\omega^{3-\Delta}\widehat h_n\circ P\) is nonnegative.

In north coordinates \(u=(w/n,\sqrt{1-|w|^2/n^2})\), the profile tends to

\[
F(w-\kappa e_1),\qquad
F(w)=\left(\frac{\sin|w|}{|w|}\right)^{2p}.
\]

Spherical volume scales by \(n^{-3}\), the covariance kernel scales by \(n^{2\Delta}\), and \(x_1/n\to2w_1/|w|^2\). Put

\[
K(w)=|w|^{-2\Delta},\qquad
W(w)=F(w)(K*F)(w),\qquad D=\int_{\mathbb R^3}W(w)\,dw>0.
\]

The resulting asymptotics are

\[
Q(h_n,h_n)\sim n^{2\Delta-6}D,\qquad
Q(x_1\widehat h_n,\widehat h_n)\sim nC_\kappa,
\tag{27}
\]

where

\[
C_\kappa=\frac2D\int_{\mathbb R^3}
\frac{w_1}{|w|^2}W(w-\kappa e_1)\,dw.
\tag{28}
\]

The notation \(Q(x_1\widehat h_n,\widehat h_n)\) uses the stereographic coordinate \(x_1(u)\); the equal Euclidean statement is \(Q(x_1f_n,f_n)\).

Here are the domination and sign details. On a fixed north chart, (26) bounds the rescaled profile by \(C_{p,\kappa}(1+|w|)^{-2p}\), and \(|x_1|/n\le2/|w|\). The locally integrable singularities \(|w-z|^{-2\Delta}\) and \(|w|^{-1}\), together with these tails, dominate both integrals. Outside that chart, (26) makes the \(L^2\) norm \(O(n^{-2p})\), and \(x_1\) is bounded there. Inside the chart, \(\|h_n\|_2=O(n^{-3/2})\) and \(\|x_1h_n\|_2=O(n^{-1/2})\). Boundedness of the \(Q\) operator therefore bounds the weighted cross term by \(O(n^{-2p-1/2})=o(n^{2\Delta-5})\), and the unweighted cross term is smaller still on its corresponding principal scale. This proves (27).

Also \(W(w)\le C(1+|w|)^{-2p-2\Delta}\). After writing \(w=y+\kappa e_1\), split its integral between \(|y|\le\kappa/2\), \(|y|>\kappa/2\) with \(|y+\kappa e_1|>\kappa/4\), and the remaining ball about \(-\kappa e_1\). Dominated convergence on the first region and the displayed tail bound on the other two give

\[
\kappa\int
\frac{\kappa+y_1}{|\kappa e_1+y|^2}W(y)\,dy
\longrightarrow D.
\tag{29}
\]

Thus \(C_\kappa\sim2/\kappa>0\) as \(\kappa\to\infty\). Choose one sufficiently large finite \(\kappa\) and retain it. No monotonicity of the oscillatory profile \(F\) is assumed.

Let \(U_{a,n}\) be the scalar observation of this normalized source inside \(Z_{a,L_n}\). Positive-source Ising fourth-moment domination and independent Gaussian noise give

\[
\limsup_{a\to0}\operatorname{Var}(U_{a,n}^2)
\le2(1+\varepsilon^2)^2
\tag{30}
\]

at every fixed \(n\). Positivity is used here only for this deliberately nonnegative source; the same estimate has not been asserted for arbitrary signed harmonic coefficients.

Apply (23), first taking the mesh limit at fixed \(n,R\), then removing \(R\), and finally using (27). This proves the genuine native lower bound

\[
\boxed{
\begin{aligned}
&\liminf_{n\to\infty}\frac1{n^2}
\liminf_{R\to\infty}\liminf_{a\to0}
\left\|\mathbb E[\mathcal S_{a,R}\mid Z_{a,L_n}]\right\|_2^2\\
&\hspace{12mm}\ge
\frac{2(\tfrac32-\Delta)^2C_\kappa^2}{(1+\varepsilon^2)^2}>0.
\end{aligned}}
\tag{31}
\]

The transport piece satisfies the same lower bound. Its quadratic pairing is the negative of the scalar one after the mesh and physical-cutoff limits, since the combined angular quadratic pairing is zero. For a general sufficiently large \(L\), use \(n=\lfloor(L-p)/(2p)\rfloor\); the same detector is contained in \(Z_{a,L}\). Hence both squared posterior norms have a positive lower bound proportional to \(L^2\), with the indicated order of limits. The estimate holds even for a conformally invariant interacting candidate, when the complete angular score itself vanishes.

Thus separate subquadratic bounds for the scalar and transport posterior norms are false under the retained assumptions. Bounding the two norms by a triangle inequality cannot prove even the weakened target (4). The signed sum remains essential. One can remove their common quadratic projection using the actual quadratic-polynomial Gram matrix of the noisy record; that algebraic cancellation does not estimate the remaining higher-order response.

## Remaining estimate

The native projected response is now subject to two different quantitative facts:

* Any nonzero full angular defect forces at least quadratic growth of the combined information, by dilation and harmonic localization.
* The scalar and transport projections separately already have at least quadratic information growth, from an explicit quadratic component that cancels in their sum.

No upper bound improving the known \(O(L^5)\) covariance estimate for the combined score has been proved. The unresolved work is a signed estimate after the stated mesh and physical-cutoff limits, or a weighted posterior-covariance lower bound in (18). Ordinary local DLR orthogonality controls the unconditioned defects; it does not preserve a finite covariance range after conditioning on the field record. No posterior ferromagnetic inequality, changing noise level, or replacement-model counterexample is used to bridge this gap.
