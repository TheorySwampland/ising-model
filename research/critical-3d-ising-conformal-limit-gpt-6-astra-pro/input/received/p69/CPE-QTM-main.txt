# A uniform third occupation moment under the original rooted two-current law

Ising 3.3.9; 2026-10-12 UTC. Sole author of the new rooted trace argument: /root/source_split_review. **Author candidate frozen for one designated complete nonauthor review; zero complete independent votes at author freeze.** The original three-dimensional non-Gaussian conformal scaling-limit problem remains OPEN.

The result concerns the original ALB/RP sourced-plus-vacuum law \(Q_k\), with its full source and retained root. In every finite zero-field pair ferromagnet with \(q_iF_i\le w_i\), it gives
\[
 E_{Q_k}\!\left(\sum_{i\in C}q_i\right)^3\le14
\]
for every root with \(F_k>0\), including a root with \(q_k=0\). A retained positive decomposition also pays a mixed occupation/deletion-matrix cost under this same law. The general small-parameter exponential moment and actual posterior Gram budget remain unpaid.

The preceding GM/HM manuscripts of Ising 3.3.5 pay first and second occupation moments under the initial Gram measure \(\Pi_0\). Their finite field identities and HM's four-derivative calculation are the direct predecessors of this proof. The new step here is a rootwise double trace, its repeated-pin positivity without the general fourth-Ursell coupling-monotonicity premise, and its pointwise source-vector contraction. No global priority claim is made.

## 1. Original finite experiment, including unobserved roots

Let \(\Lambda\) be a finite loopless graph with finite pair couplings \(J_e\ge0\), free boundary and zero external field. The physical graph may be disconnected. Keep the original full nonnegative source and finite nonnegative rates:
\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\qquad
 G_{ij}=E_0\sigma_i\sigma_j,\qquad F=Gw,\qquad
 q_iF_i\le w_i .
 \tag{QTM1}
\]
We retain the problem's \(\|\sqrt QG\sqrt Q\|_{\rm op}\le1\), \(Q=\operatorname{diag}(q)\). The proof below uses the vector relation implied by QTM1, without needing a new spectral assumption. There is no total-rate assumption.

Use the normalized finite partition
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 \exp\!\left(\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right),
 \qquad Z_\varnothing=1 .
\]
For \(C\subseteq\Lambda\), let \(W_{xk}(C)\) be the sum of the original factorial weights of two integer currents on the induced graph \(C\), with sources \((x\triangle k,\varnothing)\), whose complete positive-support union is connected on all of \(C\), and which retain both physical marks \(x,k\). It is zero if a mark is missing. At a repeated singleton, \(W_{kk}(\{k\})=1\).

For any retained \(k\) with \(F_k>0\), put
\[
 a_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)},\qquad
 Q_k(C)=\frac{\sum_xw_xW_{xk}(C)a_C^2}{F_k},\qquad
 S_C=\sum_{i\in C}q_i .
 \tag{QTM2}
\]
The zero-field component factorization normalizes this probability. Equivalently, choose \(x\) with probability \(w_xG_{xk}/F_k\), then sample the actual independent currents with sources \((x\triangle k,\varnothing)\), and take the complete union component of the retained root \(k\). The \(x=k\) vacuum channel and every positive even current edge remain present. A zero source partition has zero unnormalized mass and is never assigned a conditional probability.

Write \(s_i=\sqrt{q_i}\sigma_i\), including zero coordinates, and define the following deterministic full arrays:
\[
 A_{ij}=E_0s_is_j=\sqrt{q_i}G_{ij}\sqrt{q_j},\qquad
 f_i=E_0Xs_i=\sqrt{q_i}F_i,\qquad
 v_i=E_0\sigma_ks_i=\sqrt{q_i}G_{ki}.
 \tag{QTM3}
\]
The root spin in \(v\) is deliberately unweighted, so \(q_k=0\) causes no division. By entrywise nonnegativity and QTM1,
\[
 Af\le f,\qquad
 v^{\mathsf T}f=\sum_iq_iG_{ki}F_i\le F_k,\qquad
 0\le \Theta_k:=v^{\mathsf T}A^2f\le F_k .
 \tag{QTM4}
\]
Indeed \(Af\le f\) follows by summing \(q_iF_i\le w_i\) against each nonnegative correlation row; applying \(A\) again gives \(A^2f\le f\). These steps do not divide by any \(F_i\). A source-free positive-coupling component has \(f=v=0\) and cannot be entered by a positive-weight \(Q_k\) component. Its block of \(A\) need not vanish, but it contributes zero to the displayed contractions and to every deletion difference below. Its rates remain in the full notation.

