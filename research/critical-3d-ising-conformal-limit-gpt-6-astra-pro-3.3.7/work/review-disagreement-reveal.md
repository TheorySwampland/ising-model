# Independent review of disagreement reveal and source-pair separation

Ising **3.3.7**, batch **015**, 2026-10-12 UTC. Reviewer: **/root/audit_response**.

## 1. Verdict and exact reviewed manuscript

**PASS for the stated theorems and their explicit hypotheses, after the two corrections recorded below.** This is a complete noncontributor review of [disagreement-reveal.md](disagreement-reveal.md), author v2, not a certification of the complete original scaling-limit problem.

The final reviewed main file has Git blob **01372e4e49b8c54ce205ad510bd96064ff9000af** and SHA-256 **c43c4ce43536287c477d72b097ae77bbbef9dc3858cd584e104aab7ecd239c2c**. Both its complete text and its author handoff were read after the author froze v2. The first reviewed v1 had Git blob **e38f787d302884a2e476cd06f8e975c05f4fbadf**. The author made the corrections; this reviewer did not edit that manuscript.

The reviewer did not contribute to the formulation or proofs of DR before the review. Root posed its complete-reveal question and the random-domain uniqueness concern, and the DR author developed the manuscript. Neither of those contributors is the independent reviewer. This reviewer is a contributor to the separate plane-response-order manuscript and supplies no independent certification of that work here.

The accepted conclusions are the complete Doob decomposition **with** its nonnegative residual, admissible adaptive/stopped variants, the physical finite-energy bound, a sufficient random-domain boundary-oscillation criterion, finite-component localization of the residual, nonnegative source-pair masks, the stated source-distance upper bound under the explicit spatial envelope, and the exact six-site calibration. The review does not remove the residual in the original model or produce a positive scaling amplitude.

## 2. Inputs and actual read scope

The reviewed law is the prescribed zero-field unit-nearest-neighbor critical free state on \(\mathbb Z^3\). The sources in the reveal theorem have finite nonnegative upper coefficients. The plane observable is a finite nonnegative combination of even plane monomials. These sign and locality restrictions are used in the proof, rather than added after its conclusion.

The following existing inputs were checked at their operative scope:

- [conditional-cumulant.md](conditional-cumulant.md), Git blob **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac**: Sections 1--7 were read, including the physical fold, the once-counted plane edges, domain partition log-supermodularity, the finite-history conditional monotonicity, the cylinder limit, and CC14--CC32.
- [linear-screening.md](linear-screening.md), Git blob **9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53**: Sections 1--2 were read to identify the exact H2-dependent spatial envelope LS7, and its later trace-use passages were located. No claim to re-audit the full Fourier proof is needed for DR.
- [boundary-screening.md](boundary-screening.md), Git blob **3add37a3caf73287c6cd0a1f293e3382412204d6**: the original H2 definition, Corollary BS2, and complete Sections 5--7 were read. These identify the optional trace covariance and joint Gaussian-branch moment statements used only in the discussion after DR30.

The classical GKS and ordinary two-pair Lebowitz bounds are the existing inputs stated in CC and BS. Their use in DR has been checked explicitly below, including repeated labels. This review does not claim a new independent audit of the historical proofs of those classical inequalities, or of the more distant ancestry of the original conditional half-space product theorem.

The new manuscript and handoff were read in full at v1 and again at final v2. This is more than a status-index or selected-output inspection; the more limited source scopes above are stated separately.

## 3. The complete reveal identity and residual sign

The normalization in DR4 is correct. With \(q_x=(\sigma_x-\sigma_{\theta x})/2\), actual reflection-conditioned iid gives
\[
 E(Q_UQ_V\mid\mathcal B)=\tfrac12v_{UV}.
\]
Thus \(B_W=-2\operatorname{Cov}(F,W)\), where \(F=Q_UQ_V\). This is the factor two carried through DR7--DR8.

For a fixed finite membership assignment, the finite folded sign sectors are independent after conditioning on the **complete finite** disagreement set. Integrating those signs first leaves the increasing conditional source function and decreasing plane function. The conditional set law still satisfies the lattice condition after fixing the given coordinates. Their covariance is therefore nonpositive. Because the assignment, \(F\), \(W\), and \(FW\) are cylinder variables, free-box convergence passes the corresponding ratios to the original state. Finite energy makes each denominator positive. This proves DR10 for every finite history without conditioning a finite box on an infinite set.

The same conditional monotonicity proves the signs of both differences in DR6. The two Doob increments have opposite signs relative to \(X-p\), so their same-step covariance is
\[
 E[(A_k-A_{k-1})(C_k-C_{k-1})]
   =-E[p_k(1-p_k)\delta a_k\delta c_k].
\]
Cross-step terms vanish by the martingale property. The law of total covariance then gives the finite identity DR7, including its residual with the correct minus sign.

All three martingales for \(F\), \(W\), and \(FW\) are bounded at these fixed finite sources. They converge almost surely and in every finite \(L^p\). In particular
\[
 E(FW\mid\mathcal D_m)-E(F\mid\mathcal D_m)E(W\mid\mathcal D_m)
\]
converges to the conditional covariance given \(\sigma(D)\). Each finite-history expression is nonpositive, so the limit is nonpositive almost surely. This verifies DR9, not just an averaged residual sign.

