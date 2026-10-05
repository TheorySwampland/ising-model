# Variance-normalized finite-geometry brackets for the original fourth defect

Research date: 2026-10-06. Read live main: `b63e3a31cc52e36d64d7b1928420a68bc476f9ab`. Original obligation investigated: O3. Only the pro unit is writable; the predecessor and all earlier mathematical bodies are unchanged. No original CFT obligation is completed.

The previous endpoint-first protocol saturates a fixed-source defect after exploring complete source clusters, but its expected query count is infinite in the critical state. The present estimate does not require completing any cluster or locating its outer boundary. Certified connected FRAGMENTS already give an upper defect certificate. Their expected captured quadratic source mass determines a volume-independent lower error bar. A separate conditional-moment identity explains the relation to posterior certificates without claiming that arbitrary observations are positivity preserving. The new budget is a fraction of the ORIGINAL source variance, not a fourth power of unresolved l1 mass or an assumption of a finite mean exploration time.

## 1. Finite colored-FK identities and the source variance budget

Let H be a finite zero-field ferromagnetic Ising graph, with finite nonnegative pair couplings. Parallel interactions and hidden vertices are allowed. Fix a nonzero NONNEGATIVE source w, two independent original replicas sigma,tau, and

\[
 M=\sum_i w_i\sigma_i,\quad M'=\sum_i w_i\tau_i,\quad
 v=EM^2>0,\quad \delta=\frac{3v^2-EM^4}{2v^2},\quad
 X_\pm=(M\pm M')/2.                                      \tag{1}
\]

In the colored-FK representation, eta_i=sigma_i tau_i. Given eta, use independent free FK-Ising systems at doubled couplings on the two induced same-eta domains. Equivalently, given sigma,tau, an edge can open only if both replicas agree across it; its opening probability is 1-exp(-4K_e). Let G be the sigma-field of eta and all these bonds. Given G, the sigma colors of the full open components are independent fair signs, and tau=eta sigma. These bonds are not double random currents: their union has connectivity G_H(i,j), not G_H(i,j)^2.

For each full component C put a_C=sum_(i in C) w_i and let its eta color be s_C. Define

\[
 S_+=\sum_{s_C=+1}a_C^2,\quad S_-=\sum_{s_C=-1}a_C^2,
 S=S_++S_- .                                             \tag{2}
\]

Independent fair sigma colors imply E[M^2|G]=S, E[X_+^2|G]=S_+, E[X_-^2|G]=S_-, and E[X_+^2 X_-^2|G]=S_+ S_-. Expanding two independent replicas gives E[X_+^2 X_-^2]=(EM^4-v^2)/8. Consequently

\[
 \boxed{ES=v,\qquad \delta=1-4E[S_+S_-]/v^2.}             \tag{3}
\]

The representation and (3) are reconstructed standard inputs, not claimed as newly discovered. The finite upper-Wick moment inequality, including repeated indices, gives for every integer k>=1

\[
 EM^{2k}\le (2k-1)!!\,v^k .                              \tag{4}
\]

It applies after contraction with nonnegative w. In particular 0<=delta<=1. Jensen applied to E[M^2|G] proves the useful moment budget

\[
 \boxed{E(S/v)^k\le (2k-1)!! .}                          \tag{5}
\]

Also E exp(theta S/v)<=E exp(theta M^2/v)<=(1-2theta)^(-1/2) for 0<=theta<1/2. The final inequality follows by summing (4), or by a Gaussian integral and the source sub-Gaussian MGF. The conditional geometry need not be independent of its eta colors. Only the remaining fair sigma-coloring is used.

## 2. Any certified fragment collection gives a two-sided geometric interval

A fragment collection D consists of disjoint vertex sets, each contained in one true open component, with its correct eta color. It may cover only part of the source. One sufficient construction is a set of observed vertices with any set of observed open bonds between them, taking the connected components of that subgraph. Fragments can be pieces of the same true component. No proof that their outer edges are closed is required. Same eta color ALONE is not a connectivity certificate.

Put

\[
 Q_\pm=\sum_{D\in\mathcal D:\,s_D=\pm1}
               \left(\sum_{i\in D}w_i\right)^2,
 Q=Q_++Q_-,\quad R=S-Q .                                 \tag{6}
\]

Since w>=0, splitting a component cannot increase the sum of squared source masses. Thus 0<=Q_+<=S_+, 0<=Q_-<=S_-, and 0<=R<=S. Define quantities involving only the fragment observables and the original v:

\[
 \varepsilon=1-EQ/v=ER/v\in[0,1],\qquad
 U_{\mathcal D}=1-4E[Q_+Q_-]/v^2.                        \tag{7}
\]

For 0<e<=1 define

\[
 \Psi(e)=\inf_{k\in\mathbb Z,\ k\ge2}
       \big[(2k-1)!!\,e^{k-2}\big]^{1/(k-1)},
 \qquad\Psi(0)=0.                                       \tag{8}
\]

**Theorem 1 (finite-geometry defect bracket).** Every fragment collection, including a randomly or adaptively selected one, satisfies

\[
 \boxed{\max\{0,U_{\mathcal D}-4\Psi(\varepsilon)\}
              \le\delta\le U_{\mathcal D}\le1.}          \tag{9}
\]

The bound is uniform in graph size, all finite nonnegative couplings, source support and source weights. No small fourth-defect hypothesis is used. The random collection must consist of genuine fragments without duplicated vertices; independent algorithmic randomness is harmless. The geometric interval itself requires no positive-association property for the rule selecting the fragments. Its endpoints involve exact expectations, not a statistical confidence interval from a single sampled geometry.

Proof: write R_+=S_+-Q_+, R_-=S_--Q_-. Pointwise,

\[
 0\le S_+S_--Q_+Q_-
   =Q_+R_-+Q_-R_++R_+R_-\le S R .                       \tag{10}
\]

For k>=3, 0<=R<=S and Holder with conjugate exponents (k-1)/(k-2), k-1 give

\[
 E[SR]\le (ER)^{(k-2)/(k-1)}(ES^k)^{1/(k-1)}.
\]

For k=2 the same displayed bound follows directly from SR<=S^2. Combining with (5),

\[
 \boxed{E[SR]/v^2\le
 [(2k-1)!!\,\varepsilon^{k-2}]^{1/(k-1)}}.              \tag{11}
\]

Equations (3),(10),(11) prove (9). If epsilon=0, R=0 almost surely and the two bounds coincide. No reciprocal probability of a rare history occurs.

The modulus tends to zero almost linearly. With L=log(1/e), choose k=1+max{1,ceil L}. The elementary product estimate (2k-1)!!<=(2k)^(k-1) and L/(k-1)<=1 imply

\[
 \boxed{\Psi(e)\le2\mathrm e\,e\,[2+\log(1/e)] .}        \tag{12}
\]

Here the first e in 2 mathrm e is Euler's constant, while the following e is the argument; equivalently Psi(epsilon)<=2 exp(1) epsilon[2+log(1/epsilon)]. Thus the interval width is at most min{1,8 exp(1) epsilon[2+log(1/epsilon)]}. The constants and logarithmic order are upper bounds, not claimed optimal. The integer-k bounds in (8) can be checked with rational powers cleared and do not require a numerical logarithm.

## 3. A conditional-moment gap, without an arbitrary-filtration sign claim

Let F be a sub-sigma-field of the full colored geometry G (independent algorithmic randomness can be adjoined), and suppose the fragments and their colors are F-measurable. Define

\[
 c_F=1-4E[E(X_+^2|F)E(X_-^2|F)]/v^2.
\]

This expression is NOT asserted nonnegative or below delta for an arbitrary F. The previously studied endpoint-first protocols give such a lower certificate, but their general sign theorem is not needed for the following identity or for Theorem 1.

Let f=E(S_+|F), k=E(S_-|F), q_+=f-Q_+, q_-=k-Q_-, q=q_++q_-, and Y=f+k=E(S|F). Then 0<=q<=Y, E q=epsilon v, and Jensen gives E(Y/v)^j<=(2j-1)!! for every integer j. Therefore

\[
 0\le U_{\mathcal D}-c_F
 =\frac4{v^2}E[Q_+q_-+Q_-q_++q_+q_-]
 \le\frac4{v^2}E[Yq]\le4\Psi(\varepsilon).              \tag{13}
\]

This proves closeness to the geometric upper certificate whenever the missing variance is small, without silently upgrading arbitrary bond observations to positive revelation steps. Computing c_F still requires exact conditional source moments; the geometric lower endpoint (9) does not. For the two-spin model of correlation 1/2 and unit weights, observing only the uncolored bond gives c_F=-1/9. Keeping no fragments gives epsilon=1 and U=1, entirely consistent with (13). The endpoint-first restriction remains necessary for the separate monotone-lower-certificate interpretation.

If a deterministic or adaptive refinement only adds vertices/open bonds and merges fragments, Q_+ and Q_- increase pathwise, epsilon decreases, and U_D decreases. The raw lower endpoint in (9) need not be monotone. Taking the maximum of its previous valid values makes a nested lower bracket. No arbitrary-filtration monotonicity of c_F is inferred.

## 4. Deterministic finite buffers in the specified critical state

Use the actual critical infinite-volume free state of the nearest-neighbor unit-coupling Ising model on Z^3. The live `overlap-buffer-saturation.md`, Sections 2,5, proves the selected-free full-overlap disintegration and the colored-FK representation used in (2)-(3). Its proof uses the ADS zero-magnetization theorem. No assertion of uniqueness of all Gibbs states on the random doubled domains is needed here.

Fix a finite source. In a finite induced box B containing its support, reveal eta on B and all colored bonds with BOTH endpoints in B. Use their connected components as fragments D_B; do not query any edge crossing the boundary. All observed bonds are endpoint-first. This takes at most |B|+|E(B)|<=4|B| coordinate/bond queries. This counts revelation from an already sampled joint configuration, not the time required to sample the critical Ising state or integrate its distribution. All expectations remain in the infinite critical joint law; a free Ising model on B is not substituted for that marginal.

As B increases along a deterministic exhaustion, any two fixed source vertices that belong to the same full cluster are eventually connected by an observed finite path. There are finitely many such source pairs. Therefore Q_{B,+} increases to S_+ and Q_{B,-} to S_- almost surely. For a fixed source the masses are bounded by ||w||_1^2, so dominated convergence gives

\[
 \boxed{\varepsilon_B\downarrow0,\qquad
 U_B\downarrow\delta,\qquad
 c_{F_B}\longrightarrow\delta.}                               \tag{14}
\]

The best-so-far geometric lower bracket in (9) increases to delta as well; the displayed convergence of c uses (13), not an assertion about all filtrations. Eventual equality of the SOURCE connectivity partitions is a pathwise finite fact; it does not provide a stopping test that knows no future outside connection can occur. No complete source cluster or outer boundary has to be explored. This avoids the infinite mean query cost of the full-cluster protocol by using finite deterministic budgets and controlled error, not by claiming a finite-mean exact stopping rule.

The missing variance fraction has the exact interpretation

\[
 \boxed{\varepsilon_B=\frac1v\sum_{i,j}w_iw_j
       P(i\leftrightarrow j\text{ in full colored FK},\
           i\not\leftrightarrow j\text{ using only edges inside }B).} \tag{15}
\]

The connectivity here is G, not G squared. Repeated indices contribute zero to (15), since the source support is included in B. If a full connection cannot be realized inside B, the cluster of i exits B. The live colored-FK escape bound for each color yields

\[
 \boxed{\varepsilon_B\le\min\left\{1,
 \frac{2\|w\|_1}{v}\sum_iw_i m_B^+(i)\right\},}         \tag{16}
\]

where m_B^+ is the ORIGINAL-temperature plus-boundary magnetization. The factor two counts the two colors. This is optional boundary control of a second-moment budget. It is not an upper bound on delta itself.

At growing source scale, (9),(13) hold separately at EVERY N. In particular epsilon_(B_N,w_N)->0 is sufficient for an asymptotically vanishing bracket width, without any source-mass/variance prefactor beyond epsilon itself. If independently one proves

\[
 \limsup_N 4E[Q_{B_N,+}Q_{B_N,-}]/v_N^2\le1-d,
 \qquad\varepsilon_{B_N}\to0\quad(d>0),                 \tag{17}
\]

then liminf delta_N>=d. Neither condition in (17) has been established here for a fixed-dilation critical buffer. The first is a positive geometric response problem; the second is variance capture. Neither may be inferred from mere finiteness of clusters, small single-site responses, or a large fraction of queried vertices. Existence of sufficiently large buffers for each finite source gives no uniform radius or complexity in N.

## 5. Exact controls distinguishing the new budget

For n independent fair spins, w_i=1, reveal k sites and keep their singleton fragments. The full colored components are singletons. Then

\[
 v=n,\quad\delta=1/n,\quad\varepsilon=(n-k)/n,
 \quad U=1-k(k-1)/n^2,\quad c_F=k/n^2,
 \quad U-c_F=1-k^2/n^2.                                 \tag{18}
\]

Choosing n=m^4 and n-k=m^3 gives epsilon=1/m->0, so (9) shrinks to the true defect. Even if previously completed sites were removed from the old unresolved-source bound, that bound would be (n-k)^4/v^2=m^4, hence vacuous after clipping at one. This is a calibration family, not a critical-lattice lower bound; delta actually tends to zero.

Counting revealed source sites without weights also fails. Take m^2 unit-weight independent spins and one additional spin of weight m. Reveal all unit-weight sites but not the heavy one. The queried fraction tends to one, yet

\[
 v=2m^2,\quad\varepsilon=1/2,\quad
 \delta=1/4+1/(4m^2),\quad U=3/4+1/(4m^2),
 \quad U-\delta=1/2.                                    \tag{19}
\]

The heavy atom is deliberately unlike a diffuse continuum test source. This example isolates why variance capture is not vertex-count capture.

Nonnegative source weights are essential. For two spins with correlation 3/4 and source (1,-1), full colored connection has probability 3/4. Then v=1/2, S is 0 or 2 with probabilities 3/4 and 1/4, so ES^2=1>3v^2=3/4. Thus the moment input (5) at the original v fails for signed sources. Nor may one merge two disconnected vertices merely because their overlaps have the same sign: two independent unit-weight spins would then have EQ=3>v=2, an invalid negative epsilon. The checker retains both controls.

## 6. Evidence, sources and research decision

The new finite checks use integer colored-FK weights and independent original-replica/Bernoulli enumeration. They verify fair-color conditional moments, the whole variance budget, the integer-k inequalities for k=2,...,8 with rational powers cleared, safe posterior brackets, nested fragment refinements, direct boundary comparisons and the all-size calibration algebra. The logarithmic modulus is proved by the explicit integer-k choice, not by plotting or floating signs. Finite tests do not certify the infinite-volume disintegration or a critical-scale response.

Primary inputs are: Aizenman--Duminil-Copin, arXiv:1912.07973v4, Section 6.3 equation (6.44), only the finite upper-Wick inequality; Edwards--Sokal, Phys. Rev. D 38 (1988), 2009--2012, DOI 10.1103/PhysRevD.38.2009, only conditional fair cluster coloring; van Engelenburg--Heeney--Lis, arXiv:2609.01362v1, Sections 3.2--3.4, context for the two-color representation and its known Ising association; and the pinned live overlap-buffer note, with its explicitly scoped ADS input, for the critical representation and (16). The four-dimensional scaling conclusion is never imported. CJN coupling monotonicity and random-domain Gibbs uniqueness are not used.

No original obligation is completed. The advance is a variance-normalized, deterministic finite-geometry error budget, not an independent positive critical certificate. The next physical estimate remains (17). More fragment enumeration on small graphs or larger existence-only buffers cannot substitute for that scale estimate. There is no independent-agent, proof-assistant or literature-priority claim.
