# Native mass, weighted thermal response and the single-even-component remainder

2026-10-08 UTC. Unit Ising 3.3.2. Author-side manuscript by branch_energy_audit, following the coordinating investigator's request to examine the original first-color marginal after AF. The coordinating investigator requested a thermal term with an identifiable nonnegative remainder, checked the endpoint/degree and domain-monotonicity conventions, and requested the general target-scale formulation and fixed-R qualification below. These are author-side inputs. This new text has not received independent review. Earlier AF, PM, PQ and all other frozen texts remain unchanged. This paragraph records the original author-freeze stage. NT and the separate [fixed-cycle companion](fixed-cycle-native-remainder-comparison.md) have a complete [non-author review](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-native-thermal-and-cycle-remainder.md); the canonical below implements its two required mathematical-scope wording corrections while preserving all numbered displays.

The main finite statement is an exact decomposition of the original native odd component's weighted EDGE mass. Its first term is a spin thermal-response sum. Its nonnegative remainder can be expressed entirely under the ORIGINAL single sourceless parity law, weighting each complete even component by its edge mass and its fresh source-variance deletion loss. On bounded-degree graphs this yields a two-sided comparison for native VERTEX mass, up to the explicit physical-endpoint correction. It retains a term discarded by the earlier native Laplace lower bound; it does not prove that either term is large in the critical cubic model.

A finite-tree calibration shows why no general constant reverse comparison from augmented mass to native mass is available. The example is an actual averaged source law, not a rare conditional fiber. Its coupling and source geometry differ from the prescribed critical cubic model. A separate elementary tree operator bound makes that distinction quantitative at the actual cubic critical coupling.

## 1. The original single-color marginal

Let H=(V,E) be a finite simple graph with free boundary, zero field and finite couplings J_e>=0. Put t_e=tanh J_e. For an induced graph A retain the same surviving parameters and define the HIGH-TEMPERATURE parity partition
\[
 {\cal P}_A=\sum_{\eta\subset E(A):\,\partial\eta=\varnothing}
                    \prod_{e\in\eta}t_e,\qquad {\cal P}_\varnothing=1.
 \tag{NT1}
\]
This is not the full integer-current partition: the latter also contains product cosh J_e. Those factors cancel in source correlations, but not in arbitrary partition derivatives.

Fix a nonzero nonnegative source f. In every induced remainder its coefficients are restricted unchanged. Write \(X_f=\sum_xf_x\sigma_x\) and \(V_f(A)=E_A[X_{f|A}^2]\), with \(V_f=V_f(H)>0\). The original Q_f chooses ordered physical marks (a,b) with probability f_a f_b G_H(a,b)/V_f, then independent currents of boundaries (a triangle b,empty). Marginalizing its additional vacuum is legitimate. The odd graph eta of its FIRST current then has the usual single sourced parity law. Its complete odd-edge component C rooted at a contains b; when a=b, the cancelled parity source still retains the physical root and its component, including the singleton.

The raw probability of a compatible (a,b,eta) is
\[
 Q_f^{\rm odd}(a,b,\eta)
   =\frac{f_a f_b}{{\cal P}_H V_f}
        {\bf1}_{\{\partial\eta=a\triangle b\}}\prod_{e\in\eta}t_e .
 \tag{NT2}
\]
Zero-weight endpoint choices are omitted without dividing by a zero two-point function. Deleting the auxiliary vacuum does NOT replace C by the full positive union component. The latter is denoted K only when used as a separate upper comparator.

For nonnegative vertex observer g and nonnegative edge coefficients a_e, distinguish
\[
 N_g(C)=\sum_{z\in C}g_z,\qquad
 W_a(C)=\sum_{e\in E(C)}a_e,\qquad
 \ell_f(D)=1-\frac{V_f(H\setminus D)}{V_f}.
 \tag{NT3}
\]
The source f, observer g and perturbation a are separate until explicitly specialized. GKS gives 0<=ell_f(D)<=1. It is the variance loss in a fresh induced free model, not the variance of masked original spins or a posterior covariance.

