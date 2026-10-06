# Independent review: the complete Gaussian Taylor source and a current IIC

Research date: 2026-10-06 UTC. Reviewer: amplitude_batch14, independent Ising unit 3.3.2. The complete author manuscript, all sections and GA1--GA41, was read and independently reconstructed. This review records the exact normalization, the finite switches, the full source-support passage, and the scope of the local limit. No author file or other research unit was edited by the reviewer.

Initial reviewed author version: batch14-radial-full-taylor-ghost-annulus.md, 29,538 bytes, SHA-256 fa24fa5d34f4e7d4db6dc8096d8710c5798475779fba6e7ed5ba7a44300ad389, Git blob 6877456b29471d386cc937f2432370b9105ca1b6.

Intermediate reviewed author version: the same manuscript, 31,618 bytes, SHA-256 5cc268df661ad4830ef91057eb97933f8fc4ec5981f676c4f82928e98690656d, Git blob a9ccacd5494fa6261e56e6fcdf6552ba367db6b2. The entire manuscript was reread after this clarification revision, not only the changed paragraphs.

Final reviewed author version: the same manuscript, 31,643 bytes, SHA-256 7b0e40ce9561df4168075d549b761946c7ead4f3262156ac1582c37eadf72217, Git blob d02d5b5abec6b9375b5cccd32f6aedd81e8acf3b. The only further change replaces the source-description sentence after GA35 by: "The exact exterior-source numerator and the original full-source normalizer remain part of that theorem." This corrected sentence was read. Reversing it to the previous sentence reproduces the completely reread intermediate bytes exactly. It describes the adopted exterior-source density theorem accurately; no inequality, normalization, proof step or exponent changed.

The four earlier author replacements make the dependence on fixed annular constants explicit, display GA27 as the successive upper limit of finite variances, specify the volume limit followed by source-support exhaustion before the full Gaussian profile is applied, and append a transparent review note. Their exact replacement list is retained in batch14-radial-ghost-review-delta.json. After reversing the final source-description sentence, reversing these four changes is checked against the initial author bytes in the companion provenance record. No estimate or exponent changed.

## 1. Verdict and the exact conclusion

The full mathematical reconstruction passes. For the prescribed critical, zero-field, free nearest-neighbor Ising state on \(\mathbb Z^3\), the actual complete odd Gaussian Taylor first-current law approaches the existing rooted current IIC, in total variation on every complete internal count vector in
\[
S=x+\Lambda_n,\qquad
\|x\|_\infty\le AN,\qquad
1\le n\le N^\delta,\qquad 0<\delta<1/3.
\]
The rate is \(C_{A,Z,\delta}(\log N)^{-1/2}\), uniformly in \(0<z\le Z\). A fixed positive \(z\) is included. The theorem retains all Taylor orders, every repeated occurrence, and every integer current count.

The stronger exponent range uses the separate critical regular-annulus theorem proved in this batch. The previously published abundance hypothesis \(\gamma>2\), used with the same probabilistic argument and annular denominator, would give every \(\delta<1/4\). The new critical theorem proves the needed abundance for \(\gamma>3/2\). No statement at either endpoint is imported or inferred.

On logarithmic windows \(R=(\log N)^\zeta\), \(0<\zeta<1/70\), the two explicitly repaired probability laws also converge in both orientations of \(\chi^2\) and relative entropy. These are the far-conditioned law and the law which fills the removed mass with the IIC. The actual unconditioned finite-\(N\) law still has a positive singular parity component. Its conclusion is total variation convergence.

The constants in the intermediate estimates depend on the fixed common regularity and separation constants of the selected annuli. After the choice of \(\gamma,\alpha,\beta\), these are constants depending on the prescribed \(\delta\). There is no uniform assertion as \(\delta\uparrow1/3\).

## 2. The source normalizer and the exact ghost representation

Write \(f=f_N=V_N^{-1/2}w_N\), \(\ell=Gf\),
\[
M=\langle\cosh(zf\cdot\sigma)\rangle,\qquad
H_x=\langle\sigma_x\sinh(zf\cdot\sigma)\rangle.
\]
At \(z>0\), \(H_x\ge z\ell_x>0\), including roots outside a finite source truncation when the ordinary graph is connected. The odd list law has weights
\[
\frac{z^m}{m!H_x}
\prod_{i=1}^m f(p_i)\,
g_{\{x\}\triangle P(\mathbf p)},\qquad m\text{ odd}.
\tag{GR1}
\]
The fixed-source current sampled afterward is normalized by its actual source partition. Thus the factor \(g_A=Z_A/Z_\varnothing\) in (GR1) cancels that fixed-source denominator precisely when one expands the joint raw current weight.

