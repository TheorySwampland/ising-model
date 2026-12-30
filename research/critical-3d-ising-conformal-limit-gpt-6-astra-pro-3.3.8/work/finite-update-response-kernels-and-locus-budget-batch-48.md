# Exact finite update kernels and an all-time source-locus budget

**Unit:** Ising 3.3.8. **Batch:** 48. **Date:** 2026-10-13 UTC.
**Mathematical authors:** `/root` and `/root/global_resume`.
**Current editor:** `/root/global_resume`.
**Status:** joint author manuscript; complete new nonauthor review pending.
The original non-Gaussian conformal-limit problem remains **OPEN**.

HB46 represents the true retained response by actual lower FK relaxation.
Here each finite update set is reduced exactly to a finite conditional
response matrix acting on whole retained-cluster source masses. The
exterior law remains the original full FK law. A separate invariant
shows that the captured response, even after infinite time, is bounded
by the source-square mass of full clusters touching the update endpoints.
GHS and cluster coloring turn this into an explicit original-state bound.

For the original variance-one Gaussian source, any history-dependent
update locus with o(sqrt(N)) vertices in original-history probability
captures vanishing expected response, regardless of its running time.
The exact one-edge limit also identifies the coefficient of FH34's
already known full-FK bypass event. A finite nearest-neighbor calibration
shows why distinct one-edge limits under the same original law cannot
simply be summed. None of these results pays a positive macroscopic
original-law amplitude.

## 1. Source, two laws and the adopted actual dynamics

First let E be a finite free ferromagnetic graph with the same finite
coupling beta>0 on each edge, retaining all vertices. The infinite
application is the full nearest-neighbor cubic lattice at beta_c in
its canonical free state. Parallel edge copies and loops are harmless
in the finite conditional graphs below. Put
\[
 t=\tanh\beta,\qquad p=1-e^{-2\beta},\qquad
 p-t=t(1-p)>0.
 \tag{FU1}
\]
Fix a finite deleted set K, H=E\K, and a finite update set J subset H.
For a fixed nonzero nonnegative summable source w, define
\[
 \begin{split}
 X_w&=\sum_xw_x\sigma_x,\qquad W=\sum_xw_x<\infty,\\
 V&=\mu_E X_w^2>0,\qquad F(u)=\mu_E(\sigma_uX_w),\qquad
 F_* =\sup_uF(u),\qquad n_{\rm eff}=V/F_*^2,\\
 M_w(C)&=\sum_{x\in C}w_x,\qquad
 S_D(\omega;w)=\sum_{C\in\mathcal C_D(\omega)}M_w(C)^2,
 \qquad f=S_H(\,\cdot\,;w).
 \end{split}
 \tag{FU2}
\]
Isolated vertices are clusters. Infinite clusters are allowed and have
finite source mass. Each S_D lies in [0,W^2], and phi_E S_E=V by
Edwards--Sokal coloring. The source, its denominator V and every vertex
are unchanged by deletion and dynamics.

Write phi_H for the fresh lower FK law and psi_K for the H restriction
of the original full phi_E sample. The exact adopted density is
\[
 d\psi_K=d_K\,d\varphi_H,\qquad
 d_K=\mathscr D_K/Z_K,\qquad
 \mathscr D_K=\sum_{B\subseteq K}t^{|B|}I_{\partial B}^H,
 \qquad Z_K=\varphi_H\mathscr D_K\ge1.
 \tag{FU3}
\]
Here I_A^H means that every H-open cluster has even A-parity. The density
is increasing and bounded at fixed K. It is not replaced by a chosen
vacuum label or a coarse normalizer.

For e in H let P_e be conditional expectation in phi_H given all other
H bits. HB5 proves the actual single-edge conditional open probability
\[
 c_e^H=
 \begin{cases}
 p,&\text{the endpoints are connected in }H\setminus\{e\},\\
 t,&\text{otherwise}.
 \end{cases}
 \tag{FU4}
\]
The same statement holds in the original full E law. In the infinite
canonical free states this is HB's proved full-exterior conditional
statement, with finite path witnesses; no separate wiring at infinity
is inserted here.

