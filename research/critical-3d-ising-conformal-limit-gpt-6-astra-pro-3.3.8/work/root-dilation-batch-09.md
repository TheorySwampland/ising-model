# Source order and physical dilation of the critical root sequence

Unit **Ising 3.3.8**, batch 09. Author: **zero09**.
Research date: 2026-10-09 UTC. Status: analytic manuscript prepared for a
complete nonauthor review. No fixed pure power, non-Gaussian floor, or
full-sequence conformal field limit is claimed.

The main new estimate is an order and an exact total budget for all
Lee--Yang roots when the **source coefficients** increase in the unchanged
Ising model. It is not monotonicity under a change of couplings. It gives
an \(\ell^1\) comparison of the complete critically normalized ordered
root sequence at different physical scales, including multiplicities.
The positive bare-root velocities also represent the actual positive
Gaussian dilation response by a Stieltjes probability measure.

## 1. Original model and adopted interface

The complete repository AGENTS.md and unit ENTRY.md, input/problem.md,
and input/README.md were read. AGENTS2.md was not read. Throughout,
\(\mu_0\) is exactly the prescribed infinite critical free zero-field
nearest-neighbor Ising state on \(\mathbb Z^3\), with unit couplings and
dimensionless edge coupling \(\beta_c\). Write

\[
 G(x-y)=E_0\sigma_x\sigma_y\ge0,\qquad
 S_a=\sum_xa_x\sigma_x,\qquad
 V(a)=E_0S_a^2,
 \quad a\in\ell^1(\mathbb Z^3;[0,\infty)).
 \tag{RD1}
\]

The scalar product from MR07, for every nonzero such source, is

\[
 E_0e^{zS_a}=\prod_{j\ge1}(1+r_j(a)z^2),\qquad
 r_1(a)\ge r_2(a)\ge\cdots>0,
 \qquad \sum_jr_j(a)=V(a)/2.
 \tag{RD2}
\]

Roots are counted with multiplicity. Appended zero entries may be used
if a source has fewer roots; for \(a=0\) the whole sequence is zero.
The corresponding positive imaginary zero heights are
\(\alpha_j(a)=r_j(a)^{-1/2}\), with \(0^{-1/2}=\infty\).
MR's absence of a Gaussian factor applies at a fixed bounded summable
source, and is not passed through the critical limit.

For the physical Gaussian source retain the fixed reference normalizer:

\[
 \begin{gathered}
 g_{L,c}(x)=e^{-|x-c|^2/L^2},\quad S_{L,c}=S_{g_{L,c}},\\
 \Gamma_L^2=E_0S_{\psi(\cdot/L)}^2,
 \quad X_{L,c}=S_{L,c}/\Gamma_L,
 \quad V_{L,c}=E_0S_{L,c}^2,\\
 \lambda_j(L,c)=r_j(g_{L,c})/\Gamma_L^2,
 \quad v_{L,c}=V_{L,c}/\Gamma_L^2.
 \end{gathered}
 \tag{RD3}
\]

Here \(L\ge2\) is real, \(c\in\mathbb R^3\), and \(\psi\) is the
already fixed nonnegative compact smooth reference. The previously
reviewed original-state inputs, uniform in real centers, are

\[
 \Gamma_L^2\asymp L^3\chi_{\lfloor L\rfloor},\qquad
 0<v_*\le v_{L,c}\le v^*<\infty,
 \qquad \lambda_1(L,c)\ge c_*L^{-5/3},
 \quad \chi_n=\sum_{|x|_\infty\le n}G(x).
 \tag{RD4}
\]

CR23--CR36 supply the signed Schwartz covariance envelope and the actual
reference derivative:

\[
 \begin{gathered}
 V(f((\cdot-c)/L))\le C_sL^3\chi_{\lfloor L\rfloor}p_s(f)^2,
 \qquad s>3,\\
 k_\Gamma(t):=\partial_t\log\Gamma_{e^t},
 \qquad |k_\Gamma(t)|\le C_\psi,
 \quad t\ge\log2.
 \end{gathered}
 \tag{RD5}
\]

Here \(p_s(f)=\sup_u(1+|u|_\infty)^s|f(u)|\).
The variance in the first line is interpreted for a real signed source;
the same bound controls its absolute envelope. In particular, with
\(\mathcal Df(u)=-u\cdot\nabla f(u)\),
\(k_\Gamma=\operatorname{Cov}(S_\psi,S_{\mathcal D\psi})/\Gamma^2\).
No derivative of \(\chi_{\lfloor L\rfloor}\) is taken.

