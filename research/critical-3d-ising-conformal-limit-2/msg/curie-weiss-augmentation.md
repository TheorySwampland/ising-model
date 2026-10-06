# Curie–Weiss augmentation stays below factor two in every fixed critical window

Date: 2026-10-06. Author: Lacia, source-frontier lane. Status: proved finite avoidance bound and asymptotic factor-two exclusion; [independent full-proof review](curie-weiss-review.md) passed. No original conformal-limit obligation is completed.

The homogeneous Curie–Weiss family does not refute `A_aug <= 2 delta` anywhere in a fixed quartic critical window, once the volume is sufficiently large. This holds for the actual full sourced-plus-sourceless current component, with the original same positive source average and repeated endpoint labels. The statement is stronger than a finite scan and requires no limiting law for the current-cluster size. It does not prove the factor-two conjecture for arbitrary finite graphs, for every finite Curie–Weiss volume, or uniformly over a critical-window parameter that changes with volume.

## Model and statement

For a fixed real parameter \(\lambda\), let \(H_n\) be the complete graph on \(n\) vertices with zero field and dimensionless edge coupling

\[
K_n=\frac{1+\lambda/\sqrt n}{n}>0
\]

for all sufficiently large \(n\). Every induced graph inherits this same \(K_n\); its coupling is never changed to a function of its remaining vertex count. Put

\[
M_n=\sum_{i=1}^n\sigma_i,\qquad
V_n=\mathbb E M_n^2,\qquad
\chi_n=\frac{V_n}{n},\qquad
\delta_n=\frac{3V_n^2-\mathbb E M_n^4}{2V_n^2}.
\tag{1}
\]

Choose ordered endpoints \((a,b)\) with probability \(G_{ab}/V_n\), including \(a=b\). Given the endpoints, sample an independent current with boundary \(\{a\}\mathbin\triangle\{b\}\) and a sourceless current. Let \(C\) be the full component of the marked vertex \(a\) in their union. Two independent samples with this law define

