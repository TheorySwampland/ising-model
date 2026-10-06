# Signed cumulant response: an exact current formula and the remaining Gaussian-dilation comparison

Research continuation from published `3.3.2` head `902ef0a`.
Author: `full_sequence`. Date: 2026-10-06.

The state throughout the native statements is the prescribed critical
free nearest-neighbor Ising state on \(\mathbb Z^3\). The first
identities hold on any finite connected ferromagnetic graph at positive
coupling and zero external field. Finite-graph calculations are passed
through free boxes using bounded spin coefficients. No uniqueness of a
spin-field tangent, exponent, pure-power amplitude, or continuum
equation is assumed.

The purpose is to replace unstable individual zero velocities by an
exact response formula for a stable normalized cumulant, and then test
whether its current interpretation supplies a sign. It does not supply
a universal sign: a two-spin source in the prescribed state gives both
directions. For an actual fixed Gaussian probe, a further translation
reduction identifies a more specific unresolved comparison between
relative endpoint spreads. These statements distinguish an obstruction
to a general monotonicity argument from the still-open special
macroscopic dilation question.

## 1. Four-point switching, including coincident labels

For a finite graph, give a current \(n\) weight

\[
\omega(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
Z_A=\sum_{\partial n=A}\omega(n),\qquad
g(A)=\frac{Z_A}{Z_\varnothing}.
\tag{1.1}
\]

The high-temperature expansion of the spin Boltzmann weight proves
\(g(A)=\mathbb E\prod_{x\in A}\sigma_x\). Repeated spin
indices are reduced modulo two. Thus a pair \(aa\) means the empty
source set and \(g(aa)=1\). Write \(g(ab)=\mathbb E\sigma_a\sigma_b\).

Here is the finite counting form of switching that is sufficient below.
Fix the sum \(N=n_1+n_2\) and distinguish all \(N_e\) copies of
each edge. Choosing the first current is coloring some copies red.
The boundary map over \(\mathbb F_2\) has an image consisting of
the vertex subsets that meet each connected component in even
cardinality. Every nonempty fiber has the same size, since it is a
translate of the kernel. The product-current weight for a red coloring
has common factor \(\prod_e J_e^{N_e}/N_e!\); the binomial factors
count the distinguishable colorings. It follows that a prescribed red
boundary can be switched to another feasible one without changing the
total weight at fixed \(N\).

For a pair \(cd\), feasibility means \(c\leftrightarrow d\)
in the support of \(N\), with a vertex always connected to itself.
Let \(A\) be the parity source set of four labels \(a,b,c,d\).
Switching the three pair products into currents with sources
\((A,\varnothing)\) gives

\[
g(ab)g(cd)=g(A)\,
\mathbb P^{A,\varnothing}(c\leftrightarrow d),
\tag{1.2}
\]

and the two corresponding other pairings. These identities are valid
with coincident labels.

Every component of a current with boundary \(A\) contains an even
number of the four labels **counted with multiplicity**. The partition
of the labels into connected components therefore has either one block
of four or two blocks of two. Consequently, pointwise on such a total
current,

\[
\mathbf1_{c\leftrightarrow d}
 +\mathbf1_{b\leftrightarrow d}
 +\mathbf1_{b\leftrightarrow c}
=1+2\mathbf1_{a,b,c,d\text{ all connected}}.
\tag{1.3}
\]

This also explains directly why no exceptional diagonal terms are
needed. Define the four-point Ursell coefficient

\[
U_4(a,b,c,d)=g(A)-g(ab)g(cd)-g(ac)g(bd)-g(ad)g(bc).
\]

Equations (1.2)--(1.3) give

\[
U_4=-2g(A)\,
\mathbb P^{A,\varnothing}(a,b,c,d\text{ all connected}).
\tag{1.4}
\]

Apply the same switching with the all-connected event inserted. Its
feasibility indicator is one. Under currents with sources \((ab,cd)\),
each designated pair is connected in its own current; this includes
coincident pairs by convention. Thus all four labels are connected
exactly when \(a\leftrightarrow c\) in the union. We obtain

\[
\boxed{
U_4(a,b,c,d)
=-2g(ab)g(cd)\,
\mathbb P^{ab,cd}(a\leftrightarrow c).
}
\tag{1.5}
\]

In particular \(K_4:=-U_4\) is nonnegative and at most
\(2g(ab)g(cd)\le2\), and \(K_4(a,a,a,a)=2\).

**Source and infinite-volume scope.** The finite switching identity and
the four-point representation appear, with the same zero-field
assumptions, in Aizenman--Duminil-Copin,
[*Marginal triviality of the scaling limits of critical 4D Ising and
\(\phi^4_4\) models*, arXiv:1912.07973v4, §§3.1--3.2](https://arxiv.org/html/1912.07973v4).
Only the dimension-independent finite-current identities are used here;
their proof has been given above. Neither that paper's four-dimensional
triviality theorem nor a limit of a nonlocal current event is used.

For the free infinite state, all spin coefficients in (1.5) have their
free-box limits. Since every pair correlation is positive, the numbers

\[
r(a,b,c,d)=\frac{K_4(a,b,c,d)}{2G(a-b)G(c-d)}\in[0,1]
\tag{1.6}
\]

are the limits of the finite-box connection probabilities. Every
identity below can use this limiting endpoint kernel. This passage does
not identify a nonlocal event by local weak convergence of currents.

## 2. The Binder deficit is an endpoint connection probability

Let \(w_x\ge0\) have finite nonempty support, and put

\[
S_w=\sum_xw_x\sigma_x,\qquad
V_w=\mathbb E S_w^2>0,\qquad
\mathcal B(w)=3-\frac{\mathbb E S_w^4}{V_w^2}.
\tag{2.1}
\]

Sample an ordered pair from

\[
\mathsf P_w(x,y)=\frac{w_xw_yG(x-y)}{V_w}.
\tag{2.2}
\]

Take two such pairs independently. In a finite box, sample their two
source currents and let \(I\) be the connection event in (1.5).
In the infinite state, equivalently give \(I\), conditional on the
four endpoints, Bernoulli probability \(r\) from (1.6). Denote this
joint endpoint-and-indicator law by \(\mathsf Q_w\).

Summing (1.5) against \(w_aw_bw_cw_d\) proves exactly

\[
\boxed{\mathcal B(w)=2\mathsf Q_w(I).}
\tag{2.3}
\]

Thus \(0<\mathcal B(w)\le2\) for finite nonzero positive
sources; strict positivity follows already from the all-equal diagonal
terms. The same construction applies to nonnegative absolutely summable
weights by truncation and dominated convergence.

The one-endpoint marginal is

\[
\pi_w(x)=\frac{w_x(Gw)_x}{V_w}.
\tag{2.4}
\]

Conditional on \(I\), the four-endpoint weight is proportional to
\(w_aw_bw_cw_dK_4(a,b,c,d)\), which is symmetric in all four
labels. This symmetry is useful even though the unconditioned pair
factorization distinguishes a chosen pairing.

## 3. Exact centered source response and a stable bound

Let \(w(t)\) be differentiable and strictly positive on a fixed
finite support. Define

\[
h_x=\frac{\dot w_x}{w_x},\qquad
k=\frac12\partial_t\log V_w
=\sum_x\pi_w(x)h_x.
\tag{3.1}
\]

Only the endpoint law changes with \(w\). Its logarithmic
derivative, including the two variance denominators, is

\[
H_4-4k,\qquad H_4=\sum_{i=1}^4h(X_i).
\]

Differentiating (2.3) therefore gives the normalized response formula

\[
\boxed{
\dot{\mathcal B}(w)
=2\operatorname{Cov}_{\mathsf Q_w}(\mathbf1_I,H_4).
}
\tag{3.2}
\]

Using the conditional endpoint symmetry gives an equivalent expression:

\[
\boxed{
\partial_t\log\mathcal B(w)
=4\left(
\mathbb E_{\mathsf Q_w(\cdot\mid I)}h(X_1)
-\mathbb E_{\pi_w}h\right).
}
\tag{3.3}
\]

The subtraction of the ordinary endpoint mean is essential. The raw
fourth cumulant uses the connection-conditioned mean, whereas variance
normalization removes four copies of \(k\).

For a bound with no division by an individual characteristic zero,
define

\[
\mathcal I_w=
\operatorname{Var}_{\mathsf P_w}\bigl(h(X)+h(Y)\bigr).
\]

The endpoint pairs are independent under \(\mathsf Q_w\), so
\(\operatorname{Var}H_4=2\mathcal I_w\). Since
\(\operatorname{Var}\mathbf1_I=(\mathcal B/2)(1-\mathcal B/2)\),
Cauchy--Schwarz yields

\[
\boxed{
|\dot{\mathcal B}|
\le2\sqrt{\mathcal B(1-\mathcal B/2)\mathcal I_w}
\le4\sqrt{\mathcal B(1-\mathcal B/2)
               \operatorname{Var}_{\pi_w}h}.
}
\tag{3.4}
\]

The last step uses
\(\operatorname{Var}(h(X)+h(Y))\le4\operatorname{Var}_{\pi_w}h\).
The estimate remains regular when Lee--Yang zeros collide. Its right
side need not tend to zero or be integrable along geometric scale. It
therefore gives no full-sequence conclusion by itself.

For the Lee--Yang masses in `lee-yang-coordinates.md`,
\(\mathcal B=3\sum_jp_j^2\). Consequently (3.2) is an exact
native response formula for the first nontrivial power sum of the zero
masses, including a cluster that contains merging zeros. It isolates
the missing *signed endpoint/connection covariance*, rather than
introducing a lower bound on individual root slopes.

## 4. Positive source growth has no universal normalized sign

Choose any distinct sites \(0,x\) in the prescribed critical state,
and write \(g=G(x)\). Ferromagnetic path comparison gives \(g>0\),
and finite energy gives \(g<1\). Spin-flip symmetry determines the
two-spin marginal exactly:

\[
\mathbb P(\sigma_0=s,\sigma_x=t)=\frac{1+gst}{4}.
\]

For \(S_q=\sigma_0+q\sigma_x\), \(q>0\), direct expansion gives

\[
V_q=1+2gq+q^2,
\qquad
\boxed{\mathcal B_g(q)
=2-\frac{4(1-g^2)q^2}{(1+2gq+q^2)^2}.}
\tag{4.1}
\]

Differentiating the displayed rational expression gives

\[
\boxed{
\mathcal B'_g(q)
=\frac{8(1-g^2)q(q^2-1)}{(1+2gq+q^2)^3}.
}
\tag{4.2}
\]

Only one positive source weight increases. Nevertheless the normalized
fourth deficit decreases for \(0<q<1\) and increases for \(q>1\).
This uses two spins in the exact critical state at fixed finite
separation. It requires neither a different ferromagnetic model nor an
asymptotic independence approximation nor a multiple-zero limit.

There is also a general obstruction. Let \(F(w)\) be any
differentiable statistic invariant under multiplication of the source
by a positive scalar. Then

\[
DF(w)[w]=0.
\tag{4.3}
\]

At a strictly positive finite source, every real direction \(v\)
can be made coordinatewise nonnegative by adding \(cw\) with a
sufficiently large constant \(c\). But
\(DF(w)[v+cw]=DF(w)[v]\). Therefore a universal one-sided sign
on all nonnegative source directions would force a one-sided sign on
both \(v\) and \(-v\), and hence would make every directional
derivative zero. A nonconstant standardized cumulant cannot satisfy
such a sign theorem. This obstruction applies after the scalar
normalization, even when raw source derivatives have a definite sign.

For completeness, restricting added weights to be smaller than a
fixed maximal anchor does not repair a universal sign rule. Let
\(g_1=G(e_2)>0\) and add a remote adjacent pair
\(T_L=\sigma_{Le_1}+\sigma_{Le_1+e_2}\) to \(\sigma_0\),
both with weight \(q<1\). The joint law of these three spins tends
as \(L\to\infty\) to the independent product of \(\sigma_0\)
and the pair: its Fourier coefficients are its three pair correlations,
two of which tend to zero by the infrared bound, while every odd
coefficient is zero. The pair has variance
\(F=2(1+g_1)\) and deficit
\(b=(1+3g_1)/(1+g_1)\). The limiting source deficit is

\[
b_\infty(q)=\frac{2+bq^4F^2}{(1+q^2F)^2},
\quad
b'_\infty(q)
=\frac{4qF\,(bq^2F-2)}{(1+q^2F)^3}.
\tag{4.4}
\]

It has positive derivative whenever
\(q>1/\sqrt{1+3g_1}\), an interval strictly below one. All
moments and their derivatives are finite polynomials in the three-spin
correlations before the positive variance denominator. Thus the
derivative is positive for sufficiently large finite \(L\) as well.

These examples rule out signs inferred only from positivity of the
source variation and the native inequalities. They do **not** disprove
monotonicity along the dilation of one prescribed smooth radial probe,
and do not exhibit failure of a critical scaling limit. The next
section treats such a fixed radial probe directly.

## 5. A fixed Gaussian probe reduces to relative endpoint spread

Take the single fixed Schwartz profile
\(f(u)=\exp(-|u|^2/2)\), so

\[
w_N(x)=f(x/N),\qquad t=\log N.
\]

Its logarithmic source score is
\(h_N(x)=|x|^2/N^2\ge0\). All source sums and scale
derivatives converge absolutely on compact positive \(N\)-intervals.
We will now remove the common center-of-mass part of the endpoint
response explicitly.

For a two-point displacement \(d\), put

\[
R_2(d)=\frac{|d|^2}{2},\qquad
Z_2(N)=\sum_{d\in\mathbb Z^3}G(d)
          e^{-R_2(d)/(2N^2)}.
\tag{5.1}
\]

For four endpoints, set \(d_1=0\),
\(\bar d=(d_1+d_2+d_3+d_4)/4\), and

\[
R_4(d_2,d_3,d_4)=\sum_{i=1}^4|d_i-\bar d|^2,
\]
\[
Z_4(N)=\sum_{d_2,d_3,d_4\in\mathbb Z^3}
K_4(0,d_2,d_3,d_4)e^{-R_4/(2N^2)}.
\tag{5.2}
\]

Both are positive. Indeed \(Z_2\ge1\), \(Z_4\ge2\) from the
all-zero displacement. The quadratic form \(R_4\) is positive
definite in its nine free coordinates: the corresponding four-point
identity is
\(R_4=\tfrac14\sum_{i<j}|d_i-d_j|^2\). Thus the sums and
their differentiated sums converge absolutely.

Let \(\mathbb E_{2,N}\) and \(\mathbb E_{4,N}\) denote
expectation under the normalized positive weights in (5.1) and (5.2).
The exact shift invariance of the spin coefficients gives

\[
V_N=\sum_dG(d)e^{-R_2/(2N^2)}\Theta_{2,N}(d/2),
\]
\[
C_N:=-\kappa_4(S_{w_N})
=\sum_{d_2,d_3,d_4}K_4(0,d_2,d_3,d_4)
e^{-R_4/(2N^2)}\Theta_{4,N}(\bar d),
\tag{5.3}
\]

where completing the square has introduced

\[
\Theta_{n,N}(b)=\sum_{u\in\mathbb Z^3}
  \exp\!\left(-\frac{n|u+b|^2}{2N^2}\right).
\]

The periodized Gaussian has Fourier coefficients given by its ordinary
Gaussian Fourier integral. Its absolutely convergent Fourier series is

\[
\Theta_{n,N}(b)
=\left(\frac{2\pi}{n}\right)^{3/2}N^3
\sum_{k\in\mathbb Z^3}
e^{-2\pi^2N^2|k|^2/n}e^{2\pi i k\cdot b}.
\tag{5.4}
\]

This proves, uniformly in \(b\) and for \(N\ge1\),

\[
\Theta_{n,N}(b)=c_nN^3(1+\delta_{n,N}(b)),\quad
c_n=(2\pi/n)^{3/2},
\]
\[
|\delta_{n,N}|\le C_ne^{-c_n' N^2},\qquad
|\partial_t\delta_{n,N}|\le C_nN^2e^{-c_n' N^2}.
\tag{5.5}
\]

The same bounds follow termwise by summing the nonzero Fourier modes,
so (5.4) does not require an uncontrolled passage under a derivative.
Positivity in (5.3) immediately yields

\[
V_N=\pi^{3/2}N^3Z_2(N)(1+O(e^{-cN^2})),
\]
\[
C_N=(\pi/2)^{3/2}N^3Z_4(N)(1+O(e^{-cN^2})).
\tag{5.6}
\]

These relative errors may also be differentiated. To verify this rather
than differentiating an unspecified big-O term, write the error as
\(e_n(N)=\mathbb E_{n,N}\delta_{n,N}\). Direct differentiation
gives

\[
\dot e_n
=\mathbb E_{n,N}\dot\delta_{n,N}
 +\operatorname{Cov}_{n,N}
       \left(\delta_{n,N},\frac{R_n}{N^2}\right).
\tag{5.7}
\]

The first term satisfies (5.5). For the second, the denominator lower
bounds \(Z_2\ge1\), \(Z_4\ge2\), the coefficient bounds
\(0\le G\le1\), \(0\le K_4\le2\), and Gaussian lattice
sums give
\(\mathbb E_{n,N}(R_n/N^2)\le C N^{3(n-1)}\).
This crude polynomial bound is sufficient: multiplied by
\(e^{-cN^2}\), it can be absorbed into \(Ce^{-c'N^2}\).
Hence \(|\dot e_n|\le Ce^{-c'N^2}\). No scaling exponent or
pointwise regular variation of \(G\) or \(K_4\) enters.

Since \(\mathcal B_N=C_N/V_N^2\), (5.6) proves

\[
\boxed{
\mathcal B_N
=(2\pi)^{-3/2}N^{-3}
\frac{Z_4(N)}{Z_2(N)^2}\,(1+O(e^{-cN^2})).
}
\tag{5.8}
\]

Finally \(\partial_t\log Z_n=\mathbb E_{n,N}(R_n/N^2)\).
Using the justified differentiated errors gives the actual fixed-probe
response identity

\[
\boxed{
\partial_{\log N}\log\mathcal B_N
=-3+\mathbb E_{4,N}\frac{R_4}{N^2}
      -2\mathbb E_{2,N}\frac{R_2}{N^2}
      +O(e^{-cN^2}).
}
\tag{5.9}
\]

The term \(-3\) is the uncancelled common spatial translation
volume: the connected four-point sum has one center of mass, while the
squared variance has two. The two remaining terms depend only on
relative endpoint configurations. The subtraction is not a root-slope
artifact and survives the exact positive-source current representation.

For example, a one-sided sign up to an integrable error would follow
from the special comparison

\[
\mathbb E_{4,N}R_4
\le 2\mathbb E_{2,N}R_2+3N^2.
\tag{5.10}
\]

No such comparison is established here. Positivity of \(K_4\),
pointwise current switching, the usual infrared bound, and fixed-window
current-IIC projection do not themselves compare these two
macroscopic endpoint laws. In particular, the endpoints in (5.2) move
over distances of order \(N\); this is outside the fixed-support
quantifiers of the local projection theorem. Even a proved sign for
\(\mathcal B_N\) would give convergence of this one scalar
statistic, not convergence of all Lee--Yang coordinates or the
normalized field law.

## 6. What this batch establishes and what remains

The new native formulas are the signed current response (3.2)--(3.3),
the merger-stable bound (3.4), and the Gaussian relative-spread reduction
(5.8)--(5.9). The exact examples (4.1)--(4.4) rule out universal
normalized-cumulant monotonicity under coefficientwise positive source
growth, including growth below a fixed maximal weight. Their scope is
finite sources in the prescribed model, not a counterexample to
macroscopic radial monotonicity or to convergence itself.

To advance full-sequence scalar shape through this route, one needs an
actual cross-scale or endpoint-geometry estimate for the centered
response, beyond positivity and boundedness. Equation (5.9) specifies a
concrete such comparison for a fixed smooth probe. The already proved
local odd/even projection theorems and stable high-root tails do not
supply it. No full-sequence spin law, fixed pure-power amplitude, or
conformal limit is asserted by this batch.
