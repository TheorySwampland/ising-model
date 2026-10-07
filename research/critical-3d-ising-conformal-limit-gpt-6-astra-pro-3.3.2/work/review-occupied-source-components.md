# Independent review: occupied source-component branching

Research batch 27, **Ising 3.3.2**. Review completed on 2026-10-07 UTC. Reviewer: the separately assigned non-author investigator. I first received the two completed manuscripts for review; I did not supply their parity argument, concentration bound, clock closure, local observation estimates, or accepted-record calculation. Other units and the repository were read-only in this review. This scratch review is intended for the unit's work/review-occupied-source-components.md.

## 1. Decision, exact versions and reading scope

**Decision.** The two main arguments pass independent reconstruction under their stated and retained hypotheses. They prove quantitative branching in the actual occupied support of the original sourced-plus-vacuum component, an exponential activity bound on its low-density exception class, and localized positive-probability mass estimates with the Gaussian endpoint source unchanged. The accepted-budget extension correctly keeps the internal occupied record. These results do not prove branching of the native odd first-current component or positivity of the physical fourth response.

The following final content binding was checked after all reported corrections and attribution updates were read. A Git blob below is a content identity, not a claim that the current manuscript has already been published.

| Final file | Bytes | Git blob | SHA-256 | Fresh textual scope |
| --- | ---: | --- | --- | --- |
| [work/occupied-branch-activity.md](occupied-branch-activity.md) | 24602 | 2cf90ce038da6d05fe5f60ce67cf366aa9d50fe6 | 689d32a94a97109cb681d9bb95981a7bedb02497c0d63a947cde71098a7f3b52 | Complete main |
| [work/occupied-branch-local-mass.md](occupied-branch-local-mass.md) | 23259 | d6afc6eea184eea38b9d37395d9f5beab8860a4d | f0a507a13b1270a4928c5a3ff7cb9cc6f46f958e090b4a757c3600921efb1066 | Complete main |
| [work/occupied-branch-input-audit.md](occupied-branch-input-audit.md) | 16564 | 16cd5f6d9f2c0ee94beabcb214c69d0e36e3138a | 008581e377caac85e69666b57cabedf85875f4834c5296d70e0112458ba67846 | Complete file |
| [input/batch27-resumption.md](../input/batch27-resumption.md) | 10616 | e652cc9136befefd5fbe9003def6d460a49f53dc | 2a545c51e6b8e84845a1b04c491d06d60ca259103288f3983e02ca16088995ce | Complete file |
| [ENTRY.md](../ENTRY.md) | 22105 | a2a78d8f2d356feb549a71ff2c6daf2b5b1221ad | a4b93b5cd1ee547077a34deec8fa382716020009c5a854116ba3bc618d21d287 | Complete batch-27 section; full-byte identity only for history |
| [README.md](../README.md) | 108216 | f2c5d85addef43c3562071e221e053933fef7c3d | 8d60b77fe0a5a58bd9abbab2f6280bb93a67b159bd41da0c89cc85dbc617678b | Complete batch-27 section; full-byte identity only for history |
| [output/status.md](../output/status.md) | 209509 | 5e314bb549b986c27a1d4db6fd0dd05a117e8b6f | 20ad8c54a614b4fc9e11efab12fee9e3e06ce7b84d9e5d84341604ed3886ff91 | Complete batch-27 section; full-byte identity only for history |
| [work/source-audit.md](source-audit.md) | 117774 | 6cd62c32610b300cb8ebc0324170fd26355cd708 | e12d3a3f1b17d034704d6c897aa30065bd60ce2bd21c986ad8e335d601da50f4 | Complete batch-27 section; full-byte identity only for history |
| [checks/README.md](../checks/README.md) | 31352 | 046726f4e98a35116913ce5f523f4a1570a38208 | 64560fea2dc87bd4bcf1e9c6d2164e501dbd05c7a48d8df710574d97c4338a1c | Complete batch-27 section; full-byte identity only for history |

