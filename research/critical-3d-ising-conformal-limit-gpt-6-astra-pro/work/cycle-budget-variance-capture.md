# A cycle-rank obstruction to preselected geometric variance capture

Research date: 2026-10-06. Live baseline: `34d4972b4ff2be4c520c9ff4edd6a974fef087ee`. Original obligations investigated: O2 and O3. Only the existing pro unit is writable. All original CFT obligations remain open.

The preceding work reduces local-field reconstruction to capturing the original positive-source variance in genuine colored-FK fragments. Here we test whether a low-cycle geometric query network can do that. It cannot: on the actual critical lattice, every independently preselected forest captures a vanishing fraction, even if it has arbitrarily many edges and reaches arbitrarily far. More generally the source-weighted cycle rank must be comparable to the source's effective susceptibility. This is a necessary complexity estimate for THIS geometric approximation, not a lower bound on every possible posterior algorithm and not a positive fourth defect.

The proof uses independent auxiliary bond uniforms and a spanning-forest covering argument. It does not assume stochastic monotonicity or the FKG lattice condition for the annealed uncolored double-cluster law. Two exploratory directions remain unresolved: the ordered large-buffer boundary limit, and captured colored covariance versus free-buffer covariance for a general cyclic buffer. The forest version of the latter comparison is proved below.

## 1. Exact setting and independent preselection

Let H be a finite zero-field ferromagnetic Ising graph with vertices at DISTINCT points of Z^d. The queried edge set F consists of nearest-neighbor edges. Other interactions of H do not enter the upper bound. Assume 0<=K_e<=K_*<infinity for e in F. Fix nonzero w>=0 and write

\[
 M_w=\sum_x w_x\sigma_x,\qquad v=E_HM_w^2,\qquad a_2=\sum_xw_x^2.
 \tag{1}
\]

Take two independent original spin replicas sigma,tau and their colored-FK representation. A queried edge can be open only if BOTH replicas align across it; conditional on the replicas, eligible edges open independently with probability

\[
 p_e=1-e^{-4K_e}\le p_*:=1-e^{-4K_*}<1.
 \tag{2}
\]

This is the established double-cluster representation, not a double-current union. Its full uncolored connectivity is G_H(x,y), not G_H(x,y)^2. Only (2) is needed for the finite upper theorem; no long-range property of the spins is needed.

F must be fixed before the replicas and all their auxiliary edge uniforms are sampled. Independent algorithmic randomness may select F; condition on that randomness first. In particular F may depend on N, couplings and the prescribed deterministic source. Selecting F after seeing spin alignments, overlaps, or bond outcomes is NOT covered.

Give every source site an observed singleton if necessary. Let D range over connected components of the open queried subgraph and put

\[
 Q_F=\sum_D\left(\sum_{x\in D}w_x\right)^2,\qquad
 \varepsilon_F=1-E_HQ_F/v.
 \tag{3}
\]

All vertices remain distinct; omitted vertices may instead be left uncovered, which only decreases Q_F. Any further splitting or discarding of these certified fragments also satisfies the upper bound. Equal overlap colors without an open path do not certify a fragment.

Let J=(V(F) union supp(w),F), counting isolated source sites. For its deterministic connected component J_x define

\[
 r_x=|E(J_x)|-|V(J_x)|+1,\qquad
 \bar r_w(F)=a_2^{-1}\sum_xw_x^2 r_x.
 \tag{4}
\]

This is cycle-space dimension, not the number of simple cycles or the number of observed OPEN cycles. The source-weighted average in (4) is at most the maximum component rank and at most the total cycle rank.

## 2. Finite capture upper bound, with a linear cycle budget

**Theorem 1.** Under the preceding assumptions, with

\[
 C_d(p)=\left({1+p\over1-p}\right)^d,
\]

one has

\[
 \boxed{E_HQ_F\le C_d(p_*)\sum_xw_x^2(1+2r_x)
       =C_d(p_*)a_2[1+2\bar r_w(F)].}
 \tag{5}
\]

Consequently

\[
 \boxed{\varepsilon_F\ge
 \max\{0,\ 1-C_d(p_*)a_2[1+2\bar r_w(F)]/v\}.}
 \tag{6}
\]

