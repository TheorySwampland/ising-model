# Uniform genuine-deletion output bounds and two-way relative entropy

Adopted in Ising 3.3.3, batch 72, with the [complete independent nonauthor review](review-uniform-genuine-deletion-output-relative-entropy.md). The frozen 489-LF body is unchanged. The theorem gives uniform genuine-free-domain matched-density bounds and averaged two-way relative entropy for actual small-strength bulk outputs on the original SQ. It does not bound the actual deletion likelihood second moment or establish a native lower floor. [Sources, roles and exact limit order](../input/genuine-deletion-output-source-audit.md).

2026-10-08 UTC. Unit **Ising 3.3.3**. New author manuscript by **review_native_initial_cost**, with root's author-side contributions disclosed in Section 10. This is a new continuation of the published CLK, FO, MG, BD and NW/ID interfaces. It is not a recovery of any unavailable old manuscript. Complete independent nonauthor review of this new exact text is still required.

The result keeps the original diagonal Gaussian observation rates on the original SQ sequence. Every removed spin becomes a zero signal, hence pure observation noise. First, the covariance-matched output density estimates hold uniformly over genuine deterministic free deletions, with the **original** Binder defect and normalizers. Second, a finite transportation calculation compares two actual output laws in both relative-entropy directions. Averaging this comparison over the already constructed original ordered pair-source-plus-vacuum component law yields a positive-strength relative-entropy budget tending to zero on any specified same-SQ Binder-vanishing branch.

The result is not a bound on the second moment of the density ratio between those two actual outputs. In particular, it does not prove the missing \(\Xi\) budget, a native-current floor or a scale-first hard-boundary recovery. It does not assert existence of a Binder-vanishing branch or solve the original non-Gaussian conformal-limit problem.

## 1. Original parameters and actual holed experiments

Let \(\mu\) be the prescribed critical free nearest-neighbor zero-field Ising state on \(\mathbb Z^3\), with covariance \(G(i,j)=E_\mu\sigma_i\sigma_j\). Retain exactly the existing SQ radii \(R\in\mathcal R\), and set
\[
\begin{gathered}
w_i=e^{-|i|_2^2/(2R^2)},\quad W=\sum_iw_i,\quad
\lambda=\sum_iw_iG(0,i),\quad X_w=\sum_iw_i\sigma_i,\\
V=E_\mu X_w^2,\qquad D=-\kappa_4^\mu(X_w)=2V^2\delta,\qquad
q_i=w_i/\lambda .
\end{gathered}
\tag{DO1}
\]
Here \(0\le\delta\le1\), \(V\asymp W\lambda\), and \((G*w)(i)\le\lambda\). The same-SQ inputs, as specified in [MG] and [NW], include
\[
W\asymp R^3,\quad \lambda\ge cR^{3/2},\quad
G(i,j)\le C\frac{\lambda}{W}
\max\{1,(R/(1+|i-j|_\infty))^{3/2}\}.
\]
The Gaussian weight has its original full lattice ball and tail bounds; the resulting triangle estimate is recalled in DO7. NW's second bound in DO25 also uses its established critical infrared bound \(G(i,j)\le C/(1+|i-j|_\infty)\). No new record subsequence is selected. Fix \(0<\alpha_0\le1/64\) within the already specified BD small-strength range, and \(0\le\alpha\le\alpha_0\).

A domain \(H\) is an induced subset of the cubic lattice, initially finite, with precisely the original \(\beta_c\) couplings on its surviving edges and free boundary. Define
\(\zeta_i^H=\sigma_i\) for \(i\in H\) and \(\zeta_i^H=0\) otherwise. For a finite observation set \(I\), write
\[
\begin{gathered}
S_I=\operatorname{diag}(\alpha q_i:i\in I),\qquad
Y_i=\sqrt{\alpha q_i}\,\zeta_i^H+N_i,\quad N_i\ {\rm iid}\ N(0,1),\\
p_{H,I}=\mathcal L(Y_I),\qquad
G_H(i,j)=E_H[\zeta_i^H\zeta_j^H],\\
A_{H,I}=\sqrt{S_I}G_{H,I}\sqrt{S_I},\qquad
C_{H,I}=\mathrm{Id}_I+A_{H,I},\qquad
Q_{H,I}=N(0,C_{H,I}).
\end{gathered}
\tag{DO2}
\]
Noises are independent of spins. \(Q_{H,I}\) matches the exact zero mean and covariance of the actual \(p_{H,I}\). It is a reference law, not a Gaussian replacement for the spin prior. A removed coordinate has signal zero, not an independent fair-spin signal. Empty \(H\) gives pure noise.

The rates \(q_i\), \(\lambda\), \(V\), \(D\), \(W\) and index weights \(w_i/W\) in the proof always come from DO1. They are not recomputed on \(H\), on a surviving source, or on \(I\). Infinite induced free domains and complete countable records are constructed in Section 5 after the uniform finite bounds.

## 2. Fourth comparison transfers the original Binder budget to every free hole