I completely read both main manuscripts: every section and OA1–OA29, and every section and OL1–OL27. Their finite assumptions, full-source passage, consequences, final limitations and attribution sections were included. I also read the complete contributing input audit and resumption record. For the five large existing overview files, my new textual reading is limited to the complete batch-27 sections supplied in batch27-overview-sections.json; hashing their complete bytes does not turn this into a fresh full read of all historical sections.

The retained mathematical inputs were read as follows:

| Input | Fresh reading and use in this review |
| --- | --- |
| weighted-clock-source-mass.md | Complete WC1–WC21 and all prose; independently reconstructed the finite clearing identity, weighted generator and WC1–WC9, together with the fixed-source/full-source passage and WC16–WC20. The old history theorem is not a premise of the new one-step activity bound. |
| source-component-branch-count.md | Complete BN1–BN26, including BN16a, the singleton proof, regularized moments, record passage, susceptibility scaling and extended-mean statement. |
| native-path-capacity-anchor.md | Complete §§1–4, including all of the finite one-/two-visit proof (2.1)–(2.5), the native/augmented distinction, and the capacity criterion (2.7)–(2.8); I also read the following §5.1. No fresh full reading of its later sections is claimed. |
| true-deletion-horizon.md | §§1–3, through H13, for the retained one-step variance-loss identity H2 and its law/normalization. Its remaining history and spatial results are not new premises here. |
| Unit 3.3.5 accepted-interaction-response.md | The exact saved 21,556-byte file was read completely, AI1–AI39. I reconstructed the finite activity argument AI11–AI29 and the deterministic/marginal budget used below. Its upstream critical-temperature certificate remains an attributed input. |
| Original unit white-source-occupation.md | First 170 lines of the exact saved source, including the entire unconditional screen (7)–(11). Reading the surrounding white-sequence setting does not adopt that hypothesis or its later conclusions. |
| Unit 3.3.4 ghost-critical-geometry.md | Complete §6, GG33–GG37, and complete §7, including GG38 and its failed-transfer discussion; this was a late directed attribution check. I did not read or certify its earlier ghost/Palm proofs. |

The main retained file identities are as follows; reading scope remains the preceding table.

| Retained file | Bytes | Git blob | SHA-256 |
| --- | ---: | --- | --- |
| Own weighted-clock-source-mass.md | 19452 | 00033e30d872de8bd93b3873be65ddfb92379d20 | 1cc47518697ec1e1034e51e9e68dbbc5f0f5a615f565445b7588809f09d150e0 |
| Own source-component-branch-count.md | 22109 | 11e8ee9ddaf392f50a941578ab65c5f25ada32b5 | 8d8b55c2dc58ed024139a6fde7c8dda5c6e926387068d0ae9b00f1627d3a50be |
| Own native-path-capacity-anchor.md | 27929 | 8dc8f628fd6fa2c43707e0d29645d638d53ac6fd | 98bc30e068c2dd2ea0a84f1e748df07b7adebf1a7d8360ee392cdc0278b9a6a3 |
| Own true-deletion-horizon.md | 23314 | b3821c8aba4263f28fd7b7e0d9e748d979b0797a | 36812a069626c5c9a9a48b7edc33acd5848d0548ca25eac0e69e437d007e11bb |
| 3.3.5 accepted-interaction-response.md | 21556 | a47a6371f109c67a4e20d37ed7e4e600166f5905 | 284f5abd20c4bb65c0e72d0d5fbd64f5869bfdc54059aa4cfdcc4f7a05ca6f38 |
| Original white-source-occupation.md | 18206 | 61fdeddfa35fc7f014c18f5e737ce4c904ee103a | 546cd4bf49da7ef11c1a1983fc5e9191043a5283b7a8ee98fb169ea1bf55282f |
| 3.3.4 ghost-critical-geometry.md | 23288 | 9e5ec48820dd6140f3dfc435b22e4e8b6488d24b | 77db68338157ccaba7ca9d1c090b46b0799e76b59814fa1873ee804209ce0305 |

AI and the original screen are the saved versions at 1ceed41df13de010e0050c2f52e16c7a84474de0. The GG attribution version is pinned at 124453281b0ab0f722675717893e5a2ae3d5ed6f. I checked the identities of the provided exact copies; remote-tree and publication readback checks remain separately recorded by the unit.

