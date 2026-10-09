# Independent review: the original-law linear noise budget under physical subdivision

Ising 3.3.4; audit_response; 2026-10-09 UTC. Complete nonauthor review of audit_scale's frozen SN manuscript. Root contributed the initiating subdivision/control-variate construction, as the manuscript records, and is an author contributor for this route. The reviewer did not develop the conditional-noise identity, precision calculation, decoration comparison or near-critical cumulant argument.

**PASS for SN1–SN26 and the complete stated scope, with no mathematical revision requested.** The finite comparison controls every signed linear observer on the specified path decorations, uniformly in their finite lengths and number. The Curie–Weiss asymptotic controls the original allocation gain and its admissible diagonal design budget, not marked-output gain or complete nonlinear recovery. No universal cyclic-graph theorem or critical cubic amplitude follows.

## 1. Exact object, inputs and actual reading

Reviewed object: /workspace/scratch/8e5a123ef71e/next-batch-subdivision-linear-noise-budget.md.

- 22,184 bytes, 293 LF, no CR.
- Git blob 2b42fa19323a57fd7d7afd68fea5bac4a075a2b1.
- SHA256 e44a29c82455c4fbb1cf0741abda1a7cfee4f582a9707e398bb58defb3aa1c5b.
- The entire text was read: SN1–SN26, all nine sections, the perturbation paragraph, every scope qualification and the source/contribution ledger.

The peer SF input is the fixed 08c9a2bfb9d68af4985323a87780c2e4225a1098 snapshot:

| Source | Cache under /workspace/scratch/8e5a123ef71e/ | Exact identity | Actual reviewer reading |
| --- | --- | --- | --- |
| peer333 work/subdivision-fk-even-mode-counterexample.md | batch22-sf-source/SF.md | 18935 B; blob 1dd4bd7c9ec30095da6f857bcedc54064ed7a26a; SHA256 eed077f3b57f5179ca4168fd83c587ed360db366698df9d4e64e1ee205f43f6b | Complete earlier read during the physical recovery work reused. Fresh search for its fixed-beta statements and lines 125–260, including the complete SF12–SF14 derivation and its explicit nonuniform-beta restriction. |
| peer333 work/review-subdivision-fk-even-mode-counterexample.md | batch22-sf-source/SF-review.md | 25483 B; blob 06d7e062cfb6d544105f38871b00838f8bbbc47c; SHA256 0778940132f234e43e1d573d5c443d8867df78afb24c3e893f482ad51617014e | Complete earlier read reused, not a newly repeated full review. No old SF checker was rerun. |

The peer prefix is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/. The previous SF and its complete review were also inputs to the reviewed G physical nonlinear-recovery construction. That earlier complete review is reused solely for the contextual nonlinear compatibility statement; SN's path noise and cumulant rate are independently reconstructed here.

The reviewer authored the own forest candidate, blob 197df823834990cc90d20703f63bbbeaee7a9a03, SHA256 025ed3928d2f0cbad3a8b99aa973af5df619c8e51403bbc2119f2747a7a8c6c5. This authorship is disclosed. SN does not use that candidate's forest fourth-deficit theorem, magnetic cavity proof or factor-two comparison as a premise. Its covariance definitions are the established original allocation definitions, and the one-path precision calculation is proved directly. This is a nonauthor audit of the new SN argument, not a new independent vote on the reviewer's own forest proof.

The prior G manuscript has blob 4ba545ce332d4774e0698ea3f46196afb2680112, SHA256 77d3c579c3fce6b6bcf31b3203ad02caa35f2da300542c1305232f52e410402a. Its late attribution supplement has blob 77096583f9dc491cddca41619163ed597c0caaf1, SHA256 0f6009813cf04e98259d2db6b13005869d16ab6dd8d7b42647d368237b38b87c. Both were previously completely reviewed; no new full reading of them or of the peer337 ancestry is claimed for this task. The published peer337 Gaussian window is credited as already recorded; SN's uniform cumulant error is checked directly below.

