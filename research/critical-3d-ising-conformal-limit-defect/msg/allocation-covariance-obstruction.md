# Allocation covariance has no universal spin-square comparison

Research date: 2026-10-08. Consider two identical ferromagnetic layers with law

\[
\mu(\sigma,\tau)\propto
\exp\!\left[\sum_{ab\in E}J_{ab}(\sigma_a\sigma_b+\tau_a\tau_b)
+\sum_a h_a\sigma_a\tau_a\right],
\qquad J_{ab}\ge0.
\]

Set \(\alpha_a=\sigma_a\tau_a\), \(L(a,b)=\mu(\sigma_a\sigma_b)\), and \(M(a,b)=\mu(\sigma_a\tau_b)\). Two proposed bounds fail for arbitrary bounded signed rung fields:

* \(\operatorname{Cov}(\alpha_a,\alpha_b)\le L(a,b)^2+M(a,b)^2\) fails already on a four-cycle, with every \(J=\beta_c\) and every \(|h_a|\le\beta_c\).
* No finite universal constant \(C\) can give \(\operatorname{Cov}(\alpha_a,\alpha_b)\le C L(a,b)^2\) over all such finite graphs, even when every intralayer coupling is exactly \(\beta_c\). A chain of nearest-neighbor planar diamonds supplies an exact counterexample family. The same family defeats every fixed multiple of \(L^2+M^2\).

Neither example has the straight folded field \(h_{r,y,z}=\beta_c\gamma_y\mathbf1_{r=0}\). No conclusion against a bound specific to that geometric field is claimed.

The exact arithmetic in [allocation-covariance-check.py](../work/allocation-covariance-check.py) verifies the finite spin-sum identity and the diamond transfer determinant:

```sh
uv run --with sympy python research/critical-3d-ising-conformal-limit-defect/work/allocation-covariance-check.py
```

The final execution completed with exit code **0**, including the tuned odd-eigenvalue determinant assertion. The tested source has SHA-256:

```text
ab6a1eee224795a922289eee19ce049766021958ea459ada1ccd81b794c85de7
```

Recorded stdout:

```text
Square Z²(Cov−L²−M²): -8*(x - 1)**6*(x + 1)**6*(x**2 + 1)**6*(x**4 + 1)*(x**8 - 2*x**6 - 2*x**4 - 2*x**2 + 1)/x**18
Verified: 4096 sinh(2β)^6 cosh(2β) [1+cosh(2β)−cosh(2β)^2].
Tuned diamond: det(even) − odd eigenvalue² = 4 u² z² > 0.
Diamond allocation rate / spin rate²: -(u**2*z - z - 2)**2/((u - 1)*(u + 1)*(u*z + z + 2)**2)
Exact admissible witness: 277389025/268857816 > 1
```

The final source and completed execution were confirmed by the checker author; a metadata-only SHA-256 inspection matched the tested content. No mathematical rerun was performed during this record's finalization. The independent analytic review recorded below is retained separately from this execution record.

## Four-cycle counterexample at the critical coupling

Take \(H\) to be the cycle \(0\!-\!1\!-\!2\!-\!3\!-\!0\), put \(J=\beta>0\) on every edge in both layers, and choose

\[
(h_0,h_1,h_2,h_3)=(\beta,-\beta/2,\beta,-\beta/2).
\]

Use the opposite vertices \(a=1,b=3\). Let \(Z\) be the raw partition function over the \(2^8\) spin states, without an omitted normalization factor. Exact summation gives

\[
\boxed{
Z^2\left[\operatorname{Cov}(\alpha_1,\alpha_3)-L(1,3)^2-M(1,3)^2\right]
=4096\sinh^6(2\beta)\cosh(2\beta)
\left[1+\cosh(2\beta)-\cosh^2(2\beta)\right].
}
\tag{1}
\]

For an explicit polynomial certificate, put \(x=e^\beta\). The numerator on the left of (1) equals