Use exactly HB's finite-rate semigroup and captured response:
\[
 \mathcal L_J=\sum_{e\in J}(P_e-I),\qquad
 P_T^J=e^{T\mathcal L_J},\qquad
 \psi_{K,J,T}=\psi_KP_T^J,\qquad
 B_{K,J,T}(w)=\psi_K f-\psi_{K,J,T}f.
 \tag{FU5}
\]
Each e in J has a rate-one lower heat-bath clock. HB11--19 prove
\[
 0\le B_{K,J,T}(w)\le R_K(w)\le L_K(w)\le V,
 \quad
 R_K=\psi_K f-\varphi_H f,
 \quad L_K=V-\varphi_H f.
 \tag{FU6}
\]
The finite-J limit T=infinity exists and resamples J by its genuine
lower conditional law given H\J. Growing finite update sets and times
exhaust R at fixed K,w. Those adopted statements do not supply a rate
uniform in a growing physical scale. Empty J gives B=0.

## 2. An exact finite conditional response matrix

Draw one actual full phi_E configuration and condition on all its
E\J bits, denoted by xi. Let A=V(J). The distinct H\J-open clusters
meeting A are C_1,...,C_m, with m<=|A|<=2|J|. Use a deterministic
ordering, for example the first endpoint of each class in a fixed
ordering of the finite set A. Set a_i=M_w(C_i). These are whole
cluster source masses, including source arbitrarily far from A.

The E\J connections give a coarser partition alpha of these m
classes. Let Q be the finite graph on 1,...,m obtained from the
actual edges of J after their endpoints are identified by H\J
connectivity. It retains loops and parallel copies. For eta in
{0,1}^J put
\[
 \mathscr S_{\mathbf a}(\eta)
  =\sum_{D\in\mathcal C_Q(\eta)}
                \left(\sum_{i\in D}a_i\right)^2,
 \qquad f(\xi_H,\eta)=c_0(\xi_H)+\mathscr S_{\mathbf a}(\eta).
 \tag{FU7}
\]
The constant c_0 is the total squared source mass of H\J clusters
avoiding A. Such a cluster has no incident J edge, hence cannot change
under any assignment of eta. All the other retained clusters are
exactly the Q-connected unions counted in FU7.

For a partition gamma of {1,...,m}, let rho_gamma be the normalized
finite FK law on the J bits with weight
\[
 \rho_\gamma(\eta)\ \propto
 p^{|\eta|}(1-p)^{|J|-|\eta|}
       2^{k(Q(\eta)/\gamma)}.
 \tag{FU8}
\]
Here rho_0 denotes no further identifications, beyond those already
used to form Q. The observable \(\mathscr S_{\mathbf a}\) always counts
connections in Q before the additional gamma identifications. In particular
alpha wiring in the law is not counted as a retained H connection
in the source observable. This distinction preserves the same f.

The actual conditional laws are
\[
 \operatorname{Law}_{\varphi_E}(\omega_J\mid\omega_{E\setminus J})
       =\rho_\alpha,
 \qquad
 \operatorname{Law}_{\varphi_H}(\omega_J\mid\omega_{H\setminus J})
       =\rho_0.
 \tag{FU9}
\]
On finite graphs, factor the FK cluster weight after the exterior
connections are fixed. Exterior components avoiding A contribute a
common factor; those meeting A induce exactly the two partitions
specified above. This is the finite spatial Markov factorization.

For the infinite canonical free laws, use the actual one-edge
conditionals FU4. At almost every fixed exterior their connectivity
events are those of the finite graph Q with the respective partition.
Conditional finite energy gives positive mass to every J assignment.
There are only finitely many edges and assignments, so one may retain
all these conditional ratios on one exterior set of full measure.
The corresponding finite heat-bath chain is irreducible, since t>0
and 1-p>0. Its one-edge conditionals determine its unique stationary
distribution, which is FU8. This proves FU9 without an additional
infinite-cluster or boundary-wiring premise.

