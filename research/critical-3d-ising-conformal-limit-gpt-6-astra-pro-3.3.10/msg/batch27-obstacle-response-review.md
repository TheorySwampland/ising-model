# Independent full review of the obstacle response measure

Unit **Ising 3.3.10**. Reviewer: **/root/batch25_integration**. Date: 2026-10-12 UTC. Reviewed author: **/root**; credited earlier mathematical contributor: **/root/stress_route**.

**Verdict: scoped PASS for the exact entire frozen candidate identified below, without REQUEST CHANGES.** The finite union semigroup, exact loss split, critical uniform-domain approximation, continuous nonnegative cumulative response and conditional native interface are valid under the manuscript's stated hypotheses. The review does not prove positive response mass at the required vanishing intensities. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Exact object, independence and actual reading

The object reviewed is the whole work/obstacle-response-measure.md, including all 23 numbered items, unnumbered arguments, source table, contributor disclosure and final references.

| Identity | Value |
|---|---|
| Mathematical freeze bytes / LF | 21,176 / 255 |
| Git blob | 74ed781947a52825ca5ca9a2c99d2018fe7cafcd |
| SHA256 | 75e7ad11e702ea1d04114ea8f3422e813977c9ff3ec21b5e984711ece6503ce8 |
| Personal candidate reading | Every LF 1–255, including the full source and provenance section |
| Byte comparison | Canonical candidate equals the separately saved original mathematical freeze |
| Mutation scope | This review file only |

This agent previously integrated documentation for FOC25. That work neither developed ORM nor reviewed its draft. Inherited conversation context did summarize the earlier stress_route ideas about the finite generator, endpoint split and integrated remainder. Thus this is not a claim of a blinded review with no exposure to precursor ideas. The reviewer supplied no ORM mathematical argument, suggestion or edit before the frozen assignment, and independently reconstructed the whole frozen proof here. The earlier FOC documentation role and any earlier vote on another manuscript do not count as ORM votes. Root and stress_route are contributors and cannot add independent votes to this one.

The complete repository AGENTS.md and original problem.md had been personally read in this same agent. Their identities were rechecked here: AGENTS.md is 817 bytes / 30 LF, blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a, SHA256 49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25; problem.md is 2,354 bytes / 18 LF, blob 30a1064c0386821a8a3653fa52eb0e8791b92a76, SHA256 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634. AGENTS2 was not read.

Both direct mathematical sources were fetched through the GitHub plugin at their specified immutable commits. Returned file contents were compared exactly with the personally read local versions; both comparisons agreed, as did their blob identities.

| Direct main | Fixed commit and blob | Bytes / LF | Actual personal reading and operative use |
|---|---|---:|---|
| [NCO22][NCO] | 70b71b85b207307ffb5df0e468de5aba52c4839e; bf5f42cc22f1237ab6aac4946ca192d583b8768f | 37,756 / 462 | All LF 1–462 read for this review. An initial aggregate output was truncated; a complete subsequent read of 1–310, overlapping the already displayed complete 299–462 tail, recovered the whole main. Original law, confinement, ordinary obstacle marginal and exact unpaid NCO29 interface checked. |
| [FOC25][FOC] | c2698152aa6d648c332b891771cff280bd55b8e2; 842898852fc36826fc51f00d123ad95dc3e298a3 | 30,531 / 433 | All 433 LF personally read earlier in this same agent's FOC integration. The fixed remote text was now verified byte-for-byte unchanged. Its probe construction, positive Green capacity, avoidance marginal and FOC7 restrictions are the operative input here; its other benchmarks are not needed for ORM3–22. |

NCO's SHA256 is ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a; FOC's is 81d9099761a5f334fc14b914aad65de70c199fb60bc9c013fc87c78fe6d0ad7b. A whole-source read does not recursively re-audit NCO's NSR/current-law, VO/GO or containment ancestors, or FOC's classical fractional/interlacement references. No older PASS label was used instead of the operative arguments.

[ADS v3][ADS] was read directly in its arXiv HTML rendering: displayed 0–247, with the elided introductory passage recovered by the complete overlapping 43–258 return. Operative coverage includes finite plus/free conventions, Theorem 1.2, Corollaries 1.4–1.5 and the explicit nearest-neighbor application. This is verification of the established critical zero-magnetization statement and applicability; the paper's Sections 2–3 current/percolation proofs and appendices were not fully audited here. No external raw-byte hash was obtained. Display line ranges are not raw LF counts.