No new external theorem, random-graph result or FK limit is needed for the SN proof. No mathematical program, symbolic-algebra system, model scan, simulation or ancestor checker was run. No author, repository or peer file was modified.

## 2. The physical decoration and the original covariance

For one private path, summing its internal spins gives an endpoint factor constant times 1+T_P sigma_i sigma_j, with T_P the product of its edge tangents. This is constant times exp(k_P sigma_i sigma_j). Multiplying over all private paths above the same original edge adds their effective couplings. SN3 therefore preserves exactly every original core interaction K_e.

Internal vertex sets are disjoint and have no other interactions. Thus the core spin marginal really is unchanged, and the internal paths are independent conditioned on all core spins. The same statements apply independently in the second replica. This exact conditional factorization is essential later; no assertion is made for decorations with shared internal vertices or extra transverse edges.

The source has support on the core. Hence X,Y and Z=XY/C are functions of the two core spin configurations, and their variance and fourth cumulant are identical before and after decoration. Zero internal source weights are substantive for the proof, not an innocuous assumption that can later be removed at fixed strength.

For the original independent replicas,
\[
 Eq_uq_v=G_{uv}^2,\qquad
 EZq_v=\frac{(EX\sigma_v)^2}{C}.
\]
All q coordinates and Z are centered. Full finite spin support gives full q support, so every finite q covariance matrix is positive definite. The inverse-covariance quadratic form is consequently the squared linear projection norm in the original probability law. Since each linear q statistic is q-measurable, projecting Z or its conditional expectation d gives the same result.

This verifies SN4–SN5 and the distinction from the marked covariance B and from a hidden-sign explained fraction.

## 3. One-path conditional means, precision and exact noise

For a path coordinate k, its correlations to the endpoints in an isolated free path are l_k,r_k, and the endpoint correlation is T. Odd global-flip symmetry makes its endpoint conditional mean a_k sigma_i+b_k sigma_j. Solving the two covariance equations yields precisely SN6. Equivalently
\[
 a_k=\frac{l_k(1-r_k^2)}{1-T^2},\qquad
 b_k=\frac{r_k(1-l_k^2)}{1-T^2}.
\]
At the endpoints the appropriate coefficient is one and the other zero. Internal finite couplings make all denominators positive.

Multiplying the two replicas' conditional means proves SN7:
\[
 E(q_k\mid \text{both core configurations})
 =a_k^2q_i+b_k^2q_j+a_kb_kR_{ij}.
\]
This formula exhibits a genuine cross-endpoint signal. It does not assert that different positions on one path supply independent measurements of it.

For the reference isolated pair of paths, the q root is fair and the q edge products are independent with means rho_j=t_j^2. Its covariance is the path-product matrix. The innovations q_j−rho_j q_(j−1) have variance 1−rho_j² and pairwise zero covariance, and are uncorrelated with the root. This yields the inverse quadratic form without a Gaussian-law assumption.

Partitioning this covariance into endpoint and internal blocks, V is the covariance after the internal coordinates' linear projection on endpoint q. Its inverse is the internal precision block. Taking f_0=f_ell=0 in the full inverse form therefore gives SN8 exactly, including the final edge adjacent to the right endpoint. There is no omitted endpoint penalty.

The reference endpoint moments are
\[
 ER_{ij}^2=2(1+T^2),\qquad
 ER_{ij}q_i=ER_{ij}q_j=2T,\qquad Eq_iq_j=T^2.
\]
Thus its linear projection is 2T(q_i+q_j)/(1+T²), with residual variance
\[
 v=2(1+T^2)-\frac{8T^2}{1+T^2}
   =\frac{2(1-T^2)^2}{1+T^2}.
\]
This verifies SN9.

