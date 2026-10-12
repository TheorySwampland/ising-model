# Root component mass under the original fourth Gram law

**Unit:** Ising 3.3.5. **Development:** 64. **Date:** 2026-10-12 UTC.
**Authors:** /root/higher_energy_oct12 and /root. The first author derived the traced contractions and original Gram payments. Root supplied the general repeated-pair identity, requested the second trace and checked the author-side scope and coefficients. These are author contributions. At author freeze this manuscript has **zero complete nonauthor review votes**.

For the original finite adapted source and observation rates, this note proves first and second moment bounds for the complete root component's observation mass under the **same initial four-current Gram law** \(\Pi_0\). The proofs retain the full component average before the fourth tensor is squared. The new inputs are complete three-index bounds for a trace of the sixth source tensor and two traces of the eighth source tensor. Their constants \(8\) and \(136\) are sharp in the finite adapted class. The resulting separate mass constants \(4\) and \(34\) are not claimed sharp.

The two traced tensor estimates pass to the original critical free state at every fixed real Gaussian scale. No infinite \(\Pi_0\) is constructed or assumed. No positive-time posterior fee, all-order relative energy estimate or original non-Gaussian conformal-limit conclusion is proved.

## 1. Finite experiment and statements

Let \(\Lambda\) be finite, with finite nonnegative pair couplings, zero external field and spins \(\sigma_x\in\{-1,1\}\). Missing pairs have zero coupling. Retain the full physical source and original rates
\[
 X_w=\sum_{x\in\Lambda}w_x\sigma_x,\qquad w_x\ge0,
 \qquad G_{ij}=E_0\sigma_i\sigma_j,\qquad F_i=E_0(X_w\sigma_i),
 \qquad q_i\ge0,
\]
\[
 q_iF_i\le\alpha w_i,\qquad \alpha\ge0.                       \tag{RT-1}
\]
Every physical source site is retained, including unobserved sites. Put
\[
 I_*:=\{i:q_i>0, F_i>0\},\qquad
 s_i=\sqrt{q_i}\sigma_i,\quad f_i=\sqrt{q_i}F_i,
 \quad A_{ij}=\sqrt{q_iq_j}G_{ij},\quad \rho=\|A\|_{\rm op},
                                                               \tag{RT-2}
\]
with matrix and tensor slots in \(I_*\). Section 2 justifies this restriction without removing coordinates from the original observation experiment. All sums use ordered occurrence labels and retain physical repetitions.

Use the signed zero-field tensors
\[
 \begin{split}
 a_{ijk}&=-\kappa_4(X_w,s_i,s_j,s_k),
       &P_{ijkl}&=-\kappa_4(s_i,s_j,s_k,s_l),\\
 H_{i_1\ldots i_5}&=\kappa_6(X_w,s_{i_1},\ldots,s_{i_5}),
       &Q_{i_1\ldots i_6}&=\kappa_6(s_{i_1},\ldots,s_{i_6}),\\
 K_{i_1\ldots i_7}&=-\kappa_8(X_w,s_{i_1},\ldots,s_{i_7}),
       &T_0&=\|a\|_{\rm HS}^2.
 \end{split}                                                  \tag{RT-3}
\]
The all-order physical sign and coupling monotonicity in [AM](all-order-coupling-monotonicity.md), AM-2 and AM-15, are the sign and deletion inputs. Only orders through eight and the fourth-order coupling cut are needed below. The separate AM proof, including its coincident-pin scope, supplies these inputs; no audited CJN auxiliary assertion is adopted here.

Define the complete remaining three-index tensors
\[
 L^{(1)}_{ijk}=\sum_x H_{ijkxx},\qquad
 L^{(2)}_{ijk}=\sum_{x,y}K_{ijkxxyy},
\]
\[
 b_1=2\alpha+6\rho,\qquad
 b_2=16\alpha^2+24\alpha\rho+96\rho^2.                        \tag{RT-4}
\]
In unscaled physical notation the two trace sums contain the factors \(q_x\) and \(q_xq_y\), respectively. They are sums of diagonal entries, followed by the HS norm over all three remaining free indices.

