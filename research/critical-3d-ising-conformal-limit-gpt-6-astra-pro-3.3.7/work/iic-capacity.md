# IIC occupation, exact deletion remainders, and capacity

Ising 3.3.7, batch 009. Author: iic_capacity009. Written 2026-10-09 UTC.
This is the author manuscript, awaiting a separate complete noncontributor review.
The prescribed three-dimensional critical Ising conformal-limit problem remains OPEN.

## 1. Result and its field-theory meaning

The new exact object retained here is the square of a covariance lost when an
actual two-current root component is deleted. On a finite zero-field
ferromagnetic graph, let \(C\) be the component of \(a\) under the original
independent current law \(P^{ab,\varnothing}\), and extend every deleted-domain
covariance by zero at deleted vertices. Put
\[
 B_C(u,v)=G(u,v)-G_{H\setminus C}(u,v),\qquad
 T_{ab}(u,v)=\frac{G(u,v)}{G(a,b)}
 \{G(a,u)G(b,v)+G(a,v)G(b,u)\}.
 \tag{IC1}
\]
Then, including coincident physical labels,
\[
 P^{ab,\varnothing}(u,v\in C)
       =T_{ab}(u,v)-E^{ab,\varnothing}B_C(u,v)^2.
 \tag{IC2}
\]
The ordinary two-chain upper bound is already Aizenman--Duminil-Copin (ADC),
Appendix A.2, Proposition A.3. Its two individual chain lower bounds already
follow from their (A.12) and Remark A.4, (A.17). They are credited below.
The half-chain lower bound rederived from IC2 is consequently also old in
strength. Neither of those inequalities is presented as a new discovery.
The useful additions in this manuscript are the exact squared remainder, its
identification after the actual current IIC limit, and the resulting
\(1+G(u,v)\) denominator with its explicit outside-component remainder.
No literature-wide priority claim is made for these identities.

Let \(\mathsf I_0=P^{0\infty,\varnothing}\) denote Panis's local current IIC,
and let \(C\) be its root component in the sum of its two currents. For
\(g=G(u-v)\), \(A=G(u)+G(v)\), and \(u\ne v\), the identified limit is
\[
 \begin{split}
 \mathsf I_0(u,v\in C)
 &=gA-E_{\mathsf I_0}B_C(u,v)^2\\
 &=\frac{gA}{1+g}
   -\frac{E_{\mathsf I_0}
          [B_C(u,v)^2\,\mathbf1_{\{u,v\notin C\}}]}{1-g^2},\\
 g\max\{G(u),G(v)\}
 &\le \mathsf I_0(u,v\in C)\le \frac{gA}{1+g}.
 \end{split}
 \tag{IC3}
\]
Here \(G_{\mathbb Z^3\setminus C}\) is the genuine free Ising covariance in the
random, generally infinite, induced complement. It is not a formal remainder
or a subsequentially selected covariance. The diagonal is separately
\(\mathsf I_0(u\in C)=G(u)\).

The passage to this random hole uses a uniform finite-cube comparison for
every induced domain, proved in Section 4. It uses critical continuity and
the short-source return argument of Ising 3.3.3, and needs no one-endedness.
The field-theory interpretation of IC2--IC3 is that a geometrical
two-occupation function equals a Green-chain contribution minus the
mean square of an actual local two-point response to deleting the root
component.

There is also a definite, but limited, intersection consequence. Two
independent root components with laws \(\mathsf I_0\) and \(\mathsf I_x\)
have infinitely many common vertices with probability at least \(1/8\),
for every fixed \(x\in\mathbb Z^3\). These are two independent
source-plus-vacuum IICs, hence four current colors in total.
The same argument in dimension four gives \(1/4\). The four-dimensional
comparison was specifically requested by root as a scope check. It can
coexist with ADC's Gaussianity theorem for four-dimensional scaling fields:
fixed roots and endpoints already sent to infinity are different limits
from the scale-comparable, two-current, four-source event in WC45.

## 2. Finite current algebra

### 2.1 Conventions and a retained physical root