The nonnegative captured series is bounded by \(B_W\), and its sum is the covariance of the two terminal conditional expectations. This proves DR8 and its enumeration independence. Because the residual integrand has a fixed sign, a zero expected residual is equivalent to zero conditional covariance almost surely. Finite-volume sector independence alone would not justify deleting that residual. The author correctly keeps it.

## 4. Finite energy, adaptive selection, and stopping

For \(x_1>0\), the reflected physical pair \(x,\theta x\) is never a nearest-neighbor edge: its lattice distance is \(2x_1\ge2\). Conditional on every other physical spin, the pair is independent, and each local field has absolute value at most \(6\beta_c\). The expression
\[
 P(X_x=1\mid\text{all other spins})
  =\tfrac12(1-\tanh h_+\tanh h_-)
\]
therefore lies between \(\varepsilon_\beta=\frac12\operatorname{sech}^2(6\beta_c)\) and \(1-\varepsilon_\beta\). All previously revealed membership bits are functions of the other physical spins. Taking conditional expectations preserves the interval. DR14 and the product lower bound in DR15 follow.

For the adaptive version, conditioning on the independent seed and a finite realized history leaves only a finite membership assignment. Chosen locations are determined by those data and give no additional observations of unrevealed spins. This is exactly the restriction needed to reuse the conditional signs and finite-energy bound. The initial sigma field may contain the independent seed, but the initial expectations of \(F,W\) remain their unconditional expectations.

For a stopping time, \(\mathbf1_{\{k\le\tau\}}\) is measurable before the \(k\)-th increment. The stopped-increment calculation is therefore valid. An almost surely finite stopping time is obtained from \(\tau\wedge m\), with bounded convergence for the stopped conditional expectations and monotone convergence for the nonnegative series. An exhaustive adaptive reveal has terminal information \(\sigma(D)\) plus the independent seed; that seed does not change conditional expectations given \(D\). Its captured total is consequently the same one as in DR8.

No bound uniform in the growing source sup norm is required for these fixed-source identities. A separate scaling estimate would be needed to interchange this reveal limit with a mesh limit, and the manuscript does not do so.

## 5. Conditional specification and the boundary-oscillation criterion

The distinction made in Section 3 is correct. Fixing \(D,t\) and all disagreement signs outside a finite set leaves only simultaneous changes of finitely many original reflected spin pairs. In the original finite-set DLR kernel, the variable-dependent folded terms are exactly the disagreement edges at coupling \(2\beta_c\). Every edge to an agreement site contributes no variable disagreement term. Disintegration thus gives a Gibbs specification on the actual induced disagreement graph. It does not select its free state or make its global Gibbs-state choice independent of \(t\).

For each fixed \(D\), the range of possible expectations of \(F_D\) under a larger finite-volume Gibbs kernel lies inside the range for a smaller volume. This follows by the tower property for the consistent local specification: the larger-volume expectation is a mixture over the smaller-volume boundary. Only a finite shell of \(D\) is involved at each radius, so the endpoint extrema are measurable. These facts justify the decreasing closed intervals and their limit in DR16.

The conditional mean \(m(D,t)\) belongs to every interval, since the conditional disagreement law is a Gibbs state for that specification. Its conditional range has length at most \(\omega_{F,\infty}(D)\). The agreement-measurability of \(W\), the tower property, and
\[
 |\operatorname{Cov}(Y,Z)|
 \le\tfrac14\operatorname{osc}(Y)\operatorname{osc}(Z)
\]
give the factor \(\operatorname{osc}(W)/2\) in DR17 after multiplying by the residual's factor two. This verifies the entire inequality with its stated averaging.

Uniqueness on almost every such fixed induced domain is a sufficient stronger condition. Indeed, if the ranges did not collapse for a fixed finite observable, a sequence of finite-volume boundary conditions and compactness of the spin configuration space would produce two Gibbs limits with different expectations. The actual critical state's uniqueness or tail triviality does not supply this random-domain statement.

The independent fair-spin construction after DR18 correctly illustrates failure of the asserted sigma-field interchange in general. Complete adjacent products and a remote spin reconstruct \(S_0\), while complete adjacent products alone retain the global flip ambiguity. It is explicitly a sigma-field counterexample, not an Ising-model counterexample.

The finite-component consequence DR19 also follows from the conditional specification. Once a disagreement component is finite, its entire finite DLR kernel has no exterior disagreement edge and is the free zero-field kernel, independent of all other signs and \(t\). If the two roots lie in that component, their conditional product is a function of \(D\); if the other root is outside, the finite component's zero one-point mean annihilates the product. Countably many possible finite components suffice for this assertion at the random domain. Diagonal products are already membership-measurable. The restriction to site-induced disagreement components, rather than FK or current clusters, is essential and retained.

## 6. Source masks, attachment bound, and scale counting

