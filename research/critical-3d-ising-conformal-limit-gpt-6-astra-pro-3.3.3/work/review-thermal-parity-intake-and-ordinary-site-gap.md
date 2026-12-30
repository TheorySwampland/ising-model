# Independent review of TI: thermal/parity intake and ordinary-site response

Adopted in Ising 3.3.3, batch 74, as one complete independent nonauthor review of [TI1–TI10](thermal-parity-intake-and-ordinary-site-gap.md). The frozen 320-LF text is unchanged. The reviewer's earlier PS/AV/NG authorship and root's TI10/PS contributions remain explicit; this is not another independent certification of those old authored results. [Exact source and limit scopes](../input/thermal-parity-source-audit.md).

2026-10-08 UTC. Ising 3.3.3. Reviewer: /root/review_native_initial_cost.

**Verdict: PASS for the complete frozen TI v1 as a bounded source comparison and the finite-to-fixed-scale reduction TI8–TI10. No mandatory mathematical correction was found.** This verdict does not establish the proposed mean-screen lower bound, the native lower bound, or the original non-Gaussian conformal-limit theorem.

Two imported hypotheses must accompany any use of the displayed estimates. TI7 is the PS12 estimate for \(c_x=f(x/R)/\sqrt{V_R}\), with a fixed nonnegative smooth compact profile inside one open half-space, a fixed Gaussian source envelope, and a constant depending on that profile. It is not an \(O(R^{-1})\) assertion for an arbitrary unnormalized \(Z\). TI2's quantitative estimates require the common positive physical coupling floor \(J_->0\) on the perturbed bonds and the stated endpoint-kernel radius. These are hypotheses of the expressly cited source theorems. The reviewer reads TI's references with those hypotheses and makes them explicit below; the root has separately agreed to state them in the adoption layer. The frozen prose does not introduce an independent universal quantifier overriding them.

## R1. Roles, frozen object, and actual reading

The reviewer gave no mathematical input to TI before its 11:57:10 UTC author freeze. The reviewer previously authored PS, AV and NG; root contributed PS5b and parts of the NG author-side argument. The reviewer independently reviewed DV. Those earlier roles remain unchanged. In particular, checking TI's reuse of PS is not a new independent certification of a theorem this reviewer authored. TI's author is /root/retained_profile_continuation; root supplied its conditional-square diagnostic TI10 and is an author-side contributor, not this review's independent reviewer. Reading TI's terminal diagnostic later while reviewing GR was post-freeze source reading and supplied no TI development contribution.

All four supplied TI objects were fetched in full, independently hashed and fully read. The author protocol was inspected as text and was not executed.

| Frozen object | Bytes | LF | Git blob |
|---|---:|---:|---|
| TI main | 24,912 | 263 | 5e1a6812754abbf361970df444ff03b9fd8c4a84 |
| Author source ledger | 29,823 | 478 | de3a440c9877bfcf37628ffdc8fa2863843ccb44 |
| Author identity protocol | 3,043 | 48 | 9217d96567cf48cbdfe5cf25473514e641b70253 |
| Author freeze | 11,217 | 314 | a7c6838f00df2046c1b13b949034bf402dd2b5a1 |

The exact SHA-256 values and all complete source identities are in this review's companion ledger. They match the identities supplied by root. The main SHA-256 is 3ea0f2db385cca87f187b081fc294cd06feabfeed762ad6a2b9dbccbe5b94432.

This round freshly fetched and identified all 25 bodies in the TI author ledger. It fully read all sixteen peer bodies, including their complete written audits, and the complete PS/VT main and review pairs: twenty complete source bodies. The two predecessor bodies were compared as exact text, with the changed paragraphs read; they are not recorded as two new whole-body semantic readings. NG main LF206–268, NG review LF221–254, and DV main LF311–342 were freshly read for the exact target and open-gap statements. Earlier complete NG authorship and DV review are disclosed, not reclassified as this round's independent source audits.

Eight further immutable peer bodies were fetched to check substantive inputs. Six were fully read: spatial-score-concentration, replica-remainder-moment, charge-stopping-core, queried-edge-cost-refund, retained-plaquette-cost-floor, and parity-moment-transport-obstruction. The necessary local-score text was read at LF1–255 of 666, and the complete actual-critical stopping-entropy section and adjacent consequence at LF189–294 of 494. The first overlarge combined print of the latter was not used to claim a whole-file read. The full TI reprint was also too large in one later combined call; its earlier three complete bounded readings and the subsequent LF201–263 reread, rather than that truncated return, establish author coverage.

