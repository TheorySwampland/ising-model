# Conditional magnetic mass bound

Written 2026-09-29. A critical covariance upper bound yields a conditional improvement of the magnetic correlation length bound in part of the admissible three-dimensional exponent range. The proof retains subcritical correlations both in the interior term of the Simon–Lieb inequality and throughout the integrated backbone derivative mechanism of [Panis, arXiv:2608.24868v1](https://arxiv.org/abs/2608.24868v1). It does not improve the boundary magnetization exponent in [the boundary note](boundary-magnetization-bound.md), and it does not prove the requested conformal limit. No novelty claim is made.

## Statement

Consider the prescribed nearest-neighbor Ising model on \(\mathbb Z^3\). Write

\[
G_\beta(x)=\langle\sigma_0\sigma_x\rangle^\mathrm f_{\beta,0},\qquad
\tau_h(x)=\langle\sigma_0;\sigma_x\rangle_{\beta_c,h},\qquad
Q(h)=\frac{m_c(h)}h,
\]

where the positive homogeneous field is dimensionless: its contribution to the Gibbs weight is \(\exp(h\sum_x\sigma_x)\). Assume

\[
G_{\beta_c}(x)\le C_0(1+|x|)^{-p},\qquad 1<p\le\frac32.
\tag{H}
\]

Here and below, \(|x|=\lVert x\rVert_\infty\), and constants may depend on \(p,C_0\) and the fixed model. Hypothesis (H) is conditional; it has not been established with an exponent in this interval for the actual three-dimensional model. In the target notation, \(p=2\Delta_\sigma\).

For sufficiently small \(h>0\),

\[
\tau_h(x)\le C(1+|x|)^{-p}
\exp\!\left(-c\frac{|x|}{\ell(h)}\right),
\tag{1}
\]

with the following permissible lengths:

\[
\begin{aligned}
\ell(h)&=Q(h) &&\text{for every }1<p\le3/2,\\
\ell(h)&=\min\{Q(h),Q(h)^{1/D(p)}\}
&&\text{if }1<p<3/2\text{ and }D(p)>0,\\
D(p)&=\frac{2p}{5-2p}-(3-2p)
=\frac{-4p^2+18p-15}{5-2p},\\
\ell(h)&=Q(h)^{2/3}\bigl(\log(e+Q(h))\bigr)^{2/3}
&&\text{if }p=3/2.
\end{aligned}
\tag{2}
\]

Thus the exponential correlation length is at most \(C\ell(h)\). The folded-set estimate improves the first, general bound precisely when

\[
D(p)>1\quad\Longleftrightarrow\quad
p>\frac{5-\sqrt5}{2}\simeq1.38197.
\tag{3}
\]

The weaker condition \(D(p)>0\) is equivalent to \(p>(9-\sqrt{21})/4\simeq1.10436\). In the intervening range, the \(Q(h)\) bound is stronger. Since \(m_c(h)\ge\tanh h\), small \(h\) gives \(Q(h)\ge1/2\); rounding lengths to positive integers only changes constants.

For \(9/7<p<3/2\), the response estimate already established in the boundary note is

\[
m_c(h)\le Ch^q,\qquad q=\frac{7p-9}{9p-9}.
\tag{4}
\]

In particular, when \((5-\sqrt5)/2<p<3/2\), equations (1)–(2) give a length upper bound \(Ch^{-(1-q)/D(p)}\), improving the baseline \(Ch^{-(1-q)}\). At \(p=3/2\), that note gives \(m_c(h)\le Ch^{1/3}\log(e/h)\), and therefore

\[
\ell(h)\le Ch^{-4/9}\bigl(\log(e/h)\bigr)^{4/3}.
\tag{5}
\]

## Source and dimension

The primary source is archived with [metadata and checksums](../input/arxiv/2608.24868v1/metadata.json); the derivation was checked against its [unchanged TeX source](../input/arxiv/2608.24868v1/source/HighdimIsingExtMagv3.tex). Its main mass-scaling theorems require \(d\ge4\), and those theorems are not applied here.

The backbone derivative proposition is explicitly stated for \(d\ge2\). Several subsequent statements are printed under \(d\ge4\), but their proofs separate into a combinatorial part and estimates on zero-field correlations. Below, the combinatorial arguments are retained in dimension three, while every needed correlation estimate is proved from (H) and the conditional susceptibility and sharp-length bounds. The supremum over deleted lattice edges is retained throughout; no monotonicity of \(K\) under arbitrary graph enlargement is assumed.

The source ingredients are its ordinary Simon–Lieb lemma, backbone proposition, comparison of \(K\) with truncated and zero-field correlations, sum-of-\(K\) proposition, backbone derivative proposition, Simon–Lieb inequality for \(K\), and folded-current switching lemma. The relevant source labels are `lem:SL`, `prop:backbone`, `prop:trunc vs K vs untrunc`, `prop: sum of K`, `prop: derivative K`, `lem: SL for K`, and `eq:switching where we move 0`.

## Backbone criterion

Let \(E\) be any set of deleted lattice edges; ghost edges implementing \(h\) remain present. Write \(K_{E^c,J,h}(u,v)\) for the source's sum of positive backbone weights over paths from \(u\) to \(v\) avoiding the ghost. The superscript \(S\) restricts these paths to vertices of \(S\). For interactions at most \(\beta_c\), its comparison and sum propositions give

\[
\begin{aligned}
\tau_h(x)&\le K_{\beta_c,h}(0,x),\\
K_{E^c,J,h}(u,v)&\le G_{\beta_c}(v-u),\\
\sum_v K_{E^c,J,h}(u,v)&\le C Q(h).
\end{aligned}
\tag{6}
\]

The last bound holds uniformly in \(E,J,u\), for sufficiently small positive \(h\). It follows from the source's sum-of-\(K\) estimate and GKS domination of the corresponding magnetization by \(m_c(h)\). The bound does not identify \(K\) with \(\tau_h\).

For a finite \(S\ni0\), put

\[
\Psi_{E,h}(S)=\beta_c
\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}
K_{E^c,\beta_c,h}^{S}(0,u).
\tag{7}
\]

