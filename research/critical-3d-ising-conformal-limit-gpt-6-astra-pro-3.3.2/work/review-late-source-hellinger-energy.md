# Complete independent nonauthor review of HLE v2

Reviewer: **/root/global_frontier**, Ising 3.3.2, 2026-10-09 UTC. Review completed after the 07:50 UTC identity check. This reviewer had no role in the formation, proof construction or authoring of HLE. Root and current_frontier are the disclosed authors/contributors. The review below is this reviewer's own complete examination; no ancestor review or coauthor agreement is counted as an independent vote.

**Decision: accept the exact v2 subject on its stated hypotheses, after one required correction to v1.** The correction concerns the impossibility of simultaneous upper and lower crossings under the inherited time-zero upper stop. No further required mathematical, normalization, attribution or scope correction was found. The result is a conditional original-record information consequence, not a positive Binder bound or a solution of the original conformal-limit proposition.

## 1. Exact subject and complete coverage

The reviewed subject is

research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/late-source-hellinger-energy.md

at the actual author v2 bytes:

- 21925 UTF-8 bytes; 437 literal LF;
- SHA256 **50ed1c210c489de5c7615132590a3593bdcbfca79eb67b28c840eb857eeac32a**;
- computed Git blob **8482d6bae9f1cc86594bcfed962887907de06da2**.

Every section, displayed identity and inequality HLE1–40, proof paragraph, scale qualification, calibration and source/contribution statement was inspected. The reviewer first read the complete v1 body, then checked the complete v2 body through its unchanged covered portions and the byte-verified sole changed paragraph. A full textual diff shows that this one paragraph is the only v1-to-v2 change. Mathematical formulas HLE1–40 are unchanged.

V1 is separately preserved at intake/late-source-hellinger-energy-v1.md:

- 21705 UTF-8 bytes; 437 literal LF;
- SHA256 **718f0a04291a233d77e3fb63e3232d44d53f38839064cef4bf0fffe5a27d361c**;
- computed Git blob **da402220d0177ffae6325d4014ca467f8ba1ca53**.

This review accepts v2. It does not represent v1 as having passed without correction. No author manuscript or inherited repository proof was edited by this reviewer. Publication and its ref/parent checks remain separate acts.

## 2. Required correction and resolution

Immediately following HLE10, v1 claimed that simultaneous upper and lower crossings could occur when \(\xi>\Lambda/\epsilon\). This ignored the inherited upper test at time zero.

The exact experiment excludes every such tie:

1. If \(\xi>\Lambda\), then \(\nu=0\), while \(\mathcal Z_0=1>\epsilon\).
2. Otherwise \(\xi\le\Lambda\). On an upper crossing,
   \[
   \mathcal Z_\nu=\mathcal R_\nu/\xi>\Lambda/\xi\ge1>\epsilon.
   \]

V2 replaces the erroneous assertion with this proof. The retained event \(C_\epsilon=C\cap\{\nu\le\sigma_\epsilon\}\) remains well defined; its weak inequality is harmless. All subsequent mass estimates were already valid with this event definition, so the correction requires no formula or constant change.

The pre-freeze conceptual coauthor discussion also entertained possible ties. That was an author-side failed check, not a prior independent review. Root and current_frontier acknowledged the overlooked time-zero priority after this reviewer identified it. Their agreement with the correction does not erase the actual correction history.

## 3. Laws, conditional density and stopping: HLE1–14

The normalizations are consistent. The original P has the product of the two original pair priors. The proper changed-current probability Q has four-mark prior proportional to the actual four-spin correlation and total normalizer \(cV^2\). Thus \(N_1=cQ\), its initial measure is \(\Gamma=\xi P_U\), and \(\Gamma(1)=c\in[1,3]\). The initial reweighting \(\xi P\) retains original conditional currents and is generally different from \(N_1\).

The nominal NS policy is the same under both currents; changed sources do not drive a changed query policy. At fixed U, common feasibility before the pre-target-separation stop follows because the two targets remain in the same post-query component. Their simultaneous toggling changes no component source parity. The second-color kernel is identical, and conditional independence of the two colors survives conditioning on a fixed actual prefix. Hence HLE5 and the later cancellation of that color are legitimate.

The proper stopped-density claim is an actual available input, not an inference from a local martingale alone. In addition to complete CED/FQD reads, the reviewer checked FD in full, KS in full, and IH through its exact proper-law/UI and answer-kernel proof:

- KS constructs finite-source critical currents by a bounded fixed-path parity tilt, preserves almost-sure finiteness of the rooted two-current components, and proves finite lifetime for the nominal killed changed-source experiment.
- IH excludes killing before target separation; it constructs a proper changed stopped law on the countable set of finite terminal records. Exact terminal prefix cancellation proves density \(r_T/r_0\) and mean one. IH8 identifies its prefix values as conditional expectations of that terminal density.
- Stopping this uniformly integrable conditional density at the earlier common CR observation \(\nu\), and then at \(\nu_\epsilon\), preserves the required proper terminal density. No finite expected query count is introduced.

