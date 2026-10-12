# Sharp sixth-cumulant frames and the mixed sixth fee

**Unit:** Ising 3.3.5. **Development:** 57. **Date:** 2026-10-12 UTC.
**Principal author:** /root/higher_energy_oct12. **Coauthor:** /root. Root proposed the physical-single-source root estimate as the starting point. The principal author verified it and derived all new frame, resolvent-weight, and mixed-contraction arguments below. Their checks are author checks. The earlier Development 56 proof and Development 55 conditional algebra were read with their stated scopes. This new author package has **zero complete nonauthor votes at author freeze**. The independent-review status, if later changed, belongs in a separate review and intake record.

Let \(s_i=\sqrt{q_i}\sigma_i\) be any finitely many scaled observations of a finite zero-field ferromagnetic pair Ising model, let \(A=\operatorname{Cov}_0(s)\), and let \(\rho=\|A\|_{\rm op}\). Write
\[
 P_{ijkl}=-\kappa_{4,0}(s_i,s_j,s_k,s_l),\qquad
 Q_{ijklmn}=\kappa_{6,0}(s_i,s_j,s_k,s_l,s_m,s_n).
\]
For every nontrivial flattening of the complete ordered sixth tensor,
\[
 \boxed{\quad
 \|Q_{p\mid6-p}\|_{\ell^2(I^p)\to\ell^2(I^{6-p})}
 \le16\rho^3,\qquad 1\le p\le5 .
 \quad}                                                        \tag{SF-1}
\]
All physical collisions are included. The constant 16 is attained by one spin in every flattening. There is no source-adaptation assumption in SF-1.

In the original adapted-source setting of Developments 55--56, put
\(a_{ijk}=-\kappa_{4,0}(X_w,s_i,s_j,s_k)\) and \(T_0=\|a\|^2\). The mixed fee has the stronger bound
\[
 \boxed{\quad
 0\le I_6:=\sum_{abcdef}Q_{abcdef}a_{abc}a_{def}
 \le16\rho^3T_0\le16\alpha^3T_0 .
 \quad}                                                        \tag{SF-2}
\]
This removes the coupling-monotonicity premise from that particular input in Development 55, while retaining the complete six-index contraction and the original \(T_0\). The source cube and the original fixed-real-scale critical tensor are treated below.

The proof uses the exact finite original-root covariance identity, the usual fourth-current estimate, and the independently proved physical sixth sign from Development 56. It uses neither H4Mon nor H6Mon. It does not supply an eighth-order tensor bound, a deletion-Gram sign, a mixed-posterior-field estimate, or the original fixed-positive-observation-strength relative budget. The original non-Gaussian conformal-limit conjunction remains **OPEN**.

## 1. Finite model, indices, and two established inputs

Let \(\Lambda\) be a finite loopless graph with finite pair couplings \(J_{uv}\ge0\) and zero external field. Missing edges have coupling zero. Observations may be made at any subset of its vertices; all unobserved physical spins remain in the model. Fix \(q_i\ge0\) and discard only rate-zero observation coordinates. Thus \(I=\{i:q_i>0\}\) in the general frame theorem. Define
\[
 G_{ij}=E_0\sigma_i\sigma_j,\qquad
 s_i=\sqrt{q_i}\sigma_i,\qquad
 A_{ij}=\sqrt{q_iq_j}G_{ij},\qquad \rho=\|A\|_{\rm op}.
                                                               \tag{SF-3}
\]
The matrix \(A\) is symmetric, positive semidefinite, and entrywise nonnegative. It is the covariance of the full model on the stated observation coordinates. It is not the covariance of the induced graph on \(I\).

A tensor entry is labelled by occurrences. In particular, a partition of six labels retains six labels even if some or all corresponding physical sites coincide. Every sum and every Hilbert-space norm below is over complete **ordered** tuples. For example,
\[
 (Q_{2\mid4}v)_{a c d e}=\sum_{x b}Q_{x a b c d e}v_{x b}.
                                                               \tag{SF-4}
\]
Changing the order within an input or output list is an isometry of the corresponding ordered-tuple space. The adjoint of one flattening is the complementary flattening after such permutations.

