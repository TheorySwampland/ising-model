# Anisotropic bond variance

Date: 2026-10-07. This note proves a uniform covariance bound for directional bond differences in the actual infinite-volume free critical nearest-neighbor Ising state on \(\mathbb Z^3\). The proof uses diagonal site-plane reflection positivity, ordinary covariance positivity, the Lebowitz inequality, and the actual infrared estimate. It does not compare the signed tensor covariance with a Wick covariance. The complete proof and thermal consequence pass the [independent review](anisotropic-bond-variance-review.md).

## Theorem

Write the coordinate axes as \(e_0,e_1,e_2\), and set
\[
 B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
 d_{ij}(x)=B_i(x)-B_j(x),\qquad
 D_{ij}(h)=\sum_xh_xd_{ij}(x).
 \tag{1}
\]
All expectations and covariances below are in the fixed infinite-volume free critical state \(\mu_c\). Translation and coordinate-permutation invariance give \(E d_{ij}(x)=0\). Every coefficient array in the proof of (2) has finite support; its entries may have either sign.

**Theorem.** There is a finite model-dependent constant \(C\) such that, for every real finitely supported \(h\) and every \(i\ne j\),
\[
 \boxed{\operatorname{Var}_{\mu_c}D_{ij}(h)
 \le C\sum_xh_x^2.}
 \tag{2}
\]
The constant is independent of the diameter, position, shape, and coefficients of the source. In particular, this is a statement directly in the specified infinite state, not a translation-invariant estimate asserted for finite free boxes.

Let \(u=e_0+e_1+e_2\). One admissible constant is
\[
 C=576M_{\rm line},\qquad
 M_{\rm line}:=
 \max_{i\ne j}\sum_{k\in\mathbb Z}
 \left|\operatorname{Cov}_{\mu_c}
 \big(d_{ij}(0),d_{ij}(ku)\big)\right|<\infty.
 \tag{3}
\]
The finiteness in (3) is proved below using the critical infrared bound. The numerical factor is only a convenient uniform constant.

## Diagonal reflection

Fix \(i\ne j\), and let \(\rho_{ij}\) exchange coordinates \(i,j\). Put
\[
 q(x)=x_i-x_j,\qquad v=e_i-e_j,\qquad
 \vartheta_c x=\rho_{ij}x+cv\quad(c\in\mathbb Z).
 \tag{4}
\]
This is the lattice reflection fixing the site plane \(q=c\). A nearest-neighbor edge changes \(q\) by at most one, so no edge joins the strict sides \(q<c\) and \(q>c\). In a reflection-invariant finite free domain, conditioning on its plane spins therefore makes the strict sides independent reflected copies. For any observable \(F\) supported strictly on one side, this gives
\[
 E[(\vartheta_c\overline F)F]\ge0.
 \tag{5}
\]
Exhaust \(\mathbb Z^3\) by such reflection-invariant free domains while keeping \(F\) fixed. The resulting critical free-state expectation satisfies (5). No conditional-independence assertion for entire infinite half-spaces is needed.

The forward-bond difference transforms exactly as
\[
 \vartheta_cd_{ij}(x)=-d_{ij}(\vartheta_cx).
 \tag{6}
\]
Its support has \(q\)-coordinates \(q(x)-1,q(x),q(x)+1\); this width will account for the two exceptional covariance lags below.

## Matrix covariance lemma

Let \(H=\{z\in\mathbb Z^3:q(z)=0\}\). The lattice is the disjoint union of the two families
\[
 x=r+nv+z,\qquad n\in\mathbb Z,\ z\in H,
 \qquad r\in\{0,e_i\}.
 \tag{7}
\]
The choices \(r=0,e_i\) correspond to even and odd \(q(x)\), respectively. Fix one choice of \(r\), and a finite tangential index set \(T\subset H\). Define the real random vector
\[
 X_n=\big(d_{ij}(r+nv+z)\big)_{z\in T},\qquad
 C_n=E[X_0X_n^{\mathsf T}].
 \tag{8}
\]
Translation invariance gives the usual positive block Toeplitz covariance kernel. Reflection in the base layer \(q=q(r)\), together with (6), gives \(C_{-n}=C_n\). Stationarity gives \(C_{-n}=C_n^{\mathsf T}\). Thus every \(C_n\) is real symmetric, and positivity of the covariance of \(X_0\pm X_1\) gives
\[
 C_0\succeq0,\qquad -C_0\preceq C_1\preceq C_0.
 \tag{9}
\]
Here \(\preceq\) denotes matrix order.