This review did not independently reopen the ADC primary paper, the Duminil-Copin–Panis primary paper, or the full IP primary-source chain. ADC's one-/two-visit theorem was checked through the complete retained finite derivation. Critical bubble divergence and the quantitative applicability at beta_c are retained with the explicit source readings recorded in batch 26. The contributing input audit's separate primary reading is credited as that investigator's reading, not mine.

## 2. Finite laws, parity conditioning and whole components

The experiment starts with ordered marks a,b sampled with weight w_a w_b G_H(a,b)/V. It then samples independent original integer currents with boundaries a triangle b and empty. The complete root component includes all attached vacuum support. If a=b, the root remains marked; the source boundary cancels, rather than the component disappearing.

Fixing both complete parity fields removes every remaining boundary constraint on the integer counts: it has already been decided by those fields. The conditional weights factor over edges and currents. At an even edge the zero probability is 1/cosh(beta); an odd edge must be positive. Hence an edge with both parities even has union-occupation probability

\[
p=1-\operatorname{sech}^2\beta=\tanh^2\beta,
\]

and all other union edges are deterministic open edges. The uncertain edge indicators are independent. This conclusion applies to the specified two-current experiment; it is not an assertion of FKG for the unconditioned current law. It is also not the conditional law obtained after fixing the complete first current, which would only leave the weaker vacuum parameter.

Next fix the complete vertex set K=S, together with marks and parities, on a compatible positive-probability fiber. All edges crossing S are forced closed. A parity-forced open crossing edge would make that fiber empty, so no such edge occurs. The internal random edges retain exactly their product law conditioned on the event that all of S connects to a. This event is increasing. Outside edges produce no further internal density, since all crossing edges are closed and independence already holds on the parity fiber.

For an increasing bounded internal function Phi, product Harris gives

\[
E[\Phi\mid C_S]\ge E_{\mathrm{prod}}\Phi.
\]

The inequality reverses for decreasing functions. No replacement of the source coefficients, source-pair distribution, or exterior partition function is hidden in this conditioning. The proof uses only fibers of positive probability and covers canceled source marks.

The two mains have different finite graph scopes. OA uses induced cubic subgraphs, where the vertex bipartition is available, together with the adopted induced-branch activity range. OL's positive-moment comparison works on any finite simple graph with common positive coupling, provided every observing vertex has at least three available incident edges. The latter degree condition is explicitly retained in OL12 when the observer is the source itself.

## 3. Two-color concentration and the clock closure

On a fixed S, select three internal incident edges at each vertex of induced degree at least three. Let I_z record their joint occupation. Each succeeds under the internal product law with probability at least theta=p^3. Distinct centers of one lattice color have disjoint edge sets, even if their stars share a neighboring vertex. Thus independence within a color is valid; independence between colors is not used.

Keeping the larger color gives OA9's binomial lower domination with ceil(b/2) trials. Keeping both colors and applying Cauchy–Schwarz gives the sharper Laplace estimate

\[
E[e^{-s\widehat b}\mid K=S,\text{marks,parities}]
\le [1-\theta(1-e^{-2s})]^{b/2}
\le \exp[-\theta(1-e^{-2s})b/2].
\]

The first comparison uses the decreasing-function version of conditional Harris and the fact that the star count is at most the actual occupied-branch count. Since 1-e^{-2s} is at least 2s-2s^2, exponential Markov with s=eta/2 yields

\[
Q\{\widehat b\le(1-\eta)\theta b\mid K=S,\text{marks,parities}\}
\le e^{-\eta^2\theta b/4},\qquad 0<\eta<1.
\]

This verifies the constants in OA11–OA12. The case b=0 gives the valid bound one. Summing the individual star lower bounds also gives the conditional mean inequality E[widehat b|K=S] at least theta b.

The general-rate WC theorem can legitimately use rho_z=1 on every vertex, including vertices where w_z=0. Its exact clearing identity and generator are

\[
E_Qe^{-uR_\rho(K)}=\frac{E^{\rm clear}V_w(A_u)}V,\qquad
\frac{d}{du}E^{\rm clear}V_w(A_u)
=-E^{\rm clear}\sum_z\rho_z F_{A_u}(z)^2.
\]

