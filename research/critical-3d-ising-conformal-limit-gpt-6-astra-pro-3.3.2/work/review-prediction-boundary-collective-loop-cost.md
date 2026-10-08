# Independent review of the prediction part of current augmentation

Ising 3.3.2. Reviewer: markov_fractional_sources, canonical agent /root/batch71_recovery/markov_fractional_sources. Review freeze: 2026-10-08 19:22:57 UTC.

**Verdict: PASS for the exact frozen PB manuscript, all PB1–PB16, all unnumbered proofs, the exact K_10 certificate and the stated scope. No mandatory mathematical correction was found.** The new conditional-spin calculation proves that genuine prediction retains a collective loop correction: the old K_10 fixture violates the forest coefficient for the mean boundary correction, and the critical Curie–Weiss family has a positive limiting lower bound for that correction although every edge coupling tends to zero. A graph-uniform fixed-factor estimate and the prescribed critical cubic Ising problem remain open.

## R1. Independent role and the actual frozen objects

The author manuscript identifies capacity_boundary_research as the author of the new K_10 and Curie–Weiss conditional-field arguments, and root as coauthor of the short strict quartic-cumulant proof PB13. The author freeze was 2026-10-08 19:04:50 UTC. I received no PB proof or draft before that freeze and contributed no PB mathematical step before freezing. I previously contributed to a different CM/Markov manuscript; that is authorship/contribution there and is not an independent review of that different work. It creates no PB authorship. My post-freeze reconstruction below is review work on the already fixed PB claims.

I independently fetched the actual bundle and all four separate body blobs, read the complete manuscript and auxiliary bodies, and recomputed their identities in memory. Every bundle-embedded text equals the corresponding separately fetched body exactly. My object retrieval was recorded at 2026-10-08 19:11:37 UTC. The manuscript has exactly 290 literal LF and all sixteen displayed tags PB1 through PB16 in order; its intervening unnumbered proofs are included in this review.

| Actual author object | UTF-8 B | Literal LF | SHA-256 | Git blob |
| --- | ---: | ---: | --- | --- |
| Manuscript | 21539 | 290 | 376ecee7124ee12fa23666a4204dc8596ebd5caef4d209fc0877dc7691a0ccc9 | fce8361e9aa9ade2dd1ec7e0a6f83d7519c001df |
| Exact checker | 2421 | 31 | 3cf4635016ae0a4bd190d23963b39df08db6ec255c4ad993f1b95958c9f745d9 | af6be951bd6a94ab3647ff143890e5381dd50515 |
| Exact output | 3161 | 20 | 8a70645d9687efda557d02486136aa5f5082ad53a1482ca668e018908068cb32 | e0ebb096972e8476824f587ac8bb6b3bb00e7662 |
| Source/execution ledger | 14329 | 308 | 17440a6bc951a6cd0a84ec28fb25d2a963fc1756cc22095ec0d64246582bb17a | 5a5c1ece2f6ea296ad78d1053cb1077ea52a5bad |
| Bundle | 44340 | 40 | d2b86c1e9992fd35b44932f88fa0a1a3e29c6df11e499a9421b0f4b816ca4287 | 32b8e05e9b58140dc1dfeb7527e5b78f1799da7c |

All five objects have zero CR. The checker has 32 logical lines, 31 actual newline characters and no terminal LF; the other four have terminal LF. The initial task description's “32 LF” for the checker was a counting-label error, not a different object or a mathematical error. The frozen ledger records “lines: 32”, which is correct as a logical-line count. I reported the distinction; no checker or manuscript bytes were changed.

My independent UTF-8/SHA-256/SHA-1 helper was calibrated against the empty and abc SHA-256 values and the abc SHA-1 value. An initial helper attempt failed with a local temporal-dead-zone error before producing identities; it was fixed in memory and calibrated before the successful checks. Git blob identities include the exact UTF-8 byte-length header. Identity checks establish which text was examined; they are not the proof review.

## R2. Actual source reading and its limits

I fetched and semantically read all 17 direct source bodies in the author's ledger, totaling 312236 UTF-8 bytes and 4659 LF. I then independently fetched and completely read the 253-LF common-source forest manuscript supplied by root as an additional source. The resulting 18-body reading is 327949 bytes and 4912 LF; completion, including the forest supplement, was recorded at 2026-10-08 19:20:18 UTC. Every listed body has zero CR and a terminal LF. All source byte counts, SHA-256 values and Git blob identities were independently matched.

