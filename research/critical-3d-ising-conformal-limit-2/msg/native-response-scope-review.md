# Finite graph scope of the response inequality

Date: 2026-10-06. Author: Lacia, source audit. This note reconstructs the local classical inequality behind [native-weighted-response.md](native-weighted-response.md). The conclusion applies to every finite free zero-field pair ferromagnet, with arbitrary nonnegative finite couplings and repeated source sites. The endpoint sum below is essential.

## Precise statement

Let
\[
\mu_H(\sigma)\propto
\exp\left(\sum_{\{u,v\}\in E(H)}K_{uv}\sigma_u\sigma_v\right),
\qquad G_{xy}=\langle\sigma_x\sigma_y\rangle,
\]
where each unordered edge occurs once. Define
\[
U_4(w,x,y,z)=
\langle\sigma_w\sigma_x\sigma_y\sigma_z\rangle
-G_{wx}G_{yz}-G_{wy}G_{xz}-G_{wz}G_{xy}.
\]
Then
\[
\begin{aligned}
0\le -U_4(w,x,y,z)
\le{}&G_{wx}(G_{wy}G_{wz}+G_{xy}G_{xz})\\
&+\sum_{\{u,v\}\in E(H)}K_{uv}
 (G_{yu}G_{zu}+G_{yv}G_{zv})
 \operatorname{Cov}(\sigma_w\sigma_x,\sigma_u\sigma_v).
\end{aligned}
\tag{1}
\]
In particular, for \(w_a\ge0\), \(M_w=\sum_aw_a\sigma_a\), and \(F_z=\sum_aw_aG_{az}\),
\[
\boxed{
2F_z^2\le
2\sum_aw_aF_aG_{az}^2+
\sum_{\{u,v\}\in E(H)}K_{uv}
(G_{zu}^2+G_{zv}^2)
\operatorname{Cov}(M_w^2,\sigma_u\sigma_v).
}
\tag{2}
\]
Thus the coefficient of the symmetric unordered-edge sum is one.

## Primary scope