Suppose a random set \(S\subset\Lambda_n\), containing zero almost surely, satisfies

\[
\sup_E\mathbb E\Psi_{E,h}(S)\le\frac12.
\tag{8}
\]

The source's random-set iteration then proves

\[
\sup_E K_{E^c,\beta_c,h}(0,x)
\le C(1+|x|)^{-p}e^{-c|x|/n}.
\tag{9}
\]

To check the dimension-dependent step, after \(k\asymp |x|/n\) iterations, stop while the last endpoint \(v\) remains within \(|x|/2\) of the origin. The remaining backbone is bounded by \(G_{\beta_c}(x-v)\le C(1+|x|)^{-p}\). Each iteration contributes at most \(1/2\), by averaging the first-step Simon–Lieb inequality and then taking the supremum over the evolving deleted edge set. For \(|x|=O(n)\), use (6) directly. This is exactly the source's argument with its infrared power replaced by (H); no other dimensional estimate occurs.

## General comparison length

Choose an integer radius \(r\) uniformly from \(\{n,\ldots,2n\}\), and let \(S=\Lambda_r\). Positivity of backbone weights gives \(K_{E^c,\beta_c,h}^{\Lambda_r}\le K_{E^c,\beta_c,h}\) by restriction of the path sum. Each vertex on a cube boundary has at most six outgoing lattice edges. Hence

\[
\begin{aligned}
\sup_E\mathbb E\Psi_{E,h}(\Lambda_r)
&\le\frac{6\beta_c}{n+1}\sup_E\sum_uK_{E^c,\beta_c,h}(0,u)\\
&\le C\frac{Q(h)}n.
\end{aligned}
\tag{10}
\]

Taking \(n\ge C Q(h)\) proves (8), with the containing cube \(\Lambda_{2n}\). This proves the first bound in (2). A single distribution of radii works for every \(E\); selecting a favorable radius separately for each \(E\) would not establish (8).

## Subcritical estimate

The boundary note derives, from (H), the following uniform bounds as \(t\downarrow0\):

