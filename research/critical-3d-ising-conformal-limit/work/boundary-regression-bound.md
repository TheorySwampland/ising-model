# Boundary regression bound

This note tests whether Gaussian bulk moment convergence can supply the missing boundary approximation in [the Markov route](markov-non-gaussian-route.md). It gives an exact nearest-neighbor Ising bound on nonlinear boundary regression through conditional fourth cumulants, then proves that microscopic collapsed fourth cumulants remain of two-point order in the exact lattice model. The latter prevents a direct replacement by the vanishing cumulants of smooth bulk averages. Neither statement proves or disproves a Gaussian scaling limit for the critical model. Written 2026-09-29; the derivations below distinguish established identities from the additional estimates still needed.

## Conditional fourth-cumulant bound

Work first in a finite free box \(\Lambda\) symmetric about the plane \(\{x_1=0\}\), set \(B=\Lambda\cap\{x_1=0\}\), and let \(H\) be its strictly positive half. Every \(z\in B\) has exactly one neighbor \(v_z=z+e_1\) in \(H\). Fix a real linear observable \(X=\sum_{x\in H}w_x\sigma_x\), and write \(b_z=\sigma_z\). Conditioning on all boundary spins gives the half-box Ising model with field \(\beta b_z\) at \(v_z\), and no other external field. Edges internal to \(B\) affect the marginal law of \(b\), but not this conditional law.

