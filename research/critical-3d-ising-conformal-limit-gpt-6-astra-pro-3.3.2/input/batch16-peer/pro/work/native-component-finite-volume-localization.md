# Uniform free-box localization of the native marked component

Research date: 2026-10-06. Read-only baseline for all three units: `52f0157c128abeb6454e63df2eb7f0e2f3dd578a`. Original obligations advanced: a uniform finite-volume reduction relevant to O2 and O3. None of O1–O5 is completed.

The native component can be replaced by its counterpart in a genuine free box, with a total-variation error uniform in the growing source scale. This is a result for the prescribed critical nearest-neighbor model, not only a conditional estimate under an assumed power law. The proof combines a finite exact comparison of complete marked parity-component records with the predecessor's reflected-current screen and the sliding-scale infrared bound. No plus one-arm estimate is used.

The predecessor already proved the reflected screen, including its finite torus construction, and the positive-cone source-variance bound. The pro unit already proved source-specific FK transport after deletion. Those mechanisms are explicitly reused and reconstructed, not claimed as new. The new combination gives an exact marked-law total-variation identity and its uniform critical free-box application. No literature-wide priority claim is made.

[Sources](../input/sources/native-component-localization.json) | [Proof self-review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-native-component-localization.md) | [Exact check](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_native_component_localization.py)

## 1. Finite experiment: retain the entire marked component

Let H be a finite graph with finite nonnegative couplings K_e, zero field, and free boundary. Put t_e=tanh K_e. For an induced vertex set U define

\[
 Z_{\rm ev}(U)=\sum_{\substack{\eta\subset E(U)\\\partial\eta=\varnothing}}t^\eta,
 \qquad t^\eta=\prod_{e\in\eta}t_e,\qquad Z_{\rm ev}(\varnothing)=1.
 \tag{1}
\]

This is the even-parity partition function. It is NOT the current partition function: the latter is Z_cur(U)=Z_ev(U) product_{e in E(U)} cosh K_e. The distinction matters in both the comparison below and the reflected-current argument.

Fix a nonzero deterministic source w>=0 supported in D subset V(H). Let

\[
 M_w=\sum_xw_x\sigma_x,\quad V_H=\mathbb E_H M_w^2,
 \quad V_D=\mathbb E_D M_w^2>0.
\]

The native law Q_H chooses ordered endpoints (a,b) with probability w_a w_b G_H(a,b)/V_H, then chooses eta with boundary {a} triangle {b} and its t-weight. Zero-weight endpoint choices are omitted. Its output is the record

\[
 \mathcal R=(a,b,C,\xi),\qquad C=C_\eta(a),\quad \xi=\eta\cap E(C).
 \tag{2}
\]

Thus the output retains the source labels, the whole marked vertex set, and every occupied internal parity edge, not just a path or a component size. Repeated labels a=b cancel in the parity boundary but remain marked. In particular a marked singleton is retained. Q_D uses the SAME coefficients w and original internal couplings, but its correct own source normalizer V_D. All records are embedded in the common graph H.

For a legal record r=(a,b,C,xi), xi is connected on C, has boundary {a} triangle {b}, and contains both marks. The exact component factorization is

\[
 Q_H(r)=\frac{w_aw_b t^\xi Z_{\rm ev}(H\setminus C)}{Z_{\rm ev}(H)V_H}.
 \tag{3}
\]

Indeed every edge crossing C is absent, and the unrestricted outside parity graph is even. This proof covers repeated endpoints and arbitrary unmarked even components outside C.

### Even partitions are log-supermodular on vertex sets

For v outside U, expansion in the incident edges gives

\[
 \frac{Z_{\rm ev}(U\cup\{v\})}{Z_{\rm ev}(U)}
 =\sum_{\substack{F\subset E(v,U)\\|F|\ {\rm even}}}
       t^F\,\langle\sigma_{\partial_U F}\rangle_{U,0}.
 \tag{4}
\]

Each coefficient is nonnegative. Enlarging U increases every old even correlation by zero-field GKS, and adds nonnegative terms. Hence the insertion ratio in (4) is increasing. Multiplying insertion ratios proves log-supermodularity. In particular, for C subset D subset H,

