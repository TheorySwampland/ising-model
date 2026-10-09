# Strict magnetic elasticity and an additive separation budget

Unit **Ising 3.3.8**, batch 06. Author: magnetic06.
Research date: 2026-10-09 UTC.

**Status.** This note adds a strictly positive magnetic term to the finite-strength
physical-scale comparison of MC05. Its size is the ratio of the original sixth
and fourth cumulants, with explicit bounds in terms of the original fourth
defect. Comparing the finite-field and zero-field translation identities then
gives an additive, all-real-scale constraint on their separation responses.
The endpoint remainder in that constraint is bounded independently of the
scale ratio. On an entire positive-defect scale interval it forces a strictly
positive cumulative change of separation response with magnetic strength.

This is not a proof that the uncompensated magnetic pressure or entropy has
integrable physical drift. The new positive production is still measured in
a quantity containing the original normalizer. The bounded additive identity
identifies a required cancellation, rather than paying that cancellation.
No critical positive-defect floor, pure-power amplitude, full-sequence law,
or conformal covariance is assumed or concluded.

The complete AGENTS.md (and no AGENTS2.md), ENTRY.md, input/problem.md and
input/README.md were read. Only this unit's new assigned files are written.

## 1. The original source and the actual remaining response

Keep the prescribed infinite-volume critical free state, denoted by mu_0,
and the already fixed nonnegative radial nonincreasing compact reference psi.
Write
\[
 \Gamma_L^2=E_0M_L(\psi)^2,\qquad
 a_L(x)=\Gamma_L^{-1}e^{-|x|^2/L^2},\qquad
 X_L=\sum_xa_L(x)\sigma_x,\quad L\ge2.
 \tag{MD1}
\]
The scale L is real, t=log L, and
\[
 k_L=\partial_t\log\Gamma_L\ge0,\qquad
 v_L=E_0X_L^2\in[v_*,v^*],\qquad
 \delta_L=-\kappa_4(X_L)>0.
 \tag{MD2}
\]
These are the conventions of PF05 and MC05. In particular v_L is not reset
to one. The nonzero finite-scale fourth defect has the crude lower bound
delta_L>=c L^(-12), used only to absorb polynomial factors into an
exponentially small center error.

For the genuine magnetic source law
\[
 d\mu_{L,\theta}=e^{\theta X_L-p_L(\theta)}d\mu_0,\qquad
 p_L(\theta)=\log E_0e^{\theta X_L},
\]
put
\[
 R_L(\theta)=\tfrac12\theta^2v_L-p_L(\theta),\qquad
 E_L(\theta)=\tfrac12\theta^2v_L-
             D(\mu_{L,\theta}\Vert\mu_0).
 \tag{MD3}
\]
Here E_L is the entropy deficit, not the expectation operator. PF proves
E_L=theta partial_theta R_L-R_L and partial_theta E_L=theta S_L, where
\[
 S_L(\theta)=v_L-\operatorname{Var}_{\mu_{L,\theta}}X_L.
\]
All following statements for F mean, separately, F=R and F=E.

Retain the genuine covariance deficit
\[
 H_{L,\theta}(x,y)=G(x-y)
    -\operatorname{Cov}_{\mu_{L,\theta}}(\sigma_x,\sigma_y),
\]
and MC's positive separation response
\[
 W_L(\theta)=\theta^2\sum_{x,y}a_L(x)a_L(y)
 H_{L,\theta}(x,y)\frac{|x-y|^2}{L^2},\qquad
 I_L(\theta)=\int_0^{|\theta|}W_L(s)\,\frac{ds}{s}.
 \tag{MD4}
\]
Only the entrywise bounds 0<=H<=G and positive-field GHS are used. They
give 0<=I<=W/2. No positive-semidefinite order for H is a premise.

The zero-field comparison uses exactly MC35's ordered four-mark statistic
\[
 T_4(L)=\sum_{x_1,\ldots,x_4}[-U_4(x_1,\ldots,x_4)]
       \prod_{i=1}^4a_L(x_i)\frac{|x_1-x_2|^2}{L^2}\ge0.
 \tag{MD5}
\]
The normalization, repeated labels and pair convention are unchanged.

