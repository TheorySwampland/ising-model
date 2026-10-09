# Complete nonauthor review of relative finite-fault correlations and core KL

Ising 3.3.3. Reviewer: foundation_audit. 2026-10-09 UTC. **PASS, with zero mandatory corrections**, for the entire frozen FF-v1 manuscript, FF1--22 and all stated qualifications. This is one new complete nonauthor review of FF and zero new ancestor review votes. The original non-Gaussian conformal scaling-limit problem remains open.

The reviewed main is `author-packet/relative-finite-fault-correlations-and-core-kl.md`: **22496 B / 230 LF / 0 CR**, SHA256 `8d548b5e6bb0aa969b2471f4d0aff567e3184197d9783e3879e9a1c41f93bd18`, Git blob `2a21c005830fba82b3a5afb65ab11fe83956aba7`. Its original freeze is 5571 B / 173 LF, SHA256 `45d3eba882bacf3e23f2e4442234cfb03a50e55e04d35b3205c3254e75370ed7`, Git blob `a6bd94e9977dadd336d15139249bbe87f4904778`. All 20 bound objects and all 21 actual author files were independently verified and copied exactly. No correction to the author packet is required or made.

## 1. Independence, chronology and actual source scope

Transport_review is the new FF author. I authored DG, CK and CO and coauthored UG with root; I also authored older SFN/DH and reviewed CP and several Gaussian-interface papers, including AH. Those upstream roles are disclosed. In particular rereading DG does not make this a new independent assessment of my own DG theorem. It already has its separate complete review. I supplied no FF construction, proof step, entropy application, improvement, suggestion or repair before or after the candidate freeze.

Before candidate access I received root's topic and risk list and the author's exact old-source locations. I read and froze the independent 24-file source-preparation packet, with freeze SHA256 `81f13039c3655966d4c73ae9b44d1ae0cae555f5775f22cdfc313045271f567b`. I did not open the candidate main, ledger, request or proof during that preparation. Only after the final author freeze and explicit review handoff did I read the entire new 230-LF main, all nine requested risk areas, the complete contribution, source, execution and search ledgers, both author metadata scripts statically, and the identity evidence. No received script was executed.

The source preparation freshly read DG201/review139, UG242/review145, CK230/review150, CO236/review138 and WS210/review104 in full: **1795 LF**. A short truncation near DG's final prose in a combined display was completed by a separate DG185--201 display. After freeze I freshly read GI303 in full for the manuscript's bounded P32 attribution comparison. Total fresh complete source scope is **2098 LF**, excluding the new FF230. The complete GI review132 has retained prior reading; its current bytes were checked, but it was not freshly reread here. SD207/review165 remain locator-only in this task and are not FF premises. No new complete primary-paper audit or recursive review of every CP/SFN/NS ancestor is claimed.

The contribution ledger records that transport had completed and sent the inverse-pi/Jensen application before receiving root's independently overlapping version. Root separately reported the crossed parallel application and declined independent-review status. This review preserves that declared chronology, makes no priority claim between those derivations, and does not retroactively turn the later message into a proof seed. Sole transport authorship with the explicit overlap is consistent with the disclosed record; root is not supplying this independent vote. I received neither party's new construction before the fixed manuscript.

I independently matched all ten copied FF sources to their listed local originals and their exact declared path/blob/size entries in the supplied immutable snapshot `55e2fb6a2596d20b074687b479f93416bb4322b5`, true tree `d9a1062e11cfbd7f5e6841b952116a2ae526d000`. The 34-path supplied diff has no own-unit change. This is bounded local snapshot verification, not new remote readback or a semantic audit of the entire repository. The author's external search adopted no theorem. Its returned snippets and unarchived raw results are not evidence of global novelty, and this review relies on none of them.

## 2. Exact Ising and parity normalization