For independently randomized F, replace bar r_w(F) by its expectation. The bound is uniform in the number of vertices, the distance the query network reaches, and the external spin system. Its constant depends on d and the uniform finite queried coupling bound.

### Proof

Use independent uniforms U_e and set zeta_e=1{U_e<=p_*}. Then zeta is independent Bernoulli(p_*) on F and every colored open edge is a zeta-open edge, pointwise. This domination concerns an explicitly coupled auxiliary Bernoulli process; it does not assume that the annealed colored law itself has a spatial Markov or FKG property.

Choose a spanning tree T_C of each component C of J, before sampling zeta. Let A_C be the distinct endpoints of its r_C surplus edges. Thus |A_C|<=2r_C. For any configuration zeta, its cluster of x satisfies the deterministic inclusion

\[
 C_F(x)\subseteq C_T(x)\ \cup\!
                      \bigcup_{a\in A_{J_x}} C_T(a).
 \tag{7}
\]

Indeed, after removing the surplus edges, every forest component reached by a path from x is either the initial forest component or contains an endpoint of a surplus edge. No independence among these forest components is asserted or needed.

In Bernoulli(p_*) on a nearest-neighbor embedded tree, unique paths give

\[
 E|C_T(x)|=\sum_{y\in T_x}p_*^{\operatorname{dist}_T(x,y)}
 \le\sum_{z\in\mathbb Z^d}p_*^{|z|_1}
 =\left({1+p_*\over1-p_*}\right)^d.
 \tag{8}
\]

Disconnected y contribute zero. The lattice embedding and finite p_*<1 are material. For p_*=0 the formula has its ordinary value one. Taking expectations in (7) proves that every connectivity row of the Bernoulli process, and hence of the colored restriction, sums to at most C_d(p_*)(1+2r_x).

Finally, symmetry and 2w_xw_y<=w_x^2+w_y^2 imply

\[
 E Q_F=\sum_{x,y}w_xw_yP(x\leftrightarrow y\text{ in }F)
 \le\sum_xw_x^2\sum_yP(x\leftrightarrow y\text{ in }F).
 \tag{9}
\]

This proves (5). The full coloring identity E sum_C (sum_C w)^2=v and nonnegative fragment masses imply 0<=EQ_F<=v, so (6) follows. Conditioning on an independent choice of F proves the randomized statement. QED.

The proof actually permits 1+|A_{J_x}| in place of 1+2r_x for any fixed choice of spanning forest. No claim of optimality of that choice, the constant, or the linear-rank order is made.

## 3. A valid forest comparison, and why it is not enough

**Theorem 2.** If F is a forest and H is a finite free zero-field ferromagnet containing it, let v_F be the variance of the SAME source in the free Ising model retaining just F at its ORIGINAL edge couplings. Then

\[
 \boxed{v_F\le E_HQ_F\le C_d(p_*)a_2.}
 \tag{10}
\]

The lower comparison itself does not require a lattice embedding; the upper comparison does. Arbitrary nonnegative extra interactions and hidden vertices of H are allowed.

For x,y in one F-component let gamma be their unique forest path. Conditional independent bond sampling gives the EXACT expression

\[
 P_H(x\leftrightarrow y\text{ through }F)
 =\Big(\prod_{e\in\gamma}p_e\Big)
       P_H(\sigma\text{ is constant on }V(\gamma))^2.
 \tag{11}
\]

For a finite nonempty set A the constant-spin indicator is

\[
 1_{\{\sigma\text{ constant on }A\}}
 =2^{1-|A|}\sum_{D\subseteq A:\ |D|\ {\rm even}}\sigma_D.
 \tag{12}
\]

Its coefficients are nonnegative. GKS comparison from F to H thus increases its expectation. In the zero-field forest, integrating off-path branches gives P_F(constant on gamma)=prod_(e in gamma)(1+tanh K_e)/2. Since p_e=4t_e/(1+t_e)^2, (11) is at least prod_(e in gamma)t_e=G_F(x,y). Diagonal and disconnected pairs are immediate. Nonnegative source contraction proves (10).

This settles the previously open colored-to-free comparison only on forest query graphs. It does not settle E Q_B>=v_B^free for a cyclic induced buffer. More importantly, (5) shows that even the ACTUAL captured variance on any preselected forest is too small for a diffuse critical source. Improving the tree lower estimate cannot remove that obstruction.