Add a ghost vertex \(g\), with coupling \(h_y=zf(y)\). For ghost multiplicities \(j_y\), put \(m=\sum_yj_y\). The sum of weights of the \(m!/\prod_yj_y!\) ordered lists with those multiplicities is
\[
\frac{z^m\prod_yf(y)^{j_y}}{\prod_yj_y!}.
\]
This is exactly the ghost-edge weight. The condition that \(g\) is a source says that \(m\) is odd; it places no restriction removing repeated occurrences. The ordinary current source is \(\{x\}\triangle\{y:j_y\text{ odd}\}\).

Consequently the ordinary marginal of \(\mu_{xg}^h\) is exactly the law in (GR1), and the raw identities are
\[
\frac{Z_\varnothing^h}{Z_\varnothing}=M,\qquad
\frac{Z_{xg}^h}{Z_\varnothing}=H_x,\qquad
\frac{Z_{xv}^h}{Z_\varnothing}
=C_{xv}:=\langle\sigma_x\sigma_v\cosh(zf\cdot\sigma)\rangle.
\tag{GR2}
\]
In particular \(G^h_{xg}=H_x/M\) and \(G^h_{xv}=C_{xv}/M\). A factor \(M\) cannot be omitted from the latter comparison or moved into \(H_x\) a second time.

The manuscript states \(0<z\le Z\). There is no zero ghost partition in the asserted domain. The estimates are nevertheless uniform as \(z\downarrow0\), because their lower bounds keep \(z\ell_x\) until the matching \(z\) cancels.

## 3. Coefficientwise field bounds and the Gaussian profile

The upper bound in GA8 follows from two marked pairing steps. For an even ordered occurrence list \(C\), pair first at \(a\). The term pairing \(a\) with \(b\) is exactly \(G_{ab}g_{P(C)}\). In every other term, pair \(b\) with a remaining occurrence. Hence
\[
g_{\{a,b\}\triangle P(C)}-G_{ab}g_{P(C)}
\le
\sum_{i\ne j}G_{ac_i}G_{bc_j}
g_{P(C\setminus\{i,j\})}.
\tag{GR3}
\]
The lower bound is GKS. The pairings run over occurrence indices, so coinciding sites and cancellations in the source parity do not invalidate the count.

Summing (GR3), the ordered factor \(m(m-1)\) cancels the corresponding part of \(m!\). The remaining even Taylor series is \(M\). This proves
\[
0\le C_{ab}-G_{ab}M\le z^2\ell_a\ell_b M.
\]
The analogous one-root calculation proves \(H_a\le z\ell_aM\), while its linear term gives \(H_a\ge z\ell_a\). Together with the usual repeated pairing estimate \(M\le e^{z^2v/2}\), these prove GA7 directly. The proof does not need a new positivity theorem for the augmented covariance.

For \(f=f_N\), the native Gaussian estimates give
\[
\ell_y\le C\sqrt{\chi_N/N^3},\qquad
f_N(y)\ell_y\le C/N^3.
\]
Thus the additive ordinary-leg error is at most \(C_Z\varrho_N\), where \(\varrho_N=\chi_N/N^3\). This estimate is global in \(y\).

The lower bound \(\ell_y\ge c_A V_N^{-1/2}\chi_N\), and hence relative profile transport, have a fixed macroscopic-root scope. All roots and markers used in the proof lie in one enlarged fixed macroscopic region when \(M=o(N)\). This accounts for the dependence on \(A\).

More explicitly, \(H_y/H_v=\ell_y\rho_y/(\ell_v\rho_v)\), where \(\rho_y=m_y/(z\ell_y)\). PR4 gives a uniform positive lower bound for \(\rho\), PR14 bounds its difference by \(C_{A,Z}z^2\|y-v\|_1/N\), and PR11--PR13 give the corresponding relative difference of \(\ell\). Taking logarithms gives GA5. The common \(M_N\) cancels because both roots see the same source.

## 4. The finite Eulerian field-removal exchange

Fix a finite ordinary graph and an even ordinary source set \(A\). In the initial pair
\[
\mathbb P=\mu_A^h\otimes\mu_\varnothing,
\]
all ghost strands are in the first color. In the target pair
\[
\mathbb Q=\mu_A\otimes\mu_\varnothing^h,
\]
all ghost strands are in the second color.

For a labeled total current, the event \(\mathcal E_S\) asks for an Eulerian strand subset outside the ordinary internal edges \(E(S)\), containing every ghost strand of the total. Its boundary must be empty. An occupied ghost edge may contain several strands; all of them must be included, not just one representative of its support.

