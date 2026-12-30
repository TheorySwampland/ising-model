# Vector white noise from the actual translation contact score

Written 2026-10-06. In the specified critical three-dimensional free Ising state, the three normalized DLR translation scores have a full-sequence vector white-noise limit with strictly positive covariance. Their contact normalization is rigorously non-tight, while their insertion against smooth spin-field polynomials can remain bounded. This sharpens the interpretation of the raw Ward density; it does not construct the magnetization scaling limit or a stress tensor.

The method extends the peer scalar theorem [dlr-score-white-noise.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-white-noise.md), read in full. Its conditional-centering, labeled-component, and joint-characteristic-function arguments are explicitly reused. The additions are the normalized even polar score, positivity of its vector covariance from the protected degree-six coefficient, and its precise spatial-derivative Ward normalization. The proof here uses ergodicity for pair self-averaging, so it claims no rate for that step and needs no additional mixing estimate.

## 1. Statement and exact local inputs

In the critical free state, use
\[
m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\quad
v_x=1-m_x^2,\quad
J_i(x)=\frac{\sigma_x-m_x}{v_x}
(\sigma_{x+e_i}-\sigma_{x-e_i}).
\tag{1}
\]
These are bounded local spin functions; \(v_x\ge\operatorname{sech}^2(6\beta_c)>0\). They are even under global spin flip and form a polar vector under the cubic group.

For real \(a\downarrow0\), define
\[
Z_{a,i}(f)=a^{3/2}\sum_{x\in\mathbb Z^3}f(ax)J_i(x),
\qquad f\in\mathcal S(\mathbb R^3).
\tag{2}
\]

