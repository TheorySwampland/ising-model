# Complete independent review of the physical folded source-cluster law

Unit **Ising 3.3.7**, batch **019**, 2026-10-12 UTC. Reviewer: **/root/audit_geometry**.

**Decision: PASS for the exact frozen author v1 identified below, with the hypotheses, source classes, limiting order and unpaid amplitude stated in that manuscript. No mathematical correction is required.** This is a new complete noncontributor review of FCS1–37 and every unnumbered proof, not an extension of the earlier FE/FSC votes. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Identity, actual reading and contributor boundary

The reviewed author body is [folded-cluster-source-law.md](folded-cluster-source-law.md), **37,217 bytes / 422 LF**, Git blob **b27882ccca618b9bbcddd89154c21323a71d9fd4**, SHA-256 **1f9809d26e2a380bf40b3a95272726d56a9a2747ee71f256e12ca0b8cf33b1be**. Its pre-review [author handoff](../msg/folded-cluster-source-law.md) is **12,295 bytes / 87 LF**, blob **f1d0db115ee3cd37b28add091b5a77e919286008**, SHA-256 **0b4e4dcc92bc0a7865df8e6e39f1fde1f378d1b9217b6a19f099e174c7d4518c**. Both byte identities were recomputed locally. I read both complete documents, then read the main body again in contiguous sections. A passage clipped in an initial combined handoff display was recovered by a separate complete handoff read.

The mathematical contributors are **audit_response and root**. I did not read an unfrozen FCS candidate, propose its complete-component exterior or source-normalization proof, or supply a correction during its formation. I previously coauthored FE016/FSC017 and had described to root the immediate two-point reflection/connection calibration from those old sector laws. The algebra now displayed in FCS6 uses that already available premise. Accordingly this review is **not blind**, does not claim that I had never seen any related formula, and does not supply an independent vote on my old FE/FSC work. Its new independent object is the complete FCS construction, including all its stated consequences. No candidate repair or author-body edit occurred in this review.

The earlier 018 assembly check and DS018 review have different objects and identities; neither is counted as evidence of a mathematical review of FCS019. Root AGENTS.md was read; AGENTS2.md was not read. All peer sources were read-only.

## 2. Physical fold and the exact source denominator: FCS1–7

I checked the underlying bijection against CC5–7 and FSC1–2,14,16–20. There is one original physical configuration. The q graph has upper edges at \(2\beta_c\); the t graph has HH and HP edges at \(2\beta_c\), PP edges at \(\beta_c\), and all plane vertices. Inactive vertices are absent. The raw finite partition sum is the single \(Z_\Lambda=\sum_D Z_q(D)Z_t(S_D)\), not a replica square.

For a nonzero nonnegative finite source, conditional fair q-component signs give
\[
 E[Q_w^2\mid D,\eta^q,\eta^t]
 =\sum_C\left(\sum_{x\in C}w_x\right)^2=M_w.
\]
This checks FCS2–3 and the total mass of FCS4. Ordered marks are necessary for the square expansion, and repeated marks contribute \(w_x^2\mathbf1_{\{x\in D\}}\). Neither an absent repeated vertex nor an arbitrary component receives mass one. Positivity of \(z_w\) uses the positive probability of finite spin assignments in the original finite or infinite finite-energy law.

The equivalent three-stage marking is legitimate only on positive-mass cases, as stated. Integrating its q edges gives \(A_w/z_w\), and integrating q signs in the positive original spin tilt \(Q_w^2/z_w\) gives the same \(D\), t-spin and t-edge marginals. The manuscript correctly declines to identify the entire q-spin kernel of that positive spin tilt with fair component coloring. This distinction is needed later when FCS16 is used inside the marked mixture.

Expanding the two physical differences and using reflection gives \(E q_xq_y=[G(x,y)-G(x,\theta y)]/2\), including \(x=y\). The resulting nonnegative mark kernel is exactly FCS6. Multiplication by the actual conditional q correlation cancels one \(Z_q(D)\), producing FCS7 with denominator \(Z_\Lambda z_w\). The plane factor and source normalizer remain unsquared.

