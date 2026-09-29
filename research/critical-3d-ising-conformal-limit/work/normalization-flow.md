# Normalization and dilation flow

Status: rigorous deductions and conditional reductions, not a proof of uniqueness for the three-dimensional Ising model. Written 2026-09-29.

The [compactness theorem](compactness-route.md) supplies nonzero subsequential limits after normalization by one smeared variance. This note sharpens the next step: uniqueness of that normalized limit forces a regularly varying normalization and a scaling exponent, but it does not force a constant amplitude. It also reduces full convergence to convergence on two incommensurate geometric mesh sequences.

The later [strict susceptibility growth](susceptibility-growth-refinement.md) improves the preliminary upper bound on \(b(a)\) below to \(o(a^{13/6})\), without changing this note's regular-variation exponent interval. The compact dilation-invariant family used here also yields the [equivalence between contact exclusion, white-noise exclusion, and eventual strict susceptibility doubling](contact-white-noise-criterion.md); those equivalent conditions remain unproved.

## Setup

Use the exact critical free state from [the problem](../input/problem.md). Fix a nonnegative smooth radial function \(\psi\) which is nonincreasing in radius, equals one on a ball containing \([0,1]^3\), and has compact support. Define

\[
V(a)=\mathbb E\left[\sum_x\sigma_x\psi(ax)\right]^2,
\quad b(a)=V(a)^{-1/2},
\quad X_a(f)=b(a)\sum_x\sigma_x f(ax),
\quad\mu_a=\operatorname{Law}(X_a).
\tag{1}
\]

The radial monotonicity is convenient, not an extra model assumption. It makes \(V(a)\) nonincreasing and \(b(a)\) nondecreasing in \(a\), by positivity of every covariance entry. Both are continuous and strictly positive on \((0,\infty)\); locally only finitely many lattice sites enter \(V(a)\).

