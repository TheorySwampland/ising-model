# Whole-plane physical coupling with logarithmic observation weights

Research date: 2026-10-08. The physical majority-root construction extends to nonnegative real observation weights. For the actual homogeneous unit shift, the resulting spatial budget is finite for an explicit weight on every physical plane spin whose total mass is infinite. Compactness then supplies one coupling of the complete physical plane laws with finite weighted disagreement cost. It also gives a simultaneous, almost logarithmic discrepancy bound on all fixed-depth strips.

There is a quantitative finite-source consequence. Truncating any admissible selected-row profile to \(|z|\le N\), including the full unit-strength homogeneous profile, converges to its actual complete-plane law in this weighted transport cost at every rate \((\log N)^{-\eta}\) with \(0<\eta<p-1\), where \(p>1\) is the transverse logarithmic weight exponent. The original Gibbs laws and every physical spin are retained. No noise channel or allocation quotient replaces the observation.

The [physical color-transport theorem](homogeneous-physical-color-transport.md) supplies the finite FK/color construction and its unweighted endpoint reduction. The new items are its real-weight extension, the summable response budget for a weight of infinite total mass, the whole-plane coupling, and the uniform finite-source rate. No unweighted entropy bound or absolute continuity of the homogeneous plane laws is asserted.

## Actual profile and weighted cost

Use the prescribed straight twist, with negative physical bonds \(\{(x,0,z),(x,1,z)\}\) for \(x\ge1\). Fold through \(y=1/2\):
\[
\sigma_{r,x,z}=\omega_{x,-r,z},\qquad
\tau_{r,x,z}=\omega_{x,1+r,z},\qquad r\ge0.
\tag{1}
\]
The two open layers have ferromagnetic coupling \(\beta=\beta_c\). Their boundary rung field \(h^0\) is \(+\beta\) for \(x\le0\) and \(-\beta\) for \(x\ge1\), at \(r=0\), and zero at \(r>0\). For a deterministic profile \(0\le t_z\le1\), replace only the selected row by
\[
h^{\mathbf t}_{0,1,z}=-\beta+2\beta t_z.
\tag{2}
\]
All other couplings retain their original values. Write \(\mu_{\mathbf t}\) for the actual canonical Gibbs state, and \(P_{\mathbf t}\) for its complete physical plane law at \(z=0\). The profiles \(\mathbf0,\mathbf1\) are the original and the homogeneously translated straight defects. In particular \(h^{\mathbf0}\le h^{\mathbf t}\le h^{\mathbf1}\). No infinite exponential is used to define these states.

