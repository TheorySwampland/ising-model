# An actual deletion-budget payment for vacuum-side NS query information

Ising 3.3.1, P28. Authors: p28_native (the continuing p26_native contributor), with root's one-vertex extension, growing-detour corollary and author-side algebra check credited in Section 8. Complete author manuscript for independent review. P27 and all canonical/peer files remain read-only.

This note pays a specified part of the original predictable information cost by the **same actual ordinary NS variance loss**. If the queried first-color component has no residual sources, the full Gaussian target-pair sum is controlled by the ordinary query covariance decrement. A genuine one-vertex separation extends the payment to targets on a source-free query side even when real residual charges remain on the other side. Short actual detours cost at most an explicit constant times delta. Charged and long-detour contributions remain visible; no upper bound for the whole successful-prefix cost or positive amplitude is claimed.

## 1. Unchanged experiment and the part to be estimated

Retain the original IH/IP experiment. At a fixed real R,
\[
w_R(z)=e^{-|z|^2/(2R^2)},\quad
V=\langle M_{w_R}^2\rangle,\quad
\pi(a,b)=w_aw_bG_{ab}/V,\quad
P=\mu(d\beta)\pi(dx,dy),
\tag{VQ1}
\]
where mu is the ordinary original sourced-plus-vacuum NS law with its ordered generating marks (a,b). The target pair is independent of the complete ordinary record. All four labels and repeated marks are retained, and only boundaries use symmetric difference.

Write H_k for the actual remaining graph after k ordinary queries, A_k=S_{1,k} for its feasible first-color residual source, e_k=u_kv_k for its predictable next edge, and tau for ordinary completion. The full source coefficients remain after edge deletion. Put
\[
\Delta_k=V_{H_k}(w_R)-V_{H_k\setminus e_k}(w_R)\ge0 .
\]
The already paid ordinary loss budget is
\[
\frac1V E_\mu\sum_{k<\tau}\Delta_k
=E_\mu[1-V_{H_\tau}(w_R)/V]=l_R\le\delta_R.
\tag{VQ2}
\]
This identity requires no finite mean query count.

For the target pair, T=T(x,y) is IH's stop before its first separating query or at ordinary completion. At k<T,
\[
r_k^{xy}=\frac{g_{H_k}(A_k\triangle x\triangle y)}
                 {g_{H_k}(A_k)},\quad
p_k=P(\eta_1(e_k)=1\mid\mathcal F_k),\quad
\widehat p_k^{xy}=P_{H_k}^{A_k\triangle x\triangle y}(\eta(e_k)=1),
\]
and \(d_k^{xy}=d_{\rm Ber}(\widehat p_k^{xy}\Vert p_k)\). The original predictable cost is
\[
\mathcal C_R
=E_P\sum_{k<T}\frac{r_k^{xy}}{G_{xy}}d_k^{xy}.
\tag{VQ3}
\]
The hat is the unconditioned feasible changed-source one-step law; it is not the next-step kernel after conditioning on future success.

Only nonbridge queries can contribute, as proved in IH/AD. For such an edge let
\[
H=H_k,\quad H'=H\setminus e,\quad
p_e^0=\frac{tG_{H'}(u,v)}{1+tG_{H'}(u,v)},\qquad
t=\tanh\beta_c.
\tag{VQ4}
\]
This is the actual vacuum parity probability for e in H, not generally the original p_k when A_k is charged in the relevant part of H. It lies strictly between zero and one because a nonbridge has an actual finite alternate path.

All local calculations are first made on finite connected free graphs with the same positive coupling, then on actual finite-edge-deleted critical graphs. Their passage and the source sums are justified in Section 7.

## 2. A query component with empty first-color residual source

Let C be the connected component of H containing e. Suppose
\[
A_k\cap C=\varnothing.
\tag{VQ5}
\]
There may be arbitrary feasible first-color charges in other components; no global empty-source assumption is made. Conditional on this actual prefix, component factorization makes the first-color parity law in C exactly vacuum. Hence p_k=p_e^0.

