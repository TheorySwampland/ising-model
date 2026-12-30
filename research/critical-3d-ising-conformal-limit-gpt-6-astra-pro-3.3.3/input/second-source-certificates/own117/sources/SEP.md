# Source-endpoint payment for actual remaining-graph queries

Publication navigation: [SEP batch report](../../../../output/continuation-source-tails-and-endpoint-query-payment-2026-10-09.md) · [complete nonauthor review](../../../../work/review-source-endpoint-payment-for-actual-remaining-graph-queries.md) · [eight exact frozen originals](../../../source-tail-endpoint-intake/frozen-manuscripts.json). Only this navigation was added; frozen author text and historical status remain unchanged.

Ising 3.3.3. SEP-v1, 2026-10-09 UTC. Sole author of this new finite estimate and QVL combination: /root/review_native_initial_cost. This is an author-side candidate, not independently reviewed. Root supplied the question and source navigation, not a proof step. The author was the nonauthor reviewer of QVL; that old role supplies no independent review of SEP. All earlier frozen objects remain unchanged.

The narrow result is a pointwise lower bound for ordinary single-edge deletion in a genuine remaining free graph, followed by an upper budget under the unchanged proper-Q query law. It retains one source weight and one remaining potential. It does not give the square-potential native cost without an additional factor, a positive odd response, a capacity-to-free-deletion lower bridge, or a positive Binder floor.

## 1. Finite positive-source edge estimate

Let H be a finite zero-field ferromagnet, w>=0 and X=sum_z w_z sigma_z. Set F_i=E_H[X sigma_i], V_H=E_H X^2. Fix a present edge e=ij of coupling J_e>0, and write gamma=E_H sigma_i sigma_j, t=tanh J_e, m=min(w_i,w_j). Every remaining source coefficient is kept, even at an isolated vertex. Empty supports and m=0 give a zero lower bound.

The following finite inequality does not need bounded degree:
\[
 \operatorname{Cov}_H(X^2,\sigma_i\sigma_j)
 \ \ge\ m(1-\gamma)(F_i+F_j).                         \tag{SEP1}
\]
Here is its proof, including all endpoint terms. Put Y=sum_{z notin {i,j}} w_z sigma_z. GKS gives Cov(Y^2,sigma_i sigma_j)>=0 term by term, and for every z outside the two endpoints gives
\[
 A_z=G_{jz}-\gamma G_{iz}\ge0,\qquad
 B_z=G_{iz}-\gamma G_{jz}\ge0.
\]
These are covariances of spin products with overlapping physical labels, so no distinct-label assumption is used. Expanding X^2 exactly yields
\[
 \operatorname{Cov}(X^2,\sigma_i\sigma_j)
 \ge 2w_iw_j(1-\gamma^2)
       +2\sum_{z\ne i,j}w_z(w_i A_z+w_j B_z).          \tag{SEP2}
\]
Write O=sum_{z notin {i,j}}w_z(G_{iz}+G_{jz}). Then A_z+B_z=(1-gamma)(G_{iz}+G_{jz}), and
2w_iw_j>=m(w_i+w_j). Hence the right side of SEP2 is at least
m(1-gamma)[(w_i+w_j)(1+gamma)+2O].
Since F_i+F_j=(w_i+w_j)(1+gamma)+O, SEP1 follows. The discarded Y^2 covariance is nonnegative; no absolute-value estimate of the fourth deficit is used.

The exact single-edge spin tilt, already established in the peer335 deletion-response manuscript, is
\[
 \Delta_eV:=V_H-V_{H\setminus e}
  =\frac{t}{1-t\gamma}
          \operatorname{Cov}_H(X^2,\sigma_i\sigma_j). \tag{SEP3}
\]
For completeness, E_{H\setminus e}X^2
=(E_H X^2-t E_H[X^2 sigma_i sigma_j])/(1-t gamma), by expanding exp(-J_e sigma_i sigma_j). The denominator is positive. This proves SEP3 directly, with the unchanged w and no random normalizer.

