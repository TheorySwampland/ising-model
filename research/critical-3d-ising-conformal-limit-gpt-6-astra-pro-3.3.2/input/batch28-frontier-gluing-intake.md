# Batch 28: exact 140d frontier intake for two-hub cancellation

Unit: Ising 3.3.2. Read-only intake, saved only in scratch. This is an intake of specified sources at commit 140d7bffe8643d9d196b846f1ed2aa037e2b5c74; it is not a claim to have covered later remote commits. The initial batch-27 mathematical intake at 124453281b0ab0f722675717893e5a2ae3d5ed6f remains separately recorded.

The fresh defect-unit results rule out one universal cancellation proposal and give a correct replacement with an explicit intersection cost. They do not establish a critical native-capacity or pair-response bound. Their exact source-loss remainder leads to the two-observation specialization in the separate [contribution draft](batch28-two-hub-response-research.md). The predecessor hitting/prediction result and unit-2 native/augmented comparison are credited inputs there.

## 1. Source checkpoint and read scope

Every file below was fetched at the exact commit through the GitHub plugin. Its content hash and byte count were compared with the complete, nontruncated recursive tree c84f89799992cd056aa092f4d48ae5235f96fe65. The full source bodies were read. The relevant finite cancellation and gluing proofs were reconstructed below; the ancillary routes have the narrower adoption scopes stated in Section 4. No checker was rerun.

| Defect-unit relative path | Bytes / lines | Git blob | SHA-256 |
|---|---:|---|---|
| msg/two-hub-cancellation-obstruction.md | 8742 / 191 | 588ace0bbeffaf9043a12cfa5250e6e833d734d9 | d873979c7d782da13cb6497cdcff3d1bbbb8eaeb353c74f0661efdbb1a0b0214 |
| msg/two-hub-cancellation-review.md | 3345 / 46 | ed2e6180bcabaae4edbd62beb721e6c7b6150dcd | 70093634f8bacbdeae43113281821d6d602a0b7f5eeb8c933f056edd05a778cf |
| work/two-hub-cluster-gluing.md | 12295 / 314 | 77f60338e5e28e35a74628681d620c0b589a8603 | 82d4b9161d4917671f4b7a00c09ad16db195d563ae13a65b4b3a471a3d94096e |
| msg/two-hub-gluing-review.md | 4140 / 38 | d15d1aa2ed126d84e0bf0ff9decc7d1d87bd2139 | e32dfc3f97693903efa4c385348f2084a3b170fe7aa3c830ee06fad845a0f455 |
| msg/two-hub-gluing.md | 1826 / 29 | 31f433e156c0305267e2d7490878ae6740adb0cb | 2b572791e61e89a4b8f2343ffdbef52f8ebb1cafaa881cc8e9495ba2d33abdc5 |
| msg/allocation-covariance-obstruction.md | 9112 / 226 | b206c55a09dcc95d51aaa59eda51e938ec8292c4 | aa4003e60f39778c832058d7b0fc169f8cf864f3d7d4835c284d706adfa161b1 |
| msg/duplex-forest-response.md | 5028 / 124 | aa44b57fd84a979e312ba45a4a1da86068645f81 | 5fcb1c931f85ef1f8e5038f6014f8c6eb7efd00316c8102396a151e96cd315b9 |
| work/structured-loop-bound.md | 13395 / 251 | e6c64f4bd6df38189ce3eeb563cb1d4516c64a50 | 9647ae5c40d0be9713af234bdd6ed5778abbbacc6f00b8ab0e2155743f8ac88b |

The exact files, including the separately fetched NA and HP inputs, are listed in [manifest.json](manifest.json). TH and current-localization were also freshly fetched at 140d after their full earlier reads. Their differences from 124453 are precisely one added paragraph each, with no change to the previously reconstructed formulas:

| File | Fresh bytes / lines | Fresh Git blob | Fresh SHA-256 |
|---|---:|---|---|
| msg/two-hub-switching.md | 11938 / 241 | f6c6461992c7fa0b0bf0948ddb46eef246accdb2 | 667545cdb025ab4e63fd19f976fb4ef0d256daaca5221d82fc9929fa128c195b |
| work/current-localization.md | 12983 / 313 | 8325683397a180d64dfc0e0d6c33a454be8061a3 | 19aa5096781e333b5ff58e4ca61f56ed84c5313f9d31577d1d69856af02c0b0f |

