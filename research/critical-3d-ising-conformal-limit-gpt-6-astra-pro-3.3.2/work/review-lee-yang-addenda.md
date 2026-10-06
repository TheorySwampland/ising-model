# Independent audit of the sharp tail and squared-mass addenda

Reviewed 2026-10-06. This supplements the complete earlier review of [lee-yang-coordinates.md](lee-yang-coordinates.md). The document read for this addendum has SHA-256 `74530155f5a8d24f5fcb2a344d274d04bf0aff59c0be635b42ba74ab2a0503b4`.

## Verdict

The sharper \(1/(32J)\) finite-root approximation, the equivalence between scalar convergence and \(\ell^1\) convergence of squared root masses, the global entire-function comparison, and the squared-mass speed identity all pass independent mathematical review. Their constants are correct. None presumes that an arbitrary abstract parameter sequence is the moment generating function of a probability law.

## 1. Sharp squared-tail bound

Let \(p_1\ge p_2\ge\cdots\ge0\), \(\sum_jp_j\le1\), and \(J\ge1\). Put \(x=p_{J+1}\). The first \(J\) coordinates contribute at least \(Jx\), so
\[
\sum_{j>J}p_j^2
\le x\sum_{j>J}p_j
\le x(1-Jx)
\le\frac1{4J}.
\]
The final inequality is the elementary maximum of the quadratic on the real line. Its maximizing value \(x=1/(2J)\) lies in the permitted range \(x\le1/(J+1)\) for every \(J\ge1\).

For the sequence with \(2J\) coordinates equal to \(1/(2J)\) and all other coordinates zero, equality holds. This proves the sharpness claim in the abstract parameter space. That parameter sequence need not define an actual Ising scalar law.

Combining this estimate with the previously checked factor-replacement inequality gives
\[
|M_p(z)-T_J(p;z)|
\le\frac{|z|^4}{8}e^{|z|^2/2}\sum_{j>J}p_j^2
\le\frac{|z|^4e^{|z|^2/2}}{32J}.
\]
The restriction \(J\ge1\) is necessary for the displayed denominator; the earlier unsharpened formula covers \(J=0\) if that case is desired.

## 2. Squared masses give compact \(\ell^1\) coordinates

Define
\[
d_\square(p,q)=\sum_j|p_j^2-q_j^2|.
\]
It is finite because both squared sums are at most one. It is a metric on nonnegative ordered parameter sequences: vanishing of the distance forces equality of every square, hence of every coordinate.

If \(p^{(n)}\to p\) coordinatewise, the head of the squared sequence converges in \(\ell^1\) for every fixed head length \(J\). The two squared tails are uniformly at most \(1/(4J)\). Therefore
\[
\limsup_n d_\square(p^{(n)},p)\le\frac1{2J},
\]
and sending \(J\to\infty\) proves \(\ell^1\) convergence. Conversely, \(\ell^1\) convergence of the squared sequences gives convergence of each square; continuity of the nonnegative square root gives coordinate convergence.

Thus the compact coordinate topology previously used in the scalar law theorem agrees with this metric topology. This does not assert \(\ell^1\) convergence of the unsquared masses, which may lose mass to the Gaussian factor.

## 3. Global entire-function comparison

