# Independent review: all-degree Schur intake and the full-mask response budget

Reviewer: Ising 3.3.1 survey_early, not an author of the reviewed manuscript.
Verdict: **AB1–AB11 pass. No mandatory mathematical or source correction was found.**

Author object: [d8e193-all-degree-schur-intake-and-budget.md](d8e193-all-degree-schur-intake-and-budget.md), 17,206 bytes / 196 lines, SHA256 969f7d01b954d8e4c289685b22693e3d74cdc155963d7156a6cfc6cd670ca5fb, Git blob 3681345e054af065266abe0aa3c6cc05b4581eed. These exact bytes were independently rehashed and read in full. The review concerns this object, not a later edited or published version.

## 1. Source identity, fresh reading and independence

I read the complete current peer DS author and complete DS review, using the exact caches fetched at d8e193435e166080505cf25d84a2390e8a26f89d in research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3:

- all-degree-top-schur.md: 12,242 bytes / 226 lines; SHA256 99cf107f00ed37c00b406a1d0ad5c31f60ebd1d6461809271d5636a1a8e66d05; blob e22e910d7f158c69dfa4bef3f0b7822006c440e9.
- review-all-degree-top-schur.md: 13,241 bytes / 125 lines; SHA256 edfd5074a04daf7b25cbb1d537fbd000a037dde6bfa64255da881325c4ecaa39; blob 44f6caa2328c9c501ab19584771a5c081b1f98a4.

Both exact caches were rehashed and matched the pinned intake manifest. Their earlier prepublication identities are explicitly distinguished in the files; I did not confuse the original 219-line author or 123-line review with these current wrapper-bearing objects. I reconstructed the finite proof from DS1–DS15 rather than treating its existing PASS label as evidence.

The source-obstruction memo was freshly read in its mathematical scope sections: RJ1–RJ3, the three-leaf calculation RJ5–RJ8, the Dirichlet Schur distinction RJ9–RJ12, and the comparison examples and final limitations. Its literature-access report was not newly checked against those external papers. This review imports no theorem from that report and does not turn an unsuccessful bounded search into a nonexistence assertion.

The current FC bytes are identical to the full-mask cubic paper already independently reviewed in the earlier FB task. I freshly reopened FC4–FC23, especially the response contraction and repeated-index expansion. The frozen FB manuscript was previously independently reviewed in full by this reviewer; FB9–FB14 and its limiting scope were reopened for this task. Their mathematical inputs retain the historical primary-audit scope recorded in those files. The original TC proof was not newly read in full here: its credited mechanism was checked through the complete reconstructed DS proof.

No numerical enumeration was run or relied on. Hashing is a provenance check, not a mathematical test. Only this independent scratch review and its adjacent binding JSON are written.

## 2. AB1: simultaneous highest-layer coercivity and exact conditioning

The theorem uses the maximum degree and coupling bound of the ORIGINAL pair-Ising graph. The observed marginal may be dense and may have higher effective interactions; it is not assigned an artificial sparse pair Hamiltonian.

After fixing an auxiliary retained set I, condition on every original spin outside I, including hidden spins, in addition to the original pins. The induced components C of I are then conditionally independent. The number of incident edge terms in the conditional Hamiltonian is at most D|C|, so its absolute value is at most D J_* |C|. Relative to the uniform cube measure, the conditional density is at least exp(-2D J_* |C|), independently of the exterior signs.

For each conditional block and degree r>=1, the squared distance of a full degree-r coefficient vector to ALL lower degrees is bounded below by this density factor times its uniform-cube squared coefficient norm. Placing the density comparison inside the infimum proves a matrix bound for the whole vector. It is stronger than, and cannot be replaced by, separate lower bounds for individual diagonal Gram entries. The degree-zero layer has norm exactly one and incurs no block-density cost.

The tensor allocation argument then has two independent checks:

1. A monomial that loses any variable to the exterior has inside total degree less than k and is orthogonal to every allocation of total degree k. The same is true of every original lower-degree term.
2. A surviving size-k set S can contribute only to its own allocation |S intersect C_j|. The tensor Gram lower bound acts on all coefficients in that allocation simultaneously. Summing different allocations uses actual orthogonality, not signs of coefficients.

For the auxiliary Bernoulli subset, the event that S is included and all other observed original-graph neighbors of S are excluded has probability at least theta^k(1-theta)^(Dk). On that event the union of the occupied retained components is exactly S. Thus their total size is k, and the density cost is exp(-2D J_* k). Linearity of expectation is applied to an already nonnegative coefficient sum; the events for different S need not be disjoint or independent.

