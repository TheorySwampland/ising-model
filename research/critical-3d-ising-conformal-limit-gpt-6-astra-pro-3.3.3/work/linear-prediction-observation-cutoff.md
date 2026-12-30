# An observation cutoff for the complete microscopic linear predictor

Written 2026-10-07 by the current-mixing investigator, unit Ising 3.3.3. This is an addendum to [linear-plane-projection.md](linear-plane-projection.md), LP36–LP39. The earlier manuscript remains unchanged. The source checkpoint is [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c); the exact same-session sources are recorded below.

The Gaussian observation response of the complete optimal microscopic linear residual can also be cut off at a logarithmic time, uniformly in the outer box. A Bayes mean-square estimate controls the boundary predictor using its coefficient \(\ell^2\) norm, which finite energy bounds uniformly. The resulting tail is \(O(a^\varepsilon+1/\log(1/a))\). Under the separate Riesz two-point premises of the projection theorem, the positive nonlinear energy therefore persists in the retained finite time interval.

## 1. Exact finite observation identities

Work in the actual zero-field free Ising law in
\(\Lambda_N=[-N,N]^3\cap\mathbb Z^3\), at \(\beta_c\). Let
\(B_N=\Lambda_N\cap\{x_1=0\}\), and write
\(\mathcal B_N=\sigma(\sigma_z:z\in B_N)\).
For a real bulk observable \(X_a\) supported strictly above the plane, let

\[
M_{a,N}=\mathbb E_N[X_a\mid\mathcal B_N],
\qquad
L_{a,N}=\sum_{z\in B_N}g_{a,N}(z)\sigma_z
\]

be, respectively, its complete conditional mean and its orthogonal projection onto the linear span of all the plane spins. The coefficient vector is deterministic, computed in the finite zero-field law. Put
\(R_{a,N}=X_a-L_{a,N}\).

Sample this Ising configuration and independent standard Brownian motions \(W_z(s)\), and observe
\[
Y_z(s)=s\sigma_z+W_z(s),\qquad z\in B_N.
\]
Let \(\mathcal F_T\) be the completed filtration of these observations through time \(T\). The posterior is the same finite Ising graph with field \(Y_z(T)\) added at \(z\), and depends only on \(Y(T)\).

For any fixed observable \(Z\) on this finite spin space, define its remaining observation energy

\[
\mathcal T_{N,Z}(T)
=\int_T^\infty\mathbf E_N
\sum_{z\in B_N}
\operatorname{Cov}_{N,Y(s)}(Z,\sigma_z)^2\,ds .
\]

GF5–GF6 of [markov-gaussian-observation.md](markov-gaussian-observation.md) give the exact conditional-variance identity

\[
\mathcal T_{N,Z}(T)
=\mathbf E_N\left|
\mathbb E_N[Z\mid\mathcal B_N]
-\mathbf E_N[Z\mid\mathcal F_T]\right|^2 .
\tag{LCF1}
\]

All identities in this section are finite-graph statements. They follow from the \(L^2\) isometry for the observation martingale and its terminal conditional mean, since \(Y_z(s)/s\to\sigma_z\) for every one of the finitely many observed spins. Conditional expectations include the independent noise when appropriate.

For any deterministic linear plane observable \(L=g\cdot\sigma_B\), a direct estimate strengthens the usefulness of LCF1. Its Bayes conditional mean minimizes mean-square error among functions of \(Y(T)\). The particular estimator \(g\cdot Y(T)/T\) has error \(g\cdot W(T)/T\). Therefore

\[
\boxed{\quad
\mathcal T_{N,L}(T)
=\mathbf E_N|L-\mathbf E_N[L\mid\mathcal F_T]|^2
\le \frac{\|g\|_{\ell^2(B_N)}^2}{T},
\qquad T>0.
\quad}
\tag{LCF2}
\]

This estimate holds for every prior on the finite spin vector and every real coefficient vector. Independence of the observation noises makes its last mean square exactly \(\|g\|_2^2/T\).

Conditional expectation is linear. Applying the triangle inequality in squared \(L^2\) form to LCF1 for \(R_{a,N}=X_a-L_{a,N}\) gives

\[
\mathcal T_{N,R_{a,N}}(T)
\le 2\mathcal T_{N,X_a}(T)
+\frac{2\|g_{a,N}\|_2^2}{T}.
\tag{LCF3}
\]

Thus the response tail of the bulk observable and the coefficient norm of its exact plane regression suffice.

## 2. Uniform estimates under the two-point power upper bound