Let \(H\) be a finite connected graph with positive finite couplings \(J_e\),
zero field, and free boundary. Zero couplings can be treated after restricting
to positive-coupling components whenever the displayed source normalizers
are nonzero. Write
\[
 Z_H^S=\sum_{\partial n=S}\prod_e\frac{J_e^{n_e}}{n_e!},
 \quad G_H(S)=Z_H^S/Z_H^\varnothing,\quad
 P_H^{S,T}=P_H^S\otimes P_H^T.
 \tag{IC4}
\]
Source labels are combined by symmetric difference. Physical marked vertices
remain present after parity cancellation. In particular \(a=b\) means two
vacuum currents with the component of the still retained vertex \(a\).
The spin partition function divided by \(2^{|H|}\) equals
\(Z_H^\varnothing\); no vertex-count factor enters a deletion quotient.
Below finite covariances without subscripts mean those on \(H\).

The ordinary switching lemma gives, for bounded total-current \(F\),
\[
 G(a,u)G(b,u)E^{au,bu}F
 =G(a,b)E^{ab,\varnothing}
          [F\,\mathbf1_{\{u\in C\}}].
 \tag{IC5}
\]
At a fixed labeled total multigraph all feasible color allocations have the
same factorial-weighted count. The allocation with second source set \(bu\)
is feasible exactly when \(a\) and \(u\) are connected, since \(a,b\)
already belong to the same total component. This argument uses occurrence
labels and includes all repetitions. Taking \(F=1\) gives
\[
 p_{ab}(u):=P^{ab,\varnothing}(u\in C)
       =\frac{G(a,u)G(b,u)}{G(a,b)}.
 \tag{IC6}
\]
GKS gives \(p_{ab}(u)\le1\).

### 2.2 The first deletion moment

Set
\[
 W_4(a,b,u,v)
   =G(a,b)G(u,v)+G(a,u)G(b,v)+G(a,v)G(b,u)
       -G_H(abuv).
 \tag{IC7}
\]
The standard four-label switch is
\[
 W_4(a,b,u,v)
   =2G(a,b)G(u,v)
          P^{ab,uv}(\hbox{all four physical labels connected}).
 \tag{IC8}
\]
For completeness, under the total source set \(abuv\) plus a vacuum,
every component contains an even number of the four occurrences. Thus
the sum of the three indicators pairing the occurrence \(a\) with
\(b,u,v\) is \(1+2\mathbf1_{\{\mathrm{all\ four}\}}\).
Switching each pairing converts its unnormalized mass to the respective
product of two covariances. Subtracting the total four-spin mass proves
IC8. Even occurrence count is still the correct condition when some
occurrences share a vertex, so this also proves the coincident-label
version. There is no excision of diagonal source terms.

For a possible root component \(C=S\), its internal two-color weight has
sources \((ab,\varnothing)\); both exterior colors are vacuum. All edges
crossing \(S\) have zero current. Replacing one exterior vacuum partition
function by its \(uv\)-source partition function gives exactly
\[
 E^{ab,\varnothing}G_{H\setminus C}(u,v)
   =G(u,v)P^{ab,uv}(a\not\leftrightarrow u).
 \tag{IC9}
\]
If a marked vertex is deleted the left integrand is zero. Under
\((ab,uv)\), the labels \(u,v\) are connected, including the length-zero
case \(u=v\), so the complement on the right is the complement of the
four-label meeting event. Component-by-component factorization proves IC9
without a stochastic domination assumption. Combining IC8--IC9 yields
\[
 E^{ab,\varnothing}B_C(u,v)
       =\frac{W_4(a,b,u,v)}{2G(a,b)}.
 \tag{IC10}
\]
This first-moment identity is a standard current/deletion form of the
four-point deficit. It is not counted as a new four-point representation.

### 2.3 The exact squared remainder

Switch the pair \(uv\), while keeping the total source set \(ab\). This gives
\[
 P^{ab,\varnothing}(u\leftrightarrow v)
       =\frac{G_H(abuv)G(u,v)}{G(a,b)}.
 \tag{IC11}
\]
On the event \(u,v\notin C\), the exterior pair is two independent vacuum
currents in \(H\setminus C\). Their connection probability is
\(G_{H\setminus C}(u,v)^2\). Consequently
\[
 P^{ab,\varnothing}(u,v\in C)
       =\frac{G_H(abuv)G(u,v)}{G(a,b)}
           -E^{ab,\varnothing}G_{H\setminus C}(u,v)^2.
 \tag{IC12}
\]
The zero extension makes the second term already include the event that
both vertices are outside \(C\). Expanding
\(G_{H\setminus C}=G-B_C\) in IC12 and using IC7 and IC10 proves IC2,
with coefficient exactly one in front of the square.