## 2. Hypotheses and model separation

The source assumptions are substantial and correctly retained: \(w\ge0\), \(w\not\equiv0\), and \(w\in\ell^1(\mathbb Z^3)\). Since the original free zero-field Ising correlations obey \(0\le G_D(x,y)\le1\),

\[
0<V_w,\qquad
\sum_xw_x^2\le V_w\le\left(\sum_xw_x\right)^2<\infty.
\]

The lower bound follows from the full-domain diagonal \(G(x,x)=1\) and nonnegative off-diagonal terms. Thus the only global variance division in the result is valid. A finite source restriction may be identically zero; the finite formulas do not divide by that variance and remain valid. Empty retained domains have all quantities zero.

The kernel assumptions give a well-defined finite capacity for every nonempty finite set. The minimum of the continuous energy on the compact nonnegative probability simplex is positive by strict positive definiteness. These assumptions alone are not asserted to construct an obstacle process: the existence of the finite-avoidance laws ORM1 for every \(u\ge0\) is an additional explicit premise. The proof below uses that premise, not a general claim that every such positive kernel is an interlacement Green kernel.

The two cited examples satisfy it. NCO constructs the ordinary rate-one-per-directed-edge walk marginal with \(g=(-\Delta)^{-1}\), retaining the total rate six and corresponding \(6u\) classical level. FOC first constructs the full-space fractional generator, then its killed exit-flux construction and fixed-intensity marginal, with the vertex/embedded-Green normalization already canceled. Their heat representations give symmetric nonnegative kernels; their strictly positive integrable Fourier densities give strictly positive finite restrictions and finite positive diagonals. ORM needs these facts and the avoidance marginal, not the walk variance benchmark.

The domain covariances defining \(V_w(D)\), \(H_J(D)\) and the differences in \(R_J(D)\) are free covariances on induced subgraphs of the original nearest-neighbor model at \(\beta_c\). In particular, the fractional probe does not fractionalize the Ising interaction. The finite interpolations later in the manuscript temporarily lower specified original bonds for an exact derivative formula; they do not substitute their covariance for the fixed endpoint target.

## 3. Avoidance determines the finite union generator: ORM6–ORM9

For a finite window \(J\), the event \(\mathcal O^u\cap J=T\) requires avoidance of \(J\setminus T\) and presence of every point of \(T\). Applying inclusion–exclusion to the latter gives exactly ORM6, including its sign and the set \((J\setminus T)\cup B\). At zero intensity every nonempty finite test set is avoided almost surely. Thus \(p_{J,0}\) is the point mass at the empty set.

For each nonempty \(T\), the finite exponential sum is differentiable, starts at zero, and is nonnegative for nonnegative intensities. Its right derivative at zero is therefore nonnegative and equals ORM7. The empty probability is \(e^{-u\operatorname{cap}_k(J)}\). Differentiating total probability gives

\[
\sum_{T\ne\varnothing}\nu_J(T)=\operatorname{cap}_k(J)<\infty.
\]

Similarly, the probability to hit \(E\subseteq J\) is \(1-e^{-u\operatorname{cap}_k(E)}\). Its derivative gives the second identity of ORM8. Empty \(E\) produces zero on both sides. All differentiations here are of finite sums. No exchange of an infinite sum and an intensity derivative is hidden in these identities.

Independent level-\(u\) and level-\(v\) obstacles have union avoidance equal to the product of their avoidance probabilities. ORM6 then identifies their union's entire finite law with level \(u+v\). Consequently the transition on retained sets is

\[
(P_hf)(D)=\sum_{T\subseteq J}p_{J,h}(T)f(D\setminus T).
\]

Expanding at zero, with the differentiated empty probability and the total-rate identity, gives precisely

\[
\mathcal L_Jf(D)=\sum_{T\ne\varnothing}\nu_J(T)
\bigl[f(D\setminus T)-f(D)\bigr].
\]

Because there are finitely many states, the expansion and generator calculus are valid for every function on them. Terms with \(T\cap D=\varnothing\) are harmless null jumps. A common trajectory-space construction over all intensities is unnecessary. The jumps are correlated deletion sets with the actual rates; replacing them by independently deleted sites would generally change the generator.

