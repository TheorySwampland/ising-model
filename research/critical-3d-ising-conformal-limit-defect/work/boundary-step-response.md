# Boundary-step response of the folded twist

Research date: 2026-10-08. This note obtains an exact profile-transport identity and a quantitative integrated response to moving the boundary step of the folded straight twist. At depth \(r\), the available total response is bounded by the ordinary bulk propagator at distance \(2r+1\). It also computes the optimal expected number of changed allocation variables under a one-step line translation, with a logarithmic bound through transverse depth \(R\).

These are actual critical-model estimates. They do not prove the physical vector's second inverse-gap moment. The distinction is precise: the response is integrated over the softened boundary step, and the coupling estimate concerns the folded allocation variable, not the ratio of physical ground-state amplitudes.

The later [physical-color transport theorem](homogeneous-physical-color-transport.md) uses a majority-root coupling to lift ordered allocations to physical spins. For the homogeneous unit shift, it bounds the sum of both physical-spin relative entropies by \(O_{\beta,K,R}(\log(L+1))\) on a fixed-depth slice strip with transverse half-width \(L\), uniformly also in finite segment length and amplitude \(0\le\theta\le1\). The displayed depth dependence remains; uniform entropy bounds for the infinite strip and complete physical plane remain open.

## Folded specification

Use the half-space graph

\[
\mathcal H=\{(r,y,z):r\in\mathbb Z_{\ge0},\ y,z\in\mathbb Z\}
\]

from [replica-localization.md](replica-localization.md). There are two spins \(\sigma_a,\tau_a\) at each \(a\in\mathcal H\), with dimensionless intralayer coupling \(\beta=\beta_c\) and on-site rung coupling

\[
h^0_{r,y,z}=\beta\gamma_y\mathbf1_{r=0},
\qquad
\gamma_y=\begin{cases}+1,&y\le0,\\-1,&y\ge1.\end{cases}
\tag{1}
\]

The allocation variable is

\[
I_a=\mathbf1_{\{\sigma_a=\tau_a\}},\qquad
\alpha_a=2I_a-1=\sigma_a\tau_a.
\tag{2}
\]

For any deterministic rung field satisfying \(|h_a|\le\beta\), supported on \(r=0\), the unfolded graph is a nearest-neighbor cubic Ising model with all coupling magnitudes at most \(\beta_c\). The uniqueness and exhaustion theorem therefore supplies its canonical state. Denote its allocation marginal by \(\nu_h\).

In a finite free folded graph, the allocation weight is

\[
w_h(A)=Z_{A,2\beta}Z_{A^c,2\beta}
\exp\!\left(2\sum_{a\in A}h_a\right).
\tag{3}
\]

The first two factors obey the already proved FKG lattice condition, and the final factor is log-modular for every sign of \(h\). In particular, if \(h\le\widetilde h\), then

\[
\nu_h\preceq\nu_{\widetilde h}
\tag{4}
\]

in the coordinatewise order on allocations. For finite graphs this follows by varying the fields and using nonnegative covariances of increasing functions, or by the monotone heat-bath coupling. The inequality passes to the canonical infinite states by local convergence. This order statement applies to allocation variables; no positive association of the original frustrated spin variables is being asserted.

The parameter family of interest is

\[
h^u=h^0+2\beta u\,\mathbf1_{\{r=0,y=1\}},
\qquad 0\le u\le1.
\tag{5}
\]

At \(u=1\), the step in (1) has moved by one lattice unit in the \(y\) direction. At intermediate values only the rung at \((r,y)=(0,1)\), in every longitudinal slice, has been softened. Write \(\nu_u=\nu_{h^u}\). The path remains entirely within the proved coupling range.

## Exact step profile

Put

\[
m_r(y)=\nu_0(\alpha_{r,y,0}),
\qquad
g_r=G_c(2r+1,0,0),
\tag{6}
\]

where \(G_c\) is the prescribed critical bulk ferromagnetic spin correlation. Longitudinal translation makes the choice of slice 0 irrelevant. Field ordering and uniqueness imply

\[
m_r(y-1)\ge m_r(y),
\qquad
m_r(1-y)=-m_r(y),
\tag{7}
\]

\[
\lim_{y\to-\infty}m_r(y)=g_r,
\qquad
\lim_{y\to+\infty}m_r(y)=-g_r.
\tag{8}
\]