The exact finite root identity used in [Development 56, R6-15--18](../restart-2026-10-11-2224/sixth-energy-without-coupling-monotonicity.md) has no source-adaptation premise. Its two required consequences are recalled in Section 2, specialized to a physical single source. The second input is the independently proved sign
\[
 \kappa_{6,0}(\sigma_{j_1},\ldots,\sigma_{j_6})\ge0
                                                               \tag{SF-5}
\]
for all labelled physical tuples, repeated pins, and zero couplings. Development 56, Section 2, gives the complete three-replica proof, credited there to Sylvester's 1975 theorem and method. That sign proof uses no coupling derivative. It therefore gives \(Q\ge0\) for the present nonnegative scalings. No unverified all-order sign or coupling-monotonicity theorem is adopted here.

Different positive-coupling connected components of the physical graph are independent. A joint cumulant whose arguments include spins in different such components vanishes. This elementary independence fact will handle zero pair channels and the null blocks in the balanced-frame proof. In a single physical connected component, \(G_{ij}>0\) for any two vertices: the high-temperature expansion contains a positive-weight path contribution. This remains true when the path passes through unobserved vertices.

## 2. A pure sixth upper bound from the unchanged root law

Fix two observation occurrences \(x,a\in I\). If \(G_{xa}>0\), take the physical single source \(X=s_x\), root \(a\), and the original source-plus-vacuum current law. Concretely, with
\[
 Z=2^{-|\Lambda|}\sum_\sigma
          e^{\sum_{uv}J_{uv}\sigma_u\sigma_v},\qquad
 W_J(\mathbf n)=\prod_e\frac{J_e^{n_e}}{n_e!},
\]
the pair of currents has weight
\[
 \frac{W_J(\mathbf n^1)W_J(\mathbf n^2)}{G_{xa}Z^2},\qquad
 \partial\mathbf n^1=\{x\}\mathbin\triangle\{a\},\qquad
 \partial\mathbf n^2=\varnothing .
                                                               \tag{SF-6}
\]
Retain the complete union component \(C\) of the marked root \(a\), and denote its law by \(\mathbb Q^{x,a}\). When \(x=a\), the parity source cancels but the marked root and singleton-root channel remain. This is the original current law, with no additional Gram bias or reweighting.

For a finite scaled field \(z\), let \(\zeta_U(z)=Z_U(z)/Z_U(0)\) for the normalized partition on the induced set \(U\), and extend complement observables by zero at deleted coordinates. The finite root identity is
\[
 \operatorname{Cov}_z(s_x,s_a)
   =A_{xa}E_{\mathbb Q^{x,a}}
       \left[\frac{\zeta_{C^c}(z)}{\zeta_\Lambda(z)}\right]^2 .
                                                               \tag{SF-7}
\]
The physical source \(s_x\) is introduced only in this exact identity. It need not satisfy \(q_i\operatorname{Cov}(s_x,\sigma_i)\le\alpha w_i\), and it is not substituted for the original source in any energy normalization.

Put
\[
 A_C=\operatorname{Cov}_{C^c,0}(s),\qquad B_C=A-A_C,
\qquad P_C=-\kappa_{4,C^c,0}(s^{\otimes4}),\qquad D_C=P-P_C.
\]
The ordinary covariance deletion comparison and fourth sign give exactly
\[
 0\le B_C\le A,\qquad P_C\ge0,\qquad D_C\le P
 \quad\hbox{entrywise}.                                     \tag{SF-8}
\]
There is no lower bound on \(D_C\) in this argument. The second and fourth derivatives of the logarithm of the squared ratio in SF-7 are \(-2B_C\) and \(2D_C\). Odd derivatives vanish. Consequently
\[
 P_{xaij}=2A_{xa}E B_C(i,j),                                \tag{SF-9}
\]
\[
 Q_{xabcde}=2A_{xa}E D_C(b,c,d,e)
 +4A_{xa}E\left[B_C(b,c)B_C(d,e)
              +B_C(b,d)B_C(c,e)+B_C(b,e)B_C(c,d)\right].
                                                               \tag{SF-10}
\]
The expectations in this section all use SF-6. The three pair partitions are labelled partitions; none is removed at a repeated physical site.