## 2. The exact original component identity and its differentiated trace

This section reconstructs the precise finite RP identity used below, rather than transferring an identity from a differently tilted spin law.

For physical fields \(h\), let
\[
 R_C(h)=
 \frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}{a_C}.
\]
Then the original polarized covariance identity is
\[
 \operatorname{Cov}_h(X,\sigma_k)=F_kE_{Q_k}R_C(h)^2 .
 \tag{QTM5}
\]
Here \(Q_k\) and \(F_k\) are fixed zero-field objects.

For a finite proof first take all \(h_i>0\), add one ghost spin \(g\) with couplings \(h_i\), and use the zero-field enlarged graph. Its normalized sourceless current partition is exactly \(Z_\Lambda(h)\): fixing the ghost spin at \(+1\) gives this normalized partition, and global spin flip gives the same value at \(-1\). Pair correlations of physical spins are the corresponding enlarged-graph pair correlations, while \(m_i(h)=G_h(i,g)\). The elementary fixed-total-current path-color switch gives
\[
 G_h(x,k)-G_h(x,g)G_h(k,g)
 =\frac{1}{Z_\Lambda(h)^2}
   \sum_{\substack{\partial n_1=x\triangle k,\ \partial n_2=\varnothing\\
                    k\not\leftrightarrow g}}
       \mathsf w(n_1)\mathsf w(n_2).
\]
For clarity, the switch keeps the entire total integer multigraph fixed and replaces each multiplicity by distinguishable edge copies. On the event \(k\leftrightarrow g\), choose a path depending only on that multigraph and interchange the two colors on the path. This is a weight-preserving involution between source allocations \((x\triangle k,\varnothing)\) and \((x\triangle g,k\triangle g)\). The latter allocation automatically contains a \(k\)-to-\(g\) path. Each coloring has common weight \(\prod_eJ_e^{N(e)}/N(e)!\); the binomial number of colorings at fixed two-current counts restores the original product of factorial weights. Hence the connected contribution is precisely \(G_h(x,g)G_h(k,g)\), with no extra multiplicity factor.

This is an unnormalized identity if a sector has zero weight. On the complementary event displayed, the root component is a physical set \(C\); its internal weight is \(W_{xk}(C)\), all crossing counts including ghost edges vanish, and both exterior current partitions are \(Z_{\Lambda\setminus C}(h)\). This proves QTM5 after summing \(w_x\). It includes \(x=k\), because the repeated root remains physical even with empty parity boundary. All finite current sums converge with the usual factorial weights.

Both sides of QTM5 are real analytic on the connected space of real fields: every finite real partition is strictly positive. Equality on the open positive orthant therefore extends to every real field. This extension is an identity of finite functions, not a positive signed-coupling current probability. Only derivatives at zero will be needed.

Extend the complement spin means by zero on \(C\). Put
\[
 \delta_i^C(h)=m_i(h)-\widetilde m_i^C(h),\qquad
 B^C_h(i,j)=\operatorname{Cov}_h(\sigma_i,\sigma_j)
             -\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,h}
                         (\sigma_i,\sigma_j).
\]
Then \(\partial_i\log R_C=-\delta_i^C\) and
\[
 B^C_h(i,i)=\mathbf1_{\{i\in C\}}
             -2m_i(h)\delta_i^C(h)+(\delta_i^C(h))^2 .
 \tag{QTM6}
\]
The zero extension matters in this diagonal formula.

For the same finite log partition, the identity
\(\partial_i^2\log Z+(\partial_i\log Z)^2=1\)
follows from \(\sigma_i^2=1\). Differentiate in independently labelled directions \(X\) and \(\sigma_k\). Even if physical labels coincide, this gives
\[
 (\partial_i^2+2m_i(h)\partial_i)\operatorname{Cov}_h(X,\sigma_k)
 =-2\operatorname{Cov}_h(X,\sigma_i)
       \operatorname{Cov}_h(\sigma_k,\sigma_i).
\]
Applying the same differential expression to \(R_C^2\), using QTM6, yields
\(2R_C^2[(\delta_i^C)^2-\mathbf1_{\{i\in C\}}]\).
Thus QTM5 implies the original RP8 identity, one coordinate at a time and then summed with \(q_i\).