Let P_T^0 be the rate-one free FK heat-bath semigroup on this finite
Q, acting on its J bits. Conditional on xi_H the actual H dynamics
is exactly this semigroup. Conditioning first on the full xi and
then integrating under its unchanged original marginal proves
\[
 \begin{split}
 B_{K,J,T}(w)
 &=E_{\varphi_E}\big[(\rho_\alpha-\rho_\alpha P_T^0)
                                      \mathscr S_{\mathbf a}\big],\\
 B_{K,J,\infty}(w)
 &=E_{\varphi_E}\big[(\rho_\alpha-\rho_0)
                                      \mathscr S_{\mathbf a}\big].
 \end{split}
 \tag{FU10}
\]
The integrands depend only on the exterior. No sum of selected label
probabilities or separately normalized history replaces this law.

Define the finite matrix
\[
 \begin{split}
 D_{ij}(T)
 &=\rho_\alpha I_{\{i\leftrightarrow j\}}^Q
       -\rho_\alpha P_T^0 I_{\{i\leftrightarrow j\}}^Q,\\
 B_{K,J,T}(w)&=E_{\varphi_E}\sum_{i,j=1}^m a_i a_jD_{ij}(T),
 \qquad 0\le D_{ij}(T)\le1,\quad D_{ij}=D_{ji},\quad D_{ii}=0.
 \end{split}
 \tag{FU11}
\]
To verify the sign, rho_alpha/rho_0 is increasing in every J bit.
Its density ratio between an open and closed edge is the ratio of
the two conditional opening odds. The wired opening probability is
at least the free one. Both finite laws have positive mass everywhere.
HB12--13's increasing-density censoring argument therefore applies
to each increasing connection indicator for any prescribed sequence
of updates and hence for the Poisson semigroup. At infinity ordinary
FK boundary monotonicity gives the same sign. The bound by one follows
because both terms are probabilities.

The assertion is entrywise positivity and a nonnegative-source
quadratic form. It is not positive semidefiniteness: a nonzero symmetric
matrix with zero diagonal cannot be positive semidefinite. No signed
Schwartz-source claim follows. When J is empty, m=0 and the expressions
are the empty sum zero.

## 3. The update locus controls every elapsed time

For a deterministic finite vertex set A and any retained graph D put
\[
 Q_A^D(\omega;w)=\sum_{C\in\mathcal C_D(\omega)}
                     M_w(C)^2 1_{\{C\cap A\ne\varnothing\}}.
 \tag{FU12}
\]
Its pair expansion is a nonnegative sum of connection indicators,
including a union over the finite A, so it is measurable and bounded
by S_D. For A=V(J), FU7 says \(Q_A^H=\mathscr S_{\mathbf a}\)
and \(f-Q_A^H=c_0\).
Equivalently, directly on the original infinite edge space,
\[
 f-Q_A^H
 =\sum_{C\in\mathcal C_{H\setminus J}}
                   M_w(C)^2 1_{\{C\cap A=\varnothing\}}.
 \tag{FU13}
\]
An outside-J cluster avoiding A has no incident J edge; conversely
every H cluster avoiding A is such an unchanged outside cluster.
Thus FU13 is a pointwise identity and is outside-J measurable.

Every update leaves the same exterior fixed. Therefore psi_K and
psi_{K,J,T} have identical outside-J marginals, and
\[
 \boxed{\quad
 B_{K,J,T}(w)=\psi_KQ_A^H-\psi_{K,J,T}Q_A^H
 \le\psi_KQ_A^H\le\varphi_E Q_A^E\le V.
 \quad}
 \tag{FU14}
\]
The penultimate comparison is pointwise under the original full
sample: H clusters refine E clusters. The sum of squared masses of
H subclusters meeting A inside one full cluster is at most the
square of its full mass. Nonnegative source weights pay this step.
Taking the T limit extends FU14 to infinity. The proof requires no
coupling which preserves all remote clusters simultaneously and no
number-of-updates estimate.