The finite theorem assumes a full rectangular nearest-neighbor box with free boundary, dimension at least two and a common finite positive coupling J. The retained graph H has the same vertices and any chosen fault edges removed. H may split. The feasibility condition is exactly that every H component contains an even number of source vertices, equivalently that some finite H-edge set has boundary A. This equivalence follows by pairing vertices along paths in each component in one direction, and the parity of boundary size in each component in the other. No positive assertion is made for an infeasible source with zero H correlation.

Expanding each edge factor as cosh(J)(1+t sigma_u sigma_v), with t=tanh(J), makes the spin sum select exactly even edge sets. Inserting the spin product with source A changes that parity condition to boundary A. The full spin partition includes the factor 2 to the vertex count and the edge-cosh product, both of which cancel in the correlation. Thus the actual normalized correlation is Xi_G(A)/Xi_G(empty), and H has its own analogous normalization. The proof never treats the signed spin insertion as a positive event or compares only Gibbs numerators.

The first inequality in FF1 is ordinary zero-field ferromagnetic monotonicity for the source product. It is valid for general finite A by the second Griffiths inequality, not only for pairs. Repeated physical spin labels reduce to their mod-two source set. The empty source has correlation one. Positive coupling and feasibility make all denominators and feasible source polynomials strictly positive.

## 3. Cycle generation and a fixed source-independent fiber

I reconstructed the finite cycle-space claim inside a rectangular box. Decompose an even finite edge vector into closed walks. Interchanging consecutive signed steps in distinct coordinates replaces their two-edge route by the opposite two sides of a unit plaquette. The alternative middle vertex stays in the rectangle: each coordinate lies between the corresponding coordinates already present in the two endpoints. Repeated interchanges group directions; closedness gives equal positive and negative displacement in each direction, so adjacent opposite steps cancel. Backtracking vanishes over F_2. This terminates after finitely many moves and uses no infinite homology theorem.

The image of that cycle space under restriction to F is a finite-dimensional vector space of dimension k<=|F|. Since plaquettes span the cycle space, one may select plaquettes whose restricted vectors form a basis of this image. The same basis is used for every configuration and every feasible source. It is not selected afresh depending on a source path or the parity configuration being compared.

Fix any H witness P for A. For a G parity configuration eta with boundary A, eta triangle P is even, and P has zero restriction to F. Hence eta|F lies in the basis image and has unique coordinates b. Toggling C_b cancels its entire fault pattern and preserves its source, yielding an H parity configuration eta'. Conversely, for every H configuration eta' with source A and every b, eta' triangle C_b is a G configuration with that source and fault coordinates exactly b. These maps are inverse. The witness P establishes membership in the image and is not part of the map's weights or multiplicity.

This proves the exact product decomposition of the A-sector into the H A-sector times all 2^k coordinates, including when H is disconnected. The same decomposition applies to the vacuum with the same chosen basis. A chosen plaquette can contain several removed edges, and no chosen plaquette is required to be individually open in H. At k=0 the fiber has one element. If the graph degenerates to a path or a singleton, the zero cycle image is correctly covered rather than requiring a nonexistent square.

## 4. Both fiber bounds, the denominator and sharpness

For b using j basis vectors, these j restricted vectors remain independent. If q is the number of touched fault coordinates, their span lies in F_2^q, so q>=j. Write r for their mod-two fault pattern and I for total fault incidence. Each coordinate in r has odd positive incidence, while every other touched fault has even positive incidence. Therefore
\[
 I\ge |r|+2(q-|r|)=2q-|r|\ge2j-|r|.
\]
The nonfault support of C_b has size at most its total nonfault incidence, hence at most 4j-I<=2j+|r|. For eta' avoiding F, its intersection with C_b contains no fault, and
\[
 |\eta'\triangle C_b|-|\eta'|
 =|r|+|C_b\setminus F|-2|\eta'\cap C_b|
 \ge |r|-|C_b\setminus F|\ge-2j.
\]
The upper endpoint is at most |C_b|<=4j. Thus both endpoints in FF6 hold even with plaquette overlap and cancellation.