## 4. Exact loss split and diagonal conventions: ORM10–ORM13

For a fixed deletion set \(T\), let \(C=D\setminus T\). The exact decomposition is

\[
\begin{split}
V_w(D)-V_w(C)
={}&\sum_{\substack{x,y\in D\\\{x,y\}\cap T\ne\varnothing}}
w_xw_yG_D(x,y)\\
&+\sum_{x,y\in C}w_xw_y[G_D(x,y)-G_C(x,y)].
\end{split}
\]

The first term removes endpoint pairs and retains their original \(G_D\). The second term has both endpoints still present. Free-domain GKS makes every latter covariance difference nonnegative; source nonnegativity then makes its entire weighted sum nonnegative. Signed-source versions of this positivity are not claimed.

Summing the first term against \(\nu_J(T)\) uses ORM8 with \(E=\{x,y\}\), giving its capacity, not the sum of two independent singleton rates. The second term is exactly \(R_J(D)\). This proves ORM11 with the correct sign. All pairs are ordered as in \(V_w\). If \(x=y\), the deletion event is counted once; if that endpoint survives, both diagonal covariances are one and the response is zero.

For distinct sites put \(q=k(x-y)\). The two-site energy is

\[
\gamma[a^2+(1-a)^2]+2q a(1-a)
=\frac{\gamma+q}{2}+2(\gamma-q)(a-1/2)^2.
\]

Strict positive definiteness and nonnegativity imply \(0\le q<\gamma\). The minimizer is exactly \(a=1/2\), so capacity is \(2/(\gamma+q)\). Repeated sites instead have the single admissible point charge and capacity \(1/\gamma\), also given by that same displayed expression because \(q=\gamma\). This checks ORM12 in both cases and yields

\[
\gamma^{-1}V_w(D)\le H_J(D)\le2\gamma^{-1}V_w(D).
\]

Taking the generator expectation under the finite semigroup now proves ORM13, including the right derivative at zero. The law in this step is the restriction of the infinite probe marginal to \(J\). No \(J\)-dependent killed capacity or different finite interlacement law is inserted when the free Ising volume is chosen to be \(J\).

## 5. Critical uniform approximation for every induced domain: ORM14

This is the step that makes the later limiting measure continuous. Its proof pays more than pointwise free-volume convergence.

The external input is the established \(m^*(\beta_c)=0\) for the original three-dimensional nearest-neighbor model. The ADS finite plus-state convention matches the \(m_N\) used here. The stated reflection-positive nearest-neighbor application in dimension three gives the required critical conclusion; finite plus measures converge to that plus state. Hence \(m_N(x)\to0\) for every fixed \(x\). No magnetization decay rate is imported.

Here is the finite coupling check in detail. Fix \(M\ge N\), a deterministic \(D\), and retained interior vertices \(D_N=D\cap J_N\). In the free Ising model on \(D\cap J_M\), condition on its spins outside \(J_N\). The conditional model on \(D_N\) has the unchanged internal nearest-neighbor bonds and boundary fields

\[
h_x(\tau)=\beta_c\sum_{\substack{y\in D\cap(J_M\setminus J_N)\\y\sim x}}\tau_y.
\]

These lie coordinatewise between \(-h_x^+\) and \(h_x^+\), where \(h_x^+\) has all retained outer spins plus. The free model on \(D_N\), whose field is zero, lies between the same two field configurations.

Couple four finite heat-bath systems with shared update clocks and uniforms: the plus and minus extremes and the two middle systems, one with field \(h(\tau)\) and one with field zero. Ferromagnetic internal bonds make each update probability increasing in neighboring spins; it is also increasing in the boundary field. Starting the extreme configurations at all plus and all minus keeps each middle configuration trapped between them for every update. The middle systems need not be ordered relative to one another.

Taking a stationary subsequential joint limit is legitimate on this finite state space. Each marginal has the unique finite Gibbs stationary law for its fixed boundary fields. At a site, a mismatch between the two middle spins requires a disagreement of the ordered extremes. Spin flip identifies the latter probability as

\[
P(\sigma_x^+\ne\sigma_x^-)
=\frac{E\sigma_x^+-E\sigma_x^-}{2}
=\langle\sigma_x\rangle_{D_N,h^+}.
\]