The clearing process reveals complete components of one original double-vacuum record. Conditional exterior factorization and memorylessness justify the generator. Weighted Cauchy–Schwarz gives V_A^2 at most A_rho times the displayed dissipation; Jensen then solves the reciprocal differential inequality. For rho identically one, A_rho=sum w_z^2, S_rho=1/e_w and R_rho=|K|. Thus OA13 is precisely

\[
E_Qe^{-u|K|}\le \frac{e_w}{e_w+u}.
\]

It neither assumes a constant endpoint source nor changes Q.

Split according to b at most epsilon |K|. The adopted induced activity bound controls that part. On its complement, the event widehat b at most theta epsilon |K|/2 has conditional probability at most exp(-theta epsilon |K|/16). Multiplication by exp(c_occ |K|), with c_occ at most theta epsilon/32, leaves exp(-theta epsilon |K|/32). Applying the constant-rate clock bound gives the second contribution at most 32 e_w/(theta epsilon). Therefore OA15 has the claimed constants

\[
\varepsilon_{\rm occ}=\theta\varepsilon/2,\qquad
c_{\rm occ}=\min(c_0,\theta\varepsilon/32),\qquad
C_{\rm occ}=C_0+32/(\theta\varepsilon).
\]

The O(e_w) factor would not follow merely from bounding the last exponential expectation by one. Its recovery through the old general-rate clock theorem is an essential part of the proof. Constants are uniform in the finite cubic graph and source at fixed beta in the adopted range, and on compact beta intervals bounded away from zero. No uniformity as beta decreases to zero is obtained.

The weighted variant OA21 is also valid. The two-color factors have 1-e^{-2sf_z}; concavity on [0,m_f] bounds this below by f_z(1-e^{-2sm_f})/m_f. Chernoff with s=eta/(2m_f) gives OA22. The zero-observer case is separate and trivial. This only transfers a known induced weighted branch mass, which the global count theorem does not locate inside a specified observation window.

## 4. Verification of the retained induced activity input

The new closure uses AI2, so I checked its actual finite combinatorial mechanism rather than treating its theorem label as evidence. The complete-component activity for a fixed connected induced K is the same original source mixture as OA1. With n=|K|, ell=n-1, m=ell+g, and actual ambient degrees d_v, the spanning-tree bound and the even boundary-current subseries give

\[
Q_H(K)\le
\frac{(1-t^2)^2}{V_H}
\left(\sum_{z\in K}w_z\right)^2
\tau(H[K])(1-t)^{-2g}
t^{n-1}\prod_{v\in K}(1-t^2)^{d_v-2}.
\]

This is AI17. The collar exponent uses the actual edge boundary sum d_v-2m, including vertices near a finite outer boundary. Substituting 6n-2m would be unjustified. The degree-zero singleton factor cancels exactly.

The nonbacktracking child recursion uses the strict finite constant lambda=5q(1-q^2)^4<1 at q=13/50. Its degree factor is bounded by lambda for every nonroot degree from one to six. The displayed supersolution B_*=4A/(1-lambda) controls zero-child, one-child and at-least-two-child terms; the last terms have the explicit small factor zeta. The root has only a fixed additional six-slot bound. This controls the positive generating series, not a probability law of an infinite tree.

For low induced branching, g is at most 2B+1. The spanning-tree count is bounded by a binomial coefficient, and every selected rooted spanning tree has at most B+1 vertices with two or more children. The choices of epsilon and alpha in AI26 ensure a remaining exponential factor n e^{-5 alpha n}. Finally

\[
\left(\sum_{z\in K}w_z\right)^2
\le n\sum_{z\in K}w_z^2
\]

converts the rooted generating-series bound into C sum w_z^2/V_H. Positive sums justify this argument without interchanging an outer-volume limit with a tree ensemble. This reconstructs the portion of AI11–AI29 needed for OA4. The critical applicability still retains the existing strict beta_c<13/50 certificate, and does not replace it by an estimated temperature.

## 5. Global consequences, zero atom and infinite means