For \(n\ge2\), reflect in the midpoint plane \(q=n+q(r)\). This reflection maps every center \(r+nv+z\) to \(r+z\). The support of every component of \(X_n\) lies strictly above the midpoint plane, since
\[
 q(r)+2n-1>q(r)+n.
\]
Apply (5) to every real linear combination of these components and use (6). It follows that
\[
 A_n:=-C_n\succeq0\qquad(n\ge2).
 \tag{10}
\]
This is matrix negativity, not just negativity for one fixed tangential profile.

The covariance matrix of \(L^{-1/2}\sum_{j=1}^L X_j\) is positive. Consequently
\[
 C_0+2(1-L^{-1})C_1
 -2\sum_{n=2}^{L-1}(1-n/L)A_n\succeq0.
 \tag{11}
\]
For each fixed finite partial sum, remove the remaining nonnegative \(A_n\) terms and then let \(L\to\infty\). This yields
\[
 \sum_{n=2}^{N}A_n\preceq\tfrac12C_0+C_1
 \preceq\tfrac32C_0\qquad(N\ge2).
 \tag{12}
\]
The increasing matrix sum therefore converges. Since \(T\) is finite, \(\|A_n\|\le\operatorname{tr}A_n\) also proves \(\sum_{n\ge2}\|A_n\|<\infty\). The trace is used only to establish convergence; it introduces no dimension factor into (12) or the bound below.

Define the continuous matrix Fourier density
\[
 \mathcal C(t)=C_0+2C_1\cos t
 -2\sum_{n=2}^{\infty}A_n\cos(nt),\qquad -\pi\le t\le\pi.
 \tag{13}
\]
Its Fejér sums are positive covariance matrices of finite oscillatory sums of the \(X_j\), so uniform convergence gives \(\mathcal C(t)\succeq0\). Equations (9) and (12) also give, pointwise in \(t\),
\[
 \begin{aligned}
 \mathcal C(t)
 &\preceq C_0+2C_1\cos t+2\sum_{n\ge2}A_n\\
 &\preceq2C_0+2(1+\cos t)C_1
 \preceq6C_0.
 \end{aligned}
 \tag{14}
\]
The last inequality uses \(1+\cos t\ge0\) and \(C_1\preceq C_0\).

Now allow an arbitrary finite sequence of coefficient vectors \(h_n\in\mathbb R^T\), with no requirement that their tangential profiles agree. Set \(H(t)=\sum_n e^{int}h_n\). Fourier inversion and matrix-valued Parseval give
\[
 \begin{aligned}
 \operatorname{Var}\Big(\sum_n h_n^{\mathsf T}X_n\Big)
 &=\frac1{2\pi}\int_{-\pi}^{\pi}
 H(t)^*\mathcal C(t)H(t)\,dt\\
 &\le6\sum_n h_n^{\mathsf T}C_0h_n.
 \end{aligned}
 \tag{15}
\]
Each term on the right is the variance of the corresponding single-layer observable. The common finite set \(T\) can be chosen as the union of all tangential projections of the original finite support, adding zero coefficients as needed. Thus (15) applies to every finite source on one parity class without enlarging its support.

## Slicing inequality

Apply (15) separately to the two parity classes in (7), then use \(\operatorname{Var}(U+V)\le2\operatorname{Var}U+2\operatorname{Var}V\). This proves the strong slicing inequality
\[
 \boxed{
 \operatorname{Var}D_{ij}(h)
 \le12\sum_{c\in\mathbb Z}
 \operatorname{Var}\Big(
 \sum_{x_i-x_j=c}h_xd_{ij}(x)\Big).
 }
 \tag{16}
\]
Every sum with nonzero coefficients is finite. The estimate retains the actual covariance within each slice; replacing it prematurely by an operator norm would lose the second slicing step.

