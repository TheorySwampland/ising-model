# The same actual traceless tensor after conditional contact subtraction

Date: 2026-10-09. Unit Ising 3.3.10, fourth batch.
Author: /root/weyl_contact, following an integration proposal by /root.
Baseline: 3a3508a4335e81173eb42b3517cce6b2e4fddad2.
Status: TC1–TC27 independently reconstructed and approved by /root/exchange_stress; see [review-tensor-conditional-response.md](review-tensor-conditional-response.md). Exact new checks passed; author readback is complete and the manuscript is frozen.

This note extends the proved metric-field contact estimate to **the same full traceless tensor Q^0** obtained from the actual plaquette energy response. It does not replace that tensor by a different NN metric source. Conditional expectation over the even checkerboard spins produces an explicit, local retained tensor. The difference between the two tensors has vanishing insertions against every fixed overlapping Schwartz field product under the original field moments; a bounded joint-characteristic version is unconditional.

There are two new ingredients: a finite-short-lag extension of the ordinary reflection-slicing estimate, and the two-site Bernoulli contact identity for the even-even pairs in Q^0. The remaining tensor response stays in the explicit retained predictor. Neither a nonzero Ward amplitude nor vanishing of the calibrated loop residual is proved.

## 1. The exact tensor and its actual-position projection

Use the original critical free law μ=μ^f_{β_c}, β=β_c, and checkerboard sublattices E,O. Let Π denote conditional expectation given all odd-site spins, ν=μ|_O. Set
$$
m_u=\tanh\!\left(\beta\sum_{y\sim u}\sigma_y\right),\qquad
\tau_u=
\begin{cases}
m_u,&u\in E,\\
\sigma_u,&u\in O.
\end{cases}
\tag{TC1}
$$
The m_u formula also defines a local translate at every lattice u when a stationary observable family is needed. Only its even-center instances are O-measurable.

Recall the precise third-batch tensor:
$$
Q^0_{ii}(x)=\frac\beta2[1-\sigma_{x-e_i}\sigma_{x+e_i}],
$$
$$
Q^0_{ij}\!\left(x+\frac{e_i+e_j}2\right)
=\frac\beta2[\sigma_{x+e_i}\sigma_{x+e_j}
-\sigma_x\sigma_{x+e_i+e_j}],\quad i<j,\quad Q^0_{ji}=Q^0_{ij}.
\tag{TC2}
$$
For a fixed real smooth compact symmetric tensor profile E(z), with Σ_iE_{ii}(z)=0, let
$$
T_a^0(E)=\sum_{x,i}E_{ii}(ax)Q^0_{ii}(x)
+2\sum_{x,i<j}E_{ij}\!\left(a(x+(e_i+e_j)/2)\right)
Q^0_{ij}\!\left(x+(e_i+e_j)/2\right).
\tag{TC3}
$$
Here E denotes the continuum profile when it has indices, and the even sublattice when used as an index set. The factor two and the actual half-grid positions remain throughout.

Every spin pair in TC2 has distinct endpoints of the same checkerboard parity. Conditional independence of even spins therefore gives the exact local predictor
$$
\widehat Q^0_{ii}(x)=\frac\beta2[1-\tau_{x-e_i}\tau_{x+e_i}],
$$
$$
\widehat Q^0_{ij}\!\left(x+\frac{e_i+e_j}2\right)
=\frac\beta2[\tau_{x+e_i}\tau_{x+e_j}
-\tau_x\tau_{x+e_i+e_j}],
\qquad
\widehat T_a^0(E)=\Pi T_a^0(E).
\tag{TC4}
$$
The predictor is genuinely local in the old spins, with at most one extra NN collar, and is staggered by the retained parity. No full-lattice translation invariance of ν is assumed.