\[
 \frac{Z_{\rm ev}(H\setminus C)}{Z_{\rm ev}(H)}
 \le\frac{Z_{\rm ev}(D\setminus C)}{Z_{\rm ev}(D)}.
 \tag{5}
\]

No cumulant coupling-monotonicity theorem is involved. Edge weights zero cause no division by zero, since every even partition contains the empty configuration with weight one.

### Exact total-variation identity

Combining (3)–(5) with V_D<=V_H gives, for every record wholly in D,

\[
 \boxed{Q_H(r)\le\frac{V_D}{V_H}Q_D(r)\le Q_D(r).}
 \tag{6}
\]

Set e_H(D)=Q_H(C not subset D). With total variation defined as sup_A |P(A)-Q(A)|, equation (6) immediately implies

\[
 \boxed{\|Q_H-Q_D\|_{\rm TV}=e_H(D),
 \qquad 0\le1-V_D/V_H\le e_H(D).}
 \tag{7}
\]

All the positive part of Q_H-Q_D is on records exiting D; on every inside record the difference has the opposite sign. The common mass is therefore exactly Q_H(C subset D). This proves the TV identity, not just a bound from an unspecified coupling. It also constructs a maximal coupling that agrees on the COMPLETE record whenever it uses that common mass. Summing the stronger first inequality of (6) proves the variance statement in (7).

For k independent records the same one-sided comparison on all-inside tuples gives

\[
 \boxed{\|Q_H^{\otimes k}-Q_D^{\otimes k}\|_{\rm TV}
 =1-(1-e_H(D))^k\le k e_H(D).}
 \tag{8}
\]

In particular, for theta_H=Q_H tensor Q_H(C_1 intersects C_2),

\[
 \boxed{|\theta_H-\theta_D|\le2e_H(D)-e_H(D)^2.}
 \tag{9}
\]

This comparison does not replace the native component by a sourced-plus-sourceless component. Augmentation will only be used as an upper bound on a boundary-hitting event.

## 2. The reused reflected-current bound, with its proof dependencies exposed

The predecessor's `work/reflected-current-screen.md` proves the bound needed here, using `work/current-hit-prediction.md`. The relevant finite proof is reconstructed in this section; its historical review labels are not additional certification.

Consider a finite reflection-symmetric graph H=A disjoint-union B disjoint-union theta A, where theta fixes B pointwise and there are no edges from A to theta A. Let x,y be labelled vertices in A. Write g=G_H(x,y), g_0=G_A(x,y). Let H_xy(B) be the UNNORMALIZED mass that the component of x in a sourced current with boundary {x} triangle {y}, together with an independent sourceless current, hits B. Thus its corresponding probability is H_xy(B)/g when g>0. Repeated labels are still marked.

Let Z_U(h)=2^{-|U|} sum_sigma exp(sum K_e sigma_e+sum h_i sigma_i), so that Z_U(0)=Z_cur(U). For boundary spins zeta on B, set q_zeta=2^{-|B|} exp(H_B(zeta)), Z(zeta)=Z_A(h^zeta), and Z_0=Z_A(0). Reflection and the Gibbs Markov property imply

\[
 Z_H=\sum_\zeta q_\zeta Z(\zeta)^2,
 \qquad \mu_B(\zeta)=q_\zeta Z(\zeta)^2/Z_H.
 \tag{10}
\]

For C subset A write L_C(zeta)=Z_{A\setminus C}(h^zeta), r_C=L_C/Z, and r_{C,0}=Z_{A\setminus C}(0)/Z_0. The boundary polynomials p_U(zeta)=Z_U(h^zeta)/Z_U(0), for U subset A, satisfy: both p_U and p_A-p_U have nonnegative Walsh coefficients. To check this, expand the edges from U to B. Each coefficient is a product of nonnegative tanh factors, an even zero-field correlation on U, and the boundary-edge cosh prefactor. Enlarging U increases old even correlations by GKS, adds cosh factors at least one, and adds nonnegative terms. Products of boundary monomials merely cancel repeated signs, so they preserve coefficient nonnegativity. GKS on the zero-field boundary graph then gives

