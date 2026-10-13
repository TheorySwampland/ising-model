# Fixed-coupling induced ladders refute a uniform FK source-mass upper comparison

Unit: Ising 3.3.10.
Formation author: /root/batch45_review_recovery.
Root received the initially derived formulas and then checked the main algebra; root is also formation-side, with 0 independent review votes.
Date: 2026-10-13 UTC. This is a separate new object. It does not alter the 235 LF FK formation object b2c622d1e79aea99d9bba0de6cdd5711541802cc or the independent review of that object.

## 1. Statement and exact scope

For a finite zero-field ferromagnetic Ising graph H with nonnegative observable weights z, write
\[
 U=\sum_xz_x\sigma_x,\quad
 D_H(u,v)=\operatorname{Cov}_H(U^2,\sigma_u\sigma_v),\quad
 M_H(u,v)=\phi_H[Z_{C_u}Z_{C_v}\mathbf1_{\{u\not\leftrightarrow v\}}],
\]
where φ is the free FK q=2 law, \(Z_C=\sum_{x\in C}z_x\), \(S=\sum_CZ_C^2\), and \(I=\mathbf1_{\{u\leftrightarrow v\}}\). The previously formed finite coloring identity is
\[
 D_H(u,v)=2M_H(u,v)+Q_H(u,v),\qquad Q_H=\operatorname{Cov}_\phi(S,I)\ge0. \tag{L0}
\]
The identity follows by conditioning on cluster signs; positivity follows from FKG and monotonicity of S and I.

Fix ANY microscopic coupling κ>0. There are finite induced subgraphs \(H_N^\eta\) of \(\mathbb Z^2\subset\mathbb Z^3\), maximum degree at most 3, and nonnegative source profiles supported at two vertices, such that
\[
 \frac{D_{H_N^\eta}(u_N,v_N)}{2M_{H_N^\eta}(u_N,v_N)}
 \ge \rho^{-\lfloor N/2\rfloor}\longrightarrow\infty,\qquad 0<\rho<1. \tag{L1}
\]
The parameter η is either 0 or 1. If η=0, u and v are two neighbors of a removed site x and have ambient lattice distance 2. If η=1, x is present and their graph distance is also exactly 2. All present microscopic edges have the same fixed coupling κ.

Thus there is no constant depending only on this fixed coupling and the degree bound which bounds Q by M, or D by M, uniformly over the stated arbitrary nonnegative-source class. The conclusion also admits strictly positive source weights at every vertex by a small N-dependent perturbation, proved in Section 8.

This does NOT refute a statement restricted to the original Gaussian full source, a prescribed macroscopic source profile, a uniform lower bound on all source weights relative to their maximum, or extra source/geometry conditions. No such stronger source class is claimed to be covered. No macroscopic critical BFS budget is established.

## 2. Actual induced coordinates and the deleted-center version

Take N≥1 and η∈{0,1}. In \(\mathbb Z^3\), with the third coordinate always 0, use
\[
 V_N^\eta
 =\{(j,0,0),(j,2,0):j=0,1,\ldots,2N\}
 \cup\{(2i,1,0):i=0,1,\ldots,N-1+\eta\}. \tag{L2}
\]
Let H be the INDUCED nearest-neighbor graph on this vertex set. Its two horizontal rails contain every integer point from 0 to 2N. Its vertical rung midpoints occur only at even horizontal coordinates. Therefore no two rung midpoints are adjacent, and there are no unintended middle-row horizontal edges. Every present rung consists of exactly two edges. Every coarse horizontal edge between consecutive even-coordinate rail vertices also consists of exactly two edges. Rail vertices have degree at most 3, and all added intermediate vertices have degree 2; the terminal rail vertices have smaller degree when the last rung is absent.