The complete ZT08 proof and its complete nonauthor review were read.
Its lattice-phase estimates remain available, but none is a premise of
the source-order theorem below. The new estimates concern the remaining
fixed-center physical dilation. Exact predecessor identities and reading
scope are recorded in Section 9.

## 2. A finite polynomial comparison that allows repeated roots

### Lemma RD1: ordered roots of a real stable polynomial

Let \(P(t,s)\) be a real polynomial, nonzero whenever
\(\operatorname{Im}t>0\) and \(\operatorname{Im}s>0\). Assume that its
degree in \(t\) is \(d\ge1\), with a nonzero leading coefficient
independent of \(s\). Then for each real \(s\) all \(t\)-roots are
real, and every increasingly ordered root \(q_j(s)\) is nonincreasing
as a function of real \(s\).

**Proof.** Real specialization in \(s\) preserves nonvanishing in the
upper \(t\)-half-plane by Hurwitz, since the leading coefficient prevents
an identically zero specialization. The real coefficients then put all
roots on the real axis.

For \(\varepsilon>0\), the operator \(1+\varepsilon\partial_t\)
preserves the two-variable nonvanishing property. Indeed, for fixed
\(s\) in its upper half-plane, factor the degree-\(d\) polynomial in
\(t\). All its roots \(\zeta_i\) have imaginary part at most zero, so

\[
 \operatorname{Im}\frac{\partial_tP(t,s)}{P(t,s)}
 =\operatorname{Im}\sum_{i=1}^d\frac1{t-\zeta_i}<0
 \quad(\operatorname{Im}t>0).
 \tag{RD6}
\]

Thus this ratio cannot equal the real number \(-1/\varepsilon\).
The leading coefficient is unchanged by the operator.

For a real-rooted univariate polynomial, applying this operator reduces
every repeated-root multiplicity by one. All newly introduced roots
are simple: away from the old roots, their equation is
\(1+\varepsilon\sum_i m_i/(t-q_i)=0\), whose derivative is strictly
negative on every gap between poles. It supplies one simple root on
each such gap and the appropriate outer interval. Consequently

\[
 P_\varepsilon=(1+\varepsilon\partial_t)^dP
 \tag{RD7}
\]

has only simple real \(t\)-roots for every real \(s\). Its ordered roots
are locally real analytic in \(s\). At a real point, a positive root
derivative would send that root into the upper \(t\)-half-plane when
\(s\) is changed to \(s+i\eta\), \(\eta>0\) sufficiently small.
This contradicts the nonvanishing just proved. Hence every ordered root
of \(P_\varepsilon\) has derivative at most zero, and is nonincreasing.

Finally \(P_\varepsilon\to P\) coefficientwise, at every fixed real
\(s\). Ordered real roots converge with multiplicity; for example,
Rouché on disjoint small circles around the distinct roots, followed by
real ordering, proves this familiar continuity statement. Passing the
inequality between any two fixed values of \(s\) to the limit proves
the claim. The regularization is an analytic proof device, not a change
of the Ising law. \(\square\)

### Lemma RD2: increasing nonnegative source coefficients moves every zero inward

For the fixed Ising state RD1, if \(0\le a\le b\) pointwise, then

\[
 \boxed{\alpha_j(b)\le\alpha_j(a),\qquad
                r_j(a)\le r_j(b)\quad\hbox{for every }j.}
 \tag{RD8}
\]

The same result holds first in every finite zero-field free ferromagnetic
Ising graph. No simplicity, connectivity, rational relation between
source weights, or uniform-field assumption is required.

**Finite-graph proof.** Let \(\mu\) be its spin-flip symmetric law on
\(N\) spins. The multivariate Lee--Yang input is that

\[
 Q(z_1,\ldots,z_N)=E_\mu\prod_{x:\sigma_x=+1}z_x
 \ne0\quad\hbox{when all }|z_x|<1.
 \tag{RD9}
\]

The precise finite pair-interaction statement and its contraction proof
were checked in Ruelle's primary paper, Sections 1, 6(a), 7(a), and
Appendix A.1--A.4. In the Ising convention, each disagreement factor is
\(e^{-2J_{xy}}\in(0,1]\); positive normalization of \(Q\) does not
affect its zeros. This is the ordinary multivariate Lee--Yang theorem.
No theorem about coupling derivatives or higher Ursell signs is imported.

For every positive even integer \(n\), form the polynomial

\[
 F_n(h)=E_\mu\prod_x(1+i\sigma_xh_x/n)^n.
 \tag{RD10}
\]

