# Two-observer source capacity and a proper-Q third-moment remainder

Ising 3.3.4. Author: `/root/audit_native`. Analytic candidate; original problem OPEN. This manuscript preserves every previous frozen object. Root selected the higher-moment question and subsequently requested an explicit paid-terms/remainder theorem after receiving its derivation; root supplied no formula or proof step of this candidate. A separate complete nonauthor review is still required.

The new result is a finite-graph inequality with two paid terms and one explicit unpaid remainder. It does **not** prove a uniform third root-mass moment. The remainder is an interaction of two distinct complete components of an auxiliary pair of vacuum integer currents. After the genuine original source sums, it contains no source-correlation denominator. The auxiliary law is not the original proper four-mark Q law. The exact comparison below, rather than an identification of these laws, connects them.

## 1. Original law and previously paid inputs

Initially G is a finite connected loopless graph with finite positive ferromagnetic couplings, free boundary and zero field. Let w be nonzero and nonnegative. All physical indices are retained in ordered sums; source sets are reduced modulo two. Set
\[
 X=\sum_z w_z\sigma_z,\quad V=E_G X^2,\quad F_z=E_G(X\sigma_z),\quad F_*=\max_zF_z,
 \quad S_3(z)=E_G(X^3\sigma_z),\quad c=E_GX^4/V^2\in[1,3]. \tag{TCM1}
\]
Write \(G_{uv}=\langle\sigma_u\sigma_v\rangle_G\), \(g_G(A)=\langle\sigma_A\rangle_G\), and \(P_G^{A,B}\) for two independent **integer** currents with the indicated even sources. The proper experiment is
\[
 Q(a,b,x,y)=\frac{w_aw_bw_xw_y g_G(a\triangle b\triangle x\triangle y)}{cV^2},
 \qquad (n_1,n_2)\mid(a,b,x,y)\sim P_G^{abxy,0}. \tag{TCM2}
\]
Here juxtaposition in a source denotes symmetric difference. For its complete positive-support union component \(K_a\), including a singleton physical seed, put \(M_a=\sum_{z\in K_a}w_z\) and \(M_w=M_a+M_b\). No nominal algorithm or stopping time is changed.

The already reviewed peer RM-v2 gives
\[
 E_QM_a^2\le15F_*^2/c,\qquad E_QM_w^2\le60F_*^2/c. \tag{TCM3}
\]
The same first inequality holds for any of the four physical roots by permutation of the original four-mark experiment. Four-spin Lebowitz gives \(S_3(z)\le3VF_z\). HM gives the exact switched identity
\[
 cV^2E_QM_a^3=
 \sum_{a,b,x,y,z}w_aw_bw_xw_yw_zG_{az}g_G(bzxy)
                    E_G^{az,bzxy}M_a^2. \tag{TCM4}
\]
The root on the right is still a, in the same total current as under switching. Its five-mark mixture is HM's \(\Pi\), with normalization \(cV^2E_QM_a\); it is not Q. We never apply TCM3 to this mixture. The pair current with source az connects a to z, also when a=z by the trivial root connection.

ADC Appendix A.2, Proposition A.3, provides the previously established two-observer chain under a pair-source-plus-vacuum law:
\[
 G_{az}P_G^{az,0}\{u,v\in K_a\}
 \le G_{au}G_{uv}G_{vz}+G_{av}G_{vu}G_{uz}. \tag{TCM5}
\]
It also follows from the existing RM one-observer source-root comparison after switching at u. Indeed the switched sectors are \((au,uz)\), whose two specified root sets are connected to u; applying that comparison and one-hit switching gives exactly the two terms above. This direct finite derivation retains all repeats, including a=z and u=v. The primary's proposed general higher-chain extension is not invoked.

## 2. An exact two-observer component identity