The preceding compactness theorem gives tightness in strong \(\mathcal S'\), a uniform Schwartz norm bound on all moments, and convergence of all mixed moments along every convergent law subsequence. Every limit has \(\mathbb E X(\psi)^2=1\). Put \(f_\lambda(x)=f(x/\lambda)\). Exact identities, valid before taking any limit, are

\[
X_a(f_\lambda)=r_a(\lambda)X_{a/\lambda}(f),
\qquad r_a(\lambda)=\frac{b(a)}{b(a/\lambda)},
\qquad r_a(\lambda)^2=\mathbb E X_a(\psi_\lambda)^2.
\tag{2}
\]

The separate [finite-scale susceptibility argument](susceptibility-bound.md) supplies unconditional bounds

\[
c_\psi a^{5/2}\le b(a)\le C_\psi a^{13/6},
\qquad V(a)\asymp a^{-3}\chi_{\lfloor1/a\rfloor},
\quad\chi_N=\sum_{|x|_\infty\le N}G(x).
\tag{2a}
\]

These bounds hold at all sufficiently small meshes. They neither imply ratio convergence nor replace the stronger conditional exponent restriction below.

## Positivity at every scale

A nonzero random distribution need not have positive variance on every nonzero test. Thus positivity of the limiting \(\psi_\lambda\) variance must be proved rather than assumed.

The uniform envelope second-moment bound gives, for every compact interval \(J\subset(0,\infty)\),

\[
\sup_{a\text{ small},\,\lambda\in J}r_a(\lambda)^2<\infty.
\]

Apply the same bound to \(\psi_{1/\lambda}\) at mesh \(a/\lambda\). The reciprocal identity

\[
r_a(\lambda)r_{a/\lambda}(1/\lambda)=1
\tag{3}
\]

gives a uniform positive lower bound as well. Consequently constants \(0<c_J<C_J<\infty\) satisfy

\[
c_J\le r_a(\lambda)\le C_J\quad(\lambda\in J,\ a\text{ sufficiently small}).
\tag{4}
\]

Every subsequential limit therefore has strictly positive \(\psi_\lambda\) variance, uniformly for \(\lambda\) in compact intervals. This argument uses neither a conjectured power law nor uniqueness.

## Ratio limit and regular variation

Assume first only the following covariance information:

\[
\mathbb E X_a(\psi_\lambda)^2\text{ has a limit as }a\downarrow0
\quad\text{for every }\lambda>0.
\tag{5}
\]

Full law convergence implies (5), because law convergence implies moment convergence for these fields. Unique subsequential laws also imply full convergence by the established tightness. In fact, a unique subsequential covariance is already enough for (5).

By (2)–(4), the limit \(r(\lambda)=\lim_a r_a(\lambda)\) exists and is finite and positive. The exact cocycle identity

\[
r_a(\lambda\rho)=r_a(\lambda)r_{a/\lambda}(\rho)
\tag{6}
\]

implies \(r(\lambda\rho)=r(\lambda)r(\rho)\). The uniform covariance norm bound and the continuity of \(\lambda\mapsto\psi_\lambda\) in Schwartz space show that the variances in (5) are equicontinuous on compact \(\lambda\)-intervals. Thus \(r\) is continuous, and convergence to \(r\) is uniform there. Alternatively, the chosen radial \(\psi\) makes \(r\) monotone, which also excludes discontinuous solutions of the multiplicative equation.

It follows that a real \(\kappa\) exists with

\[
r(\lambda)=\lambda^\kappa,
\qquad
b(a)=a^\kappa\ell(1/a),
\qquad
\frac{\ell(\lambda L)}{\ell(L)}\longrightarrow1
\quad(L\to\infty).
\tag{7}
\]

Here \(\ell(L)=L^\kappa b(1/L)\) is positive and slowly varying; (7) follows directly from the ratio identity, rather than from an assumed power-law ansatz. The elementary continuous multiplicative-function argument is to set \(u(t)=\log r(e^t)\), observe additivity, and use continuity to obtain \(u(t)=\kappa t\).

In fact, only **two scalar variance limits** are needed in (5): those for \(\lambda=2\) and \(\lambda=3\). Their finite positive ratio limits propagate through (3) and (6) to every \(\lambda\) in the dense multiplicative subgroup \(\{2^m3^n:m,n\in\mathbb Z\}\). Uniform equicontinuity and the positive lower bound (4) extend these limits uniquely and continuously to all \(\lambda>0\); finite nets from the dense subgroup show uniform convergence on compact intervals. The extension is multiplicative, hence again (7). Any two scales with irrational logarithmic ratio work. This is a scalar normalization criterion, not a uniqueness criterion for the law.

For later estimates, no unproved regular-variation theorem is necessary. Uniform convergence of ratios on \([1,2]\), followed by dyadic iteration, gives for each \(\epsilon>0\)

\[
c_\epsilon L^{-\epsilon}\le\ell(L)\le C_\epsilon L^\epsilon
\quad(L\text{ sufficiently large}),
\tag{8}
\]

and the corresponding relative bound

\[
\frac{\ell(u)}{\ell(v)}
\le C_\epsilon\max\{(u/v)^\epsilon,(v/u)^\epsilon\}
\quad(u,v\text{ sufficiently large}).
\tag{9}
\]

To check (9), place \(u/v\) between consecutive powers of two; each dyadic step changes \(\ell\) by a factor between \(2^{-\epsilon}\) and \(2^\epsilon\), and the last factor lies in \([1,2]\). Finite initial scales are absorbed into the constant.

If the full law converges to \(X\), (2) now proves joint scale covariance

\[
\bigl(X((f_j)_\lambda)\bigr)_j
\overset{\mathrm{law}}=
\lambda^\kappa\bigl(X(f_j)\bigr)_j.
\tag{10}
\]

The field dimension is \(\Delta=3-\kappa\). If only the full covariance converges, its analogous scaling identity still follows. Ratio convergence alone does not make each possible higher-order limiting law scale invariant.

## Exponent bound from the exact lattice

Three established inputs are used here: the critical infrared bound \(G(x)\le C(1+|x|)^{-1}\); MMS monotonicity and comparison \(q(|x|_1)\le G(x)\le q(|x|_\infty)\), where \(q(n)=G(ne_1)\); and critical bubble divergence \(\sum_xG(x)^2=\infty\). These statements for the prescribed free state are available in [Duminil-Copin–Panis, equation (1.6), footnote 1, and Theorem 1.8](https://arxiv.org/html/2404.05700v2). The deductions below do not assume existence of the lattice exponent \(\eta\).

The support of \(\psi(x/n)\) contains \(O(n^3)\) sites and has diameter \(O(n)\). Summing the infrared bound over displacements gives

\[
V(1/n)\le Cn^3\sum_{|z|\le Cn}(1+|z|)^{-1}\le C'n^5.
\]

Thus \(b(1/n)\ge c n^{-5/2}\). Equations (7)–(8) force \(\kappa\le5/2\).

For the other direction, restrict \(V(1/n)\) to pairs in a sufficiently small cube inside the plateau of \(\psi\), so their \(\ell^1\) separation is at most \(n\). There are at least \(c n^6\) such pairs and MMS gives

\[
1=b(1/n)^2V(1/n)\ge c b(1/n)^2n^6q(n).
\]

Consequently

\[
q(n)\le Cn^{2\kappa-6}\ell(n)^{-2}.
\tag{11}
\]

If \(\kappa<9/4\), choose \(\epsilon>0\) with \(2\kappa-6+2\epsilon<-3/2\). Equations (8), (11), and MMS make \(\sum_xG(x)^2\) finite, contradicting the bubble theorem. Therefore the ratio-limit hypothesis (5) alone implies

\[
\boxed{\frac94\le\kappa\le\frac52,\qquad
\frac12\le\Delta\le\frac34.}
\tag{12}
\]

These bounds retain both endpoints. They do not prove the strict inequality \(\Delta>1/2\) required by the target.

At \(\kappa=5/2\), the infrared estimate gives the additional restriction \(\ell(n)\ge c>0\). At \(\kappa=9/4\), there is a complementary endpoint restriction \(\ell(n)\le C<\infty\). To prove the latter, use the critical two-point lower bound in [Duminil-Copin–Panis, Theorem 1.3, equation (1.13)](https://arxiv.org/html/2404.05700v2):

\[
q(n)\ge\frac{c}{\chi_{4n}+n\sum_{k\le4n}(k+2)q(k)},
\qquad\chi_R=\sum_{|x|_\infty\le R}G(x).
\tag{13}
\]

When \(\kappa=9/4\), (11) reads \(q(k)\le Ck^{-3/2}\ell(k)^{-2}\). MMS, shell counting, and the relative bound (9), with sufficiently small \(\epsilon\), bound each term in the denominator of (13) by \(Cn^{3/2}\ell(n)^{-2}\). Explicitly, the two sums reduce to \(\sum_{k\le4n}k^{1/2}\ell(k)^{-2}\) and \(n\sum_{k\le4n}k^{-1/2}\ell(k)^{-2}\); finitely many small \(k\) terms are absorbed using (8). Therefore \(q(n)\ge c n^{-3/2}\ell(n)^2\). Comparing with (11) yields \(\ell(n)^4\le C\). Neither endpoint restriction proves convergence of \(\ell\).

## Lattice exponent from covariance uniqueness

Assume now that the full normalized covariance converges, a hypothesis weaker than full law convergence. Its nonzero limit \(Q\) is translation invariant by the compactness theorem and homogeneous by (7). Write its kernel as \(K(x-y)\). Its distributional degree is \(-2\Delta\), where (12) gives \(2\Delta\in[1,3/2]\).

The covariance cannot be supported only at coincident points. Otherwise \(K\) would be supported at zero and would be a finite linear combination of derivatives of \(\delta_0\), whose degrees are \(-3-|\alpha|\). None agrees with \(-2\Delta\). Homogeneity would therefore force \(K=0\), contradicting \(Q(\psi,\psi)=1\).

It follows that some separated nonnegative compact smooth tests \(f,g\) have \(Q(f,g)>0\). Indeed, tensor-product tests detect a nonzero restriction away from the diagonal; splitting signed tests into differences of nonnegative compact smooth tests and using nonnegative lattice covariances gives a positive pair. Localize their supports around distinct points, use a signed coordinate permutation to select a nonzero separation coordinate, and dilate them so that their first-coordinate separation is at least one. Positivity survives the scaling identity.

For these tests, every contributing lattice displacement at mesh \(1/n\) has \(\ell^\infty\) length at least \(n\), and each weighted lattice sum is \(O(n^3)\). Therefore

\[
0<\tfrac12Q(f,g)
\le\mathbb E X_{1/n}(f)X_{1/n}(g)
\le Cb(1/n)^2n^6q(n)
\]

for all large \(n\). Together with (11), this proves

\[
q(n)\asymp n^{-2\Delta}\ell(n)^{-2},
\qquad
G(x)\asymp |x|^{-2\Delta}\ell(|x|)^{-2}\quad(|x|\to\infty).
\tag{14}
\]

MMS and slow variation at fixed factors justify the second comparison. Thus covariance uniqueness alone already forces the logarithmic lattice exponent

\[
\eta=2\Delta-1=5-2\kappa\in[0,1/2].
\tag{15}
\]

This is a consequence of uniqueness, not a proof that uniqueness or \(\eta\) exists. Equation (14) is comparison up to constants, not a direction-independent asymptotic amplitude or a smooth continuum kernel.

The exponent is also independent of the particular nonnegative normalization bump. For any other compact smooth \(\varphi\ge0\) with a positive plateau, the one-test block comparison in both directions gives \(0<Q(\varphi,\varphi)<\infty\). Its normalizer \(b_\varphi(a)\) satisfies \(b_\varphi(a)/b(a)\to Q(\varphi,\varphi)^{-1/2}\), so it has the same \(\kappa\), with \(\ell\) changed by an asymptotically constant factor.

## Constant-amplitude obstruction

Suppose the variance-normalized law converges fully. For the only possible matching power \(a^\kappa\), the target-type field equals

\[
c a^\kappa\sum_x\sigma_x f(ax)
=\frac{c}{\ell(1/a)}X_a(f).
\tag{16}
\]

It has a full nonzero finite limiting law if and only if

\[
\ell(L)\longrightarrow\ell_\infty\in(0,\infty).
\tag{17}
\]

Sufficiency is Slutsky's theorem. For necessity, law convergence implies moment convergence by the Ising compactness argument. The variance at \(\psi\) in (16) is exactly \(c^2/\ell(1/a)^2\). Its limiting value must be finite; if it were zero, the one-test block bound would make the entire limiting field zero. Thus it is strictly positive, forcing (17).

In particular, \(\ell\to\infty\) makes the pure-power field vanish, while \(\ell\to0\) makes it fail tightness. Distinct finite positive accumulation values produce differently scaled subsequential laws, distinguished by their \(\psi\) variances. Any different pure power \(a^s\), \(s\ne\kappa\), gives zero for \(s>\kappa\) and fails tightness for \(s<\kappa\), by (8) and the same variance argument.

Regular variation permits, for example, \(\ell(L)=(\log L)^\gamma\), or bounded nonconvergent factors such as \(\exp(\epsilon\sin(\log\log L))\), at large \(L\). These formulas illustrate what ratio limits alone leave open; they are not asserted asymptotics for Ising. An independent [Gaussian countercheck](normalization-countercheck.md) examines this obstruction while preserving several structural inequalities.

A concrete stronger estimate would remove it. Fix \(\lambda>1\), set \(a_n=\lambda^{-n}\), and define the measurable scale error

\[
e_n=\log r_{a_n}(\lambda)-\kappa\log\lambda.
\]

Then

\[
\log\ell(\lambda^n)=\log\ell(1)-\sum_{j=0}^{n-1}e_j.
\tag{18}
\]

Uniform slow variation on \([1,\lambda]\) shows that (17) is equivalent to convergence of the scalar series \(\sum_j e_j\) to a finite real number. Absolute summability is a useful sufficient condition; for example \(|e_n|\le Cn^{-1-\epsilon}\) would suffice. Mere \(e_n\to0\), which is all regular variation gives, does not suffice. This identifies a quantitative normalization estimate beyond proving a fixed limiting shape.

## Exact normalized flow

Let \(\mathcal K\) be the set of all subsequential laws of \(X_a\) as \(a\downarrow0\). It is nonempty and compact. On a law \(\mu\) in this set, define normalized dilation by

\[
\mathcal R_\lambda\mu
=\operatorname{Law}_\mu\left[
f\longmapsto\frac{X(f_\lambda)}{\sqrt{\mathbb E_\mu X(\psi_\lambda)^2}}
\right].
\tag{19}
\]

The denominator is uniformly positive on \(\mathcal K\) by (4). The same definition applies to every \(\mu_a\) and to the tight closure of a sufficiently small-mesh tail, where the same bounds keep the denominator positive. The exact lattice relation is

\[
\mathcal R_\lambda\mu_a=\mu_{a/\lambda}.
\tag{20}
\]

The maps \(\mathcal R_\lambda\) form a continuous multiplicative group on \(\mathcal K\). Normalizing twice cancels the intermediate variance, so \(\mathcal R_\lambda\mathcal R_\rho=\mathcal R_{\lambda\rho}\); the inverse is \(\mathcal R_{1/\lambda}\). Joint continuity holds on the indicated tight closure, including sequences of lattice laws converging to a limiting law: if \(\mu_j\to\mu\) and \(\lambda_j\to\lambda>0\), then the denominators converge by uniform integrability and Schwartz continuity of the tests; characteristic functionals at the resulting varying tests converge by the same uniform covariance seminorm. Equation (20) then shows that \(\mathcal K\) is invariant in both directions.

The set \(\mathcal K\) is also connected. For clarity about topology, fix a countable dense rational subspace of Schwartz tests and metrize these equicontinuous laws by a weighted sum of differences of their characteristic functionals on that subspace. On the tight closure this metric gives exactly law convergence, by the common equicontinuity and the Schwartz-space Lévy theorem. Each \(a\mapsto\mu_a\) is continuous in this topology: at any positive mesh the lattice sums converge uniformly over spin configurations for each Schwartz test, and \(b(a)\) is continuous. The closure of each tail \(\{\mu_a:0<a<\epsilon\}\) is compact and connected. Their nested intersection is \(\mathcal K\), hence connected.

Consequently a finite or totally disconnected \(\mathcal K\) would be a singleton. No such discreteness, contraction, or strict monotone functional is currently established here. A connected invariant set can still contain a periodic orbit or a continuum of fixed laws. Identifying a fixed point by itself does not prove attraction of the lattice family.

## Two geometric sequences suffice

There is nevertheless a concrete convergence reduction, using the exact flow rather than an assumed exponent.

**Proposition.** If both \(\mu_{2^{-n}}\) and \(\mu_{3^{-n}}\) converge as \(n\to\infty\), then \(\mu_a\) converges as \(a\downarrow0\). Their limiting laws need not be assumed equal.

More generally, the assertion holds for any \(\lambda,\rho>1\) with \(\log\rho/\log\lambda\) irrational.

To prove it, first suppose \(\mu_{\lambda^{-n}}\to\mu\). Equation (20) and continuity give \(\mathcal R_\lambda\mu=\mu\). For every small mesh write

\[
a=\lambda^{-n}/t,\qquad1\le t\le\lambda.
\]

Along any sequence of such meshes, pass to a subsequence with \(t\to t_*\). Joint continuity gives \(\mu_a\to\mathcal R_{t_*}\mu\). Conversely every such phase occurs. Therefore

\[
\mathcal K=\{\mathcal R_t\mu:1\le t\le\lambda\}.
\tag{21}
\]

One geometric sequence thus leaves at most a periodic orbit of logarithmic scale phases, not arbitrary unrelated accumulation laws. If \(\mu_{\rho^{-m}}\) also converges to \(\nu\), write

\[
n_m=\left\lfloor\frac{m\log\rho}{\log\lambda}\right\rfloor,
\qquad t_m=\frac{\rho^m}{\lambda^{n_m}}\in[1,\lambda).
\]

The fractional parts of \(m\log\rho/\log\lambda\) are dense in \([0,1]\), so the \(t_m\) have every phase as an accumulation value. But

\[
\mu_{\rho^{-m}}=\mathcal R_{t_m}\mu_{\lambda^{-n_m}}
\]

and the left side has one limit. Hence every point of the orbit in (21) equals \(\nu\), so \(\mathcal K\) is a singleton. In particular, \(\mu=\nu\) and full convergence follows.

Equivalently, after proving convergence on one geometric sequence, it suffices to prove that its limit is fixed under one additional dilation with irrational logarithmic ratio. Discrete-scale invariance at the first scale is automatic; continuous-scale invariance is the substantive remaining step.

## Research consequence

The deductions isolate three distinct jobs. Shape convergence may be attacked on two geometric mesh sequences, with the exact flow upgrading success to the full limit. Even unique covariance would force a regular-variation exponent and the logarithmic lattice exponent in (15). A separate summable scale-error estimate such as (18) is needed to obtain the target's constant-times-power normalization. None of these steps supplies arbitrary rotation invariance, non-Gaussianity, or special conformal covariance.

Two independent agents checked the main deductions. One verified the ratio positivity, exponent restriction, endpoint refinement, and separated-covariance implication. Another read the complete note and verified the two-scale scalar criterion, the continuous flow and its domain, the geometric-sequence theorem, and the constant-amplitude equivalence against the exact lattice inputs. The argument establishes no model-specific attraction or convergence assertion beyond its stated hypotheses.
