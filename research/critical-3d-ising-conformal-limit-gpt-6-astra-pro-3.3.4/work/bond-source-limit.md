# Actual outgoing bond decay and quantitative source conversion

Date: 2026-10-07, batch 8. Author: root. **Review status: [passed independent non-author review](review-bond-source-limit.md), including the real-scale and fixed-spectrum supplement.**

The model throughout is the prescribed infinite-volume free, zero-field,
nearest-neighbor critical Ising state on \(\mathbb Z^3\). All covariance
statements concern this state. This note closes a source-convention interface
left open by the peer's Dirichlet fusion theorem: ordinary outgoing traceless
bond kernels satisfy an actual \(r^{-4}\) bound, with every fixed lattice
difference order. It also proves quantitative full-sequence *covariance*
limits for outgoing, midpoint, and symmetric sources, and constructs a
nonzero family of outgoing sources whose reflection norm has an \(O(N)\)
squared-norm budget, improving the general \(O(N^2)\) budget.

These conclusions use the now available and independently audited actual
(HQ) theorem. The unique contact coefficient is an input/consequence already
contained in that theorem, not a new claim of priority here. The improvements
proved below are the outgoing derivative bridge, its summation and
source-conversion consequences, and the exact compensated sources. White
covariance is not a Gaussian law, and positive contact does not give a
positive separated response. The original non-Gaussian conformal-limit
problem remains open.

## 1. Definitions and inspected inputs

Index coordinates by \(0,1,2\). Set
\[
 B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
 \bar B_i=B_i-\mathbb E B_i,\qquad
 K_i(x)=\tfrac12\{\bar B_i(x)+\bar B_i(x-e_i)\},
 \qquad \Pi=I-\tfrac13{\boldsymbol1}{\boldsymbol1}^{T},
\]
\[
 Q=\Pi K,\qquad D=\Pi\bar B .
 \tag{B1}
\]
Both \(Q\) and \(D\) have mean zero. A difference of two outgoing bonds is a
difference of two components of \(D\). The symbol \(D\) in (B1) denotes this
field, not a Dirichlet energy; write
\(\mathcal E(h)=\sum_{x,r}|h(x+e_r)-h(x)|^2\) for the latter.

The actual (HQ) input is
\[
 \left|\operatorname{Cov}(Q(h),Q(k))
       -\kappa\langle\Pi h,\Pi k\rangle_{\ell^2}\right|
 \le C_H\mathcal E(\Pi h)^{1/2}\mathcal E(\Pi k)^{1/2}
 \tag{B2}
\]
for every pair of finite real sources, and by complexification for complex
sources. Here \(\kappa\) is one fixed number determined by the actual
covariance, not by a scaling subsequence. [hq-audit.md](hq-audit.md)
independently reconstructs the full peer proof, including the nonzero
Fourier aliases, the two-sided estimate and all-component matrix control.

We also use the already audited native positive transfers on complete
half-space cylinder functions, for normals
\[
 v\in\{\pm e_i,\ \pm e_i\pm e_j:i\ne j\},
 \tag{B3}
\]
and the actual infrared and Lebowitz bounds
\[
 G(z)\le C(1+|z|_\infty)^{-1},\qquad
 0\le\operatorname{Cov}(\sigma_a\sigma_b,\sigma_c\sigma_d)
 \le G(a-c)G(b-d)+G(a-d)G(b-c).
 \tag{B4}
\]
The transfers for different normals are used in their separate OS spaces.
No product of reflections or of operators in different OS spaces is used.