Fix feasible even sources A,B and deterministic physical root sets \(R_A\supset A\), \(R_B\supset B\). They may contain canceled marks and may overlap. For a vertex set K define
\[
 r_A(K)=\mathbf1_{\{K\cap R_A=\varnothing\}}
            \frac{g_{G\setminus K}(A)}{g_G(A)},\qquad
 r_B(K)=\mathbf1_{\{K\cap R_B=\varnothing\}}
            \frac{g_{G\setminus K}(B)}{g_G(B)},\qquad
 j(K)=(1-r_A(K))(1-r_B(K)). \tag{TCM6}
\]
The erased domain removes vertices and their incident edges. If a displayed source is not outside K the corresponding whole expression is zero, without evaluating a correlation at missing sites. Deleted-domain infeasibility gives zero; empty-source correlations are one. GKS gives \(0\le r_A,r_B\le1\), so \(0\le j\le1\).

Let \(C_u,C_v\) denote the complete u- and v-components under the **same** pair of vacuum integer currents \(P_G^{0,0}\). Let \(J_{AB}(u,v)\) be the probability under \(P_G^{A,B}\) that each of u,v hits \(R_A\cup R_B\), and let \(J_A(u,v)\), \(J_B(u,v)\) be the analogous two-hit probabilities to \(R_A\) under \(P_G^{A,0}\) and to \(R_B\) under \(P_G^{0,B}\), respectively. Then
\[
 \boxed{J_{AB}(u,v)=J_A(u,v)+J_B(u,v)
 +E_G^{0,0}\!\left[j(C_u\cup C_v)-j(C_u)-j(C_v)\right].} \tag{TCM7}
\]

**Proof including the integer-current factors.** For a finite observer set S let \(C(S)\) be the union of its complete vacuum components. Fix an atom \(C(S)=K\) that avoids both prescribed root sets. Every crossing edge has zero count in both colors. There is no source of either color inside K. The sum of factorial integer-current weights on K, subject to precisely this component-union atom, is identical in sectors (A,B), (A,0), (0,B), (0,0). The exterior factor for (A,B) is \(Z_{G\setminus K}^A Z_{G\setminus K}^B\), while the vacuum factor is \((Z_{G\setminus K}^0)^2\); the full normalizers are \(Z_G^A Z_G^B\) and \((Z_G^0)^2\). Their quotient is exactly \(r_A(K)r_B(K)\). The identical calculation with one source yields \(r_A(K)\) or \(r_B(K)\). This uses the full integer support, including double-even occupied edges, not only the odd graph.

For a one-source sector the same calculation requires avoidance only of its own physical root set, not of the other set. Consequently the probability that **none** of S hits the relevant roots is \(E^{0,0}r_A(C(S))r_B(C(S))\) for (A,B), and the corresponding single factor for either one-source sector. Use inclusion-exclusion for S={u},{v},{u,v}. The difference \(J_{AB}-J_A-J_B\) is TCM7 because \(r_A+r_B-r_Ar_B=1-j\). No independence of the two vacuum components, deletion ratios, or hit events is used. QED.

On \(C_u=C_v\) the integrand in TCM7 is exactly \(-j(C_u)\le0\). Hence
\[
 J_{AB}(u,v)\le J_A(u,v)+J_B(u,v)+
 E^{0,0}\!\left[\mathbf1_{\{C_u\ne C_v\}}
       [j(C_u\cup C_v)-j(C_u)-j(C_v)]_+\right]. \tag{TCM8}
\]
There is no assertion that the bracket on distinct components is nonpositive. For common-root pair sources A=az,B=zb, all the relevant roots are forced into the z-component in the appropriate sector, so TCM7 is an exact identity for both observers connecting to that common root. For general A,B it concerns hitting the indicated root union, not necessarily one common component.

## 3. Original source summation removes all ratios

Return to the summands in TCM4, with \(A=az\), \(B=bzxy\), \(R_A=\{a,z\}\) and \(R_B=\{b,z,x,y\}\) as physical sets. The event \(u,v\in K_a\) in that mixed-source law is contained in the event defining \(J_{AB}(u,v)\). This is the only enlargement of its common-root event. The first single-source root union is exactly \(K_a\); the second is the union of the complete components at the four physical B-marks.