OA15 has the exact form used by the old BN proof. On the complementary event, widehat b exceeds epsilon_occ |K| and hence epsilon_occ M_w(K)/m. The WC normalized source-mass lower tail therefore gives OA16. For OA17, compare the two bounded exponentials. Their difference is nonpositive off the low-branch event; on it the positive part is at most min(1,t|K|/S). Both its probability and its first size moment are O(e_w), giving the stated minimum error. No differentiation of a t-independent additive error is used.

For the singleton, both source marks must be equal and all incident edges of both currents must vanish. The exact probability is

\[
\frac1V\sum_x w_x^2
\left(\frac{Z_{H\setminus\{x\}}}{Z_H}\right)^2.
\]

Z is the vacuum-current partition, or the spin partition divided by 2^{|H|}; an isolated spin consequently contributes one. The incident-edge Boltzmann bound gives a uniform positive lower ratio at the adopted coupling, so the singleton mass is comparable to e_w. Every singleton has zero actual occupied branching. This verifies OA18 and shows why every unregularized inverse positive power of widehat b has infinite expectation.

For the regularized powers, the nonnegative gamma integral of

\[
e^{-t/(\varepsilon_{\rm occ}\mathsf S)}
E e^{-t\widehat b/(\varepsilon_{\rm occ}\mathsf S)}
\]

gives OA19 for 0<r<1. The comparison integral is Gamma(1-r); the additive error is at most C e_w (epsilon_occ S)^r. The inequality e_w S at most one controls it uniformly below order one. Splitting the integral yields the logarithmic upper bound at order one and the order S^{r-1} upper bound for r>1. In the full Gaussian application the singleton and e_N S_N tending to 2^{-3/2} give the matching order for r>1. They do not decide the r=1 endpoint.

Since S_N is comparable to chi_N and e_N=o(N^{-4/3}), OA20 follows for all sufficiently large real widths. Each desired confidence has its own positive fraction. It does not give one fixed fraction with probability tending to one.

The infinite mean assertion is an extended-expectation statement. The retained bubble divergence and exact full-source occupation identity yield E|K|=infinity for each fixed N. Either the passed conditional mean inequality E[widehat b|K] at least theta b and BN26, or the unconditional ambient-star lower bound summed over all vertices, yields E widehat b=infinity. Almost sure finiteness of the complete component is compatible with this. No upper-tail non-tightness or finite-mean susceptibility comparison is inferred.

## 6. Full support records and the order of limits

The activity event depends on occupied edges, so convergence only of component vertex sets would be insufficient. The final OA passage corrects this explicitly.

Fix N and a finite endpoint-source cutoff first. The retained free-graph screen bounds escape outside a fixed localization cube by C_{N,L}/R on a sufficiently large outer-box tail. Its unnormalized finite-pair statement includes equal endpoints. It follows from the exact avoidance partition ratio, GKS monotonicity under exterior additions, the common-torus reflected screen, and the prescribed critical-state passage. None of its use here assumes a white covariance tangent.

Within a fixed cube, there are finitely many possible vertex sets and binary internal support records. An exact complete record forces every crossing collar edge to zero. Internal connectedness and this collar condition determine the whole component using only finitely many integer counts. Established convergence of the genuine finite-pair integer-current law passes these cylinder tests. Equivalently, on a fixed finite edge set its countable discrete law converges in total variation: finitely many limiting count atoms carry arbitrarily high mass, and the remaining tails are then controlled. No truncation of current multiplicities is introduced in the theorem.

The screen controls both localization tails. Consequently the complete binary-support record law converges in total variation. For each fixed S the bounded conditional-mean and conditional-Laplace tests also pass after multiplying by 1_{K=S}; summing over the countable finite S then gives the claimed actual-law consequences. This does not require conditioning on an infinite parity field.

For exponential activity pass a bounded truncation first, then increase the truncation by monotone convergence. Remove the source cutoff only after the fixed-source outer-box limit. The truncated endpoint law is exactly the full endpoint law conditioned on both endpoints belonging to the source cutoff, and uses the same infinite finite-pair kernel. Its total-variation distance is 1-V_{N,L}/V_N. The deterministic e parameters converge. The final moment and moving-threshold statements are derived in this identified infinite law, rather than being passed as unbounded observables or moving events through local convergence.