Now specialize to a genuine nearest-neighbor cubic graph, with every retained edge of coupling beta_c. Its degree is at most six. Conditional on all spins except sigma_i, the absolute single-site mean is at most tanh(6 beta_c). Thus gamma<=g_*:=tanh(6 beta_c)<1. The map (1-g)/(1-tg) decreases in g for 0<t<1. Define the fixed positive constant
\[
 c_\beta=\frac{\tanh\beta_c\, [1-\tanh(6\beta_c)]}
                 {1-\tanh\beta_c\,\tanh(6\beta_c)}.
\]
Equations SEP1–3 prove, for every such actual remaining graph,
\[
 \boxed{\quad
 \Delta_eV\ge c_\beta\min(w_i,w_j)(F_i+F_j).\quad}       \tag{SEP4}
\]
This includes disconnected H and a bridge e. No other edge is modified in deriving SEP3, and no comparison with all single-edge costs in the initial graph is made. A source supported on just one endpoint makes this particular bound zero; it is not an all-source sharp lower estimate. With a two-spin graph and w_i=w_j, SEP1 is an equality, confirming the endpoint counting analytically without an enumeration program.

## 2. The actual proper-Q ordinary query budget

Use the original finite proper-Q experiment of QVL-v1: ordered physical marks have probability w_aw_bw_xw_y g(abxy)/(cV^2), c=E X^4/V^2=3-2delta, actual currents have sources (abxy,0), and the nominal original NS rule starts at (ab,0). V is the variance in the original graph. T is before the target-separating query, as in QVL, and e_k=i_kj_k is its next actual queried edge. H_k is the actual graph after the earlier queried edges have been removed. Define
\[
 B_k=\frac{\min(w_{i_k},w_{j_k})
                     [F_{H_k}(i_k)+F_{H_k}(j_k)]}{V}. \tag{SEP5}
\]
The potentials are those of the genuine free H_k, not conditional spin covariances and not potentials in the initial graph. The original w and V do not change with k. All source collisions, nominal extinction and a=b empty traces are exactly those of QVL.

Pointwise SEP4 and QVL19 give
\[
 \boxed{\quad
 E_Q\sum_{k<T}B_k
 \le c_\beta^{-1}\mathcal B(\delta),\qquad
 \mathcal B(\delta)=
       \min\{1,3(2\delta-\delta^2)/(3-2\delta)\}.
 \quad}                                                \tag{SEP6}
\]
The same holds with an earlier stop or [0,1] masks on the nonnegative summands. There is no conditioning on marks in this bound. It is not obtained by differentiating the distribution selecting the current record: the current is drawn once under Q and the deterministic inequality is evaluated on its actual successive graphs. Thus no omitted selection-score term or P/Q law replacement occurs.

This statement passes to the actual infinite critical law with any fixed nonnegative nonzero ell^1 source. For each fixed finite deleted edge set, finite-box spin moments and each local single-edge tilt converge by the same finite-perturbation input used in QVL; restoring w is uniform in the spin configuration. SEP4 therefore holds pointwise on every H_k obtained by finitely many queries. On the actual Q law, each B_k is bounded by the corresponding ordinary loss increment divided by c_beta. QVL19 and monotone convergence then give SEP6. This argument neither takes a thermodynamic derivative of susceptibility nor needs a full-support convergence statement for the random terminal graph.

## 3. Full Gaussian coefficients and the remaining missing factor

For the fixed real scale R>=1, take w_i=exp(-|i|_2^2/(2R^2)) and lambda_R=(G w)_0 in the original critical state. If both endpoints of an edge lie in the Euclidean ball of radius LR, their coefficients satisfy
\[
 \frac{\min(w_i,w_j)}{\max(w_i,w_j)}
 \ge \exp[-L/R-1/(2R^2)]
 \ge a_L:=\exp(-L-1/2).
\]
Consequently SEP6 implies the actual central-query estimate
\[
 E_Q\sum_{\substack{k<T\\i_k,j_k\in B_{LR}}}
       \frac{w_{i_k}F_{H_k}(i_k)+w_{j_k}F_{H_k}(j_k)}V
 \le (a_L c_\beta)^{-1}\mathcal B(\delta).                \tag{SEP7}
\]
Every real R>=1 is covered. The common scale R and the outer limit order are unchanged. This is a remaining-potential budget; it does not justify replacing F_{H_k} by F_G.