\[
\begin{aligned}
\chi(\beta_c-t)&\le Ct^{-\gamma},&
\gamma&=\frac{3-p}{p},\\
L(\beta_c-t)&\le Ct^{-\nu},&
\nu&=\frac{5-2p}{2p},\qquad 1<p<3/2.
\end{aligned}
\tag{11}
\]

At \(p=3/2\),

\[
\chi(\beta_c-t)\le Ct^{-1}\log(e/t),\qquad
L(\beta_c-t)\le Ct^{-2/3}\bigl(\log(e/t)\bigr)^{2/3}.
\tag{12}
\]

Here \(L\) is the sharp length with threshold \(1/2\) used in that note. Its defining property provides a deterministic set \(A\ni0\), of diameter \(O(L)\), with \(\varphi_{\beta'}(A)<1/2\), where \(\beta'=\beta_c-t\). Every translate of this witness has the same exit-kernel mass. The source sometimes uses threshold \(1/4\); the proof below only needs the existing threshold \(1/2\), so no comparison of differently defined lengths is required.

## Folded set estimate

Let \(\mathcal S_n\subset\Lambda_{n-1}\) be the intersection of the six folded-current sets constructed in the source, with the sourceless current sampled at \(\beta_c\). Its switching lemma gives

\[
\mathbb P(0\notin\mathcal S_n)\le6G_{\beta_c}(2ne_1)\le Cn^{-p}.
\tag{13}
\]

For a fixed \(\kappa<1\) and \(u\in\Lambda_{\kappa n}\), define \(\varphi_c^u(S)=\beta_c\sum_{x\in S,y\notin S,x\sim y}\langle\sigma_u\sigma_x\rangle^\mathrm f_{S,\beta_c,0}\), taking it to be zero when \(u\notin S\). The translated reflected-correlation calculation gives

\[
\sup_{u\in\Lambda_{\kappa n}}\mathbb E\varphi_c^u(\mathcal S_n)
\le C R(n),\qquad R(n)=n^{3-2p}.
\tag{14}
\]

Here the constant may depend on \(\kappa\); we only use fixed choices at most \(3/4\). For one reflecting plane, split the source's sum at \(x_1=(1+\kappa)n/2\). Away from that plane, the reflected second correlation is \(O(n^{-p})\), and the sum of the first correlation over a cube is \(O(n^{3-p})\). This part is \(O(n^{3-2p})\). Near the plane, the additive gradient estimate from [the two-point note](two-point-regularity.md) bounds the reflected difference by \(Ck n^{-p-1}\), where \(k\) is the distance to the plane. Summing over its \(O(n^2)\) transverse sites gives

\[
Cn^{1-p}\sum_{k=1}^{O(n)}k(1+k)^{-p}
\le Cn^{3-2p}.
\]

The six planes and the finite set of lattice isometries change only the constant. At \(p=3/2\), \(R(n)=1\); this reflected estimate has no logarithm because \(p<2\).

Put \(J_0=\beta'\) on edges inside \(\Lambda_{n/2}\), and \(J_0=\beta_c\) elsewhere. The useful improvement over replacing every correlation by its critical value is

\[
\mathbb E\varphi_{J_0}(\mathcal S_n)
\le Cn^{-p}\chi(\beta')
+Ce^{-cn/L(\beta')}R(n).
\tag{15}
\]

This estimate is needed only when \(L(\beta')\le c_0 n\), for a sufficiently small fixed \(c_0\). Its proof retains the inside-target term of the ordinary Simon–Lieb inequality.

Choose the witness \(A\) from (11)–(12). For a central vertex \(u\in\mathcal S_n\), apply that inequality inside \(\mathcal S_n\), using \(\mathcal S_n\cap(u+A)\) as the separating set. After summing over boundary edges \(xy\) of \(\mathcal S_n\), the inside-target contribution is

\[
H_u=\sum_{\substack{x\in\mathcal S_n\cap(u+A)\\y\notin\mathcal S_n,\ y\sim x}}
J_{0,xy}\,
\langle\sigma_u\sigma_x\rangle^\mathrm f_{\mathcal S_n\cap(u+A),\beta',0}.
\tag{16}
\]

The witness translates and their exterior vertex boundaries are kept inside \(\Lambda_{n/2}\), so all their local and exit couplings equal \(\beta'\). A direct bound suffices for their local expectations. The same one-face connection identity used to prove (13), now started at a deep vertex \(y\), gives

\[
\mathbb P(y\notin\mathcal S_n)
\le\sum_{\text{six faces}}G_{\beta_c}(\mathcal R_{\text{face}}y-y)
\le Cn^{-p},\qquad y\in\Lambda_{\kappa n},\quad\kappa<1.
\tag{16a}
\]

Bound the local correlation in (16) by the deterministic homogeneous correlation on \(u+A\), drop the event \(x\in\mathcal S_n\), and use (16a) for the remaining boundary event \(y\notin\mathcal S_n\). Summing the deterministic correlation gives

\[
\mathbb EH_u\le Cn^{-p}\chi(\beta').
\tag{17}
\]

This step makes no switching assertion for the mixed interaction \(J_0\).

Enlarge each exit kernel from \(\mathcal S_n\cap(u+A)\) to the deterministic translate \(u+A\). GKS gives an upper bound by its homogeneous \(\beta'\) kernel, whose total mass is below \(1/2\). Iterate \(k\asymp n/(L(\beta')+1)\) times, stopping early enough that all local translates remain in \(\Lambda_{n/2}\) and all final origins remain in \(\Lambda_{n/2}\). The local expectations (17) sum geometrically. The remaining term is bounded, using \(J_0\le\beta_c\) and (14), by \(C2^{-k}R(n)\). This proves (15), including bounded \(L\) by adjusting constants.

For comparison, estimating the local term only at criticality gives \(Cn^{-p}r^{3-p}\) for a core of radius \(r\). A core of fixed relative radius would cost \(n^{3-2p}\), which grows when \(p<3/2\). The retained subcritical susceptibility in (15) is what removes that loss.

## Derivative estimate

Interpolate the cooled interactions from \(J_0\) to \(\beta_c\), keeping the external field equal to \(h\). The source's backbone derivative proposition and path splitting at a visited endpoint imply

\[
\begin{aligned}
\mathbb E\Psi_{E,h}(\mathcal S_n)
\le{}&2\mathbb E\varphi_{J_0}(\mathcal S_n)\\
&+Ct\sup_{0\le s\le1}
\sum_{u\in\Lambda_{n/2}}
K_{E^c,J(s),h}(0,u)
\mathbb E\varphi_c^u(\mathcal S_n).
\end{aligned}
\tag{18}
\]

This is the source's derivative lemma in dimension three. In its proof, a differentiated edge must meet the backbone; splitting at that meeting point leaves one factor \(K_{E^c,J(s),h}(0,u)\) and one zero-field finite-domain correlation, bounded by its critical value. The only other factors are the lattice degree and a bound on the logarithmic derivative of \(\tanh J_e\), uniform for \(J_e\ge\beta_c/2\). None of these steps requires \(d\ge4\).

Strictly, use (18) with the folded-set law conditioned on \(0\in\mathcal S_n\). By (13), its conditioning probability is at least \(1/2\) for large \(n\). Every nonnegative expectation in (14)–(15) then changes by at most a factor two. Equations (6), (14), (15), and (18) give, uniformly in the deleted edge set,

\[
\mathbb E\Psi_{E,h}(\mathcal S_n)
\le C\left[
n^{-p}\chi(\beta')
+e^{-cn/L(\beta')}R(n)
+tR(n)Q(h)\right].
\tag{19}
\]

This is a bound on \(\sup_E\mathbb E\Psi_{E,h}\), with a single conditioned law. It is not an interchange of expectation and supremum.

## Integration through the subcritical regime

For \(1<p<3/2\), retain the subcritical correlation inside the derivative instead of replacing it by its critical value in (18). Use a slightly larger cooled box: for \(0\le s\le t_0\), let \(J_s=\beta_c-s\) on edges inside \(\Lambda_{3n/4}\), and \(J_s=\beta_c\) elsewhere. Here \(t_0\in(0,\beta_c/2)\) is fixed, and \(s\) measures the cooling depth. Set \(\beta_s=\beta_c-s\), \(L_s=L(\beta_s)\), and

\[
\Phi_s^u(S)=\beta_c
\sum_{\substack{x\in S,y\notin S\\x\sim y}}
\langle\sigma_u\sigma_x\rangle^\mathrm f_{S,J_s,0}.
\tag{20}
\]

This definition keeps the boundary multiplier fixed at \(\beta_c\); its ratio to any actual boundary coupling is at most two. Set \(\Phi_s^u=0\) when \(u\notin S\).

For \(u\in\Lambda_{n/2}\), repeat the witness iteration proving (15), starting at \(u\). Stop while each witness translate and its exterior vertex boundary remain inside \(\Lambda_{3n/4}\). Every local reward is bounded using (16a); every terminal origin remains a fixed fraction of \(n\) from the folded faces. Therefore

\[
\sup_{u\in\Lambda_{n/2}}\mathbb E\Phi_s^u(\mathcal S_n)
\le Cn^{-p}\chi(\beta_s)+Ce^{-cn/L_s}R(n).
\tag{21}
\]

If \(L_s\) is too large to fit a witness with the prescribed margin, use (14): \(e^{-cn/L_s}\) is then bounded below by a fixed positive constant. Thus (21) holds for every \(0<s\le t_0\), after changing constants. All folded expectations in the remainder of this section may be conditioned on \(0\in\mathcal S_n\), as justified after (18).

For the complementary derivative origins, the needed bound concerns the sum of backbone weights:

\[
\sup_E\sum_{u\in\Lambda_{3n/4}\setminus\Lambda_{n/2}}
K_{E^c,J_s,h}(0,u)
\le C Q(h)e^{-cn/L_s}.
\tag{22}
\]

Use the source's linear first-exit backbone expansion before replacing its residual kernel by a pointwise maximum. Iterate exits from translates of a \(\beta_s\) witness \(k\asymp n/(L_s+1)\) times, stopping while all prefixes and witness boundaries stay inside a fixed smaller cooled cube, for example \(\Lambda_{n/4}\). Every target in the displayed annulus lies outside each such witness. Each exit kernel has total mass at most \(\varphi_{\beta_s}(A)<1/2\), uniformly in previously deleted edges: restrict its positive backbone paths to the witness and use the zero-field comparison there. These exits use the actual coupling \(\beta_s\), not the fixed multiplier \(\beta_c\) in (20).

After these exits, sum the target \(u\) before taking any supremum over residual graphs. For each fixed prefix, the remaining sum is at most \(CQ(h)\), by (6). The source orders each physical edge before the ghost edge at its starting vertex; a prefix using only physical edges therefore erases no ghost edges. The residual graph retains the homogeneous field, so (6) remains applicable at every generation. The result is \(C2^{-k}Q(h)\). For large \(L_s\), (6) proves (22) directly. This introduces no volume factor and does not exchange a sum with a pointwise maximum.

Let \(\Psi_{E,J_s,h}\) use the same fixed boundary multiplier \(\beta_c\) as (7). Before the last critical domination in the source's derivative proof, one has

\[
-\frac{d}{ds}\mathbb E\Psi_{E,J_s,h}(\mathcal S_n)
\le C\sum_{u\in\Lambda_{3n/4}}
K_{E^c,J_s,h}(0,u)\,
\mathbb E\Phi_s^u(\mathcal S_n).
\tag{23}
\]

This is a bound in the direction of increasing the cooled interactions; it asserts neither an absolute derivative bound nor monotonicity of \(K\). Apply (21) and (6) to central origins, and (22) and (14) to the outer annulus. Using also the critical bound on the whole sum gives

\[
-\frac{d}{ds}\mathbb E\Psi_{E,J_s,h}(\mathcal S_n)
\le C Q(h)\min\left\{
R(n),\ n^{-p}\chi(\beta_s)+R(n)e^{-cn/L_s}
\right\}.
\tag{24}
\]

At the fixed starting depth \(t_0\), (15), with the changed interior cubes, bounds the expected \(\Psi\) by \(O(n^{-p}+R(n)e^{-cn})\), uniformly in \(E,h\). Choose \(t_0\) small enough that (11) applies on \((0,t_0]\). Then \(\chi(\beta_s)\le Cs^{-\gamma}\) and \(e^{-cn/L_s}\le e^{-c'n s^\nu}\). Integrate (23) from \(t_0\) down to zero and split at \(\delta=n^{-1/\nu}\).

The interval \((0,\delta)\) costs at most \(CQ(h)R(n)\delta\). The exponential term has the same order, since \(\int_0^{t_0}e^{-c'n s^\nu}\,ds\le Cn^{-1/\nu}\). On \((\delta,t_0)\), the susceptibility contribution is bounded, because \(\gamma>1\), by

\[
CQ(h)n^{-p}\int_\delta^{t_0}s^{-\gamma}\,ds
\le CQ(h)n^{-B},\qquad
B=p-\frac{\gamma-1}{\nu}.
\tag{25}
\]

Writing \(D=1/\nu-(3-2p)\), one has

\[
B-D=\frac{(3-p)(3-2p)}{5-2p}>0.
\tag{26}
\]

Thus the susceptibility contribution decays faster, and

\[
\sup_E\mathbb E\Psi_{E,h}(\mathcal S_n)
\le o(1)+CQ(h)n^{-D},\qquad n\to\infty.
\tag{27}
\]

The \(o(1)\) is uniform in \(E,h\). When \(D>0\), taking \(n\ge C Q(h)^{1/D}\), above a fixed starting scale, establishes (8). This proves the middle bound in (2), without a logarithmic loss. Combining it with (10) gives the stated minimum.

These integrations may first be performed on finite graphs, where all derivatives are ordinary derivatives of finite-volume expectations. The backbone comparison bounds are uniform in the graph and integrable in the cooling parameter. Passing to the infinite-volume backbone expansion therefore preserves the integrated inequalities; differentiation at \(s=0\) in the infinite system is unnecessary.

## Endpoint scale

At \(p=3/2\), use (19) and choose

\[
t=Tn^{-3/2}\log n.
\tag{28}
\]

For large \(n\), (12) gives

\[
n^{-3/2}\chi(\beta')\le C/T,\qquad
L(\beta')/n\le CT^{-2/3}.
\]

Because \(R(n)=1\), the first two terms in (19) become sufficiently small by choosing \(T\) large, then fixing a sufficiently large starting scale. The remaining cost is \(CTQ(h)n^{-3/2}\log n\). Taking

\[
n=\left\lceil C\bigl[Q(h)\log(e+Q(h))\bigr]^{2/3}\right\rceil
\]

with \(C\) large after \(T\), and increasing the fixed lower cutoff if necessary, proves the endpoint in (2). Substituting the endpoint response estimate gives (5).

## Boundary comparison and limitation

The thermal length exponent \(\nu\) in (11) obeys

\[
D(p)-\frac1\nu=-(3-2p)<0,
\qquad 1<p<3/2.
\tag{29}
\]

Thus the magnetic-length power suggested by (2) and (4) would give the boundary power \(qD(p)/(1-q)\), smaller than the already proved \(q/[\nu(1-q)]\). The result is a useful magnetic mass bound where (3) holds; it is not a stronger boundary exponent. At the endpoint, the powers agree, but (5) by itself does not remove the logarithms in the established boundary estimate.

The remaining scope limits are substantive. The argument assumes (H), uses subcritical susceptibility and length estimates that are conditional on it, and gives an upper correlation length bound rather than an asymptotic or a matching lower bound. It neither establishes a magnetic exponent nor supplies the matching response upper bound required to close the [Lee–Yang non-Gaussianity route](lee-yang-route.md).

## Review

The complete written proof and the relevant archived primary-source arguments passed independent review by the research lead and by the compactness-route reviewer on 2026-09-29. Both checked retention of the actual subcritical suffix in the derivative, the local witness margin, the sum over outer targets before taking a maximum, preservation of ghost edges, uniformity over deleted lattice edges, the cooling-depth integral, the endpoint logarithms, and the stated scope limitation. Separate independent checks verified the two spatial estimates used in (21)–(22). No correction remains outstanding from these reviews.