OL uses the same order for its queried support indicators. Observer cutoffs are separate from endpoint-source cutoffs. For a summable f, the deterministic remainder bound by sum_{z outside D} f_z passes its fixed positive integer powers; for arbitrary nonnegative observers the mixed-query expansion and Tonelli give extended inequalities. At fixed N the Gaussian weighted masses are bounded by W_N, despite the infinite mean of the unweighted complete count.

## 7. Positive moments, two visits and local mass

For a labelled k-tuple of query vertices choose a deterministic three-edge star at each. The event that all queries connect to the marked root and the event that all selected star edges are open are increasing in the parity-conditioned product measure. The union uses at most 3k distinct edges. Harris gives the conditional lower factor p^{3k}=theta^k, including repeated query vertices, overlapping stars and equal source marks. Nonnegative expansion proves OL5–OL7 and the stated mixed-product version.

If each observer has six available edges, the individual degree event has product probability at least P(Binomial(6,p) at least 3). Iterated Harris, rather than independence of overlapping degree events, proves OL8's optional improvement. No negative-moment, Laplace-order or stochastic-domination conclusion for the observing masses follows merely from these positive-moment inequalities.

The old two-visit formula was checked from the full finite derivation in native-capacity §2. Switching gives the shared-query source pair. Exploring the complete double-vacuum component yields exterior density ratios alpha gamma, alpha and gamma with both ratios in [0,1]; alpha gamma at least alpha+gamma-1 gives the connection bound. A canceled switched pair has ratio one, while coinciding original marks away from the query only imply alpha=gamma. The all-label qualification is therefore valid. The stronger negative correction is available but is not needed in this batch. Disconnected finite graphs cause no extra term: zero-correlation source pairs are omitted and the identities can be applied within the relevant components.

Under the unchanged augmented source law, the resulting old-input contractions are

\[
E M_f=\frac{\sum_z f_zF_z^2}{V},\qquad
E M_f^2\le\frac2V\sum_{z,u}f_zF_zG(z,u)f_uF_u.
\]

For f=w, weighted Cauchy–Schwarz gives the lower mean V/W and the potential supremum gives the upper mean lambda and second moment 2 lambda^2. This is a direct consequence of the old two-visit theorem. The observer does not redefine F or V. For occupied mass the lower first moment additionally uses the finite observer degree condition; the upper second moment is pointwise domination by M_f.

For the Gaussian, pairing displacement x with -x in the convolution proves the exact lower envelope F_N(z) at least w_N(z) lambda_N. All sums converge at each fixed N. The supremum-at-zero and comparisons lambda_N comparable to chi_N, V_N comparable to lambda_N N^3, W_N comparable to N^3 remain the existing source estimates.

For f=w_N 1_D, OL20 has first-moment lower bound theta lambda_N^2 A_{N,D}/V_N and second-moment upper bound 2 lambda_N^2 V_{N,D}/V_N. Here V_{N,D} is only the deterministic quadratic expression in the second-moment bound. The experiment is still normalized by V_N. Paley–Zygmund at t E L, followed by lowering the threshold to t times its displayed lower bound, gives exactly OL21.

For D_N(u,r), r at most 1/4 and rN at least 2 ensure both a uniform Gaussian lower bound depending on u and a lattice count comparable to (rN)^3. The diameter is at most 2rN, so

\[
A_{N,D}\ge c_u(rN)^3,\qquad
V_{N,D}\le C(rN)^3\chi_{\lfloor2rN\rfloor}.
\]

Substitution yields OL22's threshold c_u r^3 chi_N and probability lower bound c_u r^3 chi_N/chi_floor(2rN). Monotonicity gives its final c_u r^3 lower bound. This does not use an unproved small-radius upper susceptibility fraction. The constants are independent of r,N in the displayed range, with u fixed; the floor operations are consistent for real widths. Larger fixed cubes contain a smaller admissible cube. Since w_N is at most one, the same threshold is a valid lower bound for the actual occupied-branch count in that cube on the stated event.

