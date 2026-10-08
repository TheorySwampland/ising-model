# Noncontact vector response after the quadratic subtraction

Research date: 2026-10-08. The actual straight-twist vector has a compact family of nonlocal quadratic responses after its exact contact term is removed. Every subsequential response has a positive, completely monotone separated kernel bounded by the inverse square. A full mesh limit at this normalization exists exactly when \(n^2C(n)\) has a limit, and is then a multiple of the half-derivative form. Neither existence of that tail limit nor a positive coefficient is proved here.

The result concerns the original signed Gibbs state and its fixed vector normalization. It is a consequence of the established positive longitudinal spectral measure, inverse-square covariance bound, and finite-bundle score estimate. It identifies an actual noncontact response and the missing spectral datum; it is not another formulation of the Gaussian contact law.

## Actual covariance and source

Use the vector \(V=(V_x,V_y)\) in [vector-joint-contact.md](../work/vector-joint-contact.md), with its baseline normalization unchanged. In the canonical straight critical state,

\[
\mu_\eta V_i(k)=0,\qquad
\mu_\eta[V_i(k)V_j(l)]=\delta_{ij}C(|k-l|),
\qquad 0\le C(n)\le A n^{-2}\quad(n\ge1),
\]
\[
\chi=C(0)+2\sum_{n\ge1}C(n)>0.
\tag{1}
\]

For a real vector Schwartz function \(f=(f_x,f_y)\), let

\[
Y_a(f)=\sum_{k\in\mathbb Z}f(ak)\cdot V(k),
\qquad
\mathcal Q_a(f)=\chi\sum_k|f(ak)|^2-\operatorname{Var}Y_a(f).
\tag{2}
\]

The fixed-mesh source is bounded and absolutely summable. The exact [contact identity](../work/vector-contact-response.md) gives

\[
\mathcal Q_a(f)
=\sum_{n\ge1}C(n)\sum_k|f(a(k+n))-f(ak)|^2\ge0.
\tag{3}
\]

The source in (2) has no factor \(\sqrt a\). Thus its local covariance is of order \(a^{-1}\), whereas (3) is uniformly bounded. The contact-normalized covariance loses (3) after multiplying it by \(a\).

## Spectral compactness

The [longitudinal spectral theorem](../work/line-spectral.md) and absence of a zero transfer-eigenvalue atom give a finite positive measure \(\nu\) on \([0,\infty)\) such that

\[
C(n)=\int e^{-nE}\,d\nu(E),\qquad \nu(\{0\})=0.
\]

Extend the covariance to positive real arguments by

\[
c(s)=\int e^{-sE}\,d\nu(E),\qquad
\nu_a(B)=a^{-2}\nu(aB),\qquad
k_a(r)=a^{-2}c(r/a)=\int e^{-rE}\,d\nu_a(E).
\tag{4}
\]

This interpolation is used only to organize the already proved lattice spectral measure. It is not a new continuous-distance Ising model.

For every sequence \(a_j\downarrow0\), there is a subsequence and a positive locally finite measure \(\nu_*\) on \([0,\infty)\) for which

\[
\nu_{a_j}\longrightarrow\nu_*\quad\text{vaguely},\qquad
k_{a_j}\longrightarrow k\quad\text{in }C^\infty_{\mathrm{loc}}((0,\infty)),
\]
\[
k(r)=\int e^{-rE}\,d\nu_*(E),\qquad
0\le k(r)\le\frac A{r^2},\qquad \nu_*(\{0\})=0.
\tag{5}
\]

In particular, \((-1)^p k^{(p)}(r)\ge0\) for every integer \(p\ge0\). The zero kernel is allowed.

Here is the compactness argument with the two spectral ends controlled. Set \(K=\max\{C(0),4A\}\). For \(s\le1\), use \(c(s)\le C(0)\); for \(s\ge1\), monotonicity and \(\lfloor s\rfloor\ge s/2\) give \(c(s)\le4A/s^2\). Hence \(c(s)\le K/s^2\) for all \(s>0\), and

\[
\nu_a([0,T])\le e\,k_a(1/T)\le eKT^2.
\tag{6}
\]

Local weak compactness and a diagonal exhaustion produce \(\nu_*\). The same bound makes its mass near zero vanish quadratically. On any compact interval \(r\ge\delta>0\), the tails of \(E^p e^{-rE}\) are uniformly integrable under (6). Passing these Laplace integrals, including every fixed derivative, proves the stated local smooth convergence. For each fixed \(r>0\), the sharper bound