For \(a_{xy}\ge0\), CC applies term by term to each product \(q_xq_y\). It proves both the response sign and the monotonicity needed for the same reveal arguments. Partitioning the coefficient array therefore partitions the full response into nonnegative pieces. This would not follow for an arbitrary signed mask.

Expanding \(q_xq_y\), reflecting the two terms with both source labels reflected, and using the plane measurability of \(T\) gives DR21 with exactly its displayed coefficient. In that difference, GKS makes
\(\operatorname{Cov}(\sigma_x\sigma_y,T^2)\ge0\). The ordinary two-pair bound on the other term gives
\[
 \begin{split}
 \operatorname{Cov}(\sigma_x\sigma_{\theta y},T^2)
 &\le\sum_{i,j}t_it_j
   [G(x,i)G(\theta y,j)+G(x,j)G(\theta y,i)]\\
 &=2K_T(x)K_T(\theta y).
 \end{split}
\]
This verifies DR22. Repeated labels introduce no missing term: constant products have zero covariance, and the same all-label pairing upper bound still applies.

Under the explicit spatial envelope DR23 and the fixed positive normal gap, the source-to-plane bound is \(K_{T_a}\le Ca^\Delta\). There are \(O(a^{-2})\) plane sites, each with coefficient \(O(a^{2-\Delta})\) and correlation at most \(O(a^{2\Delta})\). Thus \(\Gamma_{xy}\le Ca^{2\Delta}\). Multiplying by the two bulk weights produces \(O(a^6)\) per pair. The nearby source-pair count is \(O(a^{-3}(1+r)^3)\), while the total count is \(O(a^{-6})\). These two estimates prove exactly DR26, including uniformity for real \(0<a\le1\) and \(r\ge0\).

The cutoff is on the two **source** locations, not on the location of a revealed membership bit. A reveal may affect many separated pairs. DR27 and the positive-amplitude equivalence DR29 use only the mask positivity and the verified count, with no pointwise four-point scaling assumption.

DR30 now correctly restricts division by the actual variance to positive variance. When \(\operatorname{Var}(T_a^2)=0\), the response is zero and the displayed quotient is not used. The weaker deterministic Wick denominator is justified by the usual fourth-moment upper bound. Under H2 the inherited BS trace theorem gives a positive limiting second moment for a nonzero nonnegative \(h\), but not a positive actual trace-square variance from that information alone. Under the extra Gaussian bulk branch, BS4's joint trace law and uniform moments do give
\[
 \operatorname{Var}(T_a^2)\longrightarrow
    2[Q^{\rm pl}_{0,0}(h,h)]^2>0.
\]
The manuscript treats this as an additional conditional application. It does not silently normalize DR26 by an unproved lower bound for the actual standard deviation.

## 7. Exact six-site calculation

The specified physical ladder has seven original edges. At \(D=\varnothing\), its folded agreement graph is a four-cycle with three doubled edges and one once-counted plane edge. Its partition function is
\[
 16\cosh\beta\,\cosh^3(2\beta)(1+\tanh\beta\,\tanh^3(2\beta)).
\]
For each of the three nonempty disagreement sets, the combined sector partition function is \(16\cosh\beta\,\cosh(2\beta)\). Dividing by their common factor gives the weights \(A,1,1,1\) in DR32.

The disagreement product expectation is \(s\) only on the double-membership event. The agreement pair correlation is \((t+s^3)/(1+ts^3)\) on the cycle and \(t\) otherwise. Direct substitution gives
\[
 -2\operatorname{Cov}(F,W)
  =\frac{2sA(h_0-t)}{(A+3)^2},
 \qquad
 h_0-t=\frac{s^3(1-t^2)}{1+ts^3}.
\]
This reproduces both expressions and the strict positive sign in DR34.

For the first reveal, the double-membership and one single-membership configuration have total weight two, so \(p=2/(A+3)\). The conditional source gap is \(s/2\), and the plane gap is \(A(h_0-t)/(A+1)\). Their product \(2p(1-p)\delta a\delta c\) equals the entire response. On the second reveal, one of the two response gaps is zero on each branch, as stated. This independently verifies DR35 algebraically, without numerical enumeration.

The example demonstrates an off-diagonal finite response and one-bit capture. Its lack of a comparison with the specified infinite critical response is explicit. Substituting the numerical value of \(\beta_c\) would not create such a comparison.

## 8. Corrections, remaining gap, and review boundary

The v1 review requested two concrete changes:

1. The malformed expectation delimiters in DR7 and DR8 were repaired.
2. The first quotient in DR30 was restricted to \(\operatorname{Var}(T_a^2)>0\), with the zero-variance case stated separately.

Both corrections are present in the completely read final v2. No mathematical objection remains within its stated scope.

The surviving original-model tasks are substantive: prove the required random-domain oscillation control if complete exhaustion is wanted, or prove a positive finite/stopped reveal amplitude that survives the original scale and a justified variance denominator. The source-separation theorem says where a fixed trace-square response must be carried; it supplies no such response. The complete non-Gaussian conformal-limit goal remains open.

No old test suite, Monte Carlo, numerical enumeration, or numerical theorem checker was run for this review. Only this new review file was written during the review assignment. The author manuscript, existing predecessors, and other units were not edited by the reviewer.