Let
\[
p_j(s)=(1-s)p_j+sq_j,\qquad
g(s)=1-\sum_jp_j(s),\qquad 0\le s\le1.
\]
The path stays in the abstract parameter space. In particular \(g(s)\ge0\), and
\[
\sum_j|q_j-p_j|\le2.
\]
This last summability justifies differentiating the product and Gaussian exponential uniformly on complex compact sets. It also makes \(g'(s)=-\sum_j(q_j-p_j)\) legitimate.

Writing \(\delta_j=q_j-p_j\), cancellation of the variance derivative gives
\[
\partial_sM_{p(s)}(z)
=-\frac{z^4}{4}
\sum_j\delta_jp_j(s)e^{g(s)z^2/2}
\prod_{i\ne j}(1+p_i(s)z^2/2).
\]
There is no division by an entire function, so this identity holds at its zeros as well.

The absolute value of the exponential and the deleted product is at most \(e^{|z|^2/2}\). Integration in \(s\), followed by Tonelli for the nonnegative bound, gives
\[
|M_p(z)-M_q(z)|
\le\frac{|z|^4}{4}e^{|z|^2/2}
\sum_j|\delta_j|\int_0^1p_j(s)\,ds
=\frac{|z|^4}{8}e^{|z|^2/2}
\sum_j|p_j^2-q_j^2|.
\]
The \(1/8\) constant in the addendum is therefore correct. Intermediate probability laws are neither required nor asserted.

A useful direct metric consequence is also valid:
\[
W_1(\nu_p,\nu_q)\le d_\square(p,q).
\tag{A}
\]
Indeed, for any one-Lipschitz \(h\) on \([0,1]\) with \(h(0)=0\), and \(x\ge y\ge0\),
\[
|xh(x)-yh(y)|
\le(x-y)|h(x)|+y|h(x)-h(y)|
\le x^2-y^2.
\]
Pair the ordered coordinates, sum, and use Wasserstein duality. Equation (A) need not be an equality: \(p=(1/2,1/2)\), \(q=(3/4,1/4)\) give \(W_1=1/4\) and \(d_\square=1/2\). The constant one is sharp, for example when \(q\) has no positive coordinates.

## 4. Source-path speed

For an actual nonnegative-source Ising path, the independently checked derivative identity is
\[
\dot p_j=2p_j(\ell_j-k).
\]
Therefore
\[
\sum_j|\partial_t(p_j^2)|
=4\sum_jp_j^2|\ell_j-k|.
\]
The local common-support source-response bound dominates these derivatives uniformly in the root index. Together with the squared-tail bound it justifies differentiation as an \(\ell^1\)-valued path on compact time intervals, not just coordinate by coordinate.

The quadratic root budget is consequently exactly one quarter of the \(\ell^1\) speed of the squared masses. Integrating and applying the entire-function estimate recovers
\[
|M_{t_2}(z)-M_{t_1}(z)|
\le \frac{|z|^4}{2}e^{|z|^2/2}
\int_{t_1}^{t_2}\sum_jp_j^2|\ell_j-k|\,dt.
\]
This is consistent with the earlier direct response bound and with the Wasserstein speed estimate. Absolute integrability remains a sufficient condition, not a necessary condition for convergence.

## 5. Reproducible finite checks

The accompanying standard-library script is [the check script](../checks/check_research_identities.py); its machine-readable result is [the finite-check report](../output/research-identities.json). Run
```bash
uv run --offline python checks/check_research_identities.py
```

The completed run reports **52,269 checks, zero failures**:

* 19,078 exact rational checks using `fractions.Fraction`;
* 33,191 binary64 checks of sampled analytic identities and inequalities.

The exact checks compare direct spin enumeration with an independently implemented current-parity enumeration on a three-site chain, a triangle, and a square with one diagonal. They cover overlapping source/parity sets and repeated factorial orders, positive bond perturbations that increase or decrease couplings, mixed fourth cumulants, the Binder reconstruction identity and its exact bias, sharp squared-tail equality cases, and finite spectral transport.

A separate current computation directly sums nonnegative integer currents up to multiplicity 22 on each chain edge. The omitted factorial tails are bounded by explicit exponential-series majorants. Its largest floating-point discrepancy from the parity-toggle formula is \(5.6\times10^{-17}\).

For the chain with \(J=\log(3)/2\), exact spin enumeration gives
\[
F(\theta)=\frac{9\cos(3\theta)+7\cos\theta}{16},\quad
V=\frac{11}{2},\quad \mathbb ES^4=46,\quad
\mathcal B=\frac{179}{121}.
\]
The positive root families are
\[
\theta_0+k\pi,\quad \frac\pi2+k\pi,\quad
\pi-\theta_0+k\pi,\qquad
\theta_0=\arccos(\sqrt5/3).
\]
At the first and third families the exact source-response vector is
\((3/10,2/5,3/10)\); at the middle family it is
\((2/5,1/5,2/5)\). Their total root masses are \(9/11\) and \(2/11\), respectively, reproducing the spatial barycenter \(Gw/V\).

The sampled chain tests check the sharp \(1/(32J)\) entire bound, the edge inequality, the pinned-amplitude lower bounds, and implicit root derivatives under both increasing and nonmonotone source directions. Central Richardson differences agree with the root-velocity formula to about \(4.2\times10^{-11}\), and with normalized root-mass derivatives to about \(4.2\times10^{-12}\).

The infinite root series is numerically truncated after 1,800 explicit periods, or 5,400 roots. Its omitted inverse-fourth mass is bounded above by \(2.34\times10^{-13}\). Product-source derivatives agree with direct spin enumeration within that propagated tail allowance and floating-point tolerance. Separate tests evaluate the entire derivative identity directly at simple imaginary zeros, using the deleted-factor derivative rather than dividing by a zero-valued mgf.

The abstract-coordinate tests include parameters that are deliberately not asserted to be probability laws, since the audited inequalities are analytic statements on the larger compact space. All exact and numerical categories, thresholds, tail allowances, and maximum residuals are recorded in the JSON.

These are finite regression checks. They support the algebraic implementation and provide reproducible examples; they do not prove any infinite-volume theorem, critical exponent, persistent non-Gaussian anchor, full scaling limit, or conformal covariance.

