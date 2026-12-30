# Two-source path growth in the actual magnetic response contact

**Scratch analytical candidate; Ising 3.3.9; author /root/contact_path_growth; 2026-10-12 UTC.**
This manuscript is new work and awaits designated nonauthor review. The same path candidate was independently suggested and its ordered-endpoint factor checked by root. Neither that discussion nor author checking is an independent review. Earlier reviewed and committed manuscripts remain unchanged. No mathematical program, enumeration, simulation, or old checker was run.

The source, variance, and full current below are those of the original infinite critical free nearest-neighbor Ising model on \(\mathbb Z^3\). The result strengthens the microscopic lower bound for the actual response contact to a lower bound that grows relative to \(u^2/V_N\). It supplies no scale-uniform positive contact probability. The original conformal-limit problem remains **OPEN**.

## 1. Original quantities and the statement

For every real \(N\ge1\), retain
\[
 w_N(x)=e^{-|x|_2^2/(2N^2)},\quad
 M_N=\sum_xw_N(x)\sigma_x,\quad V_N=EM_N^2,
 \quad L_N(u)=E e^{uM_N/\sqrt{V_N}},
 \quad a=u/\sqrt{V_N}.
 \tag{CPG1}
\]
Write \(G(d)=E(\sigma_0\sigma_d)\). The source-square sum and its actual variance ratio are
\[
 W_{2,N}=\sum_xw_N(x)^2,\qquad
 \lambda_N=\frac{V_N}{W_{2,N}}.
 \tag{CPG2}
\]
This definition of \(\lambda_N\) is local to this manuscript; \(W_{2,N}\) is the source-square sum, not the source mass \(W_{1,N}=\sum_xw_N(x)\).

Use exactly the accepted CTR3 augmentation \(\widehat{\mathsf Q}_{N,u}\) of the actual response-root law: \(J\) is its even total ghost-occurrence count after reattaching the marked root. The actual contact is CTR14,
\[
 H_{\rm con}=\{|A_r\cap C_r|\ge3\},\qquad
 q_N(u)=\widehat{\mathsf Q}_{N,u}(H_{\rm con}),
 \tag{CPG3}
\]
where \(C_r\) is the complete positive physical-current component, including all positive even counts, and \(A_r\) is the odd set of the residual ghost record.

For each integer \(m\ge1\), let
\[
 \chi^{(2)}(m)=\sum_{|d|_2\le m}G(d).
 \tag{CPG4}
\]
The superscript specifies Euclidean distance; this is a truncated susceptibility of the unchanged original infinite state.

**The parameterized bound.** For all real \(N\ge1\), all \(u>0\), all \(A>0\), and every integer \(1\le m\le N\),
\[
 \boxed{\quad
 \frac{V_N q_N(u)}{u^2}
 \ge \frac m2\,
 e^{-u^2/2-(A+m/N)^2}
 \left[1-3e^{-A^2/4}
            -\frac{\chi^{(2)}(m)}{\lambda_N}\right]_+.
 \quad}
 \tag{CPG5}
\]
This is an actual-model inequality involving the actual Gaussian pair law, with no endpoint-separation hypothesis.

For a completely explicit scale choice put
\[
 m_N=\left\lfloor(\lambda_N/108)^{1/3}\right\rfloor.
 \tag{CPG6}
\]
For every real \(N\ge1\), \(m_N\le N\). If \(m_N=0\), the next bound is read as its trivial zero lower bound. If \(m_N\ge1\), CPG5 with \(A=4\) implies
\[
 \boxed{\quad
 q_N(u)\ge\frac14e^{-25-u^2/2}
                    \frac{u^2m_N}{V_N},\qquad u>0.
 \quad}
 \tag{CPG7}
\]

The already adopted critical susceptibility divergence implies \(\lambda_N\to\infty\) through **all real \(N\to\infty\)**. Consequently, for every fixed \(U>0\),
\[
 \boxed{\quad
 \inf_{0<u\le U}\frac{q_N(u)V_N}{u^2}
 \longrightarrow\infty.
 \quad}
 \tag{CPG8}
\]
More quantitatively, for all sufficiently large real \(N\),
\[
 \boxed{\quad
 q_N(u)\ge c_U\frac{u^2\lambda_N^{1/3}}{V_N}
       =c_U\frac{u^2}{V_N^{2/3}W_{2,N}^{1/3}},
 \quad 0<u\le U,\qquad
 c_U=\frac{e^{-25-U^2/2}}{8\,108^{1/3}}.
 \quad}
 \tag{CPG9}
\]
The quantitative exponent \(1/3\) here comes only from counting sites in a three-dimensional ball. No infrared estimate, susceptibility exponent, regular variation, or power normalization is needed for CPG5–CPG9.

