# Fixed-degree information of the actual physical allocation quotient

Batch 93 adoption, 2026-10-08 UTC: frozen raw blob e636e06164fb5facbcb1ec0f23d79e2c34e652f7; its original pending-review text below is historical. The [complete review](review-fixed-degree-physical-allocation-information.md) is frozen PASS with zero mandatory changes. Author: current_six_degree_continuation. Complete independent nonauthor reviewer: retained_profile_continuation. The continuous quotient conclusion is limited to the specified multilinear local-posterior space. Exact source objects and reversible adoption are recorded in [the adoption audit](../../../../own93-intake/sources/input/total-dose-and-quotient-source-audit.md).

Unit Ising 3.3.3. 2026-10-08 UTC. Author: current_six_degree_continuation. New QPI version 1; independent review pending. Root supplied the research question and later MP source locations, not the new proof below. The frozen PAI and NDT objects are unchanged.

The additive result PAI has a quantitative extension to cross-coordinate probes. For each fixed \(p\), the odd source information in all multilinear polynomials of degree at most \(2p+1\) in the normalized local quotient posteriors is small at the original natural-plane strengths. Mixing polynomial degrees is allowed and paid explicitly. An even-source version is also proved. For the weaker sign-product record these spaces are exactly its Walsh spaces of the indicated degrees. For the full magnitude-retaining quotient, arbitrary functions of a fixed number of coordinates are a larger class; that larger class and the complete posterior are not bounded here.

## 1. Exact source and observable classes