\[
 \sum_\zeta q_\zeta p_U(\zeta)(p_A(\zeta)-p_U(\zeta))\ge0,
 \qquad \mathbb E_{\mu_B}r_C^2\le r_{C,0}\mathbb E_{\mu_B}r_C.
 \tag{11}
\]

This is an AVERAGED inequality under the squared partition weight (10). A pointwise partition-ratio comparison in arbitrary signed boundary fields is not asserted.

Let W_xy(C)>=0 be the connected two-current coefficient on the induced graph C, one current sourced at x,y and the other empty. Standard finite switching gives the signed-field covariance expansion

\[
 Z_A(h)^2\operatorname{Cov}_{A,h}(\sigma_x,\sigma_y)
 =\sum_{C\subset A:\,x,y\in C}W_{xy}(C)Z_{A\setminus C}(h)^2.
 \tag{12}
\]

A direct justification at signed h is to add ghost edges with weights h_i. The finite switching identity preserves the complete total current and therefore its sign. All series converge absolutely when bounded by absolute ghost weights. On the event that the marked component avoids the ghost its internal weights are nonnegative; the remaining signed sum is the positive square Z_{A\setminus C}(h)^2. Grouping proves (12), including x=y. This use of switching is independent of the disputed CJN assertions.

Put Q=E[m_x(B)m_y(B)], and K=g-H_xy(B). Decomposition by the marked component, (10), and (12) give

\[
 g-Q=\sum_CW_{xy}(C)\mathbb E r_C^2,
 \quad K=\sum_CW_{xy}(C)(\mathbb E r_C)^2,
 \quad g_0=\sum_CW_{xy}(C)r_{C,0}^2.
 \tag{13}
\]

In the middle equality E r_C=Z_{H\setminus C}/Z_H; deleting C changes only one of the two reflected halves. Equation (11) and Cauchy–Schwarz show g-Q<=sqrt(g_0 K). Since 0<=g_0<=g and g-Q>=0,

\[
 H_{xy}(B)\le g-(g-Q)^2/g_0\le2Q-Q^2/g\le2Q.
\]

If g_0=0, the nonnegative last sum in (13) makes all its coefficients zero; then K=g-Q=0, and H_xy(B)=Q=g. No singular quotient is used. Conditional independence of the reflected halves identifies Q=G_H(x,theta y). Thus in every case

\[
 \boxed{H_{xy}(B)\le2G_H(x,\theta y).}
 \tag{14}
\]

This is the inherited screen. Its source contraction requires nonnegative weights; it is not a bound on all signed linear targets.

## 3. Common tori and the exact critical parity law

Return to unit-coupling nearest-neighbor Ising on Z^3 at beta_c, with the specified infinite-volume free state mu. Define the CLOSED cube Lambda_N={x:|x|_infinity<=N} and the OPEN cube D_R={x:|x|_infinity<R}. Let w>=0 be any nonzero source supported in Lambda_N, with integers R>=2N>=2. Write W=sum_x w_x and V=E_mu M_w^2.

First work on an even torus (Z/(2T Z))^3 with T>4R. For each face x_i=+R or -R, use reflection theta_(i,s)(x)_i=2s-x_i modulo 2T. It fixes TWO vertex planes, x_i=s and x_i=s+T. Their complement consists of reflected slabs with no direct interaction between them. All source marks lie in one slab.

The odd component of a sourced current is a subset of the marked component after adding an independent sourceless current. If the native component exits D_R it reaches at least one of the six face planes. The source-weighted union bound and (14), all in this SAME torus, consequently yield

\[
 V_T Q_T(C\not\subset D_R)
 \le 2\sum_{i=1}^3\sum_{s=\pm R}\sum_{a,b}w_aw_bG_T(a,\theta_{i,s}b).
 \tag{15}
\]

The companion fixed planes are essential to this finite reflection argument. Separately centered free boxes are not substituted for the torus.

### Why the passage uses only local events

Critical uniqueness for this nearest-neighbor model follows from ADS, arXiv:1311.1937v3, Corollary 1.4/1.5 and Proposition B.1. Every local subsequential torus limit satisfies the ordinary lattice Gibbs specification, hence is mu. The free-box local spin limit is also mu.

For completeness, local spin convergence identifies the source parity law without an infinite-current theorem. Let F be a fixed finite edge set and xi subset F, and fix marks a,b. High-temperature expansion gives the exact finite-graph formula

