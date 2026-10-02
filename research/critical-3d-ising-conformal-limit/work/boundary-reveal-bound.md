# Boundary reveal bound

Written 2026-10-02. Sequential single-spin revelation gives an exact upper bound for prediction from an entire observed set in a ferromagnetic Ising model. The bound retains the free covariance on the graph left after deleting the previously observed vertices. A simpler full-space consequence removes the boundary covariance row sum from an earlier majorant, but it still does not prove conditional concentration along a hypothetical white tangent.

An exact three-spin example also shows that arbitrary external fields can increase the variance of prediction from a two-spin set. Thus the single-spin comparison used here cannot be replaced by an unproved comparison for a whole face. Neither result resolves the scaling-limit problem in [the entry](../ENTRY.md).

The later [reflected-current screen theorem](reflected-current-screen.md#white-sequence-consequence) proves conditional white-law concentration along a hypothetical white tangent, given the entire cube exterior, for fixed compactly supported bulk probes a positive macroscopic distance inside the cube. It uses reflection and current screening. This does not prove vanishing of the accumulated remainder in the [ordered reveal decomposition](ordered-reveal-decomposition.md), or of the marked FK boundary mass. Absolute flux contraction and white-endpoint exclusion also remain open; the reveal bounds below retain their stated scope.

## Ordered reveal

Let \(V\) be a finite graph with nonnegative finite Ising couplings. Allow arbitrary finite external fields \(h\), and write \(\mathbb E_h\) for its expectation. Let

\[
B=\{b_1,\ldots,b_m\},\qquad
S_j=\{b_1,\ldots,b_j\},\qquad S_0=\varnothing,
\qquad M=\sum_{x\in V}w_x\sigma_x,
\quad w_x\ge0.
\tag{1}
\]

The ordering is deterministic. Denote by \(G^0_{V\setminus S}\) the zero-field free two-point function on the induced graph after removing \(S\), and put

\[
T_j=\sum_{x\notin S_{j-1}}
w_xG^0_{V\setminus S_{j-1}}(x,b_j).
\tag{2}
\]

Then

\[
\boxed{
\begin{aligned}
\operatorname{Var}_h\bigl(\mathbb E_h[M\mid\sigma_B]\bigr)
&\le\sum_{j=1}^m
T_j^2\,\mathbb E_h\operatorname{Var}_h
(\sigma_{b_j}\mid\sigma_{S_{j-1}})\\
&\le\sum_{j=1}^mT_j^2
\le\sum_{b\in B}\left(\sum_{x\in V}w_xG^0_V(x,b)\right)^2.
\end{aligned}
}
\tag{3}
\]

The last step uses GKS domain monotonicity for the zero-field comparison measures. It makes no comparison between the actual field-dependent predictor variance and its zero-field counterpart.

To prove the first step, let \(\mathcal F_j=\sigma(\sigma_x:x\in S_j)\) and \(M_j=\mathbb E_h[M\mid\mathcal F_j]\). Given \(\mathcal F_{j-1}\), the conditional law of the remaining spins is an Ising model on \(V\setminus S_{j-1}\) with its unchanged internal couplings and an arbitrary background field. Already observed terms in \(M\) are constants. Define the conditional slope

\[
a_j=\frac12\left(
\mathbb E_h[M\mid\mathcal F_{j-1},\sigma_{b_j}=1]
-\mathbb E_h[M\mid\mathcal F_{j-1},\sigma_{b_j}=-1]
\right).
\tag{4}
\]

FKG gives \(a_j\ge0\). Apply [Ding–Song–Sun, Theorem 1.1](https://arxiv.org/html/2107.09243v3#S1) to the remaining graph, with the actual fields as background and the varying field equal to \(\pm\infty\) at \(b_j\). Its zero-background comparison has

\[
\mathbb E_0[\sigma_x\mid\sigma_{b_j}=\pm1]
=\pm G^0_{V\setminus S_{j-1}}(x,b_j).
\]

The theorem therefore gives \(a_j\le T_j\). The statement includes \(x=b_j\), where the comparison covariance is one. The precise primary source is [archived](../input/arxiv/2107.09243v3/metadata.json); this use concerns the source theorem's boundary-influence comparison, not only its truncated-covariance corollary.

Since a function of a binary variable is affine, one has exactly

\[
M_j-M_{j-1}
=a_j\left(\sigma_{b_j}
-\mathbb E_h[\sigma_{b_j}\mid\mathcal F_{j-1}]\right).
\tag{5}
\]

Orthogonality of the Doob martingale increments proves

\[
\operatorname{Var}_h(M_m)
=\sum_{j=1}^m\mathbb E_h\left[
a_j^2\operatorname{Var}_h(\sigma_{b_j}\mid\mathcal F_{j-1})
\right],
\tag{6}
\]

and \(0\le a_j\le T_j\) proves (3). The conditional-variance factor is at most one. At zero field its expectation is also exactly

\[
\mathbb E_0\operatorname{Var}_0(\sigma_{b_j}\mid\mathcal F_{j-1})
=1-\operatorname{Var}_0
\bigl(\mathbb E_0[\sigma_{b_j}\mid\mathcal F_{j-1}]\bigr).
\tag{7}
\]

The order can be chosen to improve the deleted-graph bound. Each ordering separately proves (3); no adaptive ordering or independence of the observed spins is assumed.

## Nonlinear observable

Let \(X_r=\sum_x f_{r,x}\sigma_x\), \(1\le r\le q\), with real coefficients. Suppose a function \(H:\mathbb R^q\to\mathbb R\) satisfies

\[
|H(u)-H(v)|\le\sum_{r=1}^q L_r|u_r-v_r|,
\qquad L_r\ge0.
\tag{8}
\]

Define the nonnegative envelope \(w_x=\sum_rL_r|f_{r,x}|\), and use this envelope in (2). Then every upper bound in (3) holds with \(M\) replaced by \(H(X_1,\ldots,X_q)\).

Indeed, condition on the previously revealed spins. The laws with \(\sigma_{b_j}=1\) and \(-1\) admit a monotone coupling \(\sigma^+\ge\sigma^-\), by ferromagnetism. Under this coupling,

\[
|H(X(\sigma^+))-H(X(\sigma^-))|
\le\sum_{x\notin S_{j-1}}w_x(\sigma_x^+-\sigma_x^-).
\tag{9}
\]

Taking expectations and applying the same Ding–Song–Sun comparison bounds the absolute value of the new conditional slope by \(T_j\). Its sign need not be positive, but (5)–(6) and the squared bound still apply. On a finite graph every observable in this argument is bounded on the set of possible spin configurations; a separate boundedness assumption on \(H\) is unnecessary.

## Independent random observation

Let \(U\subseteq B\) be a random set independent of the spin configuration, and put \(\rho_b=\mathbb P(b\in U)\). The inclusion indicators need not be independent of each other. In the joint mask-spin probability space, observing the set itself as well as its revealed spins gives

\[
\boxed{
\operatorname{Var}_h\bigl(
\mathbb E_h[M\mid U,\sigma_U]\bigr)
\le\sum_{b\in B}\rho_b
\left(\sum_xw_xG^0_V(x,b)\right)^2.
}
\tag{9a}
\]

Here the conditional expectation includes the independent mask. To prove the bound, condition on \(U\), apply the last bound in (3) to that deterministic observed set, and average. Mask independence gives \(\mathbb E_h[M\mid U]=\mathbb E_hM\), so total variance produces no additional between-mask term. The same proof applies to \(H(X_1,\ldots,X_q)\) with the envelope in (8)–(9). In particular, Bernoulli sampling of a candidate set with density \(p\) multiplies the full candidate-set majorant by \(p\).

## Critical boundary consequence

Return to the exact critical infinite-volume free state. Let \(B\) be finite and all spin sums have finite support. Apply (3) in increasing free boxes. Their finite-spin marginals converge, and their conditional probabilities for the fixed finite observed set remain strictly positive by the finite-energy bound. Hence the predictor variance and the conditional-variance factors converge. For each fixed deleted set, GKS free exhaustion also gives the zero-field covariance on \(\mathbb Z^3\setminus S\). Thus (3), including its ordered deleted-graph version, passes to this infinite state.

Take a fixed cube, its lattice approximation \(D_N\), and its external vertex boundary \(B_N\). Let the finitely many tests \(f_r\) be bounded and supported a fixed positive macroscopic distance inside the cube. Write

\[
\chi_N=\sum_{|z|_\infty\le N}G(z),\qquad
b_N=(N^3\chi_N)^{-1/2},\qquad
X_N(f_r)=b_N\sum_xf_r(x/N)\sigma_x,
\qquad q(n)=G(ne_1).
\tag{10}
\]

For \(H\) satisfying (8), the envelope is \(w_{N,x}=b_N\sum_rL_r|f_r(x/N)|\). There are \(O(N^3)\) bulk sites and \(O(N^2)\) boundary sites. MMS and the positive separation give \(G(x-z)\le q(\lfloor cN\rfloor)\) for some fixed \(c>0\), all relevant bulk \(x\), and all \(z\in B_N\). The final bound in (3) therefore yields

\[
\boxed{
\operatorname{Var}\!\left(
\mathbb E[H(X_N(f_1),\ldots,X_N(f_q))\mid\sigma_{B_N}]
\right)
\le C\frac{N^5q(\lfloor cN\rfloor)^2}{\chi_N}.
}
\tag{11}
\]

The nearest-neighbor spatial Markov property permits replacing \(\sigma_{B_N}\) on the left by the entire exterior \(\sigma_{D_N^c}\). This is a bound on the actual closed-boundary predictor. Its constant depends on the fixed cube, tests, and Lipschitz constants.

The earlier [free-domain response bound](white-tangent-domain-transfer.md#an-explicit-closed-boundary-criterion) has different information: it retains actual free-cube response coefficients and combines them using the full boundary covariance. Replacing those coefficients by full-space covariances gives the numerical majorant \(C N^5H_Nq(\lfloor cN\rfloor)^2/\chi_N\), with \(H_N=\sum_{r=0}^N(r+2)q(r)\). Equation (11) removes \(H_N\) from that full-space majorant. It does not dominate the original free-domain response functional, whose retained boundary decay may be stronger. The graph in (2) is the ambient graph with earlier observed vertices deleted, not simply the free interior cube.

Under a white covariance tangent, the established [uniform separated-point estimate](white-tangent-domain-transfer.md#vanishing-image-loss-along-a-white-tangent) gives

\[
\varepsilon_N:=\frac{N^3q(\lfloor cN\rfloor)}{\chi_N}\longrightarrow0.
\]

The numerical factor in (11) is exactly

\[
\frac{N^5q(\lfloor cN\rfloor)^2}{\chi_N}
=\frac{\chi_N}{N}\varepsilon_N^2.
\tag{12}
\]

The [strict susceptibility growth](annular-growth-refinement.md) gives \(\chi_N/N\to\infty\). White convergence supplies no rate here that makes the product vanish. Thus (11) gives conditional concentration if the stronger rate in (12) tends to zero, but it does not prove that rate or exclude a white tangent.

For comparison, under the two-sided Coulomb law \(G(x)\asymp(1+|x|)^{-1}\), one has \(\chi_N\asymp N^2\) and \(q(\lfloor cN\rfloor)\asymp N^{-1}\), so the same numerical factor is of order \(N\). More generally, whenever \(q(\lfloor cN\rfloor)\asymp\chi_N/N^3\), it is of order \(\chi_N/N\). These are statements about the majorant, not lower bounds on the actual predictor. The elementary upper bound by the unconditional variance remains available when (11) is large.

## Sparse plane patch

There is a useful consequence for a sampled finite plane patch. Suppose, along the sequence considered, that the susceptibility-normalized separated covariance has the locally uniform Coulomb limit

\[
\frac{N^3}{\chi_N}G(x_N-y_N)
\longrightarrow\frac{\kappa}{|x-y|},\qquad \kappa>0,
\tag{12a}
\]

uniformly when \(x_N/N,y_N/N\) range over fixed compact sets separated by a positive distance. Fix finitely many bounded bulk tests supported in a compact subset of \(\{x_1>0\}\), at positive distance from \(P=\{x_1=0\}\). Let \(B_{N,R}=P\cap[-RN,RN]^3\cap\mathbb Z^3\), for fixed \(R<\infty\), and let \(U_{N,R}\) sample each site of this patch independently with probability \(p_N\), independently of the spins.

The uniform upper bound in (12a) gives

\[
\sum_xw_{N,x}G(x-z)
\le C_R b_N\chi_N,
\qquad z\in B_{N,R}.
\]

Since \(|B_{N,R}|=O_R(N^2)\), (9a) and \(b_N^2=(N^3\chi_N)^{-1}\) imply

\[
\boxed{
\operatorname{Var}\!\left(
\mathbb E[H(X_N(f_1),\ldots,X_N(f_q))
\mid U_{N,R},\sigma_{U_{N,R}}]
\right)
\le C_R\frac{p_N\chi_N}{N}.
}
\tag{12b}
\]

Thus \(p_N\chi_N/N\to0\) makes the sampled-patch predictor converge to its unconditional expectation in \(L^2\), for every fixed \(R\) and every \(H\) satisfying (8). This low-density conclusion uses no Gaussian identification of the bulk field beyond the stated covariance upper bound. It does not cover the entire infinite sampled plane: the constant depends on the fixed patch, and no uniform tail estimate is asserted here.

The complementary [Coulomb plane-trace result](coulomb-plane-trace.md#sparse-plane-observation) proves recovery of the full half-space predictor from the sampled entire plane when \(p_N\chi_N/N\to\infty\). The two results exhibit the same density scale but concern different observation sets. They do not establish a necessary or sharp threshold for the entire plane. For a nonzero nonnegative compact bulk test, the limiting Coulomb potential on that plane decays as a positive constant times \(|z|^{-1}\); its square has a logarithmically divergent plane integral. Consequently the fixed-patch bound (12b) cannot be summed to infinity using this estimate alone.

## A failed comparison for a whole observed set

The preceding proof applies the Ding–Song–Sun comparison one observed spin at a time. It is tempting instead to dominate the predictor variance of an entire face, in the arbitrary fields produced by earlier conditioning, by that face's zero-field predictor variance. That proposed general inequality is false, even on a three-spin ferromagnetic tree.

Take a central spin \(X\) and two leaves \(A,B\), with law proportional to

\[
\exp\bigl[J X(A+B)+h_X X+h_AA+h_BB\bigr],
\quad
J=\log4,\quad h_X=-\log2,\quad h_A=h_B=\tfrac12\log2.
\tag{13}
\]

Let \(P_h=\operatorname{Var}_h(\mathbb E_h[X\mid A,B])\). The following integer weights are proportional to the marginal probabilities of the four leaf patterns:

| \((A,B)\) | Weight | \(\mathbb E_h[X\mid A,B]\) |
| --- | ---: | ---: |
| \((1,1)\) | \(1040\) | \(63/65\) |
| \((1,-1)\) | \(160\) | \(-3/5\) |
| \((-1,1)\) | \(160\) | \(-3/5\) |
| \((-1,-1)\) | \(1025\) | \(-1023/1025\) |

To verify the table directly, assign each agreeing central-leaf edge weight \(16\) and each disagreeing edge weight one. Give the central spin weight one when plus and four when minus, and each leaf weight two when plus and one when minus. These factors have exactly the interaction and field ratios in (13); summing over the central spin gives the table. Its total weight is \(2385\), and \(\mathbb E_hX=-23/265\). Computing the centered predictor variance gives

\[
P_h=\frac{164410944}{187149625}.
\tag{14}
\]

On the same star with all fields zero, put \(t=\tanh J=15/17\). The two leaves have covariance \(t^2\), and their conditional prediction of the center is \(t(A+B)/(1+t^2)\). Consequently

\[
P_0=\frac{2t^2}{1+t^2}=\frac{225}{257},
\qquad
\boxed{P_h-P_0=\frac{144946983}{48097453625}>0.}
\tag{15}
\]

The [exact enumeration check](boundary-reveal-check.py) independently sums the eight spin configurations using rational arithmetic and verifies the table, centering, and both predictor variances. It runs with `uv run --no-project python research/critical-3d-ising-conformal-limit/work/boundary-reveal-check.py` from the repository root.

This example has arbitrary fields and a coupling different from the fixed three-dimensional critical coupling. It refutes the general field-comparison step, not a statement specialized to the actual critical lattice geometry. It also does not refute zero-field subadditivity of prediction from two observed sets. No such multi-set inequality is proved in this note. Single-spin field comparison remains valid and is exactly what makes (3) possible.

## FK marked mass versus prediction

The reveal bound also separates actual spin prediction from the stronger [FK marked-mass upper bound](fk-boundary-prediction.md#finite-volume-identity-and-bound). Take a zero-field star with central spin \(\sigma_0\) and \(n\) leaves, all edge couplings \(J=\operatorname{arctanh}t\), where \(0<t<1\). Observe all leaves, and let \(M=\sigma_0\). Every center-leaf covariance equals \(t\), so (3) gives

\[
P_n:=\operatorname{Var}\bigl(\mathbb E[\sigma_0\mid\text{all leaves}]\bigr)
\le nt^2.
\tag{16}
\]

The free FK law on a tree has independent edges, each open with probability \(t\): with the usual parameter \(p=1-e^{-2J}\), its open probability is \(p/[2(1-p)+p]=t\). Since only the central spin carries mass, the marked squared-mass functional is exactly

\[
\mathcal A_n
=\mathbb P_{\rm FK}(\text{the central cluster meets a leaf})
=1-(1-t)^n.
\tag{17}
\]

Choose \(t=n^{-3/4}\) for \(n\ge2\). Then \(P_n\le n^{-1/2}\to0\), whereas \(\mathcal A_n\ge1-e^{-n^{1/4}}\to1\). Therefore no bound \(\mathcal A\le F(P)\), with a dimension-free modulus satisfying \(F(\varepsilon)\to0\) as \(\varepsilon\downarrow0\), holds for all zero-field ferromagnetic Ising graphs. Small spin prediction alone does not force small marked FK mass in that class.

This auxiliary sequence has unbounded central degree and a changing coupling. It gives no counterexample on the fixed three-dimensional nearest-neighbor lattice and does not settle what its reflection geometry can add. It specifically limits an abstract attempt to convert the existing small half-space predictor into the stronger marked-mass estimate before joining several faces.

## Review

The complete written note passed independent review by the route coordinator on 2026-10-02. The review checked the ordered deleted-graph bound, the nonlinear Lipschitz envelope coupling, the total-variance identity for spin-independent masks, free-box exhaustion, the white-sequence numerical-factor limitation, and the fixed-patch scope and normalization of the sparse Coulomb estimate. The reviewer also checked directly that the archived Ding–Song–Sun theorem permits the \(\pm\infty\) single-site perturbation against a finite background. The field counterexample was found by a separate agent and independently derived before writing; the coordinator verified its weights and centered variances and reran the exact eight-state checker successfully. The final FK-star separation was independently derived by a theory reviewer and checked by the coordinator, including the tree edge probability and covariance used in (16)–(17). No zero-field multi-set subadditivity result is claimed.