Write Φ_a(f)=b_aΣ_xσ_xf(ax), |b_a|≤1, and
$$
\epsilon_a=|b_a|a^{-3/2}\sqrt{\log(2/a)}+b_a^2a^{-3},
\qquad 0<a\le1.
\tag{TC5}
$$
For every fixed product F_a=Π_{r=1}^nΦ_a(f_r), with arbitrary overlapping Schwartz f_r and the corresponding uniform original moments M, the main conclusion is
$$
\boxed{
\left|\mu[(T_a^0(E)-\widehat T_a^0(E))F_a]\right|
\le C_{E,\mathbf f,n,M}\epsilon_a.
}
\tag{TC6}
$$
For every bounded measurable O-record multiplier |H_a|≤1, without M,
$$
\boxed{
\left|\mu[(T_a^0(E)-\widehat T_a^0(E))
H_ae^{i\Phi_a(f)}]\right|
\le C_{E,f}\epsilon_a.
}
\tag{TC7}
$$
All finite joint characteristic functions are included by fixed real linear combinations of tests. At b_a=c a^{3−Δ}, 1/2<Δ<1, both errors vanish. These statements also hold uniformly for smooth profile families with a common compact support, bounded fixed derivatives, and exact zero diagonal trace at the sampled vertices, as needed for the discrete strains below.

## 2. Ordinary slicing when only the long lags have a sign

Let X_n be a stationary finite real vector sequence with covariance matrices C_n=C_{−n}=C_n^T. Suppose C_n≼0 for n≥N_0, where N_0≥1 is fixed. Then
$$
-C_0\preceq C_n\preceq C_0\quad(1\le n<N_0),
$$
$$
\sum_{n\ge N_0}(-C_n)
\preceq\frac{2N_0-1}{2}C_0.
\tag{TC8}
$$
The first inequality is ordinary Cauchy–Schwarz for each scalar b^TX_n, not an RP statement. For the second, Fejér variance positivity yields
$$
2\sum_{n=N_0}^{L-1}(1-n/L)(-C_n)
\preceq C_0+2\sum_{n=1}^{N_0-1}(1-n/L)C_n
\preceq(2N_0-1)C_0
$$
for L≥N_0. Retain any fixed finite tail sum and let L→∞. Positive semidefiniteness then gives TC8. Finite matrix trace bounds the sum of tail norms, so the Fourier series is absolutely convergent. Its ordinary covariance multiplier satisfies
$$
0\preceq\mathcal C(t)\preceq2(2N_0-1)C_0.
\tag{TC9}
$$
Indeed both the finite short-lag part and the tail are bounded above using TC8 and |cos(nt)|≤1. Consequently
$$
\operatorname{Var}\sum_n b_n^TX_n
\le 2(2N_0-1)\sum_n b_n^TC_0b_n
\tag{TC10}
$$
for arbitrary different finite tangential arrays b_n, with no dimension factor.

The following application retains all short-lag contacts, rather than discarding them. A fixed-width spin-odd local source with two reflection-odd directions has this estimate in each direction as soon as the separated support lies in the appropriate closed half-space. Two applications of TC10 leave a one-dimensional line. The ordinary all-even-spin pairing inequality forces a cross-group two-point factor between the two odd local clusters; the critical G(z)≤C/(1+|z|) bound gives an O((1+|n|)^{-1}) line kernel. Thus for coefficient support in a cube of diameter O(R),
$$
\operatorname{Var}_\mu\sum_x c_xg_x
\le C_g\log(2+R)\sum_x|c_x|^2.
\tag{TC11}
$$
For diagonal directions the two index-two cosets are combined as in the preceding diagonal theorem. Constants depend on the fixed local support and reflection lag, not the growing source diameter.

The symmetry-free bound for any fixed finite-range spin-odd p is likewise
$$
\operatorname{Var}_\mu\sum_x c_xp_x
\le C_pR^2\sum_x|c_x|^2.
\tag{TC12}
$$
It follows directly from the three-dimensional Schur sum of the same 1/(1+|x−y|) bound. Both estimates are on the full μ translation family. Restriction of coefficients to even anchors is permitted; its O-measurable sum then has the same L² norm under ν. A finite fixed Walsh basis handles arbitrary spatially varying bounded coefficients.

## 3. Decomposing the exact same-parity pair source

