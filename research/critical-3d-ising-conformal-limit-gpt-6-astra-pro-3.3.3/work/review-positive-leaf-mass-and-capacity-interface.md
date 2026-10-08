# Independent review of the positive leaf average and capacity interface

2026-10-08 UTC. Reviewer: new_unit_intake. Unit: Ising 3.3.3.

## 1. Verdict, objects, and independence

**PASS for the stated mathematical scope of PL and CI v1.** No mathematical repair is required before adopting these two frozen texts. This is one complete nonauthor review of the pair, with one independently written finite checker. It does not add review votes to PT, RC, IB, NB, SCO, NT, TB, FE, or their ancestors.

The exact reviewed author objects are:

| Object | Bytes / raw LF | SHA-256 | Git blob |
| --- | --- | --- | --- |
| PL, positive-leaf-mass-on-the-old-tree-family.md | 12207 / 245 | df9828a7e7552a725ce2b62bd329ff0e310a9324c9608bccd33e659b77896f1b | 2edbd76aeb19b4a72295a1ef05d3c1131c9520ed |
| CI, single-positive-capacity-interface.md | 19609 / 374 | 0308337490158792997ade6a370f2bbe16a2ee291ac60417c228a12c8819bf36 | 9221cece5018a28e9baff77197da7824d6d7b967 |

Both identities match positive-tree-capacity.freeze.json. Both manuscripts were read completely, and their substantive derivations were reconstructed rather than inferred from titles or old review verdicts. The reviewer did not write, suggest, or derive PL's tree calculation or CI's application argument before receiving the frozen review task. A prior narrow peer intake concerned whether particular P24/332-b71 objects already defined a complete single-current component. That intake was not a contribution to the present tree or capacity derivation.

The reviewer separately authored the CP critical-passage extension, which is being reviewed by another agent. The present verdict does not rely on CP. FE and its existing review were read completely during that earlier task; their unchanged identities are retained here as adopted passage sources. The reviewed PT text itself also supplies the passage used by CI.

There was one provenance-label defect, not a mathematical defect: source-manifest.json recorded its commit ID as tree_sha. The reviewer independently read the Git commit and complete recursive tree, reported the error, and the author supplied source-manifest-correction.json without changing the original manifest or either frozen manuscript. Section 9 records the exact correction. This review adopts that separate correction; it does not silently repair the source archive.

The accepted new content is an exact conditional and source-averaged positive-component leaf calculation on the expressly credited old tree family, together with a careful application ledger for the actual single-current visits and capacity. It does not prove a positive critical Binder amplitude, an actual three-dimensional occupation floor, or the original non-Gaussian conformal limit.

## 2. PL: source law, parity, and repeated physical marks

Fix an integer branching factor \(b\ge2\), depth \(L\ge1\), and the complete rooted \(b\)-ary tree. Let \(I_L\) be its leaves, \(N=b^L\), and retain exactly the old source \(w=1_{I_L}\). The coupling is fixed as \(L\) varies:

\[
 t=\tanh J=b^{-1/2},\qquad
 c=\frac{b-1}{b},\qquad s=\sqrt c=\operatorname{sech}J.
\]

The tree covariance is \(G(x,y)=t^{d(x,y)}\). For one fixed leaf \(x\), a distinct leaf \(y\) with most recent common ancestor at depth \(k\) has \(h=L-k\), distance \(2h\), and covariance \(b^{-h}\). There are
\((b-1)b^{h-1}=cb^h\) such leaves. Their total covariance is exactly \(c\) for each \(k=0,\ldots,L-1\). Including \(y=x\), this gives

\[
 \chi_L=\sum_{y\in I_L}G(x,y)=1+cL,\qquad
 V=N\chi_L.
\]

Consequently the unchanged ordered physical source law has

\[
 \Pr(a=b)=\chi_L^{-1},\qquad
 \Pr\{\operatorname{MRCA}(a,b)\text{ has depth }k\}
       =c\,\chi_L^{-1}.
\]

These are probabilities after averaging over all first marks. No source pair is conditioned away, and repeated marks retain their marked vertex even though their parity source is empty. The diagonal subtraction later used in CI9 is consistent with this convention.

On a finite tree, the parity edge set with source \(a\triangle b\) is unique. For distinct marks it is their unique path \(P_{ab}\). Conditional current counts are independent edge by edge after this parity constraint has been fixed: odd path edges are necessarily positive, and every off-path even edge is positive with probability

