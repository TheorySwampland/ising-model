# Adaptive replica-overlap certificates for the physical fourth defect

Research date: 2026-10-06. Read remote main: `4719eb8ed87f5b659ff64879ea0dd9954db40641`. Original obligation: O3. Only the existing pro unit is writable; the predecessor and existing mathematical bodies are unchanged. No original CFT obligation is completed.

This note returns from the augmented-current comparator to the original fourth defect. Coordinate-by-coordinate observation of the overlap of TWO independent Ising replicas produces increasing, nonnegative lower certificates for the original defect. Adaptive choices and bounded stopping are allowed, with their actual history probabilities. The finite certificate is computable from ordinary spin moments and is exact when all vertices of a finite graph are observed. Every fixed finite certificate transfers to the specified critical infinite-volume free state. Neither exact saturation after observing all overlaps in that infinite state nor a scale-uniform positive certificate is asserted.

The Ginibre rotation and its negative-association mechanism are classical. The recent primary source van Engelenburg--Heeney--Lis, arXiv:2609.01362v1, Sections 3.2--3.4, provides a double-cluster-swapping framework and credits its Ising FKG input to earlier work. The Ising specialization needed below is proved directly from finite Gibbs sums and GKS. The project contribution here is the explicit monotone/adaptive fourth-defect certificate, its spin-moment formula, and its precisely scoped infinite-volume transfer. No literature-priority claim is made.

The earlier project notes `quadratic-overlap-information.md` and `star-overlap-information.md` already study replica-overlap information and fourth-defect comparisons. The source martingale in `source-martingale-deletion-coupling.md` instead concerns an FK coupling of a deleted model. None is used as a premise here. In the notation of Section 4, the present certificate is exactly the explained variance of MM' minus the explained variance of M^2, divided by v^2. Basic replica/variance identities are inherited mathematics; the point here is the nonnegative coordinate-by-coordinate increments, adaptive stopping, and their original-model lower-bound direction.

## 1. An overlap law with conditional positive association

Let H=(V,E) be a finite zero-field pair-ferromagnetic Ising graph with finite couplings K_e>=0. Hidden vertices, disconnected graphs and parallel edges are allowed. Let sigma,tau be independent samples of its free Gibbs law. For a fixed nonzero source w>=0 put

\[
 M=\sum_iw_i\sigma_i,\quad M'=\sum_iw_i\tau_i,\quad
 v=E M^2,\quad D=3v^2-E M^4,\quad\delta=D/(2v^2).
 \tag{1}
\]

Use the original v throughout. Define eta_i=sigma_i tau_i, the agreement set S={i:eta_i=+1}, and the rotated source variables

\[
 X_+=(M+M')/2,\qquad X_-=(M-M')/2.
 \tag{2}
\]

Write Z_{2K}(S) for the ordinary, unnormalised spin partition function on the FREE induced graph H[S], with all surviving couplings doubled, and Z(empty)=1. Direct substitution tau_i=eta_i sigma_i gives

\[
 P(S)=\frac{Z_{2K}(S)Z_{2K}(V\setminus S)}{Z_K(V)^2}.
 \tag{3}
\]

Given the entire S, the two restrictions of sigma to S and V\S are INDEPENDENT zero-field Ising systems with the doubled surviving couplings. Hence, setting

\[
 f(S)=E_{2K,S}(\sum_{i\in S}w_i\sigma_i)^2,\qquad
 k(S)=E_{2K,V\setminus S}(\sum_{i\notin S}w_i\sigma_i)^2,
 \tag{4}
\]

one has E[X_+^2|S]=f(S), E[X_-^2|S]=k(S), and Cov(X_+^2,X_-^2|S)=0. Doubling K in (3)--(4) is exact conditional algebra, not a change of the original target model or an assertion that a doubled critical model is critical.

The law (3) is log-supermodular on subsets. Here is a finite proof of the required input. For x outside A,

\[
 \frac{Z_{2K}(A\cup\{x\})}{Z_{2K}(A)}
 =2\prod_{j\in A}\cosh(2K_{xj})
 \sum_{B\subseteq A,\ |B|\text{ even}}
       \left(\prod_{j\in B}\tanh(2K_{xj})\right)E_{2K,A}\sigma_B.
 \tag{5}
\]

