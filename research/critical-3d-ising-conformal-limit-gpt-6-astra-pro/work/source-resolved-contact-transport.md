# Source-resolved contact transport and a symmetric four-point minorant

Ising 3.3.1. Research date: 2026-10-07. Inspected baseline: `ddff5bbf64b1068af6b1abfe727342a64bf02927`. Original obligation investigated: O3. The prescribed three-dimensional critical non-Gaussian conformal limit is not constructed.

## Research decision

The preceding [transport certificate](contact-transport-certificate.md) minimizes contact after the source endpoints have been averaged away. Its optimum can be zero even for independent Ising spins whose physical fourth defect is positive. This continuation retains the conditional cluster law of each source pair before optimization. It proves a stronger physical lower certificate, domination of the usual source-star lower functional, and exactness on all forests. Optimizing the three pairings of a fixed quadruple gives a symmetric pointwise minorant and recovers the full boundary-source defect in a planar disk. These are finite original-source statements, not a source-scale estimate.

The distinction is more than retaining labels in a record: a coupling must have the prescribed two cluster marginals CONDITIONAL ON BOTH source pairs, while the source pairs themselves retain their independent original law. An unrestricted coupling of marked mixtures does not impose this and need not improve the old bound.

The finite max-flow principle and current factorization are credited inputs. The new connection is the conditional optimization, its coefficientwise contraction and its precise sharpness boundary. A homogeneous K4 has a strictly positive gap for every finite positive coupling when all four sites carry source; even optimized pairings do not always recover the physical defect. No literature-wide novelty, independent-agent review, or formal certification is claimed.

[Exact check](../checks/check_source_resolved_transport.py) | [Source record](../input/sources/source-resolved-contact-transport.json) | [Self-review](review-source-resolved-contact-transport.md)

## 1. Original finite laws

Let H have finite vertex set Omega, free boundary, zero field and finite nonnegative pair couplings K_e. Zero-coupling edges can be ignored for connectivity. Write G_ab=E_H sigma_a sigma_b, including G_aa=1. A current n has raw weight product_e K_e^(n_e)/n_e! and parity boundary partial n. Z_H(A) is its source-A partition, Z_H=Z_H(empty), and W_H=Z_H^2. The spin partition is 2^|Omega| Z_H.

Whenever G_ab>0, let Q_ab be the law of the full positive-support component containing the MARKED a in an independent pair of currents with boundaries a triangle b and empty. The component also contains b. When a=b the parity boundary is empty but the mark is retained. Hence Q_ab=Q_ba as vertex-set laws. For a source w>=0, w not identically zero, set

\[
 M=\sum_xw_x\sigma_x,\quad V=E_HM^2,\quad F_x=(Gw)_x,
 \quad \delta=\frac{3V^2-E_HM^4}{2V^2},\qquad
 \lambda_{ab}=\frac{w_aw_bG_{ab}}{V}.
 \tag{1}
\]

The pair labels are ORDERED; sum lambda_ab=1, including repetitions. Infeasible pairs have zero lambda. The old one-component mixture is Q_w=sum_ab lambda_ab Q_ab, and the independent augmented-contact probability is Theta under Q_w tensor Q_w (four currents).

For a fixed feasible channel ab|cd put

\[
 D_4(a,b,c,d)=G_{ab}G_{cd}+G_{ac}G_{bd}+G_{ad}G_{bc}
              -E_H[\sigma_a\sigma_b\sigma_c\sigma_d],
\]
\[
 p_{ab|cd}=\frac{D_4(a,b,c,d)}{2G_{ab}G_{cd}}.
 \tag{2}
\]

Finite switching identifies p as the contact probability of TWO sourced currents, with sources ab and cd; it lies in [0,1]. In particular sum_abcd lambda_ab lambda_cd p_ab|cd=delta. We use Aizenman--Duminil-Copin, arXiv:1912.07973v4, (3.11), the first equality of (A.7), and (A.10). The corresponding arguments are finite current identities, not four-dimensional limit theorems. The probability-level independent-augmentation comparison is not a samplewise inclusion under naive regrouping of four currents.