\[
 q=1-\operatorname{sech}J=1-s.
\]

For a repeated pair, all edges have even parity and the retained marked root still determines its positive component. This is the complete positive-support component of the first current. It is not an odd component and is not the union with a second current.

The two convenient ratios satisfy exactly

\[
 r=bq=\frac1{1+s}<1,\qquad
 z=bq^2=\frac{1-s}{1+s}<1.
\]

For comparison, adding an independent vacuum makes an off-path edge open with probability
\(1-\operatorname{sech}^2J=t^2=1/b\). The padding identity itself is already supplied by SCO. PL's new calculation uses it on the old NT/TB source family and computes the ensuing observer average.

## 3. PL: all leaf classes and the limit

For distinct marks with parameters \(h=L-k\), a leaf \(u\) lies in the first positive component exactly when every off-path edge of \(P_{au}\) is positive. Its conditional probability is \(q^{|P_{au}\setminus P_{ab}|}\). Linearity of expectation is sufficient; no independence of the different leaf indicators is assumed.

The following four classes exhaust all leaves:

| Class | Count and required padding | Contribution |
| --- | --- | --- |
| The two physical source leaves | Both are on the forced path | \(2\) |
| Side branches on the two source arms, height \(1\le j<h\) above a source leaf | \(2(b-1)b^{j-1}\) leaves; each needs \(j\) off-path edges | \(2c r^j\) |
| Unused child branches of the MRCA | \((b-2)b^{h-1}\) leaves; each needs \(h\) off-path edges | \((b-2)r^h/b\) |
| Side branches at an ancestor \(\ell\) levels above the MRCA, \(1\le\ell\le k\) | \((b-1)b^{h+\ell-1}\) leaves; each needs \(h+2\ell\) off-path edges | \(c r^h z^\ell\) |

The last edge count includes the \(\ell\) upward edges from the MRCA as well as the \(h+\ell\) edges down the other branch. Omitting the upward part would change the answer. With it retained, the exact conditional mean is

\[
 M_{h,k}
 =2+2c\sum_{j=1}^{h-1}r^j
   +\frac{b-2}{b}r^h
   +cr^h\sum_{\ell=1}^{k}z^\ell,
\]

which is PL7. For a repeated pair, the root leaf contributes one. Leaves whose MRCA with that root is \(\ell\) levels above it occur in number \((b-1)b^{\ell-1}\), and require \(2\ell\) positive even edges. Thus

\[
 M_{\rm rep}(L)=1+c\sum_{\ell=1}^{L}z^\ell,
\]

which is PL8. In particular repeated marks do not give a component with zero observer mass.

The uniform bound can be checked independently of the closed formula. Force both root-to-source paths open, retaining the same independent even-edge variables on the remaining edges. This enlarges the true component. At each height there are at most two forced vertices and at most \(b-1\) unused child branches per such vertex. At most two leaves are forced. The resulting first moment is bounded by

\[
 2+2c\sum_{j=1}^{L}r^j
 \le 2+\frac{2cr}{1-r}
 =2+2\sqrt c=:M_\infty.
\]

The argument also covers a repeated pair by using one root-to-source path and the same upper bound. It changes only a comparison configuration, not the source-pair distribution.

Returning to that original distribution gives PL10 exactly:

\[
 \mathbb E|T\cap I_L|
 =\frac{M_{\rm rep}(L)+c\sum_{h=1}^{L}M_{h,L-h}}{1+cL}.
\]

The identity used for the limit is also exact:

\[
 M_{h,k}-M_\infty
 =r^h\left[
       \frac{b-2}{b}-\frac{2c}{1-r}
       +c\sum_{\ell=1}^{k}z^\ell
      \right].
\]

For fixed \(b\), the bracket is bounded uniformly in \(k\), because \(z<1\). Summing its product with \(r^h\) over \(h\ge1\) costs a finite constant, because \(r<1\). The repeated-pair contribution and its difference from \(M_\infty\) are bounded as well. Division by \(1+cL\) therefore proves the analytic estimate

\[
 \mathbb E|T\cap I_L|
 =2+2\sqrt{\frac{b-1}{b}}+O_b(L^{-1}).
\]

The limit is not obtained by a numerical extrapolation. The independent finite checker described below checks the exact conditional formulas and averaging algebra; the geometric-tail argument above proves the asymptotic statement for all depths.

