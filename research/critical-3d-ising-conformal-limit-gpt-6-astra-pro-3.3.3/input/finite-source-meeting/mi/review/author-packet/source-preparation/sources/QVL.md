# Proper-Q ordinary variance loss and fresh-spin transfer

Publication navigation: [QVL batch report](../../../../../../../output/continuation-proper-q-variance-loss-2026-10-09.md) · [complete nonauthor review](../../../../../../mixed-source-pool-current-decay/review/preparation-fresh-terminal/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-proper-q-ordinary-variance-loss-and-fresh-spin-transfer.md) · [four exact frozen originals](../../../../../../proper-q-variance-intake/frozen-manuscripts.json). Only this navigation was added; frozen author text and historical status remain unchanged.

Ising 3.3.3. QVL-v1, 2026-10-09 UTC. Sole author of this new combination and proof: /root/native_query_intake. Author-stage manuscript; a complete independent nonauthor review is still required. Root supplied direction, source navigation and role scheduling, not a new proof step. All earlier frozen objects are unchanged.

The original proper four-source probability Q has an ordinary spin-variance deletion budget of order delta. This is a different quantity from its weighted root occupation, conditional source ratios, KL, or the physical two-pair experiment's variance loss. On a finite graph the complete union of all four physical root components has the exact identity QVL12 below. Every original nominal NS query edge touches this union, so its actual edge-deletion variance loss inherits the upper budget. Fixed prefixes and nonnegative passage give the same bound on the actual infinite critical law with the full Gaussian source at every fixed real scale. The familiar source-adapted FK color coupling then gives a fresh-spin transport consequence. No positive odd response, capacity-to-loss inequality, or non-Gaussian amplitude follows.

## 1. Three distinct laws and the statement

Let G be a finite connected loopless graph whose present edges have positive finite ferromagnetic couplings J_e; equivalently connectedness is in the positive-coupling support. Let 0 != w >= 0. Write g_D(A) for the free zero-field spin correlation on a deterministic remaining graph D, with repeated source vertices reduced modulo two. Vertex-deleted covariance is extended by zero. Set
\[
 X=\sum_z w_z\sigma_z,\quad V=E_GX^2>0,\quad
 D_G(w)=3V^2-E_GX^4,\quad
 \delta=\frac{D_G(w)}{2V^2},\quad c=\frac{E_GX^4}{V^2}=3-2\delta.
 \tag{QVL1}
\]
Thus 0 <= delta <= 1 and 1 <= c <= 3. The upper fourth-moment pairing inequality, or the allocation proof below, gives delta >= 0; Cauchy gives c >= 1. Physical ordered labels never disappear when their parity cancels.

Use genuine factorial integer-current weights omega_G(n)=product_e J_e^{n_e}/n_e! and vacuum partition Z_0(G). For feasible A,B let P_G^{A,B} denote two independent currents with sources A,B. Put W_G=Z_0(G)^2. The following measures are different:
\[
\begin{array}{ll}
 \mu:&(a,b)\sim w_aw_bg_G(ab)/V,\quad (n_1,n_2)\sim P_G^{ab,0};\\
 P_{\rm phys}:&(a,b),(x,y)\text{ independent with that pair prior},
                  \quad(n_1,n_2)\sim P_G^{ab,xy};\\
 Q:&Q(a,b,x,y)=w_aw_bw_xw_y g_G(abxy)/(cV^2),
                  \quad(n_1,n_2)\sim P_G^{abxy,0}.
\end{array}
\tag{QVL2}
\]
Here ab means {a} triangle {b}. The notation Q always means the probability in the third line, never the one-pair augmented law called Q in some older sources. Let bar N = c Q. Under Q, K_* is the union of all complete positive-support components of n_1+n_2 containing any physical occurrence a,b,x,y, including marked singleton vertices. Under mu let C be its complete marked component. Under P_phys let K_phys be its full marked union.

For any vertex set S define
\[
 \ell(S)=1-\frac{V_w(G\setminus S)}{V},\quad
 s_2=E_\mu\ell(C)^2,\quad
 e_1=E_\mu\frac{D_{G\setminus C}(w)}{2V^2}.
 \tag{QVL3}
\]
All surviving source coefficients are the original w. Empty or extinct remainders have variance and fourth defect zero. The original V, not a random remainder variance, is the denominator in e_1.