The trace condition cancels the diagonal constants in TC3 at every vertex. Thus T_a^0(E) is a finite sum Σ_{\{u,v\}}k_{a,\{u,v\}}σ_uσ_v over same-parity pairs. Odd-odd terms are Π-measurable. With η_u=σ_u−m_u for even u,
$$
\sigma_u\sigma_v-m_um_v
=m_v\eta_u+m_u\eta_v+\eta_u\eta_v
\qquad(u,v\in E,\ u\ne v).
$$
Consequently
$$
I_a^T:=T_a^0(E)-\widehat T_a^0(E)=I_{1,a}+I_{2,a},
$$
$$
I_{1,a}=\sum_{u\in E}\eta_uL_{a,u},\quad
L_{a,u}=\sum_{v\in E}k_{a,\{u,v\}}m_v,\qquad
I_{2,a}=\sum_{\{u,v\}\subset E}k_{a,\{u,v\}}\eta_u\eta_v.
\tag{TC13}
$$
Every unordered pair is counted once in I_2; its two one-site terms appear once each in I_1. The degree and range of this pair graph are fixed, its coefficients bounded, and only O(a^{-3}) pairs meet the profile support.

The exact even-endpoint coefficients, useful for checking all tensor factors, are
$$
k_{a,\{u,u+2e_i\}}
=-\frac\beta2 E_{ii}(a(u+e_i)),
\tag{TC14}
$$
and, for i<j,
$$
\begin{aligned}
k_{a,\{u,u+e_i+e_j\}}
&=-\beta E_{ij}(a(u+(e_i+e_j)/2)),\\
k_{a,\{u,u+e_i-e_j\}}
&=+\beta E_{ij}(a(u+(e_i-e_j)/2)).
\end{aligned}
\tag{TC15}
$$
The reverse directions use the same unordered coefficient. The minus sign in the first off-diagonal coefficient comes from Q^0_{ij}=−βQ_{ij}/2; full tensor contraction doubles it. There is no extra one-half in TC15.

## 4. The one-field contact is still a small signed source

Set v_u=1−m_u². Define local translates at every lattice u:
$$
G^{\mathrm{off}}_{ij,u}
=v_u[m_{u+e_i+e_j}+m_{u-e_i-e_j}
-m_{u+e_i-e_j}-m_{u-e_i+e_j}],
$$
$$
G^{\mathrm{diag}}_{ij,u}
=v_u[m_{u+2e_i}+m_{u-2e_i}
-m_{u+2e_j}-m_{u-2e_j}].
\tag{TC16}
$$
Both are odd under global spin reversal.

For G^off, reflection of coordinate i or j about the anchor changes its sign. Its complete spin support has coordinate-i and coordinate-j widths at most two. In the coordinate normal sequence, reflection in the plane z_i=n/2 sends the n-th translate to minus the zero-th; the minimum endpoint coordinate n−2 is at least n/2 for n≥4. Thus N_0=4 is sufficient, including the shared-plane case at n=4. Coordinate site and bond RP cover respectively the even and odd n. The slice factor from TC10 is 14 in each direction.

For G^diag, both diagonal site reflections with normals e_i−e_j and e_i+e_j exchange the two axis terms and change the sign. The complete support has projected widths at most three. On each coset r+Z(e_i−e_j)+Z(e_i+e_j)+Ze_k, normal translation increases the projection by two. The midpoint plane at projection (e_i−e_j)·r+n has all endpoints of the n-th layer on its closed positive side when 2n−3≥n, hence n≥3. Thus N_0=3 suffices in each diagonal direction; the slice factors are 10 and 10, followed by the ordinary two-coset factor two. These safe lags need not be optimal.

The full one-field coefficient from TC13, keeping the true positions TC14–TC15, has the decomposition
$$
v_uL_{a,u}
=-\frac\beta2[E_{11}(au)G^{\mathrm{diag}}_{13,u}
+E_{22}(au)G^{\mathrm{diag}}_{23,u}]
-\beta\sum_{i<j}E_{ij}(au)G^{\mathrm{off}}_{ij,u}
+r_{a,u}.
\tag{TC17}
$$
For the diagonal terms this uses Σ_iE_{ii}(au)=0. The remainder is a sum of fixed finite-range spin-odd functions with coefficient differences O(a), arising from the shifts ±e_i or ±(e_i±e_j)/2 in TC14–TC15. Smoothness is used only to bound these actual differences; they have not been set to zero.