**Proof.** The field \(h^1\) is the translate \(h^0_{r,y-1,z}\), and satisfies \(h^1\ge h^0\). Translation of the canonical state and (4) give the first inequality. Reflection \(y\mapsto1-y\) changes the sign of every nonzero rung field. Reversing all \(\tau\) spins changes its sign back, preserves the intralayer interactions, and sends \(\alpha\) to \(-\alpha\); uniqueness proves the second identity.

For the limiting values, translate the observation point to the origin. As \(y\to-\infty\), the translated rung field stabilizes locally to \(+\beta\) on the whole boundary \(r=0\). These positive rungs glue the two ferromagnetic half-spaces into the homogeneous critical cubic model. The pair \(\sigma_{r,0,0},\tau_{r,0,0}\) becomes two bulk spins separated by \(2r+1\), so its product mean is \(g_r\). Local stability of canonical signed states proves the limit. The all-negative rung limit as \(y\to+\infty\) is changed into the all-positive model by reversing the entire \(\tau\) layer; its allocation mean is \(-g_r\). This proves (8). \(\square\)

Consequently the full transverse variation is exactly

\[
\boxed{\quad
d_r(y):=m_r(y-1)-m_r(y)\ge0,
\qquad
\sum_{y\in\mathbb Z}d_r(y)=2g_r.
\quad}
\tag{9}
\]

The series telescopes, with nonnegative terms, to the two limits in (8). Finite-box translated endpoints need not be related by a symmetry of the same box; translation is used only after taking the canonical local limit.

## Integrated plane susceptibility

For \(r\ge0\), define the nonnegative extended susceptibility

\[
\mathcal X_r(u)=
\sum_{y\in\mathbb Z}\sum_{z\in\mathbb Z}
\operatorname{Cov}_{\nu_u}
\big(\alpha_{r,y,0},\alpha_{0,1,z}\big).
\tag{10}
\]

Every covariance in (10) is nonnegative by allocation FKG. The theorem is

\[
\boxed{\quad
\int_0^1\mathcal X_r(u)\,du
\le\frac{g_r}{\beta}
\le\frac{K_{\rm IR}}{\beta(2r+1)}.
\quad}
\tag{11}
\]

This is a response bound at a specified distance from the branch plane, after summing the entire transverse and longitudinal plane of probe positions. Even an inverse-square bound throughout the \((y,z)\)-plane would leave that two-dimensional sum logarithmically divergent. The previously proved inverse-square estimate concerns the longitudinal vector channel, rather than this whole allocation plane.

**Proof with the limit order explicit.** In a finite free folded box, differentiating the field (5) gives

\[
\frac{d}{du}\nu_{u,\Lambda}(\alpha_{r,y,0})
=2\beta\sum_{z:(0,1,z)\in\Lambda}
\operatorname{Cov}_{\nu_{u,\Lambda}}
(\alpha_{r,y,0},\alpha_{0,1,z}).
\tag{12}
\]

The factor is \(2\beta\): the Gibbs exponent contains \(h_a\alpha_a\), and the varied rung coefficient has derivative \(2\beta\). For any fixed finite set of longitudinal source sites, its covariance sum is bounded above by the full sum in (12), because every omitted term is nonnegative. Integrate over \(u\in[0,1]\), then exhaust the folded graph. At each fixed \(u\), local convergence to the unique signed state holds; all fixed local covariances are bounded, so dominated convergence passes the finite partial sum through the \(u\)-integral. The two endpoint means converge to \(m_r(y-1)\) and \(m_r(y)\). Hence

\[
2\beta\int_0^1\sum_{z\in\mathbb Z}
\operatorname{Cov}_{\nu_u}
(\alpha_{r,y,0},\alpha_{0,1,z})\,du
\le d_r(y).
\tag{13}
\]

Monotone convergence gives the infinite \(z\) sum. Summing (13) over \(y\), applying Tonelli, and using (9) proves (11). The last bound uses the established bulk spatial infrared estimate. No uniform finite-width gap or differentiation of an infinite-volume expectation has been assumed. \(\square\)

