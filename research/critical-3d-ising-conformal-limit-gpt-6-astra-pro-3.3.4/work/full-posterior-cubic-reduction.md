# Complete posterior energy from a cubic cumulant and a controlled Hermite tail

Date: 2026-10-08 UTC. Ising 3.3.4, research batch 13. Author: root, with the amplified-channel tail proved independently by posterior13 in [the tail manuscript](gaussian-complete-posterior-tail.md). **Status: proof candidate; complete non-author review pending.** The original fixed-power, full-mesh, non-Gaussian conformal-limit conjunction remains unresolved.

The new conclusion concerns the complete microscopic observation experiment on the original SQ radii, at an explicit polynomially vanishing strength. It uses only fourth-cumulant control for its low Hermite part. It does not sum the growing constants in fixed raw-spin degree estimates, invoke a sixth-cumulant sign, or replace the Ising prior by a Gaussian prior.

## 1. Statement in the unchanged critical model

All infinite-state expectations refer to the prescribed critical free, zero-field, unit-coupling nearest-neighbor Ising state on \(\mathbb Z^3\). On the already fixed SB/SQ radii \(R_j=\lfloor n_j/16\rfloor\), set
\[
\begin{gathered}
w_x=e^{-|x|_2^2/(2R^2)},\quad W=\sum_xw_x,\quad
X=\sum_xw_x\sigma_x,\quad F_i=E[X\sigma_i],\\
\lambda=F_0,\quad V=EX^2,\quad
D=-\kappa_4(X),\quad \delta=D/(2V^2),\quad L_R=1+\log R.
\end{gathered}
\tag{PC1}
\]
The Gaussian observation and independent erasure record have exactly the original matched precisions and probabilities
\[
s_i=\alpha w_i/\lambda,\qquad
\pi_i=\frac{s_i}{1+s_i},\qquad
Y_i=\sqrt{s_i}\sigma_i+Z_i,\qquad
\mathsf E=(\xi,\sigma_{\{i:\xi_i=1\}}).
\tag{PC2}
\]
Every absence flag is retained. Let \(P_G=E|E[X\mid Y]|^2\) and \(P_E=E|E[X\mid\mathsf E]|^2\). Write \(q_G\) for the complete Gaussian linear prediction energy and
\[
Q_{1,E}=E_B\|P_{1,B}X\|_2^2
\tag{PC3}
\]
for the original complete mask-adaptive linear spin prediction energy. These are different linear spaces.

**Theorem.** For every fixed \(0<\varepsilon<1\), take \(\alpha_R=R^{-\varepsilon}\). There are constants \(C_\varepsilon,R_\varepsilon\), independent of the defect, such that on the existing SQ sequence, for \(R\ge R_\varepsilon\),
\[
0\le \frac{P_G-q_G}{\alpha_R^3V}
\le C_\varepsilon\{\delta_R^{2/3}+R^{-\varepsilon}\},
\tag{PC4}
\]
\[
0\le \frac{P_E-Q_{1,E}}{\alpha_R^3V}
\le C_\varepsilon\{\delta_R^{2/3}
+R^{-\varepsilon}+R^{\varepsilon-1}\sqrt{L_R}\}.
\tag{PC5}
\]
In particular, at \(\alpha_R=R^{-1/2}\),
\[
\boxed{\quad
0\le \frac{P_E-Q_{1,E}}{\alpha_R^3V}
\le C\{\delta_R^{2/3}+\sqrt{L_R/R}\}.
\quad}
\tag{PC6}
\]
No complexity restriction is imposed on either complete posterior. The theorem supplies no positive lower bound for these advantages. Its scale sequence and strength schedule are part of its conclusion; it is not an all-width or all-strength theorem.

## 2. The spatial inputs and the existing cubic source estimate

