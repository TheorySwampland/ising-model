# Extreme mask boundary normalization

Research date: 2026-10-08. The actual full-interval self-cost is stable under a vanishing hole fugacity after the exact annealed bulk pressure is removed. The logarithmic relative error is at most a constant times \(z\log n\). This reaches extreme occupancies outside the central mask local limit and permits a diverging number of holes. At activity \(z=\lambda/n\), the weighted hole count has a quantitative Poisson approximation with mean \(\lambda q\), and a fixed number of holes has an explicit normalization relative to the full interval.

The proof uses the physical allocation order and the uniform critical energy comparison. It does not determine whether the large-length self-cost converges or diverges.

## Actual block and boundary cost

Put \(\beta=\beta_c\), \(K=K_{\rm IR}\ge1\), and use the [actual straight unit-shift geometry](../work/line-shift.md#geometry-and-statement). Its negative bonds are \(\{(x,0,j),(x,1,j)\}\) for \(x\ge1\). The selected bond is \(e_j=\{(1,0,j),(1,1,j)\}\), with physical energy \(X_j\in\{\pm1\}\). Its original coupling is \(-\beta\), its full flip has coupling \(+\beta\), and all vertical interactions remain \(+\beta\). Let \(\mu_\theta\), \(0\le\theta\le1\), be the stationary state with selected coupling \(-\beta+2\beta\theta\). In particular \(\mu_0\) and \(\mu_1\) are the two actual straight line positions.

Define

\[
S_n=\sum_{j=1}^nX_j,
\qquad
F_n(\theta)=\mu_0(e^{2\beta\theta S_n}),
\qquad
\nu_{n,\theta}(d\sigma)=F_n(\theta)^{-1}
e^{2\beta\theta S_n}\mu_0(d\sigma).
\tag{1}
\]

The block law has parameter \(\theta\) on rows \(1,\ldots,n\) and parameter zero on both exterior half-lines. Let \(p(\theta)\) be the [canonical softened-line pressure](../work/softened-pressure-regularity.md#state-and-pressure) per row relative to \(\mu_0\). Its normalization and derivative are

\[
p(0)=p(1)=0,
\qquad p'(\theta)=2\beta m(\theta),
\qquad m(\theta)=\mu_\theta X_0.
\]

Set

\[
B_n(\theta)=np(\theta)-\log F_n(\theta),
\qquad H_n=F_n(1),
\qquad c_n=-\log H_n=B_n(1),
\qquad L_n=1+\sum_{j=1}^n\frac1j.
\tag{2}
\]

The [inhomogeneous allocation order](softened-energy-fluctuation.md#exact-fold-and-association) applies to this actual family. Folding across \(y=1/2\) leaves two identical ferromagnetic half-lattices, while every selected energy is an increasing allocation variable. Arbitrary row-dependent rung parameters retain association and stochastic monotonicity. Raising the two outside half-lines from parameter zero to \(\theta\) therefore raises each interior energy mean.

The [signed energy comparison](../work/signed-energy-product.md) supplies, throughout that interpolation,
\(|\operatorname{Cov}(X_i,X_j)|\le2K^2/|i-j|^2\) for \(i\ne j\). Consequently

\[
\begin{aligned}
0\le m(\theta)-\nu_{n,\theta}X_j
&\le4\beta\theta K^2
\left[\sum_{q\le0}(j-q)^{-2}
+\sum_{q\ge n+1}(q-j)^{-2}\right],\\
0\le nm(\theta)-\nu_{n,\theta}S_n
&\le8\beta\theta K^2 L_n.
\end{aligned}
\tag{3}
\]

For precision, interpolate finitely many exterior rows in finite free boxes symmetric under the fold. Pass to the canonical state at fixed finite sources, then exhaust the exterior rows. The summable comparison bound and canonical uniqueness identify the stationary endpoint \(\mu_\theta\). No infinite exponential change of measure is used.

Differentiating the finite insertion in (1), and using the accepted canonical pressure derivative, now gives

\[
\boxed{\quad
0\le B_n'(\theta)
=2\beta[nm(\theta)-\nu_{n,\theta}S_n]
\le16\beta^2\theta K^2 L_n.
\quad}
\tag{4}
\]

The endpoint derivatives are one-sided. In particular, for \(0\le u\le v\le1\),

\[
\boxed{\quad
0\le B_n(v)-B_n(u)
\le8\beta^2K^2(v^2-u^2)L_n.
\quad}
\tag{5}
\]

Thus the full boundary cost dominates every intermediate self-cost. The exact all-mask average from [dense-mask-normalization.md](../work/dense-mask-normalization.md) is \(A_n=(\cosh\beta)^nF_n(1/2)\). If \(\rho=-p(1/2)-\log\cosh\beta\), then its bulk-subtracted boundary term is \(-\log A_n-\rho n=B_n(1/2)\), and

\[
0\le c_n-[-\log A_n-\rho n]
\le6\beta^2K^2L_n.
\tag{6}
\]

This compares two actual boundary quantities; the extensive midpoint pressure is not identified with \(c_n\).

## Exact hole fugacity

For \(I\subset[n]=\{1,\ldots,n\}\), let
\(H_I=\mu_0\exp(2\beta\sum_{j\in I}X_j)\).
Every mask is a full-strength finite geometry with unchanged exterior field. Let \(J=[n]\setminus I\) be its holes and define, for \(z\ge0\),

\[
Z_n(z)=\sum_{J\subset[n]}z^{|J|}H_{[n]\setminus J},
\qquad
\mathcal A_n(z)=\frac{Z_n(z)}{(1+z)^n}.
\tag{7}
\]

Here \(\mathcal A_n(z)\) is the actual mask average with independent prior hole probability \(z/(1+z)\). At \(z=0\) it is \(H_n\), and at \(z=1\) it is the uniform all-mask average. No individual source strength has been changed in these sums.

Write

\[
s=\sinh(2\beta),\qquad c=\cosh(2\beta),\qquad
D(z)=\sqrt{1+2cz+z^2},
\]

\[
\theta(z)=\frac1{4\beta}
\log\frac{e^{2\beta}+z}{e^{-2\beta}+z},
\qquad
g(z)=\log D(z)+p(\theta(z)),
\qquad
\psi(z)=g(z)-\log(1+z).
\tag{8}
\]

Then \(\theta(0)=1\), \(\theta(z)\downarrow0\), and
\(\theta'(z)=-s/[2\beta D(z)^2]\).
The pointwise identity
\(e^{2\beta X}+z=D(z)e^{2\beta\theta(z)X}\)
gives exactly

\[
Z_n(z)=D(z)^nF_n(\theta(z)),
\qquad
-\log Z_n(z)+ng(z)
=-\log\mathcal A_n(z)+n\psi(z)
=B_n(\theta(z)).
\tag{9}
\]

Thus \(g\) and \(\psi\) are the actual per-row pressures of the unnormalized and normalized mask sums. Equation (9) is an algebraic representation of full-strength geometries, rather than a replacement of their definition by a softened problem.

Since \(D(z)^2\ge1\),
\(1-\theta(z)\le sz/(2\beta)\).
Combining (5) and (9) proves the endpoint bound

\[
\boxed{\quad
0\le
\log\frac{Z_n(z)}{H_n e^{ng(z)}}
=\log\frac{\mathcal A_n(z)e^{-n\psi(z)}}{H_n}
\le8\beta^2K^2[1-\theta(z)^2]L_n
\le8\beta sK^2zL_n.
\quad}
\tag{10}
\]

In particular, for every sequence \(z_n\ge0\) with \(z_n\log(n+1)\to0\),

\[
\boxed{\quad
\frac{Z_n(z_n)e^{-ng(z_n)}}{H_n}
=\frac{\mathcal A_n(z_n)e^{-n\psi(z_n)}}{H_n}
\longrightarrow1.
\quad}
\tag{11}
\]

Equivalently, the bulk-subtracted fugacity average recovers \(c_n\) with a vanishing additive error. The theorem compares actual large-length quantities without assuming that \(c_n\) has a finite limit.

## Conditional rare holes

For \(z>0\), define the exact joint law

\[
\mathbb Q_{n,z}(J,d\sigma)
=Z_n(z)^{-1}z^{|J|}
e^{2\beta\sum_{j\notin J}X_j}\mu_0(d\sigma).
\tag{12}
\]

Its spin marginal is \(\nu_{n,\theta(z)}\). Given the spins, the hole indicators \(\eta_j=\mathbf1_{\{j\in J\}}\) are independent Bernoulli variables with probabilities

\[
\pi_z(X_j)=\frac{z}{e^{2\beta X_j}+z}
=\frac{z(c+z)-szX_j}{D(z)^2}.
\tag{13}
\]

At \(z=0\), the mask is deterministically hole-free and its spin law is \(\nu_{n,1}\). Put

\[
K_n=\sum_{j=1}^n\eta_j,
\qquad
\Lambda_n(\sigma)=\sum_{j=1}^n\pi_z(X_j),
\qquad
\chi_*=1+4K^2\zeta(2).
\]

The accepted [critical covariance and parameter bounds](softened-energy-fluctuation.md#covariance-and-parameter-continuity) give
\(\operatorname{Var}_{\nu_{n,\theta}}S_n\le\chi_*n\)
and
\(0\le m(1)-m(\theta)\le2\beta\chi_*(1-\theta)\).
Let \(a=m(1)\). The actual field-exchange symmetry identifies the reverse elementary bulge with the original one:

\[
q=\mu_1(e^{-2\beta X_0})
=c-sa
=\mu_0(e^{2\beta X_0}),
\qquad 0<q<1.
\tag{14}
\]

Equations (3) and (8) yield

\[
0\le na-\nu_{n,\theta(z)}S_n
\le ns\chi_*z+8\beta K^2L_n.
\tag{15}
\]

Using \(\pi_z(X)=ze^{-2\beta X}/(1+ze^{-2\beta X})\), the pointwise difference from \(ze^{-2\beta X}\) is at most \(z^2e^{4\beta}\). Therefore, with
\(D_*=e^{4\beta}+s^2\chi_*\),

\[
|\mathbb E\Lambda_n-nzq|
\le D_*nz^2+8\beta sK^2zL_n,
\qquad
\operatorname{Var}(\Lambda_n)
\le s^2\chi_*nz^2.
\tag{16}
\]

The variance statement follows directly from the affine formula (13), whose coefficient of \(S_n\) is \(-sz/D(z)^2\).

## Quantitative Poisson endpoint

With total variation normalized as half the \(\ell^1\) distance, the actual weighted hole count satisfies

\[
\boxed{\quad
\operatorname{TV}\!\left(
\mathcal L_{\mathbb Q_{n,z}}(K_n),
\operatorname{Pois}(nzq)\right)
\le2D_*nz^2+8\beta sK^2zL_n.
\quad}
\tag{17}
\]

Here is a direct proof, including the effect of the random conditional intensity. Given the spins, compare each Bernoulli probability \(\pi_j\) with a Poisson variable of the same mean. Their total variation is \(\pi_j(1-e^{-\pi_j})\le\pi_j^2\). Independent couplings and the sum map therefore bound the conditional count error by \(\sum_j\pi_j^2\le nz^2e^{4\beta}\). After averaging, the comparison law is the mixed Poisson law with intensity \(\Lambda_n\).

For a Poisson probability vector \(P_\lambda\), its second derivative is the second shift difference of that vector and has \(\ell^1\) norm at most four. Taylor expansion around \(\mathbb E\Lambda_n\), followed by expectation, cancels the linear term and bounds the total variation between the mixture and \(\operatorname{Pois}(\mathbb E\Lambda_n)\) by \(\operatorname{Var}(\Lambda_n)\). Finally, two Poisson laws have total variation at most the difference of their means, by an independent extra-Poisson coupling. Combining these three comparisons with (16) proves (17). This proof uses only conditional independence and the physical spin covariance estimate, not a Gibbs assumption about the hole variables.

At \(z=\lambda/n\), with \(\lambda\ge0\), (17) becomes

\[
\boxed{\quad
\operatorname{TV}\!\left(
\mathcal L(K_n),\operatorname{Pois}(\lambda q)\right)
\le\frac{2D_*\lambda^2+8\beta sK^2\lambda L_n}{n}.
\quad}
\tag{18}
\]

This is \(O_\lambda(\log(n+1)/n)\) for fixed \(\lambda\). It also tends to zero for every \(\lambda_n=o(\sqrt n)\), with the corresponding varying Poisson mean \(\lambda_nq\).

There is an equally explicit partition normalization. Differentiating the actual pressure in (8) gives

\[
g'(z)=\frac{c+z-sm(\theta(z))}{D(z)^2},
\qquad g(0)=0,
\qquad g'(0)=q.
\]

For \(0\le z\le1\), the mean bound above and \(q<1\) imply

\[
|g'(z)-q|\le C_g z,
\qquad C_g=s^2\chi_*+2c+2.
\]

Indeed the numerator of \(g'(z)-q\) is
\(s[a-m(\theta(z))]+z-q(2cz+z^2)\).
Integrating, then applying (10), proves

\[
\boxed{\quad
\left|\log\frac{Z_n(z)}{H_n}-qnz\right|
\le\frac{C_g}{2}nz^2+8\beta sK^2zL_n,
\qquad 0\le z\le1.
\quad}
\tag{19}
\]

Consequently

\[
\frac{Z_n(\lambda_n/n)}{H_n}
=e^{q\lambda_n}(1+o(1))
\qquad\text{whenever }\lambda_n=o(\sqrt n).
\tag{20}
\]

The exact pressure \(g\), rather than only its derivative \(q\), is retained in the larger window (11).

## Fixed-hole geometric ratio

For each fixed integer \(r\ge0\) and \(n\ge r\), define the uniform deletion average relative to the original full interval by

\[
R_{n,r}
=\binom nr^{-1}
\sum_{\substack{J\subset[n]\\|J|=r}}
\frac{H_{[n]\setminus J}}{H_n}.
\]

Then the actual extreme-occupancy ratios obey

\[
\boxed{\quad
R_{n,r}=q^r+O_r\!\left(\frac{\log(n+1)}n\right).
\quad}
\tag{21}
\]

For proof, take \(z=1/n\). The exact joint law gives

\[
R_{n,r}
=\frac{\mathbb Q_{n,1/n}(K_n=r)}
{\mathbb Q_{n,1/n}(K_n=0)}
\frac1{n^{-r}\binom nr}.
\]

Equation (18) approximates the two probabilities by the masses of \(\operatorname{Pois}(q)\), with error \(O(L_n/n)\). Its zero mass \(e^{-q}\) is positive, while
\(n^{-r}\binom nr=(r!)^{-1}[1+O_r(n^{-1})]\).
This proves (21); \(r=0\) is exact. These are averages of full-strength geometries at occupancy \(n-r\), normalized by the actual full interval, rather than a central occupancy saddle.

## Diverging holes with the same boundary normalization

The window (11) can contain many holes. If \(z_n\to0\) and \(nz_n\to\infty\), (16) and conditional total variance give

\[
\frac{K_n}{nz_n}\longrightarrow q
\quad\text{in probability under }\mathbb Q_{n,z_n}.
\tag{22}
\]

Indeed the mean error divided by \(nz_n\) is bounded by
\(D_*z_n+8\beta sK^2L_n/n\), while
\(\operatorname{Var}K_n)/(nz_n)^2
\le e^{2\beta}/(nz_n)+s^2\chi_*/n\).

Let \(T_n\) count every actual kink of the mask, including its two exterior transitions when present. If \(A_n^{\rm adj}=\sum_{j=1}^{n-1}\eta_j\eta_{j+1}\), binary run counting gives

\[
T_n=2[K_n-A_n^{\rm adj}+1-\eta_1-\eta_n].
\]

Conditional independence implies
\(\mathbb E A_n^{\rm adj}\le nz_n^2e^{4\beta}\).
Thus

\[
\frac{T_n}{nz_n}\longrightarrow2q
\quad\text{in probability}.
\tag{23}
\]

For example, take \(z_n=[\log(n+1)]^{-2}\). There are asymptotically \(qn/[\log(n+1)]^2\) holes and twice that many actual kinks, yet the bulk-subtracted fugacity ratio in (11) tends to one with logarithmic relative error \(O(1/\log(n+1))\). This example uses the exact \(g(z_n)\); it does not extend the linear-pressure or Poisson window in (18)–(20) to this scale.

## Scope

All limits concern the canonical critical straight unit-shift model. Every mask summand retains the original full coupling magnitude and closes back to the complete exterior sign field. The softened parameter in (8) is an exact representation of their fugacity sum. The relevant pressures remain explicit in (9)–(11); the equality \(p(1)=0\) is the accepted canonical geometric translation identity, not an assumption about an arbitrary finite-width approximation.

The new control is a uniform endpoint continuity bound for the actual boundary self-cost, a quantitative rare-hole law, and a fixed-hole normalization relative to \(H_n\). It does not prove that \(c_n\) converges, give a nontrivial lower divergence, or assign a universal isolated-corner prefactor. The derivative bound grows logarithmically with \(n\), and the endpoint limits do not remove that remaining question.

## Review

The research lead completed an [independent nonauthor reconstruction](extreme-mask-boundary-review.md) of the actual source, equations (1)–(23), including every constant, pressure normalization, conditional probability comparison, and limiting window. The audit passed without a mathematical correction. The canonical consolidation is [extreme-mask-boundary.md](../work/extreme-mask-boundary.md).