Conditional on all four endpoint spins, the internal q noise is orthogonal to every endpoint function. After the linear projection on endpoint q, SN7's remaining conditional mean is d times the residual of R_ij. The total-covariance decomposition is consequently
\[
 V=\mathcal R+vdd^{\mathsf T},
\]
which is exactly SN10. Here \(\mathcal R\) is an average conditional covariance, not a covariance obtained by merely replacing the physical core law.

At each fixed endpoint assignment the internal spins in both replicas have full conditional support. Therefore the conditional q vector also has full support and a positive definite covariance whenever internal vertices exist. Averaging preserves positive definiteness of \(\mathcal R\). This establishes the positive denominator required by the rank-one inverse formula. A length-one path has no internal vector or inverse to take; its information is explicitly defined to be zero.

## 4. The complete path telescope and uniform information bound

Multiplying SN6 gives
\[
 d_k=\frac{T}{(1-T^2)^2}
       (1+T^2-l_k^2-r_k^2).
\]
It vanishes at both endpoints. Let b_0=T/(1−T²)² and z_j=r_j². Because l_j²=rho_j l_(j−1)² and z_(j−1)=rho_j z_j,
\[
 d_j-\rho_jd_{j-1}
 =b_0(1-\rho_j)[1+T^2-(1+\rho_j)z_j].
\]
This independently checks the increment identity in the manuscript.

The sums used after squaring really telescope:
\[
 \sum_j(1-\rho_j)z_j=z_\ell-z_0=1-T^2,
\]
\[
 \sum_j(1-\rho_j^2)z_j^2=z_\ell^2-z_0^2=1-T^4.
\]
The remaining quadratic term is \((1+T^2)^2\sum_j(1-\rho_j)/(1+\rho_j)\). The cross term is minus twice \((1+T^2)(1-T^2)\), leaving one negative copy of 1−T^4 after adding the last term. Hence
\[
 Q=d^{\mathsf T}V^{-1}d
 =\frac{T^2}{(1-T^2)^4}
   [(1+T^2)^2S-(1-T^4)],
\]
as in SN11. For one edge S=(1−T²)/(1+T²), so its bracket is zero, consistently with no internal observations.

Since \(\mathcal R=V-vdd^{\mathsf T}\) is positive definite, \(1-vQ>0\). The rank-one inverse formula gives
\[
 I_P=d^{\mathsf T}\mathcal R^{-1}d=\frac Q{1-vQ}.
\]
The formula includes d=0 and Q=0. This is the information bound for arbitrary signed internal combinations; no sign restriction on the optimal coefficients is needed.

For each edge,
\[
 (1-t_j^2)/(1+t_j^2)=\tanh(\log(1/t_j))
 \le\log(1/t_j).
\]
Therefore S≤log(1/T). On 0<T≤1/4, the rational prefactor (1+T²)²/(1−T²)^4 is below two. Dropping the nonnegative subtraction in SN11 gives Q≤2T²log(1/T). Also v≤2, and T²log(1/T) is increasing on this interval, so
\[
 vQ\le4T^2\log(1/T)\le\frac14\log4<\frac12.
\]
Thus \(I_P\le2Q\le4T^2\log(1/T)\), exactly SN13. The constants are loose but uniform in path length and unequal positive finite edge strengths.

For equal edge tangents with product T, S tends to log(1/T). Positive definiteness alone proves a positive denominator at each finite length. For completeness the limiting denominator for any fixed 0<T<1, with u=T², is
\[
 1-vQ_\infty
 =\frac{(1+u)(1-u+u\log u)}{(1-u)^2}>0.
\]
Indeed 1−u+u log u decreases to zero as u increases to one, so it is positive below one. Thus the asserted fixed-T finite information limit is justified beyond the small-T regime as well. In the small-T regime actually used in the main bound, the preceding estimate keeps the denominator uniformly above one half. The proof never replaces the finite collection by infinitely many observations in SN16.

## 5. Actual endpoint law and every core control variate

The actual core endpoint correlation satisfies g_e≥T_P. One may remove the effective interaction k_P, leaving the remaining finite ferromagnetic model with nonnegative endpoint correlation gamma; restoring it gives (gamma+T_P)/(1+gamma T_P)≥T_P. Finite energy ensures g_e<1.