Choose a feasible subset by a fixed rule using only the labeled total. Toggling its colors preserves the two source sets, exchanges the two zero-ghost constraints, preserves both inner ordinary count vectors, and leaves the total unchanged. The same chosen subset is the inverse toggle.

For fixed total counts \(N_e\), each labeled coloring has weight \(\prod_eJ_e^{N_e}/N_e!\). Summing colorings recovers the two original factorial weights. On each ghost edge the sole possible allocation changes from all-first to all-second, with the same weight. Thus the raw identity is
\[
Z_A^hZ_\varnothing\,\mathbb P(dY;\mathcal E_S)
=Z_AZ_\varnothing^h\,\mathbb Q(dY;\mathcal E_S).
\tag{GR4}
\]
Here \(Y\) retains both ordinary inner colors and the total, as in the author proof.

Set
\[
\alpha_A=\frac{Z_AZ_\varnothing^h}{Z_A^hZ_\varnothing}
=\frac{g_A M}{\langle\sigma_A\cosh(zf\cdot\sigma)\rangle}.
\]
GKS gives \(0<\alpha_A\le1\). Therefore the common measure in (GR4) has mass at least \(\alpha_A(1-\delta_S^h)\), because under the target law the full ghost component of its second vacuum current is an admissible Eulerian subset whenever it avoids \(S\). Projecting to the first ordinary current proves
\[
\operatorname{TV}(\mu_A^h|_{E(S)},\mu_A|_{E(S)})
\le1-\alpha_A+\alpha_A\delta_S^h.
\tag{GR5}
\]
This argument does not compare the second colors as if they were the same vacuum law. Only after first-current projection can the same desired independent ordinary vacuum be attached.

For \(A=\{x,v\}\),
\[
\alpha_A=\frac{G(x-v)}{G^h_{xv}},\qquad
1-\alpha_A\le z^2\ell_x\ell_v/G(x-v).
\tag{GR6}
\]
The direction of the ratio and its upper bound are correct.

## 5. Ghost hits require an ordinary-boundary and a direct-edge split

Under a single augmented vacuum, a connection from \(g\) to \(y\) is contained in the corresponding connection after an independent full augmented vacuum is added. The finite switching identity for the latter gives
\[
\mathbb P_h^{\varnothing,\varnothing}(g\leftrightarrow y)
=(G^h_{gy})^2=m_y^2.
\tag{GR7}
\]
This directly proves the safe bound \(\delta_S^h\le\sum_{y\in S}m_y^2\).

The sharper estimate used in GA16 needs another observation. A path entering \(S\) through an ordinary edge must visit its inner ordinary boundary. A path may instead jump from \(g\) directly to an interior site; such a jump is not covered by the boundary event. Its occurrence is bounded by the count on that ghost edge. Exact decrement of one strand gives
\[
E_{\mu_\varnothing^h}n_{gy}=h_yG^h_{gy}=zf_N(y)m_y.
\]
For \(S=x+\Lambda_n\), the resulting bound is
\[
\delta_S^h\le
\sum_{y\in\partial_{\rm in}S}m_y^2+
z\sum_{y\in S}f_N(y)m_y
\le C_Z(n^2\varrho_N+n^3/N^3).
\tag{GR8}
\]
Both terms are necessary in the path argument, even though one can later absorb one into another using native scale bounds.

For the annular second source current \(\mu_{vg}^h\), the boundary hit is instead bounded by
\[
\sum_{y\in\partial_{\rm in}S}G^h_{vy}\frac{H_y}{H_v}.
\]
Its direct ghost-edge count has the different, source-dependent identity
\[
E_{\mu_{vg}^h}n_{gy}
=zf_N(y)\frac{Z_{vy}^h}{Z_{vg}^h}
=zf_N(y)\frac{M_NG^h_{vy}}{H_v}
\le C_Z\frac{f_N(y)}{\ell_v}G^h_{vy}.
\tag{GR9}
\]
No vacuum normalizer has been substituted in this calculation.

With markers at radius at least \(r\ge6n\), the ordinary infrared bound and the absolute perturbation give \(G^h_{vy}\le C(r^{-1}+\varrho_N)\). The macro-root profile controls \(H_y/H_v\), and \(f_N(y)/\ell_v\le C_A/\chi_N\). Therefore the rejected mass is at most
\[
C_{A,Z}\left[
n^2/r+n^2\varrho_N+n^3/(r\chi_N)+n^3/N^3
\right].
\tag{GR10}
\]
Since \(n\le N\le C\chi_N\), its last two terms are absorbed by the first two. This is exactly GA22. The weights over markers sum to one, so averaging introduces no factor proportional to their number.

## 6. The annular common submeasure preserves the observed color

