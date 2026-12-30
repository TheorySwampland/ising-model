# Source separation for the original ordinary-fold route

Research date: 2026-10-08 (Asia/Shanghai). Unit: **Ising 3.3.1**.

The ordinary-fold route now has two proved source restrictions. On every sufficiently large real scale, a diverging sublinear separation removes only an additive vanishing part of its original-variance certificate. On a specified positive-density record set, a fixed macroscopic separation removes at most a small fraction of the original fourth defect. Neither result supplies the still-missing positive collective connector amplitude.

The [fixed original problem](../input/problem.md) is unchanged. Its fixed pure-power normalization, full-sequence field law and moments, non-Gaussianity, final OS requirements and full conformal covariance remain separate obligations. **O1–O5 are all open.** The [plan](../input/research-plan.json), [status](status.md) and [entry](../ENTRY.md) identify one active route and the distinct count-entropy challenger.

## 1. The retained original quantity

For the original critical free state, original fixed positive profiles \(w=u+v\), and \(u_R(x)=u(x/R)\), keep

\[
V_R=\mathbb E M_{w_R}^2,\qquad
\delta_R=\frac{-\kappa_4(M_{w_R})}{2V_R^2},\qquad
\Gamma_R=\limsup_{n\to\infty}\frac{\max_\eta I_{n,R,\eta}}{V_R^2}.
\]

Here \(I\) is the full positive four-source sum of the two conditional FK connector factors in the fixed ordinary spatial fold. Its allocation law, complementary color domains and common reveal past remain unchanged. The maximum is over deterministic orders in each finite symmetric free box; the free outer limsup is taken at fixed \(R\). The quantity \(\Gamma_R\) is not declared to be a probability measure or the mass of a limiting connector process.

The preceding [OF theorem](../work/ordinary-fold-connector-defect-interface.md) proves

\[
\delta_R\ge4b_{\beta_c}\Gamma_R,
\]

with its explicit positive constant and [independent review](../work/review-ordinary-fold-connector-defect-interface.md). The active sufficient estimate remains a positive all-tail liminf of the certificate. No reverse comparison \(\Gamma_R\ge c\delta_R\) is known.

## 2. Removing close pairs on every large real scale

The [complete MS proof](../work/ordinary-fold-mesoscopic-source-separation.md), [independent review](../work/review-ordinary-fold-mesoscopic-source-separation.md) and [source record](../input/sources/ordinary-fold-mesoscopic-source-separation.json) give

\[
\boxed{0\le\Gamma_R-\Gamma_R^{\mathrm{sep}}
\le\frac{C}{[\log(2+\chi_R)]^2}\longrightarrow0,}
\]

where

\[
\chi_r=\sum_{\|x\|_\infty\le r}\mathbb E\sigma_0\sigma_x,
\qquad
r_R=\max\left\{1,\left\lfloor
\frac{\sqrt{\chi_R}}{\log(2+\chi_R)}\right\rfloor\right\},
\]

and \(\Gamma_R^{\mathrm{sep}}\) retains only source quadruples whose six pairwise lattice distances exceed \(r_R\). The actual critical infrared bound and susceptibility divergence imply

\[
r_R\to\infty,\qquad r_R/R\to0.
\]

Three steps make the result uniform in the two operations defining \(\Gamma_R\). First, the peer finite six-partition theorem applied to four independently chosen delta profiles gives the pointwise positive kernel bound

\[
0\le i_{n,\eta}(x_1,x_2\mid x_3,x_4)
\le\frac{3}{4b_{\beta_c}}K_{4,n}(x_1,x_2,x_3,x_4).
\]

This is not coefficient extraction from a single equal-profile quartic inequality. It permits repeated formal source labels and does not assume that the positive-rung allocation is invariant under color complementation.

Second, physical four-point switching gives \(K_{4,n}\le2G_n(x_i,x_j)G_n(x_k,x_l)\) for any pairing, including repeated marks. An elementary cube decomposition proves \(\chi_{2m}\le512\chi_m\) and

\[
V_R\asymp_w R^3\chi_R
\]

on every sufficiently large real scale. It uses translation invariance, covariance positivity and the \(L^2\) triangle inequality, with no selected-scale or power-law premise.

Finally, summing over each of the six possible close pairs gives

\[
\frac{I^{\mathrm{near}(r)}_{n,R,\eta}}{V_R^2}
\le C\frac{\chi_r}{\chi_R},
\]