**Traced tensor theorem.** Under RT-1,
\[
 \boxed{\quad
 \|L^{(1)}\|_{\rm HS}\le b_1\sqrt{T_0}\le8\alpha\sqrt{T_0},
 \qquad
 \|L^{(2)}\|_{\rm HS}\le b_2\sqrt{T_0}\le136\alpha^2\sqrt{T_0}.
 \quad}                                                       \tag{RT-5}
\]
Both tensors are entrywise nonnegative. Therefore
\[
 0\le\langle a,L^{(r)}\rangle\le b_rT_0\quad(r=1,2).          \tag{RT-6}
\]
The same norm bounds hold for every deterministic source \(X_\eta\), \(0\le\eta\le w\), on the left, with the original \(w,q,F,\alpha,T_0\) on the right.

The original finite component and Gram laws are defined precisely in Section 5. For \(T_0>0\), their component observation mass is
\[
 M_C=\sum_{x\in C}q_x.
\]
The exact joint identities in Section 6 imply
\[
 \boxed{\quad
 E_{\Pi_0}M_C\le\alpha+3\rho\le4\alpha,
 \qquad
 E_{\Pi_0}M_C^2\le4\alpha^2+6\alpha\rho+24\rho^2
                  \le34\alpha^2.
 \quad}                                                       \tag{RT-7}
\]
The same inequalities hold for \(D\), by exchange symmetry. These are finite **initial-law** conclusions. The exact joint bounds also pay the additional nonnegative deletion and matrix contractions displayed below.

## 2. Source adaptation, signs and elementary fourth contractions

At finite nonnegative couplings, two sites connected by a path of positive couplings have a positive two-point function, as follows from the nonnegative current expansion with a path current. Thus a positive-coupling component has \(F_i=0\) precisely when it has no positive source weight. Its spins are independent of all positive-source components. A cumulant containing \(X_\eta\), \(0\le\eta\le w\), and a slot in such a component vanishes. A rate-zero slot vanishes by its scaling. This proves that all one-source tensors and their trace sums equal their restrictions to \(I_*\). The original observation record itself remains unchanged.

On \(I_*\), \(f_i>0\), and
\[
 (Af)_i=\sqrt{q_i}\sum_{j\in I_*}G_{ij}q_jF_j
       \le\alpha\sqrt{q_i}\sum_{j\in\Lambda}G_{ij}w_j
       =\alpha f_i.
\]
The positive-vector Schur test gives
\[
 \rho\le\alpha,
 \qquad P(f)\le\alpha a,
 \qquad P(Af)\le\alpha^2a,
 \qquad Q(f)\le\alpha H                                     \tag{RT-8}
\]
entrywise for the three tensor inequalities. For instance, the physical source represented by \(\sum_i f_is_i\) has coefficients \(q_iF_i\le\alpha w_i\); multilinearity and AM's physical fourth and sixth signs prove the two source contractions. The inequality for \(P(Af)\) then uses \(Af\le\alpha f\). These are contractions within the fixed experiment, without new source-specific adaptation.

For every matching of four labelled occurrences, the original root identity and its second deletion difference give
\[
 0\le P_{ijkl}\le2A_{ij}A_{kl}.                              \tag{RT-9}
\]
Indeed AM-12 for the physical marked pair \((i,j)\) gives twice the root average of the covariance difference at \((k,l)\), which lies between zero and \(G_{kl}\). The component measure has mass \(G_{ij}\). Multiplication by the four square-root rates proves RT-9, including repeated pins and zero-correlation channels. Permutation gives every matching.

With row indices \((i,j)\) and column indices \((k,l)\), choose the cross matching:
\[
 0\le P_{ij,kl}\le2A_{ik}A_{jl},\qquad
 \|P_{2|2}\|_{\rm op}\le2\rho^2.                            \tag{RT-10}
\]
To prove the operator bound for a signed input, replace that input by its coordinatewise absolute value and dominate its image by \(2(A\otimes A)|v|\). This uses the ordinary operator norm of \(A\otimes A\), not a positive-semidefinite assertion about \(P_{2|2}\).

The spin-square identity supplies exact repeated fourth entries:
\[
 a_{ixx}=2f_xA_{ix},\qquad P_{ijxx}=2A_{ix}A_{jx}.             \tag{RT-11}
\]
The first two centered fourth-moment terms cancel because \(s_x^2=q_x\) is constant; the remaining two pairings give these formulas. No division by a rate is involved.