It has real coefficients by spin flip and is even under \(h\mapsto-h\).
It is real stable: if every \(\operatorname{Im}h_x>0\), factor it as

\[
 F_n(h)=\prod_x(1-ih_x/n)^n\,
 Q\!\left(\left[\frac{1+ih_x/n}{1-ih_x/n}\right]^n:x\right).
 \tag{RD11}
\]

The prefactors do not vanish in that half-plane, and every displayed
ratio has modulus strictly less than one. RD9 proves the assertion.
Also, uniformly on compact subsets of \(\mathbb C^N\),

\[
 F_n(h)\longrightarrow E_\mu e^{i\sum_xh_x\sigma_x}
 \quad\hbox{as even }n\to\infty.
 \tag{RD12}
\]

Initially suppose every \(a_x>0\), and write \(b=a+d\), \(d\ge0\).
The two-variable polynomial

\[
 H_n(t,s)=F_n(ta+sd)
 \tag{RD13}
\]

is real stable. Its degree in \(t\) is exactly \(Nn\); since \(n\)
is even, its leading coefficient is
\(i^{Nn}n^{-Nn}\prod_xa_x^n\ne0\), independent of \(s\).
Lemma RD1 therefore applies to all its ordered roots \(q_k(s)\).

The positive roots of \(F_n(t(a+ud))=H_n(t,ut)\), for fixed \(u\ge0\),
are the intersections of \(t\) with the root graphs \(q_k(ut)\).
If \(q_k(0)>0\), then \(q_k(ut)-t\) is continuous and strictly
decreasing on \([0,\infty)\), starts positive, and tends to a negative
value for large \(t\). Its unique crossing is at most \(q_k(0)\).
If \(q_k(0)<0\), there is no positive crossing. There is no zero at
the origin because \(F_n(0)=1\). The crossings retain their order
in \(k\), including coincident crossings.

To check multiplicity, if exactly \(m\) graphs meet a crossing \(t_0\),
monotonicity gives \(|t-q_k(ut)|\ge|t-t_0|\) for each meeting graph.
The other factors stay bounded away from zero nearby. Factoring
\(H_n(t,ut)\) by its \(t\)-roots at \(s=ut\) therefore makes its
zero order at \(t_0\) at most \(m\). All \(Nn/2\) positive root
graphs have one crossing, and the even real-rooted polynomial on the
line has exactly \(Nn/2\) positive roots counted with multiplicity.
The total count forces equality at each crossing. This accounts for
all its positive roots, with multiplicity. In
particular its \(j\)-th positive root at \(u=1\) is at most its
\(j\)-th positive root at \(u=0\).

Take even \(n\to\infty\) in RD12. On a compact interval containing
the first \(j\) positive zeros of the limiting nontrivial function,
Rouché and reality count and locate all these zeros with their
multiplicities. There are no extra limiting roots at zero, where the
functions equal one. Hence the inequality passes to each fixed indexed
positive zero. Missing roots may be assigned height infinity.
If some \(a_x=0\), apply the result to
\(a+\varepsilon\boldsymbol1\le b+\varepsilon\boldsymbol1\) and then
send \(\varepsilon\downarrow0\), by the same entire-function argument.
The identically zero source follows directly from the appended-zero
convention for \(r\).

**Passage to the prescribed state and infinite support.** In a growing
free box use the restrictions of the same summable \(a,b\). Their
spin sums are uniformly bounded by \(\|b\|_1\). Cylinder convergence
to \(\mu_0\), followed by the deterministic \(\ell^1\) tail bound,
gives locally uniform convergence of the entire transforms. One can
see uniformity directly by the exponential bound on every compact
complex disk. Passing each finite indexed zero by Rouché again proves
RD8 for the original infinite free state. There is no exchange with an
uncontrolled number of zeros: the conclusion is first proved for every
fixed index, and countable positive sums are taken only afterwards.
\(\square\)

## 3. Complete ordered-root transport paid by the original covariance

### Theorem RD3: exact order budget and two-source \(\ell^1\) estimate

For comparable sources \(0\le a\le b\),

\[
 \boxed{\sum_j|r_j(b)-r_j(a)|
                     =\frac12[V(b)-V(a)].}
 \tag{RD14}
\]

For arbitrary nonnegative summable \(a,b\),

\[
 \boxed{
 \sum_j|r_j(a)-r_j(b)|
 \le\frac12\operatorname{Cov}_0(S_{a+b},S_{|a-b|})
 \le\frac12\sqrt{V(a+b)V(|a-b|)}.}
 \tag{RD15}
\]

