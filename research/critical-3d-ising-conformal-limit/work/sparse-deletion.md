# Sparse deletion of a current cluster

Written 2026-09-29. Independent Bernoulli thinning controls the interaction error between deleted vertices. Under the candidate critical power law, the resulting current-connection lower bound is quantitative in a first-order response: the sum of single-hole correlation deficits. That sum is comparable to a full-domain local bond response. A positive lower limit at the required normalization is additional input; cluster mass and covariance capacity do not supply it.

The model and objective remain those of [the entry](../ENTRY.md) and [the full problem](../input/problem.md). The proof uses the [current Hessian bound](current-hessian-bound.md), the [exact current deletion identity and occupancy bound](current-boundary-comparison.md), and the [local deletion and FK comparison](current-deletion-response.md). It does not use coupling monotonicity of a fourth cumulant.

## Full-domain single-hole response

Let \(V\) be a finite free zero-field Ising graph of maximum degree at most six, with uniform coupling \(\beta>0\). Fix \(x\ne y\), and take \(u\notin\{x,y\}\). Write

\[
\delta_u=G_V(x,y)-G_{V\setminus\{u\}}(x,y),
\qquad
R_e=\operatorname{Cov}_V(\sigma_x\sigma_y,\sigma_e),
\]

where \(\sigma_e=\sigma_a\sigma_b\) for \(e=\{a,b\}\). Then

\[
\boxed{
\frac{\beta}{6}\sum_{e\ni u}R_e
\le\delta_u
\le\beta e^{12\beta}\sum_{e\ni u}R_e.
}
\tag{1}
\]

These are actual incident nearest-neighbor bond observables when \(V\) is a cubic-lattice graph, in contrast to the neighbor-pair observables in the earlier local star expansion.

