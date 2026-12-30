# Microscopic source pairs in the original allocation and every subsequent observation

Unit: Ising 3.3.6. Batch 11. Developer: coordinator. Complete independent review is pending. The original critical model and the full problem remain unchanged.

The fluctuating even source and the odd source carried by a sparse deterministic set of source pairs have a volume-ratio bound. It holds directly in the original two-replica allocation and survives every subsequent observation channel of that allocation. For the full Gaussian source, removing pairs at distance at most r changes the original fourth-deficit functional by at most O((r/R)^{3/2}) when r≤R, uniformly over the real source scale R≥1. The short-pair mean need not tend to zero.

The weighted spin-quadratic trace estimate is adopted from Ising 3.3.7, [cluster-flow.md, CF7–CF13](https://github.com/TheorySwampland/ising-model/blob/2911734ca52016ba281a9bffcff7610f74f48825/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/cluster-flow.md), after reading the complete manuscript and review and reconstructing those proof steps. Its ordinary-FK application is not identified with the allocation law here. The new extension uses both original replicas, the actual even and odd allocation densities, deterministic source-mark filtering, and contraction under subsequent channels. The factor two in the one-replica quadratic variance bound is removed by replica symmetrization.

## 1. Deterministic pair masks and the same original normalization

Start with a finite free zero-field ferromagnet with nonnegative pair couplings. Let σ and τ be independent original spin configurations, q_x=σ_xτ_x, w≥0 a nonzero source, and

\[
X=\sum_xw_x\sigma_x,\quad X'=\sum_xw_x\tau_x,\quad
C=EX^2>0,\quad G_{xy}=E\sigma_x\sigma_y.
\tag{MC1}
\]

For a deterministic symmetric mask 0≤K_{xy}≤1, define

\[
\mathsf A_K(x,y)=\frac{w_xw_yK_{xy}}C,\quad
Q_K(\sigma)=\sigma^{\mathsf T}\mathsf A_K\sigma,\quad
T_K(\sigma,\tau)=\sigma^{\mathsf T}\mathsf A_K\tau,
\]

\[
m_K=E[Q_K(\sigma)\mid q],\quad
d_K=E[T_K(\sigma,\tau)\mid q],\quad
p_K=\operatorname{Tr}(\mathsf A_KG).
\tag{MC2}
\]

The source variance C is always that of the complete original w. It is not replaced by p_K C in these definitions. The matrix \(\mathsf A_K\) need not be positive semidefinite. In particular, a long-pair mask does not define another rank-one spin square.

The mask K=1 gives the previously established original m and d. Linearity gives

\[
m=m_K+m_{1-K},\quad d=d_K+d_{1-K},\quad
Em_K=p_K,\quad Ed_K=0,\quad p_K+p_{1-K}=1.
\tag{MC3}
\]

Define the nonnegative four-index quantity

\[
\Theta(K)=\sum_{x,y,z,t}
\mathsf A_K(x,y)\mathsf A_K(z,t)G_{xz}G_{yt}
=\operatorname{Tr}(\mathsf A_KG\mathsf A_KG).
\tag{MC4}
\]

The equality is finite-dimensional trace algebra using symmetry. Later, on the infinite lattice, the nonnegative sum is the definition; no boundedness of the unweighted convolution operator G is assumed. Since all correlations are nonnegative and 0≤K≤1,

\[
0\le\Theta(K)\le\Theta(1)=1.
\tag{MC5}
\]

## 2. Both allocation modes have the same trace budget

The zero-field four-spin Wick upper bound, including repeated positions, gives

\[
\operatorname{Var}Q_K(\sigma)
\le2\operatorname{Tr}(\mathsf A_KG\mathsf A_KG)
=2\Theta(K).
\tag{MC6}
\]

Entrywise nonnegativity of \(\mathsf A_K\) is needed here. A spectral positivity assumption would not replace it. This is the spin-quadratic part of the credited CF7.

Replica interchange preserves q. Hence

\[
m_K=E\left[\frac{Q_K(\sigma)+Q_K(\tau)}2\,\middle|\,q\right].
\]

The two terms inside this average are independent and identically distributed before conditioning. Conditional expectation contracts centered L², so

\[
\boxed{\operatorname{Var}m_K\le\Theta(K).}
\tag{MC7}
\]

For the odd mode, independence of the two spin replicas and zero field give

\[
ET_K=0,\qquad
ET_K^2=\sum_{x,y,z,t}\mathsf A_K(x,y)\mathsf A_K(z,t)G_{xz}G_{yt}
=\Theta(K).
\]

A second conditional contraction gives

\[
\boxed{Ed_K^2\le\Theta(K).}
\tag{MC8}
\]

These are estimates for the original allocation densities, not for FK cluster variables. They require neither an observation covariance normalization nor a source exponent.

## 3. The pair-filtered physical source retains its order properties

Put f_K=m_K+d_K and g_K=m_K−d_K. Conditional on a finite allocation q, the original first replica is the free ferromagnet with couplings 2J on agreeing edges. Its plus and minus domains are independent and have zero field. Thus

\[
f_K(q)=\frac2C\sum_{x,y:\,q_x=q_y=+1}
w_xw_yK_{xy}G_{q,+}(x,y),
\]

\[
g_K(q)=\frac2C\sum_{x,y:\,q_x=q_y=-1}
w_xw_yK_{xy}G_{q,-}(x,y).
\tag{MC9}
\]

The sums include repeated marks. Expanding the plus domain can only add nonnegative terms and increase the previous free-domain correlations by GKS. Consequently f_K is increasing, g_K is decreasing, and both are nonnegative with mean p_K. These are the same domain-order arguments as the original [allocation source](query-bridge.md), now applied term by term to a nonnegative pair mask.

The actual allocation law has the FKG lattice condition used in that source proof. Therefore, for any two such masks K,H,

\[
-\operatorname{Cov}(f_K,g_H)\ge0.
\tag{MC10}
\]

At finite volume there is also an immediate original-current interpretation. Use the original ordered mark distribution

\[
\pi(x,y)=w_xw_yG_{xy}/C
\]

and accept the pair with probability K_{xy}, independently of the currents given the pair. The acceptance probability is p_K. If p_K>0, the forced colored-allocation densities of the accepted experiment are f_K/p_K and g_K/p_K, by linearity of the [original current-color identity](current-color-source.md). Neither the integer-current law given its marks nor the coupling is changed. Conditioning this mark filter is not the same operation as choosing a new scalar source whose square equals Q_K.

## 4. A nonnegative long-pair deficit and a quantitative error

For any mask, let

\[
\delta_K=Ed_K^2-\operatorname{Var}m_K
=-\operatorname{Cov}(f_K,g_K).
\tag{MC11}
\]

The equality holds because Ed_K=0; covariance of m_K and d_K cancels algebraically. From (MC9)–(MC10),

\[
0\le\delta_K\le\min\{p_K^2,\Theta(K)\}.
\tag{MC12}
\]

The upper bounds use f_Kg_K≥0 and \(\delta_K\le Ed_K^2\), respectively. For K=1 this is the actual original

\[
\delta=\frac{3C^2-EX^4}{2C^2}
\]

by the previously proved full-allocation identity. Let H=1−K. Expansion of the two source parts gives

\[
\delta-\delta_H
=\delta_K-\operatorname{Cov}(f_K,g_H)
-\operatorname{Cov}(f_H,g_K)\ge0.
\tag{MC13}
\]

Equivalently, the two cross terms sum to
\(2[Ed_Kd_H-\operatorname{Cov}(m_K,m_H)]\).
By (MC5), (MC7), (MC8), and Cauchy–Schwarz, each mode of H has L² norm, or centered L² norm, at most one. It follows that

\[
\boxed{
0\le\delta-\delta_{1-K}
\le\Theta(K)+4\sqrt{\Theta(K)}.
}
\tag{MC14}
\]

Thus a small trace budget removes a pair family from the actual deficit with a controlled error even when its mean mass p_K is not small. If p_H>0, the normalized accepted experiment has covariance deficit \(\delta_H/p_H^2\); the quantity approximating the original δ is p_H² times that normalized deficit. This normalization factor cannot be dropped. No claim identifies \(\delta_H/p_H^2\) with the fourth cumulant of a new Ising spin smearing.

## 5. Every subsequent allocation channel preserves the error bound

Let Y be the output of any Markov observation channel of q, with additional randomness conditionally independent of the original spins given q. The same channel is used for all source laws. This includes any finite-dimensional Gaussian or binary noisy observation at any strength, and any deterministic allocation statistic. Define

\[
m_{K,Y}=E[m_K\mid Y],\quad d_{K,Y}=E[d_K\mid Y],\quad
D_{K,Y}=Ed_{K,Y}^2-\operatorname{Var}m_{K,Y}.
\tag{MC15}
\]

Conditional L² contraction applied to (MC7)–(MC8) gives

\[
\operatorname{Var}m_{K,Y}\le\Theta(K),\qquad
Ed_{K,Y}^2\le\Theta(K).
\tag{MC16}
\]

The same expansion as in (MC13) now has no assumed sign. In particular,
\(|D_{K,Y}|\le\Theta(K)\), and the two cross mode terms have sum in absolute value at most \(4\sqrt{\Theta(K)}\). Hence

\[
\boxed{
|D_{1,Y}-D_{1-K,Y}|
\le\Theta(K)+4\sqrt{\Theta(K)}.
}
\tag{MC17}
\]

This is uniform in the output dimension, channel strength and channel choice. It uses no Taylor expansion, posterior covariance ceiling or trace bound on the observation matrix. For a family Y_t, the same upper bound holds for the supremum over all its t. It does not assert the FKG lattice condition for an arbitrary channel posterior, or an order between D_{1,Y} and δ. The stronger covariance claim for arbitrary odd bits was already disproved in batch 10 and is not restored by (MC17).

A channel carrying extra microscopic information about σ beyond q need not satisfy the stated Markov condition. In particular an actual source-dependent FK augmentation is not silently treated as a common channel of q. The theorem concerns the subsequent observation channels used in the allocation program.

## 6. Full Gaussian source: the adopted weighted estimate

Now work in the prescribed critical free state on the full cubic lattice, with

\[
w_R(x)=e^{-|x|^2/(2R^2)},\qquad R\ge1,
\quad \Xi(R)=\sum_z e^{-|z|^2/(4R^2)}G(z).
\]

Here and below C=C_R remains the full Gaussian-source variance. The following reconstruction of the credited CF9–CF12 explains exactly the input used.

Complete the square in the Gaussian convolution. In every one-dimensional interval of radius R≥1 there are at least R integers, each giving a Gaussian factor at least e⁻¹. Also compare the unshifted Gaussian sum with its integral. These give

\[
C_R\ge e^{-3}R^3\Xi(R),\qquad
\sum_xw_R(x)^2\le(1+\sqrt\pi)^3R^3.
\tag{MC18}
\]

Let W=diag(w_R), \(\mathsf C_R=W^{1/2}GW^{1/2}\) and \(\mathsf B_K=W^{1/2}KW^{1/2}\). Covariance positive definiteness gives a nonnegative torus spectral measure for G. The discrete Gaussian \(q_R=\sqrt{w_R}\) has nonnegative Fourier transform by Poisson summation, so \(G*q_R\) is positive definite and

\[
0\le(G*q_R)(x)\le(G*q_R)(0)=\Xi(R).
\]

The row sums of \(\mathsf C_R\) are at most \(\Xi(R)\). The Schur bound gives \(\|\mathsf C_R\|\le\Xi(R)\). In finite compressions, the self-adjointness of \(\mathsf B_K\), without a spectral sign assumption, then gives

\[
\Theta_R(K)
=C_R^{-2}\|\mathsf C_R^{1/2}\mathsf B_K\mathsf C_R^{1/2}\|_{\rm HS}^2
\le C_R^{-2}\Xi(R)^2\sum_{x,y}w_R(x)w_R(y)K_{xy}^2.
\tag{MC19}
\]

For a symmetric mask with at most v nonzero entries per row, symmetry and \(2w_xw_y\le w_x^2+w_y^2\) imply

\[
\sum_{x,y}w_xw_yK_{xy}^2\le v\sum_xw_x^2.
\]

Combining with (MC18) cancels both susceptibility factors and proves

\[
\boxed{
\Theta_R(K)\le\min\left\{1,C_0\frac v{R^3}\right\},
\qquad C_0=e^6(1+\sqrt\pi)^3.
}
\tag{MC20}
\]

For \(K_r(x,y)=\mathbf1_{\{|x-y|_\infty\le r\}}\), r≥1,
\(v=(2\lfloor r\rfloor+1)^3\le27r^3\).
Thus, with \(\varepsilon_{R,r}=\min\{1,27C_0(r/R)^3\}\),

\[
\operatorname{Var}m_{K_r},\ Ed_{K_r}^2
\le\varepsilon_{R,r},
\]

\[
0\le\delta_R-\delta_{1-K_r}
\le\varepsilon_{R,r}+4\sqrt{\varepsilon_{R,r}},
\]

\[
\sup_Y|D_{1,Y}-D_{1-K_r,Y}|
\le\varepsilon_{R,r}+4\sqrt{\varepsilon_{R,r}}.
\tag{MC21}
\]

The supremum is over the channels in Section 5. Every deterministic r_R=o(R), with r_R≥1, therefore gives an error tending to zero on all real R→∞. More general deterministic masks with v_R=o(R³) obey the same conclusion. Independently randomizing the pair mask can introduce extra fluctuations of its conditional mean; that change is not covered by this statement.

## 7. The exact critical passage

The L² statements require only bounded spin variables, replica symmetry and the four-spin Wick inequality. For fixed finite source support they pass through finite free boxes by convergence of spin moments. The definitions of m_K,d_K themselves can be made directly as conditional expectations in the actual infinite replica law; their L² bounds then follow by the same projection proof using the limiting spin-moment inequality.

For completeness, the source-order facts and (MC10) also pass without assuming uniqueness of a quenched Ising law on every infinite color domain. Fix a finite set F of allocation pins. In each finite outer graph, regression of the increasing f_K onto q_F is increasing, and regression of g_K is decreasing, by the allocation lattice condition. These regressions are conditional expectations of \(Q_K(\sigma)\pm T_K(\sigma,\tau)\) given q_F. Their numerators and denominators are finite spin-moment expressions. Every pin has positive limiting probability by finite energy. Thus their critical limits are precisely the actual finite-pin conditional expectations and retain their monotonicity and nonnegativity.

The critical allocation law is associated on every finite pin set by the same finite-volume limit. For two masks, apply its covariance sign to their finite-pin regressions and then increase F to the whole lattice. Bounded martingale convergence yields (MC10) for the actual full conditional expectations. This argument proves the masked covariance statement needed here; it does not exchange an infinite conditional factorization with a finite-volume limit.

Finally truncate any fixed nonnegative ℓ¹ source. The quadratic sums and replica cross sums converge uniformly, and the variance denominator tends to a positive C. Conditional expectation contracts the uniform difference. Hence m_K,d_K and their finite-pin regressions converge in every finite Lᵖ. The nonnegative four-index sums defining Θ pass by monotone convergence, or by direct bounded convergence of the underlying replica moments. This completes the passage to the full Gaussian source at each fixed R. Only afterward does R vary.

The original equality between δ_R and its spin fourth cumulant uses the already proved critical full-allocation identification in [query-bridge.md, (36)–(39)](query-bridge.md). The masked source-order passage just proved does not replace or weaken that inherited identification.

## 8. Contribution, scope and remaining estimate

The peer's ordinary-FK short-pair concentration and Gaussian weighted trace mechanism are credited and preserved at their fixed source version. The [intake archive](../input/batch11-peer-intake.json) contains the exact source texts, hashes, read scopes and adopted subset. Its tree recursion, large-cluster approximation and positive-density scale theorem are not premises of the present result. The independently reviewed classical four-spin Wick inequality and the unit's original allocation source law remain the other inputs.

The new conclusions are the simultaneous original even/odd bounds (MC7)–(MC8), the deterministic mark-filter deficit comparison (MC14), and the uniform passage of that comparison to all subsequent allocation channels (MC17), with the original full-source normalization. They give an all-real-scale restriction on the location of a possible macroscopic fourth-deficit signal: sparse source pairs cannot carry it, and their even fluctuation cannot be the missing macroscopic compensation. The long-pair even and odd modes are both retained.

There is no positive lower bound for the retained long-pair deficit, no estimate of the averaged positive-time source Hessian, and no proof of the weak linear channel's special covariance. A small short-pair mean is also not proved or needed. The complete non-Gaussian conformal scaling-limit statement remains open. No numerical scan was performed for this projection-and-trace proof; independent review must check the actual masked source, source-order passage, channel scope and constants before adoption.