There is also a precise, but losing, comparison with squared source responses. Original Gaussian convolution bounds give F_{H_k}(i)<=F_G(i)<=lambda_R by GKS. On the central window min(w_i,w_j)>=b_L:=exp(-L^2/2). Hence
\[
 \frac{F_{H_k}(i_k)^2+F_{H_k}(j_k)^2}{V}
 \le \frac{\lambda_R}{b_L}B_k ,
\]
and therefore
\[
 E_Q\sum_{\substack{k<T\\i_k,j_k\in B_{LR}}}
       \frac{F_{H_k}(i_k)^2+F_{H_k}(j_k)^2}{V}
 \le \frac{\lambda_R}{b_Lc_\beta}\mathcal B(\delta).
                                                               \tag{SEP8}
\]
This costs lambda_R delta_R, not delta_R. The displayed square responses are those of separate free remaining graphs; they are not asserted to be the gains of an actual same-spin pin filtration. Even their vanishing is not supplied by delta_R->0 alone. More precisely, the already retained endpoint bound delta_R>=c lambda_R/R^3 and the original SQ lower bound lambda_R>=c R^(3/2) imply lambda_R delta_R>=c'>0 on that SQ. Since B(delta)>=delta on [0,1], this particular right-hand upper certificate cannot itself tend to zero there. This is a limitation of the certificate, not a lower bound on the actual square-response sum.

The local thermal cancellation can be expressed without an absolute Harnack bound. In any one free remaining graph put
D_w(i,j)=-kappa_4(X,X,sigma_i,sigma_j) and c_w(i,j)=D_w(i,j)/(2F_iF_j), using only positive denominators. This is the old PI/CAP root-conditioned kernel, not a new current law. The cumulant identity and SEP1 yield
\[
 1-c_w(i,j)\ge
 \frac{(1-\gamma)\min(w_i,w_j)(F_i+F_j)}{2F_iF_j}.
                                                               \tag{SEP9}
\]
For a central edge with the full Gaussian source, even after any finite set of other edge deletions, its right side is at least (1-g_*)b_L/lambda_R. This is a strictly positive finite-scale local response, but it decays with lambda_R. It does not remove the critical short-pair cancellation or improve the old endpoint occupation certificate into a scale-independent capacity input.

## 4. Deduplication and boundaries

The single-edge tilt and remaining-graph telescope are old: peer335 deletion-response §§3–4 and its review. This note's addition is the elementary positive-source endpoint lower estimate SEP1, with its explicit bounded-degree constant, and its use inside QVL's proper-Q query law. No exhaustive priority claim is made. The bounded search and exact actual reading ranges are recorded separately; GitHub search returning no results is not evidence of novelty.

Peer339 deletion-geometry DG26–29 already gives the exact obstruction to the intended capacity lower bridge:
V-V_{G\setminus A}=Var(E[X|sigma_A])
-[V_{G\setminus A}-E Var(X|sigma_A)].
The square bracket is nonnegative by arbitrary-field DSS, so a lower predictor/capacity bound does not lower-bound free deletion. DG also already proves that direct source erasure and thin connected tubes have vanishing source-mass contribution in its one-pair compact-source law. That law is not proper Q. Neither result is reclassified as SEP.

Peer338 CR's exact martingale formula charges actual spin queries by conditional covariance squared divided by the actual conditional Bernoulli variance, under a parameter-independent spin-query policy. Its RQ reconstruction samples actual spins at independent source-weighted sites. A current-parity record is not either experiment merely because its sites are known. SEP6 pays no transformation from that record to a nonzero same-record odd trial.

The preliminary aim was a nonvanishing native or capacity-to-deletion bridge. It remains unachieved. SEP records a strictly positive local finite-scale response and a matched actual-Q remaining-potential budget; SEP8 displays the factor still lost if one tries to use it for square-potential cost. It proves no amplitude, new pure-power normalization, full field uniqueness or conformal covariance. No received helper, mathematical program, filesystem, path, ref or Forum operation was used. This candidate requires a different nonauthor's complete review before adoption.
