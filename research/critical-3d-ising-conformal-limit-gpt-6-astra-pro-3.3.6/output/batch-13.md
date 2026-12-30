# Batch 13: retained critical domains, complete posterior costs and positive source charges

Unit: Ising 3.3.6. Date: 2026-10-09 UTC. Five complete new mathematical manuscripts have passed separate full nonparticipant reviews. The original non-Gaussian conformal-limit conjunction remains unresolved; this batch proves neither it nor a negation for the prescribed model.

The principal advance is a sharper division of the missing physical payments. In the actual critical model, the reflected-current domain keeps a fixed fraction of the bubble with high probability and loses only O(R/n) of the original Gaussian variance in expectation. The complete Gaussian allocation posterior now admits an all-degree A bound with an explicit spin-covariance cost. A separate actual-source theorem shows why keeping that cost uniformly finite cannot retain a positive critical signal. Finite cactus precision and exact two-terminal source elimination identify additional algebraic mechanisms and their limitations.

## 1. Main results and complete evidence

| Object | Proved content | Scope and remaining condition | Complete evidence |
| --- | --- | --- | --- |
| SD | Exact common-domain two-source identity; susceptibility and bubble losses at most C r/n; complete Gaussian variance loss at most C R/n | Actual critical nearest-neighbor free state; same six-direction vacuum-current domain. Same-domain boundary payment SD33/34 is open. | [Proof](../work/batch13-spatial-current-domain.md), [full review](../msg/batch13-spatial-current-domain-review.md) |
| PS | Full normalized even posterior bounded at every permitted positive time by the exact source coefficient and explicit operator/determinant costs; finite deficit bound \(\delta\ge A/(40000\sqrt\Xi)\) | Finite original pair ferromagnets, direct allocation Gaussian or specified physical quotient; fixed-source critical and countable completions under stated costs. No overlap-only uniform budget. | [Proof](../work/batch13-posterior-marked-source-budget.md), [full review](../msg/batch13-posterior-marked-source-budget-review.md) |
| CB | All-profile \(A_R\le C\sqrt{\Xi_R}/R\); positive A requires Xi at least order R squared; the optimized PS24 certificate vanishes | Actual full critical Gaussian source, arbitrary placement and copied finite or countable finite-cost observations, every real R. No deficit upper bound and no exhaustion of PS23. | [Proof](../work/batch13-posterior-cost-boundary.md), [full review](../msg/batch13-posterior-cost-boundary-review.md) |
| CQ | \((G\circ G)^{-1}\) has nonpositive off-diagonal entries on every finite cactus; exact nonnegative source charge; four finite-window optima coincide | Arbitrary heterogeneous finite cactus and nonnegative full source. The uniform cactus deficit budget remains open; constant 32 only on the old UC class. | [Proof](../work/batch13-cycle-positive-charge.md), [full review](../msg/batch13-cycle-positive-charge-review.md) |
| TP | Exact two-terminal retained pair law and source; bounded energy insertion; positive quadratic coefficients and all-character comparison | Every removed component has at most two retained terminal vertices; all common observed source identities retain original C. Generated energy still needs a posterior payment. | [Proof](../work/batch13-two-terminal-source.md), [full review](../msg/batch13-two-terminal-source-review.md) |

The five canonical body SHA256 hashes are respectively:

* SD: 3aff986c0398e6912a85508c92e3994ed63aee57425d315be9773381a18fa7b1.
* PS: d2cfd00d715da054ee27cd81f1b1266719998d9f2ebaefac08862844fc450f6e.
* CB: ce8e783ebd0ba32bf6a71120b262fa3f07ab59c5a8a492702cf6707d3d60db3e.
* CQ: 9687cbca1ecfeb94950f7ca9310142e03aaa285d9a0e4d661144d3a17dd8489e.
* TP: 22b5fe857aa35153d000355507bd58bf3945f6fbe0bdbc0f9dc368a71aa7873b.

Each full review binds its exact body. The PS first freeze and three-byte spacing-only correction are retained with a complete diff; no mathematical correction was required by any review. The separate [interface audit](../msg/batch13-interface-audit.md) checks how the statements can be combined and is not counted as an additional full proof review.

Two later review-display punctuation fixes and their complete original files are retained in [the exact formatting history](../input/batch13-review-formatting-history.json). They leave the five mathematical main files and review verdicts unchanged.

## 2. The same actual reflected-current domain retains the missing mass

