# Moderate deviation of the vector contact field

Research date: 2026-10-08. The actual two-component contact field satisfies a full moderate-deviation principle in the same product Hermite Hilbert space as its joint white-noise limit. The speed can grow almost as fast as the inverse mesh, subject to a logarithmic loss. The proof controls infinitely many Hermite modes exponentially; finite-dimensional Gaussian source asymptotics alone would not provide this conclusion.

The source is always the fixed elementary vector in the canonical straight-defect state. In particular its normalization is not retuned under the stronger source. This result concerns rare fluctuations of its contact field, not a noncontact displacement field or the original three-dimensional spin field.

## Statement

Use the constants and actual observables of [the joint contact theorem](vector-joint-contact.md). In particular

\[
\mathsf Z_a=\sqrt a\sum_{k\in\mathbb Z}V(k)\delta_{ak},
\qquad \chi=\sum_{n\in\mathbb Z}C(|n|)>0,
\qquad E=\mathcal H_{-3}\times\mathcal H_{-3}.
\tag{1}
\]

Let the deterministic speed satisfy

\[
v_a\longrightarrow\infty,
\qquad \epsilon_a=\sqrt{a v_a},
\qquad \epsilon_a\log(e/a)\longrightarrow0,
\qquad \mathsf M_a=\mathsf Z_a/\sqrt{v_a}.
\tag{2}
\]

Then the laws of \(\mathsf M_a\) satisfy a full large-deviation principle on \(E\), with speed \(v_a\) and good rate function

\[
\boxed{
I(u)=
\begin{cases}
\dfrac{1}{2\chi}\displaystyle\int_{\mathbb R}
\bigl(u_x(z)^2+u_y(z)^2\bigr)\,dz,
&u\in L^2(\mathbb R;\mathbb R^2),\\[4pt]
+\infty,&\text{otherwise}.
\end{cases}}
\tag{3}
\]

The \(L^2\) functions in (3) are identified with their regular distributions. Explicitly, for every open \(O\subset E\) and closed \(F\subset E\),

\[
-\inf_O I
\le\liminf_{a\downarrow0}\frac1{v_a}\log\mu_\eta(\mathsf M_a\in O),
\qquad
\limsup_{a\downarrow0}\frac1{v_a}\log\mu_\eta(\mathsf M_a\in F)
\le-\inf_F I.
\tag{4}
\]

For example every \(v_a=a^{-\theta}\), \(0<\theta<1\), is allowed. The conclusion holds along the full mesh family; it uses no assumption about the low-energy asymptotics of the noncontact spectral measure.

