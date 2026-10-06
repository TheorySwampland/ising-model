# The exact DLR score has a positive local noise component: consequences for scalar normalization

Research continuation from published unit head `902ef0a`, 2026-10-06. The state is the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\). All other units remain read-only. This note studies the exact single-site conditional identity, rather than assuming a continuum Schwinger–Dyson equation.

The main new estimate is uniform coercivity of the lattice DLR score covariance. Its proof isolates a fifth-order conditional spin component that cannot cancel between different cubic stars. The estimate then shows exactly why a score amplified to retain the contact term cannot be replaced by the spin field or a fixed local representative. A scalar-drift identity retains a nonvanishing accumulated response. Fixed Gaussian smoothing removes the individual-score blowup locally, but yields a density-score identity valid for any limiting law; it does not determine that law or its scale normalization.

## 1. Exact conditional score and its finite-range covariance

Write \(\beta=\beta_c>0\), and define

\[
m_x=\tanh\!\left(\beta\sum_{y\sim x}\sigma_y\right),
\qquad D_x=\sigma_x-m_x,
\qquad v_x=1-m_x^2,
\qquad \kappa=\mathbb E v_0.
\tag{1.1}
\]

The finite-volume single-site conditional distribution, obtained directly from the Boltzmann weight, is

\[
\mathbb P(\sigma_x=s\mid\sigma_{\ne x})
=\frac{1+s m_x}{2}.
\tag{1.2}
\]

Apply it in free boxes containing the complete stars of all sites involved, and pass the bounded local expectations through the free-box limit. Thus, for every bounded local observable \(F\) omitting \(\sigma_x\),

\[
\mathbb E[D_xF]=0,
\qquad
\mathbb E[D_x\sigma_y]=\kappa\,\mathbf1_{\{x=y\}}.
\tag{1.3}
\]

No uniqueness statement about an infinite conditional specification is used. Since \(D_y\) omits \(\sigma_x\) unless \(x=y\) or \(x\sim y\),

\[
C_D(z):=\mathbb E[D_0D_z]=0\quad\text{if }|z|_1>1,
\qquad C_D(0)=\kappa.
\tag{1.4}
\]

For a neighboring site \(e\), conditioning on \(\sigma_0\) gives

\[
C_D(e)=-a,\qquad
a=\mathbb E\!\left[v_0\,
\frac{m_e(\sigma_0=+1)-m_e(\sigma_0=-1)}2\right]>0.
\tag{1.5}
\]

Cubic symmetry makes \(a\) independent of the chosen nearest neighbor. Also
\(\operatorname{sech}^2(6\beta)\le\kappa\le1\).
The unresolved point in a mere finite-range covariance observation would be whether \(\kappa-6a\) could vanish. The next section proves a strictly positive uniform bound.

## 2. A fifth-order conditional component gives coercivity

Let

\[
c_5(\beta)=\frac{\tanh(6\beta)-4\tanh(4\beta)+5\tanh(2\beta)}{32}.
\tag{2.1}
\]

This is the common degree-five Fourier–Walsh coefficient of the Boolean function
\(\tanh(\beta\sum_{i=1}^6s_i)\). Its symmetry and oddness leave only degrees one, three, and five. In particular the degree-six coefficient is exactly zero before any change of basis.

For verification of (2.1), average the product of five spins over which spin is omitted. Conditional on a configuration with \(k\) negative spins, that average is
\((-1)^k(6-2k)/6\). Summing over the \(\binom6k\) configurations and pairing opposite magnetizations gives (2.1). With \(z=\tanh(2\beta)\), the double- and triple-angle identities yield

\[
\boxed{c_5(\beta)=\frac{z^5}{2(1+z^2)(1+3z^2)}>0.}
\tag{2.2}
\]

Define

\[
c_\beta=\frac12c_5(\beta)^2\operatorname{sech}^{10}(6\beta)>0.
\]

**Score coercivity theorem.** For every finitely supported real weight family \(w\),

\[
\boxed{
c_\beta\sum_xw_x^2
\le\operatorname{Var}\!\left(\sum_xw_xD_x\right)
\le7\kappa\sum_xw_x^2.
}
\tag{2.3}
\]

The constant is uniform in the support, its diameter, and the signs of the weights.

**Proof of the lower bound.** First work in a finite free box containing the full stars of all weighted centers. Condition on the odd parity sublattice. The spins on the even sublattice are independent Bernoulli spins under this conditional measure: there are no edges between them, so their conditional Boltzmann weight factors. Their conditional means \(\mu_i\) and variances \(u_i\) satisfy

