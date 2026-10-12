# The original local odd spin channel

Unit **Ising 3.3.7**, batch **032**, 2026-10-12 UTC. Author manuscript **v2**.
Mathematical contributors: **root / Lacia** and **/root/audit_020**.
A new complete noncontributor review is a separate, pending step. The original problem remains **OPEN**.

## 1. Object, assumptions and conclusions

The state throughout is the original unit-nearest-neighbor, zero-field critical free Ising state on \(\mathbb Z^3\):
\[
 \mu=\mu_{\beta_c}^{\mathrm f},\qquad
 G(y)=\mu(\sigma_0\sigma_y),\qquad
 P=\{(0,z):z\in\mathbb Z^2\}.
 \tag{LOS1}
\]
It is translation invariant and invariant under global spin flip. Every correlation of a finite even spin set is strictly positive; a finite connecting edge set gives a positive lower bound, also recovered in Section 3. No coupling, boundary condition, random dilution, reflection allocation, or source prior is changed.

A local odd observable is a fixed real function of spins in a finite set \(D\subset\mathbb Z^3\), satisfying \(F(-\sigma)=-F(\sigma)\). Its translate is \(\tau_yF(\sigma)=F((\sigma_{y+x})_{x\in D})\). Its finite Walsh expansion is
\[
 F=\sum_{\substack{A\subset D\\ |A|\ {\rm odd}}}
       \widehat F(A)\sigma_A,\qquad
 \sigma_A=\prod_{x\in A}\sigma_x .
 \tag{LOS2}
\]
Coefficients may have either sign. Oddness gives \(\mu F=0\). An observable used as an actual plane observation below has \(D\subset P\).

**Theorem A, unconditional original-model channel.** For every such \(F\) there is a finite deterministic coefficient \(\alpha_F\), linear in \(F\), such that for every two fixed local odd observables \(F,H\),
\[
 \frac{\mu(F\,\tau_yH)}{G(y)}
       \longrightarrow \alpha_F\alpha_H
       \quad\text{uniformly as }|y|\longrightarrow\infty.
 \tag{LOS3}
\]
Uniformly means that the supremum of the absolute error over all lattice \(y\) outside a ball tends to zero. Also \(\alpha_{\sigma_x}=1\) for every fixed \(x\). This theorem uses the critical \(d=3\) current mixing and IIC results of Panis, with the original current representation. It assumes neither H2 nor a Gaussian branch.

**Theorem B, plane scaling and moments.** Assume the unit's H2 at one fixed \(c>0\), \(\Delta\in(1/2,1)\), with all real meshes, as restated in Section 6. For fixed local odd \(F\) supported on \(P\), every fixed real Schwartz \(h\) on \(\mathbb R^2\), and every \(1\le p<\infty\),
\[
 \left\|c a^{2-\Delta}\sum_{z\in\mathbb Z^2}h(az)
       \bigl(\tau_{(0,z)}F-\alpha_F\sigma_{(0,z)}\bigr)
       \right\|_{L^p(\mu)}\longrightarrow0 .
 \tag{LOS4}
\]
Every fixed mixed moment with fixed bulk and plane spin sources can consequently replace these composite observables by \(\alpha_F\) times the spin trace. H2 alone does not assert the existence of higher moment limits.