First, SF-9 and \(B_C\le A\) give the fixed-matching fourth estimate
\[
 0\le P_{xaij}\le2A_{xa}A_{ij}.                              \tag{SF-11}
\]
Permutation of occurrence labels gives every matching. Second, in SF-10 use \(D_C\le P\), bound one covariance difference in each product by \(A\), and use SF-9 for the remaining mean. Together with SF-5 this gives
\[
 \boxed{\quad
 0\le Q_{xabcde}\le
 2A_{xa}P_{bcde}
 +2\left(A_{bc}P_{xade}+A_{bd}P_{xace}+A_{be}P_{xacd}\right).
 \quad}                                                       \tag{SF-12}
\]
The source occurrence \(x\), the root occurrence \(a\), and the singled remaining occurrence \(b\) can be selected from the six labels in any order.

If \(G_{xa}=0\), the source and root belong to different independent physical components. Both \(P_{xaij}\) and \(Q_{xabcde}\) vanish. SF-11 and SF-12 still hold with their nonnegative right sides, without defining or dividing by a zero current channel. Rate-zero coordinates had already vanished by scaling. Thus the estimates cover every physical collision, missing edge, zero coupling, and covariance zero channel.

This specialization was derived from the exact identity; it does not inherit the adapted-source hypothesis used later in Development 56's energy contraction. In particular, inserting the original source \(X_w\) into a pure-tensor frame is not part of its proof.

## 3. The fourth frames used below

For completeness, SF-11 gives the two fourth frames used here with their sharp constant:
\[
 \|P_{1\mid3}\|\le2\rho^2,\qquad
 \|P_{2\mid2}\|\le2\rho^2.                                  \tag{SF-13}
\]
For the first, choose different matchings in the two copies of the Gram matrix:
\[
 \sum_{bcd}P_{ibcd}P_{jbcd}
 \le4\sum_{bcd}A_{ib}A_{cd}A_{jc}A_{bd}
 =4(A^4)_{ij}.                                               \tag{SF-14}
\]
For a signed input \(v\), take its coordinatewise absolute value in the resulting quadratic-form estimate. Then
\[
 \|P_{1\mid3}v\|^2
 \le4\langle |v|,A^4|v|\rangle
 \le4\rho^4\|v\|^2.
\]
For the balanced frame, use the cross matching
\(P_{ij,kl}\le2A_{ik}A_{jl}\), the same absolute-value domination, and
\(\|A\otimes A\|=\rho^2\). No Loewner comparison for the fourth flattening is asserted. These are the unconditional fourth-frame arguments already recorded in Development 55, E8-9--11; they do not depend on that manuscript's conditional higher-order sections.

## 4. The sixth \(1\mid5\) and \(2\mid4\) frames

### 4.1. Five-output Gram matrix without a covariance trace

Let
\[
 \Gamma_{ij}=\sum_{abcde}Q_{iabcde}Q_{jabcde}.
\]
Use SF-12 with source \(i\), root \(a\), singled occurrence \(b\), and with source \(j\), root \(b\), singled occurrence \(a\). Their respective four singled covariance edges are
\[
 E\in\{ia,bc,bd,be\},\qquad
 F\in\{jb,ac,ad,ae\}.                                      \tag{SF-15}
\]
Thus each tensor is bounded by a sum of four terms \(2A_E P_{E^c}\) or \(2A_F P_{F^c}\). Here \(E^c\) and \(F^c\) are the four remaining labelled occurrences in the respective six-label copy.

For each of the sixteen products, choose one allowed matching for each \(P\) in SF-11. They can be chosen so that the three \(A\)-edges in the first copy and the three in the second copy form a single alternating path from \(i\) to \(j\), through all five summed occurrences. The following five templates exhaust the sixteen choices. In the matching columns, each list gives **all three** covariance edges in that copy, including the already fixed edge. The other two are the matching used for its \(P\).

| Fixed \(E,F\) | Number of choices by relabelling \(c,d,e\) | First-copy matching | Second-copy matching | Alternating path |
| --- | ---: | --- | --- | --- |
| \(ia,jb\) | 1 | \(ia,bc,de\) | \(jb,ad,ce\) | \(i,a,d,e,c,b,j\) |
| \(ia,ac\) | 3 | \(ia,bc,de\) | \(ac,bd,ej\) | \(i,a,c,b,d,e,j\) |
| \(bc,jb\) | 3 | \(bc,ia,de\) | \(jb,ad,ce\) | \(i,a,d,e,c,b,j\) |
| \(bc,ac\) | 3 | \(bc,id,ae\) | \(ac,bd,ej\) | \(i,d,b,c,a,e,j\) |
| \(bc,ad\) | 6 | \(bc,ia,de\) | \(ad,be,cj\) | \(i,a,d,e,b,c,j\) |