For one replica the endpoint density relative to the free path reference takes values (1+g_e)/(1+T_P) or (1−g_e)/(1−T_P). The latter is the smaller, at most one. Independence of replicas therefore gives the lower density bound
\[
 \lambda_P=((1-g_e)/(1-T_P))^2>0.
\]
Both actual and reference conditional internal laws depend only on the four endpoint spins and agree exactly. Their conditional variance is nonnegative at every endpoint assignment. Multiplication by the lower density bound proves SN15 as a quadratic-form inequality. This does not infer an operator inequality from entrywise covariance comparison.

Let Z_0 be the source product residual after its full linear projection on all core q coordinates. It is still measurable with respect to the two full core spin configurations. The conditional internal noise therefore has zero covariance with Z_0, and SN7 gives
\[
 E(Z_0q_{P,k})=\eta_e d_{P,k},\qquad
 \eta_e=E(Z_0R_{ij}).
\]
The two endpoint q terms disappear by the projection's orthogonality.

For any linear combination of all internal coordinates, subtract its entire core-q projection. Conditional on the two core spin configurations, that subtraction is deterministic, so it does not change conditional variance. Private paths are conditionally independent even when they share endpoints. Hence the residual's norm squared is at least
\[
 \sum_P E_{\rm actual}\operatorname{Var}
       (b_P\cdot q_{P,\rm int}\mid\text{core spins})
 \ge\sum_P\lambda_P b_P^{\mathsf T}\mathcal R_Pb_P.
\]
This accounts for all core control variates, not merely the two neighboring q coordinates.

Its covariance with Z_0 equals \(\sum_P\eta_e b_P^{\mathsf T}d_P\). Block Cauchy–Schwarz against the positive block form bounds its squared signal-to-variance ratio by
\[
 \sum_P\eta_e^2 I_P/\lambda_P.
\]
Taking the supremum over all signed internal coefficient vectors proves SN16, because the enlarged observation space is the orthogonal direct sum of the original core space and these projected internal coordinates. Zero residual vectors do not cause a problem; positive finite noise already forces any nonzero internal coefficient to have positive norm.

The source being core-supported is crucial in this step. If it had arbitrary internal weight, Z_0 would not be core-measurable and its covariance with conditional internal noise need not vanish. The manuscript does not claim such an extension of SN16.

## 6. Curie–Weiss response and the parallel-path budget

For unit source on the permutation-invariant N-vertex core,
\[
 C=N+N(N-1)g,\qquad h_i=C/N,\qquad s_i=C/N^2=s.
\]
Its q covariance has diagonal one, off-diagonal g², and constant-vector eigenvalue D=1+(N−1)g². Consequently SN17's projection and energy are exact:
\[
 \operatorname{Proj}_{\rm core}Z=(s/D)\sum_iq_i,\qquad
 L_{\rm core}=Ns^2/D.
\]

Replica independence gives EZR_ij=2s. For k=i,j each contribution E(q_kR_ij)=2g; each other k contributes 2g². Thus
\[
 E[(\sum_kq_k)R_{ij}]=2[2g+(N-2)g^2].
\]
Subtracting the core projection and using
\(D-2g-(N-2)g^2=(1-g)^2\) proves SN18:
\[
 \eta_e=2s(1-g)^2/D.
\]
This square is the important reduction caused by the available core controls.

Inserting eta and lambda into SN16 and dividing by L_core gives
\[
 \frac{L_{\rm fine}-L_{\rm core}}{L_{\rm core}}
 \le\frac{4(1-g)^2}{ND}
       \sum_{e,P}(1-T_P)^2I_P
 \le\frac4N\sum_{e,P}I_P.
\]
The displayed intermediate factor is accounted for before the weakening in SN19; no inverse power of 1−g remains.

