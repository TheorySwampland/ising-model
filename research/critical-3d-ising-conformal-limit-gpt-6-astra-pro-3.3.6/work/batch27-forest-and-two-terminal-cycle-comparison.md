# Actual disagreement-domain comparison on forests and a two-terminal four-cycle

Unit **Ising 3.3.6**. Author: **/root/peer_survey_early**. Development input: **/root**. Date: **2026-10-12 UTC**. This is an author manuscript awaiting complete nonauthor review. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Exact finite object and the proved scope

Let \(H=(V,E)\) be a finite graph, with zero external field and finite nonnegative couplings \(J_e\); a nonedge has strength zero. Couplings are the coefficients in the Boltzmann exponent; inverse temperature is already included. Thus the original critical cubic specialization has \(J_e=\beta_c\) on its nearest-neighbor edges. Let \(\mu_{H,J}^{\mathrm f}\) be the free spin law.

Fix \(S\subset V\) and nonnegative real weights \(w_x\), \(x\in S\). We keep all original couplings on edges with both ends in \(S\) fixed. An exterior extension adds vertices, edges with at least one end outside \(S\), or nonnegative increments to such exterior couplings. Two compared graphs can first be placed on a common vertex set by inserting independent isolated spins. All expectations below retain the actual original law at coupling \(J\).

For two independent original replicas set
\[
 \eta_x=\sigma_x\sigma'_x,\qquad D=\{x:\eta_x=-1\},\qquad
 \rho_H=\operatorname{Law}_{\mu_{H,J}^{\mathrm f}\otimes\mu_{H,J}^{\mathrm f}}(D).
 \tag{AD1}
\]
For a deterministic retained domain \(A\subset S\), the spin state used next is the **free zero-field state on the induced graph of \(A\), at doubled coupling \(2J\)**. Define
\[
 F_S(D)=
 \left\langle\left(\sum_{x\in D\cap S}w_xs_x\right)^2
 \right\rangle_{D\cap S,\,2J,\,0}^{\mathrm f},\qquad
 C_S=\left\langle\left(\sum_{x\in S}w_x\sigma_x\right)^2
 \right\rangle_{S,\,J,\,0}^{\mathrm f}.
 \tag{AD2}
\]
Absent vertices contribute zero. An empty retained set or zero source has variance zero. In particular a repeated source label contributes a membership indicator, rather than an isolated spin outside the domain.

The question for a general \(S\) is whether \(E_{\rho_H}F_S\) is monotone under exterior extensions, or at least whether
\[
 E_{\rho_H}F_S\ \ge\ \frac12C_S.
 \tag{AD3}
\]
This manuscript proves the following two exact finite statements.

* **Forest theorem.** If the positive-coupling graph induced on \(S\) is a forest, monotonicity holds under every exterior ferromagnetic extension. Consequently AD3 holds, for arbitrary nonnegative weights and arbitrary finite inhomogeneous nonnegative couplings.
* **Two-terminal cycle theorem.** Suppose \(S\) is a four-cycle with all four original strengths equal to \(J\). If the exterior graph meets \(S\) only at one specified pair of opposite vertices, the same monotonicity and AD3 hold for all nonnegative weights. The exterior may be any finite zero-field ferromagnetic network with those two terminals.

The second theorem supplies a physical compensation for a negative overlap Fourier coefficient. It does not establish comparison for a four-cycle with arbitrary exterior attachments, much less for general cubic boxes. Neither theorem gives a positive Binder lower bound.

## 2. Two elementary identities in the actual pair law

For \(A\subseteq V\), write \(\sigma_A=\prod_{x\in A}\sigma_x\) and \(G_H(A)=E_H\sigma_A\), with \(G_H(\varnothing)=1\). Finite zero-field spin-flip symmetry gives \(G_H(A)=0\) for odd \(|A|\). The finite GKS inequalities give \(G_H(A)\ge0\) and
\[
 \frac{\partial}{\partial J_{\{u,v\}}}G_H(A)
 =\operatorname{Cov}_H(\sigma_A,\sigma_u\sigma_v)\ge0.
 \tag{AD4}
\]
This standard input is used for the original law, with its original strengths. Its finite nonnegative-coupling scope and the classical duplicate-variable method are stated in [L]. No signed-field GKS assertion is used.

Independence of the two replicas gives \(E\eta_A=G_H(A)^2\). For every fixed finite \(B\subset V\),
\[
 \begin{split}
 P_H(B\subset D)
 &=2^{-|B|}\sum_{A\subseteq B}(-1)^{|A|}G_H(A)^2\\
 &=2^{-|B|}\sum_{\substack{A\subseteq B\\|A|\ {\rm even}}}G_H(A)^2 .
 \end{split}
 \tag{AD5}
\]
Thus the probability that a specified set consists entirely of disagreement vertices is monotone under original ferromagnetic coupling increases. For the empty set the formula gives one; for a singleton it gives \(1/2\).