\[
u_i=1-\mu_i^2\ge\operatorname{sech}^2(6\beta).
\]

Let \(\xi_i=(\sigma_i-\mu_i)/\sqrt{u_i}\). Products \(\xi_A=\prod_{i\in A}\xi_i\) form an orthonormal basis for functions of these conditionally independent spins.

For each weighted odd center \(o\), choose one set \(A_o\) of five of its six even neighbors, using the same omitted direction at every center. Distinct cubic stars with centers of the same parity share at most two vertices: a common neighbor forces the centers to be at \(\ell^1\)-distance two, with one shared vertex in a straight direction and two in a diagonal direction. Thus \(A_o\) lies in no other star and the chosen sets are all distinct.

As a function of the even spins, \(\sum_xw_xD_x\) contains linear terms from even centers and the nonlinear terms \(-w_o\tanh(\beta\sum_{i\sim o}\sigma_i)\) from odd centers, together with terms fixed by the conditioning. Its coefficient on \(\xi_{A_o}\) is exactly

\[
-w_o c_5(\beta)\prod_{i\in A_o}\sqrt{u_i}.
\tag{2.4}
\]

To justify that no term has been missed: the raw polynomial has degree at most five, because it is odd on six spins. Substitution \(\sigma_i=\mu_i+\sqrt{u_i}\xi_i\) cannot raise the degree. A degree-five conditional basis term can therefore come only from its identical raw degree-five monomial. There is no degree-six term that could descend to it under biased re-expansion. No other star contains its five indices, and the linear terms do not contribute.

Conditional variance is the sum of squares of all nonconstant orthonormal coefficients. Keeping just the coefficients (2.4) gives

\[
\operatorname{Var}\!\left(\sum_xw_xD_x\right)
\ge c_5(\beta)^2\operatorname{sech}^{10}(6\beta)
\sum_{o\text{ odd}}w_o^2.
\]

Condition on the even sublattice instead to get the same bound for the sum over even centers. The larger of the two parity sums is at least one-half of the full sum. This proves the lower bound, uniformly in the surrounding free box. Passage of the bounded local variance to the free infinite state proves the infinite-volume claim.

For the upper bound, (1.4) and Cauchy–Schwarz give \(|C_D(z)|\le\kappa\) on the seven possible displacements. For each such displacement, \(\sum_x|w_xw_{x+z}|\le\sum_xw_x^2\). This proves the upper half of (2.3). \(\square\)

There is also a support-uniform exponential envelope with no dependence on the inverse temperature:

\[
\boxed{
\mathbb E\exp\!\left(t\sum_xw_xD_x\right)
\le\exp\!\left(t^2\sum_xw_x^2\right)
\quad(t\in\mathbb R).
}
\tag{2.5}
\]

Indeed, conditional on one parity, the scores centered on the opposite parity are independent centered variables, each having range of length two. For such a variable \(X\), its tilted variance is at most one. The logarithm of its moment generating function has second derivative at most one and value and first derivative zero at the origin. Integrating twice gives \(\mathbb E e^{sX}\le e^{s^2/2}\) for every real \(s\). Applying this conditionally yields the same bound for each parity sum, with \(s^2/2\) replaced by \(t^2\sum_{x\text{ in that parity}}w_x^2/2\). Cauchy–Schwarz applied to the product of the two parity exponentials, using their bounds at \(2t\), proves (2.5). The finite-box proof passes to the free infinite state as above.

In particular \(\operatorname{Var}(\sum_xw_xD_x)\le2\sum_xw_x^2\), and Chernoff's inequality followed by tail integration gives

\[
\left\|\sum_xw_xD_x\right\|_p
\le C_p\left(\sum_xw_x^2\right)^{1/2}
\quad(1\le p<\infty).
\tag{2.6}
\]

No coefficientwise moment comparison is inferred from the exponential bound. Both (2.3) and (2.5) extend to square-summable weights by finite-support approximation: the variance bound makes the sums Cauchy in \(L^2\), and Fatou's lemma passes (2.5) along an almost surely convergent subsequence.

## 3. The positive zero-frequency coefficient is explicit in the covariance

Put

\[
s_D=\kappa-6a.
\]

Equations (1.4)–(1.5) give the exact identity