## 2. Exact four-occurrence subseries and its factor one half

The accepted CTR3 law is
\[
 \widehat{\mathsf Q}_{N,u}(J=j,X=x,d\omega)
 =\frac{a^j}{(j-1)!\,uL_N'(u)}
       \prod_{i=1}^j w_N(x_i)\,
       G(S(x))\,\mathbb P_0^{S(x)}(d\omega),
 \qquad j\ge2\text{ even}.
 \tag{CPG10}
\]
Here \(S(x)\) is the parity set of the **entire** tuple, including the marked occurrence. The full current law is the already constructed original fixed-source current. The identity \(L_N(u)M_1=uL_N'(u)\) is CTR1–CTR3.

For distinct \(y,z\), CC §6 gives finite complete physical components under \(\mathbb P_0^{\{y,z\}}\). Finite-component parity therefore forces \(y,z\) to lie in the same component almost surely: the component of \(y\) must contain an even number of physical odd-degree vertices, and those vertices are exactly \(y,z\). Denote that component by \(C_y\).

Retain in CPG10 the subevent \(J=4\), with \(X_1=r\) and with the residual ordered triple a permutation of \((r,y,z)\), where \(r,y,z\) are pairwise distinct. The full tuple has \(r\) twice, so its physical parity is \(\{y,z\}\); its residual odd set is \(\{r,y,z\}\). On this subevent the actual contact occurs exactly when \(r\in C_y\).

For fixed root \(r\) and an **unordered** pair \(\{y,z\}\), there are six residual orderings; they cancel \((4-1)!=6\). Summing over ordered pairs \((y,z)\) instead counts each residual multiset twice. Thus the probability \(I_N(u)\) of this selected contact subevent is exactly
\[
 \boxed{\quad
 I_N(u)=\frac{a^4}{2uL_N'(u)}
 \sum_{y\ne z} w_N(y)w_N(z)G(y-z)
 E_0^{\{y,z\}}
      \sum_{r\in C_y\setminus\{y,z\}}w_N(r)^2,
 \qquad q_N(u)\ge I_N(u).
 \quad}
 \tag{CPG11}
\]
The factor \(1/2\) is necessary. The earlier CRS construction fixed a single \(y=y(r)\); it had no such ordered-pair duplication. Distinct marked roots are distinct events. Repeated root occurrences remain in the actual factorial law and are not replaced by a new source prior.

For completeness, the accepted repeated-label Wick bound OSG17, contracted against the full nonnegative source, gives
\[
 EM_N^{2k}\le(2k-1)!!\,V_N^k.
\]
The nonnegative even series, with its exact quadratic coefficient, then gives
\[
 u^2\le uL_N'(u)\le u^2e^{u^2/2}.
 \tag{CPG12}
\]
This is a coefficient argument, not differentiation of a pointwise MGF inequality.

Let \((Y,Z)\) have the original Gaussian pair law, already denoted \(\Pi_N^{(2)}\) in peer GHSC8,
\[
 \pi_N(y,z)=\frac{w_N(y)w_N(z)G(y-z)}{V_N}.
 \tag{CPG13}
\]
For \(y\ne z\), write
\[
 B_N(y,z)=E_0^{\{y,z\}}
                \sum_{r\in C_y\setminus\{y,z\}}w_N(r)^2,
\]
and set \(B_N(y,y)=0\). It is bounded by \(W_{2,N}\), so all expectations are finite. CPG11–CPG12 give
\[
 \frac{V_Nq_N(u)}{u^2}
 \ge\frac12e^{-u^2/2} E_{\pi_N}B_N(Y,Z).
 \tag{CPG14}
\]
The pair law is an exact rewriting of one nonnegative subseries of the original contact probability. It is not asserted to be the full response-root source law.

## 3. Actual endpoint localization and escape

The already proved GHSC7 variance widening says
\(V_{\sqrt2N}\le9V_N\) for every real \(N\ge1\). Therefore ordinary Cauchy–Schwarz in the original spin probability space gives
\[
 \begin{split}
 E_{\pi_N}e^{|Y|_2^2/(4N^2)}
 &=\frac{E(M_{\sqrt2N}M_N)}{V_N}\\
 &\le\sqrt{\frac{V_{\sqrt2N}}{V_N}}\le3.
 \end{split}
 \tag{CPG15}
\]
Only one endpoint is widened in this expectation. Consequently
\[
 \pi_N\{|Y|_2>AN\}\le3e^{-A^2/4}.
 \tag{CPG16}
\]

For a fixed displacement \(d\), translation in \(\ell^2\) and Cauchy–Schwarz yield
\[
 \sum_yw_N(y)w_N(y+d)\le W_{2,N}.
\]
Hence the actual pair law obeys
\[
 \boxed{\quad
 \pi_N\{|Y-Z|_2\le m\}
 \le\frac{W_{2,N}}{V_N}
                    \sum_{|d|_2\le m}G(d)
 =\frac{\chi^{(2)}(m)}{\lambda_N}.
 \quad}
 \tag{CPG17}
\]
This bound retains repeated pairs, including \(Y=Z\); they are removed only by the displayed separation event.

The Gaussian envelope GHSC2 pays the divergence of \(\lambda_N\) directly. Let
\[
 F_N(y)=\sum_z w_N(z)G(y-z).
\]
Evenness and nonnegativity of \(G\) give the exact elementary lower bound
\[
 F_N(y)=w_N(y)\sum_dG(d)w_N(d)
                      \cosh(y\cdot d/N^2)
 \ge w_N(y)F_N(0).
\]
After multiplying by \(w_N(y)\) and summing,
\[
 \boxed{\quad
 \lambda_N\ge F_N(0)
 =\sum_d e^{-|d|_2^2/(2N^2)}G(d)
 \longrightarrow\sum_dG(d)=\infty.
 \quad}
 \tag{CPG18}
\]
The last step is monotone convergence through all real \(N\). The needed critical susceptibility divergence is the inherited original-state input checked in own review-real-response, §6: Duminil-Copin–Tassion, Proposition 2.2, gives divergence for the critical plus state, and the adopted ADCS critical uniqueness identifies the prescribed free state with it. No new primary proof of either classical input is claimed here. The stronger baseline susceptibility exponent is unnecessary.

In particular CPG17 forces separation beyond every fixed lattice radius in probability. It does **not** assert separation proportional to \(N\), a tight nondegenerate rescaled separation, or a critical exponent.

## 4. A deterministic initial segment of the genuine connecting path

Fix an integer \(1\le m\le N\). Suppose
\[
 |y|_2\le AN,\qquad |y-z|_2>m.
 \tag{CPG19}
\]
Under the actual two-source current, choose any simple nearest-neighbor path in \(C_y\) from \(y\) to \(z\). Such a finite path exists by their proved connectivity. Its length is an integer strictly larger than \(m\), because Euclidean distance is bounded by path length. Its first \(m\) vertices after \(y\), say \(r_1,\ldots,r_m\), are distinct and exclude both source vertices. They satisfy
\[
 |r_i-y|_2\le i\le m,\qquad
 w_N(r_i)^2=e^{-|r_i|_2^2/N^2}
                      \ge e^{-(A+m/N)^2}.
\]
Thus the following bound holds for every such current realization:
\[
 \sum_{r\in C_y\setminus\{y,z\}}w_N(r)^2
       \ge m e^{-(A+m/N)^2}.
 \tag{CPG20}
\]
No upper bound on the path length, any later excursion, or the component diameter is used. A measurable path selection is not needed for this pointwise existence argument; a shortest path with a fixed lexicographic tie rule would also suffice.

The union bound with CPG16–CPG17 gives
\[
 \pi_N\{|Y|_2\le AN,\ |Y-Z|_2>m\}
 \ge\left[1-3e^{-A^2/4}
                 -\frac{\chi^{(2)}(m)}{\lambda_N}\right]_+.
 \tag{CPG21}
\]
Average CPG20 on this event and apply CPG14. This proves CPG5 with all its constants and quantifiers. The localization concerns the first \(m\) genuine physical vertices only; it never replaces the source or current by its restriction to a ball.

## 5. Explicit scale and uniform-field growth

Since \(0\le G(d)\le1\), for integer \(m\ge1\),
\[
 \chi^{(2)}(m)\le(2m+1)^3\le27m^3.
 \tag{CPG22}
\]
The elementary full-Gaussian bounds GHSC4 give
\[
 W_{1,N}\le16N^3,\qquad
 W_{2,N}\ge\pi^{3/2}N^3.
\]
Since \(|M_N|\le W_{1,N}\),
\[
 \lambda_N=V_N/W_{2,N}
 \le \frac{256}{\pi^{3/2}}N^3<108N^3.
 \tag{CPG23}
\]
Thus CPG6 indeed gives \(m_N\le N\). When \(m_N\ge1\),
\[
 \frac{\chi^{(2)}(m_N)}{\lambda_N}\le\frac14,
 \qquad
 1-3e^{-4}-\frac14>\frac12,
 \qquad (4+m_N/N)^2\le25.
\]
Substituting into CPG5 proves CPG7. CPG18 implies \(m_N\to\infty\), and replacing \(e^{-u^2/2}\) by \(e^{-U^2/2}\) proves CPG8 uniformly down to arbitrarily small positive \(u\).

Once \(\lambda_N\ge864\), the quantity \((\lambda_N/108)^{1/3}\) is at least two, so its floor is at least half itself. CPG7 then proves CPG9. The threshold holds for every sufficiently large real \(N\), with no subsequence selection. Constants are independent of the choice of \(u\in(0,U]\).

## 6. Exact remaining boundary of the mechanism

The selected repeated-root contribution itself admits the upper bound
\[
 \boxed{\quad
 I_N(u)\le\frac{u^2}{2\lambda_N},
 \qquad
 \sup_{0<u\le U}I_N(u)
 \le\frac{U^2}{2\lambda_N}\longrightarrow0.
 \quad}
 \tag{CPG24}
\]
Indeed \(B_N\le W_{2,N}\), the total pair mass is one, and the lower side of CPG12 inserted into CPG11 gives this inequality. Thus the isolated \(J=4\) repeated-root subevent used here cannot by itself provide a bounded-field positive contact amplitude. CPG24 is an upper bound for \(I_N\), **not** for the full \(q_N\), which includes other source patterns and all higher counts.

The new conclusion is a quantitative lower estimate for the actual contact and an unbounded improvement over \(u^2/V_N\). It is compatible with \(q_N(u)\to0\). It does not produce three macroscopically separated odd source groups, a scale-uniform radial-response excess, a bounded normalized Lee–Yang zero, a positive Binder limit, or the original field's full-sequence conformal law. Connecting-path growth has not been identified with deletion variance loss, and no finite-domain comparison enters CPG5.

The parameterized form CPG5 leaves room for a stronger independently paid upper bound on \(\chi^{(2)}(m)\). The present explicit \(\lambda_N^{1/3}\) conclusion deliberately uses only the site count CPG22. An infrared upgrade would be an additional sourced deduction, not part of this proof's premises.

## 7. Sources, direct reading, and limit order

All source and current constructions are completed at each fixed \(N,u\). Every tuple/current sum in CPG11 is nonnegative; its rooted component weight is bounded by the deterministic finite number \(W_{2,N}\). Tonelli justifies its rearrangement. Finite-component parity is invoked only in the actual infinite current after the adopted CC construction. There is no moving-source thermodynamic interchange and no derivation of infinite connectivity merely from finite-edge convergence.

Credited inputs and actual reading for this manuscript:

- Own [current-center.md](https://github.com/TheorySwampland/ising-model/blob/c94b34eed60c7b01d820b777b5ba25beab6ed14d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/current-center.md), complete manuscript read; only CTR1–CTR4 and CTR14's actual law/contact definitions are needed here. The barycenter tail is not a premise of CPG5.
- Own [component-contact.md](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/component-contact.md), complete §6.1–§6.4 and ending scope/source paragraphs freshly read; adopted finite complete components for every fixed finite-even-source current, with their actual fixed-source construction.
- Own [odd-source-gas.md](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/odd-source-gas.md), §5 OSG17 and its complete repeated-label proof freshly read; supplies the contracted moment bound in CPG12.
- Peer 3.3.3 [gaussian-heat-scale-bridge.md](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-heat-scale-bridge.md), fixed blob `e6ef035f99f0058436c54cf3563d6a8c9a8a991e`, complete manuscript freshly fetched and read. Only GHSC2, GHSC4 and the variance part of GHSC6–GHSC7 are adopted, with GHSC8 credit for the already defined two-point law. Its four-defect law and heat-amplitude conclusions are not transferred to the response law.
- Own [review-real-response.md](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/review-real-response.md), §6 freshly read for the exact original critical susceptibility-divergence provenance. Its cited primary Duminil-Copin–Tassion Proposition 2.2 and ADCS uniqueness are inherited inputs; no fresh full primary reread is claimed.
- Scratch `ctr-relative-block-scout.md` and `ctr-relative-block-strengthening.md`, both read completely, suggested the actual four-occurrence contact subseries. Their new tail and finite-energy conclusions are not premises of CPG5–CPG24. The latter's \(u^2/V_N\) bound is the comparison being strengthened.

Own magnetic-scale §2 and boundary-scale §4 were read during source navigation. Their stronger quantitative susceptibility inputs are not adopted in the current proof. Other units remain read-only, and no remote commit or forum operation was performed by this author.
