# Formulation audit

This note audits the exact conjunction in [the problem](../input/problem.md), following a complete reading of [ENTRY.md](../ENTRY.md). It does not replace the fixed nearest-neighbor model by another model. The auxiliary fields below test proposed logical implications; none is offered as the requested Ising limit or as a counterexample to its existence.

**Current conclusion:** no contradiction has been found in the Möbius domain, the exponent interval, Schwartz smearing, or the non-Gaussian criterion. The strongest consistency check below constructs a Gaussian field satisfying the continuum covariance, reflection positivity, clustering, and moment regularity requirements for every allowed exponent. Thus those properties alone cannot establish the required non-Gaussianity. A tempting non-Gaussian modification fails clustering and has the wrong Ising fourth-cumulant sign.

## Domain check

Write \(I(x)=x/|x|^2\) for inversion on its finite domain \(x\ne0\). Direct differentiation gives

\[
 DI(x)=|x|^{-2}\left(\mathbf1-2\frac{xx^{\mathsf T}}{|x|^2}\right),
 \qquad \Omega_I(x)=|x|^{-2}.
\]

The matrix in parentheses is orthogonal. Also

\[
 |I(x)-I(y)|^2=\frac{|x-y|^2}{|x|^2|y|^2}.
\]

Consequently

\[
 |I(x)-I(y)|^{-2\Delta}
 =\Omega_I(x)^{-\Delta}\Omega_I(y)^{-\Delta}|x-y|^{-2\Delta},
\]

which has precisely the sign of the weight in the problem. Translations and orthogonal maps have \(\Omega=1\); dilation by \(\lambda>0\) has \(\Omega=\lambda\). The chain rule gives

\[
 \Omega_{g\circ h}(x)=\Omega_g(hx)\Omega_h(x),
\]

so the covariance rule is consistent with composition on the common finite domain. These generators give the Möbius group.

For example, with \(b\in\mathbb R^3\), the special conformal map obtained from inversion, translation by \(-b\), and inversion is

\[
 K_b(x)=\frac{x-b|x|^2}{1-2b\cdot x+|b|^2|x|^2},
 \qquad
 \Omega_{K_b}(x)=\frac1{1-2b\cdot x+|b|^2|x|^2}.
\]

For \(b\ne0\), the denominator equals \(|b|^2|x-b/|b|^2|^2\), positive except at the pole. The final rational expression extends smoothly at \(x=0\), even though the intermediate inversion expression does not. The problem correctly quantifies the domain of the final map, not the domains of a particular factorization. Continuity extends the generator calculation to such removable intermediate singularities.

A Möbius map is injective on the compactification. Distinct source points with finite images therefore remain distinct. The specified condition never requires evaluating \(S_n\) at infinity or at a pole. It also never requires inversion to map the entire Schwartz space to itself. Attempting to disprove the statement by inserting a pole, or by observing that a globally inverted Schwartz function need not remain Schwartz, changes the quantifiers.

The full-limit consequences concerning dilation covariance, translation covariance, and the absence of two-point contact terms are developed separately in [symmetry reduction](symmetry-reduction.md).

## Schwartz check

For each fixed \(a>0\), every spin configuration defines a tempered distribution. Indeed, for any \(N>3\),

\[
 |\Phi_a(f)|\le c a^{3-\Delta}
 \left(\sum_{x\in\mathbb Z^3}(1+|ax|)^{-N}\right)
 \sup_y(1+|y|)^N|f(y)|<\infty.
\]