## 2. A strict elasticity estimate from actual Lee--Yang coordinates

At each fixed L the summable spin source is bounded. Its paired scalar
Lee--Yang product, with the convention already justified in PF8, is
\[
 E_0e^{zX_L}=\prod_j(1+\lambda_{L,j}z^2),\qquad
 2\sum_j\lambda_{L,j}=v_L,\qquad
 12\sum_j\lambda_{L,j}^2=\delta_L.
 \tag{MD6}
\]
The lambda values are positive. The bounded source has no quadratic
Gaussian factor at this fixed lattice scale. This note uses this existing
scalar representation, not a new Lee--Yang theorem.

Define the sixth-to-fourth root ratio
\[
 \xi_L=\frac{\sum_j\lambda_{L,j}^3}
               {\sum_j\lambda_{L,j}^2}
       =\frac{\kappa_6(X_L)}{20\delta_L}.
 \tag{MD7}
\]
The last equality follows by reading the coefficient of z^6 in log of
MD6: kappa_6=240 sum lambda^3. All sums converge, since sum lambda is
finite and every lambda is at most v_L/2. Cauchy--Schwarz gives
\[
 (\sum_j\lambda_j^2)^2
 \le(\sum_j\lambda_j^3)(\sum_j\lambda_j),
\]
whereas the root ratio is at most max lambda_j. Consequently
\[
 \boxed{\frac{\delta_L}{6v_L}\le\xi_L
                \le\sqrt{\frac{\delta_L}{12}}.}
 \tag{MD8}
\]
In particular kappa_6 is strictly positive at every fixed scale, and
kappa_6>=(10/3)delta_L^2/v_L. None of these inequalities is a scale-independent
positive lower bound for delta_L.

For theta nonzero set
\[
 \mathfrak g_{F,L}(\theta)
   =4-\frac{\theta\partial_\theta F_L(\theta)}{F_L(\theta)}.
 \tag{MD9}
\]
MC used only its nonnegativity. We now quantify its strict positivity.

Fix A>0 and put Q_A=A^2 v^*/2, so that q_j=lambda_j theta^2 belongs to
[0,Q_A] whenever |theta|<=A. For a single root write
\[
 r(q)=q-\log(1+q),\qquad
 e(q)=\frac{2q^2}{1+q}-q+\log(1+q).
 \tag{MD10}
\]
Then R=sum r(q_j), E=sum e(q_j), and direct differentiation yields
\[
 r'(q)=\frac q{1+q},\qquad
 e'(q)=\frac{q(3+q)}{(1+q)^2},\qquad
 e''(q)=\frac{3-q}{(1+q)^3}.
\]
In particular
\[
 \frac{q^2}{2(1+Q_A)}\le r(q)\le\frac{q^2}2,
 \qquad
 \frac{3q^2}{2(1+Q_A)^2}\le e(q)\le\frac{3q^2}2.
 \tag{MD11}
\]
These bounds follow by integrating r' and e' from zero. The function
(3+q)/(1+q)^2 decreases and lies between 3/(1+Q_A)^2 and 3 on this interval.

For d_r(q)=4r(q)-2q r'(q) and d_e(q)=4e(q)-2q e'(q),
\[
 d_r'(q)=\frac{2q^2}{(1+q)^2},\qquad
 d_e'(q)=\frac{2q^2(5+q)}{(1+q)^3}.
 \tag{MD12}
\]
Both d's vanish at zero. Since (5+q)/(1+q)^3<=5 for q>=0,
\[
 \frac{2q^3}{3(1+Q_A)^2}\le d_r(q)\le\frac{2q^3}3,
 \qquad
 \frac{10q^3}{3(1+Q_A)^3}\le d_e(q)\le\frac{10q^3}3.
 \tag{MD13}
\]
Summing and dividing by MD11 proves the fully explicit bound
\[
 \boxed{
 \frac{4\theta^2\xi_L}{3(1+Q_A)^2}
 \le\mathfrak g_{R,L}(\theta)
 \le\frac{4(1+Q_A)}3\theta^2\xi_L,}
 \tag{MD14}
\]
\[
 \boxed{
 \frac{20\theta^2\xi_L}{9(1+Q_A)^3}
 \le\mathfrak g_{E,L}(\theta)
 \le\frac{20(1+Q_A)^2}9\theta^2\xi_L,
 \qquad 0<|\theta|\le A.}
 \tag{MD15}
\]
All constants are independent of real L. The identities are even in theta.
They extend at theta=0 by g_F(0)=0, but division by F was used only away
from zero. They give an original-state inequality
\[
 c_A\theta^2\delta_L
 \le\mathfrak g_{F,L}(\theta)
 \le C_A\theta^2\sqrt{\delta_L},
 \tag{MD16}
\]
using v_L<=v^*. The lower and upper powers of the defect need not coincide.
There is no claim that the lower estimate remains uniform as A tends to
infinity. The quantities g_F are response functions of the actual magnetic
law; the scalar root representation only computes them.