This proves positive probability, not arbitrary confidence, in a prescribed observation window. No simultaneous almost-sure assertion about all windows follows.

## 8. Random finite measures

For the Gaussian weighted component measure mu_N and branch submeasure ell_N, the total-mass second moment is uniformly bounded. Their first spatial tail is bounded by a normalized lattice Gaussian tail. For real N at least one this tail tends to zero uniformly as the observation radius increases; one can compare each lattice cell with an integrable Gaussian envelope.

These two bounds establish joint tightness in the space of finite positive measures with weak convergence against bounded continuous functions. A direct compact-containment set bounds the total mass and imposes successively small masses outside an increasing sequence of radii. Its members are uniformly tight and bounded, hence relatively compact. The domination ell_N at most mu_N gives the second coordinate as well. The closed positive-measure order passes to every weak subsequential pair.

For limits along real N_j tending to infinity, WC also gives mu(R^3)>0 almost surely. To avoid any ambiguity about distribution-function endpoints, one can use its bounded continuous Laplace tests directly: S_N/chi_N has a fixed positive lower bound c, so E exp(-t mu_N(R^3)) is at most (1+ct)^{-1}. Total mass is continuous in this topology. Pass to the limiting law and let t increase to infinity to obtain zero probability of zero total mass.

For each nonnegative continuous compactly supported g, the first-moment upper and lower lattice sums are bounded by constants times

\[
N^{-3}\sum_z g(z/N)e^{-|z|^2/(2N^2)}
\quad\text{and}\quad
N^{-3}\sum_z g(z/N)e^{-3|z|^2/(2N^2)}.
\]

The latter bound includes the positive theta factor from occupied finite energy. The normalized second moments make the scalar evaluations uniformly integrable, so their expectations pass under weak convergence. Gaussian Riemann sums along N_j tending to infinity give OL27. A bounded second moment supplies uniform integrability of these first powers; no uniform integrability of the squared powers is claimed.

The restriction N_j to infinity is necessary for the continuum intensity conclusion. A fixed-width subsequence would instead retain lattice-supported intensities. The corrected main states this restriction explicitly.

The strictly positive intensity in an open region implies that some branch mass appears there with positive probability; the retained second-moment bound also gives a quantitative form for a fixed nonzero test function. It does not imply ell(R^3)>0 almost surely, that every open region is charged in one sample, samplewise diffuseness, or uniqueness of the law. The example of an abstract random atom explains this logical distinction and is not asserted to be an Ising counterexample.

## 9. Accepted internal-record extension

I checked OA23–OA29 with the actual internal integer record, since a vertex-set argument alone would not validate the new event.

For a complete record r with marks a,b, component K, interior current weights wt(r), and D=H minus K, both exterior currents are sourceless and all crossing counts vanish. Multiplying the original endpoint probability by the two current probabilities cancels the two-source normalizer exactly, giving

\[
Q_H(r)=\frac{w_aw_b\,\operatorname{wt}(r)\,Z_D^2}{V_HZ_H^2}.
\]

The canceled case a=b obeys the same formula. In the genuine two-step deletion law the second source is restricted to D with its original coefficients. Multiplying by the actual acceptance V_D/V_H cancels its variance denominator and the two exterior Z_D factors:

\[
\mu(r,s)=
\frac{w_aw_bw_cw_d\,\operatorname{wt}(r)\operatorname{wt}(s)\,
Z_{H\setminus(K\cup L)}^2}{V_H^2Z_H^2}.
\]

This expression is symmetric in the two complete records. Its two marginals are Q_H(dr) V_{H\setminus K}/V_H, at most Q_H(dr) by GKS for the unchanged restricted source. A source-extinct second step is the cemetery record, which has zero accepted mass.

Dividing by the two independent full-record masses yields exactly the disjoint-record density W_H(K,L)^2. Its value relative to the independent law may exceed one; the argument never treats it as a pointwise rejection probability. It is nevertheless a subprobability through its actual deletion representation.

OA15 controls both the probability and first size moment of the low-occupied-branch event. The two marginal bounds and the deterministic inequality

\[
0\le\log W_H(K,L)\le6\beta\min(|K|,|L|)
\]