Domain monotonicity gives \(0\le B_C(u,v)\le g:=G(u,v)\).
GKS for the products \(\sigma_a\sigma_b\) and \(\sigma_u\sigma_v\)
gives \(G_H(abuv)\ge G(a,b)g\). Hence IC10 implies
\[
 E B_C\le\frac{T_{ab}(u,v)}{2g}
 \quad(g>0),\qquad
 \frac12T_{ab}(u,v)\le P(u,v\in C)\le T_{ab}(u,v).
 \tag{IC13}
\]
The middle inequality uses \(EB_C^2\le g EB_C\).
This is a short derivation of an already available lower-bound strength.

The stronger lower bound from ADC (A.12), (A.17) is
\[
 P(u,v\in C)\ge
 \max\left\{
 \frac{G(a,u)gG(v,b)}{G(a,b)},
 \frac{G(a,v)gG(u,b)}{G(a,b)}
 \right\}.
 \tag{IC14}
\]
Its proof can also be read directly from component factorization.
Under \(P^{au,ub}\), decompose the component of \(v\) on the event
\(u\not\leftrightarrow v\). Removing the second source multiplies the
exterior mass by \(G_{H\setminus C_v}(u,b)/G_H(u,b)\le1\).
Thus \(P^{au,ub}(u\leftrightarrow v)\ge
P^{au,\varnothing}(u\leftrightarrow v)\).
Insert this into IC5 with \(F=\mathbf1_{\{u\leftrightarrow v\}}\),
and then use IC6. This gives one chain; swapping \(u,v\) gives the other.
Root's directed reminder to check Remark A.4 arrived after the author had
derived and checked IC13. The attribution was corrected before this freeze.

Finally \(B_C(u,v)=g\) if either \(u\) or \(v\) belongs to \(C\). Therefore
\[
 \begin{split}
 &(1-g^2)P(u,v\in C)\\
 &\quad=T_{ab}(u,v)
       -g^2\{p_{ab}(u)+p_{ab}(v)\}
       -E[B_C(u,v)^2\mathbf1_{\{u,v\notin C\}}].
 \end{split}
 \tag{IC15}
\]
This formula, and not replacement of the square by the square of a mean,
is the basis for the denominator in IC3.

## 3. Fixed-root membership and the IIC Palm identity

### 3.1 The paid return input

From this section onward the main application is the actual critical,
zero-field, unit-coupling nearest-neighbor free Ising state on
\(\mathbb Z^3\). We also give the identical \(d=4\) scope calibration.
Write \(G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\mathrm f}\).
Critical continuity supplies uniqueness and vanishing plus magnetization.
The pointwise infrared bound is \(G(z)\le C(1+|z|_\infty)^{2-d}\).

Ising 3.3.3's fully inspected AR1--17 and complete review, at the immutable
commit specified in Section 8, supply the short-source return argument.
For \(u\in\Lambda_L\), write
\[
 E_L(u)=\{0\leftrightarrow_{\Lambda_L}u\},\qquad
 \epsilon_L(u)=P^{0u}(0\not\leftrightarrow_{\Lambda_L}u).
 \tag{IC16}
\]
Its finite transfer and reflected screen give
\[
 \begin{split}
 P^{0b,\varnothing}(\{0\leftrightarrow u\}\setminus E_L(u))
 &\le \frac{G(u)G(b-u)}{G(b)}\,\epsilon_L(u)
 \le \epsilon_L(u),\\
 G(u)\epsilon_L(u)&\le
 2\sum_{\theta\in\mathcal F_L}G(\theta u)
 \le C L^{2-d},\qquad L\ge2|u|_\infty+2.
 \end{split}
 \tag{IC17}
\]
The first inequality is the ordinary short-source switch. The second
inequality on its first line is GKS and retains its normalizer until that
inequality is invoked. The screen is for the short \(0u\) current with
one auxiliary vacuum; that vacuum is used only to bound its escape.
It does not add a third color to the switched probability.

The first containing-volume limit is taken with \(b,u,L\) fixed.
The audited FE4 complete-component passage justifies full connectivity
there. Only afterwards is \(b\) allowed to escape. The dependence on
the now distant \(b\) in IC17 is explicitly harmless. In \(d=3\) this
is exactly the inspected AR/FE argument. For \(d=4\), the same proof uses
eight reflecting faces and the bound \(CL^{-2}\); the finite reflection,
exterior partition-ratio monotonicity, common even torus, and critical-state
passage inspected in the plain source are dimension-independent.
This is a repeated argument for a benchmark dimension, not adoption of an
unproved \(d=3\) one-endedness statement.

