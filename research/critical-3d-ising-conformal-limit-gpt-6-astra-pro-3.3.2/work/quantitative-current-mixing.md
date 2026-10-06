# Quantitative full-count mixing for critical three-dimensional currents

Research date: 2026-10-06 UTC. Author: amplitude_batch16, independent unit 3.3.2. This is a new proof draft for independent review. All repository and peer files remain read only. It follows the full audit of the reflected-current screen, but its new geometric input uses a single reflected current with arbitrary sources. It does not assume monotonicity of current connectivity under edge deletion.

## 1. Main result and its precise boundary

Work at exactly \(\beta=\beta_c\) in the prescribed nearest-neighbor Ising model on \(\mathbb Z^3\), with its free current limits. Write \(G(x,y)=G(y-x)\), \(\Lambda_r=\{v:|v|_\infty\le r\}\), and \(G(x,x)=1\). Fix an integer \(s\ge1\) and \(1\le t\le s\). The law
\[
P_{\mathbf x,\mathbf y}
=\mu^{x_1y_1}\otimes\cdots\otimes\mu^{x_ty_t}
\otimes\mu^\varnothing{}^{\otimes(s-t)}
\tag{PM1}
\]
contains the original \(s\) independent currents, with the correct two-point normalizer in each sourced color. Different colors may have coincident labels. Within a sourced color, the geometric separation below makes its two labels distinct.

Let \(L_n\) be the restrictions of all these integer currents to edges with both endpoints in \(\Lambda_n\). Let \(O_N\) be their restrictions to all edges with both endpoints outside \(\Lambda_N\). All counts are retained. A convention including crossing edges in the exterior follows by shifting the displayed radius by one.