The main peer pin is [efeb51bbb2bec68335758c0cc140759982ebdf80](https://github.com/TheorySwampland/ising-model/commit/efeb51bbb2bec68335758c0cc140759982ebdf80). Every fetched file was checked against its provider Git blob and independently computed complete UTF-8 identity. The author reports a 4,377-entry metadata tree at that pin; this reviewer did not newly fetch that whole tree and does not claim to have reverified its count. Exact mathematical source bytes were independently checked. The requested ddc33261 predecessor comparison is exact: control differs only by current LF97–98; spatial response differs only at LF443. Both old/new pointer texts were read. Neither the later tree-sector proof nor SHF was read or used.

The proof audit below reconstructs the mathematical interfaces rather than counting prior PASS statements. The fan, morphology and resampling reports explicitly disclose development input; this review does not count them as blind votes. It does not recursively certify every ancestral research file. Named antecedents retained include the established critical state and propagator bounds, the original fixed-source charged-flow/internal-record construction, the finite GKS/switching and allocation inequalities, the signed coefficient-one energy-product bound, and the cited row/fluctuation/endpoint-entropy theorems. Their actual scope is kept at each use.

## R2. The law map is necessary

TI correctly distinguishes six experiments. Its thermal source law is a positive parity tilt of four vacuum Ising replicas. Its vacuum parity information theorem perturbs finite physical bonds in four unconditioned replicas. Its endpoint theorem uses a finite signed-defect row observable. Its query theorem uses a four-source mod-4 complete stopping record. VT uses annealed site activities, with both forced states independently reannealed. NG uses a native set independent of the target spins and the fixed Gaussian observation.

These differ in source multiplicity, the conditioned variables, the remaining graph, or the likelihood. Equal language such as response, retained loss or conditional variance supplies no equality of their joint laws. In particular \(-\partial_u\log D_R(u)\), the thermal logarithmic response, is different from the original \(\delta_R=-\kappa_4(X_R)/(2V_R^2)\). No transfer in TI equates them.

The [NG frozen main](https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/4f30d7cfb21b7916906dc2f17c0061d7995c12a8) keeps its original independent native record and the entire flags/geometry sigma-field. Its NG17 bound first takes \(R\) along an actually specified same-SQ branch with \(\delta_R\to0\), at each fixed \(t>0\), and then sends \(t\downarrow0\). It gives \(\limsup_R J_R(t)/V_R\le t^2/(1+t)\). It neither makes the gain vanish at each fixed \(t\) nor proves a positive lower bound of order \(tV_R\). TI retains precisely this missing direction. The [DV frozen main](https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/2755aa4147ace9231ae2d6d874a45f7bcd6e0cc6), particularly DV27?, allows a positive deterministic remaining mean. Its fluctuation result cannot pay the mean-screen problem by itself.

## R3. TI1: the actual quartic normalization and thermal budgets

The complete [parity response control](https://github.com/TheorySwampland/ising-model/blob/efeb51bbb2bec68335758c0cc140759982ebdf80/research/critical-3d-ising-conformal-limit-defect/work/parity-response-control.md) and [spatial response](https://github.com/TheorySwampland/ising-model/blob/efeb51bbb2bec68335758c0cc140759982ebdf80/research/critical-3d-ising-conformal-limit-defect/work/parity-spatial-response.md) retain the original four independent nonnegative source sums. Write \(A\) for their product, \(\bar c=D/(2A)\), \(G=G_e\), \(C_e\) for the single-bond clock covariance and \(Q_e\) for the doubled-bond one. The positive parity law has density \(P/\bar c\), and its spin lift retains the vacuum conditional kernel given parity.

I reconstructed the replica expansion. The two pure-replica quartic terms have coefficient \(-1/4\), and the six mixed two-plus-two terms have coefficient \(1/4\). Multiplication by the two centered bond variables kills both pure terms. Each of the three unordered source pairings occurs twice among the mixed terms. If \(\widetilde B\) is the sum of the three pair-energy covariance products, this gives
\[
 Q_e-2G C_e=\frac{\widetilde B_e}{2},\qquad
 \ell_e=\frac{2C_e}{\bar c},\qquad
 \Delta_e^{\rm par}=\frac{G^2Q_e}{\bar c}.
\]
Consequently
\[
 \Delta_e^{\rm par}=G^3\ell_e+\frac{G^2B_e}{D},
 \qquad B_e=A\widetilde B_e.
\]
This verifies TI1, including both factors of two. Positive source coefficients and finite GKS give \(B_e\ge0\). The doubled-character Gram comparison \(Q_e\le2\coth(2J_e)C_e\) gives the lower response comparison, while the exact nonnegative remainder gives the upper one. All divisions concern positive physical bonds. This does not authorize the same divided formula at a hypothetical long edge of coupling zero.

The newly read [spatial-score proof](https://github.com/TheorySwampland/ising-model/blob/efeb51bbb2bec68335758c0cc140759982ebdf80/research/critical-3d-ising-conformal-limit-defect/work/spatial-score-concentration.md) supplies a finite labelled-endpoint matrix \(P(d)\), including duplicate physical endpoints. Its positive reference satisfies \(P_s'\le P_sSP_s\) entrywise. The explicit comparator
\[
 Q_s=P_0^{1/2}(I-sP_0^{1/2}SP_0^{1/2})^{-1}P_0^{1/2}
\]
has the asserted Loewner upper bound by \(P_0(I-sP_0)^{-1}\); the entrywise differential comparison itself is never treated as Loewner order. The trace and absolute-vector Rayleigh arguments handle zero coefficients and repeated endpoints. Double integration gives the finite determinant/MGF bound. Only finite outward positive references are used before bounded fixed-support passage.

The discrete potential estimates yield \(H(d),r(d)\le C\|d\|_{3/2}\). For a product of replica bonds, the exact telescoping decomposition allows the conditional MGF to be integrated replica by replica. There is no claim that its telescoping summands are independent. At four replicas, entropy variation gives
\[
 |\mathbb E_{\widehat\mu}Z_d^{(4)}|\le2H(d)\sqrt h+r(d)h.
\]
Optimizing first on finite supports with \(d=\Delta^2\mathbf1_F\), then exhausting, proves the claimed global \(\ell^3\) bound. The positive TI1 terms can be separated without sign cancellation. At criticality \(h\le\log(1/\bar c)\le6\log R+C\), giving the stated logarithmic allowance and the certificate \(D\gtrsim\|B\|_3/\log R\). It provides no lower bound on \(\|B\|_3\).

The fan support argument was also reconstructed from the actual canonical proof. The original selected tuple has weight at least \(cR^{-12}\). Its \(O(R)\) tree has Fourier overlap \(2^{-L}p_{\rm root}\); the response two-hub feature has the corresponding parity-difference overlap. Retaining all outside Gram features cancels the actual outside amplitude. Selecting a constant edge feature does not delete that physical edge. Finite energy gives \(\pi(p_u\ne p_v)=(1-G_e^4)/2\) bounded below. The floor \(cR^{-12}e^{-CR}\) is positive at each scale and still vanishes with scale.

The cooling conversion is \(ds/du=\frac12\sinh(2J)\). Critical \(\eta(0)\le6\log R+C\) is kept separate from \(\eta(u)=\eta(0)+L(u)\) and the weaker fan cap. The response and the absolute value of the *mean* conditional-kernel remainder have allowance \(CR^2(\sqrt\eta+\eta)\). TI does not assert \(\mathbb E|\text{remainder}|\) of that order. Gronwall gives the sufficient stability range \(u_RR^2\log R\to0\), whereas the original capped staircase has \(\tau_R\ge c/R\). The conclusion is that this sufficient estimate does not close that staircase, not that stability is impossible there.

The source-pair floor retains the deterministic posterior accounting weights \(\omega_{\boldsymbol x}c_{\boldsymbol x}/\bar c\) of the original tuple mixture. Its critical \(G_{ab}\ge cR^{-2}\), together with finite energy and the clock pair identity, yields the stated total \(cR^{-4}\) and maximal \(cR^{-10}\) pair excesses. Neither changes the original source law nor supplies a nearest-neighbor collar lower bound.

I additionally read the complete [comparison-law construction](https://github.com/TheorySwampland/ising-model/blob/efeb51bbb2bec68335758c0cc140759982ebdf80/research/critical-3d-ising-conformal-limit-defect/msg/parity-moment-transport-obstruction.md). Its
\[
 \Psi_A=\frac{\chi_A}{2^{|A|}\kappa_A(p_A\mid p_{A^c})}
\]
has zero conditional mean on the entire outside-\(A\) parity field. Uniform Walsh averaging gives exactly the claimed character response. Nonnegative pair amplitudes \(G_{ij}^2(1-G_{ij}^2)\) and the compensated quartet amplitude are feasible for all sufficiently large \(R\). The latter's nonnegativity follows from GKS and the \(O(R^{-1})\) pair upper bounds. Mixing with the original deterministic posterior weights retains the anchors, gives an \(O(R^{-2})\) uniform density perturbation and \(O(R^{-4})\) entropy, and leaves the complete outside-source parity marginal unchanged. These comparison measures are not the Gram source law. TI correctly uses this as an insufficiency example for selected summaries, not an Ising-source counterexample.

## R4. Actual signed-defect endpoint transport

The complete [endpoint theorem](https://github.com/TheorySwampland/ising-model/blob/efeb51bbb2bec68335758c0cc140759982ebdf80/research/critical-3d-ising-conformal-limit-defect/work/endpoint-susceptibility-transfer.md), including E1–E25 and D1–D18/D8a–D8c, and its full audit were read. Its observable is the bounded finite row energy \(B_N=2\beta\sum_{-N}^N\sigma_{(0,0,k)}\sigma_{(1,0,k)}\). The actual interpolation moves those rungs from \(-\beta\) to \(+\beta\).

The entropy argument keeps \(U_s=\operatorname{Var}_{\mu_s}(B_N\mid\mathscr O)\) and \(\mathcal V_s=\operatorname{Var}_{\mu_s}B_N\). A Bernstein score bound, together with the deterministic support bound \(|B_N-\mu_sB_N|\le4\beta m\), yields a global exponential-square estimate. Conditional Jensen transfers it to \(U_s\). If \(\omega=\|U_s/\mathcal V_s-1\|_{L^2(P_s)}\), the small exponential remainder is \(O(\lambda\omega)\), not merely \(O(\omega)\). Entropy variation therefore gives
\[
 P_t|U_s/\mathcal V_s-1|
 \le C\mathfrak h_N D(P_t\Vert P_s)+C\omega.
\]
The conditional variance is still defined under \(s\). A fixed interior margin at that defining amplitude permits two-sided admissible score tilts and removes \(\mathfrak h_N\).

Substitution of the separately established actual endpoint entropy yields the universal shrinking window \(m|t-s|^4(\log m)^2\to0\). If both defining endpoints have a fixed interior margin, the two directions hold under \(m|t-s|^4\log m\to0\). The complete slab extension retains its \(e^{4\beta h}\) matching-law fluctuation and the strict thickness threshold. These are relative susceptibility statements.

The density argument has a distinct scale. In the finite auxiliary outward comparison the nonnegative Rényi integration kernels have total mass \(\alpha/2\) after division by \(\alpha-1\); their first moment is \(\alpha(\alpha+1)/6\). This verifies the variance refinement and its constants. The two-sided expansion uses the full-law variance at the defining endpoint. Restriction to an observation gives only an upper bound, not a Fisher expansion with a substituted observed variance. Bounded fixed-source exponentials pass in an admissible baseline without constructing a canonical law at the doubled outward amplitude. The all-finite-moment companion operates in the narrower \(m|t-s|^2\le\gamma\log m\) range.

TI invokes none of these as unrestricted fixed-strength transport. The inherited row concentration, matching-law plane/slab fluctuation, and endpoint-entropy inputs remain expressly identified; this review does not claim new complete readings of all their ancestral papers.

## R5. TI2: full discrete parity, a fixed kernel, and the positive floor

The complete [parity information theorem](https://github.com/TheorySwampland/ising-model/blob/efeb51bbb2bec68335758c0cc140759982ebdf80/research/critical-3d-ising-conformal-limit-defect/work/parity-thermal-information-transfer.md) and its full review were read. Its finite real perturbation satisfies
\[
 0\le J_{u,e}\le\beta_c,\qquad
 J_{u,e}\ge J_->0\quad(e\in\operatorname{supp}d,\ 0\le u\le1).
\]
The constant depends on \(J_-\). These are physical bond perturbations on the cubic graph, not VT's internal twin coordinates.

The exact local-score identity was checked directly in [local parity score, LF1–255](https://github.com/TheorySwampland/ising-model/blob/efeb51bbb2bec68335758c0cc140759982ebdf80/research/critical-3d-ising-conformal-limit-defect/work/parity-local-score.md). For \(m_e=\mu_uY_e\), the parity statistic
\[
 Z_u=\sum_e\frac{d_e}{m_e^3}(p_e-m_e^4)
     =T_u+H_{d/m^3}
\]
is observed. Thus \(U_u=\operatorname{Var}(H_{d/m^3}\mid p)\), with the variance still defined under the matching vacuum.

The complete [higher-replica source proof](https://github.com/TheorySwampland/ising-model/blob/efeb51bbb2bec68335758c0cc140759982ebdf80/research/critical-3d-ising-conformal-limit-defect/msg/replica-remainder-moment.md) was independently reconstructed. Two auxiliary replicas symmetrize two centered bond factors. The \(s/d\) allocation expansion retains every touched physical vertex in its occupancy constraint, including repeated labels. Conditional color moments and the established allocation inequality reduce to raw-spin pairing bounds at the original physical coupling; the induced \(2J\) color coupling is not inserted into the critical infrared estimate. Four pairing layers and Hölder produce \(\sum_{e,f}|a_ea_f|k(e,f)^4\), whose row sum is finite in three dimensions. The constants are \(16p^2\sqrt{\mathcal B}\) for two centered replicas, then the coefficient count \(6+8+4=18\), giving \(288p^2\sqrt{\mathcal B}\) for even \(p\). Rounding up to an even order gives \(C_0=1152\sqrt{\mathcal B}\) for real \(p\ge2\).

Consequently, conditional Jensen and \(m_e\ge\tanh J_-\) prove
\[
 \|U_u\|_{L^p(\pi_u)}
 \le16C_0^2\tanh(J_-)^{-6}p^4\|d\|_2^2,\qquad p\ge1.
\]
This is a moment bound, not a pointwise posterior bound. It does not follow from covariance summability alone.

For the actual full likelihood, the four-copy MGF and conditional Jensen give
\[
 \left\|\frac{d\pi_t}{d\pi_u}\right\|_\alpha
 \le\exp\!\left[\frac{\alpha(t-u)^2H^2}
 {1-\alpha|t-u|r}\right],\qquad \alpha|t-u|r<1.
\]
Hölder now transports \(U_u\) to either averaging endpoint while preserving its definition. This is precisely the missing operation that a matching-law Fisher bound alone cannot perform.

Choose one regular conditional kernel \(K_s\). Bounded \(B\) defines a common measurable version
\[
 K_u=e^{(u-s)B-A_p(u)}K_s,\qquad A_p''(u)=U_u(p)
\]
outside a single reference-null set for all parameters. Integrating the scalar identity gives
\[
 D(K_t\Vert K_s)=\int_s^t(u-s)U_u\,du,\quad
 D(K_s\Vert K_t)=\int_s^t(t-u)U_u\,du.
\]
The entropy chain rule averages the first under \(\pi_t\), the second under \(\pi_s\). This proves TI2 with the correct directions and factors; neither endpoint average can silently be replaced by \(\pi_u\).

The fixed kernel \(K_0\) reconstructs \(\pi_tK_0\), whose parity marginal is exactly \(\pi_t\). Its full KL error equals the directed data-processing gap. With \(|\operatorname{supp}d|\le C_WR^3\), \(\|d\|_\infty\le\varepsilon R^{-2}\), a common \(J_-\), and fixed sufficiently small \(\varepsilon\) ensuring \(2r<1\), one has \(\|d\|_{3/2}=O(\varepsilon)\), \(\|d\|_2^2=O(\varepsilon^2/R)\). The uniform KL error is therefore \(O(\varepsilon^2/R)\), even if the full information itself vanishes. TI asserts no positive lower information, continuum-parity reconstruction, or source/native/vacancy replacement.

## R6. TI3: original stopping law and positive retained fraction

The complete [query-retained theorem](https://github.com/TheorySwampland/ising-model/blob/efeb51bbb2bec68335758c0cc140759982ebdf80/research/critical-3d-ising-conformal-limit-defect/work/query-retained-cost.md), [full-window theorem](https://github.com/TheorySwampland/ising-model/blob/efeb51bbb2bec68335758c0cc140759982ebdf80/research/critical-3d-ising-conformal-limit-defect/work/query-full-window-cost.md), and their listed complete reviews were read. Additional complete reads of the charge-stopping, refund and plaquette sources checked the original-law interfaces.

In the finite charged-flow law, \(\operatorname{div}r=-p\pmod4\) and the edge weight is \(t_e^{h(r_e)}\). The original ordered tuple coefficient is retained. A complete record \((\boldsymbol x,F,\eta)\) includes every queried zero. The rule queries at nonzero residual charge and stops when all residual charges vanish. Every active exposed component contains a source and has a source count divisible by four at termination; hence the active core contains all four marks. Fixing the complete record leaves exactly an unrestricted vacuum remainder on the edge-deleted graph \(G\setminus F\). The record mass contains
\[
 \frac{\prod_iw_i(x_i)\prod_{e\in F}t_e^{h(\eta_e)}
       \Psi_0(G\setminus F)}
      {(D_G/2)\Psi_0(G)}.
\]
There is no unrecorded final check on unqueried edges that would change this fiber.

The [plaquette floor](https://github.com/TheorySwampland/ising-model/blob/efeb51bbb2bec68335758c0cc140759982ebdf80/research/critical-3d-ising-conformal-limit-defect/work/retained-plaquette-cost-floor.md) has a self-contained finite switching proof. For distinct plaquette edges \(e,f\), place unit current on the other two edges and zero on every other edge incident to the four plaquette vertices, with the second current zero there. This has the required parity and disconnection for adjacent as well as opposite edges. The remaining vacuum normalizer is \(Z_{G\setminus S}^2\); at most twenty edges meet \(S\), so \(Z_G\le e^{20\beta}Z_{G\setminus S}\). Integrating the positive response of \(J_f\) gives \(\beta^3e^{-40\beta}\). Restoring all other deleted edges first and then using GKS avoids any false monotonicity of energy covariance. Thus
\[
 \mathcal M_W^{\rm ret}\ge c_\square B_W^\square,\qquad
 c_\square=2a_c\beta_c^3e^{-40\beta_c}.
\]

The full-window geometric argument removes the boundary-strip error in the earlier deep-window bound. Each original target edge has a clipped \(4\times3\times3\) vertex box inside one of the original open collar boxes, with at most one pendant edge added. Open-face integer endpoints and sufficiently large real \(R\) ensure the box exists even at corners. The domain has at most 76 edges, two protected strict interior vertices and a connected remaining boundary. The original source gap includes the pendant tip. No collar enlargement is used.

Condition on the full finite flow outside this domain, the original tuple, and the independent policy seed. Routing the feasible boundary charges along a boundary tree yields a completion whose edges incident to both protected vertices are zero. Its conditional probability is at least
\[
 \kappa_*=\frac{t_c^{152}}{4^{76}}.
\]
The entry event is determined before the policy sees an internal edge. Under the inactive completion the protected central edge can never be queried: either endpoint always has zero residual charge, even if neighbors query zero incident edges. This does not assume that the final record is unchanged by a resampling.

Internal edges, and a possible pendant, are connected through ambient plaquette adjacency. The relevant plaquette may extend outside \(W\); the retained witness edge remains inside the original \(W\), as the floor requires. A queried-to-unqueried transition supplies such a witness. Relative to a target anchor the domain lies in an \(8\times5\times5\) support. Three orientations give the valid overlap 600 without an extra factor of two. Summing therefore proves
\[
 \mathbb EB_W^\square\ge\frac{\kappa_*}{600}\mathbb EN_W,\qquad
 \mathbb E\mathcal M_W^{\rm ret}\ge d_*\mathbb EN_W,\quad
 d_*=\frac{c_\square\kappa_*}{600}>0.
\]

The exact fixed-\(R\) entropy passage was checked in [stopping-core-cost, LF189–294](https://github.com/TheorySwampland/ising-model/blob/efeb51bbb2bec68335758c0cc140759982ebdf80/research/critical-3d-ising-conformal-limit-defect/work/stopping-core-cost.md). At a finite window of \(m\) edges, the cooled record density lies between \(e^{-2mu}\) and \(e^{2mu}\). On each positive limiting record atom, finite edge deletion and cooling are bounded local spin tilts. Combined with the established baseline complete-record TV theorem, these bounds pass the actual cooled record laws, their KL, and bounded window costs. The older core theorem's entropy statement was finite-volume; it is this subsequent bounded-density argument that justifies the actual critical entropy used here.

At a fixed record,
\[
 \log\frac{d\zeta_\tau}{d\zeta_0}
 =L(\tau)-\tau T_{F,W}+\int_0^\tau\mathcal M_W(u,F)\,du.
\]
A randomized policy has the same parameter-independent seed compatibility factor before and after cooling. The likelihood is record-measurable, so marginalizing the seed preserves it and its KL. All expectations below use the original \(\zeta_0\), giving
\[
 S=\mathbb ET_{F,W}
  -\frac1\tau\int_0^\tau\mathbb E\mathcal M_W(u,F)\,du.
\]
For queried edges, GKS compares the cooled background to the homogeneous model at that same edge coupling. Retained losses are nonnegative. Hence
\[
 S\le(2-\bar v_c(\tau))\mathbb EN_W,\qquad
 \mathbb E\mathcal M_W^{\rm ret}\ge
 \frac{d_*}{2-\bar v_c(\tau)}S.
\]
Here \(0<\bar v_c<1\). At the unchanged staircase, the separately proved original shell loss makes \(S>0\) and \(\bar v_c\to v_c\). This verifies TI3 as a positive lower fraction of the actual entropy term, rather than only of its logarithmic lower scale. The refund obeys
\[
 \epsilon_c(\tau)\mathbb EN_W
 \le\frac{\epsilon_c(\tau)}{d_*}\mathbb E\mathcal M_W^{\rm ret}
 =o(\mathbb E\mathcal M_W^{\rm ret}).
\]
The optional \(C\sqrt\tau\) modulus gives the same relative conclusion.

All counts and costs needed at fixed \(R,W\) are bounded. This uses no unproved first moment for the whole record size or conditional law on an infinite exterior flow. The original complete-record law remains an explicit antecedent; this review does not claim a new foundational construction from the scalar entropy bound. The theorem neither supplies a useful upper fraction below one nor fixes the sign of the compensated bracket. It cannot be substituted for an ordinary-site VT or native NG theorem.

## R7. TI4–TI5: the forced annealed law is retained

The complete [VT main](https://github.com/TheorySwampland/ising-model/blob/43beb99b2c5dac62920efebc07dbd18657c8c059/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/twin-activity-response-and-contact-cancellation.md) and its full independent review were freshly read. At site \(i\), the forced-minus model removes \(i\); the forced-plus model puts back an ordinary spin. The other activities remain fixed but their masks are reannealed separately with the respective partition functions. Therefore
\[
 \varrho_i=\frac{\Xi_i^-}{\Xi_i^+}
 =(\mathbb E_{\mu_i^-}\cosh H_i)^{-1},\quad
 u_i=(1+r_i\varrho_i)^{-1}.
\]
The own-coordinate mixture gives \(A=A_i^-+u_i\Delta_i\) and
\(\partial_{r_i}A=-\varrho_i u_i^2\Delta_i\). The forced quantities are independent of their own \(r_i\); their dependence on the other coordinates is included by the chain rule when \(r=\alpha q\). No derivative of a changing mixture law is dropped.

The finite twin representation has internal coupling \(K_j=-\frac12\log r_j\ge0\) for \(0<r_j\le1\); zero-activity sites remain ordinary. Conditional on all other twins, normalized DSS applies on the appropriate induced ordinary-spin graph with the actual signed local fields. It yields VT's upper rank-one term and nonnegative slack, not a lower deletion gain. Thus TI4 correctly retains
\[
 \Delta_i=F_i^{Z,+}F_i^{\theta Z,+}-S_i,\qquad S_i\ge0.
\]
The compulsory twin fourth-order contact is not a small smooth-source cumulant. Neither TI1 nor TI2 controls that slack.

The plane rate is \(q_{R,i}=w_R(i)/\lambda_R^{\mathrm{pl,G}}\), with \(\lambda_R^{\mathrm{pl,G}}\asymp\lambda_R/R\) in the source interface. Replacing it by \(w_R/\lambda_R\) changes the actual dose by order \(R\). TI5 retains this calibration. At every fixed bounded dose interval one also retains \(Aq_R^*\le1\); eventual same-SQ smallness does not make this an all-dose finite-\(R\) theorem.

## R8. TI6–TI9: current determinant, normalization, and the actual reduction

The complete [finite determinant proof](https://github.com/TheorySwampland/ising-model/blob/efeb51bbb2bec68335758c0cc140759982ebdf80/research/critical-3d-ising-conformal-limit-defect/msg/parity-pair-determinant-transfer.md) uses two currents with four physical sources in one and vacuum sources in the other. For distinct marks the all-connected mass \(m_0\) and three pairing masses partition the total. Switching gives each Wick product as \(m_0\) plus its corresponding pair mass. The energy covariance is the sum of the two crossed masses; the determinant is their difference. This proves TI6 without division by a possibly zero correlation.

In the reflected application only \(x=a\) and/or \(y=b\) can coincide. When \(x=a\),
\[
 \operatorname{Cov}(\sigma_a\sigma_y,\sigma_a\sigma_b)
 =G(y,b)-G(a,y)G(a,b),
\]
which is exactly the determinant and is nonnegative by GKS. The other single coincidence is identical after reflection. When both occur the common quantity is \(1-G(a,b)^2\). Thus all physically allowed repetitions are covered directly. Positive smearing and reflection produce the determinant \(a_i^2-b_i^2\); taking the absolute value after summation can only weaken the bound.

The sign \(a_i-b_i\ge0\) is proved in the actual finite graph: condition on the remaining three-valued separating plane. Its two halves are independent reflected Ising kernels with their actual possibly signed fields. Their difference is the average of the half-space covariance of \(Z\) and \(\sigma_{i+e_1}\), which is nonnegative by FKG. Global zero-field ferromagnetism also gives \(a_i,b_i\ge0\). No infinite conditional-half assertion is needed to pass the resulting scalar inequalities.

TI7 imports [PS10–PS12](https://github.com/TheorySwampland/ising-model/blob/efeb51bbb2bec68335758c0cc140759982ebdf80/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/plane-deletion-local-response.md). Precisely, let
\[
 Z_R=\sum_x c_x\sigma_x,\qquad
 c_x=f(x/R)/\sqrt{V_R},
\]
for fixed nonnegative \(f\in C_c^\infty\) supported strictly inside one half-space. The fixed Gaussian source dominates \(f\) and its relevant translates/derivatives. Moving the distance-two difference onto \(f\) by the integer translation \(2e_1\) yields, for all sufficiently large real \(R\),
\[
 u_0-v_0\le C_f\lambda_R/(R\sqrt{V_R}),\quad
 u_0+v_0\le C_f\lambda_R/\sqrt{V_R}.
\]
Using the retained source facts \(V_R\asymp R^3\lambda_R\) and \(\sum_{i\in P}q_{R,i}\asymp R^3/\lambda_R\) gives the original-graph \(C_f/R\) sum.

The once-deleted graph is different. In the finite cavity comparison, restoring \(\sigma_i=s\) changes a half's covariance by the exact factor
\[
 \frac{\operatorname{sech}^2\beta_c}
 {(1+s\tanh\beta_c\,m)^2}\in[e^{-2\beta_c},e^{2\beta_c}].
\]
The remaining-plane density includes *both* half partition factors and lies in \([e^{-12\beta_c},e^{12\beta_c}]\). Therefore the deleted-domain difference is at most \(e^{14\beta_c}\) times the original difference, while the sum of the two potentials is bounded by GKS. This proves TI7 on the actual single-cavity domains with the original rate. Scaling \(Z\) changes this quadratic quantity, so dropping \(1/\sqrt{V_R}\) or the fixed-profile hypothesis would invalidate the quoted rate. The bound is only for the weak determinant certificate, not for the full covariance or the true zero-dose derivative.

For TI8, keep a finite symmetric free box, an eligible \(i\), \(a=i+e_1,b=i-e_1\), and \(Z\) entirely in one off-plane half. Summing the restored ordinary spin gives exactly
\[
 \Delta_i=\varrho_i
 \operatorname{Cov}_{\mu_i^-}(Z\theta Z,\cosh H_i).
\]
In the actual twin representation of \(\mu_i^-\), the perpendicular couplings remain \(\beta_c\). Each paired plane neighbor has two couplings \(\beta_c/2\); an ordinary one has its usual coupling. The coefficient of \(\sigma_a\sigma_b\) in the even-subset expansion of \(\cosh H_i\) is at least \(\sinh^2\beta_c\). All remaining coefficients are nonnegative. For each remaining monomial the covariance with the positively smeared \(Z\theta Z\) is nonnegative by finite zero-field GKS, including all repeated spin labels. Consequently
\[
 \Delta_i\ge\varrho_i\sinh^2\beta_c\,
 \operatorname{Cov}_{\mu_i^-}(Z\theta Z,\sigma_a\sigma_b)
 \ge\varrho_i\sinh^2\beta_c(a_i^2-b_i^2).
\]
This is the actual forced-minus law, not a product law on the other vacancies.

The local field satisfies \(|H_i|\le6\beta_c\), so
\(\operatorname{sech}(6\beta_c)\le\varrho_i\le1\). Since \(r_i\le1\), \(u_i\ge1/2\). Multiplying TI8 by the own-activity derivative weight \(q_i\varrho_i u_i^2\) supplies the second factor of \(\varrho_i\):
\[
 -\mathcal A_\alpha'
 \ge\frac{\sinh^2\beta_c\,\operatorname{sech}^2(6\beta_c)}4
 \sum_iq_i(a_i^2-b_i^2).
\]
This is TI9. Zero \(q_i\) contributes zero, zero activity is represented by an ordinary site, and \(r_i=1\) has the legitimate finite coupling \(K_i=0\). No infinite coupling is passed into a finite theorem.

For the full-plane passage fix \(R,A\) with \(Aq^*\le1\), \(\sum q_i<\infty\), and a summable target. VT's reference product mask has odds \(r_i\); its empty event has probability at least \(e^{-A\sum q_i}\). The normalized deletion partition weight is at most one, so finite and complete eligible windows differ in annealed mass by a constant at fixed \(R,A\) times \(A\sum_{\rm tail}q_i\). This comparison uses the same finite-hole spin kernel on the event of no tail holes and applies to each retained forced-plus/minus model. The normalizer need not be uniform in \(R\).

Finite free outer passage is taken with finite eligible/source windows, then these windows are exhausted. Potentials are at most \(\|c\|_1\), and the positive right-side tail is at most \(\|c\|_1^2\sum_{\rm tail}q_i\). The VT derivative envelope also permits the \(C^1\) passage at fixed \(R,A\), with one-sided endpoint derivatives. Every site eventually has its two perpendicular neighbors. These facts prove the asserted fixed-scale TI8–TI9, not an interchange of \(R\) and dose limits.

At zero activity the forced-minus law is the actual single-hole PS law. Hence TI7 demonstrates why this particular determinant lower certificate is too small to yield a nonvanishing Riccati lower budget there. It does not upper-bound the true response, exclude a stronger lower certificate, or give any positive-dose contraction.

## R9. TI10 and the remaining research obligation

In the finite actual forced-minus model, let \(\tau\) be its complete remaining three-valued plane configuration and set \(z=\mathbb E_\tau Z\), \(m=\mathbb E_\tau\sigma_a\), \(c=\operatorname{Cov}_\tau(Z,\sigma_a)\ge0\). Conditional reflection gives two identical independent halves, so
\[
 \mathbb E[Z\theta Z\,\sigma_a\sigma_b\mid\tau]=(zm+c)^2,\quad
 \mathbb E[Z\theta Z\mid\tau]=z^2,\quad
 \mathbb E[\sigma_a\sigma_b\mid\tau]=m^2.
\]
Averaging under this same forced-minus plane marginal proves
\[
 \operatorname{Cov}_{\mu_i^-}(Z\theta Z,\sigma_a\sigma_b)
 =\mathbb E[c^2+2zmc]+\operatorname{Cov}(z^2,m^2).
\]
This verifies TI10 and preserves root's author-side contribution. Although \(c\ge0\), that fact alone supplies neither sign for the other two terms. The full covariance has the positive GKS/current representation already proved; TI10 is not a decomposition into three known nonnegative quantities.

A new positive lower theorem must control a sufficient amount of this actual covariance, or its two crossed current masses, averaged with the original \(q_i\) and the actual forced law. It must then compare that budget to the required mean covariance, such as \(\mathcal A_R(\alpha)^2\), on the declared same-SQ branch. The order is fixed-scale construction, scale to infinity at each fixed bounded dose, and only then large dose. Neither a zero-dose weak certificate, concentration around a possibly positive mean, nor an original-law fixed-macroscopic Gaussian statement supplies this microscopic forced-law estimate.

No result from later GR or SHF is used to repair TI. The original conformal-limit target remains open, as do mean-screen recovery and the same-experiment native floor.

## R10. Coverage, source limits, and disposition

| TI item | Independent reconstruction | Decision |
|---|---|---|
| TI1 and thermal discussion | Original quartic normalization, positive remainder, source/fan law, global budget and correctly averaged kernel remainder | Pass at the cited physical/critical scopes |
| Endpoint discussion | Defining conditional variance, actual opposite endpoint, distinct entropy and density windows | Pass |
| TI2 | Replica remainder moment, actual density transport, common conditional kernel and correctly directed KL gap | Pass with common \(J_->0\) and the stated radius |
| TI3 | Original complete record and seed, clipped geometry, local plaquette floor, fixed-\(R\) actual KL passage and positive fraction | Pass in that stopping experiment |
| TI4–TI5 | Separately reannealed forced laws, own-coordinate derivative, unavoidable slack and original plane calibration | Pass |
| TI6–TI7 | Physical repeated-label determinant and true single-cavity comparison with normalized fixed smooth source | Pass with explicit PS12 source normalization |
| TI8–TI9 | Finite twin expansion, nonnegative GKS remainder, two cavity factors and complete-mask limit | Pass; no new scale contraction |
| TI10 | Exact conditional-square algebra in the same forced-minus law | Pass as a diagnostic, not a lower theorem |

The retained primary DSS reading is the earlier actually read finite setup and proof of Theorem 1.1/Lemma 2.1 and both Corollary 1.3 proofs, bounded by renderer ranges 25–80 and 111–296 of arXiv:2107.09243v3 in the prior IHR ledger. No new full DSS-paper retrieval was made here. The finite all-physical-label switching and signed coefficient-one energy-product inputs were previously reconstructed in this reviewer's frozen source work, with the new determinant and plaquette arguments checked directly here. GKS/FKG, the raw-spin ferromagnetic pairing inequality and the source construction are named inputs, not assertions of new full primary-paper audits. The ledger distinguishes these retained scopes from freshly read research proofs.

AGENTS.md was read at the immutable TI source pin. AGENTS2.md was not read. No Python, graph enumeration, numerical scan or mathematical simulation was used. The independent metadata helper was already reviewer-owned; author code was not executed. Only exact new review text, ledger and freeze are written to memory and then new Git blobs. Every original author object, peer file and earlier freeze remains unchanged. No tree, commit, ref, path adoption, Forum post or local-filesystem recovery is part of this review.

The complete reviewed checkpoint is adoptable with the explicit imported scopes above. The disposition preserves the actual positive retained fraction and the new finite forced-law reduction while leaving the true scale lower budget unresolved.