The third row permits \(bc,bd,be\) as its first fixed edge. The fourth row means that the two internal fixed edges share their \(c,d,\) or \(e\) endpoint. In the last row their such endpoints differ. These are exactly the alternatives in SF-15. None has a common internal fixed edge in the two copies.

Each product has coefficient \(2\cdot2\cdot2\cdot2=16\): two factors from SF-12 and two from the selected fourth matchings. Summing the five internal occurrences along any displayed path gives \((A^6)_{ij}\). Relabelling a path does not change that sum. The path is a path of labelled occurrences; it still gives the same matrix-power identity when physical values collide. Therefore
\[
 0\le\Gamma_{ij}\le16\cdot16\,(A^6)_{ij}
             =256(A^6)_{ij}.                                \tag{SF-16}
\]
For every signed input \(v\),
\[
 \|Q_{1\mid5}v\|^2
 \le256\langle |v|,A^6|v|\rangle
 \le256\rho^6\|v\|^2.
                                                               \tag{SF-17}
\]
This proves \(\|Q_{1\mid5}\|\le16\rho^3\). The computation contains neither a closed covariance cycle nor a factor \(\operatorname{Tr}A^2\). Its five internal sums are the complete five-output Gram sum.

### 4.2. Two inputs and four outputs

Regard the occurrences \((x,b)\) in SF-12 as the two input slots, and \((a,c,d,e)\) as the four outputs. Every one of its four summands is, after an input or output permutation, twice the tensor product of \(A_{1\mid1}\) and \(P_{1\mid3}\). For example,
\[
 2A_{xa}P_{bcde}:\quad(x,b)\longmapsto(a,c,d,e),
\]
and \(2A_{bc}P_{xade}\) merely interchanges the roles of the two inputs and selects \(c\) as the one-output covariance slot. Thus the operator norm of each summand is at most
\(2\rho(2\rho^2)=4\rho^3\).

Since all its kernel entries are nonnegative, SF-12 gives
\( |Q_{2\mid4}v|\le\sum_{r=1}^4 K_r|v|\)
for these four nonnegative kernels \(K_r\). The triangle inequality and SF-13 yield
\[
 \|Q_{2\mid4}v\|\le16\rho^3\|v\|.                         \tag{SF-18}
\]
This bound is for arbitrary signed two-index inputs, not just a rank-one product input.

## 5. The balanced sixth frame by a positive Schur weight

The \(3\mid3\) flattening requires a different argument. A direct single-root estimate would include an internal covariance contraction and can lose a covariance trace on arbitrary three-index inputs. The following positive weight closes that contraction at the same sharp constant.

### 5.1. A weighted kernel calculation

Temporarily fix \(r>\rho\) and a positive vector \(u\) such that \(Au\le r u\) entrywise. Such a vector is given explicitly by the convergent finite-dimensional series
\[
 u=(rI-A)^{-1}{\bf1}=\sum_{n\ge0}r^{-n-1}A^n{\bf1}>0,
 \qquad Au=r u-{\bf1}\le r u .                              \tag{SF-19}
\]
This is an auxiliary comparison weight. It changes neither any physical source nor any rate or probability law.

Let \(B\) be a symmetric entrywise nonnegative matrix on the observation indices, with \(Bu\le\beta u\) for some \(\beta\ge0\). Here \(B\) is a deterministic matrix and is unrelated to a random deletion difference \(B_C\). Define the symmetric three-index weight
\[
 S_B(a,b,c)=u_aB_{bc}+u_bB_{ac}+u_cB_{ab}.                    \tag{SF-20}
\]
Choose source \(a\), root \(d\), and singled remaining occurrence \(b\) in SF-12. In the output/input order \((abc)\mid(def)\), the bound reads
\[
 Q_{abcdef}\le2A_{ad}P_{bcef}
             +2A_{bc}P_{adef}
             +2A_{be}P_{adcf}
             +2A_{bf}P_{adce}.                              \tag{SF-21}
\]
Multiply by \(B_{de}u_f\) and sum \(d,e,f\). The four terms have the following bounds, in the same order:
\[
 \begin{array}{ll}
 2\sum A_{ad}P_{bcef}B_{de}u_f
  &\le4A_{bc}(ABA u)_a\le4\beta r^2u_aA_{bc},\\
 2\sum A_{bc}P_{adef}B_{de}u_f
  &\le4A_{bc}(ABA u)_a\le4\beta r^2u_aA_{bc},\\
 2\sum A_{be}P_{adcf}B_{de}u_f
  &\le4A_{ac}(ABA u)_b\le4\beta r^2u_bA_{ac},\\
 2\sum A_{bf}P_{adce}B_{de}u_f
  &\le4r u_b(ABA)_{ac}.
 \end{array}                                                \tag{SF-22}
\]
The respective fourth matchings are \((bc)(ef)\), \((ad)(ef)\), \((ac)(df)\), and \((ad)(ce)\). These exhibit all contracted indices. In the first three lines, \(ABA u\le\beta r^2u\) follows successively from \(Au\le r u\), \(Bu\le\beta u\), and the nonnegativity of both matrices. It does not require \(A\) and \(B\) to commute. The last line uses \(Au\le r u\) on the \(f\) sum and retains \(ABA\) as a matrix.