More precisely, set \(h_i=\sqrt{q_i}z_i\), with zero-rate fields identically zero, and define
\[
 d_C(z)_i=\sqrt{q_i}\delta_i^C(h),\qquad
 r(z)_i=\operatorname{Cov}_h(X,s_i),\qquad
 v(z)_i=\operatorname{Cov}_h(\sigma_k,s_i).
\]
With \(r(0)=f\) and \(v(0)=v\), the exact identity is
\[
 F_kE_{Q_k}\!\left[
 R_C(z)^2\{S_C-\|d_C(z)\|_2^2\}\right]
     =v(z)^{\mathsf T}r(z).
 \tag{QTM7}
\]
No source, root normalizer, current law or observation likelihood has been replaced. There are finitely many sets \(C\), so all field derivatives may pass through this expectation.

## 3. The required zero-field signs, with only repeated deleted pins

For a fixed \(C\), write
\[
 \bar A_C=\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,0}(s),
 \qquad B_C=A-\bar A_C,\qquad M_C=\operatorname{tr}B_C=S_C .
 \tag{QTM8}
\]
The standard zero-field free-domain GKS comparison gives
\(0\le\bar A_C\le A\) entrywise, including the diagonal convention on deleted sites. Thus \(B_C\) is entrywise nonnegative and symmetric. No positive-semidefinite order for \(B_C\) is used.

For any four weighted or unweighted physical spins at zero field, twice differentiating QTM5 with a one-spin source gives the fixed-matching bound
\[
 0\le-\kappa_4(Y_1,Y_2,Y_3,Y_4)
 \le2\operatorname{Cov}(Y_1,Y_2)\operatorname{Cov}(Y_3,Y_4).
 \tag{QTM9}
\]
Initially take each \(Y_i\) to be a physical spin: the exact expression is \(2G_{ab}\) times the appropriate original component mean of \(G_{cd}-\widetilde G_{\Lambda\setminus C}(c,d)\), between zero and \(G_{cd}\). A zero \(G_{ab}\) is treated before division. The one-spin test source here proves a deterministic cumulant inequality; it is not substituted for the task's source or law. Multilinearity extends the bound to any nonnegative linear spin observables, including \(X\) and the \(s_i\). Cumulant symmetry permits any chosen matching. Physical repetitions are ordinary repeated derivatives.

Define, without asserting a sign for its fully distinct entries,
\[
 D_C(a,b,c,d)=
 -\kappa_{4,0}(s_a,s_b,s_c,s_d)
 +\widetilde\kappa_{4,\Lambda\setminus C,0}(s_a,s_b,s_c,s_d).
\]
The repeated-spin identity at zero is
\[
 \kappa_{4,0}(Y_1,Y_2,s_j,s_j)
 =-2\operatorname{Cov}_0(Y_1,s_j)\operatorname{Cov}_0(Y_2,s_j).
\]
It holds also in the zero-extended complement: \(s_j^2\) there is the deterministic \(q_j\mathbf1_{\{j\notin C\}}\). Consequently,
\[
 D_C(a,b,j,j)
 =2\{A_{aj}A_{bj}-(\bar A_C)_{aj}(\bar A_C)_{bj}\}\ge0 .
 \tag{QTM10}
\]
This is the only deletion sign beyond \(B_C\ge0\) needed below. In particular it does not require the general monotonicity of \(-\kappa_4\) under coupling changes used in HM6. Four identical deleted pins give \(D_C(i,i,i,i)=2q_i^2\), as they should.

## 4. A positive double-Laplacian decomposition