The same mechanism as for the NN metric contact now applies to this precise tensor:
TC11 pays the five main terms, and TC12 pays the O(a) coefficient remainder. The latter has squared coefficient norm O(a²a^{-3}) and costs R²=O(a^{-2}), hence variance O(a^{-3}). Therefore for every fixed Schwartz f,
$$
\boxed{
\left\|b_a\sum_{u\in E}f(au)v_uL_{a,u}\right\|_2
\le C_{E,f}|b_a|a^{-3/2}\sqrt{\log(2/a)}.
}
\tag{TC18}
$$
The m_u neighborhoods enlarge the support but do not alter the power of a. The finite-long-lag argument above is what makes this assertion legitimate for these wider local functions.

## 5. Exact single and double Bernoulli contacts

For a function F of all spins, conditional integration over one even spin gives
$$
\mu[\eta_uL_{a,u}F]
=\mu\!\left[v_uL_{a,u}\frac{\sigma_u}{2}
(F-F\circ\mathrm{flip}_u)\right],
\tag{TC19}
$$
because L_{a,u} and v_u are O-measurable. For a field product, the exact single-flip expansion has coefficient
(−1)^{|J|+1}2^{|J|−1}b_a^{|J|}σ_u^{|J|+1}.
Its |J|=1 sum is TC18 paired with the remaining field product. The other terms total O(b_a²a^{-3}), using the fixed number of neighbors, bounded coefficients, |b_a|≤1 and M. Thus I_1 has the TC6 error.

For an even-even pair, conditional independence gives the double identity
$$
\mu[\eta_u\eta_vF]
=\mu\!\left[
v_uv_v\,\frac{\sigma_u\sigma_v}{4}
(1-\mathrm{flip}_u)(1-\mathrm{flip}_v)F
\right].
\tag{TC20}
$$
This has no zero- or one-field contact. More explicitly, for F_a=Π_rΦ_a(f_r), the terms are indexed by two disjoint, nonempty source subsets J,K:
$$
\begin{split}
\mu[\eta_u\eta_vF_a]
={}&\sum_{\substack{J,K\ne\varnothing\\J\cap K=\varnothing}}
(-1)^{|J|+|K|}2^{|J|+|K|-2}b_a^{|J|+|K|}\\
&\times\mu\!\left[
v_uv_v\,\sigma_u^{|J|+1}\sigma_v^{|K|+1}
\prod_{r\in J}f_r(au)\prod_{r\in K}f_r(av)
\prod_{r\notin J\cup K}\Phi_a(f_r)\right].
\end{split}
\tag{TC21}
$$
Each linear field factor can be changed at u or at v, but not twice in the same product term; this is why J,K are disjoint. The minimal total order is two, with positive coefficient b_a². The formula includes repeated test functions and arbitrary spatial overlap.

There are O(a^{-3}) even-even pairs. Local factors in TC21 are bounded and remaining field moments are controlled by M. It follows that
$$
|\mu(I_{2,a}F_a)|\le C b_a^2a^{-3}.
\tag{TC22}
$$
Together with TC18–TC19 this proves TC6.

For the characteristic function and any |H_a(O)|≤1, a single flip gives its leading coefficient i b_af(au), with quadratic error, so
$$
\mu[I_{1,a}H_ae^{i\Phi_a(f)}]
=i\mu\!\left[
H_ae^{i\Phi_a(f)}
b_a\sum_{u\in E}f(au)v_uL_{a,u}\right]
+O(b_a^2a^{-3}).
$$
For a double flip,
$$
(1-\mathrm{flip}_u)(1-\mathrm{flip}_v)e^{i\Phi_a(f)}
=e^{i\Phi_a(f)}
(1-e^{-2ib_af(au)\sigma_u})(1-e^{-2ib_af(av)\sigma_v}).
$$
Its modulus is at most 4b_a²|f(au)f(av)|. TC20 and the pair count give the same quadratic remainder for I_2, without moments. The leading multiplier has modulus at most one, so TC18 proves TC7.

These are identities in the original conditional product kernel. They can first be obtained with finite source truncations and interior supports in free boxes, then passed at fixed a to the prescribed infinite free law. Schwartz sums have deterministic absolutely convergent tails at fixed a. General bounded O-multipliers are included by conditional expectation, with no unsupported convergence assertion for non-cylinder observables.

## 6. Retained tensor estimates and the actual calibrated loop residual