Fix \(p=2\Delta\in(1,2)\), \(c>0\), and a real
\(f\in C_c^\infty((0,\infty)\times\mathbb R^2)\). Choose \(d>0\) so that the normal support of \(f\) lies above \(d\), and define

\[
X_a=c\,a^{3-\Delta}\sum_x f(ax)\sigma_x,
\qquad 0<a<1.
\]

At each fixed \(a\), take \(N\) large enough to contain the entire supports of \(X_a\) and its reflection \(X_a^-\). Assume only the additional upper bound

\[
G(x)=\mathbb E_\infty[\sigma_0\sigma_x]
\le C_G(1+|x|_\infty)^{-p}.
\tag{LCF4}
\]

A Riesz asymptotic or a field law is not needed for the tail estimate in this section.

### 2.1 The bulk term

For \(z\in B_N\), put
\[
A_{a,N}(z)=
\sum_x |c a^{3-\Delta}f(ax)|\,
\mathbb E_N[\sigma_x\sigma_z].
\]
The single-site variance factor in the finite DSS pinning estimate and the planted observation tail, GF11–GF15, imply

\[
\mathcal T_{N,X_a}(T)
\le C_\beta e^{-T/8}
\sum_{z\in B_N}A_{a,N}(z)^2 .
\tag{LCF5}
\]

The constant is independent of \(a,N\), the number of observed spins, and \(T\ge0\). In particular, the retained factor is the square of the single-site posterior variance before averaging the observation noise.

Here the last sum can be bounded uniformly in the box. By free-boundary GKS domination and LCF4, for \(z=(0,u)\),

\[
A_{a,N}(0,u)
\le C_fa^\Delta(1+|au|)^{-p}.
\]

To verify this, in a fixed bounded macroscopic neighborhood of the tangential support, every bulk point is at least \(d/a\) from the plane. The two-point bound therefore contributes \(O(a^p)\), while the sum of the absolute bulk weights is \(O(a^{-\Delta})\). Outside that neighborhood, the tangential distance from the support supplies the extra factor \((1+|au|)^{-p}\). All constants depend only on the fixed packet, the normalization, and the parameters in LCF4.

Since \(2p>2\), summation over the two-dimensional plane gives

\[
\sum_{z\in B_N}A_{a,N}(z)^2
\le C_f a^{p-2}.
\tag{LCF6}
\]

This is the fixed-packet estimate GF20–GF21, now used only for \(X_a\).

### 2.2 The complete regression coefficients

Let \(C_N\) be the plane covariance matrix. The checkerboard finite-energy argument, LP10, gives
\[
C_N\succeq c_\beta I,\qquad
c_\beta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
\]
Consequently

\[
c_\beta\|g_{a,N}\|_2^2
\le g_{a,N}^{\mathsf T}C_Ng_{a,N}
=\mathbb E_N L_{a,N}^2
\le\mathbb E_N M_{a,N}^2.
\tag{LCF7}
\]

The last inequality is orthogonal projection inside the plane sigma algebra. Conditional independence of the two half-boxes and reflection give
\[
\mathbb E_N M_{a,N}^2=\mathbb E_N[X_aX_a^-].
\]

This reflected moment is uniformly bounded using the macroscopic gap. Explicitly, the reflected supports are separated in the normal direction by at least \(2d/a\). Each pair correlation is at most \(C_da^p\), by GKS and LCF4. Each of the two sums of absolute packet coefficients is \(O(a^{-\Delta})\). It follows that
\[
0\le\mathbb E_N[X_aX_a^-]
\le C_f a^p a^{-2\Delta}=C_f .
\]
The argument uses the absolute weights and therefore includes signed \(f\). Combining with LCF7,

\[
\boxed{\quad
\|g_{a,N}\|_2^2\le C_f/c_\beta
\quad\text{uniformly in }a,N.
\quad}
\tag{LCF8}
\]

No bound on the number of nonzero regression coefficients or their \(\ell^1\) norm is involved.

## 3. The logarithmic cutoff and its limit order

Define the complete nonlinear energy and its retained response integral by

\[
\begin{split}
D_{a,N}
&=\mathbb E_N|M_{a,N}-L_{a,N}|^2,\\
I_{a,N}(T)
&=\int_0^T\mathbf E_N
\sum_{z\in B_N}
\operatorname{Cov}_{N,Y(s)}(R_{a,N},\sigma_z)^2\,ds.
\end{split}
\]