\[
 Q_H(a,b,\eta|_F=\xi)
 =\frac{w_aw_b}{V_H}\,t^\xi\!
       \prod_{e\in F}\cosh K_e\,
 \mathbb E_H\!\left[\sigma_{\{a\}\triangle\{b\}\triangle\partial\xi}
                         e^{-\sum_{e\in F}K_e\sigma_e}\right].
 \tag{16}
\]

Deleting F in the remaining parity partition and converting back to spin weights proves (16). Its right side depends on only finitely many spins. Summing the finite source labels, the resulting compatible cylinder probabilities define a unique infinite source parity law Q. Both tori and free outer boxes converge locally to it. This argument keeps the repeated marks even when their parity product is one.

For fixed N,R, the event C not subset D_R is a finite cylinder event: an exiting path has a first hit of a face, witnessed using only edges in Lambda_R. Thus (15) passes DIRECTLY to Q as T tends to infinity; no whole-component convergence is presumed. MMS gives G(a,theta_(i,s)b)<=g(2(R-N)), where g(r)=G(r e_1). Therefore

\[
 \boxed{e_{N,R}(w):=Q(C\not\subset D_R)
       \le \min\{1,12W^2g(2(R-N))/V\}.}
 \tag{17}
\]

All outer-volume limits were taken at fixed N,R,w. Uniformity in these parameters will follow from a lattice inequality below, not from exchanging limits.

## 4. A uniform critical escape estimate without a critical exponent

Let chi_r=sum_{x in Lambda_r}G(x). By Aizenman–Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6, there is a fixed K>=1, absorbing its C(3)/beta_c, such that

\[
 \chi_s\le K(s/r)^2\chi_r,\qquad s\ge r\ge1.
 \tag{18}
\]

This theorem applies in d>2. The four-dimensional Gaussian scaling-limit theorem in the same paper is NOT used.

The predecessor's positive-cone variance argument can be made explicit as follows. Put T_N=sum_{z in Lambda_(2N)}sigma_z. Positivity and x+Lambda_N subset Lambda_(2N) for x in Lambda_N imply

\[
 \operatorname{Cov}(M_w,T_N)\ge W\chi_N,
 \quad \operatorname{Var}T_N\le(4N+1)^3\chi_{4N}
                         \le2000K N^3\chi_N.
\]

Cauchy–Schwarz gives, uniformly over ALL nonnegative weights, without a diffuse-source or bounded-weight hypothesis,

\[
 \boxed{V\ge\frac{W^2\chi_N}{2000K N^3}.}
 \tag{19}
\]

MMS also implies chi_s>=|Lambda_floor(s/3)| g(s), and |Lambda_floor(s/3)|>=s^3/27 for every integer s>=1. For s>=N, (18) therefore gives

\[
 g(s)\le27\chi_s/s^3\le27K\chi_N/(sN^2).
 \tag{20}
\]

Use s=2(R-N)>=N in (17)–(20). With the intentionally non-optimized constant A=324000K^2,

\[
 \boxed{e_{N,R}(w)\le\rho_{N,R}:=
           \min\{1,A N/(R-N)\}.}
 \tag{21}
\]

For every fixed finite source, letting R tend to infinity shows that its native component is finite Q-almost surely. Thus its complete marked record takes values in a countable space of finite records. This finiteness is proved using (21); it was not assumed to pass (15).

Now pass (6) through free outer boxes. Each particular record contained in D_R is determined by finitely many edges, including absence of every crossing edge. Formula (16) gives its probability limit. There are only finitely many such records for a fixed D_R. The limit of (6), and the fact that Q is a probability law on finite records, imply

\[
 \boxed{\|Q-Q_{D_R}\|_{\rm TV}=e_{N,R}(w)\le\rho_{N,R}.}
 \tag{22}
\]

Here Q_(D_R) is the genuine FREE Ising parity experiment on D_R at beta_c, with its own source variance, NOT the restriction of an infinite sampled parity configuration. The retained marks and all internal occupied edges are part of the comparison.

In particular for every fixed integer L>=2, R=LN gives rho_(N,LN)=min{1,A/(L-1)} independently of N and w. Hence

