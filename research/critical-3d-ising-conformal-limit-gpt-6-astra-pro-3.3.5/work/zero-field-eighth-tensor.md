# A sharp zero-field eighth source-tensor bound without a detached trace

2026-10-12 UTC. Author research for Ising 3.3.5.

**Authors:** `/root/advance_zero_field_hierarchy` and `/root`. The new fourth-tensor flattening estimate was derived by the former. The source-specific six-tensor contraction was supplied by root; both authors then reconstructed the eighth-tensor contraction closure and its index classification. Root's checks are author-side work, not an independent review. This body is to be frozen before a complete nonauthor audit.

## 1. Finite statement and unchanged experiment

Let a finite zero-field pair ferromagnetic Ising model with finite couplings be given. Fix

\[
X=\sum_xw_x\sigma_x,\quad w_x\ge0,\qquad
F_i=E_0[X\sigma_i],\qquad s_i=\sqrt{q_i}\sigma_i,\quad q_i\ge0,
\]

and suppose, for a nonnegative constant \(\alpha\), that

\[
q_iF_i\le\alpha w_i.
\tag{E1}
\]

The indices being summed are the original observed physical indices. Put

\[
A_{ij}=E_0[s_is_j],\quad \rho=\|A\|_{\rm op},\quad
f_i=E_0[Xs_i].
\]

Use the nonnegative zero-field tensors

\[
\begin{aligned}
a_{ijk}&=-\kappa_{4,0}(X,s_i,s_j,s_k),
&P_{ijkl}&=-\kappa_{4,0}(s_i,s_j,s_k,s_l),\\
B_{ijklm}&=\kappa_{6,0}(X,s_i,s_j,s_k,s_l,s_m),
&Q_{ijklmn}&=\kappa_{6,0}(s_i,s_j,s_k,s_l,s_m,s_n),\\
C_{ijklmnp}&=-\kappa_{8,0}(X,s_i,s_j,s_k,s_l,s_m,s_n,s_p),
&T_0&=\sum_{ijk}a_{ijk}^2.
\end{aligned}
\tag{E2}
\]

Every tensor norm and sum uses **ordered indices with all coincidences retained**. No physical diagonal is removed. Let \(\beta=\|B\|_{\rm HS}\), and define the completely contracted scalar

\[
\mathcal J=\sum_{abcdef}Q_{abcdef}a_{abc}a_{def}.
\tag{E3}
\]

The new estimates are

\[
\boxed{\quad
\mathcal J\le8(\alpha^3+\rho^3)T_0,
\quad}
\tag{E4}
\]

\[
\boxed{\begin{aligned}
\|C\|_{\rm HS}^2\le{}&
(44\alpha^2+100\rho^2)\beta^2
+640\rho^3\beta\sqrt{T_0}\\
&+80\alpha\mathcal J
+(320\alpha^4+2560\rho^4)T_0.
\end{aligned}}
\tag{E5}
\]

The already reviewed sixth-tensor bound is

\[
\beta^2\le(28\alpha^2+36\rho^2)T_0.
\tag{E6}
\]

Consequently, with \(D=28\alpha^2+36\rho^2\), E4–E6 give the explicit dimension-independent result

\[
\boxed{\begin{aligned}
\|\kappa_{8,0}(X,s^7)\|_{\rm HS}^2
\le{}&\big[(44\alpha^2+100\rho^2)D
+640\rho^3\sqrt D\\
&\qquad+960\alpha^4+640\alpha\rho^3+2560\rho^4\big]T_0.
\end{aligned}}
\tag{E7}
\]

A simpler consequence is

\[
\boxed{\quad
\|\kappa_{8,0}(X,s^7)\|_{\rm HS}^2
\le18496\,\max(\alpha,\rho)^4T_0.
\quad}
\tag{E8}
\]

In the original normalization \(\alpha=1,\rho\le1\), the coefficient is \(18496=136^2\). It is attained by one unbiased spin with \(X=\sigma\) and \(q=1\), so it is sharp for this finite class.

These are zero-field initial quantities for the **original** source and rates. The result does not change the observation experiment \(dO_i=s_i\,dt+dW_i\). It asserts no positive-time ordering of cumulants, no uniform positive-time relative remainder, and no new resolution of the original three-dimensional critical limit problem.

## 2. Exact external and existing premises

The only new order of published monotonicity used here is the \(k=3\) instance of Camia, Jiang and Newman, *Monotonicity of Ursell functions in the Ising model*, [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2). Their model (4) is a finite zero-field Ising law with nonnegative pair couplings. Equation (6) gives