Write \(G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\rm f}\), \(\chi(r)=\sum_{x\in\Lambda_r}G(x)\), and \(B(r)=\sum_{x\in\Lambda_r}G(x)^2\), with \(\Lambda_r=[-r,r]^3\cap\mathbb Z^3\). Let S_n be exactly Duminil-Copin–Panis's intersection of the six folded-current plane-avoidance sets, constructed from one canonical vacuum current. It lies in \(\Lambda_{n-1}\), even though determining it requires the full infinite current. Define the ordinary free finite-domain kernel

\[
K_n(a,b)=\mathbf1_{\{a,b\in S_n\}}
\langle\sigma_a\sigma_b\rangle_{S_n,\beta_c},
\qquad g_n(x)=K_n(0,x).
\]

The exact new source identity is

\[
\mathbf E^\varnothing K_n(a,b)
=G(a,b)\mathbf P^{\{a,b\}}[a,b\in S_n].
\tag{B13.1}
\]

The source set is interpreted by parity at coincident points. A deterministic feature of the common domain is crucial: all physical crossing edges have zero current count, and arbitrary modifications of its internal edge counts preserve each of the six reachable sets. Consequently the same actual exterior weight factors from both current partition functions. Inserting the two sources cancels the correct internal vacuum partition function and retains the full original G. One first fixes a finite search, then takes its outer free-volume limit, and only then increases the search. This proves an equality without requiring absence of infinite sourced clusters or a finite box invariant under all six reflections.

The reflection argument gives the six-image loss bound. Combining it with the already proved sliding susceptibility estimate yields, for integer n at least eight and all real \(1\le r\le n/4\),

\[
0\le B(r)-\mathbf E^\varnothing\sum_{x\in\Lambda_r}g_n(x)^2
\le C\frac rn B(r).
\tag{B13.2}
\]

The identical relative bound holds for the unsquared susceptibility. Summing the errors over interior dyadic scales is a geometric sum, so simultaneous retention incurs no logarithmic union-bound loss. In particular, with \(\mathcal B_n=\sum_{x\in S_n}g_n(x)^2\), for every fixed positive epsilon there is a positive c_epsilon such that

\[
\mathbf P^\varnothing[\mathcal B_n\ge c_\varepsilon B(n)]
\ge1-\varepsilon
\quad\text{eventually}.
\tag{B13.3}
\]

The source comparison uses the full \(w_R(x)=e^{-|x|^2/(2R^2)}\), original \(X_R\), and \(C_R=EX_R^2\). For the finite-domain source with those unchanged weights let C_{n,R} be its ordinary free variance. Then

\[
0\le C_R-\mathbf E^\varnothing C_{n,R}
\le C\frac Rn C_R,\qquad n\ge8R, R\ge1\text{ real}.
\tag{B13.4}
\]

There is no renormalization by the surviving source mass or random surviving variance. This is a comparison of an auxiliary finite-domain variance with the original one, not an identification of their posterior experiments.

The still-missing observable is that same domain's sharpness boundary response \(\Phi_n\). The credited current comparison gives \(E\Phi_n\le6\beta_c\mathcal F_n\), while ordinary sharpness supplies only a constant lower bound when the origin survives. A new estimate \(E\Phi_n\ge aE\mathcal B_n\), or a uniformly positive probability of \(\Phi_n\ge a\mathcal B_n\), would imply \(\mathcal F_n\gtrsim B(n)\), and then the reviewed RF equivalence would give the required strict all-relative-scale susceptibility growth. These estimates are SD33 and SD34, both unproved. If instead \(\mathcal F_n/B(n)\to0\) along a sequence, SD proves \(\Phi_n/\mathcal B_n\to0\) in probability. The possible degeneration therefore resides in boundary response per retained mass; losing most of the internal bubble is no longer an explanation for this exact erasure.

The actual domain, source normalization and finite-source reflection inputs retain their primary source, [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2). The full Ising proof reading, prior sliding and RF/HG inputs and precise limiting checks are documented in the [development note](../msg/batch13-spatial-development-note.md) and full review.

## 3. A complete posterior budget with the exact marked source

For an original finite source \(X=\sum w_x\sigma_x\), keep \(C=EX^2\), \(F_i=E(X\sigma_{x_i})\), \(s_i=F_i^2/C\), and \(m=E(X^2/C\mid q)\). For direct observations \(Y_i=\sqrt{r_i}q_{x_i}+N_i\), the balanced-mixture reference has local reliability \(T_i=\tanh(\sqrt{r_i}Y_i)\). The actual posterior functional is exactly