The same argument works on any subinterval of \([0,1]\), with its actual endpoint profile difference on the right. An equality after the thermodynamic limit is not asserted: response mass may concentrate in the interpolation parameter or escape to increasingly long longitudinal scales. In particular (11) implies finiteness of \(\mathcal X_r(u)\) for almost every \(u\), simultaneously for all integer \(r\), but it does not bound \(\mathcal X_r(0)\).

A finite response measure makes this limitation precise. Write \(m_{r,u}(y)=\nu_u(\alpha_{r,y,0})\) and

\[
F_r(u)=\sum_{y\in\mathbb Z}[m_{r,u}(y)-m_r(y)].
\tag{13a}
\]

Field order bounds each summand between zero and \(d_r(y)\). The sum is therefore finite, continuous, and nondecreasing: local expectations depend continuously on the bounded coupling parameter by canonical-state uniqueness, and the summable majorant \(d_r\) passes this continuity through the sum. Its endpoint and reflection relations are

\[
F_r(0)=0,\quad F_r(1)=2g_r,\quad
F_r(1-u)=2g_r-F_r(u),\quad F_r(1/2)=g_r.
\tag{13b}
\]

For the symmetry, reflection \(y\mapsto2-y\) followed by reversal of the \(\tau\) layer maps the field \(h^u\) to \(h^{1-u}\). Thus \(m_{r,1-u}(y)=-m_{r,u}(2-y)\); use the original profile's antisymmetry in (7) and its total variation to obtain (13b). The same change of variables gives \(\mathcal X_r(1-u)=\mathcal X_r(u)\).

The interval version of (13) is exactly the measure domination

\[
2\beta\mathcal X_r(u)\,du\le dF_r(u).
\tag{13c}
\]

The finite Stieltjes measure on the right has no atoms, but it is not asserted to have a bounded density or to equal the covariance density on the left. This formulation does not remove the endpoint limitation.

This extends the previous single-row softened-seam estimate. At \(r=0,y=1\), the straight-state symmetry gives \(m_0(0)=a_\beta\), \(m_0(1)=-a_\beta\), where \(a_\beta=(\cosh(2\beta)-q)/\sinh(2\beta)\). Equation (13) then recovers the earlier coefficient \(a_\beta/\beta\) for the integrated row susceptibility. Equation (11) adds the complete sum over \(y\), at every depth \(r\), with the exact controlling bulk quantity \(g_r\).

The physical allocation component of the original vector is

\[
V_y(k)=\frac v2
\big(\alpha_{0,0,k}+\alpha_{0,1,k}\big),
\qquad v=\frac{\sinh(2\beta)}q.
\tag{14}
\]

Thus the response in (10) uses the same microscopic allocation variables as the vector. The path integration in (11), however, cannot be replaced by the value at the original endpoint in order to claim a new bound on \(\sum_n nC_V(n)\).

## Exact allocation transport cost

There exists a coupling \((A^0,A^1)\) of the complete infinite allocation fields \(\nu_0,\nu_1\) with \(A^0\subset A^1\) almost surely. For example, couple the finite allocations monotonically by common heat-bath uniforms and take a weak limit on the compact product of two configuration spaces. Coordinatewise order is closed, and each marginal has the unique prescribed local limit.

For every \(r,y,z\), monotonicity makes disagreement probability equal to the difference of the one-site means:

\[
\mathbb P(I^0_{r,y,z}\ne I^1_{r,y,z})
=\nu_1(I_{r,y,z})-\nu_0(I_{r,y,z})
=\frac12d_r(y).
\tag{15}
\]

Therefore

\[
\boxed{\quad
\mathbb E\sum_{y\in\mathbb Z}
\mathbf1_{\{I^0_{r,y,z}\ne I^1_{r,y,z}\}}=g_r.
\quad}
\tag{16}
\]

In particular, at every fixed depth and longitudinal slice, there are only finitely many allocation disagreements almost surely, and the probability of at least one is at most \(g_r\).

The expectation in (16) is not merely an upper bound from one convenient construction. Let \(w_r\ge0\) be any deterministic weights, and define the possibly infinite cost on one longitudinal slice by

\[
\mathcal C_w(A^0,A^1)
=\sum_{r\ge0}\sum_{y\in\mathbb Z}
w_r|I^1_{r,y,0}-I^0_{r,y,0}|.
\]

For every coupling, each coordinate's expected absolute difference is at least the absolute difference of its means. The monotone coupling attains this lower bound simultaneously at all coordinates. Tonelli therefore proves the exact optimal expected cost