## 4. Consequences for the specified critical three-dimensional lattice

Now use the actual nearest-neighbor unit-coupling critical infinite-volume free state on Z^3. Finite-query inequalities pass through free outer boxes, or follow directly from the independent-uniform construction. Put

\[
 p_c=1-e^{-4\beta_c},\quad C_c=C_3(p_c)=(2e^{4\beta_c}-1)^3<\infty.
 \tag{13}
\]

No numerical value of beta_c is needed. For any fixed nonzero nonnegative f in C_c^infinity((-1,1)^3), let w_(N,x)=f(x/N), v_N=<M_N^2>^free_(beta_c), a_(2,N)=sum_x f(x/N)^2 and chi_N=sum_(|x|_infinity<=N)G(x). The established source-scale comparison can be checked directly:

\[
 \boxed{v_N/a_{2,N}\ge c_f\chi_N\quad(N\text{ sufficiently large}).}
 \tag{14}
\]

Here is a proof of the lower side needed here. Choose a small cube where f>=c_0>0. For an integer ell_N comparable to N, this cube contains a translated Lambda_(2ell_N). Summing over x in its inner Lambda_ell_N and differences y-x in Lambda_ell_N yields v_N>=c_0^2 |Lambda_ell_N| chi_ell_N. Also a_(2,N)<=||f||_infinity^2 |Lambda_N|. To compare chi_ell_N and chi_N, use the MMS inequalities g(|z|_1)<=G(z)<=g(|z|_infinity), g decreasing. For r>=3, g(r)<=27chi_r/r^3, hence

\[
 \chi_N\le[1+27(2N+1)^3/r^3]\chi_r\quad(3\le r\le N).
\]

Taking r=ell_N proves (14) with a shape-dependent positive constant. No pure-power law or exponent exists as an assumption in this argument.

Theorem 1 gives the scale-uniform necessary capture budget

\[
 \boxed{{E Q_{F_N}\over v_N}
 \le {C_c[1+2E\bar r_{w_N}(F_N)]\over c_f\chi_N}.}
 \tag{15}
\]

In particular:

* Every independently preselected forest, or family with uniformly bounded source-weighted component rank, has E Q_(F_N)/v_N ->0 and epsilon_(F_N)->1 along ALL N. The query forests can extend arbitrarily far and can have arbitrarily many vertices.
* More generally E bar r_(w_N)(F_N)=o(chi_N) forces the same conclusion. Capturing a fixed fraction q>0 requires E bar r_(w_N)(F_N)>=(q c_f chi_N/C_c-1)/2.
* For each fixed alpha in (0,3/2), a budget E bar r_(w_N)(F_N)=O(N^alpha) cannot capture a fixed positive fraction along the full sequence. In fact limsup epsilon_(F_N)=1.

For the first two statements it suffices that chi_N->infinity. For the last statement use the already established MMS/bubble consequence

\[
 \sup_N\chi_N/N^\alpha=\infty\quad(0<\alpha<3/2).
 \tag{16}
\]

The critical bubble divergence is Duminil-Copin--Panis, Theorem 1.8; the project already reconstructed (16) in `cubic-spatial-threshold.md` and `fixed-dilation-boundary-obstruction.md`. If chi_N<=C N^alpha, MMS gives g(r)<=C' r^(alpha-3), and the shell sum of G^2 converges when alpha<3/2, contradicting that theorem. On scales where chi_N/N^alpha grows without bound, the right side of (15) tends to zero. Only this SUBSEQUENCE conclusion is claimed for an O(N^alpha) rank budget. The endpoint alpha=3/2 is not covered.

For the fragment-recolored source of `fragment-field-transport.md`, its variance divided by the original v_N is E Q_F/v_N. Thus a rank budget o(chi_N) makes this reconstructed scalar converge to zero in L2, while the original scalar has variance one. The elementary Wasserstein lower bound is

\[
 W_2^2(\mathcal L(M_N/\sqrt{v_N}),\mathcal L(\widehat M_N/\sqrt{v_N}))
 \ge[1-\sqrt{E Q_F/v_N}]^2\longrightarrow1.
 \tag{17}
\]