Let \(\Delta=\sum_i\partial_{z_i}^2\), retaining zero-rate coordinates as zero derivatives. In this section abbreviate \(B_C,D_C,M_C\) by \(B,D,M\), and set
\[
 H(z)=R_C(z)^2,\qquad L(z)=M-\|d_C(z)\|^2 .
\]
Every derivative in this section is evaluated at \(z=0\). Spin flip makes \(H,L\) even and \(d_C\) odd. From the definitions,
\[
 H_{ab}=-2B_{ab},\qquad
 H_{abcd}=2D_{abcd}
       +4(B_{ab}B_{cd}+B_{ac}B_{bd}+B_{ad}B_{bc}),
\]
\[
 d_{u,a}=B_{ua},\quad d_{u,abc}=-D_{uabc},\qquad
 L_{ab}=-2(B^2)_{ab},
\]
\[
 L_{abcd}=2\sum_u
 (B_{ua}D_{ubcd}+B_{ub}D_{uacd}
   +B_{uc}D_{uabd}+B_{ud}D_{uabc}).
 \tag{QTM11}
\]
These count labelled derivative occurrences and remain exact for coincident indices.

Write
\[
 T_C=\sum_{i,j}D_C(i,i,j,j),\qquad
 U_C=\sum_{u,i,j}(B_C)_{ui}D_C(u,i,j,j).
 \tag{QTM12}
\]
Both are nonnegative by QTM10. Taking the full traces of QTM11 gives
\[
 \Delta H=-2M,\quad \Delta L=-2\operatorname{tr}B^2,\qquad
 \Delta^2H=2T_C+4M^2+8\operatorname{tr}B^2,\quad
 \Delta^2L=8U_C.
\]
For even scalar functions, the complete product formula at zero is
\[
 \Delta^2(HL)=M\Delta^2H+\Delta^2L
       +2(\Delta H)(\Delta L)+4\sum_{i,j}H_{ij}L_{ij}.
\]
Substitution yields the exact positive decomposition
\[
 \boxed{\ 
 \Delta^2(HL)
 =4M_C^3+16M_C\operatorname{tr}B_C^2
       +16\operatorname{tr}B_C^3+2M_CT_C+8U_C
 \ge4M_C^3 .\ }
 \tag{QTM13}
\]
Here \(\operatorname{tr}B_C^2=\sum_{ij}(B_C)_{ij}^2\ge0\), while
\(\operatorname{tr}B_C^3=\sum_{i,j,u}(B_C)_{ij}(B_C)_{ju}(B_C)_{ui}\ge0\)
uses entrywise nonnegativity, not a PSD claim. Every occurrence of \(D_C\) has a repeated pair, so QTM10 pays every asserted sign.

As an exact onsite consistency check, for one isolated spin with rate \(q\), \(H(z)L(z)=q\,\operatorname{sech}^4(\sqrt q\,z)\). Its fourth derivative is \(56q^3\), which equals all five terms of QTM13: \(4q^3+16q^3+16q^3+4q^3+16q^3\). This check uses no numerical program and is not a replacement for the general labelled calculation.

## 5. The repeated-spin sixth identity and the root/source derivative fees

For any nonnegative linear spin observable \(Y\), define
\[
 r^Y(z)_m=\operatorname{Cov}_h(Y,s_m),\qquad
 \gamma_m=r^Y(0)_m,\qquad
 P^Y_{mij}=-\kappa_{4,0}(Y,s_m,s_i,s_j)\ge0 .
 \tag{QTM14}
\]
All these definitions allow \(Y=\sigma_k\) and \(Y=X\). QTM9 gives, with either displayed matching available,
\[
 P^Y_{mij}\le2\gamma_iA_{mj},\qquad
 P^Y_{mij}\le2\gamma_jA_{mi}.
 \tag{QTM15}
\]

The finite repeated-spin identity needed at sixth order is
\[
 \kappa_{6,0}(Y_1,Y_2,Y_3,Y_4,s_j,s_j)
 =-2\sum_{\nu=1}^4
   \operatorname{Cov}_0(Y_\nu,s_j)
   \kappa_{4,0}(Y_1,\ldots,\widehat Y_\nu,\ldots,Y_4,s_j).
 \tag{QTM16}
\]
To prove it, give the four odd observables \(Y_\nu\) four independently labelled auxiliary directions in the finite log generating function \(K\). Differentiate
\(\partial_j^2K+(\partial_jK)^2=q_j\)
in all four directions and then set every field to zero. Spin flip kills odd cumulants. Only the \(1+3\) and \(3+1\) allocations of the four auxiliary derivatives between the two factors survive; their common factor is two. This proves QTM16 even if the physical observables or pins coincide. It is a finite derivative identity, not a higher-order cumulant monotonicity premise.

