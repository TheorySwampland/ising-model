# B15 complete nonparticipant review: cycle source energy and the physical circle

Unit: Ising 3.3.6. Reviewer: root / Lacia. Date: 2026-10-09 UTC.

**Verdict: PASS for the complete frozen manuscript, CB1–CB44 and all Sections 1–9. No mathematical amendment is requested.** The conclusions have the finite graph, positive source, and effective block source scopes stated in the manuscript. The full retained-margin inequality on arbitrary physical cycles remains open.

Reviewed main: [batch15-cycle-source-cone-budget.md](../work/batch15-cycle-source-cone-budget.md), 32,646 UTF-8 bytes, 636 literal LF, SHA-256 `0b16ee6d39b69abed6b90df6455ffedcebb8822dfe48cf1f5c3b5dd6f6f33ad3`, Git blob `fcab6aadb4101f71b8360b6945bae5976f253471`. The [author freeze](../input/batch15-cycle-author-freeze.json) binds that complete body and its five companions; its SHA-256 is `3d476a358d4c80b62f7005b386d8c57bcbb2567039b4fa0a0859ad9ee4ec6775`.

Root assigned the coupled cycle problem and routed the peer material. The author developed CB9, CB19, the unicycle assembly, the circle envelope, and CB42 before reporting them. Root supplied no derivation step. Root's separate RV manuscript was completed and frozen before this review; the cycle author had not read it during CB formation. The review begins after CB's complete author freeze. No author file was edited. These roles provide a nonparticipant review of the new CB mathematics, not an additional independent vote on every inherited theorem.

## 1. Complete reading and the source boundary

The complete main was read in two adjoining character ranges, including all displayed formulas, unnumbered arguments, source restrictions, failures, and open boundaries. Its first range was subsequently reread while checking the finite normalization. The complete author freeze, source index, development record, exact checker source, and saved checker output were also read. No mathematical checker was rerun.

The current review uses the following source hierarchy.

| Source | Mathematical use | Reading and attribution in this review |
|---|---|---|
| B14 CC main and complete review | The finite GHS source insertion, effective block source, residual assembly, positive edge remainder, periodic precision, and exact cycle fourth cumulant | Accepted B14 dependency, with its existing complete review retained. The current source identity was checked, and the entire transfer-matrix derivation in CC Section 6 was freshly reread. A combined display truncated part of that inherited section; a separate complete display recovered it. No new complete-paper GHS audit is claimed. |
| B13 CQ and B11 LF | Window obstacle equality on cacti and the accepted edge/forest identity | Previously accepted dependencies through CC and the author's complete source reading. Their whole proofs were not rerun or newly represented as fully reread in this review. |
| Peer UR main and its complete designated review at `96ba7624f113684ccb593facf70e3261f019304d` | The unnormalized bridge-quartet identity and nonnegative cycle kernel, UR36–UR40 | The complete actual main and complete actual review were freshly read from the exact B15 archive, including their other sections for scope. The new proof below independently reconstructs the adopted bridge identity. |
| Peer CA, CT, and B29 material | Comparison of observer-dependent posterior reductions with source-preserving quartic identities | The author's archive metadata, adoption descriptions, and CB's explicit comparison were read. Their quantitative posterior or representation theorems are not new mathematical premises of this review. No fresh complete reading by root is claimed. |

The adopted CC main is 26,026 bytes, SHA-256 `5ab03b12c53fa79d04282f6b18854ff1e8be890e8f21969bb086e0f47216b511`; its complete B14 review is 28,173 bytes, SHA-256 `9bf6cdd31eb047e51961d37991f84e6a4bceaca23fe9937010538c4e696d91f1`. That earlier review was authored by the B14 spatial contributor. The current cycle author and the current reviewer do not relabel it as a new review.

The freshly read UR main is 33,153 bytes, SHA-256 `35ac48ddedff2823f9ac56579ea2d7c6efe814e50c12ac4f713d5336872ebdd8`, Git blob `ec9163cb2a2863d9f61f79bc034c14acaa52fc2a`. Its complete designated review is 31,193 bytes, SHA-256 `8a3958f00b0ac3fe3debe3a679837271a7cf6d8cc5529f488850981dee0ec1bb`. Both actual bodies are in [the immutable peer intake](../input/batch15-cycle-peer-intake.json), rather than being inferred from a PASS label. That archive is 227,381 bytes, SHA-256 `b805aeff14bc7cc3b94c092c225ce855745c9859d214f5f388f2f1f1aa789995`.

Root AGENTS.md and the complete own ENTRY.md, input/problem.md, and input/README.md were read in this batch. The original target remains the complete fixed-model proposition. AGENTS2.md was not read.

## 2. The finite source inequality and its constants