## 3. A positive physical production retained beyond MC

Define
\[
 q_{R,L}(\theta)=I_L(\theta)/R_L(\theta),\qquad
 q_{E,L}(\theta)=(W_L(\theta)-I_L(\theta))/E_L(\theta),
 \qquad q_{4,L}=3T_4(L)/\delta_L.
 \tag{MD17}
\]
All three are nonnegative; q_E>=W/(2E). These are dimensionless
separation responses, rather than arbitrary new source normalizers.

Use the exact MC24--MC25 center-remainder expressions, divided by F,
and MC35 divided by delta. They give
\[
 \boxed{
 \partial_t\log\{\Gamma_L^4L^{-3}F_L(\theta)\}
 =q_{F,L}(\theta)+k_L\mathfrak g_{F,L}(\theta)
                  +\varepsilon_{F,L}(\theta),}
 \tag{MD18}
\]
\[
 \boxed{
 \partial_t\log\{\Gamma_L^4L^{-3}\delta_L\}
 =q_{4,L}+\varepsilon_{4,L}.}
 \tag{MD19}
\]
For every fixed A there are C_A,c_A>0 such that
\[
 |\varepsilon_{F,L}(\theta)|+|\varepsilon_{4,L}|
 \le C_Ae^{-c_A L},\qquad 0<|\theta|\le A.
 \tag{MD20}
\]
For clarity, epsilon_R is MC's B_L/R_L, while epsilon_E is
(A_L/2-B_L)/E_L. The absolute center bounds contain theta^4 and
F>=c_A delta_L theta^4; the factor delta_L^(-1)<=C L^12 is absorbed
into a smaller exponential. The fourth coefficient in MC35 is handled
the same way. No unspecified remainder has been differentiated.

Equation MD18 exposes two distinct nonnegative contributions: a genuine
pair-separation response and k times the strict magnetic elasticity gap.
MC's non-strict comparison discarded both. Integrating MD18 yields the
sharper endpoint estimate
\[
 \boxed{\begin{aligned}
 F_M(\theta)\ge{}&
 (M/L)^3(\Gamma_L/\Gamma_M)^4F_L(\theta)\\
 &\times\exp\left\{c_A\theta^2
       \int_L^M k_u\xi_u\,\frac{du}{u}
                    -C_Ae^{-c_A L}\right\},
 \quad M\ge L\ge2,
 \quad 0<|\theta|\le A.
 \end{aligned}}
 \tag{MD21}
\]
Here c_A can be the smaller of the two lower constants in MD14--MD15.
The original normalizer, scale factor and fixed magnetic strength are
retained. In particular the positive integral in the exponent has not
been replaced by a guessed critical exponent.

There is also an exact additive positive budget:
\[
 \left|\int_L^M
       (q_{F,u}(\theta)+k_u\mathfrak g_{F,u}(\theta))\frac{du}{u}
 -\log\frac{\Gamma_M^4 M^{-3}F_M(\theta)}
                 {\Gamma_L^4 L^{-3}F_L(\theta)}\right|
 \le C_Ae^{-c_A L}.
 \tag{MD22}
\]
The integrand is nonnegative, but the endpoint logarithm can diverge.
Thus MD22 is not a finite total dissipation bound over the entire scale
axis. This distinction matters for the full-sequence target.

