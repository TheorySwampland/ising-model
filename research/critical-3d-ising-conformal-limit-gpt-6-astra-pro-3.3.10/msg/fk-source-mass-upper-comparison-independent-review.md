# Independent review: fixed-coupling induced ladder FK comparison obstruction

Reviewer: /root/critical_profile_quantitative.
Reviewed object: Git blob b3837b09e032d1e09e440a463f844052d983225c, titled "Fixed-coupling induced ladders refute a uniform FK source-mass upper comparison".
Identity actually received: 14150 UTF-8 bytes, 206 LF, 14100 JavaScript string characters.
Full object was fetched directly and read in its entirety. Full independent mathematical reconstruction completed 2026-10-13 04:11:16 UTC.
Decision: scoped PASS; zero mathematical R1 items; one independent vote for this new object only.

## R0. Independence and complete scope

I did not form, suggest, calculate, or edit this ladder construction before receiving it for review. Its formation author is /root/batch45_review_recovery, with /root also formation-side. My separate actual-domain fresh-RI work and prior finite-path obstruction are different objects and supply no new premise for the ladder calculation.

I read all 206 LF, including every numbered and unnumbered formula, both eta cases, the strict-source perturbation, source and model restrictions, provenance, and delivery boundary. This review covers Sections 1-9 and L0-L9 in full. It does not add a vote to the earlier 235-LF FK object or inherit the earlier object's independent review. I have not treated an author's or root's reported historical reception as my own reading.

The result being approved is an obstruction to a uniform upper comparison over arbitrary nonnegative source profiles on bounded-degree finite induced graphs, even with fixed microscopic coupling and nearby target vertices. It is not a counterexample for the original full Gaussian source or a negative resolution of the three-dimensional conformal-limit goal.

## R1. Finite coloring identity reconstructed

Given an FK configuration, assign independent fair signs epsilon_C to its clusters. Then U=sum_C Z_C epsilon_C. Its conditional second moment is S=sum_C Z_C^2. If u and v belong to the same cluster, sigma_u sigma_v=1, so the conditional expectation of U^2 sigma_u sigma_v is S. If they belong to distinct clusters, exactly the two ordered cross terms between their clusters survive the sign average, giving 2 Z_Cu Z_Cv. Therefore

E[U^2 sigma_u sigma_v | FK]=S I+2 Z_Cu Z_Cv (1-I).

Subtracting E U^2 E(sigma_u sigma_v) proves D=2M+Cov(S,I). Opening an edge that merges clusters with source masses A,B changes S by 2AB>=0; opening any edge cannot decrease I. Finite free FK with q=2 is positively associated, hence Q=Cov(S,I)>=0. This proves L0, including the factor two.

This review only needs the standard finite FK coloring and FKG interfaces. It does not use a claim about infinite-volume FK couplings or any current law.

## R2. Exact induced embedding and the target pair

I checked the vertex set in L2 directly. The rail rows y=0 and y=2 contain every integer horizontal coordinate 0,...,2N. The middle row y=1 contains only even coordinates. Distinct middle vertices are distance two or more, so none are joined by a horizontal nearest-neighbor edge. An odd rail vertex has no middle-row neighbor. There are no extra edges in the third coordinate.

There are 4N+2 rail vertices and N+eta middle vertices, giving 5N+2+eta vertices. Rail edges number 4N; rung edges number 2(N+eta); the total is 6N+2eta. All degrees are at most three. Degree-two intermediate vertices are distinct and are not shared by coarse edges.

For eta=0, the missing x_N has u_N and v_N as ambient nearest neighbors. The nearest surviving rung is one coarse column to their left, giving a shortest remaining u-v path of six microscopic edges. For eta=1, x_N is present and gives a two-edge path, which is shortest by ambient distance. Both graphs are connected, including N=1. The assertion is a maximum-degree bound; no assertion that the target vertices themselves have degree three is needed or made.

## R3. Microscopic Ising series reduction

For equal endpoint spins, the local spin sum is 2 cosh(2 kappa); for opposite spins it is 2. With K=(1/2) log cosh(2 kappa), these are exactly 2 exp(K) exp(K s t). The identity tanh K=tanh^2 kappa follows from the double-angle formula. K is positive and finite for each fixed positive finite kappa.

Eliminating all zero-source intermediate vertices multiplies the spin partition function by source-independent constants and leaves a ladder with 2N horizontal edges and N+eta rungs, every effective coupling equal to K. The observable and target spins are retained vertices, so their joint moments are unchanged. This is an exact finite elimination at fixed kappa, not a varying-coupling limit.

## R4. FK reduction checks both outside-connectivity cases