\[
k_a(r)\le \frac{A}{a^2\lfloor r/a\rfloor^2}
\]

holds once \(r/a\ge1\), and tends to \(A/r^2\). This proves (5) with the original inverse-square coefficient.

## Limit of the contact defect

Along any subsequence in (5), the same subsequence works for every real vector Schwartz function, and

\[
\boxed{
\mathcal Q_{a_j}(f)\longrightarrow
\mathcal E_k(f):=
\int_0^\infty k(r)\,\|f(\cdot+r)-f\|_{L^2}^2\,dr.
}
\tag{7}
\]

This is a continuous nonnegative quadratic form. The integral is finite: its squared difference is at most \(r^2\|f'\|_2^2\) near zero and at most \(4\|f\|_2^2\) at infinity. The kernel bound in (5) therefore suffices at both ends.

For a direct passage from the lattice, write

\[
H_{a,f}(an)=a\sum_k|f(a(k+n))-f(ak)|^2,
\qquad H_f(r)=\|f(\cdot+r)-f\|_2^2.
\]

On compact \(r\)-intervals, the sampled expression converges uniformly to \(H_f(r)\). Indeed, its Riemann-sum error is at most \(8a\|f\|_2\|f'\|_2\), by differentiating the squared difference and applying Cauchy–Schwarz. Equation (3) is exactly

\[
\mathcal Q_a(f)=a\sum_{n\ge1}k_a(an)H_{a,f}(an).
\tag{8}
\]

On \(\delta\le an\le M\), (5) and the uniform sampling estimate give convergence of this Riemann sum. The small-distance contribution is bounded by

\[
\sum_{1\le n\le\delta/a}C(n)
\sum_k|f(a(k+n))-f(ak)|^2
\le A\delta\|f'\|_2^2,
\tag{9}
\]

because the discrete squared difference is at most \(an^2\|f'\|_2^2\). For the large-distance part, put \(L_f=\|f\|_2^2+2\|f\|_2\|f'\|_2\). The sampling bound \(a\sum_k|f(ak)|^2\le L_f\), valid for \(a\le1\), gives, when \(a\le M/2\),

\[
\sum_{n>M/a}C(n)
\sum_k|f(a(k+n))-f(ak)|^2
\le \frac{8AL_f}{M}.
\tag{10}
\]

Letting \(\delta\downarrow0\) and \(M\uparrow\infty\) proves (7). In particular no unrecorded diagonal contribution can appear in this limit.

## Separated shape response

Let \(f,g\) be smooth compactly supported vector profiles with disjoint supports. Their raw covariance has no local term in (2). Polarizing (3) and passing (7) yields

\[
\boxed{
\operatorname{Cov}(Y_{a_j}(f),Y_{a_j}(g))
\longrightarrow
\int_{\mathbb R^2} f(x)\cdot g(y)\,k(|x-y|)\,dx\,dy.
}
\tag{11}
\]

For disjoint compact supports the distance is positive, so this integral is ordinary and absolutely convergent. The identity follows because the two same-point terms in the polarized difference vanish; the remaining two translated terms cover respectively \(x<y\) and \(x>y\). It has no extra factor of two.

This is the noncontact Hessian of the actual source logarithm, or equivalently the continuum limit of the exact separated vector projection of lattice shape ratios. It does not replace those ratios by logarithms: the Hessian interpretation uses the actual exponential source, and the separate finite-bulge ratio identity keeps its original meaning.

The separated kernel also retains the available longitudinal reflection positivity. For a scalar test \(f\) supported compactly inside \((0,\infty)\),

\[
\int_0^\infty\!\int_0^\infty
f(x)f(y)k(x+y)\,dx\,dy
=\int\left|\int_0^\infty f(x)e^{-Ex}\,dx\right|^2d\nu_*(E)\ge0.
\tag{12}
\]

This assertion concerns separated reflected tests; it does not assert that the contact-subtracted quadratic functional is a covariance on all real tests.

## Criterion for a full mesh limit

The following two conditions are equivalent:

* \(n^2C(n)\) has a limit \(\kappa\) as \(n\to\infty\).
* \(\mathcal Q_a(f)\) has a full limit as \(a\downarrow0\) for every real vector Schwartz function \(f\).

When either condition holds, \(0\le\kappa\le A\), all limiting kernels in (5) coincide, and

\[
k(r)=\frac{\kappa}{r^2},\qquad
\boxed{
\lim_{a\downarrow0}\mathcal Q_a(f)
=\pi\kappa\int_{\mathbb R}|\xi|\,|\widehat f(\xi)|^2\frac{d\xi}{2\pi}.
}
\tag{13}
\]

The Fourier convention is \(\widehat f(\xi)=\int e^{-i\xi x}f(x)\,dx\), with component norms summed. The constant follows from
\(\int_0^\infty(1-\cos(\xi r))r^{-2}dr=\pi|\xi|/2\).

For the forward implication, monotonicity squeezes \(c(r/a)\) between the two adjacent integer covariance values. Thus \(k_a(r)\to\kappa/r^2\), and (7) applies without extraction.

Conversely, if all quadratic forms converge, polarization and (11) show that every pair of subsequential kernels has the same integral against all pairs of smooth tests supported in disjoint intervals. Approximating point masses in two such intervals and using continuity forces those kernels to agree at every positive distance. Compactness (5) then gives full convergence of \(k_a\). The exact rescaling identity

\[
k_{sa}(r)=s^{-2}k_a(r/s),\qquad s>0,
\tag{14}
\]

forces the unique limit to satisfy \(k(sr)=s^{-2}k(r)\), hence to equal \(\kappa/r^2\). Taking \(a=1/n\) and \(r=1\) gives \(n^2C(n)\to\kappa\). This proves the equivalence and (13). No scale invariance of the actual Ising state was assumed; homogeneity here is a necessary consequence of a full limit at this chosen normalization.

## Zero limit and the spectral endpoint

For any one fixed nonzero real vector Schwartz profile \(f\),

\[
\boxed{
\mathcal Q_a(f)\longrightarrow0
\quad\Longleftrightarrow\quad
n^2C(n)\longrightarrow0.
}
\tag{15}
\]

The reverse implication follows from (13). For the forward implication, \(H_f(r)>0\) for every \(r>0\): otherwise a nonzero \(L^2\) function would be periodic. Its minimum on \([1,2]\) is therefore positive. Uniform sampling gives \(H_{1/N,f}(n/N)\ge c_f>0\) for \(N\le n\le2N\), once \(N\) is large. Monotonicity of \(C\) then gives

\[
\mathcal Q_{1/N}(f)
\ge c_f N^2 C(2N).
\]

Vanishing of the left side forces the desired limit along even integers; monotonicity supplies every integer. A zero limit for one such profile consequently gives a zero limit for every profile.

The unresolved second inverse-gap condition \(\sum_{n\ge1}nC(n)<\infty\) would imply the zero case of (15). Indeed, the tail sum on \([\lceil n/2\rceil,n]\) bounds a fixed positive multiple of \(n^2C(n)\). The converse is not a consequence of positivity or complete monotonicity. As an abstract spectral calibration, the measure

\[
d\nu(E)=\frac{E}{\log(e/E)}\mathbf1_{(0,e^{-1})}(E)\,dE
\tag{16}
\]

has \(n^2c(n)\to0\) by the substitution \(u=nE\) and dominated convergence, but \(c(n)\ge c/[n^2\log(en)]\) by restricting to \(1/n\le E\le2/n\). Thus \(\sum_n nc(n)=\infty\). This is a calibration of the spectral hypotheses, not a counterexample constructed in the actual signed Ising state.

## Controlled real source functional

The quadratic statement can be realized as a limit of actual source partition functions. Choose positive amplitudes \(t_a\) with \(t_a/a\to0\), and set

\[
\mathcal R_a(f)
=\frac1{t_a^2}\log\mu_\eta e^{t_aY_a(f)}
-\frac\chi2\sum_k|f(ak)|^2.
\tag{17}
\]

Then along every spectral subsequence in (5),

\[
\boxed{\mathcal R_{a_j}(f)\longrightarrow-\tfrac12\mathcal E_k(f).}
\tag{18}
\]

Convergence is uniform on compact real parameter sets within the span of any fixed finite family of profiles.

For the proof, write the actual source as the four-bond score with coefficients
\(d_a(k,\cdot)=bt_a(f_x(ak),f_x(ak),f_y(ak),-f_y(ak))\), in the notation of the joint theorem. Its squared norm is \(O_f(t_a^2/a)\), its maximum coefficient is \(O_f(t_a)\), and its weighted potential is \(O_f(t_a\log(e/a))\). The [finite-bundle remainder](../work/finite-bundle-response.md), valid also for outward directions, therefore gives

\[
\log\mu_\eta e^{t_aY_a(f)}
=\tfrac12t_a^2\operatorname{Var}Y_a(f)
+O_f(t_a^3/a).
\tag{19}
\]

After division by \(t_a^2\), the error vanishes under the stated condition, proving (18). These estimates are uniform for profiles in a fixed finite-dimensional compact set. Each source is an absolutely summable fixed-mesh coupling change, so the [bounded-tilt argument](../work/vector-joint-contact.md#actual-gibbs-law-for-a-schwartz-source) supplies its unique actual Gibbs law, even when some couplings point outward. No general infinite enhanced-line state is introduced.

The [symmetry improvement](symmetric-bundle-response.md), with its [independent written review](symmetric-bundle-response-review.md), enlarges (18) to every \(t_a\to0\), \(t_a\ne0\), satisfying

\[
|t_a|^{4/3}[1+\log(1/|t_a|)]^{2/3}=o(a).
\tag{20}
\]

The exact half-turn makes the baseline source law symmetric. The reviewed common-reference tensor modulus then bounds the error after division by \(t_a^2\) by
\(O_f(|t_a|^{4/3}[1+\log(1/|t_a|)]^{2/3}/a)\).
Condition (20) also makes the weighted potential vanish. Thus the stronger source window transfers precisely the same spectral subsequential limit; it does not identify its kernel. For example \(|t_a|=a^p\) is permitted for every fixed \(p>3/4\). Uniformity on finite-dimensional real compact sets is retained.

The separate [nonoverlapping-source theorem](separated-vector-source-response.md) removes individual source free energies by an actual partition-function ratio and bounds its mixed interaction by \(O(\varepsilon_a^2)\) whenever \(\varepsilon_a\log(e/a)\to0\). Its scaled interactions have real-parameter subsequential limits, but that larger amplitude window does not identify them with the baseline Hessian (11). The distinction between those nonlinear interactions and the controlled quadratic limit (18) remains explicit.

The subsequent [Hessian identification](nonoverlap-hessian-response.md) proves this identification in \(C^2_{\rm loc}\) for nonoverlapping pairs when \(\varepsilon_a\log(e/a)=o(\sqrt a)\), extending the kernel pairing to touching Schwartz supports. For two fixed nonzero nonnegative same-component profiles and nonzero source parameters, vanishing of the scaled mixed interaction is equivalent to \(n^2C(n)\to0\). These are actual two-source conclusions in that specified window; they neither select a spectral kernel nor enlarge the one-source contact-subtraction assertion (18).

## Meaning of the subtraction

A nonzero form \(\mathcal E_k\) makes the real limiting functional in (18) negative on some test. Consequently \(\exp[-\mathcal E_k(f)/2]\), interpreted as a real Laplace functional, cannot be the moment generating functional of a centered random distribution: its value would be less than one, contradicting Jensen's inequality. Its first derivative at zero is zero, so an unmentioned deterministic mean does not repair that issue. The formal characteristic-source continuation has the opposite sign in the exponent and likewise cannot be a characteristic functional when it exceeds one.

This is a sign constraint on this particular contact-subtracted source functional. The same quadratic form with the conventional characteristic sign can define a different Gaussian field, but that is not the real source limit (18). Separated reflection positivity (12) and a useful renormalized response therefore do not by themselves give an ordinary random-field interpretation.

The bounds do not prove that the set of subsequential kernels is a singleton, that any such kernel is nonzero, or that the actual tail is inverse square. In particular, a displacement-scale \(n^{-4}\) covariance would lie in the zero case of (15) at the present normalization. Resolving that stronger scale needs further contact and operator information. No shape Ward identification, positive critically normalized bulk fourth amplitude, or bulk-field limit follows here.

## Review

The established inputs are the actual vector spectral representation, its inverse-square bound and exact contact identity, the reviewed finite-bundle score theorem, and the separately reviewed symmetry improvement used in (20). The argument above adds the rescaled spectral compactness, the two spatial-tail passages, the full-mesh criterion, and the real-source realization. The independent [complete written review](vector-noncontact-response-review.md) passed equations (1)–(20), including the larger source window, normalization, endpoint calibration, and sign constraint. Its actual saved verdict was read in full. No numerical calculation, navigation edit, or commit was used.