## 4. A bounded endpoint term after subtracting the zero-field response

Compare the finite magnetic deficit with its actual fourth coefficient:
\[
 B_{R,L}(\theta)=\frac{24R_L(\theta)}{\delta_L\theta^4},\qquad
 B_{E,L}(\theta)=\frac{8E_L(\theta)}{\delta_L\theta^4}.
 \tag{MD23}
\]
These are diagnostic response ratios. They do not replace Gamma_L in
the field definition or in the original problem. From MD11 and MD6,
\[
 (1+Q_A)^{-1}\le B_{R,L}(\theta)\le1,
 \qquad
 (1+Q_A)^{-2}\le B_{E,L}(\theta)\le1.
 \tag{MD24}
\]
In particular log B stays in a fixed compact interval at every scale,
including on a branch where delta tends to zero.

Subtract MD19 from MD18. Because theta is fixed and the factors Gamma^4
and L^(-3) cancel exactly,
\[
 \partial_t\log B_{F,L}(\theta)
 =q_{F,L}(\theta)-q_{4,L}
       +k_L\mathfrak g_{F,L}(\theta)
       +\varepsilon_{F,L}(\theta)-\varepsilon_{4,L}.
 \tag{MD25}
\]
The all-real-scale sum rule is therefore
\[
 \boxed{\begin{aligned}
 \int_L^M(q_{4,u}-q_{F,u}(\theta))\frac{du}{u}
 ={}&\int_L^M k_u\mathfrak g_{F,u}(\theta)\frac{du}{u}
       +\log\frac{B_{F,L}(\theta)}{B_{F,M}(\theta)}\\
 &+\int_L^M(\varepsilon_{F,u}(\theta)-\varepsilon_{4,u})\frac{du}{u}.
 \end{aligned}}
 \tag{MD26}
\]
Let j_R=1 and j_E=2. A bounded, explicitly paid form is
\[
 \boxed{
 \left|\int_L^M
 [q_{4,u}-q_{F,u}(\theta)-k_u\mathfrak g_{F,u}(\theta)]\frac{du}{u}\right|
 \le j_F\log(1+Q_A)+C_Ae^{-c_A L}.}
 \tag{MD27}
\]
The bound is independent of M/L and uses no convergence of a root,
moment, field law or normalizer. The quantity inside the integral is
signed. MD27 does not give its absolute integrability or the convergence
of B itself.

Using the strict lower bound MD14--MD15, MD26 has the one-sided
consequence
\[
 \boxed{
 \int_L^M(q_{4,u}-q_{F,u}(\theta))\frac{du}{u}
 \ge c_A\theta^2\int_L^M k_u\xi_u\frac{du}{u}
      -j_F\log(1+Q_A)-C_Ae^{-c_A L}.}
 \tag{MD28}
\]
This compares the true finite-field separation response to its zero-field
four-mark value. Unlike a statement about a single endpoint, it cannot
remain bounded along a positive-defect interval whose original normalizer
grows without bound.

More explicitly, if delta_u>=delta_0>0 for every real u in [L,M], then
MD8 and k_u>=0 give
\[
 \boxed{
 \int_L^M(q_{4,u}-q_{F,u}(\theta))\frac{du}{u}
 \ge\frac{c_A\theta^2\delta_0}{6v^*}
                   \log\frac{\Gamma_M}{\Gamma_L}
      -j_F\log(1+Q_A)-C_Ae^{-c_A L}.}
 \tag{MD29}
\]
The lower-defect hypothesis here is required throughout the interval.
A positive-defect subsequence by itself does not satisfy that hypothesis.
In words, a persistent non-Gaussian source must have a cumulative reduction
of this normalized separation response when a finite magnetic field is
applied. This is a restriction on the actual scale orbit, not a proof of
its existence or uniqueness.

## 5. What would close a further step, and what remains unpaid