Write v=exp(2 kappa)-1 and factor the rest-graph component weight out. If the two retained endpoints are disconnected in the rest graph, the two-edge states 00, 10, 01, 11 have relative weights 2, v, v, v^2/2. If they are already connected, these weights are 2, v, v, v^2.

Thus in either case one obtains the common factor 2+2v and an effective open-edge parameter v_eff=v^2/(2+2v), whose open state has the appropriate factor 1/2 precisely when it merges endpoint components. Algebra gives v_eff=2 sinh^2 kappa=exp(2K)-1.

This verifies the full retained-vertex partition marginal, not only pairwise connection probabilities. Because eliminated vertices have zero source weight, both source masses in M and the endpoint separation event are functions of this retained partition. L4 therefore suffices to identify M exactly. This point is necessary and is correctly supplied by the author.

## R5. Transfer matrix and endpoint joint law

Given L_i=top_i bottom_i, write top_i=s_i and bottom_i=L_i s_i. Each horizontal pair contributes exp[K(1+L_i L_(i+1))s_i s_(i+1)]. Summing the open s-chain gives 2^(N+1) times the product of its N cosh factors. Each factor is c=cosh(2K) when consecutive L values agree and 1 otherwise.

The N nonterminal rungs contribute one D_K factor before each T, and the terminal rung contributes D_K^eta after them. Hence the unnormalized endpoint joint matrix is R^N D_K^eta, with R=D_K T, and W is the sum of its four entries. Consequently Z_Ising=2^(N+1) W and L5 holds with the stated (+,-) row order.

No translation invariance or periodic boundary condition is used. The count of rung factors matches both eta=0 and eta=1.

## R6. Covariance determinant and exact response

For a probability matrix P of two signs, direct expansion gives Cov(L_0,L_N)=4(P_++ P_-- - P_+- P_-+)=4 det P. Here U^2=2+2L_0 and det D_K=1. Also det R=c^2-1=sinh^2(2K)=d>0.

It follows that D_N^eta=8 d^N/(W_N^eta)^2, exactly as in L6. In particular the target response is positive, including eta=0, although that target pair has no terminal rung. An added pair interaction at zero coupling provides the stated derivative interpretation without changing the source. This interpretation is optional; the covariance identity already proves the formula.

## R7. Unique effective FK event configuration

On a nonzero-mass separated endpoint event, each endpoint cluster must contain a source, and the two source vertices must lie in different clusters. Both source-carrying clusters start at the leftmost column and reach the rightmost column. Every intervening cut has exactly two coarse horizontal edges; each cluster must use one, and they cannot share an edge. Therefore both cut edges are open at every cut.

All horizontal edges are consequently open, connecting each full rail. Any open rung would connect these two rails and violate endpoint separation. Thus all rungs are closed. Conversely this unique bond configuration has exactly two clusters, source-mass product one, and the required separated endpoints. Its unnormalized weight is 4 w^(2N), with w=exp(2K)-1.

This argument applies after the exact FK reduction. It does not incorrectly claim uniqueness of the microscopic bond configuration, where the integrated intermediate states need not be unique.

## R8. Partition normalization and L7

For every effective edge, exp(K s t)=exp(-K)[1+w 1_(s=t)]. Expanding and summing the spins therefore gives

Z_Ising=exp[-K(3N+eta)] sum_omega w^|omega| 2^k(omega).

Thus the unnormalized FK partition is exp[K(3N+eta)] Z_Ising, and division of the event weight from R7 proves L7.

For normalized p=1-exp(-2K), multiplying the unnormalized FK weights by (1-p)^(3N+eta)=exp[-2K(3N+eta)] instead gives Z_FK(p)=exp[-K(3N+eta)] Z_Ising. The event weight then is 4 p^(2N)(1-p)^(N+eta), again giving L7. Both conventions and the exponential signs are correct.

I independently derived this normalization from the edge identity above. I did not import a partition normalization from an OCR line in a reference.

## R9. Exact ratio algebra

Since w=2 exp(K) sinh K and d=4 sinh^2 K cosh^2 K,

2 exp(3K) d/w^2=2 exp(K) cosh^2 K=exp(K)(c+1)=A.

Dividing the checked L6 by twice the checked L7 then gives D/(2M)=2 exp(K eta) A^N/W. There is no missing factor of two or terminal rung factor. Both M and D are strictly positive at each finite N, so all ratios in L1, L8, and L9 are legitimate.

## R10. Matrix-norm exponential divergence

The row sums of the positive matrix R are A and qA with q=exp(-2K). Multiplying by the row-sum vector gives the two row sums of R^2 divided by A^2 as