## 3. The finite source current and selectors: FCS8 and FCS14

The high-temperature current expansion gives \(Z_q^{xy}(D)=2^{|D|}{\cal Z}_{q,D}^{x\triangle y}\) when both marks are active, and zero otherwise. The explicit activity indicator in FCS8 remains necessary for a repeated mark, whose parity source is empty. Summing the displayed nonnegative current weights recovers FCS7, so this is a normalized auxiliary single q-source-current extension of its \((D,x,y)\) marginal.

For fixed full \(n,x,y\), the current's edge factors are constant on compatible \(D\). The remaining weight is \(2^{|D|}Z_t(S_D)\), with all current incident vertices and both marks retained. Dividing by the base \(\rho_\Lambda\) leaves the indicated reciprocal sourceless q-current partition function. Thus no path-containment indicator by itself specifies the same allocation law. This check uses no infinite-current construction.

FCS14 retains the full conditional selector likelihood. A path is selected inside the active marked component; its connectivity event therefore includes activity also for a repeated mark, consistently with the absent-vertex convention in FCS1–4. Conditional on the full component, a rule using its internal edges and marks has no exterior dependence. If only the path is retained, the unobserved complete component and its actual selector weights must still be mixed. No claim about a selector that consults exterior spins or edges is made.

## 4. Complete-component probability and exterior: FCS9–13

The event \(E_C\) fixes all q activity on \(C\), connectedness of its full internal edge graph, and closure of every outgoing eligible q edge. It does not require the exterior neighbors to have a prescribed membership. For a fixed anchor in \(C\), these conditions are equivalent to that anchor's complete component being \(C\). At \(\beta_c>0\), only induced-connected nonempty \(C\) can have positive probability; the singleton convention is correct.

Given a common q sign \(\varepsilon\) on \(C\), each original reflected internal edge pair has energy \(2\beta_c\). Conditional edge coins inside \(C\) are independent with probability \(p_q=1-e^{-4\beta_c}\). Summing the two signs and every connected internal edge set produces exactly
\[
 a_C=2e^{2\beta_c|E_H(C)|}
       {\bf P}_{p_q}^{E_H(C)}(\text{connected on }C).
\]
In particular this factor includes the closures of internal unused edges and is not the weight of a single chosen path.

I checked all crossing cases separately. If the exterior upper vertex is q active with sign \(\varepsilon\), its physical energy factor \(e^{2\beta_c}\) is multiplied by the forced closure \(e^{-4\beta_c}\). If its q sign is \(-\varepsilon\), the factor is \(e^{-2\beta_c}\) and the edge is automatically closed. If it is t active, the reflected physical interactions cancel and the factor is one. The product over all crossing upper edges is therefore
\[
 e^{-2\sum_y h_C(y)\mathbf1_{\{y\in D\}}}
 =e^{-H_C^{\rm bd}}
    e^{\sum_yh_C(y)\sigma_y\sigma_{\theta y}},
\]
with precisely the rung coefficient and constant of FCS10–12.

At the plane, the two original edges give \(\beta_c(\sigma_x+\sigma_{\theta x})\sigma_i=0\). There is no q-to-plane FK edge and no corresponding field or rung at a plane vertex. The exterior retains the original PP edges once. After deleting \(C\cup\theta C\), every remaining factor is the ferromagnetic physical exterior with the stated finite reflection-edge insertion. Summing that factor proves both the conditional law and \(a_Ce^{-H_C^{\rm bd}}Z_{\Lambda_C}^h/Z_\Lambda\). Fixing the internal edge set, its common sign, or compatible marks changes only an exterior-independent factor.

As a separate normalization check, conditioning on \(D\supset C\) leaves the q partition ratio in FCS13. Multiplying it by the original \(D\) weight cancels \(Z_q(D)\) and yields the same membership penalty. The remaining isolated spins retain their partition factors. The finite exterior theorem passes these checks without a missing two, a sign change, or a squared denominator.

## 5. Reverse ES and the actual infinite exterior: FCS15–16

