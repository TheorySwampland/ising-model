# Microscopic information in a slab observation

Date: 2026-10-06. The actual Gaussian slab record contains asymptotically zero information per microscopic spin at each fixed natural strength, even when the entire transverse slab is observed. This remains true after arbitrary disjoint exact pins. Consequently no decoder can recover an entire growing spin block with positive limiting probability. These statements concern microscopic configurations; they do not rule out recovery of the collective Markov predictors needed for slab screening.

The proof combines the finite-energy, signed-field covariance, and scalar channel inputs already used in [the slab channel comparison](slab-channel-comparison.md). It introduces no replacement of the Bayesian field law or its partition-function denominator, and uses neither shape FKG nor a Gaussian scaling hypothesis.

The finite proof, decoding consequence, and slab and infinite-record limits passed an [independent mathematical review](microscopic-channel-review.md).

## Finite information bound

Let \(\mu_\Lambda\) be a finite zero-field Ising ferromagnet, with finite couplings satisfying \(\sum_{j:ij\in E}J_{ij}\le J_*\). Write \(G_\Lambda(x,i)=\mathbb E_{\mu_\Lambda}[\sigma_x\sigma_i]\), and set

\[
q_* =\frac{1-\tanh J_*}{2},\qquad
p_*=1-q_*,\qquad v_*=\operatorname{sech}^2J_*.
\tag{1}
\]

Let \(A,T,I\subset\Lambda\), with \(A\ne\varnothing\) and \(A\cap T=\varnothing\), and condition on any exact pin value \(\sigma_T=t\). Observe

\[
Y_i=\sqrt{s_i}\sigma_i+Z_i,\qquad i\in I,\quad s_i\ge0,
\tag{2}
\]

with independent standard Gaussian noises. Put \(m=|A|\), and use natural logarithms for entropy and mutual information. Then

\[
\boxed{
I(\sigma_A;Y\mid\sigma_T=t)
\le \frac1{v_*}
\sum_{x\in A}\sum_{i\in I\setminus T}
s_iG_\Lambda(x,i)^2.}
\tag{3}
\]

The bound is uniform in the pin values and in the number of pins. Outputs at pinned sites can be discarded because, given those pins, they are independent noise with known means.

To prove (3), enumerate \(A\) and apply the mutual-information chain rule. At one step condition on \(\sigma_T=t\) and the previously listed spins. Denote this exact record by \(\mathcal P\), and let \(B=\sigma_x\) be the next spin. Before observing \(Y\), finite energy gives

\[
q_*\le\mathbb P(B=+\mid\mathcal P)\le p_*,
\qquad \operatorname{Var}(B\mid\mathcal P)\ge v_*.
\tag{4}
\]

Indeed, first condition on every other original spin and then average. No observation field is included in this prior variance bound.

If \(b_0=\mathbb E[B\mid\mathcal P]\), the binary relative-entropy bound by chi-square divergence is exactly

\[
I(B;Y\mid\mathcal P)
\le\frac{
\mathbb E[(\mathbb E[B\mid Y,\mathcal P]-b_0)^2\mid\mathcal P]
}{1-b_0^2}.
\tag{5}
\]

Run the Gaussian observation continuously from precision zero to \((s_i)\). The Brownian filtering variance identity gives

\[
\mathbb E[(\mathbb E[B\mid Y,\mathcal P]-b_0)^2\mid\mathcal P]
=\int_0^1\sum_{i\in I\setminus T}s_i\,
\mathbb E[\operatorname{Cov}(B,\sigma_i\mid Y^{(u)},\mathcal P)^2\mid\mathcal P]\,du.
\tag{6}
\]

Here \(Y^{(u)}\) has precisions \(us_i\); its sufficient endpoint statistics can be realized by Brownian observations with constant spin-dependent drifts. Every conditional spin system in (6) retains ferromagnetic pair couplings and has arbitrary signed site fields. The established DSS bound, followed by zero-field domain comparison after removing pinned sites, gives

\[
0\le\operatorname{Cov}(\sigma_x,\sigma_i\mid Y^{(u)},\mathcal P)
\le G_\Lambda(x,i).
\tag{7}
\]

An already pinned \(i\) has zero conditional covariance, so including it in the upper sum is harmless. Equations (4)–(7), averaged over the earlier pin values and summed by the chain rule, prove (3). In particular, all posterior normalizations remain inside the actual filtering identity.

## Entropy and decoding consequence

Define the uniform information budget

\[
\varepsilon=\frac1{v_*}\sup_{x\in A}
\sum_{i\in I\setminus T}s_iG_\Lambda(x,i)^2.
\tag{8}
\]

The same finite-energy chain gives both

\[
H(\sigma_A\mid\sigma_T=t)\ge m h_2(q_*),
\qquad
\max_b\mathbb P(\sigma_A=b\mid\sigma_T=t)\le p_*^m,
\tag{9}
\]

