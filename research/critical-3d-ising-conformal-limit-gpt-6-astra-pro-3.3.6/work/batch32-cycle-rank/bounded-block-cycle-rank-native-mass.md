# Bounded block cycle rank and the cost of retaining native Gaussian mass

Unit Ising 3.3.6. Author: /root. Date: 2026-10-12 UTC.

Status: complete author candidate, pending a fresh complete nonauthor review. This manuscript proves an explicit free-graph covariance ceiling and its stated actual-critical retention consequences. It does not prove a positive native response, a non-Gaussian floor or the original conformal scaling limit.

## 1. Graph class, constants and result

Fix an integer d>=1 and a finite J_*>0. A graph T is a finite or countable nearest-neighbor subgraph of Z^d, with specified zero-field Ising strengths 0<=J_e<=J_*. Every state in this note is its canonical free state. Delete zero-strength edges when discussing connected components, graph distances and blocks; isolated vertices are retained.

For a finite connected block B, including a bridge with its two endpoints, define
\[
 r(B)=|E(B)|-|V(B)|+1.
 \tag{KR1}
\]
A block with at least three vertices is a maximal subgraph with no cut vertex; bridges are the remaining two-vertex blocks. A graph belongs to C_k if every block of every finite subgraph has r(B)<=k, where k is a fixed nonnegative integer. For a finite graph it suffices to test its own blocks. A biconnected subgraph lies in one of the original blocks; extension by zero embeds its even-edge space into that block's space, so edge and vertex deletion cannot increase the maximal block rank. Thus the finite definition and the every-finite-subgraph definition agree, and the class is deletion-hereditary. The definition for a countable graph avoids any unsupported decomposition into infinite blocks.

Put
\[
 \tau=\tanh J_*,\quad q=\tanh(2dJ_*),\quad
 b=-\log\tau>0,\quad a=-\log q>0,\quad
 c_k=\frac{ab}{a+k\log2}>0 .
 \tag{KR2}
\]
The cap J_* and dimension are fixed; k may later depend on a scale. These constants are deliberately not optimized.

**Theorem 1.** On every graph T in C_k with the above strengths, the free two-point function satisfies
\[
 0\le G_T(x,y)\le e^{-c_k d_T(x,y)}
                      \le e^{-c_k|x-y|_1}.
 \tag{KR3}
\]
Here x,y are retained vertices, d_T is positive-edge graph distance, d_T(x,x)=0, and disconnected distinct pairs have G_T(x,y)=0 and exp(-c_k infinity)=0. For every finitely supported real f on V(T),
\[
 \left\langle\left(\sum_x f_xs_x\right)^2\right\rangle_T^{\rm f}
 \le S_d(c_k)\sum_x f_x^2,\qquad
 S_d(c)=\left(\frac{1+e^{-c}}{1-e^{-c}}\right)^d
       =\coth(c/2)^d .
 \tag{KR4}
\]
The same bound defines the spin sum as an L^2 limit for every deterministic f in ell^2(V(T)). In particular it applies to every absolutely summable source. Moreover
\[
 S_d(c_k)\le (1+2/c_k)^d
 \le L(d,J_*)(k+1)^d,\qquad
 L(d,J_*)=
 \left(1+\frac2b+\frac{2\log2}{ab}\right)^d<\infty .
 \tag{KR5}
\]
At J_*=0, all retained spins are independent fair signs: KR4 holds with constant 1, and no logarithm in KR2 is used.

The new class permits arbitrarily many blocks and arbitrarily many cycles in total. It also permits overlapping cycles within each block, subject to its literal cycle-rank cap. The earlier cactus result [CB](sources/cb-main.md) is the k=1 special class and retains its sharper stated constant; the present proof does not replace that prior bound by a claim of improvement on cacti.

## 2. Simple paths and finite block correlations

