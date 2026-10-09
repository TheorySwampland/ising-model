# Batch 90 research report: actual completion density from double-vacuum separation

**The original critical three-dimensional non-Gaussian conformal scaling-limit problem remains open.** This batch proves a comparison that gives the existing FK completion cost a more direct geometric lower bound. It does not yet prove that this lower bound stays positive at a fixed scale ratio.

The main [VCB manuscript](../work/vacuum-set-connection-completion-bound.md) and its [complete nonauthor review](../work/review-vacuum-set-connection-completion-bound.md) contain the full proof and hypotheses. Unit identity remains **Ising 3.3.2**.

## 1. A proved comparison for the actual cost

Write \(B_T=B_{\lfloor T\rfloor}\), using the original cubic boxes, and let \(K\) be a possible root set under the actual free FK measure in \(B_T\). Let \(L_T(K)\) be the already defined FBR completion cost. With \(K^+\) its closed nearest-neighbor one-neighborhood, define
\[
 q_T(K)=
 {\bf P}_\infty^\varnothing\otimes{\bf P}_\infty^\varnothing
 \bigl(K^+\not\leftrightarrow\mathbb Z^3\setminus
 B_{\lfloor T\rfloor-1}\text{ in }n_1+n_2\bigr).
\]
The currents are independent full critical vacuum currents of the original lattice model. A vertex belonging to both endpoint sets counts as a length-zero connection, so \(q_T(K)=0\) when the required boundary clearance fails.

VCB proves the pointwise inequality
\[
 \boxed{\ e^{-L_T(K)}\ge q_T(K).\ }
\]
This includes the direct-edge factor in the original completion density. It is not an estimate for a replacement cost or for an assigned auxiliary probability.

The previous [ABP](../work/actual-boundary-parity-completion.md) and [BPC](../work/boundary-cost-parity-clearance.md) descriptions share the same effective parity mechanism, after integrating unused currents and treating direct edges correctly. Their overlap is recorded in the [batch89 intake](../input/batch89-late-own88-intake.md) and is counted once. VCB adds the proved passage from that actual unequal-domain pair to the full-double-vacuum set-separation kernel.

## 2. Why completing the current domain is legitimate here

In a finite graph H, put \(A\subset H\), \(S=A\setminus K\), and \(D=H\setminus A\). The actual completion pair is a vacuum on H and an independent vacuum on S. Extend the latter by zero couplings on the common graph.

The ABP parity failure implies a support connection from K to D. Enlarge the endpoints to their closed one-neighborhoods \(U=N_H[K]\), \(V=N_H[D]\). Every missing edge of the second current domain is then internal to U or internal to V.

For the particular event \(U\leftrightarrow V\), increasing such internal endpoint couplings cannot decrease its probability. The proof expands over the union of all completed components touching one endpoint set, differentiates a partition-function quotient for the complementary graph, and applies GKS. It treats zero couplings, empty endpoint sets and overlapping endpoints separately.