Here K_{xj} denotes the total coupling if parallel edges are present. All terms are nonnegative. Enlarging A increases old even correlations by GKS, the cosh prefactor, and the number of nonnegative terms. Thus Z_{2K} has increasing set-insertion ratios and is log-supermodular. Its complement transform is also log-supermodular, proving the assertion for their product. The finite FKG lattice theorem applies; fixing any collection of coordinates leaves a log-supermodular law on the others. In addition, f is increasing and k decreasing under inclusion, again by GKS and w>=0. Conditional expectations of these functions preserve these monotonicities as a fixed coordinate is increased, by the usual single-site-ratio proof of stochastic monotonicity for a positive log-supermodular law.

All these statements concern the overlap/induced-graph law. They do NOT declare a mixed-field matrix order for the original spins, and use no derivative of a fourth cumulant with respect to K.

The elementary independent-replica computation gives

\[
 E X_+^2=E X_-^2=v/2,\quad
 E[X_+^2X_-^2]=(E M^4-v^2)/8,\quad
 \boxed{\operatorname{Cov}(X_+^2,X_-^2)=-D/8.}
 \tag{6}
\]

Combining (3)--(6) recovers the Lebowitz sign, but a quantitative decomposition is available without an augmented-current comparison.

## 2. Monotone partial-revelation lower certificates

For B subset V let F_B be the sigma algebra generated by the INDIVIDUAL overlap spins (eta_i)_{i in B}. Set

\[
 m_B^+=E[X_+^2\mid F_B],\qquad m_B^-=E[X_-^2\mid F_B],
 \qquad
 \boxed{c_B=1-\frac4{v^2}E[m_B^+m_B^-].}
 \tag{7}
\]

**Theorem 1.** For every such finite ferromagnet and nonnegative source,

\[
 \boxed{0=c_\varnothing\le c_B\le c_C\le\delta
       \quad(B\subseteq C\subseteq V),\qquad c_V=\delta.}
 \tag{8}
\]

Indeed the law of total covariance and (6) give

\[
 \delta-c_B=-\frac4{v^2}E\operatorname{Cov}(X_+^2,X_-^2\mid F_B).
 \tag{9}
\]

The conditional covariance on the right equals Cov(f(S),k(S)|F_B), by conditional independence given the FULL agreement set. It is nonpositive by the conditional FKG statement of Section 1. This proves the lower-certificate bound. For B subset C, conditional covariance between m_C^+ and m_C^- given F_B is also nonpositive: the two functions of the additionally exposed coordinates are respectively increasing and decreasing, and the remaining conditional law is associated. Thus c_C>=c_B. The full-set equality follows from conditional independence. This proof does not assume the two original replicas are independent after partial overlap conditioning.

There is a useful exact increment. At a partial history eta_B=e, reveal i outside B. Write p=P(eta_i=+1|e), and

\[
 a=E[X_+^2|e,\eta_i=+1]-E[X_+^2|e,\eta_i=-1]\ge0,
\quad
 b=E[X_-^2|e,\eta_i=-1]-E[X_-^2|e,\eta_i=+1]\ge0.
 \tag{10}
\]

Then

\[
 \boxed{c_{B\cup\{i\}}-c_B
       =\frac4{v^2}E_{\eta_B}[p(1-p)ab]\ge0.}
 \tag{11}
\]

One-site observation is an independent normalisation check. If F_i=E[M sigma_i], replica symmetry gives m_{\{i\}}^\pm=(v\pm eta_i F_i^2)/2, hence

\[
 \boxed{c_{\{i\}}=F_i^4/v^2.} \tag{12}
\]

This recovers the existing one-site bound D>=2F_i^4; it is not claimed as new. The novel lower certificates add correctly conditioned positive increments, rather than adding (12) over sites without their weights and history dependence.

## 3. Adaptive reveals and the actual critical finite-energy factor

A deterministic decision tree may choose each next unobserved vertex as a function of its previously read overlap signs, and may stop at a bounded stopping time T. Its leaf records retain the identities AND values of all queried coordinates. Each leaf event is a cylinder fixing those coordinates; the choices introduce no additional condition on unobserved coordinates. Independent algorithmic randomness is allowed if it too is included in the history. No selection based on unobserved original spin signs or current geometry is licensed by this assertion.