Write t_e=tanh J_e for the positive-edge graph of a finite block B. Expanding each edge factor as cosh J_e times (1+t_es_us_v), and summing independent free spins, gives for distinct connected u,v
\[
 G_B(u,v)=
 \frac{\sum_{A\subseteq E(B):\,\partial A=\{u,v\}}\prod_{e\in A}t_e}
      {\sum_{A\subseteq E(B):\,\partial A=\varnothing}\prod_{e\in A}t_e}
 \le \sum_{\gamma:\,u\longleftrightarrow v\ {\rm simple}}
                  \prod_{e\in\gamma}t_e .
 \tag{KR6}
\]
Here partial A is the set of vertices with odd degree in the edge subset, not the boundary of an integer-valued current. Both cosh factors and free-spin normalization cancel in the quotient. The denominator has the empty-set term 1.

For completeness, each numerator edge set contains a simple u-v path: the two odd vertices belong to the same edge component by the even-number-of-odd-vertices identity, and a walk joining them can be shortened. Fix any deterministic choice of one such path for each edge set. Removing its edges leaves an even edge set disjoint from that path. The map to the chosen path and remainder is injective, and the product weight factors. For any fixed path, the sum of allowed disjoint even remainders is at most the full even-subset denominator. Summing over paths proves KR6. This is an analytic inequality between finite sums, not an executed enumeration.

Fix one simple u-v path P in B. The map gamma -> gamma symmetric-difference P injects all simple marked paths into the even edge subsets of B. Fix also a spanning tree of B. An even edge subset is determined by its indicators on the edges outside the tree: two subsets with the same outside indicators would have an even symmetric difference contained in a tree, which must be empty because a nonempty finite forest has a leaf of odd degree. There are r(B) edges outside the tree. Consequently
\[
 \#\{\text{simple }u\text{-}v\text{ paths in }B\}
 \le 2^{r(B)}\le2^k,\qquad
 G_B(u,v)\le 2^k\tau^{d_B(u,v)} .
 \tag{KR7}
\]
No homogeneity of the strengths or estimate on the number of vertices of B is used. The same argument shows directly the cycle-rank monotonicity asserted in Section 1: an even subset remains even when extended by zero to a larger containing block.

There is a second, independent finite-energy bound. The degree of every lattice vertex is at most 2d. Conditional on all other spins in the finite free block,
\[
 \left|E(s_u\mid s_{V(B)\setminus\{u\}})\right|
 =\left|\tanh\left(\sum_{z:\,uz\in E(B)}J_{uz}s_z\right)\right|
 \le \tanh(2dJ_*)=q<1.
\]
Multiplication by s_v and expectation therefore bound |G_B(u,v)| by q. Nonnegativity follows either from the expansion or finite ferromagnetic GKS. With l=d_B(u,v)>=1 and K=k log 2, the two bounds give
\[
 0\le G_B(u,v)\le
 \min\{e^{-a},\,e^{K-bl}\}\le e^{-c_k l}.
 \tag{KR8}
\]
To check the final inequality without an unstated prefactor, divide the positive real l-axis at l_0=(a+K)/b. If l<=l_0, then a>=ab l/(a+K). If l>=l_0, then
\[
 bl-K-\frac{ab}{a+K}l
   =K\left(\frac{bl}{a+K}-1\right)\ge0.
 \tag{KR9}
\]
The first branch uses e^{-a}, the second e^{K-bl}. For k=0 the second difference is zero and c_0=b. This also covers all bridge blocks. Coincident marks have correlation 1 and need no finite-energy bound.

## 3. Articulation factorization and lattice summability

Suppose finite zero-field graphs T_1,T_2 have disjoint edge sets and meet at exactly one vertex v. The restricted partition sum of either piece at s_v=+1 equals its restricted sum at s_v=-1 by flipping every spin in that piece. Thus gluing leaves its original free marginal unchanged, and the two pieces are conditionally independent given s_v. For x in T_1 and y in T_2, symmetry gives E(s_x|s_v)=s_vG_{T_1}(x,v) and the analogous identity for y. Hence
\[
 G_{T_1\cup T_2}(x,y)
       =G_{T_1}(x,v)G_{T_2}(v,y).
 \tag{KR10}
\]
The same restricted-partition argument integrates out every branch attached at one vertex without changing the retained marginal. Disconnected free components are independent and centered.