The positive part of the separation change has the paid implication
\[
 c_A\theta^2\int_L^M k_u\xi_u\frac{du}{u}
 \le\int_L^M(q_{4,u}-q_{F,u}(\theta))_+\frac{du}{u}
       +j_F\log(1+Q_A)+C_Ae^{-c_A L}.
 \tag{MD30}
\]
Therefore an integrable positive part on a complete tail would force
integrability of k xi on that tail. If delta had a positive lower bound
there, this would be impossible: Gamma_L^2>=sum_x psi(x/L)^2>=c L^3
by G(x-y)>=0 and G(0)=1, so log Gamma_L diverges and
integral k dlog L diverges. This is a conditional exclusion of an overly
rigid finite-field geometry. The needed positive-part integrability is
not proved, and is not proposed as a substitute for the original task.

The actual fixed-strength entropy derivative still is
\[
 \partial_tE_L
   =3E_L+W_L-I_L-k_L\theta^2S_L
             +O_A(\theta^4e^{-c_A L}).
 \tag{MD31}
\]
MD18--MD30 isolate a positive magnetic contribution and a bounded
additive relation to zero field. They do not establish a sign or an
integrable absolute bound for MD31. In particular the difference
q_4-q_F need not be nonnegative pointwise; its accumulated constraint
does not provide a contraction of field laws.

An elementary consistency check helps prevent an overclaim. Suppose only
for this check that delta and F at a fixed theta were scale-stationary,
that k=κ were constant, and that center errors vanished. MD18--MD19
would give q_4=4κ-3, q_F=κ(theta F_theta/F)-3, hence
q_4-q_F=κ g_F. Thus a non-Gaussian scale-invariant field would obey the
new balance without a contradiction. This is an algebraic check of a
hypothetical stationary regime, not a constructed Ising limit or a
comparison model satisfying the full target.

## 6. Matrix route: the tested statement and its actual source boundary

One candidate was to strengthen 0<=H_h<=G entrywise to a Loewner
comparison. A still stronger candidate would say that every single-site
magnetization h -> E_h sigma_k is jointly concave on the nonnegative
orthant. Its Hessian is the matrix kappa_h(sigma_i,sigma_j,sigma_k);
such joint concavity would make -kappa_3 a positive-semidefinite matrix
and imply Loewner monotonicity of C_h along all increasing positive-field
paths. Ordinary GHS only controls its entries.

The distinction is genuine. At zero background with just one nonzero
field h at site z, spin flip gives exactly
\[
 E_h\sigma_x=\tanh(h)G(x-z),\quad
 E_h\sigma_x\sigma_y=G(x-y),\quad
 G-C_{he_z}=\tanh^2(h)G_{\cdot z}G_{z\cdot}\succeq0.
 \tag{MD32}
\]
This rank-one special case supplies no induction step after a positive
inhomogeneous background has already been introduced.

For arbitrary real fields the Loewner statement is false even in a
two-spin pair ferromagnet. Take tanh J=1/2, tanh h_1=1/2 and
tanh h_2=-1/2. Direct four-state summation gives
\[
 G=\begin{pmatrix}1&1/2\\1/2&1\end{pmatrix},\quad
 C_h=\frac1{49}\begin{pmatrix}45&18\\18&45\end{pmatrix},\quad
 H_h=\frac1{98}\begin{pmatrix}8&13\\13&8\end{pmatrix}.
 \tag{MD33}
\]
Every entry of H is positive, but (1,-1)H(1,-1)^T=-5/49.
This exact signed-field example does not disprove the positive-field
candidate relevant to MD4. It shows why the arbitrary-field DSS statement
cannot itself be used as a signed-vector matrix comparison.

The positive-field candidate was tested in a bounded exploratory search,
whose [complete parameter recipe](../check/magnetic_matrix_exploration.py)
and [actual execution result](../check/magnetic-matrix-exploration-result.json)
are saved separately. The searches found no counterexample in their stated range;
they provide no proof of an infinite family or of the critical model.
No further scan was made after the following source boundary became clear.