This proves precisely

    E F^2 >= c^k sum_{|S|=k} b_S^2,
    c=theta(1-theta)^D exp(-2D J_*).

The dual-block Bessel verification in the complete DS review agrees: the block functions sigma_C/r_C are orthogonal to monomials missing any block vertex, have norm squared at most exp(2D J_*|C|), and distinguish isolated unions of blocks. It does not assume raw monomials themselves are orthogonal under the dependent law.

Full support permits the exact Schur complement against every lower degree, including constants. The residualized top response vector is r_{S,B}=E[(X-P_<k,B X)sigma_S], so the next gain is r^T S_k^(-1)r and is at most c^(-k)sum_S r_S^2. The constant c=2^(-7)exp(-12 beta_c) for the cubic graph is correct. Fixed finite sets and finite pins pass to the original state through finitely many moments and uniform finite energy. No growing optimizer or infinite collection is passed for free.

## 3. AB2–AB3: the full-mask tail is an exact nonnegative decomposition

At fixed N and alpha, the independent Bernoulli probabilities have finite sum m. Hence the full mask B is finite almost surely. For each realized mask, distinct raw monomials span every function of sigma_B, since the marginal has full support. The degree filtration terminates at |B|. With g_B=E[X|sigma_B], its orthogonal projection onto a raw-degree subspace equals that of X.

Consequently the tail in AB2 is the squared residual norm of g_B after degree d, and telescoping yields AB3 exactly. Every layer increment is nonnegative. Tonelli is therefore legitimate even before establishing any additional quantitative response bound.

In the unpinned zero-field law, simultaneous spin flip is a unitary involution preserving every degree space. X is odd, and adding an even degree changes only the even part of the filtration. Thus even-k gains vanish. This argument would not survive arbitrary nonsymmetric pins; the author correctly reserves arbitrary pins for DS and does not use them in this simplification.

The empty mask and k>|B| contribute zero. There is no implicit infinite observed set on a positive-probability mask at this fixed scale.

## 4. AB4–AB6: one bad-mask cost and the exact forced-tuple identity

For every mask the ENTIRE tail is between zero and V_X. First split this one quantity according to the full good-row event. On its complement, the FB probability estimate gives

    E[1_bad Tail_d(B)] <= V_X P(bad)
                        <= C alpha^3 epsilon_N V_X.

Only after this split does one telescope the good-mask tail and apply DS separately to each layer. This is exactly AB5. The argument does not charge the same bad-mask variance once for every degree, and it does not replace the original mask by a pruned mask.

For a size-k subset S, mask independence gives the exact elementary conditional formula

    E[1_{S subset B} F(B)]
       = (product_{i in S} pi_i) E[F(B^(S))]

for every nonnegative measurable function of the COMPLETE mask. Take F(B)=1_good(B)|r_{S,B}|^2 and use Tonelli over all finite S. This proves AB6, including its displayed good event and lower-degree projection. Both depend on the complete forced mask B^(S), whose remaining bits still have the original probabilities. No spin distribution changes.

This point is essential: r_{S,B^(S)} need not equal a cumulant or response determined by the tuple S alone. Optimizing against all degrees below k introduces dependence on every observed site. Factoring pi_S is justified; deleting the remaining conditional expectation is not.

The elementary fixed-scale summability claim is also correct. Projection contraction and ||sigma_S||_2=1 give |r_{S,B}|^2<=V_X. Therefore

    sum_{k>=1} c^(-k) R_k
      <= V_X E[(1+c^(-1))^|B|-1]
      <= V_X [exp(m/c)-1].

The Poisson-binomial generating-function bound uses product_i(1+pi_i/c)<=exp(m/c); it remains valid on the countable lattice by monotone convergence. It proves finiteness at each fixed N,alpha, not uniformity as N grows.

The manuscript explicitly quantifies why the latter does not follow: eventually alpha/lambda_N<=1, so pi_i>=alpha w_i/(2lambda_N) and m>=c alpha N, using W_N comparable to N^3 and lambda_N<=C N^2. The example alpha_N=N^(-1/4) indeed has m>=c N^(3/4). A small single-site probability does not supply a bounded number of observed sites.