The finite incidence graph of blocks and cut vertices of a connected graph is a tree. Distinct blocks meet at at most one cut vertex; an incidence cycle would put those blocks in one larger subgraph without a cut vertex, contradicting maximality. Connectivity supplies the unique block route between x and y. Every simple x-y path follows that route, and cannot leave and return through the same cut vertex without repeating it. Its shortest length is therefore the sum of the internal shortest lengths between consecutive route marks. Conversely, concatenating shortest paths in those blocks gives a simple connecting path. Repeated application of KR10 gives the exact identities
\[
 G_T(x,y)=\prod_{j=1}^m G_{B_j}(v_{j-1},v_j),\qquad
 d_T(x,y)=\sum_{j=1}^m d_{B_j}(v_{j-1},v_j),
 \quad v_0=x,\ v_m=y .
 \tag{KR11}
\]
Off-route blocks disappear by the preceding partition argument. Endpoints that themselves are cut vertices cause no change. Combining KR8 with KR11 proves the finite-graph KR3, since every nearest-neighbor path has length at least |x-y|_1.

For a finitely supported real f, expand the quadratic form, bound its terms by |f_xf_y|G_T(x,y), and use 2|f_xf_y|<=f_x^2+f_y^2. The symmetric kernel therefore gives
\[
 \sum_{x,y}f_xf_yG_T(x,y)
 \le \sum_x f_x^2\sum_y G_T(x,y)
 \le \sum_x f_x^2 \sum_{z\in\mathbb Z^d}e^{-c_k|z|_1}.
 \tag{KR12}
\]
The last sum factors into d copies of 1+2 sum_{n>=1}e^{-c_kn}, giving S_d(c_k). Since e^c-1>=c,
\[
 \frac{1+e^{-c}}{1-e^{-c}}=1+\frac2{e^c-1}\le1+\frac2c.
\]
Substitute 1/c_k=1/b+k log2/(ab) and bound the resulting positive affine function of k by (k+1)(1+2/b+2 log2/(ab)). This proves KR4 and KR5. No sign restriction on f is imposed in these bounds.

For a countable T, exhaust it by increasing finite induced pieces after retaining its specified strengths. Every piece remains in C_k. Finite free even moments have monotone limits by the finite ferromagnetic GKS inequalities; odd moments are zero. The resulting consistent moments define the canonical free state and do not depend on the exhaustion, because any finite graph piece is eventually included. At fixed x,y, finite-volume distances are at least the full positive-graph distance, so KR3 passes to the limit. Every fixed finite-source quadratic form also passes, yielding
\[
 \left\|\sum_x(f_x-g_x)s_x\right\|_{L^2(\mu_T^{\rm f})}^2
       \le S_d(c_k)\sum_x(f_x-g_x)^2
 \tag{KR13}
\]
for finite sources. Completion proves the ell^2 claim. For an ell^1 source, its uniformly absolutely convergent spin sum agrees with that L^2 sum; alternatively its deterministic omitted absolute source mass pays the limit directly. This constructs one specified free state, without a uniqueness assertion for arbitrary infinite Gibbs states.

## 4. Original critical Gaussian normalization

Keep the original nearest-neighbor critical free state mu_c on Z^3, with strengths beta_c, no field and no added conditioning. For every real R>=1 define the full, uncut source and its original variance by
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 N_R=\sum_xw_R(x)^2,\quad
 C_R=E_{\mu_c}\left(\sum_xw_R(x)\sigma_x\right)^2,\quad
 \Lambda_R=C_R/N_R .
 \tag{KR14}
\]
Let G_c(z)=E_{\mu_c}sigma_0 sigma_z and chi_n=sum_{|z|_infinity<=n}G_c(z). The source is summable, C_R is finite and positive, and no finite-volume susceptibility replaces this infinite-state spatial sum.