The free middle marginal is the same for every conditioned outer configuration. Averaging over the actual outer law therefore yields a coupling of the desired finite larger-domain marginal with the actual free model on \(D_N\); it does not reweight either marginal.

The final comparison with \(m_N(x)\) also uses the correct sign conditions. Add each missing vertex of \(J_N\) as an initially decoupled spin. Increase the missing ferromagnetic internal bonds and the missing plus-boundary fields until the full original box with plus boundary is obtained. During this comparison all fields are nonnegative, so standard GKS monotonicity applies to the one-point function. It gives

\[
\langle\sigma_x\rangle_{D_N,h^+}\le m_N(x).
\]

No GKS comparison at the possibly signed conditioned middle field \(h(\tau)\) was used. That middle field was controlled through the explicit monotone coupling instead.

For products of two spins, a change has magnitude at most two and requires a mismatch at one of its endpoints. The coupled expectation difference in absolute value is therefore at most \(2[m_N(x)+m_N(y)]\). Free-domain GKS supplies the nonnegative direction of \(G_{D\cap J_M}-G_{D_N}\). Letting \(M\to\infty\) through the defining free exhaustion proves ORM14, with its upper bound independent of \(D\). The case \(x=y\) has zero difference and is included; absent endpoints are excluded in ORM14's premise and handled separately by source tails.

Neither this coupling nor the magnetization comparison uses a doubled domain, additional reflection bonds, changed temperature, source tilt or conditioned source law. Such models could not inherit ORM14 from this argument without further comparison.

## 6. Uniform source and endpoint approximations: ORM15–ORM18

Let \(S_w=\sum_xw_x\) and \(t_N=\sum_{x\notin J_N}w_x\). Pairs with at least one endpoint outside \(J_N\) have total weight at most \(2S_wt_N\); \(G_D\le1\) pays this entire part. For both endpoints inside, summing ORM14 gives at most

\[
2\sum_{x,y\in J_N}w_xw_y[m_N(x)+m_N(y)]
\le4S_w\sum_{x\in J_N}w_xm_N(x).
\]

This proves ORM15 with its stated coefficients and uniformly in every deterministic \(D\). The tail tends to zero by summability. Extend \(m_N(x)\) by zero outside \(J_N\) for the remaining sum; it tends to zero at every fixed site and is bounded by one. Dominated convergence with summable \(w\) gives \(E_N(w)\to0\).

The approximation is at fixed \(w\). Boundary sites can have large \(m_N\), and no spatially uniform magnetization bound is needed: the source sum is handled by domination. For growing Gaussian widths, the argument does not specify a common physical cutoff, a polynomial size, a uniform normalized error rate, or an interchange of \(N\) and \(R\) limits.

The finite function \(D\mapsto V_w(D\cap J_N)\) depends only on retained vertices in \(J_N\). Uniform convergence therefore gives the stated measurable, uniformly cylinder-approximable functional on all retained sets. This conclusion is established before selecting an obstacle distribution.

For a fixed intensity, use one infinite obstacle realization to compare the increasing free domains \(J_N\setminus\mathcal O^u\). Pairwise GKS and nonnegative summation give the monotone limits of both \(\mathcal V_{w,J_N}\) and \(\mathcal H_{w,J_N}\) in ORM16. The second limit is the exact infinite sum ORM17 because \(c_k(x,y)\) is a fixed nonnegative pair weight independent of the free-volume cutoff.

Moreover the deterministic approximation for the endpoint-weighted functional is bounded by \((2/\gamma)E_N(w)\): multiply the nonnegative endpoint-tail and retained covariance differences by \(c_k\le2/\gamma\). Averaging these two deterministic bounds under any obstacle marginal proves ORM18 uniformly over all \(u\ge0\). The marginals at different intensities need not be coupled to obtain that uniform bound.

For finite \(J_N\), both expectations are finite sums of analytic functions \(p_{J_N,u}(T)\) times fixed finite Ising quantities. Their uniform limits are continuous on \([0,\infty)\). Uniform convergence of these functions gives no convergence of their derivatives, and the manuscript does not infer it.

## 7. Positive atomless response measure: ORM19–ORM20

Integrating the finite derivative identity before taking any volume limit gives