By coordinate symmetry it suffices to prove (2) for \(d_{12}\). Let
\[
 h^{(c)}_x=h_x\mathbf1_{\{x_1-x_2=c\}}.
\]
The pointwise identity
\[
 d_{12}=d_{10}-d_{20}
 \tag{17}
\]
and (16) imply
\[
 \begin{aligned}
 \operatorname{Var}D_{12}(h)
 &\le24\sum_c\big[
 \operatorname{Var}D_{10}(h^{(c)})+
 \operatorname{Var}D_{20}(h^{(c)})\big]\\
 &\le288\sum_{c,b}\left[
 \operatorname{Var}\Big(
 \sum_{\substack{x_1-x_2=c\\x_1-x_0=b}}
 h_xd_{10}(x)\Big)
 +\operatorname{Var}\Big(
 \sum_{\substack{x_1-x_2=c\\x_2-x_0=b}}
 h_xd_{20}(x)\Big)\right].
 \end{aligned}
 \tag{18}
\]
The second use of (16) is legitimate for the arbitrary finite arrays \(h^{(c)}\); it does not require them to be invariant under the second reflection. Each nonempty intersection in (18) is a lattice line parallel to \(u=(1,1,1)\). For either of the two displayed line families, the lines partition the original coefficient array.

## Line estimate

