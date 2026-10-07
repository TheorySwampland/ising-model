# Physical color coupling obstruction for the boundary step

Research date: 2026-10-08. This report gives an exact finite free folded graph carrying the restriction of the actual boundary-step profile. Its ordered allocation laws cannot be lifted to a coupling that preserves the physical spin pair at every site whose allocation is unchanged. The obstruction holds for every positive coupling, in particular at the prescribed critical coupling.

## Exact step geometry

Use the folded half-space coordinates of [boundary-step-response.md](../work/boundary-step-response.md), and take the free induced three-vertex graph

\[
u=(0,0,0),\qquad v=(0,1,0),\qquad w=(1,1,0).
\]

Its only intralayer edges are \(uv\) and \(vw\). Give both edges coupling \(J=\beta>0\) in each layer, with spins \(\sigma,\tau\), and put

\[
h_u=\beta,\qquad h_v=h,\qquad h_w=0,
\qquad -\beta\le h\le\beta.
\tag{1}
\]

These are exactly the restrictions of the interpolating boundary-step fields: \(h=-\beta+2\beta t\), \(0\le t\le1\). The vertex \(w\) lies at depth one and therefore has no rung. There is no external field linear in either layer spin. The two endpoint models differ only by translating the restricted rung step by one site.

The complete finite Gibbs exponent is

\[
\beta(\sigma_u\sigma_v+\sigma_v\sigma_w
+\tau_u\tau_v+\tau_v\tau_w)
+\beta\sigma_u\tau_u+h\sigma_v\tau_v.
\tag{2}
\]

Define \(\alpha_a=\sigma_a\tau_a\). The allocation law is stochastically increasing in \(h\) by the established allocation FKG theorem.

## Candidate physical order

At a folded vertex the physical pair has four states. Put each allocation-minus state \((+,-),(-,+)\) below each allocation-plus state \((+,+),(-,-)\); states within either allocation class are incomparable unless equal. Use the product of these local partial orders on the three vertices.

If a coupling of two physical laws had \(\alpha^0_a\le\alpha^1_a\) at every site and preserved \((\sigma_a,\tau_a)\) whenever \(\alpha^0_a=\alpha^1_a\), it would be monotone for this physical partial order. In particular every increasing event would have nondecreasing probability as \(h\) increases.

Consider the increasing event

\[
E=\{(\sigma_u,\tau_u)=(+,+),\quad
(\sigma_w,\tau_w)=(-,-)\}.
\tag{3}
\]

Both prescribed pairs are maximal states; the center pair is unrestricted.

## Exact calculation

For a leaf with rung \(H\) and intralayer coupling \(\beta\) to the center, summing its two spins gives the weights

\[
A_H=2\big(e^H\cosh(2\beta)+e^{-H}\big),\qquad
B_H=2\big(e^H+e^{-H}\cosh(2\beta)\big)
\tag{4}
\]

when the central allocation is respectively plus or minus. Set

\[
A=A_\beta,\qquad B=B_\beta,\qquad
C=A_0=B_0=2\big(\cosh(2\beta)+1\big).
\]

Since

\[
A-B=2(e^\beta-e^{-\beta})\big(\cosh(2\beta)-1\big)>0,
\]

the number

\[
\delta=\frac12\log\frac AB
\tag{5}
\]

is strictly positive. The partition function and central allocation mean are

\[
Z_h=2C(e^hA+e^{-h}B),\qquad
\mathbb E_h\alpha_v=\tanh(h+\delta).
\tag{6}
\]

On the event \(E\), the fixed neighbors have opposite signs in each layer. Their intralayer fields on \(\sigma_v\) and \(\tau_v\) therefore cancel exactly. The event weight, conditional central mean, and event probability are

\[
Z_h(E)=4e^\beta\cosh h,\qquad
\mathbb E_h[\alpha_v\mid E]=\tanh h,
\]

\[
\mathbb P_h(E)=
\frac{2e^\beta\cosh h}{C(e^hA+e^{-h}B)}.
\tag{7}
\]

Differentiating either (7) or the finite Gibbs expectation gives

\[
\boxed{\quad
\frac{d}{dh}\mathbb P_h(E)
=\operatorname{Cov}_h(\mathbf1_E,\alpha_v)
=\mathbb P_h(E)\big[\tanh h-\tanh(h+\delta)\big]<0.
\quad}
\tag{8}
\]

In particular the exact step endpoints satisfy

\[
\frac{\mathbb P_{\beta}(E)}{\mathbb P_{-\beta}(E)}
=\frac{\cosh(\beta-\delta)}{\cosh(\beta+\delta)}<1.
\tag{9}
\]

Thus the ordered allocation coupling does not admit the proposed physical lift on this graph. In any lift having ordered allocations, at least one physical pair must sometimes change even though its allocation has not changed.

## Scope and review

This is a finite free induced subgraph of the prescribed folded half-space, with the actual restricted step profile and all coupling magnitudes at most \(\beta\). It excludes a universal physical coupling theorem based on allocation order and preservation of unchanged allocation sites. It does not exclude a coupling allowing additional physical changes, a relative-entropy comparison obtained by another mechanism, or a theorem proved specifically for the canonical infinite straight-step states. The example is not a rectangular folded box, so no failure restricted solely to rectangular boxes is asserted.

The conditional-color kernel given the complete allocation remains independent of the rung field; this example does not contradict that fact. Instead it shows why coupling those kernels cannot automatically leave every unchanged-allocation physical pair intact.

The `conditional_color_lift/kernel_obstruction` reviewer independently checked the induced graph, its exact restriction of the boundary-step profile, the two leaf weights, the partition and event constants, and the inference from an increasing event. A separate direct enumeration of all \(2^6\) spin configurations checked (6)–(8) at a representative positive coupling and the three interpolation values \(-\beta,0,\beta\); the proof and critical-coupling conclusion use the exact formulas for arbitrary \(\beta>0\), not that numerical check.