Set
\[
 a=(0,0,0),\quad b=(0,2,0),\quad
 u_N=(2N,0,0),\quad v_N=(2N,2,0),\quad x_N=(2N,1,0).
\]
For η=0, x is absent and u,v are its nearest neighbors in the original lattice. For η=1, x is present, giving a two-edge u-x-v path, hence graph distance exactly 2. Both graphs are connected. Their vertex counts are \(5N+2+\eta\) and their edge counts are \(6N+2\eta\).

Put z_a=z_b=1 and every other z=0, so U=σ_a+σ_b. This profile is nonnegative and independent of any FK configuration. All formulas concern fresh finite laws on the displayed induced graphs.

## 3. Exact two-edge series reduction in both representations

Integrate out any degree-2 intermediate spin with endpoints s,t∈{±1}. The local factor is
\[
 \sum_{\xi=\pm1}e^{\kappa s\xi+\kappa\xi t}
 =2\cosh(\kappa(s+t))=2e^K e^{Kst},
 \qquad K=\frac12\log\cosh(2\kappa)
        =\operatorname{arctanh}(\tanh^2\kappa)>0. \tag{L3}
\]
All intermediate vertices are distinct and have no other incident edges, so the factors can be eliminated successively. The common factors cancel in the law of the retained coarse spins. Their exact marginal is the zero-field Ising model on a two-rail ladder with N horizontal steps, N+η rungs, and uniform coupling K.

For the FK reduction use unnormalized weights \(v^{|\omega|}2^{k(\omega)}\), where \(v=e^{2\kappa}-1\). A two-edge path through an intermediate vertex m can be replaced by an effective edge. If neither path edge is open, m supplies a factor 2; if exactly one is open, there are two possibilities with weight v each; if both are open, the endpoints are connected with weight \(v^2\). Factoring out \(2+2v\) gives the effective edge weight
\[
 v_{\rm eff}=\frac{v^2}{2+2v}
 =2\sinh^2\kappa=e^{2K}-1. \tag{L4}
\]
This argument is valid whether the two endpoints are already connected through the rest of the graph: in that case the effective open edge does not change component count; otherwise it merges two endpoint components. The local factorization respects both cases and the marginal partition of all retained vertices.

Since the eliminated vertices have source weight zero, the event and source masses defining M depend only on this retained-vertex partition. Hence D and M for the original induced graph are exactly D and M on the effective ladder. L4 is a terminal-connectivity identity, not an inference from matching two-point functions alone.

## 4. Effective Ising partition function and the response

Index coarse columns by i=0,...,N and set
\[
 L_i=\sigma_{i,\mathrm{top}}\sigma_{i,\mathrm{bottom}}.
\]
There is a rung interaction K L_i at i=0,...,N−1 and an additional terminal interaction K L_N only if η=1. Horizontal edges have coupling K. Given the L_i, write the top spin as s_i, so the bottom spin is L_i s_i. Summing the s_i along this open one-dimensional chain gives
\[
 2^{N+1}\prod_{i=0}^{N-1}\cosh[K(1+L_iL_{i+1})].
\]
Define
\[
 a_K=e^K,\quad b_K=e^{-K},\quad c=\cosh(2K),\quad
 D_K=\begin{pmatrix}a_K&0\\0&b_K\end{pmatrix},\quad
 T=\begin{pmatrix}c&1\\1&c\end{pmatrix},\quad
 R=D_KT,\quad W_N^\eta=\mathbf1^\mathsf T R^N D_K^\eta\mathbf1.
\]
The exact effective spin partition function and endpoint joint law are
\[
 Z_{\rm Ising}=2^{N+1}W_N^\eta,\qquad
 {\mathbb P}(L_0=s,L_N=t)=\frac{(R^ND_K^\eta)_{s,t}}{W_N^\eta}. \tag{L5}
\]
Here row/column order is (+1,−1). There is no translation-invariance step.

