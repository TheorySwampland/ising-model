# Source-component occupation on a white sequence

Written 2026-10-02. Along a hypothetical white covariance tangent of the prescribed critical Ising model, a broad positive source experiment has a concrete geometric limit: its full double-current component collapses to a single macroscopic point, while its occupation divided by the susceptibility retains a nonzero first moment and a bounded second moment. Every limiting occupation measure is therefore a random atom. The normalized Green potential of that component is not tight: for each fixed threshold, its exceedance probability has limit inferior at least one half. This is a statement about the actual current law.

The conclusion holds uniformly over finite free outer graphs containing one fixed macroscopic cube. A separate bubble scale still gives source-uniform exponential occupation bounds on smaller cubes. Neither statement contradicts criticality or excludes the white endpoint.

## Setting and conclusion

Use the prescribed infinite critical free state and write

\[
G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\mathrm f},
\qquad \chi_N=\sum_{|z|_\infty\le N}G(z),
\qquad b_N=(N^3\chi_N)^{-1/2}.
\tag{1}
\]

Assume, along integers \(N\to\infty\), the hypothetical white condition

\[
\nu_N=\frac1{\chi_N}\sum_zG(z)\delta_{z/N}
\longrightarrow\delta_0.
\tag{2}
\]

Convergence here is the local covariance-measure convergence used in the [white domain-transfer theorem](white-tangent-domain-transfer.md#statement). In particular, \(\chi_{rN}/\chi_N\to1\) for every fixed \(r>0\), with integer rounding understood. All limits below use this same sequence; no susceptibility power law or rate is assumed.

Choose fixed open coordinate cubes \(D,Q\) with \(\overline D\subset Q\), and a nonzero \(f\in C_c^\infty(D)\), \(f\ge0\). Let \(\mathscr H_N\) consist of all finite free subgraphs \(H\) of the critical nearest-neighbor lattice that contain every vertex and nearest-neighbor edge of \(Q_N=\{x:x/N\in Q\}\). Other vertices and lattice edges may be present. Every present edge has coupling \(\beta_c\). Put

\[
\begin{gathered}
w_x=b_Nf(x/N),\qquad
F_{H,N}(z)=\sum_xw_xG_H(x,z),\\
v_{H,N}=\sum_{x,y}w_xw_yG_H(x,y),
\qquad v_f=\int f^2>0.
\end{gathered}
\tag{3}
\]

For all sufficiently large \(N\), these weights are nonzero. Under the [positive source law](current-source-occupation.md#finite-source-law), choose ordered endpoints with probability \(w_xw_yG_H(x,y)/v_{H,N}\), then independent currents with sources \(\{x\}\mathbin\triangle\{y\}\) and \(\varnothing\). Let \(C\) be the entire component of the first endpoint in their union support, including its marked singleton when appropriate. Denote this law by \(\mathbb Q_{H,N}\), and define

\[
\begin{gathered}
X_{H,N}=x/N,\qquad D_N=\{z:z/N\in D\},\\
\mu_{H,N}=\frac1{\chi_N}\sum_{z\in C\cap D_N}\delta_{z/N},
\qquad T_{H,N}=\mu_{H,N}(\overline D),\\
R_{H,N}=\sup_{u\in D_N}
\frac{N^3}{\chi_N^2}\sum_{z\in C\cap D_N}G(u-z).
\end{gathered}
\tag{4}
\]

The potential uses the infinite-volume kernel, even though the component is sampled in a finite graph. All statements are uniform in \(H\in\mathscr H_N\):

\[
\boxed{
\begin{gathered}
\mathbb E_{\mathbb Q_{H,N}}T_{H,N}\longrightarrow1,
\qquad
\limsup_N\sup_{H\in\mathscr H_N}
\mathbb E_{\mathbb Q_{H,N}}T_{H,N}^2\le2,\\
\sup_{H\in\mathscr H_N}
\mathbb Q_{H,N}\bigl(\operatorname{diam}_\infty C>\varepsilon N\bigr)
\longrightarrow0\quad\text{for every }\varepsilon>0,\\
\liminf_N\inf_{H\in\mathscr H_N}
\mathbb Q_{H,N}(R_{H,N}>L)\ge\tfrac12
\quad\text{for every finite }L>0.
\end{gathered}
}
\tag{5}
\]

For any choice of these outer graphs, the joint laws of \((X_{H,N},\mu_{H,N})\) are tight, with the measure coordinate viewed as a finite positive measure on \(\overline D\). Every subsequential limit has the form

\[
\boxed{
(X,Z\delta_X),\qquad
\mathbb P(X\in dx)=\frac{f(x)^2}{v_f}\,dx,
\qquad Z\ge0,
\qquad \mathbb E[Z\mid X]=1,
\qquad \mathbb EZ^2\le2.
}
\tag{6}
\]

No independence between \(X\) and \(Z\), or almost sure strict positivity of \(Z\), is asserted.

## A free-graph current screen

First transfer the [common-torus current screen](reflected-current-screen.md#common-torus) to finite free outer graphs. This step concerns a finite current event and does not require an infinite-current component law.

Fix a finite lattice cube \(\Lambda\), its external vertex boundary \(B\), and marked vertices \(x,y\in\Lambda\), allowing \(x=y\). In a finite nearest-neighbor lattice graph \(V\) containing the induced cube and its boundary, write the unnormalized hitting and avoidance masses as

\[
\begin{gathered}
\mathsf H_{xy}^{V}(B)
=G_V(x,y)\mathbf P_V^{xy,\varnothing}(C\cap B\ne\varnothing),\\
\mathsf K_{xy}^{V}(B)=G_V(x,y)-\mathsf H_{xy}^{V}(B).
\end{gathered}
\tag{7}
\]

Zero-correlation pairs have zero mass. Avoidance means that the source component is contained in \(\Lambda\). With the connected current coefficients \(\mathcal K_S^{xy}\) defined in the [occupation note](current-source-occupation.md#exact-component-background), exact component factorization gives

\[
\mathsf K_{xy}^{V}(B)
=\sum_{\substack{S\subseteq\Lambda\\x,y\in S}}
\mathcal K_S^{xy}
\left(\frac{Z_{V\setminus S}}{Z_V}\right)^2.
\tag{8}
\]

Here \(Z_V\) is the sourceless current partition function, equal to the spin partition function divided by \(2^{|V|}\). Thus adjoining isolated vertices changes neither partition function nor any ratio in (8).

Keep the induced graph on \(\Lambda\) fixed while adding exterior vertices or increasing couplings on edges not wholly inside \(\Lambda\). The coefficients in (8) are unchanged. For each added edge \(e=\{u,v\}\), differentiation gives

\[
\frac{\partial}{\partial J_e}
\log\frac{Z_{V\setminus S}}{Z_V}
=G_{V\setminus S}(u,v)-G_V(u,v)\le0,
\tag{9}
\]

where the first term is zero if an endpoint is deleted. The inequality is GKS domain monotonicity. Consequently, the avoidance mass decreases, whereas \(G_V(x,y)\) increases. The hitting mass \(\mathsf H_{xy}^{V}(B)\) therefore increases under these exterior additions.

Embed a finite free outer graph in an increasingly large even torus and add the missing edges. All added edges lie outside the unchanged induced cube or cross its boundary. On that common torus, the six-face union bound and the reflected-current estimate apply. Critical uniqueness passes the finitely many reflected spin correlations to the prescribed infinite state, as in the [critical-state passage](reflected-current-screen.md#critical-state-passage). If \(\theta_1,\ldots,\theta_6\) are the coordinate reflections in the six boundary planes, this proves

\[
\boxed{
\mathsf H_{xy}^{H}(B)
\le2\sum_{j=1}^6G(x-\theta_jy).
}
\tag{10}
\]

The statement is uniform over such finite free outer graphs. The companion fixed planes on the torus are used before the limit, exactly as in the common-torus proof. Multiplying (10) by any nonnegative source weights supported in \(\Lambda\) and summing gives

\[
v_{H,N}\,\mathbb Q_{H,N}(C\not\subseteq\Lambda)
\le2\sum_{j=1}^6\sum_{x,y}w_xw_yG(x-\theta_jy).
\tag{11}
\]

## Uniform mean profile and second moment

Set

\[
a_{H,N}(z)=\frac{F_{H,N}(z)}{b_N\chi_N}
=\frac1{\chi_N}\sum_xf(x/N)G_H(x,z).
\tag{12}
\]

The white approximate-identity property gives convergence to \(f(z/N)\), uniformly for \(z/N\in\overline D\), when \(G_H\) is replaced by \(G\). To transfer it uniformly to every permitted outer graph, use
\(G_{Q_N}\le G_H\le G\).
The [pointwise free-domain loss](white-tangent-domain-transfer.md#vanishing-image-loss-along-a-white-tangent), equation (14), gives

\[
\frac{N^3}{\chi_N}
\sup_{x/N\in\operatorname{supp}f,\ z/N\in\overline D}
\bigl(G(x-z)-G_{Q_N}(x,z)\bigr)\longrightarrow0.
\]

Summing this loss against \(f/\chi_N\) proves

\[
\boxed{
\sup_{H\in\mathscr H_N}\sup_{z\in D_N}
|a_{H,N}(z)-f(z/N)|\longrightarrow0,
\qquad
\sup_{H\in\mathscr H_N}|v_{H,N}-v_f|\longrightarrow0.
}
\tag{13}
\]

For the variance assertion, use the exact identity
\(v_{H,N}=N^{-3}\sum_xf(x/N)a_{H,N}(x)\).
In particular, all source normalizations are bounded away from zero, uniformly in the outer graph.

The exact one-visit identity and the endpoint marginal now give, for every continuous \(g\) on \(\overline D\),

\[
\begin{aligned}
\mathbb E_{\mathbb Q_{H,N}}\mu_{H,N}(g)
&=\frac1{\chi_Nv_{H,N}}\sum_{z\in D_N}g(z/N)F_{H,N}(z)^2\\
&=\frac1{N^3v_{H,N}}\sum_{z\in D_N}g(z/N)a_{H,N}(z)^2
\longrightarrow\frac{\int gf^2}{v_f},\\
\mathbb E_{\mathbb Q_{H,N}}g(X_{H,N})
&=\frac1{N^3v_{H,N}}\sum_xg(x/N)f(x/N)a_{H,N}(x)
\longrightarrow\frac{\int gf^2}{v_f}.
\end{aligned}
\tag{14}
\]

These limits are uniform in \(H\). The first gives \(\mathbb ET_{H,N}\to1\).

The full-component two-visit bound in [Aizenman–Duminil-Copin, Appendix A.2, Proposition A.3](https://arxiv.org/abs/1912.07973v4), also available in the [archived TeX source](../input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex), has a finite-volume proof and includes repeated labels. After averaging its two Green-chain terms over the positive source endpoints, it yields

\[
\mathbb Q_{H,N}(u,v\in C)
\le\frac{2}{v_{H,N}}
F_{H,N}(u)G_H(u,v)F_{H,N}(v).
\tag{15}
\]

Consequently,

\[
\mathbb E_{\mathbb Q_{H,N}}T_{H,N}^2
\le\frac{2}{v_{H,N}N^3\chi_N}
\sum_{u,v\in D_N}a_{H,N}(u)G_H(u,v)a_{H,N}(v)
=2+o(1),
\tag{16}
\]

uniformly in \(H\). To justify the last expression, replace both \(a_{H,N}\) factors by \(f\), using (13). The error tends to zero because every covariance row sum over \(D_N\) is at most \(\chi_{c_DN}=O(\chi_N)\). With both replacements, the normalized sum is exactly \(v_{H,N}\), since \(f\) is supported in \(D\).

## Collapse of the full component

Fix \(\varepsilon>0\). Choose finitely many nonnegative smooth functions \(\psi_i\) with \(\sum_i\psi_i^2=1\) on \(\operatorname{supp}f\), such that \(f_i=f\psi_i\) is compactly supported strictly inside a coordinate cube \(U_i\subset D\) of diameter less than \(\varepsilon/2\). Zero functions are omitted. Such a squared partition is obtained by dividing a finite smooth cover by the square root of the sum of its squares.

Let \(v_{i,H,N}\) and \(\mathbb Q_{i,H,N}\) denote the variance and source law for \(b_Nf_i\). Cauchy–Schwarz gives the endpointwise inequality

\[
\sum_i f_i(x/N)f_i(y/N)
\le f(x/N)f(y/N).
\]

The conditional current law at fixed endpoints is identical in these experiments. Hence there is the exact submeasure relation

\[
\sum_i\frac{v_{i,H,N}}{v_{H,N}}\mathbb Q_{i,H,N}
\le\mathbb Q_{H,N},
\qquad
\sum_i\frac{v_{i,H,N}}{v_{H,N}}\longrightarrow1
\quad\text{uniformly in }H.
\tag{17}
\]

The convergence follows from (13) applied to the finite family \(f_i\), since \(\sum_i\int f_i^2=\int f^2\).

Apply (11) to the lattice cube approximating each \(U_i\). Each source support stays a fixed positive macroscopic distance from its faces. The [white separated-point estimate](white-tangent-domain-transfer.md#vanishing-image-loss-along-a-white-tangent) gives

\[
\frac{N^3}{\chi_N}
\sup_{cN\le|z|_\infty\le C N}G(z)\longrightarrow0
\quad\text{for fixed }0<c<C<\infty.
\tag{18}
\]

Every reflected covariance on the right of (11) therefore tends to zero. Each \(v_{i,H,N}\) converges uniformly to \(\int f_i^2>0\), so \(\mathbb Q_{i,H,N}(C\not\subset U_{i,N})\to0\), uniformly in \(H\). Equation (17) leaves vanishing residual mass. Since the diameter of \(U_{i,N}\) is less than \(\varepsilon N\) for large \(N\), this proves the component-collapse assertion in (5). The partition is chosen at fixed \(\varepsilon\) before taking \(N\to\infty\).

The root always lies in the fixed compact support of \(f\), and (16) makes the occupation masses tight. On the collapse event, the occupation measure is arbitrarily close to \(T_{H,N}\delta_{X_{H,N}}\) in the weak topology. This proves the form of every limit in (6). The second-moment bound makes the first moments uniformly integrable. Passing (14) to a joint limit gives
\(\mathbb E[Zg(X)]=\mathbb Eg(X)\) for every continuous \(g\), which is precisely \(\mathbb E[Z\mid X]=1\). Lower semicontinuity gives \(\mathbb EZ^2\le2\).

## Actual potential non-tightness

Take \(\varepsilon>0\) smaller than a fixed fraction of the distance from \(\operatorname{supp}f\) to \(D^c\). On \(\operatorname{diam}_\infty C\le\varepsilon N\), the entire component is contained in \(D_N\), within distance \(\varepsilon N\) of its root \(x\). The query cube \(A=B_\infty(x,2\varepsilon N)\) is also contained in \(D_N\). Averaging the potential over that cube gives the deterministic bound

\[
\begin{aligned}
R_{H,N}
&\ge\frac{N^3}{\chi_N^2|A|}
\sum_{z\in C}\sum_{u\in A}G(u-z)\\
&\ge c\,\varepsilon^{-3}
T_{H,N}\frac{\chi_{\lfloor\varepsilon N\rfloor}}{\chi_N}.
\end{aligned}
\tag{19}
\]

For each \(z\in C\), its radius-\(\varepsilon N\) cube is contained in \(A\), which proves the second inequality. The factor \(c>0\) is numerical, and harmless rounding is absorbed for large \(N\). The susceptibility ratio tends to one at each fixed \(\varepsilon\).

For \(0<m<1\), the elementary second-moment inequality and (14)–(16) imply

\[
\liminf_N\inf_{H\in\mathscr H_N}
\mathbb Q_{H,N}(T_{H,N}>m)
\ge\frac{(1-m)^2}{2}.
\tag{20}
\]

Indeed, \(\mathbb E[T\mathbf1_{T>m}]\ge\mathbb ET-m\), followed by Cauchy–Schwarz, gives this bound. For fixed \(L,m\), choose a fixed \(\varepsilon\) small enough that (19) exceeds \(L\) whenever \(T>m\), for all sufficiently large \(N\). The failure probability of the collapse event tends to zero uniformly. Thus

\[
\liminf_N\inf_{H\in\mathscr H_N}
\mathbb Q_{H,N}(R_{H,N}>L)
\ge\frac{(1-m)^2}{2}.
\tag{21}
\]

Letting \(m\downarrow0\) proves (5). This uses successive fixed-parameter limits; no rate-dependent choice \(\varepsilon=\varepsilon_N\) is needed. In particular, the family cannot have a uniform small exponential moment for this macroscopic Green potential, in contrast to the [quadratic-selector estimate](current-source-occupation.md#selected-scale-green-potential).

The same non-tightness conclusion holds after deleting the diagonal term \(u=z\) from every potential sum. In (19), the inner susceptibility is then replaced by \(\chi_{\lfloor\varepsilon N\rfloor}-1\), whose ratio to \(\chi_N\) still tends to one by [critical susceptibility divergence](annular-growth-refinement.md#annulus-and-direction). Thus the result does not depend on the single lattice atom of the kernel. On the other hand, if a fixed macroscopic distance cutoff \(|u-z|_\infty\ge\delta N\) is imposed, the resulting potential is bounded by

\[
\left[\frac{N^3}{\chi_N}
\sup_{\substack{|r|_\infty\ge\delta N\\|r|_\infty\le c_DN}}G(r)\right]T_{H,N}
\longrightarrow0\quad\text{in }L^2,
\]

uniformly in \(H\), by (16) and (18). The obstruction is carried by distances that vanish on the macroscopic scale. Condition (2) only specifies plateau ratios along the selected sequence; it does not give all-scale slow variation or determine the size of the diagonal factor \(N^3/\chi_N^2\).

## A bubble mesoscopic scale

The new [source-uniform occupation theorem](current-source-occupation.md#odd-moment-and-exponential-bound) remains useful at a smaller scale. Define

\[
\mathfrak b_N=\sum_{|z|_\infty\le N}G(z)^2,
\qquad
\ell_N=\left(\frac{\chi_N^2}{\mathfrak b_N}\right)^{1/3}.
\tag{22}
\]

For every fixed \(0<\varepsilon<1\), Cauchy–Schwarz gives
\(\mathfrak b_N\ge\chi_{\varepsilon N}^2/|\Lambda_{\varepsilon N}|\).
Using the white susceptibility ratio and then sending \(\varepsilon\downarrow0\) proves

\[
\frac{N^3\mathfrak b_N}{\chi_N^2}\longrightarrow\infty,
\qquad \ell_N=o(N).
\tag{23}
\]

The infrared estimate \(G(z)\le C/(1+|z|_\infty)\) also gives \(\mathfrak b_N\le C\sqrt{\chi_N}\): split the sum at radius \(\sqrt{\chi_N}\), bounding the inner squared sum by the radius and the outer one by \(C\chi_N\) divided by that radius. If the splitting radius exceeds \(N\), the direct inner bound suffices. Therefore

\[
c\sqrt{\chi_N}\le\ell_N=o(N).
\tag{24}
\]

For any finite free subgraph of the critical nearest-neighbor lattice, any nonnegative nonzero source weights, and any cube \(B(y,\ell_N)\), take
\(h_z=\chi_N^{-1}\mathbf1_{\{z\in B(y,\ell_N)\}}\)
on its vertex set. Since \(2\ell_N\le N\) eventually and \(G_H\le G\), the exact quadratic quantity in that theorem satisfies

\[
B_h=\sum_{u,v}h_uh_vG_H(u,v)^2
\le\frac{C\ell_N^3}{\chi_N^2}\mathfrak b_N\le C.
\tag{25}
\]

Consequently, some fixed \(\lambda>0\) satisfies

\[
\boxed{
\sup_{N,H,w,y}
\mathbb E_{\mathbb Q}
\exp\left(\lambda\frac{|C\cap B(y,\ell_N)|}{\chi_N}\right)<\infty,
}
\tag{26}
\]

where \(N\) ranges over sufficiently large white scales. This last assertion is uniform over all such positive source weights and finite free graphs; it does not require the broad source or outer-graph inclusion used in (3)–(21). It controls occupation in a mesoscopic cube and supplies no bound on the macroscopic potential in (4).

## Scope and review

The atomization and potential non-tightness concern a broad fixed nonnegative source on a hypothetical white sequence. Their outer-graph uniformity uses containment of a fixed macroscopic free cube, the pointwise white domain-transfer theorem, and ferromagnetic comparison. No limiting infinite-current geometry is asserted. The microscopic source component may retain substantial randomness below the observation scale.

The potential result identifies an actual obstruction to carrying the quadratic-selector occupation argument unchanged onto a white plateau. It does not establish a finite-size flux contraction, violate the DLR specification, or exclude the white covariance tangent. The full scaling-limit problem in [the problem statement](../input/problem.md) remains unresolved.

The coordinating agent and independent readers passed the complete written proof, including exterior-edge monotonicity with normalized current partitions, common-torus transfer, outer-graph uniformity, the smooth squared-partition submeasure, the sharp second-moment constant, conditional mean of the atomic mass, fixed-parameter potential averaging, the diagonal-removed and macroscopic-cutoff statements, and the bubble mesoscopic bound. No critical exponent, infinite-current convergence, or all-scale slow variation is imported.
