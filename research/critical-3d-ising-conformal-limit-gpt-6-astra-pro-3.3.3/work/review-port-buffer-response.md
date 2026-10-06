# Independent audit of the buffer occupation reduction

Reviewed 2026-10-06 by the parent research worker, separately from the note's author. Scope: every displayed estimate and the five-vertex counterexample in [port-buffer-occupation-response.md](port-buffer-occupation-response.md). The exact Panis version and read-only peer source are identified there. No peer unit was modified.

## Verified deductions

1. **The independent second current is harmless only in the stated direction.** For a first-current inner event, integrating any independent second-current variable leaves a function of the first exterior in \([0,1]\). Layer cake therefore transfers the first-current mixing coefficient. This does not establish mixing for joint inner observables of both currents.

2. **The unbounded insertion is controlled.** Conditioning on all other edge counts fixes one parity and leaves the normalized even/odd Poisson weights. Their means lie between \(J\tanh J\) and \(J\coth J\); their exponential moment bound is uniform over feasible source sectors. These bounds survive free exhaustion. Truncating \(L_e\) at \(K\) gives \(K\alpha+C e^{-cK}\), and hence \(C\alpha\log(e/\alpha)\), with no unproved boundedness of the occupation.

3. **The factors of two are correct.** For centered integrable \(X\), the signed measure \(F\mapsto\mathbb E[X\mathbf1_F]\) has equal positive and negative mass. Thus its event supremum is \(\frac12\mathbb E|\mathbb E[X\mid\mathcal Y]|\). The port increment also has mean zero. Applying this identity separately to the exterior conditional mean and its port increment proves (9) without a factor equal to the number of partitions or an inverse rare-partition probability.

4. **The decoder retains enough information.** Assigning every edge meeting the finite buffer to it, retaining its outside neighbor vertices and any queried inside anchors, makes the buffer partition plus exterior support an exact decoder of the queried connection. Partition-dependent products are not supported in the fixed inner window; the note correctly declines to apply ordinary inner/exterior mixing to those products.

5. **The reconstruction estimate uses tails, not independence.** An exterior decoder with disagreement probability \(\eta\) costs at most \(K\eta+C e^{-cK}\) against \(|L_e-1|\), yielding the second logarithmic modulus in (11). The proposed free/wired exterior ambiguity is only a sufficient certificate. No quantitative critical bound for it is assumed.

6. **The finite obstruction is exact.** On the path \(r-u-v-s-t\), both bridge edges have even counts in both currents. Their union occupation probabilities are \(q=\tanh^2J\), independently. Since \(n_e>0\) forces its union bridge to be present, \(\mathbb E[L_e\mathbf1_{B_e}]=1\). Therefore the global covariance is \(q-q^2\), despite perfect independence of \(n_e\) from all other edges and zero induced cut parity. For the elementary partition \(B_e\), the two conditional values of \(L_e-1\) are \(-1\) and \((1-q)/q\), giving \(b_e=1-q\). This is an obstruction to an algebraic inference from mixing/parity alone, not a critical-lattice counterexample.

7. **Positive source conditioning is qualified correctly.** The maximum distinct-mark probability on two fixed sites is \(G_{ur}/(1+G_{ur})\), attained at equal weights. A nonnegative error bound on the joint marked experiment may lose its inverse when conditioned. A signed mean or an unmarked marginal bound cannot be conditioned in that way at all. The corrected note makes this distinction explicit; it asserts no lower bound on the actual fixed-source error.

## Interaction with the new annealed theorem

The later [annealed estimate](annealed-domain-mixing.md), equations (O6)–(O7), proves the zeroth-order vanishing of the particular four-source connection covariance. It uses source-change total variation, reference-cluster escape, and the exact one-edge identity. It does not require a bound on the generic port modulus and does not imply that modulus tends to zero for every decoder.

The port note's first-order warning is essential. A nonconstant smooth limiting four-point ratio normally has coordinate differences of order \(a\). Requiring every such difference to be \(o(a)\) would erase permissible shape dependence. Conformality requires the appropriate signed geometric combination to vanish. Neither the logarithmic exterior estimate nor the new zeroth-order annealed estimate proves that cancellation.

**Verdict:** all stated finite estimates, source restrictions, and infinite-law uses pass this audit. The generic port bound and the signed first-order conformal estimate remain open. No finite-volume-uniform Panis estimate or interchange of the exterior supremum with exhaustion has been introduced.