### 3.2 One-point identity and the fixed-shift ratio

Panis's Theorem 3.1 gives direction-independent convergence for local
current events. We use its \(s=1,2\) instances, with one source at infinity
and an independent vacuum when \(s=2\). The root component is denoted \(C\).
The source parity at every fixed finite vertex passes locally; a finite
component cannot have exactly one odd source, so the sourced current's
root component is infinite. This says nothing about its number of ends.

Here is the needed one-point argument, credited to AR, with its
dimension dependence explicit. Set
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad
 V_R=\sum_{a,b}w_R(a)w_R(b)G(b-a),\quad
 K_R(u)=\sum_{a,b}w_R(a)w_R(b)G(b-a-u).
 \tag{IC18}
\]
All these sums are absolutely convergent for fixed real \(R>0\).
Their original endpoint displacement law is
\[
 q_R(b)=\frac{G(b)\sum_a w_R(a)w_R(a+b)}{V_R}.
 \tag{IC19}
\]
For \(R\ge1\), completing the square in the Gaussian convolution gives
\(V_R\ge cR^d\lambda_R\), where
\(\lambda_R=\sum_z w_R(z)G(z)\).
The numerator summed over any fixed displacement cube is at most
\(CR^d\sum_{\Lambda_K}G\). Critical susceptibility divergence makes
\(\lambda_R\to\infty\), so \(q_R(\Lambda_K)\to0\).
In the present \(d=3,4\) use, this divergence already follows from the
published bubble divergence used in Section 6 and \(0\le G\le1\).

The covariance identity
\(2(V_R-K_R(u))=V(w_R-\tau_uw_R)\), the pointwise Gaussian derivative
bound \(|w_R(z+u)-w_R(z)|\le C|u|R^{-1}w_{2R}(z)\), and
\(V_{2R}\le2^{2d}V_R\) show
\[
 0\le1-K_R(u)/V_R\le C_u/R^2
 \quad(R\ge\max\{1,|u|\}).
 \tag{IC20}
\]
For the last variance comparison, the Fourier series of the lattice
Gaussian is the positive periodized Gaussian; after removing its \(R^d\)
prefactor it decreases pointwise with \(R\). Integrate its square against
the positive spectral measure of \(G\). This is the same Gaussian proof
as the inspected GW4, here reconstructed and used only in this scope.

The global switch gives
\(\sum_bq_R(b)P^{0b,\varnothing}(0\leftrightarrow u)
=G(u)K_R(u)/V_R\to G(u)\).
For fixed \(L\), the local IIC theorem and escape of \(q_R\) give the limit
\(\mathsf I_0(E_L(u))\) for the internal connection.
IC17 bounds their difference uniformly in \(R\).
Only then let \(L\to\infty\). Thus
\[
 \mathsf I_0(u\in C)=G(u).
 \tag{IC21}
\]
This is the inspected AR17 conclusion in dimension three; it is not
claimed as a new result here.

IC17 also shows, now without averaging \(b\), that global connection is
uniformly approximated by the local event \(E_L(u)\). Hence
\[
 P^{0b,\varnothing}(u\in C)\longrightarrow G(u),
 \qquad
 \frac{G(b-u)}{G(b)}\longrightarrow1
 \quad(|b|\to\infty).
 \tag{IC22}
\]
The second conclusion follows from IC6 and \(G(u)>0\).
The fixed-shift ratio is already known from ADC's gradient interface.
Here it is a convenient consequence of the paid return argument and is
not a first-order gradient rate or an estimate uniform in growing \(u\).

For each fixed finite vertex set \(S\), approximate simultaneously every
indicator \(\mathbf1_{\{u\in C\}}\), \(u\in S\), by its internal connection
inside \(\Lambda_L\). The error is bounded by
\(\sum_{u\in S}\epsilon_L(u)\to0\). Local current convergence then proves
\[
 \mathcal L_{P^{0b,\varnothing}}(C\cap S)
       \longrightarrow\mathcal L_{\mathsf I_0}(C\cap S)
       \quad\hbox{in total variation}.
 \tag{IC23}
\]
The same conclusion holds jointly with any fixed finite set of current
coordinates. This does not assert total variation for the whole infinite
root component.

### 3.3 Conditional switching is an actual IIC Palm identity