The hypothetical response estimate R_k<=A V_X(K alpha)^k for all odd k>=5 would give a geometric sum when K alpha<c. Combined with the stated cubic interval N/lambda_N<=alpha<=alpha_0, it would give the asserted posterior O(alpha^3) upper budget. The text correctly labels this a missing hypothesis, not an output of DS or FB.

## 5. Fixed-scale closure is adequate; scale/degree interchange is not claimed

The stated order is compatible with the original FC experiment:

- Keep source and observation windows finite and N,alpha fixed, then exhaust free outer boxes.
- Remove the positive summable source cutoff by its deterministic l1 tail and projection contraction.
- Couple observation windows to one full independent mask and increase the window.

All mask probabilities and the deterministic covariance-row rule use the original infinite-state covariance. Finite free covariances are bounded above by it, so the rule remains sufficient for finite-volume good-mask estimates. The source second moments are bounded by the original V_X.

Under the coupling, B is finite almost surely and eventually equals its restriction to the window. Projection energies are bounded by V_X. For the response sums the stronger dominating variable V_X[(1+c^(-1))^|B|-1] is integrable at this fixed scale, as just checked. This justifies the claimed passage without any bound on individual optimizer coefficients.

Its expectation grows with m. It cannot justify exchanging the outer spatial-scale limit and the degree tail. The author does not make that exchange. Dependence of coefficients on the geometric mask is allowed; arbitrary dependence on the predicted spin values is not hidden in this closure.

## 6. AB7 and the exact boundary of the first nonlinear layer

For degree three in the unpinned problem, P_<3,B X is exactly the complete linear predictor: constants and even-degree features are orthogonal to the odd target. Its residual is therefore still a signed original spin-linear source. The FC normal-ordering identity gives r_S=kappa_4(Y,sigma_i,sigma_j,sigma_k) for distinct triples.

The finite good-row proof uses the entrywise nonnegative resolvent of C_B=G_B-I to dominate the absolute regression coefficients; it does not assume positivity of G_B^(-1). FC11 then gives a response-square budget proportional to ||C_B F_B||^2. Averaging its exact Bernoulli second moment produces the diagonal variance term

    sum_{k,i} pi_k pi_i(1-pi_i) C_ki^2 F_i^2.

Together with the actual spectral bounds this is exactly the term alpha^2 N/lambda_N in AB7, beside alpha^3. Distinct original triple features do not authorize discarding this repetition after the valid upper contraction has enlarged the sum.

At degree five the previous projection has included arbitrary cubic functions. Its residual is not generally a signed original linear source. The FC coefficient-envelope argument cannot simply be iterated. DS only controls the next Gram inverse; it does not recover the lost source structure or bound the new response vector.

The cited three-leaf star calculation was independently rechecked: A=t(1+t^2)/(1+3t^2), B=-2t^3/(1+3t^2), b=t/(1+2t^2), and A-b=2t^5/[(1+3t^2)(1+2t^2)]. Thus partial_i(g-linear predictor) changes sign between sigma_j sigma_k=+1 and -1 exactly as RJ8 states. This refutes an iteration premise about monotone optimal residuals. It does not refute a Jackson inequality; that posterior is itself exactly cubic.

Likewise, a future retained-law Jackson theorem with all-pinned row bound <=1/2 would not automatically apply to the unchanged full good mask, whose q_0=1-eta/2 is generally larger. A separate retained-to-full transfer would be necessary. Neither a raw-degree tail nor DS by itself supplies the finite macroscopic noisy-test sufficiency condition.

## 7. AB8–AB9: the dimer ordinary-Schur value is exact

For one edge, the zero-field pair law is nu_t(x,y)=(1+txy)/4. It has E x=E y=0, E xy=t, and full support. For a product of m such edges, all-pinned single-site influences are at most t; after pinning one endpoint, the remaining endpoint has no unpinned neighbor. Thus the stated Dobrushin row bound holds. Disjoint edges can be embedded as a finite induced subgraph of the cubic lattice, but this is not the infinite homogeneous critical state.

Put z_j=x_j y_j. The candidate residual R=product_j(z_j-t) satisfies T-R in raw degree <=2m-2. Any raw monomial below degree 2m omits a vertex in some pair. Its factor on that pair is one of 1,x,y, and each is orthogonal to xy-t. Independence across pairs therefore makes R orthogonal to ALL lower-degree monomials, not just to lower symmetric functions.