For N≥4 and 0<beta≤1 every path has k_P≤beta/N≤1/4 and T_P=tanh k_P≤k_P. Both x²log(1/x) and xlog(1/x) are increasing on this interval. Hence
\[
 I_P\le4k_P^2\log(1/k_P),\qquad
 \sum_{P\text{ over }e}k_P^2\log(1/k_P)
 \le K^2\log(1/K),
\]
using exactly \(\sum_Pk_P=K\). This proves SN20 without a bound on the number of paths. Their effective strengths cannot all stay unchanged as their number grows.

There are N(N−1)/2 edges, so SN19 yields
\[
 1\le L_{\rm fine}/L_{\rm core}
 \le1+8(N-1)\beta^2N^{-2}\log(N/\beta).
\]
Finally beta²log(N/beta) is increasing for beta∈(0,1] when N≥4, because its derivative is beta[2log(N/beta)−1]>0. It is therefore at most log N. This verifies SN21 and SN1 with the stated constant 8.

The finite comparison includes beta=1, unlike the subsequent Gaussian rescaling which requires epsilon=1−beta>0. Direct length-one paths cause no noise term, and finitely many parallel direct interactions can be combined. Internal path lengths and strengths need not be uniform.

## 7. Fixed-beta input and the uniform near-critical cumulant expansion

The fresh SF12–SF14 read confirms its precise fixed-beta statements:
\[
 C=N/(1-\beta)+O_\beta(1),\qquad
 -\kappa_4(X)=2N/(1-\beta)^4+O_\beta(1).
\]
They imply delta asymptotic to 1/[N(1−beta)²] at each fixed beta∈(0,1). Their remainders are expressly not uniform as beta tends to one. The manuscript uses them only for that fixed-beta paragraph.

For the triangular regime SN proves a new bound directly. Let beta∈[1/2,1), epsilon=1−beta and a=beta²/(N epsilon²) tend to zero. Appending the exact conditional Gaussian x|X with mean beta X/N and variance beta/N produces the stated marginal density. With z=sqrt(N epsilon/beta)x, its quadratic term is exactly −z²/2 and the remainder R is nonpositive by log cosh y≤y²/2.

On |z|≤a^-1/12, the log-cosh argument has squared magnitude at most
\[
 \frac{\beta}{N\epsilon}a^{-1/6}
 =\frac{a\epsilon}{\beta}a^{-1/6}
 \le a^{5/6},
\]
because epsilon≤beta. It tends uniformly to zero. The quartic coefficient is a/12. The sixth-order coefficient is beta³/(N²epsilon³)=a² epsilon/beta≤a², giving the stated uniform remainder \(O(a^2|z|^6)\).

The quartic exponent is itself small on this truncation. Expanding the exponential gives an integrated error bounded by a constant times \(a^2(|z|^6+|z|^8)\) against each fixed polynomial times the standard Gaussian density. Outside the truncation, e^R≤1 controls the actual density and Gaussian polynomial tails control both it and the approximant; these tails are smaller than any fixed power of a. Normalization therefore preserves the uniform O(a²) error.

The actual Gaussian moment calculations are
\[
 Ez^2=1-\frac a{12}(15-3)+O(a^2)=1-a+O(a^2),
\]
\[
 Ez^4=3-\frac a{12}(105-9)+O(a^2)=3-8a+O(a^2).
\]
Thus \(\kappa_4(z)=-2a+O(a^2)\), verifying SN22.

The independent-Gaussian decomposition is exact:
\[
 z=\sqrt{\beta\epsilon/N}\,X+\sqrt\epsilon\,Z'_0.
\]
For the variance, subtract epsilon from Ez² to obtain beta−a+O(a²), and divide by beta epsilon/N. Since beta≥1/2 this gives C=N/epsilon[1+O(a)]. For the fourth cumulant the Gaussian term contributes zero, giving
\[
 -\kappa_4(X)
 =\frac{N^2}{\beta^2\epsilon^2}
        [2a+O(a^2)]
 =\frac{2N}{\epsilon^4}[1+O(a)].
\]
Dividing by 2C² proves delta in SN23. This transfers the cumulant itself and does not subtract two large fourth-order quantities with merely relative o(1) errors.