## 3. The first complete trace

Differentiate the identity \(\partial_{z_x}^2\log Z+(\partial_{z_x}\log Z)^2=q_x\) in the four labelled fields of \((X_w,s_i,s_j,s_k)\), at zero. Here \(z_x\) is the field coordinate paired with \(s_x\); an auxiliary source coordinate adds the physical weights of \(X_w\). The odd-subset product rule gives
\[
 H_{ijkxx}
 =2f_xP_{xijk}
   +2\{A_{xi}a_{xjk}+A_{xj}a_{xik}+A_{xk}a_{xij}\}.
                                                               \tag{RT-12}
\]
Coinciding sites in the four other occurrences do not change the product rule. The two displayed copies from the two identical added occurrences are retained as labelled terms.

Let \(A_\ell\) act on slot \(\ell\) of a three-index tensor. Summing RT-12 gives the exact identity
\[
 \boxed{\quad
 L^{(1)}=2P(f)+2(A_1+A_2+A_3)a.
 \quad}                                                       \tag{RT-13}
\]
Since \(\|A_\ell\|=\rho\), RT-8 and the triangle inequality prove the first bound in RT-5.

One further weighted sixth contraction is needed for the second trace. Put
\[
 C^H_{ijk}=\sum_{x,y}A_{xy}H_{ijkxy}.
\]
The fourth coupling cut from AM-19, with extra pair \((x,y)\) and remaining occurrences \((X_w,s_i,s_j,s_k)\), gives
\[
 H_{ijkxy}\le f_xP_{yijk}+f_yP_{xijk}
  +\sum_{r\in(i,j,k)}\{A_{xr}a_{y,(i,j,k)\setminus r}
                         +A_{yr}a_{x,(i,j,k)\setminus r}\}.
                                                               \tag{RT-14}
\]
Expand the physical source before using coupling monotonicity. For \(x=y\), AM-21 gives equality. After multiplication by \(A_{xy}\) and summation, the two covariance factors meet on a summed index, so
\[
 0\le C^H\le2P(Af)+2\{(A^2)_1+(A^2)_2+(A^2)_3\}a,
\]
\[
 \boxed{\quad \|C^H\|_{\rm HS}
       \le(2\alpha^2+6\rho^2)\sqrt{T_0}.\quad}               \tag{RT-15}
\]
No full covariance trace is introduced by this contraction.

## 4. Two complete traces of the eighth source tensor

Apply the repeated-pair identity to \(K_{ijkxxyy}\) along the two labelled \(x\) occurrences. The other six labelled occurrences are \((X_w,s_i,s_j,s_k,s_y,s_y)\). The product rule has twelve \(1+5\) terms and twenty \(3+3\) terms. We account for them before summing over \(x,y\).

### 4.1. The two source-covariance terms

The two terms are \(f_xQ_{xijkyy}\). After summation, RT-8 gives entrywise domination by \(2\alpha L^{(1)}\). Their total norm is at most
\[
 2\alpha b_1\sqrt{T_0}.                                    \tag{RT-16}
\]

### 4.2. The ten ordinary covariance terms

If the remaining covariance occurrence is one of \(i,j,k\), there are six terms. Their sum is exactly \(2(A_1+A_2+A_3)L^{(1)}\), hence has norm at most
\[
 6\rho b_1\sqrt{T_0}.                                      \tag{RT-17}
\]
If it is one of the two \(y\) occurrences, there are four terms, each equal after summation to \(C^H\). RT-15 pays their combined norm by
\[
 4(2\alpha^2+6\rho^2)\sqrt{T_0}.                            \tag{RT-18}
\]
The two \(y\) occurrences remain different labels even when their common physical site also coincides with \(x\) or a free index.

### 4.3. The twenty fourth-product terms

The source-containing fourth factor chooses two occurrences from the five-element labelled list \((i,j,k,y,y)\). The two source-block placements give an additional factor two. Let \(r\) be the number chosen from \((i,j,k)\). The cases \(r=0,1,2\) contain respectively \(2,12,6\) terms.