**Proof.** RD14 follows from the coordinatewise root order and
\(\sum r_j=V/2\), by nonnegative summation. For RD15 set
\(a_-=\min(a,b)\), \(a_+=\max(a,b)\). For each index,

\[
 |r_j(a)-r_j(b)|\le r_j(a_+)-r_j(a_-).
 \tag{RD16}
\]

Summing gives \([V(a_+)-V(a_-)]/2\). The identities
\(a_++a_-=a+b\), \(a_+-a_-=|a-b|\) convert this difference
into the covariance in RD15. Covariance Cauchy--Schwarz proves the
last bound. All sums converge by summability of the source and roots.
\(\square\)

This is an estimate for the whole ordered root family, rather than
only its largest member or a weak root-counting measure. Its right
side uses the absolute difference of source coefficients. It cannot
be replaced here by \(\sqrt{V(a-b)}\), which could benefit from
signed cancellations not available to the pointwise source order.

As a direct geometric application, if \(Q_2\succeq Q_1>0\) are
positive definite matrices and their Gaussian centers agree, then
\(g_{Q_1,c}\le g_{Q_2,c}\). Hence all bare roots obey RD8 and
RD14 for this Loewner comparison, at each individual real center,
without a center average or a restriction on ellipsoid rotation.
This is a comparison of Gaussian source geometry in one fixed Ising
state, not of the interaction matrix of a new model.

## 4. Fixed-center physical dilation in the critical window

Fix a real center \(c\), and set \(t=\log L\),
\(a_t=g_{e^t,c}/\Gamma_{e^t}\). Its exact derivative is

\[
 \dot a_t(x)=\Gamma_{e^t}^{-1}
 \left[2\left|\frac{x-c}{e^t}\right|^2-k_\Gamma(t)\right]
                  g_{e^t,c}(x).
 \tag{RD17}
\]

Thus \(|\dot a_t|\) is bounded by a fixed positive Schwartz profile
sampled at scale \(e^t\), divided by \(\Gamma_{e^t}\). RD4--RD5
give

\[
 V(a_t)\le v^*,\qquad V(|\dot a_t|)\le C
 \quad\hbox{uniformly in }t\ge\log2\hbox{ and real }c.
 \tag{RD18}
\]

For \(s<t\), pointwise
\(|a_t-a_s|\le\int_s^t|\dot a_u|\,du\).
Positivity of \(G\), followed by the Hilbert-space triangle
inequality for the original spin sums, gives

\[
 \sqrt{V(|a_t-a_s|)}\le\int_s^t\sqrt{V(|\dot a_u|)}\,du
                         \le C(t-s).
 \tag{RD19}
\]

These integrals are legitimate on every compact scale interval by
uniform \(\ell^1\) summability of the source derivatives. Also
\(\sqrt{V(a_t+a_s)}\le2\sqrt{v^*}\). Apply RD15 to obtain the
following uniform physical-scale estimate.

### Theorem RD4: complete normalized roots are Lipschitz in logarithmic scale

There is a constant \(C\), independent of real center \(c\), such that
for every real \(L,M\ge2\),

\[
 \boxed{\sum_j|\lambda_j(M,c)-\lambda_j(L,c)|
                  \le C\min\{1,|\log(M/L)|\}.}
 \tag{RD20}
\]

In particular this bounds every individual ordered root with the same
constant, including arbitrarily small roots and repeated roots. The
constant bound follows separately from
\(\sum\lambda_j(L,c)=v_{L,c}/2\le v^*/2\).
No positive lower bound on \(\lambda_1\) is needed for RD20.

Define, as in ZT08,

\[
 K=v^*/2,\qquad s_*=v_*/2,\qquad
 \Pi_{L,c}=\frac1{S_1(L,c)}
                  \sum_j\lambda_j(L,c)\delta_{\lambda_j(L,c)},
 \quad S_1(L,c)=v_{L,c}/2.
 \tag{RD21}
\]

These are probabilities on the common compact interval \([0,K]\).
For a Lipschitz-one \(f\) with \(f(0)=0\), the function
\(x\mapsto xf(x)\) is \(2K\)-Lipschitz. Splitting the difference
of the two normalizing masses therefore proves

\[
 W_1(\Pi_{M,c},\Pi_{L,c})
 \le\frac{3K}{s_*}\sum_j|\lambda_j(M,c)-\lambda_j(L,c)|,
 \tag{RD22}
\]

and consequently