\[
 \boxed{\lim_{L\to\infty}\ \sup_{N\ge1}\ 
 \sup_{\substack{w\ge0,\ w\not\equiv0\\\operatorname{supp}w\subset\Lambda_N}}
       \|Q_w-Q_{D_{LN},w}\|_{\rm TV}=0.}
 \tag{23}
\]

This is a uniform growing-source statement for the actual critical lattice. No regular variation, pure-power covariance, anomalous exponent, bubble divergence, plus-boundary magnetization rate, or fourth-cumulant monotonicity enters it. The constant is not an effective numerical certificate of a useful finite box size: the proof leaves K symbolic.

## 5. Consequences for native meeting and finite free spin fields

### A native meeting computation can now be localized

Equations (8)–(9) pass with the same inside domination to the critical law. Put rho=min{1,A/(L-1)}. At R=LN,

\[
 \boxed{|\theta_{N,\infty}-\theta_{N,L}|
       \le2e_{N,L}-e_{N,L}^2\le2\rho-\rho^2.}
 \tag{24}
\]

Both experiments keep the original source shape w; each uses its correct own variance and pair correlations in the endpoint law. Neither a fixed endpoint channel nor the wrong infinite-volume normalizer in the finite box is used.

The second unit's finite marked-pairing theorem gives (2/3)delta<=theta<=delta. Its critical version also follows here by (22) at fixed source and ordinary finite-spin moment convergence. Thus a bound

\[
 \liminf_{N\to\infty}\theta_{N,L}>2\rho-\rho^2
 \tag{25}
\]

for one fixed finite L would give a strictly positive liminf of the ORIGINAL delta_N. Conversely, a positive liminf of delta_N implies (25) for all sufficiently large fixed L, with a positive margin. The needed lower bound in (25) has not been proved. The improvement is that whole outer-volume localization is now controlled rather than an extra hypothesis.

The inequality is additive. When delta_N tends to zero, it does not give a relative approximation unless L grows fast enough compared with that deficit. This limitation is relevant to the preceding inverse-defect seed analysis.

### Deterministic free-box variance capture is unconditional

Summing the stronger inside domination gives

\[
 \boxed{0\le \varepsilon_{N,L}:=1-V_{D_{LN}}/V
            \le e_{N,L}\le\rho.}
 \tag{26}
\]

This conclusion concerns the ordinary FREE SPIN model. It does NOT prove that the quadratic mass of the ACTUAL colored-FK fragments restricted to the box is at least V_(D_LN). That different comparison remains unresolved.

The existing `source-martingale-deletion-coupling.md`, Sections 2–3, gives a single coupling of the original field and the fresh free-box field such that, for every signed or complex h with |h_x|<=w_x,

\[
 \boxed{\mathbb E\left|\frac{M_h(\sigma)-M_h(\tau)}{\sqrt V}\right|^2
       \le\varepsilon_{N,L}\le\rho.}
 \tag{27}
\]

Recall the mechanism: couple ordinary FK graphs monotonically under deletion; give lower clusters independent signs; an upper cluster inherits a child sign with probability proportional to the child's w-mass. The upper source conditional mean equals the lower source, giving mean-square cost V-V_D. Its coordinate error covariance is entrywise nonnegative, so the same coupling controls every dominated h. At fixed finite source, the finite-outer-box coupling passes by compactness and finite-coordinate moments to mu. It is not a vector martingale for all spin coordinates and does not assert total variation for the entire spin configuration.

For j dominated probes, the squared Euclidean W2 distance is at most j rho. Thus free boxes of radius LN approximate any such normalized finite probe vector with error O(L^(-1/2)), uniformly in N.

### Fixed mixed moments and the fourth defect

The same finite nested FK proof also gives moment transfer without a rate hypothesis on plus magnetization. Conditional on the coupled FK partitions, write S=sum_C a_C^2 for upper cluster masses and Q=sum_D a_D^2 for lower masses. Then R=S-Q>=0, E S=V, and E R=epsilon V. Here all nonzero source coefficients survive the box deletion. Jensen and Ising Wick domination give E(S/V)^m<=(2m-1)!!.