Use the original independent zero-field ferromagnetic replicas \(\sigma,\tau\), nonzero nonnegative source \(X=\sum w_x\sigma_x\), \(X'=\sum w_x\tau_x\), variance \(V=EX^2\), and allocation \(q=\sigma\tau\). Keep
\[
 d=E(XX'/V\mid q),\qquad m=E(X^2/V\mid q),\qquad
 F_x=E(X\sigma_x),\quad s_x=F_x^2/V .
 \tag{QPI1}
\]
Here \(G(x,y)=E\sigma_x\sigma_y\), and every expectation uses the original joint probability of the replicas and independent channel noises, conditional on fixed location metadata. The projections below are in this same \(L^2\) space. We have \(Ed=0\), \(Em=1\), \(d\) is odd and \(m\) even under global allocation flip. These are the same source factors as PAI and peer 3.3.6 GA/WA/DL, without resampling source marks or changing the denominator.

Take copied observation coordinates \(\ell\), each with physical site \(x_\ell\) and physical precision \(r_\ell\). Coordinates can have the same physical site. In PAI's magnitude-retaining quotient of two independent physical Gaussian records, let
\[
 T_\ell=E(q_{x_\ell}\mid Z_\ell),\quad
 e_\ell=ET_\ell^2,\quad U_\ell=T_\ell/\sqrt{e_\ell}
 \quad(e_\ell>0).
\]
Zero-rate coordinates carry no source information and are omitted. Write \(e_S=\prod_{\ell\in S}e_\ell\). The exact local identities are
\[
 E(U_\ell\mid q)=\sqrt{e_\ell}\,q_{x_\ell},\qquad
 E(U_\ell^2\mid q)=1,\qquad e_\ell\le r_\ell^2 .
 \tag{QPI2}
\]
The second equality follows from the local bit-flip symmetry: \(T_\ell^2\) has the same conditional mean under either sign of \(q_{x_\ell}\). Conditional on \(q\), all copied outputs are independent, including copies at an identical site.

There is a second actual realization. Keep only
\(\xi_\ell=\operatorname{sgn}Y_\ell\operatorname{sgn}Y'_\ell\).
Its correlation with \(q_{x_\ell}\) is
\(\eta_\ell=[2\Phi(\sqrt{r_\ell})-1]^2\).
Then \(T_\ell=\eta_\ell\xi_\ell\), \(e_\ell=\eta_\ell^2\le r_\ell^2\), and \(U_\ell=\xi_\ell\). Thus QPI2 holds for this original BSC as well. No Gaussian allocation channel is silently identified with either physical kernel.

For a finite copied-coordinate set \(I\), write \(U_S=\prod_{\ell\in S}U_\ell\), with \(U_\varnothing=1\). The observable space \(\mathcal P_{k,I}\) is the span of these monomials for \(|S|\le k\). Every copied coordinate appears at most once per monomial. Coefficients may depend on deterministic observation locations and strengths, but not on subsequently observed magnitudes or other output values. For a countable complete record, \(\mathcal P_k\) is the closed \(L^2\) span over all finite \(I\). This definition is deliberately narrower than arbitrary multicoordinate functions for a continuous quotient. In the sign-product case it is precisely the degree-\(k\) Walsh space.

Put
\[
 c_{\ell j}=G(x_\ell,x_j)^2,\quad
 K_e=D_{\sqrt e}\,c\,D_{\sqrt e},\quad
 A_e=\sum_\ell e_\ell s_{x_\ell}^2,\quad
 B_e=\sum_{\ell,j}e_\ell e_jG(x_\ell,x_j)^4 .
 \tag{QPI3}
\]
On finite sets \(K_e\succeq0\) and \(B_e=\operatorname{Tr}K_e^2\).
All sums include diagonal and repeated-physical-site terms.

## 2. Finite, mixed-degree information theorem

Assume \(\max_\ell e_\ell\le1/2\). On every finite experiment, for each integer \(p\ge0\),
\[
 \boxed{\ 
 \|\operatorname{Proj}_{\mathcal P_{2p+1,I}}d\|_2^2
 \le C_p A_e(1+B_e)^{p(p+2)/2}.
 \ }\tag{QPI4}
\]
For every integer \(p\ge1\),
\[
 \boxed{\ 
 \|\operatorname{Proj}_{\mathcal P_{2p,I}}(m-1)\|_2^2
 \le C_p A_e(1+B_e)^{[p(p+1)-1]/2}.
 \ }\tag{QPI5}
\]
Constants depend only on the displayed degree, not the graph, source, observation dimension or copied representation. Restricting \(A_e,B_e\) to \(I\) is sufficient, and using their full nonnegative sums is an upper bound. The case \(A_e=0\) has zero left sides by the coefficient proof below.

### 2.1. The highest conditional noise degree cannot cancel

Set \(\varepsilon_\ell=U_\ell-\sqrt{e_\ell}q_{x_\ell}\). Conditional on \(q\), these variables are independent, centered, and have variances \(1-e_\ell\). For
\(P=\sum_{|S|\le k}a_SU_S\), expanding in the \(\varepsilon\)'s is a conditional orthogonal expansion. Its term at conditional noise support \(S\) with \(|S|=k\) has coefficient exactly \(a_S\), unaffected by lower polynomial degrees. Therefore
\[
 \|P\|_2^2\ge
 \sum_{|S|=k}a_S^2\prod_{\ell\in S}(1-e_\ell)
 \ge2^{-k}\sum_{|S|=k}a_S^2 .
 \tag{QPI6}
\]
This argument keeps actual allocation dependence in all lower conditional coefficients. It requires no independent-spin approximation.

### 2.2. A homogeneous Gram upper bound with a Hilbert–Schmidt cost

If \(P_j=\sum_{|S|=j}a_SU_S\), then
\[
 \|P_j\|_2^2\le C_j(1+B_e)^{j/2}
                       \sum_{|S|=j}a_S^2 .
 \tag{QPI7}
\]
To prove it, conditional independence and QPI2 give the exact Gram entry
\[
 E(U_SU_T)
 =\left(\prod_{\ell\in S\triangle T}\sqrt{e_\ell}\right)
    G_{x_{S\triangle T}}^2.
\]
The common copied coordinates have disappeared by their conditional second moment one. The repeated-label first-root pairing bound from peer DL implies for an even formal list of length \(2h\)
\[
 G_{x_1\cdots x_{2h}}^2
 \le(2h-1)!!\sum_{\text{pairings}}\prod_{\{a,b\}}c_{ab}.
 \tag{QPI8}
\]
It is the square of the ordinary Wick upper bound followed by Cauchy–Schwarz over its finitely many terms. It is not a higher-cumulant sign theorem.

Let \(\mathsf Z\) be centered Gaussian with covariance \(\Sigma=I+K_e\). Its off-diagonal entries are those of \(K_e\), and its diagonal entries are at least one. In its Wick expansion pair each common copied coordinate of \(S,T\) to itself, and pair the symmetric-difference labels. Every selected term is nonnegative. Hence the actual Gram entry is at most a degree-dependent constant times \(E(\mathsf Z_S\mathsf Z_T)\). Taking absolute values of \(a_S\) preserves their coefficient \(\ell^2\) norm, so it suffices to bound the Gaussian homogeneous polynomial with those nonnegative coefficients.

For completeness, represent these coefficients as a symmetric \(j\)-tensor supported on tuples of distinct copied indices, absorbing factors \(j!\) into \(C_j\). In a Wick pairing between two such tensors, suppose \(h\) pairs lie internally in the first tensor. Exactly \(h\) pairs lie internally in the other; the remaining \(j-2h\) pairs cross. Each internal contraction uses \(K_e\), since the identity part of \(\Sigma\) identifies two indices within the same distinct-index tensor and vanishes. Cauchy–Schwarz bounds the squared norm of the contracted tensor by \(B_e^h\) times the original squared tensor norm. The cross contraction has norm at most \(\|\Sigma\|^{j-2h}\). Finally
\[
 \|\Sigma\|\le1+\|K_e\|\le1+\sqrt{B_e},\qquad
 B_e^h(1+\sqrt{B_e})^{j-2h}
 \le C_j(1+B_e)^{j/2}.
\]
There are only degree-dependent many Wick patterns. Summing them proves QPI7, including all internal contraction and mean terms.

### 2.3. True source coefficient norms

For an odd degree \(j=2q+1\), define
\(b_j(S)=E[d\,U_S]\).
The actual two-replica identity and the first-root source bound in DL give
\[
 b_j(S)=\sqrt{e_S}\,\frac{[E(X\sigma_{x_S})]^2}{V},\qquad
 E(X\sigma_{x_S})/\sqrt V
 \le\sum_{\ell\in S}\sqrt{s_{x_\ell}}\,
                  G_{x_{S\setminus\ell}} .
\]
A fourth-power sum inequality, followed by the ordinary Wick bound on the remaining \(2q\) labels raised to its fourth power, gives
\[
 \sum_{|S|=2q+1}b_j(S)^2\le C_q A_e B_e^q .
 \tag{QPI9}
\]
Here is the contraction explicitly: isolate one source label with factor \(e_\ell s_{x_\ell}^2\); the paired remaining labels contribute products of \(e_i e_jG_{ij}^4\). Summing each pair gives \(B_e\). Allowing all ordered copied indices only enlarges the nonnegative sum, so exclusions and coinciding physical sites do not create an error. For \(q=0\) this is the exact singleton coefficient.

For even \(j=2q\), \(q\ge1\), let
\(a_j^{m}(S)=E[(m-1)U_S]\).
The exact centered coefficient and DL's two-source bound give
\[
 E[(m-1)q_{x_S}]
 =\frac{G_{x_S}}{V}\operatorname{Cov}(X^2,\sigma_{x_S})
 \le2G_{x_S}\sum_{\ell<k\in S}
       \sqrt{s_{x_\ell}s_{x_k}}\,
                     G_{x_{S\setminus\{\ell,k\}}}.
\]
Squaring the finite sum and applying QPI8 to the two remaining correlation squares yields
\[
 \sum_{|S|=2q}a_j^{m}(S)^2
       \le C_q A_e B_e^{q-1/2}.
 \tag{QPI10}
\]
To check the half power and source factors, each pair of Wick matchings has one matching on all \(2q\) labels and one on the labels excluding the two marked source positions. Their union consists of one path between those positions and disjoint even cycles. With \(v_\ell=\sqrt{e_\ell}s_{x_\ell}\), the path sum is \(v^TK_e^l v\), bounded by \(A_e B_e^{l/2}\); each cycle of length \(h\ge2\) contributes \(\operatorname{Tr}K_e^h\le B_e^{h/2}\). The total number of edges is \(2q-1\). This proves precisely the right side of QPI10. The powers and source normalizer have not been replaced by a Gaussian physical source. Zero \(B_e\) means all rates are zero and is read separately.

### 2.4. Paying mixtures of polynomial degrees

The joint original law is invariant under \((q,U)\mapsto(-q,-U)\). Odd and even polynomial sectors are orthogonal, \(d\) is odd, and \(m-1\) is even. Consider first an arbitrary odd polynomial \(P\) of degree at most \(2p+1\). At a top odd degree \(j\), QPI6 controls its coefficient norm. QPI7 then gives
\[
 \|P_{\le j-2}\|_2
 \le\|P_{\le j}\|_2+\|P_j\|_2
 \le C_j(1+B_e)^{j/4}\|P_{\le j}\|_2 .
\]
Iterating this actual triangle inequality, rather than assuming different raw degrees orthogonal, shows
\[
 \|a^{(2q+1)}\|_{\ell^2}
 \le C_p(1+B_e)^{\frac14\sum_{r=q+1}^{p}(2r+1)}
                 \|P\|_2 .
\]
Combining with QPI9, the largest exponent in the covariance bound is
\[
 \frac14\sum_{r=q+1}^{p}(2r+1)+\frac q2
 =\frac{p(p+2)-q^2}{4}
 \le\frac{p(p+2)}4 .
\]
Consequently
\(|E(dP)|\le C_p\sqrt{A_e}(1+B_e)^{p(p+2)/4}\|P\|_2\).
The variational characterization of orthogonal projection proves QPI4.

For an even polynomial of degree at most \(2p\), perform the same stripping down to its constant. The constant has zero covariance with \(m-1\). At degree \(2q\), QPI10 and the coefficient bound give exponent
\[
 \frac14\sum_{r=q+1}^{p}2r+\frac q2-\frac14
 =\frac{p(p+1)-q^2+q-1}{4}
 \le\frac{p(p+1)-1}{4}.
\]
Squaring the resulting covariance inequality proves QPI5. A constant or lower-degree control variate has therefore been paid; it is not silently excluded from the theorem.

## 3. Complete physical planes on the same actual SQ

Now use the full original Gaussian \(w_R\), the original \(V_R,\lambda_R\), and any finite copied list of parallel planes. Keep
\[
 r_{j,u}=\alpha_j\zeta_R(u)/\Lambda_R,\qquad
 S_2=\sum_j\alpha_j^2,\qquad
 \max_j\alpha_j/\Lambda_R\le1/\sqrt2.
\]
PAI2–7 give QPI2 and the required \(e_*\le1/2\). PAI11's source sum is
\[
 A_e\le C S_2/R^2 .
 \tag{QPI11}
\]
There is an equally uniform fourth-correlation sum:
\[
 B_e\le C S_2^2 .
 \tag{QPI12}
\]
It needs no new infrared theorem. The completely read QT3 same-SQ all-space envelope gives, after dropping the normal separation,
\[
 G((s-t,u-v))^4
 \le C\lambda_R^4
 \left[R^{-6}(1+|u-v|_\infty)^{-6}+R^{-12}\right].
\]
The full transverse Gaussian sum against the first kernel is \(O(R^2)\), because the two-dimensional power-six kernel is summable and \(\zeta_R^2\le1\). The constant-kernel sum is \(O(R^4)\). Use \(e_{j,u}\le\alpha_j^2\zeta_R(u)^2/\Lambda_R^2\) and
\(\Lambda_R^4\asymp\lambda_R^4/R^4\).
Their product proves QPI12, uniformly over every pair of normal heights and with coincident planes included.

For every fixed integer \(p\), QPI4–5 therefore imply
\[
 \begin{split}
 \|\operatorname{Proj}_{\mathcal P_{2p+1}}d_R\|_2^2
 &\le C_p R^{-2}(1+S_2)^{(p+1)^2},\\
 \|\operatorname{Proj}_{\mathcal P_{2p}}(m_R-1)\|_2^2
 &\le C_p R^{-2}(1+S_2)^{p(p+1)}
 \quad(p\ge1).
 \end{split}\tag{QPI13}
\]
These bounds concern the exact infinite-plane record at each fixed radius. To obtain it, increase finite copied-coordinate observers. The projection energies onto their finite-degree spaces increase to the projection energy on the defined closed union. The nonnegative \(A_e,B_e\) sums are bounded by QPI11–12. Thus no infinite Gaussian inverse, trace convergence assumption, or observer-size constant is required. Actual fixed-summable-source and critical passage uses the original spin sums and the finite-label inequalities from DL/PAI, before varying \(R\).

At a fixed per-copy strength \(\alpha\), \(S_2=\alpha^2M_R\). In particular, for each fixed \(p\), both energies vanish whenever \(M_R=O(\sqrt{\log\log(3+R)})\). PAI12's elementary diagonal deficit bound proves that the separate NDT schedule has this growth bound. This uses only the definition of that schedule, not NDT's separate output theorem. The original iid location metadata may be retained and all coefficients may depend on that metadata: the inequalities hold uniformly for every location list, so averaging preserves them.

## 4. What the cross-coordinate result does and does not connect

For the sign-product record, QPI13 controls every Walsh polynomial of the fixed stated degree, hence every linear combination of functions depending on at most that many copied bits. It permits overlapping subsets, repeated physical sites and lower-degree counterterms. For the magnitude-retaining quotient it controls the explicit multilinear polynomial space in its optimal local posteriors. An arbitrary function of even a few continuous quotient coordinates can lie outside that space. Arbitrary data-dependent polynomial coefficients are also outside it.

Neither conclusion bounds the full posterior \(E(d_R\mid Z)\) or \(E(m_R\mid Z)\). The finite-degree spaces exhaust the finite sign-record function space only with a degree depending on the window; the constants above are degree-dependent and no such exchange is proved. For continuous quotients, even that finite-window assertion would require enlarging the local function class. The result locates a quantitative obstruction to every fixed-degree use of the original weak physical record, not to all nonlinear inference.

As post-PAI-freeze context, the new same-unit MP and its complete review were read at commit `dd0c272a836618323910aac7e0b55417dab4d26b`: main213 LF, review183 LF, report151 LF. MP proves a hard-allocation even-mode lower bound using separated macroscopic boxes. Its review additionally credits the stronger WS/WA/QB hard-mode branch \((c/D_R-\delta_R)_+\). Those lower bounds act on the unnoised \(q\) observation. They do not transfer a covariance or an estimator through this physical quotient without paying the noise; conversely QPI13 is not an upper bound on those hard-allocation quantities. No MP proof step is used in QPI4–13.

All allocation densities, copied records and source moments here are actual original ones. Conditional source normalization is unchanged. The alternative current-deleted output law and the original law are not substituted into each other's allocation source functions. The same-source raw physical RLS recovery still need not pass through this quotient; QPI makes the finite-degree break precise. A higher-order or genuinely nonpolynomial same-kernel estimate, or a paid change of strength/observation, is still needed to obtain an informative odd/native lower bound.

The proof uses no high-cumulant monotonicity, posterior covariance ceiling, scalar Gaussian replacement of the physical Ising field, graph enumeration, numerical fit or external code. Old PAI/NDT/FUV and peer files are unchanged. The original non-Gaussian conformal scaling-limit problem remains open.