The peer's [Dirichlet fusion theorem, (DF4), (DF5)](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/dirichlet-fusion-transfer.md)
has now had its sole extra premise (B2) discharged. Its full proof and
[review](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-dirichlet-fusion-transfer.md)
were read in full for this deduction. The needed conclusions are
\[
 |\nabla_x^\alpha\nabla_y^\beta
          \operatorname{Cov}(Q_i(x),Q_j(y))|
 \le C_{\alpha,\beta}(1+|x-y|_\infty)^{-5-|\alpha|-|\beta|},
\]
\[
 |\nabla_x^\alpha
          \operatorname{Cov}(Q_i(x),\bar B_j(y))|
 \le C_\alpha(1+|x-y|_\infty)^{-7/2-|\alpha|}.
 \tag{B5}
\]
Here and below each multi-index denotes a fixed finite list of lattice
difference directions, with a constant allowed to depend on that list.
An extension from the stated repeated-direction version to a fixed mixed
list uses the same Fourier point test: its multiplier is bounded by
\(C|p|^{|\alpha|}\). Translation invariance transfers a difference at the
other endpoint to a difference of the same order at the first endpoint,
with a finite shift. Thus (B5) also supplies the mixed endpoint differences
used below. One first fixes the list and then enlarges the separation
threshold to contain its finitely many shifted points.

For clarity, the proof interfaces independently recalculated here are:
the symmetric stencil transforms with only the component permutation;
disjoint reflected anchor supports remove the contact in (B2); the two
OS costs are \(\mathcal E(h)^{1/2}\) and either
\(\mathcal E(k)^{1/2}\) or \(CR^{-1}\). A cutoff times
\((R^{-2}+L)^{-1/2}\) is a finite source with the required Dirichlet cost.
Pure native differences are converted to ordinary \(\ell^2\) estimates
before interpolation. The two scalar Fourier filters commute in that
ordinary space. The point integral with the extra Dirichlet numerator
requires \(2s>2m+5\), hence \(s\ge3\) at order zero. These steps prove
(B5) without an unconstructed joint transfer. The last endpoint in (B5)
is a nearest-neighbor bond, which satisfies the common separation
geometry for all sufficiently distant anchors. No assertion about
arbitrarily placed two-spin endpoints is imported.

## 2. Every fixed difference of the full bond covariance

**Lemma 1.** For every fixed list of lattice differences at either
endpoint,
\[
 \left|\nabla_x^\alpha\nabla_y^\beta
       \operatorname{Cov}(\bar B_i(x),\bar B_j(y))\right|
 \le C_{\alpha,\beta}(1+|x-y|_\infty)^{-2-|\alpha|-|\beta|}.
 \tag{B6}
\]
This lemma needs (B3)--(B4), not (B2).