\[
\boxed{
\operatorname{Var}\!\left(\sum_xw_xD_x\right)
=s_D\sum_xw_x^2
+a\sum_{\{x,y\}:x\sim y}(w_x-w_y)^2,
}
\tag{3.1}
\]

where each unordered edge is counted once and weights are extended by zero. Taking weights equal to one on growing cubes in (2.3), the boundary contribution in (3.1), divided by the volume, tends to zero. Therefore

\[
\boxed{s_D\ge c_\beta>0.}
\tag{3.2}
\]

For a fixed real Schwartz test \(f\), (3.1) and ordinary Riemann sums imply

\[
N^{-3}\operatorname{Var}\!\left(\sum_xf(x/N)D_x\right)
\longrightarrow s_D\int_{\mathbb R^3}f(u)^2\,du.
\tag{3.3}
\]

The edge-gradient contribution is \(O_f(N)\); the on-site sum is of order \(N^3\). Equation (3.3) is a covariance statement. A white-noise law or a joint-independence statement would require an additional moment argument and is not asserted by this covariance calculation alone.

## 4. Contact normalization produces a diverging score

Fix the usual nonnegative smooth compact reference probe \(\psi\), and write

\[
w_x=\psi(x/N),\quad A_N=\sum_xw_x^2,\quad
V_N=\operatorname{Var}\sum_xw_x\sigma_x,\quad b_N=V_N^{-1/2},
\]
\[
Y_N=b_N\sum_xw_x\sigma_x,\qquad
T_N=\frac{\sum_xw_xD_x}{\kappa b_N A_N}.
\tag{4.1}
\]

Here \(\operatorname{Var}Y_N=1\). The exact contact identity (1.3) gives

\[
\mathbb E[T_NY_N]=1.
\tag{4.2}
\]

On the other hand, (3.1) gives

\[
\boxed{
\operatorname{Var}T_N
=\frac{V_N}{\kappa^2A_N}
\left[s_D+a\frac{\sum_{\{x,y\}:x\sim y}(w_x-w_y)^2}{A_N}\right].
}
\tag{4.3}
\]

The gradient ratio is \(O_\psi(N^{-2})\). Standard positive-probe block comparison gives \(A_N\asymp N^3\) and \(V_N/A_N\asymp\chi_N\), where \(\chi_N\) is the critical local susceptibility. In particular

\[
\operatorname{Var}T_N\asymp\chi_N\longrightarrow\infty,
\qquad
\|T_N-Y_N\|_2^2=\operatorname{Var}T_N-1\longrightarrow\infty.
\tag{4.4}
\]

The susceptibility comparison follows, for example, from \(V_N\ge cN^3\chi_{\lfloor N/4\rfloor}\), the analogous compact-support upper bound, and the audited sliding infrared comparison between fixed-ratio radii. These are the same native bounds used in `growing-block-normalization.md`.

Every fixed local odd representative \(F\) has a uniformly bounded spin-normalized \(L^2\) norm on \(\psi\), by the proved convex-moment bound. Consequently its distance from \(T_N\) also diverges in \(L^2\). The contact amplification takes the score outside the bounded family to which the fixed-local projection theorem applies.

There is a sharper failure of an unbounded-insertion inference, using one fixed local representative. Let

\[
Y_N^m=b_N\sum_xw_xm_x.
\]

For every \(x\ne0\), (1.3) gives \(\langle m_0\sigma_x\rangle=G(x)\), so \(L(m_0)=1\). Also (2.6) gives \(\|Y_N^m-Y_N\|_p\le C_{p,\psi}\chi_N^{-1/2}\) for every finite \(p\ge1\); the \(L^2\) order is bounded above and below by constant multiples of \(\chi_N^{-1/2}\). This decay is integrable with respect to \(d\log N\), using the native susceptibility lower bound recalled below. Nevertheless

\[
\boxed{
\mathbb E[T_N(Y_N^m-Y_N)]
=-\frac{\operatorname{Var}(\sum_xw_xD_x)}{\kappa A_N}
\longrightarrow-\frac{s_D}{\kappa}\ne0.
}
\tag{4.5}
\]

Thus the already proved fixed-local replacement does not survive insertion of the amplified DLR score. This is an exact-model failure with a fixed microscopic observable, not a growing-support comparison example.

## 5. A quantitative conditional integration-by-parts identity

For \(Y_N^{(x)}=Y_N-b_Nw_x\sigma_x\), conditioning on \(\sigma_x\) gives, exactly,

