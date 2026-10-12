# Complete independent review: one theta-core cross coefficient

Unit **Ising 3.3.6**. Reviewer **/root/peer_survey_recent**. Date **2026-10-12 UTC**. Author **/root/peer_survey_early**; development direction **/root**.

## Verdict and exact scope

**PASS within the manuscript's stated finite scope. Mandatory corrections: 0. Blocking objections: 0. Unresolved objections to the stated proof: 0. Reviewer proof repairs: 0.**

This verdict covers the complete frozen **one-cross-coefficient.md**, all **TH1–TH19**, every intervening proof and the source, role and boundary statements. The reviewer independently reconstructed the finite original moments, native levels, pointwise sign, exact covariance decomposition, all three actual overlap probabilities and the selected source coefficient. No author file or proof was repaired during review.

The proved object is the single coefficient
\[
 \operatorname{Cov}_{\mu_J^{\otimes2}}
 \left(K_{ub},
   \sigma_{\{v,b\}}\sigma'_{\{u,v\}}\right)>0
 \qquad(0<J<\infty)
\]
on the specified six-vertex, seven-edge free zero-field graph with uniform original strength J. The strict rational lower bound, exact positive decomposition and two-root source consequence are accepted. This verdict grants no complete theta property P, arbitrary-exterior comparison, critical infinite-pair statement, Gaussian retention fraction, Binder lower bound or conformal limit.

## RT1. Frozen identity, complete reading and independence

| Author object in theta-core-investigation/ | LF / bytes | SHA256 |
|---|---:|---|
| one-cross-coefficient.md | 224 / 12560 | 4524d73b2e4dad882fbcfd91a01ae41d1ce59d2170f6d86b5ecf6f6a0f0f36f5 |
| source-ledger.md | 37 / 8264 | ddff605bebc7334cb8116de347b598641c18a2bddddaea6cba2aa67c5221ccd3 |
| source-manifest.json | 167 / 8727 | ef4bf05759414c66f8bc30d5a58960bba8cdad04411437d8c32ff621375e6c38 |
| author-freeze.json | 133 / 5278 | ff140d64a4afa37caef6c996738a9f1ba40302b97f82d08c48db4ff1eda610a9 |

All four files were freshly read in full without remaining truncation. Their byte, LF, CR, SHA256 and computed Git-blob identities match the task, author manifest and freeze. All have zero CR bytes. The freeze is dated **2026-10-12 11:33:49 UTC**. Its eight internal bindings to the first three author objects and five source copies were independently checked.

The reviewer previously authored GS, independently reviewed BG and developed the separate general-cycle GC manuscript with root. Those roles are disclosed. The reviewer had not seen an unfrozen TH candidate, selected formula, proposed repair or proof before this exact TH task. GC concerns a simple cycle and does not supply the present shared-edge theta proof. Familiarity with finite duplication or the earlier equal-character identity does not amount to participation in TH's selected threshold argument or event-probability derivation.

Root supplied the TH topology and bounded objective; early developed its new proof. They are development contributors, not independent TH reviewers. This is a new nonauthor review of TH alone. The existing BG review, written by this same reviewer, is retained as historical context and is not counted as an additional TH argument or new BG vote.

The author record describes a first-use definition of S added before freezing. The current body explicitly defines S and is coherent. The reviewer did not inspect or claim an exact diff against the earlier, unfrozen working body; that historical hash is not a second reviewed manuscript.

## RT2. Exact retained sources and reading limits

The five retained context files total **1042 LF / 88695 bytes**. Every copy matches its declared original byte-for-byte and matches all manifest fields. Both paths of each pair were independently hashed. These five pairs and the four author inputs give **14 distinct pre-existing path-bearing files checked for this review**. The receipt records all identities.

| Context copy in theta-core-investigation/sources/ | SHA256 | Actual personal reading and role |
|---|---|---|
| bg-main.md | 49f2b657fe015caacd0cb6c80baca8ff2fc246480aa5bfef11f4788eea69879e | Complete 365-LF reading and independent reconstruction in the preceding BG review, carried at identical bytes. Fresh TH reading of LF145–285 covers the incidence-tree structure, BG14–22 and the adjacent exterior-normalizer context. No duplicate fresh complete reading is claimed. |
| bg-source-ledger.md | 32de28fcf939124851fd8451312aedbb980120b68182fa3bf1b8cc239213cba4 | Complete prior reading plus a fresh complete 42-LF reading during this TH review. Source depths, finite/infinite distinctions and historical reviewer-pending language were read as provenance. |
| bg-independent-review.md | 66309d596cbc22434c1fbff33592ab2fec12553518ca3323027810561ba0901d | The reviewer's own complete 202-LF authored and read-back report at these exact bytes. Its complete earlier reading is carried; no additional BG review vote or new complete TH reread is claimed. |
| bg-review-receipt.json | 8b80749c2601a7586bb3ef6548b7f7497f092cb2a99840b72fd349a352c08688 | The reviewer's own complete 416-LF authored and read-back receipt at identical bytes. Its source/role record is carried. The earlier ancestor checks described there were not rerun as a new TH ancestor audit. |
| bg-author-review-acceptance.md | b6397542dd12676560cd231923676b07267b2553661f6f509c0a9f85f7106f00 | Fresh complete 17-LF reading in this TH review, including its accepted scope, exact report/receipt bindings, prior roles and preservation statements. |

These are exact accepted **local** origins. No fresh remote fetch or later repository pin is claimed. The original SQ review's two CR bytes and separate publication copy are earlier provenance described inside the BG records; no such source was changed for TH and no new SQ vote is inferred.

The TH proof uses no necessary external theorem beyond elementary finite identities that it proves. In particular, the optional finite-GKS sentence in Section 2 is fully replaceable by the native-value derivation actually supplied in Section 4. The [Lebowitz 1974 paper](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf) is classical method attribution here. The reviewer previously personally read the complete returned Rutgers renderer LF0–201 during the WB source-preparation task. That carried reading had damaged glyphs and no PDF-byte or page-image inspection; no fresh TH retrieval or new audit of every typeset primary index is claimed. No damaged renderer formula is needed to complete TH.

BG's accepted theorem requires blocks attached along an incidence tree, with no two blocks sharing two vertices. The displayed theta graph consists of squares sharing u and v and the physical edge uv, so the proposed two-square decomposition fails that hypothesis. The shared-edge observation is correct. Neither BG, the full SQ theorem nor the infinite conditional-state part of GS is a TH premise.

## RT3. The graph and original partition function — TH1–TH2

The coordinate realization is the induced nearest-neighbor graph on two rows and three columns. It has six vertices and the seven stated edges, with terminal paths uv, u-a-b-v and u-c-d-v of lengths 1, 3 and 3. The roots u,b are at graph distance two and have no direct edge.

In the zero-field high-temperature expansion every surviving edge selection has even boundary. Internal degree-two parity forces each long terminal path to be selected as a whole or not selected. The terminal parity then leaves the empty selection, the two four-edge cycles and the six-edge outer cycle. Their weights are exactly
\[
 1,\quad r^4,\quad r^4,\quad r^6.
\]
The overall factor is \(2^6(\cosh J)^7\), so the original raw partition function is exactly TH2. The original replica law therefore has denominator \({\cal Z}(J)^2\). There is no hidden native partition function in that definition.

The physical relation \(r=\tanh J\), \(t=2r/(1+r^2)=\tanh(2J)\) is retained everywhere. A finite positive J means \(0<r,t<1\); J=0 is admitted separately. No independent choice of r and t is used in a sign argument.

## RT4. Conditional native law and covariance identity — TH3–TH6

Fixing the overlap \(\eta\) is the same as fixing D on this finite core. Since \(\sigma'_x=\eta_x\sigma_x\), the pair Boltzmann weight becomes
\[
 \exp\!\left\{J\sum_{xy\in E}
           \sigma_x\sigma_y(1+\eta_x\eta_y)\right\}.
\]
Edges across the two fixed sectors have zero conditional interaction, and retained internal edges have strength 2J. This is the exact finite conditional law, with independent free zero-field sector spins. It does not delete an edge from the original pair law before conditioning and does not change the distribution of D.

If the root colors differ, the conditional product mean is zero by sector spin-flip symmetry. If they agree, it is the indicated native correlation. This proves \(E(\sigma_u\sigma_b\mid D)=K\) and \(EK=g_{ub}\).

The selected character identity is exact:
\[
 \sigma_v\sigma_b\sigma'_u\sigma'_v
   =\eta_u\eta_v\sigma_u\sigma_b .
\]
Thus \(E(Y\mid D)=\eta_u\eta_vK\). Original replica independence separately gives \(EY=g_{vb}g_{uv}\), with both factors from the free original-J law. Combining the two proves \(E(\eta_u\eta_vK)=g_{vb}g_{uv}\).

Finally,
\[
 \operatorname{Cov}(K,Y)
 =E(\eta_u\eta_vK^2)-g_{ub}g_{vb}g_{uv}.
\]
Adding and subtracting \(t^2E(\eta_u\eta_vK)\) gives TH6 with the stated **plus** sign in its second term. No association inequality or reweighting of the overlap law has been inserted.

## RT5. Complete root-sector cases and pointwise sign — TH7, TH11–TH13

If the root colors differ, K=0. Suppose they agree. When v has the opposite color, its removal from the root sector cuts both uv and bv. A connection from u to b exists exactly when a is present in that sector. The connection is then the two-edge path u-a-b. The surviving right-path vertices are branches attached only at u, or disconnected pieces, and have no effect on its free zero-field correlation. Therefore K is exactly 0 or \(t^2\), and the signed residual in TH7 is zero.

When u,v,b share their color, the path u-v-b is present. The remaining possibilities are characterized by whether a is in that color and whether both c,d are in it:

| a present | c,d both present | Root-sector structure after summing free branches | K |
|---|---|---|---|
| no | no | Two-edge path u-v-b | \(t^2\) |
| yes | no | Left square, with only free branches attached | \(\kappa_4\) |
| no | yes | Right square plus the leaf b at v | \(\kappa_5\) |
| yes | yes | Full theta core | \(\kappa_6\) |

This covers every relevant overlap pattern, including either singly present right-path vertex. It does not invoke a monotonicity theorem for the random domain law.

The free square opposite-pair formula gives \(\kappa_4=2t^2/(1+t^4)\). Multiplying the right-square adjacent correlation \((t+t^3)/(1+t^4)\) by the leaf factor t gives \(\kappa_5=t^2(1+t^2)/(1+t^4)\). The original parity formula for ub, applied with the actual native parameter t, gives \(\kappa_6=t^2(2+t^2+t^4)/z(t)\). These are precisely TH12.

Subtracting \(t^2\) gives all three factorizations TH13. Their denominators are positive and their numerators nonnegative on \(0\le t<1\). Hence the signed residual \(\eta_u\eta_vK(K-t^2)\) is pointwise nonnegative. The optional appeal to finite GKS is unnecessary.

The events \(I_L\setminus I_S\), \(I_M\setminus I_S\), \(I_S\) are the three nontrivial residual levels just identified. They are disjoint because \(L\cup M=S\), the sets share root vertices, and \(I_L\cap I_M=I_S\). On each event \(\eta_u\eta_v=+1\). This verifies the exact event decomposition used in TH14, not merely an inequality between unspecified moment parameters.

## RT6. Original marked moments and strict threshold — TH8–TH10

For uv, terminal odd parity requires exactly one of the three complete terminal paths or all three. The numerator is \(r+2r^3+r^7\).

For ub or vb, let x be the common indicator of ua and ab and let \(z_0\) be the common indicator of the three right-path edges. The b parity equation forces the bv indicator to be \(1-x\). The uv indicator is \(1-x+z_0\) modulo two for source ub, and \(x+z_0\) modulo two for source vb. These parity equations give the complete respective numerators
\[
 2r^2+r^4+r^6,\qquad r+r^3+2r^5.
\]
All three original moment formulas use the same denominator \(z(r)=1+2r^4+r^6\), proving TH8.

With \(s=r^2\), the threshold numerator is
\[
 4z(r)-(1+r^2)^2(2+r^2+r^4)
  =2-5s+3s^2+s^3-s^4
  =(1-s)^3(2+s).
\]
This manual polynomial multiplication verifies TH9 exactly. In particular, \(t^2-g_{ub}>0\) for \(0<r<1\); both original edge correlations in its product are also strictly positive. Multiplying the three displayed factors gives the r-power, both correlation polynomials and the denominator \((1+r^2)^2z(r)^3\) in TH10.

The \(z(r)^3\) in the final covariance lower bound comes from the product of three original normalized moments. It is compatible with, and does not replace, the pair-law probability denominator \({\cal Z}(J)^2\).

At J=0 all native off-diagonal correlations vanish, so K and the covariance are zero. The displayed lower expression also vanishes. No singular division by r or t is needed at this endpoint. Strict positivity is claimed only for finite \(J>0\); no zero-temperature or infinite-volume theorem is inferred.

## RT7. Full positive decomposition and event positivity — TH14–TH15

Averaging RT5's exact residual levels and adding the second term of TH6 gives TH14 with no missing factors:
\[
 (t^2-g_{ub})g_{vb}g_{uv}
 +\kappa_4(\kappa_4-t^2)(p_4-p_6)
 +\kappa_5(\kappa_5-t^2)(p_5-p_6)
 +\kappa_6(\kappa_6-t^2)p_6 .
\]
The differences are probabilities of the nested actual events, so their nonnegativity is paid without treating \(p_4,p_5,p_6\) as independent parameters. At every finite J the original pair law gives positive probability to every overlap pattern; the events and their proper differences used here are genuine nonempty events. The strict lower bound already follows from the first term and does not require a separate uniform lower bound on any event probability.

For nonempty V, all-equal overlaps mean either equal or opposite replica restrictions. These possibilities are disjoint. Original spin-flip symmetry implies that their probabilities agree, and replica independence gives
\[
 P(I_V)=
 \sum_{\xi}\mu_V(\xi)^2+
 \sum_{\xi}\mu_V(\xi)\mu_V(-\xi)
 =2\sum_{\xi}\mu_V(\xi)^2 .
\]
This proves the factor **2** in TH15. It is an original-marginal collision probability, not a conditional native-sector partition ratio.

## RT8. Explicit marginal normalizers and collision probabilities — TH16–TH18

Eliminating c,d from the original right chain yields exactly
\(4(\cosh J)^3(1+r^3\sigma_u\sigma_v)\).
The omitted factor is independent of the retained L spins. The retained weight \(W_L\) in the main therefore has normalizer
\[
 Z_L=2^4(\cosh J)^4z(r).
\]
After squaring \(W_L\), the required native-square sums are
\(2^4(\cosh 2J)^4(1+t^4)\) and
\(2^4(\cosh 2J)^4(t+t^3)\).
The multiplier square is \(1+r^6+2r^3\sigma_u\sigma_v\). Combining these with \(2/Z_L^2\) gives exactly TH16's factor
\((1+r^2)^4/[8z(r)^2]\) and its complete bracket.

Eliminating a from u-a-b yields
\(2(\cosh J)^2(1+r^2\sigma_u\sigma_b)\).
The five-edge base graph on M is a right square with a leaf b. Its original retained normalizer is
\[
 Z_M=2^5(\cosh J)^5z(r).
\]
The native even-edge sum is \(1+t^4\), and its ub numerator is \(t^2+t^4\). Squaring the multiplier gives \(1+r^4+2r^2\sigma_u\sigma_b\). The factor \(2/Z_M^2\) therefore gives precisely TH17's
\((1+r^2)^5/[16z(r)^2]\) and its displayed bracket.

For the full core the collision numerator is \(2{\cal Z}(2J)\) and the denominator is \({\cal Z}(J)^2\). Substituting TH2 leaves
\[
 \frac{(1+r^2)^7z(t)}{32z(r)^2},
\]
which is TH18. The factor
\(\cosh(2J)/\cosh^2J=1+r^2\)
has the correct power in all three probabilities.

As an exact zero-coupling check, these formulas give \(p_4=1/8\), \(p_5=1/16\), \(p_6=1/32\), equal to \(2^{1-|V|}\) for independent fair overlap signs on the corresponding nonempty vertex sets. This check is analytic; no mathematical program or configuration sampling was used.

## RT9. The selected source coefficient and all remaining boundaries — TH19

The diagonal native terms are \(k_{xx}(D)=\mathbf1_{\{x\in D\}}\). Flipping either entire original replica preserves its zero-field law and the even-even test Y, while exchanging D and its complement. Thus the two diagonal expectations with Y are equal and sum to EY, and each diagonal covariance is zero.

The same symmetry equates the covariances of \(k_{ub}(D)\) and \(k_{ub}(D^c)\) with Y. Their sum is \(\operatorname{Cov}(K,Y)\), so each is exactly one half of it. Multiplying by the cross coefficient \(2w_uw_b\) in the native variance functional gives
\[
 \operatorname{Cov}(F,Y)
   =w_uw_b\operatorname{Cov}(K,Y).
\]
There is no extra factor two and no omitted diagonal term. The result is nonnegative for the stated nonnegative weights and strictly positive when both are positive and \(0<J<\infty\).

Only this specified source support and this specified character pair are proved. An actual arbitrary exterior has many even-even terms, and the selected positive coefficient does not settle the entire weighted sum. Likewise the free finite theta pair law is not the restriction of the critical infinite pair law. Nothing here establishes a scale-dependent retained fraction or positive magnetic/Binder amount. The main and metadata keep these boundaries consistently.

The exact identities do not depend on BG's block gluing, the unreviewed general-cycle assertions or an uncolored-blue candidate. No source law was silently replaced by FK, a current endpoint measure, a root-conditioned disagreement law or an ordered family of exteriors.

## RT10. Execution, preservation and final review disposition

All mathematical checking was analytic and manual. No mathematical program, symbolic checker, configuration-enumeration program, parameter scan, simulation, fit, Actions job or old checker was run. uv Python was used only for file bytes, equality, counts, SHA256, computed Git blobs and JSON metadata.

Only the new theta-core-review/ checkpoint, report and receipt are written. All four frozen TH inputs, all five source copies, their five origins, GC's separate freeze, other earlier proofs and reviews, repository, other units and Forum remain unchanged. AGENTS2 was not read.

The complete new report and receipt are read back before final delivery, and all bound identities are checked again. The earlier checkpoint is preserved with its provisional status rather than rewritten as a verdict.

**Final disposition: PASS for the exact frozen TH1–TH19 manuscript, with 0 mandatory corrections, 0 blockers, 0 unresolved objections to its claimed result and 0 reviewer proof repairs.** This is one complete independent review of the bounded finite coefficient result. The unrestricted theta comparison and the original non-Gaussian conformal scaling-limit objective remain **OPEN**.