**Theorem.** There are \(C_s,N_s<\infty\) such that whenever
\[
N\ge N_s,\qquad 1\le n\le N^{1/600},\qquad
x_i\in\Lambda_n,\quad y_i\notin\Lambda_N,
\tag{PM2}
\]
one has
\[
\begin{aligned}
&\left\|\mathcal L_{P_{\mathbf x,\mathbf y}}(L_n,O_N)
-\mathcal L_{P_{\mathbf x,\mathbf y}}(L_n)
\otimes\mathcal L_{P_{\mathbf x,\mathbf y}}(O_N)\right\|_{\rm TV}
\le \frac{C_s}{\sqrt{\log N}},\\
&\sup_{\mathbf y'\in(\Lambda_N^c)^t}
\left\|\mathcal L_{P_{\mathbf x,\mathbf y}}(L_n)
-\mathcal L_{P_{\mathbf x,\mathbf y'}}(L_n)\right\|_{\rm TV}
\le \frac{C_s}{\sqrt{\log N}}.
\end{aligned}
\tag{PM3}
\]
Total variation is \(\sup_E|P(E)-Q(E)|\). The first assertion concerns the entire joint law, not only rectangular tests.

The same local endpoint bound holds with the second law replaced by the product of Panis's original current IIC laws \(\mu^{x_i\infty}\) and the indicated vacuum colors. The first joint-TV bound also holds in that IIC product law. Both passages are proved on finite count projections in section 9.

The exponent \(1/600\) is a deliberately nonoptimal positive window exponent. The number of colors is fixed; no uniform estimate for growing \(s\) is asserted. This theorem is only at \(\beta_c\). In particular it does not assert a quantitative near-critical modulus.

The error \(1/\sqrt{\log N}\) is not integrable against \(dN/N\), and its values at \(N=2^k\) are not summable in \(k\). The theorem therefore does not establish the original fixed pure-power amplitude, full spin-field scaling sequence, positive limiting fourth defect or conformal covariance.

## 2. Source audit and the original three-dimensional bottleneck

The new argument replaces the geometric estimate in Panis [2406.15243v1](https://arxiv.org/html/2406.15243v1), Lemma 5.6. I read the complete section 5, parsed HTML lines 612–802, including all steps of its mixing proof. Its two troublesome uses are a vacuum current on the random backbone-deleted graph in (5.18), and a near-source conditioned outer crossing in (5.25). The new full-lattice vacuum estimate cannot simply be inserted into the former: the graph need not be reflection symmetric. Conditioning a full vacuum on all deleted edges being zero would retain its possibly very small probability in the denominator.

The following primary proofs were read completely for this deduction:

| Primary source | Complete proof scope read | Use here |
|---|---|---|
| Duminil-Copin–Panis 2404.05700v2 | section 2.1, Lemma 2.3 and its full folded-color proof, Lemma 2.4; HTML 259–359 | finite color-count algebra; the arbitrary-source extension is proved below |
| Aizenman–Duminil-Copin 1912.07973v4 | Corollary 5.8, Proposition 5.9, Definition 5.11, Theorem 5.12 and their displayed proofs; HTML 880–994 | critical lower bound, regular gradient consequence, abundance of regular scales |
| same ADC source | setup and full Proposition 6.6 proof (6.16)–(6.30); HTML 1092–1159 | concentration reconstructed in section 6, including its dimension-three assumptions |
| same ADC source | complete Proposition A.3 proof (A.10)–(A.16), previously fully reread this batch; HTML 1451–1477 | finite same-domain two-mark visit bound |
| same ADC source | complete Theorem 5.6 proof (5.24)–(5.35), previously fully reread this batch | retained sliding susceptibility bound, with its already recorded Fourier normalization correction |
| Panis 2406.15243v1 | section 2.1, Theorem 2.4 statement and complete Theorem 3.1 local IIC proof, previously read; additionally full section 5 now | original current laws and comparison structure; no qualitative rate inferred |

The cited regular-scale and concentration proofs are not merely accepted from Panis's reference to them. Their needed steps are reconstructed in sections 3 and 6. Standard finite switching, GKS, MMS, the spatial infrared inequality and the local free current construction remain retained foundational inputs. A complete new proof of all transfer-matrix or critical-continuity results is not claimed.

The audited peer reflected two-current screen and its full-count vacuum mixing are motivation, not premises needed for the new bounds (PM3). Thus this deduction does not depend on the stronger four-dimensional consequence of that peer screen.

## 3. Critical correlation and regular-scale inputs, with proof scope exposed

We use fixed constants \(c,C>0\) such that
\[
\frac{c}{(1+|z|_\infty)^2}\le G(z)\le\frac{C}{1+|z|_\infty},
\qquad
\chi_R:=\sum_{z\in\Lambda_R}G(z),\quad
\chi_R\le C(R/r)^2\chi_r\quad(R\ge r\ge1).
\tag{PM4}
\]
The upper and sliding inequalities are retained native infrared results. For the lower bound, the complete ADC Corollary 5.8 proof applies at infinite critical correlation length. Equivalently, iterate Simon–Lieb across a cube of radius \(L=3|z|_\infty\). If the boundary sum \(Y_L=\beta_c\sum_{uv:\,u\in\Lambda_L,v\notin\Lambda_L}G(u)\) were below one, iteration would give positive inverse correlation length. Thus \(Y_L\ge1\). MMS bounds every boundary covariance by \(G(z)\), up to the fixed nearest-neighbor multiplicity, and \(|\partial\Lambda_L|\le CL^2\); hence \(G(z)\ge c/(1+|z|_\infty)^2\). No unproved anomalous exponent enters this bound.

We use the following four regular-scale properties, with a common pair of fixed constants: on \(\operatorname{Ann}(p/2,8p)\), covariances are comparable and obey a relative gradient bound \(C|a-b|/p\); \(\chi_{2p}-\chi_p\ge c\chi_p\); and
\[
G(b)\le \tfrac12G(a)
\quad\text{if }a\in\Lambda_p,\ b\notin\Lambda_{Cp}.
\tag{PM5}
\]
The enumeration of the last two properties differs between the ADC and Panis texts, so their mathematical contents, rather than just their P3/P4 labels, are retained here.

Here is the needed abundance argument. From (PM4), \(\chi_R\ge cR\) and \(\chi_r\le Cr^2\). For \(R\ge r^\gamma\), \(\gamma>2\),
\[
\frac{\chi_R}{\chi_r}
\ge c(R/r)^{(\gamma-2)/(\gamma-1)}.
\tag{PM6}
\]
For fixed dilation \(D\), \(\chi_{Dp}/\chi_p\) is bounded by (PM4). On a dyadic logarithmic interval, divide into blocks of a fixed sufficiently large length. The positive total logarithmic growth in (PM6), and the fixed upper bound on each block's growth, imply that at least \(c_\gamma\log(R/r)\) block starts \(p\) satisfy
\(\chi_{Dp}\ge\chi_{C_0p}+\chi_p\), with \(D>C_0\) fixed. To see the counting explicitly, choose the block length so that the threshold \(\log(1+\sup_p\chi_{C_0p}/\chi_p)\), divided by that length, is smaller than half the logarithmic growth rate in (PM6). If fewer than a fixed positive fraction of blocks exceeded the threshold, the total growth would be too small. A bounded number of end blocks is harmless.

MMS then gives \(G(C_0p\,e_1)\ge c\,G(p/C_0\,e_1)\). Choose the fixed dilation constants large enough to cover \(\operatorname{Ann}(p/2,8p)\) and the finite shifts in the gradient proof. This proves comparability. For the gradient, the ADC proof uses the positive spectral sequence
\(w_j=G(je_1)+G((j,z_\perp))\), not positivity of the individual off-axis sequence. Its log-convexity and MMS give
\[
G((j,z_\perp))-G((j+1,z_\perp))
\le \frac{4G(je_1)}{j}
\log\frac{2G(\lfloor j/2\rfloor e_1)}{G(je_1)}.
\]
The preceding annular comparability makes this \(CG((j,z_\perp))/p\) on the scale of interest. Coordinate MMS comparisons give the other directions; telescoping yields the relative gradient property. Only this regular-scale consequence is used.

The same annular lower bound \(G(a)\ge c\chi_p/p^3\) for \(a\in\operatorname{Ann}(p,2p)\) gives the required susceptibility increment. For \(a\in\Lambda_p\) and \(|b|_\infty\ge Cp\), MMS and the sliding inequality give \(G(b)\le C' C^{-1}\chi_p/p^3\). Increase the fixed \(C\) to obtain (PM5). This is precisely where \(d>2\) is needed in the general argument.

We have thus reconstructed the needed critical case of regular-scale abundance: if \(M/2\ge m^\gamma\), there are \(c_\gamma\log(M/m)\) regular dyadic radii between \(m\) and \(M/2\). Greedy thinning leaves the same order of radii separated by any fixed sufficiently large multiplicative factor. The chosen scales depend only on the actual two-point function and the two window radii, not on source positions, events or current counts.

## 4. Reflected switching with arbitrary finite source set

Let a finite graph \(\Gamma\) be invariant under reflection \(\theta\) in a coordinate vertex plane \(H\). It has the original homogeneous couplings. Let \(v\) be strictly on one side of \(H\), and \(A\) any finite even source set, with sources allowed in both halves and on \(H\).

Fix all plane-edge counts \(n_0\). On every reflected edge pair \(e,\theta e\), fix the folded total \(m_e=n_e+n_{\theta e}\). Introduce \(m_e\) labeled strands. Each allocation to the two sides has common factor \(\beta_c^{m_e}/m_e!\); counting allocations gives exactly \(\binom{m_e}{n_e}\), hence the original factor \(\beta_c^{m_e}/(n_e!n_{\theta e}!)\). No multiplicity is discarded.

If the folded support connects \(v\) to \(H\), choose a deterministic labeled simple path from \(v\) to its first plane endpoint \(\alpha\). Exchange the side assignment of its strands. The folded total and the chosen path remain unchanged. At \(v\) and \(\theta v\) this toggles the original current boundary. At the physical plane vertex \(\alpha\), the two endpoint toggles cancel. Every other vertex receives an even number of toggles. Sources already at \(v,\theta v,\alpha\) are treated by symmetric difference. Thus the map is an equal-weight involution between source conditions \(A\) and \(A\triangle\{v,\theta v\}\).

Writing \(\mathsf F_{v,H}\) for the folded hit,
\[
Z_\Gamma^A[\mathsf F_{v,H}]
=Z_\Gamma^{A\triangle\{v,\theta v\}}[\mathsf F_{v,H}]
\le Z_\Gamma^{A\triangle\{v,\theta v\}}.
\tag{PM7}
\]
Unlike the all-left specialization, no claim is made that the event on the right is automatic. Its retention is what permits arbitrary sources.

An original path from \(v\), stopped at its first hit of \(H\), lies in the folded support. For an original first-face hit in a fixed cube, take a separate reflection-symmetric free exhaustion for that face, pass only this finite cylinder, and divide by the limiting positive source normalizer. This proves in the actual full-lattice sourced law
\[
\mu^A(\text{original first-face hit from }v)
\le \frac{g_{A\triangle\{v,\theta v\}}}{g_A},
\quad g_A=\langle\sigma_A\rangle.
\tag{PM8}
\]
The six face bounds are combined only after passage to the common prescribed free state. There is no assertion about weak continuity of an infinite folded-plane event.

For \(A=\{a\}\triangle\{b\}\), four-spin domination with repeated occurrences gives
\[
\mu^{ab}(\text{first-face hit from }v)
\le G(v,\theta v)
+\frac{G(a,v)G(b,\theta v)+G(a,\theta v)G(b,v)}{G(a,b)}.
\tag{PM9}
\]
When an occurrence repeats, its spin square is one and the right side is still an upper bound. For instance \(v=b\) makes the exact numerator \(G(a,\theta v)\), while the displayed Wick sum contains this term and two other nonnegative terms. This is needed at the outer cut below.

## 5. Quantitative annular cuts in the original sourced laws

For \(p\ge1\) and \(y\notin\Lambda_{2dp}\), use Panis's set
\[
\mathbb A_y(p)=
\left\{u\in\operatorname{Ann}(p,2p):
\ \forall z\in\Lambda_{p/d},\
G(z,y)\le
\left(1+C\frac{|z-u|}{|y|}\right)G(u,y)\right\},
\qquad d=3.
\tag{PM10}
\]
The fixed \(C\) is large enough for the regular gradient bound. All norms in the comparison may be changed by fixed dimension factors. If \(y\) itself lies in a regular annulus, this set is the whole annulus at all the smaller scales used below.

Assume
\[
m\ge C_0(1+n),\quad N\ge C_0M,\quad
m\le p\le M/2,\quad
u\in\mathbb A_y(p),\quad x\in\Lambda_n,\ y\notin\Lambda_N.
\]

### Inner cut

If a cluster of a current with sources \(u,y\) crosses \(\operatorname{Ann}(n,m)\), some \(v\in\partial\Lambda_n\) has an original path to the cube boundary of radius \(r=\lfloor m/(8d)\rfloor\). For \(C_0\) large, \(r\ge2n+2\). Reflect \(v\) through any one of this cube's face planes. Then
\[
|v|_\infty,\ |\theta v|_\infty\le 2r+n\le p/d,\qquad
|u-v|_\infty,\ |u-\theta v|_\infty\ge cp,\qquad
|v-\theta v|_\infty\ge cr.
\]
Both far-source ratios in (PM9) are bounded by (PM10), uniformly in the actual \(y\). The remaining three correlations are at most \(C/m\) by (PM4). After the six faces and the \(\partial\Lambda_n\) union bound,
\[
\boxed{\mu^{uy}(\operatorname{Ann}(n,m)\text{ crossed})
\le C(1+n)^2/m.}
\tag{PM11}
\]
Here \(v,\theta v\) are separated from both sources. We have bounded an approach of the actual sourced current to a source-free inner region, not its forced connection from \(u\) to \(y\). No backbone deletion, fresh vacuum substitution or conditional-current monotonicity is used.

### Outer cut

For sources \(x,u\in\Lambda_M\), a crossing of \(\operatorname{Ann}(M,N)\) has a first-face witness from some \(v\in\partial\Lambda_M\). Reflection through a face at distance \(N\) puts \(\theta v\) at distance at least \(cN\) from \(x,u,v\). Sum (PM9) and obtain
\[
\mu^{xu}(\operatorname{Ann}(M,N)\text{ crossed})
\le\frac{C}{N}\left[
M^2+\frac{\sum_{v\in\partial\Lambda_M}(G(x,v)+G(u,v))}{G(x,u)}
\right].
\tag{PM12}
\]
The surface sum is at most \(CM\), uniformly for its center in \(\Lambda_M\). Indeed each face is a two-dimensional square, and summing \((1+\max(|j|,|k|))^{-1}\) on a translated square of side \(O(M)\) is \(O(M)\). This argument includes \(u=v\); replacing every summand by \(C/M\) would incorrectly exclude that case.

The lower bound in (PM4) gives \(G(x,u)\ge cM^{-2}\). Therefore
\[
\boxed{\mu^{xu}(\operatorname{Ann}(M,N)\text{ crossed})
\le CM^3/N.}
\tag{PM13}
\]
The same statements for a vacuum color are simpler:
\[
\mu^\varnothing(\operatorname{Ann}(n,m)\text{ crossed})
\le C(1+n)^2/m,\qquad
\mu^\varnothing(\operatorname{Ann}(M,N)\text{ crossed})
\le CM^2/N.
\tag{PM14}
\]
They follow from (PM8) with \(A=\varnothing\). Equations (PM11)–(PM14) quantify exactly the two cuts used by the mixing switch.

## 6. The regular-scale concentration estimate really is available in dimension three

Choose separated regular radii \(p_1<\cdots<p_K\) in \([m,M/2]\). Set
\[
a_{xy}(u)=\frac{G(x,u)G(u,y)}{G(x,y)},\qquad
A_{xy}(p)=\sum_{u\in\mathbb A_y(p)}a_{xy}(u).
\]
For a sourced current and an independent vacuum, the usual finite switching expectation of \(1_{\{u\leftrightarrow x\}}\) is \(a_{xy}(u)\). Average the corresponding normalized occupation over the \(K\) scales to form \(U_i\), and put \(U=\prod_{i=1}^tU_i\). In a finite volume the same definitions use its own correlations; hence \(EU=1\) exactly.

For completeness, \(\mathbb A_y(p)\) has volume at least \(cp^3\). Rotate and reflect so that \(y_1=|y|_\infty>0\). The wedge
\[
3p/2\le z_1\le2p,\qquad |z_j|\le p/(8d)\quad(j>1)
\]
lies in \(\mathbb A_y(p)\), apart from harmless integer rounding. For any \(a\in\Lambda_{p/d}\), \(z_1-a_1\ge\sum_{j>1}|z_j-a_j|\). The coordinate cone form of MMS gives \(G(a,y)\le G(z,y)\). Thus the definition holds with room to spare. Annular comparability together with \(\chi_{2p}-\chi_p\ge c\chi_p\) gives \(G(x,z)\ge c\chi_p/p^3\) on the wedge. This and (PM10) imply
\[
A_{xy}(p)\ge c\chi_p.
\tag{PM15}
\]

Here is the second moment proof. The finite same-domain two-mark bound, obtained by switching and retained as ADC Proposition A.3, is
\[
P^{xy,0}(u,v\leftrightarrow x)
\le a_{xy}(u)a_{xy}(v)
\left[
\frac{G(x,y)}{G(u,y)}\frac{G(u,v)}{G(x,v)}
+\frac{G(x,y)}{G(v,y)}\frac{G(u,v)}{G(x,u)}
\right].
\tag{PM16}
\]
If \(u=v\), either the repeated-occurrence form is used or the exact first moment handles that diagonal separately.

For \(u\) on selected scale \(p_i\) and \(v\) on \(p_j\), \(i<j\), the first bracket term is at most \(1+C p_i/p_j\) by (PM10) and the relative gradient bound at \(p_j\). The second is at most \(C2^{-(j-i)}\). To verify the latter without a scale-index ambiguity, use annular comparability to bound it by \(CG(p_je_1)/G(p_ie_1)\); each successive selected radius is beyond the fixed dilation in (PM5), so every step loses a factor at least \(1/2\). The decay index is the rank difference \(j-i\) in the selected list, not the difference of two sparse dyadic labels. The chosen geometric separation also gives \(p_i/p_j\le2^{-(j-i)}\).

On a single scale, order the two far-source covariances, say \(G(u,y)\le G(v,y)\). Formula (PM16) bounds the joint visit by \(CG(u,v)a_{xy}(v)\), because \(G(x,u)/G(x,v)\) is bounded on that annulus. Summing \(u\) costs at most \(\chi_{4p}\le C\chi_p\le CA_{xy}(p)\), by (PM4) and (PM15). Then sum \(v\). Consequently
\[
E(U_i^2)\le1+C/K,\qquad
E(U-1)^2\le C_s/K.
\tag{PM17}
\]
The first inequality follows by summing \(O(2^{-|j-i|})\) off-diagonal errors and \(O(1)\) diagonal errors over the \(K^2\) scale pairs. For the product, independence of the \(t\) current/vacuum pairs gives \(EU^2=\prod_i EU_i^2\le(1+C/K)^t\). This proves the stated \(C_s/K\) estimate for fixed \(s\).

Every input just used is valid in dimension three: finite two-mark switching, regular-scale comparability and gradient, the susceptibility increment, MMS, and the separated-scale decay. No factor requiring \(d-3>0\), no bubble convergence, and no four-dimensional intersection theorem enters (PM17).

For finite-volume use, keep \(n,m,M,N,\mathbf x,\mathbf y\) and the finite list of intermediate vertices fixed, and use the finite correlations in (PM16). All diagram sums and denominators converge under free exhaustion. Thus the finite-volume second moments have \(\limsup E(U_\Gamma-1)^2\le C_s/K\). This is sufficient below; convergence of a nonlocal infinite-volume occupation event is not presumed.

## 7. A full-measure mixture bound from the switch

Define the actual probability weights
\[
\delta(\mathbf u,\mathbf x,\mathbf y)
=\prod_{i=1}^t
\frac{a_{x_i y_i}(u_i)}
{K A_{x_i y_i}(p_{j_i})},
\quad u_i\in\mathbb A_{y_i}(p_{j_i}),
\tag{PM18}
\]
and zero otherwise. The separated annuli do not overlap, and their sum over all \(\mathbf u\) is one. Let
\[
Q_{\mathbf x,\mathbf y}^{n,N}
=\sum_{\mathbf u}\delta(\mathbf u,\mathbf x,\mathbf y)\,
\mathcal L_{P_{\mathbf x,\mathbf u}}(L_n)
\otimes\mathcal L_{P_{\mathbf u,\mathbf y}}(O_N).
\tag{PM19}
\]
The vacuum colors occur in both factors as in (PM1).

In finite volume, augment every original color by an independent vacuum. For fixed total currents and intermediate marks \(\mathbf u\), let \(\mathsf G_{\mathbf u}\) mean that in each total there is a subcurrent \(k_i\) which is zero on the local edges, equals the total on the exterior edges, and has boundary \(\{u_i,y_i\}\) for \(i\le t\), empty otherwise.

Choose such a labeled subcurrent deterministically when it exists. Exchanging its two colors preserves the total and the common weight of each labeled allocation; summing allocations restores the exact factorial coefficients. It changes source conditions \((x_iy_i,\varnothing)\) to \((x_iu_i,u_iy_i)\); it preserves the original first local record and turns its exterior record into the second exterior record. This proves the switched identity for every measurable joint local/exterior count test, not merely products of two tests.

Reweight the original joint law by \(U_\Gamma\). Its total mass is one, and its TV distance from the original law is at most \(\tfrac12E|U_\Gamma-1|\). The good restrictions of this weighted law and of the finite-volume version of (PM19) are the same positive subprobability measure. Under the switched product law, failure of \(\mathsf G_{\mathbf u}\) is contained in the union of an outer crossing in the first color and an inner crossing in the second color, over the \(s\) pairs.

For clarity, on the absence of those crossings take \(k_i\) to be the sum of the first current restricted to components meeting \(\Lambda_N^c\) and the second current restricted to components meeting \(\Lambda_m^c\). The first selected components contain no source, and the second collection contains both \(u_i,y_i\) when sourced. The resulting subcurrent has exactly the required boundary and spatial restrictions. This verifies the total-current condition used in the switch.

Equations (PM11)–(PM14) imply a switched bad mass at most
\[
e_{\rm cut}=C_s\left((1+n)^2/m+M^3/N\right).
\]
Both full probability measures above have the same good submeasure, so their TV distance is at most this missing mass. Combining with (PM17) gives
\[
\boxed{
\left\|\mathcal L_{P_{\mathbf x,\mathbf y}}(L_n,O_N)
-Q_{\mathbf x,\mathbf y}^{n,N}\right\|_{\rm TV}
\le e(n,m,M,N):=
C_s\left(K^{-1/2}+(1+n)^2/m+M^3/N\right).
}
\tag{PM20}
\]

Here is the rigorous passage implicit in this statement. First prove the exact reweighting and switched-submeasure relations in arbitrary finite free \(\Gamma\), using its own \(G_\Gamma,a_\Gamma,A_\Gamma,\delta_\Gamma,U_\Gamma\). For each fixed finite exterior count projection, its original and mixed laws converge. The variance is bounded in the \(\limsup\) by the finite diagram argument at the end of section 6. The two annular crossing events are finite support cylinders, so their probabilities converge; their full-lattice limits are bounded in section 5 by separate reflected exhaustions. All intermediate sums are finite at the fixed radii. Thus (PM20) first holds for every finite count projection.

To obtain the full exterior sigma-algebra, use increasing finite edge sets. For any two probability laws \(P,Q\) on the countable product of integer-count spaces, put \(\lambda=P+Q\). The martingale conditional expectations of \(d(P-Q)/d\lambda\) converge in \(L^1(\lambda)\). Therefore the total variation of the full laws equals the supremum of the total variations of these finite projections. This promotes the uniform projected bound to (PM20). It does not require convergence of \(\mathsf G_{\mathbf u}\) or of \(U_\Gamma\) as nonlocal random variables.

## 8. Two regularization layers yield a growing-window rate

### First layer: regular far endpoints

Let \(L\) be large and take
\[
m_L=\lfloor L^{1/12}\rfloor,\qquad
M_L=\lfloor L^{1/4}\rfloor.
\tag{PM21}
\]
Regular-scale abundance with \(\gamma=5/2\), followed by fixed-factor thinning, gives \(K_L\ge c\log L\) between these radii. If \(n\le L^{1/48}\), the geometric requirements hold and
\[
e(n,m_L,M_L,L)
\le C_s\big((\log L)^{-1/2}+L^{-1/24}+L^{-1/4}\big)
\le C_s(\log L)^{-1/2}.
\tag{PM22}
\]

Suppose all coordinates of \(\mathbf y,\mathbf y'\), outside \(\Lambda_L\), lie in regular annuli. Then each \(\mathbb A_{y_i}(p_j)\) is the complete selected annulus. In (PM18), the factor \(G(x_i,y_i)^{-1}\) cancels between \(a\) and \(A\). By the regular gradient at the far endpoint, the remaining probability weight is within relative error \(C_sM_L/L\) of
\[
\delta_0(\mathbf u,\mathbf x)
=\prod_{i=1}^t
\frac{G(x_i,u_i)}
{K_L\sum_{v\in\operatorname{Ann}(p_{j_i},2p_{j_i})}G(x_i,v)}.
\tag{PM23}
\]
These selected scales are common to both endpoint arrays and every local test. Project (PM20) to the local record, compare the two normalized weight arrays, and obtain
\[
\sup_{\substack{\mathbf y,\mathbf y'\notin\Lambda_L\\
\text{each coordinate on a regular scale}}}
\left\|\mathcal L_{P_{\mathbf x,\mathbf y}}(L_n)
-\mathcal L_{P_{\mathbf x,\mathbf y'}}(L_n)\right\|_{\rm TV}
\le D_s(L):=C_s/\sqrt{\log L},
\quad n\le L^{1/48}.
\tag{PM24}
\]
This is already a local total-variation statement, uniform over the count events.

### Second layer: arbitrary far endpoints and their entire exterior

Use (PM21) with \(L=N\), and write \(m_0=m_N,M_0=M_N\). Every intermediate coordinate \(u_i\) in (PM19) is on a selected regular scale and has radius at least \(m_0\). Apply (PM24) at \(L_0=\lfloor m_0/2\rfloor\). The condition \(n\le N^{1/600}\) implies \(n\le L_0^{1/48}\) for all sufficiently large \(N\), since \(1/600<1/576\). The family of local laws
\[
\mathscr L=\{\mathcal L_{P_{\mathbf x,\mathbf u}}(L_n):
\delta(\mathbf u,\mathbf x,\mathbf y)>0
\text{ for some }\mathbf y\notin\Lambda_N\}
\]
has TV diameter at most
\[
d_N=D_s(L_0)\le C_s/\sqrt{\log N}.
\tag{PM25}
\]
The scale selection is independent of \(\mathbf y\), while each \(\mathbb A_y\) merely chooses a subset of these regular annuli. The same diameter therefore covers different arbitrary far endpoint arrays.

Let \(P\) denote the actual joint law and \(Q=\sum\delta L_{\mathbf u}\otimes O_{\mathbf u}\) its mixture in (PM19). Projection of (PM20) gives distance at most \(e=e(n,m_0,M_0,N)\) between each actual marginal and the corresponding mixture marginal. Convexity and (PM25) give
\[
\|Q-Q_{\rm loc}\otimes Q_{\rm ext}\|_{\rm TV}
\le \sum_{\mathbf u}\delta(\mathbf u)
\|L_{\mathbf u}-Q_{\rm loc}\|_{\rm TV}
\le d_N.
\tag{PM26}
\]
Tensor-product variation and the triangle inequality now yield
\[
\|P-P_{\rm loc}\otimes P_{\rm ext}\|_{\rm TV}
\le 3e+d_N\le C_s/\sqrt{\log N}.
\tag{PM27}
\]
There is no need to assume separate source-response control for every outer factor \(O_{\mathbf u}\). The diameter estimate contracts the mixture's local dependence while retaining its actual exterior marginal.

For two arbitrary arrays \(\mathbf y,\mathbf y'\notin\Lambda_N\), the local marginals of their two mixtures are convex combinations of the same family \(\mathscr L\). Their distance is at most \(d_N\). Equation (PM20) for the two original laws consequently gives
\[
\|\mathcal L_{P_{\mathbf x,\mathbf y}}(L_n)
-\mathcal L_{P_{\mathbf x,\mathbf y'}}(L_n)\|_{\rm TV}
\le 2e+d_N\le C_s/\sqrt{\log N}.
\tag{PM28}
\]
Equations (PM27)–(PM28) prove (PM3).

## 9. Passage to the original local IIC

At fixed \(N,n,\mathbf x\), send every far endpoint to infinity. Panis's Theorem 3.1 supplies the prescribed local current IIC limit for each color. Finite collections of integer counts take values in a countable discrete space. Their weak probability convergence is total-variation convergence: convergence of each atom and total mass one imply this by a finite-set approximation.

Passing (PM28) on the finite local count set gives
\[
\left\|\mathcal L_{P_{\mathbf x,\mathbf y}}(L_n)
-\mathcal L_{P_{\mathbf x,\infty}}(L_n)\right\|_{\rm TV}
\le C_s/\sqrt{\log N}.
\tag{PM29}
\]
For (PM27), first retain only a finite collection of exterior counts. Both the joint law and its product marginals converge on this countable discrete projection. Pass its TV bound, then exhaust the exterior edge set using the \(P+Q\) martingale argument from section 7. This gives
\[
\left\|\mathcal L_{P_{\mathbf x,\infty}}(L_n,O_N)
-\mathcal L_{P_{\mathbf x,\infty}}(L_n)
\otimes\mathcal L_{P_{\mathbf x,\infty}}(O_N)\right\|_{\rm TV}
\le C_s/\sqrt{\log N}.
\tag{PM30}
\]
The endpoint limit is always taken at fixed radii before using the uniform-in-radii theorem. There is no inference from the weak limit of a nonlocal IIC arm event. The IIC still has its forced source-to-infinity connection; the proof split it through an intermediate source and controlled unforced approaches on the two sides.

## 10. Printed issues, scope and the remaining original obstruction

The proof uses the mathematical identities above, not the following inconsistent printed forms:

* Panis (5.10) has \(\mathsf G\) on one side and \(\mathsf G^c\) on the other. The corresponding ADC (6.34) and the finite switch use the complement on both sides for a bad-mass estimate.
* Panis (5.23) and (5.26) attach the \(H/F\) labels to the opposite annuli from (5.11)–(5.12). The two required vacuum crossing bounds are (PM14).
* Panis (5.25) begins with an equality between a current crossing probability and a conditioned FK crossing probability. Proposition 2.5 gives domination for increasing events. Also \(u\) ranges up to \(M\), while its displayed finite inverse connection maximum is indexed by \(\Lambda_m\). Neither printed expression is needed here.
* In ADC Proposition 6.6, summable interscale covariance is indexed here by the rank in the selected regular list. A sparse set of dyadic labels need not contain every intermediate integer.
* The general prefactor printed in ADC (5.45) has the reverse ratio from that obtained by dividing its (5.49) by the MMS lower bound for the off-axis covariance. Only the regular-annulus consequence, where those axis values are comparable, is used and reconstructed above. The old correction to the Fourier prefactor in (5.35) remains in force.

The geometric improvement is consequential: it replaces the nonquantitative annular step in the three-dimensional current mixing proof by (PM11) and (PM13), and the switch yields full joint-count TV on a growing window. It does not replace a sourced arm by a vacuum arm, or remove a source normalizer without an actual ratio estimate.

The surviving rate comes from averaging \(K\asymp\log N\) regular scales and the \(K^{-1/2}\) concentration cost. Improving that cost to an integrable error, or proving a cancellation specific to the normalization observable, is still required for the original amplitude problem. No arbitrary bounded source-dependent reweighting with an uncontrolled normalizer is covered. Neither growing source cardinality nor arbitrary multi-pair sources in a single color are asserted by (PM3).

No mathematical computation, simulated source law, current-count cutoff or finite graph oracle was used. This manuscript and its new theorem await the parent and independent-agent proof audits. Earlier frozen manuscripts are unchanged.