where \(h_2(q)=-q\log q-(1-q)\log(1-q)\). Therefore

\[
\boxed{\frac1mH(\sigma_A\mid Y,\sigma_T=t)
\ge h_2(q_*)-\varepsilon.}
\tag{10}
\]

For every decoder \(\widehat\sigma_A(Y,t)\), including one using an independent random seed,

\[
\boxed{
\mathbb P(\widehat\sigma_A=\sigma_A\mid\sigma_T=t)
\le\frac{\varepsilon+\log(2)/m}{\log(1/p_*)}.}
\tag{11}
\]

For this last assertion, compare the joint law of \((\sigma_A,Y)\) to the product of its two conditional marginals. Their relative entropy is the mutual information in (3). Under the product law the decoder succeeds with probability at most \(p_*^m\), by (9). Applying relative-entropy data processing to the success event bounds its actual probability \(r\) through \(I\ge r\log(p_*^{-m})-\log 2\). An independent decoder seed changes neither this mutual information nor the product-law bound.

There is also a stronger statement for smaller blocks. If \(\nu_t\) is the pinned prior marginal of \(\sigma_A\), conditional Pinsker gives

\[
\mathbb E\!\left[
\|\mathcal L(\sigma_A\mid Y,\sigma_T=t)-\nu_t\|_{\rm TV}^{2}
\,\middle|\,\sigma_T=t\right]
\le\frac12 I(\sigma_A;Y\mid\sigma_T=t)
\le\frac12m\varepsilon.
\tag{12}
\]

Thus \(m\varepsilon\to0\) preserves the entire block's pinned prior in averaged total variation, whereas \(\varepsilon\to0\) and \(m\to\infty\) already force every exact-block decoder's success probability to zero, with no restriction on their product.

## Natural critical slab scale

Now take the specified cubic critical model, with \(J_*=6\beta_c\), and assume the same explicit covariance envelope used in the channel reduction:

\[
G(x,i)\le C(1+|x-i|)^{-p},\qquad 1<p\le\frac32.
\tag{13}
\]

This hypothesis follows from the target's full pure-power second-moment convergence as previously recorded; no Gaussian branch is needed here. Observe any finite subset of the physical slab \(\{|ai_1|\le h\}\), with fixed \(h>0\), at precisions

\[
0\le s_i\le\alpha c^2a^{3-p}.
\tag{14}
\]

The constants below are independent of the transverse patch radius, the outer free box, \(A,T,t\), and \(\alpha\). To see this, sum (13) squared first along each two-dimensional transverse plane. Since \(p>1\),

\[
\sum_{z\in\mathbb Z^2}(1+|(k,z)-x|)^{-2p}
\le C(1+|k-x_1|)^{2-2p}.
\tag{15}
\]

For sufficiently small mesh, summing over the slab's normal layers and multiplying by (14) proves, uniformly in \(x\),

\[
\varepsilon\le C_h\alpha r_p(a),\qquad
r_p(a)=
\begin{cases}
a^p,&1<p<3/2,\\
a^{3/2}\log(2+1/a),&p=3/2.
\end{cases}
\tag{16}
\]

If \(A\) stays at fixed positive physical distance from the slab, the endpoint logarithm is absent: every normal separation is at least a constant times \(a^{-1}\), and the same sum gives \(\varepsilon\le C\alpha a^p\), including \(p=3/2\).

All statements are first finite. They pass to the specified free state by finite-spin convergence and lower semicontinuity of relative entropy; the relevant finite pin probabilities stay positive by finite energy. For each mesh, the sets \(A,T\) remain finite. Because (16) is uniform over transverse patches, monotone convergence of mutual information along increasing observation sigma-fields gives the same bound for the countable record on the entire slab. No exchange with an infinite-plane conditioning event is used.

For every fixed \(\alpha\), \(r_p(a)\to0\). Equations (10)–(12) consequently apply even to the full transverse slab record: entropy per spin stays at least \(h_2(q_*)-o(1)\); every growing microscopic block has exact decoding probability tending to zero; and blocks with \(|A|\alpha r_p(a)\to0\) retain their complete pinned prior in averaged total variation. The bounds also allow strengths depending on the mesh whenever \(\alpha(a)r_p(a)\to0\).

This rules out arguments that obtain mesh-first screening by reconstructing the entire microscopic separator, or by making its conditional entropy per spin vanish. It does not obstruct learning a low-dimensional collective statistic. In particular, the two Markov predictors \(\mathbb E[U\mid\sigma_{\rm slab}]\) and \(\mathbb E[V\mid\sigma_{\rm slab}]\) could be recovered while extensive microscopic entropy remains. Their required strength-uniform recovery, and the actual cross-source screening bound, remain unproved.