\[
\mathcal I_{w,J_N}(u)
=V_w(J_N)-\mathcal V_{w,J_N}(u)
-\int_0^u\mathcal H_{w,J_N}(t)\,dt.
\]

The initial term is indeed \(V_w(J_N)\): at zero intensity the obstacle is empty almost surely. Globally this also follows from zero singleton hit probabilities and the countability of the lattice. Each \(\mathcal I_{w,J_N}\) is the integral of the nonnegative continuous \(\mathcal R_{w,J_N}\), so it is continuous, nondecreasing and zero at zero.

At a finite intensity horizon \(U\), the three terms in the difference from the proposed infinite expression cost, respectively,

\[
E_N(w),\qquad E_N(w),\qquad
\frac{2U}{\gamma}E_N(w).
\]

Thus the uniform error in ORM20 is exactly at most \((2+2U/\gamma)E_N(w)\). No derivative or density limit occurs. The resulting \(\mathcal I_w\) is continuous, nondecreasing and starts at zero. The finite identity and nonnegativity also give

\[
0\le\mathcal I_{w,J_N}(u)\le V_w(J_N)\le V_w,
\]

so the limit is bounded by \(V_w\) for all \(u\). Its Lebesgue–Stieltjes measure is therefore nonnegative and finite, with total mass at most \(V_w\). Continuity eliminates atoms at positive finite intensities; the convention \(\mathcal I_w(0)=0\) gives no atom at zero. No assertion about a compactified atom at infinity is involved.

The stated weak convergence on every compact intensity interval also follows. For \(\varphi\in C^1([0,U])\), integration by parts gives

\[
\int_{[0,U]}\varphi\,d\mathcal I_{w,J_N}
=\varphi(U)\mathcal I_{w,J_N}(U)
-\int_0^U\varphi'(t)\mathcal I_{w,J_N}(t)\,dt.
\]

Uniform convergence passes both terms. Continuous test functions then follow by uniform approximation and the common total-mass bound \(V_w\). The same identity holds for the continuous limiting distribution function. This justifies weak convergence including the interval endpoints; no boundary atom has been overlooked.

No monotonicity in \(N\) of the instantaneous \(R_J(D)\), its expectation, or the varying trace rates \(\nu_J\) was needed. Their cumulative functions need not be monotone across \(N\) either; convergence comes from the exact integrated identity. A continuous singular part of \(d\mathcal I_w\) remains permitted. The finite response densities do not automatically yield an absolutely continuous limiting measure.

## 8. Endpoint fee and real-scale limits: ORM3–ORM5

Passing the finite endpoint bounds through ORM16 gives

\[
\frac{\mathcal V_w(u)}{\gamma}
\le\mathcal H_w(u)\le\frac{2\mathcal V_w(u)}{\gamma}.
\]

The definition of \(\mathcal I_w\) is the first identity in ORM3. Since \(\mathcal V_w(u)\le V_w\), division by the positive \(V_w\) gives the exact error representation

\[
1-A_w(u)-\frac{\mathcal I_w(u)}{V_w}
=\frac1{V_w}\int_0^u\mathcal H_w(t)\,dt
\in[0,2u/\gamma].
\]

This proves ORM4, including zero intensity. The error bound is independent of the source, although the volume cutoff needed to define each quantity is not. Therefore it can be applied after each fixed-source construction to the family \(w_R\), with any prescribed \(u_R\to0\). For a fixed probe \(\gamma\) is constant, and the two functions in ORM5 differ by a quantity tending to zero. Their real-\(R\) liminf values coincide. Neither monotonicity of \(u_R\) nor an integer subsequence is required.

For a fixed \(\alpha\), both \(\alpha/R\) and \(\alpha/R^p\) with a fixed admissible fractional parameter tend to zero. A positive liminf of the normalized retained-response mass is thus equivalent to some uniform positive eventual variance deficit. The constants can be selected after that liminf; no source-amplitude bound is supplied by this equivalence.