For a fixed FSC-good \(D\), finite ES joint probabilities for a spin cylinder and a finite edge set are expectations of bounded endpoint-spin functions. The unique sector spin limit passes them. The complete-root-component coloring passage of FSC identifies the same joint limit, and a monotone class then supplies the independent endpoint coin kernel conditional on the whole spin field. This proves the reverse kernel used here, rather than presuming a global ES law from a bare two-point identity.

Integrating the two kernels against the actual \(\rho\) reconstructs the original \(\mu\), by FSC14 and20. Consequently finite spin/edge/membership cylinders converge from the original free physical boxes: generate the original spins first and the finite queried edge coins afterwards. This also handles products with finite sources. No quenched-volume limit is exchanged with the varying finite allocation marginal.

For a fixed finite \(C\), the complete-component event is such a finite cylinder. The boundary is finite on the locally finite graph. Its probability is positive in the infinite state: a finite spin assignment giving common active q signs has positive probability, and a connected internal opening with finite outgoing closures has positive conditional coin probability. The positivity statement is for a possible connected \(C\), not for all arbitrary subsets.

Deletion of \(C\cup\theta C\) changes only finitely many original interactions. The bounded local density map \(\lambda\mapsto e^F\lambda/\lambda(e^F)\) and its inverse with \(-F\) biject the corresponding Gibbs-state sets, as checked by the finite DLR ratios. Original critical uniqueness therefore gives uniqueness after the finite incident-edge removal; isolated deleted spins can then be integrated out. Adding the finitely many reflection edges is another bounded local change. This proves FCS15 and convergence of free boxes with those fixed modifications.

Take the outer limit after fixing \(C\). Numerator and positive denominator of its conditional cylinder probability converge; the modified free-box state converges to the just identified unique \(\nu_C^h\). This proves FCS16 as an actual conditional law. The event-probability formula has a limit through finite partition ratios; no infinite partition function or assertion about arbitrary deterministic random domains is introduced.

## 6. The marked complete-component law and summable sources: FCS17–19

For fixed \(w\), summing ordered marked pairs inside a complete component gives its weight \(W_C^2\). The set of possible finite \(C\) is countable. FSC's absence of infinite active FK components, followed by the conditional second-moment identity, makes the masses in FCS17 sum to one. This is an assertion for the marked component, not the generally false assertion that the events \(E_C\) for all components are themselves a partition of the unmarked geometry.

For each fixed \(C\), its finite marked mass converges to the displayed infinite mass because \(E_C\) is a cylinder and \(z_{\Lambda,w}\to z_w>0\). Since the limiting countable masses total one, a finite-atom truncation proves total-variation convergence. The same finite-atom argument applies with any extra fixed spin/edge cylinder retained. It avoids assuming a uniform radius tail or exchanging a global connectivity event with local weak convergence.

For nonnegative summable \(w\), expand the difference of the two source squares against nonnegative q correlations, or pointwise against component-connection indicators. Each omitted coefficient is nonnegative and each indicator/correlation is at most one, giving both bounds in FCS18. The finite activity-sensitive \(c_0>0\) is a valid lower bound for every truncation containing \(A_0\). It also remains bounded below by a positive fraction in sufficiently large free boxes at that fixed source.

On the marked space, truncation is exactly conditioning both marks to lie in \(A\). Its probability is \(z_{w^A}/z_w\), so the displayed total-variation equality in FCS19, with the usual probability total-variation convention, is correct. Appending the complete component and then projecting preserves or contracts that distance. The denominator is not \(\sum_{A_0}w_x^2\) without activity.

The order retained in the manuscript is necessary: fixed source and fixed \(C\), outer volume, countable component law, any fixed-scale \(\ell^1\) truncation, and then a mesh limit. Neither this argument nor FSC's fixed-root finiteness supplies a uniform tail for growing sources. The scale estimates later in the manuscript are separate calculations.

## 7. Original response and the compensation sign: FCS20–25