## 2. Conditional switching gives the required coupling

For feasible ab and every induced set S containing both marks let B_ab(S) be the raw weight of a sourced-plus-vacuum pair on S whose marked union component spans S; it is zero otherwise. For repeated marks a=a, S must still contain a. Full-component decomposition gives

\[
 Q_{ab}(S)=\frac{B_{ab}(S)W_{H\setminus S}}{W_H G_{ab}}.
 \tag{3}
\]

Both current counts on edges leaving S are zero; the exterior pair is vacuum. Their weights, including all current multiplicities, therefore factor exactly. Inside an induced domain U, summing the same decomposition gives sum_{S subset U} B_ab(S) W_{U minus S}=W_U G_U(a,b). Interpret G_U(a,b)=0 if a or b is not in U; this includes a deleted repeated mark, even though its parity source set is empty.

For disjoint S,T define

\[
 R(S,T)=\frac{W_HW_{H\setminus(S\cup T)}}
 {W_{H\setminus S}W_{H\setminus T}},\qquad
 \nu_{ab|cd}(S,T)=\mathbf1_{S\cap T=\varnothing}
 Q_{ab}(S)Q_{cd}(T)R(S,T).
 \tag{4}
\]

No estimate on R or R^q is needed. Summing T in (4), using (3), gives

\[
 \nu_1(S)=Q_{ab}(S)\frac{G_{H\setminus S}(c,d)}{G_{cd}}
 \le Q_{ab}(S).
 \tag{5}
\]

Similarly nu_2(T)=Q_cd(T)G_(H minus T)(a,b)/G_ab <=Q_cd(T). The inequalities are ordinary finite GKS under free deletion. The first equality of ADC (A.7) gives

\[
 \nu(1)=1-p_{ab|cd}.
 \tag{6}
\]

This is a switched subcoupling, not the direct pair of physical components before switching. Its two remaining marginal measures r_1=Q_ab-nu_1 and r_2=Q_cd-nu_2 are nonnegative and each has mass p. If p>0,

\[
 \pi_{ab|cd}=\nu_{ab|cd}+r_1\otimes r_2/p
 \tag{7}
\]

is a probability coupling with EXACT marginals Q_ab and Q_cd and contact probability at most p. At p=0 take pi=nu; at p=1 formula (7) is harmless. The completion is not asserted to have the physical independent-current law.

Define the source-channel transport cost

\[
 c_{ab|cd}=\min_{\pi\in\Pi(Q_{ab},Q_{cd})}
               \pi(S\cap T\ne\varnothing).
 \tag{8}
\]

Compactness of a finite coupling polytope ensures attainment, including irrational Ising probabilities. Equations (5)--(7) prove

\[
 \boxed{0\le c_{ab|cd}\le p_{ab|cd}.}
 \tag{9}
\]

This rederives the dominated marginals BEFORE source averaging; it is not inferred from domination of the averaged marginals alone.

## 3. Hall dual and the hierarchy of source certificates

For a family A of Q_ab component states define its disjointness neighborhood in the OTHER support by N_cd(A)={T in supp Q_cd: S cap T=empty for some S in A}. The rectangular max-flow/min-cut formula is

\[
 \boxed{c_{ab|cd}=\max_A[Q_{ab}(A)-Q_{cd}(N_{cd}(A))].}
 \tag{10}
\]

The empty family gives zero. Unlike the same-law theorem, A need not be an intersecting family and the two supports and probabilities can differ. Proof: put left capacities Q_ab, right capacities Q_cd and middle capacity two on each disjoint pair. The maximum avoiding subcoupling has mass at most one, so a minimum cut uses no middle arc. The least cut with left family A has capacity 1-Q_ab(A)+Q_cd(N_cd(A)). A maximum flow exists by compactness; its residual source-reachable cut proves equality without assuming an irrational augmenting algorithm terminates. Completing its residual marginals yields only contact pairs, since a residual disjoint pair could carry more flow. This proves (10), by the classical finite max-flow mechanism already credited to Ford--Fulkerson (1956).

