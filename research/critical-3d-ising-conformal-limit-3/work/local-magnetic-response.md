# A local thermal counterterm at fixed source variance

Written 2026-10-12, beginning at commit \(6b374e4b\). The unit entry was reread in full. The reference state throughout is the prescribed \(\mu=\mu_{\beta_c}^{\mathrm f}\).

There is an actual source-region cooling path that compensates a quadratic magnetic tilt while keeping its original source variance exactly one. For a diffuse fixed compact probe this path exists through every fixed tilt time, including the nominal critical time \(t=1\). Its original fourth deficit \(D_0\) and compensated deficit \(D_t\) satisfy

\[
\boxed{
D_t\le
\frac{12D_0e^{4t}}{12+5D_0(e^{4t}-1)}
\le e^{4t}D_0.
}
\tag{1}
\]

Thus a separately proved deficit floor along this compensated path would transfer multiplicatively to the original law. The automatic floor for the uncompensated critical tilt does not provide such a floor: if \(D_0\to0\), the compensated law Gaussianizes, and its source law is asymptotically singular with respect to the uncompensated critical-tilt law.

The fourth-order coupling sign needed for (1) is proved below by the finite four-state-clock argument. This is the independently supplied fourth-only result from the defect unit, not the qualified general cumulant-monotonicity argument associated with CJN. The latter is not used.

A second exact result uses three adjacent spins in the original critical state. Its variance-preserving local counterterm can increase or decrease the deficit, according to the positive source weights. The likelihood is an explicit quartic function of that same source, so its full entropy cost is completely visible in the source marginal. This provides a local response mechanism but no diffuse-source floor.

## Realizing the compensated path inside the source region

Let \(w\ge0\) have finite support in a finite box \(B\), and suppose \(w_u,w_v>0\) for at least one nearest-neighbor pair \(u,v\). Set

\[
S=\sum_xw_x\sigma_x,\qquad V_0=\mu(S^2),\qquad
X=S/\sqrt{V_0},\qquad
q=\frac{\sum_xw_x^2}{V_0}<1.
\tag{2}
\]

Strict inequality follows from the positive nearest-neighbor contribution to \(V_0\). Let \(F_B\) consist of all original nearest-neighbor edges with at least one endpoint in \(B\), and put

\[
E_B=\beta_c\sum_{e=uv\in F_B}\sigma_u\sigma_v.
\tag{3}
\]

For \(t\ge0\), \(0\le\theta\le1\), define the exact bounded local reweighting

\[
dP_{t,\theta}
=\frac{\exp\{tX^2/2-\theta E_B\}}
{\mu\exp\{tX^2/2-\theta E_B\}}\,d\mu,
\qquad V(t,\theta)=E_{t,\theta}X^2.
\tag{4}
\]

The nearest-neighbor coupling on \(F_B\) is cooled from \(\beta_c\) to \((1-\theta)\beta_c\), with the additional source-pair interaction \(t w_xw_y/V_0\) counted once per unordered pair. The source interaction is supported inside \(B\); no modification is moved away from the observation region. The diagonal part of \(X^2/2\) is a constant. All actual pair couplings are nonnegative.

At \(\theta=0\), positive quadratic tilting increases \(V\), so \(V(t,0)\ge1\), strictly for \(t>0\). At \(\theta=1\), all original edges incident to \(B\) have been removed. The spins in \(B\), before the quadratic tilt, are therefore independent uniform signs and independent of the exterior; their \(X\)-variance is \(q\). This assertion follows from the finite conditional Gibbs kernel, or from factorization in the fixed-source free-box approximation.

For any positive-source ferromagnetic law tilted by \(e^{sX^2/2}\),

\[
\frac{d}{ds}E_sX^2
=\frac12\operatorname{Var}_s(X^2)
=V_s^2+\frac12\kappa_{4,s}(X)\le V_s^2.
\tag{5}
\]

The Lebowitz fourth-cumulant sign was used in the last step. Starting from variance \(q\), it follows that