\[
-\frac8{x^{18}}(x-1)^6(x+1)^6(x^2+1)^6(x^4+1)
(x^8-2x^6-2x^4-2x^2+1).
\tag{2}
\]

The checker sums the six unnormalized moments \(Z,Z\mu\alpha_1,Z\mu\alpha_3,Z\mu(\alpha_1\alpha_3),ZL,ZM\), forms the indicated quadratic numerator, and verifies (1) and (2) as exact Laurent-polynomial identities.

The last factor in (1) is positive for

\[
1<\cosh(2\beta)<\frac{1+\sqrt5}{2}.
\]

In particular it is positive throughout \(0<\beta\le\beta_c(\mathbb Z^2)\), since \(\cosh(2\beta_c(\mathbb Z^2))=\sqrt2<(1+\sqrt5)/2\). Ferromagnetic domain monotonicity gives \(\beta_c(\mathbb Z^3)\le\beta_c(\mathbb Z^2)\), so (1) is strictly positive at the actual three-dimensional critical point, with all rung magnitudes at most that critical point. No decimal estimate of \(\beta_c(\mathbb Z^3)\) is used.

For numerical calibration only, at \(\beta=0.22165\),

\[
\operatorname{Cov}(\alpha_1,\alpha_3)=0.008789157319513768,
\quad L=0.09190870820757044,
\quad M=0.0019024506862277482,
\]

giving \(\operatorname{Cov}/(L^2+M^2)=1.0400348081782842\).

## Diamond chain at exactly critical intralayer coupling

Let \(H\) have junction vertices \(v_j\), \(j\in\mathbb Z\). Between \(v_j\) and \(v_{j+1}\), put two internally disjoint paths of length two, through vertices \(a_j\) and \(b_j\). All intralayer edges have coupling \(J>0\). Put rung field \(h>0\) at every internal vertex and a negative rung field \(g\), chosen below, at every junction. This is a nearest-neighbor planar graph of maximum degree four: embed \(v_j=(j,j)\), \(a_j=(j+1,j)\), and \(b_j=(j,j+1)\) in the square lattice.

### Exact transfer matrix

For one arm between junction states \(s=(s_1,s_2)\) and \(t=(t_1,t_2)\), summing its two internal spins gives

\[
\begin{aligned}
F(s,t)
&=\sum_{u,v=\pm1}e^{Ju(s_1+t_1)+Jv(s_2+t_2)+huv}\\
&=2\left[e^h\cosh\big(J(s_1+t_1+s_2+t_2)\big)
+e^{-h}\cosh\big(J(s_1+t_1-s_2-t_2)\big)\right].
\end{aligned}
\tag{3}
\]

The arms are independent conditional on the junction states. Thus the junction transfer matrix is \(T(s,t)=e^{g(\alpha_s+\alpha_t)/2}F(s,t)^2\). Set

\[
u=\tanh h\in(0,1),\qquad z=\sinh^2(2J)>0,
\qquad A=1+(1+u)z,\quad B=1+(1-u)z.
\]

After dividing by the common factor \((4\cosh h)^2\), in state order \((++),(--),(+-),(-+)\) this is

\[
T=\begin{pmatrix}
e^gA^2&e^g&1+z&1+z\\
e^g&e^gA^2&1+z&1+z\\
1+z&1+z&e^{-g}B^2&e^{-g}\\
1+z&1+z&e^{-g}&e^{-g}B^2
\end{pmatrix}.
\tag{4}
\]

Its even-under-global-spin-flip block is

\[
E=\begin{pmatrix}
e^g(A^2+1)&2(1+z)\\
2(1+z)&e^{-g}(B^2+1)
\end{pmatrix},
\qquad
\det E=z^2[2+(1-u^2)z]^2>0.
\tag{5}
\]

Its two odd eigenvalues are \(e^g(A^2-1)\) and \(e^{-g}(B^2-1)\). Choose

\[
\boxed{
g=g_*:=\frac12\log\frac{B^2-1}{A^2-1}
=-h-\frac12\log\frac{2+(1+u)z}{2+(1-u)z}.
}
\tag{6}
\]