\[
 \boxed{|v_{M,c}-v_{L,c}|+W_1(\Pi_{M,c},\Pi_{L,c})
                   \le C\min\{1,|\log(M/L)|\}.}
 \tag{RD23}
\]

The variance term is essential: the field has not been renormalized to
erase it. An atom of \(\Pi\) at zero remains allowed in a subsequent
critical limit.

For all integers \(m\ge1\), RD20 also gives the explicit order cost

\[
 |S_m(M,c)-S_m(L,c)|
 \le mK^{m-1}C\min\{1,|\log(M/L)|\}.
 \tag{RD24}
\]

The same argument applied to the logarithm of each positive real
factor gives, for every finite real \(\theta\),

\[
 |p_{M,c}(\theta)-p_{L,c}(\theta)|
 \le\theta^2 C\min\{1,|\log(M/L)|\},
 \quad p_{L,c}(\theta)=\log E_0e^{\theta X_{L,c}}.
 \tag{RD25}
\]

On a complex disk of radius less than \(K^{-1/2}\), replace the
factor \(\theta^2\) by
\(|z|^2/(1-K|z|^2)\), using the common logarithm at zero.

## 5. Positive bare-root velocity and an exact finite-scale response measure

For this section keep one real center fixed, and abbreviate
\(r_j(t)=r_j(g_{e^t,c})\), \(V(t)=V_{e^t,c}\), and
\(\lambda_j(t)=r_j(t)/\Gamma_{e^t}^2\). Since
\(\dot g_{e^t,c}=2|(x-c)/e^t|^2g_{e^t,c}\ge0\), RD8 makes every
bare root \(r_j(t)\) nondecreasing.

### Theorem RD5: the positive velocity budget has no missing root tail

Every \(r_j\) is locally absolutely continuous, and on one common
full-measure set of real \(t\),

\[
 \boxed{r'_j(t)\ge0,\qquad
             \sum_jr'_j(t)=V'(t)/2.}
 \tag{RD26}
\]

**Proof.** The source is smooth in \(\ell^1\) on compact scale
intervals, hence \(V(t)\) is smooth. RD14 gives, for every \(s<t\),
\(0\le r_j(t)-r_j(s)\le[V(t)-V(s)]/2\), which first proves
continuity of every root. Its nonnegative Stieltjes measure \(dr_j\)
is dominated by \(dV/2\). More strongly, summing on each interval
\((s,t]\) and using RD14 gives the exact measure identity

\[
                     \sum_jdr_j=\tfrac12\,dV.
 \tag{RD27}
\]