For the annular insertion, both currents must live on the full augmented graph:
\[
\mathbb P_h=\mu_{xg}^h\otimes\mu_\varnothing^h,\qquad
\gamma_v^h=\mu_{xv}^h\otimes\mu_{vg}^h.
\]
The ordinary vacuum from the desired final statement is not used as the auxiliary vacuum in this step.

An exterior subset with boundary \(\{v,g\}\) changes these source pairs into one another. It preserves both ordinary inner count vectors. Its exact ratio is
\[
a_v^h=\frac{G^h_{xv}G^h_{vg}}{G^h_{xg}}
=G^h_{xv}H_v/H_x.
\tag{GR11}
\]
If this exterior subset exists, subtracting it from the total leaves sources \(\{x,v\}\), hence a finite path from \(x\) to \(v\). The exterior-feasibility event is therefore contained in \(I_v=\{x\leftrightarrow v\}\). One-hit switching gives \(E_{\mathbb P_h}\mathbf1_{I_v}=a_v^h\) exactly in each finite graph.

For every finite graph, all normalized sums \(U_k,U\) use this one law and its own spin coefficients. In particular \(EU=1\). Summing the restricted switch gives a common submeasure between the inner observation under \(U\mathbb P_h\) and the mixture with weights \(a_v^h/(L\mathcal A_k^h)\). Its missing mass is bounded by the average of (GR10).

For \(0\le F\le1\), \(\operatorname{Var}F\le1/4\), so
\[
|\operatorname{Cov}_{\mathbb P_h}(U,F)|
\le\tfrac12\sqrt{\operatorname{Var}_{\mathbb P_h}U}.
\]
This proves GA20 with the stated factor. The same first color is observed on both sides of every switch and every projection.

## 7. The finite two-hit estimate on the augmented graph

The two-hit bound uses only finite current switching and GKS on deleted graphs. It therefore applies to a graph with arbitrary nonnegative ghost couplings.

After switching first through \(v\), the relevant law has sources \((av,vb)\). For a closed total-component record \(T=C_w\) avoiding \(v\), let
\[
r_{av}=G^{V\setminus T}_{av}/G_{av},\qquad
r_{vb}=G^{V\setminus T}_{vb}/G_{vb}.
\]
The numerator is zero when a source is deleted or the remaining graph disconnects its pair. Every crossing count of the closed total component is zero. On a compatible interior record both colors are vacuum. Thus relative to the two-vacuum record, the three source-pair weights are \(r_{av}\), \(r_{vb}\), and \(r_{av}r_{vb}\).

Domain monotonicity gives both ratios in \([0,1]\), and
\[
r_{av}r_{vb}\ge r_{av}+r_{vb}-1.
\]
Summing records and complementing gives the pair-source gain inequality in Section 5 of the author proof. One-hit switching then proves GA23 after its nonnegative subtracted term is dropped. The omitted records containing an endpoint are handled by the zero convention; no current-occupation FKG is used.

If the two markers coincide, the one-hit identity applies and the stated right side is \(2a_v\). Hence the bound also covers all diagonal terms in the second moment. No higher-hit estimate is needed or claimed.

## 8. The independent critical regular-annulus input

The entire frozen root manuscript, RA1--RA16, was read and reconstructed. It has 15,002 bytes, SHA-256 cfc149dbf679fddb4beddd288ccff9b5037184247a516ae1b5d0abaf12aa2fcd, Git blob 7ee6c186ec468ffb1c251e761e7fa7c2b0374eba. Its source-branch review was also fully read.

The native input is the all-scale lower bound \(cR^{4/3}\le\chi_R\), the upper bound \(\chi_R\le CR^2\), and one all-ratio sliding constant. For \(\gamma>3/2\), put
\[
a_\gamma=\frac{4\gamma/3-2}{\gamma-1}>0.
\]
If \(r^\gamma\le Q\), then
\[
\chi_Q/\chi_r\ge c(Q/r)^{a_\gamma}.
\tag{GR12}
\]
The equality of exponents at \(Q=r^\gamma\), and positivity of \(4/3-a_\gamma\), prove this for every larger \(Q\).

The root author chooses fixed \(B=96\), a large dyadic \(L\) with \(\log2/\log L<a_\gamma/2\), and radii \(m_j=L^jm_0\), where \(m_0\) is the first dyadic radius at least \(\max(r,128)\). A good block has
\[
\chi_{BLm_j}\ge\chi_{Bm_j}+\chi_{m_j}.
\]
Bad block ratios are below two; every block ratio is at most \(K=C_{\rm sl}L^2\). The initial adjustment \(Bm_0/r\) is uniformly bounded, and the final adjustment satisfies \(Q/(Bm_J)<L\). They lose only constants in (GR12). If \(g\) is the number of good blocks, the telescoping product gives
\[
g\log K\ge
\frac{a_\gamma}{2}\log(Q/r)-C_\gamma.
\]
The additive loss is absorbed uniformly in the moving lower radius because
\(\log(Q/r)\ge(1-1/\gamma)\log Q\). This proves a full logarithmic count of good radii, all at most \(Q/(BL)<Q/2\).

