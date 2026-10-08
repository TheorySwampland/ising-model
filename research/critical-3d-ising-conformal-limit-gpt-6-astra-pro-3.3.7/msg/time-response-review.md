# Independent review: time-resolved response

**Unit:** Ising 3.3.7, batch 003.  
**Reviewer:** root; **author:** information_flow.  
**Reviewed file:** `work/time-response.md`, SHA256 `2884fd522670981fd87cc84a5fde1b4bb1cc59994837738b0b73214834e57ce1`.  
**Disposition:** PASS for the exact identity, two restricted all-time sign regimes and the stated stronger-property/cone counterexamples. The general all-time sign remains undecided by this work.

## Algebra and source normalization

Root read the complete manuscript and reconstructed its main identity directly. For `Y=B_i+a_i sigma_i`, the conditional average of `(1-sigma_i m_i)(Y^2-1)` is `v_i(B_i^2+a_i^2-1)`. Meanwhile

\[
 \delta_i\left(Y^3/3-Y+(2/3)\sum_j a_j^3\sigma_j\right)
 =a_i(B_i^2+a_i^2-1).
\]

The conditional-variance Dirichlet identity therefore gives (TR2). The three-distinct-index expansion cancels the repeated-index cubic correction exactly. This confirms the factor two and explains why at most two source sites give a multiple of the ordinary positive variance spectral density. For positive coefficients `sum a_i^2≤1`, including a disconnected or single-site source, so the sign and complete-monotonicity statement in Proposition 2 follow.

The infinite fixed-two-site claim uses only the already proved original-state semigroup and a finite conditional calculation. For positive time every derivative of its spectral Laplace integral is integrable because `lambda^k exp(-t lambda)` is bounded. No spectral gap or infinite Poisson inverse is assumed.

## Maximum degree two

The two coefficients in (TR9) are nonnegative for every finite pair of nonnegative couplings, including unequal couplings. Each single-site conditional projection thus preserves the positive linear-spin cone. In that cone, both `sigma_i m_i` and the nonconstant part of `Y^2` have nonnegative spin-pair coefficients. Root checked the exact switching-lemma specialization in (TR11), against the primary Duminil-Copin–Tassion statement already retrieved in this turn. It proves the required GKS covariance sign, including shared endpoints; constant terms contribute zero. Therefore Proposition 3 holds on all the finite degree-at-most-two graphs stated.

The proof does not generalize merely by attractiveness: the negative cubic coefficient of the degree-three conditional mean explicitly leaves this linear cone.

## Taylor certificates

For the three-site path, root reconstructed the coefficient matrix from the actual endpoint rate `tanh(beta)=1/2` and the interior coefficient `tanh(2 beta)/2=2/5`. Acting successively on `(1,1)` gives

\[
 K(1,1)=(-3/5,0),\quad
 K^2(1,1)=(3/5,-3/5),\quad
 K^3(1,1)=(-21/25,6/5).
\]

The covariance of the two-bond sum with `S^2` is `9/2`, and division by the actual variance squared `(11/2)^2` yields all four fractions in (TR15). In particular `C'''(0)<0` contradicts complete monotonicity of `-C`, while Proposition 3 still gives `C(t)≤0` for every time. The claimed minimum of three vertices follows from Proposition 2 for all graphs with at most two vertices; it is a minimum only for this stronger-property counterexample.

For the four-leaf star, root checked the center and leaf derivatives of `LS`: they are `4 theta-1` and `A(K-epsilon_i)-1`, respectively. This reconstructs (TR16), including the degree-one leaf factors. The five-row table uses the independent tree-bond law with plus probability `3/4`. Values such as `tanh(4 beta)=40/41`, `A(3)=18/205` and `A(1)=2/5` fix the rational entries. The table's covariance with `(1+K)^2`, divided by `144`, gives the two fractions in (TR17). Thus `-C` initially increases at this exact positive test coupling. Neither this certificate nor the path certificate is claimed to be at the original three-dimensional critical coupling.

## Cone tests

Root checked the sufficient cone criterion (TR18) through the Poisson expansion of the finite heat-bath semigroup. It requires both invariance and the functional sign, not either in isolation.

For the first counterexample, the three-site odd indicator difference has the stated Walsh expansion and is increasing. The independent-bond covariance calculation in (TR20) factors correctly. Its sign is positive for `0≤theta<sqrt(2)-1`, including the strictly positive `theta=1/10` used in (TR21).

For the second example, direct half-differences of (TR22) have minima at least one. Applying the actual endpoint conditional expectation produces (TR23). Linearity of the displayed exact functional table gives (TR25), so adjoining the desired instantaneous half-space indeed destroys single-update invariance. The source and observable normalization multiplies this functional by the positive factor `V^(-2)`, leaving both signs unchanged.

These are failures of candidate cones. The test observables are not identified with `P_tY`, and the manuscript explicitly retains that distinction. There is no claimed counterexample to the general sign of the true response trajectory.

## Verification boundary and conclusion

The author's exact checker and saved output were inspected. Its original spin/conditional-probability checks support the finite certificates; the proofs of the algebra, the path certificate and the star reduction were independently reconstructed in this review. The completed exploratory search was not repeated. Its 35,376 model/source combinations and 101 sampled times are a finite search record, not a proof of an all-time inequality.

The useful unresolved object is the signed cross-spectral pairing of the three-distinct-spin term in `H_a` with the odd modes of `(-L)P_tY`. The ordinary positive variance spectral measure does not control it. Even establishing its timewise nonpositive sign would still require a scale-uniform negative integrated amount to prove a persistent fourth deficit. The review approves no stronger conclusion, fixed pure-power normalization, full-mesh field convergence or conformal-limit theorem.