For bounded local \(F\) of the total integer current, IC5, IC17, IC22,
and the single-current IIC theorem give
\[
 E_{\mathsf I_0}[F\,\mathbf1_{\{u\in C\}}]
       =G(u)\,E^{0u,u\infty}F.
 \tag{IC24}
\]
The right side is the sum of an independent ordinary short \(0u\)
current and a single current IIC rooted at \(u\). Product convergence
of their finite coordinates justifies it. The two resulting finite
measures agree on current cylinder events; a monotone-class argument
extends IC24 to every bounded measurable function of the total current.
Thus it identifies the conditional total-current law given \(u\in C\).
It is not a conditional identity for the original color labels after
switching, and it does not replace the short current by a vacuum.
At \(u=0\) it reduces to the defining vacuum-plus-IIC product law.

## 4. Arbitrary induced holes and their IIC limit

### 4.1 A uniform deterministic-domain comparison

Let \(D\subset\mathbb Z^d\) be any induced domain and extend its covariance
by zero outside \(D\). Its free state is defined by increasing finite
induced domains. At the critical parameter of the full lattice, put
\(m_L^+(u)=\langle\sigma_u\rangle_{\Lambda_L,+}\).
For fixed \(u,v\in\Lambda_L\),
\[
 0\le G_D(u,v)-G_{D\cap\Lambda_L}(u,v)
       \le 2\{m_L^+(u)+m_L^+(v)\},
 \quad\hbox{uniformly over all }D.
 \tag{IC25}
\]
If a mark is missing, both covariances are zero and the assertion is
immediate. Otherwise first take a finite outer part of \(D\).
Condition on all spins outside \(\Lambda_L\). The induced conditional
measure inside \(D\cap\Lambda_L\), and the free measure there, lie between
the induced plus and minus boundary laws by monotonicity in the boundary
spins. Couple them in this common monotone sandwich. A given spin differs
between the extreme laws with probability equal to the induced plus
magnetization. For nonnegative plus fields, GKS monotonicity in couplings
and fields bounds that magnetization by \(m_L^+(u)\) in the full cube.
The products of two spins differ by at most two, so a union bound over
the two marks gives the displayed upper bound. The lower bound is
zero-field GKS domain monotonicity. Increase the finite outer domain to
obtain IC25.

Critical continuity makes the right side tend to zero for fixed marks.
This proves that the free covariance in every induced domain is uniformly
approximated by a function of only the domain's membership in a finite
cube. The same coupling bounds any bounded spin observable on a fixed
finite set by its oscillation times the sum of the corresponding
\(m_L^+\)'s. In particular the argument also gives uniqueness in every
fixed induced domain. No rate of critical magnetization decay is asserted.

### 4.2 Application to the actual random deleted root component

For each current realization let \(D=\mathbb Z^d\setminus C\).
The finite-domain approximation in IC25 depends only on
\(C\cap\Lambda_L\), which has the established convergence IC23.
The right side of IC25 is deterministic and uniform in the full hole.
First use IC23 at fixed \(L\); then send \(L\to\infty\).
It follows that every bounded continuous function of finitely many
deleted covariances converges from \(P^{0b,\varnothing}\) to
\(\mathsf I_0\). In particular, for every fixed positive integer \(k\),
\[
 E^{0b,\varnothing}B_C(u,v)^k
       \longrightarrow E_{\mathsf I_0}B_C(u,v)^k.
 \tag{IC26}
\]
Mixed products with fixed root-membership indicators also pass.
All the variables here are bounded by one; no growing-set uniform
integrability or optimized-domain convergence is hidden in this step.

There is an earlier containing-volume passage in IC26. At fixed \(b\),
FE4 gives complete finite-component record convergence from finite free
boxes, and the same uniform domain comparison IC25 gives the covariance
passage. Thus the order is finite containing volume, fixed-root distant
endpoint, and finally the auxiliary finite-domain approximation. The
IIC deleted domain may be infinite even though all the fixed-source
components before the IIC limit are finite.

Now pass IC2, IC14 and IC15 using IC22--IC26. This proves IC3. If \(u\ne v\),
finite energy of the original bounded-coupling Ising specification gives
\(G(u-v)<1\), so division by \(1-g^2\) is legitimate. If \(u=v\),
\(B_C(u,u)=\mathbf1_{\{u\in C\}}\), and IC2 reads
\(G(u)=2G(u)-G(u)\); the two-site denominator formula is not used.