The finite theorem is
\[
 \boxed{\ c E_Q\ell(K_*)=4\delta-3s_2+2e_1,\qquad
 \frac{\delta}{c}\le E_Q\ell(K_*)
 \le \min\left\{1,\frac{3(2\delta-\delta^2)}c\right\}=:\mathcal B(\delta).\ }
 \tag{QVL4}
\]
For the actual original nominal NS rule under Q, with its usual common stop T before the target-separating query, put H_k=G minus its first k queried edges. Then
\[
 \boxed{\ E_Q\sum_{k<T}\frac{V_w(H_k)-V_w(H_{k+1})}{V}
       \le E_Q\ell(K_*)\le\mathcal B(\delta)\le\frac{6\delta}{c}.\ }
 \tag{QVL5}
\]
In the critical infinite nearest-neighbour model the left side of QVL5, with nonnegative-series interpretation, is at most the same B(delta) for every fixed nonzero summable w >= 0. In particular this holds for the full w_R(z)=exp(-|z|_2^2/(2R^2)) at each real R>0. The infinite statement does not claim the complete-component equality QVL4 in infinite volume.

## 2. The existing three-pairing identity, with its exact test class

The measure bar N has raw mass
\[
 \frac{w_aw_bw_xw_y}{V^2W_G}\,
 \omega_G(n_1)\omega_G(n_2)\,
 1_{\{\partial n_1=abxy,\ \partial n_2=0\}}.
 \tag{QVL6}
\]
For each of the three labeled pairings pi = ab|xy, ax|by, ay|bx, define M_pi by replacing the two boundaries in QVL6 by those two pairs. Each M_pi has total mass one, whereas bar N(1)=c.

For a fixed total integer current N, distinguish all N_e copies of every edge. The factorial product is omega_G(N) times the number of allocations of those copies to color one. Every feasible prescribed boundary is an affine fiber of the same incidence kernel, hence has 2^(number of copies - number of vertices + number of components) allocations. Isolated vertices count. A boundary is feasible exactly when it has an even number of vertices in each total-current component.

Because partial N=abxy, each component contains an even number of the four physical label occurrences. Consequently either all four are in one component, the event A, or two components each contain two occurrences. In the latter case exactly one labeled pairing is feasible; in the former all three are. Thus, on the common space of the ordered physical marks and total integer current, after summing out the color allocation,
\[
 \sum_\pi M_\pi=\bar N+2\bar N|_A,\quad
 \bar N(A)=\delta,\quad
 M_\pi|_A=\bar N|_A.
 \tag{QVL7}
\]
This is the already published XC7–8. The allocation proof works with nonuniform positive J_e because its total-current factor is common to all fibers. It is not an identity for a color-specific query history.

Four equal marks are in A even on a singleton. Two repeated pairs in different components give the one feasible pairing that keeps each repeated pair together. Cross-coincidences are likewise counted as physical occurrences. No distinct-mark restriction or renormalization after deleting coincidences enters QVL7.

The function ell(K_*) depends only on total support and the union of physical roots, and is invariant under every permutation of the four labels. The product of source coefficients has the same invariance. Relabeling each cross pairing therefore gives
\[
 \sum_\pi\int\ell(K_*)\,dM_\pi
       =3 E_{P_{\rm phys}}\ell(K_{\rm phys}),\qquad
 \int_A\ell(K_*)\,d\bar N
       =E_{P_{\rm phys}}[1_A\ell(K_{\rm phys})].
 \tag{QVL8}
\]
We apply switching only to this complete, color-blind functional. We do not switch the nominal NS policy or its stopping graph between the three pairings.

## 3. Reconstructing the RC physical-union and meeting terms

The two inputs in this section are RC's already published finite identities. Their positive-activity proof is included to expose all normalizers and the meeting correction.