The corresponding bounded dual has functions f=1_A, g=-1_N with f(S)+g(T)<=1_{S cap T nonempty} for ALL states. Thus a channel can be bounded below from two separate conditional single-component expectations. Optimizing over an observed support alone is not permitted: the dual must hold on every possible underlying record.

Define

\[
 \mathcal C_w=\sum_{a,b,c,d}\lambda_{ab}\lambda_{cd}c_{ab|cd}.
 \tag{11}
\]

Equivalently choose the two original pair labels independently first, then optimize a component coupling whose first marginal CONDITIONAL ON BOTH labels is Q_ab and whose second is Q_cd. The product coupling is feasible, and finite separability gives (11). Merely requiring the one-label marginals or independent labels without these conditional marginal constraints is a weaker problem; it is not called (11).

Mixtures of the channel-optimal couplings have unconditional marginals Q_w, so the preceding unlabelled certificate d(Q_w) is at most C_w. From (9),

\[
 \boxed{\mathfrak d(Q_w)\le\mathcal C_w\le\delta\le\Theta.}
 \tag{12}
\]

There is a second useful lower bound. Every Q_ab component contains a, so every coupling pays at least Q_cd(a in T)=G_ca G_ad/G_cd. Therefore

\[
 \boxed{\mathcal C_w\ge
 \frac{\sum_aw_aF_a^3}{V^2}.}
 \tag{13}
\]

Indeed multiplying that one-visit formula by lambda_ab lambda_cd and summing b,c,d yields the displayed three factors F_a. This proves domination for EVERY graph and nonnegative source; it is not based on a single numerical example or on GHS. The inequality is at the original V. Since F_a>=w_a and at least one w_a>0, C_w>0 on every finite nonzero-source experiment. This says nothing about a uniform positive source-scale limit.

The unnormalized quantity V^2 C_w is a homogeneous degree-four source polynomial with fixed nonnegative coefficients G_ab G_cd c_ab|cd. The optimized coupling problem defining those coefficients contains no w and no original four-point function. All current component laws, however, depend on the full original graph; they are not specified by the two-point matrix alone.

## 4. Symmetric pointwise minorant and exact calibration

For any four labels define

\[
 \mathcal T_4(a,b,c,d)=2\max\{
 G_{ab}G_{cd}c_{ab|cd},\ G_{ac}G_{bd}c_{ac|bd},\
 G_{ad}G_{bc}c_{ad|bc}\}.
 \tag{14}
\]

A term with zero pair-correlation product is defined as zero, without defining an infeasible Q. If such a channel occurs then its fourth defect is zero, by finite factorization over positive-coupling components, or continuity from strictly positive connections. From (9),

\[
 \boxed{0\le\mathcal T_4\le D_4.}
 \tag{15}
\]

The maximum makes T_4 invariant under every permutation of the four labels. Set

\[
 \mathcal C_w^{\rm sym}=
 \frac1{2V^2}\sum_{a,b,c,d}w_aw_bw_cw_d\mathcal T_4(a,b,c,d).
\]
\[
 \boxed{\max\!\left\{\mathfrak d(Q_w),\frac{\sum_xw_xF_x^3}{V^2}\right\}
 \le\mathcal C_w\le\mathcal C_w^{\rm sym}\le\delta.}
 \tag{16}
\]

Pairing optimization is performed in a pointwise minorant of the symmetric D4 numerator. It does NOT choose a pairing inside the original probability law and retain the wrong channel denominator. The original source polynomial and V^2 remain unchanged.

### Repeated marks on any graph

If the two pairs share a physical mark, every component pair meets and c=p=1. If a repeated mark is internal to one pair, say aa|bc, then