The left side is symmetric in \(a,b,c\). Average SF-22 over their permutations. The first three lines together contribute \(4\beta r^2 S_A\), and the last contributes \((4/3)r S_{ABA}\). By symmetry in \(d,e,f\), multiplying by \(S_B(d,e,f)\) instead of \(B_{de}u_f\) gives three times the same left side. Hence
\[
 \boxed{\quad
 Q_{3\mid3}S_B\le12\beta r^2 S_A+4r S_{ABA}
 \quad\hbox{entrywise}.
 \quad}                                                       \tag{SF-23}
\]
No positive-semidefinite order for the sixth kernel is used here.

### 5.2. Resolvent weight and cancellation of the auxiliary term

Take
\[
 L=A\left(I-\frac{A^2}{4r^2}\right)^{-1}
   =\sum_{n\ge0}\frac{A^{2n+1}}{(4r^2)^n}.                  \tag{SF-24}
\]
The series converges in matrix operator norm because \(r>\rho\). It is symmetric and entrywise nonnegative. From \(Au\le r u\),
\[
 Lu\le\sum_{n\ge0}\frac{r^{2n+1}}{(4r^2)^n}u
      =\frac43 r u,
 \qquad ALA=4r^2(L-A).                                     \tag{SF-25}
\]
Apply SF-23 with \(B=L\) and \(\beta=4r/3\). Linearity of \(S_B\) in its matrix argument gives
\[
 \begin{split}
 Q_{3\mid3}S_L
 &\le16r^3S_A+4r S_{ALA}\\
 &=16r^3S_A+16r^3(S_L-S_A)
  =16r^3S_L.
 \end{split}                                                \tag{SF-26}
\]
The deterministic resolvent identity is what pays the internal covariance contraction. There is no bound of the form \(A^3\le\rho^2A\) entrywise, which is not an input.

For clarity about positivity of the weight, partition the observation coordinates according to the positive-coupling components of the full physical graph. All entries of \(A\) inside each nonempty such block are strictly positive. A sixth cumulant vanishes unless all six pins lie in one physical component. Thus \(Q_{3\mid3}\) is a direct sum on the triple-coordinate blocks \(I_D^3\), with zero rows and columns for mixed-component triples. On every nonzero block, \(S_L>0\), because \(u>0\) and \(L_{ij}\ge A_{ij}>0\) within that block. The zero rows can be assigned any positive weight, without affecting SF-26.

Finally, let \(M=Q_{3\mid3}\), with its real symmetric, entrywise nonnegative kernel, and use the positive weight \(W\) just described. For any real three-index input \(v\),
\[
 \begin{split}
 |\langle v,Mv\rangle|
 &\le\sum_{\xi,\eta}M_{\xi\eta}|v_\xi v_\eta|\\
 &\le\frac12\sum_{\xi,\eta}M_{\xi\eta}
   \left(v_\xi^2\frac{W_\eta}{W_\xi}
        +v_\eta^2\frac{W_\xi}{W_\eta}\right)\\
 &=\sum_\xi v_\xi^2\frac{(MW)_\xi}{W_\xi}
 \le16r^3\|v\|^2.
 \end{split}                                                \tag{SF-27}
\]
Here \(\xi,\eta\) are ordered triples. The real symmetric matrix norm equals the supremum of the absolute quadratic form over unit inputs; thus \(\|Q_{3\mid3}\|\le16r^3\). Let \(r\downarrow\rho\) to conclude
\[
 \boxed{\quad \|Q_{3\mid3}\|\le16\rho^3.\quad}              \tag{SF-28}
\]
The complex Hilbert-space operator has the same norm, since its matrix is real. The proof does not assert that this balanced sixth matrix is positive semidefinite.