The primary publisher page for Garrett S. Sylvester, *Magnetization
concavity in ferromagnets*, J. Stat. Phys. 33 (1983), 91--98,
DOI [10.1007/BF01009750](https://link.springer.com/article/10.1007/BF01009750),
explicitly describes joint magnetization concavity as a conjecture and
reports partial results and a numerical survey. Only the accessible
abstract and bibliographic page were read, not its subscription full text.
The original 2018 paper by Christopher W. Lynn and Daniel D. Lee,
[*Maximizing Activity in Ising Networks via the TAP Approximation*](https://cdn.aaai.org/ojs/11333/11333-13-14861-1-2-20201228.pdf),
model (1) and Conjecture 2 with its conditional Theorem 3, was directly
read. It again treats that joint concavity as a hypothesis. No TAP or
network-optimization conclusion is adopted here. These readings establish
the historical and logical boundary encountered by this attempt; they do
not constitute an exhaustive survey of its status in 2026.

The publisher abstract of James L. Monroe, *Nonconcavity of the
magnetization in Ising ferromagnets*, J. Stat. Phys. 23 (1980), 315--319,
DOI [10.1007/BF01011371](https://link.springer.com/article/10.1007/BF01011371),
was also read. Its full model and counterexample hypotheses were not
accessible in that reading, so it is not used as a counterexample to
either positive-field candidate. In particular the phrase in its title
cannot replace a model check.

No new theorem is assumed about positive-field H in Loewner order.
The weaker zero-background comparison G-C_h>=0 in Loewner order is
logically distinct from full joint concavity; this note does not identify
their current theorem status, or assert that failure of one has been proved.
MD1--MD31 use neither candidate.

## 7. Reading, source, and execution record

The complete PF05 and MC05 manuscripts and their complete nonauthor
reviews were read in bounded ranges before this derivation. Their exact
published proof versions at research commit
01b2dc8f187444c5863e945379fa203609a500e1 are:

| Input | SHA256 | Adopted scope |
| --- | --- | --- |
| physical-source-drift-batch-05.md | eb38d1a58b2dc4996f8c3d0f82f0867f941f4cf8413943ab06f47714ccebce59 | Actual magnetic law, scalar paired product, deficit identities and fixed-strength positive comparisons |
| magnetic-center-virial-batch-05.md | ec6d5d5860b4bc8d8643b0f21740daea56a17ed437b26a9ee149bdb0c9464b4c | Exact center remainders, virial identity and zero-field fourth coefficient; fixed reference k>=0 |
| review-physical-source-drift-batch-05.md | 047f61c09bdae1232bc450d12bad9f0596d3e87a9176e07e539586b4b332bbe1 | Complete independent PF review; not counted as a review of this note |
| review-magnetic-center-virial-batch-05.md | 34559187088ea9283ded3eea4c9d6d5092ef44b30649c74d3a17ee3b3fb78e28 | Complete independent MC review, including original-state and matrix-scope boundaries; not counted as a review of this note |

The direct proof inputs in MD6 and MD18--MD20 are those already established
and reviewed manuscripts. The new scalar inequalities MD8 and MD11--MD16,
and the additive comparisons MD21--MD30, are reconstructed explicitly here.
No old mathematical checker was rerun, and no finite Ising enumeration is
used to prove these original-state statements.

At fresh remote pin ba331f4cfc94aa2237281fbc65d2e5bcce6d911d,
the complete read-only unit-3.3.3 manuscript
work/raw-even-posterior-and-source-hessian.md, blob
b1727c462076352366998f8f3faee89e91c62a55, was read. Its first layer studies
the actual Gaussian observation law and bounds production by applying a
nonnegative-function gradient inequality to a variance loss. Its later
layer uses its declared PFT tensor input on an existing SQ. This is useful
method context, but neither layer is a new premise of this magnetic-source
argument. In particular its random observation field, source Hessian and
noise time are not identified with theta or log L. Its deeper dependencies
were not newly audited because no theorem from that note is adopted here.

The exploratory matrix program and its saved result have a separate role:
they document why one potential route was not used. They are not a
verification suite for the positive research result. The analytic two-spin
example MD33 is reconstructed by its four-state partition function; it is
not a statement extrapolated from the positive-field scan.

The parent proposed studying the remaining finite-field physical drift and
mentioned the single-field matrix check as a candidate, without supplying
the MD7--MD30 derivation. This author derived the strict scalar gap and the
additive comparison after reading PF and MC. Any later substantive author
contribution or nonauthor review must be recorded separately. No staging,
commit, publication or modification of a frozen earlier file is performed
by this branch.
