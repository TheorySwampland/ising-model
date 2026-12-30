# A free-baseline comparison for a square with arbitrary ferromagnetic exterior

Unit **Ising 3.3.6**. Author: **/root/peer_survey_early**. Development input: **/root**. Date: **2026-10-12 UTC**. Author candidate; a complete nonauthor review will be requested after freezing. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Result: arbitrary exterior, with the free square as baseline

Let \(S=\{1,2,3,4\}\) have precisely the four internal edges \(12,23,34,41\), all with the same finite original strength \(J\ge0\). Coupling strengths already include inverse temperature. Let \(H\supset S\) be any finite zero-field ferromagnetic graph whose induced internal graph on \(S\) is this square. Every other edge has at least one endpoint outside \(S\), and all strengths are finite and nonnegative. The exterior may attach to all four vertices and may have arbitrary internal geometry and strengths.

Take two independent samples from the actual original free Ising law on \(H\), with its original couplings, and put
\[
 \eta_x=\sigma_x\sigma'_x,\qquad D=\{x:\eta_x=-1\}.
 \tag{SQ1}
\]
For nonnegative real weights \(w_1,\ldots,w_4\), define
\[
 F_S(D)=
 \left\langle\left(\sum_{i\in D\cap S}w_i s_i\right)^2
 \right\rangle^{\mathrm f}_{D\cap S,\,2J,\,0},
 \qquad
 C_S=\left\langle\left(\sum_{i\in S}w_i\sigma_i\right)^2
 \right\rangle^{\mathrm f}_{S,\,J,\,0}.
 \tag{SQ2}
\]
The first graph is the induced portion of the original square at doubled coupling. It does not contain effective exterior edges. Missing vertices contribute zero; a diagonal term is a membership indicator.

**Theorem SQ-A.** For every such actual exterior,
\[
 \boxed{\qquad E_{\rho_H}F_S\ \ge\ \frac12 C_S.\qquad}
 \tag{SQ3}
\]
Here \(\rho_H\) is the actual two-replica law of \(D\), not an independently selected domain measure.

The proof allows every positive exterior multiplier with nonnegative even spin-monomial coefficients. Such multipliers include all finite zero-field ferromagnetic exteriors by direct summation. It does not require the logarithm of that multiplier to have nonnegative interaction coefficients.

SQ3 strengthens the previously proved two-terminal square statement in [AD]: the exterior attachment set is now arbitrary. The stronger question whether \(E_{\rho_H}F_S\) increases at every intermediate exterior coupling remains open in general. SQ3 does not assert that question, a general-cyclic theorem, or a growing-cube Gaussian retention bound.

## 2. The exact original marginal and its two-replica normalization

Write \(\mu_S=\mu_{S,J,0}^{\mathrm f}\). For a fixed spin configuration on \(S\), sum the exterior spins, excluding the four fixed internal square interactions from that sum. This gives a strictly positive multiplier \(\psi(\sigma_S)\).

Expand each exterior edge factor as
\[
 e^{J_e\sigma_u\sigma_v}
   =\cosh J_e\,(1+\tanh J_e\,\sigma_u\sigma_v).
\]
After summing the outside spins, terms with an odd outside degree vanish. The surviving monomials on \(S\) have even cardinality, because the total number of odd degrees of a finite graph is even. All coefficients are nonnegative. Hence
\[
 \psi(\sigma_S)=
 \sum_{\substack{A\subseteq S\\|A|\ {\rm even}}}c_A\sigma_A,
 \qquad c_A\ge0,\quad c_\varnothing>0,\qquad
 \sigma_A=\prod_{i\in A}\sigma_i .
 \tag{SQ4}
\]
The empty expansion alone proves \(c_\varnothing>0\); both possible signs of each boundary spin have positive Boltzmann sums, so \(\psi>0\) pointwise. Exterior components disconnected from \(S\) are allowed.