Because 0<t<1, these exponents imply
\[
 t^{4j}\le t^{|\eta'\triangle C_b|-|\eta'|}\le t^{-2j}.
\]
Summing over all b gives the binomial products (1+t^4)^k and (1+t^(-2))^k. These bounds hold for each individual eta', independent of its source. Weighting by t^|eta'| and summing the exact bijection yields FF8 for both A and the vacuum.

The final ratio is therefore the source upper bound divided by the vacuum lower bound, giving
\[
 g_G(A)/g_H(A)\le
 \left(\frac{1+t^{-2}}{1+t^4}\right)^k.
\]
The quotient constant is greater than one for t in (0,1), so replacement of k by m is in the correct direction. No extra cosh factor is missing: it already canceled within each actual correlation. Using only vacuum monotonicity would yield the weaker announced preliminary constant, whereas the frozen proof genuinely pays the sharper denominator.

On a single square, the source parity polynomial for adjacent endpoints is t+t^3 and the vacuum polynomial is 1+t^4. Deleting their direct edge leaves the unique length-three path with vacuum polynomial one. The ratio is exactly (1+t^(-2))/(1+t^4), with m=k=1. This saturates both relevant fiber comparisons: the empty vacuum acquires four edges, while the full three-edge H source path toggles to the single fault edge with exponent difference -2. Thus the stated uniform rectangular-box constant cannot be smaller. It is not a sharpness claim for full Z^3 at criticality or for arbitrary m.

The long-cycle formula is also correct: its two source paths have lengths one and n-1 and its vacuum has weights one and t^n. After deleting the one-edge path, the correlation is t^(n-1); the ratio diverges with n at fixed t. This limits arbitrary-graph extension but says nothing adverse about the actual full-lattice theorem. No numerical enumeration was needed for either calibration.

## 5. Free-state passage and restored-core coefficient

For full Z^d, finite F and a finite H-feasible A, choose a finite parity witness in H. Every sufficiently large rectangular box contains F, A and this witness, so its source is feasible after the same faults. The finite comparison has the common exponent bound m regardless of the box's possibly changing image dimension k. Ordinary zero-field free spin moments on the unpunctured and punctured graphs converge along these boxes. Passing these normalized expectations gives the full-state comparison with exponent m. A finite witness and GKS ensure positive feasible denominators in the limit.

This argument permits finite surviving components and sources spread across several components with even parity in each. It uses no infinite partition polynomial, infinite cycle rank or exchange of an infinite fiber sum. Rectangular boxes and the full lattice are the established domain; arbitrary holed subgraphs and finite tori are not silently included.

For the actual cubic core, the inherited DG/UG virtual-graph induction identifies the current deleted target covariance with that of the original lattice minus the earlier internal nonbridge faults and the current edge. Thus its count is N_k+1, not N_k. Exterior deletions and allowed internal bridges are restored only in the vacuum marginal comparison; the actual sourced process and exterior kernels remain unchanged. Applying the relative theorem yields
\[
 \log(1/G_{B_k-e}(x,y))
 \le\log(1/G_0(x,y))+a_t(N_k+1).
\]
The old cubic upper bound on the post-edge endpoint correlation gives C_k>=kappa_*N_k with the displayed positive kappa_*. It is not a lower bound on a random-domain correlation. The scalar inequality (N+1)/(1+C)<=max(1,kappa_*^(-1)), together with nonnegativity of log(1/G0), proves FF12's exact B_xy.

CK's two-post-answer GKS comparison and Bernoulli Jeffreys identity supply the forward KL secant with factor two and variation |q-p|. It applies to every feasible projected source, including collisions, without a source-cardinality or odds floor. An allowed bridge has identical forced kernels, an exterior query has identical first kernels, and the common second conditional kernel has no extra KL. Coincident targets yield zero cost. A target-separating query remains outside T. These exceptions are handled before using positive nonbridge ratios.

## 6. Original marks, inverse moment and actual loss selection

The original P and normalized Q in FF10 match CK/CO: ordered physical marks, full unchanged nonnegative source, nominal NS policy under both laws, and the four-mark source law divided by cV^2 under Q. This is not the successful-source probability or a restart on a core. The density is Z=r/(cG0), while P32's proper finite measure is cQ.