If both targets lie in C, the same factorization cancels all other source normalizers and gives
\[
r_k^{xy}=G_H(x,y).
\tag{VQ6}
\]
If both lie in another component, their source change leaves the e marginal unchanged, so d_k^{xy}=0. If they are already in distinct H components, they have previously been separated, k<T is false, and their information contribution is defined to be zero. Both G_H(x,y) and G_H'(x,y) are then zero.

We prove an exact local identity for targets in C. Write
\[
s=G_{H'}(u,v),\quad a=G_{H'}(x,y),\quad
b=g_{H'}(x\triangle y\triangle u\triangle v).
\]
Adding the single edge to the free spin law multiplies its density by
\((1+t\sigma_u\sigma_v)/(1+ts)\). Therefore
\[
G_H(x,y)=\frac{a+tb}{1+ts},\quad
p_k=\frac{ts}{1+ts},\quad
\widehat p_k^{xy}=\frac{tb}{a+tb}.
\tag{VQ7}
\]
All required denominators are positive. GKS gives b>=as, including all coincidences, so \(\widehat p_k^{xy}\ge p_k\). Direct subtraction proves
\[
\boxed{\quad
r_k^{xy}(\widehat p_k^{xy}-p_k)
=(1-p_k)[G_H(x,y)-G_{H'}(x,y)]\ge0.
\quad}
\tag{VQ8}
\]
The direction is material. For x=y the two sides vanish.

For \(0<p<1\) and \(p\le q\le1\), convexity of \(q\mapsto d_{\rm Ber}(q\Vert p)\) on [p,1] bounds it by the chord joining its values at p and 1:
\[
d_{\rm Ber}(q\Vert p)
\le\frac{q-p}{1-p}\log(1/p).
\tag{VQ9}
\]
Using VQ8 cancels the exact factor 1-p and yields
\[
\boxed{\quad
r_k^{xy}d_k^{xy}
\le \log(1/p_e^0)\,[G_H(x,y)-G_{H'}(x,y)].
\quad}
\tag{VQ10}
\]
This pays the source-inserted likelihood by a genuine ordinary covariance decrement, on this specified part of the actual experiment. It does not reset a charged residual law to vacuum.

For all targets, with zero information assigned outside k<T as above, VQ10 remains a valid inequality under VQ5. Indeed pairs in a different component have both covariance decrement and local information zero. Cross-component pairs also have both covariances zero. Since e is a nonbridge, it makes no new component split; every pair currently connected was connected at every earlier prefix and remains connected after this query. Thus the k<T selection does not discard any target pair carrying a nonzero covariance decrement.

Consequently the full Gaussian sum has the exact covariance account
\[
\sum_{x,y}w_xw_y[G_H(x,y)-G_{H'}(x,y)]=\Delta_k,
\tag{VQ11}
\]
and the information sum is at most \(\log(1/p_e^0)\Delta_k\). VQ11 is an equality for the full target sum, whereas VQ10 is generally a strict inequality.

## 3. Source-free query sides behind one actual separating vertex

Here is root's proposed extension, with the source at the separating vertex checked explicitly.

Suppose the actual query component C has connected subgraphs H_0,H_1 with
\[
C=H_0\cup H_1,\qquad V(H_0)\cap V(H_1)=\{z\},
\]
with disjoint edge sets and no other cross-side edges, and suppose
\[
e\in E(H_0),\qquad x,y\in V(H_0),\qquad
(A_k\cap C)\cap(V(H_0)\setminus\{z\})=\varnothing.
\tag{VQ12}
\]
The first residual source may contain z. It may have any feasible charges on the other side. We require no infinite block decomposition.

Put A=A_k cap C. Feasibility makes |A| even, and VQ12 places all of A in H_1. Projecting a parity configuration onto H_0, every vertex other than z has even boundary; the parity sum of a boundary over that side is even, forcing zero boundary at z as well. Thus the projected first-color boundary on H_0 is empty. The boundary on H_1 is exactly A, including its actual z occurrence. After toggling x,y, the H_0 boundary is x triangle y and the H_1 boundary stays A. This also holds when one target is z: the two projected z parities combine by symmetric difference to the correct global source.

Positive parity weights factor across the two edge sets. Their source normalizers therefore give
\[
g_C(A)=g_{H_1}(A),\qquad
g_C(A\triangle x\triangle y)
 =g_{H_1}(A)G_{H_0}(x,y).
\tag{VQ13}
\]
The corresponding vacuum two-point identity is
\(G_C(x,y)=G_{H_0}(x,y)\). Equivalently, given sigma_z, the two sides are independent, and each relevant even spin observable has a conditional expectation independent of the sign of sigma_z.

For a nonbridge e of C, every simple alternate u-v path stays in H_0: an excursion into H_1 would have to leave and return through z. Hence e is a nonbridge in H_0, and the same factorization holds after its deletion. The first-color e marginal is the vacuum e marginal in H_0, which equals the vacuum e marginal in H itself. Thus
\[
p_k=p_e^0,\qquad
r_k^{xy}=G_H(x,y)=G_{H_0}(x,y),
\]
and VQ7–10 hold unchanged.

A whole component satisfying VQ5 is included by taking H_0=C and H_1={z}. More generally VQ12 certifies only specified target pairs on the source-free query side. Summing over such a target subset gives **at most** the full decrement in VQ11, not equality. Multiple certificates for the same target pair must not be counted repeatedly.

Let \(\mathsf V_k(x,y)\) be the indicator that at this actual nonbridge prefix there exists a certificate VQ12. It is a single yes/no condition. All histories are countable; a fixed enumeration of vertices and partitions of the components after removing z can choose one certificate if needed. This is measurable from the current graph, sources and targets, without future information. No auxiliary current or new query is used.

## 4. Genuine cumulative payments

Let B_R be any initial four-mark event, including a fixed macroscopic separated sector. For a predictable graph restriction A_k^{cut} in {0,1}, independent of the target pair, define the restricted cost
\[
\mathcal C_R^{\mathsf V}(B_R;A^{cut})
=E_P\mathbf1_{\{U\in B_R\}}
 \sum_{k<T}\frac{r_k^{xy}}{G_{xy}}d_k^{xy}
 \mathbf1_{\{e_k\ {\rm nonbridge}\}}\mathsf V_k(x,y)A_k^{cut}.
\tag{VQ14}
\]
The superscript is just the restriction of the same original C_R, not a new source experiment.

Use the original independent target-pair weight \(w_xw_yG_{xy}/V\). It cancels the displayed original G_xy denominator, with no changed initial prior. VQ10, nonnegativity and VQ11 yield
\[
\boxed{\quad
\mathcal C_R^{\mathsf V}(B_R;A^{cut})
\le \frac1V E_\mu\sum_{\substack{k<\tau\\e_k\ {\rm nonbridge}}}
 A_k^{cut}\log(1/p_{e_k}^0)\Delta_k .
\quad}
\tag{VQ15}
\]
The initial sector can depend on all four labels. Dropping its indicator and restricting to certified target pairs only reduce the nonnegative target sum. This is why VQ15 remains valid for that sector; no claim of exact full-target equality after sector restriction is made.

For a deterministic \(0<\varepsilon<1\), take
\(A_k^{cut}=\mathbf1_{\{p_{e_k}^0\ge\varepsilon\}}\). The actual ordinary loss budget now proves
\[
\boxed{\quad
\mathcal C_R^{\mathsf V}(B_R;p^0\ge\varepsilon)
\le l_R\log(1/\varepsilon)
\le\delta_R\log(1/\varepsilon).
\quad}
\tag{VQ16}
\]
This is a real upper bound for an original source-weighted information contribution, with all feasible charges and original generating-record weights retained.

There is an explicit geometric version. Let ell_e be the shortest actual u-v path length in H_k minus e. For a nonbridge it is finite. Path GKS on this surviving path gives \(G_{H_k\setminus e}(u,v)\ge t^{\ell_e}\). Therefore
\[
p_e^0\ge\frac{t^{\ell_e+1}}{1+t^{\ell_e+1}},\qquad
\log(1/p_e^0)\le\log(1+t^{-(\ell_e+1)}).
\tag{VQ17}
\]
For every deterministic real cutoff D>=1,
\[
\boxed{\quad
\mathcal C_R^{\mathsf V}(B_R;\ell_e\le D)
\le \log(1+t^{-(D+1)})\,l_R
\le \log(1+t^{-(D+1)})\,\delta_R .
\quad}
\tag{VQ18}
\]
This is the promised \(O_D(\delta_R)\) payment. An undeleted plaquette has ell_e=3 on the cubic lattice, so its coefficient is at most \(\log(1+t^{-4})\). A plaquette in the original lattice with another previously queried edge is not an available alternate path.

The estimates are pointwise in the deterministic radius and cutoff. Since
\(\log(1+t^{-(D+1)})\le\log2+(D+1)\log(1/t)\), they also permit growing D_R after constructing the fixed-R law. If \(\delta_R D_R\to0\), the paid contribution vanishes. For example \(D_R=\delta_R^{-1/2}\) gives \(O(\sqrt{\delta_R})\) on a branch with positive deficit tending to zero. Likewise the choice \(\varepsilon_R=\delta_R^a\), for any fixed a>0, gives the explicit bound \(a\delta_R\log(1/\delta_R)\). These are direct substitutions in proved inequalities, not an exchange of an unproved uniform outer-volume limit.

Root observed that the same explicit constant pays a much larger sector at the scale relevant to the information obstruction. For \(0<\delta_R<1\), put
\(J_R=\log(1/\delta_R)\) and choose the deterministic cutoff
\(D_R=\lceil1/\delta_R\rceil\). Because VQ18 holds for every fixed real R and every finite D before any large-R limit, it gives
\[
\mathcal C_R^{\mathsf V}(B_R;\ell_e\le D_R)
\le \log(1/t)+\delta_R[2\log(1/t)+\log2].
\tag{VQ18a}
\]
More generally, for any fixed \(0\le\alpha<1\), choose
\(D_R=\lceil J_R^\alpha/\delta_R\rceil\). Then
\[
\mathcal C_R^{\mathsf V}(B_R;\ell_e\le D_R)
\le J_R^\alpha\log(1/t)
       +\delta_R[2\log(1/t)+\log2]
=o(J_R)
\tag{VQ18b}
\]
along any branch with \(\delta_R\downarrow0\). The upper bounds themselves require no H hypothesis; H is needed only when comparing them to the necessary logarithmic information below. These are actual detour cutoffs in the NS graph, with no relation to the separate plane challenger's fixed L. They enlarge the paid query sector and do not estimate its complement. If delta_R=0 at a fixed scale, VQ18 already makes every finite-cutoff certified contribution zero; monotone convergence in D then makes the entire certified nonbridge contribution zero, without defining 1/delta_R.

## 5. The remainder is explicit and remains unbounded

The certified short-detour contribution is a nonnegative subset of C_R. Define the complementary cost directly as the sum over all other queries/targets, so
\[
\mathcal C_R(B_R)
=\mathcal C_R^{\mathsf V}(B_R;\ell_e\le D)
 +\mathcal C_R^{\rm rem}(B_R;D)
\]
also for extended expectations. This definition does not subtract two infinite numbers. The remainder includes charged query regions with no certificate for the targets and the certified long-detour queries.

For the latter, VQ15 gives a concrete upper functional,
\[
\frac1V E_\mu\sum_{\substack{k<\tau\\e_k\ {\rm nonbridge}}}
 \mathbf1_{\{\ell_{e_k}>D\}}\Delta_k\log(1/p_{e_k}^0).
\tag{VQ19}
\]
The finite measure \(\nu_R(d\beta,k)=\mu(d\beta)\Delta_k/V\) has total mass l_R, but that fact does not control its logarithmic moment in VQ19. For a probability threshold epsilon the corresponding tail can be written as
\[
\int_{\{p^0<\varepsilon\}}\log(1/p^0)\,d\nu_R
=\log(1/\varepsilon)\nu_R\{p^0<\varepsilon\}
 +\int_{\log(1/\varepsilon)}^\infty
       \nu_R\{p^0<e^{-s}\}\,ds ,
\tag{VQ20}
\]
with the nonbridge restriction included in both measures. Tonelli proves this identity, allowing infinity. Paying only the total mass by delta leaves the last integral unpaid. Fixed original coupling and degree do not supply a uniform lower bound for \(G_{H_k\setminus e_k}(u_k,v_k)\) in these actually deleted graphs.

The target restriction in VQ12 is also substantive. Suppose x lies strictly in H_0 and y strictly in H_1, with the same actual source A contained in H_1. Then the exact factorization is instead
\[
r_k^{xy}
=G_{H_0}(x,z)
 \frac{g_{H_1}(A\triangle y\triangle z)}{g_{H_1}(A)}.
\tag{VQ21}
\]
The changed first-side source is now x triangle z. Repeating VQ8 on that side gives
\[
r_k^{xy}(\widehat p_k^{xy}-p_k)
=(1-p_k)
 \frac{g_{H_1}(A\triangle y\triangle z)}{g_{H_1}(A)}
 [G_{H_0}(x,z)-G_{H_0\setminus e}(x,z)] .
\tag{VQ22}
\]
The ordinary covariance decrement is
\[
G_H(x,y)-G_{H'}(x,y)
=G_{H_1}(z,y)
 [G_{H_0}(x,z)-G_{H_0\setminus e}(x,z)] .
\tag{VQ23}
\]
Thus the missing upper factor is precisely
\[
\frac{g_{H_1}(A\triangle y\triangle z)}
     {g_{H_1}(A)G_{H_1}(z,y)}.
\]
Its denominator is positive, but GKS gives a **lower** bound of one, not the needed upper bound. This is the same type of feasible-source amplification retained in SE, now exposed in a local covariance-payment attempt. No pointwise or averaged upper estimate for it is inserted. Arbitrary charged-source components have the full AD four-normalizer determinant and require an additional estimate as well.

On the exact IP-H family, if B_R has response mass eta_B>=eta_0>0, IH/IP give
\[
\mathcal C_R(B_R)\ge
m_R\eta_B[\log(1/\delta_R)-C_{p,\eta_0}]
-\Gamma_R(B_R)\log2 .
\]
Combining with the new paid portion yields
\[
\mathcal C_R^{\rm rem}(B_R;D)\ge
m_R\eta_B[\log(1/\delta_R)-C_{p,\eta_0}]
-\Gamma_R(B_R)\log2
-\log(1+t^{-(D+1)})\delta_R .
\tag{VQ24}
\]
This necessary remainder cost uses that exact H family. VQ10–23 and their fixed-real-scale payments do not require H. No new H list is chosen, and no all-real lower-information estimate is inferred.

In particular, substituting VQ18a or VQ18b in VQ24 proves that, on the same IP-H collapse branch and any initial sector of response mass at least eta_0, the charged/nonfactorizing or longer-than-D_R remainder must retain the full leading necessary information: its lower bound is \(m_R\eta_B J_R-o(J_R)-O_{p,\eta_0}(1)\). The dependence of D_R on delta_R is legitimate only after the fixed-R critical law, its deficit and VQ18 have been constructed as above. No plane-cutoff limit is interchanged.

The result removes a proved class of source-weighted query costs from the main obstruction. It does not upper-bound the remaining successful-prefix information or contradict a collapse branch.

## 6. Relation to the P27 failed-history payment

UF has already paid the unsuccessful conditional-history remainder by the same original loss \(l_R\le\delta_R\). VQ16–18 pay part of the **successful-prefix predictable local chain**, where the residual source reduces to vacuum on the actual query side. These are different terms of the same primary NS analysis. They are not two independent deficit budgets to add as a new lower amplitude.

The identity \(\mathcal C_R+\mathcal H_R=m_RI_R+\mathcal R_R\), with \(0\le\mathcal R_R\le l_R\), remains unchanged. This manuscript makes no new estimate for the bounded initial success-conditioning term \(\mathcal H_R\). It also does not replace actual terminal capture \(q_\beta\) by a complete-component capacity. The new payment is directly to query variance loss on the actual H_k, where that comparison is proved.

## 7. Critical passage and full source sum

For fixed physical marks and a fixed finite original prefix, the actual graph is Z^3 minus finitely many queried edges. KS gives its unique free critical correlation limits and positivity for exactly feasible finite source sets. A present nonbridge has a finite alternate path; once a free outer box contains that path, nonbridge status and its shortest length stabilize. The one-edge reweighting identity VQ7 passes through its positive denominator.

For an actual one-vertex certificate, restriction to finite boxes preserves the absence of cross-side edges away from z. The parity projection and product identity are valid even if a truncated side has additional disconnected pieces. After finitely many fixed connecting paths are included, all source and target normalizers used in VQ13 are positive. Their factorization and the two-point identities pass to the actual graph. This proof uses one specified genuine separator and no infinite block-tree theorem.

The sources in other graph components cancel by the same finite factorization. GKS and ordinary deletion monotonicity retain all repeated labels. For each fixed R, the full Gaussian is summable and \(\sum_{x,y}w_xw_y\Delta G_{xy}\le(\sum_xw_x)^2\). Tonelli first sums nonnegative target contributions at each actual prefix and then all queries. The right side of VQ2 is already the exact actual infinite-volume ordinary budget. Thus VQ15–18 are proved directly on those laws; no convergence of unbounded finite-box entropy expectations is asserted.

The order is fixed tuple/prefix and genuine free outer-box limit, then complete original records and the nonnegative full Gaussian sum at fixed real R, then any study as R grows. No finite mean tau is assumed. The optional initial sector uses only an indicator in the original P expectation, not a new conditional current experiment. A deterministic cutoff depending on the already fixed R and its actual delta_R is chosen only after these laws exist.

## 8. Reading, contribution and remaining target

The original NS law, source transitions, feasible-source passage and ordinary loss identity are the already fully read own SE, KS, FB, HR and IP inputs pinned for P27 at 3af9258c2ed93a138785e390683f4e04a6a35bc3. This turn does not claim a fresh whole-paper or peer audit.

The exact P27 author freezes used for the chain and failed-history payment are:
- IH, p27-native-prefix-chain.md: SHA256 dfc1b428c981d08ccbaad729e89b4584d65df1e51383f74f860dca982fe11a19, Git blob 20a46f1520944cf769ff1b7f05be05c2660df841.
- UF, p27-native-failure-budget.md: SHA256 131f3332e704805d75756d68506d65b93d680df3a1a62e47d3fb6db22ec82ce5, Git blob f55dd2cb2b9f5d8e692660f39f8c609b99ac1bce.
- Root's AD, p27-articulation-detour-information.md: SHA256 86f4fcf82818415fdbcf842ad71787f71c46bda064ddfcdfbf995f82caeed454, Git blob fa12bff38d243fd0cfede5c07e791f51caeae0c7.

IH and UF are this contributor's prior fully reviewed manuscripts. AD was read cumulatively in full: raw LF 1–125 and 206–346 during P27, and 126–205 and 347–405 for this continuation. Its separate source projection/cancellation and actual-detour work retain root's authorship. No peer or external primary theorem was newly adopted here.

The contributor derived the empty-query-component covariance identity, Bernoulli chord payment, original full-target cumulative bound, probability/detour cutoffs, and the explicit remaining amplification/tail terms. Root checked the exact factor \((1-p_k)\) against the covariance decrement and proposed the genuine one-vertex extension, including source-at-z bookkeeping and target-subset scope. The contributor checked its parity projections, repeated-z labels, fixed-certificate critical passage and cross-side limitation, and incorporated that shared derivation here. Root additionally proposed the larger deterministic detour cutoffs D_R=ceil(1/delta_R) and ceil(J_R^alpha/delta_R); the contributor checked their constants and fixed-R-first order in VQ18a–b. These are author-side contributions, not the independent review.

No topology counterexample catalogue, initial-moment route, numerical experiment, graph enumeration or old checker was added. No canonical or peer file was edited. Independent complete review is required before adoption. The actual charged-source/long-detour information budget and the original O1–O5 remain open.