For any even tuple of 2k vertex occurrences, its sign expectation is one precisely when each corresponding cluster receives an even number of occurrences. Merging lower clusters preserves this condition. If the upper condition holds but the lower condition fails, at least one upper-admissible Wick pairing exists and no lower-admissible pairing exists. This coefficientwise comparison gives, for k>=2,

\[
 0\le \mathbb E M_w^{2k}-\mathbb E_D M_w^{2k}
 \le (2k-1)!!\,\mathbb E(S^k-Q^k)
 \le k(2k-1)!!\,\mathbb E[R S^{k-1}].
 \tag{28}
\]

For any integer m>=k, R<=S and Holder imply

\[
 \frac{\mathbb E[R S^{k-1}]}{V^k}
 \le[(2m-1)!!]^{(k-1)/(m-1)}
          \varepsilon^{(m-k)/(m-1)}.
 \tag{29}
\]

For epsilon=0 the left side is zero. Taking the infimum in (29) defines Xi_k(epsilon); choosing m of order 1+log(1/epsilon) shows Xi_k(epsilon)=O_k(epsilon[1+log(1/epsilon)]^(k-1)). Ordinary GKS domain monotonicity makes each spin moment difference nonnegative, so the same bound from (28) controls the ABSOLUTE mixed-moment difference for any 2k probes individually dominated by w. Odd total degrees vanish by spin flip. Thus all fixed mixed moments converge in the ordered large-window comparison, with uniform-in-N error O_k(L^(-1)(1+log L)^(k-1)) after division by V^k.

For k=2, Xi_2 is the existing fragment modulus Psi. The fourth moment difference is at most 6 Psi(epsilon)V^2. Retaining the true finite variance in delta_D, the elementary bound E_D M^4<=3V_D^2 gives

\[
 \boxed{|\delta_\infty-\delta_D|
       \le3\Psi(\varepsilon)+3\varepsilon
       =O\big(L^{-1}(1+\log L)\big).}
 \tag{30}
\]

No sign of a cumulant's coupling derivative is claimed. In particular (30) is continuity under the proved variance capture, not monotone domination of delta under deletion.

## 6. Route reassessment and remaining gap

The preceding two batches concerned a sufficient plus-boundary condition and a failed inverse-defect amplification. This batch returns to the actual model. The reflected screen had already furnished the averaged information needed for localization; treating a plus one-arm upper bound as necessary for EVERY free-buffer or native-component reduction would overlook that distinction.

What is now proved is a source-preserving uniform free-box approximation, including the whole native marked component law and its pair-intersection probability. Ordinary free-spin variance capture follows. The original colored-fragment capture comparison, the plus-boundary ratio bound, and a critical positive defect remain different questions.

A concrete next original obstruction is a positive native meeting estimate inside a fixed large free box at beta_c with its original diffuse source, strong enough to beat (24), or an equivalent fixed-probe fourth-defect lower bound using (30). The prior sparse-capacity criteria can be used there only after proving their native occupation hypotheses. Another seed-budget theorem or a longer list of small-graph nonviolations would not supply that missing critical lower estimate.

There is still no fixed pure-power normalization, unique full scaling law, proved non-Gaussian limit, or full special conformal covariance. The new theorem controls one approximation step and does not mark any O1–O5 obligation complete.

## 7. Verification boundary

The executable check independently enumerates original spins and complete parity graphs at rational edge tangents. It tests the full recordwise comparison, exact TV, source normalization, component factorization, even-partition lattice inequalities, pair-meeting transport, and the moment estimates. It also computes untruncated augmented-current component laws from exact induced spin partitions and checks the inherited reflection screen on three genuine reflected graphs. The lattice geometry and constant arithmetic are checked separately.

These finite tests do not prove critical uniqueness, the sliding infrared bound, or the continuum/localization quantifiers. The analytic proof above provides the stated deduction from those named inputs. Review is proof self-review plus exact regression, not independent-agent review or proof-assistant certification.

The available working copy contains only the files needed for this batch, because an ordinary Git remote attempt still fails in local DNS. The repository-wide consistency checker requires a complete checkout and was not weakened or replaced by a pinned-inventory fallback. Its full run and regeneration of the central registry views are not claimed here. Mathematical checks are local and no GitHub Actions computation is used.
