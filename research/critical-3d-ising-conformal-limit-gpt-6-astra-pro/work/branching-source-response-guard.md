# A diffuse fixed-coupling tree source with vanishing all-bond efficiency

Research date: 2026-10-04. Initial remote baseline: `13fb0448ffbdd40e7627c33f506bc4b407d79aae`. This tests the missing local-energy premise in the sparse-bond criterion, not the critical cubic Ising conjecture. The example uses connected finite free trees, maximum degree THREE, one fixed finite coupling, and increasingly diffuse sources. It has a divergent overlap norm and a nondegenerate source/bubble ratio, yet its efficiency tends to zero even when EVERY original bond is selected with the same amplitude. Its source limit is explicitly non-Gaussian, so small bond efficiency is not itself a Gaussianity criterion.

## 1. Exact tree and source

Let T_L be the full rooted binary tree through generation L. Every edge has t=tanh K=9/10. Its 2^L leaves receive the same weight w_L=(2t)^(-L); other vertices receive zero. Set M_L=w_L sum_(|v|=L) sigma_v. The coefficients are fixed at this chosen t when ANY edge derivative is taken. Differentiating the formula for w_L together with K would compute a different quantity.

The finite free Ising law is exactly a fair root sign and independent edge signs with mean t, multiplied along paths. This follows by the bijection from vertex spins to root spin and edge products; the Hamiltonian is the sum of independent edge terms. In particular G_uv=t^(distance(u,v)). Each nonzero coefficient tends to zero, their number grows, and the graph is connected. This is not a single-site source counterexample.

Write q=2t^2>1, z=2t^4>1 and condition initially on root sign +1. The source has mean one. Its moments v_L=E M_L^2, b_L=E M_L^3 and c_L=E M_L^4 obey

\[
 v_{L+1}=v_L/(2t^2)+1/2,\quad
 b_{L+1}=(b_L+3v_L)/(4t^2),\quad
 c_{L+1}=(c_L+4t^2b_L+3v_L^2)/(8t^4),
 \quad v_0=b_0=c_0=1.
 \tag{1}
\]

To verify (1), the next source is (eta_1 X_1+eta_2 X_2)/(2t), where X_1,X_2 are independent copies of the preceding root-plus source and independent eta_i have mean t. Expand powers through degree four. The unconditional second and fourth moments are unchanged by the fair root sign; its odd moments vanish.

Consequently

\[
 v_L=v_*+(1-v_*)q^{-L},\quad v_*={t^2\over2t^2-1}={81\over62},
 \quad b_*={3v_*\over4t^2-1},\quad
 c_*={4t^2 b_*+3v_*^2\over8t^4-1}.
\]

The normalized fourth defect satisfies

\[
 \boxed{\delta_L={3v_L^2-c_L\over2v_L^2}
       \longrightarrow {112437\over148708}>{3\over4}.}
 \tag{2}
\]

On the infinite broadcast construction, the unconditional M_L form a martingale because each vertex has children with conditional sum 2t sigma_v. The bounded v_L gives L2 convergence. Uniform sixth moments follow from the finite Ising pairing bound E M_L^6<=15v_L^3, so fourth moments pass to the limit. The limiting source law is therefore non-Gaussian by (2). This conclusion concerns this tree magnetization, not the prescribed three-dimensional field.

## 2. Exact source potential and every edge response

For a vertex at depth d<=L, the source potential depends on d but not on the final tree depth:

\[
 \boxed{F_d=E[M_L\sigma_v]=t^d v_d,\qquad
 v_d=v_*+(1-v_*)q^{-d}.}
 \tag{3}
\]

Indeed descendants of v contribute (2t)^(-d), while leaves splitting from the ancestral path at depth j<d contribute 2^(-j-1)t^(d-2j). Summing gives (3). Thus 1<=v_d<=v_*.

For an edge from depth d-1 to depth d, split the source into the descendant and complementary parts. Their endpoint expectations in the disconnected graph are U_d=(2t)^(-d) and F_(d-1)-tU_d. The covariance of the two parts across the edge is t times their product. Holding the source weights fixed yields the exact derivative

\[
 \boxed{Q_d=\partial_{K_e}v_L
 =2(1-t^2)(2t)^{-d}\big[F_{d-1}-t(2t)^{-d}\big].}
 \tag{4}
\]

This is nonnegative. The apparent t-dependence in w_L has NOT been differentiated. On a free tree every edge correlation is t, so the exact finite response (2) of `finite-bond-resummation.md` multiplies Q_d by the same factor tanh(a)/(1-t tanh(a)) for a common amplitude a.

## 3. All original edges: small efficiency with nondegenerate ratio

Select every original edge with one fixed 0<a<=K. Observe ALL vertices and set

\[
 A_L=\sum_{d=0}^L2^dF_d^4,\quad
 B_L=\|(t^{2\operatorname{dist}(u,v)})_{u,v\in T_L}\|_{op},
 \quad R_L={A_L\over B_Lv_L^2}.
\]

For L>=2 the maximal weighted incident sum is k=3a. The unresummed efficiency is

\[
 \gamma_L={a\sum_{d=1}^L2^d\max(F_{d-1}^2,F_d^2)Q_d\over3a A_L}.
 \tag{5}
\]

Using F_d<=v_*t^d and (4),

\[
 \sum_{d=1}^L2^d\max(F_{d-1}^2,F_d^2)Q_d
 \le 2(1-t^2)v_*^3\sum_{d=1}^L t^{2d-3}
 \le {2v_*^3\over t}.

a^{-1}\mathcal E_L\le2v_*^3/t,
 \qquad A_L\ge2^LF_L^4=v_L^4 z^L.
\]

Therefore

