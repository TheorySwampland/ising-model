# B13: positive source charge on every finite cactus

Unit: Ising 3.3.6. Author: cycle contributor. Date: 2026-10-09 UTC. Status: complete mathematical draft, awaiting full nonparticipant review. All B11 and B12 mathematical manuscripts remain unchanged.

For every finite free zero-field ferromagnetic cactus, with arbitrary finite heterogeneous couplings, the inverse covariance of the original overlap has nonpositive off-diagonal entries. A general square-kernel identity then gives a positive decomposition of the charge of the original squared source response. This proves equality of the signed linear optimum, the nonnegative linear optimum, the diagonal-design optimum and the obstacle energy, on every observation window and with the entire original source retained.

The result allows arbitrarily many cycles, arbitrary cycle lengths, and arbitrary active source and observation positions on each cycle. It does **not** prove a uniform fourth-deficit budget for that whole class. In fact it settles a proposed optimization escape: moving the articulation obstacle above its physical value cannot lower the energy anywhere in this cactus class. A new budget must control the nonnegative response-contrast term displayed below.

The periodic inverse formulas used in Section 2 were already recorded, without a charge theorem or adoption as a premise, in the [B12 development record](../msg/batch12-linear-development-note.md). They are fully reconstructed here. The new steps are their sign and block consequences, the general source-charge identity, and the unrestricted cactus source/window conclusion. The window Schur argument itself has prior peer 3.3.4 provenance, specified in Section 7.

## 1. Original model and theorem

Let H be a finite undirected graph with a free zero-field Ising law, finite couplings \(J_e\ge0\), and a nonzero source
\[
 X=\sum_{x\in V}w_x\sigma_x,\qquad w_x\ge0,\qquad
 C=E_HX^2>0.
 \tag{CQ1}
\]
Parallel pair interactions may first be combined by addition. Delete zero-coupling edges. Assume that every positive-edge block is an edge or a simple cycle; isolated vertices are allowed. This is the cactus condition used throughout. Distinct cycles can meet at articulation vertices but cannot share an edge or a path.

Retain two independent original replicas \(\sigma,\tau\), the original overlap \(q_i=\sigma_i\tau_i\), and
\[
 G_{ij}=E_H(\sigma_i\sigma_j),\quad
 F_i=E_H(X\sigma_i)=\sum_xw_xG_{ix},\quad
 p_i=F_i^2,\quad
 c_{ij}=E(q_iq_j)=G_{ij}^2.
 \tag{CQ2}
\]
Both replicas have mean-zero spins, so c is the covariance of q. Finite energy gives full overlap support and hence strict positive definiteness on every nonempty finite set. Put \(Q=c^{-1}\) on the full V. For a connected component, all its pair correlations are strictly positive; correlations between components are zero. Every formula containing a ratio of G entries is applied within one connected component only.