CC14 identifies \(E[Q_w^2\mid\mathcal B]=v_w/2\). Conditional q/t independence given \(D\) then makes \(\operatorname{Cov}(Q_w^2,W)=\operatorname{Cov}_\rho(A_w,H_W)\). This checks the sign and factor two in the first line of FCS20. The marked law's t/plane marginal is the positive spin tilt's t/plane marginal, as established in FCS5. Disintegrating that same marked law by its full component \(C\) and applying FCS16 proves its second line and boxed response identity. All terms are bounded at a fixed source and bounded \(W\).

For a finite nonnegative combination of even plane monomials, free-domain GKS gives \(d_W(C)\ge0\), because all plane vertices remain. Positive-edge GKS gives \(c_W(C)\ge0\) on the modified exterior. This verifies FCS21–22. The overall response sign comes from CC; it does not imply \(d_W(C)\ge c_W(C)\) for individual components. The manuscript correctly forbids dropping compensation as a lower bound or restricting the difference to a geometric good event without a further estimate.

For fixed \(C\), the inserted interaction is a bounded finite sum. Its normalized tilt is differentiable in \(s\), with derivative the covariance in FCS23. Boundedness justifies integration on \([0,1]\); finite-volume GKS passes to these finite-perturbation states. For \(T_\ell^2\), the zero-field ferromagnetic Lebowitz bound gives the two crossing pairings at each plane pair. Reflection fixes every plane vertex and exchanges \(y,\theta y\), so summing the nonnegative coefficients produces exactly the factor \(2\) times the squared convolution in FCS24. A repeated plane label has zero covariance and causes no sign problem.

The correlations in this upper bound are those of the hole graph **with its actual positive reflection edges**. Domain deletion alone cannot replace them by homogeneous critical correlations from above. FCS25 is an explicit sufficient pair of additional geometric inequalities; its claimed implication follows immediately by substitution, but neither inequality is proved. This unpaid status is maintained throughout the abstract, proof and handoff.

## 8. The signed-source matrix refinement: FCS26

For a real source vector, let \(\mathsf A(D)=E[\mathbf Q\mathbf Q^{\mathsf T}\mid D]\succeq0\). The fold gives
\[
 B_e
 =2g_e E_\rho\mathsf A-2E_\rho[\mathsf A\,H_e]
 =g_eK-2E_\rho[\mathsf A\,H_e],
 \qquad H_e=\nu_D^t(\sigma_i\sigma_j)\ge0.
\]
The last expectation is positive semidefinite. Thus the upper bound is \(g_eK\), with no extra factor two once \(K=2E\mathbf Q\mathbf Q^{\mathsf T}\) is used. The lower Loewner sign is precisely PO's previously proved signed-source pair theorem. I checked its stated finite/infinite scope and the original conditional-product identification.

This order acts on source indices. It does not say that arbitrary signed coefficients in plane-vertex indices preserve the sign, or that arbitrary higher even plane monomials have the same signed-source theorem. Constant repeated plane products have zero response. The manuscript credits this as a direct refinement using the old sign input.

## 9. Increasing source tilt with zeros: FCS27–28

For nonnegative \(w\), every q pair correlation, including its activity-sensitive diagonal, increases with \(D\). Thus \(A_w\) is increasing and bounded at a fixed finite source. Finite FKG proves FCS27; in the infinite state it passes using finite-free-domain cylinder approximants to \(A_w\), bounded convergence and the actual \(\rho\) association. There is no inference that the \(A_w\)-tilted law itself is MTP2.

I checked the finite common-update construction also at zeros of \(A_w\). Its positive support is exactly the upward family of sets meeting \(\operatorname{supp}w\): one active source vertex already contributes its positive diagonal square. On an allowed conditional configuration, increasing multiplication raises the updated-bit probability; if the zero-bit weight vanishes, that probability is simply one. For ordered configurations, base MTP2 additionally compares the two unweighted one-bit probabilities, so the common update preserves order. The source chain is irreducible on its support: add vertices to reach the full set, then remove unwanted vertices while keeping a source vertex in the desired final set. A finite stationary coupling therefore has the required two marginals, including all degenerate conditional cases.