**Proof.** Put \(R=|y-x|_\infty\), choose a coordinate \(i_0\) with
\(|y_{i_0}-x_{i_0}|=R\), and let \(j_0,k_0\) be the others. Choose signs
matching the displacement, choosing either sign at a zero coordinate.
The normals
\[
 v_0=\varepsilon_{i_0}e_{i_0},\quad
 v_1=\varepsilon_{i_0}e_{i_0}+\varepsilon_{j_0}e_{j_0},\quad
 v_2=\varepsilon_{i_0}e_{i_0}+\varepsilon_{k_0}e_{k_0}
 \tag{B7}
\]
form a unimodular integer basis and have projection of \(y-x\) at least
\(R\). This includes ties and zero projections in the other coordinates.
For a small fixed \(c>0\), every bond anchored in
\(x+[-cR,cR]^3\) and every bond anchored within a fixed number of steps of
\(y\) remain separated by \(c'R\) in all three projections, once \(R\)
exceeds a threshold depending on the fixed difference list. Bond endpoints
cost at most one unit in each projection.

Fix one normal. Choose an integer reflection plane in the gap, reflect the
low bond to the positive side, and move the high bond inward by \(n v\),
where \(c_1R\le n\le c_2R\). Choose the constants to leave both resulting
bonds at distance at least \(c_3R\) from the plane. Formula (B4) applied
across the plane bounds each centered bond's OS squared norm by \(CR^{-2}\).
The reflection may change the bond label and anchor; it remains a single
actual nearest-neighbor bond with the stated support buffer, so this
norm bound is unchanged. The covariance is a matrix element
\((F,T_v^n H)_\theta\).

For the low endpoint's outward \(q\)-th difference,
\[
 |\nabla_{-v}^{q}\operatorname{Cov}(\bar B_i(a),\bar B_j(y))|
 \le \|F\|_\theta\|H\|_\theta
        \sup_{0\le\lambda\le1}\lambda^n(1-\lambda)^q
 \le C_q R^{-2-q}.
 \tag{B8}
\]
This is uniform over \(a\) in the small low box. The \(q=0\) bound is
included. Inward differences are outward ones at a fixed translate and
obey the same estimate after enlarging the low box slightly. Translation
and reflection identities act on the complete cylinder-function space;
they do not require a bond component to be invariant under reflection.

It remains to turn the three pure directional estimates into all mixed
ones without multiplying native transfers. For fixed \(i,j,y\) set
\[
 f(a)=\chi((a-x)/R)
       \operatorname{Cov}(\bar B_i(a),\bar B_j(y)),
 \qquad
 A_{R,s}=I+R^{2s}\sum_{\ell=0}^2
                 (\nabla_{v_\ell}^{*}\nabla_{v_\ell})^s,
 \tag{B9}
\]
with a smooth finite-support cutoff equal to one in a smaller box.
The discrete product rule, (B8), and the \(O(R^3)\) sites in its support
give
\[
 \|f\|_2\le C R^{-1/2},\qquad
 \|\nabla_{v_\ell}^s f\|_2\le C_sR^{-1/2-s},\qquad
 \|A_{R,s}^{1/2}f\|_2\le C_sR^{-1/2}.
 \tag{B10}
\]
Every cutoff derivative and every shifted support is inside the enlarged
low box when the orders are fixed first.

For a product \(\mathcal D\) of \(m\) prescribed lattice differences,
Fourier transformation and \(q_\ell=p\cdot v_\ell\) modulo \(2\pi\) give
\[
 \|A_{R,s}^{-1/2}\mathcal D^{*}\delta_x\|_2^2
 \le C_{s,\mathcal D}R^{-3-2m}
       \int_{\mathbb R^3}\frac{|\xi|^{2m}}
                            {1+c_s|\xi|^{2s}}\,d\xi
 \le C_{s,\mathcal D}R^{-3-2m}
 \quad(2s>3+2m).
 \tag{B11}
\]
Unimodularity prevents additional common zeros and preserves Haar
measure. Each prescribed direction is an integer combination of the
three \(v_\ell\), so its difference multiplier is at most \(C|q|\) on
the principal torus cube. This proves the numerator estimate globally,
not only in a formal expansion at zero.

Pair (B10) with (B11), choosing \(s=m+2\). All samples of
\(\mathcal D\) lie in the region where the cutoff is one. The result is
\(CR^{-2-m}\) for all first-endpoint differences. Translation invariance
moves the second-endpoint list to this list and gives (B6). Finitely many
small separations are bounded by the finite difference coefficient sum
and bounded spins. \(\square\)

## 3. The outgoing \(r^{-4}\) theorem and the contact sum

The exact identity, including its sign, is
\[
 \bar B_i(x)=K_i(x)-\tfrac12\nabla_{-e_i}\bar B_i(x),
 \qquad
 D_i(x)=Q_i(x)-\tfrac12\sum_\ell\Pi_{i\ell}
                                      \nabla_{-e_\ell}\bar B_\ell(x).
 \tag{B12}
\]
Indeed \(-\nabla_{-e_i}\bar B_i(x)=\bar B_i(x)-\bar B_i(x-e_i)\).
Consequently (B5), (B6), and translation invariance prove
\[
 \boxed{\ 
 |\nabla_x^\alpha\nabla_y^\beta
        \operatorname{Cov}(D_i(x),D_j(y))|
 \le C_{\alpha,\beta}
       (1+|x-y|_\infty)^{-4-|\alpha|-|\beta|}. \ }
 \tag{B13}
\]
The four types of terms before taking the coarsest bound have powers
\(5\), \(9/2\), \(9/2\), and \(4\). In particular the two differentiated
full-bond fields, not \(Q\)-\(Q\), set the resulting power. There is no
claim of \(r^{-5}\) for the outgoing definition.

Both \(Q\)-\(Q\) and \(D\)-\(D\) kernels are absolutely summable. Their
matrix sums coincide:
\[
 \boxed{\quad
 \sum_{z\in\mathbb Z^3}\operatorname{Cov}(D(0),D(z))
 =\sum_{z\in\mathbb Z^3}\operatorname{Cov}(Q(0),Q(z))
 =\kappa\Pi .
 \quad}
 \tag{B14}
\]
To verify the first equality directly, every mixed term in (B12) is a
first difference of an absolutely summable \(Q\)-\(B\) kernel; its sum
is zero. For a double difference of a full \(B\)-\(B\) kernel, sum over
\([-R,R]^3\). One telescoping difference leaves a boundary sum of a
first difference, bounded by \(CR^2R^{-3}=C/R\) using (B6). Fixed
directional shifts do not change this limit. Since the double difference
is absolutely summable by (B6), its infinite sum is zero. For the second
equality, the continuous Fourier transform of the summable \(Q\)-\(Q\)
kernel must agree with its actual bounded multiplier. Estimate (B2)
identifies its zero-frequency value as \(\kappa\Pi\). No value is assigned
arbitrarily to a null-frequency fiber.

In particular a scalar difference \(B_i-B_j\), \(i\ne j\), has ordinary
integrated connected covariance exactly \(2\kappa\).

## 4. Three source conventions and full-sequence covariance rates

For real vector tests \(f,h\in C_c^\infty(\mathbb R^3;\mathbb R^3)\)
write \(g=\Pi f\), \(k=\Pi h\). Define three centered observables
\[
 \begin{aligned}
 Y_N^{\rm out}(f)&=N^{-3/2}\sum_{x,i}g_i(x/N)\bar B_i(x),\\
 Y_N^{\rm sym}(f)&=N^{-3/2}\sum_{x,i}g_i(x/N)K_i(x)
                 =N^{-3/2}Q(g_N),\\
 Y_N^{\rm mid}(f)&=N^{-3/2}\sum_{x,i}
                    g_i((x+e_i/2)/N)\bar B_i(x).
 \end{aligned}
 \tag{B15}
\]
The last line means that each physical edge is sampled at its midpoint.
There is no assumption that a sum of the three midpoint coefficients at
one outgoing anchor is zero.

**Theorem 2.** For every such pair of tests, at all sufficiently large
real \(N\),
\[
 \begin{aligned}
 \operatorname{Cov}(Y_N^{\rm sym}(f),Y_N^{\rm sym}(h))
    &=\kappa\int_{\mathbb R^3}g\cdot k+O_{f,h}(N^{-2}),\\
 \operatorname{Cov}(Y_N^{\rm mid}(f),Y_N^{\rm mid}(h))
    &=\kappa\int_{\mathbb R^3}g\cdot k+O_{f,h}(N^{-2}),\\
 \operatorname{Cov}(Y_N^{\rm out}(f),Y_N^{\rm out}(h))
    &=\kappa\int_{\mathbb R^3}g\cdot k+O_{f,h}(N^{-1}).
 \end{aligned}
 \tag{B16}
\]
The same fixed coefficient satisfies
\[
 \kappa\ge\operatorname{sech}^{4}(6\beta_c)>0.
 \tag{B17}
\]

**Proof.** For the symmetric sources, (B2) and
\(\mathcal E(g_N)\le C_fN\) give an \(O(N^{-2})\) normalized remainder.
Cell-centered quadrature for the compact smooth product \(g\cdot k\)
has error \(O(N^{-2})\), proving the first line.

On collecting the coefficient of each outgoing edge, the unnormalized
differences from the symmetric source are
\[
 \begin{aligned}
 r^{\rm out}_{i,N}(x)
   &=\tfrac12\{g_i(x/N)-g_i((x+e_i)/N)\},\\
 r^{\rm mid}_{i,N}(x)
   &=g_i((x+e_i/2)/N)
      -\tfrac12\{g_i(x/N)+g_i((x+e_i)/N)\}.
 \end{aligned}
 \tag{B18}
\]
They are supported in a fixed physical box, and Taylor's theorem gives
\[
 \|r^{\rm out}_N\|_2\le C_fN^{1/2},
 \qquad \|r^{\rm mid}_N\|_2\le C_fN^{-1/2}.
 \tag{B19}
\]
By (B4), a covariance row of the full bond field, restricted to this
box, has absolute sum at most \(CN\). Schur's bound therefore gives
\[
 \operatorname{Var}\bar B(r^{\rm out}_N)\le C_fN^2,
 \qquad
 \operatorname{Var}\bar B(r^{\rm mid}_N)\le C_f .
 \tag{B20}
\]
An ordinary Cauchy--Schwarz estimate with the whole symmetric field
would lose a half power here. The summable mixed kernel (B5) supplies
the needed stronger estimate:
\[
 |\operatorname{Cov}(Q(a),\bar B(b))|
       \le C\|a\|_2\|b\|_2 .
 \tag{B21}
\]
Since \(\|g_N\|_2=O(N^{3/2})\), (B19)--(B21) bound the unnormalized
mixed errors by \(O(N^2)\) for outgoing and \(O(N)\) for midpoint
sources. The two-error covariance is bounded using (B20), also for
two different tests. Divide by \(N^3\) and add the symmetric line to
obtain all of (B16).

The finite bipartite inequality in
[bond-contact.md, §§1--2](bond-contact.md) gives, for every finite
real edge array \(a\),
\[
 \operatorname{Var}\sum_e a_e(\sigma_{e^-}\sigma_{e^+}
                         -\mathbb E\sigma_{e^-}\sigma_{e^+})
 \ge \operatorname{sech}^{4}(6\beta_c)\sum_e a_e^2 .
 \tag{B22}
\]
Its two successive parity conditionings were independently proved
there and pass finite free exhaustion. Apply it to the outgoing source
in (B15), pass the full limit just proved, and choose any nonzero
trace-free test. This yields (B17). It agrees with the independent lower
bound in the actual HQ proof. \(\square\)

These are full-sequence covariance assertions. They strengthen the
previous subsequential description in
[bond-contact.md](bond-contact.md); they do not identify higher moments
or an actual Gaussian law for the bond field.

## 5. Reflection budgets and exact compensated outgoing sources

Fix a native reflection and a compact test supported at positive physical
distance from its plane; include all microscopic bond endpoints in the
positive-side condition by taking \(N\) sufficiently large. For
unnormalized versions of (B15), (B2), (B20), and reflection
Cauchy--Schwarz give
\[
 \|Q(g_N)\|_\theta^2=O_f(N),\qquad
 \|\bar B(g_N^{\rm mid})\|_\theta^2=O_f(N),\qquad
 \|\bar B(g_N)\|_\theta^2=O_f(N^2).
 \tag{B23}
\]
The first estimate removes the contact by the separated supports.
For the error observables the OS squared norm is at most the ordinary
variance, by ordinary covariance Cauchy--Schwarz and reflection
invariance. The triangle inequality in the actual OS quotient then
proves the other two bounds. Thus ordinary contact covariance and
separated reflection norms have different powers.

There is a corresponding improvement of the fixed actual positive spectral
mass in [bond-reflection.md, §2](bond-reflection.md). Use the time reflection
\(x_0\mapsto-x_0\) and the seed at \((1,0,0)\) of either \(K_1-K_2\) or
\(B_1-B_2\). Both involve only tangential bonds at positive time. Let
\(\mu_{\rm sym}\) and \(\mu_{\rm out}\) be their joint measures for
\(T=e^{-E}\) and tangential translations. Then
\[
 \mu_{\rm sym}\{E\le\epsilon,\ |p|\le\epsilon\}
       \le C\epsilon^5,\qquad
 \mu_{\rm out}\{E\le\epsilon,\ |p|\le\epsilon\}
       \le C\epsilon^4
 \quad(0<\epsilon\le1).
 \tag{B23a}
\]
Indeed choose a fixed nonzero nonnegative smooth profile with a positive
time gap and small bounded tangential support. In the spectral formula its
source transform
\(\sum_{t,z}h(t/N,z/N)e^{-(t-1)E}e^{ip\cdot z}\)
has modulus at least \(cN^3\) on \(E\le c_1/N,\ |p|\le c_1/N\):
the Laplace factors are uniformly positive and the real parts of all
tangential phases are bounded below. Squaring this lower bound and using
(B23) gives \(CN^{-5}\) and \(CN^{-4}\) for those rectangles. Take
\(N\) proportional to \(1/\epsilon\) and absorb bounded scales into the
finite seed mass. The earlier all-scale criterion still requires
\(O(\epsilon^6)\) for an \(O(1)\) macroscopic squared OS norm. No sixth-power
bound or positive response is obtained.

There is a nonzero concrete family of standard outgoing profiles with
the better \(O(N)\) squared-norm budget. Let
\[
 \begin{aligned}
 H_0q&=(\partial_1-\partial_2)q,\\
 H_1q&=(\partial_2-\partial_0)q,\\
 H_2q&=(\partial_0-\partial_1)q,
 \end{aligned}
 \qquad q\in C_c^\infty(\mathbb R^3).
 \tag{B24}
\]
Then \(\sum_iH_iq=0\) and \(\sum_i\partial_iH_iq=0\).
This is a condition on a vector source. It is not the full tensor
condition \(\partial_i T_{ij}=0\).

Here is a finite, local correction with exact identities. For source
shifts \(T_i a(x)=a(x+e_i)\), put
\[
 A_i=\tfrac12(I+T_i),\qquad s=e_0+e_1+e_2,\qquad
 q_N(x)=q((x-s/2)/N),
\]
\[
 \begin{aligned}
 h_{0,N}&=N(T_1-T_2)q_N,&
 h_{1,N}&=N(T_2-T_0)q_N,&
 h_{2,N}&=N(T_0-T_1)q_N,\\
 f_{i,N}&=A_i h_{i,N}.
 \end{aligned}
 \tag{B25}
\]
All profiles have finite support. Because the shifts commute,
\[
 \sum_i h_{i,N}=0,\qquad
 \sum_i f_{i,N}
 =2N\{A_0(A_1-A_2)+A_1(A_2-A_0)+A_2(A_0-A_1)\}q_N=0.
\]
Collecting each edge coefficient gives the exact observable identity
\[
 \boxed{\quad
 \sum_{x,i}f_{i,N}(x)\bar B_i(x)
 =\sum_{x,i}h_{i,N}(x)K_i(x)=Q(h_N).
 \quad}
 \tag{B26}
\]
This is a coefficient identity in the original model, with no change of
measure and no nonlocal inverse of a source filter.

For \(\{i,j,k\}=\{0,1,2\}\) in cyclic order, the two samples in
\(h_{i,N}\) are symmetric about \(x-e_i/2\) in direction \(e_j-e_k\).
Taylor's theorem consequently gives, with bounded derivatives and a
fixed support envelope,
\[
 h_{i,N}(x)=H_iq((x-e_i/2)/N)+O_q(N^{-2}),
 \qquad f_{i,N}(x)=H_iq(x/N)+O_q(N^{-2}),
 \qquad \mathcal E(h_N)\le C_qN.
 \tag{B27}
\]
These remainder estimates also hold for any fixed number of scaled
derivatives. The second approximation follows by averaging the two
opposite \(e_i/2\) shifts. In particular the common half-diagonal
translation in (B25) is intentional; omitting it leaves a first-order
profile error.

Equations (B2), (B26)--(B27) and shifted cell quadrature imply, for two
tests \(q,r\),
\[
 N^{-3}\operatorname{Cov}(\bar B(f_N(q)),\bar B(f_N(r)))
 =\kappa\int Hq\cdot Hr+O_{q,r}(N^{-2}),
 \quad
 \|\bar B(f_N(q))\|_\theta^2\le C_q N
 \tag{B28}
\]
when the support has the fixed reflection buffer. The same conclusions
hold for the *uncorrected standard outgoing* profile \(Hq(x/N)\).
Indeed its coefficient error from \(f_N\) is \(O(N^{-2})\), has
\(\ell^2\) norm \(O(N^{-1/2})\), and ordinary variance \(O(1)\) by the
same Schur estimate as (B20). Its covariance with \(Q(h_N)\) is \(O(N)\)
by (B21). These give the \(O(N^{-2})\) normalized covariance remainder
and the \(O(N)\) OS squared norm.

The family is nonzero: a compact nonconstant bump has \(Hq\ne0\) unless
all its directional derivatives are equal. If all were equal, it would
be constant in each direction perpendicular to \((1,1,1)\), which is
incompatible with compact support unless it vanishes.

## 6. Why these cancellations do not finish the fusion problem

First, (B23) and (B28) remain upper bounds. None yields the \(O(1)\)
raw reflection squared norm together with a surviving mixed response
required by the earlier [smooth-packet certificate](smooth-packet.md).
A positive \(\kappa\) in (B16) disappears from a reflected form whose
two supports are disjoint.

Second, a tempting combination of two useful diagonal-source
cancellations is actually empty. If a compact smooth vector \(h\)
satisfies all three conditions
\[
 \sum_i h_i=0,\qquad
 \sum_i\partial_i h_i=0,\qquad
 \sum_i\partial_i^2h_i=0,
 \tag{B29}
\]
then \(h=0\). Fourier transformation gives a homogeneous system with
rows \(1\), \(ip_i\), and \(-p_i^2\). Its determinant is, up to a nonzero
constant, \((p_0-p_1)(p_0-p_2)(p_1-p_2)\). It is invertible off three
planes. Thus \(\widehat h=0\) on their open dense complement and, by
continuity, everywhere. The same conclusion holds for \(L^2\) vectors
using the planes' zero measure. Consequently the trace-free,
first-derivative-compensated family (B24) cannot simultaneously be a
nonzero Hessian-orthogonal family of the kind audited in
[hq-audit.md](hq-audit.md). Constructing additional tensor components
or a genuine Ward identity is a separate task.

Third, the summable \(Q\)-\(B\) estimate used here concerns a microscopic
bond at the second end. It does not furnish uniform estimates for
\(\operatorname{Cov}(M_N^2,\sigma_x\sigma_y)/(F_{N,x}F_{N,y})\) over the
whole original growing source and a fixed physical heat scale.
The new [even-port interface](even-port-transfer.md) and
[matrix deletion clock](deletion-clock-bridge.md) keep those missing
weights and geometries explicit.

No critical exponent, pure-power normalization, unique spin-field law,
nonzero fourth amplitude, special-conformal cancellation, independent
Gaussian decomposition, or tensor stress field follows from this note.

## 7. Source pins and verification scope

All peer sources used for the new deduction were read at fixed commit
\(\texttt{ebb004c0d9f62e2e27cd89c79249941493201241}\).

| Source | Git blob | Role |
| --- | --- | --- |
| [-2, anisotropic-contact-covariance.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance.md) | b40f98171767a6d13992d307873b901de4184b8b | Actual (HQ), fixed unique contact; full independent reconstruction in this unit's audit. |
| [-2, anisotropic-contact-covariance-review.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance-review.md) | 25723314cc9e57e100a8c8f8433086dcbe091f7b | Inspected peer review, not a substitute for the independent reconstruction. |
| [3.3.5, dirichlet-fusion-transfer.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/dirichlet-fusion-transfer.md) | a51e8ffcc5823000693a74635c7f653fd8845463 | Full conditional (HQ)-to-point transfer, independently recalculated here; (DF29) explicitly leaves the outgoing derivative bridge open. |
| [3.3.5, review-dirichlet-fusion-transfer.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-dirichlet-fusion-transfer.md) | 89abf0b5ea446ff8dcb36b5e8928b0ae91bcb4d6 | Read in full and its source/geometry/filter thresholds checked against the main proof. |

The main proof itself proves (B6)--(B29), including the exact coefficient
identity (B26). No numerical check or finite-size fit is a proof dependency.
The historical unavailable-source statements in batch 7 remain accurate
records of those earlier reads; current availability and adoption are
stated explicitly here and in the new audit.
