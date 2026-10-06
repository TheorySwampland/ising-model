# Native weighted mass from a finite response inequality

Date: 2026-10-06. Author: Lacia, native-geometry route, with independent finite-scope and algebra audits. This note proves a lower bound for the original sourced parity component by contracting a finite four-spin response inequality. Under an explicitly assumed two-sided critical power law with exponent \(1<p\le3/2\), the result gives native mass averaged against a decaying spatial weight. At \(p=3/2\), the estimate localizes to a fixed multiple of the source scale and implies a physical fourth-defect lower bound of order \((\log N)^{-5}\). That bound still vanishes and does not exclude a Gaussian limit.

## Finite source and component

Let \(H=(\mathcal V,E)\) be a finite free zero-field pair ferromagnet,

\[
\mu_H(\sigma)\propto
\exp\left(\sum_{\{u,v\}\in E}K_{uv}\sigma_u\sigma_v\right),
\qquad 0\le K_{uv}<\infty,
\]

with each unordered edge included once. For the original nonzero nonnegative source \(w\), set

\[
M_w=\sum_aw_a\sigma_a,\qquad
V=\langle M_w^2\rangle_H,\qquad
F_z=\langle M_w\sigma_z\rangle_H,
\qquad G_{xy}=\langle\sigma_x\sigma_y\rangle_H.
\tag{1}
\]

Draw ordered marks \((a,b)\) with probability \(w_aw_bG_{ab}/V\), then draw one sourced parity graph with boundary \(a\triangle b\) and weight \(\prod_{e\in\eta}\tanh K_e\). Let \(C\) be its occupied component containing the marked \(a\), retaining the marked component also when \(a=b\). Write

\[
q_x=Q_w^{\mathrm{odd}}(x\in C),\qquad
Q_e=\operatorname{Cov}_H(M_w^2,\sigma_u\sigma_v)
\quad(e=\{u,v\}).
\tag{2}
\]