If \(I\) is empty, all tensors vanish. If a nonempty observation set has positive rates, then \(A_{ii}=q_i>0\), so \(\rho>0\). These cases cover the potential zero denominator in SF-24. SF-17, SF-18, SF-28, and transposition prove all five flattenings in SF-1.

## 6. Sharpness and the original mixed fee

For one zero-field spin with observation \(s=\sqrt q\,\sigma\), \(q>0\),
\[
 A=q,\qquad \rho=q,\qquad P=2q^2,\qquad Q=16q^3.
                                                               \tag{SF-29}
\]
Every tensor flattening is a one-by-one matrix, so SF-1 is an equality. Thus 16 is optimal in the stated finite class in each of the five cases. No critical-lattice saturation is asserted.

Now restore the original nonnegative physical source and rates:
\[
 X_w=\sum_{x\in\Lambda}w_x\sigma_x,\quad w_x\ge0,\quad
 F_i=E_0(X_w\sigma_i),\quad q_iF_i\le\alpha w_i.
                                                               \tag{SF-30}
\]
For this application, use the source-active observation set
\(I_* =\{i:q_i>0,F_i>0\}\). A source-free physical component contributes zero to every one-source cumulant, including the corresponding coordinates of \(a\). Therefore its removal loses no term of the mixed fee. On \(I_*\), define \(A,\rho\) as before, and set
\[
 f_i=\sqrt{q_i}F_i,\quad
 a_{ijk}=-\kappa_{4,0}(X_w,s_i,s_j,s_k)\ge0,\quad
 T_0=\sum_{ijk}a_{ijk}^2.
\]
The original adaptation gives \(Af\le\alpha f\) and hence \(\rho\le\alpha\), exactly as in Development 56, R6-4. It is only at this application step, on this source-active set, that \(\rho\le\alpha\) is used. The general frame theorem did not assume it.

For later use, \(P(f)_{ijk}=\sum_l f_lP_{lijk}\) denotes a one-slot contraction. Expanding the complete physical source in the fixed-matching fourth inequality gives \(a_{abc}\le2f_aA_{bc}\); this expansion includes every source vertex, whether observed or not.

Apply SF-28 directly to the three-index vector \(a\). Because \(Q,a\ge0\),
\[
 0\le I_6=\langle a,Q_{3\mid3}a\rangle
       \le16\rho^3\|a\|^2\le16\alpha^3T_0.
                                                               \tag{SF-31}
\]
The first inequality is the full ordered six-index sum, not a diagonal contraction. More generally, for arbitrary signed three-index arrays \(b,c\),
\[
 |\langle b,Q_{3\mid3}c\rangle|
       \le16\rho^3\|b\|\|c\|.                              \tag{SF-32}
\]
For one spin with \(X_w=w\sigma\), \(w>0\), one has
\(a=2wq^{3/2}\) and \(I_6=16q^3T_0\). Thus the coefficient in the stronger \(16\rho^3T_0\) mixed bound is also sharp.

### 6.1. A separate source-root contraction check

The mixed-fee replacement can also be seen, with a weaker intermediate coefficient, before the resolvent-frame argument. Choose source \(c\), root \(f\), and singled remaining occurrence \(a\) in SF-12:
\[
 Q_{abcdef}\le2A_{cf}P_{abde}
             +2A_{ab}P_{cfde}
             +2A_{ad}P_{cfbe}
             +2A_{ae}P_{cfbd}.                              \tag{SF-33}
\]
When contracted against \(a_{abc}a_{def}\), the first, third, and fourth terms use the respective fourth matchings \((ad)(be)\), \((ce)(bf)\), and \((cd)(bf)\). Each resulting three-covariance matching runs across the two triples and contributes at most \(4\rho^3T_0\), including the coefficient two in SF-33.