\[
V(t,1)\le\frac{q}{1-tq}<1
\qquad\text{whenever }0\le t<q^{-1}-1.
\tag{6}
\]

For fixed \(t\), \(V(t,\theta)\) is strictly decreasing in \(\theta\). Indeed,

\[
\partial_\theta V(t,\theta)
=-\operatorname{Cov}_{t,\theta}(X^2,E_B)<0.
\tag{7}
\]

To verify strictness, expand \(X^2\). All off-diagonal coefficients are nonnegative, and GKS makes every pair-product covariance nonnegative. The selected adjacent pair contributes the strictly positive term
\(2\beta_cw_uw_v V_0^{-1}\operatorname{Var}_{t,\theta}(\sigma_u\sigma_v)\).
Finite energy keeps that variance positive.

Equations (6)–(7), continuity, and the implicit-function theorem prove:

\[
\boxed{
\begin{gathered}
0\le t<q^{-1}-1
\quad\Longrightarrow\quad
\text{a unique }C^1\text{ function }\theta(t)\in[0,1)
\text{ with }V(t,\theta(t))=1,\\
\theta(0)=0,\qquad
\theta'(t)=
\frac{\operatorname{Var}_{t,\theta(t)}(X^2)}
{2\operatorname{Cov}_{t,\theta(t)}(X^2,E_B)}>0.
\end{gathered}
}
\tag{8}
\]

All differentiations are justified directly under the original infinite state: at this fixed source and box, \(X\) and \(E_B\) are bounded. Every fixed parameter law in (4) is also the free-box limit of its displayed finite ferromagnetic interaction. No infinite-volume uniformly cooled model is introduced.

For a fixed nonzero nonnegative \(f\in C_c^\infty(\mathbb R^3)\), take \(w_{N,x}=f(x/N)\), for every sufficiently large real \(N\), and choose \(B_N\) inside a fixed macroscopic box containing its support and one lattice shell. A positive plateau gives

\[
V_{0,N}\ge c_fN^3\sum_{|z|_\infty\le c_fN}G(z),
\qquad
\sum_xw_{N,x}^2\le C_fN^3.
\tag{9}
\]

