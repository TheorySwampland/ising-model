# Uniform collapse of the minimum matching over every deleted graph

Unit **Ising 3.3.8**. Batch **41**, 2026-10-12 UTC.
Mathematical author: **/root**.
Status: complete author candidate; independent review pending.
The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Statement and relation to the preceding result

The minimum odd-cluster matching certificate of PM36 vanishes
uniformly over **all** finite deleted edge sets and **all** finite
even marked sets for the original variance-normalized Gaussian.
Marks need not lie near a history, inside a growing window, or
inside the region carrying the source. No history law is needed
for the uniform estimate. It consequently applies to the original
history and its true vacuum labels without further averaging costs.

This strengthens the history-buffer result in
[MC40](minimum-parity-matching-collapse-batch-40.md).
It uses a different control on small clusters: their cardinality
times the largest source coefficient. In addition to the field
bound used there, the source must satisfy the diffuse-mass condition
below. The original Gaussian pays that condition by divergence of
its Gaussian-weighted susceptibility. The actual normalized variance
and the true parity mixture remain unchanged.

Let E be the nearest-neighbor edge set on Z^3 at the original
critical inverse temperature beta_c, with zero field. Write phi_E
and G_E for its critical free FK law and spin covariance. Every
spanning subgraph H of E is equipped with its canonical free FK
law phi_H; all vertices and all source coefficients are retained.
In particular H=E minus K for every finite K is included.

For a nonzero, nonnegative summable source w define

\[
 W=\sum_xw_x,\qquad w_*=\sup_xw_x,\qquad
 V=\sum_{x,y}w_xw_yG_E(x,y),\qquad
 F_* =\sup_x\sum_y w_yG_E(x,y),
 \tag{UG1}
\]

and the dimensionless quantities

\[
 \lambda(w)=F_*^2/V,\qquad
 \varepsilon(w)=w_*W/V.
 \tag{UG2}
\]

The diagonal makes V positive. These two ratios are unaffected by
multiplying w by a positive constant. Put

\[
 \tau=e^{-12\beta_c},\quad C_{\rm lin}=2/\tau,\quad
 \zeta=\tau/4,\quad \kappa=\tau(1-\log 2)/4,\qquad
 p_M=\varphi_E\{|C_E(0)|>M\},\quad M\ge1.
 \tag{UG3}
\]

Here p_M is a **cardinality** tail under the ordinary full critical
FK law. It is not a history-biased or source-biased cluster tail.
Critical FK cluster finiteness implies p_M decreases to zero.

For a finite even set A, let C_1,...,C_{2j} be all H-clusters
meeting A an odd number of times, with masses u_i=sum_{x in C_i}w_x.
Zero masses are included. Define the same scalar minimum as PM36:

\[
 m_A^H(w)=\min_{\mathcal P}\sum_{\{i,j\}\in\mathcal P}2u_i u_j,
 \quad e_A^H(w)=E_{\varphi_H}m_A^H(w),\quad
 \mathfrak U(w)=\sup_{H\subset E}\sup_{A\ {\rm finite,even}}
                         \frac{e_A^H(w)}V.
 \tag{UG4}
\]

An empty list has cost zero. The suprema are of expectations for
deterministic choices of H and A, each taken before its fresh FK
sample. There is no expectation of a sample-dependent supremum.

**Uniform theorem.** For all integers m,M>=1,

\[
 \boxed{\quad
 0\le\mathfrak U(w)\le
 \min\left\{1,\ C_{\rm lin}m\lambda(w)
       +2M\varepsilon(w)
       +\sqrt{3\left(e^{-\kappa m}+p_M/\zeta\right)}\right\}.
 \quad} \tag{UG5}
\]

Consequently any family w_N in this same critical model with

\[
 \lambda(w_N)\longrightarrow0,\qquad
 \varepsilon(w_N)\longrightarrow0
 \quad\text{satisfies}\quad \mathfrak U(w_N)\longrightarrow0.
 \tag{UG6}
\]

Both the original scalar source and all mixed nonnegative probes
dominated by it are covered below. No finite-energy constant
uniform over unbounded couplings or arbitrary wired quotients
is asserted.

## 2. Fixed-graph moment and small-mark estimates

