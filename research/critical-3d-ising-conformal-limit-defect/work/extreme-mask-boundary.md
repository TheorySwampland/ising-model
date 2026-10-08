# Extreme mask boundary normalization

Research date: 2026-10-08. An exact fugacity sum of actual full-strength masks recovers the full-interval boundary self-cost, with logarithmic relative error \(O(z\log n)\), after its actual bulk pressure is removed. This controls the extreme-occupancy endpoint and permits a diverging number of holes. The weighted rare-hole count has a quantitative Poisson approximation, and deleting a fixed number \(r\) of uniformly located rows has limiting ratio \(q^r\) relative to the full interval.

The normalization retains the unknown full-interval self-cost. It does not decide whether that cost converges or diverges at large length.

## Physical boundary derivative

Put \(\beta=\beta_c\), \(K=K_{\rm IR}\ge1\), and use the [actual straight unit-shift geometry](line-shift.md#geometry-and-statement). Its negative bonds are \(\{(x,0,j),(x,1,j)\}\) for \(x\ge1\); the selected energy is \(X_j=\sigma_{(1,0,j)}\sigma_{(1,1,j)}\). Let \(\mu_\theta\), \(0\le\theta\le1\), have selected coupling \(-\beta+2\beta\theta\) at every row, with all vertical couplings \(+\beta\). The [canonical pressure](softened-pressure-regularity.md#state-and-pressure) relative to \(\mu_0\) satisfies \(p(0)=p(1)=0\) and \(p'(\theta)=2\beta m(\theta)\), where \(m(\theta)=\mu_\theta X_0\).

For \(n\ge1\), define

\[
\begin{gathered}
S_n=\sum_{j=1}^nX_j,\qquad
F_n(\theta)=\mu_0(e^{2\beta\theta S_n}),\qquad
\nu_{n,\theta}=F_n(\theta)^{-1}e^{2\beta\theta S_n}\mu_0,\\
B_n(\theta)=np(\theta)-\log F_n(\theta),\qquad
H_n=F_n(1),\qquad c_n=-\log H_n=B_n(1),\qquad
L_n=1+\sum_{j=1}^n j^{-1}.
\end{gathered}
\tag{1}
\]

The block law has parameter zero on both exterior half-lines. The [inhomogeneous allocation order](../msg/softened-energy-fluctuation.md#exact-fold-and-association) shows that raising those exterior parameters to \(\theta\) raises every interior energy mean. Throughout this physical interpolation, the [signed energy comparison](signed-energy-product.md) gives \(|\operatorname{Cov}(X_i,X_j)|\le2K^2/|i-j|^2\). Hence

\[
\begin{aligned}
0\le m(\theta)-\nu_{n,\theta}X_j
&\le4\beta\theta K^2
\left[\sum_{q\le0}(j-q)^{-2}
+\sum_{q\ge n+1}(q-j)^{-2}\right],\\
0\le nm(\theta)-\nu_{n,\theta}S_n
&\le8\beta\theta K^2L_n.
\end{aligned}
\tag{2}
\]

Interpolate finitely many exterior rows in free boxes symmetric under the fold, pass to the canonical state at fixed sources, and then exhaust the exterior rows. The summable bound and canonical uniqueness identify the stationary endpoint. The sum of the two boundary tails is \(2\sum_{r\ge1}\min(n,r)/r^2\le2L_n\).

Differentiating the finite insertion and the canonical pressure proves

\[
\boxed{\quad
\begin{gathered}
0\le B_n'(\theta)
=2\beta[nm(\theta)-\nu_{n,\theta}S_n]
\le16\beta^2\theta K^2L_n,\\
0\le B_n(v)-B_n(u)
\le8\beta^2K^2(v^2-u^2)L_n,
\qquad 0\le u\le v\le1.
\end{gathered}
\quad}
\tag{3}
\]

Endpoint derivatives are one-sided. In particular every intermediate boundary cost lies below \(c_n\). For the exact [all-mask average](dense-mask-normalization.md), \(A_n=(\cosh\beta)^nF_n(1/2)\), its bulk-subtracted cost is \(-\log A_n-\rho n=B_n(1/2)\), with \(\rho=-p(1/2)-\log\cosh\beta\). Thus \(0\le c_n-[-\log A_n-\rho n]\le6\beta^2K^2L_n\). This does not identify the extensive midpoint pressure with the full-interval boundary cost.

## Exact endpoint fugacity

For \(I\subset[n]=\{1,\ldots,n\}\), write \(H_I=\mu_0\exp(2\beta\sum_{j\in I}X_j)\). Each mask makes full coupling flips and returns to the complete original exterior sign field. Define the hole-fugacity sum and its normalized prior average by

\[
Z_n(z)=\sum_{J\subset[n]}z^{|J|}H_{[n]\setminus J},
\qquad
\mathcal A_n(z)=\frac{Z_n(z)}{(1+z)^n},
\qquad z\ge0.
\tag{4}
\]

Here \(J\) is the hole set. The prior hole probability is \(z/(1+z)\); \(\mathcal A_n(0)=H_n\) and \(\mathcal A_n(1)=A_n\). Put

\[
\begin{gathered}
s=\sinh(2\beta),\qquad c=\cosh(2\beta),\qquad
D(z)=\sqrt{1+2cz+z^2},\\
\theta(z)=\frac1{4\beta}
\log\frac{e^{2\beta}+z}{e^{-2\beta}+z},\qquad
g(z)=\log D(z)+p(\theta(z)),\qquad
\psi(z)=g(z)-\log(1+z).
\end{gathered}
\tag{5}
\]

The exact identity \(e^{2\beta X}+z=D(z)e^{2\beta\theta(z)X}\) gives

\[
Z_n(z)=D(z)^nF_n(\theta(z)),\qquad
-\log Z_n(z)+ng(z)
=-\log\mathcal A_n(z)+n\psi(z)
=B_n(\theta(z)).
\tag{6}
\]

Thus \(g\) and \(\psi\) are the actual per-row pressures of the two sums. No individual mask source has been softened: \(\theta(z)\) represents their exact sum. Since \(\theta(0)=1\), \(\theta'(z)=-s/[2\beta D(z)^2]\), and \(D^2\ge1\), equation (3) proves

\[
\boxed{\quad
0\le\log\frac{Z_n(z)e^{-ng(z)}}{H_n}
=\log\frac{\mathcal A_n(z)e^{-n\psi(z)}}{H_n}
\le8\beta^2K^2[1-\theta(z)^2]L_n
\le8\beta sK^2zL_n.
\quad}
\tag{7}
\]

Consequently, for every \(z_n\ge0\) with \(z_n\log(n+1)\to0\),

\[
\boxed{\quad
\frac{Z_n(z_n)e^{-ng(z_n)}}{H_n}
=\frac{\mathcal A_n(z_n)e^{-n\psi(z_n)}}{H_n}
\longrightarrow1.
\quad}
\tag{8}
\]

The bulk-subtracted boundary cost approaches \(c_n\) with a vanishing additive error, irrespective of whether \(c_n\) has a finite limit.

## Quantitative rare-hole law

For \(z>0\), introduce the exact mask-spin law

\[
\mathbb Q_{n,z}(J,d\sigma)
=Z_n(z)^{-1}z^{|J|}e^{2\beta\sum_{j\in[n]\setminus J}X_j}\mu_0(d\sigma),
\qquad
\pi_z(X)=\frac{z}{e^{2\beta X}+z}
=\frac{z(c+z)-szX}{D(z)^2}.
\tag{9}
\]

Its spin marginal is \(\nu_{n,\theta(z)}\). Given the spins, the hole indicators \(\eta_j\) are independent Bernoulli variables with probabilities \(\pi_z(X_j)\). At \(z=0\), the mask is hole-free. Set \(K_n=\sum_j\eta_j\), \(\Lambda_n=\sum_j\pi_z(X_j)\), and \(\chi_*=1+4K^2\zeta(2)\). The [physical covariance and parameter bounds](../msg/softened-energy-fluctuation.md#covariance-and-parameter-continuity) give \(\operatorname{Var}_{\nu_{n,\theta}}S_n\le\chi_*n\) and \(0\le m(1)-m(\theta)\le2\beta\chi_*(1-\theta)\). Actual field exchange and the strict elementary cost identify

\[
a=m(1),\qquad
q=\mu_1(e^{-2\beta X_0})=c-sa
=\mu_0(e^{2\beta X_0}),\qquad 0<q<1.
\tag{10}
\]

Combining the parameter change with (2) gives
\(0\le na-\nu_{n,\theta(z)}S_n\le ns\chi_*z+8\beta K^2L_n\).
Also \(|\pi_z(X)-ze^{-2\beta X}|\le z^2e^{4\beta}\). Therefore, with \(D_*=e^{4\beta}+s^2\chi_*\),

\[
|\mathbb E\Lambda_n-nzq|
\le D_*nz^2+8\beta sK^2zL_n,
\qquad
\operatorname{Var}(\Lambda_n)\le s^2\chi_*nz^2.
\tag{11}
\]

The variance follows from the affine coefficient \(-sz/D^2\) in (9). In total variation, normalized as half the \(\ell^1\) distance,

\[
\boxed{\quad
\begin{aligned}
\operatorname{TV}(\mathcal L_{\mathbb Q_{n,z}}(K_n),\operatorname{Pois}(nzq))
&\le2D_*nz^2+8\beta sK^2zL_n,\\
\operatorname{TV}(\mathcal L_{\mathbb Q_{n,\lambda/n}}(K_n),\operatorname{Pois}(\lambda q))
&\le\frac{2D_*\lambda^2+8\beta sK^2\lambda L_n}{n},
\qquad\lambda\ge0.
\end{aligned}
\quad}
\tag{12}
\]

To prove this, condition on the spins. A Bernoulli variable of mean \(u\) has distance \(u(1-e^{-u})\le u^2\) from \(\operatorname{Pois}(u)\). Independent coupling followed by summation gives error at most \(nz^2e^{4\beta}\). The resulting mixed Poisson law differs from \(\operatorname{Pois}(\mathbb E\Lambda_n)\) by at most \(\operatorname{Var}\Lambda_n\): the Poisson probability vector has second derivative with \(\ell^1\) norm at most four, and Taylor expansion cancels the centered linear term. Finally changing a Poisson mean costs at most its absolute change. Equation (11) then gives (12). No Gibbs assumption about the holes is used.

The rate is \(O_\lambda(\log(n+1)/n)\) at fixed \(\lambda\), and tends to zero throughout \(\lambda_n=o(\sqrt n)\), including a varying Poisson mean.

## Extreme occupancy normalization

The pressure derivative is \(g'(z)=[c+z-sm(\theta(z))]/D(z)^2\), so \(g(0)=0\) and \(g'(0)=q\). For \(0\le z\le1\),
\(|g'(z)-q|\le C_gz\), where \(C_g=s^2\chi_*+2c+2\). Indeed its numerator is \(s[a-m(\theta(z))]+z-q(2cz+z^2)\). Integration and (7) give

\[
\boxed{\quad
\left|\log\frac{Z_n(z)}{H_n}-qnz\right|
\le\frac{C_g}{2}nz^2+8\beta sK^2zL_n,
\qquad 0\le z\le1.
\quad}
\tag{13}
\]

It follows that \(Z_n(\lambda_n/n)/H_n=e^{q\lambda_n}(1+o(1))\) for every nonnegative \(\lambda_n=o(\sqrt n)\). The larger endpoint window (8) retains the exact pressure \(g\).

For each fixed integer \(r\ge0\), the uniform deletion average satisfies

\[
\boxed{\quad
R_{n,r}:=\binom nr^{-1}
\sum_{\substack{J\subset[n]\\|J|=r}}
\frac{H_{[n]\setminus J}}{H_n}
=q^r+O_r\!\left(\frac{\log(n+1)}n\right),
\qquad n\ge\max\{1,r\}.
\quad}
\tag{14}
\]

At \(z=1/n\), this ratio equals
\(\mathbb Q(K_n=r)/[\mathbb Q(K_n=0)n^{-r}\binom nr]\).
Equation (12) approximates the two probabilities by the masses of \(\operatorname{Pois}(q)\), with error \(O(L_n/n)\). Its zero mass is \(e^{-q}>0\), and \(n^{-r}\binom nr=(r!)^{-1}[1+O_r(n^{-1})]\). This proves (14), with \(r=0\) exact. The denominator remains the actual full interval, so this is an extreme-occupancy result outside the central Gaussian regime.

## Growing hole set

If \(z_n\to0\) and \(nz_n\to\infty\), let \(T_n\) count all actual kinks, including exterior transitions. Then

\[
\boxed{\quad
\frac{K_n}{nz_n}\longrightarrow q,
\qquad
\frac{T_n}{nz_n}\longrightarrow2q
\quad\text{in probability under }\mathbb Q_{n,z_n}.
\quad}
\tag{15}
\]

The mean error in (11), divided by \(nz_n\), tends to zero. Conditional total variance gives
\(\operatorname{Var}K_n\le nz_ne^{2\beta}+s^2\chi_*nz_n^2\), proving the first limit. If \(A_n^{\rm adj}=\sum_{j=1}^{n-1}\eta_j\eta_{j+1}\), binary run counting gives \(T_n=2[K_n-A_n^{\rm adj}+1-\eta_1-\eta_n]\). Conditional independence bounds \(\mathbb E A_n^{\rm adj}\le nz_n^2e^{4\beta}\), proving the second limit.

For \(z_n=[\log(n+1)]^{-2}\), there are asymptotically \(qn/\log^2(n+1)\) holes and twice that many kinks, while (8) tends to one with logarithmic relative error \(O(1/\log(n+1))\). This uses the exact pressure; it does not extend the Poisson or linear-pressure window to this scale.

## Scope and review

All limits are canonical critical limits of full-strength finite masks. Each mask closes back to the complete exterior sign field. The equality \(p(1)=0\) is the actual geometric translation identity, not an assertion about an arbitrary finite-width pressure. The endpoint normalization does not determine finiteness or divergence of \(c_n\), or a universal isolated-corner factor.

The [complete source](../msg/extreme-mask-boundary.md), equations (1)–(23), and its [completed independent nonauthor review](../msg/extreme-mask-boundary-review.md) establish the physical allocation comparison, exact fugacity identity, constants, Poisson error, and endpoint limits. This canonical consolidation adds no mathematical claim.

The complete canonical file, equations (1)–(15), and the two continuation pointers in [dense-mask-normalization.md](dense-mask-normalization.md) and [dilute-kink-normalization.md](dilute-kink-normalization.md) passed a separate [independent actual-file promotion audit](../msg/extreme-mask-boundary-review.md#canonical-promotion-review). The review confirms the exact pressure subtraction, uniform fixed-hole average, limiting windows, and unresolved large-length self-cost.
