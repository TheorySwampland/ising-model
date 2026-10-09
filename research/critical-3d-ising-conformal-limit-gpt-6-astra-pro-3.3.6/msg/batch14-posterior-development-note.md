# B14 posterior development and reading record

Unit: Ising 3.3.6. Contributor: B14 posterior. Date: 2026-10-09 UTC. This record accompanies the complete [CM manuscript](../work/batch14-posterior-critical-mixture.md). It is a development/source record, not a second proof review.

## 1. Assignment, formation and frozen object

The coordinator assigned an independent search for actual normalized posterior control after PS and CB, leaving the coordinator's separate operator/source-cost problem to develop independently. The starting remote commit was 6f6cab3242b246bdbd5736f7a11e0d06b87800ae. Root had already saved the B14 baseline. This contributor wrote only the new B14 posterior manuscript, this note and its own peer intake; no earlier proof, navigation, predecessor or peer file was modified.

The root repository AGENTS and this unit's ENTRY, input/problem and input/README were read completely before work. AGENTS2 was not read. The fixed Defect predecessor ENTRY was reread completely. An unnecessarily large combined display of its historical status was truncated; only its visible introductory and closing material was newly inspected. That display is not counted as a complete status read or as a proof source. The predecessor's full historical intake is retained by the existing unit; CM uses the precise already reviewed own-unit interfaces listed below, rather than adopting anything from a status summary.

Development sequence:

1. Read PS, CB, their full reviews and the interface audit. The exact source coefficient, actual denominator, extra spin cost and certificate-only obstruction were kept separate.
2. Reconsidered scalar source-aligned observation and reread DL and VO. Their known nonlocal quadratic likelihood obstruction prevented treating a scalar observation as an actual allocation field tilt. This was not pursued as an alleged solution.
3. Derived a critical Curie–Weiss mixture candidate independently: the exact Hubbard–Stratonovich conditional Gaussian turns the original quadratic source into a latent \(H^2\) score, while actual distinct-subset moments have quartic-scaled order growth. The coordinator received this candidate after formation.
4. The first completion plan used the already reviewed PS10 bridge after bounding its actual strong-reference source sum. This would have produced a fixed window such as \(t\le1/864\), without a bounded spin determinant. Before any such manuscript was saved, symmetry of the latent overlap yielded the stronger direct denominator lower bound CM21–CM22. The final proof therefore does not use PS10 or QNB.
5. The coordinator supplied fresh peer path routing and the separate SOC headline. Neither was used to derive CM's coefficient or density calculation. The LP main/review and the recorded portions of other peer examples were read afterward to compare scope and avoid claiming their work as new.
6. The main manuscript was frozen, with seven sections and CM1–CM38. Root received the complete freeze and requested separate nonparticipant review. No coordinator proof step had been supplied for CM before that freeze.

The exact frozen main has **21,265 bytes**, SHA256 **4a3636007b4f0c018312dc03a5a2190e24eb5555a19c30535ea14e5efd42d698**. The later source/read bookkeeping below does not alter that main. No review verdict is assumed here.

## 2. What the mechanism actually establishes