The actual original marginal and its two independent replicas satisfy
\[
 \frac{d(\mu_H|_S)}{d\mu_S}
 =\frac{\psi}{E_{\mu_S}\psi},
 \qquad
 \frac{d[(\mu_H|_S)\otimes(\mu_H|_S)]}
      {d(\mu_S\otimes\mu_S)}
 =\frac{\psi(\sigma)\psi(\sigma')}
        {(E_{\mu_S}\psi)^2}.
 \tag{SQ5}
\]
No single-copy normalization replaces the squared denominator. The local domain functional in SQ2 depends only on \(\eta|_S\), so SQ5 is enough to evaluate its actual expectation. It is not necessary to identify the full conditional sign sector on the larger \(H\).

Put \(P=\mu_S\otimes\mu_S\). We will prove the finite family of coefficient inequalities
\[
 \boxed{\quad
 \operatorname{Cov}_{P}
       (F_S(D),\sigma_A\sigma'_B)\ge0
 \quad\text{for all even }A,B\subseteq S.
 \quad}
 \tag{SQ6}
\]
Expanding the product in SQ5 then gives
\[
 E_{\rho_H}F_S-E_{\rho_S}F_S
 =\frac{\displaystyle\sum_{A,B\ {\rm even}}c_Ac_B
       \operatorname{Cov}_{P}(F_S,\sigma_A\sigma'_B)}
       {(E_{\mu_S}\psi)^2}\ge0.
 \tag{SQ7}
\]
Only even \(A,B\) occur in this argument. In particular \(F_S(D)\) itself is not invariant under flipping one replica; it changes to \(F_S(D^c)\). No false vanishing assertion for all odd-\(A\), odd-\(B\) tests is used.

At the free-square baseline, the exact substitution \(q=(\sigma-\sigma')/2\), \(t=(\sigma+\sigma')/2\) splits the pair exponent into two free sectors at strength \(2J\), conditional on \(D\). Consequently
\[
 E_{\rho_S}F_S
 =E_P\left(\frac{\sum_iw_i\sigma_i-\sum_iw_i\sigma'_i}{2}\right)^2
 =\frac12 C_S.
 \tag{SQ8}
\]
This is the classical finite duplicate-variable calculation, rederived in AD7–AD8. SQ7 and SQ8 will prove SQ3.

## 3. Symmetrized kernels, diagonals and the adjacent pairs

Set
\[
 t=\tanh(2J),\quad d=t^4,\quad
 k_{ij}(D)=\mathbf1_{\{i,j\in D\}}
              G^{\mathrm f}_{D\cap S,2J}(i,j),\quad
 {\cal K}_{ij}(\eta)=k_{ij}(D)+k_{ij}(S\setminus D).
 \tag{SQ9}
\]
For even \(A,B\), the test \(\sigma_A\sigma'_B\) is invariant under global flip of either original replica. Flipping the second replica interchanges \(D\cap S\) and \(S\setminus D\). Therefore
\[
 \operatorname{Cov}_{P}(k_{ij}(D),\sigma_A\sigma'_B)
 =\frac12\operatorname{Cov}_{P}({\cal K}_{ij},\sigma_A\sigma'_B).
 \tag{SQ10}
\]
For \(i=j\), \({\cal K}_{ii}=1\), so this covariance is zero. This treats every diagonal term independently of exterior geometry.

Here is a useful direct consequence of finite original GKS. For every even \(A,B,C\subseteq S\), independence gives
\[
 \begin{split}
 \operatorname{Cov}_{P}(\eta_C,\sigma_A\sigma'_B)
 &=G_S(A\triangle C)G_S(B\triangle C)
                    -G_S(C)^2G_S(A)G_S(B)\\
 &\ge0.
 \end{split}
 \tag{SQ11}
\]
Indeed GKS gives \(G_S(A\triangle C)\ge G_S(A)G_S(C)\) and the corresponding inequality with \(B\). All factors are nonnegative, so they may be multiplied. This is GKS in the original free square, not a claim about an arbitrary conditional signed-field state.

For nonempty \(V\subseteq S\), let \(I_V\) denote that all overlaps on \(V\) are equal. The pointwise identity
\[
 I_V=2^{1-|V|}\sum_{\substack{C\subseteq V\\|C|\ {\rm even}}}\eta_C
\]
and SQ11 show that its covariance with every even-even test is nonnegative.

The exact native four-cycle calculation gives, for each adjacent pair,
\[
 {\cal K}_{ij}
 =tI_{\{i,j\}}+\frac{t^3(1-t^2)}{1+t^4}I_S.
 \tag{SQ12}
\]
Both coefficients are nonnegative. Thus all four adjacent-pair kernels satisfy SQ6 after SQ10. For opposite roots \(1,3\),
\[
 {\cal K}_{13}
 =t^2(I_{123}+I_{143})-\frac{2t^6}{1+t^4}I_S.
 \tag{SQ13}
\]
The negative term prevents applying SQ11 term by term. Sections 4–5 prove the required compensation without discarding it. The kernels SQ12–SQ13 follow either from AD14–AD17 or directly by dividing the even-edge high-temperature numerators by \(1+t^4\): full native-square correlations are \((t+t^3)/(1+t^4)\) and \(2t^2/(1+t^4)\), while a proper retained path contributes its product of native edge parameters.

## 4. The exact eight-element algebra in the original free square

All subset addition in this section is symmetric difference. The even subsets of \(S\) form a group of order eight. Write
\[
 p=\{1,3\},\qquad r=\{2,4\},\qquad s=S=p+r,\qquad
 {\cal H}=\{0,p,r,s\},\qquad
 {\cal E}=\{12,23,34,14\}.
 \tag{SQ14}
\]
Here \(0=\varnothing\). The set \({\cal H}\) is a subgroup; \({\cal E}\) is its other coset. Symbols such as \(12\) denote the subset \(\{1,2\}\).

Let \(g_C=G_S(C)\). For the original uniform free square,
\[
 g_0=1,\qquad
 g_p=g_r=g_s=b=\frac{t^2}{2-t^2},\qquad
 g_e=a=\frac{t}{2-t^2}\quad(e\in{\cal E}).
 \tag{SQ15}
\]
For example, with \(u=\tanh J\), the original square denominator is \(1+u^4\). An adjacent numerator is \(u+u^3\); an opposite numerator and the four-spin numerator are both \(2u^2\). Substituting \(t=2u/(1+u^2)\) gives SQ15. Thus every correlation in SQ15 belongs to the **original** \(J\)-law, even though the convenient parameter is \(t=\tanh(2J)\).

The relations used in the compensation are
\[
 0\le b<1,\qquad
 a^2=\frac{b(1+b)}2,\qquad
 d=\frac{4b^2}{(1+b)^2}\in[0,1),\qquad
 L=2+d,\quad N=4a^2+(2-d)b^2,\quad
 \kappa=\frac{t^2}{4(1+d)}.
 \tag{SQ16}
\]
The algebra never divides by \(t\), \(a\), \(b\), or \(\kappa\). It includes \(J=0\).

Expanding SQ13 pointwise gives
\[
 {\cal K}_{13}
 =\kappa\left[
 L+\sum_{e\in{\cal E}}\eta_e+L\eta_p-d\eta_r-d\eta_s
 \right].
 \tag{SQ17}
\]
In particular the two negative coefficients are still present. For even \(A,B\), define
\[
 \begin{split}
 T(A,B)
 &=\sum_{e\in{\cal E}}g_{A+e}g_{B+e}
       +L g_{A+p}g_{B+p}
       -d g_{A+r}g_{B+r}-d g_{A+s}g_{B+s}\\
 &\qquad-Ng_Ag_B.
 \end{split}
 \tag{SQ18}
\]
Replica independence, \(E_P\eta_C=g_C^2\), and SQ17 give the exact relation
\[
 \operatorname{Cov}_{P}({\cal K}_{13},\sigma_A\sigma'_B)
 =\kappa\,T(A,B).
 \tag{SQ19}
\]
The constant \(L\) in SQ17 cancels in the covariance. Also
\(\sum_{e\in{\cal E}}g_e^2+(L-2d)b^2=N\), which verifies the final subtraction in SQ18.

## 5. Complete analytic evaluation of the coefficient sign

The following table evaluates SQ18 for every \(A,B\). It is symmetric in \(A,B\). In rows involving \(e,f\), they are arbitrary elements of \({\cal E}\); a row with \(r\) or \(s\) means either one. The multiplicities count **unordered pairs with repetition**. They sum to \(36=8\cdot9/2\), and symmetry supplies all 64 ordered pairs in SQ7. Empty sets, equal sets, the full set, and all distinct-set cases are included.

| Type of \(\{A,B\}\) | Multiplicity | \(T(A,B)\) |
|---|---:|---|
| \(0,0\) | 1 | \(0\) |
| \(0,p\) | 1 | \((1-b)[4a^2+b(L+(2-d)b)]\) |
| \(0,r\) or \(0,s\) | 2 | \((1-b)[4a^2-db+(2-d)b^2]\) |
| \(0,e\) | 4 | \(a(1-b)[1+(4-d)b]\) |
| \(p,p\) | 1 | \((1-b^2)[4a^2+L+(2-d)b^2]\) |
| \(r,r\) or \(s,s\) | 2 | \((1-b^2)[4a^2-d+(2-d)b^2]\) |
| \(p,r\) or \(p,s\) | 2 | \((1-b)[4a^2(1+b)+b(2+(2-d)b+(2-d)b^2)]\) |
| \(r,s\) | 1 | \(b(1-b)[2(1-d)+(6-d)b+(4-d)b^2]\) |
| \(p,e\) | 4 | \(a(1-b)[(3+d)+(6-d)b+(4-d)b^2]\) |
| \(r,e\) or \(s,e\) | 8 | \(a(1-b)[(1-d)+(6-d)b+(4-d)b^2]\) |
| \(e,e\) | 4 | \((1-b)[1+b+3b^2+b^3+(2-d)a^2(1+b)]\) |
| \(e,f,\ e\ne f\) | 6 | \(a^2(1-b)[(6-d)+(4-d)b]\) |

Here are explicit reductions verifying how the blocks arise, including the two less immediate signs.

If \(A,B\in{\cal H}\), the edge-coset sum in SQ18 is \(4a^2\). Among the other shifted terms, \(g_{A+h}\) equals one exactly when \(A=h\), and otherwise equals \(b\) for nonzero \(A+h\in{\cal H}\). This gives all seven rows whose entries both lie in \({\cal H}\). For example,
\[
 \begin{split}
 T(0,r)
 &=4a^2+2b^2-db-Nb\\
 &=(1-b)[4a^2-db+(2-d)b^2],\\
 T(r,r)
 &=4a^2+2b^2-d-Nb^2\\
 &=(1-b^2)[4a^2-d+(2-d)b^2],\\
 T(r,s)
 &=4a^2+(2+d)b^2-2db-Nb^2.
 \end{split}
 \tag{SQ20}
\]
Substituting \(4a^2=2b(1+b)\) in the last line yields its displayed table row.

If exactly one of \(A,B\) lies in \({\cal E}\), its edge-coset sum is \(a(1+3b)\): translation of the edge coset by its edge member produces \({\cal H}\), with one unit term and three \(b\)-terms. The \(p,r,s\) shifts of the edge member all have correlation \(a\). Substitution produces exactly the three corresponding types \(0,e\), \(p,e\), and \(r/s,e\), using \(4a^2=2b+2b^2\).

If both lie in \({\cal E}\), the edge-coset sum is \(1+3b^2\) when \(A=B\), and \(2b+2b^2\) otherwise. Indeed \(A+B\) is then either zero or a nonzero element of \({\cal H}\). All the \(p,r,s\) shifted products equal \(a^2\). Thus the two unsimplified expressions are
\[
 1+3b^2+(2-d)a^2-Na^2,\qquad
 2b+2b^2+(2-d)a^2-Na^2.
 \tag{SQ21}
\]
Using SQ16 yields the last two rows. This derivation depends on the group and the actual original moment list, not on an asserted physical symmetry that would exchange a two-spin and a four-spin observable.

All table entries are nonnegative. The row \(0,r/s\) has
\(4a^2-db=b[2(1+b)-d]\ge0\). The row \(r,r\) or \(s,s\) uses the exact native/original relation in SQ16:
\[
 \begin{split}
 4a^2-d+(2-d)b^2
 &=2b+4b^2-d(1+b^2)\\
 &=2b+\frac{8b^3}{(1+b)^2}\ge0.
 \end{split}
 \tag{SQ22}
\]
Every coefficient in all other rows is visibly nonnegative from \(a,b\ge0\), \(b<1\), \(0\le d<1\). Consequently SQ19 is nonnegative for every even \(A,B\). Reflection of the square exchanging the roles of the opposite pairs proves the same assertion for \({\cal K}_{24}\).

This is a finite analytic evaluation of the entire even-subset identity, not computational evidence from selected parameters. No mathematical program or numerical enumeration was used.

## 6. All nonnegative sources and the actual critical specialization

Expand the native variance in SQ2:
\[
 F_S(D)=\sum_iw_i^2 k_{ii}(D)
             +2\sum_{i<j}w_iw_j k_{ij}(D).
 \tag{SQ23}
\]
Each diagonal covariance in SQ6 is zero by SQ10. Each adjacent-pair covariance is nonnegative by SQ11–SQ12. Both opposite-pair covariances are nonnegative by SQ18–SQ22 and SQ10. Because all \(w_iw_j\ge0\), the complete sum proves SQ6 for **every** stated source, including zero weights, repeated source positions and the zero source. SQ7–SQ8 prove Theorem SQ-A.

At \(J=0\), the native off-diagonal kernels vanish. The actual zero-field marginal still has \(P(i\in D)=1/2\), so both sides of SQ3 equal \(\frac12\sum_iw_i^2\). There is no singular division in the proof.

Take now a fixed unit plaquette \(S\) of the original three-dimensional nearest-neighbor critical lattice, with \(J=\beta_c\), and a source supported on its four vertices. The finite ordinary free boxes are permitted exteriors, with all four boundary vertices allowed. The bounded function \(F_S(D)\) depends only on the four original overlaps and satisfies \(0\le F_S\le(\sum_iw_i)^2\). Therefore local free-box convergence gives
\[
 E_{\rho_\infty}F_S\ge\frac12 C_{S,\beta_c}^{\mathrm f}.
 \tag{SQ24}
\]
This statement needs no infinite doubled-coupling state.

For the complete native variance \(F(D)\) on the actual infinite disagreement domain, with this same finite source, use the already proved GS conditional-state identification:
\(E_{\rho_\infty}F=C_\infty/2\), where
\(C_\infty=E_{\mu_0}(\sum_{i\in S}w_i\sigma_i)^2\).
GKS in the specified free native exhaustion gives \(F_S\le F\), so
\[
 0\le E_{\rho_\infty}(F-F_S)
 \le\frac{C_\infty-C_{S,\beta_c}^{\mathrm f}}2.
 \tag{SQ25}
\]
As in AD13, this uses the actual GS conditional free state; it assumes no uniqueness at \(2\beta_c\).

SQ25 concerns one fixed plaquette, not a growing cubic set or a full Gaussian source. It pays no positive scale-independent fourth deficit. The nonnegative-source restriction is part of the theorem; no signed-source matrix order follows from the cross-pair argument.

## 7. Boundaries, attribution and provenance

The distinction between the two comparison questions is essential. SQ3 compares any permitted exterior to the fixed **free-square** baseline. It does not compare an arbitrary nontrivial exterior \(H\) with a larger \(H'\). The proof establishes SQ6 in the original free square; it does not assert that the same coefficient covariance inequality persists after an arbitrary exterior tilt. The more general cyclic monotonicity question in AD27 therefore remains open.

Likewise, arbitrary nonnegative two-point and four-point correlations do not suffice to define the physical marginal used here. SQ4 retains the actual positive-coefficient multiplier relative to the original free-square law, and SQ15–SQ16 are exact properties of that baseline. An effective exterior may have a negative four-spin coefficient in its **logarithm**; this proof never applies GKS to that logarithm.

The square high-temperature formulas, finite original GKS, positive-coefficient exterior summation and duplicate-sector baseline are classical ingredients. They are not claimed as new methods. The result here is the full even-subset covariance compensation for the normalized native square kernel and its arbitrary-exterior baseline consequence. Root suggested investigating that broader physical compensation and supplied the original unproved domain-loss direction. Root is a development contributor, not an independent reviewer.

[AD] The immediately preceding, complete independently reviewed manuscript, forest-and-two-terminal-cycle-comparison.md, SHA256 873417f5009133636df65aa6207200e85ef30998ec5f8f68b6c2bda7cf3583a9. Its actual sources and full author/independent-review roles are recorded in the accompanying source ledger. AD's frozen bytes are unchanged. SQ extends its two-terminal baseline scope by a separate new proof and does not enlarge its old review.

[L] J. L. Lebowitz, [GHS and other Inequalities, Commun. Math. Phys. 35 (1974), 87–92](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf). The complete returned renderer LF0–201 was personally read during AD development. Finite nonnegative-coupling GKS is the declared classical input; no new full proof of GKS or PDF-byte identity is claimed.

[GS] Ising 3.3.6, [batch25-gaussian-domain-reveal.md at the immutable B25 ref](https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch25-gaussian-domain-reveal.md), exact SHA256 93963c69f8b71656c94bc2c5230947496636eeea9f053ee584dddfbdb3bd98c0. Only its already identified full conditional state is needed for SQ25; the finite theorem and SQ24 do not require it.

The complete proof is analytic. No mathematical program, symbolic checker, numerical graph enumeration, parameter scan, simulation or fit was run. Source copying, text reads and byte-identity metadata checks are formation operations. Only this new scratch investigation directory is written; repository, Forum, other units and earlier frozen author inputs remain unchanged.
