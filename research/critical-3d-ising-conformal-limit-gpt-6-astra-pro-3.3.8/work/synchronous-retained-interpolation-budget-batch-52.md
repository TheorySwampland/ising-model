# Synchronous retained-edge interpolation and its nonnegative remainder — batch 52

**Unit:** Ising 3.3.8. **Date:** 2026-10-13 UTC.
**Initial mathematical formation:** `/root`.
**Mathematical checking and integrating editor:** `/root/global_resume`.
**Status:** complete author manuscript, prepared for a new independent review.
The original non-Gaussian conformal-limit problem remains **OPEN**.

## 0. Result and relation to the preceding finite-coordinate theorem

This batch proves a simultaneous interpolation budget for every edge
of the retained infinite graph. It starts with finite free boxes and
then applies Fatou to the product of counting measure on edges and
Lebesgue measure on the coupling parameter. It therefore needs no
infinite-coordinate Radon--Nikodym density and no assumption about
the mean size of an original history. The histories retain their
original critical distribution while their fresh FK laws vary.

An exact finite-box decomposition identifies two nonnegative channels
besides the bypass response. Their limits obey the same interval
budget, and interval inequalities imply an almost-everywhere density
bound. This does not control the prescribed critical endpoint. A
legitimate empty original history shows that a positive retained
endpoint gain need not put any mass in the bypass channel.

The local derivative interface, its actual off-e marginal and the
finite-coordinate proof are adopted from
[RD51](retained-derivative-and-coupling-path-budget-batch-51.md),
whose new complete independent review has actually been received
by both responsible authors. This source contract is not a review
vote for the present extension. Its precise identity, source reading,
formation and review boundaries appear in this batch's
[formation record](../msg/formation-synchronous-retained-interpolation-budget-batch-52.md).
No new primary literature theorem is required for the extension.

In all limits below the nonnegative summable source is fixed.
The endpoint is the original critical nearest-neighbor free law.
A physical source scale is introduced only after the complete
fixed-source theorem and original-history average are proved.
No original-model positive response amplitude is supplied.

## 1. Fixed source and a genuinely different infinite path

Let E be the original nearest-neighbor lattice, K a fixed finite edge
set, H=E minus K, and w>=0 a nonzero summable source. Put W=sum w.
Every K edge keeps coupling beta_c. Every H edge receives the same
coupling j in [0,beta_c]. For each j use the canonical infinite free
FK measure phi_j obtained from increasing free boxes for this exact
coupling assignment. It is not defined by an infinite density tilt
of the critical law. Let psi_j be its H marginal and set

\[
 F_K(j)=\psi_jS_H,\qquad D(w)=\sum_x w_x^2.
 \tag{SI1}
\]

At j=0 all retained edges are closed, so F_K(0)=D(w), whether or
not K edges open. At j=beta_c the full law is the original critical
free law, with H still defining the retained observable. Thus

\[
 D(w)\le F_K(j)\le V_E(w),\qquad F_K\text{ is nondecreasing}.
 \tag{SI2}
\]

Here the uniform upper bound follows by coupling every full phi_j
below the original critical full law, then S_H<=S_E. This source is
fixed through every box and parameter limit. No physical-scale
limit is being taken.

For e={u,v} in H and j>0 let A_{K,e}(j) be the actual full-law loss
of S_H after one lower-H heat-bath refresh of e, with all other H
edges frozen. Let t_j=tanh j and p_j=1-exp(-2j). With respect to the
actual full off-e marginal, put

\[
 \theta_e=1_{\{u\leftrightarrow_{E\setminus e}v\}},\qquad
 \Delta_e=2M_{H\setminus e}(u)M_{H\setminus e}(v)
                   1_{\{u\not\leftrightarrow_{H\setminus e}v\}}.
\]

RD4 and RD20 give the actual-law formula

\[
 \frac{A_{K,e}(j)}{t_j}
       =(1-p_j)E_{\bar\varphi_{j,e}}[\Delta_e\theta_e].
 \tag{SI3}
\]

No off-e marginal is replaced by the free edge-deleted measure.
The numerator is a bypass response and is always nonnegative.
The summable source bounds Delta_e<=W^2/2. The formula holds at
each fixed j>0 in the infinite free law by the same finite-path,
free-box argument as RD22. The value at j=0 can be omitted from
all Lebesgue integrals below.

## 2. All-edge interval budget from finite boxes

For any 0<=a<b<=beta_c the interval theorem is

\[
 \boxed{\quad
 \int_a^b\sum_{e\in H}\frac{A_{K,e}(j)}{\tanh j}\,dj
               \le\frac{F_K(b)-F_K(a)}2.
 \quad}
 \tag{SI4}
\]

Proof. Take increasing finite free boxes containing the endpoints
of K, with induced E_Lambda, H_Lambda and source w_Lambda. Vary
every edge in H_Lambda together from a to b, keeping K fixed at
beta_c. This is a finite monotone path, so RD18--RD19 give