Embed a finite \(H\) into a finite containing lattice graph \(K\). First set every coupling incident to \(K\setminus H\) to zero and every source coefficient there to zero. The auxiliary isolated fair spins contribute nothing to \(X_{w\mathbf1_H}\). Apply the published finite comparison [CLK], equation CLK16, with all repeated physical labels. Increase the couplings to those of \(K\); then enlarge the nonnegative source coefficients from \(w\mathbf1_H\) to \(w\mathbf1_K\). The latter step uses the entrywise nonnegativity of the fourth deficit. Consequently
\[
0\le D_H:=-\kappa_4^H(X_{w\mathbf1_H})
\le-\kappa_4^K(X_{w\mathbf1_K})\le D,\qquad
V_H:=E_H X_{w\mathbf1_H}^2\le V,\qquad
0\le G_H(i,j)\le G(i,j).
\tag{DO3}
\]
For the last fourth-order bound, exhaust finite free \(K\) with \(R\) fixed. Fixed finite spin moments converge, and the deterministic summable \(w\) tail controls all second and fourth moments. Thus the limit is the original \(D\). The isolated variables used in the comparison are not part of the actual signals in DO2. This argument uses only the proved fourth-order coupling comparison, not an all-order coupling monotonicity theorem.

The finite common-positive-source absolute cumulant theorem [FO], FO19–FO21, gives, for each fixed integer \(r\ge2\),
\[
\sum_{i_1,\ldots,i_{2r}}\prod_{j=1}^{2r}w_{i_j}
\left|\kappa_{2r}(\zeta_{i_1}^H,\ldots,\zeta_{i_{2r}}^H)\right|
\le C_r V_H^{r-2}D_H\le C_r V^{r-2}D .
\tag{DO4}
\]
For \(r=2\), the left side is \(D_H\); no zero-variance division is used. Empty \(H\) is immediate. FO proves this finite absolute-mass statement from the scalar positive-source Lee–Yang deficit, ordinary pointwise Wick domination and induction over proper even partitions. No alternating sign for mixed higher cumulants is required. All ordered physical coincidences are included.

Let \(\varpi_i=w_i/W\) on the **original full lattice**, and
\[
F_{r,H}(\boldsymbol i)
=(W/\lambda)^r\left|\kappa_{2r}(\boldsymbol\zeta^H_{\boldsymbol i})\right|.
\]
DO4 and \(V\asymp W\lambda\) give \(\int F_{r,H}\,d\varpi^{2r}\le C_r\delta\). For the complementary higher-integrability bound, use the finite all-label pair-avoidance majorant in FO. Its square is a finite sum of fractional matching graphs with weighted vertex degree two and each pair edge weight at most \(2-2/(r+1)\). Replace every nonnegative \(G_H\) factor in that majorant by the original \(G\), justified by DO3.

Raising the square majorant to \(1+1/(2r)\) produces pair exponent at most \(2-1/(r+1)<2\). A cluster of \(a\ge3\) formal vertices has internal exponent at most \(a(1+1/(2r))\), and
\[
3(a-1)-\tfrac32a(1+1/(2r))>0\qquad(r\ge2,\ a\ge3).
\]
These are exactly the strict margins of FO's discrete minimum-spanning-tree sum, including microscopic coincidences, short-edge Gaussian ball masses and the unconstrained long-edge bin. Hence
\[
\int F_{r,H}^{\,2+1/r}\,d\varpi^{2r}\le C_r,\qquad
\int F_{r,H}^2\,d\varpi^{2r}\le C_r\delta^{1/(r+1)}.
\tag{DO5}
\]
The second inequality is Hölder interpolation: with \(p=2+1/r\), the power of the \(L^1\) integral is \((p-2)/(p-1)=1/(r+1)\). No surviving-site probability measure replaces \(\varpi\).

For \(u=\sqrt{S_I}\zeta_I^H\), multilinearity gives the uniform tensor bound
\[
\|\kappa_{2r}(u^{\otimes2r})\|_{\rm HS}^2
=\left(\frac{\alpha}{\lambda}\right)^{2r}
\sum_{\boldsymbol i\in I^{2r}}\prod_jw_{i_j}
|\kappa_{2r}(\boldsymbol\zeta^H_{\boldsymbol i})|^2
\le C_r\alpha^{2r}\delta^{1/(r+1)} .
\tag{DO6}
\]
The constants are independent of \(H\) and \(I\). Covariance order \(r=1\) is excluded from this strict-integrability estimate. No growth control of \(C_r\) as \(r\to\infty\) is asserted or needed.

## 3. Uniform finite Fisher, Hessian and matched moments

Use the Schur vector \((\sqrt{w_i})_{i\in I}\), keeping its entries even at deleted coordinates. The original convolution bound and DO3 imply
\[
\|A_{H,I}\|\le\alpha,\qquad
\operatorname{Tr}(A_{H,I}^3)\le C\alpha^3 .
\tag{DO7}
\]
The trace comparison is a sum of nonnegative triangle products dominated by the original same-SQ triangle sum. For signed vectors one first uses \(|v|^TA_{H,I}|v|\). This is not a Loewner comparison between a deleted covariance and the original covariance.

Here and below all scores and Hessians in a finite output comparison are in the same **physical observation coordinates** \(y\). Put
\(h_H(y)=\log(dp_{H,I}/dQ_{H,I})(y)\).
The finite [MG] theorem, applied on \(H\), gives
\[
J_H:=E_{p_{H,I}}|\nabla_y h_H|^2
\le\operatorname{Tr}\!\left[A_{H,I}^3(\mathrm{Id}+A_{H,I})^{-1}\right]
\le C\alpha^3 .
\tag{DO8}
\]
Zero-signal coordinates just tensor an independent common Gaussian and contribute zero.