The following are actual body reads, not an inherited assertion that linked ancestors were read. Paths are the supplied source provenance; I fetched these exact immutable blob bodies and did not perform a fresh full repository-tree/path-binding census. HP and SACT each have two documented path aliases for one body, so neither is counted twice.

| Source | Full LF | UTF-8 B | Exact Git blob | SHA-256 |
| --- | ---: | ---: | --- | --- |
| rc | 251 | 16021 | f69e616b5f9132d285a33df8bd3cc67958c647dd | 14d38bba92010b8840d4bf2ddeedd5c7ce51a0b39abd4e94099b25118a88772f |
| rcr | 168 | 9339 | 0e5e9bbbb8181a5274ac16a090f65953da14a21d | 0b97be727e8a83e3a28889f3173bde16d9cc65cae7e169c25ba78d55b08ee090 |
| oe | 297 | 20716 | f6baaca18bf2b7159fca03ac3fe4b31ac9e5527d | 48a484b479d04f8e34ab3583ae5bfbb758fb9053df11f0818a6f087f7006c986 |
| oer | 223 | 23858 | 581a4028f9639c92da2a49cb14afe959b13ad5e3 | 7cd0927565f9f8b3b78db41128ed0f1e656fd62cd1bee7fabe8b85dbb65adcba |
| dss | 307 | 18060 | 0737ca3d32e3fbb2078b86e61830b2560bdb92c7 | 616be76c80f1fcdb409dd86d67d75ff69b19a467e8d2bd397c8f0fa03b26e93a |
| bpd | 167 | 9323 | 4145406234a6ab091be4c726891e9908efbbe1a4 | 65315cf7f3590901799bc3ee4b3ef81583c7c7ef38bd14b6003f0fba7842a094 |
| bpdm | 266 | 15157 | 3d52606c262605ae02f8231c91e97343752262e5 | fb36e7774ada2c6feca2322519be7f7f1bd7c76946a8b19ef47a5a6f71b10caa |
| hp | 474 | 23256 | 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc |
| nch | 532 | 33729 | fe778f350455c9d04d3357d7e81571d00ab7e121 | 3992a70e7c5bd9f0bd165ef1d6d81c19a0b47c735bf3fab46c5000f36b77ca70 |
| scc | 226 | 13963 | c7a751dc3f1f1d6d0ebea038ee4ec78cb8d7648a | fc82269109b330b5b5397cbc8716d38c8ce81160a3db650a066e125abeb6f628 |
| cyaug | 227 | 13301 | a598280c5119f379e211bc7fbc05d1ff354c64ee | e9b8d43c1bac47d84c152067643ec3af9a4153792b5f4dda74e9e09b393da35c |
| cccs | 281 | 20320 | 25339e57b238d1e1ef2ff6493a2deababddfb26c | 373e507bfb39a805e1fcf14f663a0daadbf12d86c4d4f6411a5fd5fc749e03b7 |
| sact | 217 | 15186 | edbc0fe9b40466c788cbda2c66021c358ae8aa7a | 8eb5d5cb1df4ed449dda2c0c931a46aa248c3caed370317ec5019669bf97ed01 |
| clc | 260 | 14019 | e4529762d9eac1dac49bb878e9d93a4586090119 | e2d3795a1b1311eb30fccb482824f9b578891243533d12431509d0e39d405f72 |
| rh.main | 327 | 24743 | 5ec7d83fb4d4006a296903558e04a773675be2ee | 85c5eb239c1a1d11aecd01e0a8d70e36659e0e2856800cb7a1d03524ebee8f07 |
| rh.review | 338 | 32164 | fe5f6eef5556cb3f785cdc3652f7f54f705768d4 | 285c756aa6fa4eb18aefe2bec80350dfe27bbbeaa2fd7b2443bd458e7e4f639f |
| rh.audit | 98 | 9081 | 0319203207de890853ec42bf612a15dfc6425a76 | dd4ad7a7526a67d3972d01056b2810ac6f61a6685205b0bf30e7f9d4a4500f87 |
| forest supplement | 253 | 15713 | 7f1034b2afd02738a1ad17dc2dfb6188e376d987 | 52ff2bef799bb8bea23dd5fb750023bcf5d8f6f188c29c93c27f96c1fb7508aa |