Given the two sets, the source-tilted agreement edge graph is a subgraph of the original agreement edge graph, with unchanged parameters on common edges and PP edges retained. Embedding inactive edges as closed, the stated \(q=2\) single-edge probabilities and common updates give an ordered coupling of the two finite free FK marginals. Added isolated inactive vertices do not change that assertion.

For the infinite passage, FCS28 uses a genuine bounded spin/edge cylinder numerator at a fixed finite source. The reverse ES kernel and original free-box convergence identify each limit marginal. Compactness of the countable membership/edge product gives a subsequential coupling, and coordinatewise order is closed. Thus the proof does not assume either convergence of changing conditional kernels under changing measures or an unconstructed measurable infinite coupling.

## 10. Actual plane marking and lost connection: FCS29–30

Under any resulting \(\Pi_w\), the first t marginal is the original one. Summing the nonnegative ordered plane-mark weights in FCS29 consequently gives \(E_\mu T_\ell^2/z_\ell=1\). Plane vertices are always active. Repeated marks are connected in both t graphs and never contribute to a lost connection.

Because the two edge sets are ordered, the joint event of a connection in graph 0 and no connection in graph 1 has probability equal to the difference of the two connection probabilities. Sum this equality against the actual plane weights. The first sum is \(z_\ell\); the second is \(E_{\rho_w}H_{T_\ell^2}\). FCS20 then gives exactly FCS30. The expected difference depends only on the two marginals, although the full coupling need not be unique.

For summable \(w\), the second marginal converges in total variation by FCS19 and projection, while the first stays fixed. A weak subsequential limit of the ordered couplings therefore preserves both marginals and the order. The connection identity is then obtained anew from those marginals, without passing a global connection event through weak convergence. Summable \(\ell\) is handled by positive summation and its finite \(\ell^1\) norm. These are fixed-scale passages.

This is an auxiliary analytical coupling, not a newly revealed native current record. The extra plane marking really changes the joint law and hence generally the second allocation marginal; the text does not reset it to \(\rho_w\). FCS30 is an exact representation of the missing response, not by itself a strictly positive connection-loss theorem.

## 11. Two-point normalizers and density costs: FCS31–33

I checked H2's precise normalization in PK4 and the adopted BS3 plane/bulk interface. Here \(f,h\) are fixed, nonzero and nonnegative, \(f\) is compactly supported in the open upper half at positive distance from the plane, and \(1/2<\Delta<1\). H2 is a full-real-mesh two-point hypothesis at fixed \(c,\Delta\); the envelope in FCS31 is an explicit conditional input, also supplied from H2 by the previously proved BS16 interface.

Expanding the antisymmetric source variance gives \(\tfrac12[Q(f,f)-Q(f,\theta f)]\), as in FCS32. For upper points the reflected distance is strictly larger, and the positive difference kernel is locally integrable. Since \(f\) is nonzero and nonnegative, this limit is strictly positive. BS3 gives the positive finite plane variance; its diagonal singularity is integrable precisely in the stated \(2\Delta<2\) range.

WC27–28 bound signed bulk exponential moments using the **absolute coefficient covariance envelope**. The corresponding two-dimensional shell bound gives the plane envelope. Alternatively BS29–30 give all fixed moments directly from the same absolute envelope. A signed source's own variance is not substituted into a bound proved only for nonnegative coefficients.

In the actual fair-color coupled construction, \(M_w\), \(A_w\), and \(H_{T_\ell^2}\) are conditional expectations of \(Q_w^2,Q_w^2,T_\ell^2\), respectively. Conditional Jensen and a moment order at least \(2p\), followed by the positive lower limits of the denominators, prove every fixed \(p\ge1\) assertion in FCS33. This is a finite \(L^p\) bound on the specified hidden-sign densities. It gives neither density convergence to one nor a uniform cost for a full integer current, arbitrary selector or unbounded family of new source parameters.

## 12. Marked geometry and the Gaussian branch: FCS34–37