For clarity, the finite cancellation underlying DO8 is preserved. Write \(s_i=\alpha q_i\) and \(m_i(Y)=E[\zeta_i^H\mid Y_I]\). Gaussian innovation and [DSS] on the actual posterior with arbitrary real fields give
\(E\,m_i(Y)^2\le\sum_j s_jG_H(i,j)^2\).
The complete linear prediction energy of \(\zeta_i^H\) is
\(v_i^TC_{H,I}^{-1}v_i\), \(v_i=\sqrt{S_I}G_H(I,i)\).
The relative score equals the nonlinear-minus-linear prediction residual multiplied coordinatewise by \(\sqrt{s_i}\). Its squared mean is therefore the difference between the two weighted prediction energies. Only after that exact subtraction is the innovation upper bound applied. The two traces are \(\operatorname{Tr}A^2\) and \(\operatorname{Tr}(A^2(\mathrm{Id}+A)^{-1})\), whose difference is the trace in DO8. No unsupported covariance-matrix ordering is inserted.

Let \(B_H(y)=\sqrt{S_I}\operatorname{Cov}(\zeta_I^H\mid Y_I=y)\sqrt{S_I}\). It is positive semidefinite, and its entries are nonnegative and bounded by those of \(A_{H,I}\), by finite arbitrary-field DSS and FKG. Thus \(0\preceq B_H(y)\preceq\alpha\mathrm{Id}\) using the absolute-value quadratic form. Direct score differentiation yields
\[
\nabla_y^2 h_H(y)
=B_H(y)-A_{H,I}(\mathrm{Id}+A_{H,I})^{-1},
\qquad \|\nabla_y^2h_H(y)\|\le\alpha .
\tag{DO9}
\]
This is a physical-coordinate bound; a different whitening is not silently reused when two output laws are compared.

The positive and inverse matched moments of MG also remain uniform. For fixed \(p\ge1\), \(r\ge0\) with \(\max(p,r)\alpha_0<1\),
\[
E_{Q_{H,I}}\nu_H^p,\quad E_{Q_{H,I}}\nu_H^{-r}
\le \exp(C_{p,r,\alpha_0}\alpha^3),
\qquad \nu_H=dp_{H,I}/dQ_{H,I}.
\tag{DO10}
\]
The constants absorb the corresponding \(p(p-1)\) and \(r(r+1)\) factors. This uses MG's whitened relative-Hessian bound, strong-convexity/Poincaré control of likelihood tilts on \([-r,p]\), and its Fisher anchor at the actual tilt \(1\). At \(\alpha=0\), all densities are one. This is not an assertion of arbitrarily high moments at one fixed positive \(\alpha\).

## 4. Uniform matched density convergence: finite coefficients and a complete tail

Write \(A=A_{H,I}\), \(T=(\mathrm{Id}+A)^{-1/2}\), and \(z=TY\). The matched density \(\nu_H\) against standard Gaussian \(\gamma\) has the exact Fock transform
\[
E_\gamma\{\nu_H(z)e^{v^Tz-|v|^2/2}\}
=e^{-v^TTATv/2}E_H e^{v^TTu},\qquad u=\sqrt{S_I}\zeta_I^H .
\tag{DO11}
\]
The covariance term cancels exactly in its Taylor expansion at zero. Spin flip removes odd orders. Thus every nonconstant fixed Hermite coefficient is a finite sum over even partitions whose blocks have size at least four. This is the [BD] density argument, now with the uniform genuine-hole tensors DO6; it uses no uniform complex zero-free radius.

Use the convention \(\nu_H=1+\sum_{n\ge1}D_n:H_n/n!\). The norm of \(T\) is at most one. For a fixed partition of \(n\) slots into blocks \(2r_j\ge4\), the squared tensor-product norm is at most
\(C_n\alpha^n\delta^{\sum_j1/(r_j+1)}\).
Symmetrization contracts the Hilbert–Schmidt norm; there are finitely many such partitions at fixed \(n\). Consequently, for every integer \(m\ge2\),
\[
\sum_{1\le n\le2m}\frac{\|D_n\|_{\rm HS}^2}{n!}
\le C_m\alpha^4\delta^{1/(m+1)} .
\tag{DO12}
\]
The first three degrees vanish. No dimension-dependent tensor count is introduced.