Write S_H=sum_C M_w(C)^2 and V_H=E_H S_H. For every configuration,
AM--GM on each pair in any perfect matching gives

\[
 0\le m_A^H(w)\le\sum_{\text{A-odd }C}M_w(C)^2\le S_H,
 \qquad V_H\le V.                         \tag{UG7}
\]

Let mu_H denote the associated free zero-field Ising measure.
The finite nonnegative-field GHS inequality in PB6 implies the
zero-field fourth-moment bound mu_H(X_w^4)<=3 V_H^2. To spell out
this use, set f(s)=log mu_H(exp(sX_w)) on a finite graph. GHS gives
f'''(s)<=0 for s>=0, whereas spin reversal gives f'''(0)=0.
Its right derivative therefore satisfies
f''''(0)=E X_w^4-3(E X_w^2)^2<=0. Independent fair FK cluster
signs give E(X_w^2 | bonds)=S_H. Conditional Jensen then yields

\[
                     E_H S_H^2\le3 V_H^2\le3V^2.        \tag{UG8}
\]

The fixed-source infinite passage is given in section 6. Only
nonnegative sources are used in the GHS step.

For k=|A|, the proved linear matching budget PMB4 on this same
unconditioned free H graph gives

\[
 e_A^H(w)\le C_{\rm lin} k F_{*,H}(w)^2
                         \le C_{\rm lin} k F_*^2.       \tag{UG9}
\]

The empty set has zero cost. Deletion preserves the cubic
bipartition and the bound 6 beta_c on each incident coupling sum,
so the PMB constant is exactly C_lin in UG3. This input includes
all zero-source odd clusters and does not fix a matching of the
marked vertices themselves.

## 3. A uniform good event for every finite marked set

Fix k>0, H and A before drawing phi_H. Select the larger of the
two parity classes of A, containing n>=k/2 vertices. The incident
edge stars of those vertices are disjoint as sets of edges.
Shared neighboring vertices do not create shared edges.

Conditional on all other FK edges, the open probability of one
present edge is at most p=1-exp(-2 beta_c). Sequentially closing
all at most six edges in a star has probability at least tau.
This lower bound also holds conditional on any previous selected
star outcomes, by conditional averaging over the remaining bits.
Let Y count the successful closed stars. Each is a distinct
A-odd singleton cluster. Successive conditioning gives

\[
 E_H e^{-sY}\le(1-\tau+\tau e^{-s})^n
             \le e^{-\tau n(1-e^{-s})},\qquad s\ge0,
 \quad\varphi_H(Y<\zeta k)\le e^{-\kappa k}.             \tag{UG10}
\]

The final inequality is exponential Markov at s=log 2 and the
threshold zeta k; it keeps the literal integer-valued event.
No independence of the actual closed-star indicators is required.

Let Z_M count the A-odd clusters with cardinality greater than M.
Every such cluster contains a marked vertex. FK graph domination
and translation invariance of the **full** phi_E give

\[
 Z_M\le\sum_{a\in A}1_{\{|C_H(a)|>M\}},\qquad
 E_H Z_M\le kp_M,\qquad
 \varphi_H(Z_M>\zeta k)\le p_M/\zeta.                   \tag{UG11}
\]

Neither translation invariance of H nor independence between its
marked clusters is used. The right side may exceed one and is
still a valid upper bound. Thus the event

\[
 \mathcal G=\{Y\ge\zeta k,\ Z_M\le\zeta k\}
 \quad\text{has}\quad
 \varphi_H(\mathcal G^c)\le e^{-\kappa k}+p_M/\zeta.    \tag{UG12}
\]

On this event the integer counts satisfy Y>=Z_M. The critical
finite-cluster input is uniform in all these H and A through
the single full-law tail p_M.

## 4. Source mass pays the entire good matching

On G, pair each large odd cluster with a distinct successful
singleton odd cluster. Since M>=1 those two types are disjoint.
The remaining odd clusters all have at most M vertices and their
number is even, so they can be paired arbitrarily. The construction
includes every zero-mass odd cluster.

Every pair has a small member of mass at most M w_*. Choose one
small member from each pair. The unchosen members are distinct
clusters, and their total source mass is at most W. Therefore this
particular matching, and hence the minimum, satisfy

\[
             m_A^H(w)1_{\mathcal G}\le 2M w_* W.        \tag{UG13}
\]

This replaces the history-buffer mass estimate of MC40. It uses
no position of A, no history hit probability and no neighborhood
radius. On the exceptional event use UG7--UG8 and Cauchy--Schwarz:

\[
 e_A^H(w)\le 2M w_* W
       +\sqrt3 V\sqrt{e^{-\kappa k}+p_M/\zeta}.         \tag{UG14}
\]

There is no factor W^2 multiplying the exceptional probability;
the actual second-moment bound pays that contribution. No
exceptional event is removed from either the history or FK law.

For k<=m use UG9; for k>m use UG14 and e^{-kappa k}<=e^{-kappa m}.
The sum of the two nonnegative upper bounds applies in both cases,
uniformly in H and A. UG7 also gives e_A^H/V<=1. This proves UG5.

For UG6, choose integers m_N,M_N tending to infinity so that
m_N lambda(w_N) and M_N epsilon(w_N) both tend to zero. For example
the integer parts of their inverse square roots work for large N.
Then the exponential term and p_{M_N} both tend to zero, proving
UG6. Equivalently one can keep m,M fixed, take the source limit,
and then send m and M to infinity. No quantitative tail exponent
is required in either order.

## 5. The original Gaussian and the actual vacuum average

For **every real N>=4**, use the original research normalizer

\[
 g_N(x)=e^{-|x|^2/N^2},\quad A_N^2=G_E(g_N,g_N),\quad
 w_N=g_N/A_N,\quad V_N=1,\quad
 \Gamma_N=\sum_xg_N(x)G_E(0,x).                         \tag{UG15}
\]

PB25--PB31 give F_{*,N}^2<=1/(c_eff N) and
A_N^2>=c_G N^3 Gamma_N, where c_G=e^{-3/2}(3/4)^3.
The one-dimensional decreasing Gaussian sum satisfies
sum_{k in Z}exp(-k^2/N^2)<=1+N sqrt(pi). Taking its cube gives

\[
 \lambda(w_N)\le\frac1{c_{\rm eff}N},\qquad
 \varepsilon(w_N)=\frac{\sum_xg_N(x)}{A_N^2}
 \le\frac{C_1}{c_G\Gamma_N},\qquad
 C_1=(1/4+\sqrt\pi)^3.                                \tag{UG16}
\]

Only Gamma_N tending to infinity is necessary here. It follows
from divergence of the original critical susceptibility and
monotone convergence of g_N to one; the stronger already proved
NG30 gives Gamma_N>=c N^{4/3}. This is the susceptibility of the
original infinite-volume state, not a finite-box Gibbs measure.
No regular variation, fixed scaling dimension, or constant
amplitude asymptotic for A_N is inferred.

Substitution into UG5 proves the quantitative original bound

\[
 \mathfrak U(w_N)\le\min\left\{1,
 \frac{C_{\rm lin}m}{c_{\rm eff}N}
 +\frac{2C_1 M}{c_G\Gamma_N}
 +\sqrt{3(e^{-\kappa m}+p_M/\zeta)}\right\}
 \longrightarrow0                                   \tag{UG17}
\]

with, for example, m=floor(sqrt(N)) and
M=max(1,floor(sqrt(Gamma_N))). Alternatively m=M=floor(sqrt(N))
and NG30 bound its two non-tail errors by O(N^{-1/2}) and
O(N^{-5/6}). No power rate is asserted for p_M.

For any fixed finite K, the actual PM vacuum label distribution is
q_K(B)=t^{|B|} g_{partial B}^{E minus K}/Z_K, B subset K,
with t=tanh(beta_c), the original Z_K and total mass one.
Every boundary is finite and even. If 0<=f,g<=w, the mixed PMB
minimum obeys m_A^H(f,g)<=m_A^H(w): evaluate its cost on a
minimizing scalar matching, whose each mixed pair cost is at most
2 M_w(C_i)M_w(C_j). Consequently

\[
 0\le \sum_{B\subset K}q_K(B)
           E_{\varphi_{E\setminus K}}m_{\partial B}^{E\setminus K}(f_B,g_B)
 \le V\mathfrak U(w) .                               \tag{UG18}
\]

The probes may depend on K and B, and on an independent seed,
provided they are fixed before the fresh sample and dominated
by w. The theorem also permits any other probability distribution
of finite even labels; PM's actual q_K is kept in UG18 to state
the original application exactly.

The bound is uniform in K. Averaging it under the unchanged proper
source/history law nu_N therefore gives convergence to zero for
the **entire** original matching certificate, including arbitrary
history-dependent dominated far probes. Proper completion supplies
finite K_h and retains all zero queries and the empty diagonal;
no moment or spatial estimate on K_h is needed here. Nonnegativity
also gives convergence in probability of the raw mixed cost under
the actual nu_N(dh) q_{K_h}(dB) phi_{E minus K_h}(domega) experiment.

PM/PMB separately prove M_K(f,g)<=R_K(f,g)<=L_K(f,g) when the
probes are fixed before the label. A vanishing M_K is therefore
**not** a vanishing upper bound for R_K or L_K. In particular UG18
does not constrain the full source cost of the actual upper
parity-conditioned mergers to be near the cheapest unconstrained
matching. Their difference can carry the still-unpaid response.

## 6. Canonical limits, sources and remaining research

Start on finite free subgraphs with finite source support and fixed
finite A. Every graph inherits the same degree, bipartition and
finite-energy constants and is dominated by phi_E. The tail of
its marked cluster cardinality is at most the same p_M. This
proves the uniform inequalities without conditioning on a whole
infinite cluster or an infinite collection of FK edge bits.

For a fixed H, increase finite free subgraphs to H. A monotone FK
coupling makes the partition of any finite marked/source vertex
set eventually agree with its limiting partition: every limiting
connection has a finite path witness. The finitely many matching
costs then converge, as do S_H and its second moment for finite
source support. Uniform finite bounds pass to the canonical law.

Next increase finite nonnegative source cutoffs to w. There are
only finitely many A-odd clusters and candidate matchings. Their
masses and each cost increase to the full ones, and the minima
converge. The finite W^2 and W^4 bounds for each fixed source
justify the limiting expectations; UG8 gives the stronger uniform
bound needed in the theorem. No source cutoff or free-box limit
is exchanged with N tending to infinity. After the fixed-parameter
inequalities hold on the canonical graph, take their deterministic
supremum and the displayed source limits.

The critical finite-cluster input is the standard original-model
consequence of zero critical spontaneous magnetization. The direct
source is [Aizenman--Duminil-Copin--Sidoravicius](https://arxiv.org/pdf/1311.1937),
Theorem 1.2 and the nearest-neighbor reflection-positive application
in Corollaries 1.4--1.5. The normalization and FK relation are also
explicit in [Panis v2, section 1.1](https://arxiv.org/html/2406.15243v2#S1.SS1):
m*(beta_c)=phi_wired(0 connected to infinity)=0 and free domination.
No IIC theorem, cluster-size exponent or finite mean cluster size
is used. Susceptibility divergence is consistent with almost-sure
finiteness of each cluster.

| Repository source | Adopted content |
|---|---|
| [PM36](parity-cluster-matching-response-batch-36.md) and [review](../msg/review-parity-cluster-matching-batch-36.md) | Exact scalar matching, true vacuum mixture, the lower-response comparison, and the original history convention. |
| [PMB37](linear-parity-matching-budget-candidate.md) and [review](../msg/review-linear-parity-matching-budget-candidate.md) | UG9, mixed matching definition, finite-coloring and incident-coupling scope. |
| [MC40](minimum-parity-matching-collapse-batch-40.md) | Preceding whole-certificate collapse near histories; shared large/small-cluster mechanism. UG10--UG14 give the full finite proof used here. |
| [PB18](pinned-prefix-budget-batch-18.md) | Finite GHS and original all-real Gaussian field/convolution bounds. |
| [NG24](native-gaussian-prefix-entropy-batch-24.md) | Optional quantitative Gamma_N>=cN^{4/3}; no new susceptibility theorem is claimed. |

This closes the minimum-matching route under arbitrary finite label
placement and arbitrary edge deletion in the original Gaussian
family. It does not close the full parity-conditioned response,
and it does not prove or refute the original non-Gaussian conformal
scaling limit. The next required estimate must retain information
about the actual upper merger law beyond the cheapest possible
pairing of lower odd clusters.