\[
 \boxed{0\le\gamma_L\le{2v_*^3\over3t}\,z^{-L}
       \longrightarrow0.}
 \tag{6}
\]

The exact finite-response efficiency tends to zero as well: for common a it is precisely gamma_L multiplied by tanh(a)/[a(1-t tanh(a))], a fixed positive finite constant.

To bound the ACTUAL operator norm B_L, let theta=t^2 and let U copy a vertex value to its two children, with value zero at the root. Then ||U||=sqrt(2), U^(L+1)=0. The covariance C_L=(theta^distance) has the exact innovation factorization

\[
 C_L=T D T^T,\qquad
 T=(I-\theta U)^{-1}=\sum_{j=0}^L\theta^jU^j,\qquad
 D=\operatorname{diag}(1,1-\theta^2,\ldots,1-\theta^2).
 \tag{7}
\]

For a direct verification, take the zero-mean root and the edge residual X_v-theta X_parent of a tree sign field with reliability theta. Residuals on distinct edges are uncorrelated, their variances are 1-theta^2, and recursively X=T residual. Thus (7) is an exact covariance identity; it uses no Gaussian assumption. Since D<=I,

\[
 B_L\le\left(\sum_{j=0}^L(\sqrt2t^2)^j\right)^2
       <{z^{L+1}\over(\sqrt2t^2-1)^2}.
\]

Combining with A_L>=v_L^4 z^L proves

\[
 \boxed{\liminf_{L\to\infty} R_L
 \ge{v_*^2(\sqrt2t^2-1)^2\over2t^4}
 >{4489\over192200}>{1\over50}.}
 \tag{8}
\]

The rational lower bound uses sqrt(2)>7/5. B_L really diverges: its leaf principal submatrix has constant row sum 1+(1/2)sum_(j=1)^L z^j. Its top eigenvalue is that row sum and is a lower bound on B_L.

Equations (2), (6), (8) give a fixed-degree, fixed-coupling diffuse-source example with B_L->infinity, nondegenerate R_L and vanishing gamma_L, for ALL original edges rather than an artificially selected sparse subset. It invalidates a general implication Rsrc>=r0 => gamma>=gamma0 based only on those hypotheses. It does not refute the additional hypothesis gamma>=gamma0 on the specific critical cubic model.

## 4. A localized profile with an exact source-ratio limit

For a sharper numerical illustration only, select the bottom-generation edges and observe their parents and leaves. This is a different admissible profile. Put l_L=F_L, p_L=F_(L-1), n=2^(L-1). Then

\[
 A_L^{bottom}=n(p_L^4+2l_L^4),\quad k=2a,\quad
 \gamma_L^{bottom}={\max(p_L^2,l_L^2)Q_L\over p_L^4+2l_L^4}.
\]

Keep the maximum at finite depth; p_L>=l_L holds eventually (for t=9/10, from L=2), but not at L=1. Let H_L=1+(1/2)sum_(j=1)^(L-1) z^j. Rooted-tree symmetry and strict positivity imply the Perron eigenvector of the bottom overlap covariance is constant on each of its two levels. Its norm is the larger eigenvalue of the symmetric two-level quotient

\[
 H_L\begin{pmatrix}1&\sqrt2t^2\\\sqrt2t^2&2t^4\end{pmatrix}
 +\begin{pmatrix}0&0\\0&1-t^4\end{pmatrix}.
 \tag{9}
\]

The row sums before symmetrizing are H_L, 2t^2H_L, t^2H_L and 1-t^4+2t^4H_L. The rank-one part of (9) has norm (1+2t^4)H_L, so B_bottom lies between that and that plus 1-t^4. Consequently

\[
 \boxed{R_L^{bottom}\longrightarrow
 {2t^4-1\over(2t^2-1)^2}={1561\over1922}>{4\over5},}
\]

\[
 \gamma_L^{bottom}\sim
 {2t(1-t^2)\over v_*(1+2t^4)}(2t^2)^{-L}\longrightarrow0.
 \tag{10}
\]

The all-edge result in Section 3 is primary; (9)--(10) supply an exactly solvable localized profile and an independent check of the original bubble normalization.

## 5. What this does and does not exclude

These trees have exponential volume growth and leaf-supported sources. They are not the homogeneous nearest-neighbor critical model on Z^3 with a fixed macroscopic smooth source; the increasing full binary trees cannot preserve unit graph edges as subgraphs of Z^3 at all depths because lattice balls have only polynomial volume. In particular this is neither a critical counterexample nor an exclusion of a Gaussian candidate branch.

The source is uniformly spread among exponentially many leaves and every physical edge has the same finite coupling, so one-site concentration, growing degree, strong-coupling limits and selective omission of all useful edges do not explain Section 3. Additional lattice/source geometry must be used if the local-energy route is to produce a positive critical efficiency. The resummation is bounded-factor comparable to the first response, so it cannot repair this guard by itself.

No assertion is made that EVERY choice of edge subset or amplitude on this tree has vanishing optimized efficiency. The explicitly stated all-edge and bottom-edge profiles do. The source defect stays positive despite their vanishing efficiency; hence efficiency is only a sufficient route in the proved lower criterion, not a characterization of Gaussianity.

## Verification

A separate exact conditional leaf-sum histogram through depth six reproduces the moments in (1); direct spin enumeration on depths one and two verifies all-level source potentials, bottom-level covariance quotient rows and every edge derivative. Rank-one bounds, recursive moments and the limits are verified by Fraction arithmetic, with no rounded eigenvalue test. The all-L conclusions follow from the analytic formulas and the innovation norm bound. The accompanying general checker separately verifies finite-bond response and sparse-current certificates. No independent-agent, proof-assistant or literature-wide novelty certification is claimed.