**Theorem C, a strong distributional remainder.** For each fixed \(F\) in Theorem B, its residual atomic field converges to zero in probability in the strong topology of \(\mathcal S'(\mathbb R^2)\). More precisely, with \(\rho(u)=(1+|u|^2)^{-2}\), its \(\rho\)-weighted \(H^{-s}\) norm tends to zero in mean square for every fixed \(s>1\). Section 8 proves the random-field construction, measurability and topology.

These conclusions identify a class of local odd observations. They do not identify the full microscopic plane conditional projection, produce a compensated FCS response floor, establish H2, exclude Gaussianity, or construct the original conformal field limit.

## 2. The current input and its exact locality

For \(\beta>0\) and a connected finite free box \(\Lambda\), currents take values \(n_e\in\mathbb N\) on its original nearest-neighbor edges. Write \(\partial n\) for vertices of odd total incident current, and, for finite even \(S\subset\Lambda\),
\[
 w_\beta(n)=\prod_{e\in E(\Lambda)}\frac{\beta^{n_e}}{n_e!},
 \quad Z_{\Lambda,\beta}^S=\sum_{\partial n=S}w_\beta(n),
 \quad \mathbb P_{\Lambda,\beta}^S(n)
       =\frac{\mathbf1_{\{\partial n=S\}}w_\beta(n)}
                    {Z_{\Lambda,\beta}^S},
 \quad \mu_{\Lambda,\beta}(\sigma_S)
       =\frac{Z_{\Lambda,\beta}^S}{Z_{\Lambda,\beta}^{\varnothing}}.
 \tag{LOS5}
\]
All these partition functions are positive. Products and source sets always use parity: two copies of the same physical spin cancel. The infinite free source-current measures \(\mathbb P_\beta^S\) exist for finite even \(S\), including \(S=\varnothing\), as recalled in Panis Section 2.

Here is the part of [Panis, Theorem 2.5](https://arxiv.org/pdf/2406.15243v2) that will be used. Given a finite inner box \(\Lambda_n\) and \(\varepsilon>0\), there is \(N\ge n\) such that, for every \(y,y'\notin\Lambda_N\), every event \(E\) of current edges with both endpoints in \(\Lambda_n\), and every event \(J\) of edges with both endpoints outside \(\Lambda_N\),
\[
 \begin{split}
 |\mathbb P_{\beta_c}^{0y}(E\cap J)
   -\mathbb P_{\beta_c}^{0y}(E)\mathbb P_{\beta_c}^{0y}(J)|
       &\le\varepsilon,\\
 |\mathbb P_{\beta_c}^{0y}(E)
   -\mathbb P_{\beta_c}^{0y'}(E)|&\le\varepsilon.
 \end{split}
 \tag{LOS6}
\]
The theorem is stronger: it allows a fixed finite number of independent currents, all allowed near and far source positions, and a sufficiently near-critical interval below \(\beta_c\). Only one current at \(\beta_c\) is used here. The inner and outer event bounds are absolute errors, not errors divided by the event probabilities. The allowed outer sigma-field is the whole exterior sigma-field, but the separating annulus is not conditioned on.

For inner and outer random variables \(0\le X,Y\le M\), layer-cake integration of LOS6 gives \(|\operatorname{Cov}(X,Y)|\le M^2\varepsilon\). Panis Theorem 3.1 constructs \(\mathbb P^{0\infty}\) and gives local convergence to it independently of how \(y\) tends to infinity. In fact the second bound in LOS6 makes each finite-edge marginal Cauchy in total variation. It will be combined with explicit uniform integrability for the unbounded local functions used below.

This is an input for homogeneous original currents. No assertion of current-region total-variation factorization, mixing conditional on an annulus, or mixing for the physical folded random-domain kernels is inferred. Section 11 records the actual source reading and the finite-box interpretation of Panis (5.23).

## 3. Finite parity toggles, normalization and uniform moments

For every finite odd set \(A\), select a finite edge set \(K_A\) with
\[
 \partial K_A=A\triangle\{0\}.
 \tag{LOS7}
\]
Pair the vertices of the even set on the right, join the pairs by finite lattice paths, and take the symmetric difference of their edge sets. This proves existence. For \(A\subset P\), paths may be taken in the connected plane lattice. For \(A=\{0\}\), choose \(K_A=\varnothing\).

For a finite edge set \(K\), define an involution \(T_K\) by
\[
 (T_Kn)_e=
 \begin{cases}
 n_e+1,&e\in K,\ n_e\text{ even},\\
 n_e-1,&e\in K,\ n_e\text{ odd},\\
 n_e,&e\notin K.
 \end{cases}
 \qquad
 \partial(T_Kn)=\partial n\triangle\partial K .
 \tag{LOS8}
\]
The decrement is nonnegative because an odd count is at least one. Applying the same rule twice restores every count. Thus this is a bijection between the two indicated source classes, including the empty source class.

The ratio of current weights is exactly
\[
 r_K(n)=\frac{w_\beta(T_Kn)}{w_\beta(n)}
 =\prod_{e\in K}r_e(n_e),\qquad
 r_e(j)=
 \begin{cases}
 \beta/(j+1),&j\text{ even},\\
 j/\beta,&j\text{ odd}.
 \end{cases}
 \tag{LOS9}
\]
If \(S'=S\triangle\partial K\), summing this bijection gives the finite-volume identity
\[
 \mu_{\Lambda,\beta}(\sigma_{S'})
       =\mu_{\Lambda,\beta}(\sigma_S)
                 \mathbb E_{\Lambda,\beta}^S r_K.
 \tag{LOS10}
\]
This retains the original spin normalization. There is no extra factor of two or a configuration-dependent normalization.

Here and in the rest of the proof set \(\beta=\beta_c>0\). In a finite box, condition on all edge parities \(\eta_e=n_e\bmod2\). On every parity configuration allowed by the source constraint, the conditional counts are independent and
\[
 \mathbb P^S(n_e=j\mid(\eta_b)_b)
 =\frac{\mathbf1_{\{j\bmod2=\eta_e\}}\beta_c^j/j!}
             {Z_{\eta_e}},\qquad
 Z_0=\cosh\beta_c,\quad Z_1=\sinh\beta_c .
 \tag{LOS11}
\]
The source condition only constrains \(\eta\); after it is fixed, the remaining weight factors over edges. These are Poisson weights conditioned on parity. Since \(r_e(j)\le C_{\beta_c}(1+j)\), each parity-conditioned \(p\)-moment is finite. Conditional independence therefore gives, for each fixed \(0<p<\infty\), a finite \(C_{p,\beta_c}\ge1\) with
\[
 \sup_{\Lambda,S}\mathbb E_{\Lambda,\beta_c}^S r_K^p
       \le C_{p,\beta_c}^{|K|}.
 \tag{LOS12}
\]
The constant is independent of source positions, the volume and the location of the edges of \(K\). It depends on their number. No assertion uniform in unbounded \(|K|\) is made.

The first moment has particularly simple constants. With \(t=\tanh\beta_c\in(0,1)\), direct summation of LOS11 yields
\[
 \mathbb E(r_e\mid\eta_e=0)=t,\qquad
 \mathbb E(r_e\mid\eta_e=1)=t^{-1},\qquad
 t^{|K|}\le\mathbb E_{\Lambda,\beta_c}^S r_K\le t^{-|K|}.
 \tag{LOS13}
\]
For example the first numerator is \(\sum_{j\ {\rm even}}\beta_c^{j+1}/(j+1)!=\sinh\beta_c\); the second numerator is \(\cosh\beta_c\).

At fixed finite \(S,K\), local convergence of finite-box currents, LOS12 with an order greater than one, and truncation pass LOS10 to the infinite free state:
\[
 \mu(\sigma_{S\triangle\partial K})
       =\mu(\sigma_S)\mathbb E_{\beta_c}^S r_K,
 \qquad
 t^{|K|}\le\mathbb E_{\beta_c}^S r_K\le t^{-|K|}.
 \tag{LOS14}
\]
To spell out the unbounded passage, first replace \(r_K\) by \(r_K\wedge M\), pass this bounded local function, and use LOS12 to make the two omitted expectations uniformly small as \(M\to\infty\). Higher moments in LOS12 also pass as upper bounds by truncation. Applying LOS14 with \(S=\varnothing\) proves positivity of every finite even spin correlation, using an edge set with the desired boundary.

These arguments do not presume an infinite conditional-parity product law. The finite-volume factorization and its uniform bounds suffice for every subsequent infinite-current and IIC passage.

## 4. One endpoint, two endpoints and the coefficient \(\alpha_F\)

For \(y\ne0\), LOS14 with \(S=\{0,y\}\) and LOS7 gives
\[
 \frac{\mu(\sigma_A\sigma_y)}{G(y)}
       =\mathbb E_{\beta_c}^{0y}r_{K_A}.
 \tag{LOS15}
\]
Repeated labels on the left are interpreted by symmetric difference, even if \(y\in A\).

For a fixed \(K_A\), LOS6 makes the expectations of \(r_{K_A}\wedge M\) uniformly Cauchy over all sufficiently distant \(y\). LOS12 controls the tails independently of \(y\). Thus
\[
 \alpha_A:=\lim_{|y|\to\infty}\mathbb E^{0y}r_{K_A}
       =\mathbb E^{0\infty}r_{K_A},
 \qquad t^{|K_A|}\le\alpha_A\le t^{-|K_A|}.
 \tag{LOS16}
\]
The IIC expectation equality follows from its local convergence and the same uniform-integrability bound; the IIC inherits the required higher-moment bound by truncation. The limit is uniform in directions. If a different finite \(K_A\) has the same boundary, LOS15 gives exactly the same expectation for every \(y\), so \(\alpha_A\) is independent of that choice.

Let \(A,B\) be fixed odd sets. For all sufficiently distant \(y\), the edge sets \(K_A\) and \(y+K_B\) are disjoint. Their toggles then have the product weight ratio, giving
\[
 \frac{\mu(\sigma_A\sigma_{y+B})}{G(y)}
       =\mathbb E^{0y}
             \bigl[r_{K_A}\,r_{y+K_B}\bigr].
 \tag{LOS17}
\]
This is an identity in one source current, not a replacement by two independent currents.

Write \(X=r_{K_A}\), \(Y=r_{y+K_B}\), and \(X_M=X\wedge M\), \(Y_M=Y\wedge M\). For a fixed inner box containing \(K_A\), all edges of \(y+K_B\) lie outside the outer box when \(|y|\) is large enough. LOS6 then applies. Uniform fourth moments from LOS12 imply
\[
 |\operatorname{Cov}_{\mathbb P^{0y}}(X,Y)|
       \le M^2\varepsilon+C_{A,B}/M,\qquad M\ge1.
 \tag{LOS18}
\]
Indeed \(\|X-X_M\|_2\le(\mathbb EX^4)^{1/2}/M\), and the same bound holds for \(Y\). Cauchy--Schwarz controls the change in the joint expectation; the changes in the product of expectations are bounded in the same way, using the uniform first and second moments. The bounded covariance is at most \(M^2\varepsilon\).

For fixed \(M\), \(\varepsilon\) can be arbitrarily small by taking the endpoint farther away. Afterwards \(M\to\infty\) proves covariance decay. Translation and the unordered source convention give
\[
 \mathbb E^{0y}r_{y+K_B}
       =\mathbb E^{-y,0}r_{K_B}
       =\mathbb E^{0,-y}r_{K_B}\longrightarrow\alpha_B.
 \tag{LOS19}
\]
Together with LOS16--17 this proves the monomial case of LOS3, uniformly over all distant \(y\).

Set
\[
 \alpha_F=\sum_{A\ {\rm odd}}\widehat F(A)\alpha_A,\qquad
 \alpha_{\sigma_0}=1.
 \tag{LOS20}
\]
Finite Walsh expansion proves LOS3 for arbitrary signed local odd \(F,H\). The coefficient is independent of enlarging the finite set used to express \(F\), since the additional Walsh coefficients are zero.

For a fixed vertex \(x\), take \(A=B=\{x\}\) in LOS17. Its left side is \(G((y+x)-x)/G(y)=1\). Its limit is \(\alpha_{\{x\}}^2\). Strict positivity in LOS16 therefore proves
\[
 \alpha_{\sigma_x}=1,\qquad
 \frac{G(y-x)}{G(y)}\longrightarrow1
       \quad\text{for each fixed }x.
 \tag{LOS21}
\]
Thus no H2 or directional scaling assumption is needed for this fixed-translation ratio.

In particular, for \(\widetilde F=F-\alpha_F\sigma_0\) and \(\widetilde H=H-\alpha_H\sigma_0\),
\[
 \alpha_{\widetilde F}=0,\qquad
 \frac{\mu(\widetilde F\,\tau_y\widetilde H)}{G(y)}
       \longrightarrow0 .
 \tag{LOS22}
\]
For the self-covariance this is an absolute \(o(G(y))\) bound; no pointwise sign for the residual covariance is asserted. This completes Theorem A.

## 5. All contacts and the uniform even-moment comparison

The separated-edge argument of Section 4 must not be used when several local supports overlap. A different exact toggle handles every overlap.

Take \(2m\) odd sets \(A_i\) and arbitrary centers \(z_i\in\mathbb Z^3\), allowing repetitions. Define
\[
 S=\mathop{\triangle}_{i=1}^{2m}\{z_i\},\qquad
 S'=\mathop{\triangle}_{i=1}^{2m}(z_i+A_i),\qquad
 K=\mathop{\triangle}_{i=1}^{2m}(z_i+K_{A_i}).
 \quad \partial K=S\triangle S'.
 \tag{LOS23}
\]
Both source sets are even. Boundary commutes with symmetric difference. LOS14 and \(|K|\le\sum_i|K_{A_i}|\) imply
\[
 0\le
 \mu\!\left(\prod_{i=1}^{2m}\sigma_{z_i+A_i}\right)
 =\mu(\sigma_S)\mathbb E^S r_K
 \le \left(\prod_{i=1}^{2m}t^{-|K_{A_i}|}\right)
            \mu\!\left(\prod_{i=1}^{2m}\sigma_{z_i}\right).
 \tag{LOS24}
\]
The source \(S=\varnothing\) is allowed and has \(\mu(\sigma_S)=1\). Repeated centers and target spin labels cancel in the indicated source sets. Edges toggled twice disappear from \(K\), so overlaps incur no further spatial cost. Constants only involve the fixed local edge sets and the number of factors.

Define the finite coefficient budget
\[
 \mathcal C_F=\sum_{A\ {\rm odd}}
        |\widehat F(A)|\,t^{-|K_A|}.
 \qquad |\alpha_F|\le\mathcal C_F.
 \tag{LOS25}
\]
Taking absolute values of Walsh coefficients in LOS24 yields
\[
 \left|\mu\!\left(\prod_{i=1}^{2m}\tau_{z_i}F\right)\right|
       \le \mathcal C_F^{2m}
                \mu\!\left(\prod_{i=1}^{2m}\sigma_{z_i}\right).
 \tag{LOS26}
\]
For different fixed \(F_i\), replace \(\mathcal C_F^{2m}\) by \(\prod_i\mathcal C_{F_i}\). Positivity of even spin correlations justifies the absolute expansion; no monotonicity or positive Walsh cone for \(F\) is required. The same estimate applies to \(\widetilde F\), with \(\mathcal C_{\widetilde F}\le\mathcal C_F+|\alpha_F|\le2\mathcal C_F\), after adjoining the anchor spin to its support if needed.

## 6. H2, plane normalization and every fixed \(L^p\)

From this section onward impose the separately unproved hypothesis
\[
 \Phi_a(f)=c a^{3-\Delta}\sum_x f(ax)\sigma_x,\qquad
 \mu(\Phi_a(f)\Phi_a(g))
       \longrightarrow
       \iint f(u)g(v)|u-v|^{-2\Delta}\,du\,dv
 \tag{LOS27}
\]
for every real compact smooth bulk \(f,g\), along all real \(a\downarrow0\), at the one fixed \(c>0\), \(\Delta\in(1/2,1)\). This is H2, not an assertion that H2 has been established.

The existing [boundary-screening theorem](boundary-screening.md), BS7--22, gives the plane covariance limit and its absolute-coefficient budget. In particular, writing \(p_b(h)=\sup_u(1+|u|)^b|h(u)|\), for fixed \(b>2\),
\[
 G(x)\le C(1+|x|)^{-2\Delta},\qquad
 V_a(|h|):=c^2a^{4-2\Delta}
       \sum_{z,w}|h(az)h(aw)|G((0,z-w))
       \le C_b p_b(h)^2,\quad 0<a\le1.
 \tag{LOS28}
\]
Changing the constant covers any bounded initial mesh interval. The row proof of BS22 only needs the indicated decay, so this bound also applies to the polynomially decaying functions used in Section 8. Absolute values do not have to be smooth. For Schwartz \(h\) all these sums are finite.

For \(D\subset P\), write \(F_z=\tau_{(0,z)}F\) and define
\[
 Y_a^F(h)=c a^{2-\Delta}\sum_z h(az)F_z,\qquad
 T_a(h)=c a^{2-\Delta}\sum_z h(az)\sigma_{(0,z)}.
 \tag{LOS29}
\]
At each fixed \(a\), these are bounded measurable random variables: coefficients are absolutely summable and \(F\) is bounded. Infinite sums and their fixed moments can first be truncated and then passed by absolute summability.

Apply LOS26 to the even-moment expansion, followed by the original zero-field ferromagnetic pairing inequality BS29:
\[
 \mu|Y_a^F(h)|^{2m}
 \le \mathcal C_F^{2m}
       \mu\!\left(ca^{2-\Delta}\sum_z|h(az)|
                      \sigma_{(0,z)}\right)^{2m}
 \le \mathcal C_F^{2m}(2m-1)!!\,V_a(|h|)^m.
 \tag{LOS30}
\]
The first comparison concerns expectations of even expansions, not a pointwise domination by a signed spin sum. The spin pairing inequality retains repeated physical labels, as explained and proved by the switching recursion in BS29. Thus every fixed moment of \(Y_a^F(h)\) and of the residual \(Y_a^{\widetilde F}(h)\) is uniformly bounded under H2.

Here is the separate \(L^2\) argument. Let
\(\gamma(y)=\mu(\widetilde F\,\tau_y\widetilde F)\).
For every \(\varepsilon>0\), LOS22 supplies a fixed \(R<\infty\) such that \(|\gamma(y)|\le\varepsilon G(y)\) for \(|y|>R\). On the remaining finite set, \(|\gamma(y)|\le\|\widetilde F\|_\infty^2\).

For every fixed tangential displacement \(r\), Cauchy--Schwarz for the deterministic coefficient sequences gives
\[
 \sum_z|h(az)h(a(z+r))|
       \le\sum_z|h(az)|^2\le C_h a^{-2}.
 \tag{LOS31}
\]
Consequently the part of the residual variance with \(|z-w|\le R\) is at most \(C_{F,h,R}a^{2-2\Delta}\). This includes identical centers and every local-support overlap. The remaining part is at most \(\varepsilon V_a(|h|)\). Thus
\[
 \|Y_a^{\widetilde F}(h)\|_2^2
       \le C_{F,h,R}a^{2-2\Delta}
                   +\varepsilon C_b p_b(h)^2 .
 \tag{LOS32}
\]
First \(a\downarrow0\), then \(\varepsilon\downarrow0\). Since \(\Delta<1\), this proves the \(L^2\) conclusion over the full real-mesh limit.

For \(p>2\), choose a fixed even \(q>p\). With
\(\vartheta=(1/p-1/q)/(1/2-1/q)\in(0,1)\), interpolation and LOS30 give
\[
 \|Y_a^{\widetilde F}(h)\|_p
 \le \|Y_a^{\widetilde F}(h)\|_2^\vartheta
          \|Y_a^{\widetilde F}(h)\|_q^{1-\vartheta}
       \longrightarrow0 .
 \tag{LOS33}
\]
For \(1\le p\le2\), \(L^2\) contraction suffices. This proves Theorem B's \(L^p\) statement. No Gaussian assumption, field-law convergence, extra contact estimate, or independent \(E_\Delta\) hypothesis entered.

## 7. Joint mixed-moment replacement and its quantifiers

Take fixed local odd plane observables \(F_1,\ldots,F_k\), fixed plane Schwartz tests \(h_1,\ldots,h_k\), and a fixed finite collection of original bulk or plane spin sources \(Z_{a,1},\ldots,Z_{a,\ell}\). The latter are normalized using the same \(c,\Delta\). H2 and BS29--30 give their uniform moments of every fixed order. Sections 5--6 give the corresponding budgets for all composite coordinates.

For any fixed monomial in these finitely many variables, expand the difference obtained by replacing one composite factor at a time. Each term contains one \(Y_a^{F_j}(h_j)-\alpha_{F_j}T_a(h_j)\) factor and finitely many uniformly moment-bounded factors. Hölder with an order at least the total degree, and LOS33, prove
\[
 \begin{split}
 &\mu\!\left[\prod_{j=1}^kY_a^{F_j}(h_j)
                      \prod_{i=1}^{\ell}Z_{a,i}\right]\\
 &\qquad-
    \left(\prod_{j=1}^k\alpha_{F_j}\right)
       \mu\!\left[\prod_{j=1}^kT_a(h_j)
                      \prod_{i=1}^{\ell}Z_{a,i}\right]
       \longrightarrow0 .
 \end{split}
 \tag{LOS34}
\]
Repeated factors are included by repeating indices. For degree one use \(L^1\) convergence directly. This is a replacement identity; H2 alone does not imply that either higher-moment expression has a limit.

If, additionally, the original bulk fields have the joint law convergence required in BS4, that old theorem constructs the joint trace and proves all of its fixed mixed-moment limits. LOS4 and LOS34 then append \(\alpha_{F_j}T(h_j)\) as the limits of the corresponding composite coordinates, in joint law and every fixed mixed moment. This extra field-law premise is explicit. A Gaussian bulk branch would make those limiting coordinates Gaussian; the present result neither asserts nor excludes that branch.

## 8. Strong tempered-distribution convergence of the fixed residual

Fix \(F\) and retain H2. Define the real residual atomic distribution
\[
 \mathcal D_a
       =c a^{2-\Delta}\sum_{z\in\mathbb Z^2}
                       \widetilde F_z\,\delta_{az},
 \qquad
 \rho(u)=(1+|u|^2)^{-2}.
 \tag{LOS35}
\]
Every \(\mathcal D_a\) is tempered: absolute summability against Schwartz tests follows from boundedness of \(\widetilde F_z\). No unproved point-field product or restriction is used.

Fix \(s>1\). Use the Fourier convention
\(\widehat \nu(p)=\int e^{-ip\cdot u}\nu(du)\) and
\[
 \|\nu\|_{H^{-s}}^2
       =(2\pi)^{-2}\int_{\mathbb R^2}
             (1+|p|^2)^{-s}|\widehat\nu(p)|^2\,dp .
 \tag{LOS36}
\]
The integral of \((1+|p|^2)^{-s}\) is finite in two dimensions. Thus \(\delta_u\in H^{-s}\) with norm independent of \(u\).

For each fixed \(a\), \(\sum_z\rho(az)<\infty\). The series for \(\rho\mathcal D_a\) consequently converges absolutely in \(H^{-s}\), with a deterministic bound on the norm of its tail. Finite atomic truncations are measurable random vectors in the separable real Hilbert space \(H^{-s}\): their coefficients are local spin functions. Their norm limit is therefore strongly measurable. Its Fourier transform is the absolutely convergent sum
\(\mathcal D_a(\rho e^{-ip\cdot u})\); this notation denotes that sum, not a claim that the test is Schwartz.

The proof of LOS31--32 needs only the absolute coefficient bound. Since
\(|\rho(u)e^{-ip\cdot u}|=\rho(u)\), it applies uniformly for all \(p\in\mathbb R^2\). A decay exponent \(b\) with \(2<b<4\) makes \(p_b(\rho)<\infty\). For every \(\varepsilon>0\), the same fixed covariance cutoff \(R\) therefore yields
\[
 \sup_{p\in\mathbb R^2}
       \mu\left|\mathcal D_a(\rho e^{-ip\cdot u})\right|^2
       \le C_{F,\rho,R}a^{2-2\Delta}
                  +\varepsilon C_\rho
       \longrightarrow_{\ \limsup\ a\downarrow0\ }\,
                  \varepsilon C_\rho .
 \tag{LOS37}
\]
For complex phases, expand the squared modulus with conjugate coefficients and use the same absolute bound. Fixed-\(a\) double sums are absolutely convergent, so covariance expansion is legitimate.

Tonelli's theorem applied to the nonnegative Fourier integrand, followed by LOS37 and then \(\varepsilon\downarrow0\), gives
\[
 \mu\|\rho\mathcal D_a\|_{H^{-s}}^2
       =(2\pi)^{-2}\int(1+|p|^2)^{-s}
             \mu|\mathcal D_a(\rho e^{-ip\cdot u})|^2\,dp
       \longrightarrow0 .
 \tag{LOS38}
\]
The same estimates give a finite uniform bound during this passage. This is stronger than needing only pointwise Fourier convergence and dominated convergence.

Finally, multiplication by \(\rho^{-1}(u)=(1+|u|^2)^2\) maps \(H^{-s}\) continuously into the strong dual \(\mathcal S'_\beta\). Indeed for every bounded set \(\mathcal B\subset\mathcal S(\mathbb R^2)\),
\[
 \sup_{\varphi\in\mathcal B}|\mathcal D_a(\varphi)|
       \le \|\rho\mathcal D_a\|_{H^{-s}}
            \sup_{\varphi\in\mathcal B}
                    \|\rho^{-1}\varphi\|_{H^s}.
 \tag{LOS39}
\]
The last supremum is finite: choose an integer \(k\ge s\); finitely many Schwartz seminorms bound the \(H^k\) norm of the polynomial times \(\varphi\). Thus each strong-dual seminorm in LOS39 tends to zero in mean square. The continuous image of the Hilbert-valued random variable is strong-Borel measurable. For any strong neighborhood of zero its preimage contains an \(H^{-s}\) norm ball; Markov's inequality and LOS38 imply convergence in probability to zero in \(\mathcal S'_\beta\).

This proves Theorem C for every fixed \(F\). It is a zero-remainder statement on the original probability space, not existence of the full spin scaling field, and it makes no strong-topology assertion for arbitrarily growing local observables.

## 9. A permitted slow-window corollary

The fixed-local statement admits a precise but nonquantitative diagonal extension. Let \(D_k=P\cap[-k,k]^3\), and let \(V_k\) be the finite-dimensional space of odd spin functions on \(D_k\). Fix any finite or countable list of real plane Schwartz tests \(h_j\).

For each fixed \(k\), each fixed finite \(p\), and each fixed test \(h_j\), finite Walsh expansion and \(|\widehat F(A)|\le\|F\|_\infty\) imply
\[
 \sup_{\substack{F\in V_k\\ \|F\|_\infty\le1}}
       \|Y_a^F(h_j)-\alpha_FT_a(h_j)\|_p
       \longrightarrow0 .
 \tag{LOS40}
\]
There are finitely many basis monomials, so the supremum is bounded by the sum of their residual \(L^p\) norms. This is a finite-dimensional argument, not an entropy-free assertion about the whole microscopic plane.

Choose a strictly decreasing sequence \(a_k\downarrow0\) with \(a_k\le k^{-2}\), such that for all \(0<a\le a_k\), every \(j\le k\) in the chosen list and every integer \(1\le p\le k\), the supremum in LOS40 is at most \(1/k\). Define \(k(a)=\max\{k:a\le a_k\}\) for small \(a\). Then \(k(a)\to\infty\), \(a k(a)\le1/k(a)\to0\), and for every family \(F_a\in V_{k(a)}\) with \(\|F_a\|_\infty\le1\),
\[
 \|Y_a^{F_a}(h_j)-\alpha_{F_a}T_a(h_j)\|_p
       \longrightarrow0
 \quad\text{for each fixed listed }h_j
       \text{ and each fixed }1\le p<\infty.
 \tag{LOS41}
\]
For noninteger \(p\), use an integer at least \(p\). The sequence exists because the fixed-window limits hold for all real meshes. It does not furnish a rate or allow a prescribed growth schedule.

No uniform bound on \(\alpha_{F_a}\) is asserted. In particular, LOS41 does not by itself imply tightness of the composite coordinates. It does show that the subfamily with \(\alpha_{F_a}=0\) disappears for this sufficiently slow choice of window and this fixed finite or countable test list. It does not prove a uniform approximation of the complete conditional predictor by that subfamily or by these windows.

## 10. Relation to the original plane question and remaining obstruction

The local current toggle is an exact bridge to actual original spin observables. It uses neither the coloring of FK clusters nor a replacement of the original law by a trial network. The coefficient \(\alpha_F\) is fixed by the original critical state and the fixed local observable; it does not alter \(c\), \(\Delta\), or the pure-power normalization.

The earlier [PSB](plane-source-bayes-score.md), PSB18--20, identifies finite-window likelihoods by a fixed-source martingale. It does not supply a uniform window size for growing sources. LOS41 gives a different, limited observation-class statement. It leaves open the approximation of the full microscopic plane conditional mean, including its nonlinear modes. The optimal Bayes likelihood/score is even and can be global; it is not a fixed local odd observable.

For the long-distance plane-square response, the existing [FCS](folded-cluster-source-law.md), FCS29--30, retains
\[
 \widehat\Pi_{w,\ell}
   (i\nleftrightarrow j\text{ in }\eta^{t,1})
       =\frac{B_{T_\ell^2}}{2z_wz_\ell},
 \qquad z_w=\mu Q_w^2,\quad z_\ell=\mu T_\ell^2.
 \tag{LOS42}
\]
The actual second marginal is induced by the physical q-source tilt. Conditioning a complete q component yields the exterior with both its hole and the genuine ferromagnetic reflection rungs. Panis LOS6 is not a theorem for those random-domain/rung kernels. The macro plane-pair disconnection event is also not a fixed local current observable. Constants such as \(t^{-|K|}\) above cannot be treated as uniform when a path or observation grows on the macroscopic scale.

Neither Theorem A nor the conditional plane conclusions lower-bound a typical complete cluster's deletion effect minus its compensation. No order-one response floor, q/r geometry independence, or positive disconnect fraction follows. Even observables of a fixed local block are not covered by the odd channel theorem. A positive FCS amplitude would still require a new estimate in the actual marked and compensated law.

The original [problem](../input/problem.md) remains open: the requested existence of \(c,\Delta\), full-real-mesh non-Gaussian \(\mathcal S'(\mathbb R^3)\) limit with all Schwartz mixed moments, scalar OS/clustering, smooth separated kernels and all finite-image Möbius/SCT covariance has not been established or refuted here.

## 11. Sources, actual reading and formation boundary

**Primary current input.** Romain Panis, *The incipient infinite cluster of the FK-Ising model in dimensions \(d\ge3\) and the susceptibility of the high-dimensional Ising model*, [arXiv:2406.15243v2](https://arxiv.org/pdf/2406.15243v2), arXiv version date 2025-11-27; the displayed manuscript is dated 2025-12-01. The official PDF has 37 pages and the web extraction used in formation has 3740 lines. The adopted objects are Section 2's original currents, Theorem 2.5, and the critical IIC of Theorem 3.1. No \(d>4\) nonintersection theorem is adopted.

Actual reading by audit_020 in this investigation covered the model/introduction at extracted lines 0--397, current definitions and theorem statements at 515--741, Theorem 3.1 and its critical Cauchy construction in 744--833, and **all of Section 5, lines 2492--3345**, including the unnumbered proof steps. The needed backbone definition/chain-rule statement at 1695--1750 and the residual sourceless-current argument around 1968--2107 were also read. The actual source-reading claim is limited to the official PDF text and formulas in the stated extraction ranges. Historical screenshot references name PDF page indices 8, 26 and 27, but no original pixel-output record is available for verification; actual visual inspection is not claimed, and the old result is not asserted to have been only a placeholder. These are the source's extraction coordinates, not local-file line numbers. Opening overlapping search windows also displayed neighboring material; no full reading or adoption of Section 4's high-dimensional localization proof is claimed.

**Finite-box interpretation in Panis (5.23).** The displayed PDF uses a maximum inverse pair-connection probability over \(\Lambda_m\), although \(u_i\) may lie in \(\operatorname{Ann}(m,M)\). The argument is used here with the finite-box enlargement to \(\Lambda_M\): for \(x_i,u_i\in\Lambda_M\), \(\beta_c/2\le\beta\le\beta_c\), and \(H_i\) the event that a current cluster crosses \(\operatorname{Ann}(M,N)\) as in Panis (5.11),
\[
 \mathbb P_\beta^{x_i u_i}(H_i)
 \le
 \left[\min_{v,w\in\Lambda_M}
            \phi_{\beta_c/2}(v\leftrightarrow w)\right]^{-1}
        \phi_{\beta_c}(\partial\Lambda_M\leftrightarrow\partial\Lambda_N).
\]
Proposition 2.6 gives the first comparison with FK conditioned on \(x_i\leftrightarrow u_i\); drop that condition in the numerator and use monotonicity in \(\beta\). The minimum is strictly positive on this finite set. At this point \(M\) is fixed, and absence of an infinite critical FK cluster makes the final probability tend to zero as \(N\to\infty\). Thus the qualitative scale choice is preserved. This is an explicitly stated finite-box interpretation of that proof step, not a claim that the printed \(\Lambda_m\) constant is uniform in \(M\), in the mesh, or in the source. No quantitative rate is extracted from it.

**Targeted original ancestor.** M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi^4_4\) models*, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), 2021-06-17. The official PDF extraction has 4657 lines/58 pages. Audit_020 actually read Definition 5.11 and Theorem 5.12 with its full proof, lines 2252--2316, and Proposition 6.6's complete concentration proof, lines 2652--2882. The three-dimensional nonquantitative discussion at 2528--2543 was read. The regular-scale concentration and this discussion support the dimension scope of Panis Section 5. The full ADC paper, the original historical MMS proof, and complete ADCS15/ABF87/ADCTW19 proofs were not newly read. Their statements used by Panis are not represented as new independent audits.

**Own covariance/moment predecessor.** [BS](boundary-screening.md), 28,267 bytes/359 LF, git blob \(3add37a3caf73287c6cd0a1f293e3382412204d6\), SHA256 \(2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2\), was actually read in full in the present formation by the ranges 1--16, 17--107, 108--171, 172--278 and 279--359. The adopted portions are H2, BS7--22, the pairing recovery BS29--30, and the conditional transfer theorem BS4. Reading BS's source ledger is not a new reading of each primary or peer source cited there.

**Scope-only predecessors.** PSB, 35,648 bytes/486 LF, blob \(84eea3e0c63918bf4d0e652444211a74d2337c6c\), SHA256 \(2e56c63a7f62103a8aaf1642e2a375ec0eacac7a70afb15c7a798f17a7205d68\), and FCS, 37,217 bytes/422 LF, blob \(b27882ccca618b9bbcddd89154c21323a71d9fd4\), SHA256 \(1f9809d26e2a380bf40b3a95272726d56a9a2747ee71f256e12ca0b8cf33b1be\), retain their earlier actual full reads in this session. The present investigation additionally read PSB177--224 and FCS1--62/293--402. They delimit the unproved plane and compensation questions; they are not mathematical premises for LOS3--41. No new whole-source or whole-review reading is inferred from those narrower current ranges.

**Contribution and review boundary.** Root identified the useful finite parity toggle, the two-end channel application, the XOR moment extension and the weighted Sobolev route. Audit_020 independently worked through their exact identities, source-count uniform integrability, all-contact constants, limit orders and measurability, supplied the singleton simplification and developed the complete proofs written here. Both are mathematical contributors to this object. Audit_020's prior roles include authorship of MSC/MSIL and full reviews of FPO/MIO/AMJ/PSB/IDF/IDU; none becomes a noncontributor review of LOS032. Root separately reported actual text-only completion of Panis Section 5, lines 2492--3345, followed by the observed clock 22:07:50 UTC; root's screenshot attempt did not return pixels, and no screenshot reading by root is claimed. That report is distinct from audit_020's own actual official-PDF text reading above. The v1 assertion of actual screenshot inspection is withdrawn for lack of verifiable original pixel-output evidence; the retained references and page numbers do not establish visual reading. A fresh noncontributor must read the eventual complete frozen main/handoff and required sources before giving the new review.

Repository AGENTS.md and the own input/problem.md were actually fully read; AGENTS2.md was not opened. Formation involved text and hand proofs only, with no simulation, enumeration, numerical estimate, mathematical program or checker. No other unit or frozen predecessor was changed. The handoff records the actual formation/readback state separately; publication and reviewer acceptance are not pre-recorded here.