**Theorem 1.** There is a constant \(\gamma>0\), belonging to the actual critical state, such that \(Z_a\) converges along the full real mesh sequence in law in strong \((\mathcal S')^3\) to a centered vector white noise \(Z\), with
\[
\mathbb E[Z_i(f)Z_j(h)]
=\gamma\,\delta_{ij}\int f(u)h(u)\,du.
\tag{3}
\]
All fixed joint Schwartz moments converge.

Let \(X_a(g)=d_a\sum_xg(ax)\sigma_x\), where \(d_a>0\) and
\[
\epsilon_a=d_a a^{-3/2}\longrightarrow0.
\tag{4}
\]
For any subsequence on which \(X_a\) converges in law in strong \(\mathcal S'\) to \(U\), the joint limit is \((Z,U)\), with \(Z\) independent of \(U\). The independence assertion itself does not require bounds on moments of \(X_a\). Mixed moment convergence additionally holds when the spin smears have the corresponding uniform higher absolute moments.

The only state property needed for pair self-averaging is translation ergodicity. For the actual cubic critical model, uniqueness and hence this ergodicity follow from critical continuity and the usual plus/minus ordering; see [Aizenman–Duminil-Copin–Sidoravicius, arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3), Corollaries 1.4–1.5 and Appendix B. This input supplies no spin exponent or mixing rate.

## 2. Finite covariance range and strictly positive vector covariance

The single-site DLR identity from [contact-ward-stress-obstruction.md](contact-ward-stress-obstruction.md) is
\[
\mathbb E[J_i(x)F]
=\mathbb E[(\sigma_{x+e_i}-\sigma_{x-e_i})\partial_xF].
\tag{5}
\]
In particular \(\mathbb E J_i(x)=0\), and
\[
K_{ij}(z):=\mathbb E[J_i(0)J_j(z)]=0
\quad\text{if }|z|_1>1.
\tag{6}
\]
Indeed the second observable then does not depend on \(\sigma_0\). Put
\[
\Gamma_{ij}=\sum_{|z|_1\le1}K_{ij}(z).
\tag{7}
\]
Translation invariance gives \(\Gamma_{ij}=\Gamma_{ji}\). The covariance of large cube averages makes \(\Gamma\) positive semidefinite. Cubic covariance and summation over all offsets force \(\Gamma=\gamma I\), initially with \(\gamma\ge0\).

Strict positivity needs an additional argument. Put \(C=\cosh(2\beta_c)\), \(S=\sinh(2\beta_c)\). In the unique Walsh expansion of \(J_i(x)\), the degree-six monomial
\[
\sigma_x\prod_{\substack{y\sim x\\y\ne x+e_i}}\sigma_y
\]
has coefficient \(-S^4/2\). This is exactly the prior Ward note's protected coefficient (UV1), also verified by the simplified polynomial in the companion note.

Let \(Y_L=\sum_{x\in\Lambda_L}J_i(x)\). Choose interior seven-site star blocks centered on a grid of spacing seven. Their number is asymptotic to \(|\Lambda_L|/7^3\). Conditional on all spins outside the blocks, block spin laws are independent. Every monomial of \(Y_L\) has diameter at most two, so it meets at most one selected block. The degree-six monomial above has a unique center, distinguished by the minority bipartite class. No different degree-six term can produce its support, and there are no higher-degree terms. Its coefficient therefore survives exterior conditioning unchanged.

A seven-site star has six internal and thirty incident external bonds. Its conditional density relative to uniform spins is at least \(e^{-72\beta_c}\). Walsh orthogonality thus bounds each conditional block variance from below by
\[
e^{-72\beta_c}\frac{S^8}{4}.
\]
Adding the conditionally independent blocks and using total variance gives
\[
\liminf_{L\to\infty}
\frac{\operatorname{Var}Y_L}{|\Lambda_L|}
\ge \frac{e^{-72\beta_c}S^8}{4\cdot7^3}>0.
\tag{8}
\]
By the finite covariance range, the left side equals \(\Gamma_{ii}=\gamma\). This proves strict positivity, not merely nonnegativity of a spectral density. At \(\beta=0\), the protected coefficient vanishes and the corresponding bilinear divergence can instead have \(\gamma=0\).

## 3. Uniform tails and pair self-averaging

Write \(J_i(x)=g_i(x)(\sigma_x-m_x)\), where
\[
g_i(x)=\frac{\sigma_{x+e_i}-\sigma_{x-e_i}}{v_x}
\]
is measurable on the opposite parity sublattice and uniformly bounded. Conditional on that sublattice, the spins at any finite collection of sites in the other class are independent, with means \(m_x\). This follows from their finite-set DLR law; no infinite conditional uniqueness assumption is needed.

The log moment-generating function of a centered variable of range length two is at most \(t^2/2\): its second derivative is a variance at most one under every exponential tilt. Apply this to each conditional spin, then use Cauchy–Schwarz on the two sublattice sums. For every finite vector coefficient family \(b_x\in\mathbb R^3\),
\[
\mathbb E\exp\!\left(t\sum_x b_x\cdot J(x)\right)
\le \exp\!\left(C_\beta t^2\sum_x|b_x|^2\right).
\tag{9}
\]
The boundedness of \(g\) is absorbed in \(C_\beta\). Absolute summability and truncation extend (9) to the Schwartz coefficients in (2). Their squared coefficient sums are uniformly bounded. This gives uniform exponential moments and hence uniform integrability of all fixed moments of the \(Z_a\) coordinates.

For component indices \(i,j\), define the random pair contraction
\[
B_a^{ij}(f,h)=a^3\sum_x\sum_{|z|_1\le1}
f(ax)h(a(x+z))J_i(x)J_j(x+z).
\tag{10}
\]
Then
\[
B_a^{ij}(f,h)\longrightarrow
\Gamma_{ij}\int fh
\quad\text{in every finite }L^p.
\tag{11}
\]

Here is a rate-free justification. For each fixed offset, the product of the two scores is a bounded local observable \(H_x=\tau_xH_0\). Translation ergodicity implies
\[
a^3\sum_xF(ax)H_x\longrightarrow\mathbb EH_0\int F
\quad\text{in }L^2
\]
for smooth Schwartz \(F\). One direct proof uses the density in the mean-zero Hilbert subspace of finite sums of translation coboundaries. For a coboundary \(H_x=K_{x+r}-K_x\), summation by parts bounds the weighted \(L^2\) norm by
\(a^3\sum_x|F(a(x-r))-F(ax)|\,\|K_0\|_2=O(a)\).
Uniform boundedness of the weighted averaging operator then extends the result to every mean-zero \(H_0\). Constants are the only invariant subspace by ergodicity. The mean follows by a real-mesh Riemann sum.

In (10), replacing \(h(a(x+z))\) by \(h(ax)\) has deterministic error \(O(a)\). The contractions are bounded deterministically by shifted discrete Cauchy–Schwarz and boundedness of the scores. Thus their \(L^2\) convergence upgrades to every finite \(L^p\). This proves (11) without treating distant pair products as independent.

## 4. Labeled components give Gaussian moments and independence

Expand a product of \(m\) score smears over labeled centers \(x_1,\ldots,x_m\), retaining their component indices. Join labels whenever their centers have \(\ell^1\) distance at most one; coincident centers are joined. If a singleton label is present and no extra spin observable is inserted, conditioning on that center annihilates the expectation exactly. Nonsingleton components have a freely chosen anchor and only finitely many relative placements at fixed \(m\).

More generally insert \(e^{iX_a(g)}\). Conditional on the complement of all singleton centers, those center spins are independent, no other score depends on them, and
\[
\mathbb E[J_i(x)e^{iu\sigma_x}\mid\sigma_{\ne x}]
=i(\sigma_{x+e_i}-\sigma_{x-e_i})\sin u.
\tag{12}
\]
The factor \(v_x\) cancels exactly. With \(u=d_ag(ax)\), each singleton is bounded by \(2d_a|g(ax)|\).

Suppose there are \(r\) singleton components and \(q\) nonsingleton components, and put \(k=m-r-2q\ge0\). The weighted anchor count, including the normalization in (2), bounds their total contribution by
\[
C\,a^{3m/2}a^{-3(r+q)}d_a^r
=C\,\epsilon_a^r a^{3k/2}.
\tag{13}
\]
For Schwartz tests, retain one decaying factor per component; its anchor sum is \(O(a^{-3})\), uniformly over real meshes. All sums converge absolutely. Thus every pattern with a singleton or a component of at least three labels vanishes under (4).

For even \(m=2q\), the remaining patterns are uniquely matched pairs. Dropping exclusions of adjacency between different pairs introduces only patterns with at most \(q-1\) anchors, of total order \(O(a^3)\). The resulting contribution for each matching is exactly the expectation of the product of its contractions (10), times \(e^{iX_a(g)}\). Equation (11) replaces that product by its deterministic limit with \(o(1)\) error, also with the bounded exponential present.

Consequently
\[
\mathbb E\!\left[e^{iX_a(g)}
\prod_{\ell=1}^mZ_{a,i_\ell}(f_\ell)\right]
-\mathcal W_\Gamma(\boldsymbol i,\boldsymbol f)\,
\mathbb Ee^{iX_a(g)}
\longrightarrow0,
\tag{14}
\]
where \(\mathcal W_\Gamma\) is the Wick moment of (3). For odd \(m\), all patterns vanish. Taking \(g=0\) proves the full Gaussian moment limits without any spin scaling hypothesis.

The uniform exponential bound (9) makes the moment-generating functions entire and locally uniformly bounded. Taylor coefficients in their white-noise source variables converge by (14); Cauchy estimates on a larger disk control the tails. This proves factorization of all finite joint characteristic functions of \(Z_a,X_a\), with no reliance on moment determinacy of a putative spin tangent.

## 5. Tightness in the strong distribution space

Finite covariance range gives a uniform Schwartz seminorm \(q\) such that
\[
\mathbb E|Z_{a,i}(f)|^2
\le C a^3\sum_x|f(ax)|^2
\le Cq(f)^2.
\tag{15}
\]
Let \(h_\nu\), \(\nu\in\mathbb N^3\), be the tensor Hermite basis. Every fixed Schwartz seminorm of \(h_\nu\) has polynomial growth. Choose \(p\) sufficiently large that
\[
\sum_\nu(1+|\nu|)^{-p}q(h_\nu)^2<\infty.
\]
For the negative Hermite norm
\[
\|T\|_{-p}^2
=\sum_\nu(1+|\nu|)^{-p}|T(h_\nu)|^2,
\]
Tonelli and (15) give \(\sup_a\mathbb E\|Z_{a,i}\|_{-p}^2<\infty\).
These random distributions belong to that Hilbert space almost surely. Its inclusion into the weaker negative space with exponent \(p+1\) is compact: the coordinate singular values tend to zero, with finite multiplicities. Markov's inequality makes the \(Z_a\) laws tight in the weaker Hilbert space.

Each negative Hermite space embeds continuously into strong \(\mathcal S'\). For every bounded set of Schwartz tests, their corresponding positive Hermite norms are uniformly bounded, so Cauchy–Schwarz controls the strong-dual seminorm. Images of the preceding compact Hilbert sets are therefore compact in strong \(\mathcal S'\). This supplies the claimed strong tightness explicitly.

The Gaussian moment limits determine all finite test evaluations. One may use the metrizable Hilbert realization just constructed to identify every subsequential law by its Hermite coordinates; it is the vector white noise (3). Hence the full real mesh sequence converges in strong \((\mathcal S')^3\).

For the joint statement with an arbitrary normalizer satisfying (4), there is a direct continuity-theorem argument that does not import tightness proved for a different spin normalization. Along the assumed convergent spin subsequence, (14) and its entire-function extension give, for every \((f_1,f_2,f_3,g)\in\mathcal S^4\),
\[
\mathbb E e^{i\sum_i Z_{a,i}(f_i)+iX_a(g)}
\longrightarrow
\exp\!\left(-\frac{\gamma}{2}\sum_i\|f_i\|_2^2\right)
\mathbb E e^{iU(g)}.
\]
The limiting characteristic functional is continuous at zero on \(\mathcal S^4\). [Biermé–Durieu–Wang, arXiv:1706.09326](https://arxiv.org/pdf/1706.09326), Theorem 2.3 and Corollary 2.4, give strong-distribution convergence from exactly these hypotheses. Their Hermite-sequence proof and its tightness argument in §5 apply to finitely many components by adding a finite component index to each coefficient. Thus the joint laws converge in strong \((\mathcal S')^4\) to the independent pair. Uniform higher spin moments, when assumed, combine with (9) and Hölder to give uniform integrability of mixed monomials.

## 6. Non-tight contact normalization and the surviving weak response

For a nonzero real \(f\), define the physical central-translation contact score
\[
\mathscr S_{a,i}(f)
=\frac1{2a}\sum_xf(ax)J_i(x)
=\frac{Z_{a,i}(f)}{2a^{5/2}}.
\tag{16}
\]
Theorem 1 implies that for every fixed \(M<\infty\),
\[
\mathbb P(|\mathscr S_{a,i}(f)|\le M)\longrightarrow0.
\tag{17}
\]
Indeed the corresponding event for \(Z_{a,i}(f)\) has radius \(2Ma^{5/2}\to0\), while its limiting Gaussian has positive variance and no atom at zero. This proves non-tightness, not merely a variance divergence.

There is nevertheless a controlled smooth insertion. Let
\(\Phi_a(g)=c a^{3-\Delta}\sum_xg(ax)\sigma_x\), with \(1/2<\Delta<1\), and assume the uniform spin-smear moments explicitly stated in [boolean-ward-consistency.md](boolean-ward-consistency.md), (10). For compactly supported smooth \(f,g_1,\ldots,g_n\), put \(F_a=\prod_j\Phi_a(g_j)\). The exact contact identity yields
\[
\mathbb E[\mathscr S_{a,i}(f)F_a]
=\mathbb E[L_{M_a}F_a],
\quad
(M_a\sigma)_x
=f(ax)\frac{\sigma_{x+e_i}-\sigma_{x-e_i}}{2a}.
\tag{18}
\]

The matrix \(M_a=fD_{i,a}\) has an antisymmetric part
\((fD_{i,a}+D_{i,a}f)/2\), with entries \(O(a^{-1})\), and a symmetric part
\((fD_{i,a}-D_{i,a}f)/2\), with entries \(O(1)\). Pairing the former against smooth test differences and bounding the latter directly gives the same deterministic \(O(a^{-3})\) product-remainder bound as in the inherited Ward construction. Its transpose obeys
\[
M_a^Tg=-D_{i,a}(fg)=-\partial_i(fg)+O(a^2).
\]
The finite flip expansion therefore gives
\[
\boxed{
\mathbb E[Z_{a,i}(f)F_a]
=2a^{5/2}\left\{
\sum_j\mathbb E\!\left[
\Phi_a(-\partial_i(fg_j))
\prod_{\ell\ne j}\Phi_a(g_\ell)\right]
+O(a^{2-\Delta}+a^{3-2\Delta})
\right\}.
}
\tag{19}
\]

The conditional moment bounds keep the braces bounded. If the spin moments converge, the braces have the stated derivative limit. Neither that limit nor a special-conformal combination of such limits has been set to zero.

Thus the raw score has nondegenerate independent white noise at normalization \(a^{3/2}\), diverges at the contact normalization \(a^{-1}\), and has an \(a^{5/2}\)-order correlation with these smooth spin polynomials before amplification. Leading independence discards precisely the order retained by (18). It cannot justify dropping the Ward insertion.

The covariance constant \(\gamma\) is a finite local quantity of the score, not the amplitude or exponent of the critical spin covariance. This auxiliary Gaussian limit neither makes the spin tangent Gaussian nor proves a non-Gaussian tangent exists. The remaining conformal issue is still the signed contact or stress response after the appropriate amplification and renormalization.