For a nonempty vertex set S let B_2(S) be the intrinsic sum on G[S] of connected sourced-plus-vacuum current pairs with both ordered physical marks in S, summed with w_aw_b. Let B_4(S) be the corresponding connected two-pair-source activity, with all four ordered physical labels in S, weighted w_aw_bw_xw_y. Connected means the complete positive union is S; a marked singleton is allowed. Both colors have zero crossing counts for a complete component, so
\[
 \mu(C=S)=\frac{B_2(S)W_{G\setminus S}}{VW_G},\qquad
 P_{\rm phys}(K_{\rm phys}=S,A)=\frac{B_4(S)W_{G\setminus S}}{V^2W_G}.
 \tag{QVL9}
\]
On A^c the two marked components are ordered by their respective source pair. Swapping the color restrictions only in the second component yields their exact mass
B_2(S) B_2(U) W_{G\setminus(S\cup U)}/(V^2 W_G), for S cap U empty. There is no factorial 2 and no independence of full-domain components. Equivalently draw C under mu, put D=G\setminus C, accept with factor x=V_w(D)/V, then draw one pair-plus-vacuum component in D. At x=0 accept nothing. Since P_phys(A)=delta by QVL7, this proves E_mu ell(C)=delta and delta^2 <= s_2 <= delta.

On an actual remainder D, the same one-component identity gives mean unnormalized variance decrease D_D(w)/(2V_w(D)). With x=1-ell(C), multiplying by the acceptance factor yields
x E[1-V_w(D\setminus U)/V]=x ell(C)+D_D(w)/(2V^2).
The zero-source branch has both sides zero. Hence
\[
 E_{P_{\rm phys}}[1_{A^c}\ell(K_{\rm phys})]
       =\delta-s_2+e_1.
 \tag{QVL10}
\]
The quartic connected-component expansion gives D_D(w)=2 W_D^{-1} sum_S B_4^D(S) W_{D\setminus S}. Substituting it in QVL9 and exchanging the two nonnegative, disjoint component sums gives
\[
 \begin{split}
 E_\mu D_{G\setminus C}(w)
 &=\frac{2}{VW_G}\sum_{C\cap S=\varnothing}B_2(C)B_4(S)W_{G\setminus(C\cup S)}\\
 &=\frac{2}{VW_G}\sum_S B_4(S)V_w(G\setminus S)W_{G\setminus S}.
 \end{split}
 \tag{QVL11}
\]
Every nonempty component set is summed; all current series are nonnegative and graph set sums finite. The inner C sum in the second line is the pair partition identity on G\setminus S. Therefore the meeting retained-variance mass is e_1, and the meeting loss is delta-e_1 >= 0. Adding QVL10 gives RC's E_Pphys ell(K_phys)=2delta-s_2. This proves 0 <= e_1 <= delta without deterministic-domain cumulant monotonicity, a sixth-cumulant sign, or a new replica.

Insert both RC terms into QVL7–8:
\[
 \begin{split}
 c E_Q\ell(K_*)
 &=3 E_{P_{\rm phys}}\ell(K_{\rm phys})
          -2 E_{P_{\rm phys}}[1_A\ell(K_{\rm phys})]\\
 &=3(2\delta-s_2)-2(\delta-e_1)
  =4\delta-3s_2+2e_1.
 \end{split}
 \tag{QVL12}
\]
For the lower bound use s_2 <= delta and e_1 >= 0. For the upper bound keep the nonnegative meeting loss, then use s_2 >= delta^2. Finally ell lies in [0,1]. This proves QVL4. The proportional lower bound delta/c is a finite complete-component statement, not a positive uniform defect floor or a lower bound for query loss.

## 4. Returning to the original nominal Q experiment

Under Q the actual current sources are (abxy,0). The nominal residual sources start at (ab,0). At every step the original NS4 policy chooses the first active nominal vertex and its first unread incident edge under fixed orders, observes the two actual parity bits, and updates both nominal source vectors. These vectors can have many points. T is nominal completion or the prefix immediately before the next deletion would disconnect physical x and y. The separating answer is excluded, exactly as in OQ/DH/CP. If x=y it is never separated. If a=b the nominal trace is empty.

Let O_k consist of queried edges odd in at least one observed color. A nominally active vertex not incident to O_k must carry an initial nominal charge, hence is a or b. Every other active vertex belongs to a previously rooted O_k component. An odd next answer attaches its other endpoint to that rooted component; two zero answers add neither an odd edge nor a charge. By induction every query origin lies in a component of O_k touching a or b, retaining singleton roots. Since an odd bit implies positive integer multiplicity,
\[
 \{\hbox{origins before }T\}\subset K_a\cup K_b\subset K_*,
 \quad
 F_T\subset\{e:e\cap K_*\ne\varnothing\}.
 \tag{QVL13}
\]
This is OQ4's existing rooted induction. Repeated marks, second-color loops, many sources, zero answers, allowed bridges and later guard-exit answers are included. Edges are queried once. CP auxiliary erasures change neither these actual edges nor the current law; physically deleting auxiliary edges or restarting at an unmarked site would be a different experiment.