The ordinary traceless tensor variance from the previous batch is preserved, directly by the L² contraction of Π:
$$
\|\widehat T_a^0(E)\|_2
\le\|T_a^0(E)\|_2\le C\|E\|_{\ell^2}.
\tag{TC23}
$$
The norm on the right uses actual component positions and the full symmetric contraction. For the previously defined divergence-free v_h and the corresponding exact discrete strain e^a[h],
$$
\|\widehat T_a^0(e^a[h])-\widehat T_a^0(e(v_h))\|_2
\le C_h\sqrt a.
\tag{TC24}
$$
These are ordinary probability norms. No stronger OS spectral budget is claimed, and the projection is not asserted to supply a missing stress normalization.

For a fixed finite amplitude Z define the already specified calibrated residual
$$
\mathcal R_a^Z(h)=\mathcal N_a(h)-(1-Z)T_a^0(e(v_h)),
$$
and the explicit predicted-tensor expression
$$
\widehat{\mathcal R}_a^Z(h)
=\mathcal A_a(h)+Z\widehat T_a^0(e(v_h)).
\tag{TC25}
$$
The actual third-batch identity is N_a=A_a+T_a^0(e^a[h]). Thus
$$
\mathcal R_a^Z-\widehat{\mathcal R}_a^Z
=[T_a^0(e^a[h])-T_a^0(e(v_h))]
+Z[T_a^0(e(v_h))-\widehat T_a^0(e(v_h))].
\tag{TC26}
$$
In particular the first coefficient is one, not 1−Z, after expressing the retained tensor at the continuous strain. The existing O(sqrt(a)) estimate and TC6 imply
$$
|\mu[(\mathcal R_a^Z-\widehat{\mathcal R}_a^Z)F_a]|
\le C_{h,Z,\mathbf f,M}[\sqrt a+|Z|\epsilon_a].
\tag{TC27}
$$
The same bound holds unconditionally with F_a replaced by H_a(O)e^{iΦ_a(f)}, |H_a|≤1, by TC7 and the L² strain estimate.

This moves the microscopic innovation of the **same Q^0** out of the fixed-field response. The remaining object is still the actual loop RN source A_a together with a fully specified retained tensor, not an unknown stress or a relabeled zero. In the polynomial setting, the known A_a+P_a source matching also permits the equivalent remaining comparison P_a(v_h)−Z\widehat T_a^0(e(v_h)), with its previously paid matching error. Existence or nonzero value of a common Z, vanishing of the remaining response, the scalar trace and SCT gluing remain open.

## 7. Sources, independent-review targets and checks

The intended model and all-mesh/moment/conformal target are unchanged. AGENTS, ENTRY and both complete inputs were read for this fourth batch. This addition does not modify the frozen metric-field-response manuscript or other branches.

Sources within the unit:
- [loop-action-response.md](loop-action-response.md), L17–L25, and its review: the actual Q^0, its coefficient/position convention, the exact loop identity and strain replacement.
- [diagonal-shear-variance.md](diagonal-shear-variance.md), D11–D12 and its independent review: the full ordinary traceless variance bound.
- [metric-field-response.md](metric-field-response.md), MF8–MF9 and its independent review: the odd-local-function pairing/Schur argument. The needed finite-width reflection extension is proved separately in TC8–TC11 rather than applying the width-one result outside its support hypotheses.
- [moment-transfer.md](moment-transfer.md), §3, for the finite random-current pairing proof; the actual critical inverse-distance upper bound has the primary-source scope recorded in those earlier reviews. No hypothetical scaling exponent is used in TC11–TC12.

The new [checker](../check/tensor_conditional_response.py) ran successfully with exact Fraction [output](../check/tensor_conditional_response.json). It verifies only the tensor coefficient factors, actual spin support and reflection characters, and exact single/double conditional contact algebra: 486 true-position pair coefficients, all six polarized stencil geometries, 1024 conditional pair projections, 4096 pointwise decompositions and 128 double-contact expansions. It does not prove the infinite-volume reflection estimate or the field limit.

The completed [independent review](review-tensor-conditional-response.md) reconstructs TC8's finite short-lag cost; safe lags 4 and 3 for the complete m-neighborhood support; −β versus −β/2 in TC17; actual half-grid sampling and the O(a) remainder; double-IBP subset disjointness; and the coefficient of the strain difference in TC26. The estimates control fixed mixed spin fields, not ordinary disappearance of the contact random variable.