**Theorem 2.** Define c_T by (7) with the complete stopped history. Then

\[
 \boxed{0\le c_T\le\delta,\qquad
 c_T=\frac4{v^2}E\sum_{j<T}p_j(1-p_j)a_jb_j.} \tag{13}
\]

Any refinement/continuation of this tree increases the certificate. To prove this, apply (11) at each node and weight it by the ACTUAL probability of reaching that node. All terms are nonnegative and the finite covariance martingale telescopes. Apply (9) separately on the cylinder leaves for the upper bound by delta. Bounded stopping avoids an unproved optional-limit argument.

If J_i=sum_{j:ij in E}K_{ij}, finite energy gives, at any such history before exposing i,

\[
 \epsilon_i\le p_i\le1-\epsilon_i,\qquad
 \epsilon_i=\frac{1-\tanh^2 J_i}{2}=\frac1{2\cosh^2 J_i}.
 \tag{14}
\]

Conditional on all OTHER original spins in the two replicas, E eta_i is the product of two conditional magnetisations, each bounded in absolute value by tanh J_i. Average over those unobserved spins to obtain (14). It remains valid at an adaptively chosen unqueried site. On finite free subgraphs of the unit-coupling critical cubic lattice, J_i<=6 beta_c, so the common positive constant epsilon_c=1/[2 cosh^2(6 beta_c)] is valid. No numerical critical temperature is used.

Thus the certificates retain the all-scale, original-normalisation lower estimate

\[
 \boxed{\delta\ge\frac{4\epsilon_c(1-\epsilon_c)}{v^2}
                E\sum_{j<T}a_jb_j.} \tag{15}
\]

For a sequence of actual critical sources M_N and bounded-at-each-N overlap decision trees T_N, an independent estimate liminf v_N^{-2} E sum a_j b_j>0 would imply a positive liminf delta_N. This is a precise SUFFICIENT target, not an estimate supplied by the current note. No claim that the number of queries or the arithmetic cost stays bounded is made.

## 4. A formula using only the original spin moments

The certificate does not require sampling currents or replacing the spin law. For every subset A of a fixed queried set B put

\[
 g_A=E\sigma_A,\quad u_A=E[M\sigma_A],\quad z_A=E[M^2\sigma_A].
\]

Odd/even zeros follow from the original zero-field spin flip. For e in {+1,-1}^B and e_A=product_{i in A}e_i define

\[
 P_B(e)=2^{-|B|}\sum_{A\subseteq B}g_A^2e_A,
\quad Q_B(e)=2^{-|B|}\sum_{A\subseteq B}z_Ag_Ae_A,
\quad R_B(e)=2^{-|B|}\sum_{A\subseteq B}u_A^2e_A.
 \tag{16}
\]

Independence of the two replicas before conditioning and Walsh inversion prove

\[
 P_B(e)=P(\eta_B=e),\quad
 m_B^\pm(e)=\frac{Q_B(e)\pm R_B(e)}{2P_B(e)},
\quad
 \boxed{c_B=1-\frac1{v^2}\sum_e
                 \frac{Q_B(e)^2-R_B(e)^2}{P_B(e)}.}
 \tag{17}
\]

All P_B(e) are positive for finite couplings. Repeated indices in M and the monomials are reduced by sigma_i^2=1, not removed from sums. The corresponding formula on each decision-tree leaf uses its own queried set B and its actual sign record. Only finitely many original spin moments enter a finite tree.

Formula (17) is not a claim that two-point functions alone determine the answer: z_A and u_A can involve higher moments. For example a k-site query can require original spin moments with up to k+2 labelled occurrences, before repetitions are reduced. The number of Walsh entries is exponential in k. This is an exact certificate framework, not an efficient algorithm for large critical boxes.

## 5. Exact examples and necessary qualifications

Take a five-vertex star with center 0, four leaves 1,...,4, all tanh K=1/2, source w=(0,1,1,1,1). Then v=7 and delta=115/196. The best single-site certificate is 16/49. Among ALL fixed queried subsets of size three the best value is

\[
 c_{\mathrm{fixed},3}=4497187/9533440.
\]