To prove the upper bound, keep a fixed vertex set and represent deleted bonds by zero couplings. For arbitrary \(K'\le K\), the switching formula

\[
Z(K)^2R_e(K)=
\sum_{\substack{\partial n=xy\triangle e\\
\partial m=\varnothing}}
w_K(n)w_K(m)\mathbf1_{\{x\not\leftrightarrow y\}}
\tag{2}
\]

has nonnegative coefficients as a power series in the couplings. Here \(Z\) is the sourceless current partition function, and the marked sets are interpreted by symmetric difference. Thus its unnormalized numerator is nondecreasing, independently of any assertion about a normalized cumulant derivative. Also

\[
\frac{Z(K)}{Z(K')}
\le\exp\left(\sum_f(K_f-K'_f)\right).
\]

Consequently

\[
R_e(K')
\le \exp\left(2\sum_f(K_f-K'_f)\right)R_e(K).
\tag{3}
\]

Delete the at most six edges incident to \(u\) one at a time and integrate their responses. Every intermediate total coupling reduction is at most \(6\beta\), so (3) proves the upper bound in (1). Isolating \(u\) has the same effect on \(G(x,y)\) as deleting it.

For the lower bound, the correlation loss from deleting the entire star is at least the loss from deleting any one of its edges. The binary-variable identity

\[
\partial_{K_e}R_e=-2G_V(a,b)R_e\le0
\]

shows that deleting a single edge of strength \(\beta\) loses at least \(\beta R_e\), with \(R_e\) measured in the original graph. Take the maximum over incident edges and then their average. If \(u\) has degree zero, both sides of (1) vanish.

## Mixed finite difference

Let \(A\subset V\setminus\{x,y\}\) be an independent vertex set. For \(D\subset A\), put

\[
\delta(D)=G_V(x,y)-G_{V\setminus D}(x,y).
\]

For distinct \(u,v\in A\), define the deterministic error kernel

\[
\mathcal K_{uv}
=144\beta^2(\tanh\beta)^{-4}G_V(u,v)
\bigl[G_V(x,u)G_V(y,v)+G_V(x,v)G_V(y,u)\bigr].
\tag{4}
\]

Then

\[
\boxed{
\delta(D)\ge
\sum_{u\in D}\delta_u
-\sum_{\{u,v\}\subset D}\mathcal K_{uv}.
}
\tag{5}
\]

Here and below sums over \(\{u,v\}\) are unordered. To verify (5), take \(W=V\setminus R\), where \(R\subset A\setminus\{u,v\}\), and consider

\[
\Gamma_{uv}(W)
=G_W(x,y)-G_{W\setminus\{u\}}(x,y)
-G_{W\setminus\{v\}}(x,y)
+G_{W\setminus\{u,v\}}(x,y).
\]

The two stars use disjoint edge sets. Integrating their mixed coupling derivative over the square that restores both stars expresses \(\Gamma_{uv}(W)\) as a sum of at most \(6^2\) edge-Hessian integrals, each with coupling area \(\beta^2\).

The eight-chain bound in [the current Hessian note, equation (11)](current-hessian-bound.md#hessian-bound) applies throughout this square. Griffiths inequalities bound each intermediate correlation by its value in \(V\). For \(z\in\{u\}\cup N_V(u)\),

\[
G_V(a,z)\le(\tanh\beta)^{-1}G_V(a,u),
\]

because \(G_V(a,u)\ge G_V(a,z)G_V(z,u)\) and the nearest-neighbor correlation is at least \(\tanh\beta\). Applying this at both stars bounds the eight chains by

\[
4(\tanh\beta)^{-4}G_V(u,v)
\bigl[G_V(x,u)G_V(y,v)+G_V(x,v)G_V(y,u)\bigr].
\]

This proves \(\Gamma_{uv}(W)\le\mathcal K_{uv}\). It also covers a common neighbor of \(u,v\), using \(G_V(z,z)=1\). No sign for \(\Gamma_{uv}\) is asserted. Telescoping the change in each single-hole deficit as earlier holes are deleted proves (5).

If \(D_s\) retains each vertex of a fixed subset \(S\subset A\) independently with probability \(s\in[0,1]\), (5) gives

\[
\boxed{
\mathbb E_s\delta(D_s)
\ge s\sum_{u\in S}\delta_u
-s^2\sum_{\{u,v\}\subset S}\mathcal K_{uv}.
}
\tag{6}
\]

Using the exact single-hole deficit in the first term accounts for all interactions among bonds of that star. They do not become an error of order \(s\).

## Current thinning at a macroscopic scale

Assume the infinite-volume critical free correlation satisfies

\[
c(1+|z|)^{-p}\le G(0,z)\le C(1+|z|)^{-p},
\qquad 1<p\le\frac32.
\tag{7}
\]

This is a conditional hypothesis, not an established critical exponent. Choose four distinct macroscopic source positions and their lattice approximations \(x_i(n)\). Let \(B\) be a fixed ball separated from all four positions, and put

\[
A_n=nB\cap\mathbb Z^3\cap
\{u:u_1+u_2+u_3\text{ is even}\},
\qquad L_n=n^{3-2p}.
\]

Take \(n\) sufficiently large. Work first in a free box \(V\) containing these sites and their incident stars. For each fixed \(n\), enlarge \(V\) until its correlations for the source pairs and from the sources to every vertex of \(A_n\) are at least half their infinite-volume values. Monotone convergence permits this choice; a box size proportional to \(n\) is not assumed.

Sample \(C\), the entire source component under \(\mathbb P_V^{12,\varnothing}\), and conditionally retain each site of \(S=C\cap A_n\) independently with probability \(s\), obtaining \(D_s\). In this section \(\delta\) probes \(x=x_3(n)\), \(y=x_4(n)\). Write \(p_V\) for the original \(12,34\) current connection probability, and set

\[
T_n^V=\sum_{u\in A_n}
\bigl[G_V(x_3,x_4)-G_{V\setminus\{u\}}(x_3,x_4)\bigr].
\tag{8}
\]

The exact deletion identity, \(D_s\subset C\), and (6) imply

\[
p_V\ge\frac{1}{G_V(x_3,x_4)}
\left[
s\sum_{u\in A_n}\mathbb P[u\in C]\delta_u
-s^2\sum_{\{u,v\}\subset A_n}
\mathbb P[u,v\in C]\mathcal K_{uv}
\right].
\tag{9}
\]

The [established occupancy identities](current-boundary-comparison.md#cluster-mass-and-energy) give, uniformly in the sufficiently large boxes,

\[
\mathbb P[u\in C]\asymp n^{-p},
\qquad
\mathbb P[u,v\in C]\le Cn^{-p}G(u,v).
\]

All source-to-bulk correlations in (4) are \(O(n^{-p})\). Hence the second term in (9), before division by the probe correlation, is bounded by

\[
Cs^2n^{-3p}\sum_{u,v\in A_n}G(u,v)^2
\le
\begin{cases}
Cs^2n^{6-5p},&p<3/2,\\
Cs^2n^{-3/2}\log(2+n),&p=3/2.
\end{cases}
\]

Since \(G_V(x_3,x_4)\asymp n^{-p}\), there are constants independent of \(n,V,s\) such that

\[
\boxed{
p_V\ge csT_n^V-Cs^2H_n,
\qquad
H_n=
\begin{cases}
L_n^2,&p<3/2,\\
\log(2+n),&p=3/2.
\end{cases}
}
\tag{10}
\]

The single-hole deletion upper bound \(\delta_u\le G_V(x_3,u)G_V(x_4,u)\) gives \(0\le T_n^V\le CL_n\). Optimizing (10), with a dilution parameter in \([0,1]\), therefore proves

\[
\boxed{
p_V\ge
\begin{cases}
c(T_n^V/L_n)^2,&p<3/2,\\
c(T_n^V)^2/\log(2+n),&p=3/2.
\end{cases}
}
\tag{11}
\]

For example, take \(s=A/(A+2B)\), where \(A=cT_n^V\) and \(B=CH_n\), treating \(A=0\) separately. Then \(sA-s^2B\ge A^2/(2A+4B)\), and \(A=O(H_n)\).

At each fixed \(n\), free-box exhaustion gives a limit \(T_n\) in (8), because this is a finite sum of fixed-domain correlation differences. The limit \(p_n=\lim_{V\uparrow\mathbb Z^3}p_V\) is determined by the exact four-point current identity. Thus (10) and (11) pass to \(T_n,p_n\). No infinite-volume random deleted domain or exchange with \(n\to\infty\) is needed. Equation (1) identifies \(T_n\) with the corresponding full-domain incident-bond response up to fixed positive factors.

## Covariance preservation and capacity

The deletion upper bound also gives

\[
0\le
\mathbb E\frac{\delta(D_s)}{G_V(x_3,x_4)}
\le CsL_n.
\tag{12}
\]

Indeed, apply \(\delta(D_s)\le\sum_{u\in D_s}G_V(x_3,u)G_V(x_4,u)\), then average using \(\mathbb P[u\in D_s]=s\mathbb P[u\in C]\). In particular, for fixed \(0<\varepsilon\le1\), the choice

\[
s_n=\frac{\varepsilon}{L_n}
\tag{13}
\]

preserves the annealed probe covariance to relative error at most \(C\varepsilon\). It does not identify the two probe clusters under the free FK law of the random complement.

The mass and capacity also survive thinning. Put \(M=|D_s|\), and use the infinite-volume \(G\) as a deterministic kernel in

\[
\mathcal I(D_s)=\sum_{u,v\in D_s}G(u,v).
\]

The single- and double-visit estimates, including the separate diagonal contribution, give

\[
\begin{aligned}
\mathbb EM&\asymp sn^{3-p},\\
\mathbb EM^2&\le C\bigl[sn^{3-p}+s^2n^{6-2p}\bigr],\\
\mathbb E\mathcal I(D_s)&\le
\begin{cases}
C[sn^{3-p}+s^2n^{6-3p}],&p<3/2,\\
C[sn^{3/2}+s^2n^{3/2}\log(2+n)],&p=3/2.
\end{cases}
\end{aligned}
\tag{14}
\]

Whenever \(sn^{3-p}\ge1\), Paley–Zygmund gives a positive probability of \(M\ge csn^{3-p}\). Intersect this event with a sufficiently generous Markov upper bound on \(\mathcal I\). The uniform measure on \(D_s\) in the [definition of covariance capacity](current-boundary-comparison.md#covariance-capacity) then gives, with probability bounded below,

\[
\boxed{
\operatorname{Cap}_G(D_s)\ge
\begin{cases}
\displaystyle c\,\frac{sn^{3-p}}{1+sn^{3-2p}},&p<3/2,\\
\displaystyle c\,\frac{sn^{3/2}}{1+s\log(2+n)},&p=3/2.
\end{cases}
}
\tag{15}
\]

The probability and constants can be chosen uniformly over the indicated large boxes and parameters satisfying the mass condition.

For \(p<3/2\), (13) therefore gives, with positive probability,

\[
M\ge c\varepsilon n^p,
\qquad
\operatorname{Cap}_G(D_{s_n})
\ge c\,\frac{\varepsilon}{1+\varepsilon}n^p.
\tag{16}
\]

Every subset of \(nB\) has capacity at most \(Cn^p\), by (7). Thus fixed-\(\varepsilon\) thinning retains the macroscopic capacity order. By choosing \(\varepsilon\) sufficiently small and combining (12) with Markov's inequality, the positive-probability event in (16) can also require

\[
G_{V\setminus D_{s_n}}(x_3,x_4)
\ge \frac12G_V(x_3,x_4).
\]

At \(p=3/2\), (13) means \(s_n=\varepsilon\). Its expected mass is of order \(\varepsilon n^{3/2}\), while (15) supplies only

\[
\operatorname{Cap}_G(D_{s_n})
\ge c\,\frac{\varepsilon n^{3/2}}
{1+\varepsilon\log(2+n)}
\asymp_\varepsilon\frac{n^{3/2}}{\log(2+n)}
\tag{17}
\]

with positive probability. The quadratic error in (10) for this choice is \(O(\varepsilon^2\log n)\); it is not uniformly bounded. Choosing instead \(s_n=\varepsilon/\sqrt{\log(2+n)}\) makes that error \(O(\varepsilon^2)\) and makes the relative covariance loss tend to zero, but the first-order term then tends to zero because \(T_n^V=O(1)\). Formula (15) still yields a capacity lower bound of order \(n^{3/2}/\log n\) for fixed \(\varepsilon\). These thinning estimates do not remove the endpoint logarithm.

## Correlation beside a retained hole

Controlled thinning also preserves ordinary connections from the neighbors of a retained hole to the external sources. This is stronger than the unconditioned covariance comparison, but still does not assert that two such FK connections belong to distinct clusters.

For this paragraph, require \(V\) to contain \(u+[-1,1]^3\) for every \(u\in A_n\), which can be ensured by enlarging the free box. Put \(t=\tanh\beta_c\) and \(Q_6=1+15t^2+15t^4+t^6\). The existing source-to-bulk comparisons give \(G_V(v,x)\ge tG_V(u,x)\ge cn^{-p}\) whenever \(v\sim u\) and \(x\in\{x_3,x_4\}\).

First fix \(u\in A_n\), \(v\sim u\), \(x\in\{x_3,x_4\}\), and \(H=V\setminus\{u\}\). The positive star expansion and the odd-set FK bound used in the [local response proof](current-deletion-response.md#covariance-comparison) give

\[
G_V(v,x)\le Q_6\sum_{w\sim u}G_H(w,x)
\le6Q_6t^{-4}G_H(v,x).
\tag{18}
\]

To see the first inequality, each star term has the form \(\langle\sigma_x\sigma_{A\triangle\{v\}}\rangle_H\), with \(A\) an even neighbor set. Its remaining marked neighbor set is odd, so its correlation is at most the sum of the corresponding two-point functions. The star normalizer is at least one. For the second inequality, any two neighbors of \(u\) are joined in \(H\) by a lattice path of length at most four; GKS gives \(G_H(w,v)\ge t^4\) and \(G_H(w,x)\le t^{-4}G_H(v,x)\). Thus \(G_H(v,x)\ge c_\beta n^{-p}\).

Now condition on \(u\in D_s\), which has positive probability for \(s>0\). All neighbors of \(u\) survive because the deleted sites have one parity. The joint-occupancy estimate gives

\[
\mathbb P[z\in D_s\mid u\in D_s]
=s\,\frac{\mathbb P[u,z\in C]}{\mathbb P[u\in C]}
\le CsG(u,z),\qquad z\ne u.
\]

Apply the deletion upper bound in \(H\) to the other retained holes. Since \(G_V(v,z)\le t^{-1}G_V(u,z)\) and \(G_V(x,z)\le Cn^{-p}\), it follows that

\[
\boxed{
\mathbb E\!\left[
G_H(v,x)-G_{V\setminus D_s}(v,x)\mid u\in D_s
\right]
\le Cs n^{-p}\sum_{z\in A_n}G(u,z)^2
\le
\begin{cases}
Cs n^{-p}L_n,&p<3/2,\\
Cs n^{-p}\log(2+n),&p=3/2.
\end{cases}
}
\tag{19}
\]

For \(p<3/2\), take \(s=\varepsilon/L_n\); at the endpoint take \(s=\varepsilon/\log(2+n)\). Combining (18), (19), and Markov's inequality over the six neighbors and two sources yields

\[
\boxed{
\mathbb P\!\left[
G_{V\setminus D_s}(v,x)\ge c_\beta n^{-p}
\text{ for every }v\sim u,\ x\in\{x_3,x_4\}
\ \middle|\ u\in D_s
\right]\ge1-C_\beta\varepsilon.
}
\tag{20}
\]

The lower constant in (20) can be reduced from that in (18). All constants are uniform over the sufficiently large boxes and \(u\in A_n\). This statement concerns the random complement conditional on a retained hole, rather than a replacement by the full-domain FK law.

## Remaining response and FK event

Below the endpoint, (11) would give a nonvanishing current connection probability from

\[
\liminf_{n\to\infty}\frac{T_n}{n^{3-2p}}>0.
\tag{21}
\]

By (1), this is a positive full-domain local-bond response at the specified normalization. Neither (7), the positive probability of large mass, nor the capacity estimate proves (21). No converse assertion that non-Gaussianity requires (21) is made.

The independent-star FK sprinkling bound in [the local deletion note](current-deletion-response.md#fk-sprinkling-lower-bound) concerns a different, positive event: under the free FK law on \(V\setminus D_s\), distinct clusters of \(x_3,x_4\) must both meet the neighbor set of a deleted site, and sprinkled star edges must join them. Neither (12) nor the stronger conditional comparison (20) lower-bounds this distinct-cluster event. FKG can lower-bound the probability of two ordinary connections by a product of order \(n^{-2p}\), but they may belong to the same FK cluster. The available two-point upper bound on that subtracted event is only of order \(n^{-p}\), which is too large. The response estimates above do not supply the missing macroscopic bridge probability.

The positive-current numerator comparison and the mixed finite-difference argument were checked algebraically before drafting. An independent reviewer checked the complete written thinning proof, including its constants, finite-box limits, diagonal contribution to capacity, and endpoint logarithm. The conditional neighbor-correlation estimate received independent derivations and a separate review. Exact rational finite-graph checks additionally tested 33,615 numerator comparisons under edge deletion; all passed. A further 2,720 single-star comparisons passed. The current Hessian input has its own independent written-proof review. These checks supplement the derivations; the full scaling-limit proposition remains unresolved.