The exact path mapping is:

- rc: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-component-riesz-capacity.md
- rcr: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-original-component-riesz-capacity.md
- oe: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/record-scale-occupied-energy.md
- oer: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-record-scale-occupied-energy.md
- dss: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md
- bpd: research/critical-3d-ising-conformal-limit-defect/work/boundary-prediction-deletion.md
- bpdm: research/critical-3d-ising-conformal-limit-defect/msg/boundary-prediction-deletion.md
- hp: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch16-peer/predecessor/work/current-hit-prediction.md ; research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md
- nch: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-prediction-hit-kernel.md
- scc: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-collision.md
- cyaug: research/critical-3d-ising-conformal-limit-2/msg/cyclic-augmentation.md
- cccs: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/cycle-cover-common-source.md
- sact: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch15-peer-pro-source-averaged-current-transfer.md ; research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-averaged-current-transfer.md
- clc: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/collective-loop-compensation.md
- rh.main: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-response-height-and-cycle-obstruction.md
- rh.review: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-source-response-height-and-cycle-obstruction.md
- rh.audit: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/response-height-cycle-source-audit.md
- forest supplement: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/common-source-forest-comparison.md.


NCH's initial combined display was truncated; I repaired that reading by separately reading complete LF260–475 and LF458–532, covering the entire omitted region and the ending. The other full-read displays, including both published RHC bodies and their audit, were complete. I also read the entire AGENTS.md returned at checkpoint 58f69d8277dea1d611613445dac54b24bf2ee52d, actual blob a25aef365903faa0f4faed1f8b6255385620b25d; I did not read AGENTS2.md.

For the two directly needed primary papers, my own newly read scope is limited and explicit:

- Ding–Song–Sun, official [arXiv:2107.09243v3 HTML](https://arxiv.org/html/2107.09243v3): definitions, Theorem 1.1, Corollary 1.3 and their adjacent remarks, rendered lines 48–81. I checked the finite ferromagnetic arbitrary-signed-field covariance statement itself. I did not newly read the complete external proof.
- Aizenman–Duminil-Copin, official [arXiv:1912.07973v4 PDF](https://arxiv.org/pdf/1912.07973v4): finite-current setup and switching in Section 3.1, equation (3.11), Lemma A.1 with its finite proof, the A.7 component argument, and Proposition A.3 with its A.10–A.16 proof and adjacent remarks. The retrieved ranges were 539–627, 664–678, 3863–3955 and 3978–4173. These are the current component/visit inputs, not a fresh reading of the entire paper or an application of its four-dimensional critical theorem.

The finite two-visit bound was checked through switching and component factorization, rather than by trusting a label with possibly confusing extracted indices: after exploring the excluded marked component, each of the two surviving source ratios lies in [0,1] by finite GKS, and their product is at least their sum minus one. Switching at the first marked visit yields the two ordered contributions. Infeasible zero-correlation channels are omitted. Physical repeated labels are retained.

I did not fetch or execute the old HP, SACT, CLC or forest mathematical checkers; did not independently recover the author's earlier floating screens; and did not newly read the pre-banner RHC freezes, their separate metadata, or their sixteen linked ancestors. Reading the published RHC review does not transfer its reviewer's much larger source scope to me. Likewise the original RC/SQ, Hardy, spectral/regularity, ADS infinite-current and NCH source-passage ancestors retain their credited upstream scope. I read their statements and reconstructions in the actual direct sources listed above, but do not claim a new complete audit of all those primary proofs. No entire-repository or all-unit rereading is claimed by this particular PB review.

## R3. PB1–PB4: the two laws, deletion, conditional prediction and slack

Fix the finite graph and its original free zero-field spin measure. Nonnegative nonzero f gives V>0. The ordered endpoint law f_a f_b G(a,b)/V is normalized, includes a=b and gives zero weight to infeasible pairs. The random set C is the complete positive-union component of the sourced current and its independent vacuum. A repeated endpoint remains a physical marked vertex.

For each deterministic C, conditioning the original spins on sigma_C=eta produces the inherited ferromagnet on D with the actual fields h_i^eta=sum_j J_ij eta_j. The fields may have mixed signs. The stated DSS comparison bounds each truncated conditional covariance by the zero-field covariance on D. Because all f_i f_j are nonnegative, contraction bounds the conditional variance by V_D(f). This gives B_f(C)>=0. Total variance gives P_f(C)=V-E Var(X|sigma_C)=L_f(C)+B_f(C). Finite GKS deletion and the variance bound give 0<=L<=P<=V. A positive-semidefinite deleted covariance assertion is not needed.

The spin conditional expectation in P is computed for fixed C under the original spin measure. Its definition does not condition on an observed current record. Q is a separate randomization used only after these deterministic-set quantities have been formed. This separation is respected throughout the manuscript.

The full HP text supplies its boundary partition-ratio variance S_f(C)>=0 and P=H-S. The full SCC/SACT texts supply E_Q L/V=delta and H(C)/V=Q(C' intersects C). Thus averaging gives
\[
 \Pi=\delta+b,\qquad \Theta=\Pi+s,\qquad
 \delta\le\Pi\le\Theta,\qquad \Theta-\delta=b+s.
\]
Every normalization is the original V. In particular b is the mean prediction excess over deletion, whereas s is the different hit-to-prediction slack. A bound on b is weaker than a bound on the entire augmentation excess.

For the forest orientation, actual C is connected. Each component of the complement has at most one attachment vertex in C; otherwise its path together with a path within C would create a cycle. A global spin flip in that complementary component makes its boundary partition ratio independent of the one boundary sign. Components with no attachment have ratio one. Hence S(C)=0. The common-source forest theorem, already reconstructed in SACT and additionally read in the original forest supplement, gives b=Theta-delta<=t_max delta. Its proof retains the common source and physical endpoint repetitions.

The cycle-cover comparison is confined to its specified finite single-cycle class with the allowed source-free one-point attachments, plus its disjoint-union/forest extensions. Applying Theta<=4 delta there gives b<=3 delta. No arbitrary collection of interacting cycles is covered by that comparison.

## R4. PB5–PB7: exact complete-graph and genuine projection calculation

I reconstructed the normalization of the finite rational construction. For t=p/q with 0<=p<q, a spin configuration with j plus spins on m vertices has its positive Boltzmann weight proportional to r_m(j). The proportionality factor is (q^2-p^2)^(-e_m/2). Dividing its spin partition sum by 2^m gives the vacuum-current partition. Squaring produces exactly
\[
 W_m=\frac{Z_m^2}{4^m(q^2-p^2)^{e_m}}.
\]
The induced graph retains the same t; there is no replacement by a coupling depending on m.

In the source-weighted double-current partition W_m V_m, the complete marked component is a unique nonempty set. Internal connected weight and the vacuum-pair weight on its complement factor. Exchangeability makes the internal connected weight depend only on its size. Summing over subsets gives the displayed recurrence for A_m and then q_k. Diagonal physical marks explain A_1=1. This sums all integer current counts and includes components carrying vacuum even padding. It is not a truncated enumeration of possible edge multiplicities.

For a specified observed spin configuration on k sites with j plus spins, summing all remaining configurations gives probability U_{k,j}/Z_n. Weighting total magnetization in the same sum gives conditional mean T_{k,j}/U_{k,j}. There are binomial(k,j) such observed configurations. The original full spin mean is zero, so averaging the squared conditional mean yields exactly PB6. In particular its conditional field is retained; U and T use r_n at the original n, not a free remaining-graph weight r_(n-k). All denominators are strictly positive at p=1,q=10.

The checker computes the same source law and conditional prediction. Its separate augmented-hit calculation uses the probability that two independent uniform subsets of sizes k,l avoid one another, binomial(n-k,l)/binomial(n,l), and averages over the two q laws. Its deletion calculation uses V_n-V_(n-k), with the same original t. The fourth moment uses the corresponding exact spin sum.

At n=10,p=1,q=10, the exact inequalities in PB7 prove b>t_max delta. They do not prove a failure of b<=C delta with a fixed C. The rational output has delta>1/2; since Pi<=1, b<=1-delta<=delta here. Thus this fixture cannot refute Pi<=2 delta. The manuscript expressly keeps that distinction.

## R5. Actual arithmetic execution and its evidentiary scope

I first read all 32 logical lines of the 2421-byte checker. It consists of local BigInt rational arithmetic, gcd reduction, integer powers, finite binomial sums and result serialization. There is no filesystem, network, external process, dynamic import, current truncation or external state mutation in its body. Only after this static check did I execute it in the isolated JavaScript memory runtime.

The actual run began and finished at 2026-10-08 19:13:33 UTC. The invocation evaluated the exact fetched source as a function body, obtained its returned exactComplete function and called that function with n=10; the defaults were p=1n and q=10n. Serialization used two-space JSON indentation plus one terminal newline. The complete serialized result was byte-for-byte equal to the frozen 3161-byte, 20-LF output, with SHA-256 8a70645d9687efda557d02486136aa5f5082ad53a1482ca668e018908068cb32.

The exact assertions give Qsum=1/1, deletion-identity error=0/1, every q_k nonnegative, b and s positive, and
\[
 13/1000<b-\delta/10<14/1000.
\]
I also inspected every full rational entry of the output, rather than relying only on these booleans or on the decimal display.

This is an exact replay of the author's source, not a separately implemented arithmetic oracle. The independent part of the review is the preceding derivation of the partition normalization, component factorization, conditional-spin sum and intersection combinatorics, together with checking that the executable implements them. The root's author replay is not counted as an independent vote. No new floating experiment or asymptotic simulation was run by me. The old 120-case floating screen and full-subset floating diagnosis remain historical author reports, not newly reproduced evidence.

## R6. PB8–PB10: the critical family and an original-law size window

The family has complete graph K_n and edge coupling 1/n, including after all induced deletions. It is not a nearest-neighbor cubic graph and is not a fixed strictly subcritical beta/n family. The zero-field Gaussian integral gives V_n/n^(3/2)->v_0>0 with the displayed quartic density; the analytic domination later proved in PB12 also covers the full k=0, h=0 case.

Let F_i=E[M_n sigma_i]. Exchangeability gives F_i=chi_n and V_n=n chi_n. The original complete-component one-visit identity is Q(i in C)=F_i^2/V_n; the two-visit estimate is
\[
 Q(i,j\in C)\le 2G(i,j)F_iF_j/V_n.
\]
The bound is harmless on the diagonal and retains repeated marks. Summing proves E|C|=chi_n and E|C|^2<=2 chi_n^2. Paley–Zygmund at chi_n/2 gives probability at least 1/8, while the second-moment tail beyond 8 chi_n is at most 1/32. Subtraction proves the 3/32 window.

Because chi_n/sqrt(n)->v_0, the window lies inside [a sqrt(n), A sqrt(n)] for a=v_0/4 and A=16v_0 once n is large. A distributional limit for the random component is unnecessary. This is an unweighted probability estimate in the actual Q_n law, not a changed-source or loss-biased component law.

## R7. PB11–PB12: actual conditional field and uniform variance convergence

For a fixed observed C of size k with spin sum s, the cross interaction is (s/n) times the remaining magnetization. Thus the conditional remaining graph has m=n-k, coupling 1/n and uniform field s/n. The observed spin sum is deterministic under that conditioning, so the conditional variance of total X is exactly the remaining magnetization variance. This proves PB11 under the original mu_n. The quantity B_n(k) depends only on k by exchangeability. Its integrand is nonnegative for every possible s by the same finite-field covariance comparison.

For the Gaussian integral in PB12, the spin energy is M_m^2/(2n)-m/(2n). The factor e^(-m/(2n)) and the Gaussian normalization are correct. Shifting z=u+g and setting y=n^(1/4)z at g=h n^(-3/4) gives the factor e^(-h^2/(2 sqrt(n))) and precisely the displayed exponent A_(n,k)(y)+hy.

On compact y sets, Taylor expansion of log cosh gives the limiting exponent -xy^2/2-y^4/12 uniformly for x=k/sqrt(n) in the fixed compact window. The global inequality for q(u)=u^2/2-log cosh(u) is valid: its fourth-order Taylor coefficient is positive, q is positive away from zero, and its large-u growth is quadratic. Since k>=0 and log cosh>=0,
\[
 A_{n,k}(y)\le-c\min(y^4,\sqrt n\,y^2)
             \le-c\min(y^4,y^2).
\]
Multiplying by exp(H|y|) and any fixed polynomial still gives an integrable common bound. Compact uniform convergence plus this common tail bound therefore justifies all required h derivatives uniformly. The limiting F_x(h) is continuous and strictly positive, hence has a positive minimum on compact parameter sets.

Twice differentiating with respect to h scales the original g variance by n^(-3/2). The Gaussian prefactor contributes exactly -n^(-1/2), giving the stated exact variance relation. This term has not been omitted. These arguments establish PB12 without a prescribed k convergence rate, a changed induced coupling, or an unjustified exchange of differentiation and an asymptotic limit.

## R8. PB13–PB15: strict quartic curvature and a uniform drop

For a centered density proportional to exp(-alpha y^4-beta y^2), alpha>0 and finite real beta, all polynomial moments exist and the integration-by-parts boundary terms vanish. The two identities are
\[
 1=4\alpha m_4+2\beta m_2,\qquad
 3m_2=4\alpha m_6+2\beta m_4.
\]
Strict Cauchy–Schwarz for Y and Y^3 gives m_4^2<m_2m_6, because equality would require Y^2 constant on the nonzero support, impossible for its everywhere positive continuous density. Multiplying by 4 alpha and substituting the two identities cancels the beta terms and gives m_4<3m_2^2. The proof works also when beta is negative. It does not require an external strict-cumulant theorem or monotonicity for all fields.

Taking alpha=1/12 and beta=x/2 proves PB13. Quartic tails make this cumulant continuous in x. Strict negativity at every point of the compact interval therefore has a uniform negative upper bound. Evenness in h and uniform control of the next derivatives give
\[
 v_x(h)=v_x(0)+\kappa_{4,x}h^2/2+O(h^4)
\]
with a common remainder constant. Choosing a sufficiently small but fixed h_0>0 makes the variance drop strictly positive on the whole interval h in [h_0,2h_0]. A smaller common d>0 gives PB14, and the two uniform errors in PB12 can be made small enough to give PB15.

The unused independent variable Z in PB13's introductory sentence does not enter the actual shorter proof and creates no false premise. Root's contribution to this proof is explicitly credited; I am reviewing it only after its freeze.

## R9. PB16 and the final original-law average

The latent-variable representation is exactly that of the original full Curie–Weiss spin measure: given U_n, all spins are independent with plus probability (1+tanh(U_n))/2. The rescaled latent variable Y_n=n^(1/4)U_n has the quartic limit by the same global domination argument. In particular its mass on [-1,1] is bounded below by a positive constant.

On that latent event, |p_n-1/2|<=n^(-1/4)/2. For k in [a sqrt(n),A sqrt(n)], every integer j in the specified positive M_C interval satisfies
\[
 |j-kp_n|\le (h_0+A/2)n^{1/4}\le C\sqrt k.
\]
Eventually j/k and p_n both lie in [1/4,3/4]. The two-sided Stirling bounds then give the stated lower bound c/sqrt(k) times exp(-kD). Taylor's theorem in the first argument of D, using its bounded second derivative on that interval and its zero first derivative at p_n, bounds kD by a uniform finite constant.

The allowed j interval has length proportional to n^(1/4), so it contains at least c_2 n^(1/4) integers for all sufficiently large n. This count correctly handles the parity spacing of M_C=2j-k. Because sqrt(k)<=sqrt(A)n^(1/4), summation gives a positive lower bound independent of k,n and the latent value within the chosen interval. Multiplying by the positive latent mass proves PB16.

There is no assumption that the observed spins are independent of a current under a coupled experiment. For each fixed deterministic C the spin expectation is taken under mu_n; exchangeability yields the same k-dependent lower bound. Only then is that deterministic-set quantity averaged under Q_n.

On the PB16 event the actual field is h n^(-3/4) with h in [h_0,2h_0], so PB15 gives a drop at least d n^(3/2). Off that event the drop remains nonnegative. Therefore B_n(k)>=d p_* n^(3/2) throughout the size window. PB10 and V_n<=2v_0 n^(3/2) eventually give
\[
 b_n\ge\frac{3}{32}\frac{d p_*}{2v_0}>0.
\]
This proves the full PB8 lower-limit assertion analytically. No asymptotic numerical extrapolation is used.

Since 0<=delta_n<=1, this family rules out any all-graph estimate b<=epsilon(t_max) delta with epsilon(t)->0. It does not decide whether a fixed finite C works in b<=C delta. Taking independent identical copies divides the fourth deficit, Pi and b by the number of copies: fourth cumulants add, the original endpoint pair chooses one copy, the rooted current component stays there and the other spin copies are independent. This verifies the optional dilution statement while preserving its disconnected auxiliary-family limitation.

## R10. Capacity and response-height comparisons

The complete RC and OE manuscripts and their reviews retain the same original Gaussian source and the same designated SQ list. Their positive-probability capacity lower bound has the logarithmic loss 1/log(2+R). For A equal to the complete component intersected with its source-scale box, the linear Rayleigh prediction is bounded by Var(E[X|sigma_A])/V. Since A is contained in C, nested conditional projections bound this further by P_f(C)/V. Averaging therefore gives only a lower bound for Pi at the stated logarithmic scale.

A hypothetical b_R<=C delta_R would imply Pi_R<=(1+C)delta_R. Combined only with that capacity input it gives a logarithmic lower bound for delta_R along the original SQ list, not a positive limiting Binder floor. Both the comparison budget and the endpoint loss remain material obligations.

I read NCH Section 7 in full. The relevant passage is fixed finite source marks and finite record observations, then the full summable source at each fixed real R, before studying R growth. It does not assign an uncontrolled infinite subset sum to a finite component recurrence. The complete current component remains distinct from a native odd one-color set.

The published RHC main, complete review and source audit were all separately read. Its z_k is a remaining-source insertion ratio; it need not be a variance under a positive spin law. Its absolute predictable losses, completed extinction clock and height-weighted tails are different variables from the deterministic spin quantities P_f(C) and B_f(C). The latter lie between zero and V, whereas the response clock can have large rare values.

RHC's sufficient height criterion remains an additional unpaid hypothesis for the critical Gaussian good clock. Its induced-cycle obstruction keeps the full original source mixture and even-current padding, has bounded initial response and exponentially tight complete-component size, yet fails response UI. Its two adjacent physical source sites and positive limiting fourth deficit prevent interpreting it as a counterexample to the critical full-lattice Gaussian experiment. I checked that those are the scopes used by PB; I do not turn reading the RHC review into a new independent review of every RHC ancestor.

Consequently neither RHC nor the present complete-graph conditional-field calculation proves or disproves the averaged PB4 budget for the specified cubic model. An interface between retained prediction and the source-response clock would still require a separate law-preserving argument.

## R11. Complete disposition and frozen boundary

| Frozen PB part | Disposition |
| --- | --- |
| PB1–PB4 and forest/cycle orientation | Original ordered mixture, physical repeated marks, signed conditional fields, the two positive remainders and their graph-class restrictions: pass. |
| PB5–PB7 and exact auxiliary objects | Complete integer-current normalization, connected-component recurrence, genuine conditional-spin projection and strict rational K_10 certificate: pass. |
| PB8–PB10 | Critical complete-graph law, original component first/two-visit estimates and the fixed positive-probability size window: pass. |
| PB11–PB12 | Actual inherited conditional field, exact Gaussian prefactor and uniform differentiated asymptotics: pass. |
| PB13–PB15 | Strict integration-by-parts/Cauchy–Schwarz cumulant argument, compact uniformity and a common variance-drop interval: pass. |
| PB16 and Section 3.5 | Original latent law, uniform Stirling lower bound, integer count, two separate original-law averages and positive limiting b: pass. |
| Dilution and Sections 4–5 | Fixed-factor limitation, noncritical graph-family limitation, exact capacity/RHC scope, attribution and actual execution boundary: pass. |

**Required changes: none.** The checker line-count clarification is metadata only; the original 2421 bytes remain exact. Root's later forest source supplement confirms a proof already present in SACT and introduces no missing mathematical premise or reason to rewrite the frozen author text. The historical “no independent review has yet occurred” statement belongs to the preserved author freeze; this separate review records the later event without silently editing that history.

This reviewer has performed only read-only retrieval, in-memory identity work, the one static-inspected exact checker replay and post-freeze mathematical review. No filesystem artifact, repository path, Git tree, commit, ref, remote blob, peer-unit file or Forum message was written. This complete review is frozen in memory for reporting its byte identity; persistence is a separate, presently unauthorized action.

The non-Gaussian critical three-dimensional Ising conformal scaling-limit objective, its full-sequence/pure-power/conformal obligations, a universal fixed b/delta factor and a critical cubic boundary-correction upper estimate are not claimed solved by this PASS.

## R12. Signed subsequent binding to the actual canonical manuscript

Binding reviewer: markov_fractional_sources, canonical agent /root/batch71_recovery/markov_fractional_sources. This is the subsequent object-binding appendix to the same independent PB review, not another independent review vote. Appendix freeze: 2026-10-08 19:26:59 UTC.

The complete preceding 231-LF review is retained byte-for-byte as the first 31350 UTF-8 bytes of this document. Its original freeze was 2026-10-08 19:22:57 UTC, followed by a memory reread at 19:23:14 UTC. Under root's later one-object authorization, I recorded the absence of an old attempt/result/readback, logged the sole creation attempt at 19:24:11 UTC, received the actual blob identity at 19:24:12 UTC, fetched that actual object at 19:24:19–19:24:20 UTC and completed its whole-text actual readback at 19:24:23 UTC. That single authorization was then consumed. These later acts do not rewrite the original review's freeze-time statements.

For this binding I newly fetched all four actual immutable objects below. I read the complete canonical body and complete map, and checked the newly fetched raw manuscript and raw-review bodies against their previously completely read exact strings. The whole-body comparisons, forward/inverse reconstruction and canonical/map reading completed at 2026-10-08 19:26:17 UTC. The map was read as static JSON, not executed as a program.

| Actual object | UTF-8 B / literal LF | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| Author raw | 21539 / 290 | 376ecee7124ee12fa23666a4204dc8596ebd5caef4d209fc0877dc7691a0ccc9 | fce8361e9aa9ade2dd1ec7e0a6f83d7519c001df |
| Canonical manuscript | 22517 / 290 | ce151e3859523a91815a3ee22dfc0b795c11902458e5c572e7a050737f7f7905 | b3441f980238beaf1e1d6c2eb121acb93831e04e |
| Reversible map | 9661 / 117 | f2e6dbf83352a253ad66c70cca2ccd3429ffabe28086194fcbc4f4723cb227ee | 3142ca89a6bb82d851f61db2b1b1981f1a14baf7 |
| Complete raw-review prefix | 31350 / 231 | 987733bcee3b442703ddac52d6a2815b57f06ebfb7b66dfcc5f94949d4b0aefd | 08b0fa4b3d36f0a21aaa5318aa998859cb9eba0e |

Every listed actual body has zero CR and a terminal LF. I independently recomputed each full UTF-8 byte length, literal LF count, SHA-256 and Git blob identity. They agree with the fetched objects and the map's corresponding identity fields.

My own line-based reconstruction, requiring an exact match of the old line before every replacement, gives the entire actual canonical text in the forward direction and the entire actual author raw in the inverse direction. Both whole-string and recomputed UTF-8/hash identities agree. The changed raw line set is exactly {3,290}. Each replacement consists solely of appending text to the existing line, with no line break and no removal or alteration of the old line.

At raw LF3 the addition supplies the review navigation and explicitly distinguishes the historical pending-review statement from the later completed review. At raw LF290 it identifies the actual raw manuscript and raw review and distinguishes their preservation from subsequent canonical binding and research publication. The displayed 19:24:23 raw-review readback is my actual event above; the raw-author preservation clock is recorded as root's earlier event, not relabeled as my reading. No author role, scientific premise, normalization, source attribution or limitation is changed.

I independently extracted and compared all 33 complete mathematical display blocks between the actual raw and canonical strings. Every block is byte-identical. Exactly 16 blocks carry PB1–PB16, and 17 are untagged; every tagged and untagged block was already within the full mathematical review above. The stronger count does not replace review of the surrounding prose, and it does not alter the preserved prefix.

The new navigation names work/prediction-boundary-collective-loop-cost.md and work/review-prediction-boundary-collective-loop-cost.md as the intended unit-relative canonical and review paths. It neither introduces a later theorem as an old proof premise nor treats a path name as evidence of publication. This binding certifies the four actual blobs and their reversible text relation. It does not certify any repository path, tree, commit, branch/ref update, publication readback or link resolution in a committed tree.

**Signed disposition: PASS extends to actual canonical blob b3441f980238beaf1e1d6c2eb121acb93831e04e through the exact reversible map 3142ca89a6bb82d851f61db2b1b1981f1a14baf7. Required mathematical, source-attribution, normalization and scope corrections remain zero.** The same reviewer identity and the same single independent mathematical review are retained.

No additional checker was executed for this binding. No new primary-source or ancestor reading is claimed. After the already authorized raw-review save, this binding itself involved no write. The appended final review is now frozen only in memory; any later persistence has its own actual attempt/result/readback record. Original critical-cubic and non-Gaussian conformal-limit obligations remain open.
