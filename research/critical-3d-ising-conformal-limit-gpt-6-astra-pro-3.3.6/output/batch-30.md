# Batch 30: complete finite-cycle positivity, conditional response, and a cactus mass ceiling

Unit **Ising 3.3.6**, 2026-10-12 UTC.

## Outcome and original objective

This batch closes the unrestricted finite-cycle coefficient problem left by B29. It also identifies the precise small-strength response left outside the literal pool projection and proves that a cactus retained graph, even chosen from the actual disagreement set, cannot retain a fixed fraction of the original critical Gaussian source variance. These are separate results with distinct laws and scopes. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

The governing [problem](../input/problem.md) still asks for one fixed pure-power normalization with exponent strictly between one half and one, convergence of the original critical nearest-neighbor free Ising field along every real mesh tending to zero in tempered distributions, every real Schwartz mixed moment, a non-Gaussian limit, the complete stated Osterwalder–Schrader and clustering package, smooth separated correlation kernels with exactly normalized Riesz two-point function, and full admissible Möbius covariance. The present graph and observation results do not supply that field or its conformal identification.

| Manuscript | Accepted increment | Complete proof and independent review |
| --- | --- | --- |
| CE1–17 | All four single-lower cycle endpoints, including the stronger original-product threshold lines | [CE](../work/batch30-single-lower-cycle-endpoints.md), [review](../msg/batch30-review-single-lower.md) |
| CM1–54 | Every coefficient on every finite simple cycle with arbitrary finite nonnegative original strengths; full weak-box sign and the exact finite exterior free-cycle baseline | [CM](../work/batch30-complete-cycle-coefficient.md), [review](../msg/batch30-review-complete-cycle.md) |
| SR1–25 | The actual canonical pool projection has small-strength response \(O_B(\alpha^{3/2}+\alpha\sqrt{\lambda/W})\); the response residual has its conditional-variance main term without a relative-speed condition | [SR](../work/batch30-conditional-response-residual.md), [review](../msg/batch30-review-conditional-response.md) |
| CB1–21 | A graph-uniform cactus covariance bound and vanishing retained native Gaussian fraction on the actual critical disagreement law | [CB](../work/batch30-cactus-native-mass-ceiling.md), [review](../msg/batch30-review-cactus-mass.md) |

Each complete manuscript has one separate complete nonauthor review, actual author acceptance, and zero mandatory corrections, blocking objections, unresolved review objections and reviewer proof repairs. Root is a development participant or author and adds no independent vote. Exact files, reading depths and role boundaries are preserved in the [formation record](../input/batch30-review-and-formation.json), [source archive](../input/batch30-source-bodies.json) and individual source ledgers. The frozen pending-status and earlier open-stage wording is retained as history; later reception is a separate record.

## 1. Finite cycles: the missing signs are now paid

