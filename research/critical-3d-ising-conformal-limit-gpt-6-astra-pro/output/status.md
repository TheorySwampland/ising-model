# Research status

Updated 2026-10-03. The [fixed critical-lattice target](../input/problem.md) remains unresolved. Pure-power normalization, unique full field convergence, non-Gaussianity and special conformal covariance have not been proved for the specified model. Auxiliary theorems do not settle this conjunction.

## Latest: one common posterior replaces pairwise worst-field envelopes

The [common-posterior theorem](../work/common-posterior-bochner.md) holds for ANY sign-vector input observed through independent binary channels of squared reliabilities q_i<1. Let p be the complete output law, Sigma(u)=Cov(X|U=u), g_i=partial_i f the signed bit derivative, D=diag(sqrt(q_i)/(1-q_i)), and R=diag(1/(1-q_i)). The exact identity is

\[
 \|Af\|_{L^2(p)}^2
 =\mathbb E_p[g^{\mathsf T}(R-D\Sigma(U)D)g]
   +\sum_{i\ne j}\mathbb E_p(\partial_i\partial_j f)^2.
\]

A is the nonnegative arithmetic-conductance operator from the binary information flow. The proof converts each punctured pair by a two-bit determinant identity, then combines its diagonal contribution exactly. All entries of Sigma come from the SAME full posterior at the SAME output. The identity does not require Ising, FKG, positive covariance entries, or inversion symmetry.

If the first term is at least rho E_p(f) for every function f, rho>0, the full gap is at least rho. If p is inversion-symmetric, the complete even gap is at least 2rho. A pointwise matrix bound is sufficient, but not necessary. In particular a bound

\[
 \max_u\|\operatorname{diag}(\sqrt q)\Sigma(u)\operatorname{diag}(\sqrt q)\|\le\kappa
\]

gives rho=min_i (1-q_i-kappa)/(1-q_i)^2. This is a simultaneous OPERATOR covariance condition, not the norm of an entrywise field supremum. It is obtained by a new exact identity rather than an invalid interchange in the older Bochner estimate.

For a homogeneous channel and ||Sigma(u)||<=L at every output, the even gap is at least 2[1/(1-q)-qL/(1-q)^2] when the bracket is positive. A direct averaged-gradient bound can be weaker still. The elementary law E Sigma<=Cov(X) does not suffice: the random gradient depends on U.

## Verified applications and a guard

The previously proved forest envelope C=G circ G and tree-partition envelope L supply the new criterion. For their respective weighted envelope norm lambda<=1/4, the full gap is at least 3/4 and the COMPLETE even gap at least 3/2. This enlarges the older envelope-based window lambda<=1/9 with gap 5/4. For homogeneous strength, complete even-target information is now bounded by 16 exp(1/2)(q B_env)^2 Var(H) at q B_env<=1/4. Its normalization remains B_env^2 Var(H), not the stronger B sum F_i^4 source profile.

The [all-length two-row ladder](../work/strip-binary-even-gap.md) at tanh K=1/3 has envelope capacity 17/4. The sharper identity improves its q=1/64 gap lower bound from 618/343 to 7520/3969, with no length or cycle-count loss. The old results remain true and their proofs are unchanged.

For the free cubic cell {0,1}^3, all twelve edges at tanh K=1/3 and all eight overlaps observed at q=1/16, exact evaluation of all 256 posterior matrices yields an even gap greater than 943/500. Its old global loop factor is 1045024/390625>2, making that earlier particular lower bound less than one even as q tends to zero. The new certificate is finite, not an extrapolation to critical volume or an estimate of beta_c.

A separate four-site complete-graph Ising example at tanh K=1/2 and q=81/100 shows that E[g^T Sigma g] can exceed ||E Sigma|| E|g|^2 for an explicit even quartic polynomial. Thus the unrestricted averaged-matrix substitution is false. This strong-channel non-cubic example does not disprove a small-strength or critical-model-specific averaged-gradient bound.