This is failure of the specified geometric reconstruction. It is NOT failure of every statistic computed from the observed overlaps, and does not imply a non-Gaussian original limit. A Gaussian sequence also can resist this poor reconstruction.

## 5. Three distinctions and an exact obstruction to a tempting proof

First, adaptivity changes the problem. From a realized full open configuration, choose a spanning tree of each realized open component. The resulting random edge set is a forest, yet it preserves ALL source connectivity and hence the full quadratic mass. Such a forest is correlated with the auxiliary uniforms and cannot be conditioned on as an independently chosen F. On a single edge, choosing F={e} exactly when it is open already changes its conditional open probability to one. The earlier endpoint-first adaptive protocol is not contradicted. Similarly the rank of a displayed spanning-tree certificate is not the rank of all edges queried in producing it.

Second, bounded degree alone does not imply (8). A binary tree with Bernoulli parameter p=3/4 has expected root-cluster size sum_(j=0)^h(3/2)^j, exceeding C_3(3/4)=343 at depth h=13. Such a tree cannot be embedded with distinct vertices and nearest-neighbor edges in Z^3 at all depths. Polynomial ambient geometry, not just degree, is used.

Third, the uncolored union of the two colored FK processes need not satisfy the FKG LATTICE condition even on a nearest-neighbor square. Take edges e0=01,e1=12,e2=23,e3=30, all with t_e=1/2. Exact probabilities of SPECIFIED open sets include

\[
 P(\varnothing)=17/289,\quad P(\{e_0,e_1\})=20/289,
 \quad P(\{e_2\})=14/289,\quad
 P(\{e_0,e_1,e_2\})=8/289.
 \tag{18}
\]

For A={e0,e1}, B={e2},

\[
 P(A\cap B)P(A\cup B)-P(A)P(B)=-144/83521<0.
\]

Here P(A) means the probability of the exact configuration A, not the increasing event that A's edges are all open. The example is a genuine finite nearest-neighbor ferromagnet but is not the critical infinite-lattice marginal. It disproves the general lattice-condition shortcut, NOT positive association for every increasing event pair. The actual proof uses the independent Bernoulli upper coupling, so it has no such premise.

## 6. Research decision and verification scope

This batch addresses the growing-source capture obstruction directly: a preselected low-cycle network cannot supply the approximation input, even though a forest-to-free covariance comparison is valid. It provides no positive delta_N, no ordered large-buffer upper estimate, no general cyclic colored/free comparison, and no proof of any original O1--O5 conjunction. Deterministic full boxes have rank of order volume and are NOT excluded by (15). No claim that the necessary rank budget is sufficient or optimal is made.

The ordered boundary route remains an active unresolved option, but its strength must be recognized: if its limsup is finite for even one dilation, the infrared upper v_N<=C_f N^5 and the source-mean lower m_(LN)(M_N)>=c_f N^3 m_((L+1)N)^+(0) already imply m_R^+(0)=O(R^(-1/2)) along all large R. This implication does not prove that bound. The recent one-arm paper, arXiv:2510.23423, explicitly separates its high-dimensional upper results from dimension three. No high-dimensional one-arm bound is imported. The genuinely different challenger remains native sourced-current meeting. Further fixed-tree certifications or independent recoloring variants are not substitutes for a scale-uniform positive mechanism.

The checker reconstructs finite colored weights, compares selected cases with independent replica/Bernoulli enumeration, checks every Bernoulli state in the chosen query graphs, the spanning-forest cover, exact tree connection powers, weighted row bounds, and the forest lower comparison. The source-scale and critical statements use the written argument and the indicated established inputs. Exact finite tests are not an independent-agent proof or a formal verification.

Sources: van Engelenburg--Heeney--Lis, arXiv:2609.01362v1, Sections 3.2--3.4 (finite colored representation and attribution); Aizenman--Duminil-Copin, arXiv:1912.07973v4, Proposition 5.1 (MMS; no 4D limit imported); Duminil-Copin--Panis, arXiv:2404.05700v2, Theorem 1.8 and footnote 1 (3D bubble divergence and correlation comparisons); van Engelenburg--Garban--Panis--Severo, arXiv:2510.23423 (one-arm scope audit only, not a mathematical premise of (5) or (15)). Standard finite GKS is used only for (12) and its forest consequence. No disputed CJN coupling monotonicity is used.