The second and fourth traced field derivatives of \(r^Y\) are consequently
\[
 \Delta r^Y(0)=-2A\gamma ,
\]
\[
 (\Delta^2r^Y(0))_m
 =8(A^2\gamma)_m+4\sum_{i,j}A_{ij}P^Y_{mij},
 \qquad
 0\le\Delta^2r^Y(0)\le16A^2\gamma .
 \tag{QTM17}
\]
Here is the complete contraction for the second line. Set
\((Y_1,Y_2,Y_3,Y_4)=(Y,s_m,s_i,s_i)\) in QTM16. The two fourth cumulants that have the repeated \(i\)-pin reduce exactly, giving
\[
 \begin{split}
 \kappa_{6,0}(Y,s_m,s_i,s_i,s_j,s_j)
 ={}&4\gamma_jA_{mi}A_{ij}
     +4A_{mj}\gamma_iA_{ij}
     +4A_{ij}P^Y_{mij}.
 \end{split}
\]
Each of the first two summed terms is \(4(A^2\gamma)_m\). For the last term, QTM15 gives
\[
 \sum_{i,j}A_{ij}P^Y_{mij}
 \le2\sum_{i,j}A_{ij}\gamma_iA_{mj}
 =2(A^2\gamma)_m.
\]
The first line of QTM17 is the traced fourth identity
\(\kappa_4(Y,s_m,s_i,s_i)=-2\gamma_iA_{mi}\).
All comparisons are entrywise, and no matrix trace or volume factor is substituted for these source contractions.

## 6. The constant 14 and a stronger retained positive budget

Let \(\Phi_k(z)=v(z)^{\mathsf T}r(z)\), the exact right side of QTM7. Both vector functions are even. The complete double-Laplacian product formula therefore gives
\[
 \begin{split}
 \Delta^2\Phi_k(0)
 ={}&v^{\mathsf T}\Delta^2r(0)
    +f^{\mathsf T}\Delta^2v(0)
    +2(\Delta v(0))^{\mathsf T}\Delta r(0)\\
    &+4\sum_{m,i,j}
       [\partial_i\partial_jv_m(0)]
       [\partial_i\partial_jr_m(0)] .
 \end{split}
 \tag{QTM18}
\]
The first three contributions are bounded respectively by
\[
 16\Theta_k,\qquad16\Theta_k,\qquad8\Theta_k .
\]
For the third one the equality is exact:
\(2(-2Av)^{\mathsf T}(-2Af)=8v^{\mathsf T}A^2f\).

The final contribution also keeps its source contraction. Its two derivative factors are
\(-P^{\sigma_k}_{mij}\) and \(-P^X_{mij}\). Use different fixed matchings in the two nonnegative factors:
\[
 P^{\sigma_k}_{mij}\le2v_iA_{mj},\qquad
 P^X_{mij}\le2f_jA_{mi}.
\]
Thus
\[
 4\sum_{m,i,j}P^{\sigma_k}_{mij}P^X_{mij}
 \le16\sum_{m,i,j}v_if_jA_{mj}A_{mi}
 =16\Theta_k .
 \tag{QTM19}
\]
Symmetry of \(A\) identifies the last matrix product. No separate estimate of a bubble \(\operatorname{tr}A^2\) is made.

Combining all four contributions gives the finite bound
\[
 0\le\Delta^2\Phi_k(0)\le56\Theta_k\le56F_k .
 \tag{QTM20}
\]
Apply \(\Delta^2\) to QTM7 and use the exact positive decomposition QTM13. Division only by the original \(4F_k>0\) proves
\[
 \boxed{\ 
 E_{Q_k}\!\left[
 S_C^3+4S_C\operatorname{tr}B_C^2+4\operatorname{tr}B_C^3
       +\frac{S_C}{2}T_C+2U_C\right]
 \le14\,\frac{\Theta_k}{F_k}\le14 .\ }
 \tag{QTM21}
\]
Every term in the bracket is nonnegative under the original law. In particular,
\[
 \boxed{\ E_{Q_k}S_C^3\le14\,\frac{v^{\mathsf T}A^2f}{F_k}\le14 .\ }
 \tag{QTM22}
\]
The same calculation gives
\(E_{Q_k}[S_C\|B_C\|_{\rm HS}^2]\le7/2\) and
\(E_{Q_k}\operatorname{tr}B_C^3\le7/2\).
These are original-root expectations, not pointwise component comparisons or moments under \(\Pi_0\). The factor \(F_k\) has been paid by QTM4 even for very small \(F_k\) and for \(q_k=0\).