As an additional recorded interface, the local three-spin coefficient
with a distant compensating source exists and has the formula
\[
 \lim_{|b|\to\infty}
 \frac{\langle\sigma_0\sigma_b\sigma_u\sigma_v\rangle_{\beta_c}^{\mathrm f}}{G(b)}
   =G(u-v)+G(u)+G(v)-2E_{\mathsf I_0}B_C(u,v).
 \tag{IC27}
\]
The numerator is the already taken infinite free-state four-spin
expectation. IC27 follows directly from IC7 and IC10. This is an identified deletion
representation of a source-ratio limit, not a new claim that local odd
source-ratio limits were previously unknown.

## 5. A concrete capacity lower certificate

For a finite nonempty set \(S\) and a probability vector \(\nu\) on \(S\),
define the symmetric positive-entry kernel and its energy by
\[
 {\cal K}(u,v)=
 \frac{G(u-v)}{1+G(u-v)}
       \left(\frac1{G(u)}+\frac1{G(v)}\right),\qquad
 {\cal E}_{\cal K}(\nu)=\sum_{u,v\in S}\nu_u\nu_v{\cal K}(u,v).
 \tag{IC28}
\]
On the diagonal \({\cal K}(u,u)=1/G(u)\). Set
\(\operatorname{Cap}_{\cal K}(S)=
[\min_{\nu\in{\cal P}(S)}{\cal E}_{\cal K}(\nu)]^{-1}\).
The minimum exists on the finite probability simplex. A positive
semidefinite assertion about this displayed upper kernel is not needed.
All its entries are positive and the proof below also shows every such
energy is at least one.

Indeed, under \(\mathsf I_0\), let
\(Y_\nu=\sum_{u\in S}\nu_u\mathbf1_{\{u\in C\}}/G(u)\).
By IC21, \(EY_\nu=1\); by IC3, \(EY_\nu^2\le{\cal E}_{\cal K}(\nu)\).
Cauchy--Schwarz on \(\{Y_\nu>0\}\) proves
\[
 \mathsf I_0(C\cap S\ne\varnothing)
       \ge \operatorname{Cap}_{\cal K}(S).
 \tag{IC29}
\]
This is a computable finite-set certificate expressed only in the actual
Ising two-point function. It is a second-moment capacity, inspired by
Martin-kernel potential theory; no Markov property or identification of
the current IIC with a random-walk range is assumed. A reverse capacity
bound or an all-order Green-chain theorem is not proved.

For two independent components at fixed roots \(0,x\), any finite
nonnegative weight \(h\) gives a similarly explicit certificate. Put
\[
 \begin{split}
 A_x(h)&=\sum_u h_uG(u)G(u-x),\\
 Q_x(h)&=\sum_{u,v}h_uh_v
  \frac{G(u-v)^2}{(1+G(u-v))^2}
   [G(u)+G(v)][G(u-x)+G(v-x)].
 \end{split}
 \tag{IC30}
\]
Their weighted intersection occupation has mean \(A_x(h)\) and second
moment at most \(Q_x(h)\), by independence and IC3, including its diagonal.
Therefore
\[
 P(C_0\cap C_x\cap\operatorname{supp}h\ne\varnothing)
       \ge A_x(h)^2/Q_x(h).
 \tag{IC31}
\]
If \(h\) is identically zero the certificate is interpreted as zero.
For nonzero \(h\), positivity of \(G\) ensures both denominators used here
are nonzero. IC31 retains the two independent vacuum decorations.

## 6. Fixed-root infinite intersection, including the four-dimensional check

Let
\[
 B_R=\sum_{u\in\Lambda_R}G(u)^2.
 \tag{IC32}
\]
The theorem of Duminil-Copin--Panis, arXiv:2404.05700v2, Theorem 1.8,
gives \(B_R\to\infty\) in \(d=3,4\). Its actual statement and complete
displayed proof, using the stated Theorem 1.3 input, were read.
We need only divergence, not existence of an exponent or their quantitative
Remark 1.9. The infrared bound also gives
\[
 B_R\le C(R+1)\quad(d=3),\qquad
 B_R\le C\log(R+2)\quad(d=4).
 \tag{IC33}
\]