There is a better depth-three adaptive rule: read eta_1 and eta_2; if they agree, read eta_3; if they differ, read eta_0. It gives exactly

\[
 \boxed{c_{\mathrm{adaptive},3}=18059371/38133760,
 \qquad c_{\mathrm{adaptive},3}-c_{\mathrm{fixed},3}=531/286720>0.}
 \tag{18}
\]

The checker enumerates all ten fixed size-three subsets to justify this finite comparison. It evaluates the displayed adaptive tree directly; no assertion that greedy selection or this tree is globally optimal is needed.

Observing all FOUR source leaves gives only c_{\{1,2,3,4\}}=403/700. The missing amount is

\[
 \boxed{\delta-c_{\{1,2,3,4\}}=27/2450>0.} \tag{19}
\]

Thus observing all SOURCE overlaps need not saturate the certificate if hidden vertices remain. Observing all five vertices does saturate it by (8).

Nor can an arbitrary overlap statistic replace coordinate revelation in the nonnegativity/monotonicity theorem. For two spins with tanh K=1/2 and M=sigma_1+sigma_2, conditioning ONLY on eta_1 eta_2, rather than on the individual coordinates, gives the quantity in (7) equal to -1/15. This is an exact covariance calculation, not a counterexample to (8). The event eta_1 eta_2=+1 is not a coordinate cylinder; conditional association with the needed order is not licensed there. Signed sources are also excluded from (8): e.g. M=sigma_1-sigma_2 in that same model has D=-1 and delta=-1/2.

No numerical absence of a counterexample to an auxiliary matrix inequality is used as a proof premise or promoted to a critical lower bound.

## 6. Transfer to the specified critical free state and research decision

Fix a finite source support and a finite decision tree querying a finite set of lattice sites. In free-box exhaustion each spin moment in (16) converges to its specified critical free-state value. The overlap finite-energy estimate keeps all finite-history probabilities bounded away from zero at fixed query set size. Consequently every finite certificate, its nonnegative increments, and (8),(13)--(15) pass to that state. Now one may choose a different finite source and finite decision tree at each scale N: the inequalities hold separately at EVERY N with the same epsilon_c.

No identification of the conditional infinite-volume Gibbs law on the FULL agreement/disagreement sets is needed for this passage. Such sets might be infinite, and uniqueness of the doubled-coupling induced systems has not been established here. Therefore c_B increasing to delta as B exhausts the infinite lattice is NOT asserted. Finite-graph saturation must not be silently interchanged with an infinite-volume conditioning limit.

This supplies a direct adaptive lower-certificate mechanism for D, independent of the unresolved reverse comparison for augmented currents. The new active test is whether a macroscopic amount of the positive response product in (15) can be proved on the actual critical lattice. It is not answered by the finite star example or by FKG alone. The graph-uniform A<=2delta question is retained as an independent challenger, with all previous counterexamples to stronger variants preserved. More finite decision-tree optimisations without a scale estimate are not an O3 completion.

O1, O2, O3, O4 and O5 all remain open. No fixed pure-power normalisation, full-limit uniqueness or special conformal covariance is claimed. No independent-agent, proof-assistant, full-history mathematical or literature-priority certification is claimed.

## Verification and primary inputs

The self-contained checker uses integer Gibbs weights at rational tanh couplings, exact two-replica Walsh convolutions, and an independent direct pair enumeration on small models. It independently computes doubled-coupling induced-domain variances, verifies overlap log-supermodularity, conditional monotonicities, every nested certificate and its covariance increment, and the adaptive and counterexample calculations. It uses no floating signs, fitted exponent, numerical beta_c, current cutoff, or simulated critical data. A separate invocation of the inherited current checker is only a preservation regression.

Primary mathematical inputs are the finite GKS inequalities and the finite FKG lattice theorem. The elementary Ising proofs required from their application are stated in Section 1. Context for the Ginibre rotation and the associated two-color model: D. van Engelenburg, L. Heeney, M. Lis, *Double cluster swapping for spin models: Pfaffian relations and sharpness*, arXiv:2609.01362v1, Sections 3.2--3.4 (https://arxiv.org/html/2609.01362v1). That paper is not used as a source of a critical non-Gaussianity theorem. No CJN coupling monotonicity input is used.
