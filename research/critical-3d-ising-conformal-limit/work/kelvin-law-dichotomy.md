# A Kelvin-law dichotomy and annular entropy criterion

**Later strengthening, 2026-10-02.** [Recursive annular selection](kelvin-entropy-amplification.md) improves the testing exponent and entropy lower bound below from \(\sqrt n\) to \(n/\log(n+1)\), under the same retained full-law scaling hypotheses. The sufficient entropy upper target is consequently \(o(n/\log n)\); the automatic upper bound is still \(O(n)\).

Written 2026-09-29. This is a conditional reduction for an existing scale-covariant Ising field limit, not a proof of special conformal covariance. Its law and the law of its Kelvin transform are either equal or mutually singular. If they differ, some fixed annular probe, observed at \(n\) dyadic scales with any fixed positive Gaussian noise, distinguishes the two laws with error at most \(Ce^{-c\sqrt n}\). The relative entropy in either direction is then at least \(c\sqrt n-O(1)\). Consequently an \(o(\sqrt n)\) entropy bound for every such fixed probe would prove the required Möbius covariance. No such bound is established here. The elementary variance argument first proves a logarithmic threshold; the spaced-observation argument below strengthens it.

The mechanism is association and exact scaling, rather than transport of complex special-conformal endpoint vectors. It therefore does not encounter the same norm-identification step as the [shifted-cut obstruction](conformal-cut-defect.md).

## Hypothesis and transform

Let \(\Phi\) be an existing centered real random distribution in the retained Ising class. Assume its full law is Euclidean invariant and scale covariant, its entire covariance is

\[
\mathbb E[\Phi(f)\Phi(g)]
=A\iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy,
\qquad A>0,\quad \frac12<\Delta<1,
\tag{1}
\]

and its vectors of nonnegative compact smooth smearings are associated. Assume the inherited moment bounds and separated smooth moment representatives. These are properties of any hypothetical full pure-power field limit in the target range, by the [compactness argument](compactness-route.md), [symmetry reduction](symmetry-reduction.md), and [rotation bootstrap](higher-rotation-bootstrap.md).

The scale invariance of the **law** is essential here. Full pure-power covariance convergence alone does not establish it for an individual nonunique field tangent. The unconditional selected Euclidean tangent likewise need not satisfy this hypothesis.

Work initially on \(X=\mathbb R^3\setminus\{0\}\), with compact smooth tests in \(X\). Put

\[
\begin{aligned}
(T_\lambda\Phi)(x)&=\lambda^\Delta\Phi(\lambda x),
&
(T_\lambda\Phi)(f)&=\lambda^{\Delta-3}\Phi(f(\,\cdot\,/\lambda)),
\\
I(x)&=\frac{x}{|x|^2},
&
(K\Phi)(x)&=|x|^{-2\Delta}\Phi(Ix).
\end{aligned}
\tag{2}
\]

The last expression means the distributional pullback

\[
(K\Phi)(f)=\Phi(K_\Delta f),
\qquad
(K_\Delta f)(y)=|y|^{2\Delta-6}f(Iy).
\tag{3}
\]

