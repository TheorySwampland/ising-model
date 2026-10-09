# Complete nonauthor review: cactus source budgets through exact forest representations

Ising 3.3.4; root; 2026-10-09 UTC. **PASS for CT1–CT21 and all stated finite-model scopes, with no revision requested.** The author is audit_scale. I proposed investigating a single cycle or cactus and pointed to the already published VO distinction, but supplied no Schur-inheritance, star-representation, retained-port or calibration proof step. Subsequent requests to state zero-edge and full-source boundaries were scope requests. This is a complete nonauthor mathematical review of the frozen CT manuscript.

No author manuscript, frozen source or peer file was modified. I did not execute a mathematical program, finite graph scan, symbolic calculation, simulation or old checker. The scalar calculations and matrix arguments below were reconstructed analytically. Hash and source-tree comparisons were identity checks only.

## 1. Exact reviewed text, dependencies and actual reading

The reviewed manuscript is /workspace/scratch/8e5a123ef71e/next-batch-cactus-linear-source-budget.md:

- 21487 bytes, 257 LF, zero CR.
- Git blob 8fc34f1b84cbc09f872e705f877611a3e28d4d90.
- SHA256 0c5fed8bbe45428b93bb50a33cd1f5ecef2cd2e3e2fd9412583cebd3d98d2d93.
- I read the entire nine sections and CT1–CT21 in two complementary, untruncated parts, including the port definition, source and observation limits, contribution record and execution history.

The four exact peer inputs below are pinned to 2fb25beaf5786d42a502d798d1b724bf7f97befc, under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/. The machine index cactus-source-index.json was read in full, and all four local raw bodies were checked against its identities and the complete pinned tree.

| Source | Cache under /workspace/scratch/8e5a123ef71e/ | Bytes | Git blob | SHA256 |
|---|---|---:|---|---|
| LF main | batch24-peer336-forest.md | 17909 | aa34e2babbc770081080795091f773d5276263af | 109a26e0f3912989f2551167100f9eae3453a712ba91c834b52401774d028fd3 |
| LF complete review | batch24-peer336-forest-review.md | 15869 | e8f501dc2c2f2175d5278c5c03fd02f4bd9cd21f | 067ea99afee7c7930be34da912999d3b887a02ad5a2815390edae5a195b75844 |
| VO main | batch24-peer336-positive-linear.md | 19101 | 4c0e23e42904fc76ae544f16e34d6f2901fab9be | fb3a172b9bb4442633a90827d2aceb3453db63c3ab8be39ce745699e925d7373 |
| VO complete review | batch24-peer336-positive-linear-review.md | 16049 | 8b0e6ac9c6302cef3fbdd10dec0096ecfe4e45d6 | ca9fe2468c3bc75336bd32474ff0b5229f8cdce2dc6a8f8af570bdc093fc9be5 |

LF and its complete review were read in full during the immediately preceding batch24 source-attribution task; that full read is reused. Its main retains its one original CR. VO and its entire review were freshly read for this CT review, including VO1–VO14 and all five sections of the main and eight sections of the review. VO's GO/SP consequences were read as parts of those documents, but the underlying GO and SP proofs were not newly read and are not premises of CT.

The actual CT inputs are LF's finite forest precision, source charge and deficit comparison, and VO's finite matrix optimum, legal probe construction and general finite-model tail/coefficient bounds. The full source, original allocation and repeated-label normalization are explicit in those inputs and the existing reviews. I did not newly re-audit every QB/DL/LD primary ancestor or perform a new literature search. These are adopted reviewed inputs, not extra votes on LF or VO. My previous independent review of this unit's separate cavity derivation also does not replace the expressly credited LF input.

## 2. Original random variables and optimization domain

For a finite zero-field model with finite couplings, the spin law has positive mass at every sign configuration. The independent replica law therefore has full q support on any finite window. Also \(Eq_i=0\), so \(c_{ij}=G_{ij}^2\) is the covariance matrix, not merely an uncentered surrogate. If a nonzero linear form had zero second moment, it would vanish at every q sign pattern; changing one coordinate contradicts this. Thus every nonempty \(c_I\) is strictly positive definite.