In HLE4 the additional normalization by \(\xi\) is precisely what gives conditional initial value one. Positivity holds for every supported finite tuple; repeated physical marks remain valid and can cause immediate ordinary completion or zero discrepancy.

The lower test uses a reached prefix and keeps its causing answer. The event \(\{\sigma_\epsilon\le\nu\}\) is measured at that lower occurrence. Apply the proper terminal density on \(\{\sigma_\epsilon\le\nu,\sigma_\epsilon\le m\}\), use \(\mathcal R_{\sigma_\epsilon}\le\epsilon\xi\), then increase m. This proves HLE11 without a missing optional-stopping or lost-mass premise. Removing the discarded lower occurrences gives HLE12. HLE14 is ordinary Hölder with the original P crossing bound and the stated initial \(L^p\) assumption.

The retained upper event is measurable at the new stop: after an earlier lower stop it is false; otherwise its upper/ordinary terminal flag is already known. No future crossing information is exposed to earlier queries.

## 4. Affinity loss and its terminal lower bound: HLE15–21

HLE15 has the correct factor one half. The identity \(h=1-\rho\) follows because both conditional answer laws have total mass one. The elementary bound \(h\le\operatorname{TV}(p,q)\) is valid, including common zero and common forced answers.

The density \(M_k=\mathbf1_A\xi\sqrt{\mathcal Z_{k\wedge\nu_\epsilon}}\) is exactly the substochastic affinity-prefix density against original P. Conditional expectation multiplies it by the row affinity \(\rho_k\), yielding HLE16. Its realized value can increase, so it is correctly treated as a supermartingale rather than a pathwise decreasing survival variable.

For HLE18, conditional Jensen uses the exponent \(p/2<1\). The density starts at one and is stopped at the common observation. Bounded stopping and Fatou justify the unbounded stopping-time inequality. Multiplication by the fixed initial \(\mathbf1_A\xi^p\) and integration over U give the stated \(B_p^p\) bound. This supplies uniform integrability of the alive family.

Consequently finite telescoping and the terminal \(L^1\) passage give HLE19 exactly, not only an upper inequality. The alternative without HLE13 is also sound: conditional on each U, the square roots have uniformly bounded second moments because the proper density has mean one. The conditional total loss is at most one, and integration under finite \(\Gamma\) is permitted.

The two terminal finite measures \(\alpha=\mathbf1_A\xi P\) and \(\beta=\mathbf1_A N_1\) each have mass \(\Gamma(A)\), with affinity \(E_PM_{\nu_\epsilon}\). Thus their full squared Hellinger distance is twice the total affinity loss. Cauchy–Schwarz on a terminal event gives HLE20 with no probability normalization. Restriction to \(C_\epsilon\), followed by HLE12 and HLE14 with a positive part, proves both inequalities in HLE21. The square roots and the factor one half are correct. The proof does not reverse Pinsker or infer terminal Hellinger distance from sequential minimum-kernel loss.

## 5. Source payment and divergent delay: HLE22–26

Before the lower stop,
\[
M_k/\mathcal R_k=\mathbf1_A/\sqrt{\mathcal Z_k}
\le\epsilon^{-1/2}.
\]
Together with \(h_k\le v_k\), the CED scalar-core majorant therefore pays the affinity source moment by exactly \(\epsilon^{-1/2}\) times the original deletion loss.

The target cancellation is unchanged: the factor \(G_0(x,y)\) in the original target prior cancels the inverse target correlation in the local bound. The omitted factor \(1/(1+t\gamma_k)\) is at most one. Extending the nonnegative stopped decrement sum to the ordinary original NS completion gives the original \(\ell\le\delta\). No response law, remaining-graph hypothesis or source-conditioned lower bound is inserted. Both bounds in HLE23 and the threshold estimate HLE24 follow.

CED's countable catalogue and common right side support the numerical supremum. Each core and its projected source are taken from the actual pre-answer graph. Both prospective answers are frozen on that core with the query edge removed. Subsequent answer-dependent erasures may renormalize the source and are expressly excluded from the conclusion.

HLE25 is an accumulated-loss comparison, not pointwise domination of its summands. At the common additional stop \(\nu_\epsilon\wedge m\), each path has
\[
\prod\min(1,q/p)\le\prod\sqrt{q/p}.
\]
Terminal minimum-kernel mass is consequently no greater than terminal affinity mass. Subtracting from the common initial mass bounds the entire affinity loss up to that stop. The minimum-kernel loss there is a nonnegative subsum of its old loss through \(\nu\wedge m\). This proves exactly the stated accumulated inequality. The proof would not license replacing \(M_kh_k\) pointwise by the old \(L_kv_k\).