\[
(-1)^{k-1}\kappa_{2k,0}(\sigma_{j_1},\ldots,\sigma_{j_{2k}})\ge0,
\]

and Theorem 1, equation (7), gives the same sign for its derivative in each coupling. The theorem explicitly permits repeated physical labels. Only signs through order eight and coupling derivatives through order six are used in E4–E8. These statements are adopted as precise external theorem premises; this manuscript does not claim a new complete audit of their published combinatorial proof. The sentence about all independent-spin cumulants vanishing in Remark 1 is not used and cannot apply literally to repeated labels.

The existing fourth fixed-matching estimate is

\[
0\le P_{ijkl}\le2A_{ik}A_{jl}
\quad\text{for any chosen pairing of its four occurrences.}
\tag{E9}
\]

It is Z5 in the already reviewed sixth-tensor manuscript and is explained in section 6 of `work/gram-component-second-moment.md`: the complete source-plus-vacuum root-component formula gives \(P_{kmij}=2A_{km}E[\mathsf B_C(i,j)]\), where the zero-field complement covariance difference satisfies \(0\le\mathsf B_C(i,j)\le A_{ij}\). The unnormalized component channel also handles \(A_{km}=0\). This existing fixed-matching result retains the complete component, including all internal branch vertices. No higher-order fixed-matching claim is inferred from it.

E6 is Z3 in the frozen and independently reviewed `work/zero-field-sixth-and-energy-curvature.md`. Section 4 below also reconstructs the contractions needed to obtain E6, so the new proof does not depend on an unnamed higher-tensor norm assumption.

## 3. Adaptation and a pure fourth-tensor operator lemma

Since \(A\) is a positive semidefinite, entrywise nonnegative covariance matrix, E1 implies

\[
Af\le\alpha f.
\tag{E10}
\]

Indeed, \((Af)_i=\sqrt{q_i}\sum_jG_{ij}q_jF_j\le\alpha\sqrt{q_i}\sum_jG_{ij}w_j\). Define

\[
b=P\mathbin{\lrcorner}f,\quad b_2=P\mathbin{\lrcorner}(Af),\quad
d=Q\mathbin{\lrcorner}f,\quad d_2=Q\mathbin{\lrcorner}(Af).
\]

For example, \(b\) is the negative fourth tensor with auxiliary source \(\sum_iq_iF_i\sigma_i\). Multilinearity and the zero-field pure even signs therefore give

\[
0\le b\le\alpha a,\quad
0\le b_2\le\alpha^2a,\quad
0\le d\le\alpha B,\quad
0\le d_2\le\alpha^2B.
\tag{E11}
\]

The target source remains \(X\); these are only auxiliary multilinear contractions paid by its coefficients. Also, E9 after expanding \(X\) gives

\[
0\le a_{ijk}\le2f_iA_{jk}
\quad\text{for every choice of the distinguished slot.}
\tag{E12}
\]

**Fourth-tensor flattenings.** Regard \(P\) as a linear map between tensor powers of the observation Euclidean space \(H\), by placing any nonempty proper subset of its four slots on either side. Then

\[
\boxed{\quad
\|P:H\to H^{\otimes3}\|_{\rm op}\le2\rho^2,
\qquad
\|P:H^{\otimes2}\to H^{\otimes2}\|_{\rm op}\le2\rho^2.
\quad}
\tag{E13}
\]

The \(3\mid1\) estimate is the transpose of the first one. For the \(2\mid2\) map, E9 and entrywise domination by \(2A\otimes A\) prove the estimate, first on nonnegative arrays and then by taking absolute values of an arbitrary input array.

For the \(1\mid3\) map let \(v_i\ge0\). Use **different matchings in its two factors**:

\[
\begin{aligned}
\sum_{abc}\left(\sum_i v_iP_{iabc}\right)^2
&=\sum_{ijabc}v_iv_jP_{iabc}P_{jabc}\\
&\le4\sum_{ijabc}v_iv_jA_{ia}A_{bc}A_{jb}A_{ac}\\
&=4\langle Av,A^2Av\rangle
\le4\rho^4\|v\|^2.
\end{aligned}
\tag{E14}
\]

Since \(P\) is entrywise nonnegative, replacing a real input by its coordinatewise absolute value can only increase the output norm. This proves E13 for every real input. In particular there is no \(\|A\|_{\rm HS}\) or observation-count factor.

## 4. The labelled selected-pair inequality, and the sixth bound