The notation in CB3 retains the original nonnegative source at every observer. In particular, restricting to a window changes neither \(F_i=E(X\sigma_i)\) nor the normalizing \(C=EX^2\). Full finite spin support makes the overlap covariance strictly positive definite: if a linear form in the overlap spins vanishes almost surely, it vanishes on every sign vector and all its coefficients are zero. The empty-window and zero-source conventions are consistent.

For a positive cycle, \(0<k<1\), \(\beta=(1-k^2)/2>0\), and both periodic matrices are SPD. The inverse form in CB5 is the accepted physical rank-one correction, with the same \(p=F^2\). Positivity of \(b=L_0\mathbf1\) can also be checked locally: its vertex coefficient is the sum of the two adjacent half-edge values \(\tfrac12\tanh\ell\), so it is positive. Thus \(S>0\) for a nonzero physical source, and all denominators in CB5 and CB10 are positive.

I expanded the edge forms independently. Summing the coefficient of \(F_i^4\) in \(\Lambda\) gives

\[
 \frac12\frac{1+t_{i-1}^2}{1-t_{i-1}^2}
 +\frac12\frac{1+t_i^2}{1-t_i^2},
\]

which is exactly \((H_0)_{ii}\). The edge cross terms give the two monomials in \(\sum_i F_i^3(H_0F)_i\). Replacing \(t_i\) by \(t_i^2\) gives the quadratic form in \(p\). This verifies both equalities in CB8 without a missing factor of two.

For the new comparison, multiplication by \(1-t^4\) gives

\[
 t(1+t+t^2)(x^4+y^4)
 -t(1+t)^2(x^3y+xy^3)+2t^2x^2y^2.
\]

This is

\[
 t(x-y)^2\{(1+t+t^2)(x^2+y^2)+(1+t^2)xy\}.
\]

Writing the braces as

\[
 \frac{3+2t+3t^2}{4}(x+y)^2
 +\frac{(1+t)^2}{4}(x-y)^2
\]

proves the exact square identity CB9. CB7 follows by a separate direct expansion. Both identities hold for all real endpoint values, which is stronger than the physical source domain needed here.

Subtracting the rank-one term gives precisely CB10. The final term is strictly positive for a nonzero positive-cycle source. Consequently the strict inequalities in CB11 are justified, while CB1 correctly keeps weak inequalities to include the zero source. The window inequality follows from the positive inverse Schur residual. A deleted zero-coupling edge leads to the already proved forest theorem; no singular positive-cycle formula is used at that boundary.

The sharpness family was checked analytically. For constant \(F=1\), \(H_0\mathbf1=d_1\mathbf1\), so the stated original source is \(w=d_1/k\). The overlap rank-one formula gives \(\mathcal E=nd_2/(k+\beta nd_2)\), while \(D_0=nd_1/k\). Their ratio is exactly CB13. At \(n=m^2,t=e^{-1/m}\), \(nd_1\sim m/2\), \(nd_2\sim m\), and \(\beta nd_2\to0\). Thus the intermediate coefficient tends to 2.

In CC27, the constant-response path correction is \(Q_0=4nt^2d_2/(1+t)^4\). Its leading subtraction is one quarter of \(nd_2\). The loop term in CB14 is exponentially small relative to \(m\). Therefore \(K\sim3m/4\) and \(\mathcal E/K\to4/3\). The manuscript correctly distinguishes sharpness against \(D_0\) from the unresolved optimal coefficient against \(K\).

## 3. The bridge kernel, the fold, and the valid unicycle assembly

The exact source fold is the conditional source mean at the cycle root. Zero-field tree branch partition factors do not depend on that root spin, so the isolated cycle has its original couplings. The effective coefficient from a tree vertex is the product of path transmissions. This preserves the response on the cycle without preserving the full source law or its variance.

The bridge identity can be reconstructed directly from the two independent zero-field component laws. Reconnecting a bridge of tangent \(t\) multiplies their joint density by \(1+t\sigma_a\sigma_b\). For four formal source occurrences:

* With all occurrences on one side, the joint moments on that side are unchanged.
* With one occurrence on one side and three on the other, the fourth moment and each pairing have one factor of \(t\).
* With two occurrences on each side, the fourth moment is the product of the within-component pair moments, so that pairing cancels. Both remaining cross pairings have \(t^2\).

The coefficient after removing this factor equals the expression on the graph with the bridge contracted, by evaluating the algebraic identity at \(t=1\). Repeated source occurrences obey the same parity argument. Iterating over bridges gives exponent \(\min(n_e,4-n_e)\). Contracting a bridge is used to identify a coefficient, not to insert an infinite coupling into the actual finite model.

The explicit cycle formula in the freshly read UR main is twice CB18 because UR uses \(-\kappa_4\). The manuscript changes the convention already at the kernel level. The cyclic arc formula is nonnegative, including repeated vertices and empty arcs. Hence for every ordered source quartet the folded coefficient \(\prod t_e^{n_e}\) is at most the physical coefficient \(\prod t_e^{\min(n_e,4-n_e)}\). The nonnegative original weights permit termwise summation. This proves \(K_B(v)\le K_H(w)\) with no normalization change.