\[
 p_{aa|bc}=G_{ab}G_{ac}/G_{bc}=Q_{bc}(a\in T).
\]

The first component always contains a, giving c>=p and hence c=p by (9). These cases cover every feasible quadruple with fewer than four distinct vertices. Consequently C_w=C_w^sym=delta whenever the source support has at most three vertices, with arbitrary hidden vertices and cycles. Repetition is part of the proof, not removed by conditioning on four different labels.

### Every finite forest, at every feasible fixed channel

On a positive-coupling tree, the ab source parity is exactly the unique path P_ab. Thus Q_ab is the component of this forced path with independent edges of opening probabilities t_e^2 off the path, t_e=tanh K_e. This follows by summing the two even count laws; their joint absence probability is sech^2 K_e. It includes singleton paths for a=b.

If P_ab and P_cd meet then c=p=1. If the paths lie in different components, c=p=0. Otherwise let Gamma be the unique connector between disjoint paths, meeting P_cd at v. The original two-current contact needs all connector edges open, giving p=product_(e in Gamma)t_e^2. EVERY Q_cd component contains v, while Q_ab hits v with exactly that probability. Hence c>=p, and (9) proves equality. Alternatively the same Bernoulli edge field in both augmented samples attains it. Side branches cannot bypass Gamma.

Thus

\[
 \boxed{c_{ab|cd}=p_{ab|cd}\text{ on forests},\qquad
        \mathcal C_w=\mathcal C_w^{\rm sym}=\delta.}
 \tag{17}
\]

This is a different sharp statement from the prior independent-augmentation comparison Theta<=(1+t_max)delta. No independence is imposed on the minimizing component coupling.

For n>=2 independent equal-source spins the unlabelled optimum is zero (derange singletons), whereas C_w=C_w^sym=delta=1/n. For arbitrary weights the recovered value is sum w_x^4/(sum w_x^2)^2. Retaining labels while allowing their joint law to be changed does not recover this value: the same derangement is still allowed. This calibrates the conditional marginal constraint in Section 3.

### Planar disk boundary, after pairing optimization

Suppose the graph is embedded in a closed disk, and all source vertices lie on its boundary. Four distinct source marks in cyclic order a,b,c,d have the property that any connected a-to-c set and connected b-to-d set meet: a simple joining arc separates the alternating boundary points. Thus c_ac|bd=p_ac|bd=1. Equations (2),(14),(15) give T4=D4. Repeated marks were already covered. Therefore C_w^sym=delta for such sources. This recovers standard planar alternating-source switching as a calibration, not a new conformal-invariance theorem. C_w without pairing optimization can be smaller, as the square check confirms. The boundary-of-a-disk hypothesis does not cover four arbitrary interior vertices of a planar graph, nor projection of three-dimensional paths onto a plane.

## 5. A strict four-site gap that survives pairing optimization

Let H=K4 with all six edges having the same t=tanh K in (0,1). For a fixed pair ab, Q_ab is supported on the four sets ab, abc, abd and abcd. Against Q_cd for four distinct marks, the ONLY avoiding pair is (ab,cd). Symmetry gives equal masses q_2 on those two states, hence

\[
 c_{ab|cd}=1-q_2.
 \tag{18}
\]

The exact high-temperature polynomials are

\[
 z=1+4t^3+3t^4=(1+t)^2(3t^2-2t+1),
\]
\[
 h=t+2t^2+2t^3+2t^4+t^5=t(1+t)^2(1+t^2),
 \quad z_4=3t^2+4t^3+t^6.
\]

Thus G_ab=h/z, and full-component factorization gives

\[
 q_2=\frac{\sinh K\cosh^3K}{Z_H^2G_{ab}}
     =\frac{t(1-t^2)^4}{zh}.
\]

The remaining quantities simplify to