If all relevant rates vanish, both sides before the final numerical constant are zero. Physical coincidences were retained throughout the labelled derivatives and all ordered sums. Zero correlations are handled before normalized component formulas. No number of vertices, degree bound, positive lower coupling, minimum source coefficient or minimum root covariance appears in the constant.

## 7. Tail, uniform-integrability and moment consequences

The established original-root first and second moments are
\[
 E_{Q_k}S_C=\frac{v^{\mathsf T}f}{F_k}\le1,\qquad
 E_{Q_k}[S_C^2+\|B_C\|_{\rm HS}^2]
       =\frac{2v^{\mathsf T}Af}{F_k}\le2 .
 \tag{QTM23}
\]
They are RP7 and the rooted DG5/CR4 consequences already available before this work; they are not new high-moment results here. For a direct check within the present notation, evaluate QTM7 at zero for the first equality. Apply one \(\Delta\) for the second: its left side is \(-2F_kE[M_C^2+\operatorname{tr}B_C^2]\), and its right side is \(-4v^{\mathsf T}Af\). QTM4 pays both bounds. Combining them with QTM22 gives, for every \(R>0\),
\[
 Q_k(S_C\ge R)\le
 \min\{1,R^{-1},2R^{-2},14R^{-3}\},
\qquad
 E_{Q_k}[S_C^2\mathbf1_{\{S_C>R\}}]\le14/R .
 \tag{QTM24}
\]
In particular the squared occupation masses are uniformly integrable over the entire admissible finite class and all roots with \(F_k>0\). This is stronger than a uniform second-moment bound.

For every real \(2\le p\le3\), Hölder interpolation gives the finite class bound
\[
 E_{Q_k}S_C^p
 \le(E_{Q_k}S_C^2)^{3-p}(E_{Q_k}S_C^3)^{p-2}
 \le2^{\,3-p}14^{\,p-2}.
 \tag{QTM25}
\]
For each fixed \(0<p<3\), the same third moment gives
\(E[S_C^p\mathbf1_{\{S_C>R\}}]\le14R^{p-3}\).
No uniform integrability at order three, uniform fourth moment, factorial moment recursion or positive exponential moment follows from this argument alone.

The already reviewed and actually accepted WPT family has third moments tending to \(3!=6\). Thus the best possible universal third-moment constant is at least six. This manuscript does not add another path example, claim that 14 is optimal, or identify that best constant. WPT already excludes every universal exponential parameter \(\lambda\ge1\); whether some fixed \(0<\lambda<1\) admits a universal finite exponential moment remains OPEN.

## 8. Source reading, exact formation and adoption scope

### 8.1 Direct source scope and the new theorem's proof dependencies

The ALB main, its complete independent review and actual author acceptance were personally read in full earlier in this continuous research task. They fix the same finite source/rate and complete \(Q_k\) interface. The present proof does not use ALB's observation-leaf enlargement, actual amplitude law or posterior Gram kernel as a substitute probability.

The RP main was freshly read in full, LF 1–155 and 156–266, from complete outputs. The GM main was freshly read in full, LF 1–145, 145–220 and 220–245. The HM main was freshly read in full, LF 1–135, 130–146, 145–330 and 330–386. Overlapping endpoints are stated literally. An earlier oversized combined retrieval was truncated and is not counted as any of these full reads.

RP §2's covariance identity and RP8's exact cancellation are reconstructed in Section 2 above from the finite component factorization and elementary path-color switch. QTM11–13 develop the direct repeated-pin trace of the field calculation in HM7–8. QTM16–19 use the same finite repeated-spin differentiation mechanism as HM9–11, but retain a root covariance vector and contract its traces directly. The new finite proof does not invoke GM8, HM6, HM12 or HM13 as black-box estimates. In particular it does not need HM6's general fourth-Ursell coupling-monotonicity premise; it proves only the repeated deleted-pin signs it uses.