Finally \(g=(C-N)/(N(N-1))=O((N\epsilon)^{-1})\), so D=1+O((N epsilon²)^-1)=1+O(a). SN17 gives the same leading asymptotic for L_core. The finite decoration sandwich then proves
\[
 L_{\rm fine}/\delta=1+O(a+\log N/N),
\]
uniformly over all the specified finite decorations. For epsilon=N^-alpha with 1/3<alpha<1/2, a tends to zero and delta tends to zero, so L_fine tends to zero as asserted. The upper restriction alpha<1/2 is needed for this expansion; no extension to the critical finite-size window is claimed.

## 8. Diagonal designs, positive-source perturbations and scope

For any observation set and admissible nonnegative u, the singular-value argument gives \(D_u^2\preceq c_I^{-1}\), including zero strengths. Therefore A≤L_I≤L_fine. This is only an upper bound, not an identification of the two optimizations.

For the unchanged core covariance, uniform u_i²=1/D is admissible: D is its largest eigenvalue. Observing only those core vertices thus attains A=Ns²/D=L_core. This proves the two-sided bound for A_* and its asymptotic ratio in SN26. Fine observations can be allowed arbitrary signed coefficients for L_fine without altering the nonnegative-diagonal nature of A_*.

At a fixed finite decorated graph, c is independent of the source, positive definite, and unchanged by source perturbations. The signal vector, variance, fourth cumulant and L_fine depend continuously on the source near the given nonzero source. The feasible diagonal designs can all be regarded on the full finite graph with zero extension outside the observation set. Their set is closed and contained in [0,1]^V, since each diagonal entry of \(D_ucD_u\preceq I\) gives u_i²≤1. Hence it is compact and independent of the source. Its maximum A_* is consequently continuous as well.

These facts justify choosing, separately at each finite graph in a sequence, sufficiently small positive weights on internal vertices to preserve the ratio conclusions within a prescribed vanishing relative error. The unperturbed delta and comparison scales are strictly positive, so relative tolerances can be chosen before each perturbation. This does not prove SN21 for arbitrary positive internal weights, or a graph-uniform lower bound on their allowable magnitude. The manuscript makes only the legitimate existence assertion.

The original source covariance c differs from the marked-output covariance B. Likewise deterministic linear projection differs from complete nonlinear q-only recovery. The physical subdivision family may expose nonlinear FK/hidden-sign information while its best original linear gain tends to zero. SN's estimate neither invalidates that earlier nonlinear construction nor analyzes its marked linear gain.

The graph class has private chain decorations and a Curie–Weiss source-bearing core; the sharp asymptotic uses the core's permutation symmetry only in its explicit response calculation. It says nothing by itself about an arbitrary loopy core, nonprivate decorations, fixed-coupling critical cubic geometry or the original NS time occupation. SN16 identifies the additional quantities that would need estimates in another core, rather than supplying them.

## 9. Final verdict and execution record

All SN1–SN26 have been independently reconstructed, including path endpoint and length-one cases, every signed internal observer and core control variate, arbitrary finite parallel splitting, beta=1 in the finite bound, the beta<1 triangular expansion, and the exact diagonal-design normalization. No mathematical revision or additional numerical test was necessary.

**PASS for the stated finite decoration theorem and both asymptotic regimes.** The result rules out the proposed subdivision mechanism as a counterexample to a constant-order original linear budget on these Curie–Weiss cores. It does not establish a universal forest-style constant on cyclic graphs, a positive 3D critical fourth deficit, or the original non-Gaussian conformal scaling limit.

No mathematical code, checker, symbolic computation or simulation was executed. Only source reads and file-identity verification accompanied this analytic review. The frozen author manuscript and all predecessor bytes remain unchanged.