The continuous inclusion \(E\to\mathcal S'(\mathbb R)^2\), with the strong dual topology, also transfers (4) to that space with the same rate, infinite outside the displayed \(L^2\) subspace. Compact rate sublevels remain compact under this inclusion.

## Logarithmic source limit

For a fixed real vector Schwartz function \(f\), put

\[
\Lambda_a(f)=\frac1{v_a}
\log\mu_\eta\exp\bigl[v_a\mathsf M_a(f)\bigr]
=\frac1{v_a}\log\mu_\eta
\exp\left[\epsilon_a\sum_k f(ak)\cdot V(k)\right].
\tag{5}
\]

The four-bond coefficient array is \(b\epsilon_a(f_x,f_x,f_y,-f_y)\), where \(b=\sinh(2\beta_c)/(2q_0)\) is fixed. Its squared norm is \(O_f(v_a)\), its sup norm is \(O_f(\epsilon_a)\), and its weighted potential is \(O_f(\epsilon_a\log(e/a))\). The [bundle logarithmic estimate](finite-bundle-response.md#statement) therefore applies eventually to every fixed real multiple of this array. The contact covariance sampling bound gives

\[
\boxed{
\Lambda_a(f)=\frac\chi2\|f\|_2^2+O_f(a+\epsilon_a)
\longrightarrow\frac\chi2\|f\|_2^2.
}
\tag{6}
\]

The same limit holds for every real linear combination of finitely many vector Schwartz tests. Although the source's square mass grows like \(v_a\), its weighted potential vanishes. This is the actual finite-bundle estimate applied in that regime, rather than substitution of a growing argument into a previously proved fixed-argument central limit theorem.

## A tail bound for all modes

For any centered real bundle score \(X_d\), write \(H_d=\|P(d)\|_{\rm HS}\) and \(r_d=\|P(d)\|_{\rm op}\), with the endpoint-copy matrix from the bundle theorem. Its exponential estimate and a scalar Chernoff optimization give

\[
\mu_\eta\bigl(|X_d|>H_d\sqrt t+r_dt\bigr)\le2e^{-t},
\qquad t>0.
\tag{7}
\]

For \(H_d>0\), substitute \(\lambda=2\sqrt t/(H_d+2r_d\sqrt t)\) into the positive and negative exponential estimates. The zero array is immediate. The strict inequality covers that case as well. Equation (7) is valid for the actual infinite-support score by the canonical bundle theorem.

Let \(e_n\), \(n\ge0\), be the real normalized Hermite functions and write \(N=n+1\). There is a fixed constant \(C\), independent of \(a,n\), and of the component \(i=x,y\), such that the array representing \(\mathsf Z_a^i(e_n)\) obeys

\[
H_{a,n}\le C N^{1/2},
\qquad
r_{a,n}\le C\sqrt a\log(e/a)N,
\qquad 0<a\le\tfrac12.
\tag{8}
\]

Here is an explicit justification of the mode dependence. Sampling gives

\[
a\sum_k e_n(ak)^2
\le2\bigl(\|e_n\|_2^2+a^2\|e_n'\|_2^2\bigr)
\le3N,
\]

using \(\|e_n'\|_2^2=n+\tfrac12\). This and the Hilbert–Schmidt estimate prove the first bound. The elementary Hermite ladder identities give

\[
\|e_n\|_\infty\le C N^{1/2},\qquad
\|e_n\|_1\le C N^{1/2},\qquad
\|e_n'\|_1\le C N.
\tag{9}
\]

Indeed the one-dimensional Sobolev estimate bounds the sup norm by a constant times \((\|e_n\|_2\|e_n'\|_2)^{1/2}\), which is even smaller. Cauchy–Schwarz against \((1+x^2)^{-1}\) bounds each \(L^1\) norm by the corresponding \(L^2\) norms of the function and its product with \(x\). The identities

\[
xe_n=\sqrt{n/2}\,e_{n-1}+\sqrt{(n+1)/2}\,e_{n+1},
\qquad
e_n'=\sqrt{n/2}\,e_{n-1}-\sqrt{(n+1)/2}\,e_{n+1}
\]

bound these by \(CN^{1/2}\) for the function and \(CN\) for its derivative. Terms with negative indices are omitted.

To bound the potential, split at \(L=\lfloor1/a\rfloor\). Its near sum is at most \(1+2\log(L+1)\), and its far kernel is at most \(a\). The cellwise \(W^{1,1}\) sampling estimate for \(|e_n|\), followed by (9), gives

\[
\mathfrak a(d_{a,n})
\le C\sqrt a\left[
\|e_n\|_\infty\log(e/a)+\|e_n\|_1+a\|e_n'\|_1\right]
\le C\sqrt a\log(e/a)N.
\tag{10}
\]

The Schur estimate \(r_d\le2B\mathfrak a(d)\) proves the second part of (8). No restriction uniform in \(n\) on a source interval is imposed: the tail optimization in (7) always uses that mode's own radius.

## Exponential tightness

For \(A\ge1\), set \(t_{a,n}=2A v_aN^{1/4}\). By (2), eventually \(\sqrt{a v_a}\log(e/a)\le1\). Equations (7)–(8) then show that a constant \(C_0\) independent of \(A,a,n\) satisfies

\[
\mu_\eta\left(
|\mathsf M_a^i(e_n)|>C_0(\sqrt A+A)N^{5/4}
\right)
\le2e^{-2A v_aN^{1/4}}.
\tag{11}
\]

The first term from (7), after division by \(\sqrt{v_a}\), grows only as \(N^{5/8}\); the second grows as \(N^{5/4}\). Thus the bound is simultaneous in all modes once their probabilities are summed. Since

\[
\sum_{N\ge1}N^{-4}N^{5/2}=\zeta(3/2)<\infty,
\]

failure of the bound \(\|\mathsf M_a\|_{\mathcal H_{-2}^2}\le R_A\), with \(R_A=C_0(\sqrt A+A)\sqrt{2\zeta(3/2)}\), requires failure of (11) for at least one component and mode. For \(A v_a\ge1\),

\[
\mu_\eta\left(\|\mathsf M_a\|_{\mathcal H_{-2}^2}>R_A\right)
\le4\sum_{N\ge1}e^{-2A v_aN^{1/4}}
\le C_1e^{-A v_a},
\quad
C_1=4\sum_{N\ge1}e^{-N^{1/4}}<\infty.
\tag{12}
\]

The \(\mathcal H_{-2}^2\) ball has compact closure \(K_A\) in \(E\), by the already established compact Hermite embedding. Equation (12) proves exponential tightness at speed \(v_a\). It also identifies exactly where the uniform mode estimate is needed.

## Finite coordinate principle

Let \(\Pi_Nu=(u_x(e_0),u_y(e_0),\ldots,u_x(e_N),u_y(e_N))\). Equation (6) gives the limiting logarithmic Laplace transform \(\chi|\theta|^2/2\) for every \(\theta\in\mathbb R^{2(N+1)}\). The resulting finite-dimensional rate is

\[
I_N(z)=\frac{|z|^2}{2\chi}.
\tag{13}
\]

A short direct argument records the probabilistic interface. Exponential Markov inequalities and finite covers give the upper bound on compact sets. Coordinate exponential tails extend it to closed sets. For the lower bound at \(z\), tilt by \(\theta=z/\chi\). The tilted logarithmic Laplace limit of the centered coordinates is \(\chi|h|^2/2\). Markov's inequality at sufficiently small positive and negative multiples of each coordinate shows that the tilted vector lies in any fixed ball around \(z\) with probability tending to one, in fact with an exponential error. Undoing the tilt on a radius-\(\delta\) ball gives lower exponent at least \(-I_N(z)-|\theta|\delta\). Letting \(\delta\downarrow0\) proves the finite-coordinate lower bound. This establishes (13) without requiring a theorem about an unconstructed infinite-slice process.

## Hilbert-space passage

For \(u\in E\),

\[
\sup_N I_N(\Pi_Nu)
=\frac1{2\chi}\sum_{n\ge0}
\bigl(|u_x(e_n)|^2+|u_y(e_n)|^2\bigr)=I(u),
\tag{14}
\]

by completeness of the Hermite basis. The rate is lower semicontinuous. Its sublevels are closed bounded \(L^2\) balls, compact when viewed in \(E\): their finite heads are bounded and the squared \(E\)-norms of their tails are uniformly \(O((N+1)^{-6})\). Hence the rate is good.

For clarity, the finite-coordinate result and (12) give both full-space bounds directly. On a compact \(K\subset E\), for each \(u\in K\) and each number below \(I(u)\), some finite-coordinate exponential test has that lower cost in a neighborhood of \(u\). A finite cover gives the compact upper bound \(-\inf_K I\). Intersecting a closed set with \(K_A\), using (12) for its complement, and sending \(A\to\infty\) gives the closed upper bound.

For the lower bound, fix \(u\in O\) with \(I(u)<\infty\), and choose \(A>I(u)\). Compactness of \(K_A\setminus O\) and separation by the Hermite coordinates give \(N\) and a coordinate ball about \(\Pi_Nu\) whose inverse image intersects \(K_A\) only inside \(O\). The finite-coordinate lower exponent of this ball is at least \(-I_N(\Pi_Nu)\ge-I(u)\). Subtracting the exponentially smaller probability of \(K_A^c\) preserves this lower bound. Taking the infimum over such \(u\) proves (4). This also handles open sets containing no finite-rate point, whose lower bound is vacuous.

## Actual stronger source

Fix real \(f\in\mathcal S(\mathbb R;\mathbb R^2)\), and define the actual source Gibbs state

\[
\frac{d\mu_{a,f}^{\rm mod}}{d\mu_\eta}
=\exp\left[v_a\mathsf M_a(f)-v_a\Lambda_a(f)\right].
\tag{15}
\]

Its bond increments are \(b\epsilon_a(f_x,f_x,f_y,-f_y)\). At fixed mesh they are absolutely summable. The bounded-Hamiltonian DLR and inverse-tilt argument of the joint contact theorem therefore makes (15) the unique Gibbs state for these actual increments, including increments outward from critical magnitude.

Under (15), \(\mathsf M_a\) satisfies the full principle (4) with rate

\[
\boxed{
I_f(u)=
\begin{cases}
\dfrac1{2\chi}\|u-\chi f\|_2^2,&u\in L^2(\mathbb R;\mathbb R^2),\\
+\infty,&\text{otherwise}.
\end{cases}}
\tag{16}
\]

Indeed the exact source identity and (6) give the tilted logarithmic Laplace limit
\(\chi\langle f,g\rangle+\chi\|g\|_2^2/2\).
Exponential tightness survives: Cauchy–Schwarz bounds a tilted event probability by its baseline probability to the power \(1/2\), times

\[
\exp\left[\frac{v_a}{2}
\bigl(\Lambda_a(2f)-2\Lambda_a(f)\bigr)\right]
=\exp\left[\frac{v_a\chi}{2}\|f\|_2^2+o(v_a)\right].
\tag{17}
\]

Choose \(A\) arbitrarily large in (12). The same finite-coordinate proof and compact passage now give (16). In particular the actual stronger source concentrates \(\mathsf M_a\) at \(\chi f\), with exponential suppression outside every fixed neighborhood.

## Source discrimination cost

Let \(f,g\) be fixed real vector Schwartz profiles, put \(h=f-g\), and set \(d=\chi\|h\|_2^2\). The two actual laws in (15) have log likelihood

\[
\frac1{v_a}\log\frac{d\mu_{a,f}^{\rm mod}}{d\mu_{a,g}^{\rm mod}}
=\mathsf M_a(h)-\Lambda_a(f)+\Lambda_a(g).
\tag{18}
\]

For every fixed \(0<\alpha<\infty\), including relative entropy at \(\alpha=1\), their information costs obey

\[
\boxed{
\frac1{v_a}D_\alpha(\mu_{a,f}^{\rm mod}\Vert\mu_{a,g}^{\rm mod})
\longrightarrow\frac{\alpha d}{2},
\qquad
-\frac1{v_a}\log\mathcal A(\mu_{a,f}^{\rm mod},\mu_{a,g}^{\rm mod})
\longrightarrow\frac d8.
}
\tag{19}
\]

Both orientations have the same limit. For \(\alpha\ne1\), divide the exact logarithmic numerator
\(v_a[\Lambda_a(\alpha f+(1-\alpha)g)-\alpha\Lambda_a(f)-(1-\alpha)\Lambda_a(g)]\)
by \(\alpha-1\), and use (6). At order one, pointwise convergence of the finite real convex functions \(\Lambda_a(f+t h)\) to their differentiable quadratic limit implies convergence of their derivatives at zero by upper and lower secant slopes. Applying this to the expectation in (18) proves the relative-entropy limit. The affinity is the exact midpoint source ratio, giving its exponent in (19).

If \(f\ne g\), the complete laws become distinguishable with the more precise overlap exponent

\[
\boxed{
-\frac1{v_a}\log\bigl[1-\operatorname{TV}
(\mu_{a,f}^{\rm mod},\mu_{a,g}^{\rm mod})\bigr]
\longrightarrow\frac d8.
}
\tag{20}
\]

Here \(\operatorname{TV}=\frac12\|P-Q\|_1\). To check (20) without an upper-bound-only inference from affinity, use (16) or its one-coordinate proof on (18). Under the \(g\)-law, the normalized log likelihood has scalar rate \((z+d/2)^2/(2d)\); under the \(f\)-law it has rate \((z-d/2)^2/(2d)\). The deterministic normalization error in (18) tends to zero by (6). Open and closed half-line bounds, with arbitrarily small shifts of the threshold, show that each wrong-decision probability has exponent \(d/8\). Their sum is exactly
\(\mu_{a,g}^{\rm mod}(L_a\ge0)+\mu_{a,f}^{\rm mod}(L_a<0)=1-\operatorname{TV}\),
where \(L_a\) is the unnormalized log likelihood. The exponent of that sum is \(d/8\), proving (20). If \(f=g\), both laws agree and the corresponding costs are identically zero.

## Scope and review

The new inputs beyond the finite bundle and joint contact results are the uniform Hermite-mode radius estimate, exponential tightness, and their full functional deviation consequence. The argument proves a quadratic cost for moderate contact fluctuations and for an actual growing-strength macroscopic source. It does not identify the contact-subtracted spectral tail, extend to a fixed microscopic source amplitude, or prove a non-Gaussian bulk scaling limit.

The [complete independent actual-file review](../msg/vector-moderate-deviation-review.md) passed equations (1)–(20), including the uniform mode estimates, full functional passage, actual source rate and matching complete-law overlap exponent. A separate tail calculation also passed. The root author read the written review in full and checked the final source-pair addition. No numerical test or previously completed mathematical proof was rerun.