For any K define the dropped-source responses
\[
 F_z^{\setminus K}=\mathbf1_{\{z\notin K\}}
     E_{G\setminus K}(X_{\setminus K}\sigma_z),\qquad
 S_{3,z}^{\setminus K}=\mathbf1_{\{z\notin K\}}
     E_{G\setminus K}(X_{\setminus K}^{\,3}\sigma_z),\qquad
 X_{\setminus K}=\sum_{a\notin K}w_a\sigma_a. \tag{TCM9}
\]
The expressions with z in K are zero. Put
\[
 \mathcal J_w(K)=\sum_z w_z
             (F_z-F_z^{\setminus K})(S_3(z)-S_{3,z}^{\setminus K}). \tag{TCM10}
\]
All factors are nonnegative by GKS and positivity of the source coefficients, and
\[
 0\le\mathcal J_w(K)\le\sum_z w_zF_zS_3(z)
                    \le3V^2F_*. \tag{TCM11}
\]
For each fixed K, there is the exact identity
\[
 \sum_{a,b,x,y,z}w_aw_bw_xw_yw_zG_{az}g_G(bzxy)\,j(K)
                       =\mathcal J_w(K). \tag{TCM12}
\]
To see every factor, multiply \(1-r_A(K)\) by \(G_{az}\) and sum over a. The result is \(F_z-F_z^{\setminus K}\): the root-avoidance indicator removes both a and z from K. Multiplying \(1-r_B(K)\) by \(g_G(bzxy)\) and summing over b,x,y similarly gives \(S_3(z)-S_{3,z}^{\setminus K}\), with **all four physical marks** outside K in the retained term. The a-sum and the b,x,y-sum are separate sums at the same fixed z,K, not independent random variables. Finally sum w_z. Physical repetitions are included in the cubic expansion. This is a genuine source-weight cancellation; no target or current kernel is resampled.

For each complete vacuum component C let \(m(C)=\sum_{u\in C}w_u\). Define the nonnegative auxiliary quantity
\[
 \boxed{\ \Xi_G(w)=E_G^{0,0}\sum_{\substack{C,D\text{ complete components}\ C\ne D}}
 m(C)m(D)
 [\mathcal J_w(C\cup D)-\mathcal J_w(C)-\mathcal J_w(D)]_+ .\ } \tag{TCM13}
\]
The component pairs are **ordered**. Singletons are retained. The bracket is taken after the exact source sums in TCM12. This can be smaller than summing the positive part before those sums; we do not claim these two positive-part quantities are equal. Finiteness follows from \(\sum_Cm(C)=W:=\sum_z w_z\) and TCM11: \(\Xi_G(w)\le3V^2F_*W^2\). This crude bound does not have the required scale.

Multiply the exact TCM7 by the original five-mark coefficient and w_u w_v, and sum all indices. TCM12 turns its correction into
\[
 E^{0,0}\sum_{C,D}m(C)m(D)
 [\mathcal J_w(C\cup D)-\mathcal J_w(C)-\mathcal J_w(D)]. \tag{TCM14}
\]
The C=D terms are \(-m(C)^2\mathcal J_w(C)\). Dropping those nonpositive terms and the negative terms at C≠D bounds TCM14 by \(\Xi_G(w)\). This is why the positive part may be taken after source summation. No sign assumption about the off-diagonal interaction is made.

## 4. Two actually paid terms and the constant 66

Let \(I_A,I_B\) be the source sums of the two single-source terms in TCM7, including both observer weights. TCM4 and the common-root inclusion therefore give
\[
 cV^2E_QM_a^3\le I_A+I_B+\Xi_G(w). \tag{TCM15}
\]
For \(I_A\), apply the old pair-source chain TCM5. Symmetry of the two observer sums gives
\[
 \begin{split}
 I_A&\le2\sum_{u,v,z}w_uw_vw_zF_uG_{uv}G_{vz}S_3(z)\\
 &\le6V\sum_{u,v,z}w_uw_vw_zF_uG_{uv}G_{vz}F_z
 \le6V^2F_*^3 .
 \end{split} \tag{TCM16}
\]
In the last line first sum over z using \(F_z\le F_*\) to obtain \(F_*F_v\); then use \(F_uF_v\le F_*^2\) and \(\sum_{u,v}w_uw_vG_{uv}=V\). This term is paid in the actual pair-source-plus-vacuum law, not by a moment under \(\Pi\).