For the first inequality, restrict one source point to a smaller plateau cube and restrict its displacement so that both source weights remain bounded below. There are at least \(c_fN^3\) permitted first points for each such displacement, uniformly for real \(N\). Critical susceptibility diverges, so \(q_N\to0\). One primary justification is [Duminil-Copin–Panis, Theorem 1.8](https://arxiv.org/html/2404.05700v2): the critical bubble sum diverges in dimension three, and \(0\le G\le1\) implies divergence of the susceptibility. Thus (8) exists through every fixed \(T<\infty\) for all sufficiently large real \(N\).

## The fourth-only coupling sign and its source boundary

The adopted finite statement is

\[
0\le -U_{4,J^-}(x_1,x_2,x_3,x_4)
\le -U_{4,J^+}(x_1,x_2,x_3,x_4)
\qquad(0\le J^-\le J^+),
\tag{10}
\]

including repeated sites. It is the consequence of the defect unit's [signed energy product proof](../../critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md), pinned in the inherited adoption to commit \(c70b75741b7c07cd559acbfcfb434bf24c40c240\), blob \(4b31d0e121b4678328a042b8ca4518afc62bb4b0\). Its [fourth-order transfer adoption](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/fourth-order-transfer.md) uses precisely this separate proof.

Here is the needed finite derivation, so (10) does not rest on a broader disputed theorem. On \((\mathbb Z/4\mathbb Z)^V\), regard \(\theta_i\) as multiples of \(\pi/2\) and put \(f_q(\theta)=\cos(q\cdot\theta)\), for arbitrary integer charges. For independent uniform \(\theta,\phi\), any product of factors \(f_{q_j}(\theta)+\epsilon_jf_{q_j}(\phi)\), \(\epsilon_j=\pm1\), has nonnegative expectation.

To prove this, sample \(a,b\in(\mathbb Z/8\mathbb Z)^V\) uniformly subject to equal coordinate parities, and set
\(\theta=\pi(a+b)/4\), \(\phi=\pi(a-b)/4\). There are exactly two preimages per vertex of each pair of four-state angles. Trigonometric sum/difference identities turn the expectation into

\[
\frac{2^m(-1)^r}{32^{|V|}}
\sum_{p\in\{0,1\}^V}
\left(
\sum_{a\equiv p\ (2)}
\prod_{\epsilon_j=1}\cos(\pi q_j\cdot a/4)
\prod_{\epsilon_j=-1}\sin(\pi q_j\cdot a/4)
\right)^2,
\tag{11}
\]

where \(r\) counts the minus signs. If \(r\) is even this is nonnegative. If \(r\) is odd, inversion \(a\mapsto-a\) within each parity class makes its inner sum zero.

For clock Gibbs weights \(\exp\{2\sum_eJ_e\cos(\theta_u-\theta_v)\}\), write the product of the \(J^+\) and \(J^-\) weights using sums and differences of their edge characters. Their coefficients are \(J_e^++J_e^-\ge0\) and \(J_e^+-J_e^-\ge0\). Expanding the exponential and inserting a target character difference proves that its normalized expectation increases from \(J^-\) to \(J^+\). The mixed product of the two partition functions is retained throughout; finite-space absolute convergence justifies the expansion.

Two independent zero-field Ising replicas obey the exact clock representation

\[
e^{i\theta_x}=\frac{\sigma_x+\tau_x}{2}
+i\frac{\tau_x-\sigma_x}{2},
\qquad
2\cos(\theta_x-\theta_y)=\sigma_x\sigma_y+\tau_x\tau_y.
\tag{12}
\]

Expanding the real character of the sum of four labeled angles gives

\[
E_J^{\mathrm{clk}}\cos(\theta_{x_1}+\theta_{x_2}
+\theta_{x_3}+\theta_{x_4})=-\frac12U_{4,J}(x_1,x_2,x_3,x_4).
\tag{13}
\]

Replica independence supplies the three pairings, and the identity holds with repeated labels. Clock monotonicity proves (10). Contracting with four nonnegative source weights proves that \(-\kappa_4(X)\) increases under each positive pair-coupling change.

The general higher-order cumulant coupling-monotonicity assertion remains outside this argument. In particular (11) is a finite clock-character positivity statement, not the auxiliary constrained-sign assertion qualified in the older CJN source audit. Fixed-source free-box limits pass (10) and its finite-coupling derivatives to (4), because all relevant observables and interaction changes are bounded.

## A multiplicative transfer through the compensated path

Write \(P_t=P_{t,\theta(t)}\) and

\[
D_t=-\kappa_{4,t}(X)=3-E_tX^4,
\qquad E_tX^2=1.
\tag{14}
\]

At any current law, differentiation with respect to a pure quadratic source tilt gives the exact heat-flow identity

\[
\left.\frac{d}{ds}\kappa_{4,s}(X)\right|_{s=0}
=\frac12\kappa_6(X)+4V\kappa_4(X).
\tag{15}
\]

For example, for \(L(z)=\log Ee^{zX}\),
\(\partial_sL=\tfrac12\{L''+(L')^2-V\}\), and four derivatives at zero give (15).
The decreasing thermal couplings contribute a nonpositive amount to the derivative of \(-\kappa_4\), by (10) and \(\theta'\ge0\). Consequently

\[
D_t'\le4D_t-\frac12\kappa_{6,t}(X).
\tag{16}
\]

The scalar weighted Lee–Yang product at variance one is

\[
E_te^{zX}=e^{g_tz^2/2}\prod_j(1+p_{j,t}z^2/2),
\qquad g_t\ge0,\quad p_{j,t}>0,\quad
g_t+\sum_jp_{j,t}=1.
\tag{17}
\]

It gives \(D_t=3\sum_jp_{j,t}^2\) and
\(\kappa_{6,t}(X)=30\sum_jp_{j,t}^3\).
Cauchy–Schwarz implies
\((\sum_jp_j^2)^2\le(\sum_jp_j^3)(\sum_jp_j)\le\sum_jp_j^3\), hence

\[
D_t'\le4D_t-\frac53D_t^2.
\tag{18}
\]

Integrating the inequality for \(1/D_t\) proves (1). The product input and scalar heat-flow identity are inherited from the earlier [Lee–Yang tilt note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/lee-yang-spectrum.md); the new application is its combination with the actual local variance-preserving cooling path.

Inverting the sharper bound gives the original-law certificate

\[
\boxed{
D_0\ge
\frac{12D_t}{12e^{4t}-5D_t(e^{4t}-1)}.
}
\tag{19}
\]

The denominator is positive since \(D_t\le2\). No floor for \(D_t\) is supplied here. The result applies to any admissible variance-one path with the same \(tX^2/2\) addition and nondecreasing penalties on ferromagnetic pair couplings, not only the common cooling parameter constructed in (8).

Without fixing variance, the same proof gives, for \(r_t=-\kappa_{4,t}(X)\),
\(r_t'\le4V_tr_t\). Thus

\[
\frac{r_t}{V_t^2}
\le
\frac{r_0}{V_0^2}
\left(\frac{V_0}{V_t}\right)^2
\exp\left(4\int_0^tV_s\,ds\right).
\tag{20}
\]

This keeps the variance-growth cost explicit. The uncompensated critical tilt can evade a bounded amplification factor through its diverging variance.

## How much of the original variance the counterterm removes

Fix \(t>0\), let \(\theta=\theta(t)\), and first apply only its cooling:

\[
dP^-_\theta=\frac{e^{-\theta E_B}}{\mu(e^{-\theta E_B})}\,d\mu,
\qquad b_t=E^-_\theta X^2.
\tag{21}
\]

Starting from this cooled base, tilt by \(e^{sX^2/2}\), \(0\le s\le t\). Its terminal law is \(P_t\). If \(V_s\) and \(d_s=-\kappa_{4,s}(X)/V_s^2\) denote the variance and standardized deficit on this second path, (5) gives the exact reciprocal identity

\[
1=\frac1{b_t}-t+\frac12\int_0^t d_s\,ds.
\tag{22}
\]

In particular \(b_t\ge(1+t)^{-1}\). Its pair couplings increase to those of \(P_t\), so (10) bounds every raw fourth deficit on the second path by \(D_t\). Also \(V_s\ge b_t\). Combining with (1),

\[
0\le\int_0^t d_s\,ds\le t(1+t)^2e^{4t}D_0.
\tag{23}
\]

Equivalently,

\[
\boxed{
\frac1{1+t}\le b_t\le1,
\qquad
0\le b_t-\frac1{1+t}
\le\frac12t(1+t)e^{4t}D_0.
}
\tag{24}
\]

Thus on any vanishing-original-deficit sequence, the local counterterm by itself removes a fraction \(t/(1+t)+o(1)\) of the original source variance. At \(t=1\) it removes one half. Relative to that cooled base, the quadratic tilt has standardized strength \(t b_t\to t/(1+t)<1\). This explains quantitatively why the critical-tilt floor need not remain after variance compensation.

There is a conditional spatial consequence, with its hypotheses retained. Under the two-sided critical power envelope \(G(x)\asymp(1+|x|)^{-p}\), \(1<p<3/2\), the inherited [native thermal theorem, square-root corollary](../../critical-3d-ising-conformal-limit-2/msg/native-thermal-stability.md#square-root-corollary-under-a-two-sided-power-bound) gives

\[
1-b_{N,t}
\le C_f\varepsilon_{N,t}\chi_N\sqrt{D_{N,0}},
\qquad
\chi_N=N^{3-p},
\quad
\varepsilon_{N,t}
=1-\frac{\tanh((1-\theta_N(t))\beta_c)}{\tanh\beta_c}.
\tag{25}
\]

The factor \(1/\sqrt2\) from that theorem's physical-defect convention is absorbed in \(C_f\). The cooled edge set lies in a fixed macroscopic box. Equations (24)–(25) show that a vanishing-deficit branch must pay
\(\liminf\varepsilon_{N,t}\chi_N\sqrt{D_{N,0}}>0\) at every fixed \(t>0\). This is a cost lower bound using an inherited conditional native theorem. It establishes neither the power envelope nor a positive original deficit.

## Full and source-visible information cost

Let \(Z_t=\mu(e^{tX^2/2-\theta(t)E_B})\). The exact two entropy directions are

\[
\begin{aligned}
D_{\mathrm{KL}}(\mu\Vert P_t)
&=\log Z_t-\frac t2+\theta(t)\mu(E_B),\\
D_{\mathrm{KL}}(P_t\Vert\mu)
&=\frac t2-\theta(t)E_tE_B-\log Z_t.
\end{aligned}
\tag{26}
\]

Their sum is

\[
D_{\mathrm{KL}}(\mu\Vert P_t)+D_{\mathrm{KL}}(P_t\Vert\mu)
=\theta(t)[\mu(E_B)-E_tE_B].
\tag{27}
\]

No small full-law cost follows from variance preservation. The formulas retain the complete local interaction and normalizer.

For comparison let \(\widehat P_1\) be the uncompensated critical tilt, with
\(d\widehat P_1=H^{-1}e^{X^2/2}d\mu\), \(H=\mu(e^{X^2/2})\).
For any law \(Q\ll\mu\) with \(E_QX^2=1\), including the constructed \(P_1\),

\[
D_{\mathrm{KL}}(Q\Vert\widehat P_1)
=D_{\mathrm{KL}}(Q\Vert\mu)+\log H-\frac12
\ge\log H-\frac12.
\tag{28}
\]

The identical formula holds for source marginals, replacing \(Q,\mu,\widehat P_1\) by their \(X\)-laws. Thus this lower cost is visible in the original collective coordinate, not hidden in an exterior spin record.

The inherited sharp normalizer estimate is \(H\asymp D_0^{-1/4}\). Hence (28) forces a source-relative-entropy cost at least
\(\tfrac14\log(1/D_0)+O(1)\) when \(D_0\to0\).
A direct total-variation lower bound uses \(R^2=\log H\):

\[
Q(|X|\le R)\ge1-\frac1{\log H},
\qquad
\widehat P_1(|X|\le R)\le H^{-1/2},
\]

\[
\boxed{
\|Q_X-(\widehat P_1)_X\|_{\mathrm{TV}}
\ge1-\frac1{\log H}-H^{-1/2}\longrightarrow1.
}
\tag{29}
\]

Consequently removing the unbounded variance by an actual source-region counterterm does not preserve the original critical-tilt source law. Equations (1) and (28) identify, respectively, the surviving original-defect bound and the compulsory source-visible change.

## A native three-spin quartic response with either sign

The following independent local calculation does not use (10). Take the three actual sites \(0,e,2e\) in \(\mu\), choose \(a,b>0\), and set

\[
Y=a(\sigma_0+\sigma_{2e})+b\sigma_e,\quad
S=Y^2,\quad
E=\sigma_0\sigma_e+\sigma_e\sigma_{2e},\quad
P=\sigma_0\sigma_{2e}.
\tag{30}
\]

Write \(u=2ab\), \(w=2a^2\), \(v=\mu(S)\). Pointwise,

\[
S=b^2+2a^2+uE+wP.
\tag{31}
\]

Consider \(d\nu_s\propto e^{sY^2-\lambda(s)E}d\mu\), with
\(E_{\nu_s}Y^2=v\). The time convention here is \(sY^2\), without a factor \(1/2\). GKS gives \(\operatorname{Cov}(S,E)>0\), so the implicit-function theorem gives a unique local curve
\(\lambda(0)=0\), \(\lambda'=\operatorname{Var}(S)/\operatorname{Cov}(S,E)>0\).
For small \(s\ge0\), its two nearest-neighbor coupling changes are \(2ab s-\lambda(s)\); their original values are \(\beta_c>0\), so they remain nonnegative. The endpoint pair gains coupling \(2a^2s\ge0\). This is a perturbation of the actual critical state, not of an isolated free three-spin graph.

Let \(\Sigma_s\) be the \(2\times2\) covariance matrix of \((E,P)\) under \(\nu_s\), and \(p_s=E_{\nu_s}P\). Using (31) and the variance constraint gives

\[
p_s'
=\frac{uw\det\Sigma_s}{\operatorname{Cov}_{\nu_s}(S,E)}>0.
\tag{32}
\]

The determinant is positive because finite energy gives positive probability to the three noncollinear possibilities \((E,P)=(2,1),(0,-1),(-2,1)\). Expanding \(S^2\) using \(E^2=2+2P\), \(P^2=1\), \(EP=E\), and eliminating the change of \(E_{\nu_s}E\) through the constraint proves

\[
\boxed{
\left(3-\frac{E_{\nu_s}Y^4}{v^2}\right)
-\left(3-\frac{\mu Y^4}{v^2}\right)
=\frac{8a^2(a^2-b^2)}{v^2}(p_s-p_0).
}
\tag{33}
\]

Thus on these same sites, all in the original source region, compensation increases the deficit if \(a>b\) and decreases it if \(a<b\). If \(a=b\), \(Y^2\) has only two values; fixed variance and spin-flip symmetry preserve the entire \(Y\)-law.

For \(a\ne b\), one has the pointwise interpolation identity

\[
E=\frac{(Y^2-b^2)(Y^2-4a^2-5b^2)}
{8ab(a^2-b^2)}.
\tag{34}
\]

The full likelihood ratio is therefore a function of \(Y\) alone. Its source log likelihood contains an exact quartic term, and both entropy directions for the full spin laws equal their source-marginal values. If \(\Delta_s\) denotes the left side of (33), their exact sum is

\[
\boxed{
D_{\mathrm{KL}}(\nu_s\Vert\mu)+D_{\mathrm{KL}}(\mu\Vert\nu_s)
=\frac{\lambda(s)v^2\Delta_s}{8ab(a^2-b^2)}.
}
\tag{35}
\]

Indeed, the fixed-\(Y^2\) identity makes the symmetric entropy
\(\lambda(s)[\mu E-E_{\nu_s}E]\), while (31) gives
\(\mu E-E_{\nu_s}E=(a/b)(p_s-p_0)\). The signs in (33) make (35) nonnegative in both cases.

This microscopic mechanism supplies a strictly positive response for a suitable local source, with its entire likelihood cost recorded. It does not give a uniform fourth-deficit response for \(f(x/N)\): a new estimate must show that an appropriate collective response remains at that normalization. The constructed compensated diffuse path and (19) identify a legitimate transfer if such a lower response can be proved.

## Scope and next estimate

The note provides an admissible source-region counterterm through every fixed tilt time, a fourth-deficit amplification bound in the original normalization, an explicit description of its cooling cost, and a native three-site response whose sign and projected entropy are exact. No fourth-deficit floor for a diffuse critical source has been proved.

The immediate remaining magnetic obligation is a positive lower bound for the compensated \(D_{N,t}\), or for a collective version of (33), uniformly at one fixed \(t>0\). The automatic uncompensated floor cannot replace it: (24) puts the compensated experiment below the critical quadratic threshold relative to its cooled base, and (28)–(29) show that removal of the uncompensated law has a diverging source-visible cost on a Gaussianizing branch.

The source inputs were restricted to the fourth-only finite clock proof, the scalar Lee–Yang product/heat flow, the stated primary critical susceptibility consequence, and the explicitly conditional native thermal comparison for (25). The broader CJN cumulant claim, a sign for mixed sixth cumulants, and any original critical power law are not premises of (1)–(24) or (26)–(35). The argument is analytical; no finite numerical experiment is used as evidence for a scaling statement. The full pure-power field construction, original non-Gaussianity, and Möbius covariance remain unresolved.