The coefficient depends on \(a\), which is harmless for membership in \(\mathcal S'\). It is not a uniform tightness bound as \(a\downarrow0\). Countable sums of measurable spins give measurable evaluations.

The proposed covariance kernel is locally integrable because \(2\Delta<3\):

\[
 \int_{|z|<1}|z|^{-2\Delta}\,dz=\frac{4\pi}{3-2\Delta}<\infty.
\]

For real Schwartz \(f,g\),

\[
 \iint |f(x)g(y)||x-y|^{-2\Delta}\,dx\,dy
 \le \|f\|_1\left(\frac{4\pi}{3-2\Delta}\|g\|_\infty+\|g\|_1\right).
\]

Thus the singularity does not make the required smeared second moments infinite. Conversely, pointwise covariance at a coincident point need not be finite: the limiting field is a distribution.

The exact same-site contribution to a lattice second moment is

\[
 c^2 a^{6-2\Delta}\sum_x f(ax)g(ax)
 =O(a^{3-2\Delta})\longrightarrow0.
\]

Hence the lattice identity \(\sigma_x^2=1\) does not conflict with the continuum singular covariance. This estimate addresses exact coincidence only. It does not control all neighborhoods of the diagonal or establish any higher-point extension theorem.

## Gaussian consistency check

Fix any \(\Delta\in(1/2,1)\) and set \(\alpha=3/2-\Delta\in(1/2,1)\). Define

\[
 Q_\Delta(f,g)=\iint\overline{f(x)}g(y)|x-y|^{-2\Delta}\,dx\,dy.
\]

With Fourier convention \(\widehat f(p)=\int e^{-ip\cdot x}f(x)\,dx\), the Riesz transform identity gives

\[
 Q_\Delta(f,g)=\frac{A_\Delta}{(2\pi)^3}
 \int\overline{\widehat f(p)}\widehat g(p)(p^2)^{-\alpha}\,dp,
 \qquad
 A_\Delta=2^{3-2\Delta}\pi^{3/2}
 \frac{\Gamma(3/2-\Delta)}{\Gamma(\Delta)}>0.
\]

For completeness, the transform follows by inserting

\[
 |x|^{-2\Delta}=\frac1{\Gamma(\Delta)}
 \int_0^\infty t^{\Delta-1}e^{-t|x|^2}\,dt
\]

and Fourier transforming the Gaussian, then changing variables to \(|p|^2/(4t)\). The calculation holds distributionally, including at \(p=0\). The spectral density is locally integrable there because \(2\alpha<3\), and Schwartz decay controls infinity. Thus \(Q_\Delta\) is continuous and positive. Its Gaussian characteristic functional \(\exp[-Q_\Delta(f,f)/2]\) defines a centered real Gaussian random tempered distribution \(G_\Delta\).

### Reflection positivity

For \(r>0\) and \(0<\alpha<1\), direct substitution \(s=ru\) in the beta integral gives

\[
 r^{-\alpha}=\frac{\sin(\pi\alpha)}\pi
 \int_0^\infty\frac{s^{-\alpha}}{r+s}\,ds.
\]

The covariance is therefore a positive mixture of massive free covariances \((p^2+s)^{-1}\). This also gives a direct reflection-positivity proof. Let \(\theta(t,z)=(-t,z)\), and let \(f\) have support in \(t>0\). For fixed mass squared \(s>0\), partially Fourier transform in \(z\in\mathbb R^2\), and put \(\omega=\sqrt{|k|^2+s}\). The reflected quadratic form is

\[
 Q_s(\theta f,f)=\int_{\mathbb R^2}\frac{dk}{(2\pi)^2}\frac1{2\omega}
 \left|\int_0^\infty e^{-\omega t}\widehat f(t,k)\,dt\right|^2\ge0.
\]

Integrating this with the positive weight \(s^{-\alpha}\,ds\) proves reflection positivity for \(Q_\Delta\). This is positivity across a reflection plane, not merely ordinary positive definiteness of the covariance.

To pass from the covariance to the Gaussian law, choose real positive-time tests \(f_1,\ldots,f_N\). The matrix

\[
 M_{ij}=\mathbb E\exp\{iG_\Delta(f_j)-iG_\Delta(\theta f_i)\}
 =d_i d_j\exp(R_{ij}),
\]

where \(d_i=\exp[-Q_\Delta(f_i,f_i)/2]\) and \(R_{ij}=Q_\Delta(\theta f_i,f_j)\), is positive semidefinite. Indeed \(R\) is positive semidefinite, each entrywise power \(R^{\circ k}\) is positive semidefinite by the Schur product theorem, and their exponential series is positive semidefinite. Finite differences in the parameters of the exponentials, using Gaussian moments to take limits, yield polynomial reflection positivity.

### Moment regularity and clustering

The odd moments vanish. The \(2m\)-point function is the Wick pairing sum

\[
 S^{G}_{2m}(x_1,\ldots,x_{2m})=
 \sum_{\pi\in\mathcal P_2(2m)}\prod_{\{i,j\}\in\pi}|x_i-x_j|^{-2\Delta}.
\]

Every variable appears in exactly one factor of each summand. Each summand is therefore locally integrable on the full configuration space, even at overlapping diagonals. Let \(p(f)=\sup_x(1+|x|)^4|f(x)|\). The preceding integral bound gives \(|Q_\Delta(f,g)|\le C_\Delta p(f)p(g)\), hence

\[
 |S^G_{2m}(f_1,\ldots,f_{2m})|
 \le(2m-1)!!\,C_\Delta^m\prod_{i=1}^{2m}p(f_i).
\]

This gives a fixed test-function seminorm with factorial moment growth, in addition to temperedness at every order. It is the relevant strong regularity check; individual finite moments would be a weaker statement. The original OS papers distinguish the reconstruction hypotheses from only formal Euclidean covariance and positivity; see [Osterwalder–Schrader, 1973](https://doi.org/10.1007/BF01645738) and [the 1975 reconstruction paper](https://doi.org/10.1007/BF01608978).

For Schwartz \(f,g\), the Fourier integrand for \(Q_\Delta(f,\tau_y g)\) is integrable. The Riemann–Lebesgue lemma gives

\[
 Q_\Delta(f,\tau_y g)\longrightarrow0\qquad(|y|\to\infty).
\]

In a Wick moment containing one group of fixed tests and one translated group, every pairing joining the groups has a factor tending to zero. The remaining pairings factor exactly. This proves polynomial clustering.

Away from coincident points the Wick functions are smooth. Each factor obeys the two-point Möbius rule, and each variable occurs once in every pairing, so every Wick function obeys exactly the requested \(n\)-point rule. Euclidean invariance and permutation symmetry are immediate.

This field is Gaussian, so it fails the explicit non-Gaussian conclusion and is not a solution. Its role is narrower and rigorous: an allowed anomalous exponent, the exact normalized power-law covariance, full Möbius covariance, positivity, smoothness away from diagonals, and clustering do not by themselves force interaction.

## Failed non-Gaussian modification

Let \(T\) be independent of \(G_\Delta\), bounded and nonnegative, with \(\mathbb E T^2=1\) and \(\operatorname{Var}(T^2)>0\). Define \(H=T G_\Delta\). For example, \(T=0\) or \(\sqrt2\), with equal probabilities, suffices.

The covariance of \(H\) is still \(Q_\Delta\). Its moments are those of \(G_\Delta\) multiplied by \(\mathbb E T^n\), so they retain Euclidean and Möbius covariance, smoothness, and the displayed factorial bound with a larger constant. Reflection positivity is retained because its law is a convex mixture of reflected-positive Gaussian laws. But for nonzero real \(f\),

\[
 \kappa_4(H(f))=3\operatorname{Var}(T^2)Q_\Delta(f,f)^2>0,
\]

so the field is non-Gaussian.

This apparent construction fails clustering. For real \(f,g\) with nonzero covariance norms,

\[
 \lim_{|y|\to\infty}\mathbb E[H(f)^2H(\tau_y g)^2]
 =\mathbb E T^4\,Q_\Delta(f,f)Q_\Delta(g,g),
\]

whereas the product of the second moments is only \(Q_\Delta(f,f)Q_\Delta(g,g)\). The nonzero difference is \(\operatorname{Var}(T^2)Q_\Delta(f,f)Q_\Delta(g,g)\).

There is a second obstruction to identifying this field with the requested lattice limit. The zero-field ferromagnetic Ising Lebowitz inequality states that the truncated four-spin correlation is nonpositive. For nonnegative test weights, summation preserves the sign, and moment convergence would preserve it in the limit. Thus the target must satisfy \(\kappa_4(\Phi(f))\le0\) for nonnegative Schwartz \(f\). The mixture above has the opposite strict sign. For a primary account of the lattice inequality see [Lebowitz, *More Inequalities for Ising Ferromagnets*](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.5.2538). A full random-current derivation of the related four-point identity is reproduced in [Rychkov–Simmons-Duffin–Zan, Appendix B](https://arxiv.org/pdf/1612.02436).

Neither the failure of this construction nor the Gaussian example proves that a non-Gaussian clustering field with the desired properties is impossible. They isolate two invalid shortcuts.

## Limit check

### The non-Gaussian criterion

The stated criterion is exactly the usual negation of a Gaussian random distribution. If every real \(\Phi(f)\) were Gaussian, every real linear combination of a finite vector \((\Phi(f_1),\ldots,\Phi(f_k))\) would equal \(\Phi(\sum t_i f_i)\) and would be Gaussian. That is the defining characterization of a jointly Gaussian vector. Thus the problem does not overlook an exotic possibility of Gaussian smeared marginals but non-Gaussian finite-dimensional laws.

Conversely, a nonzero fourth cumulant is sufficient to establish the required non-Gaussianity, but in general is not necessary: non-Gaussian random variables can have the first four Gaussian moments. Any assertion that fourth-cumulant vanishing alone proves Gaussianity must use additional Ising inequalities or moment structure.

### Moment convergence is not law convergence by itself

The problem explicitly requests both, which avoids a genuine logical pitfall. An elementary example shows why finite moments at all orders do not identify arbitrary laws. If \(Y=e^Z\), with \(Z\) standard normal, perturb its density by

\[
 p_\varepsilon(y)=p_0(y)[1+\varepsilon\sin(2\pi\log y)],
 \qquad |\varepsilon|\le1.
\]

For every integer \(n\ge0\),

\[
 \int_0^\infty y^n p_0(y)\sin(2\pi\log y)\,dy
 =\operatorname{Im}\exp\!\left(\frac{(n+2\pi i)^2}{2}\right)=0.
\]

These are distinct probability laws with identical moments. Independently multiplying by a fair sign gives distinct symmetric laws with identical moments. Multiplying each scalar by the constant function \(1\) gives random tempered distributions with identical moment hierarchies. Alternating two such laws gives convergence of every moment but no convergence in law. This is not an Ising counterexample: additional uniform Gaussian-type bounds can restore determinacy.

For the exact Ising family, [the compactness argument](compactness-route.md) supplies such bounds and proves a further useful implication in the opposite direction: convergence in law already forces convergence of all the requested moments. To see the key step, choose the nonnegative compact test \(\psi\) used there, and write \(v_a=\mathbb E X_a(\psi)^2\). Wick domination and Paley–Zygmund give

\[
 \mathbb E X_a(\psi)^4\le3v_a^2,
 \qquad
 \mathbb P\{|X_a(\psi)|\ge\sqrt{v_a/2}\}\ge\frac1{12}
\]

whenever \(v_a>0\). Scalar tightness therefore forbids unbounded \(v_a\) along meshes tending to zero. The lattice block comparison then bounds every Schwartz envelope variance, and the higher Wick bounds give uniform integrability of every mixed moment. This argument applies along any law-convergent subsequence, with the same subsequence for every finite Schwartz tuple. Thus the preceding moment-indeterminacy example diagnoses a general logical shortcut, while it is specifically ruled out by the verified Ising structure.

### Clustering is not closed under arbitrary limits

Even a simple Ising example demonstrates the need for a uniform estimate. On the one-dimensional nearest-neighbor zero-field chain at finite \(\beta\), the stationary spin process has mean zero and

\[
 \mathbb E_\beta[\sigma_i\sigma_j]=(\tanh\beta)^{|i-j|}.
\]

One can derive this by writing the transition probability as \(P(s,t)=e^{\beta st}/(2\cosh\beta)\): its nonconstant eigenvalue is \(\tanh\beta<1\), giving mixing and clustering. As \(\beta\to\infty\), all finite-dimensional laws and moments converge to the equal mixture of the all-plus and all-minus configurations. That limit does not cluster, since its two-point function is \(1\) and its mean is \(0\).

The example varies temperature and dimension and therefore does not refute the target. It refutes the inference that clustering of each approximant, plus full moment convergence, automatically implies clustering of the scaling limit. In the target, passing \(a\downarrow0\) and sending two macroscopic test groups infinitely far apart are distinct limits.

### Individual moment regularity

For any random tempered distribution \(X\) having all finite smeared moments, each map \(f\mapsto X(f)\) from the Schwartz space to \(L^p\), \(1\le p<\infty\), has closed graph. Indeed, if \(f_k\to f\) in Schwartz topology and \(X(f_k)\to Y\) in \(L^p\), a subsequence converges almost surely to \(Y\); continuity of each sampled distribution gives almost-sure convergence of the full sequence to \(X(f)\). Thus \(Y=X(f)\). The closed graph theorem yields continuity. Hölder's inequality then makes every moment a continuous multilinear functional, and the Schwartz kernel theorem yields a tempered \(n\)-point distribution.

This establishes regularity separately at each order. It supplies no uniform control of seminorms or constants as \(n\to\infty\). A full proof should state and verify a standard sufficient OS reconstruction growth condition instead of silently treating the words “all moments are finite” as its substitute.

## Remaining requirement

This audit establishes no limiting Ising law with the requested normalization and no contradiction for the exact lattice model. Its main positive results are the domain consistency calculation, the explicit generalized Gaussian comparison, and the separation of non-Gaussianity and clustering from covariance data. Independent review of [the compactness argument](compactness-route.md) also verifies that, for this Ising family, law convergence implies the requested moment convergence. A resolution still needs model-specific evidence for the full normalized scaling limit, its rotations and special conformal transformations, non-Gaussianity that survives scaling, and every OS hypothesis for that same limit.