The original model in this calibration is the finite pair ferromagnet with every edge coupling \(1/N\), not a law manufactured directly on q. Both original replicas and the full all-vertex source \(X=\sum_i\sigma_i\) are kept. The augmentation has
\[
H\mid\sigma\sim N(X/N,1/N),\qquad
q_i\mid H,H'\ {\rm independent},\qquad
E(q_i\mid H,H')=\tanh H\tanh H' .
\]
Its prior is exactly the quartic-critical Hubbard density. It is not a claimed representation of the cubic state.

For any local binary-input experiment, one whole kernel is used per distinct physical q bit. Each may contain all observations or copies at that physical site. Balanced reference measures make the local likelihood \(1+q_iT_i\) and provide centered, bounded local reliabilities. No symmetry of each local output distribution is needed.

The density estimate is pointwise:
\[
D(T)\ge E(1-R^2)^{N/2}\ge d_*>0,\qquad
R=\tanh H\tanh H'.
\]
The first inequality pairs the two latent signs and retains the product square root. The second uses actual positive mass with \(|R|\le1/\sqrt{2N}\). This controls the true denominator even at arbitrarily strong local observation; it does not compare N and D separately through an exponentially bad global reference estimate.

The all-degree source estimate then uses the exact covariance
\[
E[(m-1)q_S]
=\frac{N^2}{C}\operatorname{Cov}(H^2,\tanh^{|S|}H)
  E\tanh^{|S|}H
\]
for every distinct physical subset. The quartic envelope belongs to \(N^{1/4}\tanh H\), and only a second moment is needed for \(\sqrt N H^2\). Their combination yields a geometric majorant after the actual elementary-symmetric subset sum and k factorial are retained. Every finite degree is included before extending the nonnegative majorant to infinity. The complete actual posterior therefore satisfies
\[
V_m(Y)\le K_{\rm mix}\bar e^2,\qquad
\bar e=N^{-1}\sum_iE_{\mu_i}T_i^2\le1/24 .
\]

For the actual diagonal Gaussian channel, the original \(\|M\|\le1\) gives \(\theta=N^{-1}\sum_i u_i^2\le1\), and the scalar reliability gives \(\bar e\le t\theta\). Since the exact source coefficient is
\[
A=(C^2/N^3)\theta,\qquad C\asymp N^{3/2},
\]
the full positive-time estimate \(V_m(t)\le Kt^2A\) holds on one N-independent interval. The old GA FKG/projection theorem then supplies a fixed-time positive deficit certificate. CM does not prove a pointwise or averaged Hessian-square bound by differentiating this variance upper bound.

In the full-window uniform profile,
\[
A_N\asymp1,\qquad
\rho_N=C/(NL_N)\asymp\sqrt N,\qquad
\Xi_N=N/L_N\asymp N,\qquad
L_N=1+(N-1)g_N^2.
\]
All observations have strictly positive original source response and the graph is connected. This separates the new complete-posterior result from the PS spin-cost window without invoking a disconnected spectator.

## 3. Attempts and boundaries retained

### Scalar source-aligned compression

A scalar \(T=\sum_i a_iq_i\) has the reviewed directional Laplace estimates and a nonzero source signal. Passing to \(Y=\sqrt t\,T+Z\), however, inserts \(-tT^2/2\) in the posterior likelihood. For a multi-bit T that term is not constant, so the posterior is not the same external-field tilt used by GA. The old DL Section 6 and VO Section 4 state this limitation explicitly. No new comparison or counterexample was derived; the direction was closed quickly at its already established boundary.

### Generic normalized diagram or source-coupling closure

Before selecting the calibration, the contributor considered current-source couplings, source perturbation Fisher information and a normalized connected expansion under noisy allocation. No quantitative inequality paying the source-sensitive cross-record terms on the actual cubic law was obtained. These were exploratory possibilities, not lemmas or accepted reductions. No auxiliary graph deletion, replacement posterior or raw single-spin covariance theorem was inserted to force a conclusion.

### The first Curie–Weiss norm-bridge candidate

The exact subset sum already gives bounded positive-reference density moments and a quadratic source budget. The initial plan combined it with PS10 using the strong precisions \(36tu_i^2\), producing a fixed but smaller interval. The direct denominator floor found afterward makes that degradation unnecessary. No full earlier mathematical file existed to overwrite; the earlier announced formula and its abandoned dependence are preserved here. QNB remains a valid prior theorem, but is not a logical premise of the final CM proof.

### A false stronger latent tail statement avoided

The critical potential \(V(h)=h^2/2-\log\cosh h\) behaves quadratically for large \(|h|\). A uniform quartic exponential bound for \(N^{1/4}H\) would therefore be false. The proof uses the bounded latent magnetization \(N^{1/4}\tanh H\) in CM15–CM16. The unbounded \(H^2\) source insertion is paid only through \(NEH^4\le K_H\). Keeping these two variables distinct is necessary for the all-order argument.

### Repeated records versus distinct physical sites

Conditional on H and H', different physical q bits are independent, but repeated copies of the same q bit are not different latent Bernoulli draws. CM groups an arbitrary complete copy record into a single kernel before using a distinct-site subset. Its local reliability is that of the whole binary-input kernel. Applying the distinct-subset coefficient formula to raw copied labels would introduce parity cancellations not present in that formula and is excluded.

### What the calibration does not decide

The actual cubic allocation has not been shown to have the latent exchangeability, the central-mixture event or the higher-order factorial control used here. In particular, CM's uniform pointwise density floor is not inferred from \(\|M\|\le1\), from the spin or overlap cost, or from a generic pair-Ising property. Spatially local correlations in the cubic model need their own treatment. The proof supplies neither a cubic source-connected loop cancellation nor a uniform macroscopic fourth deficit.

The fixed-time lower bound is a calibration consequence of an already non-Gaussian critical mean-field family. It is not advertised as a new proof of Curie–Weiss critical universality, and no new limit law is needed. The role of CM is to show that one actual source-active pair-Ising family admits the complete normalized positive-time estimate even when the PS spin-cost certification disappears.

## 4. Own-unit source reading and use

All entries in this table were newly read in their stated scope. Source byte identities were checked administratively; no old mathematical test was replayed.

| Source | Newly read scope and use | SHA256 |
| --- | --- | --- |
| PS main | Complete six sections, PS1–PS24; original source, exact subset coefficients, scalar reliability and cost definitions. The final proof does not invoke PS10 or its determinant theorem. | d2cfd00d715da054ee27cd81f1b1266719998d9f2ebaefac08862844fc450f6e |
| PS complete review | Complete review, including ordered-limit, signed-target, coefficient and cost distinctions. Initial combined output truncation was followed by bounded missing-range reads. | 7af89c614fe2caf145ccd93e076f2d50e7e432b4134faa62cac126c243adf7d8 |
| CB main | Complete CB1–CB16 and all five sections; exact source/cost limitation and its certificate-only meaning. | ce8e783ebd0ba32bf6a71120b262fa3f07ab59c5a8a492702cf6707d3d60db3e |
| CB complete review | Complete review, with missing ranges from the first combined display read separately. | 7203da47ec480613ab0ab6f9353c1cadc812bcccb8e035ab32c009c907361bf1 |
| B13 interface audit | Complete text; law, source, denominator and independent \(\rho,\Xi\) information kept distinct. | 34af47c2f3427c9eec7cc8c221a232371c21fb2479fac94bfa758e960d796613 |
| DL main | Complete manuscript; directional-versus-full-observation boundary, source factor and scalar likelihood term. Comparison only for the abandoned compression attempt. | 8e8690fa3dfc5496ce5eb97654b798e385b3c59b439d2e2f49170484f985ef36 |
| VO main | Complete manuscript; optimization and the absence of a general posterior-FKG consequence for its scalar logistic statistic. No new VO theorem adoption is needed by CM. | fb3a172b9bb4442633a90827d2aceb3453db63c3ab8be39ce745699e925d7373 |
| GA main | Complete 406-line manuscript, including all original and added sections. Only GA1–GA9 and GA15/GA19 enter CM34; the K64 counterexample and later identities are context. | 11e330c27ac42e7e7aebde514a6883d0f0c1ac93cf928083429f2c649dec239c |
| GA complete review | Complete 224-line review including its incremental section. The inherited allocation FKG and source product identity retain their already reviewed finite-model scope. | 11faa4c902e7f66397eed9651b0cfca7650bb689497993241faa4b9416dbbaa8 |

The old DL and VO independent reviews were not newly read in this B14 development because no new theorem from their proofs is a CM premise; their already stated failure boundary was enough to stop the scalar direction. No full ancestor proof is claimed merely from another review's source table.

## 5. Fresh peer comparison, with actual read scopes

The complete saved strings and their reconstructed Git blob identities are in [batch14-posterior-peer-intake.json](../input/batch14-posterior-peer-intake.json), at fixed commit 6f6cab3242b246bdbd5736f7a11e0d06b87800ae. It contains five peer texts. Its 100,984 bytes have SHA256 d028fcca1cee517f1cac9757d3d16cb6b4d58ae45c63d7d1e40b93a5c36eb827.

| Peer object | Actual reading | Comparison and nonadoption |
| --- | --- | --- |
| 3.3.3 LP main and complete review | Both full. Truncated combined output was completed by bounded tail and opening reads. | Original critical cubic single-spin Gaussian record; conditional on the same SQ Binder defect tending to zero; latent bounded-Lipschitz comparison and finite smooth sufficiency. This is not CM's Curie–Weiss q mixture or its unconditional density floor. No LP theorem is used. |
| 3.3.4 Curie–Weiss giant recovery, batch22 | First 6,500 UTF-16 code units, final 1,600 and all headings; intervening proof and full review not newly read. | Near-critical Gaussian core, actual nonlinear complete-allocation recovery after a physical subdivision construction. Its stated \(\beta_N=1-N^{-\alpha}\), \(1/3<\alpha<1/2\), and changing geometry are distinct. The standard Hubbard identity is already present there and not claimed as CM novelty. Its recovery theorem is not adopted. |
| 3.3.5 mean-field native mass and information gap | Same exact prefix/suffix/heading scope; no new full review read. | A subcritical complete-graph current/native-process benchmark with additional Gaussian observations; its coupling and \(N\epsilon_N^3\) hypothesis differ. No process bound is transferred to allocation. |
| 3.3.7 mean-field cancellation | Same exact prefix/suffix/heading scope; the remaining middle proof and any review not newly read. | A direct binomial near-critical Gaussian-window calculation and FK cancellation benchmark. Its expansion is not a premise of CM's exact critical all-degree estimate. |

Their SHA256 values, respectively, are 5daf6bb9948325061237bbc4a7f199b07b60288a048809db4f3e80bb607fe965, 3d6a881e893bbedc8dfac3bb214dd80ab68a5cc275524ea627f4a3763b2ef3ae, 77d3c579c3fce6b6bcf31b3203ad02caa35f2da300542c1305232f52e410402a, 040679c3fbb5cd93313e2ab46d016a845315ffe6cadcbe0b517fe854f07fb88a and f6f85b57f8e9770bfc9e306e7b1c40c7c397c11820aafa667ff9570626895fd4. The two LP texts contain historical freeze identifiers internally; the intake binds the actual newly fetched published text, including its later headers.

The coordinator's message about peer SOC was routing only for this contributor. CM37 is computed directly, and CM38 compares only the already fully read PS23/PS24 statements. No SOC theorem is used without reading its proof. PAT and TSD were not adopted or newly read in this branch.

## 6. Primary source and administrative check

The [Friedli–Velenik chapter](https://www.unige.ch/~velenik/smbook/Curie-Weiss_Model.pdf), revised 22 August 2017, was opened through public web research. Definition 2.1 and Theorem 2.2 identify the author's convention \(d\beta=1/2\) at the critical parameter used in CM1. The needed part of Section 2.5.2, including its Gaussian integral and potential formula, was read directly through a targeted find result. This is original-author exposition and attribution; CM proves its own square completion, conditional Gaussian identity and every uniform finite-N estimate.

The source's later exercises and the rest of its critical-asymptotic theory were not adopted. An attempted DOI open of Ellis–Newman, The Statistics of Curie–Weiss Models, returned an inaccessible-url error. Its search metadata is not a full article read and supplies no premise. Other search results were routing only and are not cited as proof.

No mathematical program, symbolic algebra system, graph scan, numerical integration, Monte Carlo experiment or old certificate replay was used. Commands only read files, retrieved source text, reconstructed Git blob identities, checked file bytes and recorded hashes. The new main contains no control characters other than ordinary newline/tab. File and source checks are not independent proof votes.

The final result still requires the coordinator's assigned complete nonparticipant review. The intended next original-model question is whether a useful actual source-specific high-order or normalized reference estimate can replace the losses identified by PS, while paying the cubic model's spatial correlations. CM establishes a mechanism on its stated pair-Ising calibration and leaves that original-model bridge open.