Let M_u=M_w(C_E(u)) under the original full FK law. Then
\[
 E_{\varphi_E}M_u=F(u),\qquad
 E_{\varphi_E}M_u^3\le\mu_E(\sigma_uX_w^3)\le3F(u)V.
 \tag{FU15}
\]
For the first inequality in the second statement, on a finite graph
color clusters independently by fair signs and write
X_w=epsilon_u M_u+Y, with Y summing the other colored clusters.
Expansion, independence and sign symmetry give exactly
\[
 \mu_E(\sigma_uX_w^3)
 =E_{\varphi_E}\left[
 M_u^3+3M_u\sum_{C\ne C_E(u)}M_w(C)^2\right].
 \tag{FU16}
\]
For the upper bound in FU15, use PB6's finite-graph GHS statement
at the nonnegative fields lambda w, lambda>=0. The function
g(lambda)=<sigma_u;X_w;X_w>_{lambda w} is a nonnegative linear
combination of GHS third cumulants and is <=0. At zero it vanishes
by spin flip. Analyticity implies g'(0)<=0, while its derivative is
mu_E(sigma_u X_w^3)-3F(u)V. This gives the required weighted
Lebowitz bound. Repeated vertices are included in PB6. No general
higher-cumulant sign is asserted.

Cauchy--Schwarz applied to M_u^{1/2} and M_u^{3/2} now gives
\[
 E_{\varphi_E}M_u^2
 \le\sqrt{(E M_u)(E M_u^3)}
 \le\sqrt3\,F(u)\sqrt V,
 \qquad Q_A^E\le\sum_{u\in A}M_u^2.
 \tag{FU17}
\]
The latter inequality counts a hit cluster at least once. If F(u)=0,
the same statements give M_u=0 almost surely.

For the actual infinite free state first fix u and a finite source
support, then pass increasing free boxes in their monotone FK coupling.
Every connection among the finitely many relevant vertices converges
by a finite path witness; the rooted masses, source squares and finite
spin mixed moments converge. Next restore a summable source at that
fixed graph and scale. The respective bounds W, W^2 and W^3 pay
dominated source truncation in FU15--17. Infinite clusters are allowed;
no moving physical scale is mixed with the free-box passage.

Combining FU6, FU14 and FU17 proves the uniform all-time bound
\[
 \boxed{\quad
 0\le\frac{B_{K,J,T}(w)}V
 \le\min\left\{1,\frac{\sqrt3}{\sqrt V}
                                \sum_{u\in V(J)}F(u)\right\}
 \le\min\left\{1,
                \frac{\sqrt3\,|V(J)|}{\sqrt{n_{\rm eff}}}\right\}
 \qquad(0\le T\le\infty).
 \quad}
 \tag{FU18}
\]
All quantities on its right belong to the original unconditioned
full state. The weighted sum precedes the optional cardinality bound.
Increasing the running time, even to infinity, does not enlarge V(J).

## 4. Original-history and all-real Gaussian consequences

Keep the original proper source-pair history prior
\[
 \nu_w(x,y,h)=\frac{w_xw_yG_E(x,y)}V\pi_{x\to y}(h),
 \qquad G_E(x,y)=\mu_E(\sigma_x\sigma_y).
 \tag{FU19}
\]
The diagonal has its genuine empty history, and every zero query as
well as every odd query is retained in K_h. After h, choose measurably finite
J(h) subset H_h and T(h) in [0,infinity], possibly using an independent
seed. These choices are made before the subsequent full FK sample
and dynamics. Include such a seed in the probability space if used.
No source-dependent law is regenerated after clipping a source.

For U_w(h)=sum_{u in V(J(h))}F(u)/sqrt(V), FU18 gives
\[
 0\le\frac{E_{\nu_w}B_{K_h,J(h),T(h)}(w)}V
 \le E_{\nu_w}\min\{1,\sqrt3\,U_w(h)\}.
 \tag{FU20}
\]
Every fixed-history bound is already established before averaging.
There is no moment assumption on |K_h| or |J(h)| and no restriction
on T(h), which may be infinity. Selection of J after observing a
fresh FK configuration is not part of this statement.