[Kamijima–Sakai, arXiv:2501.06592v2](https://arxiv.org/pdf/2501.06592v2), Lemma 4.1, is stated inside a global torus and translation-invariant setup. Its proof in (4.15)–(4.19) is local. The Poisson bridge normalization in (3.7) is \(K_{uv}=\beta J_{uv}\) per unordered edge on a unit time circle. Its displayed asymmetric endpoint under an unordered-edge sum should not be copied literally into (1).

The detailed first-entrance proof is [Björnberg, arXiv:1205.3385v2](https://arxiv.org/pdf/1205.3385v2), (64)–(68). The entering bridge is labeled by which endpoint lies inside the explored component, so both orientations must be included. Translation invariance is used subsequently when summing susceptibility diagrams, not in this local argument.

The necessary representation and conditioning are developed on an arbitrary finite graph in [Björnberg–Grimmett, arXiv:0901.0328v2](https://arxiv.org/pdf/0901.0328v2), Section 2 and Section 3.1. Equations (3.1)–(3.4) permit general deleted space-time regions and nonnegative variable intensities. Lemma 3.3 is backbone factorization, and Section 4 proves switching before the later torus assumption. The first-entry bridge sum in (5.10) explicitly uses the directed convention \(\int dx\sum_{y\sim x}\). These facts justify the finite free extension, rather than a direct appeal to the global hypotheses of the later theorem.

## Normalized reconstruction

Write \(\mathcal Z=\sum_{\partial n=\varnothing}\prod_eK_e^{n_e}/n_e!\). For four formal marks define the normalized two-current quantity
\[
R_{bu,cv}(u\nleftrightarrow v)
=\frac1{\mathcal Z^2}
\sum_{\substack{\partial n_1=b\triangle u\\
                 \partial n_2=c\triangle v}}
w(n_1)w(n_2)
\mathbf1_{\{u\nleftrightarrow v\text{ in }n_1+n_2\}}.
\tag{3}
\]
All source sets use symmetric difference. Normalizing each two-current expression by \(\mathcal Z^2\) avoids an ambiguity from suppressed partition factors in the intermediate source formulas.

The switching identity starts the argument as
\[
-\frac12U_4(a,b,c,d)
=\frac1{\mathcal Z^2}
\sum_{\substack{\partial n_1=a\triangle b\\
                 \partial n_2=c\triangle d}}
w(n_1)w(n_2)\mathbf1_{\{a\leftrightarrow c\}}.
\tag{4}
\]
Adjoin an independent backbone from \(c\) to \(d\), and compare its avoidance of the \(a\)-component in an \(ab\)-sourced plus sourceless pair with the two-point function on the deleted domain. Backbone factorization, conditioning, and GKS give the comparison in (64)–(65) of the cited proof: the right side of (4) is bounded by the normalized event that this independent backbone hits that component.

There are two classical first-entry cases.

* If \(c\) is already in the component, switching gives \(G_{ac}G_{bc}G_{cd}\).
* Otherwise, the first entrance uses a bridge with inside endpoint \(u\) and outside endpoint \(v\). Removing that bridge costs its single Poisson intensity \(K_{uv}\). Factor the remaining backbone at the bridge; GKS bounds its inside tail by \(G_{ud}\). Switching and conditioning on the explored component bound the other factor by \(G_{au}R_{bu,cv}(u\nleftrightarrow v)\).

There is no cut contribution at zero transverse field. The two cases therefore give
\[
-\frac12U_4(a,b,c,d)
\le G_{ac}G_{bc}G_{cd}
+\sum_{(u,v)\in E^{\to}}
 K_{uv}G_{au}G_{du}
 R_{bu,cv}(u\nleftrightarrow v),
\tag{5}
\]
where \(E^{\to}\) contains both orientations of each edge.

Average (5) with its version under \(b\leftrightarrow c\), then multiply by two. Switching gives
\[
R_{bu,cv}(u\nleftrightarrow v)
+R_{cu,bv}(u\nleftrightarrow v)
=\operatorname{Cov}(\sigma_b\sigma_c,\sigma_u\sigma_v).
\tag{6}
\]
Indeed, in the four-source plus sourceless representation of this covariance, \(u\) and \(v\) are disconnected. Source parity forces exactly one of the two pair connections appearing on the left. Consequently,
\[
\begin{aligned}
-U_4(a,b,c,d)\le{}&
G_{ac}G_{bc}G_{cd}+G_{ab}G_{bc}G_{bd}\\
&+\sum_{(u,v)\in E^{\to}}
K_{uv}G_{au}G_{du}
\operatorname{Cov}(\sigma_b\sigma_c,\sigma_u\sigma_v).
\end{aligned}
\tag{7}
\]
Relabel \(a=y,b=w,c=x,d=z\). Replacing the directed sum by an unordered sum adds its two endpoint terms and gives (1).

## Repeated mark and contraction

To retain repeated physical sites without a collision convention in the backbone construction, place the four formal insertions at distinct imaginary times. At zero transverse field the Hamiltonian commutes with every spin insertion, so the correlations equal their classical values and are independent of these times. This proves (1) also when spatial marks coincide.

Set \(y=z\). Since \(\sigma_z^2=1\),
\[
-U_4(a,b,z,z)=2G_{az}G_{bz}.
\]
Multiply (1) by \(w_aw_b\) and sum \(a,b\). The first two terms become \(2\sum_aw_aF_aG_{az}^2\); linearity turns the edge covariance into \(\operatorname{Cov}(M_w^2,\sigma_u\sigma_v)\). This is (2), including diagonal source pairs.

The statement audited here is the finite local estimate and its source contraction. Susceptibility contraction uses translation invariance separately, as explained in [native-offcritical-mass.md](native-offcritical-mass.md).

The normalized reconstruction, finite scope, and repeated-mark contraction also pass the independent primary-source check recorded in [native-weighted-response-review.md](native-weighted-response-review.md).