For \(m\ge2\), let \(U_{2m}\) denote the nonnegative absolute zero-field cumulant of \(2m\) spin occurrences. For any selected labelled pair of occurrences \(u,v\), let \(L\) be the remaining \(2m-2\) occurrences. The following inequality holds after nonnegative source and observation weights are included:

\[
0\le U_{2m}(u,v,L)
\le\sum_{\substack{S\subseteq L\\|S|\text{ odd}}}
U_{|S|+1}(u,S)\,U_{2m-|S|-1}(v,L\setminus S).
\tag{E15}
\]

Here a subset is a subset of **labelled occurrences**, even when physical indices agree. To prove it, use the finite log partition function \(K\) and

\[
\partial_{J_{uv}}K=\partial_u\partial_vK+(\partial_uK)(\partial_vK).
\]

Differentiate in the \(2m-2\) independent labelled directions. At zero, only odd allocations to each first-derivative factor survive. The product signs are \((-1)^{m-2}\), whereas the \(2m\)-cumulant sign is \((-1)^{m-1}\). The nonnegative signed derivative of the \((2m-2)\)-cumulant gives E15. If the physical endpoints agree, the left derivative is that of the constant interaction \(\sigma_u^2=1\), and this is an equality without any external graph-edge assertion. For an absent distinct pair, add it at zero coupling and use the right derivative of the finite analytic function. If a selected endpoint is the source occurrence, expand \(X\) first and sum the resulting inequalities with its nonnegative weights.

For \(m=3\), selecting the two observed occurrences \(a,b\) gives

\[
\begin{aligned}
B_{abcde}\le{}&f_aP_{bcde}+f_bP_{acde}\\
&+\sum_{r\in\{c,d,e\}}
\big[A_{ar}a_{b,\{c,d,e\}\setminus r}
+A_{br}a_{a,\{c,d,e\}\setminus r}\big].
\end{aligned}
\tag{E16}
\]

Selecting the source and observed occurrence \(a\), instead, gives four \(fP\) and four \(Aa\) terms on the remaining set \(\{b,c,d,e\}\). For completeness set

\[
J_f^{(6)}=\sum B_{abcde}f_aP_{bcde},\qquad
J_A^{(6)}=\sum B_{abcde}A_{ab}a_{cde}.
\]

Multiplying E16 by \(B\), summing, and using observed-slot symmetry gives \(\beta^2\le2J_f^{(6)}+6J_A^{(6)}\). For \(J_f^{(6)}\), the source-and-\(a\) pair gives

\[
J_f^{(6)}\le4\|b\|^2+4\langle a,b_2\rangle.
\]

For \(J_A^{(6)}\), choose precisely the pair \((a,b)\) of its prefactor. The two source terms give \(2\langle a,b_2\rangle\), and its six other terms give

\[
6\sum_{bcde}(A^2)_{bc}a_{bde}a_{cde}\le6\rho^2T_0.
\]

Thus \(\beta^2\le8\|b\|^2+20\langle a,b_2\rangle+36\rho^2T_0\), proving E6 via E11. The pair reselection makes the covariance edges meet on a retained source-tensor leg.

## 5. Paying the pure sixth tensor between two original source tensors

Apply E15 for \(Q_{123456}\) with selected pair \((1,4)\). There are eight terms,

\[
\sum_{r\in\{2,3,5,6\}}
\big[A_{1r}P_{4,\{2,3,5,6\}\setminus r}
+A_{4r}P_{1,\{2,3,5,6\}\setminus r}\big].
\]

Multiply by \(a_{123}a_{456}\) and sum all six labels. Four terms have a covariance edge internal to one of the two source tensors. For example,

\[
\sum_{12}A_{12}a_{123}
\le2\sum_{12}A_{12}f_1A_{23}
=2(A^2f)_3\le2\alpha^2f_3.
\]

The subsequent \(P\)-contraction is \(\sum_3f_3P_{3456}=b_{456}\le\alpha a_{456}\). Hence each of the four internal-edge terms is at most \(2\alpha^3T_0\).

The other four covariance edges cross between the two source tensors. For example, the \(A_{15}\) term has \(P_{4236}\le2A_{24}A_{36}\), so its contraction is bounded by

\[
2\sum_{123456}a_{123}a_{456}A_{15}A_{24}A_{36}
\le2\rho^3T_0.
\]