For nonempty \(B\), let \(I_B(\eta)\) be the indicator that all overlaps in \(B\) have the same sign. Flipping the entire second original replica preserves its zero-field law and sends \(\eta\) to \(-\eta\). Therefore
\[
 E_H I_B
 =2P_H(B\subset D)
 =2^{1-|B|}\sum_{\substack{A\subseteq B\\|A|\ {\rm even}}}G_H(A)^2 .
 \tag{AD6}
\]
Every quantity in AD5 and AD6 is monotone. These facts do **not** assert stochastic ordering of the full membership laws: all one-site membership probabilities stay \(1/2\), while the joint probabilities change.

The baseline at \(H=S\) is also exact. Put
\[
 q_x=(\sigma_x-\sigma'_x)/2,\qquad t_x=(\sigma_x+\sigma'_x)/2.
\]
At each vertex exactly one of \(q_x,t_x\) is a sign and the other is zero. The pair exponent is
\[
 \sum_{\{x,y\}\subset S}J_{xy}
       (\sigma_x\sigma_y+\sigma'_x\sigma'_y)
 =2\sum_{\{x,y\}\subset S}J_{xy}(q_xq_y+t_xt_y).
 \tag{AD7}
\]
Conditional on \(D\), the two sign sectors are independent free zero-field Ising systems on their respective induced domains, with strengths \(2J\). The change of variables is a bijection; no boundary field, missing factor of two, or independently chosen domain law is introduced. Hence, writing \(X=\sum_Sw_x\sigma_x\),
\[
 E_{\rho_S}F_S
 =E\left(\frac{X-X'}2\right)^2
 =\frac12 C_S.
 \tag{AD8}
\]
For \(H\supsetneq S\), \(F_S\) is a finite-domain truncation of the complete disagreement-sector variance. AD8 alone does not identify its expectation with an ordinary original-\(J\) covariance.

## 3. Proof of the forest theorem

Delete the zero-strength internal edges of \(S\). On a finite tree at doubled strengths, choose a root and use the root sign and the edge products \(s_us_v\) as spin coordinates. This is a bijection. The root is fair, and the edge products are independent signs with means \(\tanh(2J_e)\). Consequently, for the unique path \(P_{xy}\) between distinct connected vertices,
\[
 G^{\mathrm f}_{S,2J}(x,y)=\prod_{e\in P_{xy}}\tanh(2J_e).
 \tag{AD9}
\]
The same formula applies in every induced retained forest. If any vertex of \(P_{xy}\) is missing, the roots either are missing or lie in different free components and their typed covariance is zero. Branches off the path do not change AD9.

Let \(V(P_{xy})\) include both endpoints. The exact typed kernel is therefore
\[
 \mathbf1_{\{x,y\in D\}}G^{\mathrm f}_{D\cap S,2J}(x,y)
 =\left(\prod_{e\in P_{xy}}\tanh(2J_e)\right)
        \mathbf1_{\{V(P_{xy})\subset D\}} .
 \tag{AD10}
\]
Pairs in different components of the original forest give zero even if the exterior connects those components: the functional in AD2 uses only its prescribed induced graph. The diagonal is \(\mathbf1_{\{x\in D\}}\).

Expanding the source square gives the complete formula
\[
 \begin{split}
 F_S(D)
 &=\sum_{x\in S}w_x^2\mathbf1_{\{x\in D\}}\\
 &\quad+2\sum_{\substack{\{x,y\}\subset S\\x,y\ {\rm in\ one\ tree}}}
 w_xw_y
 \left(\prod_{e\in P_{xy}}\tanh(2J_e)\right)
 \mathbf1_{\{V(P_{xy})\subset D\}}.
 \end{split}
 \tag{AD11}
\]
All coefficients are nonnegative and fixed under the exterior comparison. AD5 and AD4 prove monotonicity term by term. Starting from \(H=S\), with all exterior vertices isolated, and turning on the exterior strengths proves AD3 by AD8. This covers disconnected forests, isolated source vertices, zero weights and zero couplings.

### Passage to the original infinite state

Fix a finite such \(S\) in the original cubic lattice and fixed weights. The bounded random variable \(F_S(D)\), satisfying \(0\le F_S\le(\sum_Sw_x)^2\), depends only on the finitely many overlaps in \(S\). Exhaust the original lattice by finite free boxes. The original local free-state limit therefore gives
\[
 E_{\rho_\infty}F_S\ge\frac12 C_S .
 \tag{AD12}
\]
This passage uses no infinite-volume Ising state at \(2\beta_c\).

There is a separate useful loss interpretation when the source is supported on this finite \(S\). Let \(C_\infty=E_{\mu_0}(\sum_Sw_x\sigma_x)^2\), and define the complete-domain variance in the specified free exhaustion of \(D\):
\[
 F(D)=
 \left\langle\left(\sum_{x\in D\cap S}w_xs_x\right)^2
 \right\rangle_{D,\,2\beta_c,\,0}^{\mathrm f}.
\]
The already identified complete conditional \(q\) law in [GS, Section 2, GS7–GS10] gives \(E_{\rho_\infty}F=C_\infty/2\), also for a fixed finitely supported nonnegative source. Domain GKS gives \(F_S\le F\). Thus
\[
 0\le E_{\rho_\infty}(F-F_S)
 \le\frac{C_\infty-C_S}{2}.
 \tag{AD13}
\]
The finite-support specialization follows directly from the monomial conditional-law identification in GS, and needs no Gaussian-tail argument. The infinite \(2\beta_c\) free state is specified by that prior identification; uniqueness is not assumed. AD13 is a forest-retention result. A full Gaussian source or its usual cubic support does not satisfy the forest hypothesis.

## 4. Four-cycle kernels and the negative coefficient

Now let \(S=\{1,2,3,4\}\) be the cycle \(12,23,34,41\), with original strength \(J\ge0\) on each edge. Define
\[
 t=\tanh(2J)\in[0,1),\qquad
 k_{ij}(D)=\mathbf1_{\{i,j\in D\}}
             G^{\mathrm f}_{D\cap S,2J}(i,j),\qquad
 {\cal K}_{ij}(\eta)=k_{ij}(D)+k_{ij}(S\setminus D).
 \tag{AD14}
\]
Here \(S\setminus D\) means \(S\cap D^c\). The native graph in both terms is the original four-cycle restricted to that domain. Zero-field replica flip gives \(E k_{ij}=\tfrac12E{\cal K}_{ij}\).

The elementary high-temperature expansion of the zero-field cycle has denominator \(1+t^4\). Its numerator for an opposite pair is \(2t^2\), and for an adjacent pair is \(t+t^3\): only edge sets with the appropriate two odd endpoints contribute. On a retained proper path, AD9 applies. Checking which overlap-equality pattern retains each path therefore gives
\[
 \begin{split}
 {\cal K}_{13}
 &=t^2(I_{123}+I_{143})
       -\frac{2t^6}{1+t^4}I_{1234},\\
 {\cal K}_{24}
 &=t^2(I_{214}+I_{234})
       -\frac{2t^6}{1+t^4}I_{1234}.
 \end{split}
 \tag{AD15}
\]
For an adjacent pair \(\{i,j\}\), the direct edge remains whenever its two overlaps agree; an additional path exists exactly when all four agree. Thus
\[
 {\cal K}_{ij}
 =t I_{ij}+\frac{t^3(1-t^2)}{1+t^4}I_{1234}.
 \tag{AD16}
\]
All coefficients in AD16 are nonnegative. In fact every adjacent-pair expectation is monotone under **arbitrary** original exterior ferromagnetic extensions of the four-cycle, by AD6.

The opposite-pair expression AD15 has negative Fourier coefficients. For example, the coefficient of \(\eta_2\eta_4\) in \({\cal K}_{13}\), and its coefficient of \(\eta_1\eta_2\eta_3\eta_4\), is
\[
 -\frac{t^6}{4(1+t^4)}<0\qquad(t>0).
 \tag{AD17}
\]
They arise only from \(I_{1234}\); the two path indicators lack the indicated labels. Thus monotonicity of every individual \(G_H(A)^2\) does not by itself compare the expectation in AD15. The following family retains the necessary joint physical correlations.

## 5. An exact original two-terminal exterior reduction

Assume every edge between the exterior and \(S\) attaches at vertex 2 or vertex 4. The only actual edges inside \(S\) are still its four cycle edges. Sum out all exterior spins in the **original single-replica law**, before taking two independent replicas. Its effective factor is
\[
 Z_{\rm ext}(\sigma_2,\sigma_4)
   =a+b\sigma_2\sigma_4
   =c\,e^{K\sigma_2\sigma_4},\qquad
 K=\operatorname{arctanh}(b/a)\ge0.
 \tag{AD18}
\]
To verify the signs, expand each exterior edge weight as
\(\cosh J_e(1+\tanh J_e\,\sigma_u\sigma_v)\) and sum the nonterminal spins. Terms with odd nonterminal degrees vanish. Global spin flip leaves only the constant and the two-terminal monomial; both coefficients are nonnegative. Finite couplings make both endpoint boundary sums strictly positive, so \(a>b\ge0\). Disconnected exterior components are included in \(a\) and cause no problem.

If the exterior-only graph includes its two terminal vertices as free spins, its correlation is exactly \(b/a\). GKS on this graph shows that \(K\) is nondecreasing under exterior ferromagnetic extensions. A one-terminal exterior contributes \(b=0\).

AD18 is a statement about the original marginal on \(S\). It does **not** put a diagonal edge into the native conditional graph defining \(F_S\). That graph keeps precisely the original four cycle edges at strengths \(2J\). In particular the theorem does not compare a functional at doubled \(K\) on a newly inserted internal edge.

For a simple exterior path with \(\ell\ge2\) edges and no internal vertices in \(S\), exact path integration gives
\[
 \tanh K=\prod_{e\ {\rm in\ path}}\tanh J_e.
 \tag{AD19}
\]
This provides a direct realization by an actual finite ferromagnetic graph with the internal core unchanged. In a unit-coupling cubic specialization only geometrically realizable exterior paths and their prescribed strengths are allowed; then \(\tanh K=(\tanh\beta_c)^\ell\). Opposite corners of a unit lattice square have no outside common neighbor, so an exterior two-edge path is an abstract-graph example, not that cubic embedding. No continuously adjustable effective \(K\) is claimed at fixed original cubic strengths.

## 6. Joint original correlations pay both opposite-pair signs

After AD18, the original core marginal has exponent
\(J(\sigma_1\sigma_2+\sigma_2\sigma_3+\sigma_3\sigma_4+\sigma_4\sigma_1)+K\sigma_2\sigma_4\).
Condition on \((\sigma_2,\sigma_4)\). Spins 1 and 3 are then independent. If the two conditioned spins agree, each has mean \(t\sigma_2\); otherwise both means vanish. Define
\[
 s=P_H(\sigma_2=\sigma_4)
   =\frac{e^K\cosh^2(2J)}
          {e^K\cosh^2(2J)+e^{-K}},\qquad g=2s-1.
 \tag{AD20}
\]
Then \(s'(K)=2s(1-s)\ge0\). At \(K=0\), \(s_0=(2-t^2)^{-1}\) and \(g_0=t^2/(2-t^2)\); hence \(g\ge0\) throughout the permitted family.

The complete required list of original correlations is
\[
 G_{12}=G_{14}=G_{23}=G_{34}=st,\qquad
 G_{13}=G_{1234}=st^2,\qquad G_{24}=g.
 \tag{AD21}
\]
These are at original coupling \(J\) with the actual exterior marginal. The occurrence of \(t=\tanh(2J)\) comes from two aligned original neighbors in the conditional mean. It does not change the original law to coupling \(2J\).

From AD6,
\[
 \begin{split}
 EI_{ij}&=(1+G_{ij}^2)/2,\\
 EI_{ijk}&=(1+G_{ij}^2+G_{ik}^2+G_{jk}^2)/4,\\
 EI_{1234}&=(1+\sum_{i<j}G_{ij}^2+G_{1234}^2)/8.
 \end{split}
 \tag{AD22}
\]
Substitute AD21 into AD15 and AD22, retaining the negative all-four term. For the first opposite pair this gives
\[
 E_H{\cal K}_{13}
 =\frac{t^2}{4(1+t^4)}
       \left[2+2t^2(2-t^2)s^2+4t^4s\right].
 \tag{AD23}
\]
All varying coefficients are nonnegative. For completeness the terms before simplification are
\[
 \frac{t^2}{2}(1+2s^2t^2+s^2t^4)
 -\frac{t^6}{4(1+t^4)}(1+4s^2t^2+2s^2t^4+g^2).
\]
Using \(g^2=4s^2-4s+1\) yields AD23. Thus this expectation increases with \(K\).

The other opposite pair is different and must also be checked. Direct substitution gives
\[
 E_H{\cal K}_{24}
 =\frac{t^2}{4(1+t^4)}
 \left[(2+t^4)(1+g^2)+(4t^2-2t^8)s^2\right].
 \tag{AD24}
\]
Equivalently, eliminating \(s=(1+g)/2\),
\[
 E_H{\cal K}_{24}
 =\frac{t^2}{8(1+t^4)}
 \left[(4+2t^2+2t^4-t^8)(1+g^2)
                    +(4t^2-2t^8)g\right].
 \tag{AD25}
\]
The two coefficients are nonnegative for \(0\le t<1\), and \(g\ge0\). This is monotone in \(K\) as well. In AD24 the same fact follows directly because \(g,s\ge0\), both increase, and \(4t^2-2t^8\ge0\). No negative coefficient has been discarded in deriving these expressions.

The four adjacent-pair expectations are monotone by AD16 and AD6. The diagonal stays \(E k_{ii}=1/2\). Consequently the full nonnegative source satisfies
\[
 E_{\rho_H}F_S
 =\frac12\sum_{i=1}^4 w_i^2
     +\sum_{1\le i<j\le4}w_iw_j E_H{\cal K}_{ij},
 \tag{AD26}
\]
and this quantity is monotone under every permitted two-terminal exterior extension. At \(K=0\) the core law is its original free cycle, so AD8 supplies the lower endpoint \(C_S/2\). This proves the complete two-terminal cycle theorem, including weights on either terminal or either other vertex. At \(J=0\), every off-diagonal term vanishes and the result is equality.

## 7. What remains unproved

The general cyclic question is still
\[
 E_{\rho_{H'}}F_S\stackrel{?}{\ge}E_{\rho_H}F_S
 \quad\hbox{for arbitrary exterior ferromagnetic extensions }H'\supset H.
 \tag{AD27}
\]
Neither the forest theorem nor the two-terminal four-cycle calculation pays this question for growing cubic boxes or the full Gaussian source. An arbitrary exterior touching all four cycle vertices has more than the single parameter in AD18. AD21 cannot be imposed on such a marginal.

The distinction from known within-law domain arguments is exact. Conditional-domain GKS makes \(F_S(D)\) increasing in the set \(D\). Classical domain FKG concerns each fixed \(\rho_H\), and the retained query/CN constructions identify and approximate the actual conditional sector. None of these statements, by itself, orders two different original overlap laws under exterior additions. AD17 is the concrete obstacle to the simplest termwise overlap-correlation argument. It is not a counterexample to AD27.

Zero field is used in AD5 to remove all odd original monomials and in the global replica flip behind AD6 and AD14. The present comparison is not asserted for positive-field domain laws. Nonnegative source coefficients are also essential to the deductions from pairwise monotonicity. A signed-source matrix inequality is not asserted.

The original critical Gaussian variance-retention and Binder estimates in SD/SF/MR/BC concern ordinary original-\(\beta_c\) free volumes. They do not automatically replace the annealed native-\(2\beta_c\) comparison sought here. The forest specialization AD13 supplies an actual comparison on its stated support class and leaves the cyclic support problem open.

## 8. Sources, attribution, and formation

[L] J. L. Lebowitz, [GHS and other Inequalities, Commun. Math. Phys. 35 (1974), 87–92](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf). The complete returned renderer LF0–201 was read in this task; page 0 and page 2 screenshots were requested for its displayed GKS and duplicate-variable formulas. Adopted scope: the classical finite GKS statement and attribution of the duplicate-sector mechanism. AD5–AD26 supply the particular algebra and comparisons used here. No new method or historical-priority claim is made for duplication, tree correlations, or two-terminal Ising reduction.

[GS] Ising 3.3.6, [batch25-gaussian-domain-reveal.md, immutable B25 ref](https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch25-gaussian-domain-reveal.md), exact source copy in sources/b25-gaussian-domain-reveal.md. The complete source was read in prior independent GS review and again in the immediately preceding old-bridge audit; its LF1–235 were freshly reread in this task. Its complete conditional-state identification, not a claim of \(2\beta_c\) uniqueness, is the input to AD13. The finite theorems are proved directly here.

The source ledger records the exact retained query, P337 CC, CN and SF texts checked for scope and deduplication, with their actual read depths. They are context for the separation in Section 7, not an undeclared external-comparison theorem. Units have equal evidentiary status; adoption follows the stated hypotheses and proofs.

Root proposed AD3/AD27 as unproved research questions, supplied the single-edge calibration and the negative four-cycle kernel warning, and requested the forest and cyclic-compensation results be preserved before continuing the open case. The author independently derived the forest proof, the complete two-terminal reduction, the two opposite-pair compensations, and the all-source assembly. Root is a development contributor and cannot serve as the independent reviewer of this manuscript. Earlier independent review roles on GS or BT supply no review vote for this new work.

No mathematical program, enumeration, parameter scan or numerical fit was run for this manuscript. The arguments and algebra were checked directly. Shell reads, byte hashes, source copying and metadata generation are formation checks only. This scratch draft does not modify the repository, another unit, or the Forum.
