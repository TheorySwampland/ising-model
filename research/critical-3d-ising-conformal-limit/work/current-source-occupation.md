# Occupation and background law of a source current component

Written 2026-10-02. A positive source-current mixture admits an all-order bound on the occupation of its entire marked component. Odd moments follow from forcing that component to one overlap color and applying the Ising pairing inequality. The resulting exponential estimate is uniform over all nonnegative source weights. On the actual hypothetical quadratic selector, it gives a uniform small exponential moment for the normalized component's Green potential in a fixed bounded region.

The source observation also admits an exact comparison with the original overlap experiment: both use the same observation kernel conditional on a marked component, but their laws of that component differ by an explicit positive likelihood ratio. The occupation estimate controls rare components in this comparison. It does not yet bound the retained likelihood or the full microscopic even-target information.

## Finite source law

Let \(H=(V,E)\) be a finite free ferromagnetic Ising graph at zero field, with finite couplings \(K_e\ge0\). Let \(\sigma,\sigma'\) be independent replicas, and put

\[
\begin{gathered}
G_H(x,y)=\langle\sigma_x\sigma_y\rangle_H,\qquad
M=\sum_xw_x\sigma_x,\qquad M'=\sum_xw_x\sigma'_x,\\
F_z=\sum_xw_xG_H(x,z),\qquad
v=\mathbb EM^2=\sum_xw_xF_x>0,\qquad
\rho_z=\sigma_z\sigma'_z,
\end{gathered}
\tag{1}
\]

where \(w\ge0\) is nonzero. For a current \(n\), the weight is \(\prod_eK_e^{n_e}/n_e!\), and its sources are the vertices incident to an odd total count. Write \(\mathbf P_H^{xy,\varnothing}\) for two independent currents with sources \(\{x\}\mathbin\triangle\{y\}\) and \(\varnothing\).

Use the [positive source experiment](overlap-pin-current.md#the-two-source-experiments): choose ordered endpoints and then currents according to

\[
\mathbb Q(x,y)=\frac{w_xw_yG_H(x,y)}v,
\qquad (n_1,n_2)\mid(x,y)\sim\mathbf P_H^{xy,\varnothing}.
\tag{2}
\]

Let \(C\) be the component of \(x\) in the union of their supports. It contains \(y\), including when the two endpoints coincide. Zero-weight endpoint pairs are omitted. Under \(\mathbb Q^+\), force the color of \(C\) to be \(+1\), and give every other component an independent fair sign. The law \(\mathbb Q^-\) forces \(-1\), and \(\mathbb Q^0\) colors every component fairly. The component marginal is \(\mathbb Q\) in all three cases.

For \(h\ge0\), define

\[
H_C(h)=\sum_{z\in C}h_z,
\qquad S_h=\sum_zh_z\rho_z,
\qquad A_h=\sum_zh_zF_z^2,
\qquad B_h=\sum_{z,u}h_zh_uG_H(z,u)^2.
\tag{3}
\]

In expressions involving \(\mathbb Q^+\), \(S_h\) uses the source-experiment colors; in ordinary spin expectations, it uses the original replica overlap. In particular, \(B_h=\mathbb E S_h^2\) in the original experiment.

## Odd moment and exponential bound

For every odd positive integer \(n=2m+1\),

\[
\boxed{\quad
\mathbb E_{\mathbb Q}H_C(h)^n
\le\frac{(n!!)^2}{v}\,A_hB_h^m.
\quad}
\tag{4}
\]

Here \(n!!=n(n-2)\cdots1\). To prove (4), condition first on the source geometry. Under \(\mathbb Q^+\), write \(S_h=H_C(h)+R\), where \(R\) is the sum of the contributions from the remaining fairly colored components. Conditional on the geometry, \(R\) is symmetric. Expanding an odd power leaves only its even moments, all nonnegative, so

\[
\mathbb E_{\mathbb Q}H_C(h)^n\le\mathbb Q^+[S_h^n]
=\frac1v\mathbb E[MM'S_h^n]
=\frac1v\sum_{z_1,\ldots,z_n}
\left(\prod_{j=1}^nh_{z_j}\right)
\left[\mathbb E\left(M\prod_{j=1}^n\sigma_{z_j}\right)\right]^2.
\tag{5}
\]

The middle equality follows from the positive source identity
\(\mathbb E[((M+M')^2/4)F(\rho)]=(v/2)\mathbb Q^+[F]\).
When \(F=S_h^n\) is odd under global overlap inversion, the two square terms vanish, leaving only the mixed term \(MM'/2\). This checks the factor in (5).

The Ising pairing inequality applied to the \(n+1\) spin factors bounds the last spin expectation by a sum of \(n!!\) nonnegative terms. Each term pairs \(M\) with one marked vertex, giving its factor \(F_z\), and pairs the other marked vertices into factors \(G_H\). Squaring the sum and using Cauchy–Schwarz gives at most \(n!!\) times the sum of the squared terms. After summing against \(h^{\otimes n}\), each squared pairing term is \(A_hB_h^m\). There are \(n!!\) terms, which proves (4). Repeated marked vertices and repeated source labels are included in the original pairing inequality and in this calculation.

For \(s\ge0\) with \(s^2B_h<1\), summing the odd powers gives

\[
\boxed{\quad
\mathbb E_{\mathbb Q}\sinh(sH_C(h))
\le\frac{A_h}{v}\,s(1-s^2B_h)^{-3/2}.
\quad}
\tag{6}
\]

Indeed, for \(n=2m+1\),
\((n!!)^2/n!=(2m+1)\binom{2m}{m}/4^m\), whose generating function is \((1-z)^{-3/2}\). All terms are nonnegative, so Tonelli justifies the summation. Since \(H_C(h)\ge0\), the elementary inequality \(e^x\le1+2\sinh x\) for \(x\ge0\) also bounds its exponential moment.

The bound has a consequence uniform over the source weights. At \(n=1\), (5) is an equality for the occupation mean. Cauchy–Schwarz in the original independent-replica law gives

\[
\mathbb E_{\mathbb Q}H_C(h)=\frac{A_h}{v}
=\frac{\mathbb E[MM'S_h]}v
\le\sqrt{B_h},
\qquad \mathbb E(MM')^2=v^2.
\tag{7}
\]

Combining (4), (6), and (7) proves

\[
\boxed{
\begin{aligned}
\mathbb E_{\mathbb Q}H_C(h)^n
&\le(n!!)^2B_h^{n/2},\qquad n\text{ odd},\\
\mathbb E_{\mathbb Q}e^{sH_C(h)}
&\le1+2s\sqrt{B_h}(1-s^2B_h)^{-3/2},
\qquad 0\le s\sqrt{B_h}<1.
\end{aligned}
}
\tag{8}
\]

If \(B_h=0\), then \(h=0\), because \(G_H(z,z)=1\), and both conclusions are immediate. Taking a fixed positive value of \(s\sqrt{B_h}\) in (8) yields

\[
\|H_C(h)\|_{L^p(\mathbb Q)}\le Cp\sqrt{B_h},
\qquad 1\le p<\infty,
\tag{9}
\]

with a numerical constant \(C\).

There is also an independent direct estimate. Applying Cauchy–Schwarz to (5), and then pairing to the \(2n\)-th overlap moment, gives, for odd \(n\),

\[
\mathbb E_{\mathbb Q}H_C(h)^n
\le\sqrt{\mathbb E S_h^{2n}}
\le(2n-1)!!\,B_h^{n/2}.
\tag{10}
\]

The sharper uniform bound in (8) follows from retaining the exact first-moment factor in (4). All these statements concern the nonnegative weighted-smear endpoint mixture (2). They are not asserted uniformly for an arbitrary fixed pair of distinct source endpoints.

## Selected-scale Green potential

Now use the prescribed critical nearest-neighbor correlation \(G(z)\) on \(\mathbb Z^3\), and retain the actual hypothetical quadratic selector from the [Euclidean tangent theorem](euclidean-tangent-field.md#the-quadratic-upper-growth-branch). Fix \(a\in(3/2,2)\). The selected bounds, restated in the [replica product note](replica-overlap-channel.md#setting), are

\[
\begin{gathered}
\chi_N=\sum_{|z|_\infty\le N}G(z),\qquad
\chi_r\le C_a\chi_N(r/N)^a\quad(1\le r\le N),\\
\chi_N\ge c_aN^a,\qquad
\chi_{RN}\le C_R\chi_N\quad\text{for every fixed }R.
\end{gathered}
\tag{11}
\]

Integer rounding only changes constants. These bounds hold at all sufficiently large selected scales, and are not imposed on every Coulomb-convergent sequence.

Fix a bounded Borel observation set \(D\subset\mathbb R^3\). Let \(H\) be any finite free subgraph of the critical nearest-neighbor lattice, and let \(w\ge0\) be any nonzero weights on its vertex set. Both \(H\) and \(w\) may vary with \(N\). Sample the full component \(C\) by (2), and define

\[
\begin{gathered}
D_N=\{z\in\mathbb Z^3:z/N\in D\},\qquad
\mu_{H,N}=\frac1{\chi_N}\sum_{z\in C\cap D_N}\delta_{z/N},
\qquad M_{H,N}=\mu_{H,N}(D),\\
\mathcal C_N(x/N,z/N)=\frac{N^3}{\chi_N}G(x-z),\qquad
R_{H,N}=\sup_{x\in D_N}\frac{N^3}{\chi_N^2}
\sum_{z\in C\cap D_N}G(x-z).
\end{gathered}
\tag{12}
\]

Set \(R_{H,N}=0\) if \(D_N\) is empty. The kernel is the normalized infinite-volume critical covariance, regardless of the finite graph used to sample \(C\).

MMS and (11) give, for points in any fixed macroscopic bounded set,

\[
\mathcal C_N(x/N,z/N)
\le C\left(\frac{1+|x-z|_\infty}{N}\right)^{a-3}.
\tag{13}
\]

Below distance \(N\), this is the inner selected covariance envelope. Between \(N\) and a fixed multiple of \(N\), use the last bound in (11). On the diagonal, use \(G(0)=1\) and \(\chi_N\ge c_aN^a\).

For a cube \(B(y,r)=\{u:|u-y|_\infty\le r\}\), let
\(h_z=\chi_N^{-1}\mathbf1_{\{z/N\in B(y,r)\cap D\}}\) on \(V(H)\).
Since \(G_H\le G\), the squared-envelope estimate from the [product-field ultraviolet bound](replica-overlap-channel.md#ultraviolet-estimate) gives

\[
B_h\le\frac{C(Nr)^3}{\chi_N^2}
\sum_{|u|_\infty\le CrN}G(u)^2
\le Cr^{2a},\qquad 1/N\le r\le1.
\tag{14}
\]

The lattice diagonal is included: its contribution to the intermediate bound is at most \(Cr^3N^{3-2a}\le Cr^{2a}\) when \(r\ge1/N\). Constants for cubes meeting the observation region are uniform in their centers. A fixed larger cube is treated with the fixed-radius comparison in (11).

Equations (9) and (14) now imply

\[
\boxed{\quad
\|\mu_{H,N}(B(y,r))\|_p\le Cp\,r^a,
\qquad 1/N\le r\le1,\quad p\ge1.
\quad}
\tag{15}
\]

There is no lower bound on \(v\), restriction on the support of \(w\), or source-dependent constant in this estimate. The same argument in one fixed cube containing \(D\) gives \(\|M_{H,N}\|_p\le Cp\).

Cover a fixed enlargement of \(D\) by at most \(Cr^{-3}\) cubes of radius a fixed multiple of \(r\), chosen so that every radius-\(r\) cube centered in \(D\) is contained in one of them. Let \(A_{H,N}(r)\) be the largest \(\mu_{H,N}\)-mass of those cubes. Taking the maximum through its \(q\)-th moment in (15) gives

\[
\|A_{H,N}(r)\|_q\le Cq\,r^{a-3/q},
\qquad 1/N\le r\le1.
\tag{16}
\]

Dyadic shells in (13), down to radius comparable to \(1/N\), give the pointwise bound

\[
R_{H,N}\le CM_{H,N}
+C\sum_{\substack{r=2^{-k}\\1/N\lesssim r\le1}}
r^{a-3}A_{H,N}(cr).
\tag{17}
\]

Fixed changes to the cover radius and the final scale are absorbed into constants. The last covering cube contains every site at distance \(O(1/N)\) from the center, including the center. Alternatively, the diagonal contribution is deterministically at most \(N^3/\chi_N^2\le CN^{3-2a}\). No continuum diagonal is discarded.

Choose \(q\ge p\) and \(q\ge6/(2a-3)\). The shell exponent in the \(L^q\) estimate is then
\(2a-3-3/q\ge(2a-3)/2>0\).
Minkowski's inequality and (16) give a geometric sum bounded independently of \(q,N,H,w\). Choosing the smallest such integer proves

\[
\boxed{\quad
\sup_{H,w}\|M_{H,N}+R_{H,N}\|_{L^p(\mathbb Q)}
\le C(p+1),\qquad p\ge1,
\quad}
\tag{18}
\]

uniformly over sufficiently large selected \(N\). The constants depend on \(a,D\) and the retained selector bounds, but not on the finite free subgraph or its nonnegative source weights. In particular, for some \(\lambda>0\),

\[
\boxed{\quad
\sup_{N,H,w}\mathbb E_{\mathbb Q}
\exp\bigl(\lambda(M_{H,N}+R_{H,N})\bigr)<\infty.
\quad}
\tag{19}
\]

The range of \(N\) is the one in (18). Expand the exponential and use (18) at positive integers together with \(p!\ge(p/e)^p\). These finite-volume bounds require no convergence assertion about infinite-volume current geometry.

There is a sharper small-cube estimate for the prescribed broad probe. Take
\(w_{N,x}=(N^3\chi_N)^{-1/2}f(x/N)\), where \(f\ge0\) is nonzero and compact smooth. For each selected \(N\), exhaust free boxes containing the probe and observation region. The Coulomb variance limit and fixed-radius susceptibility comparison give, in every sufficiently large outer box at that fixed \(N\),

\[
v_{H,N}\ge c>0,\qquad
\sup_{z\in D_N}F_{H,N}(z)^2\le C\frac{\chi_N}{N^3},
\qquad \frac{A_h}{v_{H,N}}\le Cr^3.
\tag{20}
\]

The last assertion uses the normalized cube weight from (14). Unlike (18)–(19), (20) requires that lower variance bound and the specified broad source. Equations (4) and (14) then give, for odd \(n\),

\[
\mathbb E_{\mathbb Q}\mu_{H,N}(B(y,r))^n
\le C^n(n!!)^2 r^{an+3-a}
\le C_1^n n!\,r^{an+3-a},\qquad 1/N\le r\le1.
\tag{21}
\]

For the last inequality, \((n!!)^2/n!=(2m+1)\binom{2m}{m}/4^m\le2m+1\le2^n\). This recovers the extra volume factor available from the actual source profile. It is not needed for the source-uniform exponential estimate.

## Exact component background

The geometry change in the even source experiment has an exact measurable form. Return to a finite graph \(H\). For a vertex set \(C\), let \(H[C]\) be its induced subgraph, let \(Z_{H[C]}\) be its sourceless current partition function, and define

\[
\mathcal K_C^A
=\sum_{\substack{\partial n_1=A,\ \partial n_2=\varnothing\\
\operatorname{supp}(n_1+n_2)\text{ connects every vertex of }C}}
w_{H[C]}(n_1)w_{H[C]}(n_2).
\tag{22}
\]

The sums use only edges inside \(C\). A singleton with zero currents is connected by convention. Write \(\mathcal K_C^{xy}\) for source set \(\{x\}\mathbin\triangle\{y\}\), and \(Z_H=Z_H^\varnothing\).

Every current count on an edge from the marked component to its complement is zero. Factoring the remaining current weights therefore gives its source law exactly:

\[
\mathbb Q(C)
=\frac{Z_{H\setminus C}^2}{vZ_H^2}
\sum_{x,y\in C}w_xw_y\mathcal K_C^{xy}.
\tag{23}
\]

Conditional on \(C\), the two outside currents are independent sourceless currents on \(H\setminus C\), independent of the internal source geometry. Under fair coloring, the internal geometry is invisible: there is one fair color on all of \(C\), together with the original overlap field of the deleted graph on its complement.

For a baseline comparison, sample two sourceless currents on \(H\), and independently choose a root with probability
\(\alpha_x=w_xF_x/v\). Let \(C\) be its component. Denote this augmented baseline law by \(\mathbb P\). It satisfies

\[
\mathbb P(C)
=\frac{Z_{H\setminus C}^2}{Z_H^2}\,
\mathcal K_C^\varnothing\,\alpha(C),
\qquad \alpha(C)=\frac1v\sum_{x\in C}w_xF_x.
\tag{24}
\]

The added root does not change the unmarked overlap law. The source and baseline component laws have likelihood ratio

\[
\boxed{\quad
\mathcal L_w(C)=
\frac{\sum_{x,y\in C}w_xw_y\mathcal K_C^{xy}}
{\mathcal K_C^\varnothing\sum_{x\in C}w_xF_x},
\qquad \mathbb E_{\mathbb P}\mathcal L_w(C)=1.
\quad}
\tag{25}
\]

The ratio is defined on the support of (24). Every source-positive component lies in that support: it is connected by positive-coupling edges, so an even current along a spanning tree makes \(\mathcal K_C^\varnothing>0\), and it contains a vertex with \(w_x>0\), hence \(w_xF_x\ge w_x^2>0\). Conversely, such a vertex contributes a positive diagonal-source term to the numerator. Thus no source mass is lost in (25).

Fix an observed vertex set \(D_0\subset V(H)\), a noise level \(t>0\), and independent standard Gaussian variables \(Z_z\). Given \(C\), both baseline and even source observations use the same kernel

\[
Y_z=\sqrt t\left[\varepsilon\mathbf1_{\{z\in C\}}
+\rho_z^{H\setminus C}\mathbf1_{\{z\notin C\}}\right]+Z_z,
\qquad z\in D_0,
\tag{26}
\]

where \(\varepsilon\) is fair and independent, and \(\rho^{H\setminus C}\) is the overlap of two independent Ising replicas in the deleted graph. For \(\mathbb Q^\pm\), replace \(\varepsilon\) by \(\pm1\). The mixture over \(C\) differs between (23) and (24); the conditional kernel does not.

Let \(E=(M^2+M'^2)/2\), and let \(P_Y\) be the baseline observation law. The normalized even source density consequently has the two exact representations

\[
\boxed{\quad
r_E(Y)=\mathbb E[E/v\mid Y]
=\mathbb E_{\mathbb P}[\mathcal L_w(C)\mid Y],
\qquad
\frac{\operatorname{Var}\mathbb E[E\mid Y]}{v^2}
=\|r_E-1\|_{L^2(P_Y)}^2.
\quad}
\tag{27}
\]

This comparison preserves the full microscopic observation. It assumes no independent insertion, monotone component coupling, or limiting sufficiency assertion.

## A small potential with a large likelihood

The selected potential cutoff cannot give a uniform pointwise bound on \(\mathcal L_w\), even for the prescribed broad probe in full critical boxes. Fix \(a\in(3/2,2)\) as in (11), any bounded \(D\), and a nonzero nonnegative compact smooth \(f\). Choose a fixed cube on which \(f\ge c_0>0\), and an induced straight lattice segment \(C_N\) inside its dilation, with \(m_N\asymp N\) edges. Let \(H\) be any finite full free critical box containing the probe and \(D_N\), and put \(w_x=\gamma_N f(x/N)\), where \(\gamma_N=(N^3\chi_N)^{-1/2}\). The cube need not meet \(D\).

Write \(\theta=\tanh\beta_c\in(0,1)\). On the tree \(H[C_N]\), a sourceless current is even on every edge. For the connected union of two sourceless currents, each edge therefore contributes \(\cosh^2\beta_c-1=\sinh^2\beta_c\). A source pair \(x,y\) changes the first current to odd along their unique path, whose edge contribution becomes \(\sinh\beta_c\cosh\beta_c\). Consequently, including \(x=y\),

\[
\mathcal K_{C_N}^{\varnothing}
=(\sinh^2\beta_c)^{m_N},\qquad
\frac{\mathcal K_{C_N}^{xy}}
{\mathcal K_{C_N}^{\varnothing}}
=\theta^{-\operatorname{dist}_{C_N}(x,y)}.
\tag{27a}
\]

The fixed-radius susceptibility comparison and \(G_H\le G\) give \(\sup_{z\in C_N}F_z\le C\gamma_N\chi_N\), uniformly in the outer box. Keeping the source term joining the two endpoints in (25), and using the infrared bound \(\chi_N\le CN^2\), yields

\[
\mathcal L_w(C_N)
\ge\frac{c\,\theta^{-m_N}}{(m_N+1)\chi_N}
\longrightarrow\infty.
\tag{27b}
\]

In contrast, (13) and \(a<2\) show, uniformly for \(x\in D_N\),

\[
\sum_{z\in C_N}G(x-z)
\le C\chi_NN^{-a}
\sum_{k\in\mathbb Z}(1+|k|)^{a-3}
\le C\chi_NN^{-a}.
\]

Here the coordinate along the segment bounds the lattice distance from below. Restricting the sum to \(C_N\cap D_N\) can only decrease it. Thus (12) and \(\chi_N\ge cN^a\) give

\[
R_{H,N}(C_N)
\le C\frac{N^{3-a}}{\chi_N}
\le CN^{3-2a}\longrightarrow0.
\tag{27c}
\]

The component \(C_N\) has strictly positive probability under both (23) and (24): take positive connected internal path currents and zero boundary counts, and use a root or source with positive weight in \(C_N\). Therefore, for every fixed \(L>0\), the likelihood \(\mathcal L_w(C)\) is unbounded on the actual event \(R_{H,N}(C)\le L\), uniformly over selected scales and these full boxes. This excludes a bounded-likelihood proof from the potential cutoff alone. It does not bound the probability of the displayed components from below or rule out an averaged estimate for the retained noisy mixture.

## Retained geometry likelihood

The same exact comparison also rules out a uniform \(L^p(\mathbb P)\) bound for the retained geometry likelihood, for every \(p>1\). Here assume \(\operatorname{supp}f\subset D\), keep the prescribed broad weights, and take free outer boxes sufficiently large at each selected \(N\) that \(v=v_{H,N}\ge v_0>0\), as in (20). Write \(\mu=M_{H,N}=|C\cap D_N|/\chi_N\) in this paragraph.

The one-visit identity and Cauchy–Schwarz give

\[
\mathbb E_{\mathbb Q}\mu
=\frac1{v\chi_N}\sum_{z\in D_N}F_z^2
\ge\frac{v}{\chi_N\sum_{z\in D_N}w_z^2}
\ge c>0,
\qquad
\chi_N\sum_{z\in D_N}w_z^2
=N^{-3}\sum_z f(z/N)^2\le C_f.
\tag{27d}
\]

Indeed, the source support assumption gives \(v=\sum_{z\in D_N}w_zF_z\). The second moment bound (18) and Paley–Zygmund yield fixed \(m_0,c_0>0\) with \(\mathbb Q(\mu\ge m_0)\ge2c_0\). The exponential tail (19) then permits a fixed \(L_0<\infty\) such that
\(\mathbb Q(A_N)\ge c_0\), where \(A_N=\{\mu\ge m_0,\ R_{H,N}\le L_0\}\). All these constants are uniform in the stated scales and outer boxes.

Under the marked-root baseline (24), switching gives sourceless double-current connectivity \(\mathbb P^{\varnothing,\varnothing}_H(x\leftrightarrow z)=G_H(x,z)^2\). The root distribution \(\alpha\) is supported in \(D_N\). The selected bubble estimate, including its diagonal, therefore implies

\[
\mathbb E_{\mathbb P}\mu
=\frac1{\chi_N}\sum_x\alpha_x
\sum_{z\in D_N}G_H(x,z)^2
\le\frac1{\chi_N}\sup_{x\in D_N}
\sum_{z\in D_N}G(x-z)^2
\le C\frac{\chi_N}{N^3},
\qquad
\mathbb P(A_N)\le C\frac{\chi_N}{N^3}.
\tag{27e}
\]

Use (25) and apply Hölder to \(\mathbb Q(A_N)=\mathbb E_{\mathbb P}[\mathcal L_w\mathbf1_{A_N}]\). For every real \(p>1\) and every \(L\ge L_0\),

\[
\boxed{\quad
\mathbb E_{\mathbb P}
\left[\mathcal L_w(C)^p\mathbf1_{\{R_{H,N}\le L\}}\right]
\ge\frac{\mathbb Q(A_N)^p}{\mathbb P(A_N)^{p-1}}
\ge c_p\left(\frac{N^3}{\chi_N}\right)^{p-1}
\ge c'_pN^{p-1}.
\quad}
\tag{27f}
\]

The final step uses \(\chi_N\le CN^2\). For \(p=2\), centering the retained geometry density by its mass changes its second moment by at most one, so its squared centered norm still diverges. This time the lower bound uses a component event of uniformly positive source probability, rather than only positive probability.

In contrast, the complete noisy output density in (27) always satisfies

\[
\mathbb E_{P_Y}r_E^2
\le\mathbb E(E/v)^2
=\frac{\mathbb EM^4+v^2}{2v^2}\le2.
\tag{27g}
\]

Thus averaging through the conditional observation kernel is essential even after the potential cutoff. Equation (27f) is a statement about the latent component law; it gives no lower bound on the retained output information and does not contradict (27g).

## Actual source truncation

The component estimate does control the discarded part of this exact mixture. Pairing gives \(\mathbb EM^4\le3v^2\) and \(\mathbb EM^6\le15v^3\). Independence of the two replicas then yields

\[
\mathbb E(E/v)^3
=\frac{2\mathbb EM^6+6v\mathbb EM^4}{8v^3}\le6,
\qquad \mathbb E_{P_Y}r_E^3\le6.
\tag{28}
\]

For a source-component event \(\mathcal B\) with \(\mathbb Q(\mathcal B)=\delta\), the discarded output submeasure has density

\[
b(Y)=\mathbb E_{\mathbb P}
[\mathcal L_w(C)\mathbf1_{\mathcal B}\mid Y],
\qquad 0\le b\le r_E,\qquad \|b\|_1=\delta.
\]

Interpolation gives the uniform estimate

\[
\boxed{\quad
\|b\|_2^2\le\|b\|_1^{1/2}\|b\|_3^{3/2}
\le\sqrt{6\delta}.
\quad}
\tag{29}
\]

In the selected setting, take \(D_0=D_N\cap V(H)\). Equation (19) makes \(\delta\le C e^{-\lambda L}\) for \(\mathcal B=\{R_{H,N}>L\}\). Choose \(L=L(\tau)=c_0+c_1\log(1/\tau)\), with \(c_1\) large enough that \(\delta=O(\tau^{12})\). For \(t_N=\tau N^3/\chi_N^2\), define the retained centered density

\[
a_{N,\tau}(Y)=\mathbb E_{\mathbb P}
[\mathcal L_w(C)\mathbf1_{\{R_{H,N}\le L(\tau)\}}\mid Y]
-(1-\delta).
\]

Then (27)–(29) give

\[
\left|\frac{\sqrt{\operatorname{Var}\mathbb E[E\mid Y]}}v
-\|a_{N,\tau}\|_{L^2(P_Y)}\right|
\le\|b-\delta\|_2=O(\tau^3),
\tag{30}
\]

uniformly over selected scales, finite free subgraphs, and nonnegative source weights. Thus the unresolved even-information estimate reduces to the retained deleted-background mixture. For example, an \(o(\tau)\) bound on normalized prediction variance would require \(\|a_{N,\tau}\|_2=o(\sqrt\tau)\) in the intended uniform limit. No such estimate is established here.

There is a further reason the Green-potential bound alone does not reproduce the continuum Gaussian mixture proof. If one conditions on a first source component and applies (8) to the occupation of a second independent component, the relevant quadratic quantity is the squared-kernel energy

\[
\mathcal E_N(C)
=\frac{N^6}{\chi_N^4}
\sum_{x,y\in C\cap D_N}G(x-y)^2
=\iint\mathcal C_N(x,y)^2\,\mu_{H,N}(dx)\mu_{H,N}(dy).
\tag{31}
\]

For example, the intersection \((N^3/\chi_N^2)|C\cap C'\cap D_N|\) is obtained by using \(h_z=(N^3/\chi_N^2)\mathbf1_{\{z\in C\cap D_N\}}\) in the second source experiment, and its \(B_h\) is bounded by (31). Estimate (19) controls the potential with kernel \(\mathcal C_N\), rather than (31). The known two-visit Green-chain upper bound for a full source component, recorded in [Appendix A.2 of arXiv:1912.07973v4](https://arxiv.org/abs/1912.07973v4), leads in the Coulomb comparison to the borderline product \(|x-y|^{-2}|x-y|^{-1}\). Its diagonal-cutoff integral has logarithmic growth in dimension three. This describes a divergent majorant, not a proved divergence of the actual source energy. Neither that comparison nor (19) supplies a uniform bound on (31) or removes the likelihood \(\mathcal L_w\).

## Scope and review

The full-component theorem uses nonnegative source weights and nonnegative occupation weights. Its source-uniform form does not require a variance lower bound, a broad probe, or a fixed source location. The selected-scale conclusion uses the actual selector with \(a>3/2\); it does not assert a new estimate at all critical scales. The sharp broad-probe refinement has its own outer-box and variance requirements in (20).

The connection-conditioned four-source ensemble \(Q^{\mathcal E}\) in the [earlier occupation and restart note](current-occupation-restart.md) lies outside the two-source mixture treated here. Its thermal exploration problem and the higher Green-tour inequality remain unresolved.

The odd-moment identity, pairing constants, generating function, source-uniform reduction, selected-scale potential, exact component likelihood, and source truncation passed independent derivation checks. Independent complete written reviews then passed equations (1)–(31), including the rescaled-kernel notation, outer-volume quantifiers, and distinction from the connection-conditioned four-source problem. The later likelihood obstruction (27a)–(27c) and retained geometry divergence (27d)–(27g) each passed a separate independent written review, including the broad-source and full-box quantifiers and the distinction from noisy output information. The retained noisy geometry likelihood and microscopic information sufficiency remain unproved, so the selected Coulomb branch is not excluded.