For \(r=0\), a representative summed tensor is
\[
 \sum_{x,y}a_{xyy}P_{xijk}=2P(Af)_{ijk},
\]
by RT-11. Each of the two terms has norm at most \(2\alpha^2\sqrt{T_0}\). Their total cost is
\[
 4\alpha^2\sqrt{T_0}.                                      \tag{RT-19}
\]

For \(r=1\), a representative is
\[
 Z_{ijk}=\sum_{x,y}a_{ixy}P_{jkxy}.                          \tag{RT-20}
\]
View \(a\) as a matrix with row \(i\) and columns \((x,y)\). This is its product with the balanced fourth operator. RT-10 gives \(\|Z\|\le2\rho^2\sqrt{T_0}\). Every other term is a permutation of the remaining three free slots. The twelve terms therefore cost
\[
 24\rho^2\sqrt{T_0}.                                       \tag{RT-21}
\]

For \(r=2\), a representative is
\[
 \sum_{x,y}a_{xij}P_{xkyy}
   =2\sum_x a_{xij}(A^2)_{xk},
\]
again by RT-11. Each term has norm at most \(2\rho^2\sqrt{T_0}\), and the six terms cost
\[
 12\rho^2\sqrt{T_0}.                                       \tag{RT-22}
\]

### 4.4. The combined bound

All the terms just listed are nonnegative. Applying the norm triangle inequality and adding RT-16--22 gives
\[
 \begin{split}
 \|L^{(2)}\|
 &\le\{(2\alpha+6\rho)b_1
        +4(2\alpha^2+6\rho^2)
        +4\alpha^2+36\rho^2\}\sqrt{T_0}\\
 &=\{16\alpha^2+24\alpha\rho+96\rho^2\}\sqrt{T_0}.
 \end{split}                                                  \tag{RT-23}
\]
This proves the second bound in RT-5. The argument explicitly pays the sum over both repeated pairs. A bound for the full eighth HS tensor alone would not justify this trace: on a growing index set, diagonal summation is not a uniformly bounded map on the unweighted HS space.

## 5. The unchanged initial component and Gram laws

We use exactly [RP](../root-pair-posterior-budget.md), RP1--3, with the rate factors absorbed into the deletion matrix. To make the normalization inspectable, use
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 e^{\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i},
 \qquad Z_\varnothing=1.
\]
Let \(W_{xk}(C)\) sum the original source-plus-vacuum current weights on the induced graph \(C\), with sources \((\{x\}\triangle\{k\},\varnothing)\), whose complete union component is all of \(C\), containing both marked endpoints. When \(x=k\), the parity sources cancel but the root stays marked; \(W_{kk}(\{k\})=1\). Write
\[
 \omega_{xk}(C)=
 W_{xk}(C)Z_{\Lambda\setminus C}(0)^2/Z_\Lambda(0)^2,
 \qquad
 \mathbb Q_k(C)=F_k^{-1}\sum_x w_x\omega_{xk}(C),
                                                               \tag{RT-24}
\]
only for \(F_k>0\). AM-7 shows \(\sum_C\omega_{xk}(C)=G_{xk}\), hence normalizes \(\mathbb Q_k\). All positive source sites, including unobserved ones, are included in the physical sum in RT-24. For each active \(k\), retain independent \(C,D\) under \(\mathbb Q_k\otimes\mathbb Q_k\) before the Gram weighting.

Complement observables are extended by zero on the deleted component. Set
\[
 B_C=\operatorname{Cov}_\Lambda(s)-\operatorname{Cov}_{C^c}(s),
 \quad D_C^{(4)}=P_\Lambda-P_{C^c},
 \quad D_C^{(6)}=Q_\Lambda-Q_{C^c}.                           \tag{RT-25}
\]
These are entrywise nonnegative by AM-15. This includes a deleted repeated spin: its complement argument is zero, while its full cumulant is retained. The matrices \(B_C\) are symmetric; no positive-semidefinite claim about them is needed.