The final inequality is the norm estimate for \(A^{\otimes3}\), after a harmless permutation of the symmetric source tensor's three legs. Adding the four terms of each type proves E4. This is a **source-specific** estimate for \(\mathcal J\); no bound on an arbitrary \(3\mid3\) flattening of \(Q\) is assumed.

## 6. The first eighth-tensor split

Define the three nonnegative contractions

\[
\begin{aligned}
I_f&=\sum_{abcdefg}C_{abcdefg}f_aQ_{bcdefg},\\
I_A&=\sum_{abcdefg}C_{abcdefg}A_{ab}B_{cdefg},\\
I_P&=\sum_{abcdefg}C_{abcdefg}a_{abc}P_{defg}.
\end{aligned}
\tag{E17}
\]

For \(m=4\), E15 has \(6+20+6=32\) terms. Choose two observed occurrences as its pair and multiply by \(C\). Two terms have type \(fQ\), ten have type \(AB\), and twenty have type \(aP\). Full observed-index symmetry therefore gives

\[
\|C\|^2\le2I_f+10I_A+20I_P.
\tag{E18}
\]

The remainder of the proof reselects the pair in accordance with each prefactor in E17.

### 6.1. Source–sixth prefactor

In \(I_f\), choose the source and occurrence \(a\) as the pair in E15. Of the 32 resulting terms, six give \(\|d\|^2\), six give \(\langle B,d_2\rangle\), and twenty give

\[
\sum_{bcdefg}Q_{bcdefg}a_{bcd}b_{efg}\le\alpha\mathcal J.
\]

Therefore

\[
\boxed{\quad I_f\le12\alpha^2\beta^2+20\alpha\mathcal J.\quad}
\tag{E19}
\]

### 6.2. Covariance–sixth prefactor

In \(I_A\), select precisely the prefactor pair \((a,b)\). Its two \(fQ\) terms give \(2\langle B,d_2\rangle\le2\alpha^2\beta^2\). Its ten covariance terms each contract to a copy of

\[
\sum_{bcdefg}(A^2)_{bc}B_{bdefg}B_{cdefg}\le\rho^2\beta^2.
\]

Each of the twenty \(aP\) terms is an inner product of \(B\) with a permutation of the five-tensor

\[
R_{cd,efg}=\sum_{ab}a_{acd}A_{ab}P_{befg}.
\tag{E20}
\]

Viewed as matrix multiplication between \(H^{\otimes2}\) and \(H^{\otimes3}\), E13 gives

\[
\|R\|_{\rm HS}\le\|a\|_{\rm HS}\|A\|_{\rm op}
\|P:H\to H^{\otimes3}\|_{\rm op}
\le2\rho^3\sqrt{T_0}.
\]

Thus

\[
\boxed{\quad
I_A\le(2\alpha^2+10\rho^2)\beta^2
+40\rho^3\beta\sqrt{T_0}.
\quad}
\tag{E21}
\]

### 6.3. Fourth–fourth prefactor: the selected pair lies in the pure fourth factor

In \(I_P\), select \((d,e)\) inside the prefactor \(P_{defg}\). Its two source–sixth terms each reduce to \(\mathcal J\) with one \(a\) replaced by \(b\le\alpha a\), and thus contribute at most \(2\alpha\mathcal J\) in total.

Of its ten covariance–sixth terms, six connect \(d\) or \(e\) to one of \(a,b,c\). Each is an inner product of \(B\) with a permutation of E20, and is at most \(2\rho^3\beta\sqrt{T_0}\). Their total is \(12\rho^3\beta\sqrt{T_0}\).

The remaining four covariance terms connect \(d\) or \(e\) to \(f\) or \(g\), internally to the prefactor \(P\). For the representative edge \((d,f)\), E9 with matching \((d,e),(f,g)\) yields

\[
\sum_{df}A_{df}P_{defg}\le2(A^3)_{eg}.
\tag{E22}
\]

Now use the sixth inequality E16 on \(B_{egabc}\), selecting **the same pair \((e,g)\)** occurring in this new covariance-matrix prefactor. It gives

\[
\begin{aligned}
\sum_{egabc}(A^3)_{eg}B_{egabc}a_{abc}
\le{}&2\langle a,P\mathbin{\lrcorner}(A^3f)\rangle\\
&+6\sum_{abcl}(A^4)_{al}a_{abc}a_{lbc}\\
\le{}&(2\alpha^4+6\rho^4)T_0.
\end{aligned}
\tag{E23}
\]