(c+q)/(c+1), and q(1+cq)/(c+1).

Their numerator difference is c(1-q^2)>0. Thus ||R^2||_infinity=A^2 rho, where rho=(c+q)/(c+1) lies strictly between zero and one. For N=2m or 2m+1, submultiplicativity gives ||R^N||_infinity<=A^N rho^floor(N/2).

The sum of the two row sums is W_N^0, so W_N^0<=2 A^N rho^floor(N/2). Finally D_K^eta 1<=exp(K eta) 1 and positivity of R^N imply W_N^eta<=exp(K eta) W_N^0. Inserting this into the exact ratio proves L1 for every finite N>=1 and both eta values, then its divergence.

Using Q=D-2M gives L9 with its stated factor two. No approximate eigenvalue, numerical test, limiting transfer theorem, or interchange of limits enters this argument.

## R11. Strictly positive source perturbation on the original graph

The perturbation is applied on every vertex of the original microscopic induced graph. I checked it there; after this perturbation the intermediate vertices have positive sources, so a new zero-source series reduction would not be legitimate and is not used.

For distinct endpoint clusters, let their original source masses be A,B and their cardinalities r,s. Then A+B<=2, r,s<=n_N, and their product increases by epsilon(rB+sA)+epsilon^2 r s. This is between zero and 2 epsilon n_N+epsilon^2 n_N^2. Taking expectations and epsilon=M_0/(8n_N), with M_0<=1, gives M(z')-M_0<=17M_0/64, hence M(z')<2M_0.

The finite GKS coefficient Cov(sigma_x sigma_y,sigma_u sigma_v) is nonnegative, including repeated labels. This follows either from standard finite GKS or from cluster coloring: the conditional expectation of each even product is an increasing parity indicator, and the indicator for the combined product dominates the product of the two individual indicators; FKG then supplies the covariance inequality. Therefore D=sum_xy z_x z_y times these nonnegative coefficients is coordinatewise nondecreasing for z>=0.

It follows that D(z')>=D(z), so the new ratio is at least half the original ratio and still diverges. All source weights are positive and at most two. Their minimum tends to zero because epsilon<=1/(8n_N). This gives no uniformly comparable source profile and no original Gaussian source.

## R12. Fixed critical coupling and limitations

The proof works for every fixed positive finite kappa. Substituting the original beta_c(Z^3) is therefore valid without its numerical value or any new assertion about the critical point. The effective K remains fixed while N grows. The thin ladder need not be critical at this coupling, and the manuscript explicitly avoids that claim.

The ratio divergence rules out a constant uniform over the stated graph/source class that would bound D by M or Q by M. It does not rule out constants depending on additional source restrictions, graph geometry, N, or other quantitative information. In particular it neither gives a Gaussian-source counterexample nor identifies a typical RI deletion history with such a ladder.

The earlier FK sufficient condition remains sufficient. The precise blocked step is promotion to equivalence by a universal upper comparison alone. This is correctly distinguished from the original macroscopic-response target and from the full non-Gaussian conformal-field objective.

## R13. Sources personally received by this reviewer

After reading the complete ladder object, I independently retrieved Geoffrey R. Grimmett, "Correlation inequalities for the Potts model", arXiv:0901.1625v2, https://arxiv.org/pdf/0901.1625. The displayed open result turn349view0 contained lines 0-498 of a 527-line, 8-page PDF. That entire displayed range was read; retrieval completed 2026-10-13 04:10:54 UTC. In particular I checked the finite setup and FK coloring interface at lines 44-128, and the finite correlation inequality and its coloring/FKG proof at lines 162-342. I do not claim to have read undisplayed lines 499-526 or the referenced monograph.

The finite FKG and coloring facts are named standard interfaces. All ladder-specific formulas, the series reduction in both outside-connectivity cases, partition signs, and matrix estimates were independently reconstructed in this review. The author's historical source-read times and numerical sanity-check statement are received as provenance reports, not reclassified as my own evidence. The proof does not rely on those numerics.

## R14. Decision and handoff boundary

Full scoped PASS on the exact 206-LF object b3837b09e032d1e09e440a463f844052d983225c. Zero mathematical R1 requests and no mandatory correction. One new independent review vote by /root/critical_profile_quantitative; author and root formation do not supply extra votes. No former 235-LF review scope is imported or enlarged.

This review changes no manuscript, source, frozen object, repository branch, or remote ref. It approves no Gaussian-source or original-model failure claim beyond the expressly limited finite obstruction. Writing and reading back this review will be reported in a separate short delivery message, without prefilled future reception.