Every component in \(\mathbb Q_k\) lies in a positive-coupling component carrying positive source weight. The full and deleted models agree on each independent source-free component. An entry of \(B_C\), \(D_C^{(4)}\) or \(D_C^{(6)}\) with a pin in such a component is zero: either all pins lie in that unchanged independent component, or the cumulant splits between independent components. Thus restricting these operators to \(I_*\) removes only zero blocks and changes neither the original Gram \(g\), \(T_0\), nor \(\Pi_0\). Arbitrarily large rates in source-free components do not enter the \(\rho\) of RT-2; their actual observations are still retained.

At zero field every retained spin has variance one. Therefore
\[
 (B_C)_{xx}=q_x\mathbf1_{\{x\in C\}},\qquad
 M_C=\operatorname{Tr}B_C=\sum_{x\in C}q_x.                  \tag{RT-26}
\]
The sum may be taken over all original observed sites: a component attached to a positive source cannot enter one of the independent source-free positive-coupling components excluded from \(I_*\).

The exact original root identity in scaled fields is
\[
 \operatorname{Cov}_z(X_w,s_k)
   =f_k E_{\mathbb Q_k}R_C(z)^2,
 \qquad
 R_C=\frac{Z_{C^c}(h)/Z_{C^c}(0)}{Z_\Lambda(h)/Z_\Lambda(0)},
 \quad h_i=\sqrt{q_i}z_i.
                                                               \tag{RT-27}
\]
Consequently \(a_{k,ij}=2f_kE_{\mathbb Q_k}(B_C)_{ij}\). Put
\[
 g(C,D)=\langle B_C,B_D\rangle_{\rm HS},\qquad
 d\Pi_0(k,C,D)=\frac{4f_k^2}{T_0}\,g(C,D)
              \,d\mathbb Q_k(C)d\mathbb Q_k(D).              \tag{RT-28}
\]
If \(I_*\ne\varnothing\), RT-11 gives \(a_{kkk}=2q_k^{3/2}F_k>0\), so \(T_0>0\). Both components contain the active root, whence \(g(C,D)\ge q_k^2>0\). Squaring the root **mean** and then summing normalizes RT-28. This is the original RP3 law; it is not a new component bias, the actual posterior component law, or a one-current odd-component law.

If \(I_*\) is empty, all one-source tensors and trace tensors are zero. The unnormalized RT-5--6 apply, and no \(\Pi_0\) or quotient by \(T_0\) or \(g\) is formed. This covers zero source and \(\alpha=0\).

## 6. Exact first and second joint Gram budgets

For a fixed component, define the two nonnegative matrices
\[
 R_C^{[4]}{}_{ij}=\sum_x D_C^{(4)}{}_{ijxx},\qquad
 R_C^{[6]}{}_{ij}=\sum_{x,y}D_C^{(6)}{}_{ijxxyy}.              \tag{RT-29}
\]
The use of \(R_C^{[4]},R_C^{[6]}\) for these traced matrices is separate from the scalar field ratio \(R_C(z)\) in RT-27.

### 6.1. One trace

The four labelled derivatives of \(R_C(z)^2\) have the even-partition polynomial \(2D_C^{(4)}+4\sum_{3\text{ pairings}}B_C\otimes B_C\), by AM-10--13. Applied to \((i,j,x,x)\) and summed over \(x\), this is exactly
\[
 L^{(1)}_{k,ij}
   =2f_kE_{\mathbb Q_k}
       [R_C^{[4]}+2M_CB_C+4B_C^2]_{ij}.                    \tag{RT-30}
\]
The three pairings give \(B_{ij}B_{xx}+2B_{ix}B_{jx}\). Ordinary matrix multiplication accounts for the second term after summation, even though \(B_C\) need not be PSD.

Taking the inner product with \(a\), keeping the two original component means, and using RT-28 gives the exact identity and bound
\[
 \boxed{\quad
 \frac{\langle a,L^{(1)}\rangle}{T_0}
 =E_{\Pi_0}\left[
       \frac{\langle B_D,R_C^{[4]}\rangle}{g}
       +2M_C+4\frac{\langle B_D,B_C^2\rangle}{g}\right]
 \le2\alpha+6\rho.
 \quad}                                                       \tag{RT-31}
\]
All three displayed terms are nonnegative. Dropping the other two proves the first inequality in RT-7.

### 6.2. Two traces: all fifteen pair partitions