## Separator structure retained, and its unresolved width loss

The [replica-sign quotient](../work/bag-tree-replica-quotient.md) is exact on a tree partition of disjoint vertex bags. Summing one joint replica sign per bag leaves positive interbag kernels cosh J_ab, with |J_ab|<=2 sum_interface K_e. It gives arbitrary-field covariance envelope L_ij=product_path tanh^2(sum_interface K_e), value one within a bag, zero between components. Hidden sites and multiple microscopic crossing edges are retained.

A path of bags of size w and interface mass at most k has ||L||<=w cosh(2k), independent of length, internal couplings and number of overlapping cycles. Its width dependence is sharp when internal couplings may become arbitrarily strong. This is a wider inhomogeneous class, not a sharpness theorem for homogeneous critical couplings.

For coordinate-plane bags of an N-cube, the constructed envelope still has ||L_N||/N^3 tending to one, while the physical critical B_N is at most C N. At q=alpha/B_N this envelope is unusably large. The new Bochner constants do not close that N^2 scale mismatch. A finite free tube or cube is not identified with a marginal of the infinite critical state.

## Earlier reductions retain their scopes

The [binary flow](../work/binary-spectral-flow.md), q I'(q)=E_q(f_q), supplies a non-Gaussianity criterion once a complete even gap greater than one and a positive macroscopic source ratio are established. Neither premise is newly proved for the critical bulk model. [Gaussian/binary bracketing](../work/binary-channel-bracketing.md) transfers complete information inequalities without a dimension loss; it does not itself transfer spectral-gap lower bounds.

The [source inverse](../work/binary-ising-source-reduction.md) is an exact finite even-subset inverse form, and the [square-free theorem](../work/squarefree-source-bound.md) is a complete finite majorant. Their norm and termwise shortcuts have the recorded independent-spectator and collective-star obstructions. The [critical bubble corollary](../work/critical-binary-channel-scales.md) gives B_N>=c sqrt(log N) for growing windows of the infinite critical free state, not B_N comparable to N or a positive source ratio.

The [polynomial](../work/polynomial-cumulant-hierarchy.md), [quadratic](../work/quadratic-overlap-information.md), and [pure fourth-tensor](../work/overlap-fourth-cycle-control.md) estimates keep polynomial prediction, pure overlap cumulants and mixed source cumulants distinct. The [critical fourth-cycle application](../work/critical-fourth-cycle-scales.md) does not bound the complete nonlinear source remainder. Earlier covariance-domain, amplification, readout, completion, partition and graph-transfer results remain in their linked notes. None is retrospectively independently certified here.

## Verification and immediate task

The new standalone [checker](../checks/check_common_posterior_bochner.py) verifies 485 complete bilinear identity entries, 392 unpuncturing atoms, ten full-gap and six even-gap PSD certificates, including biased and non-FKG inputs, and 2,000 rational constant comparisons. On the cubic cell it checks all 256 posterior outputs and 2,048 covariance rows, with independent enumeration of 65,536 original replica pairs and 185 direct posterior moments. The averaged-matrix counterexample is exact. See [report](common-posterior-bochner-checks.json), [self-review](../work/review-common-posterior-bochner.md), and [ledger](../work/common-posterior-ledger.md).

The final checker was run twice with byte-identical reports. All checks use rational or integer arithmetic and no eigenvalue tolerance. The universal claims follow from the written identity and finite spectral argument; the cube bound combines those proofs with an exhaustive finite certificate. No independent-agent, proof-assistant or literature-wide novelty claim is made. Older suites were not rerun in this batch.

The next task is to control common-posterior matrix modes, or their gradient-weighted averaged form, on a critical inverse-bubble window. This is now an operator problem without a preliminary entrywise field supremum, but it is still open in this unit. All changes remain inside the continuation; the predecessor and repository-level files are unchanged.