The following normalization argument is already [CB12–15](sources/cb-main.md); it is repeated to fix the constants and all-real-scale quantifiers. Translation invariance, nonnegative correlations and the full summable source give
\[
 C_R=\sum_zG_c(z)\sum_x w_R(x)w_R(x+z).
 \tag{KR15}
\]
For |z|_infinity<=R, restrict x to the same cube. Then |x|_2^2<=3R^2 and |x+z|_2^2<=12R^2, so the product is at least e^{-15/2}. The cube contains (2 floor R+1)^3>=R^3 vertices. The elementary decreasing Gaussian integral comparison gives
\[
 N_R=\left(\sum_{n\in\mathbb Z}e^{-n^2/R^2}\right)^3
     \le(1+\sqrt{\pi}R)^3\le(1+\sqrt{\pi})^3R^3.
\]
Consequently
\[
 \Lambda_R\ge c_G\chi_{\lfloor R\rfloor},\qquad
 c_G=\frac{e^{-15/2}}{(1+\sqrt{\pi})^3}>0
 \quad\text{for every real }R\ge1.
 \tag{KR16}
\]
The accepted [SL5](sources/sl-main.md), at the exact scope verified in its [paired review](sources/sl-review.md), supplies a positive extended limsup of chi_n/n^{3/2}. This implies that chi_n is unbounded. Its nondecreasing character then implies divergence, so
\[
 \chi_n\longrightarrow\infty,\qquad
 \Lambda_R\longrightarrow\infty
 \quad\text{along all real }R\longrightarrow\infty.
 \tag{KR17}
\]
Only this divergence is used. A finite limsup, an all-scale lower bound of order R^{3/2}, Hardy absorption, a critical exponent and regular variation are not assumed or inferred.

## 5. Actual native variance and arbitrary selected graphs

Take two independent actual mu_c replicas and let D={x:sigma_x != sigma'_x}, with its ordinary law rho_0. Put Q_R=(sum_xw_R(x)sigma_x-sum_xw_R(x)sigma'_x)/2. The complete conditional-sector identification in [GS2 and GS7–11](sources/gs-main.md), checked in the complete [GS paired review](sources/gs-review.md), identifies the conditional signs on D with the canonical free model at strengths 2 beta_c. In particular
\[
 F_\infty(D)=
 \left\langle\left(\sum_{x\in D}w_R(x)s_x\right)^2
                    \right\rangle_{D,2\beta_c}^{\rm f},\qquad
 E_{\rho_0}F_\infty=E Q_R^2=C_R/2 .
 \tag{KR18}
\]
This is the actual free native state on the full induced disagreement graph, possibly infinite. It is not a formal interchange of conditioning and weak convergence. GS pays its full conditional-law construction, including both sectors; arbitrary doubled-coupling uniqueness is not a premise.

Let T_R be any measurable, possibly random, nearest-neighbor subgraph of Z^3. It may depend on D, on the original spins and on additional experiment data. Suppose its realized positive-edge graph belongs to C_{k_R}, where k_R>=0 is a deterministic finite integer for each R. Allow any specified measurable retained strengths 0<=J^{ret}_e<=2 beta_c, including the actual native choice J^{ret}_e=2 beta_c. Delete vertices outside D and retain precisely the chosen edges whose endpoints lie in D. Define
\[
 F_{T_R}(D)=
 \left\langle\left(\sum_{x\in D\cap V(T_R)}w_R(x)s_x\right)^2
                \right\rangle_{T_R[D],J^{ret}}^{\rm f}.
 \tag{KR19}
\]
All statements are pathwise in the realized graph and retained strengths. This notation evaluates a freshly specified free kernel on that graph. It does not identify the physical spin law conditioned on an adaptive graph-selection event with a free state.