Every edge whose endpoints are outside K_* is retained in H_T. First discard the nonnegative coefficients of w on K_*, then use GKS to remove incident edges. This gives
\[
 V_w(G\setminus K_*)\le V_w(H_T)\le V,\qquad
 \sum_{k<T}[V_w(H_k)-V_w(H_{k+1})]=V-V_w(H_T).
 \tag{QVL14}
\]
Each summand is nonnegative by ordinary coupling monotonicity. Equations QVL12–14 prove QVL5. Any earlier stop, or any predictable mask in [0,1] on the displayed nonnegative increments, inherits the upper bound by domination. No mark-conditioned version of B(delta) is asserted.

For deterministic signed probes |f_z| <= A w_z and |h_z| <= B w_z, entrywise monotonicity gives, at every prefix,
\[
 |f^{\mathsf T}(G_G-G_{H_k})h|
       \le AB[V-V_w(H_k)],\quad
 E_Q\frac{|f^{\mathsf T}(G_G-G_{H_T})h|}{V}
       \le AB\,\mathcal B(\delta).
 \tag{QVL15}
\]
Covariance here is evaluated in the genuine free spin law on the indicated graph. This is not a positive-semidefinite ordering of covariance matrices and not a statement about the conditional spins of the source-biased current sample.

## 5. Actual infinite Q law and the complete summable source

Use the established critical free current laws and fixed finite even-source local convergence in KS §2. That source spells out its inherited ADS uniqueness/current input; this manuscript does not re-audit that primary paper. For every fixed finite edge set F, the free critical spin law on Z^3\F is the original critical state tilted by exp(-beta_c sum_(e in F) sigma_e) with its positive normalizer. The inverse finite tilt gives uniqueness; fixed finite correlations are genuine free outer-box limits. This is the exact fixed-deletion input needed here, not a claim about arbitrary infinite holes.

First fix a finite support for w. Define an auxiliary local extension of the nominal exploration, driven by the same actual currents: run the same active-vertex rule until nominal completion, or stop if its selected active vertex has no unread incident edge. Ignore target separation for this auxiliary upper majorant only. It agrees with the intended common-prefix exploration through every k<T. Its rooted induction QVL13 remains valid even after a nominal source has become infeasible, because that induction uses only source updates and observed bits. Thus every finite-box extended trace, stopped at n queries, satisfies the same complete-component majorant and B(delta_box) bound.

At fixed four physical marks and fixed n, all possible queried vertices lie within graph distance n+1 of a or b. There are finitely many possible parity histories and remaining edge sets. Ambient-compatible fixed orders and the emergency stop therefore give a local cylinder decision map in all sufficiently large free boxes. Fixed-source current convergence passes its probabilities. For each of these fixed deleted edge sets, the spin correlations defining V_w(H) pass by the finite tilt above. Initial second and fourth moments give V_box -> V > 0 and delta_box -> delta. Consequently
\[
 E_Q\left[1-\frac{V_w(\widehat H_n)}V\right]\le\mathcal B(\delta),
 \qquad
 E_Q\sum_{k<T\wedge n}\frac{V_w(H_k)-V_w(H_{k+1})}V
       \le\mathcal B(\delta).
 \tag{QVL16}
\]
The second inequality is pathwise domination by the extended trace's loss, not an assertion that the target-separation event is a local cylinder. No complete-component probability limit or finite mean lifetime was used. The auxiliary rule changes only this proof majorant, never the definition of T.

Now fix any nonzero w in ell^1, w >= 0, on the actual infinite graph. Let v=w restricted to an increasing finite box, m=||w||_1, r=||w-v||_1. For every edge-deleted D, correlation entries have absolute value at most one, so
\[
 |V_w(D)-V_v(D)|\le 2mr,\qquad
 \left|\frac{V_w(D)}{V_w}-\frac{V_v(D)}{V_v}\right|
       \le\frac{4mr}{V_w}.
 \tag{QVL17}
\]
The normalized bound uses V_v(D)/V_v <= 1 and holds when V_v>0. It is uniform in the actual record and its remaining graph.