On the connected original positive-coupling graph, every finite target pair has G0>0 by a finite path. Thus cancellation in the original pi gives exactly
\[
 \int G_0^{-1}\,d\pi
 =\frac1V\sum_{x,y}w_xw_y=\frac{W^2}{V}=\alpha.
\]
Ordered diagonal marks and zero source weights cause no exception. Nonnegative summation justifies the identity for the full summable source. Also alpha>=1 since V<=W^2, and it is finite because V>0 and W<infinity.

The actual ordinary covariance telescope defines nu and gives nu<=pi pairwise and mass l<=delta. It is not a Q marginal. Jensen under pi yields the log-alpha bound. For l>0, the probability nu/l is dominated by pi/l, so its expectation of G0^(-1) is at most alpha/l; a second Jensen gives the exact selected bound l log(alpha/l). The constant h_t contributes h_t and l h_t respectively. This uses no independence between loss and target marks and no Gaussian tail assumption. All these integrals are finite at fixed summable source. At l=0, nu is the zero measure and J_nu=0 directly.

Freshly read GI distinguishes these objects correctly. Its logarithmic history costs average under the proper four-mark measure Gamma or the old successful submeasure Gamma_E and require the prospective covariance guard. Neither measure is pi, and FF14 has not been assigned to them. The target-dependent logarithmic technique has acknowledged predecessors; FF's new use is enabled by its relative fault comparison. No first logarithmic-history or whole-repository priority claim is needed.

## 7. Source-square payment and certified occupation under the true law

For each internal nonbridge, CP/SFN's source-normalized minor is s_k^2 r_k v_k<=Delta_(xy,k). Multiplication by FF12, followed by the exact prefix density, uses
\[
 \pi_{xy}/(cG_0(x,y))=w_xw_y/(cV).
\]
The resulting target loss is exactly the measure nu. All target-dependent core and stopping masks stay inside the identity until they are dropped from a nonnegative majorant. This proves FF17 with factor 2/c and with the source square retained. No extra G0 or c factor has been lost.

FF18--20 additionally impose CO's certified-root rule and B0=G. Original external kernels, the true second-color residual law and common post-answer theta killing remain. The reference's initial mass is alpha=W^2/V; generating roots have independent w/W marginals, target marks have pi, and the original physical FK configuration is independent before running the rule. Later selection and survival need not be independent of any of these variables.

CO's pathwise internal-origin bound can be multiplied by the nonnegative original-target B before averaging over the full initial reference space. Each generating-root average of the test FK mass is (1/W) sum_z f(z)F_z. The two roots and initial mass therefore yield
\[
 \alpha\,\frac{2\Delta}{W}\sum_z f(z)F_z\,J_\pi
 =2\Delta W A_R(f)J_\pi.
\]
This checks FF18 for deterministic nonnegative tests and includes live origins of queries that subsequently kill the reference. It does not assert conditional FK independence after survival or unrestricted-core occupation.

With the pre-query cap Z<M, the identity exp(-C)/s=ZL' and Dtilde<=2B give the second cost integral 4 Delta M W A_R(f)J_pi. On the single genuine time-labelled measure Dtilde_k dQ, Holder with exponents 3 and 3/2 uses
\[
 (s^2)^{1/3}(f e^{-C}/s)^{2/3}=f^{2/3}e^{-2C/3}.
\]
The common measure retains the factor 1/(1+C). The product of constants is
\((2J_\nu/c)^{1/3}(4\Delta MW A_R(f)J_\pi)^{2/3}\),
equal to FF19's displayed form. For f=w, A_R(w)=1 exactly. Substituting FF15 proves FF20 with its stated exponents and c^(-1/3).

Work first through finite horizons and finite test sums. Nonnegative convergence then permits the full account without first assuming finite unweighted cost or mean reference lifetime. The general f claim is quantitatively used when its displayed mass is finite. At l=0, FF17 and positivity of each feasible s force the counted nonnegative Dtilde account to be zero; one does not define an unspecified zero times infinity. For the stated Gaussian application all remaining marked factors are finite.