For the same source, the old odd component contains exactly two leaves on distinct pairs and one on repeated pairs, so its mean is \(2-\chi_L^{-1}\). For the old full augmented component, its exact one-visit formula gives
\(\sum_{u\in I_L}F_u^2/V=N\chi_L^2/(N\chi_L)=\chi_L\).
Therefore

\[
 \frac{\mathbb E|T\cap I_L|}{\mathbb E|C\cap I_L|}
 \longrightarrow0.
\]

Already \(b=2\) gives a bounded-degree, fixed-finite-coupling family, with positive mean tending to \(2+\sqrt2\) and augmented mean \(1+L/2\). This disproves a uniform positive lower fraction for this deterministic leaf-observer mass across all finite ferromagnets under the same original source-pair averaging.

The conclusion does not apply to the prescribed critical cubic graph and full bulk Gaussian sources. Nor is it an upper bound for every possible capacity or trial measure on \(T\). NT20's separate weak-coupling forest limitation was inspected and remains in force; PL does not assert that its divergent tree susceptibility can be installed at the actual cubic critical coupling.

## 4. CI: the already paid PT bound and the RC upper inputs

CI correctly preserves the three nested sets \(S\subset T\subset C\): marked odd first-current component, complete positive first-current component, and full sourced-plus-vacuum component. The existing same-unit PT manuscript owns the bound