The proper law Q_v is exactly Q_w conditioned on all four physical marks lying in the cutoff, with overlap
\[
 1-\|Q_v-Q_w\|_{\rm TV}
      =\frac{E X_v^4}{E X_w^4}
      =\frac{c_v V_v^2}{c_w V_w^2}\longrightarrow1.
 \tag{QVL18}
\]
Here TV is the ordinary distance of probabilities. The equality is on the full marked-current space: at given marks the current and decision kernels do not depend on the coefficients. Nonnegative even correlations and summability justify the fourth-moment sums, with every repeated tuple retained. Uniform boundedness |X_w| <= m also gives convergence of V and delta. Equations QVL17–18 transfer every bounded-horizon loss in QVL16. This explicitly controls both the law and the changing loss functional.

Finally increase n. The intended pre-T variance increments are nonnegative, their partial sums telescope, and their total is at most one on every history. Monotone convergence proves
\[
 \boxed{\ E_{Q_w}\sum_{k<T}\frac{V_w(H_k)-V_w(H_{k+1})}{V_w}
       \le\mathcal B(\delta_w).\ }
 \tag{QVL19}
\]
One may define the final loss by this nonnegative sum even without appealing to almost-sure termination. For finite terminal T it is exactly 1-V_w(H_T)/V_w. All earlier stops and nonnegative masks are dominated. For an infinite terminal graph no identification with a separate free law on an arbitrary infinite deleted set is required or claimed.

For the full Gaussian, the order is fixed finite source and finite horizon, genuine free outer-box limit, source cutoff removal at one fixed real R, then increasing horizon. Only afterward may R grow or be restricted to a given H/SQ family. No simultaneous R/outer-volume limit, localization rate, full-support convergence, inverse source moment, pure-power normalization or deficit-collapse hypothesis is needed for QVL19. If delta_R -> 0 on any proposed branch, the actual proper-Q ordinary query loss tends to zero there.

## 6. A credited fresh-spin corollary, not an odd-response bridge

For a deterministic finite vertex deletion S, the old source-martingale theorem MC constructs a coupling of the genuine original spin law sigma and the genuine free deleted law tau, padded by zero, depending on the positive envelope w. It gives one coupling for all probes |f| <= A w:
\[
 E|M_f(\sigma)-M_f(\tau)|^2
       \le A^2[V-V_w(G\setminus S)],\qquad
 E|X(\sigma)-X(\tau)|^2=V-V_w(G\setminus S).
 \tag{QVL20}
\]
For clarity, the identical construction also covers a deterministic edge deletion H with every vertex retained. Couple the q=2 FK configurations monotonically by common heat-bath updates. Every lower cluster is a child of an upper cluster. Give lower children independent fair colors; an upper cluster of positive total w-mass inherits a child's color with probability equal to that child's w-mass divided by the upper mass. For vertex deletions the missing w-mass selects a fresh color; for edge deletions the missing mass is zero. Zero-mass upper clusters use fresh colors. The upper colors remain independent fair signs, so both complete spin marginals are correct. Conditional on the FK geometries and lower colors, the mean upper positive-source sum is the lower one.

For vertices i,j in an upper cluster, the error covariance before geometry averaging is
1 + 1_(same surviving child) - p_child(i) - p_child(j), with p=0 for a deleted vertex; it is zero across upper clusters. It is nonnegative in each case, since the child probabilities sum to at most one. Its w-contraction is the upper mass squared minus the sum of lower child masses squared. Averaging proves source mean-square error exactly V-V_w(H), and entrywise nonnegativity proves the simultaneous dominated-probe bound. This is MC's existing source-biased inheritance mechanism, with its explicit edge-deletion specialization, not a new FK representation or a coordinatewise spin martingale.