FCS6 and ordinary GKS give \(0\le E q_xq_y\le G(x,y)/2\). At a compact bulk source, the number of outer labels is \(O(a^{-3})\), while the close-pair shell sum is \(O((1+\epsilon/a)^{3-2\Delta})\). Multiplication by \(a^{6-2\Delta}\) gives \(C(\epsilon+a)^{3-2\Delta}\), including the repeated-mark contribution \(O(a^{3-2\Delta})\). This checks FCS34 also for \(\epsilon<a\). A component of scaled diameter at most \(\epsilon\) forces its two marks to be within that distance, proving FCS35.

For the plane marking, the first t marginal is fixed. The analogous two-dimensional shell sum gives \(C(\epsilon+a)^{2-2\Delta}\), including its diagonal, and proves FCS36 independently of the choice of ordered coupling. In these normalized bounds, the positive denominators come from H2. The order is \(a\to0\) followed by \(\epsilon\to0\), for the stated fixed source functions.

The conclusions concern source-weighted components and their marks. They do not contradict the almost-sure finiteness of every fixed-root FK component. They provide no capacity, blocking or connection-loss estimate. A lower bound obtained by forcing each edge of one long prescribed path may be exponentially small; that observation neither lower-bounds a macroscopic response nor upper-bounds the actual probability of all connecting paths.

FCS37 is the normalized form of FCS20. Its value lies in \([0,1]\) by CC's response sign and nonnegativity of the two conditional second moments. Under the **additional** Gaussian branch G, the joint fixed bulk/trace passage from BS4 gives a Gaussian pair consisting of the antisymmetric bulk source and the chosen trace. Reflection makes their covariance zero, so the limiting pair is independent. Uniform higher moments justify the covariance-of-squares passage; with FCS32 this forces the ratio to zero. H2 alone is not used to infer Gaussianity, and this compatibility result does not pay a positive amplitude.

## 13. Collision products and existing mechanisms

I directly retrieved the base [Ginibre cluster deletion](../../critical-3d-ising-conformal-limit/work/ginibre-cluster-deletion.md) at immutable commit **a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43**, blob **2574a8efa2b436e03170db8c77f6f404bdc45112**, and read its entire body, including all equations (1)–(18), the compensation warning and its restricted limiting statement. Its general complete-component factorization, boundary repair and caution about deletion-only lower bounds are real antecedents. Its normalization is the square for two independent replicas. FCS's once-counted physical plane and single physical partition sum require the separate crossing calculation actually given here. The source's finite square diagnostic was read, not rerun.

I also directly retrieved the base [replica-overlap-channel](../../critical-3d-ising-conformal-limit/work/replica-overlap-channel.md) at the same pin, blob **4331b39bcadfe518bbada51e61d73064946ab0dc**, and checked its setting and complete product passage (4)–(11), with the adjacent moment extension. The product theorem has both a specific ultraviolet \(L^2\) estimate and an exact microscopic covariance factorization from independent original replicas. It is not a theorem that arbitrary joint field convergence passes a collision-diagonal product. Physical q and r are independent only conditional on the random \(D\); averaging conditional products does not turn them into the independent-replica factorization in that source. The warning after FCS37 is therefore justified.

The fetched base fk-gaussian-dust (**a08867f3490cbea9a4d9c63a0f64b661a1d2ddf8**) and continuum-overlap-information (**3ad3b37795724d92bef32e9f603bcb6565dcf3b5**) were used here only for a bounded reading of their opening setting and final scope/gap sections. Their entire proofs were not independently re-reviewed in this task. Those scopes match the author's caution: a cluster-shape characterization or a necessary information defect on a hypothetical Coulomb branch is not an original physical-fold response floor.

The earlier actual bounded CCS/CFK readings from 017 and the author handoff identify their independent-replica prior and source bookkeeping. I do not upgrade those readings to a new full audit of their proofs, nor independently certify the author's P67 or auxiliary-source reading history. The P67 entries in this manuscript are bounded provenance and report no adopted positive premise. Empty indexed searches are not used to establish priority or absence. No source from another unit is demoted because of its unit name.

## 14. Own premises actually checked

The following local source identities were recomputed. Their roles and my current reading scope are explicit:

| Source | Frozen blob and present check |
| --- | --- |
| CC | **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac**; reread §§2–4 and the §5 passage through CC16, including raw partitions, domain FKG, monotone source functions and the original response factor |
| FE | **472d046e9bea742c81ca75decdf775766e6328f4**; previously fully authored/read and independently reviewed by response; its critical uniqueness and q-sector completion are adopted old premises, not newly independently reviewed by me |
| FSC | **c5144a3e973a41a3ca59ea42ceac1e444940565d**; reread its complete §§1–5 proof and final scope, especially the actual product, free/wired equality, finite components, reverse finite ES ingredients and countable coloring passage; still my old coauthored premise |
| PO | **33db0e6c1e14daf113b321f090b9346ea5a8e2f7**; reread §§2–3 and §8 for its signed-source pair sign, source-index interpretation and fixed-source original-state passage |
| WC | **d180a5478cda0df5ca1f3f59d9f7151a3be67430**; reread §3 and §5, in particular WC27–28; no new full audit of the historical DSS theorem |
| PK | **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**; reread §2 and the complete displayed joint fixed-trace proof and following scope in §9; no new review of its Hardy/Cramér ancestry |
| BS | **3add37a3caf73287c6cd0a1f293e3382412204d6**; reread BS16, Theorem BS3 with its complete proof, and Theorem BS4 with its complete proof and mixed-moment passage; not a new historical MMS proof audit |

The ADS critical continuity/uniqueness input remains the precise original-model input already adopted in FE. This review does not claim a fresh reading of all 33 pages or a new proof of ADS. No current source-independent uniform critical rate is assumed.

## 15. Six scope calibrations and the original gap

The manuscript passes the following distinct calibration checks.

1. **Original probability law:** \(\mu,\rho\) and the actual q/t conditional kernels remain the physical ones. The source and plane markings retain their own normalizers and changed marginals. No original independent-replica allocation prior is substituted.
2. **Repeated and absent labels:** q activity is retained, plane marks are always active, diagonal terms are counted, and zero-mass conditional kernels or zero source weights are divided only on their permitted support.
3. **Finite versus infinite geometry:** complete finite \(C\) is a cylinder event; the actual infinite law is obtained in a fixed-object limit, and countable mass one pays the marked-component total-variation passage. There is no automatic uniform growing-root tail.
4. **Sign versus amplitude:** deletion and compensation are separately nonnegative, with the actual difference retained. Global source-tilt domination is distinguished from a fixed complete-\(C\) exterior. Neither exact coupling nor macro diameter supplies the missing positive response.
5. **Scale hypotheses and costs:** \(E_\Delta\), H2 and G are distinguished; source functions, \(\ell^1\) truncations, finite \(p\) and mesh orders are fixed as stated. FCS33 does not supply small change-of-measure cost or source-family uniformity beyond its displayed class.
6. **Continuum observables:** fixed bulk/trace limits and uniform moments do not provide a collision product, a full microscopic observation-algebra limit or Gaussian exclusion. FCS37 vanishes on the separately hypothesized Gaussian branch.

The reviewed increment is a concrete conditional exterior, source mixture and compensation interface, with actual normalizers and explicit density/marked-diameter costs. A positive original normalized macroscopic response, or another valid non-Gaussian witness, is still unpaid. The original fixed pure-power exponent and normalization, all-real-mesh field convergence, all required Schwartz mixed moments, non-Gaussianity, OS/clustering, separated-point regularity and complete Möbius/SCT covariance are not established or refuted by this paper.

## 16. Decision and work record

**PASS** binds only the exact author v1 and pre-review handoff in §1, for all FCS1–37 and the intervening proofs in their stated scope. I found no required correction. The source citations are retained as prior mechanisms or explicitly conditional interfaces, and no old independent vote has been reassigned to this manuscript.

Only this new review file was written. No author body, handoff, frozen earlier file, peer unit, rule file or original input was modified. File hashing and line/byte counts were metadata operations. I ran no mathematical program, numerical simulation, enumeration, CAS, formal checker or old test. I made no Git commit, push, ref update or Forum publication. The final written review must be actually read by the author before acceptance is recorded; that future acceptance is not asserted here.