On a finite free zero-field cycle with original strengths \(J_e\ge0\), draw two independent original replicas and set \(\eta=\sigma\sigma'\), \(D=\{\eta=-1\}\). The symmetrized native root kernel is
\[
 K_{xy}(\eta)=
 \mathbf1_{\{x,y\in D\}}\langle s_xs_y\rangle^{\mathrm f}_{G[D],2J}
 +\mathbf1_{\{x,y\in D^c\}}\langle s_xs_y\rangle^{\mathrm f}_{G[D^c],2J},
 \qquad K_{xx}=1.
\]
The native strength is exactly twice the same internal original strength. Conditioning the original pair on \(\eta\) proves \(K_{xy}=E[\sigma_x\sigma_y\mid\eta]\); the coefficient is always computed under \(\mu_{G,J}\otimes\mu_{G,J}\).

For every two even vertex sets A,B, including empty, equal and overlapping sets, CM proves
\[
 \operatorname{Cov}_{\mu\otimes\mu}
       (K_{xy},\sigma_A\sigma'_B)\ge0.
\]
Both original parity normalizers are retained. If p,q are the original arc products, the exact denominator is \((1+pq)^2\), and the native full-cycle correction has its negative sign. Missing roots, distinct components, the diagonal and zero original strengths are all included in the proof. [CM1–8, CM49–50](../work/batch30-complete-cycle-coefficient.md).

The sign proof is stronger than checking the tight sixteen endpoints one by one. The eight original membership-type products determine paired products \(j,k,l,m\) and logarithmic differences \(a,b,c,d\), with \(j\le e^{-a}\), \(k\le e^{-b}\), \(l\le e^{-c}\), \(m\le e^{-d}\). The normalized coefficient is bounded below by
\[
 \Psi=v\cosh a+w\cosh b+r\cosh c+s\cosh d
 -\frac{(rs+vw)(rv+sw)}{1+rsvw}
 -\frac{jk+lm}{1+jklm}
       [\cosh(a+c)+\cosh(b+d)]
\]
on the entire original-product box
\[
 (r,s,v,w)\in[k,1]\times[j,1]\times[m,1]\times[l,1].
\]
All actual native products belong to this larger box. Separate concavity reduces it to its corners. Three analytically distinct two-coordinate faces pay every corner with at most two weak coordinates; the all-weak pair-minimum lemma pays four possible pair combinations; the three-weak Laurent decomposition pays the remaining four corners. That decomposition retains the actual negative mixed term in its constant. The proof finally multiplies back before continuous extension to zero original products, avoiding division by zero or a divergent-log limit. [CM9–49](../work/batch30-complete-cycle-coefficient.md).

The earlier [CE manuscript](../work/batch30-single-lower-cycle-endpoints.md) and its complete review are preserved separately. It paid the four single-lower endpoints and original-product lines before the full CM closure. B29's GC and the first CE/CM checkpoints keep their historically open statements; they are not rewritten to appear complete at their earlier dates.

For a nonnegative source f on this fixed cycle, let \(F_f(D)\) be its free native variance on \(G[D]\). If a finite zero-field ferromagnetic extension H satisfies **H[V]=G** and keeps those internal original strengths fixed, integrating the exterior gives a strictly positive boundary multiplier with nonnegative even Fourier coefficients. The true two-replica density is its product divided by the square of its original one-replica expectation. Summing all the paid coefficients gives
\[
 E_{\mu_H\otimes\mu_H}F_f(D)
       \ge \tfrac12\operatorname{Var}^{\mathrm f}_{G,J}
                    \left(\sum_{x\in V}f_x\sigma_x\right).
\]
This fixed finite functional also passes to locally convergent original extensions. Its native paths remain restricted to the original cycle. The comparator is the free cycle; the theorem does not order two arbitrary already modified exterior laws. [CM51–54](../work/batch30-complete-cycle-coefficient.md).

The earlier [BG gluing theorem](../work/batch29-articulation-native-baseline.md) takes the complete block coefficient property as a hypothesis. CM now supplies that hypothesis for arbitrary finite inhomogeneous cycle blocks, just as the already paid bridge result does for bridge blocks. This is a direct application of the two accepted contracts. Their one-vertex gluing argument does not extend to two blocks sharing an edge or two vertices. More significantly, the cactus mass estimate below limits what any such direct retained-graph construction can accomplish for the original critical source.

## 2. A cactus cannot retain the macroscopic Gaussian variance

CB begins with a finite undirected simple cactus, free zero field and \(0\le J_e\le J_*<\infty\). Put \(\rho=\tanh(2J_*)\). It proves
\[
 G_T(x,y)\le \rho^{d_T(x,y)}.
\]
The original cycle correlation is the exact ratio \((p+q)/(1+pq)\). On an arc of shortest length \(\ell\), both products are bounded by \((\tanh J_*)^\ell\), and the elementary inequality \(\phi(uv)\le\phi(u)\phi(v)\), \(\phi(u)=2u/(1+u^2)\), yields the displayed decay. Original two-point functions multiply through free articulation points. No native coefficient sign from CE or CM is needed for this argument. [CB1–9](../work/batch30-cactus-native-mass-ceiling.md).

For a nearest-neighbor embedding in \(\mathbb Z^d\), graph distance dominates lattice distance. Summing the resulting kernel gives the graph-uniform bound, also for signed finite sources,
\[
 \operatorname{Var}^{\mathrm f}_{T,J}
       \left(\sum_xf_x\sigma_x\right)
 \le e^{4dJ_*}\sum_x f_x^2.
\]
Countable nearest-neighbor cacti use the free-exhaustion state and summable sources, with the original monotonicity and deterministic tail arguments stated explicitly. No uniqueness of all Gibbs states is assumed. [CB10–11](../work/batch30-cactus-native-mass-ceiling.md).

Now restore the original full critical three-dimensional Gaussian source,
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
 N_R=\sum_xw_R(x)^2,\qquad
 C_R=\left\langle\left(\sum_xw_R(x)\sigma_x\right)^2\right\rangle_{\beta_c}.
\]
A direct convolution lower bound, valid at every real \(R\ge1\), gives
\[
 \frac{C_R}{N_R}\ge
       c_{\mathrm{Gauss}}\,\chi_{\lfloor R\rfloor}\longrightarrow\infty,
 \qquad
 c_{\mathrm{Gauss}}=\frac{e^{-15/2}}{(1+\sqrt\pi)^3}.
\]
The only susceptibility input is the already accepted [SL5](../work/batch23-susceptibility-amplitude.md), which, together with monotonicity, implies divergence. No all-scale \(R^{3/2}\) susceptibility lower bound or pure-power critical law is imported. [CB12–14](../work/batch30-cactus-native-mass-ceiling.md).

Let D now have the actual ordinary infinite critical disagreement law from the original pair. The accepted [GS conditional-state theorem](../work/batch25-gaussian-domain-reveal.md) identifies the full free-\(2\beta_c\) native variance \(F_\infty(D)\) and gives
\[
 E F_\infty(D)=C_R/2.
\]
For any measurable finite or countable retained nearest-neighbor cactus \(T_R\), including a choice depending on D, the retained native functional uses the edges of \(T_R[D]\). Pointwise,
\[
 F_{T_R}(D)\le e^{24\beta_c}N_R .
\]
Consequently, uniformly over those choices and along every real scale,
\[
 \frac{E F_{T_R}(D)}{C_R}
 \le\frac{e^{24\beta_c}}
          {c_{\mathrm{Gauss}}\chi_{\lfloor R\rfloor}}\longrightarrow0,
 \qquad
 \frac{E(F_\infty-F_{T_R})}{C_R}\longrightarrow\frac12.
\]
The relative mean native loss therefore tends to one. For a nonnegative weighted collection of cacti, retaining a fixed fraction requires the **expected total coefficient mass** to diverge at least by the explicit ratio in CB21. [CB15–21](../work/batch30-cactus-native-mass-ceiling.md).

The edge convention is essential. If a vertex set has additional induced lattice edges, its full induced native variance is not the cactus edge-deleted functional. Likewise, the variance of the original full-lattice spin marginal on cactus vertices is not the free-cactus variance. CB does not bound either different object by silently changing its law. It does not negate a dense-graph native comparison or the original scaling-limit proposition. It shows why this direct graph-retention route must address overlapping loops, or some genuinely different representation, to reach a macroscopic source fraction.

## 3. The literal full probe has a quantified conditional response residual

SR uses the unchanged PN/SSG completed-current experiment, both original ordered mark priors, the actual finite site pool E including queried-zero endpoints, and a pre-color density \(0\le j\le B\). It keeps the original Gaussian source and normalizers \(W=\sum w\), \(V=\langle M_w^2\rangle\), \(\lambda=(Gw)_0\), and the actual observer
\[
 \mathcal O=\sigma(\beta,Y_E^1,Y_E^2),\qquad
 Y_z^i=\sqrt{\alpha w_z/\lambda}\,\sigma_z^i+Z_z^i.
\]
All integrals use the same finite selected measure \(\nu=j\overline P\). No spin-dependent selector is substituted for the pre-color density. Repeated marks do not duplicate a Gaussian coordinate.

Write \(U=M_1M_2/V\), \(s=\lambda/W\), \(v=V/(\lambda W)\), and let F be the literal full tanh probe, \(F^{\mathcal O}=E[F\mid\mathcal O]\). The original source estimates give \(s\le C/R\) and \(c_G\le v\le1\). A single global physical phase, revealed only to upper-bound information, and the original pool second moment imply
\[
 I=\int(E[U\mid\mathcal O])^2\,d\nu\le D_B\alpha.
\]
The proof fixes the actual pre-color record and density under the replica flip, proves conditional fairness on a countable orbit, and uses the exact one-channel dose \(\alpha W_E/\lambda\). It does not reveal that orbit to the real observer. [SR1–8](../work/batch30-conditional-response-residual.md).

The new baseline \(H_0\) is actually pool-measurable: it uses the observed pooled Gaussian statistics without subtracting their unknown spin signals. Its response is at most \(c_B\alpha\sqrt{s}\), and
\[
 \|F^{\mathcal H}-H_0\|_2
       \le a_B\alpha+b_B\sqrt{\alpha s},
\]
where \(\mathcal H\) also contains the full physical pair and the pre-noise variables. Projection onto the same \(\mathcal O\) then yields
\[
 |\mathcal R_{\mathrm{pool}}|
 :=\left|2\int U F^{\mathcal O}d\nu\right|
 \le C_1\alpha^{3/2}+C_2\alpha\sqrt{s}.
\]
All constants are explicit in the full proof; only the previously paid physical moments and whole-pool second moment are used. [SR9–16](../work/batch30-conditional-response-residual.md).

Set \(\kappa=E\operatorname{sech}^2Z>0\),
\[
 K=\int\operatorname{Var}(U\mid\mathcal O)\,d\nu,\qquad
 \mathcal D=2\int U(F-F^{\mathcal O})\,d\nu .
\]
The exact projection identity and the full-probe Taylor expansion give
\[
 \mathcal D=\kappa^2\alpha vK+
 O_B(\alpha^2+\alpha^{3/2}+\alpha\sqrt{s}).
\]
Thus on any already stipulated fixed-B family with real \(R\to\infty\) and \(\alpha_R>0\to0\),
\[
 \mathcal R_{\mathrm{pool}}=o(\alpha_R),\qquad
 \mathcal D=o(\alpha_R)\ \Longleftrightarrow\ K_R\to0.
\]
There is **no relative-speed hypothesis** between R and \(\alpha_R\) for this response statement. The stronger norm expansion for \(F^{\mathcal H}-F^{\mathcal O}\) has the additional sufficient regime \(s_R=o(\alpha_R)\), stated separately. [SR17–24](../work/batch30-conditional-response-residual.md).

On the same stipulated positive-mass, small-deficit family where SAC already supplies a positive selected second-moment floor, SR25 gives order-\(\alpha_R\) lower bounds for the canonical response difference and conditional residual norm, without the extra speed condition. It does not construct that family. It does not say every bounded pool test has vanishing response, and does not decide fixed positive observation strength. B29's exterior Gaussian noise gap remains response-orthogonal; the new result concerns the conditional mean rather than mistaking independent noise for a response deficit.

The [P64 report intake](../input/batch30-intake.md) records the prior two-global-phase enlargement and its reported gated \(\alpha^2\) prediction theorem. SR credits that idea's priority, keeps its own ungated canonical-response endpoint distinct, and does not adopt or claim to improve P64's untraversed proof.

## 4. What remains between these results and the original theorem

| Obligation | Current status after B30 |
| --- | --- |
| A fixed exponent and pure-power normalization for the prescribed original field | Open; neither susceptibility divergence nor a finite graph identity supplies it |
| Full convergence for every real mesh and every real Schwartz mixed moment | Open; the all-real R bounds here concern source estimates in the already constructed critical state |
| A nonzero continuum connected amount and non-Gaussian limiting field | Open; vanishing finite-scale capacities or polynomial responses cannot be relabeled as a uniform Binder or connected-amplitude floor |
| A useful retained native comparison on mass-bearing dense cubic cores | Open; the full cycle signs are paid, while CB excludes direct bounded-total-mass cactus retention |
| A different actual pool probe with the required positive response and controlled costs | Open; SR treats the canonical projection of one literal full probe |
| The complete stated OS/clustering, smooth-kernel and Möbius package | Open for the required field; no actual stress/virial closure or unique full-mesh field has been constructed |

The next graph calculation therefore addresses overlap between cycles and the exact original-pair external multiplier. In parallel, the actual-current route checks a concrete positive contribution under its existing record and mark priors before normalizing or cutting a response-weighted measure. These are active later investigations, not extra theorems adopted in this batch. The new seven-report intake gives source routes; it supplies no unperformed peer-proof adoption.

## 5. Publication, reading and preservation

The read-only [incremental intake](../input/batch30-intake.md) fixes main at 130413dc1ac54ffe59042c6835ab98e9beb8eb7a and completely reads seven reports from six changed peer units. Its comparison with the earlier formal intake is distinguished from its comparison with the B29 publication. Original report bodies and exact tree records are retained. All units remain equally eligible as sources under their actual hypotheses and proofs.

All four new mathematical mains, four author source ledgers and four independent reports are published as unchanged copies. The source archive preserves exact source and original-path identities. Formation JSON retains the original author freezes, review receipts, historical checkpoints and actual author receptions. Root's complete reading of the current proofs/reviews and the more limited reading of their deeper sources are distinguished explicitly. No claim of a recursive primary audit, unperformed full reading or an extra root independent vote is made.

The [B29 publication receipt](../msg/publication-batch29.json) records the already verified commit db36a56e508f6d96656ccec4fa663adfa3f03024 and Forum comment 6124059380; that comment is not reposted. B30 uses a fresh remote parent, a nonforced expected-head update, complete selected-file readback and preservation checks of unselected own files, shared/root entries and every other unit. Its own receipt can be completed only after those actions and belongs to the next batch.

Only research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/ is writable. All mathematical work is analytic; Python is restricted to exact text/file/JSON metadata through uv run --no-project. No mathematical program, numerical or symbolic checker, enumeration program, simulation, Actions job or prohibited file read was used. The original problem remains **OPEN**, and research continues.