\[
A_n=\mathbb P(C\cap C'\ne\varnothing).
\tag{2}
\]

Thus \(A_n\) is the augmented collision probability, not an odd-subgraph collision or a fixed-four-source event. The inherited [collective-loop note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/collective-loop-compensation.md), equations (1), (5), and (20), establishes this normalization and the exact first-visit identity. In the homogeneous model that identity gives

\[
\mathbb E|C|=\chi_n.
\tag{3}
\]

Define the quartic probability measure and its second moment by

\[
\nu_\lambda(dy)=
\frac{\exp(-y^4/12+\lambda y^2/2)}
{\int_{\mathbb R}\exp(-z^4/12+\lambda z^2/2)\,dz}\,dy,
\qquad v(\lambda)=\mathbb E_{\nu_\lambda}Y^2.
\tag{4}
\]

**Theorem.** For every fixed \(\lambda\in\mathbb R\),

\[
\boxed{
\limsup_{n\to\infty}A_n
\le 1-e^{-v(\lambda)^2}
<2\delta(\lambda),\qquad
\delta_n\longrightarrow\delta(\lambda)
=\frac{3-\mathbb E_{\nu_\lambda}Y^4/v(\lambda)^2}{2}.}
\tag{5}
\]

Consequently \(A_n<2\delta_n\) for all sufficiently large \(n\), with the threshold allowed to depend on \(\lambda\). The proof separates into an exact finite exchangeability bound, the classical quartic spin limit, and a strict quartic moment inequality proved below.

## Exact avoidance bound from the mean size

Let \(C,C'\) be any two independent identically distributed exchangeable random subsets of an \(n\)-element set. Write \(S=|C|\), \(T=|C'|\), and \(m=\mathbb ES=\mathbb ET\). Conditional on their sizes, the sets are independent uniform subsets. Therefore

\[
\mathbb P(C\cap C'=\varnothing\mid S=k,T=l)
=q_n(k,l):=\frac{\binom{n-k}{l}}{\binom nl}.
\tag{6}
\]

Here \(0\le k,l\le n\), and a binomial coefficient is zero when its lower argument is negative or exceeds its nonnegative upper argument. In particular \(q_n(k,l)=0\) when \(k+l>n\). The function is symmetric in \(k,l\), and its second forward difference in the first argument is

\[
q_n(k+2,l)-2q_n(k+1,l)+q_n(k,l)
=\frac{\binom{n-k-2}{l-2}}{\binom nl}\ge0,
\quad 0\le k\le n-2.
\tag{7}
\]

This includes \(l=0,1\), for which the second difference vanishes, and includes the cutoff \(k+l=n\). Symmetry gives discrete convexity in the second argument as well.

Let \(B_n(x,y)\) be the bilinear interpolation of the integer values \(q_n(k,l)\) on \([0,n]^2\). It is convex in either variable with the other fixed: between adjacent integer values of the other variable it is a nonnegative combination of two convex piecewise-linear functions. Applying Jensen first in \(S\), then in the independent \(T\), proves the exact finite inequality

\[
\boxed{\mathbb P(C\cap C'\ne\varnothing)\le1-B_n(m,m).}
\tag{8}
\]

At an integer argument the interpolation is just its grid value, including the endpoint \(n\); no value beyond the grid is used. Independence is essential to using the same unconditional mean after conditioning on the other size.

If \(m_n/\sqrt n\to v>0\), the four neighboring grid points in \(B_n(m_n,m_n)\) have \(k/\sqrt n,l/\sqrt n\to v\). For these points,

\[
\log q_n(k,l)
=\sum_{j=0}^{l-1}\log\left(1-\frac{k}{n-j}\right)
=-\frac{kl}{n}
+O\left(\frac{kl(k+l)}{n^2}\right)
\longrightarrow-v^2.
\tag{9}
\]

Thus \(B_n(m_n,m_n)\to e^{-v^2}\). Applying this to the actual current clusters, whose distribution is exchangeable and whose mean is (3), yields

\[
\frac{\chi_n}{\sqrt n}\longrightarrow v
\quad\Longrightarrow\quad
\limsup_n A_n\le1-e^{-v^2}.
\tag{10}
\]

No second-moment bound, size-distribution convergence, or replacement of the current cluster by another ensemble appears in this argument.

## Quartic spin limit with unchanged coupling

For completeness, the spin input can be obtained directly by a Gaussian integral. On an induced \(m\)-vertex subgraph, retaining \(K_n\), its spin partition function divided by \(2^m\) is exactly

\[
Z_{0,n}(m)=\frac{e^{-K_nm/2}}{\sqrt{2\pi K_n}}
\int_{\mathbb R}\exp\left(-\frac{x^2}{2K_n}\right)\cosh(x)^m\,dx.
\tag{11}
\]

At \(m=n\), substitute \(x=n^{-1/4}y\). The exponent converges, uniformly for bounded \(y\), to

\[
-\frac{y^4}{12}+\frac{\lambda y^2}{2},
\tag{12}
\]

because \(n-1/K_n=\lambda\sqrt n+O(1)\). This convergence has an integrable majorant with every polynomial weight. Indeed, there is \(c>0\) such that

\[
\frac{x^2}{2}-\log\cosh x\ge
\begin{cases}
cx^4,& |x|\le1,\\
cx^2,& |x|\ge1.
\end{cases}
\tag{13}
\]

For fixed \(\lambda\), the correction \((n-1/K_n)x^2/2\) is at most \(C\sqrt n\,x^2\). On \(|x|\le1\), the scaled exponent is at most \(Cy^2-cy^4\). On \(|x|\ge1\), it is at most \(-cnx^2/2\le-cy^2/2\) for sufficiently large \(n\), after absorbing that correction. The sum of the two resulting exponentials supplies the required majorant.

Introduce the auxiliary Gaussian variable with conditional distribution

\[
X\mid\sigma\sim N(K_nM_n,K_n).
\]

Its marginal density is the normalized integrand in (11) at \(m=n\). Consequently \(n^{1/4}X\) converges to \(\nu_\lambda\) with every absolute moment. Moreover,

\[
\frac{n^{1/4}X}{nK_n}-\frac{M_n}{n^{3/4}}
=\frac{n^{1/4}\sqrt{K_n}}{nK_n}\,Z
\longrightarrow0
\tag{14}
\]

in every absolute moment, where \(Z\) is standard Gaussian, and \(nK_n\to1\). This proves

\[
\frac{M_n}{n^{3/4}}\Longrightarrow\nu_\lambda
\quad\text{with every moment},\qquad
\frac{\chi_n}{\sqrt n}\longrightarrow v(\lambda),
\quad\delta_n\longrightarrow\delta(\lambda).
\tag{15}
\]

The quartic spin law is classical; its derivation here makes the parameter and normalization explicit. The new use is the augmentation bound (10) and the comparison that follows.

## Strict quartic comparison

Write \(v=v(\lambda)>0\). Integration by parts and differentiation under the quartic density give

\[
\mathbb E_\lambda Y^4=3+3\lambda v,
\qquad
v'(\lambda)=\frac12\operatorname{Var}_\lambda(Y^2)
=\frac{3+3\lambda v-v^2}{2}>0.
\tag{16}
\]

The desired strict inequality in (5) is therefore equivalent to

\[
\lambda<L(v),\qquad
L(v):=-\frac1v+\frac23v+\frac13v e^{-v^2}.
\tag{17}
\]

The function \(v(\lambda)\) is strictly increasing onto \((0,\infty)\). The limit at \(-\infty\) follows from the expansion below. To see unboundedness at \(+\infty\), if \(v\) were bounded above then its positive lower bound for \(\lambda\ge0\) and (16) would imply \(v'(\lambda)\ge c_1\lambda-c_2\), a contradiction. Let \(\Lambda:(0,\infty)\to\mathbb R\) denote its inverse.

First, \(L(v)-\Lambda(v)>0\) for all sufficiently small \(v>0\). To verify the sign with a controlled remainder, put \(a=-\lambda\to\infty\), \(z=\sqrt a\,y\), and \(\epsilon=a^{-2}\). Relative to a standard Gaussian \(Z\), the denominator and the second-moment numerator of the rescaled density are

\[
\begin{aligned}
\mathbb E e^{-\epsilon Z^4/12}
&=1-\frac\epsilon4+\frac{35}{96}\epsilon^2+O(\epsilon^3),\\
\mathbb E Z^2e^{-\epsilon Z^4/12}
&=1-\frac54\epsilon+\frac{105}{32}\epsilon^2+O(\epsilon^3).
\end{aligned}
\tag{18}
\]

The remainder follows from \(|e^{-u}-1+u-u^2/2|\le u^3/6\) for \(u\ge0\) and finite Gaussian moments. Division and series inversion give

\[
v=a^{-1}-a^{-3}+\frac83a^{-5}+O(a^{-7}),
\qquad
\Lambda(v)=-\frac1v+v-\frac23v^3+O(v^5).
\tag{19}
\]

Meanwhile

\[
L(v)=-\frac1v+v-\frac13v^3+O(v^5),
\]

so the gap is \(v^3/3+O(v^5)>0\) near zero.

Second, this positive gap cannot have a first zero. At any contact point \(\Lambda(v)=L(v)\), equation (16) implies

\[
\Lambda'(v)=\frac{2}{v^2(1+e^{-v^2})}.
\]

Putting \(x=v^2>0\), the derivative of the gap at such a point is

\[
L'(v)-\Lambda'(v)
=\frac{2-(2x-1)e^{-x}}3-\frac{\tanh(x/2)}x>0.
\tag{20}
\]

Indeed, \(\sup_{x>0}(2x-1)e^{-x}=2e^{-3/2}<1/2\), while \(\tanh(x/2)/x<1/2\). The first term in (20) is therefore greater than \(1/2\), and the second is less than \(1/2\). But a differentiable function positive immediately before its first zero must have derivative at most zero there. This contradiction proves

\[
\boxed{\Lambda(v)<L(v)\quad\text{for every }v>0.}
\tag{21}
\]

Equations (16)–(17) now yield \(1-e^{-v(\lambda)^2}<2\delta(\lambda)\). Combining this strict gap with (10) and (15) proves the theorem and its eventual finite-volume consequence.

## Consequence and remaining scope

The predecessor's central-window theorem gives a strictly positive asymptotic compensation \(\liminf(A_n-\delta_n)>0\) at \(\lambda=0\). The present upper bound is compatible with that obstruction and shows why it does not grow to factor two in any fixed quartic window. In particular, at the center

\[
v(0)=\sqrt{12}\,\frac{\Gamma(3/4)}{\Gamma(1/4)},\qquad
\mathbb E_0Y^4=3,
\]

and the explicit strict comparison is

\[
\limsup A_n\le1-e^{-v(0)^2}
<3-\frac{3}{v(0)^2}
=2\lim\delta_n.
\]

The strict gap in (5) depends on \(\lambda\); this note establishes no uniform estimate when \(|\lambda|\to\infty\) with \(n\). It also does not cover nonuniform sources or nonhomogeneous couplings, and it supplies no comparison theorem for the target nearest-neighbor critical \(\mathbb Z^3\) model. Its discriminating conclusion is that fixed-window homogeneous Curie–Weiss augmentation cannot supply an eventual factor-two counterexample.

Exploratory exact rational checks of the inherited size recurrence motivated this investigation but are not used in the proof. No decimal sign test is promoted to a certificate, no inherited artifact was modified, and no external exponent is assumed. The only random-current input is the inherited exact first-visit identity; exchangeability, the finite Jensen bound, and the quartic barrier are proved explicitly here.