## 2. Retained identities and what is added here

Unit2's native-capacity Proposition 1, equivalently native-parity-saturation (4), already proves the original one-parity vacancy identity. If eta_0 has the original sourceless parity law and S_A is its complete union of components meeting a deterministic A, then
\[
 Q_f^{\rm odd}(C\cap A=\varnothing)
 =E_H^{\rm ev}\frac{V_f(H\setminus S_A)}{V_f},\qquad
 E_{Q_f^{\rm odd}}N_g
 =E_H^{\rm ev}\sum_{D\ {\rm component\ of}\ \eta_0}g(D)\ell_f(D),
 \quad g(D)=\sum_{z\in D}g_z .
 \tag{NT4}
\]
Isolated vertices are components in this formula. The second identity is the singleton identity summed with g. These statements and the deterministic-singleton/thermal lower bounds are OLD inputs, not new assertions of this manuscript.

The native-component-laplace note already proves its exact component attenuation identity and the inequality obtained by discarding a nonnegative domain comparison. The next section retains the first derivative's whole remainder and then changes its averaging law exactly. The second representation of that remainder is the useful additional finite interface here. It neither supplies a missing sign from another unit nor turns a spin loss into native mass without a remainder.

## 3. Exact weighted thermal decomposition

At fixed finite H, attenuate the HIGH-TEMPERATURE parameters by
\[
 t_e(s)=s^{a_e}t_e,\quad J_e(s)=\operatorname{arctanh}(s^{a_e}t_e),
 \qquad 0<s\le1.
 \tag{NT5}
\]
The source is unchanged. Write V_f(s) for its variance and P_A(s) for NT1 with these surviving edge parameters. Define
\[
 \rho_a(A)=E_A^{\rm ev}\sum_{e\in\eta_0}a_e,\qquad
 T_{f,a}(H)=\frac1{V_f}\sum_{e=uv}
 \frac{a_e t_e}{1-t_e^2}
       \operatorname{Cov}_H(X_f^2,\sigma_u\sigma_v).
 \tag{NT6}
\]
These are finite quantities. The left derivative of log V_f(s) at one is exactly T_{f,a}, since \(J'_e(1)=a_e t_e/(1-t_e^2)\). Nonnegative f and GKS give T>=0 by expanding X_f squared into its nonnegative ordered spin-pair coefficients. Terms with t_e=0 contribute zero. This is the specified weighted perturbation. A spatially uniform FIRST-ORDER coupling direction requires a_e t_e/(1-t_e^2) to have the same value for every edge. For equal positive original J_e, this is equivalent to a_e being constant.

Specify the full native component C, including its occupied edges. All crossing parity edges are absent; its exterior is an unrestricted even graph on H\C. Its perturbed internal weight gains s^{W_a(C)} and its exterior weight gains P_{H\C}(s)/P_{H\C}(1). Therefore the same source factors and original normalization in NT2 give
\[
 \frac{V_f(s)}{V_f(1)}
 =\frac{E_{Q_f^{\rm odd}}\left[
       s^{W_a(C)}\frac{{\cal P}_{H\setminus C}(s)}
                          {{\cal P}_{H\setminus C}(1)}\right]}
       {{\cal P}_H(s)/{\cal P}_H(1)} .
 \tag{NT7}
\]
This is the weighted-edge version of the credited exact Laplace identity, with its proof supplied to fix the normalization. It includes repeated roots, the empty exterior and isolated marked vertices. Since the finite sums consist of differentiable powers of s and their denominators are positive, left differentiation at one is legitimate. It gives the EXACT identity
\[
 \boxed{\quad
 E_{Q_f^{\rm odd}}W_a(C)=T_{f,a}(H)+R_{f,a}(H),\qquad
 R_{f,a}(H)=\rho_a(H)-
                  E_{Q_f^{\rm odd}}\rho_a(H\setminus C).
 \quad} \tag{NT8}
\]

To see the sign without any stochastic parity-association claim, let e=uv survive in A and let r be the u-v spin correlation with e deleted. Splitting the even partition on the status of e gives p_A(e)=t_e r/(1+t_e r), while G_A(u,v)=(t_e+r)/(1+t_e r). Thus
\[
 p_A(e)=P_A^{\rm ev}(e\in\eta_0)
 =\frac{t_e[G_A(u,v)-t_e]}{1-t_e^2}.
 \tag{NT9}
\]
At fixed t_e this increases with the spin correlation. GKS domain monotonicity gives p_A(e)<=p_H(e), with an absent edge assigned probability zero. Consequently rho_a(A)<=rho_a(H) and R>=0. More explicitly, for every deterministic removed D,
\[
 \rho_a(H)-\rho_a(H\setminus D)
 =\sum_{e:e\cap D\ne\varnothing}a_e p_H(e)
  +\sum_{e=uv:e\cap D=\varnothing}
       \frac{a_e t_e}{1-t_e^2}
                [G_H(u,v)-G_{H\setminus D}(u,v)]\ge0 .
 \tag{NT10}
\]
Only coordinate occupation and two-point monotonicity are used. No FKG lattice condition or stochastic order for an entire sourced/even parity graph is asserted.

## 4. Removing the native-component average from the remainder

There is a second expression for NT8 in which the random object is just ONE original sourceless parity graph:
\[
 \boxed{\quad
 R_{f,a}(H)=E_H^{\rm ev}
       \sum_{D\ {\rm component\ of}\ \eta_0}
                         W_a(D)\ell_f(D).
 \quad} \tag{NT11}
\]
Here W_a(D) counts the actual occupied edges of that even component. Isolated vertices have W_a(D)=0. The law is the original even law on H, not the even law on a graph chosen from a previous native sample, and the denominator inside every ell_f is the SAME original V_f.

Proof by a complete-component exchange: fix an edge e. Under the native law, conditional on the entire marked component C the remaining parity graph is a fresh even graph on H\C. Hence its expected occupancy of e outside C is E_Q p_{H\C}(e). Instead expose the complete unmarked component D containing e, on the event e is occupied and does not belong to C. This D is even. For fixed D and its internal occupied-edge record, write its product edge weight as w(D). Every crossing parity edge is zero. Under the original even law its total weight is w(D) P_{H\D}/P_H. Under the native law with its marked component disjoint from D, the remaining ordered-source and parity sum is P_{H\D} V_f(H\D); its normalized weight is w(D) P_{H\D} V_f(H\D)/(P_H V_f). Both physical source marks must be outside D, also when they coincide. If the remaining source vanishes the latter contribution is zero.

Summing over those complete records gives
\[
 E_{Q_f^{\rm odd}}p_{H\setminus C}(e)
 =E_H^{\rm ev}\left[
 {\bf1}_{\{e\in\eta_0\}}
       \frac{V_f(H\setminus C_e(\eta_0))}{V_f}\right].
 \tag{NT12}
\]
On an absent edge the right summand is zero, so there is no need to define C_e there. Subtract from p_H(e), multiply by a_e and sum. Grouping the occupied edges by their even components proves NT11.

This is a genuine change of averaging representation with exact original weights. It does not switch an arbitrary added event, discard a partition ratio, or identify individual colors after a total-support conditioning. An equivalent intermediate form is E_{Q_f} E^{ev}[W_a outside C] on the induced complement, but NT11 is a statement in the one unchanged original even graph. It provides an explicit nonnegative loop-component deletion-loss budget. Establishing its critical size is a separate problem.

## 5. From weighted edges to weighted vertices

Now choose
\[
 a_{uv}=\frac{g_u+g_v}{2},\qquad
 b_{f,g}=E_{Q_f^{\rm odd}}\frac{g_a+g_b}{2}
        =\frac{\sum_x f_xg_x F_f(x)}{V_f}
        \le\|g\|_\infty .
 \tag{NT13}
\]
The endpoint equality uses the original ordered same-source marginal f_xF_f(x)/V_f and includes the diagonal. Assume a deterministic degree bound d>=1. For each nontrivial native component, non-source vertices have positive even degree, hence at least two; two distinct physical source vertices have odd degree at least one. When the marks coincide, all degrees are even, and a singleton root is retained. These cases give the samplewise comparison
\[
 N_g(C)-\frac{g_a+g_b}{2}
       \le W_a(C)=\frac12\sum_{z\in C}g_z\deg_C(z)
       \le\frac d2 N_g(C).
 \tag{NT14}
\]
For the singleton repeated root the first inequality is equality 0<=0 and the right inequality is immediate. Nontrivial repeated-root cycles also satisfy it.

For completeness the exact difference is the nonnegative quantity
J_g(C)=sum_{z in C}g_z[deg_C(z)-2+1{z=a}+1{z=b}]/2.
It obeys W_a=N_g-(g_a+g_b)/2+J_g. No claim that J_g is negligible is used. Combining NT8 and NT14 yields
\[
 \boxed{\quad
 \frac2d[T_{f,a}+R_{f,a}]
       \le E_{Q_f^{\rm odd}}N_g
       \le T_{f,a}+R_{f,a}+b_{f,g}.
 \quad} \tag{NT15}
\]
Thus the existing thermal-response lower bound retains its valid direction, while T alone need not represent the whole edge mass. The additional term is exactly NT11. For a tree R=0 because its only even parity graph is empty, independently of its source.

## 6. Fixed-scale critical passage and target scales

Use the prescribed original critical free Ising state on Z^3. Fix a real R first and nonnegative summable lattice sources f_R and observers g_R, for example f_R(x)=f(x/R), g_R(x)=g(x/R) with fixed nonnegative Schwartz profiles and f not identically zero. Assume f_R is not identically zero whenever the source law is used. Uniform nearest-neighbor coupling is beta_c. Set a_e=(g_R(u)+g_R(v))/2. Then sum_e a_e=3 sum_x g_R(x)<infinity on the full lattice; in finite subgraphs it is no larger. All source coefficients, observers and edge weights in outer boxes are restrictions of these unchanged arrays.

At fixed R, source moments and the original two-point and four-point functions converge under the genuine free exhaustion. The denominator V_{f_R,H} converges to a positive V_{f_R}. For the thermal expression use the covariance sum in NT6 as the definition of T_R. Each summand is bounded by a fixed multiple of ||f_R||_1 squared times a_e, and sum a_e is finite. Dominated convergence passes the finite thermal sums. This is not an exchange of an infinite-volume temperature derivative with a scale limit, and it is not a derivative in a spatially uniform beta direction.

For the native-side expression in NT8, 0<=W_a(C)<=sum_e a_e and 0<=rho_a(H)-rho_a(H\C)<=sum_e a_e at this fixed R. The retained actual first-parity complete-component construction from AF/PQ gives total-variation convergence of the ordered marked native record: first truncate the summable endpoint array, use finite-local current convergence and the component screen for fixed pairs, then remove that cutoff. Physical repeated marks remain present. For each fixed finite record C, the free covariance in H\C converges to that in the corresponding punctured original lattice. NT9 and dominated edge summation therefore give convergence of its rho difference. Countable-record convergence plus the fixed-R deterministic bound passes expectations. NT8 and NT15 survive in the actual original law.

One may pass NT11 directly as well. A sourceless first parity component is contained in the full component of an independent double-vacuum pair; the retained screen makes each fixed-root component finite almost surely. For each fixed occupied query edge, its entire even component thus has the same local-record exhaustion. Its ell_f(D) converges for every fixed finite D, is between zero and one, and the whole edge sum is dominated by sum a_e. Finite-edge truncation followed by component localization and then the summable edge tail proves the infinite version of NT11. No unobserved infinite exterior needs to be resampled.

Only after these original infinite quantities are fixed is R allowed to grow. Let s_R be ANY deterministic positive target tending to infinity and suppose ||g_R||_infinity/s_R tends to zero. Uniform degree six and NT15 give
\[
 \liminf_R\frac{E_{Q_{f_R}^{\rm odd}}N_{g_R}}{s_R}>0
 \quad\Longleftrightarrow\quad
 \liminf_R\frac{T_R+R_R}{s_R}>0 .
 \tag{NT16}
\]
The same equivalence holds along any prescribed unbounded subsequence, with no new choice of scales. It is an equivalence between TWO currently unproved lower budgets, not a proof of either. It allows scales below susceptibility for other possible native-energy approaches.

Under the retained fixed nonzero nonnegative Schwartz-profile assumptions of PQ/AF, f_R(x)=f(x/R), specialize to g_R=f_R and s_R=chi_R. AF's retained occupied quadratic estimate \(E[M_{f_R}(K)^2]\le C_f\chi_R^2\) also bounds \(E[N_{f_R}^2]\). Consequently a lower mean c chi_R gives a positive native chi_R-scale quantile by Cauchy--Schwarz. Combined with AF, NT16 is equivalent to that route's fixed low-affine-penalty mean gate. The chi_R-scale native condition is a sufficient route considered by this unit, NOT an established necessary condition for the original conformal-limit problem.

Within those SAME fixed-profile assumptions, for a smaller target s_R, the same old quadratic bound yields only
\[
 E N_{f_R}\ge c s_R
 \quad\Longrightarrow\quad
 Q_{f_R}^{\rm odd}(N_{f_R}\ge c s_R/2)
       \ge \frac{c^2s_R^2}{4C_f\chi_R^2}.
 \tag{NT17}
\]
It may tend to zero. A matching smaller-scale second moment or the distinct finite Laplace certificate would be needed for a constant quantile at that target. No such improvement is supplied here.

## 7. An actual averaged tree obstruction and its limits

Let H be a finite tree with at least two vertices and f be one on each of its m leaves and zero on other vertices. The only even parity graph is empty. For distinct source marks the unique sourced parity graph is their simple path, which contains no other leaf; for repeated marks it is the marked singleton. Therefore under the ACTUAL original endpoint mixture
\[
 N_f=2-{\bf1}_{\{a=b\}},\qquad
 E N_f=2-\frac m{V_f},\qquad E N_f^2=4-\frac{3m}{V_f}\le4 .
 \tag{NT18}
\]
This is not a conditional-total-current fiber example. Adding an independent vacuum and positive-even counts can change the total positive component while leaving this native statement unchanged.

Take the complete binary tree of depth L>=1, all edge tangents t in (0,1), and its m=2^L leaves as the source. For a fixed leaf there are 2^{j-1} other leaves at distance 2j, j=1,...,L. Tree correlations are the product of edge tangents, so
\[
 s_L=F_f(\hbox{leaf})
     =1+\sum_{j=1}^L2^{j-1}t^{2j},\qquad
 V_f=m s_L,\qquad
 E N_f=2-\frac1{s_L},\qquad
 E M_f(K)=s_L .
 \tag{NT19}
\]
The last formula is the OLD exact augmented one-visit identity summed over the leaf observer. It uses the same source law as NT18, not a fresh fixed-endpoint or collision-conditioned experiment.

At the fixed finite coupling t squared=1/2, s_L=1+L/2 tends to infinity; at a fixed t squared>1/2 it grows exponentially. In both cases the native weighted mass is at most two on every sample. Thus no constant comparison E native mass>=c E augmented mass is valid uniformly over all finite ferromagnetic graphs, even restricting to maximum degree three and a common finite coupling. A star with m leaves gives the simpler s_m=1+(m-1)t squared for ANY fixed t>0, but its central degree grows. Neither construction is claimed historically novel; both are explicit exact calibrations derived here without enumeration.

The binary example uses strong coupling and a leaf-only source, not the actual cubic beta_c with a fixed bulk Schwartz source. Its exponentially many vertices at graph distance L also preclude realizing it as an isometric nearest-neighbor tree of that radius in Z^3. These are material differences.

There is a quantitative reason the same tree example cannot simply be moved to beta_c. For any finite forest of maximum degree d>=2 and t_e<=t with t sqrt(d-1)<1,
\[
 \|G_H\|_{\ell^2\to\ell^2}
       \le [1-t\sqrt{d-1}]^{-2},\qquad
 E_{Q_f}M_g(K)\le
             \|g\|_\infty[1-t\sqrt{d-1}]^{-2}.
 \tag{NT20}
\]
To prove the first bound, root each nontrivial finite tree at a leaf. Every vertex then has at most d-1 children. Let B have entry t_{xy} in row child y, column parent x. Its distinct columns have disjoint child supports, so ||B||<=t sqrt(d-1). Construct independent centered Gaussian innovations with variance one at a root and variance \(1-t_{xy}^2\) at child y, and solve Y=BY+epsilon. The resulting covariance is exactly the Ising tree covariance G_xy=product_{path}t_e: each Y has variance one and different descendant noises are independent. Hence G=(I-B)^{-1}D(I-B*)^{-1}, with 0<=D<=I. The finite nilpotent inverse and its geometric norm bound prove the claim. Singleton components are harmless.

For the second bound in NT20, the original augmented one-visit formula gives E M_g=sum g_z(Gf)_z squared/(f transpose G f). Positivity and the spectral inequality G squared<=||G||G bound this by ||g||infinity ||G||. It applies to any nonnegative source, not just leaves. No covariance of a RANDOM current support graph is substituted here: G belongs to the specified deterministic forest model.

For an explicit calibration at the actual cubic critical coupling, GKS comparison with decoupled square-lattice layers gives beta_c(Z^3)<=beta_c(Z^2): the plus-phase magnetization cannot decrease when the interlayer ferromagnetic edges are added, so any ordered square-lattice temperature is ordered in the cubic lattice as well. The classical exact square-lattice value is (1/2)log(1+sqrt2), so tanh beta_c(Z^3)<=sqrt2-1 and sqrt5(sqrt2-1)<1. Thus NT20 supplies a uniform bound for all degree-at-most-six finite forest models with couplings at most that actual beta_c. This uses no numerical estimate of beta_c. It does NOT apply NT20 to the original cyclic cubic interaction graph, or to an affine fiber conditioned on a random tree support.

## 8. Sources, role boundary and remaining problem

The same-source native vacancy and Laplace statements are credited to unit2; their inequalities are not repackaged as new. The finite NT8 derivative remainder is directly implicit in the old exact attenuation identity. This note keeps it, proves the original-even-component expression NT11-NT12 explicitly, compares it to arbitrary observer vertex mass with the physical-endpoint term, and records the exact target-scale and finite-tree calibrations. These are author-side deductions, pending a separate nonauthor reconstruction.

Fresh reading in this task was bounded and source-specific:

| Source | Exact actual blob | UTF-8 B / LF | SHA-256 | Reading |
| --- | --- | --- | --- | --- |
| unit2 msg/native-capacity.md |32998b974c7a06e130d0c59549b2e682b873f3c8|19889 /325|85b57b14a51564b253b1217eab85bc5d6cecf014f7450f01299d13c7d9e4d15b|Entire main freshly fetched and read; its separate review was not newly read in this task |
| unit2 msg/native-component-laplace.md |5a655cef5f95786339d43bf84fb954cc78f46f44|11791 /254|55af6ca479b269cc1e0b95f348dc8315ff2c3d77a5948ac68fa308b95b6c0e5c|Entire retained actual text reread |
| unit2 msg/native-component-laplace-review.md |63e8fcd56b5988fa615f6219e7236cf22b68427c|4603 /74|66767442720fac8206642d1bdbba7b82c99d66c8ea1314b5dedb6ef0e280db7a|Entire retained actual review reread |
| peer3 work/native-parity-saturation.md |d11068bf10bdc84cd36ed00598d0e2853daa3841|11345 /179|444d2d1ff7afb269c2e30b559b92cde8480e0e00960c7ff2ba79426edaf37aa5|Entire retained actual text reread |

Unit2 means research/critical-3d-ising-conformal-limit-2/; peer3 means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/. The source objects are those identified by the retained exact AF inventory at commit 73e17fa1bc2d211a5d5a35b440dbb3152821391b, tree 735c3a5ac6154601523de0c39574ebdb42e7879f; this draft cites the complete immutable blobs, not an unverified current-main status. Native saturation's separate review was read in AF and explicitly identifies itself as a self-review; it is not represented as a new independent review here. Rooted-parity-corridors.md, actual db7eac607c43c21d30ba95ae08e9966a66621fdd, was fully read in AF; this task only fetched it again and checked keyword-selected lines for the finite-tree comparison. No broad new repository survey or exhaustive priority claim is made.

AF raw actual 7a70077b9bc365489fbff6ecc288157916fcd1ac,32,209B/279LF,SHA-256 b14bc2c45c42085676dd65adfe253cd5f05796f7a33d126dc3e6374c21d83272, is this author's earlier work with the coordinating investigator's ladder contribution. Its exact affine kernel and positive-mean gate are retained with that author role, not independently reviewed by me here. The original-law upper mass moment and record passage are retained from PQ actual canonical 83eab127ad905e48c92d79f2d596bb9473b0ec91,32,036B/279LF,SHA-256 255b5c7d685715a541c2289d1af643d5be4cf09facd1994cb8eea3fb3dd47463, whose complete nonauthor review I previously performed. Their publication history is not inferred from an immutable blob alone.

For the sole external scalar fact used in the final tree calibration, I directly opened the primary Beffara--Duminil-Copin paper, "Smirnov's fermionic observable away from criticality", arXiv:1010.0526v3, Annals of Probability 40 (2012),2667-2689, DOI 10.1214/11-AOP689. The abstract and Theorem 1 at journal page 2668 explicitly state beta_c(Z^2)=(1/2)log(1+sqrt2). Links: https://arxiv.org/abs/1010.0526v3 and https://www.unige.ch/~duminil/publi/2012smirnovfermionic.pdf . The reading was confined to the bibliographic/abstract and opening theorem context, not a full new audit of the paper's proof. The simple dimension comparison and all tree-operator deductions are proved above; no estimate from the unread remainder of the paper is imported.

A positive lower bound for T_R+R_R at the desired critical native scale remains unproved. NT11 identifies the missing remainder in one unchanged original even law; it does not evaluate it. NT16 does not make chi-scale native mass necessary for all possible conformal-limit routes, and NT17 retains the second-moment limitation at smaller scales. No original positive Binder amplitude, native spatial critical-energy event, full limiting field, non-Gaussianity or conformal covariance is proved here.

This is one new author manuscript, currently in session memory only. No repository file, peer text, remote blob, tree, commit, ref or Forum message was written while preparing it. There was no graph enumeration, current-count truncation, simulation or numerical test. Any later immutable preservation and independent review are separate actions. The opening memory-only sentence records preparation history. The complete raw was actually saved as84d3c943d6a3b0394206d571a302dfd7c60f0487 and fully read back at2026-10-08 10:35:49 UTC; this canonical is separately bound to that unchanged raw. The joint raw-review prefix is separately actual5a01a573417e8405f05a934107c9d9c2353b97de,41638B/186LF,SHA-256 772ebb2dacfd9d623793a78b969e3dd45288f2c7fb48c25167a114ff89ba168a, fully read back at10:51:50 UTC. Its original required-correction verdict is retained; later canonical binding and path/ref publication are separate actions.