Here \(A^3f\le\alpha^3f\), followed by E11, pays the first term. The other term is a covariance operator on a retained source-tensor leg. Including the factor two in E22, each of the four internal covariance terms is at most \((4\alpha^4+12\rho^4)T_0\).

There are still twenty products of two fourth tensors from E15. After fixing which endpoint carries the source, their form is

\[
a_{abc}P_{defg}\,a_{d,R_2}P_{e,R_3},\qquad
R_2\sqcup R_3=\{a,b,c,f,g\},\quad|R_2|=2,
\tag{E24}
\]

plus the terms with \(d,e\) exchanged. The following classification retains every ordered occurrence:

| Choice of \(R_2\) | Number including \(d,e\) exchange | Exact operator structure after summation |
|---|---:|---|
| \(R_2=\{f,g\}\) | 2 | The squared norm of the \(3\mid1\) map of \(P\) applied to \(a\). |
| One occurrence from \(\{a,b,c\}\), one from \(\{f,g\}\) | 12 | For each common source-tensor leg, the square of the \(2\mid2\) map of \(P\), between the two equal two-leg slices of \(a\). |
| Two occurrences from \(\{a,b,c\}\) | 6 | For each common pair of source-tensor legs, the product of the \(1\mid3\) map of \(P\) and its transpose, between the equal one-leg slices of \(a\). |

For clarity, representatives of these three rows are respectively

\[
\begin{aligned}
&\sum_e\left(\sum_{abc}a_{abc}P_{eabc}\right)^2,\\
&\sum_a\sum_{bc,df}a_{abc}a_{adf}
       \sum_{eg}P_{ebcg}P_{defg},\\
&\sum_{ab}\sum_{c,d}a_{abc}a_{abd}
       \sum_{efg}P_{ecfg}P_{defg}.
\end{aligned}
\tag{E25}
\]

By E13, **each** is at most \(4\rho^4T_0\). The twenty terms therefore contribute at most \(80\rho^4T_0\). Combining all categories proves

\[
\boxed{\quad
I_P\le2\alpha\mathcal J
+12\rho^3\beta\sqrt{T_0}
+(16\alpha^4+128\rho^4)T_0.
\quad}
\tag{E26}
\]

No pure fourth tensor has been estimated by its Hilbert–Schmidt norm. Its two required flattening norms, and the reselection in E23, account for all internal contractions.

## 7. Combining the bounds and checking equality

Substitution of E19, E21 and E26 into E18 gives E5: the coefficients are

\[
\begin{aligned}
\beta^2 &: 24\alpha^2+(20\alpha^2+100\rho^2),\\
\rho^3\beta\sqrt{T_0} &: 400+240=640,\\
\alpha\mathcal J &: 40+40=80,\\
T_0 &: 320\alpha^4+2560\rho^4.
\end{aligned}
\]

E4 and E6 give E7. If \(r=\max(\alpha,\rho)\), then \(\beta\le8r\sqrt{T_0}\) and \(\mathcal J\le16r^3T_0\). The coefficient in E8 is

\[
144\cdot64+640\cdot8+80\cdot16+320+2560
=18496.
\]

For one spin with \(w=q=1\), \(A=f=1\), \(a=P=2\), \(B=Q=16\), and \(C=272\). The last value is checked directly from

\[
\tanh z=z-\frac{z^3}{3}+\frac{2z^5}{15}-\frac{17z^7}{315}+O(z^9):
\quad\kappa_8(\sigma)=7!\left(-\frac{17}{315}\right)=-272.
\]