The auxiliary large-intensity estimate is also valid. From ORM13, \(\mathcal V'_{w,J_N}\le-\mathcal V_{w,J_N}/\gamma\). Finite Gronwall gives \(\mathcal V_{w,J_N}(u)\le V_w(J_N)e^{-u/\gamma}\), including the case of zero finite source. Passing the two variance limits yields \(\mathcal V_w(u)\le V_we^{-u/\gamma}\). It concerns large intensity and supplies no fixed drop at a vanishing \(u_R\).

## 9. Exact bond interpolation of retained response: ORM21–ORM22

For a finite deletion event, set \(C=D\setminus T\) and \(B=D\cap T\). Keep internal bonds of both sets unchanged and scale only crossing bonds by \(t\). At \(t=0\) the partition function factors into the two free subsystems, so retained products have exactly their original free \(C\)-expectation. At \(t=1\) they have the original \(D\)-expectation.

Differentiating the finite Boltzmann weight and its partition normalizer gives

\[
\frac d{dt}\langle\sigma_a\sigma_b\rangle_{D,t}
=\beta_c\sum_{\substack{\{x,y\}\text{ NN}\\x\in C,\ y\in B}}
\operatorname{Cov}_{D,t}(\sigma_a\sigma_b,\sigma_x\sigma_y).
\]

The sum is over unordered crossing bonds once each. All couplings remain nonnegative and the model has zero external field, so GKS gives nonnegative covariances of these spin monomials. Repeated labels reduce with \(\sigma_x^2=1\); in particular \(a=b\) makes the covariance zero. Integrating proves ORM21.

Multiply by the original retained weights \(w_aw_b\), sum the ordered endpoints, and then the finite rates \(\nu_J(T)\). The endpoint sum is exactly the covariance of \(M_{w\mathbf1_C}^2\) with the crossing bond, giving ORM22. Empty \(B\), empty \(C\), or no crossing bonds contribute zero. No conditional source normalizer has been omitted, since the source in each term is explicitly the restriction to that actual \(C\).

This formula involves an inhomogeneous interpolation of each actual correlated deletion event. A fixed full-domain covariance, a uniform-temperature covariance, or a different deletion law would require a new comparison. The source and graph both vary with the event. A full-domain cumulant estimate alone is not asserted to pay the total positive response in ORM20.

## 10. Original native law and conditional consequences: ORM23

The direct NCO proof keeps the ordered mark density \(w_R(a)w_R(b)G(a-b)/V_R\). Its finite complete odd-record factor contains that source normalization and the even exterior partition ratio. The comparison of those exterior ratios has the direction needed for confinement: increasing the incident edges changes the full-domain log partition by at least the corresponding smaller-domain change, by GKS. Summing complete records gives NCO20.

NCO then passes the original full-domain record at fixed \(R\), using its explicitly retained complete-record limit, and separately the absolutely summable Gaussian source/free-covariance sums. It obtains NCO22 for every deterministic infinite induced set. This is the precise already paid interface used by ORM23; no new TV claim for an entire infinite current or every random-domain current is adopted.

Condition on the independent obstacle and apply that deterministic interface. Alternatively condition on the original almost surely finite native marked set and apply ORM1. The two orders give

\[
E_{Q_R}e^{-u\operatorname{cap}_k(S)}
=E\,Q_R(S\subseteq\mathbb Z^3\setminus\mathcal O^u)
\le A_{w_R}(u).
\]

The covariance in the right side is measurable already by finite approximants, and the stronger ORM15 approximation is compatible with it. Physical repeated marks are retained. The native complete odd component is not equated with a positive-current, augmented or FK component.

The final quantified equivalence follows directly from ORM4. If \(\mathcal I_{w_R}(u_R)/V_{w_R}\ge\delta>0\) eventually, then \(A_{w_R}(u_R)\le1-\delta\). If instead \(A_{w_R}(u_R)\le\theta<1\), then

\[
\frac{\mathcal I_{w_R}(u_R)}{V_{w_R}}
\ge1-\theta-2u_R/\gamma
\ge(1-\theta)/2
\]

for every sufficiently large real \(R\). The source-amplitude assumptions needed to turn the ensuing probe-capacity quantile into a positive original weighted-capacity level are still the separate NCO/FOC assumptions. They are not proved by reformulating the variance deficit.

## 11. Degenerate cases and scope checks

Several exact cases check the directions and the need to retain the missing lower bound.

* If \(D=\varnothing\), or a finite retained set carries no source, then \(V,H,R\) all vanish. No finite variance is divided by in the generator or approximation proof.
* If a deletion jump misses \(D\), it contributes zero to the generator and both loss terms. If it removes all of \(D\), every loss is an endpoint loss and the retained response is zero.
* Repeated endpoints contribute one singleton capacity \(1/\gamma\), and their retained response is exactly zero. The two-point formula agrees with this case rather than double-counting it.
* For the allowed source \(w=c\mathbf1_{\{z\}}\), \(c>0\), one has \(V_w=c^2\), \(\mathcal V_w(u)=c^2e^{-u/\gamma}\), \(\mathcal H_w(u)=\mathcal V_w(u)/\gamma\), and \(\mathcal I_w(u)=0\) exactly. Thus the general theorem cannot imply positive retained-response mass for every nonnegative source.
* For the admissible probe \(k(x-y)=\gamma\mathbf1_{x=y}\), capacity is \(\lvert E\rvert/\gamma\), and independent exponential site deletion realizes ORM1. Its finite generator has singleton rates \(1/\gamma\) and all larger-set rates zero. This checks the independent special case without replacing a correlated probe by that law.
* The kernel must stay fixed for ORM5 as stated. A varying \(\gamma_R\) would need a separate condition \(u_R/\gamma_R\to0\). No such unmentioned extension is used.
* The source must be nonnegative for the positive retained-response split and the monotone source approximations. No signed-source or signed OS stress-form extension is adopted.

These are analytical checks of the displayed formulas, not numerical experiments or simulations.

## 12. Full coverage, limits and independent disposition

| Candidate items | Review outcome |
|---|---|
| ORM1–ORM2 | Probe existence is explicit; source, normalizer and original induced-domain Ising conventions retained |
| ORM6–ORM9 | Finite avoidance inversion, nonnegative rates, hit-rate identities and union generator reconstructed |
| ORM10–ORM13 | Ordered endpoint split, singleton diagonal, exact pair capacity and finite intensity derivative reconstructed |
| ORM14–ORM15 | Actual finite boundary coupling, nonnegative-field magnetization comparison and fixed-source dominated approximation reconstructed |
| ORM16–ORM18 | Same-marginal volume coupling, deterministic uniform bounds, finite analytic expectations and continuity checked |
| ORM19–ORM20 | Integrated response, compact uniform convergence, finite atomless measure and compact weak measure convergence checked |
| ORM3–ORM5 | Exact decomposition, vanishing endpoint error and all-real liminf equivalence checked |
| ORM21–ORM22 | Finite crossing-bond derivative, correct inhomogeneous graph, retained source and repeated-label cases checked |
| ORM23 and final implications | Original native-law interface and conditional variance-loss equivalence checked; positive response payment remains open |

The order used throughout is finite-window calculus first; fixed-source uniform domain approximation next; integration of the finite retained response before the volume limit; and only then substitution of the family of shrinking intensities. The original native-law comparison is already a deterministic-domain statement before independent obstacles are averaged. Neither a derivative limit, a common infinite intensity trajectory construction, nor a random-domain Ising covariance limit inferred solely from local obstacle convergence is required.

**PASS**, bound to the complete 21,176-byte / 255-LF candidate with blob 74ed781947a52825ca5ca9a2c99d2018fe7cafcd and SHA256 75e7ad11e702ea1d04114ea8f3422e813977c9ff3ec21b5e984711ece6503ce8. There is no REQUEST CHANGES finding. The author must read this entire report and explicitly accept its scope before recording adoption; that reception adds no independent vote. Any mathematical revision to the frozen candidate requires review of the changed complete manuscript.

No uniform positive response mass, original Ising power law, positive source amplitude, full-mesh field convergence, Schwartz mixed-moment passage, non-Gaussian limiting law, complete scalar OS including clustering, separated-kernel regularity, prescribed two-point normalization or full finite-image Möbius/SCT covariance has been established by ORM. The original joint problem remains OPEN.

Only analytical reconstruction, direct source reading and file-identity bookkeeping were used. Python was run through uv for byte/LF/hash and exact-content checks, not as mathematical evidence. This reviewer changed only this new review file, did not modify the candidate or any other unit, did not write to the remote repository or Forum, and did not count tool behavior, publication status, response timing or any previous PASS token as proof.

[NCO]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md
[FOC]: https://github.com/TheorySwampland/ising-model/blob/c2698152aa6d648c332b891771cff280bd55b8e2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/fractional-obstacle-calibration.md
[ADS]: https://arxiv.org/html/1311.1937v3