The induced retained graph remains in C_{k_R}. Its countable-graph free kernel is measurable: each finite-source, finite-domain correlation is a finite continuous function of the realized strengths and edge/vertex indicators, and the nonnegative full source has the monotone free-exhaustion limit. At each fixed R its source tail is also deterministically bounded by sum_{x outside cutoff}w_R(x). Theorem 1 at d=3 and J_*=2 beta_c therefore gives
\[
 0\le F_{T_R}(D)
 \le S_3(c_{k_R})\sum_{x\in D\cap V(T_R)}w_R(x)^2
 \le L_\beta(k_R+1)^3 N_R,\qquad
 L_\beta=L(3,2\beta_c)<\infty .
 \tag{KR20}
\]
The c_k in Sections 5–7 always uses d=3,J_*=2 beta_c. This is uniform over spatial size, scale dependence, graph choice and its dependence on the underlying experiment.

Since the retained graph and strengths are bounded by the full induced D graph at actual native strength, finite positive-source GKS and the same fixed-source free limits yield F_{T_R}(D)<=F_infinity(D). The ordinary D marginal remains rho_0 when a graph selector is appended. Dividing KR20 by the unchanged original C_R gives
\[
 0\le\frac{E F_{T_R}}{C_R}
 \le\frac{S_3(c_{k_R})}{\Lambda_R}
 \le\frac{L_\beta(k_R+1)^3}{\Lambda_R}.
 \tag{KR21}
\]
If (k_R+1)^3/Lambda_R -> 0, then
\[
 \frac{E F_{T_R}}{C_R}\longrightarrow0,\qquad
 \frac{E(F_\infty-F_{T_R})}{C_R}\longrightarrow\frac12,\qquad
 \frac{E(F_\infty-F_{T_R})}{E F_\infty}\longrightarrow1 .
 \tag{KR22}
\]
These conclusions hold along all real R, uniformly over all admissible selection rules with the displayed deterministic rank bounds. Every fixed k is covered by KR17. Another explicitly sufficient growing-rank condition is
\[
 \frac{(k_R+1)^3}{\chi_{\lfloor R\rfloor}}\longrightarrow0,
 \tag{KR23}
\]
by KR16. No quantitative rate for chi has been inserted into that condition.

The pointwise KR20 holds under any law of the random inputs. The C_R/2 identity and the loss conclusions use the ordinary unweighted two-replica D marginal. A current-source bias, endpoint tilt or additional conditioning cannot be silently substituted into KR18. If only selected edges on a vertex set have bounded block rank, KR19 deletes the other induced edges. It is not the complete induced-domain variance on that vertex set unless its actual full induced graph itself satisfies the same rank condition.

For comparison, at original strengths at most beta_c a deterministic isolated free graph in C_{k_R} satisfies
\[
 \frac{\left\langle(\sum_{x\in T_R}w_R(x)s_x)^2
                               \right\rangle_{T_R,J}^{\rm f}}{C_R}
 \le\frac{L(3,\beta_c)(k_R+1)^3}{\Lambda_R}.
 \tag{KR24}
\]
This numerator is an isolated free-core variance, not the full-lattice marginal covariance restricted to its vertices.

## 6. Random rank and nonnegative family costs

The deterministic k_R in KR20 can be replaced pathwise by any measurable finite integer K_R that bounds all block ranks of the realized graph. Hence
\[
 E F_{T_R}\le L_\beta N_R\,E(K_R+1)^3.
 \tag{KR25}
\]
If this expected cubic rank cost is o(Lambda_R), the same ordinary-law loss conclusion follows. Infinite expected cost is permitted, but then the estimate may supply no useful upper bound.

More generally let h range over a finite or countable index set, with measurable coefficients a_h>=0, realized retained graphs T_{R,h}, and finite integer rank bounds K_{R,h}. Coefficients and graphs may depend on all the same data. Termwise KR20 and Tonelli give
\[
 E\sum_h a_hF_{T_{R,h}}
 \le L_\beta N_R\,
             E\sum_h a_h(K_{R,h}+1)^3 .
 \tag{KR26}
\]
No independence or deterministic total coefficient budget is used. Therefore an inequality E sum_h a_hF_{T_{R,h}} >= c C_R, with a fixed c>0, necessarily pays
\[
 E\sum_h a_h(K_{R,h}+1)^3
            \ge \frac{c}{L_\beta}\Lambda_R
            \longrightarrow\infty .
 \tag{KR27}
\]
The necessity concerns exactly this nonnegative sum of recomputed retained free variances. It does not bound cross-kernels, signed combinations, other graph observables or the full magnetic/native response.