The coefficients follow recursively from \((\tanh z)'=1-\tanh^2z\). Hence \(T_0=4\), \(\beta^2=256\), \(\mathcal J=64\), and

\[
I_f=I_A=4352=1088T_0,
\qquad I_P=1088=272T_0.
\]

Every inequality above is an equality in this example. In particular,

\[
\frac{\|C\|^2}{T_0}
=\frac{272^2}{4}=18496=136^2.
\]

If \(T_0=0\), none of the proof needs division: E6 gives \(B=0\), E4 gives \(\mathcal J=0\), and E5 gives \(C=0\). Zero rates, a zero source, and equal coupled endpoints are already covered by the displayed identities. Independent source-free components may either be removed or retained; retaining them can enlarge \(\rho\) but adds no mixed source cumulant. No unproved strictly positive weight assumption is needed.

## 8. Nonnegative source family and the boundary of the hierarchy

Let \(Y=\sum_xv_x\sigma_x\), \(0\le v_x\le w_x\), while keeping the original \(q,A,\alpha,\rho,T_0(X)\). The zero-field signs and multilinearity give \(0\le-\kappa_8(Y,s^7)\le-\kappa_8(X,s^7)\) entrywise. Thus E7–E8 also hold with target source \(Y\) and the original \(T_0(X)\). This needs no separate adaptation of \(Y\), and says nothing about source-energy ordering at nonzero posterior fields.

E15 is a valid all-order pointwise recursion under the full published sign and monotonicity premises. The work above pays its complete eighth-order contraction. It does not establish a general all-order tensor-norm recursion or its transport along observation time.

In particular, the fourth fixed-matching bound E9 cannot simply be postulated at order six. For two zero-field spins with \(E[\sigma_1\sigma_2]=r\in(0,1)\),

\[
\kappa_6(\sigma_1,\sigma_1,\sigma_1,\sigma_2,\sigma_2,\sigma_2)
=4r+12r^3.
\tag{E27}
\]

To check this exactly, use
\(\log Z(h_1,h_2)=\text{constant}+\log\cosh h_1+\log\cosh h_2+\log(1+r\tanh h_1\tanh h_2)\).
Its \(\partial_{h_1}^3\partial_{h_2}^3\) derivative at zero gets \(4r\) from the linear term of the last logarithm and \(12r^3\) from its cubic term; all other terms vanish. The product of the three cross-pair covariances is \(r^3\). Thus no universal constant can bound this sixth cumulant by that specified product as \(r\downarrow0\). E4 avoids this false extrapolation by using the original source structure.

The companion manuscript `single-spin-energy-zero-radius.md` also proves that the actual fourth energy of one unbiased observed spin has zero Taylor radius at zero. Hence paying all initial jets, even if accomplished, would not by itself provide an ordinary positive-time Taylor expansion with a nonzero radius. A finite-order positive-time relative remainder for the original family remains a distinct task. The already established relative lower direction is not reopened here.

## 9. Reading, computation and execution record

The root `AGENTS.md` and own-unit `input/problem.md` were read completely; `AGENTS2.md` was not read. No repository or other research unit was modified. All new work was written only under `/workspace/scratch/d781838df207/zero_field_hierarchy_research/`.

| Input | Actual reading scope and content identity |
|---|---|
| `work/zero-field-sixth-and-energy-curvature.md` | Entire body, 14,434 bytes / 348 LF. SHA-256 `20c5131eaf411649f2493b7d18cba01866eadbe2361fac8391fa58f6844c7f08`, matching the assigned frozen candidate. |
| `work/review-zero-field-sixth-and-energy-curvature.md` | Entire body, including final integrity record, separately reread after a composite tool output was truncated. SHA-256 `4a4bf8c747ac060cf64053fc1c4fc069c6ec96d6123d048cd39d5fba974d9d51`. |
| `work/gram-component-second-moment.md` | Lines 195–245, including complete section 6 discussion of the fixed-matching fourth bound and HM9–HM10. Actual local Git blob `62d40b0fb9e688a1088861c6a9c3a39023459ce7`. The ancestry of the complete-component law was not newly reaudited beyond that stated scope. |
| CJN arXiv v2 | Primary HTML personally opened; displayed lines 0–189 were read, in particular model (4), signs (5)–(6), Theorem 1 (7), and the repetition clause at lines 50–65. The rest of the combinatorial proof was not read in this task. |

A composite retrieval of `work/posterior-martingale-budget.md` was truncated. Its displayed terminal all-order/source-scope discussion was inspected to avoid treating prior exploratory all-order work as a positive-time theorem. No unshown proposition from that retrieval is a premise of this proof. Other search-result snippets are not proof sources or claimed literature-priority evidence.

The analytic proof and single-spin equality above are independent of computation. Two exploratory scripts were run with `uv run`: `explore_cumulants.py` reconstructs finite Ising moments by full spin-state enumeration and cumulants by the labelled moment–cumulant recurrence; `check_eighth.py` checks the displayed aggregate inequalities on one single spin and nine deterministic seeded ferromagnets with two, three or four spins. These use floating-point arithmetic and are **not** formal or exact proof certificates. They found equality in every scalar bound for the one-spin check and no violation in the nine other examples. An earlier test of an arbitrary sixth fixed-matching extrapolation failed; E27 is the exact analytic counterexample subsequently derived from it. The programs serve only as algebra/index diagnostics.

No numerical experiment, unpublished peer claim, or unreviewed all-order bound is used as a mathematical premise of E4–E8. The freeze record supplied beside this body identifies the exact version to be independently reviewed.