Choose the complete Q geometry first, then apply this conditional coupling. The upper spin marginal is the original law for every geometry and hence is independent of the full chosen current record. The lower spin marginal is a fresh free sample on the actual deletion graph. Thus, for S=K_* on a finite graph, or for H=H_(T wedge n),
\[
 \boxed{\ E_Q E[\,|M_f(\sigma)-M_f(\tau)|^2\mid\text{record}\,]/V
           \le A^2\mathcal B(\delta).\ }
 \tag{QVL21}
\]
For the complete finite K_* and f=w the cost is the exact QVL12 divided by c. For the query graph only its upper bound is asserted. This coupling concerns fresh spin marginals, not a spin configuration previously conditioned on the sampled sourced currents.

The same finite-horizon query statement holds in the actual infinite critical model for fixed summable w. For each possible finite queried edge set F, take a subsequential limit of finite-box spin couplings in the compact product spin space. The two marginals converge by the finite-tilt argument; ell^1 summability makes every dominated probe and its squared difference uniformly approximable by finite-coordinate functions. The pointwise cost inequality therefore passes. There are only countably many such F, so choose one coupling for each and condition on the actual Q record; no uncountable selection is required. Average with QVL16 or QVL19. This proves QVL21 at every finite horizon, without constructing a coupling for an unspecified infinite terminal graph.

For a finite family |f_j| <= A_j w, write Y_j=M_fj/sqrt(V). The same coupling gives the Euclidean joint-vector bound
\[
 W_2^2(\operatorname{Law}(Y^{\rm fresh}_{H_{T\wedge n}}),
                  \operatorname{Law}(Y_G))
       \le\left(\sum_j A_j^2\right)\mathcal B(\delta).
 \tag{QVL22}
\]
It also gives, for a bounded measurable actual-record test Z and a Lipschitz vector functional Phi,
\[
 \left|E[Z\Phi(Y^{\rm fresh}_{H_{T\wedge n}})]
           -EZ\,E\Phi(Y_G)\right|
 \le \|Z\|_\infty\operatorname{Lip}(\Phi)
       \left[\left(\sum_j A_j^2\right)\mathcal B(\delta)\right]^{1/2}.
 \tag{QVL23}
\]
These are direct applications of the old conditional fresh-field coupling and Cauchy–Schwarz. No supremum over all dominated probes is inside the expectation. The old FT manuscript already treats stronger local field topologies under its additional envelope assumptions; none is reasserted without those assumptions here.

## 7. Scope, source attribution and the remaining obligation

RC supplies the physical pair-pair union loss, its meeting exchange and positive B2/B4 activities. XC supplies the three-pairing total-current measure identity and all repeated-label accounting. OQ supplies proper Q, the unchanged nominal policy/common stop, rooted origins and the local emergency-stop passage. KS supplies the actual critical finite-source current laws and finite-deletion spin limits. This new combination tests XC by RC's actual complete-component variance loss, then returns by pathwise containment to the actual Q policy. QVL12 and QVL19 are the intended new actual-law statements. Identical-looking constants from another law are not treated as these statements.

The bounded deduplication read also covered SO/RM and their full existing reviews: their weighted spatial/root-mass budgets, second moments and high-core tails do not state this ordinary spin-variance identity. The 338 RQ/CR manuscripts and full reviews concern actual spin-query reconstruction/capacity in a different experiment. They provide neither the present Q budget nor a positive bridge from current parity answers to spin response. MC and FT already provide source-adapted fresh-field transport; QVL20–23 credit that mechanism and only insert the new Q loss law. MC's companion review explicitly labels itself a self-review and is not counted as an independent vote. No exhaustive repository or literature priority claim is made.

Writing \(\mathscr L_T\) for the nonnegative normalized query-loss series in QVL19, ordinary Markov gives the actual, but specifically variance-loss, tail
\[
 Q_w\{\mathscr L_T>\varepsilon\}
       \le\min\{1,\mathcal B(\delta_w)/\varepsilon\}\qquad(\varepsilon>0).
 \tag{QVL24}
\]
This upper bound can coexist with a positive probability of strong kernel-response queries. It does not turn an even source quotient, a likelihood ratio, or an auxiliary target mark into a measured odd spin, and supplies no positive odd/bulk response from parity-kernel discrepancy. In particular a lower bound for complete-component capacity still needs a same-law quantitative conversion into free-deletion surplus or a legal terminal odd trial. P37 OC's completed disagreement density is L_k-L_(k+1); it is not replaced by L_k times a prequery total-variation loss for terminal-dependent scores. No conditional Q completion is substituted for an original-P continuation, and no compensator is dropped and then renormalized away.