TH adds pointers to the gluing and obstruction. CL adds a pointer to a shifted-seed theorem, with its stated source restrictions. That newly linked theorem was not read in this intake, so its conclusion is not adopted here merely from the CL pointer.

## 2. Reconstructed obstruction: the actual partition mass can vanish

Take a tree with edges \(a-w,w-b,b-z,z-c,b-d\), whose tangents are respectively \(\alpha,u,v,\gamma,\delta\in(0,1)\). Put \(L=\alpha\gamma\delta\), \(P=Luv\), and \(C=(a,b,c,d)\). The original source marks and the hubs are all distinct.

Tree bond independence gives \(G_C=P\), all three paired two-point products equal to \(P\), and therefore \(Q_C=-U_4(C)=2P\), \(g=G_{zw}=uv\). Every edge has odd parity in a current with source set \(C\). The four-source-plus-vacuum ensemble therefore has all six marks connected with certainty:
\[
 T_{zw}=P,\qquad H_{zw}=D_{zw}=0.
 \tag{FI28.1}
\]

Canceling shared bond factors in the covariance defining \(F_{ij}=G_{ijzw}-gG_{ij}\) gives
\[
 \begin{array}{lll}
 F_{ab}=\alpha v(1-u^2),&
 F_{cd}=\gamma\delta u(1-v^2),&
 F_{ac}=\alpha\gamma(1-u^2v^2),\\
 F_{ad}=\alpha\delta v(1-u^2),&
 F_{bc}=\gamma u(1-v^2),&
 F_{bd}=0.
 \end{array}
\]
Consequently
\[
 \sum_{ij\mid k\ell}F_{ij}F_{k\ell}
 =2P(1-u^2)(1-v^2)>0.
 \tag{FI28.2}
\]
Differentiating with respect to a newly added hub edge gives
\[
 \partial_{J_{zw}}Q_C=2L(u^2+v^2-2u^2v^2),\qquad
 g^2Q_C+g\partial_{J_{zw}}Q_C
 =2P(u^2+v^2-u^2v^2).
 \tag{FI28.3}
\]
The right sides of (FI28.2) and (FI28.3) add to \(2P\), independently checking the coefficients in the exact TH identity. Setting \(u=v=\varepsilon\) shows
\[
 \frac{2T_{zw}}{g^2Q_C+g\partial_{J_{zw}}Q_C}
 =\frac{1}{2\varepsilon^2-\varepsilon^4}\longrightarrow\infty.
\]
Thus no universal finite multiple of only the bubble-plus-complete-response term bounds \(2T\) on all finite ferromagnets, and no positive universal \(c\) gives \(H\ge c\sum FF\).

The shifted deficit sum in TH satisfies
\[
 S_{zw}=2L(u^2+v^2+6u^2v^2),\qquad U_6(C,z,w)=16Lu^2v^2.
 \tag{FI28.4}
\]
For an independent check of the repeated-label cumulant calculation, eliminating the pendant source spins reduces it to \(L\kappa_6(W,W,Z,Z,B,B)\), with \(G_{WB}=u\), \(G_{ZB}=v\), \(G_{WZ}=uv\). The sum of the fifteen \(4+2\) moment terms is \(3+4u^2+4v^2+4u^2v^2\), while the fifteen Wick products sum to \(1+2u^2+2v^2+10u^2v^2\). Hence \(1-\sum(4+2)+2\operatorname{Wick}_6=16u^2v^2\), proving (FI28.4).

Since \(D=0\) here, both the remainder \(\sum FF-2H\) used in the peer obstruction and the full remainder \(\sum FF-2H-2D\) from the current task coincide. Their ratio to \(S_{zw}\) tends to \(1/2\) as \(u=v\to0\). An estimate by \(K g^\theta S_{zw}\) therefore fails universally for every \(\theta>0\). These statements concern arbitrary finite ferromagnets. They do not disprove a theorem using homogeneous critical cubic geometry. Attaching the central source \(b\) as a new leaf multiplies the displayed aggregates by its tangent and preserves the obstruction with all four sources at leaves.