\[
 E_w\operatorname{Cap}_v(T)
 \le\Pr(T\cap C'_v\ne\varnothing)
 \le 2\delta_{w,v}-\delta_{w,v}^2
\]

and the corresponding original-spin prediction inequality. The physical \(\delta_{w,v}\) is a joining event in the union of the two sourced currents, retaining their physical marks. It must not be replaced by intersection of their separate one-color components.

For a complete positive first-current record, all crossing first-current counts are zero and the exterior current is vacuum on \(D=G\setminus T\). The actual avoidance identities are

\[
 1-h_T=s_D E[a^2],\qquad
 1-\rho_T=s_D E[a],\qquad
 s_D=V_v^D/V_v.
\]

The complete-record partition ratio \(a>0\) is at most one. The case \(s_D=0\) is handled before division. Cauchy–Schwarz supplies the PT upper bound after averaging the unchanged first law. This is the existing PT calculation, including its improvement over the old odd record's extra crossing factor. NA and NP were checked specifically for this distinction: their first record is the marked odd set, and their avoidance formula contains that extra factor. CI does not claim that the older authors had used a complete positive record.

CI3 also has the correct direction: the capacity lower estimate for \(C\setminus T\) comes from subadditivity and subtracting the paid upper bound on \(T\). It does not transfer a lower bound from \(C\) to \(T\).

For the critical application, all RC/IB scale claims are restricted to their stated fixed SQ scale list, with their associated assumptions and constants. CI does not create a statement for all real scales or every arbitrary subsequence. At each such real \(R\), it retains the full Gaussian source \(w\), the actual translation-invariant critical covariance, and

\[
 F_i=(Gw)_i,\quad \lambda=F_0,\quad
 V=w^TGw,\quad q_i=w_i/\lambda.
\]

Only the observer is restricted to the finite set \(B_R\); the source is not replaced by a compactly supported one. RC's Gaussian comparisons \(F_i\le\lambda\), \(F_i\ge\lambda w_i\), and \(V\asymp\lambda R^3\) concern this actual source.

The inherited facts are the full-\(C\) one-visit identity and upper two-visit bound

\[
 \Pr(i\in C)=F_i^2/V,\qquad
 \Pr(i,j\in C)\le 2F_iF_jG_{ij}/V.
\]

Containment \(T\subset C\) gives the second inequality as an upper bound for \(p_{ij}^+=\Pr(i,j\in T)\). It does not give the first identity for \(p_i^+\). With
\(\mu_i^+=q_i1_{\{i\in T\cap B_R\}}\), \(m_R^+=\sum_i\mu_i^+\), and \(a_R^+=Em_R^+\), this yields

\[
 E(m_R^+)^2
 \le \frac2{\lambda^2V}
       \sum_{i,j\in B_R}w_iw_jF_iF_jG_{ij}
 \le 2.
\]

RC's positive first mass for \(C\) uses its exact one-visit identity, which is missing for \(T\). CI identifies this loss rather than transferring a lower probability through a set inclusion.

## 5. CI: marks, deletion, energy, and the actual physical capacity

The two physical marks always lie in \(T\), including a repeated pair. Under the original ordered source mixture,

\[
 p_i^+\ge\Pr(a=i\ \text{or}\ b=i)
        =(2w_iF_i-w_i^2)/V.
\]

The \(w_i^2/V\) subtraction is exactly the repeated-pair mass and uses \(G_{ii}=1\). The resulting lower bound for \(a_R^+\) is
\(\sum_{B_R}(2w_i^2F_i-w_i^3)/(\lambda V)\).
Using the RC Gaussian comparisons, \(\lambda\ge1\), and Gaussian sums over \(B_R\), this particular deterministic contribution is bounded above and below by constant multiples of \(1/\lambda\). It is a lower certificate of that size, not an upper bound for the actual \(a_R^+\).

CI11 is a valid averaging of SCO's fixed-pair vertex-deletion inequality. Distinct marks outside \(D\) retain their raw weight \(w_aw_bG_{ab}/V\); a mark in \(D\) gives a certain hit and zero deleted-source term. A repeated pair outside \(D\) has zero covariance loss. A zero-correlation channel has zero original mass and zero deleted covariance by monotonicity. Summing therefore yields the displayed original-law lower certificate
\(1-V_{G\setminus D}(w)/V_G(w)\), with no surviving-source reweighting.

CI12 likewise averages the old single-edge certificate. Its exact thermal form follows by writing

\[
 \frac{V_{G\setminus e}}{V_G}
 =\frac{\cosh J_e-\sinh J_e\,E[X_w^2\sigma_u\sigma_v]/V_G}
        {\cosh J_e-\sinh J_eG_{uv}}.
\]

The denominator is a positive partition-function ratio. Subtracting this fraction from one gives precisely the coefficient of \(\partial_{J_e}\log V_G\) in CI12. GKS gives a nonnegative derivative, and the denominator is at most \(\cosh J_e\), establishing the further \(\tanh J_e\) lower coefficient. Repeated-pair derivatives vanish. These are applications of SCO, with no newly proved scale lower bound.

The Riesz energy upper estimate in CI13 follows pathwise from \(T\subset C\), or directly from the inherited upper two-visit estimate. It retains \(0<\alpha<3/2\), the RC scale assumptions, and the regularized diagonal. To check all constants in CI14, write \(a=a_R^+>0\). Paley–Zygmund and \(Em^2\le2\) give
\(\Pr(m\ge a/2)\ge a^2/8\).
Markov's inequality at energy level \(16K_\alpha/a^2\) costs at most \(a^2/16\). On the intersection, normalizing \(\mu^+\) by its mass gives

\[
 \operatorname{Cap}_\alpha(T\cap B_R)
 \ge a^4R^\alpha/(64K_\alpha)
\]

with probability at least \(a^2/16\). No independence of mass and energy is used. A positive uniform first-mass mean would give the stated positive-probability Riesz capacity conclusion; CI does not prove that premise.

For the actual physical kernel
\(K_R^F(i,j)=VG_{ij}/(F_iF_j)\),
CI15 retains the true energy

\[
 {\cal B}_R^+
 =\sum_{i,j\in B_R}q_iq_jK_R^F(i,j)p_{ij}^+.
\]

It does not replace that energy by the full-\(C\) bubble. The inherited upper bound gives

\[
 {\cal B}_R^+
 \le\frac2{\lambda^2}\sum_{i,j\in B_R}w_iw_jG_{ij}^2
 =:\mathfrak B_R
 \le C\left[1+\log_+\left(R^4/\lambda^2\right)\right],
\]

where the last step is the already published IB17 on the same scales. RC's earlier logarithmic bound is an alternative, not an additional result of CI.

The pathwise capacity trial inequality is
\(m^2\le\operatorname{Cap}_R^F(T\cap B_R)E_{\rm sample}\).
If the mass vanishes the statement is immediate. Otherwise it follows by using \(\mu^+/m\) as a probability trial measure. Cauchy–Schwarz in the original current law then gives

\[
 (a_R^+)^2
 \le E\operatorname{Cap}_R^F(T\cap B_R)\,{\cal B}_R^+
 \le(2\delta_R-\delta_R^2){\cal B}_R^+
 \le(2\delta_R-\delta_R^2)\mathfrak B_R.
\]

The physical capacity here is PT's source-normalized capacity: the change of variables
\(\nu_i=b_iF_i/\sum_jb_jF_j\)
identifies the two variational definitions for nonnegative trials. Set monotonicity then permits the PT upper budget on \(T\).

The two remaining losses identified by CI are real. A positive \(a_R^+\) plus a logarithmic physical energy estimate may still give only a vanishing inverse-logarithmic defect bound. Conversely, a smaller true energy \({\cal B}_R^+\) could compensate for a vanishing \(a_R^+\), so a positive first-mass mean is not necessary for every capacity strategy. The lower two-visit estimate for \(C\) in IB19, and its lower bubble comparison, cannot be transferred to \(T\). CI correctly declines to assume such a comparison.

## 6. CI: conditional allocations and the exact remaining factor

The conditioning in CI18 is on a genuine original full augmented record
\({\cal R}=(a,b,K,N)\), where \(K=C_a(n_1+n_2)\) and \(N\) is the total internal integer current. The second current is vacuum, all crossing total counts are zero, and
\(\partial N=a\triangle b\).

For any feasible first-current allocation \(0\le k\le N\) with
\(\partial k=a\triangle b\), the second allocation \(N-k\) automatically has empty boundary. The product current weight factors as

\[
 \prod_e\frac{J_e^{N_e}}{N_e!}\,
 \prod_e{N_e\choose k_e}.
\]

The first product, source coefficients, and exterior partition factors do not depend on the allocation. Consequently the conditional law is exactly proportional to the second product subject to the displayed parity constraint. CI does not assert independent edge allocations on a general graph.

Because the first current cannot leave \(K\), averaging its conditional rooted-component visits under this unchanged full-\({\cal Q}\) record law gives the actual \(p_i^+\) and \(p_{ij}^+\) in CI19. The feasible allocation \(k=N\) has positive weight and connects every vertex of \(K\) to its marked root, including an isolated root. Thus each conditional one-visit factor is positive on \(K\), without a scale-uniform lower bound.

The fixed-total path example in CI20 is exact. With a repeated marked root at one endpoint and \(N_e=2\) on every edge, tree parity requires first counts 0 or 2 on every edge. The two binomial weights are both one; the allocations are independent only in this special example. Reaching distance \(j\) requires all first \(j\) edges to be positive, hence probability \(2^{-j}\). Reaching both distances \(i,j\) requires positivity through \(\max(i,j)\), hence probability \(2^{-\max(i,j)}\). The ratio to the product of marginal probabilities is \(2^{\min(i,j)}\), unbounded over these records. This is a conditional allocation example, not an estimate of its weight in the actual critical Gaussian experiment.

For CI21, put \(c_{\cal R}^+(i)=-\log\pi_{\cal R}^+(i)\). On the retained bounded-cost part the factor is at least \(e^{-H}\); on the discarded part it is at most \(e^{-H}\). The full-\(C\) expected observer mass is at most one. This gives exactly

\[
 e^{-H}L_R(H)\le a_R^+\le L_R(H)+e^{-H}.
\]

The precise uniform statement is

\[
 \liminf_{R\in{\rm SQ},\,R\to\infty}a_R^+>0
 \quad\Longleftrightarrow\quad
 \exists H<\infty:
 \liminf_{R\in{\rm SQ},\,R\to\infty}L_R(H)>0.
\]

For the forward implication, choose one fixed \(H\) so that \(e^{-H}\) is smaller than half a positive eventual lower bound for \(a_R^+\); the reverse implication follows from the first inequality. This spells out the quantifiers in CI's prose. It is not an additional estimate on the allocation cost or its tail.

## 7. Limit passage and source boundaries

CI uses a sourced-plus-vacuum completed record, which is already within FE's two-current theorem and the adopted PT passage. It does not need the newer SC three-current common-record theorem or CP. The relevant order remains: fix finitely many physical marks, take free outer-box limits in the prescribed critical state, then restore the summable full Gaussian source at a fixed real \(R\), and only subsequently vary \(R\) on the stated scale list.

Complete-record total-variation convergence is sufficient for the new allocation identity. Conditional on a fixed finite total-count record, the binomial allocation kernel depends on that record only, so the same Markov kernel can be retained in the limit. The countable record law includes the rooted set, its full internal counts, and physical marks. At fixed \(R\), the observer set \(B_R\) is finite, all \(F_i>0\), and the masses and energy observations in CI are bounded by constants allowed to depend on that fixed \(R\). This is enough for their passage; there is no demand for a source-uniform volume threshold or a uniform conditioning probability over growing holes.

The Gaussian source cutoff restores the full source coefficients and their actual variance normalizer. It does not convert a compact observer into a compact source, and no height, endpoint separation, or late-stop bias is introduced. There is no infinite-volume partition function in the new allocation argument and no assumption that a union of four currents is finite.

These qualitative passages establish that CI's finite formulas refer to the actual prescribed infinite-state objects. They supply neither the positive lower mean in CI8 nor a matched lower capacity scale in CI17. The original fixed-power, full-real-mesh, non-Gaussian conformal scaling limit remains open.

## 8. Provenance and exact reading scope

All units were evaluated by their definitions, assumptions, proofs, and source identities. Unit number supplies no priority or authority. The following are this reviewer's reading boundaries, not copied assertions about what the author read.

| ID | Body and exact Git blob | Reviewer reading and use |
| --- | --- | --- |
| NT | native-thermal-response-and-even-remainder.md; 4ecd4d23b52fc9326c8d4e9a282d04e1aca5e241 | Lines 165–255, including the complete NT18–NT20 tree section. Old family, old odd/augmented separation, and the weak-coupling forest limitation. Earlier body not reread for this review. |
| TB | native-tree-potential-information-calibration.md; 8a52acf6efb56a6af44759c9657bb9befb4802f7 | Full 220 LF body. Old physical endpoint/MRCA distribution and old tree observables; latter boundary/information observables are distinct from PL's new padded leaf mean. |
| SCO | single-current-occupancy.md; a7a78599ff9c6c0a09e032e6a7ca56a605fe14b9 | Full 460 LF body. Complete single-current exterior, exact positive-even padding, deletion/edge response, and the old pointwise branch counterexample. |
| SCO review | review-single-current-occupancy.md; d01a9d789f10b8e75619e8f78152e8064289d61a | Full 295 LF body. Existing proof review and its limits; no new vote assigned to that source. |
| RC | original-component-riesz-capacity.md; f69e616b5f9132d285a33df8bd3cc67958c647dd | Full 251 LF body. SQ assumptions, actual full-source observer, upper two-visit estimate, first-mass use, and energy/capacity derivation. |
| IB | mixed-envelope-capacity-bounds.md; fae51cf77c23b866f732ae2cbf0a3a7ba0048a0b | Full 239 LF body. Same-scale mixed-envelope upper bubble and the distinct lower two-visit comparison for \(C\). |
| NB | native-mean-bubble-bridge.md; f0797b11651fb04ea370486565a62f087bd3ea19 | Full 307 LF body. Already existing arbitrary-observer capacity/Cauchy mechanism and its odd-native application. |
| NA | native-augmented-collision.md; 2054dd3117b45bc616415c53e01df5fb7f92c416 | Lines 1–180 in this review. Odd-record definition, exact crossing and partition factors, finite comparison, and selected-state passage. Later exponent sections not used. |
| NP | native-prediction-hit-kernel.md; fe778f350455c9d04d3357d7e81571d00ab7e121 | Lines 187–274 in this review for the odd-native definition and NA interface. Prior CP reading of the identical blob covered 1–80, 331–445, and 458–532. No full NP reading is claimed by this reviewer. |
| PT | single-current-positive-component-prediction.md; 5586b35a10d8bdb0cb18f779bf27400ae2d91c76 | Full 241 LF body. Existing complete-positive prediction/collision theorem, actual capacity, residuals, and ordered limit passage. |
| PT review | review-single-current-positive-component-prediction.md; bb12222d516babfd6ba623ff1992ef5279d01492 | Full 220 LF body. Existing complete nonauthor review, read as an adoption source. |
| PT audit | single-positive-current-source-audit.md; dc8792465cef29d769d43357e7ca6758e8ab2524 | Full 107 LF body. Exact concurrent adoption/role limits; its additional peer intake is not a proof input here. |
| FE | fixed-source-current-exhaustion.md; ad7106aa37f4f4c93936551281544bfd02c55d45 | Full 215 LF body already read in the prior CP task; unchanged byte identity reverified here. Adopted arbitrary finite-source two-current complete-record convergence. |
| FE review | review-fixed-source-current-exhaustion.md; 785fc45babbcec0e1648d93e2621050436a40b68 | Full 139 LF body already read in the prior CP task; unchanged identity reverified here. Existing review only. |

The selected fixed GitHub paths, commit URLs, bytes, hashes, and these exact ranges are recorded in source-read-scope.json and remote-source-pins.json. The file source-strings.json retains the exact decoded UTF-8 bodies with a byte-preserving replay check. Reading a full review or source audit is not a fresh audit of every primary paper cited in it. No uninspected primary result, whole-repository absence claim, or global literature-priority claim is inferred.

Within those inspected sources, NT/TB own the old tree and physical source law; SCO owns the positive-padding identity and pointwise branch loss; PT owns the complete-positive prediction theorem; RC/IB/NB own the generic capacity and observer mechanisms. The newly checked PL contribution is its conditional padded leaf counts and original-source average/limit. CI's additional content is their explicit application ledger with the actual missing one-/two-visit factors. These attributions are adequate and should be preserved.

## 9. Independent computation and identity evidence

The reviewer wrote check_positive_tree_independent.py without opening, importing, copying, or executing the author's retained PT helper. Its PL oracle constructs each finite tree graph and uses breadth-first search to recover actual path edge sets. For each ordered source pair and each observer leaf it sums the exact probability
\(q^{|P_{au}\setminus P_{ab}|}\).
The oracle does not use PL7 to generate its answer; PL7 and PL8 are the formulas against which that graph-derived answer is compared.

Arithmetic uses rational coefficients in \(\mathbb Q(\sqrt{(b-1)/b})\). The assertions use exact field arithmetic and exact sign comparisons. Decimal fields in the JSON report are for display only. All positive-even current counts in PL are integrated analytically through their parity distribution before the graph computation; there is no cutoff in those integer counts and no Monte Carlo.

| Check family | Exact finite scope | Result |
| --- | --- | --- |
| Tree conditional and source-average checks | \(b=2,\ L=1,\ldots,5;\ b=3,4,\ L=1,\ldots,3;\ b=5,\ L=1,2\). Thirteen fixtures, 7201 ordered physical pairs, 339941 conditional observer paths. Checks PL7/8/10/11, the uniform conditional bound, every MRCA sector, all repeats, and the old odd and augmented means. | All passed. |
| CI20 fixed-total allocations | Paths of lengths 1 through 6, declared \(N_e=2\), every candidate first allocation enumerated and parity-filtered with exact binomial weight. Checks every one- and two-visit probability. | All six passed. |

The latter calculation exhausts allocations conditional on the specified total record. It does not truncate an unconditional current law and does not estimate how often the record appears at criticality. The nineteen finite fixtures check formulas and distinct edge-count/normalization failure modes. They are supporting evidence; the analytic arguments above establish the unrestricted finite identities and the asymptotic limit.

Identity checks are separate from those mathematical fixtures. The independently retrieved commit/tree evidence is:

| Snapshot | Actual tree | Complete entry count |
| --- | --- | --- |
| b8490728fd7e6368fde0f9ba0a750b19ee18b92c | b05bd4b780b8533da48680146c9e4ac5091d1694 | 5134, truncated false |
| 3af321246c5c24f3961748deda8c5d8b2675df69 | a8a07bbcf03c37912bd1351ad94f96eeb82c674b | 5164, truncated false |

The first author manifest's tree_sha should refer to b05bd4b780b8533da48680146c9e4ac5091d1694, as the separate author correction now states. Its fixed commit and all inspected per-file blobs remain the same. The second snapshot contains PT; it is not asserted here to be PT's publishing commit. Selected file blobs were independently recomputed from raw local bytes and matched to these complete remote trees.

No author manuscript, other unit, repository worktree, or remote object was modified for this review. The evidence files and this review are in a separate scratch directory. The final review freeze binds these reviewed inputs, the source archive, the independent checker and report, and the identity replay separately.

## 10. Adoption boundary

PL and CI can be adopted with the separate manifest correction and the stated provenance intact. The finite proof and exact source average are complete; the application correctly distinguishes upper energy inheritance from the missing first-visit or matched capacity scale.

The next unresolved mathematical input is a quantitative estimate for the actual critical Gaussian source law: a useful lower single-current occupation mass, a matched smaller true occupation energy, or another trial measure with positive mean actual-covariance capacity. The tree computation rules out the stated uniform all-graph mass shortcut. It does not settle any of those three-dimensional alternatives.