For the second term, put
\[
 v_c=\sum_{ab}A_{ab}a_{abc},\qquad
 p_c=\sum_{def}P_{cdef}a_{def}.
\]
The fourth source estimate \(a_{abc}\le2f_aA_{bc}\) gives
\(v\le2A^2f\le2\alpha^2f\). Further,
\(\langle f,p\rangle=\langle P(f),a\rangle\le\alpha T_0\),
because the physical coefficients of \(\sum_i f_is_i\) are \(q_iF_i\le\alpha w_i\), and the fourth sign is entrywise. Thus its contribution is
\(2\langle v,p\rangle\le4\alpha^3T_0\). Summing gives
\[
 I_6\le(4\alpha^3+12\rho^3)T_0\le16\alpha^3T_0.             \tag{SF-34}
\]
This is a second complete proof of removal of the old H4Mon premise from the coarse mixed-fee bound. SF-31 is stronger when \(\rho<\alpha\). Neither proof differentiates a coupling or removes a source coefficient.

### 6.2. Original source cube and null cases

For deterministic \(0\le\eta,\zeta\le w\), define
\(a^\eta=-\kappa_{4,0}(X_\eta,s^{\otimes3})\) and \(a^\zeta\) with the same original rates and observation set. Fourth-sign positivity gives
\(0\le a^\eta,a^\zeta\le a\). The kernel is nonnegative, so
\[
 \sup_{0\le\eta,\zeta\le w}
 \sum Q_{abcdef}a^\eta_{abc}a^\zeta_{def}
 \le I_6\le16\rho^3T_0.
                                                               \tag{SF-35}
\]
In particular, the same bound holds for the full diagonal source cube \(\eta=\zeta\). Neither \(\rho\), \(T_0\), nor the physical source upper bound is recalibrated for a smaller source.

If \(I_*\) is empty, every such one-source tensor and mixed fee is zero. If \(T_0=0\), \(a=0\) and SF-31--35 are immediate. These are unnormalized statements and require no division by \(T_0\), a variance, or a source coefficient.

## 7. Original critical free state at every fixed real scale

At a fixed real \(R\ge1\), retain the original critical free state on \(\mathbb Z^3\), its covariance \(G\), and
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad V_R=E_0X_R^2,\quad
 \lambda_R=(G*w_R)_0,\quad q_{R,i}=w_R(i)/\lambda_R.
                                                               \tag{SF-36}
\]
Development 56, R6-26--28, establishes \(F_{R,i}\le\lambda_R\),
\(\sum_iq_{R,i}<\infty\), the original adaptation \(q_{R,i}F_{R,i}\le w_R(i)\), and the complete fourth source energy
\[
 a_R=-\kappa_{4,0}(X_R,s^{\otimes3})\in\ell^2((\mathbb Z^3)^3),
 \qquad T_{4,R}=\|a_R\|^2=6V_RJ_3(R).
                                                               \tag{SF-37}
\]
All scales here are real; there is no restriction to integers or a selected scale sequence.

The infinite covariance kernel
\(A_R(i,j)=\sqrt{q_{R,i}q_{R,j}}G_{ij}\)
defines a bounded symmetric operator by its original positive Schur weight. Write
\(\rho_R=\|A_R\|\le1\).
Take genuine finite free boxes and growing finite observation sets, while retaining the original \(q_{R,i}\). Their zero-extended covariance matrices satisfy
\(0\le A_{R,n}\le A_R\) entrywise. Absolute-value quadratic-form domination gives
\(\|A_{R,n}\|\le\rho_R\). The finite-frame theorem therefore gives, for every \(p=1,\ldots,5\),
\[
 \|Q^{(n)}_{R,p\mid6-p}\|\le16\rho_R^3.                    \tag{SF-38}
\]
For every fixed six-label tuple, the finite pure cumulant converges to the corresponding free-state cumulant by cylinder convergence and its finite moment-partition formula. For a finitely supported input and a finite set of output coordinates, pass to the limit in SF-38. Then increase the finite output set and use monotone convergence of the squared coordinate sums. This gives a bounded operator on finite-support inputs with the same norm. Density extends it uniquely to the full input Hilbert space, proving
\[
 \boxed{\quad
 \|Q_{R,p\mid6-p}\|_{\ell^2((\mathbb Z^3)^p)
                         \to\ell^2((\mathbb Z^3)^{6-p})}
 \le16\rho_R^3\le16,
 \quad 1\le p\le5,\quad R\ge1.
 \quad}                                                       \tag{SF-39}
\]
The matrix coefficients of this extension are the actual full free-state sixth cumulants, not limits of recalibrated sources. The sign \(Q_R\ge0\) passes coordinatewise from the finite sign.