For the tail, use the same actual prior on \(H\) and the stronger channel \(Y_4=2u+N_4\). Degrading it by \(Y=Y_4/2+\sqrt{3/4}N'\) recovers the weak channel. The corresponding whitened Gaussian Markov kernel has
\[
M=\tfrac12(\mathrm{Id}+A)^{-1/2}(\mathrm{Id}+4A)^{1/2},
\qquad
\|M\|^2\le\frac{1+4\alpha_0}{4(1+\alpha_0)}
\le\frac{17}{65},\quad 3\|M\|^2<1 .
\]
These matrix factors commute because they are functions of this same \(A\). This is not a commutativity assertion about two different domain covariances. The weak likelihood is the Mehler conditional expectation of the strong likelihood. DO10 at strength \(4\alpha\), with \(4\alpha_0\le1/16\), gives
\(E_{\gamma}\nu_{H,4}^2-1\le C\alpha^3\).
Hermite orthogonality and the degree-\(n\) multiplier \(M^{\otimes n}\) therefore give
\[
\sum_{n\ge1}3^n\frac{\|D_n\|_{\rm HS}^2}{n!}\le C\alpha^3,\qquad
\chi^2(p_{H,I}\Vert Q_{H,I})
\le C_m\alpha^4\delta^{1/(m+1)}
   +C\alpha^3\,3^{-(2m+1)} .
\tag{DO13}
\]
The mean-one subtraction at the strong channel is essential here. This is the full density tail, not a truncation of the actual observation record.

Choose the constants once for the prescribed SQ and strength range and define
\[
e_R=\inf_{m\ge2}
\{C_m\alpha_0\delta_R^{1/(m+1)}+C\,3^{-(2m+1)}\}.
\]
It is bounded uniformly in \(R\), and along any specified same-SQ branch with \(\delta_R\to0\), first fixing \(m\), then taking \(R\), then increasing \(m\), proves \(e_R\to0\). In particular,
\[
\boxed{\quad
\sup_{H,I,\ 0<\alpha\le\alpha_0}
\alpha^{-3}\chi^2(p_{H,I}\Vert Q_{H,I})\le e_R .
\quad}
\tag{DO14}
\]
Here \(H,I\) are finite for now. The original unpunctured \(\alpha^{-3}\) conclusion was already recorded in BD's review, RD14. The new point in DO14 is its uniformity over genuine free holes with unchanged original \(q,\delta,V,\lambda\), obtained through CLK and DO3–DO6. It is not a new growth estimate for high cumulants.

## 5. Infinite free domains and complete countable outputs

For a deterministic induced \(H\), possibly infinite, define its free Ising state by increasing finite free induced subsets. Ordinary finite even-spin moments converge by ferromagnetic monotonicity; odd moments are zero. This determines the prescribed free state on \(H\). The domain need not be connected, and no uniqueness claim for every possible boundary state on \(H\) is used. For the particular finite holes of the original critical state, the identification with a bounded local interaction-removal reweighting is the already proved ID4–ID5 interface.

First keep the finite observation set \(I\) fixed and exhaust \(H\). The relevant finite spin marginal converges. Its output density is an explicit finite mixture with bounded signal vectors, so densities, scores and Hessians converge pointwise in physical coordinates. The matched covariance matrices converge and remain at least the identity. Fatou transfers DO10 and DO13–DO14. It also transfers the nonnegative Fisher integral DO8; DO9 passes pointwise. All these statements still use the original \(q\) and original \(e_R\). No monotonicity of a mixed cumulant beyond DO3 has been assumed.

Now fix this \(H\) and increase \(I\) through the full countable lattice. The actual Gaussian records define a consistent probability law \(p_H\). The centered Gaussian laws with principal covariance \(C_{H,I}\) define a consistent reference \(Q_H\). In **unwhitened** coordinates,
\[
\nu_{H,I}=\frac{dp_{H,I}}{dQ_{H,I}}
\]
is one mean-one \(Q_H\)-martingale. DO10, for example with positive exponent \(3\) and inverse exponent \(2\), gives uniform integrability and \(L^2\) convergence. Its limit \(\nu_H\) defines the actual countable-record law, since every finite marginal agrees. Fatou for the inverse moment implies \(\nu_H>0\) \(Q_H\)-almost surely. Thus \(p_H\) and \(Q_H\) are mutually absolutely continuous, and
\[
E_{Q_H}\nu_H=1,\qquad
\chi^2(p_H\Vert Q_H)\le\alpha^3e_R,\qquad
\eta_H:=D_{\rm KL}(p_H\Vert Q_H)\le\alpha^3e_R .
\tag{DO15}
\]
The allowed positive and inverse moments in DO10 pass as well. The entropy inequality uses \(x\log x\le x(x-1)\) after integration of a mean-one density. At \(\alpha=0\), all laws are the common noise law and all divergences vanish.

The martingale does not use mutually compatible finite-dimensional whitenings. Gaussian samples on the full countable product are not asserted to be in \(\ell^2\). Physical Fisher and transportation arguments below are made in finite windows, then relative entropy is passed through the increasing coordinate sigma-fields.

At every fixed \(R\), \(\sum_iq_i=W/\lambda<\infty\). For any two such domains \(H_0,H_1\), define
\[
\Gamma(H_0,H_1)=
\sum_{i,j}q_iq_j\{G_{H_1}(i,j)-G_{H_0}(i,j)\}^2
\le\left(\sum_iq_i\right)^2<\infty .
\tag{DO16}
\]
The bound follows from \(0\le G_{H_k}\le G\le1\), and holds even when the domains are not ordered. Its finite-window partial sums increase to the stated quantity. This crude fixed-\(R\) finiteness bound is not a scale-uniform estimate.

## 6. A physical-coordinate comparison of two actual output laws

At a fixed finite window, abbreviate \(p_k=p_{H_k,I}\), \(Q_k=N(0,C_k)\), \(h_k=\log(dp_k/dQ_k)\), \(\eta_k=D_{\rm KL}(p_k\Vert Q_k)\), and \(J_k=E_{p_k}|\nabla h_k|^2\), for \(k=0,1\). The two actual laws have zero means and exact covariances \(C_k\), with
\(\mathrm{Id}\preceq C_k\preceq(1+\alpha)\mathrm{Id}\).
Set
\[
g=\|C_1-C_0\|_{\rm HS}^2,\qquad d=W_2(p_0,p_1),\qquad
L=6(1+\alpha)(\eta_0+\eta_1)+\tfrac34g .
\tag{DO17}
\]
Here \(W_2\) uses ordinary Euclidean distance in the same physical \(y\)-coordinates for both laws.

### Gaussian and actual transportation costs

Integrating the Hessian of \(-\log\det\) along the segment from \(C_0\) to \(C_1\), whose matrices are all at least the identity, gives
\[
D_{\rm KL}(Q_1\Vert Q_0),\ D_{\rm KL}(Q_0\Vert Q_1)\le\tfrac14g.
\]
Indeed the Hessian in direction \(\Delta=C_1-C_0\) is
\(\|C_t^{-1/2}\Delta C_t^{-1/2}\|_{\rm HS}^2\le g\);
the Bregman integral contributes \(1/2\), and Gaussian entropy another \(1/2\).

The Gaussian transport bound does not require \(C_0,C_1\) to commute. Let \(T=C_1^{1/2}-C_0^{1/2}\). The Sylvester identity
\(\Delta=C_1^{1/2}T+TC_0^{1/2}\), paired with \(T\) in Hilbert–Schmidt inner product, yields \(2\|T\|_{\rm HS}^2\le\|\Delta\|_{\rm HS}\|T\|_{\rm HS}\). A common standard Gaussian therefore couples \(Q_0,Q_1\) with squared cost at most \(g/4\).

The Gaussian transportation-entropy inequality is
\(W_2^2(p_k,Q_k)\le2\|C_k\|\eta_k\).
For precision, the standard-Gaussian form follows from the entropy drift representation in Lehec [T2]: tilt Wiener measure by the endpoint density, use a Brownian motion plus an adapted drift with expected energy \(2\eta_k\), and apply Cauchy–Schwarz to its time-one integral. The endpoint tilt has exactly the endpoint entropy. Pushing this coupling through \(C_k^{1/2}\) gives the stated factor \(\|C_k\|\). The cited representation uses its usual Girsanov/localization inputs; those are not claimed as newly proved here.

Combining these three couplings by the \(W_2\) triangle inequality and \((a+b+c)^2\le3(a^2+b^2+c^2)\) proves
\[
d^2\le L .
\tag{DO18}
\]

### Exact entropy cancellation and the nonlinear comparison

Covariance matching gives the exact identity
\(E_{p_1}\log(dQ_1/dQ_0)=D_{\rm KL}(Q_1\Vert Q_0)\), because the Gaussian log ratio is a quadratic polynomial and the two relevant means and covariances agree. Thus
\[
\begin{split}
D_{\rm KL}(p_1\Vert p_0)
&=\eta_1-\eta_0+D_{\rm KL}(Q_1\Vert Q_0)
 +(E_{p_0}-E_{p_1})h_0,\\
D_{\rm KL}(p_0\Vert p_1)
&=\eta_0-\eta_1+D_{\rm KL}(Q_0\Vert Q_1)
 +(E_{p_1}-E_{p_0})h_1 .
\end{split}
\tag{DO19}
\]
In an optimal coupling \((Y_0,Y_1)\), Taylor's formula and DO9 give
\[
|(E_{p_1}-E_{p_0})h_0|
 \le\sqrt{J_0}\,d+\tfrac12\alpha d^2,\qquad
|(E_{p_0}-E_{p_1})h_1|
 \le\sqrt{J_1}\,d+\tfrac12\alpha d^2 .
\]
The first gradient is integrated under the original \(p_0\), the second under the other actual \(p_1\). Both Hessian bounds are in physical coordinates. Finite Gaussian mixtures have positive smooth densities, finite quadratic moments and at most quadratic relative log densities, so these integrals and the Taylor coupling calculation are legitimate.

Write \({\rm SKL}(P,Q)=D_{\rm KL}(P\Vert Q)+D_{\rm KL}(Q\Vert P)\). Add DO19 before discarding any terms, so that \(\eta_1-\eta_0\) cancels. Then
\[
\boxed{\quad
{\rm SKL}(p_0,p_1)
 \le\tfrac12g+(\sqrt{J_0}+\sqrt{J_1})\sqrt L+\alpha L .
\quad}
\tag{DO20}
\]
Using the same matched Fisher bound only at one endpoint would not prove the second direction. DO8 supplies it for both actual free domains.

For the common rates \(S_I=\alpha\operatorname{diag}(q_i)\), \(g=\alpha^2\Gamma_I(H_0,H_1)\). DO8 and DO15 make the right side bounded by
\[
\begin{split}
{\cal B}_R(\alpha,\Gamma)
={}&\tfrac12\alpha^2\Gamma
+2\sqrt{C\alpha^3}\,
 \sqrt{12(1+\alpha)\alpha^3e_R+\tfrac34\alpha^2\Gamma}\\
&+\alpha\{12(1+\alpha)\alpha^3e_R+\tfrac34\alpha^2\Gamma\},
\end{split}
\tag{DO21}
\]
with \(\Gamma=\Gamma_I(H_0,H_1)\). For the complete countable laws, take increasing windows and use \(\Gamma_I\le\Gamma(H_0,H_1)\). Relative entropy on the generated record sigma-field is the supremum of its finite-coordinate entropies; this follows, for example, from its bounded-test-function variational formula and bounded martingale approximations under \((p_0+p_1)/2\). Hence DO21 also bounds \({\rm SKL}(p_{H_0},p_{H_1})\). This proves finiteness and mutual absolute continuity for these two complete actual laws without positing an infinite-dimensional Euclidean coupling.

## 7. The original ordered current law and its genuine output density ratio

At fixed \(R\), use precisely the actual pair-source-plus-vacuum law already constructed by [ID], ID10 and ID13. Its ordered physical endpoints have probability
\[
\frac{w_xw_yG(x,y)}{V},
\]
and, given them, one samples an original current with parity source \(\{x\}\triangle\{y\}\) and an independent original vacuum current. Let \(C\) be their complete positive-union root component. Physical marks remain present when \(x=y\); in particular an isolated repeated root is still a one-vertex component. Denote the law of this complete marked record by \(\mathcal Q_R\), and also use \(\mathcal Q_R\) for its component projection when unambiguous.

The component is finite almost surely. In finite free boxes \(\Lambda\uparrow\mathbb Z^3\), the ordered endpoint probabilities are \(w_xw_yG_\Lambda(x,y)/V_\Lambda\), with the unchanged source coefficients restricted to the box. ID10 proves
\[
\mathcal Q_{R,\Lambda}\longrightarrow\mathcal Q_R
\quad\hbox{in total variation on the complete marked-record space}.
\tag{DO22}
\]
This retains the internal nonnegative integer counts, original colors, ordered physical labels and the complete component. No double-vacuum replacement, odd-component replacement, collision conditioning or positive-time posterior tilt has been made. The spins and Gaussian noises used to define the two output experiments are fresh and independent of this original auxiliary root record.

For a fixed finite \(C\), let
\[
L_C(\sigma)=\exp\{-\beta_c\sum_{e:\ e\cap C\ne\varnothing}\sigma_e\},
\qquad a_C=E_\mu L_C>0 .
\]
The sum is over all original nearest-neighbor edges incident to \(C\), each counted once. The ID finite-hole construction identifies \(\mu L_C/a_C\) with the free spin state off \(C\) times independent fair spins on \(C\). Those fair spins are used only for the reweighting identity; their actual output signals are removed.

Let \(p=p_{\mathbb Z^3}\), \(p_C^0=p_{\mathbb Z^3\setminus C}\), and \(s_i=\alpha q_i\). On the original joint spin/output space define
\[
W_C=L_C(\sigma)
       \exp\{-\sum_{i\in C}\sqrt{s_i}\,Y_i\sigma_i\},
\qquad E W_C=a_Ce^{-s(C)/2},\quad s(C)=\sum_{i\in C}s_i.
\]
The expectation follows by integrating the finitely many original Gaussian channels, conditionally on the spins: each factor has expectation \(e^{-s_i/2}\).

Under the normalized joint reweighting \(e^{s(C)/2}W_C/a_C\), the channel factors at \(i\in C\) satisfy
\[
\varphi(y_i-\sqrt{s_i}\sigma_i)
e^{-\sqrt{s_i}y_i\sigma_i+s_i/2}=\varphi(y_i).
\]
Consequently the output marginal is exactly the free deleted-spin output with independent pure noise on \(C\), using the same original rates everywhere else. Conditional expectation yields its complete-record density
\[
\boxed{\quad
D_C(Y)=\frac{dp_C^0}{dp}(Y)
=\frac{e^{s(C)/2}}{a_C}E[W_C\mid Y],
\qquad E_pD_C=1,\qquad D_C>0\ \ p\text{-almost surely}.
\quad}
\tag{DO23}
\]
In a finite window containing \(C\), the same conditional expectation is the finite marginal density. Increasing such windows is a uniformly integrable martingale of one integrable \(W_C\), so it converges to DO23. For smaller windows it gives the marginal of this same fully \(C\)-deleted spin prior, with pure-noise observed coordinates \(C\cap I\); deletions outside \(I\) are still present in the prior. In a finite ambient graph this is exactly [NW], NW5,
\(D_C=e^{\alpha q(C\cap I)/2}r_C(h)/a_C\).
No infinite partition quotient has been introduced.

For these complete actual laws,
\[
\begin{split}
D_{\rm KL}(p_C^0\Vert p)&=E_p[D_C\log D_C],\\
D_{\rm KL}(p\Vert p_C^0)&=E_p[-\log D_C],\\
{\rm SKL}(p,p_C^0)&=E_p[(D_C-1)\log D_C].
\end{split}
\tag{DO24}
\]
Their finiteness follows from DO21. The quantity in the last line is not \(\Xi_C=E_pD_C^2\); controlling these logarithmic integrals does not control that second moment.

## 8. Averaging under the same original law

For a fixed finite component \(C\), extend the deleted covariance by zero at its removed coordinates and put
\[
B_C(i,j)=G(i,j)-G_{\mathbb Z^3\setminus C}(i,j),\qquad
\Gamma_C=\sum_{i,j}q_iq_j B_C(i,j)^2,\qquad
\gamma_R=E_{\mathcal Q_R}\Gamma_C .
\]
Entrywise \(0\le B_C\le G\); no positive-semidefinite ordering of \(B_C\) is asserted. Use the analogous zero-extended \(B_{\Lambda,C}=G_\Lambda-G_{\Lambda\setminus C}\) and \(\Gamma_{\Lambda,C}\) in a finite free box, with the same original \(q_i=w_i/\lambda_R\).

Here is the precise additional passage from NW's outer-box formulation to the already available actual law. For every fixed finite \(C\), finite free spin convergence on the genuine deleted domain gives \(B_{\Lambda,C}(i,j)\to B_C(i,j)\). Summability of \(q\) at fixed \(R\), and \(0\le B_{\Lambda,C}\le G\le1\), give
\(\Gamma_{\Lambda,C}\to\Gamma_C\) by a finite-window truncation followed by its double \(q\)-tail. Both quantities are at most \((\sum q)^2\). To view them on one countable record space, define \(\Gamma_{\Lambda,C}\) using \(C\cap\Lambda\) when \(C\not\subset\Lambda\); this agrees with the physical finite law and eventually with the fixed-\(C\) definition.

Now apply DO22 total variation, followed by dominated convergence on the countable limiting distribution of finite components. Explicitly the difference in expectations is at most twice this fixed-\(R\) uniform bound times total variation, plus \(E_{\mathcal Q_R}|\Gamma_{\Lambda,C}-\Gamma_C|\). Thus
\[
\begin{gathered}
\lim_{\Lambda\uparrow\mathbb Z^3}
E_{\mathcal Q_{R,\Lambda}}\Gamma_{\Lambda,C}=\gamma_R,\\
0\le\gamma_R\le
C\min\{\sqrt{\delta_R},\ (R^2/\lambda_R)\delta_R^{2/3}\},
\qquad R\in{\rm SQ}.
\end{gathered}
\tag{DO25}
\]
The inequality is exactly the NW28 outer \(\limsup\) bound combined with this genuine-law passage. It retains NW's local fixed-source localization through ID10. It needs neither a new current construction nor a uniform outer-box threshold over all random \(C\).

Apply DO21 with \(H_0=\mathbb Z^3\), \(H_1=\mathbb Z^3\setminus C\), then average. Concavity of the square root and the actual mean \(\gamma_R\) give
\[
\begin{split}
\alpha^{-2}E_{\mathcal Q_R}{\rm SKL}(p_R,p_{R,C}^0)
\le{}&\tfrac12\gamma_R
+2\sqrt C\,\sqrt\alpha\,
 \sqrt{12(1+\alpha)\alpha e_R+\tfrac34\gamma_R}\\
&+12(1+\alpha)\alpha^2e_R+\tfrac34\alpha\gamma_R ,
\qquad 0<\alpha\le\alpha_0 .
\end{split}
\tag{DO26}
\]
The same bound holds before the outer limit with \(\gamma_R\) on its right replaced by \(E_{\mathcal Q_{R,\Lambda}}\Gamma_{\Lambda,C}\): all finite domains already obey DO14 with the original \(e_R\). Applying DO25 then bounds that finite-law \(\limsup\) by the right side of DO26. This proves a bound, not convergence of the finite-box entropy values themselves.

Consequently, on any specified sequence within the original SQ on which \(\delta_R\to0\),
\[
\boxed{\quad
\lim_{R\to\infty}
\sup_{0<\alpha\le\alpha_0}
\alpha^{-2}E_{\mathcal Q_R}
 {\rm SKL}(p_R,p_{R,C}^0)=0 .
\quad}
\tag{DO27}
\]
Also
\[
\lim_{R\to\infty}
\sup_{0<\alpha\le\alpha_0}
\limsup_{\Lambda\uparrow\mathbb Z^3}
\alpha^{-2}E_{\mathcal Q_{R,\Lambda}}
 {\rm SKL}(p_{R,\Lambda},p_{R,\Lambda\setminus C}^{0})=0 .
\]
In this display the finite-box experiments have the original \(q_R\) on their surviving coordinates and pure noise elsewhere. The finite-box root normalizer is its genuine \(V_{R,\Lambda}\); the observation rates and density budgets are never renormalized by it. The scale limit is last. The right side of DO26, with \(\alpha\) replaced there by \(\alpha_0\), also bounds the stronger order with the supremum over normalized strengths inside the finite-box \(\limsup\).

For an explicit experiment-level interpretation, keep the full original root record \(U\), with component \(C(U)\), and define
\[
{\bf P}_R(dU,dY)=\mathcal Q_R(dU)\,p_R(dY),\qquad
{\bf P}_R^0(dU,dY)=\mathcal Q_R(dU)\,p_{R,C(U)}^0(dY).
\]
Their common record marginal is exactly the original law. Conditional relative entropy on the countable record space gives
\[
{\rm SKL}({\bf P}_R,{\bf P}_R^0)
=E_{\mathcal Q_R}{\rm SKL}(p_R,p_{R,C}^0).
\tag{DO28}
\]
The same density is \(D_{C(U)}(Y)\), and DO27 controls both directions of this actual joint comparison. No assertion is made that an independently sampled root record is the native record coupled to the same Ising configuration.

## 9. What is proved and what remains unpaid

The finite, domain-uniform conclusion DO14 transfers the original Binder-sensitive matched-density estimate to every deterministic genuine free deletion, with all physical coincidences and unchanged original weights. Its complete-record form is DO15. The finite two-output calculation DO20 uses both actual Fisher anchors and both physical Hessians; it then passes to complete records and, via ID and NW, gives the original-law averaged relative-entropy limit DO27.

This is a positive-strength comparison of actual Ising observation outputs. The \(\Gamma_C\) average enters linearly or through a square root. There is no claimed bound for \(E_{\mathcal Q_R}e^{c\Gamma_C}\), and no exponential covariance-tail assumption is inserted.

In particular, neither relative entropy nor total variation supplies the missing second density moment \(E_pD_C^2\) from NW6. DO23 gives the correct normalized likelihood; DO24 and DO27 control only its indicated logarithmic integrals. The positive-time \(\Xi\) budget, the required native lower bound, the mean plane screen, and scale-first hard-boundary restoration remain open. This argument does not select or prove existence of a Binder-vanishing sequence. The original required fixed pure-power normalization, full all-mesh non-Gaussian field law with the specified moments, and conformal covariance remain unsolved.

The proof order is: finite actual free graphs and finite channels; uniform original Binder estimates; free-domain passage at fixed observation window; complete countable record passage at fixed \(R\); the actual current-law expectation at fixed \(R\); and only then the specified same-SQ scale limit. No new arbitrary-field ray monotonicity, Gaussian Schur-complement identity for Ising deletion, or covariance Loewner monotonicity is used.

## 10. Sources, actual read scopes and author roles

Every source identity and exact read range is recorded in the accompanying source-identities.json. The following are direct theorem inputs or explicit duplication checks; their standing is determined by their hypotheses and proofs, not by unit identity.

| Source | Used scope and credit |
|---|---|
| [CLK] and [CLK review][CLKR] | Both complete files were actually read. Only the finite CLK1–CLK16 all-physical-label fourth coupling comparison is used. Later signed-source, infinite or higher-order extensions are not imported. |
| [FO] and [FO review][FOR] | Both complete files were actually read. The finite absolute common-positive-source cumulant mass and all-label graph majorant/MST estimates supply DO4–DO6. No mixed higher-order alternating-sign theorem is assumed. |
| [MG] and [MG review][MGR] | Both complete files were actually read. The physical Fisher cancellation, whitened likelihood-tilt moments, complete-record construction, and same-SQ triangle estimate are reused with the actual deleted zero-field covariance. |
| [BD] and [BD review][BDR] | Both complete files were actually read. Matched Fock coefficients, stronger-channel Mehler tail, and RD14's existing unpunctured strength normalization are credited. Uniform genuine-hole transfer is the new use here. |
| [MP] and [MP review][MPR] | Both complete files were actually read for duplication and scope. Their target-residual development is not a substitute for DO's actual density comparison and is not an additional mathematical premise. |
| [NW] and [NW review][NWR] | Both complete files were actually read. NW1–NW6 identify the original record and pure-noise deleted output; NW18–NW28 supply the actual deletion-covariance budget and its outer-limit scope. No positive-time \(\Xi\) estimate is presumed. |
| [ID] and [ID review][IDR] | Both complete files were freshly read for this continuation after the IHR audit. ID4–ID5, ID10 and the pair-plus-vacuum part of ID13 supply the actual free-hole state, complete marked-record convergence and original \(\mathcal Q_R\). ID's FE/DS dependencies retain their recorded earlier scopes, without a claim of newly reauditing every primary paper. |

The original [DSS] finite arbitrary-real-field theorem, its induction/Lemma 2.1 proof, and both Corollary 1.3 proofs were actually read from the official v3 rendering during the immediately preceding IHR review. The exact reused coverage is renderer lines 25–80 and 111–296; the full relevant proof interval 115–286 is included. DO reuses that identified reading, rather than claiming a new whole-paper read. Its only posterior comparison use is the entrywise covariance bound; a covariance-matrix ordering and field-ray monotonicity are not asserted.

For [T2], the official published PDF rendering was freshly read at lines 143–309 and 395–694. This includes Lehec's printed entropy-representation proof sketch, endpoint-bridge discussion and the transportation proof. This is not a claim to have independently read all cited Föllmer/Girsanov original proofs. The capture hashes identify retrieved text, not original PDF bytes.

The new manuscript and new domain/output deductions were developed and written by review_native_initial_cost. Root supplied author-side direction to combine CLK with existing BD/MG rather than seek an unnecessary sixth-order sign theorem; root also checked the original-parameter, transport and entropy-comparison reasoning. Those are author-side contributions, not an independent audit. Existing cited authors and reviewers retain their own recorded roles. A prospective reviewer has not contributed to this new proof before its freeze. A complete independent review of this exact new version is required before adoption.

The previously saved DO working checkpoint is retained as a draft-stage historical artifact; it is not the final author freeze and contains an earlier source-reading and outer-limit status. Later IHR completion and ID source intake are recorded here without retroactively altering that checkpoint. Unread subsequent JD and DF directions are not inputs to DO. No existing author freeze, review, other unit file, branch or repository reference is modified by creating this new author bundle.

[CLK]: https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md
[CLKR]: https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/msg/signed-energy-product-review.md
[FO]: https://github.com/TheorySwampland/ising-model/blob/902d8891c7e8411fe958134120487b5b4893949b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-odd-degree-binder-budget.md
[FOR]: https://github.com/TheorySwampland/ising-model/blob/0521c6ce300193d6b20476b7a6943584afec9411/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-fixed-odd-degree-binder-budget.md
[MG]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-moment-budget.md
[MGR]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-matched-reference-moment-budget.md
[BD]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/binder-sensitive-output-density.md
[BDR]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-binder-sensitive-output-density.md
[MP]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-complete-posterior.md
[MPR]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-matched-reference-complete-posterior.md
[NW]: https://github.com/TheorySwampland/ising-model/blob/e43a0527ec79695d74c5f27062c1b2ae5797b290/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md
[NWR]: https://github.com/TheorySwampland/ising-model/blob/e43a0527ec79695d74c5f27062c1b2ae5797b290/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-review.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[IDR]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-summable-critical-current-deletion.md
[DSS]: https://arxiv.org/html/2107.09243v3
[T2]: https://www.numdam.org/item/10.1214/11-AIHP464.pdf