FQD44's deterministic diagonal is applicable to the same original stopped laws. It depends only on the prescribed collapse sequence and controls the all-initial-event minimum-kernel loss; hence it is uniform in A and in the later predictable mask. HLE26 follows with no new mixing theorem, rate or macroscopic time scale. Initial exclusions cost at most their \(\Gamma\)-mass by the restricted version of HLE19.

## 6. Original-P hazard quantile and quadratic content: HLE27–34

The score \(\mathcal E_J\) is a pathwise finite sum on the actual ordinary-record prefix. It contains predictable conditional kernel values, not an auxiliary mismatch realization.

Conditional Doob applied to the nonnegative mean-one density gives
\[
P^U(\sup\sqrt{\mathcal Z}>u)\le\min(1,u^{-2}).
\]
The integral of this upper bound over \(u>0\) is two. Multiplying by \(\mathbf1_A\xi\) and integrating U proves the exact constant in HLE29.

The hazard stop is taken before the first selected increment that would make the accumulated hazard exceed \(\kappa\). Its event \(\{\zeta<\nu_\epsilon\}\) is exactly \(\{\mathcal E_J>\kappa\}\); it is measurable at that pre-answer stopping field. The hazard strictly before \(\zeta\) is at most \(\kappa\), including on the no-hit event. Thus its weighted loss is bounded by \(\kappa\sup M\).

On the hit event, the entire expected future affinity loss, including the increment at \(\zeta\), is at most \(M_\zeta\). This follows by the stopped supermartingale drift telescope and its established terminal passage. Hölder with HLE18 proves HLE30. Therefore HLE28 has the claimed constants. There is no one-step overshoot charge because the stop is prospective.

HLE31 has the correct measure: the lower barrier gives \(M_k\ge\mathbf1_A\xi\sqrt\epsilon\), so it bounds the score under \(\xi P\), not an unweighted P mean. It supplies no vanishing upper bound.

For HLE32–34, the identity
\[
(\sqrt p-\sqrt q)^2
=(p-q)^2/(\sqrt p+\sqrt q)^2
\]
and the interval \([p+q,2(p+q)]\) for the denominator prove \(T/4\le h\le T/2\). The common second-color factor sums to one. The Bernoulli expression is exact, including the common-zero convention. A lower bound on accumulated T does not imply a uniform lower bound on unstandardized \(\sum(p-q)^2\) without an additional probability bound away from zero and one.

## 7. Sequence consequence and calibration: HLE35–40

All extra hypotheses are explicit: one prescribed H/IP-H collapse sequence, uniform initial \(L^p\), the inherited CR threshold, and positive original upper-crossing source mass \(n_{A,n}\ge n_0\). The last premise is not derived for arbitrary bad scales.

With \(\epsilon=n_0/12\), \(\epsilon\Gamma(A)\le n_0/4\). Hence retained upper mass is at least \(3n_0/4\), and the total affinity lower bound is at least \(3n_0/8-o(1)\). The source-envelope removal has positive exponent \(1-2s\), and the inherited early loss vanishes. This gives HLE37. A fixed macrosector error strictly below \(n_0/8\) leaves sufficient strict margin for the eventual \(n_0/4\) lower bound. The optional high-initial-correlation exclusion uses the same original \(\Gamma\) estimate and positive exponent.

For \(\kappa=n_0/48\), \(2\Gamma(A)\kappa\le n_0/8\). Subtracting this from the eventual \(n_0/4\) loss gives HLE38 with
\[
a_0=(n_0/(8B_p))^{p/(p-1)}.
\]
Since \(T_k\ge2h_k\), HLE39 holds on the same actual P event with the strict threshold \(n_0/24\).

The source-joining consequence is precisely CED's GKS finite T-join bound: a join of length L gives source correlation at least \(t^L\). A source correlation below \(\delta_n^s\) forces \(L>s\log(1/\delta_n)/\log(1/t)\). This is simultaneous over the stated frozen catalogue. It does not locate the query or force a separated source pair.

The complete ordinary marked NS record reconstructs the earlier stop and score. The final event is therefore under original P with original currents and original Gaussian normalization; it is not a probability under the affinity measure or a future-conditioned response law.

The Bernoulli calibration HLE40 is correct. Each common-kernel row has mass \(1-a/m\). Each affinity row has mass \(1-a^2/(2m^2)+O(m^{-4})\). Thus minimum-kernel total loss stays positive while affinity loss and accumulated triangular discrimination vanish. It is clearly identified as a finite probability calibration rather than an Ising counterexample. Its logical use is appropriate: the new terminal comparison adds information unavailable from the older linear sequential loss alone.