For \(I_B\), sum the original a-mark first: \(\sum_aw_aG_{az}=F_z\le F_*\). The remaining physical ordered marks are precisely \((b,z,x,y)\), with coefficient \(w_bw_zw_xw_y g_G(bzxy)\) and current law \(P_G^{bzxy,0}\). This is the same proper four-mark experiment after relabeling, before normalization.

There is a useful samplewise parity factor. In this law each complete union component contains an even number of the four formal physical positions, counted with multiplicity, because its first-current boundary is bzxy and its second boundary is empty. Every component meeting the physical root set therefore contains at least two positions, including canceled repetitions. There are at most two distinct such components. If their masses are \(d_i\) and multiplicities \(n_i\), then
\[
 M_{R_B}^2=(\sum_i d_i)^2\le2\sum_i d_i^2
             \le\sum_i n_i d_i^2
             =\sum_{r\in(b,z,x,y)}M_r^2. \tag{TCM17}
\]
The middle bound is valid also when there is just one component. Thus TCM3, applied under this genuine relabeled Q law to each of its four roots, yields
\[
 I_B\le F_*\sum_{b,z,x,y}w_bw_zw_xw_y g_G(bzxy)
                       E_G^{bzxy,0}\sum_{r\in(b,z,x,y)}M_r^2
 \le60V^2F_*^3. \tag{TCM18}
\]
The extra factor F_z was bounded before applying RM. It was not suppressed by claiming that the original five-mark law is Q.

Combining the three terms proves the finite theorem
\[
 \boxed{E_QM_a^3\le\frac{66}{c}F_*^3+\frac{\Xi_G(w)}{cV^2}.}
 \qquad
 \boxed{E_QM_w^3\le\frac{528}{c}F_*^3+\frac{8\Xi_G(w)}{cV^2}.} \tag{TCM19}
\]
For the second inequality use \((s+t)^3\le4(s^3+t^3)\) and symmetry of a,b. Overlapping roots and a=b need no exception. These constants are not asserted optimal.

## 5. The interaction cannot be silently dropped

The HM finite integer-current path \(a-u-z-v-b\), with uniform microscopic tangent \(0<t<1/\sqrt2\), already tests the local TCM7. Use A=az,B=zb and their pair-root sets. Under (A,B) every path edge is forced odd in one color, so both observers connect to the common z-root with probability one. Under (A,0), u is forced and v requires its edge z-v to be occupied by the two even currents, of probability \(t^2\). Under (0,B), the corresponding requirement is the edge u-z, again of probability \(t^2\). Full even decorations, not parity alone, give these probabilities.

Accordingly the exact signed correction in TCM7 is \(1-2t^2>0\). Its same-vacuum-component part is nonpositive, so the distinct-component part must supply this positive amount. This proves that no universal deletion of the new correction is permitted. It does **not** refute a properly annealed \(O(V^2F_*^3)\) upper bound for TCM13, the original-Q third moment, or the critical cubic model. The example has the common root z; in TCM4 the root remains a. Their roles are deliberately not conflated. No NS reachability statement is needed or claimed for this finite test.

## 6. Actual fixed-source critical passage

Use the homogeneous nearest-neighbor critical Ising state on \(\mathbb Z^3\), approached by connected free boxes, and then the complete Gaussian \(w_R(z)=\exp[-|z|^2/(2R^2)]\) at each fixed real \(R\ge1\). The existing KS §2 and critical-rooted §§3–4 inputs give cylinder convergence for every fixed finite source pair, finiteness of their complete double-current components, and convergence in total variation of a fixed finite collection of complete rooted support data. The proof uses the critical double-vacuum nonpercolation input and fixed finite-path parity tilts with their genuine densities, followed by the independent \(t_e^2\) integer-support decoration. Constants of the path densities need not be source-uniform. No TV convergence of the whole infinite current configuration is claimed.