There is only one raw degree-2m monomial T. Hence its scalar ordinary feature-Gram Schur complement after eliminating every smaller degree is exactly

    ||R||^2 = product_j E(z_j-t)^2 = (1-t^2)^m.

This proves the absence of a degree-independent positive lower constant for all such ordinary top-layer Grams, even in this finite Dobrushin ferromagnet class. It does not show that the DS exponent or constant is optimal. The displayed top degree is even; the argument is a calibration of all-degree coercivity and is not represented as a positive odd-target obstruction in the critical mask experiment.

## 8. AB10–AB11: the same dimers satisfy a uniform Jackson inequality

Use the positive heat-bath operator H=sum_i(I-E_i), where E_i conditions on every coordinate except i. Its quadratic form is exactly sum_i E Var(f|sigma_-i); this fixes the generator sign convention.

For one pair, E[x|y]=ty and E[y|x]=tx. Direct calculation gives

    H(x+y)=(1-t)(x+y),
    H(x-y)=(1+t)(x-y),
    H(xy-t)=2(xy-t).

The four-dimensional pair space has orthogonal raw layers W0=span{1}, W1=span{x,y}, W2=span{xy-t}. Within W1, x+y and x-y are orthogonal eigenvectors. The pair's degree-r layer therefore has H eigenvalues at least (1-t)r.

Product independence makes tensor products of these orthogonal block layers orthogonal. Their total block degree equals the actual raw degree filtration: replacing xy by (xy-t)+t is triangular and never raises degree, while every block-layer generator is a polynomial of its stated degree. These two inclusions identify the filtration, rather than merely providing a subspace of it.

The full H is the sum of commuting pair operators. Every tensor eigenvector of total raw degree k has eigenvalue at least (1-t)k. Therefore H>=(1-t)N_raw as a quadratic-form inequality on the WHOLE function space. For every f,

    E(f,f) >= (1-t) sum_k k ||P_k f||^2
             >= (1-t)(d+1) ||f-P_<=d f||^2,

which proves AB11 uniformly in m. For d>=2m the tail is zero. Low/high cross terms vanish here because this exact product decomposition is invariant under H, a fact proved specifically for the dimer model.

Thus exponential ordinary-Gram degeneration and a useful full Jackson inequality coexist in the same genuine finite ferromagnetic family. The example does not falsify a Jackson theorem and does not purport to be an actual critical-cubic counterexample.

## 9. Why the distinction cannot be dropped in a future application

DS is a statement about Euclidean coefficients of ordinary L2 features after eliminating smaller raw degrees. A Jackson inequality controls the high-degree projection of a whole function by its heat-bath Dirichlet energy. The relevant latter elimination acts on the Dirichlet operator, not on the spin-feature Gram.

For a general low/high orthogonal splitting, minimizing the full energy over the low part yields H_QQ-H_QP H_PP^(-1)H_PQ after constants are removed. A large compressed H_QQ alone does not control this Schur complement. The source memo's two-by-two example has H_QQ=D but the Schur value 2-1/D; its calculation checks the stated logical boundary.

In DS the independent blocks exist only after revealing all exterior spins. Their raw-layer projections depend on those exterior values. Averaging such conditional decompositions does not establish a single global H-invariant raw filtration or the number-form inequality used for AB11. A new estimate is required there; neither the DS coefficient bound nor the dimer tensor calculation supplies it.

The author preserves these distinctions. AB5–AB6 are a correct complete-mask sufficient-budget interface with a still-unestimated quantity R_k for k>=5. AB9–AB11 are a positive calibration and a failure of one degree-independent ordinary-Gram shortcut, not a denial of the desired critical-model tail.

## 10. Final scope decision

No mandatory revision is requested. The manuscript can be retained at the stated frozen identity with the following exact scope:

- adopted actual bounded-degree DS coercivity, paying c^(-k) in each layer;
- an exact original full-mask response-tail inequality with one bad-mask cost and complete forced-mask conditioning;
- a genuine finite dimer model in which exponentially decaying ordinary top Schur values coexist with a uniform full heat-bath Jackson estimate.

The actual uniform higher residual-response estimate, a relevant full Dirichlet/number-form comparison, the retained-to-full transfer where needed, and finite macroscopic-test sufficiency remain open. None of these calculations proves an actual three-dimensional critical counterexample, positive fourth amplitude, fixed-power full scaling limit, or conformal covariance. Frozen OC and FB are not altered or mathematically contradicted by this review.