\[
\boxed{\quad
\inf_{\text{couplings of }\nu_0,\nu_1}
\mathbb E\mathcal C_w
=\sum_{r\ge0}w_rg_r.
\quad}
\tag{17}
\]

The equality is valid as an identity of extended nonnegative numbers. This is a statement about the allocation variables in the specified fold. It is not a gauge-independent transportation distance between the physical spin fields, and gives no global Radon–Nikodym density for the two infinite defects.

Taking \(w_r=\mathbf1_{r\le R}\) yields the quantitative bound

\[
\mathbb E\mathcal C_{\le R}
=\sum_{r=0}^RG_c(2r+1,0,0)
\le K_{\rm IR}\left[1+\frac12\log(2R+1)\right].
\tag{18}
\]

For \(w_r=(1+r)^{-\delta}\), \(\delta>0\), the cost through all depths is finite:

\[
\mathbb E\mathcal C_w
\le K_{\rm IR}\sum_{r\ge0}(1+r)^{-1-\delta}
\le K_{\rm IR}(1+\delta^{-1}).
\tag{19}
\]

The same weighted bounds divided by \(\beta\) apply to the \(u\)-integrated sum of \(\mathcal X_r\), by (11). If desired, the monotone coupling can be chosen stationary under longitudinal translations by averaging its translates and taking a weak subsequential limit; the ordered marginals and the coordinate expectations remain unchanged.

## Relative entropy

The allocation coupling also controls the relative entropy of the translated laws on a transverse slice. Let

\[
D\subset\{(r,y,0):0\le r\le R,\ y\in\mathbb Z\}
\]

be finite, and write \(p_D=\nu_0|_D\), \(q_D=\nu_1|_D\). Both are strictly positive probabilities on \(\{0,1\}^D\). Define

\[
\operatorname{Ent}(p_D\mid q_D)
=\sum_\xi p_D(\xi)\log\frac{p_D(\xi)}{q_D(\xi)},
\qquad
\mathcal A(p_D,q_D)=\sum_\xi\sqrt{p_D(\xi)q_D(\xi)}.
\]

The following estimates are uniform in the finite \(y\) window:

\[
\boxed{\quad
\operatorname{Ent}(p_D\mid q_D)+\operatorname{Ent}(q_D\mid p_D)
\le24\beta\sum_{r=0}^Rg_r,
\quad}
\tag{19a}
\]

\[
\boxed{\quad
\mathcal A(p_D,q_D)
\ge\exp\!\left[-6\beta\sum_{r=0}^Rg_r\right]
\ge e^{-6\beta K_{\rm IR}}(2R+1)^{-3\beta K_{\rm IR}}.
\quad}
\tag{19b}
\]

**Proof.** Flip only \(\tau_a\) in the physical two-layer model. This toggles \(I_a\) and preserves every other allocation coordinate. The flipped spin has at most six nonzero incident interactions: at \(r=0\), at most five intralayer bonds and one rung; at \(r>0\), at most six intralayer bonds and no rung. Every dimensionless coupling has magnitude at most \(\beta\). The exponent of the Gibbs weight changes by at most \(12\beta\). Conditioning on any specified finite collection of other allocation coordinates and summing the paired spin weights therefore gives the uniform odds bound

\[
e^{-12\beta}
\le\frac{\nu_h(I_a=1\mid I_{D\setminus\{a\}}=\xi)}
{\nu_h(I_a=0\mid I_{D\setminus\{a\}}=\xi)}
\le e^{12\beta}.
\tag{19c}
\]

This proof applies first in every finite folded box, then passes to its local limit. It also shows strict positivity of every finite allocation assignment, with a lower bound depending only on its size. Marginalization does not cost another constant.

It follows that each single-coordinate change alters \(\log p_D\) or \(\log q_D\) by at most \(12\beta\). Thus \(f=\log p_D-\log q_D\) is \(24\beta\)-Lipschitz for Hamming distance. For any coupling \((X,Y)\) of \(p_D,q_D\),

\[
\begin{aligned}
\operatorname{Ent}(p_D\mid q_D)+\operatorname{Ent}(q_D\mid p_D)
&=\mathbb E[f(X)-f(Y)]\\
&\le24\beta\,\mathbb E\,d_{\rm H}(X,Y).
\end{aligned}
\]