For any joint probability matrix P of two ±1 variables, their covariance is 4 det P. Since \(U^2=2+2L_0\), \(\det D_K=1\), and
\[
 d:=\det R=c^2-1=\sinh^2(2K)>0,
\]
we obtain the exact response
\[
 D_N^\eta=\operatorname{Cov}(U^2,L_N)
 =\frac{8d^N}{(W_N^\eta)^2}>0. \tag{L6}
\]
For η=0 the target pair has no effective rung, but its pair covariance is still well defined; it is the derivative when a zero-strength terminal rung is added. No derivative of the source profile is involved.

## 5. The FK source-mass event has exactly one coarse bond configuration

Let \(w=e^{2K}-1\) be the effective FK edge weight. With only a,b carrying source, a nonzero \(Z_{C_u}Z_{C_v}\mathbf1_{\{u\not\leftrightarrow v\}}\) requires each of the two distinct endpoint clusters to contain exactly one source. Thus two disjoint source-carrying clusters must both cross every horizontal cut of the ladder.

Each cut between coarse columns i and i+1 has only two edges. Both must be open: each of the two clusters requires a crossing edge, and they cannot share one. Therefore every one of the 2N horizontal edges is open. These open edges connect each full rail. Any open rung would then merge the two endpoint clusters, so all N+η rungs must be closed. Conversely this bond configuration has the required event and source-mass product 1. It has exactly two clusters.

Using unnormalized FK weights, the partition function is
\[
 {\cal Z}_{\rm FK}(w)=e^{K(3N+\eta)}Z_{\rm Ising}.
\]
Indeed \(e^{Kst}=e^{-K}[1+w\mathbf1_{\{s=t\}}]\) on every coarse edge. Thus
\[
 M_N^\eta
 =\frac{4w^{2N}}
 {e^{K(3N+\eta)}\,2^{N+1}W_N^\eta}>0. \tag{L7}
\]
For clarity, the NORMALIZED-p FK partition function instead satisfies \(Z_{\rm FK}(p)=e^{-K(3N+\eta)}Z_{\rm Ising}\), with \(p=1-e^{-2K}\). Its event weight is \(4p^{2N}(1-p)^{N+\eta}\). It gives exactly L7. Mixing these two partition conventions would reverse an exponential factor.

## 6. Exact ratio and an elementary exponential divergence bound

Let
\[
 A=a_K(c+1),\qquad q=e^{-2K},\qquad
 \rho=\frac{c+q}{c+1}.
\]
Since K>0, 0<q<1 and 0<ρ<1. Direct simplification gives
\[
 \frac{2e^{3K}d}{w^2}=2e^K\cosh^2K=A.
\]
Combining L6 and L7,
\[
 \boxed{\ \frac{D_N^\eta}{2M_N^\eta}
 =\frac{2e^{K\eta}A^N}{W_N^\eta}.\ } \tag{L8}
\]

We do not need an asymptotic spectral argument. The row sums of R are A and qA, so \(\|R\|_\infty=A\). The row sums of R², divided by A², are
\[
 \frac{c+q}{c+1}=\rho,\qquad
 \frac{q(1+cq)}{c+1}\le\rho.
\]
The second inequality follows because their numerator difference is \(c(1-q^2)\ge0\). Submultiplicativity gives
\[
 W_N^0\le2\|R^N\|_\infty
 \le2A^N\rho^{\lfloor N/2\rfloor}.
\]
Since \(D_K^\eta\mathbf1\le e^{K\eta}\mathbf1\) componentwise,
\[
 W_N^\eta\le e^{K\eta}W_N^0.
\]
Substitution into L8 proves L1 for both η. Everything is exact at every finite N≥1. κ is fixed throughout; neither a high-temperature expansion nor an infinite-coupling limit has been used.

Finally L0 gives
\[
 \frac{Q_N^\eta}{M_N^\eta}
 =2\left(\frac{D_N^\eta}{2M_N^\eta}-1\right)
 \ge2\left(\rho^{-\lfloor N/2\rfloor}-1\right)\longrightarrow\infty. \tag{L9}
\]
This is the requested obstruction to a uniform upper comparison of the covariance remainder by the separated cluster-source mass.

## 7. Relation to the original problem