The component is the original single sourced parity component of [native-capacity.md](native-capacity.md#original-parity-experiment). No independent current is added to it. All source weights, including diagonal source pairs, are retained.

## Finite four-spin inequality

For the usual fourth Ursell function

\[
U_4(a,b,c,d)=\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle
-G_{ab}G_{cd}-G_{ac}G_{bd}-G_{ad}G_{bc},
\]

the finite response inequality is

\[
\boxed{
\begin{aligned}
0\le -U_4(a,b,c,d)\le{}&
G_{ab}(G_{ac}G_{ad}+G_{bc}G_{bd})\\
&+\sum_{\{u,v\}\in E}K_{uv}
(G_{cu}G_{du}+G_{cv}G_{dv})
\operatorname{Cov}(\sigma_a\sigma_b,\sigma_u\sigma_v).
\end{aligned}}
\tag{3}
\]

The coefficient of the symmetric unordered-edge sum is exactly one. An expression retaining just one arbitrarily designated endpoint of each unordered edge is not this inequality.

### Local proof and scope

The pointwise input is the classical specialization of the local response argument in [Kamijima–Sakai, arXiv:2501.06592v2](https://arxiv.org/pdf/2501.06592v2), Lemma 4.1 and (4.15)–(4.19). Its global setup assumes a torus; the finite free extension here follows from the local proof, not from dropping the theorem's stated hypotheses. Equation (3.7) fixes the bridge intensity as \(K_{uv}=\beta J_{uv}\).

Here is the normalized reconstruction. Put \(\mathrm w(n)=\prod_eK_e^{n_e}/n_e!\), \(\mathcal Z=\sum_{\partial n=\varnothing}\mathrm w(n)\), and define

\[
R_{bu,cv}(u\nleftrightarrow v)
=\frac1{\mathcal Z^2}
\sum_{\substack{\partial n_1=b\triangle u\\
                 \partial n_2=c\triangle v}}
\mathrm w(n_1)\mathrm w(n_2)
\mathbf1_{\{u\nleftrightarrow v\text{ in }n_1+n_2\}}.
\tag{4}
\]

The first-entry backbone argument in [Björnberg, arXiv:1205.3385v2](https://arxiv.org/pdf/1205.3385v2), (64)–(67), at zero transverse field gives

\[
-\frac12U_4(a,b,c,d)
\le G_{ac}G_{bc}G_{cd}
+\sum_{(u,v)\in E^{\to}}
K_{uv}G_{au}G_{du}R_{bu,cv}(u\nleftrightarrow v).
\tag{5}
\]

Here \(E^{\to}\) includes both orientations. To obtain (5), compare the switched four-source event with an independent \(c\)-to-\(d\) backbone hitting the \(a\)-component of an \(ab\)-sourced plus sourceless pair. If \(c\) is already in that component, switching gives the first term. Otherwise, the first entering bridge has inside endpoint \(u\) and outside endpoint \(v\). Its removal costs \(K_{uv}\); backbone splitting and GKS bound the inside tail by \(G_{du}\). Conditioning and switching give the remaining factor \(G_{au}R_{bu,cv}\). At zero transverse field there is no cut term.

Average (5) under \(b\leftrightarrow c\) and multiply by two. The source-parity partition of the disconnected \(u,v\) sectors gives

\[
R_{bu,cv}(u\nleftrightarrow v)
+R_{cu,bv}(u\nleftrightarrow v)
=\operatorname{Cov}(\sigma_b\sigma_c,\sigma_u\sigma_v).
\tag{6}
\]

Relabel the four marks and combine the two orientations of every edge. This yields (3).

Every operation used above is valid on a finite free graph. [Björnberg–Grimmett, arXiv:0901.0328v2](https://arxiv.org/pdf/0901.0328v2), Section 2, (3.1)–(3.4), Lemma 3.3, and Section 4 develop the representation, deleted-domain backbone factorization, and switching for arbitrary finite graphs and variable nonnegative rates, before the later torus assumption. Thus neither translation invariance nor an infinite susceptibility is used in (3). For repeated physical marks, put the formal insertions at distinct imaginary times. With zero transverse field all spin insertions commute with the Hamiltonian, so their correlations equal the same classical moments, independently of those times. Zero couplings follow by continuity. The [separate scope audit](native-response-scope-review.md) records the complete dependency check.

### Repeated-label contraction

Set \(c=d=z\) in (3). Since \(\sigma_z^2=1\),

\[
-U_4(a,b,z,z)=2G_{az}G_{bz}.
\]

Multiply by the actual weights \(w_aw_b\) and sum the ordered source marks. Symmetry of the two vertex terms and linearity of covariance give

\[
\boxed{
2F_z^2\le
2\sum_aw_aF_aG_{az}^2
+\sum_{\{u,v\}\in E}K_{uv}
(G_{zu}^2+G_{zv}^2)Q_{\{u,v\}}.
}
\tag{7}
\]

This contracts the fixed finite source itself; it is not obtained by substituting a source-scale box into a translation-invariant susceptibility inequality.

## Native bubble convolution

Now let \(H\) be a finite nearest-neighbor subgraph of \(\mathbb Z^3\), with uniform positive coupling \(\beta\) on its surviving edges, and put \(t=\tanh\beta\). The proved native deletion response in [native-capacity.md, (6)](native-capacity.md#local-response-lower-bound) says, for each edge \(e=\{u,v\}\),

\[
q_u,q_v\ge\frac{t}{(1-t^2)V}Q_e.
\tag{8}
\]

Define

\[
a_z=\frac{F_z^2}{V},\qquad
r_x=\frac{w_xF_x}{V},\qquad
\sum_xr_x=1,\qquad
C_\beta=\frac{3\beta(1-t^2)}{t}.
\tag{9}
\]

Divide (7) by \(2V\). Apply (8) separately to the \(u\)- and \(v\)-endpoint summands, and use \(\deg_H(x)\le6\). The result is the exact finite inequality

\[
\boxed{
a_z\le\sum_xG_{zx}^2\bigl(r_x+C_\beta q_x\bigr).
}
\tag{10}
\]

Thus the explicit source potential \(a\) is dominated by the bubble kernel acting on the true endpoint marginal and the true native occupation. Although \(a_z\) also has an augmented-current interpretation, (10) does not identify it with \(q_z\). The reviewed upper comparator \(q_z\le a_z\) from [native-capacity.md, (8)](native-capacity.md#native-second-moment) will be used only to control the remote tail.

For any deterministic finite vertex region \(D\), put

\[
H_D(x)=\sum_{z\in D}G_{zx}^2.
\]

Summing (10) gives

\[
\boxed{
C_\beta\sum_xH_D(x)q_x
\ge\sum_{z\in D}\frac{F_z^2}{V}
-\sum_xr_xH_D(x).
}
\tag{11}
\]

Every original edge and occupation is retained in this convolution. In particular, the sum on the left is not restricted to \(D\).

## Conditional critical power law

Use the specified critical infinite-volume free state on \(\mathbb Z^3\). Assume, explicitly, the two-sided estimate

\[
c(1+|x-y|)^{-p}\le G_{\beta_c}(x,y)
\le C(1+|x-y|)^{-p},
\qquad 1<p\le\frac32.
\tag{12}
\]

This note does not prove (12), the existence of \(p\), or its value. Take the unchanged nonzero nonnegative smooth compactly supported source \(w_{N,x}=f(x/N)\). Choose a fixed macroscopic cube \(D_N\) containing its support, with side comparable to \(N\), and set

\[
\mathcal B_N=
\begin{cases}
N^{3-2p},&1<p<3/2,\\
1+\log N,&p=3/2.
\end{cases}
\tag{13}
\]

The constants below may depend on \(f,p\), the constants in (12), and the chosen cube, but not on \(N\). Shell summation gives

\[
V_N\asymp N^{6-p},\qquad
F_{N,z}\asymp N^{3-p}\quad(z\in D_N),\qquad
\sup_xH_{D_N}(x)\le C\mathcal B_N.
\tag{14}
\]

The lower bounds use a subregion where \(f\) is positive; they do not require \(f\) to be bounded below on its entire support. Consequently

\[
\sum_{z\in D_N}\frac{F_{N,z}^2}{V_N}\ge cN^{3-p},
\qquad
\sum_xr_{N,x}H_{D_N}(x)\le C\mathcal B_N=o(N^{3-p}).
\]

Equation (11) therefore gives, for sufficiently large \(N\),

\[
\boxed{
\sum_xH_{D_N}(x)q_{N,x}\ge cN^{3-p}.
}
\tag{15}
\]

For

\[
\omega_N(x)=
\left(1+\frac{\operatorname{dist}(x,D_N)}N\right)^{-2p},
\]

another shell estimate gives \(H_{D_N}(x)\le C\mathcal B_N\omega_N(x)\). Hence the actual native component satisfies

\[
\boxed{
\mathbb E_{Q_{w_N}^{\mathrm{odd}}}
\sum_{x\in C}\omega_N(x)
=\sum_x\omega_N(x)q_{N,x}
\ge
\begin{cases}
cN^p,&1<p<3/2,\\
cN^{3/2}/(1+\log N),&p=3/2.
\end{cases}}
\tag{16}
\]

### Free-state passage

Apply (7)–(11) first in genuine outer free boxes at \(\beta_c\), holding \(N\) fixed. The infinite upper envelope in (12) bounds every finite free two-point function by GKS. The finite-source variance converges to \(V_N>0\), and for sufficiently large outer boxes its value is at least \(V_N/2\). Source and occupation estimates therefore have uniform summable majorants in the sums at issue.

The finite-source current limit and the no-escape argument in [native-pairing.md](native-pairing.md#passage-to-actual-infinite-currents) give convergence of each native one-visit probability as well as the original endpoint mixture. For \(|x|\) beyond a fixed multiple of \(N\), uniformly in those outer boxes,

\[
q_{N,x}\le\frac{F_{N,x}^2}{V_N}
\le C N^p|x|^{-2p},\qquad
H_{D_N}(x)\le C N^3|x|^{-2p}.
\tag{17}
\]

In finite volume the harmless factor from the variance lower bound is absorbed into \(C\). The products in (15) and (16) are summable because \(4p>3\). Dominated convergence passes the finite inequalities to the original critical free state. The outer box tends to infinity at fixed \(N\); no uniform escape radius in \(N\), source-scale free-box replacement, or exchange of limits is used.

## Endpoint localization

The more precise tail in (17), rather than the coarse weighted bound alone, yields

\[
\sum_{|x|\ge RN}H_{D_N}(x)q_{N,x}
\le C N^{6-3p}R^{3-4p},
\tag{18}
\]

for \(R\) greater than a fixed constant containing the source and \(D_N\). At \(p=3/2\), this is \(CN^{3/2}R^{-3}\), while (15) is at least \(cN^{3/2}\). Choose \(R\) sufficiently large and then keep it fixed. Removing (18) leaves a fixed positive fraction of (15) inside \(B_{RN}\). Since \(H_{D_N}\le C(1+\log N)\),

\[
\boxed{
\mathbb E_{Q_{w_N}^{\mathrm{odd}}}|C\cap B_{RN}|
\ge c\frac{N^{3/2}}{1+\log N},
\qquad p=\frac32,
}
\tag{19}
\]

with one fixed \(R<\infty\). This is a bound on the original component in a region of the original macroscopic scale.

For \(1<p<3/2\), the ratio of the available tail bound to the main lower bound is

\[
CN^{3-2p}R^{3-4p}.
\tag{20}
\]

This upper bound cannot be made small uniformly in \(N\) by choosing a fixed \(R\). The calculation requires \(R\) to grow on the order of \(N^{(3-2p)/(4p-3)}\), giving a spatial radius on the order of \(N^{2p/(4p-3)}\). It therefore does not prove a fixed-scale native mass lower bound below the endpoint. The remote part of the actual infinite model cannot be discarded from (15).

## Physical endpoint defect

Let

\[
\delta_N=\frac{3V_N^2-\langle M_{w_N}^4\rangle}{2V_N^2}.
\]

The reviewed native intersection bound [native-capacity.md, (10)](native-capacity.md#native-second-moment) gives, for \(D=B_{RN}\),

\[
\delta_N\ge\theta_{N,\mathrm{odd,int}}
\ge
\frac{V_N^2L_D^4}
{4|D|^2 B_D\sum_{x\in D}F_{N,x}^4},
\qquad
L_D=\mathbb E|C\cap D|,
\tag{21}
\]

where \(B_D=\|(G_{xy}^2)_{x,y\in D}\|_{\mathrm{op}}\). At \(p=3/2\), with the fixed \(R\) from (19),

\[
V_N\asymp N^{9/2},\qquad
\sup_{x\in D}F_{N,x}\le CN^{3/2},\qquad
|D|\le CN^3,\qquad
B_D\le C(1+\log N).
\]

Substitution of (19) into (21) yields

\[
\boxed{
\delta_N\ge\theta_{N,\mathrm{odd,int}}
\ge\frac{c}{(1+\log N)^5},
\qquad p=\frac32.
}
\tag{22}
\]

Both the observable and its normalization are the original physical ones. The augmented two-visit estimate enters (21) only as a proved upper bound on native visits; it never supplies the native mass lower bound.

## Scope and review

The finite response contraction (7) and native convolution (10) require no critical scaling assumption. Their critical consequences (15)–(22) require the stated two-sided power law. At the endpoint they establish localized native mass and a quantitative but vanishing physical fourth-defect lower bound. Below the endpoint the conclusion retained here is weighted native mass, with the explicit unresolved spatial tail in (20). No positive fourth-defect constant or Gaussian exclusion follows.

The [finite-scope audit](native-response-scope-review.md) independently checked the local primary proof, unordered-edge coefficient, finite free graph extension, and repeated-mark contraction. The [complete independent review](native-weighted-response-review.md) passed the normalized reconstruction, source contraction, native conversion constant, both dominated-convergence majorants, tail powers, endpoint localization, and physical fourth-defect calculation. The off-critical susceptibility and global mass-quantile consequence are treated separately in [native-offcritical-mass.md](native-offcritical-mass.md); they do not replace the localization analysis above.

The subsequent [native mass localization theorem](native-localized-mass.md) supplies a different argument below the endpoint: a uniform critical component escape bound localizes the offcritical quantile inside a fixed large box. The spatial-tail insufficiency in (20) remains a limitation of this weighted-convolution proof, but fixed-scale native mass is no longer open. The localized quantile yields \(\delta_N\ge cN^{8p-12}\) for standard smooth sources when \(1<p<3/2\), while reproducing the endpoint logarithmic bound. Both conclusions still allow Gaussian convergence.

The later [conditional decoration comparison](native-decoration-capacity.md#native-bubble-convolution) gives the uncompensated convolution \(F_u^2/V\le\sum_vG(u,v)^2q_v\) with coefficient one, without the endpoint term or thermal-response constant in (10). Its conditional form also proves the same mass quantile directly at the critical coupling. This is a separate current-partition argument; it does not repair the spatial-tail calculation in (20) or prove positive native meeting.