Both transformations preserve the punctured test space, and \(K_\Delta\) preserves nonnegativity. Let \(\mu\) be the restriction of the law of \(\Phi\) to \(\mathcal D'(X)\), and let \(\nu=K_*\mu\). The distributional maps are measurable and satisfy

\[
K^2=1,\qquad KT_\lambda=T_{\lambda^{-1}}K.
\tag{4}
\]

Thus both \(\mu\) and \(\nu\) are invariant under \(T_\lambda\). The elementary identity

\[
|Ix-Iy|=\frac{|x-y|}{|x||y|}
\tag{5}
\]

shows that \(\nu\) has exactly the same covariance (1). It is associated because its nonnegative probes are nonnegative probes of \(\mu\).

No transformation of an arbitrary Schwartz function through the singular point is needed. If desired, the punctured laws have unique covariance-continuous extensions across that point. For a compact smooth \(f\) and a cutoff \(\chi_\varepsilon\) equal to one near zero, supported in \(|x|\le2\varepsilon\), and bounded by one,

\[
\mathbb E|\Phi(f\chi_\varepsilon)|^2
\le C_f\varepsilon^{6-2\Delta}.
\tag{6}
\]

The same estimate holds for the Kelvin covariance. In particular no extra random distribution supported at the origin is introduced by this extension.

## Dilation mixing from association

For nonnegative compact smooth \(f,g\) supported in \(X\), the cross covariance is

\[
\operatorname{Cov}\bigl(\Phi(f),(T_\lambda\Phi)(g)\bigr)
=A\lambda^\Delta
\iint f(x)g(y)|x-\lambda y|^{-2\Delta}\,dx\,dy
=O_{f,g}(\lambda^{-\Delta})
\quad(\lambda\to\infty).
\tag{7}
\]

Indeed, if \(|x|\le R\) on the first support and \(|y|\ge r>0\) on the second, then \(|x-\lambda y|\ge\lambda r/2\) once \(\lambda\ge2R/r\). Equation (7) holds under either law, with the same covariance.

The elementary association bound from [the clustering proof](compactness-route.md#clustering-from-covariance-decay) is

\[
|\operatorname{Cov}(F(U),G(V))|
\le
\sum_{i,j}\|\partial_iF\|_\infty
\|\partial_jG\|_\infty\operatorname{Cov}(U_i,V_j),
\tag{8}
\]

for nonnegative probe vectors \(U,V\) and bounded real \(C^1\) functions with bounded derivatives. To recall its proof, the functions \(L_U\pm F\), \(L_V\pm G\), with \(L_U=\sum_i\|\partial_iF\|_\infty U_i\), are increasing. Add the association inequalities with equal signs and then with opposite signs. Linear terms are justified by \(L^2\) truncation.

A signed compact smooth test is a difference of two nonnegative compact smooth tests in \(X\). Equations (7)–(8) therefore apply to smooth bounded functions of any finite signed probe family. For \(T=T_2\) and any such real cylinder function \(F\), stationarity gives

\[
|\operatorname{Cov}_\rho(F,F\circ T^j)|
\le C_F2^{-j\Delta},
\qquad j\ge0,\quad \rho\in\{\mu,\nu\},
\tag{9}
\]

after increasing \(C_F\) to cover the finitely many small separations. The same argument applies to two different cylinder functions. Their span is dense in \(L^2(\rho)\), since a countable family of punctured tests, chosen dense on a compact exhaustion of \(X\), generates the distributional law. Unitary invariance under \(T\) then extends the limiting factorization to all \(L^2\) functions. In particular both laws are mixing and ergodic for the discrete dilation.

There is also a direct quantitative consequence that will avoid any ergodic-decomposition theorem. For

\[
\overline F_n=\frac1n\sum_{j=0}^{n-1}F\circ T^j,
\]

the summability in (9) gives

\[
\operatorname{Var}_\rho(\overline F_n)\le\frac{V_F}{n},
\qquad \rho\in\{\mu,\nu\}.
\tag{10}
\]

## Equality or singularity

If \(\mu\ne\nu\), a bounded smooth real cylinder function \(F\) has different expectations under the two laws. One may take the real or imaginary part of a cylinder exponential: characteristic functionals determine random-distribution laws. Write their difference in absolute value as \(\delta>0\).

By (10), Chebyshev's inequality makes the sum of the deviation probabilities along \(n=2^\ell\) finite. Thus \(\overline F_{2^\ell}\) converges almost surely to the corresponding expectation under each law. The two disjoint limit events have full measure under \(\mu\) and \(\nu\), respectively. This proves

\[
\boxed{\quad \mu=\nu\quad\hbox{or}\quad \mu\perp\nu.\quad}
\tag{11}
\]

Consequently any nonzero common measure component, or one-sided absolute continuity of these **full punctured laws**, forces equality. Absolute continuity of each fixed finite-dimensional marginal is not this condition.

If equality holds, all compactly smeared punctured moments are invariant under (3). The smooth separated representatives obey

\[
S_n(Ix_1,\ldots,Ix_n)
=\prod_i|x_i|^{2\Delta}S_n(x_1,\ldots,x_n)
\tag{12}
\]

whenever the \(x_i\) are distinct and nonzero. Together with Euclidean and scale covariance, this gives the full finite Möbius statement. In fact every Möbius map with finite pole \(p\) has the form \(h\circ I\circ T_{-p}\), where \(h\) is a similarity; all intermediate points are finite on precisely the tuple domain in the problem. This is the normal-form step of [the finite Möbius lemma](conformal-bridge.md#finite-möbius-lemma).

## A noisy annular entropy criterion

Fix real \(f_1,\ldots,f_m\in C_c^\infty(X)\) and a noise level \(\sigma>0\). Under either law, let

\[
Z_j=\bigl((T_{2^j}\Phi)(f_1),\ldots,
(T_{2^j}\Phi)(f_m)\bigr)+\xi_j,
\qquad j\ge0,
\tag{13}
\]

where the \(\xi_j\) are independent \(N(0,\sigma^2I_m)\) vectors, independent of the field. Denote the laws of \((Z_0,\ldots,Z_{n-1})\) under \(\mu,\nu\) by \(P_n,Q_n\), respectively. These observations use successively dilated copies of one fixed finite annular probe family. Under \(\mu\), the Kelvin version can equivalently be written with \(T_{2^{-j}}\Phi\) and the tests \(K_\Delta f_i\), by (4).

If \(\mu\ne\nu\), a fixed family in (13) can be chosen whose single-time marginal laws differ even after this noise is added. Gaussian convolution has a nowhere-zero characteristic function, so it cannot erase a difference between characteristic functionals. There is then a bounded smooth real function \(h\), with bounded derivatives, for which

\[
\delta=\left|\mathbb E_{P_1}h-\mathbb E_{Q_1}h\right|>0.
\tag{14}
\]

For example a real or imaginary part of an exponential suffices. The family and \(h\) may depend on the two laws, but do not depend on \(n\).

For distinct times, average over the independent noises first. The resulting function of each signal vector has derivative bounds no larger than those of \(h\). Applying (8)–(9), and bounding the same-time variance directly, gives

\[
\operatorname{Var}_{P_n}\left(\frac1n\sum_{j=0}^{n-1}h(Z_j)\right)
\le\frac{V_P}{n},
\qquad
\operatorname{Var}_{Q_n}\left(\frac1n\sum_{j=0}^{n-1}h(Z_j)\right)
\le\frac{V_Q}{n}.
\tag{15}
\]

Choose the event \(E_n\) on which this empirical average lies on the \(Q_1\)-mean side of their midpoint. With \(c_P=4V_P/\delta^2\), \(c_Q=4V_Q/\delta^2\),

\[
P_n(E_n)\le\frac{c_P}{n},
\qquad Q_n(E_n^c)\le\frac{c_Q}{n}.
\tag{16}
\]

Use natural logarithms for relative entropy. The binary partition \(\{E_n,E_n^c\}\), or the log-sum inequality on its two pieces, gives

\[
\begin{aligned}
D(Q_n\Vert P_n)
&\ge \left(1-\frac{c_Q}{n}\right)
\log\frac{n}{c_P}-\log2,\\
D(P_n\Vert Q_n)
&\ge \left(1-\frac{c_P}{n}\right)
\log\frac{n}{c_Q}-\log2.
\end{aligned}
\tag{17}
\]

These inequalities are intended for sufficiently large \(n\); the constants can be increased to be strictly positive. Indeed, if \(q=Q_n(E_n)\), \(p=P_n(E_n)\), the binary entropy is at least \(q\log(1/p)-\log2\). Applying the same argument to \(E_n^c\) proves the second line.

It follows that the following is a sufficient conformal criterion:

\[
\boxed{\quad
\text{For every fixed finite annular probe family, }\quad
D(Q_n\Vert P_n)=o(\log n)
\quad(n\to\infty),
\quad}
\tag{18}
\]

at one fixed positive noise level. The reverse entropy can be used instead. A uniform bound in \(n\) is stronger than (18). In the nonconformal alternative, at least one fixed family violates (18) by the explicit logarithmic lower bound (17).

In fact it suffices to verify (18) for each individual real \(f\in C_c^\infty(X)\), with \(m=1\). Characteristic functionals determine the law, so one such test separates distinct laws. Both laws inherit spin-flip symmetry; hence their characteristic functionals are real and one may choose \(h(z)=\cos z\). Adding \(N(0,\sigma^2)\) noise multiplies the expectation difference by \(e^{-\sigma^2/2}>0\), so the same test still separates them.

For completeness, Gaussian noise makes these finite-dimensional entropies finite, but does not provide (18). Let \(\Sigma_{ij}=\mathbb E[\Phi(f_i)\Phi(f_j)]\). Couple independent signal blocks \(X\) and \(Y\) with their respective \(P\)- and \(Q\)-signal laws. Compare the two joint laws with this common \((X,Y)\) marginal and conditional observation laws \(N(X,\sigma^2I_{mn})\), \(N(Y,\sigma^2I_{mn})\). Their relative entropy is \(\mathbb E|X-Y|^2/(2\sigma^2)\); taking only the observed marginal decreases it by the log-sum inequality. Both signal blocks are centered and have the same single-time covariance. Thus

\[
D(Q_n\Vert P_n),\ D(P_n\Vert Q_n)
\le\frac{n\,\operatorname{tr}\Sigma}{\sigma^2}.
\tag{19}
\]

The presently automatic bound is linear, far above the sublogarithmic criterion.

The same empirical test gives a possible alternative overlap criterion. If \(\operatorname{Aff}(P,Q)=\int\sqrt{pq}\) denotes Hellinger affinity, Cauchy–Schwarz on \(E_n\) and \(E_n^c\) yields

\[
\operatorname{Aff}(P_n,Q_n)
\le\sqrt{\frac{c_P}{n}}+\sqrt{\frac{c_Q}{n}}
\tag{20}
\]

for a separating family. A positive lower bound uniform in \(n\) for every fixed family would therefore also force conformality.

## Why spherical positivity is not supplied

The linear spherical kernel is already positive:

\[
|x|^{-2\Delta}C(Ix-y)
=A(1-2x\cdot y+|x|^2|y|^2)^{-\Delta},
\qquad |x|,|y|<1.
\tag{21}
\]

[Neeb–Ólafsson, Proposition 6.2](https://arxiv.org/html/1206.2039v2#S6.Thmtheor2) proves positivity of this scalar kernel in dimension three when \(2\Delta\ge1\), by comparison with the half-space kernel. The displayed right side extends continuously to \(x=0\). This is a covariance statement, not polynomial spherical reflection positivity.

Indeed, write \(\Theta_I\) for Kelvin reflection with complex conjugation on polynomial coefficients. Full spherical positivity would require \(\mathbb E[(\Theta_I F)F]\) to be real and nonnegative for every polynomial supported inside the punctured unit ball. For a real polynomial \(P\), choosing \(F=1+iP\) gives

\[
\operatorname{Im}\mathbb E[(\Theta_I F)F]
=\mathbb E[P]-\mathbb E[\Theta_I P].
\tag{22}
\]

Consequently even this reality requirement already contains every inside-ball inversion moment identity. Scaling extends those identities to arbitrary punctured compact configurations. Planar reflection positivity and (21) alone have not supplied (22)'s vanishing.

The new criterion (18) instead asks for a quantitative comparison of two ordinary probability laws on growing families of observations. It neither assumes spherical positivity nor uses a stress tensor. It does not yet estimate the nonlinear conformal defect: common covariance, Gaussian smoothing, and the fixed-family projected-score bounds do not improve (19) to (18). It also proves neither the existence nor the non-Gaussianity of the target scaling limit.

## A stronger estimate from spaced observations

The same association bound improves (17) without another field hypothesis. Keep a separating noisy probe and normalize its witness so that \(-1\le h\le1\); the cosine witness already has this property. For either law, write \(m_\rho=\mathbb E_\rho h(Z_0)\). Let

\[
\kappa=\Delta\log2,\qquad
u_j=\exp\{t(h(Z_{jL})-1)\},
\qquad 0\le j<M,\quad t>0.
\tag{23}
\]

Thus \(0<u_j\le1\). Conditional on the field, the noises are independent. Their averages
\(v_j=\mathbb E_\xi[u_j\mid\Phi]\)
also lie in \((0,1]\), and each coordinate derivative with respect to the underlying signed signal vector is bounded by \(t\) times the corresponding derivative bound of \(h\). After splitting signed tests into nonnegative tests, these remain uniform coordinate derivative bounds.

Every derivative of \(\prod_{i<j}v_i\) has this same bound: the other factors are at most one. Apply (8) to this past product and \(v_j\). The sum of cross covariances of its positive probe coordinates with the new coordinates is bounded by
\(C\sum_{i<j}e^{-\kappa(j-i)L}\le C'e^{-\kappa L}\)
for \(L\ge1\), by the fixed-family version of (7)–(9). Hence

\[
\left|\operatorname{Cov}_\rho
\left(\prod_{i<j}v_i,v_j\right)\right|
\le C t^2e^{-\kappa L}.
\]

Stationarity and a telescoping recursion, using \(\mathbb E v_j=\mathbb E u_0\le1\), give

\[
\left|
\mathbb E_\rho\prod_{j=0}^{M-1}u_j
-(\mathbb E_\rho u_0)^M
\right|
\le Ct^2M e^{-\kappa L}.
\tag{24}
\]

For a random variable \(H\in[-1,1]\), the second derivative of \(\log\mathbb E e^{tH}\) is a tilted variance, at most one. Integrating twice yields
\(\mathbb E e^{t(H-\mathbb EH)}\le e^{t^2/2}\).
Apply this to \(H=h(Z_0)\), then use (24) and the exponential Markov inequality. The upper-tail probability is bounded by

\[
\begin{aligned}
&\mathbb P_\rho\left\{
\frac1M\sum_{j=0}^{M-1}h(Z_{jL})
\ge m_\rho+\frac\delta2\right\}\\
&\qquad\le
\exp\left[\left(-\frac{t\delta}{2}+\frac{t^2}{2}\right)M\right]
+Ct^2M\exp(2tM-\kappa L).
\end{aligned}
\tag{25}
\]

Before the last bound in (25), the error term is exactly bounded by \(Ct^2M\exp\{tM(1-m_\rho-\delta/2)-\kappa L\}\). The factor \(e^{2tM}\) bounds this amplification because the threshold lies in \([-1,1]\); an upper threshold above one has zero probability. Replacing \(h\) by \(-h\) gives the corresponding lower-tail bound.

Choose \(t=\delta/2\), choose a fixed \(B>2t/\kappa\), and put \(L=\lceil BM\rceil\). Both terms in (25) are at most \(Ce^{-cM}\), for some positive constants depending on the separating probe and mean gap. There is no claim that these constants are uniform over all probes or over a vanishing mean gap.

For the block of \(n\) observations in (13), take

\[
M=\left\lfloor\sqrt{\frac{n}{B+1}}\right\rfloor,
\qquad L=\lceil BM\rceil.
\tag{26}
\]

For large \(n\), all indices \(0,L,\ldots,(M-1)L\) lie in \(\{0,\ldots,n-1\}\), since \(ML\le(B+1)M^2\le n\). The midpoint test using just these observations has both errors at most \(Ce^{-c\sqrt n}\). Applying the binary argument of (17) and the affinity estimate of (20) proves

\[
\begin{aligned}
D(P_n\Vert Q_n),\ D(Q_n\Vert P_n)
&\ge c\sqrt n-C,\\
\operatorname{Aff}(P_n,Q_n)&\le Ce^{-c\sqrt n},
\end{aligned}
\tag{27}
\]

after adjusting the positive constants. Thus the stronger sufficient criterion is

\[
\boxed{\quad
D(Q_n^{\,f,\sigma}\Vert P_n^{\,f,\sigma})=o(\sqrt n)
\quad\text{for every fixed real }f\in C_c^\infty(X),
\quad}
\tag{28}
\]

with one fixed \(\sigma>0\); the reverse direction again suffices. Here \(P_n^{\,f,\sigma}\) and \(Q_n^{\,f,\sigma}\) mean (13) with the single test \(f\). The automatic upper bound (19) is still linear. Neither that bound nor the present argument establishes (28) for the Ising limit.

## Review

Two independent collaborators and the research lead read and passed the complete written note, including the spaced-observation strengthening (23)–(28). They checked the Kelvin pullback and covariance, association transfer, cutoff exponent and countable test algebra, dilation mixing, dyadic singularity argument, noisy observation law, both relative-entropy bounds, one-test cosine criterion, affinity bound, and Möbius-domain passage. The final section received separate complete written rereads checking the product derivative estimate, telescoping error, explicit Markov amplification, spacing and observation count, and the \(o(\sqrt n)\) criterion. Minor wording and primary-source-link corrections have been incorporated. No sublinear entropy upper estimate, scale-to-conformal implication without that missing input, or target-existence conclusion is asserted.