At a good radius \(m\), the outer shell and a small inner cube give
\[
q(Bm)\ge c_\gamma q(m/16),\qquad
q(Bm)\ge c_\gamma\chi_m/m^3.
\tag{GR13}
\]
The directions are essential. MMS then compares every covariance on the enlarged annulus \(\operatorname{Ann}(m/4,16m)\) between these axial values.

The absolute gradient bound used here is
\[
|G(x\pm e_i)-G(x)|
\le C\|x\|_\infty^{-1}
q(\lfloor\|x\|_\infty/4\rfloor).
\]
Its positive transfer measure belongs to \(q(k)+G((k,a))\), a quadratic transverse observable. The elementary bound on \(\lambda^k(1-\lambda)\), coordinate MMS, and the two reflection comparisons prove the estimate. No positive spectral measure for a lone off-axis correlation is assumed.

A short path between nearby points of \(\operatorname{Ann}(m/2,8m)\) stays in the enlarged annulus; a long displacement is handled directly by comparability. This proves P2 with the necessary path geometry and floor direction. P3 follows from the number of sites between \(m\) and \(2m\). For P4, if \(y\) is outside a sufficiently large fixed multiple of \(m\), MMS and sliding give
\[
G(y)\le C s^{-1}\chi_m/m^3\le C_\gamma s^{-1}G(x),
\qquad x\in\Lambda_m.
\]
One fixed large \(s\) gives the factor \(1/2\) for every farther \(y\). Finally a fixed-ratio thinning loses only a fixed fraction of the logarithmic count.

Thus the \(\gamma>3/2\) input is a proved critical specialization, not an application of the published \(\gamma>2\) theorem outside its assumptions. The proof uses neither an assumed critical exponent nor a susceptibility asymptotic. The strict divergence of \(\chi_R/R^{4/3}\) is stronger than the coarser bound actually needed here.

## 9. The annular denominator and the one-law second moment

For selected regular \(R_k\), put \(g_k=G(R_ke_1)\). P1 and P3, together with the fixed-ratio consequence of sliding, give
\[
g_k\asymp\chi_{R_k}/R_k^3,\qquad
\sum_{v\in A_k}G(v-w)\le CR_k^3g_k.
\]
P4 applied in the order of the selected scales gives \(g_\ell/g_k\le2^{-(\ell-k)}\). This is a statement in the retained scale indices, not every unfiltered dyadic index.

The decisive normalization is
\[
\frac{\varrho_N}{g_k}
\le C\frac{\chi_N}{N^3}\frac{R_k^3}{\chi_{R_k}}
\le C R_k/N\le CM/N.
\tag{GR14}
\]
The last inequality uses sliding in the direction
\(\chi_N/N^2\le C\chi_{R_k}/R_k^2\). Replacing \(g_k\) by a global lower power envelope would lose this cancellation.

Together with the profile ratio, (GR14) gives
\[
a_v^h=G(v-x)(1+O(\varepsilon)),\qquad
\varepsilon=C_{A,Z}M/N.
\]
For different annuli, the two normalized terms in the two-hit bound have denominators \(G^h_{xw}\) and \(G^h_{xv}\), comparable below to the outer \(g_\ell\) and inner \(g_k\), respectively. Their upper bounds are
\[
1+C(R_k/R_\ell+\varepsilon),\qquad
C(g_\ell/g_k+\varepsilon).
\]
This uses only the ordinary annular P2/P1 bounds and the additive field error. No relative estimate is assigned to an arbitrary short displacement on the augmented graph.

For one annulus, dividing the two-hit numerator by \(a_w^h\) gives
\[
G^h_{vw}
\left[G^h_{xv}/G^h_{xw}+H_v/H_w\right]\le CG^h_{vw}.
\]
Its sum over \(v\) is at most
\[
C R_k^3(g_k+\varrho_N)\le C R_k^3g_k.
\]
The normalizer \(\mathcal A_k^h\) is comparable to the same quantity. Thus the diagonal block of the second moment is bounded by a constant, including repeated markers.

Summing the geometric off-diagonal errors gives \(O(L)\); the uniform perturbation gives \(O(\varepsilon L^2)\). With the finite identity \(EU=1\), this yields the upper-limit variance bound \(C(L^{-1}+\varepsilon)\). All finite moments being summed belong to one finite law. The proof does not pass that identity to an unobserved infinite connectivity variable.