The assembly in CB20–CB22 uses the exact retained residual, which is essential. The bridge blocks contribute nonnegative remainders, and the remaining cycle error is bounded by

\[
 \mathcal E_B+D_{0,B}-2K_B
 \le (a_*+1)D_{0,B}-2K_B
 \le(a_*-1)K_B.
\]

Since \(a_*-1>0\), the new unnormalized fold comparison gives \((1+a_*)K<3K\). Disconnected positive-edge components have additive fourth cumulants, additive \(D_0\), and block-diagonal overlap covariance, so the weak constant 3 persists after summing components. Division is by the one original \(C^2\). The credited CQ positive-charge theorem then identifies the window energy with the obstacle and relevant linear optima.

The manuscript does not sum the cycle comparison over a general cactus: doing that would require another global estimate for the sum of effective cycle deficits. Its warning in Section 3 is mathematically necessary. The improvement from 32 to 3 is valid for arbitrary unicycles; the claimed constant has no optimality proof.

## 4. The exact circle cone and refinement envelope

The kernel in CB23 is the two-arc physical correlation:

\[
 \frac{e^{-d}+e^{-(L-d)}}{1+e^{-L}}
 =\frac{\cosh(L/2-d)}{\cosh(L/2)}.
\]

It solves \(F''=F\) away from its source and has derivative jump \(-2\tanh(L/2)=-2k\). This gives CB25 for the original source.