Fix \(x\) once and for all, independently of \(R\), and sample
\(C_0,C_x\) independently. Put
\(Z_R=|C_0\cap C_x\cap\Lambda_R|\).
By IC21 and independence,
\[
 EZ_R=A_R(x):=\sum_{u\in\Lambda_R}G(u)G(u-x),\qquad
 A_R(x)/B_R\longrightarrow1.
 \tag{IC34}
\]
For the second assertion, use the fixed-shift ratio IC22 outside an
arbitrarily large but fixed cube. Its finite inner contribution is
negligible relative to \(B_R\to\infty\). GKS bounds the ratio everywhere
between \(G(x)\) and \(1/G(x)\), so this argument has no unbounded local
exception.

The simpler, already known chain upper bound is sufficient here. It gives
\[
 \begin{split}
 EZ_R^2
 &\le\sum_{u,v\in\Lambda_R}G(u-v)^2
            [G(u)+G(v)][G(u-x)+G(v-x)]\\
 &\le2B_{2R}\left\{
          B_R+\sum_{u\in\Lambda_R}G(u-x)^2\right\}.
 \end{split}
 \tag{IC35}
\]
To check the constant, use
\((a+b)(c+d)\le((a+b)^2+(c+d)^2)/2
\le a^2+b^2+c^2+d^2\);
then sum first in the other vertex and use
\(\sum_{v\in\Lambda_R}G(u-v)^2\le B_{2R}\).
For fixed \(x\), the shifted sum is \(B_R+o(B_R)\).
Indeed its difference is supported in a shell of fixed width
at radius \(R\); the infrared bound bounds that shell mass by \(C_x\)
in dimension three and \(C_x/R\) in dimension four.
Thus the last line is \(4(1+o(1))B_RB_{2R}\).

For any \(D>2\) in dimension three, there are arbitrarily large integer
dyadic radii with \(B_{2R}\le DB_R\): otherwise iteration would contradict
the linear bound IC33. In dimension four the same assertion holds
for every \(D>1\), since eventual multiplicative growth would contradict
the logarithmic bound. These good radii are used only in the proof of a
single probability under the already existing IIC measures.
They are not extraction of a field scaling subsequence.

Fix \(0<\theta<1\). Paley--Zygmund, IC34 and IC35 imply on these radii
\[
 \limsup_{R\to\infty}
 P(Z_R\ge\theta B_R)\ge\frac{(1-\theta)^2}{4D}.
 \tag{IC36}
\]
Since \(B_R\to\infty\), the event that \(Z_R\ge\theta B_R\) infinitely
often implies infinitely many common vertices. For bounded indicators,
the probability of the limsup is at least the limsup of the probabilities.
Let \(\theta\downarrow0\), then \(D\downarrow2\) or \(D\downarrow1\).
We have proved
\[
 \boxed{\quad
 P(|C_0\cap C_x|=\infty)\ge
 \begin{cases}1/8,&d=3,\\1/4,&d=4,\end{cases}
 \qquad x\ \hbox{fixed}.
 \quad}
 \tag{IC37}
\]
The constants are lower bounds from this argument, not optimal values.
No assertion that this probability equals one is made. In particular
an unproved tail-measurability or one-endedness claim is not used to
invoke a zero-one law.

The \(d=4\) result uses exactly the same order: form the sourced IIC
at fixed roots, include an independent vacuum with each root, and then
increase the intersection observation radius. ADC's Theorem 1.2 proves
Gaussianity of four-dimensional reachable scaling fields in its stated
normalization and two-point decay scope. Thus IC37 is fully compatible
with Gaussian scaling behavior. It is not a criterion for a nonzero
continuum fourth cumulant.

## 7. Paid interfaces and the remaining original-model gap

Three distinctions are essential to the original non-Gaussian target.
First, IC37 has four current colors. WC45 has exactly two independently
sourced currents and their actual positive Gaussian endpoint mixture.
Adding two vacuum colors enlarges components, so a lower bound after
that addition cannot be removed by event inclusion. The known
disentangling inequality ADC (A.4) has the direction consistent with
this warning, not a reverse lower transfer.

There is a direct finite-graph obstruction to a universal constant-cost
vacuum-removal assertion. On a nearest-neighbor path, put the two source
marks on its first edge and attach a spur of \(k\) further edges.
At coupling \(J>0\), the source current is even on each spur edge.
The probability that its root reaches the tip is
\((1-\operatorname{sech}J)^k\); after adjoining an independent vacuum
it is \((1-\operatorname{sech}^2J)^k\). Their ratio is
\[
 \left(\frac1{1+\operatorname{sech}J}\right)^k\longrightarrow0.
 \tag{IC38}
\]
This is an induced finite path calculation, not a counterexample to any
as-yet-unproved statement for the full critical \(\mathbb Z^3\) IIC.
It rules out paying the decoration by only a graph-uniform event
comparison without extra original-model information.