I previously authored TPC, DPS, PCC and CGP and maintained the unreviewed pin checkpoint; I independently reviewed other new manuscripts, including TSD and the separate OC finite coarsening result. Those roles create no new review of an ancestor and no independent review of this author manuscript. Root's existing XC coauthorship remains credited. Root's present contribution was task/source navigation, including MC/FT deduplication; the current derivations were completed independently. NI and retained were not given this unfrozen proof. A complete nonparticipant review must bind the frozen main and ledger before adoption.

All mathematical checks were written derivations: raw current normalizers, all physical coincidences, empty remainders, positive meeting subtraction, complete versus prefix graph comparison, ordinary variance monotonicity, finite-horizon locality, true source-cutoff denominator, and fresh-spin marginal distinction. No mathematical program, source helper, enumeration, simulation or symbolic checker was executed. Only the independently written identity helper is used for immutable provenance. No file/path/ref/Forum mutation accompanies this manuscript.

## Immutable source navigation

The companion source-and-scope.json records actual commit-to-tree-to-leaf binding, exact bytes/LF/SHA256, complete versus selected readings, inherited primary boundaries and the author's self-check. All adopted sources below are at the fixed commit e5d4fee2e087527010ddbf5d87b80e27eb09c2a1, actual tree b8a25d19c4517d5c41c16fbe36fac89e18dcacb9, 10404 entries, not truncated.

- [RC](https://github.com/TheorySwampland/ising-model/blob/e5d4fee2e087527010ddbf5d87b80e27eb09c2a1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-residual-covariance-budget.md) — blob adfb1e4d70d243e92cd681927f6a383081fc2add; complete 396 LF.
- [RC-review](https://github.com/TheorySwampland/ising-model/blob/e5d4fee2e087527010ddbf5d87b80e27eb09c2a1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-ns-residual-covariance-budget.md) — blob 9ec448e49d370e46856c0009df0c57deb5ae1f51; complete 432 LF.
- [XC](https://github.com/TheorySwampland/ising-model/blob/e5d4fee2e087527010ddbf5d87b80e27eb09c2a1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/localized-source-extinction-clock.md) — blob 0a9aab05b2cf9df2afea8df3e56ef6b8ac41bb39; complete 308 LF.
- [XC-review](https://github.com/TheorySwampland/ising-model/blob/e5d4fee2e087527010ddbf5d87b80e27eb09c2a1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-localized-source-extinction-clock.md) — blob 618aa821f5dfecbaa516fb14a83902fe0cf3a775; complete 316 LF.
- [OQ](https://github.com/TheorySwampland/ising-model/blob/e5d4fee2e087527010ddbf5d87b80e27eb09c2a1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/original-query-occupation-and-polynomial-core-cost.md) — blob 56bf5f8c5b2856e5e1f6776a33db1997c4bbb518; complete 192 LF.
- [OQ-review](https://github.com/TheorySwampland/ising-model/blob/e5d4fee2e087527010ddbf5d87b80e27eb09c2a1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-original-query-occupation-and-polynomial-core-cost.md) — blob e6f700717ca7f793891cab7418c7b00c7c366310; complete 165 LF.
- [KS](https://github.com/TheorySwampland/ising-model/blob/e5d4fee2e087527010ddbf5d87b80e27eb09c2a1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md) — blob 4a6364627a0be2342d4c55373f211c8c0470926e; complete 146 LF.
- [MC](https://github.com/TheorySwampland/ising-model/blob/e5d4fee2e087527010ddbf5d87b80e27eb09c2a1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-martingale-deletion-coupling.md) — blob b42f0c22c4b6c89911e4382364681171455fc7df; complete 199 LF.
- [MC-self-review](https://github.com/TheorySwampland/ising-model/blob/e5d4fee2e087527010ddbf5d87b80e27eb09c2a1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-fk-deletion-transport.md) — blob b504b465b02cf861b7b03446d91f15ad262c88c2; complete 19 LF.
- [FT-background](https://github.com/TheorySwampland/ising-model/blob/e5d4fee2e087527010ddbf5d87b80e27eb09c2a1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/random-deleted-field-transport.md) — blob a7321cc4a1cb7562aead0779d5f9ba0e0737c156; complete 172 LF.