Conversely, the unique solution on an arc of length \(\ell\) with prescribed endpoints has the displayed incoming and outgoing derivatives. Their difference is \(2(H_0f)_i\). The only periodic solution of \((-\partial^2+1)F=0\) is zero, as follows by multiplying by \(F\) and integrating. This proves the complete equivalence CB26, including sufficiency. The pointwise kernel bound \(|\Gamma'|/\Gamma\le k\) and its global range give CB27 after nonnegative summation. These necessary conditions are not substituted for the derivative-jump condition.

The four-vertex domain witness was checked by hand: with tangent \(1/2\), the precision diagonal is \(5/3\) and the two neighbor coefficients are \(-2/3\). Acting on \((1,3/4,1,3/4)\) gives \((2/3,-1/12,2/3,-1/12)\). Since \(k=15/17\), the displayed negative source values are correct. Every edge amplitude remains nonnegative. This refutes only that proposed relaxation of the source cone.

Subdivision with products of transmissions fixed preserves the original spin law after summing each inserted path interior. The new sites have zero source, so \(X,C,K,D_0\) remain exactly fixed. Old overlap data are principal data of the finer law, and the inverse Schur residual proves monotonicity of the all-observer energy.

For the integral formulas, all derivatives are taken on the finitely many smooth arcs. Distributional integration by parts against the continuous functions \(F\) and \(F^3\) retains every derivative jump and gives

\[
 2kC=\int(F^2+(F')^2),\qquad
 2kD_0=\int(F^4+3F^2(F')^2).
\]

The refined auxiliary energy converges to \(\tfrac14\int(p'+2p)^2=A+B\). The periodic cross integral is zero. The row-sum quantities converge to \(D_m\to L\) and \(S_m\to U\); both use the same half-edge weighting. Therefore the rank-one correction converges to CB32.

For the fourth cumulant, the local amplitudes converge to \((F-F')/2\) and \((F+F')/2\), while \(t^2d\sim h\). Thus \(Q_0\to(A-2B+W)/4\). Applying the accepted exact finite CC27 on every refinement gives CB33. This use is legitimate because the physical \(K\) is exactly invariant, not merely asymptotically close.

The identity CB34 follows immediately from CB31–CB32. It also gives an independent explanation of the weak source coefficient 2, without superseding the sharper edge coefficient. Subtracting the three formulas yields

\[
 2k^3(2K-\mathcal E_\infty-D_0)
 =3(1-k^2)A+(6-5k^2)B-W
 -\frac{3(1-k^2)}{2k}(U+V)^2
 +\frac{k^2(1-k^2)}{k+\beta L}U^2.
\]

I checked every coefficient, including the negative \(W\) and the nonlocal \((U+V)^2\) term. No term has been discarded.

The equivalence with the universal finite retained-margin question is sound. A nonnegative envelope remainder bounds every coarse remainder. Conversely, validity on all finite cycles gives validity on every refinement and then its limit. Every finite nonnegative atomic circle source can be realized with at least three vertices after adding zero-source positions. A strictly negative physical envelope remainder would therefore force a negative finite remainder at a sufficiently fine level. A negative expression outside the exact source cone would have no such implication. No sign on the full cone is claimed or supplied.

## 5. The balanced two-source calculation and its cactus scope

Balance means equality of complementary arc products, hence equality of their positive log lengths. It is an exact condition on couplings and source positions, independent of the observer set. Write the common length as \(A_0\). Then \(k=\tanh A_0\), \(g=\operatorname{sech}A_0\), and \(g^2=1-k^2\).

On the finite span of the three data functions \(u^2,v^2,uv\), the refined form is CB37. At every finite level, \(u^2\) and \(v^2\) are columns of the actual overlap covariance. Thus their norm and evaluation identities in CB38 follow before passing to the limit. This avoids treating the auxiliary precision as a new physical spin law.

On a half-circle, the explicit cosh expressions give \(uv-u'v'=g\). Their source jumps imply

\[
 (-\partial^2+4)(uv)=2g+2kg(\delta_a+\delta_b).
\]

Integrating yields \(\int uv=g(A_0+k)\). Multiplying by \(uv\), using its endpoint values \(g\), and applying the rank-one subtraction gives

\[
 \|uv\|_Q^2
 =g^2+\frac{g^2k^2(A_0+k)}{2(k+g^2A_0)}.
\]

This verifies the denominator and the coefficient in CB40.

The physical two-spin moment expansion gives the displayed \(K\) and \(D_0\); the energy is the quadratic form of \(\alpha^2u^2+2\alpha\gamma uv+\gamma^2v^2\). Before completing squares, the retained remainder is

\[
 gk^2\alpha\gamma(\alpha^2+\gamma^2)
 +4(g^2-\|uv\|_Q^2)\alpha^2\gamma^2.
\]

Writing \(\alpha^2+\gamma^2=(\alpha-\gamma)^2+2\alpha\gamma\) and substituting the norm gives exactly CB42. The second coefficient is positive because

\[
 k-gA_0=\frac{\sinh A_0-A_0}{\cosh A_0}>0.
\]

Both unequal and equal nonnegative source weights are covered. A single-source case also follows directly from \(p=w_a^2ce_a\), giving \(\mathcal E=D_0=K=w_a^4\), without needing to invent a balanced second source.

The fine energy dominates the coarse energy, so CB43 follows for every observer window. On a cactus, the exact residual assembly is applied only when every actual effective cycle source is zero, a single site, or a balanced pair. Edge blocks have their inherited positive remainder. This proves CB44 with no cycle-count factor under that explicit hypothesis. Observers do not enter this hypothesis. Arbitrary positive sources on all vertices, or arbitrary effective sources induced by hanging branches, do not automatically satisfy it.

The distinction from the earlier source-plus-observer three-port representation is correct. This proof permits four or more observed positions on a long cycle, but it does so by controlling a restricted source span. It establishes no binary-tree representation for the full observer law.

## 6. Computational evidence, failures, and the adoption decision

The checker was read as a consistency check on source moments, the inverse quadratic form, and the new exact identities. It uses original spin enumeration with weights \(\prod_e(1+t_e\sigma_i\sigma_j)\), exact rational linear algebra, one branched eight-spin unicycle, one unequal-edge balanced six-cycle with every vertex observed, and the source-cone witness. The single high-precision calculation checks the balanced envelope against the independently enumerated raw fourth cumulant. It does not prove any universal sign.

The frozen checker is 7,062 bytes, SHA-256 `f132f0555456fad30ee81c061a30e93243df34587272061df76f6e79f50aa7f8`; its saved output is 4,178 bytes, SHA-256 `6ebdd99dbe8f6bfab46f162708a7d3cc0fedca178a0ea312a7a21d27ef8251f8`. The author's record discloses two invocations of one fixed mathematical design: the first completed all assertions and failed in tuple serialization; the second used a serializer-only repair and wrote the result. This review did not rerun either that design or an older checker. The old separate-loop sign failure and the 800-case exploratory run were not repeated.

Accepted additions are the exact source-energy remainder and its intermediate sharpness; the \(4/3\) deficit-coefficient lower benchmark; the unnormalized fold comparison and arbitrary-unicycle constant 3 with a retained source term; the exact physical circle cone; the monotone integral envelope and full-problem equivalence; and the balanced two-source retained margin with its valid cactus assembly.

Still unproved are the sign of CB35 on every nonnegative atomic source, the unrestricted cycle retained margin, a corresponding unrestricted-cactus constant independent of cycle count, optimality of the deficit constants, a full original-source critical posterior budget, and every unestablished part of the prescribed non-Gaussian conformal scaling-limit proposition. These finite source identities do not select an exponent or produce an all-mesh three-dimensional field limit.

**Final adoption decision: PASS within those exact scopes.** The finite and conditional conclusions may be used in the B15 synthesis with the source credits above. No author amendment, extra scan, or repeated ancestor audit is needed to resolve the reviewed claims.
