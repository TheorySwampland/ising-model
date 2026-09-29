# Local odd observable and the spin field

Written 2026-09-29. For the exact nearest-neighbor critical free Ising state on \(\mathbb Z^3\), every fixed local odd spin observable has an asymptotic projection onto the spin. The coefficient is a bounded local expectation under the random-current IIC. Two distant local odd observables factor through these coefficients. This gives an unconditional identification of their variance-normalized bulk scaling fields, and a corresponding plane statement under the target covariance bound. These conclusions do not establish non-Gaussianity or the uniform boundary approximation required in [the Markov route](markov-non-gaussian-route.md). No novelty claim is made.

## Statement

Write \(G(x)=\mathbb E[\sigma_0\sigma_x]\), and let \(O\) and \(P\) be real functions of finitely many spins that are odd under global spin flip. For their translates use

\[
O_x(\sigma)=O((\sigma_{x+u})_u).
\]

There are finite real coefficients \(\lambda_O,\lambda_P\) such that

\[
\lim_{|x|\to\infty}\frac{\mathbb E[O_0\sigma_x]}{G(x)}
=\lambda_O,
\qquad
\lim_{|x|\to\infty}\frac{\mathbb E[O_0P_x]}{G(x)}
=\lambda_O\lambda_P.
\tag{1}
\]

The limits hold independently of direction, equivalently uniformly outside sufficiently large lattice balls. The map \(O\mapsto\lambda_O\) is linear, \(\lambda_{\sigma_u}=1\) for every fixed site \(u\), and \(\lambda_{\sigma_A}>0\) for every finite odd set \(A\). In particular, putting

\[
D_x=O_x-\lambda_O\sigma_x
\]

gives

\[
\mathbb E[D_0D_x]=o(G(x)),
\qquad
|\mathbb E[D_0D_x]|\leq C_O G(x)
\quad\text{for every }x.
\tag{2}
\]

These are unconditional statements about the specified critical lattice model. No critical exponent, Riesz asymptotic, or continuum limit is assumed.

## Primary input

