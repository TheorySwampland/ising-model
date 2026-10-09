# Batch 09 handoff: collective clock response and cyclic-core scale

Unit Ising 3.3.9. Author multi_terminal. Date 2026-10-09 UTC.

The complete proof is [collective-clock-response.md](../work/collective-clock-response.md). It is frozen for **root's full nonauthor review**:

- 27,782 bytes, 369 LF.
- SHA256: b2b222a36d7e61dab2ed87d708f95ca14ba74153f1b0eedb69e2818f31ec0132.
- Git blob: 5eedf3a01c38ba8874eb444f7c01d0ac08c59212.
- No unexpected control bytes.

No previous file or other unit was changed, no publication was attempted, and no old checker was rerun. The only new files are this handoff and the proof. Its response to the full problem is partial research, not a solved conformal-limit theorem.

## 1. Exact clock transfer with all actual source terms

Let arbitrary finite ferromagnetic branches attach to an arbitrary core at exactly one vertex each. They may have any internal cycles; roots may repeat. Assign a physical root's source only to the core. Conditional on the core spins, the branch laws are independent, and their zero-field partition factors do not change the core marginal.

For the branch pinned at its root to \(+1\), set
\(\psi_j(h)=\log E_j^+e^{hM_j}\), with even part \(A_j\) and odd part \(B_j\). CCR1 is the exact actual generating-function identity
\[
 L_H(h)=e^{\sum_jA_j(h)}
 E_\Gamma\exp\sum_i\sigma_i\!\left[
 h w_i+\sum_{j:r_j=i}B_j(h)\right].
\]
It is valid for every real \(h\) and analytically near zero. In the real tilt,
\(B_j=\operatorname{arctanh}m_{j,r_j}(h)\); these nonlinear fields and the even branch factor are retained.

Write
\[
 a_i=w_i+\sum_{j:r_j=i}E_j^+M_j,\qquad
 b_i=-\sum_{j:r_j=i}\kappa_{3,j}^+(M_j)\ge0.
\]
The sign is ordinary GHS after one positive pin, which induces nonnegative finite neighbor fields. With fixed branch constants \(C_2,C_4\), CCR3 gives
\[
 V_H=V_\Gamma(a)+C_2,\qquad
 D_H=D_\Gamma(a)+4\sum_i b_iF_{\Gamma,a}(i)-C_4.
\]
The coefficient is four, not a factor inherited from a \(D=-\kappa_4/2\) convention. The manuscript consistently uses \(D=-\kappa_4\). No sign of \(C_4\) is claimed.

When only core couplings change, all \(a,b,C_2,C_4\) stay fixed. CCR4 is therefore
\[
 {\cal R}_e(H,w)={\cal R}_e(\Gamma,a)
 +4\sum_i b_i\partial_{J_e}F_{\Gamma,a}(i)
 \ge{\cal R}_e(\Gamma,a),
\]
and the exact finite-difference analogue. The additional derivatives are GKS covariances of even spin products. The uncontrolled pinned fourth cumulant disappears because it is fixed. This is a derivative statement on the true zero-field graph, not an extension of an independent one-bridge product into an already connected graph.

For a branch \(C_j\) joined to its root by a bridge of transmission \(t_j\), CCR5 proves
\[
 -\kappa_{3,j}^+(M_j)
 =2t_j(1-t_j^2)F_j^3+t_jX_j,\qquad
 X_j=-\kappa_{3,C_j\mid\sigma_{u_j}=+1}(M_j)\ge0.
\]
Thus the exact nonnegative correction to a monotone core change is
\[
 Q_H+4\sum_jt_jX_j\Delta F_{\Gamma,a}(r_j),
 \qquad
 Q_H=8\sum_jt_j(1-t_j^2)F_j^3\Delta F_{\Gamma,a}(r_j).
\]
The first term uses only actual branch and core two-point responses, and is strictly positive in elementary finite examples. No normalized Binder ratio is its premise.

## 2. This independently paid correction still has a scale ceiling

For original subgraphs with physical source restriction \(0\le u_N\le f(x/N)\), every actual branch \(F_j\le C_f\chi_n\), \(n=\lceil N\rceil\). The source allocation is exact:
\[
 a_i\ge\sum_{j:r_j=i}t_jF_j,\qquad
 \sum_jt_jF_j\Delta F_i
 \le\sum_i a_i\Delta F_i
 =\Delta V_H\le V_N.
\]
It follows that
\[
 Q_H/V_N^2\le C_f\chi_n/N^3\le C_f/N.
\]
This bound is uniform over all branch/core sizes, positions and internal cycles, and all monotone changes with that branch decomposition fixed. It is a ceiling on the cubic GHS branch correction, distinct from the old sum of microscopic variance squares. It does not upper bound the full clock response or \(D_N\).

CCR9 writes the unpaid sufficient input explicitly:
\[
 {\cal A}_N=\frac4{V_N^2}
 \sum_jt_j[-\kappa_{3,C_j\mid\sigma_{u_j}=+1}(M_j)]
 [F_{\Gamma,+,a}(r_j)-F_{\Gamma,-,a}(r_j)].
\]
It is nonnegative and \(K_N\ge{\cal A}_N\) follows from the exact finite formula and raw fourth-kernel transfer. A positive lower limit over all sufficiently large real \(N\) would be sufficient. None is proved. The pinned curvature is a real response of an explicitly given graph, independent of the changed core couplings; the manuscript does not identify it with the full original fourth amplitude or merely rename MT35's telescoping sum.