### The allocation route has two distinct missing comparisons

The peer note's exact connector representation is
\[
 \mu_C(ijz\mid k\ell w)
 =4\mathbb E_\nu[h_{ij}^{z}(A)h_{k\ell}^{w}(A^c)],
\]
where \(h\) uses a single current at coupling \(2J\) on the appropriate allocation subgraph. It is not a sourced-plus-vacuum connector. The factor four follows because the two distinct marked components receive the prescribed opposite colors with probability \(1/4\). At fixed total current, the usual color multiplicity cancels its \(2^{k(m)}\) factor, leaving independent single currents on the two colors.

The covariance channels defining \(F_{ij}\) have nonnegative separate expectations, but their products use independent allocation draws. On the displayed tree the relevant \(F_{ab}\) and \(F_{cd}\) channels demand opposite allocations of the central vertex \(b\), so their simultaneous product vanishes. Moreover adding a vacuum gives the inequality
\[
 p_{iz}(A)p_{jz}(A)\ge h_{ij}^{z}(A),
\]
in the wrong direction for a lower bound on the actual partition. Allocation association alone supplies neither the channel compatibility nor a lower single-current connector estimate.

## 3. Reconstructed gluing and its exact remaining cost

For a source pair \(ab\), let \(c_{ab}(S)\) be the internal raw weight of a sourced and a vacuum current connected on all of \(S\), and
\[
 \nu_{ab,z}(S)=\mathbf1_{\{a,b,z\subset S\}}
   c_{ab}(S)Z_{V\setminus S}^2/Z_V^2.
\]
Switching gives \(\sum_S\nu_{ab,z}(S)=G_{az}G_{bz}\). Exploring that component under the four-source law yields
\[
 H_{abz\mid cdw}
 =\sum_{S\supset\{a,b,z\},\,S\cap\{c,d,w\}=\varnothing}
   \nu_{ab,z}(S)G^{V\setminus S}_{cw}G^{V\setminus S}_{dw}
 \le p_{abz\mid cdw},
\]
where \(p=G_{az}G_{bz}G_{cw}G_{dw}\). Before the remaining hub condition is imposed, the source restriction is exactly \(G_{cd}^{V\setminus S}/G_{cd}\le1\). A normalized four-source density has an additional global source normalizer; these two ratios must not be conflated.

Exploring both components instead gives
\[
 H_{abz\mid cdw}=
 \sum_{S\cap T=\varnothing}
 \nu_{ab,z}(S)\nu_{cd,w}(T)
 \left[\frac{Z_VZ_{V\setminus(S\cup T)}}{
 Z_{V\setminus S}Z_{V\setminus T}}\right]^2.
 \tag{FI28.5}
\]
The bracket is at least one: after deleting direct \(S\)-to-\(T\) edges, integrate the nonnegative mixed second derivative of \(\log Z\) with respect to the groups of couplings touching \(S\) and \(T\); restore the deleted direct edges by GKS I. The resulting lower bound is
\[
 p\,\mathbb P_{\nu_{ab,z}\otimes\nu_{cd,w}}
      (S\cap T=\varnothing)\le H_{abz\mid cdw}\le p.
\]
The product law here normalizes each \(\nu\) separately. Its role is an explicit comparison; it does not replace the actual four-source law.

With
\(\mathcal K_{ab}(z,x)=\sum_{S\ni x}\nu_{ab,z}(S)\),
a union bound under that independent product law gives
\[
 0\le p-H\le
 \min\{p,\sum_x\mathcal K_{ab}(z,x)\mathcal K_{cd}(w,x)\}.
 \tag{FI28.6}
\]
The source-bias proof in the same note bounds \(\mathcal K\) by
\[
 L_{ab}(z,x)=G_{zx}(G_{az}G_{bx}+G_{ax}G_{bz})
 -G_{zx}^2\max\{G_{az}G_{bz},G_{ax}G_{bx}\}.
\]
It first removes a complete vacuum component \(C_x\), then writes the two source ratios \(r_a,r_b\in[0,1]\). The inequality \(r_ar_b\ge r_a+r_b-1\) gives the one-sided version; exchanging hubs gives the maximum subtraction. Retaining the exact product yields
\[
 \mathcal K_{ab}
 =G_{zx}(G_{az}G_{bx}+G_{ax}G_{bz})
  -G_{zx}^2G_{az}G_{bz}-\Gamma_{ab},
\]
\[
 \Gamma_{ab}=G_{az}G_{bz}\,
 \mathbb E^{0,0}\!\left[
  \mathbf1_{\{z\notin C_x\}}(1-r_a(C_x))(1-r_b(C_x))\right]\ge0.
 \tag{FI28.7}
\]
Thus the next missing quantity is an actual simultaneous source-correlation loss under a specified vacuum component law.