[Panis, arXiv:2406.15243v2, Theorem 2.5](https://arxiv.org/html/2406.15243v2#S2.SS1) proves random-current mixing in every dimension \(d\geq3\). At \(\beta_c\), its single-current instance says that for every fixed inner radius \(n\) and every \(\varepsilon>0\), there is \(N\) such that

\[
\left|\mathbf P^{0x}[E\cap F]
-\mathbf P^{0x}[E]\mathbf P^{0x}[F]\right|
\leq\varepsilon
\tag{3}
\]

for every \(x\notin\Lambda_N\), every event \(E\) depending on edges inside \(\Lambda_n\), and every event \(F\) depending on edges with both endpoints outside \(\Lambda_N\). Its additional source-independence estimates imply [Theorem 3.1](https://arxiv.org/html/2406.15243v2#S3.SS1):

\[
\mathbf P^{0x}[E]\longrightarrow\mathbf P^{0\infty}[E]
\quad\text{as }|x|\to\infty
\tag{4}
\]

for every local event, independently of the manner of escape. Both results apply to current counts, so in particular to functions of finitely many current parities. The proof in Section 5 supplies the three-dimensional extension using critical continuity.

The original [Aizenman–Duminil-Copin, Theorem 6.4](https://arxiv.org/abs/1912.07973v4) has a quantitative conclusion for \(d\geq4\); its discussion proposes the nonquantitative three-dimensional extension. The proof used here is Panis's stated \(d\geq3\) theorem. Neither its high-dimensional susceptibility theorem nor its nonlocal IIC connectivity assertion is needed.

The exact Panis source is [archived locally](../input/arxiv/2406.15243v2/source/SusceptibilityV1.tex), with [version and hash metadata](../input/arxiv/2406.15243v2/metadata.json). In that TeX source, Theorems 2.5 and 3.1 begin at lines 354 and 387, respectively.

## Bounded parity insertion

Work first in a finite free graph containing all the fixed edges below. Put \(t=\tanh\beta_c\), and write \(\eta_e=n_e\bmod2\) for the parity of a current. Summing the current weight \(\beta_c^{n_e}/n_e!\) over counts with specified parity gives \(\cosh\beta_c\) for parity zero and \(\sinh\beta_c\) for parity one. Thus its parity law with source set \(S\) has weights proportional to

\[
\mathbf1_{\partial\eta=S}\prod_e t^{\eta_e}.
\]

Here source sets and edge sets are combined by symmetric difference, denoted \(\triangle\). Given a finite edge set \(F\), the bijection \(\eta\mapsto\eta\triangle F\) changes the source set by \(\partial F\), and its weight ratio is

\[
\Psi_F(\eta)=\prod_{e\in F}t^{1-2\eta_e},
\qquad
t^{|F|}\leq\Psi_F\leq t^{-|F|}.
\tag{5}
\]

The resulting exact identity is

\[
\frac{\langle\sigma_{S\triangle\partial F}\rangle}
{\langle\sigma_S\rangle}
=\mathbf E^S[\Psi_F].
\tag{6}
\]

The denominator is positive at \(\beta_c>0\) on the connected graphs used here; an empty source set has correlation one. Taking increasing free boxes proves (6) in infinite volume. The left side converges by finite-spin correlation convergence. The right side converges because \(\Psi_F\) is a bounded cylinder function. There is no unbounded Radon–Nikodym factor requiring a uniform-integrability estimate.

For any finite odd set \(A\), choose a finite edge set \(F_A\) with

\[
\partial F_A=A\triangle\{0\}.
\]

Such a set exists by pairing the even number of vertices on the right and taking the symmetric difference of finite nearest-neighbor paths. Applying (6) with \(S=\{0,x\}\), \(x\ne0\), gives

\[
\frac{\mathbb E[\sigma_A\sigma_x]}{G(x)}
=\mathbf E^{0x}[\Psi_{F_A}].
\tag{7}
\]

Consequently (4) proves

\[
\lambda_A=\mathbf E^{0\infty}[\Psi_{F_A}],
\qquad
t^{|F_A|}\leq\lambda_A\leq t^{-|F_A|}.
\tag{8}
\]

The coefficient is independent of the chosen edge set, since (7) identifies it with a spin-correlation limit.

## Two distant insertions

Fix odd sets \(A,B\). For sufficiently large \(|x|\), the edge sets \(F_A\) and \(x+F_B\) are disjoint. Their joint parity insertion gives

\[
\frac{\mathbb E[\sigma_A\sigma_{x+B}]}{G(x)}
=\mathbf E^{0x}[\Psi_{F_A}\Psi_{x+F_B}].
\tag{9}
\]

Choose an inner box containing \(F_A\). For the outer box supplied by (3), the translated edge set \(x+F_B\) eventually lies entirely outside it. Since the insertion functions have finite ranges, (3) applied to their level events gives

\[
\mathbf E^{0x}[\Psi_{F_A}\Psi_{x+F_B}]
-\mathbf E^{0x}[\Psi_{F_A}]
 \mathbf E^{0x}[\Psi_{x+F_B}]
\longrightarrow0.
\tag{10}
\]

The first marginal tends to \(\lambda_A\). Translating the second by \(-x\) changes the current sources to \(\{-x,0\}\), so (4) makes it tend to \(\lambda_B\). All estimates are uniform for \(|x|\) sufficiently large. This proves (1) for monomials.

Every local odd spin function has a finite Walsh expansion \(O=\sum_{A\text{ odd}}c_A\sigma_A\). Linearity proves (1) for these functions, with \(\lambda_O=\sum_Ac_A\lambda_A\).

For completeness, the normalization of shifted spins requires no power law. Equation (7) shows that \(r_u(x):=G(x-u)/G(x)\) has a positive direction-independent limit \(\lambda_{\sigma_u}\). Reflection symmetry gives

\[
r_u(-x)\,r_u(x+u)
=\frac{G(x+u)}{G(x)}\frac{G(x)}{G(x+u)}=1.
\]

Both factors tend to the same coefficient, hence \(\lambda_{\sigma_u}=1\). It follows also that \(\lambda_{O_u}=\lambda_O\) for every fixed translation \(u\).

## Domination including overlapping supports

The bounded insertion also controls arbitrary even products. For \(2m\) translates of odd monomials, define

\[
S=\mathop{\triangle}_{i=1}^{2m}\{x_i\},
\qquad
F=\mathop{\triangle}_{i=1}^{2m}(x_i+F_{A_i}).
\]

Then \(S\triangle\partial F=\triangle_i(x_i+A_i)\), and \(|F|\leq\sum_i|F_{A_i}|\). Equation (6) therefore yields

\[
0\leq
\mathbb E\prod_{i=1}^{2m}\sigma_{x_i+A_i}
\leq
\prod_{i=1}^{2m}t^{-|F_{A_i}|}
\mathbb E\prod_{i=1}^{2m}\sigma_{x_i}.
\tag{11}
\]

Repeated sites and overlapping supports are already included through symmetric difference. For \(O=\sum_Ac_A\sigma_A\), set

\[
K_O=\sum_A|c_A|t^{-|F_A|}.
\]

Expansion gives

\[
\left|\mathbb E\prod_{i=1}^{2m}O_{x_i}\right|
\leq K_O^{2m}\mathbb E\prod_{i=1}^{2m}\sigma_{x_i}.
\tag{12}
\]

The same argument applies to different fixed odd functions at different insertions, with the product of their constants. Applying it to \(D=O-\lambda_O\sigma_0\) proves the uniform bound in (2); its little-oh assertion follows from (1).

Combining (12) with the spin pairing inequality gives, for any absolutely summable real weights \(w_x\),

\[
\mathbb E\left|\sum_xw_xO_x\right|^{2m}
\leq
K_O^{2m}(2m-1)!!
\left(\sum_{x,y}|w_xw_y|G(x-y)\right)^m.
\tag{13}
\]

Thus the spin second-moment envelope supplies all finite moments and an exponential-moment envelope for fixed odd local observables as well.

## Unconditional bulk field identification

Use the variance normalization of [the compactness route](compactness-route.md):

\[
V_a=\mathbb E\left[\sum_x\psi(ax)\sigma_x\right]^2,
\qquad b_a=V_a^{-1/2},
\qquad X_a(f)=b_a\sum_xf(ax)\sigma_x.
\]

Here \(\psi\geq0\) is fixed, smooth, compactly supported, and at least one on a unit cube. The established envelope gives \(\sup_a\mathbb E X_a(|f|)^2<\infty\) for every Schwartz test \(f\). Moreover [the susceptibility bound](susceptibility-bound.md) gives \(b_a\leq Ca^{13/6}\), hence \(b_a^2a^{-3}\to0\).

For \(Y_a^O(f)=b_a\sum_xf(ax)O_x\), we claim

\[
Y_a^O(f)-\lambda_OX_a(f)\longrightarrow0
\quad\text{in }L^r
\quad\text{for every finite }r\geq1.
\tag{14}
\]

To prove \(L^2\) convergence, use (2) and fix \(\varepsilon>0\). Choose a fixed \(R\) such that \(|\mathbb E[D_0D_z]|\leq\varepsilon G(z)\) for \(|z|>R\). The corresponding contribution to the variance is at most \(\varepsilon\mathbb E X_a(|f|)^2\). The finitely many offsets \(|z|\leq R\) contribute at most

\[
C_{O,R,f} b_a^2a^{-3}\longrightarrow0,
\]

because \(\sum_x|f(ax)f(a(x+z))|\leq C_fa^{-3}\), uniformly in \(z\). Letting \(\varepsilon\downarrow0\) proves the claim in \(L^2\). Equation (13) gives uniform moments of every order; interpolation then gives (14).

In particular, along every bulk scaling subsequence of \(X_a\), all finite collections of smeared fixed local odd observables converge jointly with all moments to \(\lambda_O X\). This does not identify the law of \(X\) or replace variance normalization by the problem's requested pure power.

## Conditional plane field identification

Let \(B=\{x_1=0\}\), and assume

\[
G(x)\leq C(1+|x|)^{-p},
\qquad 0<p<2.
\tag{15}
\]

The target covariance hypothesis has \(p=2\Delta\in(1,3/2]\), so it is covered. For a smooth compactly supported plane test \(h\), define

\[
T_a^O(h)=c\,a^{2-p/2}\sum_{z\in\mathbb Z^2}h(az)O_{(0,z)},
\qquad
T_a(h)=c\,a^{2-p/2}\sum_z h(az)\sigma_{(0,z)}.
\]

Then

\[
T_a^O(h)-\lambda_OT_a(h)\longrightarrow0
\quad\text{in every finite }L^r.
\tag{16}
\]

Indeed, the plane spin variance is uniformly bounded by (15), since \(\sum_{|z|\leq N}(1+|z|)^{-p}=O(N^{2-p})\). The same fixed-offset split used above has a near contribution \(O_R(a^{2-p})\), which vanishes, and a far contribution bounded by \(C\varepsilon\). Equation (13) again supplies higher-moment bounds. When \(O\) depends only on spins in \(B\), these are boundary-measurable observables.

This identifies each fixed microscopic odd composite with its renormalized linear spin component. Subtracting pair contractions from a microscopic cubic does not generally remove that component; the required coefficient is \(\lambda_O\), determined by (8), rather than a Gaussian Wick prescription. Equation (16) does remove the correctly projected fixed composite at the spin-field normalization.

The quantifier “fixed” remains essential. Nothing here controls supports, polynomial degrees, or coefficients that grow as \(a\downarrow0\). Consequently (14)–(16) do not justify approximating the full microscopic boundary regression by finitely many macroscopic tests. They leave the uniform approximation defect in the Markov route unresolved.

## Cubic and single-site consequence

For the microscopic cubic in [the boundary-regression note, equation (9)](boundary-regression-bound.md#boundary-cubic-remains-visible), put \(q=G(e_2-e_3)\) and

\[
W_0=\sigma_0\sigma_{e_2}\sigma_{e_3}
-G(e_2)\sigma_{e_3}-G(e_3)\sigma_{e_2}-q\sigma_0.
\]

Then

\[
\lambda_W=\lambda_{\{0,e_2,e_3\}}-G(e_2)-G(e_3)-q,
\qquad
-2q\leq\lambda_W\leq-2t^2q<0.
\tag{17}
\]

The bounds follow by dividing that note's exact collapsed-cumulant estimate by \(G(x)\) and taking the limit along sites off the plane. Equations (14) and (16) therefore prove the actual field identifications \(Y_a^W-\lambda_WX_a\to0\) and \(T_a^W-\lambda_WT_a\to0\) in \(L^2\), and in every finite \(L^r\) under their respective normalization hypotheses. The earlier possibility of a retained linear-spin component is thus identified precisely for this fixed composite.

There is also an exact constraint on the six-neighbor conditional mean

\[
M_0=\tanh\!\left(\beta_c\sum_{u\sim0}\sigma_u\right).
\]

The DLR equation gives \(\mathbb E[M_0\sigma_x]=G(x)\) for \(x\ne0\), hence \(\lambda_M=1\). Using the exact Walsh coefficients \(a_1,a_3,a_5\) displayed in [the same note, equation (15)](boundary-regression-bound.md#single-site-locality-retains-the-same-issue) yields

\[
6a_1
+a_3\sum_{\substack{A\subset N(0)\\|A|=3}}\lambda_A
+a_5\sum_{\substack{A\subset N(0)\\|A|=5}}\lambda_A
=1.
\tag{18}
\]

Thus all fixed odd terms in that local equation have a consistent spin-field projection. This is not a limiting Laplace equation: the residual estimate is only \(o(G(x))\), without the second-order rate that would survive an additional lattice factor \(a^{-2}\). No canonical exponent or differential field equation follows.

## Verification

The parity insertion and the variance-normalized bulk conclusion were independently derived by two investigators. A separate reviewer checked the complete proof of (6)–(16) against the archived Panis v2 text, including overlapping supports, shifted-spin normalization, all-direction uniformity, and the bulk and plane \(L^r\) passages. The finite-alphabet insertion avoids uniform-integrability and nonlocal-connectivity issues. The cubic bounds and DLR constraint follow from the previously reviewed exact identities as shown above.