## 3. Uniform original cactus obstruction

For every finite nearest-neighbor \(\mathbb Z^3\) subgraph with \(J_e\in[0,\beta_c]\), remove zero edges. Assume every nontrivial block is an edge or a simple cycle. Cycles may have any length, and their number, attachment depth and outer volume are unrestricted.

CCR10:
\[
 G_H(x,y)\le\rho^{d_H(x,y)}
             \le\rho^{\|x-y\|_1},
 \qquad \rho=\tanh(2\beta_c)<1.
\]
The proof first establishes the exact free marginal and multiplicative correlation factorization along the block tree. On one cycle the two arc products give \((A+B)/(1+AB)\). If its shorter arc has length \(\ell\), this is at most
\(\operatorname{sech}(\ell s)\le\operatorname{sech}(s)^\ell\), \(s=-\log\tanh\beta_c\), by convexity of \(\log\cosh\). Graph distances add through the true blocks.

CCR11 then gives the explicit all-vertex row bound
\[
 \sup_x\sum_yG_H(x,y)\le e^{12\beta_c}.
\]
CCR12 applies to every \(0\le u_N(x)\le f(x/N)\), fixed nonzero nonnegative smooth compact \(f\), and every sufficiently large real \(N\):
\[
 V_H(u_N)/V_N\le C_f/\chi_n,\qquad
 D_H(u_N)/V_N^2\le C_f/\chi_n^2\longrightarrow0.
\]
The zero restricted source and disconnected graph cases require no division. The statement excludes a deletion-only cactus comparator retaining a fixed original variance fraction. It is not a bound on original \(D_N\), and it does not forbid an unrelated source-redistributing or reweighted graph construction.

## 4. Bounded rank in each block is also insufficient

CCR13--CCR15 extend the failure class beyond cacti. Suppose the **maximum block** cycle rank is \(R\), although the total component rank may be arbitrarily large.

Within a block, the old CS34 elementary cycle-space count gives
\(G_B(x,y)\le2^R t^{d_B(x,y)}\), \(t=\tanh\beta_c\). The new combination also retains
\(G_B(x,y)\le q=\tanh(6\beta_c)<1\), from conditioning on \(\sigma_x\)'s at most six neighbors. For \(s=-\log t\), \(a=-\log q\),
\[
 \min(q,2^Rt^d)\le e^{-\lambda_Rd},\qquad
 \lambda_R=sa/(a+R\log2)>0.
\]
The same exact block factorization and lattice row sum give
\[
 \sup_x\sum_yG_H(x,y)\le C_{\beta_c}(R+1)^3.
\]
Thus source variance retention \(\ge\varepsilon V_N\) forces
\[
 R+1\ge c_f\varepsilon^{1/3}\chi_n^{1/3}.
\]
This is a necessary growing rank **inside a biconnected block**, complementary to the old extensive local total-rank condition CS6. The new maximum is global: an unrelated remote high-rank block can satisfy it without helping the source. No local strengthening or sufficiency is claimed.

## 5. Source intake and review assignment

Mandatory unit/problem files were reread completely. The complete old MT and CY manuscripts were read, and the exact CS34 count needed for CCR13 is rederived. Finite GKS/GHS and the FT clock theorem retain their existing attribution. No new original-paper audit is claimed.

Ising 3.3.6 batch14-cycle-source-compensation.md at the fixed intake commit was read in full: blob 95f140c4d91008e335dafa7ab60396e7eef1ce1f, 26,026 bytes. Its effective block sources and source-star residual assembly motivated the core derivative question. Its unresolved general-cycle inequality and floating tests are not premises. CCR1--CCR6 are independently derived from actual conditional MGFs.

Ising 3.3.5 cactus-source-reduction.md, blob 5fc30b31bf8891e5d46d31cc6d03dfef65c094da, was metadata only for this author. Root separately reports a complete read and will record its observation-subtree, at-most-three-cycle-port posterior budget; that is not a premise here and does not supply the original embedded source-scale bound. Its full ancestry has not been adopted.

The cycle_scale agent independently read the formed manuscript and reconstructed CCR10--CCR15 without finding a gap. Because that agent had independently considered a weaker cactus estimate in its own branch, root designated itself for the formal full nonauthor review. The cycle check is supplementary and is not counted as the sole review. The concurrent six-source manuscript may cite CCR10--CCR12 after the formal review. It is not a premise of this proof.

Root subsequently reported a complete independent reconstruction of CCR1--CCR15 with mathematical PASS and no mathematical revision request. The only requested wording change clarified the 3.3.5 source split between this author's unread metadata and root's later full read; that change is included in the frozen identity above. The formal review record is to point to those final bytes.

The author will next perform the assigned full nonauthor review of the six-source manuscript after its author freezes it. This proof remains frozen meanwhile.