## 7. Examples, gain over cacti and remaining route

A generalized theta graph consists of m internally vertex-disjoint simple u-v paths, with disjoint edge sets. For m>=2 its nontrivial block has
\[
 r=m-1.
 \tag{KR28}
\]
Indeed the edge count is the sum of the path lengths and the vertex count is that sum minus m plus 2. For m=1 it is a path and every block is a bridge. In a nearest-neighbor subgraph of Z^d, the distinct first edges force m<=2d. Thus graphs obtained by arbitrary articulation gluing of such theta blocks and bridges have block ranks at most 2d-1, even with no bound on the number or lengths of the blocks. KR21–22 therefore apply to these graphs in the critical cubic application. Their local covariance identities, if separately available, must still pay the vanishing isolated retained-mass baseline or the explicit family cost.

For a concrete non-cactus example in Z^3, take u=(0,0,0), v=(1,0,0), the edge uv, and the two three-edge paths through (0,1,0),(1,1,0) and through (0,-1,0),(1,-1,0). They form one block of rank 2; distinct cycles share uv. It belongs to C_2 and is outside the cactus class. Its arbitrary one-vertex gluings remain covered. Thus the new result treats some overlapping cycles and strictly extends the previous disjoint-cycle class.

The proof uses the actual rank of each block's even-edge space. No bound for all graphs of bounded treewidth, all graphs of bounded degree, or all two-terminal graphs is asserted. It does not control general blocks with rank growing faster than the stated cost criterion. It also does not assert that the actual disagreement graph has bounded block rank.

The research implication is specific: retaining a bounded amount of independent cycle structure per block cannot retain a positive fraction of the original full Gaussian variance by the displayed free-graph certificate. Increasing spatial size, the number of blocks, or randomizing one such graph does not remove that ceiling. A successful retained-variance family must supply the growing rank/weight cost of KR27 or use an observable outside that bound. The original problem still requires a positive macroscopic non-Gaussian input, a fixed exponent and normalization, all-real-mesh convergence to one field, and its full OS and conformal properties. None of those conclusions follows from this obstruction.

## 8. Sources, development and independent-review boundary

The [source ledger](source-ledger.md) and [source manifest](source-manifest.json) retain six exact canonical bodies at commit 6e8d611d948f763d39df4cc336813ea020f6e668: CB, GS and SL, with each complete paired report. The finite cycle-space path bound, finite-energy interpolation, articulation application, lattice norm estimate and rank-dependent cost in KR1–13 and KR20–28 were developed analytically here. CB owns the earlier cactus ceiling, the full-Gaussian comparison repeated in KR14–17 and the pattern of its ordinary native-law application. GS supplies the non-elementary full conditional-sector contract; SL supplies only the explicitly stated divergence consequence. The finite ferromagnetic GKS monotonicity used for free limits and positive-source subgraph comparison is the same standard finite input retained by those sources.

Root developed this entire new manuscript. Root's earlier CB authorship and GS coauthorship are disclosed source roles and supply no independent current vote. Complete reading of each paired report fixes the source's reviewed scope; it does not confer a review of this new extension or claim a fresh reading of all upstream receipts and primary ancestors. No literature-priority or all-repository absence assertion is made.

A fresh nonauthor must personally read and assess this entire frozen manuscript, its formation objects and the operative source bodies before adoption. Actual author reception must follow the completed review. No source or frozen previous manuscript is rewritten. Mathematical programs, code-based symbolic calculations, enumeration programs, scans, simulation and Actions were not used. Python is confined to uv run --no-project for text, file, JSON and cryptographic identity metadata. AGENTS2 contents were not read. The original target remains OPEN.