The normalized marker weights consequently differ in total variation by \(O(\varepsilon)\) from
\[
\lambda_v=\frac{G(v-x)}
{L\sum_{w\in A_k}G(w-x)}.
\]
Keeping \(H_v/H_x\) until this normalized comparison avoids an untracked source bias.

## 10. The common mixture and the auxiliary endpoint limit

Field removal (GR5)--(GR8), followed by (GR14), compares each augmented ordinary pair \(\mu_{xv}^h\) to \(\mu_{xv}\) with error
\[
C_{A,Z}(M/N+n^2\varrho_N+n^3/N^3).
\]
Combining this with annular insertion, the second-moment estimate, and the weight comparison produces GA29 for the same fixed critical mixture
\[
\mathcal M_x^{r,M}
=\sum_v\lambda_v\mu_{xv}|_{E(S)}.
\]

The late peer's equation (40) concerns exactly such a fixed family of regular annuli. Its finite exterior-source switch and one-law second-moment proof were read completely and reconstructed. In the final comparison, an auxiliary ordinary far endpoint tends to infinity while \(S,x,r,M\) and every marker remain fixed. The relative far-leg error tends to zero by the peer adaptive spectral estimate. The existing local IIC limit then gives
\[
\operatorname{TV}(\mathcal M_x^{r,M},\mu_{x\infty}|_{E(S)})
\le C(L^{-1/2}+n^2/r).
\tag{GR15}
\]

The peer's quantitative pair theorem chooses annuli simultaneously with the distance of its original remote source, and therefore imposes its own scale restrictions. Those restrictions do not constrain (GR15): its auxiliary endpoint is sent to infinity after the family is fixed. Likewise (GR15) does not require the original abundance theorem once a regular separated family has been supplied. This validates use of the new critical family.

The adaptive spectral main proof and its review were also fully read. For this application, only their fixed-budget relative-gradient transport is used. No bridge estimate, joint inner/exterior mixing rate, or one-endedness conclusion is imported.

Since \(r\le M<N\), \(\varrho_N\le C/N\), and \(n\le N\), the terms \(n^2\varrho_N\) and \(n^3/N^3\) are bounded by a fixed multiple of \(n^2/r\). The final intermediate bound is therefore
\[
\operatorname{TV}(\mathsf Q_{N,x}^z|_{E(S)},\mu_{x\infty}|_{E(S)})
\le C_{A,Z}\left[L^{-1/2}+\sqrt{M/N}+n^2/r\right].
\tag{GR16}
\]

## 11. The finite-volume and full-source passages

The needed order is finite volume, then exhaustion of the source support, then the large-\(N\) choice. Fix \(N,z,x,S\), all annuli and markers, and a finite truncation \(f_N^{(K)}=f_N\mathbf1_{\Lambda_K}\), retaining the original amplitude \(V_N^{-1/2}\). First take larger and larger finite free ordinary graphs containing these sets. Every graph uses its own augmented spin coefficients and annular normalizers. The finite identities, including \(EU=1\), are exact there.

The rejected masses and second moments are first bounded by the finite spin expressions. For fixed \(K\), these expressions converge to correlations of the infinite critical state tilted by that same truncated source. No full-Gaussian profile estimate is asserted for that intermediate truncated field. Next send \(K\to\infty\). Only then use the full Gaussian profile bounds and the prescribed ordinary critical annuli.

This distinction matters especially for GA27: the assertion needed is the successive upper limit of finite variances. Neither convergence of the global connectivity indicators nor equality \(EU=1\) for a separately constructed infinite augmented process is required.

The local law passage is rigorous on all integer counts. On a finite ordinary edge set \(D\), conditional on its parity vector, the count law is the product of the parity-conditioned Poisson weights in GA32. The current source constraint involves only parity, so the kernel is independent of the exterior, the sources, and all added edges. The kernels for different parity vectors have disjoint supports. Total variation on the complete count vector therefore equals total variation on the finite set of parity vectors.

For the source-support passage at fixed \(N,z\), \(\|f_N-f_N^{(K)}\|_1\to0\) gives uniform convergence of the spin exponents and convergence of \(H_x,M,C_{xv}\). The limit normalizers are strictly positive. On the countable space of finite ordered lists, the normalized nonnegative probabilities converge pointwise to probabilities with total mass one; their total variation therefore tends to zero. The local current mixtures converge as well. For each fixed list, its ordinary current law is already a fixed-source law; no new source-dependent cutoff is needed.