Both \(X_a\) and \(L_{a,N}\) are odd under global spin flip. Thus their difference has zero mean, and the complete observation energy is \(D_{a,N}\), as in LP37. LCF3, LCF5, LCF6 and LCF8 give the uniform finite-box estimate

\[
\boxed{\quad
0\le D_{a,N}-I_{a,N}(T)
\le C_f\left(a^{p-2}e^{-T/8}+\frac1T\right),
\qquad T>0.
\quad}
\tag{LCF9}
\]

For any fixed \(\varepsilon>0\), take

\[
T_a=8(2-p+\varepsilon)\log(1/a),
\qquad 0<a<e^{-1}.
\]

Then

\[
\boxed{\quad
0\le D_{a,N}-I_{a,N}(T_a)
\le C_{f,\varepsilon}
\left(a^\varepsilon+\frac1{\log(1/a)}\right)
=:e_a,\qquad e_a\longrightarrow0.
\quad}
\tag{LCF10}
\]

The estimate is uniform in every sufficiently large finite box at each fixed \(a\). It supplies a cutoff for the exact growing-support optimal regression coefficients, supplementing the earlier fixed-smooth-coefficient tail.

At fixed \(a\), the complete energy \(D_{a,N}\) has an outer-volume limit \(D_a\), by LP21 and LP32. Existence of an outer-volume limit for the retained integral itself is not needed. LCF10 gives

\[
\max\{0,D_a-e_a\}
\le\liminf_{N\to\infty}I_{a,N}(T_a)
\le\limsup_{N\to\infty}I_{a,N}(T_a)
\le D_a .
\tag{LCF11}
\]

These are inequalities between limits of finite integrals. The proof neither exchanges the time integral with \(N\to\infty\) nor constructs an infinite-plane posterior.

## 4. The positive energy remains in this interval under the Riesz premises

Now additionally impose the precise same-subsequence Riesz two-point hypothesis (R) in LP1. Choose the fixed product packet
\(f(t,z)=\rho(t)\psi(z)\), where
\(\rho\in C_c^\infty((0,\infty))\) is nonnegative and nonzero, and
\(\psi\in C_c^\infty(\mathbb R^2)\) is real and nonzero. LP8 and LP35 prove
\(D_a\to d_f>0\) along that specified sequence.

The squeeze in LCF11 therefore yields

\[
\boxed{\quad
\lim_{a\downarrow0}\liminf_{N\to\infty}I_{a,N}(T_a)
=\lim_{a\downarrow0}\limsup_{N\to\infty}I_{a,N}(T_a)
=d_f>0.
\quad}
\tag{LCF12}
\]

The zero-field response of this residual vanishes at every plane site by exact regression, LP36. LCF12 shows that a positive amount of its random-field response is nevertheless retained before \(T_a\), under the two-point hypotheses. The observations are still the planted finite Ising observations throughout.

This does not prove that a macroscopic nonlinear polynomial captures the limiting energy. It also does not assume or establish a Gaussian or non-Gaussian field law. To turn the Markov route into a non-Gaussianity proof, the actual nonlinear approximation required by SG4b, or the corresponding strict prediction improvement, remains necessary. The cutoff only removes the possibility that the entire energy identified by LP38 escapes to later observation times.

## Source record

| Source | Frozen content | Exact use |
|---|---|---|
| [markov-gaussian-observation.md](markov-gaussian-observation.md) | SHA256 81dc0bd2d0de9897042d439872321694ed51c01cd61bf9cac62fa47a8ea7c090 | GF5–GF6: finite observation martingale identity; GF11–GF15: retained single-site variance and uniform exponential observation tail; GF20–GF21: the fixed bulk packet's plane response budget. |
| [linear-plane-projection.md](linear-plane-projection.md) | SHA256 c75fb71f4946c257384f6c3c776b93c54cacfc96fe99f94472f9b983a989af40 | LP10: covariance coercivity; LP21, LP32: existence of the complete outer-volume energy; LP8, LP35: its strictly positive Riesz limit under the displayed additional hypothesis; LP36–LP38: the exact microscopic linear residual and complete response integral. |
| [markov-boundary-gluing.md](markov-boundary-gluing.md) | SHA256 7f620fdd97dcba64120c16152bdc78590a7f5b5bf7014c960efcc52e29a2a772 | SG4b identifies the nonlinear strong-approximation target that the cutoff does not settle. |

LCF2 is the elementary Bayes mean-square comparison proved in §1; no coefficient-positivity theorem or extra correlation inequality is imported for that step. No source file was modified.