First keep the physical source and observer indices fixed. The vacuum datum consisting of \(C_u,C_v\) is almost surely finite. Each exact finite component-support atom is a cylinder, including zero crossing counts; its countable probabilities converge with total limiting mass one. On a fixed such datum K, correlations on G\K converge to the critical law with finitely many vertices removed: this is the finite-edge perturbation in KS, with the isolated removed spins then discarded. The physical-root indicator and eventual feasibility are the same. The positive finite-source normalizers converge to positive limits. Hence the factors in TCM6 converge on every fixed datum and are uniformly bounded, proving the critical TCM7 and its source-resolved consequences.

For TCM9–14, one may first truncate w to a finite support. Then only finitely many roots and observers are relevant and the preceding argument passes the **exact** source-summed expression. At fixed R remove this truncation afterward. Nonnegative spin correlations and \(0\le g\le1\) imply absolute convergence of F,S_3 and all seven-index sums. Uniformly in the finite host and source cutoff, each source-resolved correction has absolute value at most three, and its coefficient is bounded by the product of seven weights. Thus \(3W_R^7<\infty\) is a dominating bound at this fixed R. Equivalently, TCM11 controls the capacity by \(3V_R^2\lambda_R\), and the component-pair weights sum to at most \(W_R^2\). The positive part is continuous, so dominated convergence also passes TCM13 with the positive part after source sums. This does not demand a source-uniform finite-volume error.

On the original-Q side, complete fixed-source root data converge by the same existing input. With a fixed finite observer cutoff its cubic mass is a bounded function of that datum. The physical four-mark mixture and full weighted mass then pass at fixed R using summability and \(M_a\le W_R\). One may also use the already established HM exact switched passage before these source sums. Neither route places RM's bound under \(\Pi\).

After the homogeneous state is reached, the established Gaussian convolution maximum gives \(F_* =\lambda_R=\sum_z w_R(z)G_{0z}\), as used in RM-v2. We obtain for **every fixed real** \(R\ge1\)
\[
 E_{Q_R}M_a^3\le\frac{66}{c_R}\lambda_R^3+
                  \frac{\Xi_R}{c_RV_R^2},\qquad
 E_{Q_R}M_w^3\le\frac{528}{c_R}\lambda_R^3+
                  \frac{8\Xi_R}{c_RV_R^2}. \tag{TCM20}
\]
Here \(\Xi_R\) is exactly TCM13 under the critical **double-vacuum** law, with its full finite components and the same full Gaussian spin responses. The outer-volume/source-cutoff limits have been completed separately for each R before R varies. No H-scale hypothesis, exponent, regular variation, fixed-ratio outer box, or Gaussianizing family is assumed.

## 7. Paid scope and the precise remaining step

The new content is TCM7 and its source-summed distinct-component remainder, the parity-correct four-root averaging, and TCM19–20. The component factorization mechanism, pair-source two-visit chain, proper-Q second moment, first switching identity and critical root-data passage retain their existing attribution. The original probability normalization \(cV^2\), all four physical source weights and all integer support decorations remain intact.

A scale-uniform bound \(\Xi_R\le C V_R^2\lambda_R^3\) would give the desired third moment and hence uniform integrability of \((M_w/\lambda_R)^2\). **That bound is not proved here.** Nor is \(\Xi_R\) assumed nonpositive: it is defined to be nonnegative and may be positive. Its two complete vacuum components are dependent, and GKS does not give the missing additive inequality for \(\mathcal J_w(C\cup D)\). Taking a positive part before source averaging would be a different, weaker upper remainder; using only one component would discard the genuine positive path contribution.

This theorem provides an exact finite-graph and fixed-scale critical target for a subsequent estimate. It does not pay an inverse-source occupation, remove an NS timing/likelihood flag, prove a third moment, construct a non-Gaussian scaling limit, or establish conformal invariance. No mathematical program, numerical experiment, symbolic check, or received helper was used. Metadata alone is handled through an independently written `uv run --no-project python` invocation. The source ledger separates retained source reading from this task's fresh reading and selected primary paragraphs.