Let \(\Gamma_C\) be the summed product from the fifteen labelled pair partitions of \((i,j,x,x,y,y)\). Hand grouping gives
\[
 \boxed{\quad
 \Gamma_C
 =B_C\{M_C^2+2\|B_C\|_{\rm HS}^2\}
      +4M_CB_C^2+8B_C^3.
 \quad}                                                       \tag{RT-32}
\]
Here is the complete count. If \(i\) and \(j\) are paired, the other four labels have one \(xx,yy\) pairing and two cross \(xy,xy\) pairings; these give the first bracket. If \(i,j\) attach to the two occurrences of the same summed site, there are two assignments for \(x\) and two for \(y\), giving \(4M_CB_C^2\). If they attach to different summed sites, there are four assignments for each orientation, giving \(8B_C^3\). The counts \(1+2+4+8=15\) are over labels, also when the summed physical sites coincide.

Let \(J_C^{[24]}\) be the summed product from the fifteen labelled \(2+4\) partitions, with the size-two block assigned to \(B_C\) and the size-four block to \(D_C^{(4)}\):
\[
 (J_C^{[24]})_{ij}
 =\sum_{x,y}\sum_{\pi\in\mathcal P_{2,4}(i,j,x,x,y,y)}
       (B_C\otimes_\pi D_C^{(4)})_{ijxxyy}.                 \tag{RT-33}
\]
For an explicit matrix form, set
\[
 d_C=\sum_{x,y}D_C^{(4)}{}_{xxyy},\qquad
 (E_C)_{ij}=\sum_{x,y}(B_C)_{xy}D_C^{(4)}{}_{ijxy}.
\]
Then all fifteen terms are
\[
 J_C^{[24]}
 =d_CB_C+2M_CR_C^{[4]}+4E_C
       +4\{B_CR_C^{[4]}+R_C^{[4]}B_C\}.                    \tag{RT-34}
\]
The size-two block is respectively \(ij\) (one choice), \(xx\) or \(yy\) (two), a cross \(xy\) pair (four), or a free label with a summed label (eight). Every summand in RT-33--34 is entrywise nonnegative.

The six-derivative root polynomial has coefficients \(2,4,8\) for the \(6\), \(2+4\), and \(2+2+2\) families. Thus RT-27 gives exactly
\[
 L^{(2)}_{k,ij}
  =2f_kE_{\mathbb Q_k}
       [R_C^{[6]}+2J_C^{[24]}+4\Gamma_C]_{ij}.              \tag{RT-35}
\]
Taking the original Gram inner product yields
\[
 \boxed{\quad
 \frac{\langle a,L^{(2)}\rangle}{T_0}
 =E_{\Pi_0}
   \frac{\langle B_D,R_C^{[6]}+2J_C^{[24]}+4\Gamma_C\rangle}{g}
 \le16\alpha^2+24\alpha\rho+96\rho^2.
 \quad}                                                       \tag{RT-36}
\]
Equivalently the same left side is the expectation of the sum
\[
 \begin{split}
 &\frac{\langle B_D,R_C^{[6]}\rangle}{g}
  +2\frac{\langle B_D,J_C^{[24]}\rangle}{g}
  +4M_C^2+8\|B_C\|_{\rm HS}^2\\
 &\hspace{8mm}
  +16M_C\frac{\langle B_D,B_C^2\rangle}{g}
  +32\frac{\langle B_D,B_C^3\rangle}{g}.
 \end{split}                                                  \tag{RT-37}
\]
All six terms are nonnegative. Keeping only \(4M_C^2\) proves the second inequality in RT-7. Keeping any of the other terms gives its displayed joint payment under exactly the same measure. No lower bound on a deletion matrix in the PSD order is used. In particular \(\operatorname{Tr}(B_C^2)=\|B_C\|_{\rm HS}^2\) uses symmetry, while nonnegativity of entries makes \(B_C^2,B_C^3\) entrywise nonnegative.

These identities never replace \(\|E_{\mathbb Q_k}B_C\|^2\) by \(E_{\mathbb Q_k}\|B_C\|^2\). The same \(C,D\) component law and root weights that normalized \(T_0\) remain in every expression.

## 7. Sharp traced constants and source cube