The ALB upstream RP/AC/GL source families had not all been newly read in this task merely because the ALB three-file chain had been fully read. This manuscript's fresh full RP reading is identified above. No fresh full review or actual-author-reception reading of GM/HM is claimed here. Their manuscripts are mathematical formation predecessors, while each needed finite identity and contraction is rederived above. Their publication or old author-side check is not an independent vote for this manuscript.

The only ordinary ferromagnetic comparison used as an inherited theorem is the finite zero-field free-domain GKS two-point comparison, including zero extension on deleted pins. The elementary switching proof is fully reconstructed in Section 2 and is the same fixed-multigraph interface already read in own DG5. The own DG §§1–2 and §8 and CR §§1–2 through CR9 had been read at their complete stated scope during the WPT research. The exact rooted first and second moments in QTM23 are old RP7/DG5/CR4 results, not new claims to priority.

### 8.2 Exact direct identities

All local names in this table refer to /workspace/scratch/8adc72944d9b/. The first three are under peer_alb_reference/; RP is under peer_alb_upstream/. The GM/HM copies were obtained at their exact blobs and their local Git identities verified.

| Object | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| actual-magnitude-leaf-bridge.md | 28,662 / 493 | b4400e54db9bed08ecfa766231e6488c273d8264ae899311c7a035834e33d169 | 3f4efc6588e650fe86d9045d9a61c4f114cc09f0 |
| review-actual-magnitude-leaf-bridge.md | 32,903 / 297 | ad49bd29128c0070c8503e32da5e28fd0f1272ffbfb34557450d5cd1373d48f0 | d5297b8af1d29678f74aa3f7d76c14fdbf9846ad |
| batch46-alb-author-acceptance.md | 10,434 / 58 | 32a808246e34e52f23d325a8c6c74bd8968b1512e8504643a619835cde6b98cd | cde7a61ce498c955576af8161b2184b99620b412 |
| root-pair-posterior-budget.md | 15,923 / 266 | 58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf | 016dbf0d0bddadbda6910aa0f24852657732f497 |
| occupation-reference-initial-gram-component-mass.md | 14,343 / 245 | a562777b7e4b2077467308e5561388a1204bf49be929f62c175c92f43116e8a4 | 3a623935503eca062a0d958073babdc5ca7c5ee9 |
| occupation-reference-gram-component-second-moment.md | 22,820 / 386 | 235f38c338d7d2c5541ec207c3c319a1dca5421d1fc7835a31ff3f3a9e5db5fa | e49e6d0194262ef4b723a353cd68af2b90aeeeb9 |
| weighted-current-path-threshold.md | 24,731 / 440 | 276aa5e2bf9af95fc2a3dff41fbd3ab5e776e18880a4b1e0c1e757c31d6d75b4 | 7a86ec21b99b3ad9908685f18a752106fcceb916 |
| weighted-current-path-threshold-review.md | 13,622 / 132 | e7b8a8758c9f6883a841988b95474d49a385efbc783d6f02838f30293f6bf700 | 97467949f68098a05b26b06f9c111551e3747f9a |
| weighted-current-path-threshold-acceptance.md | 9,378 / 78 | 250bbeaa3357514aac66728e06a18f0d28efe0f85ceb354ab6fe0a2124cd65cd | 0459279a3f6d0b7cbe42a0325540608ba86d5f3e |

Own DG has Git blob 6588e76bc55a0061e3d1ac96c1085ee57b11a698, and own CR has Git blob e2b41cef0960af10d93c5560c8de8d2f83509f8d. Their files are deletion-geometry.md and complement-response.md in this unit's accepted snapshot. No new full review of those manuscripts is asserted.

The WPT main's exact prefreeze author self-read is recorded in its separate author-freeze; the present author subsequently read the full 132-LF designated nonauthor review and wrote and fully reread the actual 78-LF acceptance. Its sole use in this manuscript is the already paid lower bound six for a universal third-moment constant and the already paid exclusion of exponent parameters at least one.

### 8.3 Directed de-duplication and unadopted nearby contracts

Before this derivation, the author checked own accepted work titles and the direct DG/CR and magnetic-cluster contracts. Magnetic-cluster's MC12 is a physical FK total-source-squared-mass bound, so it is not a theorem about this \(Q_k\). The parent then supplied a file-title/blob inventory of 13 direct work subtrees at fixed main 604f48fa9ea582e9ca6f7bfa635d894f74d118e9. That inventory is navigation, not body reading. Repository keyword searches returned no hits; no conclusion about literature absence follows.