For each boundary configuration, introduce the deterministic interpolation
\[
F_b(t)=\langle X\rangle_{H,t\beta b},\qquad 0\le t\le1.
\]
The subscript denotes a free half-box with the displayed fields on its first layer. At zero field, spin-flip symmetry gives \(F_b(0)=F_b''(0)=0\). Differentiation of the finite partition function gives
\[
L(b):=F_b'(0)=\beta\sum_{z\in B}b_z
\langle X\sigma_{v_z}\rangle_{H,0},
\]
and
\[
F_b'''(t)=\beta^3 K_t(b),\qquad
K_t(b)=\sum_{z_1,z_2,z_3\in B}b_{z_1}b_{z_2}b_{z_3}
\operatorname{cum}_{H,t\beta b}
(X,\sigma_{v_{z_1}},\sigma_{v_{z_2}},\sigma_{v_{z_3}}).
\tag{1}
\]
The joint cumulant in (1) is the general fourth cumulant in a possibly nonzero, mixed-sign field. It is not the zero-field expression obtained by subtracting three pairings from a fourth moment. Repeated boundary indices are included in the sum.

Taylor's integral formula therefore yields the exact decomposition
\[
m(b):=\mathbb E[X\mid b]=L(b)+R(b),\qquad
R(b)=\frac{\beta^3}{2}\int_0^1(1-t)^2K_t(b)\,dt.
\tag{2}
\]
Let \(P_B\) denote orthogonal projection, in the full box's \(L^2\) space, onto the linear span of all individual boundary spins. Since \(L\) belongs to this span,
\[
N(X):=\|m-P_Bm\|_2^2
=\|(I-P_B)R\|_2^2
\le\frac{\beta^6}{12}
\int_0^1(1-t)^2\mathbb E_B[K_t(b)^2]\,dt.
\tag{3}
\]
Indeed, apply Cauchy-Schwarz to (2) with measure \((1-t)^2dt\), whose total mass is \(1/3\). The expectation in (3) uses the actual boundary marginal of the full box; it is not a zero-field half-box expectation. This is a quantitative upper bound on nonlinear regression in the precise nearest-neighbor geometry, derived directly from the Gibbs weight.

For any smaller linear space \(V\subseteq\operatorname{span}\{\sigma_z:z\in B\}\), orthogonality gives the further exact splitting
\[
\|m-P_Vm\|_2^2
=N(X)+\|P_Bm-P_VP_Bm\|_2^2.
\tag{4}
\]
Consequently (3), together with control of the second term in (4) for spans of finitely many smooth boundary averages, would prove the boundary approximation needed in the Markov route. Polynomial projection only decreases this error. The right side of (3) may be much larger than its left side: the correction \(R\) can contain a large linear component that merely changes the coefficients of \(L\). No claim is made that the displayed upper bound tends to zero at criticality.

All these identities are finite-volume statements. One may select growing symmetric free boxes diagonally as in the Markov note to approximate any specified finite list of infinite-volume spin moments. A successful use of (3) would require its bound to be uniform along those boxes; finite-volume conditional independence alone does not provide that uniformity.

## What external-field comparison supplies

[Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), Corollary 1.3, proves that a ferromagnetic Ising model's truncated two-point function in any external field is at most its zero-field free counterpart. Thus, for nonnegative \(w_x\),
\[
0\le\operatorname{Cov}_{H,t\beta b}(X,\sigma_v)
\le\sum_xw_xG_{H,0}(x,v).
\tag{5}
\]
The lower inequality is FKG. The same paper's Theorem 1.1 gives a slightly sharper one-spin boundary influence bound than integrating (5):
\[
\operatorname{osc}_z m
\le 2\tanh\beta\sum_xw_xG_{H,0}(x,v_z).
\tag{6}
\]
Here \(\operatorname{osc}_z\) is the supremum of the change when only \(b_z\) is flipped. To check the constant, apply their theorem with the other boundary fields as its arbitrary background field and with the varying field \(\pm\beta\) at \(v_z\). In the zero-background comparison measure,
\(\langle\sigma_x\rangle_{\pm\beta\mathbf1_{v_z}}=\pm\tanh\beta\,G_{H,0}(x,v_z)\).

Neither (5) nor (6) bounds the squared, signed triple sum in (3) by the unconditional bulk fourth defect. The fields in (1) have lattice strength \(t\beta\), are of both signs, and are distributed according to the interacting full-box boundary marginal. The paper's Remarks 1.2 and 1.4 explicitly disprove a general monotonicity in the magnitude of mixed-sign fields, and its Corollary 1.8 gives strong spatial mixing only for \(\beta<\beta_c\). Hence differentiating its two-point comparison to obtain a favorable fourth-cumulant estimate is not justified. A bound on the influences in (6) would also need an appropriate approximation or functional inequality for that boundary marginal before it controlled the second term of (4).

## Exact collapsed-cumulant lower bound

There is a direct obstruction even before introducing a boundary field. Let \(G_\Lambda\) and \(U_{4,\Lambda}\) denote the zero-field correlations in a finite free nearest-neighbor box, at any \(\beta>0\). Choose four distinct sites \(x,y,z,w\), and a nearest-neighbor path \(\pi\) from \(y\) to \(z\) contained in the box. Set
\[
p_\beta=\tanh^2\beta>0.
\]
Then
\[
2p_\beta^{|\pi|}G_\Lambda(x,y)G_\Lambda(z,w)
\le -U_{4,\Lambda}(x,y,z,w)
\le 2G_\Lambda(x,y)G_\Lambda(z,w).
\tag{7}
\]

Here is a proof retaining the exact model and source sets. In a current with any admissible fixed source set, condition on all edge counts except \(n_e\). Source parity forces \(n_e\) to have one parity. Its remaining conditional distribution has weights \(\beta^k/k!\) over that parity. Consequently
\[
\mathbb P(n_e>0\mid(n_f)_{f\ne e})
=\begin{cases}
1-1/\cosh\beta,&\text{even parity},\\
1,&\text{odd parity}.
\end{cases}
\tag{8}
\]
Take independent currents with source sets \(\{x,y\}\) and \(\{z,w\}\). Conditional on all counts except the pair \((n_{1,e},n_{2,e})\), the remaining two parity-conditioned laws are independent. If either parity is odd, their sum is positive; if both are even, their sum vanishes with probability \(\operatorname{sech}^2\beta\). Thus the conditional probability that the union contains the edge is at least \(1-\operatorname{sech}^2\beta=p_\beta\). Multiplying by the event that the other path edges belong to the union and successively taking expectations proves that the whole path belongs to the union with probability at least \(p_\beta^{|\pi|}\).

Each current connects its own source pair, since every support component contains an even number of sources. If their union contains the path \(\pi\), it connects all four sources. The switching identity
\[
-U_{4,\Lambda}(x,y,z,w)
=2G_\Lambda(x,y)G_\Lambda(z,w)
\mathbb P^{xy,zw}_\Lambda(x\leftrightarrow z\text{ in }n_1+n_2)
\]
now proves (7). The identity is [Aizenman, Theorem 5.4, equation (5.13)](https://arxiv.org/pdf/2112.04248v3). The lower bound is the finite-energy deduction above; the upper bound only uses that the probability is at most one. Free-box moment convergence passes (7) to the infinite-volume free state. No infinite-volume current construction, scaling hypothesis, or exponent estimate is needed.

In particular, when \(y,z,w\) stay a bounded distance apart, the collapsed fourth cumulant has the same order as \(G(x,y)\), uniformly as \(x\) recedes. Translation invariance and microscopic locality preserve this contribution rather than making it small.

## Boundary cubic remains visible

Specialize now to the exact critical infinite-volume free state. For \(r\in\{x_1=0\}\), take \(y=r\), \(z=r+e_2\), \(w=r+e_3\), and write
\[
q=G(e_2-e_3)>0.
\]
The nearest-neighbor path from \(r\) to \(r+e_2\) has length one. Define the microscopic Gaussian-Wick-subtracted cubic
\[
W_r=\sigma_r\sigma_{r+e_2}\sigma_{r+e_3}
-G(e_2)\sigma_{r+e_3}
-G(e_3)\sigma_{r+e_2}
-q\sigma_r.
\tag{9}
\]
For \(x\) off the plane, \(\mathbb E[\sigma_xW_r]=U_4(x,r,r+e_2,r+e_3)\). Equation (7) gives
\[
2p_{\beta_c}qG(x-r)
\le-\mathbb E[\sigma_xW_r]
\le2qG(x-r).
\tag{10}
\]

Let \(f\ge0\) be a nonzero smooth compactly supported bulk test supported a positive distance from the plane, and let \(h\ge0\) be a nonzero smooth compactly supported plane test. Alongside the spin trace statistic \(T_a(h)\), set
\[
T_a^W(h)=c\,a^{2-\Delta}\sum_{r\in\{x_1=0\}}h(ar)W_r,
\qquad X_a=\Phi_a(f),
\]
where \(h(ar)\) uses the two tangential coordinates. Summing (10) yields the exact bound
\[
2p_{\beta_c}q\,\mathbb E[X_aT_a(h)]
\le-\mathbb E[X_aT_a^W(h)]
\le2q\,\mathbb E[X_aT_a(h)].
\tag{11}
\]
Under the global power upper bound and locally uniform off-diagonal Riesz asymptotic used in [the trace passage](markov-non-gaussian-route.md#a-sufficient-trace-passage),
\[
\mathbb E[X_aT_a(h)]\longrightarrow
I(f,h):=\int_{\mathbb R^3}\!\int_{\mathbb R^2}
f(x)h(z)|x-(0,z)|^{-2\Delta}\,dz\,dx>0.
\]
Thus
\[
\liminf_{a\downarrow0}\bigl(-\mathbb E[X_aT_a^W(h)]\bigr)
\ge2p_{\beta_c}qI(f,h)>0.
\tag{12}
\]
The relevant conditional two-point asymptotic is established from the target-type covariance hypotheses in [the two-point regularity note](two-point-regularity.md). Equation (12) does not assert convergence of the collapsed-cumulant ratio or of \(T_a^W\).

The boundary cubic nevertheless has uniformly bounded second moments under the same two-point hypotheses. Indeed,
\[
|\mathbb E[W_rW_s]|\le
240(\tanh\beta_c)^{-2}G(r-s).
\tag{13}
\]
Expand the two cubics into their four odd monomials each. Every resulting spin product has at most six factors. The Ising pairing bound has at most 15 terms, and each pairing has a cross-block pair because both blocks contain an odd number of factors. All other covariance factors are at most one. Each cross-block pair differs from \(r-s\) by at most two nearest-neighbor steps; GKS and the one-edge lower bound \(G(e_i)\ge\tanh\beta_c\) imply that its covariance is at most \((\tanh\beta_c)^{-2}G(r-s)\). This proves the stated crude constant, including overlapping blocks. The plane summation of \(G(r-s)\le C(1+|r-s|)^{-2\Delta}\) is integrable at the continuum diagonal because \(2\Delta<2\), yielding \(\sup_a\mathbb E[T_a^W(h)^2]<\infty\).

These conclusions remain consistent with a Gaussian bulk hypothesis. The subtraction in (9) uses Gaussian Wick coefficients at microscopic lattice separation. It does not make \(W_r\) orthogonal to the span of boundary spins; (10) shows precisely the failure of that hoped-for cancellation. Its visible contribution can be a renormalized linear-spin component. Therefore (12) gives no lower bound on the nonlinear regression error \(N\), and no contradiction to Gaussianity by itself. It does rigorously rule out discarding such boundary composites on the basis of smooth bulk Wick convergence.

The subsequent [local odd projection theorem](local-odd-projection.md) identifies this component: with \(q=G(e_2-e_3)\) and \(t=\tanh\beta_c\), there is a fixed \(-2q\le\lambda_W\le-2t^2q<0\) such that the normalized plane sum of \(W-\lambda_W\sigma\) tends to zero in every finite \(L^r\), under the same covariance upper bound used for the plane field. The corresponding bulk assertion is unconditional under variance normalization. This handles each fixed local odd observable; it does not control observables whose support, degree, or coefficients grow with the boundary approximation scale.

## Why the bulk defect has the wrong normalization

The difference in normalization can be written explicitly. Choose a nonnegative compact bulk envelope \(F\) large enough that, for all sufficiently small \(a\),
\[
f(ax)h(ar)\le F(ax)F(ar)F(a(r+e_2))F(a(r+e_3))
\]
on the supports involved above. Such an envelope can be constant on neighborhoods of the two compact supports. Nonpositivity of every zero-field \(U_4\) implies
\[
0\le-\mathbb E[X_aT_a^W(h)]
\le c^{-2}a^{-(7-2\Delta)}
\bigl[-\kappa_4(\Phi_a(F))\bigr].
\tag{14}
\]
The boundary-cubic/bulk covariance carries factor \(c^2a^{5-2\Delta}\), while four bulk smearings carry \(c^4a^{12-4\Delta}\). The tuples with three adjacent boundary sites form a subset of the nonnegative sum defining the latter defect, which proves (14). Vanishing of \(\kappa_4(\Phi_a(F))\) alone gives no vanishing on its left. In fact (12) and (14) force a lower bound of order \(a^{7-2\Delta}\) on this bulk defect. This rate is only a simple consequence of the selected collapsed tuples, not a claimed sharp bound.

## Single-site locality retains the same issue

The microscopic conditional expectation in the full cubic lattice can also be written exactly. If \(\sigma_1,\ldots,\sigma_6\) are the six neighbors of a site, then
\[
\tanh\!\left(\beta\sum_{i=1}^6\sigma_i\right)
=a_1\sum_i\sigma_i
+a_3\sum_{i<j<k}\sigma_i\sigma_j\sigma_k
+a_5\sum_{i_1<\cdots<i_5}\prod_{j=1}^5\sigma_{i_j},
\tag{15}
\]
where, writing \(t_j=\tanh(j\beta)\),
\[
a_1=\frac{t_6+4t_4+5t_2}{32},\qquad
a_3=\frac{t_6-3t_2}{32}<0,\qquad
a_5=\frac{t_6-4t_4+5t_2}{32}.
\]
One verifies (15) on neighbor sums \(6,4,2,0\), then uses odd symmetry. The strict sign of \(a_3\) follows from \(\tanh(3u)<3\tanh u\) for \(u>0\). The DLR equation identifies its left side with the conditional mean of the central spin given every other spin.

Each distinct neighbor triple has a microscopic Wick subtraction of the form (9). The path between its first two neighbors through the central site has length two. By (7), its covariance with a far spin is bounded below in magnitude by a positive constant times the central spin's covariance: GKS supplies \(G(x,j)\ge\tanh\beta\,G(x,0)\) and \(G(k,l)\ge(\tanh\beta)^2\), so the explicit lower constant is \(2(\tanh\beta)^7\). Thus replacing the cubic terms in the exact local equation by their Gaussian Wick pairings discards terms of spin order. The local equation may still be useful after a justified renormalization of these composites; the Gaussian law of smooth bulk averages does not perform that renormalization. The quintic contribution in (15) is not analyzed here, and no cancellation between its contribution and the cubic one is ruled out.

The exact-model result of this pass is therefore a quantitative limitation: bulk Gaussian moment convergence controls fixed smooth macroscopic cumulants, whereas nearest-neighbor conditioning invokes fourth cumulants in random-sign half-box fields and composites at microscopic separation. Formula (3) is a genuine sufficient bound on one part of the regression error, but neither it nor the remaining linear approximation in (4) has been shown to vanish. The collapsed estimate (7) proves that replacing these quantities by zero merely because smooth bulk fourth defects vanish is invalid, even in the critical translation-invariant nearest-neighbor model. Additional control after removing the correct linear-spin component, together with control across boundary scales, is still required.

## Review

Independent review checked the full written argument, including the mixed-field Taylor constant, orthogonal projection scope, Ding–Song–Sun theorem applicability, union-current finite-energy bound, boundary covariance and second-moment estimates, normalization in (14), and six-neighbor expansion. A separate reviewer checked the current and plane-cubic argument and required the retained distinction between a covariance bounded away from zero and a proved unique limiting covariance. The research lead also read and checked the complete note. All reviews preserve the distinction between microscopic Gaussian Wick subtraction and orthogonal projection onto the boundary-spin span. No estimate closing the uniform boundary-regression gap was established.