\[
\mathbb E[D_x\varphi(Y_N)]
=\mathbb E\!\left[
v_x\frac{\varphi(Y_N^{(x)}+b_Nw_x)-
\varphi(Y_N^{(x)}-b_Nw_x)}2\right].
\tag{5.1}
\]

For a \(C^3\) function with bounded first three derivatives, Taylor expansion about \(Y_N^{(x)}\), followed by comparison of \(\varphi'(Y_N^{(x)})\) with \(\varphi'(Y_N)\), yields

\[
\mathbb E[T_N\varphi(Y_N)]
=\mathbb E[\overline v_N\varphi'(Y_N)]
+O_\psi\!\left(b_N\|\varphi''\|_\infty+
b_N^2\|\varphi'''\|_\infty\right),
\]
\[
\overline v_N=\frac{\sum_xw_x^2v_x}{\kappa A_N}.
\tag{5.2}
\]

The Taylor remainder before normalization is bounded by
\(b_N^3\|\varphi'''\|_\infty\sum_x|w_x|^4/6\); the first-derivative replacement contributes at most \(b_N^2\|\varphi''\|_\infty\sum_x|w_x|^3\). Dividing by \(\kappa b_NA_N\) gives (5.2).

The variable \(v_x\) is a fixed local even observable. The even-window covariance estimate in `even-and-all-local-projection.md` gives

\[
\mathbb E\overline v_N=1,
\qquad \operatorname{Var}\overline v_N\le C_\psi N^{-2}.
\tag{5.3}
\]

Indeed its unnormalized weighted variance is \(O(N^4)\), while \(A_N^2\asymp N^6\). Thus

\[
\boxed{
|\mathbb E[T_N\varphi(Y_N)]-\mathbb E\varphi'(Y_N)|
\le C_\psi\left(
N^{-1}\|\varphi'\|_\infty+
b_N\|\varphi''\|_\infty+
b_N^2\|\varphi'''\|_\infty\right).
}
\tag{5.4}
\]

This identity resembles a Stein integration-by-parts relation, but its left side contains \(T_N\), not \(Y_N\). Equations (4.4)–(4.5) prove why substituting the latter from a fixed-local approximation is unjustified. The estimate does not assert that every possible weak or conditional approximation fails.

## 6. Exact contact response in the scalar scale equation

Write \(t=\log N\), \((A\psi)(u)=-u\cdot\nabla\psi(u)\), and

\[
Z_t=b_N\sum_x(A\psi)(x/N)\sigma_x,
\qquad
k(t)=\tfrac12\partial_t\log V_N,
\qquad j(t)=\tfrac12\partial_t\log A_N.
\]

Exact differentiation of the finite source on compact \(t\)-intervals gives
\(\dot Y_t=Z_t-k(t)Y_t\). The contact identity gives

\[
\mathbb E[T_tZ_t]
=\frac{\sum_x\psi(x/N)(A\psi)(x/N)}{A_N}=j(t).
\]

Therefore

\[
\boxed{\mathbb E[T_t\dot Y_t]=j(t)-k(t).}
\tag{6.1}
\]

Since \(\mathbb E[Y_t\dot Y_t]=0\), this is also
\(\mathbb E[(T_t-Y_t)\dot Y_t]=j-k\). Riemann-sum comparison and integration by parts give

\[
j(t)=\frac32+O_\psi(e^{-t}).
\tag{6.2}
\]

For every fixed \(\lambda>1\), the exact scalar ratio is consequently

\[
\boxed{
\log\frac{b_{\lambda N}}{b_N}
=-\frac12\log\frac{A_{\lambda N}}{A_N}
 +\int_{\log N}^{\log N+\log\lambda}
\mathbb E[T_t\dot Y_t]\,dt.
}
\tag{6.3}
\]

The first term is \(-\tfrac32\log\lambda+O_\psi(N^{-1})\). The contact response is the part carrying the critical susceptibility growth. In fact,

\[
\boxed{
\int_{t_0}^{T}\mathbb E[T_t\dot Y_t]\,dt
=-\frac12\log
\frac{V_{e^T}/A_{e^T}}{V_{e^{t_0}}/A_{e^{t_0}}}
\longrightarrow-\infty.
}
\tag{6.4}
\]

The reviewed strict axial growth implies \(\chi_N/(N\log N)\to\infty\). Thus (6.4) has the sharper quantitative consequence

\[
-\int_{t_0}^{T}\mathbb E[T_t\dot Y_t]\,dt
-\frac{T}{2}-\frac{\log T}{2}\longrightarrow+\infty.
\tag{6.5}
\]

Indeed the left side differs by a fixed constant from
\(\tfrac12\log[(V_{e^T}/A_{e^T})/(e^T T)]\), which tends to \(+\infty\). In particular, treating this contact response as an absolutely integrable error, or replacing it by \(\mathbb E[Y_t\dot Y_t]=0\), contradicts the native susceptibility growth.

Equation (6.3) is an identity, not a new convergence criterion by itself. Coercivity and (4.5) supply the substantive obstruction to discarding its remaining term. A pure-power amplitude would require a new estimate of its nonzero limiting mean and accumulated centered drift; neither is proved here.

## 7. Coarse conditioning admits a global approximation

The divergence in (4.4) concerns the full random variable \(T_N\). It does not exclude a bounded conditional projection after information is discarded. The complete [Gaussian-smoothing proof](dlr-score-smoothed-projection.md) establishes a stronger result than fixed-smoothing local division.

Let \(Z\) be an independent standard Gaussian, \(U_{N,\varepsilon}=Y_N+\varepsilon Z\), and define

\[
p_{N,\varepsilon}(u)=\mathbb E\gamma_\varepsilon(u-Y_N),\qquad
S_{N,\varepsilon}(u)=-\frac{p'_{N,\varepsilon}(u)}{p_{N,\varepsilon}(u)}.
\]

The exact DLR finite difference, the even-coefficient bound (5.3), and a weighted Gaussian derivative calculation prove

\[
\boxed{
\left\|\mathbb E[T_N\mid U_{N,\varepsilon}]
-S_{N,\varepsilon}(U_{N,\varepsilon})\right\|_2
\le C_\psi\left[
\frac1{N\varepsilon}
+b_N\varepsilon^{-2}e^{C_\psi b_N^2/\varepsilon^2}
(1+b_N^2/\varepsilon^2)\right].
}
\tag{7.1}
\]

This is a global norm with respect to the actual smoothed law. In the proof, weighted Cauchy--Schwarz uses the full mixture density instead of its pointwise minimum. The exact shifted-kernel identity is

\[
\int\frac{\gamma_\varepsilon''(v+s)^2}{\gamma_\varepsilon(v)}\,dv
=\varepsilon^{-4}e^{s^2/\varepsilon^2}
[2+4(s/\varepsilon)^2+(s/\varepsilon)^4].
\]

Consequently (7.1) tends to zero for fixed \(\varepsilon>0\), and also for every \(\varepsilon_N\downarrow0\) satisfying \(N\varepsilon_N\to\infty\). Indeed \(b_NN^2\to0\), so both leading errors vanish in that regime. The same proof supplies a distinct compact-uniform comparison when \(\varepsilon_N\sqrt{\log N}\to\infty\), using an explicit Chebyshev-based density lower bound. All denominator and limit-order estimates are retained in the linked proof and its independent review.

The density score has the identity

\[
S_{N,\varepsilon}(U_{N,\varepsilon})
=\varepsilon^{-1}\mathbb E[Z\mid U_{N,\varepsilon}],\qquad
\|S_{N,\varepsilon}(U_{N,\varepsilon})\|_2\le\varepsilon^{-1}.
\tag{7.2}
\]

Thus fixed smoothing does produce a globally bounded conditional projection of the divergent score. Along any scalar-law subsequence, its density and derivatives converge locally uniformly to those of the correspondingly smoothed limiting law. This holds for every possible limiting law, not only a Gaussian one.

With shrinking smoothing, (7.1) compares two quantities belonging to the same moving law. It does not establish convergence of their common density score, an unsmoothed density or Fisher-information limit, or equality of different spin tangents. The missing normalization estimate remains the centered contact-dilation response in (6.3); it is no longer appropriate to describe the proved smoothed projection as blocked solely by an uncontrolled density denominator.

## 8. Relation to the original target

This batch establishes a positive, finite-range microscopic score covariance, a uniform lower variance bound, a quantitative conditional integration-by-parts formula, and an exact non-negligible contact term in the scalar scale equation. It also exhibits a fixed local representative for which amplified-score insertion fails to preserve the proved local projection.

The original normalization problem is not solved. The missing information is now visible in the nonzero contact-dilation response in (6.3), or in an independently controlled conditional/coarse response that determines it. Local DLR identities, their vanishing unamplified residuals, and self-averaging of the conditional variance coefficient do not eliminate that response.