uniformly in every containing free box and deterministic reveal order. Therefore the estimate survives the difference of the two separately optimized finite sums and then their outer limsups. Taking the displayed \(r_R\) gives the claimed vanishing error.

The full and separated certificates have the same liminf, limsup and vanishing branches. In particular,

\[
\liminf_R\Gamma_R>0
\quad\Longleftrightarrow\quad
\liminf_R\Gamma_R^{\mathrm{sep}}>0.
\]

This is an additive theorem. It does not imply that their ratio tends to one when \(\Gamma_R\) is small. The scaled source points may still approach partial diagonals because \(r_R/R\to0\).

## 3. Fixed macroscopic separation on the peer record set

The [FCB derivation and complete source intake](../work/ordinary-fold-record-source-separation.md), [new independent review](../work/review-ordinary-fold-record-source-separation.md) and [source record](../input/sources/ordinary-fold-record-source-separation.json) use the stronger BC theorem from Ising 3.3.3, read at fixed commit `1ceed41df13de010e0050c2f52e16c7a84474de0`. Its current author and complete review were read directly and hashed; their distinct prepublication identities are retained as historical provenance.

For each \(0<\gamma<59/12\), BC constructs a closed set \(\mathcal E_\gamma\) of real scales, independent of the separation parameter, with lower logarithmic density

\[
\underline d_{\log}(\mathcal E_\gamma)
\ge\frac{59/12-\gamma}{9-\gamma}>0.
\]

The peer's finite fixed-pair positive-semidefinite block contraction turns complete four-point concentration bounds into all-pair bounds. Its actual Gaussian-weighted endpoint law is normalized by \(D(g_R)=V_g(R)^2B_R\). The record-scale construction and density retain their explicitly credited actual growth, scale-flow and earlier source-compactness inputs. The current intake does not relabel those entire historical proof chains as new primary-source reviews.

Let \(\Gamma_R^{\mathrm{macro}}(\varepsilon)\) retain only source quadruples whose six maximum-norm distances exceed \(\varepsilon R\), with the same finite maximum and outer limsup. The new composition proves

\[
\boxed{0\le\Gamma_R-\Gamma_R^{\mathrm{macro}}(\varepsilon)
\le C_{\gamma,u,w,\beta_c}\,
\delta_R\varepsilon^{\gamma/3}.}
\]

Its quantifiers are: fix \(\gamma\), fix \(0<\varepsilon<1/\sqrt{216}\), and then take all sufficiently large \(R\in\mathcal E_\gamma\), with threshold allowed to depend on \(\varepsilon\). The free outer limit has already been taken at each fixed \(R\).

The normalization is decisive. Compactness gives \(u_R\le A_u g_R\) at the same scale, and the previously proved positive-source fourth-root comparison gives

\[
D(g_R)\le L_w^4 D(w_R)=2L_w^4\delta_RV_R^2.
\]

Together with the pointwise connector bound, this transfers the endpoint collision estimate while retaining the original \(V_R\). There is no variance renormalization, no reciprocal Binder loss, and no identification of endpoint or current-component source laws. The factor \(\sqrt3\) converting maximum norm to Euclidean norm accounts for the stated \(1/\sqrt{216}\) range.

For example, \(\gamma=2\) gives density at least \(5/12\) and loss at most \(C\delta_R\varepsilon^{2/3}\). Equivalently,

\[
\lim_{\varepsilon\downarrow0}\limsup_{\substack{R\to\infty\\R\in\mathcal E_\gamma}}
\frac{\Gamma_R-\Gamma_R^{\mathrm{macro}}(\varepsilon)}{\delta_R}=0.
\]

This error is relative to \(\delta_R\), not \(\Gamma_R\). A positive liminf of \(\Gamma_R\) on the same record set would permit one fixed sufficiently small \(\varepsilon\) preserving positive liminf, since \(0<\delta_R\le1\). That positivity remains unproved. Positive logarithmic density does not ensure intersection with an arbitrary previously selected branch. Nor does BC's nonzero defect-normalized kernel supply positive connector mass through an inequality whose known direction is \(i\le CK_4\).

## 4. A tested obstruction to the paired reverse comparison

The [DI finite theorem](../work/ordinary-fold-direct-insertion-obstruction.md), [independent review](../work/review-ordinary-fold-direct-insertion-obstruction.md) and [source record](../input/sources/ordinary-fold-direct-insertion-obstruction.json) identify an actual dependence obstruction. In a uniform positive-coupling free Ising line embedded as an induced cubic subgraph, the ordinary fold produces an overlap Markov chain with transition parameter \(\rho=\tanh^2\beta\).