The published 3.3.3 SB6–SB16 and GHSC2, at fixed commit [3e02da8521761cc4eb9cde1e75f6026c16565fb2](https://github.com/TheorySwampland/ising-model/commit/3e02da8521761cc4eb9cde1e75f6026c16565fb2), give
\[
\begin{gathered}
W\asymp R^3,\quad cR^{3/2}\le\lambda\le CR^2,\quad
w_i\lambda\le F_i\le\lambda,\quad V\asymp W\lambda,\\
G(i,j)\le C(\lambda/W)
\max\{1,[R/(1+|i-j|_\infty)]^{3/2}\}.
\end{gathered}
\tag{PC7}
\]
Here and below constants may depend on the fixed SQ quasirecord constant. Root directly read SB1–SB19 and GHSC1–GHSC4 in the current pinned manuscripts. The earlier fully reviewed SQ construction is retained as a spatial premise; no unrelated sequence is intersected with it.

For completeness, the cubic estimate needed here can be reconstructed in a few lines. The labelled finite-current fourth inequality is
\[
0\le U(x,i,j,k):=-\kappa_4(\sigma_x,\sigma_i,\sigma_j,\sigma_k)
\le 2\min\{G_{xi}G_{jk},G_{xj}G_{ik},G_{xk}G_{ij}\}.
\tag{PC8}
\]
It includes coincident labels, by the distinct-leaf limiting argument in [contact-removal §1](contact-removal.md). Its switching input is dimension independent. Set
\[
H_3(i,j,k)=\sum_xw_xU(x,i,j,k),\quad
\mu_i=w_i/W,\quad a_3=WH_3/\lambda^2.
\]
Positive source summation in PC8 and PC7 gives
\[
0\le a_3(i,j,k)\le C\max\{1,[R/(1+\operatorname{diam}_\infty\{i,j,k\})]^{3/2}\},
\quad
\int a_3\,d\mu^3=\frac{D}{W^2\lambda^2}\le2\delta.
\tag{PC9}
\]
For \(t\) above a fixed constant, the event \(a_3>t\) forces both other labels into a ball of radius \(R(C/t)^{2/3}\) around the first. If this radius is below one the event is empty; otherwise each ball has \(\mu\)-mass at most \(Ct^{-2}\). Thus
\[
\mu^3(a_3>t)\le Ct^{-4},\qquad
\int_{\{a_3>M\}}a_3^2\,d\mu^3\le CM^{-2}.
\]
The low part is at most \(2M\delta\). Taking \(M=C_0\delta^{-1/3}\) proves the already published SB16 estimate
\[
\boxed{\quad
\sum_{i,j,k}w_iw_jw_kH_3(i,j,k)^2
\le CW\lambda^4\delta^{2/3}.
\quad}
\tag{PC10}
\]
The all-coincident atom and every partial coincidence are included. The formal \(\delta=0\) limit follows from nonnegativity and zero mass.

The GLM9–GLM10 square-kernel calculation gives, for any finite observation restriction and then the complete one,
\[
\kappa:=\|S^{1/2}GS^{1/2}\|\le\alpha,\qquad
T:=\sum_{i,j}s_is_jG_{ij}^2\le C_0\alpha^2L_R.
\tag{PC11}
\]
The operator estimate follows from the weighted Schur test with \(\sqrt w\) and \(G*w\le\lambda\). The logarithm in the square sum comes from one bounded contribution on each dyadic annulus; it has not been omitted.

## 3. Exact Gaussian density algebra and the residual source

First work in a finite free box \(H\), with target \(X_H=\sum_{x\in H}w_x\sigma_x\), finite observations \(I\subset H\), and the same infinite-state parameters \(\lambda,s_i\). For this section suppress H. Put
\[
u_i=\sqrt{s_i}\sigma_i,\quad A=E[uu^T],\quad
v=E[Xu],\quad b=(I+A)^{-1}v,\quad d_i=\sqrt{s_i}b_i.
\tag{PC12}
\]
Finite-free covariance domination gives PC11 with the same upper bounds. Since \(F_i\le\lambda\),
\[
\|v\|^2=\sum_{i\in I}s_iF_i^2
\le\alpha\sum_{i\in I}w_iF_i\le\alpha V_H,
\qquad \|b\|^2\le\|v\|^2.
\tag{PC13}
\]
The latter uses \(A\succeq0\).

Define
\[
\ell(y)=E e^{u\cdot y-|u|^2/2},\quad
n(y)=E[Xe^{u\cdot y-|u|^2/2}],\quad
h(y)=n(y)-\ell(y)b\cdot y.
\tag{PC14}
\]
Here \(|u|^2=\sum_i s_i\) is deterministic. The Gaussian reference is standard product noise \(\gamma_I\), and the actual output law is \(\ell\,d\gamma_I\). Exact linear regression gives
\[
q_G=v^T(I+A)^{-1}v,\qquad
P_G-q_G=\int h(y)^2/\ell(y)\,d\gamma_I(y).
\tag{PC15}
\]
Indeed \(\int n\,b\cdot y=b\cdot v\) and \(\int\ell(b\cdot y)^2=b^T(I+A)b=b\cdot v\).

Let \(\mathcal H_k\) be the orthogonal Gaussian Hermite projection of total degree k. With
\[
X^\circ=X-\sum_{i\in I}d_i\sigma_i=X-b\cdot u,
\]
one has \(E[X^\circ u]=v-Ab=b\). The Hermite generating identity is
\[
\int h(y)e^{t\cdot y-|t|^2/2}\,d\gamma_I(y)
=E[X^\circ e^{t\cdot u}]-(b\cdot t)E e^{t\cdot u}.
\tag{PC16}
\]
It follows by integrating the two Gaussian exponentials and the factor \(b\cdot y\); it holds with every repeated coordinate. Global spin flip makes h odd. PC16 gives \(\mathcal H_1h=0\), and
\[
\mathcal H_3h
=\frac1{3!}\sum_{i,j,k\in I}
\kappa_4(X^\circ,u_i,u_j,u_k)\,H_{ijk}(y),
\quad
\|\mathcal H_3h\|_2^2
=\frac1{3!}\sum_{i,j,k\in I}
|\kappa_4(X^\circ,u_i,u_j,u_k)|^2.
\tag{PC17}
\]
The Wick Hermite tensor is
\(H_{ijk}=y_iy_jy_k-y_i\mathbf1_{j=k}-y_j\mathbf1_{i=k}-y_k\mathbf1_{i=j}\).
No higher cumulant or raw-spin projection is hidden in PC17.

The residual coefficients have a useful pointwise bound. The equation for d is
\[
(I+SG_I)d=SF_I.
\]
On the norm \(\|z\|_{w,\infty}=\max_{i\in I}|z_i|/w_i\), the matrix \(SG_I\) has norm at most \(\alpha\), while \(\|SF_I\|_{w,\infty}\le\alpha\). Hence its Neumann series gives
\[
|d_i|\le\frac{\alpha}{1-\alpha}w_i.
\tag{PC18}
\]
At \(\alpha<1/2\), the full-box residual is itself a nonnegative source. Only the weaker bound \(|\operatorname{coeff}_xX^\circ|\le (1-\alpha)^{-1}w_x\) is needed: PC8 then bounds its absolute fourth tensor by \((1-\alpha)^{-1}H_3\).

After the fixed-window free-volume passage described in §8, PC10 and PC17 imply
\[
\|\mathcal H_3h\|_2^2
\le C(\alpha/\lambda)^3W\lambda^4\delta^{2/3}
\le C\alpha^3V\delta^{2/3}.
\tag{PC19}
\]
The last comparison is \(V\asymp W\lambda\). This is the direct same-source cubic budget applied to the exact deterministic Gaussian regression residual; its source coefficient bound is different from an erasure-mask Schur argument.

## 4. Likelihood weighting does not destroy the cubic estimate

The independently audited GLM5 yields
\[
M_2:=(E_\gamma\ell^{-2})^{1/2}
\le \exp\{T[J(\kappa)+1]\},\qquad
J(\kappa)=\frac{-\log(1-\kappa)-\kappa}{\kappa^2},
\quad J(0)=1/2.
\tag{PC20}
\]
Gaussian hypercontractivity gives \(\|f_3\|_4^2\le27\|f_3\|_2^2\) on the third chaos. Thus Hölder and PC19 give
\[
\int|\mathcal H_3h|^2/\ell\,d\gamma
\le27M_2\|\mathcal H_3h\|_2^2
\le C M_2\alpha^3V\delta^{2/3}.
\tag{PC21}
\]
Appendix A recalls a dimension-independent proof of the precise Gaussian inequality. This estimate uses the full likelihood denominator.

## 5. Amplified precision controls all higher Hermite degrees

This is the new tail mechanism proved in detail by posterior13 in [gaussian-complete-posterior-tail.md](gaussian-complete-posterior-tail.md). We reproduce its central finite calculation to fix the constants needed for the scale argument.

Fix \(0<\eta<1/4\), suppose \(\alpha<\eta/3\), and put \(c=\eta/\alpha>3\), \(\rho=c^{-1/2}\). Let \(\ell',n'\) be PC14 for precision \(cS\), and \(f'=\log\ell'\), \(m'=n'/\ell'\). The auxiliary experiment retains the same Ising prior and every observation coordinate. Gaussian convolution gives
\[
\mathcal T_\rho\ell'=\ell,\qquad
\mathcal T_\rho n'=n,\qquad
h=\mathcal T_\rho g,
\]
\[
g=n'-\sqrt c\,(b\cdot y)\ell'
+\frac{c-1}{\sqrt c}\,b\cdot\nabla\ell'.
\tag{PC22}
\]
The multiplication identity is
\(y_i\mathcal T_\rho f=\rho^{-1}\mathcal T_\rho[y_if-(1-\rho^2)\partial_if]\).
It can be checked directly on Hermite polynomials. The gradient term in PC22 is essential.

Let \(Z_2=E_\gamma(\ell')^2\) and \(d\nu_2=(\ell')^2d\gamma/Z_2\). Original DSS arbitrary-field covariance comparison and FKG give
\[
0\preceq\nabla^2 f'\preceq\eta I,\qquad
\|\nabla^2f'\|_{\mathrm{HS}}^2\le c^2T,\qquad
Z_2\le\exp\{c^2T/(1-2\eta)^2\}.
\tag{PC23}
\]
The last inequality is GLM6 at q=2. The law \(\nu_2\) is even and has curvature at least \(1-2\eta\).

All three scalar functions \(m'\), \(b\cdot y\), and \(b\cdot\nabla f'\) are odd, hence have zero \(\nu_2\)-mean. The first has gradient coordinates
\(\sqrt{cs_i}\operatorname{Cov}_{\sqrt{cS}y}(X,\sigma_i)\), whose absolute values are at most \(\sqrt{cs_i}F_i\) by DSS and the nonnegative original source. The other two gradients have norms at most \(\|b\|\) and \(\eta\|b\|\). Poincaré under \(\nu_2\) therefore gives
\[
\begin{split}
\|n'\|_2^2&\le Z_2\,c\|v\|^2/(1-2\eta),\\
\|(b\cdot y)\ell'\|_2^2&\le Z_2\|b\|^2/(1-2\eta),\\
\|b\cdot\nabla\ell'\|_2^2&\le Z_2\eta^2\|b\|^2/(1-2\eta).
\end{split}
\]
Using PC13, \((c-1)^2/c\le c\), and the three-term square bound in PC22 proves
\[
\|g\|_2^2
\le \frac{3\eta(2+\eta^2)}{1-2\eta}\,V_H
\exp\{c^2T/(1-2\eta)^2\}.
\tag{PC24}
\]
This bound has no factor involving the number of observation coordinates or \(\sum_i s_i\).

Let \(h_{>3}=\sum_{k\ge5,\ k\ {\rm odd}}\mathcal H_kh\). From PC22, Hermite spectral contraction and \(\|\mathcal T_{1/\sqrt3}f\|_4\le\|f\|_2\),
\[
\|h_{>3}\|_4^2
\le\|\mathcal T_{\sqrt{3/c}}\mathcal H_{\ge5}g\|_2^2
\le(3/c)^5\|g\|_2^2.
\]
Hölder and PC24 imply
\[
\boxed{\quad
\int h_{>3}^2/\ell\,d\gamma
\le C_\eta M_2\,\alpha^5V_H
\exp\{c^2T/(1-2\eta)^2\}.
\quad}
\tag{PC25}
\]
This is a bound on the entire infinite Hermite tail of the finite-coordinate likelihood residual. It does not truncate the observed coordinates or use a finite raw-spin degree approximation to the posterior.

## 6. The compatible scale and strength limit

Choose \(\alpha_R=R^{-\varepsilon}\). By PC11,
\[
T\le C_0R^{-2\varepsilon}L_R,\qquad
M_2\le C_\varepsilon,\qquad
\frac{c^2T}{(1-2\eta)^2}
\le a_\eta L_R,\quad
a_\eta=\frac{C_0\eta^2}{(1-2\eta)^2}.
\]
Take a fixed \(\eta=\eta(\varepsilon)>0\) so small that \(a_\eta\le\varepsilon\). Eventually \(\alpha_R<\eta/3\). PC25 divided by \(\alpha_R^3V\) is at most
\[
C_\varepsilon R^{-2\varepsilon+a_\eta}
\le C_\varepsilon R^{-\varepsilon}.
\tag{PC26}
\]
The choice of \(\eta\) and the scale threshold do not depend on \(\delta_R\).

Since \(h=\mathcal H_3h+h_{>3}\), the weighted two-term square bound, PC15, PC21 and PC26 prove PC4. The auxiliary precision equals \(\eta w/\lambda\); it is fixed in normalized strength while the actual normalized strength vanishes. Its likelihood moments may grow polynomially in R, and this growth has been explicitly paid by Hermite damping. A claim of uniform auxiliary moments would be false on the strength of these bounds alone.

## 7. Transfer to the complete original erasure advantage

The complete EG theorem and the sharper GLM11 spatial estimate give
\[
|P_E-P_G|\le C\alpha^2V\sqrt{L_R}/R
\tag{PC27}
\]
on the same SQ radii and for the same target. Their arbitrary-field/normalized-pin hypotheses are independently audited in [review-complete-posterior-tools.md](review-complete-posterior-tools.md).

There is no need to compare the two complete linear optimizers. The erasure variables \(\xi_i\sigma_i/\pi_i\) and Gaussian variables \(Y_i/\sqrt{s_i}\) have the same covariance \(G_I+S^{-1}\) and target covariance \(F_I\). Their shared deterministic linear score is exactly
\[
q=F_I^T(G_I+S^{-1})^{-1}F_I=q_G.
\tag{PC28}
\]
For each realized mask, a deterministic Horvitz-weighted linear predictor is an allowed member of the complete mask-adaptive linear space. Hence \(Q_{1,E}\ge q_G\). Together with nested projection positivity this gives
\[
0\le P_E-Q_{1,E}
\le |P_E-P_G|+(P_G-q_G).
\tag{PC29}
\]
Dividing by \(\alpha_R^3V\) proves PC5 and PC6. We do not assert \(Q_{1,E}=q_G\). The inequality direction in PC29 is sufficient.

## 8. Finite boxes, full sources, and complete countable observations

The finite proofs first use \(X_H=\sum_{x\in H}w_x\sigma_x\) and \(I\subset H\). Thus an observed site never lies outside the magnetic support during the pointwise residual-source argument. The mask parameters and the spatial upper envelope are always those of the prescribed infinite state.

Fix R, \(\alpha\), and a finite I, and exhaust free boxes H. The full-box sources converge in each fixed finite moment to the infinite summable source: first compare to a fixed finite source cutoff using its deterministic \(\ell^1\) tail, then use the finite-marginal free-volume limit. In particular \(V_H\to V\) and \(D_H\to D\); no monotonicity of the fourth cumulant in the couplings is used.

The finite likelihood and target-first-moment density converge pointwise, and finite-coordinate scores converge by the finite Gaussian-mixture bound and the source-tail contraction. The vectors \(F_{H,I}\), covariances and linear scores converge. For the cubic norm, the finite version of PC9 has exact mass \(D_H/(W^2\lambda^2)\), and the same infinite-state pointwise envelope dominates it. Its weak-L4 interpolation therefore passes to PC19 with D. One can instead first pass every fixed tensor and then use the positive deterministic PC10 sum. Either route includes all repeated labels and avoids assuming \(D_H\le D\).

Only after this passage increase I to the full lattice. Conditional expectations for both experiments converge in L² by the martingale theorem. The finite Gaussian linear subspaces increase to their complete closed linear span, so \(q_{G,I}\uparrow q_G\). The erasure mask is almost surely finite at fixed R because \(\sum_i\pi_i<\infty\); its complete mask-adaptive linear scores also converge, either by the increasing spaces or by eventual equality of realized restrictions and the bound V. All bounds above are uniform in I. Taking the resulting scalar score limits proves PC4–PC6 for the complete countable records. It is unnecessary to identify an infinite-dimensional inverse matrix pointwise or assume the Gaussian noise sequence belongs to \(\ell^2\).

The full likelihood construction in GLM supplies an equivalent countable Gaussian reference if desired. The proof here can pass the finite-window score inequalities directly. Finally, and only then, let R vary on its existing SQ sequence with the specified \(\alpha_R\).

## 9. New content, limitations, and the earlier unsuccessful route

The spatial cubic budget is SB16; the Gaussian normalization is GHSC2; likelihood moments and the sharper complete channel comparison are GLM/EG. The new low-layer step is PC16–PC19 for the exact Gaussian linear residual. The new tail step PC22–PC26 is posterior13's strengthened-precision argument, with root checking its multiplication formula, weighted norm, and scale closure. The common linear score was already present in SO/PS and is freshly reconstructed in PC28; the inequality \(Q_{1,E}\ge q_G\) is what transfers the new bound.

A first attempt kept the auxiliary precision ratio c fixed. Its generic tail bound, after cubic normalization, retained negative powers of \(\alpha\) and required a Hermite cutoff growing with \(\log(1/\alpha)\). Existing fixed-degree results alone did not justify that passage. The present proof changes c to \(\eta/\alpha\), pays the resulting polynomial likelihood cost through PC23, and retains the exact derivative correction in PC22. Merely applying OU contraction to n while dropping \(\ell b\cdot y\) would not prove this result.

The conclusion is an upper bound for complete quadratic prediction advantages on one existing scale sequence and a specified class of strength schedules. It does not establish finite smooth-record sufficiency, identify the complete posterior random law, transfer arbitrary signed decision problems, construct a positive normalized advantage, prove a positive critical Binder liminf, or settle the original fixed-power, full-field, OS and full Möbius-covariance conjunction.

## Appendix A. The Gaussian hypercontractive constant used above

This appendix records the classical Gaussian argument so that no dimension-dependent approximation theorem is implicit in PC21 or PC25. Let \(P_t=\mathcal T_{e^{-t}}\) be the Ornstein–Uhlenbeck semigroup on standard finite-dimensional Gaussian space. For smooth positive f, integration by parts, convergence to its mean, and \(\nabla P_t=e^{-t}P_t\nabla\) give
\[
\operatorname{Ent}_\gamma(f)
=\int_0^\infty E_\gamma\frac{|\nabla P_tf|^2}{P_tf}\,dt
\le\frac12 E_\gamma\frac{|\nabla f|^2}{f}.
\]
The inequality follows from weighted Cauchy–Schwarz inside the Markov kernel and invariance. Setting \(f=z^2\) yields
\(\operatorname{Ent}_\gamma(z^2)\le2E_\gamma|\nabla z|^2\).
Bounded positive smooth approximations justify the computation first; truncation and monotone regularization give the required Lp extensions.

For \(u=P_tf\), \(q(t)=1+e^{2t}\), differentiation and the preceding logarithmic Sobolev inequality applied to \(u^{q/2}\) give
\[
\frac d{dt}\log\|u\|_{q(t)}
=\frac{q'}{q^2}\frac{\operatorname{Ent}(u^q)}{Eu^q}
-(q-1)\frac{E[u^{q-2}|\nabla u|^2]}{Eu^q}\le0.
\]
Here \(q'=2(q-1)\). Positivity of the semigroup handles signed functions by \(|P_tf|\le P_t|f|\), and approximation extends from bounded functions to L². At \(e^{2t}=3\) this proves
\(\|\mathcal T_{1/\sqrt3}f\|_4\le\|f\|_2\).
Its action on a degree-k Hermite chaos is multiplication by \(3^{-k/2}\), yielding the constants in §4 and §5. The inequality and the entropy method are classical Gaussian hypercontractivity; this reconstruction claims no new priority.