The following nearby bodies were read only at the stated direct-contract ranges, enough to identify their different laws or scale restrictions; they are not proof premises here:

| Direct title | Git blob | Actual body reading in this task |
|---|---|---|
| 3.3.3 all-order-proper-q-root-moments-from-separated-cycles.md | 3a7c1b81a05ca8a25c6e31e3af71d2bc53df47f4 | LF 1–105: four-mark proper-\(Q\), full Gaussian source mass, fixed \(\mathcal H_A\) family |
| 3.3.3 proper-q-root-moments-through-replica-overlap.md | a589ebce5961f52d3d856de9443937befba93aa9 | LF 1–90: four-mark proper-\(Q\), overlap-scale mass and exact coloring contract |
| 3.3.4 colored-root-bubble-third-moment-batch42.md | c0fef609e7f2159b1a5b83e183e11b78c0201e52 | LF 1–180: four-mark source sum, third mass moment with explicit unbounded bubble fee |
| 3.3.5 all-moment-source-defect-v2.md | 0e85d45c5261e3c6e2aacea9d8b41136e392f8dc | First 70 LF: actual observed source defect, not an original current mass moment |

MCE, current-certificate-exponential-tail-and-density-cost.md, Git blob a9f7d7894a63cdb9e1a93a2b29c556be119ec767, was read in full after WPT's freeze and before this new task. Its total raw \(C_N/V\), source-biased physical kernel and density assumptions are not substituted here. Its own review, reception and complete ancestors have not been newly read by this author. An exploratory colored-root route before the GM/HM intake left an unpaid total bubble; none of that route is used to establish QTM22.

### 8.4 Actual new formation and methods

The sole author of QTM's new rootwise trace proof is /root/source_split_review. Parent /root assigned the original-law high-moment question, later supplied bibliographic titles and exact blobs, and received a formed-result synopsis. The parent explicitly withheld proof steps or repairs to preserve a future nonauthor role. It did not supply the double-trace argument, the repeated-pin deletion sign, the \(56\) contraction or the \(F_k\) cancellation.

GM/HM name complex_strip_author and their 3.3.5 root as authors, with their author-side helpers retained in those manuscripts. Their work is credited above; it is not attributed to the current new author. This author formed the new rootwise consequence after the stated GM/HM body readings. The old TPA helper did not participate. The collaborator studying the actual joint Gram law exchanged source/scope information only and supplied no step of this new proof. Its later message about the general CJN statement is not an input to QTM10.

No mathematical program, finite-model search, simulation, symbolic checker or legacy checker was run for this new derivation. Python was used through uv only for administrative source-title filtering and exact file identity checks. The WPT navigation program belongs to its older formation record and was not rerun or used to certify QTM. No nonexistent general mathematics-program ban is asserted.

Only new scratch artifacts and explicitly unfrozen scratch notes are written. The exact source copies, WPT freezes, accepted snapshot, other units and remote objects remain unchanged. AGENTS2 was not read. The root AGENTS already read in this continuous task is blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a; the unit ENTRY and original input problem/README were read at task intake.

## 9. What this result does and does not close

QTM22 is a general finite original-root third-moment bound, and QTM24 pays uniform integrability of squared original-root occupation over the entire stated finite class. Its constants require neither a fixed scale family nor a root lower bound. It preserves the actual current support, physical source, rates and normalization.

It does not prove a uniform exponential moment, a fourth or all-order occupation bound, or a passage of the complete current law to infinite volume. The law in QTM21–25 is not the initial Gram-weighted \(\Pi_0\); still less is it the actual common-output kernel with its retained \(P^{-3}\) denominator. Any use toward that kernel needs its own complete comparison and source fees.

No conclusion is obtained about a positive critical fourth deficit, a non-Gaussian continuum amplitude, pure-power normalization, full real-mesh convergence, all Schwartz mixed moments, OS/clustering, smooth separated kernels or Möbius/SCT covariance. The original conjunction remains OPEN.

At author freeze this manuscript has zero complete independent review votes. A designated nonauthor must read the exact complete frozen proof before issuing its own review; the actual author must then read that review and record reception. This manuscript's finite theorem is not upgraded by its author's self-check or by any predecessor's vote.