The same construction works for augmented ordinary pair sources using even lists and the denominator \(C_{xv}\). Truncated source variance is at most the original variance, so all elementary Taylor domination steps are legitimate. Large \(N\) is taken only after these local full-source laws have been obtained.

Thus the proof never switches an infinite Eulerian component, assumes a ghost graph has MMS, or identifies limits of unrestricted component events. The direct ghost-edge count estimates are retained until after the finite inequalities have been passed to their spin upper limits.

## 12. The growing-window exponents

Given \(0<\delta<1/3\), choose fixed exponents
\[
\frac32<\gamma<\frac1{2\delta},\qquad
2\delta<\alpha<1/\gamma,\qquad
\gamma\alpha<\beta<1.
\]
Take \(r=\lceil N^\alpha\rceil\) and \(M=\lfloor N^\beta\rfloor\). The strict gaps absorb every fixed geometric factor and integer rounding for large real \(N\). In particular \(r\ge6n\), \(r^\gamma\le M\), and the macro-profile distance budget holds uniformly for \(n\le N^\delta\).

The critical abundance theorem gives \(L\ge c_\gamma\log(M/r)\ge c\log N\). The other two terms of (GR16) are bounded by
\[
N^{-(1-\beta)/2},\qquad N^{2\delta-\alpha},
\]
both decaying powers. This proves the uniform logarithmic rate. The range \(\delta<1/3\) comes from the simultaneous inequalities \(2\gamma\delta<1\) and \(\gamma>3/2\); it is not an assumed scaling dimension.

The full augmented vacuum used in the proof is auxiliary. Once the first-current comparison has been obtained, tensoring with the same independent ordinary vacuum preserves the TV estimate for the complete two-color local observation.

## 13. Repaired and conditioned densities, with both divergence orientations

The frozen full-Taylor polynomial-density theorem was previously read completely and independently reviewed in this branch. Its raw far subprobability retains the denominator \(H_{N,x}(z)\). It has density
\[
F=dq^{\rm far}/d\pi,\qquad
cR^{-35}\rho_{\rm lin}\le F\le CR^{35},
\]
with \(p=E_\pi F\), \(\Delta=1-p\), and
\[
\Delta\le C_{A,Z}\left[\chi_d/\chi_N+(1+d)^3/N^3\right].
\tag{GR17}
\]
Both constants in the density comparison are uniform in the stated macro-root and bounded-positive-tilt scope.

The repair and conditioning are precisely
\[
\widetilde q=q^{\rm far}+\Delta\pi,\qquad
q^{\rm cond}=q^{\rm far}/p.
\]
Replacing the actual near subprobability by \(\Delta\pi\) costs at most \(\Delta\) in TV. Also
\[
\widetilde q-\pi=q^{\rm far}-p\pi
=p(q^{\rm cond}-\pi).
\tag{GR18}
\]
This proves both statements of GA36 and records the conditional denominator explicitly.

If \(L\) is a probability density with \(0<l\le L\le K\), its positive and negative deviations from one have equal integral, namely TV. Their squares are bounded by \((K-1)(L-1)_+\) and \((1-L)_+\). Thus
\[
\chi^2(L\pi\Vert\pi)\le K\,\operatorname{TV}(L\pi,\pi).
\]
Applying this same inequality to the density \(1/L\) under \(L\pi\) gives
\[
\chi^2(\pi\Vert L\pi)\le l^{-1}\operatorname{TV}(L\pi,\pi).
\tag{GR19}
\]
There is one polynomial factor in each orientation. Squaring the lower-density reciprocal would be an unnecessary loss and would not establish the stated full range of logarithmic radii by this argument.

With \(d=R=\lfloor(\log N)^\zeta\rfloor\) and \(0<\zeta<1/70\), one has \(1-\rho_{\rm lin}\le C_A\chi_R/\chi_N\to0\) and \(\Delta\to0\), uniformly. For all sufficiently large \(N\), \(R\ge2\), \(R\le bN^{1/36}\), and both repaired and conditioned densities lie between \(cR^{-35}\) and \(CR^{35}\). The source-density theorem's radius restriction is therefore met.

Combining (GR17)--(GR19) with GA1 gives all four divergence bounds in GA38. The leading term is
\[
R^{35}(\log N)^{-1/2}
=O((\log N)^{35\zeta-1/2})\to0.
\]
For example, the coarser native \(\chi_N\ge cN\) and \(\chi_R\le CR^2\) already make the other terms vanish polynomially up to logarithms. Relative entropy in either orientation follows from Jensen's bound \(D(P\Vert Q)\le\log(1+\chi^2(P\Vert Q))\).

No probability normalization is silently applied to \(q^{\rm far}\), and the IIC filler is introduced only in the explicitly repaired law.