\[
 \int_a^b\sum_{e\in H_\Lambda}
        \frac{A_{K,e}^\Lambda(j)}{\tanh j}\,dj
     \le\frac{F_K^\Lambda(b)-F_K^\Lambda(a)}2.
 \tag{SI5}
\]

The zero-start finite formula follows directly by continuity of
the finite law or by its bounded RD20 formula. There is no use of
an infinite-J Radon--Nikodym derivative here.

For each fixed e and j>0, the free-box configurations couple
increasingly to the stated canonical free law at that j. Every
full-minus-e or H-minus-e connection has a finite path witness.
Consequently these indicators and their complements converge in
that coupling. Root source masses converge by a finite source
cutoff followed by the deterministic summable tail. Dominated
convergence in SI3 proves A_{K,e}^Lambda(j)/t_j -> A_{K,e}(j)/t_j.
Measurability in j follows from these pointwise limits of finite
continuous functions. No coupling jointly measurable in all j is
needed for this expectation argument.

Extend a finite-box summand to zero for edges outside the box.
Use Fatou on the product of counting measure on H and Lebesgue
measure on [a,b]. The preceding convergence holds for every edge
and every j>0; the singleton j=0 has no effect. Both endpoint
expectations converge by the same finite-path and fixed-source
argument. These facts pass SI5 to SI4. The finite-box summands
are not claimed monotone in the box; Fatou is the requisite step.

In particular,

\[
 \int_0^{\beta_c}\sum_{e\in H}
       \frac{A_{K,e}(j)}{\tanh j}\,dj
 \le\frac{\psi_{\rm critical}S_H-D(w)}2
 \le\frac{V_E(w)-D(w)}2.
 \tag{SI6}
\]

This includes every retained edge, with no update-set selection
and no moment or integrability assumption on the number of edges.
It differs from RD24's finite-coordinate downward perturbations.
The canonical free law at j, rather than a density relative to
the endpoint, is essential to this extension.

## 3. Exact nonnegative finite-box remainder

There is a useful decomposition showing where the inequality can
be strict. For an edge e in the finite box let S_0=S_{H minus e},
q_e=t+(p-t)theta_e, and m_e=S_0+q_e Delta_e. RD6 gives

\[
 \begin{split}
 \frac12\partial_{j_e}(\psi S_H)&=\frac{A_e}{t}+B_e,\\
 B_e&=\frac{1-t^2}{2}E_{\bar\varphi_e}
                   [\Delta_e(1-\theta_e)]
       +\frac{1-t}{2}\operatorname{Cov}_{\bar\varphi_e}
                   (m_e,\theta_e)\ge0.
 \end{split}
 \tag{SI7}
\]

Indeed split E[q_e(1-q_e)Delta_e]/p by theta_e. Its theta=1
part is (1-p)E[Delta_e theta_e]=A_e/t. Its theta=0 coefficient
is t(1-t)/p=(1-t^2)/2. Also
Cov(m_e,q_e)/p=((p-t)/p)Cov(m_e,theta_e)
=((1-t)/2)Cov(m_e,theta_e). The conditional mean m_e and theta_e
are increasing, so FK association makes this covariance nonnegative.
No monotonicity of Delta_e alone is claimed.

The right-hand expression for B_e in SI7 defines B_{K,e}(j)
in each infinite free phi_j for j>0. No infinite-volume derivative
equality is asserted by that definition. Boundedness by powers
of W, finite-path convergence, and convergence of q_e,
S_0 and Delta_e pass each expectation and covariance from boxes.
For S_0, write its source sum over pairs and use the summable
source tail. Association passes to the limiting off-e marginal.
Fatou applied to both nonnegative terms consequently gives

\[
 \boxed{\quad
 \int_a^b\sum_{e\in H}
       \left[\frac{A_{K,e}(j)}{t_j}+B_{K,e}(j)\right]dj
       \le\frac{F_K(b)-F_K(a)}2.
 \quad}
 \tag{SI8}
\]

Equality is proved in finite boxes. Equality in SI8 has not been
established: passing an infinite edge sum and a parameter integral
may lose nonnegative mass. No absence of such loss is assumed.
This remainder formula separates actual bypass response from
ordinary source growth in the full off-e disconnected sector and the
associated conditional-mean covariance.

## 4. An almost-everywhere derivative statement with no interchange

Set g_K(j)=sum_e[A_{K,e}(j)/t_j+B_{K,e}(j)] for j>0.
SI8 proves that g_K is a nonnegative integrable function, hence
finite for Lebesgue-almost every j. F_K is bounded and monotone;
it has a finite derivative for almost every j in (0,beta_c).
Lebesgue differentiation of g_K and SI8 on [j-r,j+r] then yield

\[
 g_K(j)\le\frac12 F_K'(j)
           \quad\text{for Lebesgue-almost every }j\in(0,\beta_c).
 \tag{SI9}
\]

This derives a differential inequality from already-proved interval
integrals. It does not interchange a thermodynamic limit with a
derivative and does not assert equality with F_K'. In particular
it gives no bound on g_K(beta_c). A Lebesgue-a.e. conclusion cannot
be specialized to that prescribed endpoint without further control.