Now \(a_R\in\ell^2\) by SF-37. The nonnegative complete mixed sum agrees with its bounded-operator pairing, by finite truncation and Tonelli, so
\[
 \boxed{\quad
 I_{6,R}:=\sum_{abcdef}(Q_R)_{abcdef}(a_R)_{abc}(a_R)_{def}
 \le16\rho_R^3T_{4,R}
 \le16T_{4,R}=96V_RJ_3(R).
 \quad}                                                       \tag{SF-40}
\]
The original deterministic source cube, including two independently chosen sources below \(w_R\), follows from the same entrywise fourth comparison and SF-35. Their full physical sums converge because \(w_R\) is summable and a fixed finite-order spin cumulant has a uniform moment-partition bound. The right side always uses the original \(w_R,q_R,V_R,T_{4,R}\).

This passage uses only finite free-state cylinders, finite-support Hilbert-space tests, and the established summable source tails. It constructs no infinite current law, changes no observation clock, and interchanges no time derivative with an infinite-volume limit. It asserts no rate of convergence uniform in \(R\).

## 8. Exact improvement and remaining research obligations

The new unconditional content is all five sharp pure sixth frames SF-1 and their original mixed-source consequence SF-31, with source-cube and fixed-real-scale versions. No nontrivial sixth flattening remains unproved in this manuscript. The old Development 55 estimate E8-16 for \(I_6\) used a fourth-coupling cut; SF-31 replaces that edge of the dependency graph by a stronger \(16\rho^3T_0\) estimate without H4Mon. Its older conditional \(16\alpha^3T_0\) consequence is recovered.

The finite balanced estimate was obtained with an auxiliary deterministic Schur weight. That weight is used only to prove a norm inequality; it is not a new sampling law, physical source, posterior field, normalization, or observation rate. The full ordered sixth tensor remains the original tensor throughout.

These results alone do not establish Development 55's conditional eighth theorem: its eighth sign, sixth-coupling cut, and deletion-Gram positivity have further dependencies. No eighth-order or all-order bound is asserted here. The earlier frozen eighth manuscript and its review record remain unchanged. In particular, the signed deletion difference \(D_C=P-P_C\) in SF-8 has not been declared nonnegative by this proof.

The scalar observation-flow objective also needs estimates at actual mixed posterior fields and a relative cumulative budget at one fixed positive observation strength. The new pure zero-field frames and mixed initial fee do not provide that budget. The original all-real-mesh non-Gaussian conformal scaling limit, its fixed amplitude and scaling dimension, full moment and Osterwalder--Schrader requirements, and special-conformal covariance remain unresolved as a conjunction.

### Source and process record

The author read the entire 422-line Development 56 main manuscript, including its independent physical sixth-sign proof, original-root identity, source adaptation, null cases, and fixed-real-scale passage. The author also read lines 1--245 of the 480-line Development 55 main manuscript, including its unconditional fourth frames, the old conditional mixed fee, its exact H4Mon/H6Mon declarations, and the beginning of its full physical-source cut. The additional conditional sections of that manuscript are not adopted here. Exact UTF8 sizes and content hashes, read scopes, derivation ownership, and the remaining limitations are recorded in the accompanying source JSON.

The credited sixth-sign theorem is Garrett S. Sylvester, *Representations and inequalities for Ising model Ursell functions*, Communications in Mathematical Physics 42, 209--220 (1975), DOI [10.1007/BF01608973](https://link.springer.com/article/10.1007/BF01608973). Its needed proof is adopted through the explicit reconstructed proof in Development 56; this author has not newly claimed a full external-paper read. No external CJN auxiliary proposition, Shlosman all-order theorem, or coupling-monotonicity assertion is an input to SF-1--40.

Every matrix identity, contraction, matching template, coefficient, null case, and single-spin equality above was derived and checked by hand. Code was confined to retrieval and text/UTF8/line-ending/hash/path/JSON integrity. No mathematical program, symbolic calculation, enumeration program, simulation, numerical experiment, or legacy mathematical test was run. Only the two newly authorized Development 57 author files are written by this author; Git publication and reference changes are reserved to root.