then prove OA27. On the union event the minimum is at most |K|1_{A_occ(K)}+|L|1_{A_occ(L)}. This remains a valid full-record statement even though occupied degree is not determined by K alone.

The exact retained one-step mean loss H2 gives 1-mu(1)=delta_H. Since mu=(V_D/V_H) P_2 and V_D/V_H lies in [0,1], P_2-mu is a nonnegative measure of precisely this mass, not a signed cancellation. Including the cemetery case in the unweighted union event consequently gives OA28 with its indispensable additional delta_H. The corrected proof calls the spin variable X_w explicitly, distinguishing its fourth moment from the component mass.

For a root-pair law dominated by D_rho nu times nu, the comparison is applied before sampling original partners and current kernels. Nonnegative integration retains D_rho in all parts of OA27. The prescribed heat-root factor must likewise remain; no uniformity for a varying unbounded comparison factor is gained.

OA29 is only an ordered limsup bound for the actual finite experiments. Fix N, fix the original source cutoff, exhaust free outer boxes, then remove the source cutoff. Their normalizers converge and the uniform finite bound passes as written. No convergence of an infinite partition-function quotient or construction of an infinite adaptive deletion history is asserted. The unweighted analogue still retains delta_N.

## 10. Overview consistency, corrections and remaining obligations

The complete new ENTRY, README, status, source-audit and checks sections, together with the complete resumption and contributing audit, were checked against the two mathematical mains. They preserve the distinctions among induced degree, occupied union degree and native odd degree; between the endpoint source and a deterministic observer; and between independent, accepted and unweighted sequential pair laws.

Three clarifications were requested during review and incorporated into the main proofs:

1. OL27 and its surrounding subsequential statement explicitly require real widths tending to infinity.
2. OA22 explicitly states 0<eta<1.
3. The spin fourth moment in OA28 uses the separately defined spin variable X_w.

The first two are explicit quantifier repairs; the third prevents a notational collision with component mass. No finite inequality, constant, activity exponent or pair-law identity required retraction. Exact inverse replacement of these changes recovered the originally supplied complete proof bytes; subsequent attribution edits are separately read and bound in the final version.

The overview recovery check also detected two intentional relabelings of retained headings in ENTRY and README. The final checks and resumption records now disclose them. I verified that removing the new sections and reversing Published continuation: batch 26 to Current continuation: batch 26 in ENTRY, and Twenty-sixth batch (retained) to Latest research batch in README, restores every previous overview byte. The other three overview sections can simply be removed. Such file-scope checks are not evidence for any mathematical theorem.

The late attribution correction is supported by the read source. Unit 3.3.4 GG33–GG34 already conditions both original sourced currents on their parities and represents their remaining union support by independent Bernoulli padding with probability tanh-squared coupling. GG35–GG37 reserve some of that padding for adaptive bridges; its §7 explicitly retains the missing geometric input and distinguishes its base from a complete sourced-plus-vacuum component. The two new main paragraphs credit this precedent and independently re-derive the representation for their own law. No bridge inequality or ghost/Palm theorem is silently imported. Exact removal of those new attribution paragraphs restores the already reviewed main versions, with no formula change.

The batch's contribution is its specific conditional-component concentration, clock closure, observer estimates and accepted-record application, not an unrestricted priority claim for the parity identity or the two-visit theorem. The old contributing audit's bounded search statement is not promoted into a repository-wide novelty assertion.

No mathematical program, simulation, finite enumeration or unchanged checker was run by this reviewer. Computation only identified permitted file bytes, verified the small manuscript revisions and checked declared overview restoration. The review does not certify future publication success or later source changes.

The main open obligations remain substantive. Actual occupied branches can be created entirely by even edges while the native odd first-current component stays fixed. The local positive-probability bound does not produce a native capacity lower bound, a physical surviving-pair response, or a positive dense accepted-interaction bracket. The original positive Binder amplitude, fixed pure-power normalization, unique full-mesh field law, full-boundary recovery, signed GS12 and the complete conformal/OS conjunction remain unproved. The present finite and actual-law one-component results are accepted within that boundary.