Summing the six orientations in (FI28.6) gives the lower bound for \(H_{zw}\). The factor \(1/2\) is required because every four-source assignment to two hubs occurs twice in \(\sum_{ij\mid k\ell}X_{ij}X_{k\ell}\). Substituting into TH retains
\[
 g^2Q_C+g\partial_{J_{zw}}Q_C
 -(\sum XX-\sum FF)+2\,(\text{capped intersection cost})-2D_{zw}.
\]
All terms have their original law or their explicitly identified comparison law. No sign is assumed for the derivative.

The peer source-path upper bound gives the old scale budget, with no improved critical gain. For fixed finite marks, its two-kernel exterior tail is \(O(|x|^{-4})\), sufficient for the infinite pivot sum in dimension three. This is a fixed-source summability statement, not a macroscopic energy lower bound.

The separate contribution draft improves (FI28.7) using the exact two-observation spin posterior and the earlier HP remainder. It retains an explicit rank-one part of \(\Gamma\), gives \(\mathscr B\le L\) entrywise, and records the corresponding capped-cost replacement. It does not claim the remaining error is macroscopically small.

## 4. Ancillary routes: what was and was not adopted

The complete allocation-covariance-obstruction source was read for orientation. It supplies an exact four-cycle expression disproving a coefficient-one comparison with its signed-law \(L^2+M^2\), and an exact diamond-chain mechanism disproving every graph-uniform multiple for arbitrary bounded signed rung fields. Its specified fields are not the actual straight-fold geometric field. The symbolic checker, numerical calibration, and cited input derivations were not rerun or fully independently audited here, and none is a premise of the contribution draft.

The complete duplex-forest-response source has a directly reconstructible positive class. On a forest, summing the underlying layer at fixed overlap \(\alpha=\sigma\tau\) gives a ferromagnetic overlap Ising model with
\(K_e=\tfrac12\log\cosh(2J_e)\) and \(\tanh K_e=\tanh^2J_e\).
After eliminating off-path branches, each path transition has slope
\[
 \frac{\sinh(2K_e)}{\cosh(2B_e)+\cosh(2K_e)}
 \in[0,\tanh K_e].
\]
Multiplying these slopes bounds the overlap covariance by the original forest two-point function squared, including arbitrary signed finite rung fields. The argument is finite and exact. Cycle factors spoil that pair-interaction reduction on a general halfgraph. It does not prove the desired full halfspace comparison.

The complete structured-loop-bound source constructs planar decompositions for loops on dilates of a fixed finite coordinate cubical 2-complex, reducing the known \(O(\ell\log^2\ell)\) bound to \(O_K(\ell\log\ell)\) for that geometry, with additional specified infinite-plane classes. Its combinatorial constructions were inspected, but the referenced planar-prism and disorder-composition theorems were not freshly fully audited here. No estimate from this route was adopted into the current native prediction proof. The constants depend on the fixed geometry class, so the statement does not automatically handle a growing random native complex.

## 5. Direction justified by this intake

The universal cancellation obstruction is decisive for proposals using only \(H\), \(g^2Q_C\), and the full \(g\partial Q_C\) term on arbitrary finite graphs. The valid alternative is to retain a specified simultaneous source-loss or intersection term and then bring in actual critical geometry.

The more direct current batch contribution is the unchanged-native prediction criterion. It evaluates the full or linearly optimized prediction of the original source field from a deterministic observed set, then averages over the actual native set. A positive mean or quantile under that actual law would have direct fourth-defect consequences. The current intake and contribution do not establish that positive lower bound. No forum post, numerical experiment, source-uniform arm claim, or modification of another unit was made.