\[
 c(t)=\frac{2t(t^3+t^2-t+1)}{(1+t^2)(3t^2-2t+1)},
 \quad p(t)=\frac{4t(t^2-t+1)}{(1+t^2)^2},
\]
\[
 \boxed{p(t)-c(t)=
 \frac{2t(1-t)^5}{(3t^2-2t+1)(1+t^2)^2}>0.}
 \tag{19}
\]

The quadratic denominator is positive. This is an all-positive-finite-coupling calculation, not a temperature-grid inference. In particular c(t)/p(t)->1/2 as t decreases to zero. The last statement is about a FOUR-DISTINCT-MARK channel; it is not the ratio of common-source defects at weak coupling.

All three pairings are equivalent by K4 symmetry, so optimizing them does not remove the gap. For arbitrary w>=0 on these four vertices, putting g=h/z, every repeated-label term is exact by Section 4 and hence

\[
 \boxed{\delta-\mathcal C_w^{\rm sym}
       =\delta-\mathcal C_w
       =\frac{24w_0w_1w_2w_3g^2}{V^2}[p(t)-c(t)].}
 \tag{20}
\]

At K=log2, t=3/5 and all w_i=1, exact replay gives

\[
 g=51/55,\quad p=285/289,\quad c=183/187,
\]
\[
 \delta=5285/5408,\quad
 \mathcal C_w^{\rm sym}=\mathcal C_w=116189/118976,
 \quad \delta-\mathcal C_w=81/118976>0.
 \tag{21}
\]

The former unlabelled certificate is 16703/17875 and the source-star value is 52/55; both are smaller. K4 is not a nearest-neighbor cubic subgraph and no subdivision preserving this contact law is asserted. The example rejects equality of the refined certificate with the physical defect on all graphs, not a universal reverse contact inequality or a critical non-Gaussian limit.

## 6. Certified observation, error and the actual critical target

For fixed source labels, a deterministic observation may replace each complete component by a certified subset or other record. A stated observed meeting must imply full underlying meeting for EVERY compatible pair of components. The minimum observed certified-contact cost is then at most c_ab|cd. Empty subsets never certify contact with themselves. The same rectangular flow includes permitted self-pairs where appropriate.

For two pairs of laws on a common observation alphabet,

\[
 |c(P,Q)-c(P',Q')|\le\|P-P'\|_{TV}+\|Q-Q'\|_{TV}.
 \tag{22}
\]

Glue a maximal coupling in each marginal to any minimizing transport; outside either discrepancy event the bounded zero-one cost is unchanged. This proves (22) in both directions. For fixed original lambda and approximate Q_ab laws with errors e_ab,

\[
 \delta\ge\mathcal C_{w,\mathrm{obs}}^{\mathrm{approx}}
           -2\sum_{ab}\lambda_{ab}e_{ab}.
 \tag{23}
\]

This averages the errors in the original pair distribution, not a uniform worst-case bound divided by a rare channel probability. If the pair probabilities themselves are approximated, their additional error must also be paid; (23) does not silently permit it. For the symmetric minorant, first replace each observed channel cost by max(0,c_approx-e_ab-e_cd), then apply (14). Choosing an optimal witness from a finite sample alone supplies no error bound and no constraints on unseen records.

### Joint marked-law stability, without rare-channel division

Let U(alpha,S)=lambda_alpha Q_alpha(S) be the joint law of the ordered pair label alpha=(a,b) and its component. On a common finite alphabet allow zero-mass labels, and define the unnormalized channel cost

\[
 L_{\alpha\beta}(U,V)=m_\alpha n_\beta
 c(U_\alpha/m_\alpha,V_\beta/n_\beta),
 \quad m_\alpha=U_\alpha(1),\quad n_\beta=V_\beta(1),
\]

with value zero if either mass is zero. The Hall form (10) equivalently reads

\[
 L_{\alpha\beta}(U,V)
 =\max_A\{n_\beta U_\alpha(A)-m_\alpha V_\beta(N(A))\}.
 \tag{24}
\]