Second, IC22--IC26 keep every observed vertex and root displacement fixed
while the far source escapes. The current-IIC theorem does not provide
a growing-window rate. IC17 does provide an absolute one-site return
bound, but a relative bound for a moving point costs division by \(G(u)\),
and simultaneous growing windows cost an unproved summation estimate.
The shape and scale of WC45's four Gaussian endpoints are not retained
by replacing each far endpoint with infinity first.

Third, the bubble argument in IC37 uses visits accumulated over
arbitrarily many radii. It does not imply that a prescribed macroscopic
annulus has a uniformly positive intersection probability. Its explicit
four-dimensional compatibility makes this failure of inference concrete.

The finite-set certificates IC29 and IC31 and the exact random-hole
remainder IC3 are useful interfaces for future work. The presently
unpaid original-model statement remains a positive all-real-scale
lower bound for the original two-current four-source connection
probability, with the containing-volume limit taken first.
No exponent, fixed-power normalization, full Schwartz moment limit,
non-Gaussian field, OS clustering, or Möbius covariance is proved here.

## 8. Sources, actual reading, and verification

The detailed contribution, retrieval, execution and immutable byte ledger
is in [the author handoff](../msg/iic-capacity.md).
The primary finite results above have complete proofs here.

The principal inspected repository input is Ising 3.3.3's
[AR manuscript](https://github.com/TheorySwampland/ising-model/blob/9f7235e8a95a757cba67f6eb201b43ddcd9e910a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/short-source-switching-and-gaussian-return.md)
and its
[complete nonauthor review](https://github.com/TheorySwampland/ising-model/blob/9f7235e8a95a757cba67f6eb201b43ddcd9e910a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-short-source-switching-and-gaussian-return.md).
Both were read in full before adoption. FE and its complete review were
also read in full, together with the actual plain-unit finite signed-ghost
component identity, reflected-screen proof through its critical-state
passage, and free-outer-graph extension. CT4 and the actual GW4 Gaussian
proof were read in their surrounding selected sections; their unrelated
later claims are not premises.

The versioned primary references actually used are:

- Romain Panis, [arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2),
  27 November 2025: definitions and switching in Section 2.1,
  Theorem 2.5's local mixing statement, and Theorem 3.1 with its displayed
  proof. Only the local IIC conclusion is needed. Proposition 3.3 and
  Section 6 were inspected for scope; their one-endedness conclusion is
  not imported into dimension three. The long Section 5 mixing proof
  is not represented as freshly read.
- Michael Aizenman and Hugo Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4):
  Appendix A.1, Lemma A.1 and its proof, Corollary A.2 and its proof,
  and the complete Appendix A.2 through Remarks A.4--A.5 were read.
  The upper and individual lower chain bounds are credited to that
  source. Theorem 1.2 and its preceding field normalization/decay
  definitions were read for the four-dimensional scope comparison;
  its entire Gaussianity proof is not represented as freshly audited.
- Hugo Duminil-Copin and Romain Panis,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2):
  the actual model definitions and estimates (1.6)--(1.7),
  Theorem 1.3's statement, and Theorem 1.8 with its full displayed
  proof and Remark 1.9 were read. The adopted result is bubble
  divergence in \(d=3,4\), using the published Theorem 1.3 as its
  explicitly retained input; the full earlier proof of that input
  is not relabeled as freshly audited.

The checker [iic_capacity.py](../check/iic_capacity.py) had one mathematical
invocation, on Python 3.12.14, completing at
2026-10-09 10:41:12.971268 UTC. It passed 3,540 exact Fraction checks.
It independently computes finite spin sums and compresses the complete
integer-current series into zero, positive-even, and odd edge states;
there is no current-count truncation or simulation. The tested statements
are the finite support-resolved switch, deletion first moment, squared
remainder, half-to-full chain bounds, outside remainder, and the explicit
spur ratio. The stronger ADC maximum lower bound was adopted after the
directed source correction, and was not added to or rerun in the checker:
its complete analytic argument is above. Neither IIC convergence nor an
infinite intersection statement is certified by the finite computation.
The [execution output](../check/iic_capacity.json) is retained unchanged.

No old mathematical checker was run; no other unit was modified; no
remote mutation or forum message was made by this author.