For the observation consequences, retain \(X'=\sum_xw_x\tau_x\) and the original complete-allocation functions
\[
 m=E[X^2/C\mid q],\qquad d=E[XX'/C\mid q],\qquad
 K=-\kappa_4(X)/2,\qquad
 \delta=K/C^2=\frac{3C^2-EX^4}{2C^2}.
\]
No comparison model's source variance is substituted for C.

**Theorem CQ.** The following statements hold.

1. The full precision has
   \[
   \boxed{Q_{ij}\le0\quad(i\ne j).}
   \tag{CQ3}
   \]
   Its off-diagonal support lies in the union of cliques on the positive-edge blocks. The precision inside a cycle block is generally dense.
2. For every connected component and \(i\) in that component,
   \[
   \boxed{
   \begin{aligned}
   (Qp)_i={}&w_iF_i\\
   &+\frac12\sum_{j\ne i}(-Q_{ij})
       \sum_{x,y}w_xw_yG_{ix}G_{iy}
       \left(\frac{G_{jx}}{G_{ix}}
             -\frac{G_{jy}}{G_{iy}}\right)^2
   \ \ge w_iF_i\ge0.
   \end{aligned}}
   \tag{CQ4}
   \]
   The source sums in this display run over that component. A source-free component gives \(p=Qp=0\), and an isolated vertex gives \((Qp)_i=w_i^2\).
3. For every observation window \(I\subseteq V\), with \(s_I=p_I/C\),
   \[
   \boxed{
   c_I^{-1}s_I\ge0,\qquad
   \mathcal O(c_I,s_I)=s_I^Tc_I^{-1}s_I.
   }
   \tag{CQ5}
   \]
   By the retained VO theorem, this is also the optimum over admissible diagonal designs and nonnegative variance-normalized linear probes. It equals the signed linear optimum as well. The complete original source outside I remains present.
4. On the full V, write \(\mathcal E=p^TQp\). The precise positive energy is
   \[
   \boxed{
   \begin{aligned}
   \mathcal E={}&\sum_iw_iF_i^3+\mathcal D_H(w),\\
   \mathcal D_H(w):={}&\frac12\sum_i F_i^2
     \sum_{j\ne i}(-Q_{ij})
       \sum_{x,y}w_xw_yG_{ix}G_{iy}
       \left(\frac{G_{jx}}{G_{ix}}
             -\frac{G_{jy}}{G_{iy}}\right)^2
       \ge0.
   \end{aligned}}
   \tag{CQ6}
   \]
   Sums over distinct components have the convention above. No claim that \(\mathcal D_H\) is bounded by a fixed fraction of \(\mathcal E\) or by the fourth deficit is made.

For an empty I, all observation optima are zero and no inverse is taken. The cactus statement is finite-volume and zero-field. There is no conclusion here for the full critical cubic graph.

## 2. The cycle precision and its sign

Consider one positive cycle with vertices indexed modulo \(n\ge3\), edge \(i\leftrightarrow i+1\), and \(t_i=\tanh J_i\in(0,1)\). Put
\[
 P=\prod_it_i,\qquad
 \kappa=\frac{1-P}{1+P},\qquad
 \beta=\frac{2P}{(1+P)^2}.
 \tag{CQ7}
\]
The elementary even-subgraph expansion gives
\[
 G_{ij}=\frac{A_{ij}+B_{ij}}{1+P},
 \qquad A_{ij}B_{ij}=P,
 \tag{CQ8}
\]
where A and B are the products along the two complementary arcs. For \(i=j\), take one empty arc with product one and the full cycle with product P.

We reconstruct the periodic inverse used below. For any edge parameters \(r_i\in(0,1)\), define the symmetric matrix \(\mathsf Q_r\) by
\[
 z^T\mathsf Q_rz
 =\sum_i\frac{(z_{i+1}-r_i z_i)^2}{1-r_i^2}.
 \tag{CQ9}
\]
It is strictly positive definite: equality to zero implies \(z_{i+1}=r_i z_i\) on every edge, and therefore \(z_0=(\prod_i r_i)z_0\), forcing the whole vector to vanish. Its diagonal and off-diagonal entries are
\[
 (\mathsf Q_r)_{ii}
 =1+\frac{r_{i-1}^2}{1-r_{i-1}^2}
      +\frac{r_i^2}{1-r_i^2},\qquad
 (\mathsf Q_r)_{i,i+1}=-\frac{r_i}{1-r_i^2},
 \tag{CQ10}
\]
with all other off-diagonal entries zero. This includes \(n=3\); its three edges are distinct and each is counted once.

Let \(R=\prod_i r_i\). Its inverse has entries
\[
 (\mathsf Q_r^{-1})_{ij}
 =\frac{A^r_{ij}+B^r_{ij}}{1-R}.
 \tag{CQ11}
\]
One direct verification fixes j. At \(i\ne j\), each of the two arc products changes between consecutive sites by multiplication by \(r_i\) or by its inverse. The three terms in row i of (CQ10) cancel for their sum. At \(i=j\), the candidate diagonal is \((1+R)/(1-R)\), and the two neighbors have numerators
\(r_{j-1}+R/r_{j-1}\) and \(r_j+R/r_j\). The row product has numerator
\[
 \begin{aligned}
 &(1+R)\left(1+\frac{r_{j-1}^2}{1-r_{j-1}^2}
                    +\frac{r_j^2}{1-r_j^2}\right)\\
 &\quad-\frac{r_{j-1}^2+R}{1-r_{j-1}^2}
       -\frac{r_j^2+R}{1-r_j^2}
 =1-R.
 \end{aligned}
\]
Division by \(1-R\) proves the diagonal row value one. This verifies (CQ11), including its normalizer.

Now take \(r_i=t_i^2\). Squaring (CQ8) gives
\[
 c_{ij}=\frac{A_{ij}^2+B_{ij}^2+2P}{(1+P)^2},
\]
while (CQ11) has denominator \(1-P^2\). Consequently
\[
 \boxed{c=\kappa\,\mathsf Q_{t^2}^{-1}
             +\beta\,\mathbf1\mathbf1^T.}
 \tag{CQ12}
\]
This is the formula already retained in the B12 development note. It is proved here before its new use, so no unreviewed old sign assertion is assumed.

Write \(\mathsf Q=\mathsf Q_{t^2}\), \(b=\mathsf Q\mathbf1\), and \(D=\mathbf1^T\mathsf Q\mathbf1\). From (CQ10), for general r,
\[
 b_i
 =1-\frac{r_{i-1}}{1+r_{i-1}}-\frac{r_i}{1+r_i}
 =\frac{1-r_{i-1}r_i}{(1+r_{i-1})(1+r_i)}>0,
 \qquad D=\sum_i b_i>0.
 \tag{CQ13}
\]
All denominators below are positive. The rank-one inverse identity applied to (CQ12) gives
\[
 \boxed{
 c^{-1}
 =\kappa^{-1}
   \left[
      \mathsf Q-\frac{\beta}{\kappa+\beta D}\,bb^T
   \right].
 }
 \tag{CQ14}
\]
It can also be checked by multiplying the right side by (CQ12). The off-diagonal entries of \(\mathsf Q\) are nonpositive, and \(b_i b_j>0\). Thus every off-diagonal entry of the cycle's \(c^{-1}\) is strictly negative. Its positive definiteness follows either from being the inverse of the physical SPD covariance or from (CQ12).

For a single positive edge with tangent t, \(c=\left(\begin{smallmatrix}1&t^2\\t^2&1\end{smallmatrix}\right)\), whose inverse has off-diagonal \(-t^2/(1-t^4)<0\). An isolated vertex has precision one. These are the block inputs for the cactus.

## 3. Exact assembly across articulation vertices

The relevant zero-field block structure is exact. If two graphs L and R meet only at v, with no other interaction between them, integrating either side with \(\sigma_v\) fixed gives a partition factor independent of that sign by spin flip. Hence its marginal inside the union is its original free zero-field law. Across the separator,
\[
 G^H_{ij}=G^L_{iv}G^R_{vj},
 \qquad
 c^H_{ij}=c^L_{iv}c^R_{vj}
 \quad(i\in L,\ j\in R).
 \tag{CQ15}
\]
For a cactus block B, every component attached to B outside that block meets B at just one vertex. Repeated application of this argument shows that the marginal on B is precisely its isolated free zero-field block law. Thus the cycle calculations in Section 2 apply to the actual block correlations used in assembly.

The previously reviewed AO9 identity gives, for every real z on \(L\cup R\),
\[
 z^TQ_Hz=z_L^TQ_Lz_L+z_R^TQ_Rz_R-z_v^2.
 \tag{CQ16}
\]
For clarity, after putting v first, the covariance matrix has cross block \(u r^T\) and pivot one. Its Schur complement at v is the direct sum \(A-uu^T\) and \(B-rr^T\). Its precision energy is therefore
\[
 z_v^2+(z_{L\setminus v}-u z_v)^T(A-uu^T)^{-1}
                    (z_{L\setminus v}-u z_v)
       +(z_{R\setminus v}-r z_v)^T(B-rr^T)^{-1}
                    (z_{R\setminus v}-r z_v),
\]
which proves (CQ16). Empty sides cause no inverse of an empty nontrivial matrix; their Schur term is zero.

Iterating over the finite block-incidence tree in a connected component gives the full matrix identity
\[
 Q_H=\sum_B\operatorname{embed}(Q_B)
       -\sum_v(d_{\mathcal B}(v)-1)e_ve_v^T.
 \tag{CQ17}
\]
Here B runs over its nontrivial edge and cycle blocks, \(d_{\mathcal B}(v)\) is the number of those blocks containing v, and the formula concerns a component with at least one edge. Nonarticulation vertices have \(d_{\mathcal B}(v)=1\) and no subtraction. Isolated components are treated separately by precision one.

Every subtracted matrix in (CQ17) is diagonal. Each block precision has nonpositive off-diagonal entries by Section 2. Distinct blocks meet in at most one vertex, so an off-diagonal entry receives a contribution only if its two vertices share a block. This proves (CQ3), including its stated support. No claim that \(Q_H\mathbf1\ge0\) is needed or made; articulation assembly can change that row-sum property.

## 4. A general square-kernel source identity

The next lemma is independent of Ising block structure.

**Lemma.** Let G be a symmetric matrix with strictly positive entries and \(G_{ii}=1\). Suppose \(c_{ij}=G_{ij}^2\) is SPD and \(Q=c^{-1}\) has \(Q_{ij}\le0\) for \(i\ne j\). For any \(w\ge0\), put \(F=Gw\) and \(p_i=F_i^2\). Then (CQ4) holds.

**Proof.** Fix i, put \(a_{ij}=-Q_{ij}\ge0\) for \(j\ne i\), and use the x-th column of \(Qc=I\):
\[
 Q_{ii}G_{ix}^2-\sum_{j\ne i}a_{ij}G_{jx}^2=\mathbf1_{\{x=i\}}.
\]
Divide by the strictly positive \(G_{ix}\), multiply by \(w_xF_i\), and sum over x. The right side is \(w_iF_i\), since \(G_{ii}=1\). Thus
\[
 Q_{ii}F_i^2
 -\sum_{j\ne i}a_{ij}F_i
       \sum_xw_x\frac{G_{jx}^2}{G_{ix}}
 =w_iF_i.
 \tag{CQ18}
\]
Subtract \(Qp=Q_{ii}F_i^2-\sum_{j\ne i}a_{ij}F_j^2\). For a fixed j, let
\(\mu_x=w_xG_{ix}\ge0\) and \(r_x=G_{jx}/G_{ix}\). Then
\[
 \sum_x\mu_x=F_i,\qquad
 \sum_x\mu_xr_x=F_j,
\]
and the exact weighted variance identity gives
\[
 F_i\sum_x\mu_xr_x^2-F_j^2
 =\frac12\sum_{x,y}\mu_x\mu_y(r_x-r_y)^2.
\]
Substitution in (CQ18) is exactly (CQ4). Every summand is nonnegative, proving the sign. The proof uses no inverse for G itself and no source normalization. \(\square\)

For a disconnected physical cactus, c and Q are block diagonal. Apply the lemma separately inside each positive-edge component, using its source weights, including an all-zero weight vector if necessary. Inside such a component G is strictly positive: any connecting positive-edge path gives positive two-point correlation by its high-temperature contribution. This handles every ratio in (CQ4). Singleton components give the stated direct formula. Multiplying (CQ4) by \(F_i^2\) and summing proves (CQ6).

An alternative short sign proof clarifies why the squared kernel is decisive. For two source labels x and y, set \(v_i=G_{ix}G_{iy}=\sqrt{c_{ix}c_{iy}}\). With \(a_{ij}=-Q_{ij}\),
\[
 \sum_{j\ne i}a_{ij}\sqrt{c_{jx}c_{jy}}
 \le
 \sqrt{\left(\sum_{j\ne i}a_{ij}c_{jx}\right)
       \left(\sum_{j\ne i}a_{ij}c_{jy}\right)}
 \le Q_{ii}\sqrt{c_{ix}c_{iy}}.
 \tag{CQ19}
\]
The first inequality is weighted Cauchy–Schwarz. The second follows from \(Qc=I\), which subtracts a nonnegative Kronecker term in each factor. Hence \(Qv\ge0\), and smearing with \(w_xw_y\ge0\) proves \(Qp\ge0\). The exact variance decomposition (CQ4) gives the stronger explicit lower term.

This is a general sufficient matrix criterion for the physical source charge. It does not assert that arbitrary nonnegative vectors are mapped to nonnegative vectors by Q; the vector must be the square of \(Gw\).

## 5. Every observation window retains the full source

Let \(I\subset V\), \(J=V\setminus I\), and \(b=Qp\ge0\) from Section 4. Every nonempty principal matrix \(Q_{JJ}\) is SPD with nonpositive off-diagonal entries, and its inverse is entrywise nonnegative. One finite proof chooses \(\lambda\ge\lambda_{\max}(Q_{JJ})\); then \(\lambda I-Q_{JJ}\) is entrywise nonnegative with spectral radius strictly below \(\lambda\). Its Neumann series proves the inverse sign.

Eliminating \(p_J\) in \(Qp=b\), and taking the covariance Schur inverse, yields
\[
 \boxed{
 c_I^{-1}p_I
 =b_I-Q_{IJ}Q_{JJ}^{-1}b_J\ge0.
 }
 \tag{CQ20}
\]
This formula and its full-source interpretation were already proved by peer 3.3.4 in CT6 for representing forests. Here its hypotheses have been established for the actual full cactus covariance, so the same argument applies without a hidden-tree representation or a port restriction. The matrix \(Q_{IJ}\) is nonpositive entrywise, \(Q_{JJ}^{-1}\) and \(b_J\) are nonnegative, and no source weight outside I has been dropped. The same Schur expression proves the nonpositive off-diagonal sign of \(c_I^{-1}\).

If J is empty, (CQ20) is simply \(Qp\ge0\); if I is empty, all observation claims use the zero convention. Divide (CQ20) by the original C to obtain the first statement of (CQ5). For any \(h\ge0\),
\[
 (s_I+h)^Tc_I^{-1}(s_I+h)-s_I^Tc_I^{-1}s_I
 =2h^Tc_I^{-1}s_I+h^Tc_I^{-1}h\ge0.
\]
Positive definiteness makes the minimizer unique, so
\[
 z_*=s_I.
 \tag{CQ21}
\]
The retained VO theorem identifies the obstacle value with the nonnegative linear and diagonal-design optima. The signed linear optimum is the usual SPD Cauchy–Schwarz value \(s_I^Tc_I^{-1}s_I\), attained by the same nonnegative direction when nonzero. Thus all four optima coincide, proving (CQ5).

Write \(L_I=s_I^Tc_I^{-1}s_I\). If \(L_I>0\), the explicit optimum is
\[
 a_*=\frac{c_I^{-1}s_I}{\sqrt{L_I}}\ge0,\qquad
 a_*^Tc_Ia_*=1,\qquad
 u_i^2=\frac{(c_I^{-1}s_I)_i}{s_i}\quad(s_i>0).
 \tag{CQ22}
\]
Set \(u_i=0\) on \(s_i=0\). There the charge also vanishes: \(s_I=c_I(c_I^{-1}s_I)\), all entries are nonnegative, and the diagonal of c is one. The VO proof gives the full operator condition \(D_uc_ID_u\preceq I\) and attainment. If \(L_I=0\), SPD forces \(s_I=0\); take zero coefficients and an independent fair bit.

The inherited VO tail bounds also give
\[
 \frac4{81}L_I
 \le \bigl(E[d\tanh(a_*^Tq_I/3)]\bigr)^2
 \le\frac19L_I,
 \tag{CQ23}
\]
with zero interpretation when \(L_I=0\). Here \(d=E[XX'/C\mid q]\) is the actual original complete-allocation source. This supplies no negative conditional covariance until \(L_I\) is compared with the physical fourth deficit. The actual identity remains \(\operatorname{Cov}(m+d,m-d\mid Y=y)=b^2-\delta\).

## 6. What this resolves in the many-cycle route

For every cactus, even with all its vertices carrying source and being observed, the obstacle has no active upward displacement: (CQ21) fixes every articulation coordinate at \(s_v=F_v^2/C\), or at \(p_v=F_v^2\) in the raw convention. The raw AO precision identity is therefore already the energy of the optimal nonnegative observation. Allowing the shared articulation value to vary above that response cannot lower the full energy. This conclusion is stronger than simply observing that one particular anchored inequality failed on one edge.

It does not prove that a blockwise budget is impossible. Indeed, the known forest bound remains valid even though its obstacle is inactive. What fails is the proposed way of gaining an improvement through a lower obstacle energy in this class.

Combining (CQ5) with the already reviewed UC theorem gives the new stronger formulation for every graph whose components contain at most one cycle:
\[
 \boxed{s_I^Tc_I^{-1}s_I=\mathcal O(c_I,s_I)\le32\delta.}
 \tag{CQ24}
\]
The constant 32 is entirely inherited from UC; the new content is identification with the signed optimum for arbitrary heterogeneous cycles and windows. Peer 3.3.4 CT already gives the stronger constant 2 for triangle cacti and its precisely defined at-most-three-retained-port class. Neither result establishes a fixed constant for a general cactus with unrestricted ports and arbitrarily many cycle blocks.

For the full cactus source, (CQ6) gives an exact candidate to compare with the original \(K=-\kappa_4(X)/2\):
\[
 \mathcal E=\sum_iw_iF_i^3+\mathcal D_H(w),\qquad
 \mathcal O(c,p/C)=\mathcal E/C^2.
 \tag{CQ25}
\]
A bound on \(\mathcal D_H\), retaining the compensations in K, is the remaining new task. The diagonal source term alone does not account for the positive response-contrast energy; no uniform bound on the latter was obtained here.

The theorem does not apply to overlapping cycle blocks in the full critical cubic graph. No M-matrix sign has been proved here for its overlap precision, and no inference from ordinary GKS or association to that sign is made. Signed sources, a nonzero magnetic field, infinite couplings, alternative infinite-volume states, positive-time Gaussian posterior budgets and the original full conformal-limit proposition are outside the new proof.

## 7. Provenance, actual reading and verification boundary

At the start of this assignment, root AGENTS.md and the complete unit ENTRY.md, input/problem.md and input/README.md were read. The full target retains the critical free state on \(\mathbb Z^3\), fixed pure-power field normalization, all real meshes, all Schwartz mixed moments, non-Gaussianity, the full OS package and admissible Möbius covariance. Earlier mathematical files were read-only.

The following complete mains and their complete existing independent reviews were read for their used interfaces. Existing review judgments remain their own; this source reading does not create additional review votes.

| Input | Frozen main SHA256 | Exact use |
| --- | --- | --- |
| B11 LF, [forest budget](batch11-linear-forest-budget.md) | 109a26e0f3912989f2551167100f9eae3453a712ba91c834b52401774d028fd3 | Known forest charge and budget for comparison; not a premise of CQ4 |
| B11 VO, [positive optimization](batch11-positive-linear-optimization.md) | fb3a172b9bb4442633a90827d2aceb3453db63c3ab8be39ce745699e925d7373 | Exact finite optimum and legal source-tail/bit consequences |
| B12 UC, [unicyclic budget](batch12-linear-unicyclic-budget.md) | 39c6a7c5241220fefe7a78fd5077d1fd41f9b95214368ea569cae6dc8b7d34d5 | Constant 32 only in CQ24; cycle expansion independently reconstructed |
| B12 AO, [articulation obstruction](batch12-linear-articulation-obstruction.md) | 7bdc4aa81ff59431ab80a430fb168da7325311b5997d66d708e1d8e7b12745f0 | Exact precision gluing and earlier anchored-budget failure |
| B12 FC, [physical forest-cover obstruction](batch12-forest-cover-transfer.md) | 2f6af84f57ef1fb66396aba1e840fb0dbfd092a04dae8b1dc1df8767f63b2c72 | Route selection and scope only; no premise of the new matrix theorem |

The periodic c and rank-one inverse formulas appear in the B12 development record at SHA256 ceda9031fe16f27e9ee6ab6a8ce5c25bce1762720775728a6c88ef174d76a187. Its relevant development sections were read after the present sign mechanism was found. The old record explicitly did not settle the source-charge sign. Those formulas are credited as prior saved algebra and fully proved in CQ7–CQ14; no claim of first discovery is made for periodic Gaussian inversion, M-matrix facts, or geometric-mean superharmonicity.

Peer 3.3.4's CT main and its entire original review were read at fixed remote ref ed22ecdeca7b5bc0ad36ad5cde4c2b12efe612e0. Both full bodies are preserved in [the source archive](../input/batch13-cycle-peer-intake.json):

| Peer object | Git blob | SHA256 |
| --- | --- | --- |
| work/cactus-linear-source-budget-batch25.md | 8fc34f1b84cbc09f872e705f877611a3e28d4d90 | 0c5fed8bbe45428b93bb50a33cd1f5ecef2cd2e3e2fd9412583cebd3d98d2d93 |
| work/review-cactus-linear-source-budget-batch25.md | 6efccc0fe92c6f2b2fee877c9b0c9f0d4fc44eae | 88f0d4ffb33a2bb6d455061752a89a3fa3931b6e7dccd7616f472809f4936485 |

The peer window-inheritance argument is credited in CQ20. Its triangle-star and three-port forest representations are prior results, not new results of this note. The present all-cactus charge theorem does not require those representations. The peer B26 and B27 outputs were used only as partial routing, followed by complete heading/keyword inspection; their full bodies were fetched and archived, but no new theorem from them is adopted.

A bounded literature search found older cactus thermodynamics and a 2019 preprint snippet about a related palindromic-cycle inverse-M statement. The 2021 primary article by Lauritzen, Uhler and Zwiernik, DOI 10.1214/20-AOS2007, was opened and the relevant introductory and symmetric-binary passages inspected; a fetch of the 2019 arXiv v1 failed. No external theorem from those documents is a premise here, and their snippets do not establish a general Ising precision sign or priority claim.

The coordinator proposed the many-cycle/variable-articulation question and supplied no new proof step. The author announced the resulting matrix mechanism after derivation. Four bounded new exploratory executions investigated the candidate sign and endpoint behavior: two on heterogeneous cycles, one on small uniform lattice patches, and one on random eight-vertex ferromagnets. None supplied a counterexample at meaningful numerical scale; these are only exploration, not evidence of a theorem outside the stated class. Their exact domains, commands and result summaries are retained in the [development record](../msg/batch13-cycle-development-note.md). No old scan or checker was rerun.

A complete nonparticipant review of CQ1–CQ25, all component and window cases, the periodic inverse, and the explicit limits of the budget conclusion is required before adoption.