Restricting the monotone coupling from (15) attains the minimal expected Hamming distance and gives

\[
\mathbb E\,d_{\rm H}(X,Y)
=\frac12\sum_{(r,y,0)\in D}d_r(y)
\le\sum_{r=0}^Rg_r.
\tag{19d}
\]

This proves (19a). Jensen's inequality applied to
\(\mathcal A=\mathbb E_{p_D}\exp[-\tfrac12\log(p_D/q_D)]\) gives
\(\operatorname{Ent}(p_D\mid q_D)\ge-2\log\mathcal A\). The same bound holds in the reverse direction. Adding them proves \(\mathcal A\ge\exp[-(\operatorname{Ent}(p_D\mid q_D)+\operatorname{Ent}(q_D\mid p_D))/4]\), and (19a) gives the first inequality of (19b). Equation (18) gives the second. \(\square\)

For each fixed finite \(R\), the estimates also pass to the entire infinite \(y\) strip in the slice \(z=0\). This passage uses growing finite allocation partitions, not an infinite-volume density assumed in advance. To see it, choose increasing finite windows exhausting the strip. Their likelihood ratios, viewed under the full restricted \(\nu_1\) law, form a mean-one nonnegative martingale. The uniform relative-entropy bound makes those ratios uniformly integrable, so they converge in \(L^1\) to a density for the restricted \(\nu_0\) law. Reversing the two laws gives mutual absolute continuity. The relative entropies converge through the finite partitions, and

\[
|\sqrt a-\sqrt b|^2\le|a-b|
\]

passes the affinity through the \(L^1\) density limit. Thus (19a)–(19b) hold for these infinite-strip allocation marginals as well.

This is an allocation statement. Coarse graining increases Hellinger affinity and decreases relative entropy: if full spin laws are mapped to their allocation marginals, their allocation affinity is at least their full-spin affinity. Therefore the lower bound (19b) does not lower-bound the full-spin or Perron-vector overlap. In particular it cannot replace the translated-ground-state factor in the vector Poisson problem. No width-uniform positive affinity through all depths is asserted; the proved lower bound is polynomial in \(R\).

## Consequence for the next estimate

The geometry supplies more information than a generic allocation FKG bound: the monotone step profile has a total variation fixed exactly by a bulk spin pair, and this controls a full plane of integrated response. Moving a whole straight line by one step can also be coupled with a logarithmic expected allocation cost through depth \(R\), with no growing partition-function denominator. The entropy corollary upgrades this to a logarithmic bound on the sum of allocation relative entropies and a polynomial lower bound on allocation affinity, uniformly in the transverse \(y\) window.

There is a sharp limitation to a proposed improvement based only on counting changed allocations. By (17), a coupling with finite expected unweighted cost through the entire cross-section exists if and only if

\[
\sum_{r\ge0}G_c(2r+1,0,0)<\infty.
\tag{20}
\]

The current bulk upper estimate leaves this series at a harmonic endpoint. The transport calculation cannot prove its finiteness from the same estimate. Equation (20) is an exact diagnosis of this coupling route, not an asserted equivalence with vector fidelity or the second vector inverse-gap moment.

The new bounds remain useful without resolving (20): (11), (18), and (19) are scale-dependent estimates for the actual folded line and its one-step translation. To return to the physical vector's weighted longitudinal sum, one still needs control at the original interpolation endpoint or a comparison from allocation transport to the corresponding ground-state amplitude. The path-integrated response and the ordered allocation coupling supply neither comparison automatically.

## Review and source

The argument uses the already reviewed finite allocation FKG theorem, critical canonical-state existence and local stability, and the bulk infrared bound from this unit. A delegated independent reviewer checked the field orientation, the glued ferromagnetic limits, the factor \(2\beta\), the finite-partial-sum limit order, the exact weighted coupling cost, and the continuous symmetric response measure in (13a)–(13c). Its final reading approved the original note and the physical vector normalization; two wording clarifications about the plane sum and depth parameter were incorporated. The later entropy and affinity corollary received a separate independent audit and constant cross-check, including the factor \(6\beta\), infinite-window mutual absolute continuity, and the direction of the coarse-graining inequalities. No new continuum hypothesis or external boundary critical exponent is assumed.
