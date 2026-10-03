# Research status

Updated 2026-10-03. The [fixed critical-lattice target](../input/problem.md) remains unresolved. Pure-power normalization, unique full field convergence, non-Gaussianity and special conformal covariance have not been proved for the specified model. Auxiliary theorems do not settle this conjunction.

## Latest: extensive overlapping cycles without an extensive loop cost

The [replica-sign quotient theorem](../work/bag-tree-replica-quotient.md) applies when the original vertices are partitioned into disjoint bags whose interbag graph is a forest. Multiple microscopic edges may cross each interface; bags can contain arbitrary cycles. Summing one joint replica orientation per bag gives the exact finite-state law

\[
 \pi_h(y)\propto\prod_a A_a(y_a)\prod_{ab}\cosh J_{ab}(y_a,y_b),
 \qquad |J_{ab}|\le2k_{ab},\quad k_{ab}=\sum_{e\text{ across }ab}K_e.
\]

It holds under arbitrary real overlap fields, including fields on hidden vertices. Positive-kernel contraction gives the entrywise covariance envelope

\[
 |\operatorname{Cov}_h(X_i,X_j)|\le L_{ij},\qquad
 L_{ij}=\prod_{ab\in P(a(i),a(j))}\tanh^2 k_{ab},
\]

with value one inside a bag and zero between components. This is an exact quotient plus a proved inequality, not a spanning-tree approximation or an observation of the hidden signs. Singleton bags recover the forest envelope G(i,j)^2 directly; wider bags can give a larger envelope.

For independent binary observations with squared reliabilities q_i, the [gap application](../work/strip-binary-even-gap.md) combines this envelope with the complete two-fiber Bochner theorem. Writing

\[
 \mathfrak L_D(q)=\|\operatorname{diag}(\sqrt q)L_D\operatorname{diag}(\sqrt q)\|,
 \quad\epsilon_q=\mathfrak L_D(q)/(1-\sqrt{q_*})^3,
\]

it gives full gap at least 1-epsilon_q and complete even gap at least 2(1-epsilon_q). In particular mathfrak L_D(q)<=1/9 gives even gap at least 5/4. The weighted envelope compresses exactly to the bag kernel with each bag weighted by the SUM of its observed q_i. Hidden bags still contribute their path factors.

For a path of bags with size at most w and total interface coupling at most k, the unweighted envelope norm is at most mathfrak B=w cosh(2k), independently of length or internal coupling strengths. On the homogeneous TWO-ROW LADDER at tanh K=1/3, mathfrak B=17/4 and q=1/64 gives

\[
 \boxed{\lambda_{\rm ev}^{\rm bin}\ge618/343>1\quad\text{at every length}.}
\]

This graph contains successively edge-sharing squares in one growing biconnected component. Its previous global loop polynomial has an exponentially growing lower bound in length. The new estimate therefore removes a genuine extensive-loop penalty, rather than just treating a larger fixed core. Any square-integrable target with even conditional mean also obeys the complete-information bound I_H(q)<=81 exp(3/4)(q mathfrak B)^2 Var(H) for q mathfrak B<=1/9. This normalization is not the stronger source-profile factor B sum F_i^4.

## Exact limitation: separator width and the critical bulk scale

The capacity w cosh(2wK) is optimal as a uniform covariance bound for longitudinal matching edges at K when internal bag couplings may become arbitrarily strong: their locking limit gives collective column spins at coupling wK. This is an inhomogeneous auxiliary sharpness statement, not a statement about homogeneous critical couplings.

For coordinate-plane bags of an N x N x N free cube at fixed K>0, the actual constructed envelope satisfies

\[
 N^3\tanh^{2(N-1)}(N^2K)\le\|L_N\|\le N^3,
 \qquad \|L_N\|/N^3\longrightarrow1.
\]

At K=beta_c, the separately checked infrared/MMS bound gives physical B_N<=CN. Thus q=alpha/B_N makes q||L_N|| grow at least as a constant times alpha N^2. The present slicing cannot certify the needed inverse-bubble window. This is not a lower bound over every possible tree partition. Finite free tubes or cubes are not identified with marginals of the infinite critical three-dimensional state.

The next useful estimate must retain structure inside wide separators or control the actual averaged Bochner correction/source posterior. The number of longitudinal cycles is no longer the obstruction for fixed width; a bulk critical spectral gap remains unproved.

## Earlier results retained with their original scopes

The [Bochner identity](../work/discrete-bochner-even-gap.md) and [forest gap](../work/tree-binary-even-gap.md) remain valid with their existing proofs. The forest argument based on Ding--Song--Sun remains recorded; the new quotient gives a self-contained alternate covariance proof for the forest-overlap case. The [global loop correction](../work/loop-corrected-binary-gap.md) remains useful on small-loop cores and arbitrary attached trees, but its Xi factor is exponential on growing cubic boxes. The punctured square covariance counterexample still rules out naive sharp forest domination on all loops.

The [binary flow](../work/binary-spectral-flow.md), q I'(q)=E_q(f_q), and its even-gap non-Gaussianity criterion retain their stated source-ratio hypothesis. [Gaussian/binary bracketing](../work/binary-channel-bracketing.md) compares complete information without a dimension factor; it does not transfer spectral gaps between different generators. The [source inverse](../work/binary-ising-source-reduction.md) and [square-free source theorem](../work/squarefree-source-bound.md) are exact reductions, but their global inverse-norm and termwise majorants have the documented spectator/collective obstructions.

The [critical bubble corollary](../work/critical-binary-channel-scales.md) gives B_N>=c sqrt(log N) for growing marginals of the infinite critical free state, not B_N~N or the same lower bound for a finite free measure on exactly that cube. The source ratio and complete inverse-bubble source-information bound remain separate obligations.

The [polynomial](../work/polynomial-cumulant-hierarchy.md), [quadratic](../work/quadratic-overlap-information.md), and [pure fourth-tensor](../work/overlap-fourth-cycle-control.md) bounds retain the distinction between polynomial prediction, pure overlap cumulants, and mixed source cumulants. Their [critical-scale application](../work/critical-fourth-cycle-scales.md) does not close the nonlinear source remainder. Earlier covariance-domain, inflation, readout, completion, partition and graph-transfer results retain their linked proofs and limitations; none is retrospectively independently certified by this batch.

## Verification and publication

The standalone [checker](../checks/check_bag_tree_overlap.py) passed ten original-two-replica versus quotient-table comparisons covering 478 atoms; 892 individual covariance bounds over forty tilted fields; 16,788 transfer-range and 471 downstream-message TV tests; sixty weighted compression trace identities; and forty complete even/odd covariance-Dirichlet PSD certificates. It also checks exact all-length ladder constants, four finite locked-bag approximations, and rejection of a cyclic bag quotient. See [report](bag-tree-overlap-checks.json), [self-review](../work/review-bag-tree-overlap.md), and [ledger](../work/separator-gap-ledger.md).

The checker was rerun locally with a byte-identical report. Computation uses integer spin weights and rational arithmetic; there is no Monte Carlo or rounded-eigenvalue acceptance. The all-size statements rest on the written proofs. The new covariance argument is self-contained; positive-kernel contraction has established literature and no novelty claim is made. The reused Bochner proof was read directly, while earlier executable suites were not rerun in this batch. No independent-agent or proof-assistant certification is claimed.

All changes are confined to this continuation unit. The predecessor and repository-level files remain unchanged. The original continuum construction and special-conformal obligations remain unresolved.