For every real N>=4 use exactly the original variance normalizer:
\[
 g_N(x)=e^{-|x|^2/N^2},\qquad
 A_N^2=\sum_{x,y}g_N(x)g_N(y)G_E(x,y),\qquad
 w_N=g_N/A_N,\qquad V_N=1.
 \tag{FU21}
\]
PB25--31 give, with Gamma_N=sum_x g_N(x)G_E(0,x),
\[
 n_{{\rm eff},N}=A_N^2/\Gamma_N^2\ge c_{\rm eff}N,
 \qquad
 0\le B_{K,J,T}(w_N)
 \le\min\{1,\sqrt{3/c_{\rm eff}}\,|V(J)|/\sqrt N\}.
 \tag{FU22}
\]
The same fixed c_eff>0 is used here. This input uses PB's full
critical covariance density and infrared bound, with no omitted
zero-mode atom. It does not assert a new exponent, pointwise
two-point asymptotic or pure-power normalizer.

For the varying original laws nu_N, if U_{w_N}(h) tends to zero in
nu_N probability, then FU20 implies
\[
 E_{\nu_N}B_{K_h,J_N(h),T_N(h)}(w_N)\longrightarrow0
       \quad\text{through all real }N\longrightarrow\infty.
 \tag{FU23}
\]
Indeed its upper bound is at most sqrt(3) epsilon plus
nu_N(U_{w_N}>epsilon). First let N grow and then epsilon decrease.
A sufficient cardinality condition is
|V(J_N(h))|/sqrt(n_eff,N)->0 in nu_N probability; in particular
|V(J_N(h))|/sqrt(N)->0 suffices. No unbounded cardinality expectation
or running-time bound is needed for this implication.

Conversely, a separate lower bound E_nu B/V>=delta>0 would force
\[
 \nu_w\left\{\sum_{u\in V(J(h))}F(u)
                    \ge\frac{\delta\sqrt V}{2\sqrt3}\right\}
       \ge\delta/2.
 \tag{FU24}
\]
Split the cap-one upper bound in FU20 at delta/2. Its expectation
is at most delta/2 plus the displayed event probability. The same
necessary statement holds with event
|V(J(h))|>=delta sqrt(n_eff)/(2 sqrt(3)). The positive-response
premise is not proved here.

## 5. The exact one-edge limit is an actual full-FK bypass mass