For four sites \(a<b<c<d\), the plus-color correlation for \(a,b\) depends only on allocation bits in \([a,b]\); the minus-color correlation for \(c,d\) depends only on \([c,d]\). Their full allocation covariance is strictly negative. Nevertheless, at every pivot at least one complete direct insertion derivative is identically zero. Hence both the complete direct-insertion energy and the smaller paired connector energy vanish for every deterministic reveal order and for their maximum.

The exact reveal increment also contains the change in the conditional law of the remaining bits. Those terms are nonnegative for increasing functions by conditional FKG and cannot be discarded in a graph-uniform paired reverse inequality. Restoring omitted local star terms does not repair this example because even its complete direct derivatives have disjoint supports.

The graph is a finite line, including when \(\beta\) is set equal to the cubic critical coupling. It is not the full three-dimensional critical law. Other source pairings can have overlapping pivot ranges. Thus the example does not refute compensation in the same-profile complete four-source sum, does not upper-bound \(\Gamma_R\), and does not disprove the active original-model criterion.

## 5. Exact next estimate and the separate challenger

The active next estimate is

\[
\liminf_{R\to\infty}\Gamma_R^{\mathrm{sep}}>0
\]

under the original source weights, variance and common reveal past. The two source restrictions allow the investigation to focus on separated critical connections, while preserving the difference between all scales and the named record set. An estimate controlling the full source sum, a valid comparison across source pairings, or a quantified treatment of the conditional-distribution terms would be substantive progress. A positive path event with an exponentially small guarantee is still insufficient.

The one distinct challenger remains the original-reference high-branch-density count-entropy bound described in the [preceding handoff](ordinary-fold-continuation-2026-10-08.md). Its original unconditioned plane reference and unnormalized bulk submeasure remain intact. The exact finite-tree source-product obstruction does not refute that full-lattice target; even the desired entropy estimate would still need an appropriate separate physical/nonlinear or reflected gap.

The recent defect-unit collective, dense, row-budget and positive-packet statements concern several different certificates. Their source and method restrictions are preserved in the [bounded frontier intake](../input/peer-audits/defect-afe-current-frontier-intake.md) and [fixed-commit source manifest](../input/peer-audits/defect-afe-current-frontier-intake.json). The exact reading boundary distinguishes complete new proofs, targeted reviews and historically credited inputs. In particular, a positive hub-seed ceiling cannot be applied to \(\Gamma_R\) without proving that its full conditional pivot sum satisfies that theorem's per-source-tuple mass budget. Fixed macroscopic separation by itself would not prove that missing representation.

## 6. Verified previous publication and recoverability

The preceding [c3f7add publication](https://github.com/TheorySwampland/ising-model/commit/c3f7add0236531688e29a4e6b82e1539f11e8cf4) has parent `afe0813aab4d192045ac4be10507fa44b4309180` and tree `b843386ab38a78c1c675c336786bbb3cdc7ea880`. All **22 changed own-unit files** were fetched back at that commit and matched exactly. All **1789 outside-unit blobs** were preserved against its parent. A concurrent ref change was handled by inspecting the new parent and recreating the same own payload without force; the first created candidate is not the verified publication.

Its unchanged artifact gate passed with 768 indexed own files, 123 claims, 33 sources, 36 current records, 156 dependency paths, 151 blob pins and 1670 local links. All 13 negative controls and all 46 available members of 10 recovery groups were checked. The [archived publication review](../input/peer-audits/review-fifth-ordinary-fold-publication.md) and [its bindings](../input/peer-audits/review-fifth-ordinary-fold-publication.json) refer to that preceding snapshot, including its then-current ENTRY and plan hashes. They are not assertions about the subsequently updated index or a replay of all remote verification.

The [machine-readable handoff](ordinary-fold-separation-2026-10-08.json) preserves the receipt, prior checker output, and exact current proof/review identities. The introducing Git commit identifies this source-separation batch. The [recovery guide](recovery-publication-2026-10-07.md) continues to govern the user-identified older publications and quarantined missing history. Research does not depend on finishing unrelated recovery first.

All new mathematical statements have separate full non-author reviews. Artifact validation checks file presence, declared dependencies and exact bytes; it does not certify analytic truth or every historical dependency. All peer files remain read-only, and no original obligation is marked solved.