Use the actual critical infrared estimate
\[
 G_c(x)=E_{\mu_c}[\sigma_0\sigma_x]
 \le\frac{C_{\rm IR}}{1+|x|}.
 \tag{19}
\]
For a precise primary-source route to (19), [Aizenman–Duminil-Copin, Proposition 5.1, equation (5.4), and Theorem 5.6, equation (5.24)](https://arxiv.org/html/1912.07973v4) apply in dimension three up to and including \(\beta_c\). The latter, with its lower scale fixed at one, bounds the truncated susceptibility by \(CR^2\). For \(R=\lfloor|y|_\infty/3\rfloor\), the former bounds \(|\Lambda_R|G_c(y)\) by that susceptibility. This gives (19), enlarging the constant at bounded distances.

The standard Lebowitz bound for two bonds is
\[
 \left|\operatorname{Cov}(\sigma_a\sigma_b,
 \sigma_c\sigma_d)\right|
 \le G_c(a-c)G_c(b-d)+G_c(a-d)G_c(b-c).
 \tag{20}
\]
These are the same scalar inputs underlying the older unsigned estimate in [the physical spin-norm audit](auxiliary-reflection-response.md#what-remains-in-the-spin-norm); the tensor cancellation is supplied here by (10)–(18).

Expand each covariance of two \(d_{ij}\)'s into four bond covariances. For two distinct distant points on a body-diagonal line, all endpoint separations differ from their center separation by at most two lattice units. Equations (19)–(20), with a larger constant for the finitely many short separations, therefore give
\[
 \left|\operatorname{Cov}
 \big(d_{ij}(x_0+ku),d_{ij}(x_0+\ell u)\big)\right|
 \le\frac{C'}{(1+|k-\ell|)^2}.
 \tag{21}
\]
This includes repeated or adjacent supports through the short-distance constant. Translation invariance makes the bound independent of the line origin. Hence \(M_{\rm line}\) in (3) is finite, and the discrete Schur bound gives
\[
 \operatorname{Var}\Big(\sum_k a_kd_{ij}(x_0+ku)\Big)
 \le M_{\rm line}\sum_k a_k^2
 \tag{22}
\]
for every finite real sequence \((a_k)\).

Apply (22) to every line in (18). Each of the two line families contributes at most \(M_{\rm line}\sum_xh_x^2\). This proves (2) with the constant (3). More generally, this final step only needs a two-point power upper bound with exponent \(p>1/2\), since its line majorant is then \((1+|k-\ell|)^{-2p}\). The actual exponent-one infrared upper bound already suffices.

## Reflected norm and cutoff

Let \(\theta(x_0,x_1,x_2)=(-x_0,x_1,x_2)\), and suppose every endpoint of the finite source \(D_{12}(h)\) lies strictly in \(x_0>0\). Reflection positivity and ordinary Cauchy–Schwarz give
\[
 0\le m_h^2:=E[(\theta D_{12}(h))D_{12}(h)]
 \le\operatorname{Var}D_{12}(h)
 \le C\sum_xh_x^2.
 \tag{23}
\]
For uniformly bounded coefficients supported on \(O(a^{-3})\) sites in a fixed compact physical region at positive distance from the plane, this gives \(m_h^2\le Ca^{-3}\). The support gap is retained exactly; the slicing argument was an ordinary covariance calculation and did not move the observable used in (23).

The same order holds for a fixed smooth bond-midpoint profile. Namely, for \(f\in C_c^1\) with its support a fixed positive distance from the plane, write
\[
 A_a=\sum_x\big[
 f(a(x+e_1/2))B_1(x)-f(a(x+e_2/2))B_2(x)\big]
 =D_{12}(f(a\cdot))+R_a.
 \tag{24}
\]
Every coefficient of \(R_a\) is \(O(a)\), with support in a fixed enlarged compact region. Equations (19)–(20) give
\[
 \operatorname{Var}R_a
 \le Ca^2\sum_{x,y\in Q_{C/a}}(1+|x-y|)^{-2}
 \le Ca^{-2}.
 \tag{25}
\]
Here \(Q_{C/a}\) can be any lattice box containing the supports; its location does not affect the estimate. Applying (2) to the first term in (24) therefore gives \(\operatorname{Var}A_a\le Ca^{-3}\), and the same reflected-norm bound for its centered positive-half version. For all sufficiently small \(a\), the original positive support gap is preserved.

## Thermal normalization

The variance theorem also identifies the relation between the three directional energy fields at the normalization used in [native energy independence](native-energy-independence.md#cell-energy-field-and-schwartz-scope). Fix \(1<p<3/2\), set \(\chi_N=N^{3-p}\), and use the same cell coefficient and critical centering:
\[
 Q_{N,x}=x/N+[0,1/N)^3,\qquad
 \overline g_N(x)=N^3\int_{Q_{N,x}}g(y)\,dy,
\]
\[
 \mathcal E_{N,i}(g)=\chi_N^{-1}\sum_x
 \overline g_N(x)[B_i(x)-E B_i(x)],
 \qquad g\in\mathcal S(\mathbb R^3).
 \tag{26}
\]
At fixed \(N\), Schwartz cell coefficients are absolutely summable, so these are actual spin observables. Applying (2) first to a common finite anchor cutoff and then removing it is legitimate: the coefficient tails converge in \(\ell^2\), and (2) makes the corresponding difference observables Cauchy in \(L^2(\mu_c)\). Their limits agree with the absolutely convergent series.

Jensen on each cell gives \(\sum_x\overline g_N(x)^2\le N^3\|g\|_2^2\). Since the directional bond means agree, (2) gives
\[
 \boxed{
 E\left|\mathcal E_{N,i}(g)-\mathcal E_{N,j}(g)\right|^2
 \le C N^{2p-3}\|g\|_2^2\longrightarrow0.
 }
 \tag{27}
\]
This difference estimate needs no Gaussian premise and no additional power-law hypothesis: \(p\) only specifies the normalization in this displayed conclusion. If the upper envelope \(G_c(x)\le C(1+|x|)^{-p}\) assumed in the inherited energy theorem holds, that theorem supplies joint field tightness. Equation (27), applied to a countable determining family, then implies that every joint energy limit has
\[
 \mathcal E_0=\mathcal E_1=\mathcal E_2
 \quad\hbox{as random tempered distributions, almost surely}.
 \tag{28}
\]
The common field need not vanish or be independent of the spin field. The latter was a separate Gaussian-branch conclusion in the inherited theorem.

There is also a conclusion for an actual trace-free thermal perturbation without a Gaussian premise. Retain the upper envelope just stated, and fix real Schwartz profiles \(g_0,g_1,g_2\) with \(g_0+g_1+g_2=0\) pointwise. Set
\[
 \begin{aligned}
 Y_N&=\sum_{i=0}^2\mathcal E_{N,i}(g_i)\\
 &=\big(\mathcal E_{N,1}-\mathcal E_{N,0}\big)(g_1)
 +\big(\mathcal E_{N,2}-\mathcal E_{N,0}\big)(g_2).
 \end{aligned}
 \tag{29}
\]
Thus \(E Y_N=0\) and \(\|Y_N\|_2^2\le C N^{2p-3}(\|g_1\|_2^2+\|g_2\|_2^2)\to0\). The inherited [weighted energy exponential bound](native-energy-independence.md#weighted-energy-exponential-moment), which uses only that upper envelope, supplies \(\sup_N E e^{\eta|Y_N|}<\infty\) for some \(\eta>0\). Fix a signed parameter with \(2|\lambda|<\eta\). Convergence of \(Y_N\) in probability and exponential uniform integrability give
\[
 E e^{\lambda Y_N}\longrightarrow1,\qquad
 L_{N,\lambda}:=
 \frac{e^{\lambda Y_N}}{E e^{\lambda Y_N}}
 \longrightarrow1\quad\hbox{in }L^1(\mu_c).
 \tag{30}
\]
The same argument gives convergence in each fixed \(L^q\), \(1\le q<\infty\), after restricting \(\lambda\) to a smaller neighborhood with an exponential-integrability margin.

At each fixed \(N\), the summable-interaction Gibbs identity in [the inherited deformation theorem](native-energy-independence.md#thermal-deformation-without-a-gaussian-premise) identifies \(L_{N,\lambda}\mu_c\) with the actual free-exhaustion state at
\[
 K_{\{x,x+e_i\}}=\beta_c+
 \lambda\,\overline{g_i}_N(x)/\chi_N.
 \tag{31}
\]
These couplings are eventually nonnegative. The total-variation convergence of the full microscopic spin law also has an explicit rate. With total variation normalized as half the \(L^1\) distance of densities, Jensen gives \(E e^{\lambda Y_N}\ge1\), and hence
\[
 \begin{aligned}
 \|L_{N,\lambda}\mu_c-\mu_c\|_{\rm TV}
 &\le E|e^{\lambda Y_N}-1|\\
 &\le |\lambda|\,\|Y_N\|_2
       \big(E e^{2|\lambda||Y_N|}\big)^{1/2}
 \le C_{\lambda,\mathbf g}N^{p-3/2}\longrightarrow0.
 \end{aligned}
 \tag{32}
\]
The middle inequality uses \(|e^t-1|\le|t|e^{|t|}\) and Cauchy–Schwarz. This conclusion concerns sufficiently small fixed signed thermal parameters, with the original critical centering; no large-parameter assertion is made. It is stronger than equality of a particular limiting spin marginal and does not use a Gaussian limit or an independence hypothesis.

## Scope

This is a new upper bound on an actual signed physical tensor source. The older absolute bond estimate at a fixed physical reflection gap was \(Ca^{-4}\) using (19), or \(Ca^{2p-6}\) under a stronger exponent \(p\). The improvement here is to \(Ca^{-3}\) for the stated common or smooth midpoint profile.

It is still a divergent upper bound and proves neither divergence nor boundedness of the actual separated norm. The matrix slicing order was established for the ordinary covariance form. It has not been established for the OS form obtained by inserting the additional time reflection, so (16) cannot be repeated inside that form without a further positivity theorem.

In particular, (2) supplies neither the uniform bound N nor the nonzero packet response F in [the plane certificate](plane-os-adoption-review.md#reconciliation-and-next-estimate). It also supplies no lower bound on the normalization-invariant ratio \(|(D,\widetilde P)_\theta|^2/\|D\|_\theta^2\). These remain the quantitative targets.

Dated continuation, 2026-10-07: the [contact covariance theorem](anisotropic-contact-covariance.md), checked in [its independent review](anisotropic-contact-covariance-review.md), strengthens the reflected conclusion by identifying and subtracting the leading local contact. It proves a lattice gradient bound for the remaining covariance. Consequently, at a fixed positive physical gap, a smooth symmetric or midpoint spatial two-direction source has squared reflection norm \(O(a^{-1})\); the common-anchor outgoing source has the separate bound \(O(a^{-2})\). The positive contact limit concerns ordinary covariance and is not a Gaussian field-limit theorem or a positive separated OS norm. The thermal conclusions above remain valid, and the bounded-norm and mixed-response targets remain unresolved.