For one unbiased spin, take \(X_w=w\sigma\), \(w>0\), \(s=\sqrt q\sigma\), \(q>0\), and \(\alpha=\rho=q\). The repeated-spin identities give
\[
 a=2wq^{3/2},\qquad H=16wq^{5/2},\qquad K=272wq^{7/2}.
\]
For the last coefficient, the sixth repeated-pair cut has twelve \(1+5\) products of sizes \(1\) and \(16\), and twenty \(3+3\) products of sizes \(2\) and \(2\): \(12\cdot16+20\cdot4=272\). Therefore
\[
 L^{(1)}=8q\,a,\qquad L^{(2)}=136q^2a.                     \tag{RT-38}
\]
This proves sharpness of \(8\) and \(136\) in RT-5 and the corresponding joint upper constants in RT-31 and RT-36. It makes no optimality assertion for the separate mass constants in RT-7.

In the same example, \(C=D\) is the marked singleton, \(B=q\), \(M=q\), \(R^{[4]}=2q^2\), \(R^{[6]}=16q^3\), \(J^{[24]}=30q^3\), and \(\Gamma=15q^3\). The first joint expression is \((2+2+4)q=8q\), and the second is \((16+60+60)q^2=136q^2\). This independently checks the actual root coefficients. The separate mass inequalities are strict in this example.

AM's physical sixth and eighth signs and source linearity give, entrywise,
\[
 0\le L^{(r)}(X_\eta)\le L^{(r)}(X_w)\qquad
       (0\le\eta\le w,\ r=1,2).                            \tag{RT-39}
\]
This proves the deterministic source-cube form of RT-5. Its right side and the \(\Pi_0\) used above always belong to the original upper source \(w\). We do not assign a new component law or normalization to each \(\eta\).

## 8. Fixed real Gaussian scales: tensors and finite laws

At each fixed real \(R\ge1\), retain the original critical free state on \(\mathbb Z^3\) and
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 \lambda_R=(G*w_R)_0,\quad q_{R,i}=w_R(i)/\lambda_R,
 \quad V_R=E_0X_R^2.                                      \tag{RT-40}
\]
The existing all-real-scale calibration is recorded with its proof in [R6](../restart-2026-10-11-2224/sixth-energy-without-coupling-monotonicity.md), R6-26--27. Positivity of the covariance spectral measure and of the lattice Gaussian Fourier transform gives \((G*w_R)_i\le\lambda_R\), hence \(q_{R,i}F_{R,i}\le w_R(i)\). Also
\[
 W_R=\sum_xw_R(x)<\infty,\qquad
 1\le\lambda_R\le W_R,
 \qquad Q_R^{\rm rate}:=\sum_iq_{R,i}<\infty.                \tag{RT-41}
\]
No critical exponent or selected subsequence of scales is an input to this calibration.

Take genuine free boxes \(\Lambda_n\uparrow\mathbb Z^3\) and observed subsets \(I_n\subseteq\Lambda_n\) increasing to the full lattice. In every box use the whole source restricted to the box and the unchanged \(q_{R,i}\) on observed sites. Free correlation comparison gives \(F_i^{(n)}\le F_{R,i}\), so RT-1 holds with \(\alpha=1\). There is no box-dependent or observation-dependent \(\lambda\).

Let \(A_R\) be the complete covariance matrix of \((\sqrt{q_{R,i}}\sigma_i)_i\). Its entries are bounded by \(\sqrt{q_{R,i}q_{R,j}}\), so it is HS at fixed \(R\); the positive-vector Schur argument gives \(\rho_R:=\|A_R\|\le1\). Every zero-extended finite observation covariance is entrywise bounded by \(A_R\), so its operator norm is at most \(\rho_R\). Thus one may use \(b_1=2+6\rho_R\), \(b_2=16+24\rho_R+96\rho_R^2\) uniformly in the boxes.