## 14. The actual unconditioned law remains singular at finite scale

The list \(m=1,p_1=x\) has positive mass \(zf_N(x)/H_{N,x}(z)\) and leaves an ordinary vacuum source set. On this event the root has even total ordinary current parity. For \(R\ge1\), every ordinary edge incident to the root is observed. The rooted IIC gives odd parity at that root, as follows directly from the fixed-root, remote-source current limit.

Thus the unconditioned law has positive mass on an observed parity event of IIC probability zero for every finite \(N\) and positive \(z\). The TV convergence does not give finite forward relative entropy or a density with respect to the IIC. GA38 correctly avoids this by using the two specified probability repairs.

No claim is made that the singular mass stays bounded away from zero as \(N\to\infty\). Its disappearance in TV is consistent with the theorem.

## 15. The centered score and the surviving first-order question

The frozen boundary-parity identity supplies a centered IIC score \(B_S\) satisfying
\[
E_\pi B_S=0,\qquad
E_\pi B_S^2\le(t^{-1}-t)d_{x,w}(S).
\]
The full-source response decomposes as
\[
H_{N,w}/H_{N,x}-1
=\langle B_S,F-p\rangle_\pi+\epsilon_{\rm near},
\qquad
|\epsilon_{\rm near}|\le(t^{-1}-1)\Delta.
\tag{GR20}
\]
Since \(d\widetilde q/d\pi-1=F-p\), its squared \(L^2(\pi)\) norm is exactly \(\chi^2(\widetilde q\Vert\pi)\). Cauchy--Schwarz and GA38 prove GA41 with the stated powers.

This is a valid description of a complete-source density fluctuation. It does not supply a rate for the rooted exterior distance \(d_{x,w}(S)\), nor the product estimate after multiplying the squared bound by \(N^2\). The existing Gaussian profile already bounds the scalar neighboring-root ratio by \(O(1/N)\); the manuscript correctly does not claim a better scalar rate.

The new local current theorem bypasses the old joint inner/exterior modulus for this particular local marginal. It does not prove a quantitative joint modulus for arbitrary odd source sets. Nor does it compare the entire selected-surplus record, whose marks, both currents, and separations on the scale \(N\) remain present.

The signed primitive controlling a fixed pure-power amplitude, full-sequence spin-law convergence, persistence of a non-Gaussian witness at the target normalization, and conformal covariance are not resolved by these positive local estimates.

## 16. Exact source scope and independent checks

The separate companion metadata records byte counts, SHA-256 values, Git blobs, source checkpoints, and actual reading scopes. The late peer pair-source manuscript and its complete review were checked at ebfb540c78310f8b4ed4da2ea20fb96508fa8633. Their blobs are 506c1e26fec2d199b99808cc499b86ac24cca65e and 3f1f67bf25a01926aacbd3efaf6f616fcb6715a8. Both were read completely.

The adaptive spectral main proof and its review were likewise read completely at that checkpoint, with blobs 7680484a096691cdb42b0691ca1bca5cd16af385 and 8c5943e9d6280db9946f2c7075d22d9741fc00b3. Their use here is the finite-budget ordinary relative-gradient transport in the auxiliary endpoint limit. The wider source-record consequences are not needed for this review.

The own positive-tilt radial-response proof was reread through PR1--PR14. Its Gaussian source companion, the complete Taylor local-current proof, the susceptibility-growth adoption proof, the polynomial-density manuscript, and the boundary-parity source proof have their complete or precisely limited scopes recorded in the ledger. The quadratic-transverse construction was reread in the retained radius-memory review, Section 3.1. The previously corrected Fourier-volume prefactor was rechecked in the own fourth-moment-variance review, Section 1.

The freshly inspected primary scopes were [ADC v4](https://arxiv.org/html/1912.07973v4), Proposition 5.3, the sliding theorem and displayed proof, the gradient and regular-scale arguments, and Appendix A.1--A.2's finite component and two-hit identities; and [Panis v1](https://arxiv.org/html/2406.15243v1), the regularity definition, abundance theorem, and local IIC statement/construction. The current proof imports no dimension-four mixing rate or one-endedness result. The published abundance exponent remains greater than two; the stronger critical count is proved in the separately read batch manuscript.

The reviewer independently supplied the direct finite two-vacuum identity used in GA15 during development and checked the annular denominator before reading the final author proof. Those exchanges were collaboration, not a replacement for this full reconstruction. All finite labeled-subset maps, source partitions, the one-law variance calculation, and both divergence orientations were then checked from the complete author manuscript.

No current truncation, numerical experiment, simulation, or executable mathematical checker was used. Executed scripts only verify source identity and preserve provenance. All other research units remained read only and equal in status.