Let \(\mathcal A=\{(r,x):r\ge0,\ x\in\mathbb Z\}\) index the folded plane. For nonnegative real weights \(v_a<\infty\), define the possibly infinite physical cost
\[
d_v(\omega,\omega')
=\sum_{a\in\mathcal A}v_a
\left[
\mathbf1_{\{\sigma_a\ne\sigma'_a\}}
+\mathbf1_{\{\tau_a\ne\tau'_a\}}
\right],
\qquad
\mathcal W_v(P,Q)=\inf_{\Gamma\in\operatorname{Cpl}(P,Q)}
\mathbb E_\Gamma d_v.
\tag{3}
\]
Both physical spins at a folded site are counted separately. This is an extended weighted Hamming transport cost on the original plane configurations. Put
\[
M_{\mathbf t}(a,b)=\mu_{\mathbf t}(\sigma_{a,0}\tau_{b,0}).
\tag{4}
\]
The notation \(\sigma_{a,0}\) means the spin with folded transverse coordinates \(a=(r,x)\) and longitudinal coordinate zero.

## Real-weight majority construction

First work in a finite free folded graph with common nonnegative intralayer couplings \(J\) and two ordered rung fields \(h^0\le h^1\). Allocation FKG supplies a coupling \(A\subset B\) of the sets on which \(\sigma=\tau\). Conditional on an allocation, the plus and minus colors are independent free Ising systems with couplings \(2J\) on that allocation and its complement.

For either ordered color-domain pair \(U\subset V\), couple the free FK configurations monotonically, after extending omitted vertices by isolated vertices and zero incident-edge parameters. Thus every lower cluster lies in an upper cluster. In an upper cluster \(K\), let \(C_i\) be its lower clusters and assign the real observed weights
\[
w_i=\sum_{a\in C_i\cap D\cap U}v_a,\qquad W_K=\sum_iw_i.
\tag{5}
\]
Here \(D\) is the finite observed folded set. Give the lower clusters independent fair signs \(\varepsilon_i\), and choose the upper sign by the weighted majority \(\operatorname{sgn}(\sum_iw_i\varepsilon_i)\), with an independent fair tie sign.

Conditional on both FK configurations, each upper root is fair by simultaneous sign reversal, and different upper clusters use disjoint lower roots and independent tie coins. Thus both color marginals have their exact normalized free Ising laws. Coupling the two color channels independently conditional on \(A,B\), then averaging the ordered allocation coupling, preserves both endpoint conditional color products: each endpoint's marginal color kernel depends only on its own allocation.

At common-allocation sites a color-sign mismatch changes both physical spins. The expected weighted physical cost in \(K\) is therefore
\[
c_K(v)=W_K-\mathbb E_\varepsilon\left|\sum_iw_i\varepsilon_i\right|
\le W_K-\max_iw_i
\le\sum_{i<j}\min(w_i,w_j).
\tag{6}
\]
The first inequality follows by averaging over a root of maximum weight. The last inequality holds for arbitrary real nonnegative weights: the terms pairing a maximum weight with every other one already sum to \(W_K-\max_iw_i\). This replaces the integer-weight step in the earlier Hamming proof.

For any two finite groups of nonnegative weights,
\[
\min\left(\sum_{a\in C_i}v_a,\sum_{b\in C_j}v_b\right)
\le\sum_{a\in C_i}\sum_{b\in C_j}\min(v_a,v_b).
\tag{7}
\]
To verify it, suppose the first total is smaller. For each one of its weights \(v_a\), the other group's total is at least \(v_a\); hence \(\sum_b\min(v_a,v_b)\ge v_a\). Sum over \(a\). The groups in (7) may be restricted to their observed vertices, as in (5).

Equations (6)--(7) bound the color cost by weighted unordered pairs that are connected in the upper FK configuration but disconnected in the lower one. Averaging their indicators gives the difference of the corresponding free color propagators, multiplied by \(\min(v_a,v_b)\). At a site where the allocation changes, exactly one physical spin differs, so its cost is \(v_a\).

The annealed reduction then retains the actual endpoint measures. If \(s=(\sigma+\tau)/2\), \(d=(\sigma-\tau)/2\), and
\(S_i(a,b)=P_i(s_as_b)\), \(T_i(a,b)=P_i(d_ad_b)\), then \(M_i=S_i-T_i\). The plus allocation integrand is increasing and the minus integrand decreasing. The common-domain propagator increments are bounded by their full endpoint increments, exactly as in the earlier construction. Including the diagonal allocation cost yields
\[
\boxed{\quad
\mathbb E_\Gamma d_{v\mathbf1_D}
\le\frac12\sum_{a,b\in D}
\min(v_a,v_b)[M_1(a,b)-M_0(a,b)].
\quad}
\tag{8}
\]
All correlation increments are nonnegative, and the coupling can depend on the weight. This proof never compares independently sampled conditioned color laws or discards their normalizers.

Fixing \(D\) and passing through free folded boxes gives (8) for the actual canonical finite observations. It uses local convergence of finitely many spin probabilities and correlations; no conditional infinite-volume color specification is assumed.

## One coupling of the complete plane

For the two homogeneous endpoint laws define the explicit nonnegative budget
\[
\Omega(v)=\frac12\sum_{a,b\in\mathcal A}
\min(v_a,v_b)[M_{\mathbf1}(a,b)-M_{\mathbf0}(a,b)].
\tag{9}
\]
Suppose \(\Omega(v)<\infty\). Exhaust the folded plane by finite sets \(D_n\). Apply (8), and extend each finite observed coupling to the whole plane using the actual endpoint laws conditional on their respective observed spins. This extension preserves the marginals and the bound already proved on \(D_n\). No new estimate is applied after that conditioning.

The space of couplings of the two fixed plane marginals is compact in the product weak topology. Choose a convergent subsequence. For any fixed finite \(D_m\), its weighted Hamming cost is bounded and continuous, so its expectation in the limiting coupling is at most \(\Omega(v)\). Increasing \(m\) and using monotone convergence proves
\[
\boxed{\quad
\mathcal W_v(P_{\mathbf0},P_{\mathbf1})\le\Omega(v),
\qquad
\text{one coupling satisfies }\mathbb E d_v\le\Omega(v).
\quad}
\tag{10}
\]
The allocation order on every fixed \(D_m\) also passes to the limit. The resulting coupling therefore preserves the ordered plane allocations while coupling all physical orientations.

The same construction applies to any two ordered selected-row profiles. In particular \(M_{\mathbf0}\le M_{\mathbf t}\le M_{\mathbf1}\) entrywise, so (10) with the same upper budget holds for \((P_{\mathbf0},P_{\mathbf t})\). This is a coupling of full observed laws, not a claim of an infinite Gibbs likelihood.

## A weight of infinite total mass

Let \(\zeta>0\), \(p>1\), and set
\[
\ell(x)=1+\log(1+|x|),\qquad
v_{\zeta,p}(r,x)=e^{-\zeta r}\ell(x)^{-p},\qquad
\gamma=1-\frac1p.
\tag{11}
\]
The total weight on the plane is infinite: already \(\sum_{x\in\mathbb Z}\ell(x)^{-p}=\infty\) at \(r=0\). Thus finiteness of the cost below is not automatic for arbitrary couplings.

The accepted homogeneous cross-pair telescope states
\[
\sum_{x\in\mathbb Z}
[M_{\mathbf1}-M_{\mathbf0}]
((r,x),(r',x+d))
=2G_c(d,r+r'+1,0).
\tag{12}
\]
Every term is nonnegative. Define
\[
\phi_{r,r'}(d)=
\sup_{x\in\mathbb Z}
\min\{v_{\zeta,p}(r,x),v_{\zeta,p}(r',x+d)\}.
\]
Regrouping the nonnegative series in (9) and using (12) gives
\[
\Omega(v_{\zeta,p})
\le\sum_{r,r'\ge0}\sum_{d\in\mathbb Z}
\phi_{r,r'}(d)G_c(d,r+r'+1,0).
\tag{13}
\]

Put \(A=\max(e^{-\zeta r},e^{-\zeta r'})\) and
\(B=\min(e^{-\zeta r},e^{-\zeta r'})\). At least one of \(|x|,|x+d|\) is at least \(|d|/2\). Consequently
\[
\phi_{r,r'}(d)
\le\min\left\{
B,\ \frac{A}{[1+\log(1+|d|/2)]^p}
\right\}.
\tag{14}
\]
For \(2^k\le d<2^{k+1}\), \(k\ge0\), one has
\(1+\log(1+d/2)\ge\frac{\log2}{2}(k+1)\), and
\(\sum_{d=2^k}^{2^{k+1}-1}d^{-1}\le1\). Splitting a decreasing integral at \((A/B)^{1/p}\), with the fixed logarithmic constant included, therefore gives
\[
\sum_{d\ge1}\frac1d
\min\left\{B,\frac{A}{[1+\log(1+d/2)]^p}\right\}
\le\frac{2p}{(p-1)\log2}\,
A^{1/p}B^{1-1/p}.
\tag{15}
\]
Explicitly, if \(C=A(2/\log2)^p\ge B\), then
\(\sum_{n\ge1}\min(B,Cn^{-p})
\le\frac{p}{p-1}C^{1/p}B^{1-1/p}\).
This proves (15), including all depth ratios.

The infrared bound gives \(G_c(d,r+r'+1,0)\le K_{\rm IR}/|d|\) for \(d\ne0\), and at most \(K_{\rm IR}\) at \(d=0\). Since \(B\le A^{1/p}B^{1-1/p}\), (13)--(15) imply
\[
\boxed{\quad
\Omega(v_{\zeta,p})\le \mathcal C_{\zeta,p}
:=
K_{\rm IR}
\left[1+\frac{4p}{(p-1)\log2}\right]
\frac{1+e^{-\zeta\gamma}}
{(1-e^{-\zeta})(1-e^{-\zeta\gamma})}
<\infty.
\quad}
\tag{16}
\]
For the last factor, write the larger depth as the smaller one plus \(k\): the diagonal contributes \(\sum_{r\ge0}e^{-\zeta r}\), while each \(k\ge1\) contributes twice
\(\sum_{r\ge0}e^{-\zeta r}e^{-\zeta\gamma k}\).

Equations (10) and (16) give one coupling of the actual complete physical plane laws with finite expected \(d_{v_{\zeta,p}}\), uniformly also for every profile \(0\le t_z\le1\).

## Simultaneous physical discrepancy bound

In one such coupling of \(P_{\mathbf0},P_{\mathbf t}\), let
\[
\mathcal N_R(L)=
\sum_{\substack{0\le r\le R\\|x|\le L}}
\left[
\mathbf1_{\{\sigma^0_{r,x}\ne\sigma^{\mathbf t}_{r,x}\}}
+\mathbf1_{\{\tau^0_{r,x}\ne\tau^{\mathbf t}_{r,x}\}}
\right].
\tag{17}
\]
The weighted discrepancy sum is finite almost surely and in mean. For every fixed integer \(R\ge0\), this implies
\[
\boxed{\quad
\frac{\mathcal N_R(L)}{[1+\log(1+L)]^p}
\longrightarrow0
\quad\text{almost surely and in }L^1,\qquad L\to\infty.
\quad}
\tag{18}
\]
Indeed, split the count at a fixed transverse cutoff \(L_0\). The finitely many inner terms vanish after division by \(\ell(L)^p\). The remaining normalized count is at most \(e^{\zeta R}\) times the weighted discrepancy tail beyond \(L_0\). That tail tends to zero almost surely and in mean as \(L_0\to\infty\). The same one coupling gives (18) simultaneously for every finite integer \(R\). It is not a collection of unrelated optimal finite-window couplings.

## Uniform finite-source convergence in the whole-plane cost

For a fixed arbitrary profile \(0\le t_z\le1\), let
\[
t_z^{(N)}=t_z\mathbf1_{\{|z|\le N\}},\qquad
\frac{d\mu_{\mathbf t^{(N)}}}{d\mu_{\mathbf0}}
=
\frac{\exp\{2\beta\sum_{|z|\le N}t_z
\sigma_{0,1,z}\tau_{0,1,z}\}}
{\mu_{\mathbf0}\exp\{2\beta\sum_{|z|\le N}t_z
\sigma_{0,1,z}\tau_{0,1,z}\}},
\qquad N\ge1.
\tag{19}
\]
This is a literal bounded finite Gibbs source. Its fields stabilize locally to those of the actual state \(\mu_{\mathbf t}\).

There is a uniform physical correlation estimate. For every \(a,b\in\mathcal A\),
\[
\boxed{\quad
0\le M_{\mathbf t}(a,b)-M_{\mathbf t^{(N)}}(a,b)
\le\frac{8\beta K_{\rm IR}^2}{N}.
\quad}
\tag{20}
\]
To prove it, first compare truncations \(N<M\). Their difference is a finite source on rungs with \(N<|z|\le M\). Interpolate those actual coupling increments, which remain in the critically dominated range. The [signed energy product theorem](signed-energy-product.md) permits the probe pair \(\sigma_{a,0}\tau_{b,0}\) even when it is not an interaction edge. Every cross-propagator to a source rung at height \(z\) has distance at least \(|z|\). Hence the absolute covariance is at most \(2K_{\rm IR}^2/z^2\). Multiplying by \(2\beta t_z\le2\beta\) and summing gives
\[
4\beta K_{\rm IR}^2
\sum_{|z|>N}z^{-2}\le8\beta K_{\rm IR}^2/N.
\]
Allocation-color order supplies the lower sign. Finally let \(M\to\infty\) using canonical local stability for the fixed probe. No infinite source is differentiated.

Fix \(0<\eta<p-1\), and put
\[
p'=p-\eta>1,\qquad q=\frac p{p'}>1,\qquad
\zeta'=\frac{\zeta}{q},\qquad
w=v_{\zeta',p'},\qquad v_{\zeta,p}=w^q.
\tag{21}
\]
For \(0<\varepsilon<1\), the level set
\(D_\varepsilon=\{(r,x):w(r,x)\ge\varepsilon\}\) is finite, with
\[
|D_\varepsilon|
\le
\left[1+\frac{\log(1/\varepsilon)}{\zeta'}\right]
\left[1+2\exp\{\varepsilon^{-1/p'}\}\right].
\tag{22}
\]
This follows directly from \(r\le\zeta'^{-1}\log(1/\varepsilon)\) and
\(\ell(x)\le\varepsilon^{-1/p'}\).

Apply the weighted coupling bound to the ordered pair
\((h^{\mathbf t^{(N)}},h^{\mathbf t})\). On \(D_\varepsilon^2\), use (20) and \(v_{\zeta,p}\le1\). If at least one label is outside \(D_\varepsilon\), then
\(\min(v_a,v_b)=\min(w_a,w_b)^q
\le\varepsilon^{q-1}\min(w_a,w_b)\).
Moreover the correlation increment is nonnegative and bounded entrywise by \(M_{\mathbf1}-M_{\mathbf0}\). Therefore
\[
\boxed{\quad
\mathcal W_{v_{\zeta,p}}
(P_{\mathbf t^{(N)}},P_{\mathbf t})
\le
\frac{4\beta K_{\rm IR}^2}{N}|D_\varepsilon|^2
+\varepsilon^{q-1}\mathcal C_{\zeta',p'}.
\quad}
\tag{23}
\]

For sufficiently large \(N\), choose
\(\varepsilon=[(\log N)/8]^{-p'}<1\).
Equation (22) gives
\(|D_\varepsilon|^2\le C_{\zeta,p,\eta}N^{1/4}(1+\log\log N)^2\),
and \(\varepsilon^{q-1}=8^\eta(\log N)^{-\eta}\). Hence
\[
\boxed{\quad
\sup_{\mathbf t\in[0,1]^{\mathbb Z}}
\mathcal W_{v_{\zeta,p}}
(P_{\mathbf t^{(N)}},P_{\mathbf t})
\le C_{\beta,K,\zeta,p,\eta}
[\log(2+N)]^{-\eta},
\qquad 0<\eta<p-1.
\quad}
\tag{24}
\]
The term \(N^{-3/4}(1+\log\log N)^2\) has been absorbed into this bound. Increasing the constant covers the finitely many smaller \(N\), using (16). In particular, \(\mathbf t=\mathbf1\) gives convergence of the actual full-strength finite Gibbs segments to the homogeneous endpoint in a whole-plane transport cost with infinite total observation weight.

For any bounded measurable function that is globally Lipschitz for the cost \(d_{v_{\zeta,p}}\), the corresponding expectation difference is bounded by its Lipschitz constant times (24). A coordinatewise oscillation statement alone is not substituted for this global condition on an infinite configuration space.

## Scope and review status

The probability laws throughout are the actual signed-twist physical spin laws, observed on the entire plane. The weight changes the transport cost; it does not remove spins from the observation. Its infinite total mass distinguishes (24) from the convergence that follows automatically from local convergence for a summable metric.

The construction does not make the unweighted number of plane disagreements finite, and neither weighted coupling nor its convergence implies absolute continuity or a finite unweighted relative entropy. The complete-plane homogeneous entropy target and the unweighted susceptibility endpoint remain open. No estimate is reapplied under pinned physical spins, and no claim about an infinite conditional free-color law is needed.

The separate [root-information theorem and obstruction](majority-root-quadratic-information-obstruction.md) gives exact fair-root likelihood identities and singular hyperedge laws with a finite squared pair-response budget and one coupling of finite cost for every logarithmic weight \(v_{\zeta,p}\) above. Its artificial example lacks the actual independent pair-Ising color laws; the note identifies that boundary and proves a quadratic entropy bound for ordered ferromagnetic pair-Ising couplings on the full graph.

The real-weight coupling and quantitative truncation argument were developed by the coordinating lattice-response author. The research lead supplied author-side discussion of logarithmic transverse weights; that discussion is not an independent review. The finite allocation/FK, canonical local-stability, signed energy product, and infrared statements are used at their accepted interfaces. A fresh nonparticipating [review of the complete frozen manuscript](../msg/weighted-whole-plane-transport-review.md) passed all twenty-four equations and the full proof after one scope correction: the final test function must be measurable. The corrected mathematical source was read back and passed before this provenance-only status update. This canonical note preserves the [reviewed message source](../msg/weighted-whole-plane-transport.md), including all twenty-four equations and the complete proof. Canonical correspondence and the scoped predecessor pointer also passed that independent review. No shared navigation file, old verification, numerical scan, or commit is changed.