With the unchanged entire source \(X\), replica independence and conditioning give
\[
 E(dq_i)=E[(XX'/C)q_i]=(EX\sigma_i)^2/C=s_i.
\]
Consequently \(L_I=s_I^Tc_I^{-1}s_I\) is exactly the squared Hilbert-space projection norm onto the original span of \(q_I\). Enlarging I enlarges that subspace, proving monotonicity of this projection norm. It does not assert a monotonicity of arbitrary inverse-matrix entries or a uniform lower bound on the eigenvalues.

VO's finite matrix theorem has precisely the required hypotheses: c is symmetric SPD and entrywise nonnegative, and s is nonnegative. Its obstacle optimum equals the two nonnegative observation optima. The equality with the signed energy \(s^Tc^{-1}s\) requires the additional charge sign. CT proves that sign for the stated classes instead of assuming it on arbitrary cyclic graphs. Empty I is assigned zero without an inverse; zero-response cases are addressed separately.

## 3. CT5–CT7: full-source charge survives restriction to a forest window

The forest precision has nonpositive off-diagonal entries, as LF12 gives from the independent edge-sign representation. For a nonempty eliminated set J, the principal matrix \(Q_{JJ}\) is SPD with the same off-diagonal sign. The stated Neumann-series proof of its inverse positivity is valid: \(a\ge\lambda_{\max}(Q_{JJ})\) also dominates every diagonal entry, so \(M=a\,{\rm Id}-Q_{JJ}\) is entrywise nonnegative. Its eigenvalues lie between zero and \(a-\lambda_{\min}(Q_{JJ})<a\). Therefore the series converges in finite operator norm and every summand is entrywise nonnegative.

Writing \(Qp=b\) with \(p=h^2\) from the complete source, elimination of p_J gives
\[
 p_J=Q_{JJ}^{-1}(b_J-Q_{JI}p_I),
\]
\[
 (Q_{II}-Q_{IJ}Q_{JJ}^{-1}Q_{JI})p_I
 =b_I-Q_{IJ}Q_{JJ}^{-1}b_J.
\]
The parenthesized matrix is \(c_I^{-1}\), by the block inverse identity. LF13 gives \(b\ge0\), while \(Q_{IJ}\le0\) and \(Q_{JJ}^{-1}\ge0\), so the right side is nonnegative. This proves CT6 with its sign and full external-source term.

No source truncation occurred. In particular b_J need not vanish merely because a vertex's direct source weight vanishes; indirect source response remains in p and b. The proof uses that response rather than a fictitious source on I alone. With J empty it is the already known full charge; with I empty no inverse is needed.

Dividing by the same positive C proves \(c_I^{-1}s_I\ge0\). Observation-space projection monotonicity and the full forest comparison yield
\[
 L_I\le L_W\le2\delta.
\]
VO then gives \(\mathcal O(c_I,s_I)=L_I\). The manuscript correctly declines to infer \(L_I\ge\delta\); a restricted window can carry little or no source information.

## 4. CT8–CT12: a triangle is replaced by an exact finite hidden star

Expanding the three high-temperature factors on an isolated positive triangle gives the denominator \(1+abc\) and the stated three pair numerators. Direct subtraction gives
\[
 (c+ab)(1+abc)-(a+bc)(b+ac)
 =c(1-a^2)(1-b^2).
\]
Thus CT10 is exact and strictly positive when all three original couplings are finite and positive. Its permutations prove
\(\gamma_{12}\gamma_{13}<\gamma_{23}\) and the other two needed inequalities. All pair correlations are positive, so CT9 has no vanishing denominator and yields \(0<x_i<1\). Every new hidden coupling \({\rm atanh}(x_i)\) is finite.

The independent-star edge signs give its leaf correlations \(x_ix_j=\gamma_{ij}\). A globally spin-flip-symmetric law on three binary variables has only a constant and three even-pair Fourier coefficients, proving CT11. Matching these coefficients therefore matches the entire leaf law, not only some two-point observables.

Equality of the normalized three-spin marginals implies a pointwise factor identity: the triangle Boltzmann factor divided by its isolated partition function equals the hidden-star sum divided by the star partition function. Their ratio is a positive constant independent of the three endpoint signs. Multiplying by any surrounding factors and summing therefore preserves the entire original-spin law. This gluing argument does not set isolated correlations equal to correlations measured in the surrounding graph.

Zero-coupling edges are removed before any star formula. A former triangle then has at most two positive edges and already contributes only a forest piece. The proof neither takes \({\rm atanh}(1)\) nor uses a singular inverse in that case. Combining initial parallel interactions by adding their finite couplings also preserves the original spin law before the simple-graph block classification.

Replacing all triangle blocks of a cactus by private stars gives a forest. One can verify this by removing leaf blocks successively: each replacement tree intersects the rest at at most its articulation vertex and cannot create a cycle. This justifies the manuscript's block-incidence argument also when several triangles meet at a cut vertex or tree paths join them. Disconnected components and isolated original vertices cause no difficulty.

Hidden vertices receive zero source. Every original spin is retained, so the original source X and all its moments, C, delta, h on observed sites and their pair covariances are identical. Applying the enlarged forest's window theorem with the original I proves CT1. The sparse precision formula is used only on this representing forest, not incorrectly imposed on the original cyclic graph.

## 5. CT13–CT16: retained ports count the complete source and observations

The marked set is \({\rm supp}(w)\cup I\). The incidence graph of cactus blocks and all original vertices is a forest, with nonarticulation vertices as leaves. The minimal subtree connecting marked vertices has no unmarked block node as a leaf; hence an active cycle block has at least two retained incidence edges. Its ports include all routes through which an outside marked branch is relevant, not merely source sites lying on the cycle.

The order of the reduction matters and is correct in the frozen text. Every vertex of an active cycle remains at the first step. Each maximal external branch made of inactive blocks contains no marked vertex and meets the kept graph at a single attachment, by the incidence-tree property. For a fixed attachment sign its free zero-field partition function is independent of that sign: flipping the entire branch and the attachment gives a bijection between the two sums. It can thus be integrated as a constant. This argument does not remove a nonport lying inside an active cycle.

After external branches are integrated, the internal vertices of every arc between consecutive ports are unmarked. The standard path expansion or successive binary summation gives a factor proportional to \(1+t_{\rm arc}\sigma_i\sigma_j\), where \(t_{\rm arc}\) is the product of the positive arc tangents. It is strictly between zero and one, so its effective coupling is positive and finite.

Two retained ports leave two parallel arc interactions, whose finite couplings add. Three retained ports leave a positive triangle, for which the already proved finite-star factor identity applies. Active bridges remain edges. Replacing these active blocks by their corresponding trees again yields a forest; all marked spins and any needed connecting articulation spins are retained.

Components with one marked vertex reduce to a single fair spin; entirely unmarked components contribute constants. Source-free but observed components remain legitimate zero-response components. Any cycle broken by zero-edge removal is treated in the resulting positive graph and does not create a limiting singularity.

The retained joint law of all source and observed spins is exact. Two independent copies of that identity preserve the needed source–q moments and observed q covariance. The complete source weights and C were not changed, so CT7 proves CT16. The at-most-three condition can fail for a full source on a long cycle or for extra observed branches even when only a few on-cycle sites carry source; the examples and exclusions in the manuscript state this correctly.

## 6. CT17–CT20: legal original observations and zero cases

For \(a\ge0\), \(a^Tc_Ia\le1\), the actual normalized bit uses \(T=a^Tq_I\) and kernel \([1+y\tanh(\theta T)]/2\). The adopted finite-model VO11 bounds give
\[
 0\le b_\theta\le\theta a^Ts_I\quad(\theta\ge0),\qquad
 b_\theta\ge\theta(1-3\theta^2)a^Ts_I
 \quad(0\le\theta<1/\sqrt3).
\]
Only the useful lower bound has the smaller strength range. Positive-definite Cauchy–Schwarz gives
\((a^Ts_I)^2\le L_I\), so \(b_\theta^2\le2\theta^2\delta\). The original parity identity then proves CT18, including the factor \(-7/9\) at one-third strength.

Transferring the source–bit expectation is legitimate because
\[
 E[dF(q_I)]=E[(XX'/C)F(q_I)]
\]
depends only on the retained joint law. The complete conditional source functions obtained by conditioning on hidden q coordinates need not equal the original d and m. CT explicitly avoids that identification and instead uses the original-model covariance identity with the same delta and b.

When \(L_I>0\), \(a_*=c_I^{-1}s_I/\sqrt{L_I}\) is nonnegative and has variance one and response \(\sqrt{L_I}\). Applying VO's optimizer formula gives exactly \(u_i^2=(c_I^{-1}s_I)_i/s_i\) on \(s_i>0\). If \(s_i=0\), nonnegativity of c and of its charge, together with \(s=c(c^{-1}s)\) and \(c_{ii}>0\), forces the corresponding charge to vanish. Therefore the zero-coordinate rule introduces no division and no omitted signal.

These weights attain \(A=L_I=\mathcal O\), with aligned direction a_*. At \(\theta=1/3\), squaring the nonnegative lower bound \(2\sqrt{L_I}/9\) and upper bound \(\sqrt{L_I}/3\) gives CT20. This captures a fraction of the window optimum, not necessarily of delta. If \(L_I=0\), strict positivity of c gives \(s_I=0\); the trivial a=u=0 and independent fair bit handle that branch. No zero-signal normalized quotient is used.

## 7. CT21: exact cyclic calibration and its limited role

For the uniform triangle \(J=(\log3)/4\), two fully aligned configurations have weight \(e^{3J}\) each and six other configurations have weight \(e^{-J}\) each. Since \(e^{4J}=3\), their two classes have equal total probabilities. Hence \(X^2\) is 9 or 1 with equal probability under the three unit source weights, giving \(C=5\), \(EX^4=41\), and \(\delta=17/25\).

Symmetry gives \(G_{ij}=1/3\) off the diagonal, \(h_i=5/3\), \(s_i=5/9\). The all-ones eigenvalue of c is \(1+2/9=11/9\). Thus
\[
 L=3(5/9)^2/(11/9)=25/33,\qquad
 L/\delta=625/561>1.
\]
Uniform \(u_i^2=9/11\) makes the largest eigenvalue of \(D_ucD_u\) equal to one and gives \(A=25/33\). The other eigenvalues are smaller and positive, so it is an actual admissible design. The hidden-star tangent is \(1/\sqrt3\), finite as required.

This hand calculation correctly refutes constant one on this finite cycle. It is not a numerical experiment, a fixed critical cubic counterexample, or a new claim that constant one had never already failed on trees. The manuscript gives the proper prior-obstruction credit.

## 8. Verdict and remaining boundary

All CT1–CT21 pass. The new finite results are full-source charge inheritance to every window of a representing forest, exact triangle-cactus transfer, and the explicitly defined source-and-observer three-port cactus reduction. The nonnegative optimum and legal bit construction keep their peer VO attribution; the forest deficit comparison and full charge sign keep LF attribution.

The theorem has no thermodynamic claim. Finite hidden representation does not follow from general bounded degree, a single unspecified cycle, or deleting cycle edges. The full critical cubic Gaussian source marks every lattice site, has overlapping noncactus blocks and cycles with more retained ports, and is outside the theorem. No general cyclic charge sign, original critical deficit floor, fixed pure power, all-real-mesh limit or full conformal covariance has been proved.

This is one complete nonauthor review of the unchanged CT manuscript. It does not add a vote to LF/VO or to the separately reviewed forest paper, and it does not certify later square or core candidates. There were zero mathematical program or old-checker executions.