## 8. Exact sources actually inspected

All repository sources below are at frozen main **2b63a3ed6ada2947a7ee7d42574695effad34a52**. “Complete” below refers only to the source named, not recursive review of every ancestor.

| Source | Actual reading | Frozen Git blob |
|---|---|---|
| Own CED, work/scalar-core-envelope-first-disagreement-drawdown.md | Complete proof and source/contribution sections | 8605b9933ec2d4ce22461819027219749dd98a16 |
| Own FQD, work/fixed-query-source-disagreement-delay.md | Complete proof, explicit finite-horizon estimate, FQD44–46 diagonal and late primary qualification | f50174a532ee2c5ca5f17cac90fc2a078f6d72cc |
| Own input/batch84-late-peer-primary-audit.md | Complete attribution and fixed-M qualification record | fe6d5d548b0e18a8d05ea54adbcbbc987a207d57 |
| P331 work/ns-common-prefix-source-disagreement.md (FD) | Complete, directly fetched at the frozen ref | 67162bafa166810951aa1843934fef8871031039 |
| P331 work/killed-source-critical-passage.md (KS) | Complete, directly fetched at the frozen ref | 4a6364627a0be2342d4c55373f211c8c0470926e |
| P331 work/ns-predictable-prefix-information.md (IH) | Actual LF1–189, including complete §§1–3 and §4 through IH16: proper terminal density/UI, common support, conditional kernels and entropy-chain terminal scope | 20a46f1520944cf769ff1b7f05be05c2660df841 |

The local CED/FQD/audit read copies each have one extra final LF. This is a scratch-copy difference, not changed proof text. Removing exactly that final byte reproduces their frozen Git blobs. The actual source identities are:

- CED remote: 35998 bytes /530 LF, SHA256 fbc35b4c90cbc602f5263d208cc89c64e5187588ce796327c01761e1785a6d5a. Local read copy: 35999 bytes /531 LF, SHA256 075fb18a911a9bd844359ab11b2ed6d3bafd385785e74063f5d37116c0afaba3.
- FQD remote: 29688 bytes /580 LF, SHA256 2221577c030292a646cd6a07e4b02cf9b41be6a7ede3cd916e87531c837b8ec3. Local read copy: 29689 bytes /581 LF, SHA256 a47fdc26b27c082b2a2d2a7cea02dbdd06f36c53e6aadaf1d10fb21b1b7e4d73.
- Batch84 audit remote: 9978 bytes /71 LF, SHA256 abbd4f28bf675dda9a9913a87a1cf1f6ac04a00c6cee38c84eeef8d9301f91ee. Local read copy: 9979 bytes /72 LF, SHA256 8971e40b64f4b057892c81c8056fb0f49ecb1cf000dce3ccb9745abc81f5fcaa.
- FD: 21911 bytes /333 LF, SHA256 13ded3d6fbaca035766c2a851257122d5b02a95e42c60407fe79a427639ed28a.
- KS: 17637 bytes /146 LF, SHA256 02442e4616a29df4418a4bb0e3f8c465c247ae44a659abf51932d4240da0e6eb.
- IH fetched body: 26198 bytes /420 LF, SHA256 dfc1b428c981d08ccbaad729e89b4584d65df1e51383f74f860dca982fe11a19; the actual semantic reading is only the displayed scope above.

The reviewer did not freshly reread the complete Panis or ADS papers, the complete signed M4 proof, P39, or all of CED's SFN/CP/ID/OC ancestors. Their exact stated inputs are adopted through the directly inspected proof chain. The full FQD reading verifies its use of fixed local pair/vacuum mixing, its signed-current normalization and the finite-prefix comparison; it does not turn this review into a whole-primary certificate. The batch84 audit's fixed-\(M\) correction is retained and is not promoted to a quantitative growing-window bound.

## 9. Final scope and execution record

The accepted contribution is a paid lower-likelihood affinity construction that converts the stated retained terminal crossing mass into positive **late weak-core standardized conditional parity information under original P**. Every measure and normalization is preserved.

The remaining gap is still a vanishing upper bound for that actual score on the same assumed branch, or a separately proved transfer to a positive legal residual-spin variance overlap. HLE proves neither. It does not establish a Binder floor, pure-power amplitude convergence, full-law uniqueness, non-Gaussianity, the complete required OS/moment/smoothness conjunction, or Möbius covariance.

No numerical current enumeration, simulation, symbolic mathematical computation or formal checker was used. Mathematical verification was analytic. Tools retrieved immutable source texts, displayed complete or explicitly delimited bodies, compared the sole author revision, and computed byte/LF/hash identities. Those metadata computations do not themselves verify the theorem. The root guide was read; AGENTS2 was not read. No peer unit, guide, prior proof/review or remote object was modified by this reviewer.