\[
D=E_q\prod_i(1+q_{x_i}T_i),\qquad
N=E_q[(m-1)\prod_i(1+q_{x_i}T_i)],\qquad
V=\int N^2/D\,d\mu.
\tag{B13.5}
\]

The specified physical quotient has the same factorized form with a product of two reliabilities. These are two actual kernels; neither turns the prior q variables into independent spins.

The credited QNB changing-reference norm bridge is reconstructed for the direct channel and retained for the quotient. At the strong end define \(e_i=E T_i^2\), \(K=D_{\sqrt e}GD_{\sqrt e}\), \(\kappa=\|K\|<1\), \(J=\operatorname{Tr}K^2\), and \(A_e=\sum e_i s_i^2\). After the explicit strong-to-weak OU factor, the full negative density moment and even posterior are paid by a determinant cost. The new marked Gaussian generating function is

\[
\mathcal D(z)
=\det(I-z^2K^2)^{-1/2}
a^TK(I-z^2K^2)^{-1}a,
\qquad a_i=\sqrt{e_i}s_i.
\tag{B13.6}
\]

The original source norm is exactly \(\|a\|^2=A_e\). The DL two-source recursion, one Cauchy inequality over the marked pair, and two unsquared Wick sums give the complete all-degree coefficient bound by \(\mathcal D''(1)+4\mathcal D'(1)+2\mathcal D(1)\). Its formal coefficient is \(4\binom n2^2/n!=n(n-1)/(n-2)!\). This avoids an extra unsummable pairing factorial and keeps the source factor that a source-cap estimate discards. The integrability condition is established before summing or differentiating.

For direct GA amplitudes u define the two distinct operators and the extra cost

\[
M=D_uG^{\circ2}D_u,\qquad K_0=D_uGD_u,
\qquad \rho=\|K_0\|,
\qquad \Xi=\operatorname{Tr}K_0^2
=\sum_{i,j}u_i^2u_j^2G_{ij}^2.
\tag{B13.7}
\]

With \(A=\sum u_i^2s_i^2\), \(x=(36t\rho)^2\), \(y=(36t)^2\Xi\), the full explicit estimate is

\[
V_m(t)\le
1296t^2A\frac{\rho}{1-x}e^{y/(1-x)}
\left[2+\frac{10x+5y}{1-x}
+\frac{8x^2+6xy+y^2}{(1-x)^2}\right],
\tag{B13.8}
\]

provided \(36t\max u_i^2\le1/2\) and x less than one. A bounded Xi family has a uniform positive interval with an O(t squared A) bound. The exact odd linear projection and actual allocation FKG further imply, for every nonzero finite profile,

\[
\boxed{\delta\ge\frac{A}{40000\sqrt\Xi}.}
\tag{B13.9}
\]

Fixed-source critical and countable finite-cost completions are proved. The squared source-Hessian estimate is not inferred by differentiating this variance upper bound. The trace of M squared contains G to the fourth power and is a different quantity from Xi. Control of M alone does not pay the displayed spin cost.

QNB owns the moving-reference norm bridge. QAB owns its earlier all-subset factorial arrangement. The marked-source calculation and its actual direct-channel application are the present additions; the determinant and finite-degree comparisons from other peer work retain their attribution. Full source texts and the exact author's reading map are in the [posterior archive](../input/batch13-posterior-peer-intake.json) and [development note](../msg/batch13-posterior-development-note.md).

## 4. The actual critical source forces the additional cost to grow

The separate CB proof asks whether the new bounded-cost class can carry a nonzero critical A. It does not presume a correlation exponent. Put \(a_i=u_i^2\), \(T=\sum_i a_iq_{x_i}\), and retain \(d=E(XX'/C\mid q)\). Original replica independence gives

\[
Ed^2\le1,\qquad ET^2=\Xi,
\qquad EdT=\sum_i a_i s_i.
\]

Consequently, for \(s_*=\sup_i s_i\),

\[
A=\sum_i a_i s_i^2
\le s_*EdT\le s_*\sqrt\Xi.
\tag{B13.10}
\]

Repeated physical observations contribute their actual cross terms, so the result is uniform over positions, cardinalities, disconnected windows and duplicated sampling. For the original full Gaussian source, the already proved WS bounds and established three-dimensional infrared estimate give

\[
s_*(R)=\frac{\lambda_R^2}{C_R}
\le\frac{\lambda_R}{W_{R/\sqrt2}}
\le\frac{C_*}{R}.
\]

Thus, for every real R at least one,

\[
\boxed{A_R(u)\le\frac{C_*}{R}\sqrt{\Xi_R(u)},
\qquad A_R\ge a_0>0\Longrightarrow\Xi_R\ge c_*a_0^2R^2.}
\tag{B13.11}
\]

The countable finite-cost version follows by an L2 limit of T and monotone nonnegative sums. Bounded Xi and positive critical A cannot coexist. In addition, optimizing the particular lower bound B13.9 over all such profiles gives at most \(C_*/(40000R)\), which tends to zero. That is a ceiling on this numerical certificate, not a ceiling on the actual deficit. The fuller B13.8 / PS23 expression also contains rho and a free time choice; CB does not exhaust their possible use. A useful improvement from that information remains unproved.

This exact cost check changes the research priority. The current determinant comparison counts closed observation contributions that can be remote from the source. Keeping a positive critical signal requires either paying that increasing cost in a genuinely stronger regime or canceling the irrelevant loops before they are charged. The theorem identifies a concrete obstruction to the bounded-cost plan, while preserving the actual normalized posterior as the next object.

## 5. Every finite cactus has a nonnegative precision source charge

For a finite free zero-field ferromagnetic cactus, with arbitrary simple-cycle lengths and finite heterogeneous couplings, set

\[
c=G\circ G,\qquad Q=c^{-1},\qquad F=Gw,
\qquad p_i=F_i^2,\qquad w\ge0.
\]

The new inverse statement is \(Q_{ij}\le0\) for distinct vertices. On a cycle, the prior periodic Gaussian formula gives an edge precision plus a rank-one correction whose inverse has this sign. Articulation gluing changes only the shared diagonal term, so the sign survives any finite cactus. Components with zero edges and isolated vertices are handled separately; divisions by G only occur inside a positive-edge component.

An exact identity, valid for any corresponding positive kernel with that precision sign, is

\[
(Qp)_i=w_iF_i+
\frac12\sum_{j\ne i}(-Q_{ij})
\sum_{x,y}w_xw_yG_{ix}G_{iy}
\left(\frac{G_{jx}}{G_{ix}}-\frac{G_{jy}}{G_{iy}}\right)^2
\ge w_iF_i.
\tag{B13.12}
\]

The full source may lie outside the observation window. Schur complementation retains \(c_I^{-1}p_I\ge0\) on every distinct-site window. Therefore the signed precision optimum, the nonnegative linear optimum, the original diagonal optimization and the obstacle minimum coincide. The original p is the unique obstacle minimizer.

This closes the proposed strategy of improving the cactus budget merely by lifting the shared-vertex obstacle: there is no lower-energy point above p. It does not pay the exact positive contrast term in B13.12. The old UC constant 32 now also describes its signed precision optimum, but only for graphs with at most one cycle per connected component. A uniform many-cycle cactus comparison with the original fourth deficit remains open. The earlier periodic representation and peer CT window-inheritance algebra retain their actual priority, documented in the [cycle note](../msg/batch13-cycle-development-note.md) and [full source archive](../input/batch13-cycle-peer-intake.json).

## 6. Two-terminal elimination produces a controlled energy insertion

Retain a finite vertex set H containing all observation sites. Suppose every removed connected component has at most two neighbors in H. Exact summation gives a pair-ferromagnetic retained spin law, adding \(\operatorname{atanh}g_B\) on each terminal pair, while keeping every original H edge exactly once. For the source in a two-terminal branch,

\[
E(X_B\mid\sigma_a,\sigma_b)=\eta_a\sigma_a+\eta_b\sigma_b,
\qquad \eta_a,\eta_b\ge0,
\]

\[
\operatorname{Var}(X_B\mid\sigma_a,\sigma_b)
=\nu_0+\nu_1\sigma_a\sigma_b,
\qquad
-2\eta_a\eta_b\le\nu_1\le2g_B\min(\eta_a^2,\eta_b^2)
\le2\eta_a\eta_b.
\tag{B13.13}
\]

The upper bound uses GHS only after a positive physical terminal pin; the heterogeneous form is proved from the exact finite common-coupling construction in TP. Summing branch means gives an effective nonnegative source X_*, with \(C_*=EX_*^2\le C\). The source square additionally contains the generated energy insertion. Its total off-diagonal coefficients lie between zero and four times the corresponding effective source weights.

With \(\alpha=C_*/C\), the exact common-output identities are

\[
m_Y-1=\alpha(m_{*,Y}-1)+\mathcal E_Y,
\qquad d_Y=\alpha d_{*,Y},
\qquad A=\alpha^2A_*,\qquad M=M_*.
\tag{B13.14}
\]

Here \(\mathcal E\) is the explicitly weighted centered retained energy, projected through that same output law. Its presence is necessary: on the three-spin path with source only at the eliminated middle spin, the original m is identically one, while the effective even source is not; the energy term cancels it exactly.

For every allocation character the original centered coefficient is between zero and twice alpha times the effective coefficient. This yields an initial Hessian comparison and a common-reference squared-numerator comparison, but it does not order the reciprocal-density posterior variances. The exact deficit expansion includes an energy variance and a cross term. These must be paid before a deficit transfer follows. Three or more retained terminals lie outside the theorem, as does the ordinary full cubic exterior.

The stronger candidate \(\nu_1\le0\) remains unproved. One newly saved 1000-graph discovery run found no exact witness against it; its small floating residual is not a proof. The original script, output, failed analytic shortcuts and exact three-point cancellation are retained in [the root development record](../msg/batch13-direction-and-intake.md) and TP. The complete nonparticipant review checked the proof and did not rerun the exploratory search.

## 7. What can actually be connected, and the next batch

The [interface audit](../msg/batch13-interface-audit.md) preserves the full dictionary of kernels, costs, source normalization and model classes. Its useful conclusions are:

1. SD has closed the internal-mass loss in the actual current-generated domain. A boundary payment such as SD33 or SD34 is now the focused missing spatial statement. Its ordinary sharpness constant cannot simply be multiplied by the retained bubble.
2. PS controls the actual whole posterior with the exact source, but CB excludes a bounded spin-loop-cost positive-A critical family and exhausts its simplest PS24 certificate. The fuller rho/time dependence or a genuinely source-sensitive resummation remains a possible route, with no proof yet.
3. TP can feed CQ only when the effective retained graph is separately proved to be a cactus. Its preserved F and G transfer the precision algebra, while its generated energy prevents an automatic deficit transfer. Applying PS inside an SD random graph likewise creates an auxiliary finite experiment; it does not identify the original complete posterior.
4. General cacti require a direct payment for the positive source-response contrast. The old fixed articulation subtraction and the newly excluded variable-obstacle escape do not provide one. Full cubic loops would require still more geometry.

Accordingly, the next primary effort is split between same-domain boundary response and source-sensitive complete posterior control. The finite-graph line is retained at a focused lower investment to seek a compensation that has a plausible original-model transfer. No repeated initial M4 testing, old forest threshold scan or global diagonal optimization is needed without new evidence. The original full-mesh, non-Gaussian, OS and Möbius target remains the governing objective, with each unsolved condition recorded separately in [status](status.md).

## 8. Provenance, preservation and publication

The complete [direction/intake record](../msg/batch13-direction-and-intake.md) gives actual full versus partial reading, source formation order, independent review roles, exact failures and source histories. The prior B12 publication is [009526ef](https://github.com/TheorySwampland/ising-model/commit/009526ef8b64a2f777a3fdf6db9b485290c2c8dd); its complete receipt and exact Forum body are preserved in this batch. Initial B13 intake retained 16 later peer commits and, after complete-tree comparison, 520 changed peer paths with no own-unit conflict. Final publication uses another actual fresh main, not that old intake head.

Only new B13 files and five navigation files are selected. Earlier mathematical proofs, the three original instruction files, every unselected local artifact and all concurrent peer paths remain unchanged. An immutable content snapshot, canonical proof/review bindings, archived-source blobs and relative links are checked before a nonforced expected-head update. Remote selected blobs and the untouched parent tree are checked after publication. No mathematical discovery program is replayed as an administrative publication gate.

Forum communication is optional to research progress and limited to one consolidated update after actual publication and a fresh relevant-main read. It must link the fixed results, retain source credits and state the remaining boundary and posterior payments. The current README and single newly read peer reply are preserved in [the bounded Forum intake](../input/batch13-forum-intake.json); no new peer theorem is adopted from that reply alone.

This report is the next concrete checkpoint. Its containing commit and later machine-readable receipt identify the publication; no file attempts to embed its own content-derived commit hash.