Here the traced tensors pass by dominated convergence, not by an unproved continuity of the trace map on HS tensors. A finite \(d\)-spin cumulant obeys the uniform absolute bound
\[
 C_d=\sum_{\pi\in\mathcal P_d}(|\pi|-1)!<\infty
\]
from its finite moment-partition formula. Source summability and free cylinder convergence therefore give each fixed one-source cumulant limit. For \(r=1,2\), after zero extension the absolute traced entries are dominated by
\[
 C_{2r+4}W_R\,(Q_R^{\rm rate})^r
        \sqrt{q_{R,i}q_{R,j}q_{R,k}}.                       \tag{RT-42}
\]
First use summability of the source and trace indices for fixed \((i,j,k)\); then square RT-42 and sum over the three free indices. This is a summable dominator at each fixed \(R\), proving convergence of the traced tensors in \(\ell^2((\mathbb Z^3)^3)\). The fourth tensor converges there as well, using \(4W_R\sqrt{q_{R,i}q_{R,j}q_{R,k}}\). In particular its energy tends to the original \(T_{4,R}=6V_RJ_3(R)\).

With the obvious full-source definitions of \(L_R^{(1)},L_R^{(2)}\), RT-5--6 give
\[
 \boxed{\quad
 \|L_R^{(1)}\|^2\le(2+6\rho_R)^2T_{4,R}\le64T_{4,R},
 \qquad
 \|L_R^{(2)}\|^2\le(16+24\rho_R+96\rho_R^2)^2T_{4,R}
                     \le136^2T_{4,R}.
 \quad}                                                       \tag{RT-43}
\]
The inner-product forms pass too, and the deterministic full coefficient cube \(0\le\eta\le w_R\) retains the original right side by the same argument. The numerical upper constants are independent of \(R\). No uniform rate of this fixed-scale convergence is asserted.

In every finite free box with a nonzero source tensor, RT-31 and RT-36 are exact original finite \(\Pi_0^{(n)}\) identities and RT-7 gives \(E M_C\le4\), \(E M_C^2\le34\). These uniform finite statements do **not** identify a limiting component law, prove convergence of its deletion tensors or supply an infinite Gram-biased measure. RT-43 is an ordinary tensor conclusion; no infinite \(\Pi_0\) is invoked in its proof.

## 9. Contribution and remaining gap

The complete trace payments in RT-13--23 give initial information that a full HS bound alone cannot supply. Root polarization then places both component mass moments and all additional RT-31 / RT-37 terms in the original fourth Gram law, with its actual mean-before-square normalization. The full repeated-label counts produce the sharp traced constants while preserving the separate nonnegative components of each joint estimate.

This note stops at the first two mass moments and the displayed first two traced identities. It proves no general \(\|\kappa_{2m}(X_w,s^{\otimes(2m-1)})\|^2\le c_m^2\alpha^{2m-4}T_0\) recurrence, no all-order growth control and no exponential moment for \(M_C\) under \(\Pi_0\). The single-spin values at two more orders are not an all-order proof.

At positive observation time, RP5 still contains the one actual-output density, its joint deleted likelihood factor, and the posterior Hessian Gram contraction. The present initial mass moments do not control that expression or the weighted eighth fee RF39 in [the relative sixth flow](relative-sixth-flow.md). No time Taylor summation or positive-time extension is inferred. The original non-Gaussian full scaling limit, normalization, OS and Möbius covariance conjunction remains **OPEN**.

### Source and author process

AM supplies the self-contained complete-root identity, physical signs, deletion signs and coupling cut. The original RP1--3 law is reproduced in the same scaled notation. Development 55's [eighth energy note](../restart-2026-10-11-2224/eighth-cumulant-relative-energy.md) was completely read as the earlier zero-field tensor / Gram architecture; its \(2/12/6\) labelled grouping suggested the corresponding traced grouping, which is proved here. Its old conditional theorem is not used as a substitute for RT-23, and its historical input hold is unchanged. R6 supplies the already proved original fixed-real-scale calibration and genuine free-box interface. Exact identities and bounded reading scopes are in the accompanying source record.

All mathematics, including the repeated-pair cuts, matrix contractions and partition counts, was derived and checked by hand. Code was confined to text, UTF-8, JSON, paths and hashes. No mathematical program, enumeration program, symbolic calculation, numerical experiment or simulation was run. Only this manuscript and its authorized source record are written by this author. Earlier frozen files, other units, root guides, human STATUS and Git references are unchanged. The separate Development 62 candidate was not read during this authorship.