This finite monotonicity principle is credited to Duminil-Copin, Lis and Qian, [Lemma 3.2](https://www.ihes.fr/~duminil/publi/2021XORII.pdf). The manuscript reconstructs the needed version. It imports no planar RSW or annulus theorem and asserts no stochastic ordering for current counts or arbitrary current events.

Completing the second current now gives a bound on the parity failure. If U and V overlap, the desired nonconnection lower bound is zero. If they are disjoint, direct K-to-D edges are absent and the original direct factor is one. These cases give the stated density inequality without dropping a physical cut factor.

For the outer-volume limit, T and K are fixed first. First exit from \(B_{\lfloor T\rfloor-1}\) depends only on finitely many edge counts in \(B_T\). Their actual current probability-generating functions converge from spin local convergence; a uniform first-moment bound gives tightness, and the resulting countable finite-coordinate laws converge in total variation. Thus the comparison passes to the original infinite vacuum pair without any unsupported continuity assertion for a global infinite-cluster event.

## 3. Averaging keeps the original root-mass law

Let
\[
 W_R(K)=|K\cap B_R|,\qquad
 d\nu_{R,T}^{\rm f}(K)=
 \frac{W_R(K)}{\chi_{R,T}^{\rm f}}\,d\phi_{B_T}^{\rm f}(K),
 \qquad
 Q_{R,T}=E_{\nu_{R,T}^{\rm f}}q_T(K).
\]
The corresponding infinite FK root-mass law is \(\nu_R\), with denominator \(\chi_R\). Set
\[
 \delta_{R,T}=1-\frac{\chi_{R,T}^{\rm f}}{\chi_R}.
\]
The already paid [FBR](../work/fk-root-mass-boundary-remainder.md) identity and VCB give
\[
 \nu_R\{K_\infty(0)\subset B_T\}
 =(1-\delta_{R,T})
 E_{\nu_{R,T}^{\rm f}}e^{-L_T(K)}
 \ge(1-\delta_{R,T})Q_{R,T}.
\]
This denominator and bias matter. Neither ordinary unweighted FK confinement nor a squared-cluster-mass calculation can replace this statement.

FBR already proves \(\delta_{R,T}\le C_B R/T\) for \(T\ge16R\), with its existing reflected-image/susceptibility source attribution retained. Hence one fixed \(c\ge\max(16,2C_B)\) pays \(1-\delta_{R,cR}\ge1/2\).

**Conditional quantitative consequence.** If, eventually on the required real-scale family,
\[
 Q_{R,cR}\ge q_0>0,
\]
then
\[
 \nu_R\{K_\infty(0)\subset B_{cR}\}\ge q_0/2,
 \qquad
 \nu_{R,cR}^{\rm f}\{L_{cR}(K)\le\log(2/q_0)\}
 \ge\frac{q_0}{2-q_0}.
\]
The manuscript proves this implication and its constants. It does not prove the displayed Q hypothesis.

VCB also gives a stronger sufficient condition separating a root-set sector from a moving double-current annulus. Both conditions remain unpaid. Its elementary forced-zero-cut lower bound is positive for each fixed eligible K but decays exponentially in surface area, so it gives no uniform q_0.

## 4. What this changes in the ongoing search

The exact object to estimate is now Q under a specified original joint experiment: first draw the free-box FK root set with its hard-box root-mass bias, then draw two independent full critical vacuum currents independently of that set. Estimate their failure to connect its closed one-neighborhood to the outer layer.

The old ABP odd-obstruction first-moment sufficient criterion is stronger in a way that this method need not pay. The immediate first-moment upper bound still has a box-volume factor; a fixed q_0 below one cannot turn it into the needed budget. The gain is instead a direct lower bound for the success probability and the actual density.

A subsequent route check observes that complete exterior FK-cluster exploration can express related weighted avoidance averages through the unreached domain's susceptibility. This is a composition of existing FBR and VCB mechanisms, not a new paid scale-uniform theorem. The associated mixed FK/double-current annulus probability still lacks a uniform lower bound. Existing FRA moment conversion and current attachment, and RBC single-current confinement plus response control, do not remove their original attachment factors. This report does not award those repeated mechanisms another result label.

A bounded later source check of van Engelenburg, Garban, Panis and Severo, [arXiv:2510.23423v2](https://arxiv.org/pdf/2510.23423v2), reads the complete Lemma 6.1 first-exit proof and its explicitly high-dimensional quantitative application. The lemma is stated for \(d\ge2\); the chosen-domain input used afterwards requires \(d\ge4\). Its three-dimensional one-arm result is conditional on existence of \(\eta\) and gives a lower bound. No usable three-dimensional upper probability estimate is imported into VCB. Further general-domain and ordered-seed work is exploratory and is not certified by this batch.

The original fixed-amplitude magnetic margin remains a separate active possibility. The previously adopted RFM comparison and MGB nonimplication keep their exact scope; neither pays that original margin.

## 5. Complete review, exact histories and actual-state continuity

The raw manuscript was formed after the verified batch87 checkpoint and frozen at 09:59:33 UTC, before later BPC/ACT/RFM intake. Its immutable ABP sources were already actually saved, but the subsequent publication89 is a separate event. These historical distinctions remain in the original text and the reversible map; later navigation prose adds no premise.

Root and batch85_current_core are coauthors. batch85_energy_bridge completed the entire raw review, then read the complete actual canonical and map and verified both full replacement directions. Verdict: **PASS, zero required mathematical, normalization, source-attribution or scope corrections**. All 26 complete mathematical displays are byte-identical.

| Object | Actual Git blob | Bytes / LF |
| --- | --- | ---: |
| Author raw | dc9eb89ceb7ef6aa2db2cb7670e6cfa1819c317d | 32,675 /378 |
| Complete raw-review prefix | 20f3486a43c8a706f018a2864477ac462c9b4484 | 23,605 /154 |
| Canonical | 765ed186afbae5e615000e8762f5c478e34c4028 | 33,651 /378 |
| Reversible canonical map | 7be484a46c9f0905a6a2ee43d11ced3b8353351f | 6,803 /91 |
| Complete final review | f4aa3b6b1389c1f0c6db12361c1ac8de52d619f6 | 27,631 /179 |

The [source index](../input/batch90-source-index.json) preserves full SHA-256 identities, complete initial and clarified drafts, five exact pre-freeze prose replacements and the full freeze suffix. Those historical drafts are not extra saved review subjects. The final review preserves its entire separately actual prefix. Root read/adoption and text-identity checks add no independent review vote.

No mathematical program, simulation, numerical fit, symbolic checker, finite-current enumeration or formal proof assistant was run. Publication preparation checks full backups, UTF-8/LF/CR formatting, complete hashes, links and the reversible map. The latest-parent publication guard preserves all undeclared leaves; actual commit-body readback and the subsequent two-file handoff are later operations with their own receipts.

## 6. Original goal and remaining gap

The [original problem](../input/problem.md) asks for a fixed pure-power, full-real-mesh non-Gaussian scaling limit of the critical free nearest-neighbor Ising model on \(\mathbb Z^3\), all real Schwartz mixed moments, the complete scalar OS axioms including clustering, smooth normalized separated kernels and full finite-image Möbius covariance including special conformal transformations.

The new pointwise comparison is a step within the geometric non-Gaussianity route. It does not establish Q's fixed-ratio positivity, the critical Binder amplitude, the fixed scaling exponent and normalization, uniqueness through all real meshes, or the complete conformal/OS field theorem. The existing mixed-moment transfer remains available once the correctly normalized field-law convergence is obtained; this batch does not reopen an independent UI requirement.

The next research decision remains concrete: estimate the actual joint Q experiment at one fixed c, or find an independently justified original-model route to the missing magnetic amplitude. New source and finite-graph identities must be checked against those quantitative requirements before being counted as closure.