The example is available for every fixed κ>0, so it also applies when that fixed number is the critical nearest-neighbor coupling of \(\mathbb Z^3\). This assertion uses only positivity and finiteness of that coupling, not its numerical value. The finite ladder itself is a thin subgraph, and no claim is made that its infinite-volume model is critical at that coupling.

For η=0 the graph already has the exact ambient geometry of two neighbors of a deleted site, even though their shortest remaining graph path has length 6. For η=1 the pair has actual graph distance 2 as well. Thus the counterexample does not rely on allowing the endpoints to drift far apart.

It concerns the class of arbitrary nonnegative observable source profiles on bounded-degree finite induced graphs. It does not show that the actual Gaussian source and histories in the research problem realize this ratio divergence. In particular it cannot be used as a negative solution of the original conformal-limit problem or as a failure statement about that prescribed full source.

The finite FK source-mass condition from the earlier note remains sufficient for a positive response budget. The present result prevents promotion to a general equivalence by the proposed uniform constant comparison alone.

## 8. Optional strengthening to sources strictly positive everywhere

The nonnegative two-point source already suffices for the stated class. If “positive” is taken to require z_x>0 at every vertex, the same family can be perturbed without producing a uniform lower bound on those weights.

Fix either η and let n_N=|V_N^\eta| and \(M_0=M_N^\eta\) for the two-point source. We have 0<M_0≤1. Set
\[
 \epsilon_N=\frac{M_0}{8n_N},\qquad z'_x=z_x+\epsilon_N\quad(x\in V_N^\eta).
\]
All weights are strictly positive, and at most 2. On the event of distinct endpoint clusters, the original source masses in those two clusters have sum at most 2. Hence, using their sizes at most n_N,
\[
 0\le M(z')-M(z)
 \le2\epsilon_Nn_N+\epsilon_N^2n_N^2
 \le\frac{17}{64}M_0,
\]
and therefore \(M(z')<2M_0\).

The response D is nondecreasing in each nonnegative source coefficient: expanding \(D=\sum_{x,y}z_xz_y\operatorname{Cov}(\sigma_x\sigma_y,\sigma_u\sigma_v)\), every coefficient is nonnegative by the finite GKS inequality. Equivalently this follows from the same finite cluster-coloring/FKG argument for each coefficient. Thus \(D(z')\ge D(z)\), and
\[
 \frac{D(z')}{2M(z')}\ge\frac12\frac{D(z)}{2M(z)}\longrightarrow\infty.
\]
The perturbation is N-dependent and its minimum weight tends to zero. This is not a counterexample with uniformly comparable full-source weights or a Gaussian full-source profile. Multiplying all source coefficients by a common normalization does not change D/M, since both quantities are homogeneous of degree 2.

## 9. Provenance, checks, and delivery boundary

The finite FK coupling/FKG interface was personally read in Grimmett, arXiv:0901.1625v2, https://arxiv.org/pdf/0901.1625, actual displayed lines 0–505 at 2026-10-13 03:48:32 UTC (web reference turn337view0). This note does not claim a new rereading. Its ladder transfer matrix, induced embedding, series reduction, source-mass event, and ratio bound are explicitly derived above.

The exact formulas were first derived by this author and sent to root at approximately 04:02–04:03 UTC. Root subsequently checked the main partition, determinant, event and matrix-norm calculations and requested complete embedding/series details. Root is formation-side and supplies no independent review vote. A separate full review must cover this new object; the review of the earlier 235 LF note does not cover it.

A short direct numerical evaluation of the symbolic formulas at K=0.2 and N=1,...,8 was used only as a sanity check. The proof is L2–L9 and does not rely on numerics. No sampling output or approximate matrix eigenvalue is a mathematical premise.

All claims here are finite. No new current interface is proposed, no KS nontranslation extension is assumed, and no original Gaussian-source counterexample or macro BFS estimate is asserted. No previous frozen object is modified, and no parent/reviewer reception is prefilled.