Fix e={u,v} in H. Set H'=H\{e}, E'=E\{e}, and let M'_u,M'_v
be the whole source masses of their H'-open clusters in a full sample.
Let C'_e be the off-e measurable event that u,v are disconnected
in H' but connected in E'. Since P_e is a projection,
\[
 \begin{split}
 P_T^{\{e\}}&=e^{-T}I+(1-e^{-T})P_e,\\
 B_{K,\{e\},T}&=(1-e^{-T})A_{K,e},\qquad
 A_{K,e}=\psi_K(f-P_ef)
   =\varphi_H\operatorname{Cov}(f,d_K\mid\omega_{H'}).
 \end{split}
 \tag{FU25}
\]
The last equality uses conditional expectation in the lower law
and is also HB's one-edge Dirichlet quantity.

Pointwise, f-P_e f=(omega_e-c_e^H) grad_e f. The increment is
2M'_u M'_v on H' disconnection and zero otherwise. Conditional
on every other E bit, the actual mean of omega_e is c_e^E.
FU4 gives c_e^E-c_e^H=(p-t)1_{C'_e}. Therefore
\[
 \boxed{\quad
 A_{K,e}=2(p-t)E_{\varphi_E}[M'_uM'_v;C'_e],
 \qquad B_{K,\{e\},T}=(1-e^{-T})A_{K,e}.
 \quad}
 \tag{FU26}
\]
This is the actual original full FK expectation. The H' masses
are not replaced by independent endpoint means.

There is an equivalent formula using exactly FH11's earlier event.
Write C_e={u connected to v in E, u disconnected from v in H}.
On this event e is closed, C'_e holds and the H masses equal the
H' masses. Conversely C'_e and a closed e give C_e. Conditional
on C'_e and all off-e bits, e is closed with probability 1-p
because its E' endpoints are already connected. Hence FU1 yields
\[
 \boxed{\quad
 A_{K,e}=2t E_{\varphi_E}\!\left[
 M_w(C_H(u))M_w(C_H(v));
 u\leftrightarrow v\text{ in }E,
 u\nleftrightarrow v\text{ in }H\right]
 \le R_K(w).
 \quad}
 \tag{FU27}
\]
FH34, FH11 already bounded R by this same full-FK bypass event
and source product for any selected retained path. Its length-one
constant is t(1-p). FU27 identifies the exact one-edge dynamic
quantity and coefficient 2t. It is not the first appearance of
this event or of an actual-law bypass lower certificate, and it
does not replace FH's longer-path theorem.

## 6. Separate single-edge limits are not additive

Let E be the perimeter cycle of a lattice rectangle, with L+1
edges and L=2r+1>=3. Delete its closing edge K so that H is an
L-edge path. Put source weight one at each of the two terminal
vertices of H and zero elsewhere. This differs from HB22's
neighboring-vertex source. Put I=product_{e in H}omega_e and
Z=1+t^{L+1}. The exact laws and response are
\[
 \varphi_H=\operatorname{Bernoulli}(t)^{\otimes H},\qquad
 f=2+2I,\qquad d_K=(1+tI)/Z,
 \qquad R_K=\frac{2t^{L+1}(1-t^L)}Z.
 \tag{FU28}
\]
The density follows from the single closing edge in FU3, and
the displayed R follows by integrating I^2=I under phi_H.

For any J subset H, k=|J| and b_T=t+(1-t)e^{-T}, product heat
baths give
\[
 \begin{split}
 P_T^J I
 &=\prod_{e\notin J}\omega_e
       \prod_{e\in J}[t+e^{-T}(\omega_e-t)],\\
 \varphi_H[I P_T^J I]&=t^L b_T^k,\qquad
 \varphi_H P_T^J I=t^L,\\
 B_{K,J,T}&=\frac{2t^{L+1}}Z(1-b_T^k).
 \end{split}
 \tag{FU29}
\]
For the middle line, each updated edge contributes t b_T to
the product expectation and each unupdated edge contributes t.
Substitute FU28's density into the difference of the two f
expectations; the constant terms and phi_H expectations cancel.
This proves the last line, including k=0. Taking the limit gives
the T=infinity case with b_infinity=t.

In particular every retained edge has the same one-edge limit,
and
\[
 A_{K,e}=\frac{2t^{L+1}(1-t)}Z,
 \qquad
 \frac{\sum_{e\in H}A_{K,e}}{R_K}
       =\frac{L(1-t)}{1-t^L}\longrightarrow\infty.
 \tag{FU30}
\]
Even taking only the alternating edges of H gives a matching of
(L+1)/2 edges with pairwise disjoint endpoints and the same divergent
ratio with L replaced by (L+1)/2 in the numerator. Pairwise disjoint
endpoint sets therefore do not by themselves authorize
adding their separate original-law infinite-time responses.

The individual updates repeatedly capture the same response. HB10
instead uses the derivative of the evolved density P_s^J d_K;
its joint time integral remains bounded by R. A sum which discards
that evolution or another overlap payment is a different quantity.
This calibration uses a finite nearest-neighbor graph and its true
density. R itself decays as L increases. It is not an upper bound
or counterexample for the infinite cubic original-history mean,
and its endpoint source is not the original Gaussian source.

The already existing SPR work in unit 3.3.10 gives a parallel warning
for a different exact experiment. SPR18 evaluates each spin-path
restoration on its actual successively restored graph. SPR29--30
use a thirteen-vertex original nearest-neighbor graph at beta_c and
the retained original Gaussian to show that two path bounds evaluated
on the same old graph overcount the true response. SPR33 extends
that strict failure to one infinite retained chain-plus-ray component.
This existing method and calibration are explicitly credited. Their
node-obstacle and spin-path restoration experiment is not the fixed-H
FK heat-bath experiment or the original first-pair history law here.
Neither deterministic calibration establishes typicality in its
respective original obstacle or history distribution.

## 7. Predecessor scope and the remaining physical amplitude

FH20 already bounds the whole loss and response by full FK source-square
clusters touching V(K). FH24--32 average that upper budget with the
original history visit estimate and a full-cluster size tail. FU13--18
instead use the invariance of f-Q_{V(J)}^H under the specified dynamics
to bound what can be relaxed on V(J) for every elapsed time. These
different endpoint sets belong to different operations.

PB3/PB20 already bound the first m actual FK observation drifts by
4m^2 F_*^2; their all-real Gaussian consequence already has an
o(sqrt(N)) observation-depth threshold. PT13--19 pay stopped
observation prefixes and their exact conditional future budget.
Those results are credited. Repeatedly resampling a fixed J while
retaining all its exterior bits is different from revealing the
next edge of that observation experiment. FU18 permits infinitely
many such updates without enlarging J.

The rooted linear bound in FU17 controls an upper dominating mass.
For a one-site source w=1_x, V=1 and M_u=1_{u connected to x},
so E M_u^2=F(u). On a finite path of length L from u to x this
equals t^L, ruling out a universal quadratic bound in F(u) for
that rooted mass. However S_D=1 on every graph for this source,
so its actual B is zero. The example proves no sharpness of
FU18 for B and rules out no stronger estimate exploiting the
actual bypass event.

Neither a positive original-law integral in FU10 nor a positive
mean of the genuine bypass mass in FU27 is supplied here. A finite
conditional formula and a necessary locus size do not supply the
probability and balanced source mass of such an event. A small B
for a selected J is also not an upper bound on the full R: HB's
exhaustion allows the update locus to grow. Its required rate in
physical units remains unproved.

Consequently the original fixed c and Delta_sigma, unique all-real-mesh
field law and every real Schwartz mixed moment, non-Gaussianity,
full OS with clustering, smooth separated Schwinger functions and
complete finite-image Mobius covariance including special conformal
maps all remain unresolved.

## 8. Sources, authorship and review boundary

- [HB46](retained-fk-relaxation-response-batch-46.md) supplies the exact
  laws, actual conditional probabilities, increasing-density dynamics,
  finite-J limiting law and fixed-source exhaustion. FU4--6 preserve
  those proved hypotheses and limits.
- [FH34](full-fk-cluster-response-batch-34.md), especially FH11 and
  FH20--32, supplies the explicit preceding bypass and physical
  loss/hit-budget comparisons discussed above.
- [PB18](pinned-prefix-budget-batch-18.md) supplies the finite-graph
  GHS scope in PB6, the older actual observation-prefix budget and
  the Gaussian effective-scale input PB25--31. GHS, finite FK
  spatial Markov factorization, conditional expectation and elementary
  Cauchy--Schwarz are not claimed as new general methods.
- [PT16](prefix-variance-localization-batch-16.md) supplies the exact
  stopped-observation comparison. It is not substituted for the
  actual retained heat-bath experiment.
- [SPR, unit 3.3.10](https://github.com/TheorySwampland/ising-model/blob/f1db660cf3af5003ddf49f91d12dead31c3d0450/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/sequential-path-response-certificate.md)
  was read in its complete 377-LF / 35,563-byte current body at that
  fixed pin. Its SPR18 and SPR29--33 establish the credited parallel
  sequential-restoration and calibration scope. It is not an additional
  mathematical premise of FU1--30 or a new peer independent review.

Root formed the finite conditional-kernel reduction and endpoint-source
cycle calculation. Root and global_resume independently formed the
same off-edge bypass identity before exchanging it; both occurrences
are acknowledged. Global_resume formed the outside-J invariant,
rooted moment/locus budget and their original-law consequences, then
integrated the new complete object. Root's source checks and author
acceptance are not a nonauthor review. Exact saved drafts, actual
source read ranges and the eventual independent-review identity are
recorded separately in the
[formation record](../msg/formation-finite-update-response-kernels-and-locus-budget-batch-48.md).

No complete independent review, later author reception
or publication is anticipated here. All mathematical arguments are
analytic; Python is used only through uv run for file identities
and manuscript checks. No simulation, enumeration, CAS or executable
theorem checker is a proof premise. Other units and frozen predecessors
are unchanged. No repository-wide or literature-wide priority claim
is made.