## 5. Unchanged original history and Gaussian sources

Draw the original proper h under nu_w, including all zero queries
and the genuine empty diagonal history. It determines finite K_h
almost surely. For each such h use exactly the synchronous path
above and define

\[
 \overline F_w(j)=E_{\nu_w}F_{K_h}(j),\qquad
 \overline g_w(j)=E_{\nu_w}\sum_{e\in H_h}
     \left[\frac{A_{K_h,e}(j)}{t_j}+B_{K_h,e}(j)\right].
\]

The history law is fixed at the original critical model and is
not regenerated at j. The space of finite histories is countable; the
functions are measurable. Tonelli and SI8 give, for every interval,

\[
 \begin{split}
 \int_a^b\overline g_w(j)\,dj
     &\le\frac{\overline F_w(b)-\overline F_w(a)}2,\\
 \int_0^{\beta_c}\overline g_w(j)\,dj
     &\le\frac{V_E(w)-D(w)}2.
 \end{split}
 \tag{SI10}
\]

No E|K_h| hypothesis is used: the fixed-history theorem is proved
first, then its uniform fixed-source endpoint bound pays the
average. Fbar_w is monotone and bounded. The same differentiation
argument gives gbar_w<=Fbar_w'/2 almost everywhere, without claiming
that Fbar_w' equals an average of fixed-history derivatives.

For the original Gaussian source w_N=g_N/A_N normalized so that
V_E(w_N)=1 for each real N>0, SI10 yields

\[
 \int_0^{\beta_c}\overline g_{w_N}(j)\,dj
                   \le\frac{1-D(w_N)}2\le\frac12.
 \tag{SI11}
\]

This uniform integral statement is valid at every real N. It is
neither convergence in N nor a uniform endpoint estimate at beta_c.
For any interval I of positive length and lambda>0, Markov's inequality gives
Leb{j in I:gbar_{w_N}(j)>lambda}<=[1-D(w_N)]/(2lambda).
It permits choosing some interior parameters with small total
response, but such a choice is not the prescribed critical model.

## 6. A positive endpoint budget cannot give a positive bypass cost

For the genuine fixed empty history K=empty, H=E. Then theta_e=1
forces Delta_e=0, so every A_{empty,e}(j) vanishes identically.
Nevertheless F_empty(beta_c)=V_E(w), F_empty(0)=D(w). For a
nonnegative source positive at two distinct vertices in the
connected critical lattice, V_E(w)>D(w): the strictly positive
two-point correlation along a finite path gives a positive cross
term. Thus

\[
 \int_0^{\beta_c}\sum_{e\in E}\frac{A_{\varnothing,e}(j)}{t_j}\,dj=0,
 \qquad\frac{F_{\varnothing}(\beta_c)-F_{\varnothing}(0)}2>0.
 \tag{SI12}
\]

This uses the exact original critical endpoint and a legitimate
fixed proper history. It proves that a positive retained endpoint
gain alone cannot be read backwards as a positive bypass integral.
It is not a counterexample to a proposed positive average under
the full original nu_w: the empty history's probability can depend
on the source, and no claim of its macroscopic predominance is made.
SI7 displays nonnegative channels that pay the ordinary source
growth even when the bypass channel is identically zero.

## 7. Proven scope and the remaining amplitude problem

The theorem extends the finite-coordinate RD51 budget to all retained
edges under a genuinely different family of canonical free laws.
The nonnegative remainder and interval inequalities explain both
what an almost-everywhere total response density means and why it
cannot be evaluated at beta_c without an additional estimate.
Finite-box equality alone does not establish infinite-volume equality
or remove a possible mass loss in Fatou's argument.

The history law in SI10 is the original proper first-pair law, including
zero queries and genuine empty diagonal histories. It is never a law
regenerated from the interpolating model. SI12 concerns a legitimate
fixed empty history. Its probability under the full original prior
may depend on the source; no macroscopic predominance is claimed.
The calibration only excludes deducing a positive bypass integral
from a positive retained endpoint budget alone.

A positive physical-scale response at the prescribed critical endpoint,
or a positive bypass contribution in a parameter interval that can
be transferred back to that endpoint, still requires new joint source
and geometry information. The stronger root-product bypass estimate
RD28 remains unproved; it is not a premise of this theorem.

This batch does not establish a fixed pure power with constant
amplitude, all-real mesh field and Schwartz mixed-moment convergence,
uniqueness, non-Gaussianity, complete OS or clustering properties,
smooth separated two-point regularity, or full finite-image Möbius/SCT
covariance. Its result is an actual-law interpolation budget and a
precise limitation on interpreting that budget as positive response.

All arguments are analytic. No BK theorem, new primary literature
theorem, simulation, numerical enumeration or CAS is used. Python
through uv is used only for manuscript assembly, identities and
text checks. A new complete nonauthor review is required for the
whole manuscript, including all unnumbered passages.