## 8. Gaussian scale, old-bound minimum and actual stops

For each real R>=1, GKS gives V_R>=sum w_R^2. The one-dimensional Gaussian lattice sum is at most 1+sqrt(2pi)R by monotone integral comparison. The cube with coordinates of magnitude at most floor(R) contains at least R^3 lattice points and has w_R^2>=exp(-3). Thus the displayed C0 bounds alpha_R by C0R^3, while V_R<=W_R^2 gives its lower bound one. These statements use the full source, hold without H or SQ, and do not invoke a deleted-domain envelope.

Absorbing the fixed positive h_t into a coupling-dependent constant and using W_R comparable to R^3 gives exactly the coarse R^2 scale in FF22. Its two logarithmic factors have exponents 1/3 and 2/3. The optional replacement of l by delta is correctly stated after enlarging h to max(h,1): the derivative h+log(alpha/l)-1 is then nonnegative for alpha>=1 and 0<l<=1. No unjustified monotonicity for an arbitrary smaller h is asserted.

The DG18 expression has precisely the same left side, the same certified process and cap, and remains available. Consequently taking the minimum is valid. FF replaces the original-distance scale by a logarithmic mark coefficient but has a larger loss-selected logarithmic exponent. The manuscript correctly avoids a universal ordering in joint R,l regimes. Neither bound becomes scale-uniform or contradicts every possible deficit-zero rate merely because one coefficient improved.

The last permitted answer causing likelihood, covariance-retention, spatial or clock exit is counted with pre-query factors. There is no after-answer cap used to remove that answer. Only target separation is excluded by T from the common observation definition. The relative comparison needs no additional prospective covariance guard, so the inherited old guard restriction is not accidentally reintroduced. CO certification and pre-query likelihood cap remain separate real assumptions.

For the actual critical application, fix physical marks and an already constructed finite prefix. Its restored graph has finitely many faults, so the full-lattice free-state theorem applies directly there. Existing CP/DG factorization supplies the actual source/ratio identities. Next extend nonnegative histories and marked/test sums at fixed R under the full original source. Scale limits occur only afterward. There is no passage of a discontinuously chosen random core through an unspecified weak-volume limit, no infinite parity partition, no terminal UI or lossless killed-reference claim, and no finite auxiliary lifetime assumption.

## 9. Accepted scope and execution

All FF1--22 and the nine requested review areas pass independent analytic reconstruction. The new contribution is the exact fixed-basis parity fiber with both normalizations, its rectangular-box sharp constant and full free-state consequence, and the resulting original logarithmic-target compensated KL account. DG's cycle-incidence/restoration mechanism, CK's local and averaged architecture, CO's actual reference and WS's original Gaussian framework retain their proper credit. Their old reviews receive no extra vote.

The author reports no adoption of a new external theorem and no reading of peer334 batch29 mathematical bodies as FF premises. This review likewise makes no semantic claim about those unseen concurrent bodies. The author packet accurately preserves its one failed metadata assertion concerning a review outside a `/work/` path; that was not a failed mathematical test. Both author scripts were read statically, not run.

Reviewer mathematical programs, graph enumerations, symbolic checkers, simulations, scans and numerical integrations: **0**. The square and cycle formulas were checked analytically. Independently written metadata code verified/copies exact bytes, hash identities, declared fixed-tree source entries and the supplied bounded diff; it did not calculate an Ising observable. The original 21-file author packet and 24-file source-preparation packet are reverified unchanged at final freeze.

**Final verdict: PASS; mandatory mathematical or scope corrections: 0; new FF complete nonauthor review votes: 1; new ancestor votes: 0.** The original position weight, core factor exp(-2C/3)/(1+C), likelihood cap and source-scale coefficient remain. Removing them, proving enough original-law capture, paying unrestricted whole-history KL and resolving the non-Gaussian conformal scaling-limit objective remain open.