Equality on intervals determines these locally finite measures.
Since \(dV=V'(t)dt\), all \(dr_j\) are absolutely continuous,
and nonnegative Tonelli identifies the sum of their densities with
\(V'/2\). This proves RD26 and pays the full infinite tail.
\(\square\)

Put

\[
 b_j(t)=r'_j(t)/\Gamma_{e^t}^2\ge0,\qquad
 B(t)=\frac{V'(t)}{2\Gamma_{e^t}^2}
 =\operatorname{Cov}_0\left(X_{e^t,c},
                  \frac{S_{\dot g_{e^t,c}}}{\Gamma_{e^t}}\right).
 \tag{RD28}
\]

For the Gaussian, \(B(t)>0\): the on-site terms alone in
\(\sum_{x,y}g(x)\dot g(y)G(x-y)\) give a strictly positive sum.
RD5 and covariance Cauchy--Schwarz bound \(B(t)\le C\).
Equation RD26 gives, almost everywhere,

\[
 \lambda'_j=b_j-2k_\Gamma\lambda_j,\qquad
 \sum_jb_j=B,
 \qquad \sum_j|\lambda'_j|\le B+|k_\Gamma|v\le C.
 \tag{RD29}
\]

At these times define the probability measure

\[
             \Omega_t=\frac1{B(t)}\sum_jb_j(t)\delta_{\lambda_j(t)}
                      \quad\hbox{on }[0,K].
 \tag{RD30}
\]

The positive velocities refer to the bare roots. In RD29 the term
\(-2k_\Gamma\lambda_j\) is explicitly the rescaling contribution;
no sign of the normalized root derivative is asserted.

### Theorem RD6: actual positive dilation response is a Stieltjes transform

The measures RD30 extend uniquely to a weakly continuous probability
family on \([0,K]\) for **every** real \(t\ge\log2\), such that

\[
 \boxed{
 \frac{\partial_tp_{e^t,c}(\theta)
       +k_\Gamma(t)\theta\partial_\theta p_{e^t,c}(\theta)}
             {\theta^2 B(t)}
   =\int_{[0,K]}\frac{\Omega_t(d\lambda)}{1+\theta^2\lambda}.}
 \tag{RD31}
\]

The value at \(\theta=0\) is the continuous value one. At every
finite scale this measure has no atom at zero. At almost every scale
it has precisely the positive atomic representation RD30. No limiting
non-Gaussianity statement follows from the finite-scale absence of a
zero atom.

**Proof.** For a.e. \(t\), differentiate the root product along the
locally absolutely continuous root sequence. This is legitimate on
every fixed real \(\theta\) interval since
\(\sum|\lambda'_j|\) is locally bounded and
\(\partial_\lambda\log(1+\theta^2\lambda)
=\theta^2/(1+\theta^2\lambda)\). Equivalently, integrate that bound
in \(t\) and use RD27 before taking a derivative. The result is

\[
 \partial_t p(\theta)
 =\theta^2\sum_j\frac{b_j-2k_\Gamma\lambda_j}
                            {1+\theta^2\lambda_j},
 \quad \theta\partial_\theta p(\theta)
 =2\theta^2\sum_j\frac{\lambda_j}{1+\theta^2\lambda_j}.
 \tag{RD32}
\]

Their indicated sum is RD31. Take a common full-measure set first
for rational \(\theta\), and then use continuity to cover all real
\(\theta\).

At zero, the numerator has leading term
\(\theta^2[\partial_t v/2+k_\Gamma v]=\theta^2B\), so its
displayed continuous extension is indeed one.
The left side, extended at zero, is a continuous function of \(t\)
and of \(u=\theta^2\ge0\). This follows directly from the original
bounded summable source and its derivatives on compact scale and
parameter intervals; \(B(t)>0\) and is smooth. Compactness of
probability measures on \([0,K]\) lets \(t_n\) in the full-measure
set tend to any specified real \(t\). Every weak subsequential
limit has the same resolvent integrals in RD31. Those integrals
determine a unique measure: for \(|u|<K^{-1}\), their power series
determine all moments, and polynomials determine a measure on the
compact interval. This proves existence and uniqueness at every
\(t\); the same compactness argument proves weak continuity.

Finally, the numerator is exactly an original source response:

\[
 \partial_tp(\theta)+k_\Gamma\theta\partial_\theta p(\theta)
 =\frac\theta{\Gamma_{e^t}}
                  E_{\theta X_{e^t,c}}S_{\dot g_{e^t,c}}.
 \tag{RD33}
\]

For \(\theta>0\), its absolute value is at most
\(\theta\|\dot g_{e^t,c}\|_1/\Gamma_{e^t}\).
Consequently the left side of RD31 tends to zero as
\(\theta\to\infty\), at this fixed finite scale. Dominated
convergence in the resolvent then identifies that limit with
\(\Omega_t(\{0\})\), proving its vanishing. There is no uniform
bound on the coefficient of \(1/\theta\) as \(L\to\infty\).
\(\square\)

Let \(\mathcal R_t(u)\) denote the right side of RD31. It obeys

\[
 \frac1{1+u\lambda_1(t)}\le\mathcal R_t(u)\le1,
 \quad
 (-1)^m\partial_u^m\mathcal R_t(u)
 =m!\int\frac{\lambda^m\,\Omega_t(d\lambda)}{(1+u\lambda)^{m+1}}
 \ge0.
 \tag{RD34}
\]

To justify the sharper support bound at every \(t\), it holds
almost everywhere by RD30, and then passes to every scale by the
continuity of \(\mathcal R\) and \(\lambda_1\). Thus RD34 does not
assume differentiable individual roots at a multiplicity change.

This supplies a concrete original-model certificate still to be paid:
if for one fixed \(u>0\) and \(\varepsilon\in(0,1)\),
\(\mathcal R_t(u)\le1-\varepsilon\) at all sufficiently large
scales, then

\[
 \lambda_1(t)\ge\frac{\varepsilon}{u(1-\varepsilon)},\qquad
 -\kappa_4(X_{e^t,c})\ge
             12\left[\frac{\varepsilon}{u(1-\varepsilon)}\right]^2.
 \tag{RD35}
\]

The premise is **not proved here**. The representation and its
positivity alone allow \(\mathcal R_t(u)\to1\) at every fixed
\(u\), hence allow all critically normalized roots to vanish.

For completeness, the corresponding exact fourth-defect identity is

\[
 \partial_t\delta(t)+4k_\Gamma(t)\delta(t)
       =24B(t)\int\lambda\,\Omega_t(d\lambda),
 \qquad \delta(t)=-\kappa_4(X_{e^t,c}).
 \tag{RD36}
\]

It follows first from RD29 and \(\delta=12\sum\lambda_j^2\),
then at every scale by continuity of the actual cumulant and the
measure. It asserts positivity of the unnormalized source response;
it does not assert positivity of \(\partial_t\delta\).

## 6. First-zero persistence with its amplitude term retained

For \(M\ge L\) and the same real center, RD8 and RD14 give

\[
 1\le\frac{r_j(M,c)}{r_j(L,c)}
 \le1+\frac{V_{M,c}-V_{L,c}}{2r_j(L,c)}
 \quad\hbox{whenever }r_j(L,c)>0.
 \tag{RD37}
\]

In particular the exact normalized comparison retains the reference:

\[
 \boxed{
 \left(\frac{\Gamma_L}{\Gamma_M}\right)^2
 \le\frac{\lambda_j(M,c)}{\lambda_j(L,c)}
 \le\left(\frac{\Gamma_L}{\Gamma_M}\right)^2
       \left[1+\frac{V_{M,c}-V_{L,c}}{2r_j(L,c)}\right].}
 \tag{RD38}
\]

For the normalized first height
\(\widehat\alpha_1(L,c)=\lambda_1(L,c)^{-1/2}\), this yields the
one-sided physical bound

\[
 \log\frac{\widehat\alpha_1(M,c)}{\widehat\alpha_1(L,c)}
 \le\log\frac{\Gamma_M}{\Gamma_L}.
 \tag{RD39}
\]

It is valid even when the first normalized zero escapes every bounded
height interval. It is a source-order statement, not a choice of an
unknown scaling exponent. From RD5,

\[
 \lambda_j(M,c)\ge (M/L)^{-2C_\psi}\lambda_j(L,c).
 \tag{RD40}
\]

Thus a nonzero-window root seen at one scale persists, with an explicit
loss, throughout every following bounded-ratio interval. If a positive
root floor were established on scales with uniformly bounded logarithmic
gaps, RD40 would extend it to all intervening real scales. The required
recurring floor has not been established.

For the first root, RD4 and RD20 give additionally, on \(L\le M\le2L\),

\[
 \left|\log\frac{\lambda_1(M,c)}{\lambda_1(L,c)}\right|
       \le C L^{5/3}\log(M/L).
 \tag{RD41}
\]

This last relative bound has a growing cost and is deliberately not
called a scale-independent relative Lipschitz estimate. RD38--RD39
contain the more useful one-sided order information.

## 7. What the physical bound selects, and what it does not

ZT08 removed the lattice-phase ambiguity at rates summable along a
geometric scale sequence. RD20--RD23 now bound the complete critically
normalized roots under **physical** dilation at a fixed phase. They do
not make the error at a fixed nontrivial ratio tend to zero as
\(L\to\infty\), and their positive velocity budget need not be
summable on an infinite logarithmic interval.

One precise continuation consequence is available. If
\(L_n\uparrow\infty\) and \(\log(L_{n+1}/L_n)\to0\), and if
\((v_{L_n,c},\Pi_{L_n,c})\) converges, then RD23 implies convergence
of the same pair for all real \(L\to\infty\). The conclusion allows
mass at root zero and uses weak convergence of \(\Pi\), equivalently
\(W_1\) on its compact interval. It does not require convergence of
the ordered root vector in \(\ell^1\); that stronger condition would
exclude escape of its positive variance mass to infinitely many small
roots and is inappropriate for a possible Gaussian endpoint.

At the same time the new dynamics can be written, for the auxiliary
variance-normalized root weights
\(q_j(t)=2r_j(t)/V(t)\), as

\[
 q_j'(t)=\frac{V'(t)}{V(t)}[w_j(t)-q_j(t)],
 \qquad w_j(t)=\frac{2r'_j(t)}{V'(t)}\ge0,
 \quad\sum_jw_j=\sum_jq_j=1
 \quad\hbox{a.e.}
 \tag{RD42}
\]

These are auxiliary probabilities on the root index; they do not
replace \(\Gamma_L\) in the random field. RD42 displays the unpaid
term: the distribution of newly accumulated root variance \(w(t)\)
is not identified with a fixed probability or shown to approach
\(q(t)\). Bare source monotonicity does not close that evolution.

The positivity in RD31 is also compatible with a Gaussian endpoint.
If \(\lambda_1(t)\to0\), then RD34 forces
\(\mathcal R_t(u)\to1\) uniformly on bounded positive \(u\)
intervals. A uniform response deficit as in RD35 would exclude this
behavior, but neither the source order nor the two-point envelope
proves such a deficit. No conclusion about the pure amplitude in
\(\Gamma_L\), the full Schwartz joint law, smooth separated kernels,
OS reconstruction, clustering, or Möbius covariance is inferred.

## 8. Stopped alternative and theorem boundary

An attempted route through convexity of a multivariate zero-free
component was not used. Such convexity is false on the full signed
real source space even for two ferromagnetically coupled spins.
Writing \(q=e^{-2J}\in(0,1)\), their characteristic function is

\[
 F(h_1,h_2)=
 \frac{\cos(h_1+h_2)+q\cos(h_1-h_2)}{1+q}.
 \tag{RD43}
\]

In coordinates \(p=h_1+h_2\), \(d=h_1-h_2\), the two points
\((p,d)=(\pi/2,0),(\pi/2,2\pi)\) belong to the same nonzero
component as the origin: first move to \(p=0\), where
\(F\ge(1-q)/(1+q)>0\), and then along that line. Their midpoint
\((\pi/2,\pi)\) has negative \(F\), and is outside that component.
Thus multivariate stability cannot by itself justify the proposed
signed-space convexity shortcut. No claim either way about the
unneeded positive-cone triangle inequality is made.

All new source-order arguments above keep the nonnegative coefficient
restriction. They use the multivariate Lee--Yang polynomial, not the
unavailable original Shlosman proof or CJN's disputed auxiliary
coupling-monotonicity argument. They do not assert monotonicity of
individual roots under arbitrary changes of edge interactions.

## 9. Source identity, actual read scope, and reproducibility

| Object | Actual read and adopted scope | SHA256 |
| --- | --- | --- |
| [ZT08 proof](moving-zero-tail-batch-08.md) | Complete 727 LF, for the existing phase result and the unresolved physical-scale target. Its phase theorem is not a premise of RD8--RD42. | `dbbf0af9116af325da2a17d31e61e55ffcfff7126821589404fe3f91f7bbec4a` |
| [ZT08 nonauthor review](../msg/review-moving-zero-tail-batch-08.md) | Complete 212 LF. | `66ab6dc9581bce6508b642e1f634ff7c5e44077767ae64d78167eb19384a3050` |
| [MR07 proof](magnetic-root-measure-batch-07.md) | Direct untruncated lines 1--197: model, scalar product, root convention, reference comparison and support/variance lower bound. A preceding combined whole-file output was truncated and is not counted as a complete read. | `b4afecbf15e2514287426080bbbbb5dced09df8aa6b3e6bd81ed701fd773f9e3` |
| [MR07 nonauthor review](../msg/review-magnetic-root-measure-batch-07.md) | Complete 507 LF. Its fixed-source gate is adopted; unrelated thermodynamic inversion is not a new premise here. | `b01f1166d38dbe44ce868a63d6f29fd0ff4b47b23e0935d462a54382be44aa21` |
| [CR08 proof](capacity-record-batch-08.md) | Complete adopted arguments in lines 251--352 and 487--536: finite-block covariance envelope, reference comparison, smooth scale derivative. Other query theorems were searched only for navigation. | `489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b` |
| [CR08 nonauthor review](../msg/review-capacity-record-batch-08.md) | Complete 289 LF, with its spatial and physical-response reconstructions. | `f9df99dc6a8dde20e6e03d1214dbd6ec2167a231178d5db16be709157ba52a7f` |

The new external theorem input is the finite multivariate Lee--Yang
property RD9. The primary source is David Ruelle, *Characterization of
Lee--Yang polynomials*, Annals of Mathematics 171 (2010), 589--603,
[publisher PDF](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n1-p16-p.pdf),
DOI `10.4007/annals.2010.171.589`. The adopted definition and pair
interaction proof scope are specified beside RD9. The polynomial
regularization, source-ray comparison, infinite-state passage, root
budget, and scale-response derivations are displayed in this manuscript.
No universal novelty claim is made for ordered-zero consequences of
real stability.

The [attempt record](../msg/zero-attempts-batch-09.md) preserves the
source searches, discarded coupling/convexity leads, source accesses,
and proof boundaries. No mathematical program was run and no old
checker was rerun. Metadata inspection used `uv run python` only.
The complete new manuscript requires a nonauthor review before it is
treated as an accepted batch result.