For fixed V_beta and n_beta>0, each quantity inside the maximum is the integral against U_alpha of n_beta times a function with values in [-1,1]. Thus

\[
 |L_{\alpha\beta}(U,V)-L_{\alpha\beta}(U',V)|
 \le n_\beta\|U_\alpha-U'_\alpha\|_1.
\]

The statement is immediate for n_beta=0. Sum over both labels and repeat for the other argument; both full marked laws have unit mass. This proves

\[
 \sum_{\alpha,\beta}|L_{\alpha\beta}(U,U)-L_{\alpha\beta}(U',U')|
 \le4\|U-U'\|_{TV}.
\]

Consequently

\[
 \boxed{|\mathcal C(U)-\mathcal C(U')|\le4\|U-U'\|_{TV},
 \qquad |\mathcal C^{\rm sym}(U)-\mathcal C^{\rm sym}(U')|
 \le12\|U-U'\|_{TV}.}
 \tag{25}
\]

For the second bound note that C^sym is the sum over ordered quadruples of the maximum of the three corresponding L entries. The difference of two maxima is bounded by the sum of the three absolute differences; each pairing is a permutation of the label-pair index set, so the preceding L1 array bound applies three times. These constants are not asserted optimal. Source probabilities and conditional laws may BOTH change in (25), and a label can disappear. There is no division by its old mass.

### Uniform true-free-box approximation in the original critical model

For an arbitrary finite source-preserving deletion D subset H, the complete-component formula (3) and vacuum-partition vertex log-supermodularity give

\[
 U_H(a,b,S)\le\frac{V_D}{V_H}U_D(a,b,S)\le U_D(a,b,S)
 \quad(S\subset D).
\]

For example expand each one-vertex partition ratio as E cosh(sum K sigma); its nonnegative even-spin expansion increases under vertex insertion by GKS. This proves the required log-supermodularity. Outside D the smaller law is zero. Thus its total variation, even after retaining BOTH source marks, is exactly the original exit probability:

\[
 \|U_H-U_D\|_{TV}=Q_{H,w}(K\not\subset D)=:e_H(D).
 \tag{26}
\]

The inherited full-component localization in `mixed-buffer-exterior-neutrality.md`, Sections 2 and 5.1--5.2, supplies for the prescribed critical nearest-neighbor free state and every nonnegative nonzero w supported in Lambda_N,

\[
 \sup_{H\supset D_R}e_H(D_R)
 \le\rho_{N,R}:=\min\{1,A N/(R-N)\},\qquad R\ge2N,
 \quad D_R=\{x:|x|_\infty<R\}.
 \tag{27}
\]

H ranges over actual finite induced outer graphs with all surviving beta_c bonds. The cited input controls the FULL sourced-plus-vacuum component, not just its smaller odd subcomponent. Its proof was re-inspected: the finite reflected screen bounds unnormalized full-component hitting by 2G(a,theta b); six faces on one common even torus and critical uniqueness give e_infinity<=12 (sum w)^2 g(2(R-N))/V. The positive-source Cauchy--Schwarz variance lower bound is V>=(sum w)^2 chi_N/(2000 K N^3), and MMS with the d>2 sliding bound gives g(s)<=27K chi_N/(sN^2). They yield A=324000K^2. Complete records inside D are one-sided dominated under domain enlargement, so finite free exits are bounded by the infinite exit. The limiting exit is a finite-edge event at fixed source and radius; it does not presuppose whole-current convergence. The finite reflected screen's full proof is in `native-component-finite-volume-localization.md`, Section 2. Its boundary partition weight is squared and its boundary ratio inequality is averaged, not pointwise in signed fields.

The external inputs for this inherited localization are ADC Proposition 5.1/Theorem 5.6 and Aizenman--Duminil-Copin--Sidoravicius, arXiv:1311.1937v3, critical uniqueness. No critical exponent, positive Binder constant or new boundary rate is assumed. The symbolic K,A are not practical numerical thresholds. The new content here is (25) and its application to source-conditioned optimizers, not a new proof of (27).

Combining (25)--(27), using each graph's correct own source variance and source-pair law, gives

\[
 \boxed{|\mathcal C_{w,H}-\mathcal C_{w,D_R}|\le4\rho_{N,R},
 \quad |\mathcal C^{\rm sym}_{w,H}-\mathcal C^{\rm sym}_{w,D_R}|
 \le12\rho_{N,R}.}
 \tag{28}
\]

In particular these differences tend uniformly to zero as R=LN and L tends to infinity, uniformly in N, the original nonnegative source and the finite outer graph. No worst-case source-conditioned escape probability is claimed. This is why (25) is used instead of dividing the averaged exit bound by lambda_ab.

For w_(N,x)=f(x/N), FIRST fix N and exhaust H. Finite spin moments give delta_(N,H)->delta_(N,infinity), while (16),(28) imply the genuine finite-window lower certificate

\[
 \boxed{\delta_{N,\infty}\ge
 \max\{0,\mathcal C^{\rm sym}_{w_N,D_{LN}}-12\rho_{N,LN}\}.}
 \tag{29}
\]

Using C instead costs 4rho. A fixed L for which the source-scale lower limit of the finite-window certificate exceeds its displayed error would prove a positive original fourth defect. Neither such an L nor such a positive lower limit is obtained here. No convergence of the current law or of the optimizing coupling is needed for (29), and L is not interchanged with an unproved source-scale limit.

The advantage over the last batch is specific: source resolution always retains the established source-star contribution and, on forests, all physical fourth-defect terms rather than sometimes zero. The new object is still a LOWER certificate and can strictly underestimate the defect. It is not another equivalent bounded-distance reformulation of independent augmented contact. The remaining geometric task involves the actual four-separated-source component distributions in three dimensions; neither finite exactness in special geometries nor more solved finite flow instances supplies that spatial estimate. Fixed pure-power normalization, full-sequence convergence, OS completion and conformal covariance remain separate original obligations.

## 7. Executed verification and maintenance

The checker hashes the unchanged separator-current oracle before import. It sums all integer current counts through exact zero/positive-even/odd classes, independently sums spins on every induced subset, and constructs each fixed-pair Q_ab from its raw two-current union. It does not use the fourth cumulant to set any transport value. Every rectangular transport has a checked feasible primal completion and a Hall dual of the same exact rational value. Switched masses and BOTH fixed-source residual marginals are independently checked from induced spin correlations, with zero-source channels and deleted repeated marks handled explicitly.

Seven physical fixtures include an unequal branched tree, independent spins, a zero-edge disconnected graph, a square, a disk with hidden internal vertex, K4 and a three-source K4. The checker covers every feasible pair channel, every source quadruple and every repeated-label type in these fixtures. For the planar cases all alternating support pairs are checked geometrically, separately from the source moment. Thirty-two distinct-law abstract tests compare the flow to exhaustive Hall subsets, including empty observations. Symbolic integer polynomial multiplication verifies the all-t K4 gap identity; finite coupling values are regressions, not its proof. A one-marginal perturbation checks sharpness of coefficient one in (22). Three genuine hidden-vertex deletions separately check the marked-law exit identity (26), changes of source probabilities, the channel-cost L1 array estimate and both stability bounds; no rare channel is divided out. These finite tests do not certify the inherited critical localization theorem.

These are finite exact tests of an analytic finite theorem. The forest, planar and critical-scope arguments are written proofs, not extrapolations of the finite test counts. Evidence is self-review and separately implemented finite checks, not an independent-agent or external-referee review, and not proof-assistant certification. Other units and inherited checkers are read-only and equal-status; only the new Ising 3.3.1 paths are writable. Ordinary Git was attempted and failed local DNS. Full-checkout consistency and central generated views remain unrun, not replaced by a partial inventory. The separate previously blocked manuscript is not retried or republished. Publication and byte hashes are recorded only after actual operations.