Both odd eigenvalues then equal

\[
\lambda_o=\sqrt{(A^2-1)(B^2-1)}>0.
\]

The logarithm in (6) is strictly between zero and \(\log[(1+u)/(1-u)]=2h\). Hence \(h<|g_*|<2h\). In particular, choosing

\[
\boxed{J=\beta_c,\qquad h=\beta_c/2}
\tag{7}
\]

keeps every intralayer coupling exactly critical and every rung magnitude strictly below \(\beta_c\). The diamond construction and the tuning (6) were independently checked by `halfspace_gain`; the decisive determinant identity below was checked algebraically in both directions.

### Observable identification and rate comparison

Let \(\Lambda>\lambda_\alpha>0\) be the eigenvalues of \(E\), with \(\Lambda\) the positive transfer Perron eigenvalue, and let \((p,q)\) be its normalized Perron vector, \(p,q>0\), \(p^2+q^2=1\). Set \(\rho=\lambda_o/\Lambda\), \(\rho_\alpha=\lambda_\alpha/\Lambda\).

Multiplication by the first-layer spin maps each normalized even basis vector to its corresponding odd basis vector. Multiplication by the second-layer spin has the same action in the \(\alpha=+1\) sector and the opposite sign in the \(\alpha=-1\) sector. Since the odd eigenvalues coincide, the exact junction correlations are

\[
L(n)=\rho^n,\qquad
M(n)=(p^2-q^2)\rho^n.
\tag{8}
\]

In the even block, multiplication by \(\alpha\) is \(\operatorname{diag}(1,-1)\). Its matrix element between \((p,q)\) and the orthogonal vector \((-q,p)\) is \(-2pq\), giving

\[
\operatorname{Cov}(\alpha_{v_0},\alpha_{v_n})
=4p^2q^2\rho_\alpha^n.
\tag{9}
\]

Thus every relevant observable has the stated nonzero spectral amplitude. The decisive identity is

\[
\begin{aligned}
\det E-\lambda_o^2
&=(A^2+1)(B^2+1)-4(1+z)^2-(A^2-1)(B^2-1)\\
&=2\left[A^2+B^2-2(1+z)^2\right]
=4u^2z^2>0.
\end{aligned}
\tag{10}
\]

Since \(\Lambda\lambda_\alpha=\det E\),

\[
\boxed{
R:=\frac{\rho_\alpha}{\rho^2}
=\frac{\det E}{\lambda_o^2}
=1+\frac{4u^2z^2}{(A^2-1)(B^2-1)}>1.
}
\tag{11}
\]

Consequently

\[
\frac{\operatorname{Cov}(\alpha_{v_0},\alpha_{v_n})}{L(n)^2}
=4p^2q^2R^n\longrightarrow\infty,
\]

\[
\frac{\operatorname{Cov}(\alpha_{v_0},\alpha_{v_n})}{L(n)^2+M(n)^2}
=\frac{4p^2q^2}{1+(p^2-q^2)^2}R^n\longrightarrow\infty.
\tag{12}
\]

If a fixed finite comparison constant held uniformly over all finite diamond segments, sending their free boundaries to infinity at each fixed separation would give the same bound in the unique positive transfer-matrix limit, contradicting (12). Endpoint half-weights are absorbed in positive boundary vectors and do not alter that limit.

## Scope

The four-cycle disproves coefficient-one domination at exactly critical intralayer coupling. The tuned diamond chain disproves every fixed prefactor in either comparison to the **same signed model's** \(L^2\) or \(L^2+M^2\), again with every intralayer bond exactly critical and all rung magnitudes bounded by \(\beta_c\).

These exponentially decaying diamond correlations do not disprove a bound using the homogeneous three-dimensional bulk propagator \(G_c^2\). Neither example has the actual full-half-space straight-twist field or its monotone longitudinal signed step. Those specialized comparisons remain undecided. Allocation FKG alone cannot supply the proposed arbitrary-field covariance control; a positive result for the actual defect must use additional geometry or structure.
