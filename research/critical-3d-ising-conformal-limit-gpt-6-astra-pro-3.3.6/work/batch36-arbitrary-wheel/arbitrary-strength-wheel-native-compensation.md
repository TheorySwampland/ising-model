# Arbitrary-strength wheel compensation and exact finite lattice transfer

**Unit Ising 3.3.6 — AW. Authors: /root/noncollision_response_review (NR) and /root. 2026-10-12 UTC. Complete author candidate; zero independent AW review votes at formation.** All mathematical derivations are by hand. The original full non-Gaussian three-dimensional critical Ising conformal-limit target remains **OPEN**.

We prove nonnegative native covariance for the two opposite retained pairs of a five-vertex wheel with four arbitrary finite nonnegative spoke strengths and four arbitrary finite nonnegative rim strengths. The proof controls the actual conditional four-orbit posterior, including its opposing cone responses. A graph-derived partition bound alone is insufficient: two path-moment bounds and a nonnegative four-corner expression pay the entire covariance numerator. The actual posterior normalizer is retained throughout.

The original-law degree-two refinement theorem then transfers the result to the planar nine-vertex 3×3 nearest-neighbor grid with twelve arbitrary finite nonnegative original edge strengths. Its center, with four retained terminals, is never eliminated. The theorem concerns these two fixed opposite pairs; it does not assert association of the whole native vector or a general four-terminal elimination rule.

The exact finite two-replica allocation and conditional GKS ceiling are credited to [NQ](sources/NQ.md) and [NQR](sources/NQR.md); the simultaneous-parity identity is credited to [NG](sources/NG.md) and [NGR](sources/NGR.md). The refinement mechanism is [TI](sources/TI.md), [TIR](sources/TIR.md), and its fully stated degree-two implementation in the accepted [NW v2](sources/NW.md). Both stages of NW's complete continuing review, [NWR1](sources/NWR1.md) and [NWR2](sources/NWR2.md), are retained. Exact source versions, personal reading ranges, authorship, the required NW R1 prose revision, and its actual final reception are separated in the source ledger and formation archive. None is an independent AW vote.

## 1. Exact original law and the marked finite graph

On a finite graph G=(V,E), take zero field, free boundary, and finite original pair strengths J_e≥0. Use normalized counting partitions
\[
 Z_G(J)=2^{-|V|}\sum_{\sigma\in\{-1,1\}^V}
            \exp\left(\sum_{e=ij}J_e\sigma_i\sigma_j\right).
\]
The empty partition and empty spin product are one. Parallel pair strengths, if present in a representation, are added. Zero-strength edges may be omitted. Draw two independent samples \(\sigma,\sigma'\) from this same original law and put \(\eta_i=\sigma_i\sigma'_i\). The substitution \(\sigma'=\eta\sigma\) gives
\[
 \rho_J(\eta)
 =\frac{2^{-|V|}Z_{G[U]}(2J)Z_{G[V\setminus U]}(2J)}
        {Z_G(J)^2},\qquad U=\{i:\eta_i=+1\},
 \qquad K_S(\eta)=E[\sigma_S\mid\eta].
 \tag{AW1}
\]
Conditionally on the entire overlap, the two induced monochromatic sectors are independent free zero-field models at twice the original strengths, retaining every induced original edge. Every finite allocation has strictly positive mass. No independent-color posterior is substituted.

For even S, free spin-flip symmetry and finite GKS give \(0\le K_S\le1\), \(E_\rho K_S=g_S:=E\sigma_S\), \(K_S(-\eta)=K_S(\eta)\), and \(\eta_S K_S=K_S\). Odd marked parity in either sector, or in one of its free components, makes the corresponding moment zero. Empty sources give one; repeated spin labels reduce by symmetric difference.

The wheel has vertices \(0,1,2,3,4\), spokes \(0i\), and rim edges \(12,23,34,41\). Its arbitrary native strengths are \(a_i\ge0\) on the spokes and \(b_1,b_2,b_3,b_4\ge0\) on those respective rim edges, all finite. Original strengths are their halves. There are no edges \(13\) or \(24\). The two fixed marked pairs are \(A=\{1,3\}\), \(B=\{2,4\}\). Missing edges are represented by zero strength.

Set
\[
 F=Z_{\rm wheel}(2J),\qquad H=Z_{\rm rim}(b_1,b_2,b_3,b_4),\qquad
 P=\cosh a_1\cosh a_3,\qquad Q=\cosh a_2\cosh a_4,
 \tag{AW2}
\]
and
\[
 a=\tanh a_1\tanh a_3,\qquad b=\tanh a_2\tanh a_4,
 \qquad M=P(1-a)=\cosh(a_1-a_3),\qquad
 N=Q(1-b)=\cosh(a_2-a_4).
 \tag{AW3}
\]
Here the unindexed a,b are cone pair moments; the indexed \(a_i,b_i\) are native edge strengths. In particular \(1\le M\le P\), \(1\le N\le Q\), and \(a,b\in[0,1)\). Write \(f_A,f_B\) for the full native wheel pair moments and \(h,k\) for the native rim moments of \(13,24\).

## 2. The complete actual four-orbit posterior

Condition on \(E=\{\eta_A=\eta_B=+1\}\). Each pair has a common overlap color; with the center there are eight allocations, paired into four global-reversal orbits. Pinning \(\eta_0=+1\) chooses one representative per orbit. Global reversal preserves both orbit weights and the kernel vector. The following table is exhaustive.

| Pair colors relative to the center | Induced native sectors | Unscaled weight | \((K_A,K_B)\) |
|---|---|---:|---|
| \((+,+)\) | Full wheel | \(F\) | \((f_A,f_B)\) |
| \((-,-)\) | Rim and isolated center | \(H\) | \((h,k)\) |
| \((+,-)\) | A two-spoke cone and two B isolates | \(P\) | \((a,0)\) |
| \((-,+)\) | Two A isolates and a B two-spoke cone | \(Q\) | \((0,b)\) |

For example, the normalized two-spoke cone partition is \(\cosh a_1\cosh a_3=P\), and its pair moment is a. Each isolated vertex has normalized partition one. The absence of \(13,24\) is used in both mixed rows.

Put \(T=F+H+P+Q>0\). An orbit with sector partition product w has unconditioned probability \(w/[16Z_{\rm wheel}(J)^2]\), from two allocations each carrying the factor \(2^{-5}\) in AW1. Hence its actual conditional probability is w/T. With original moments
\[
 m=g_A,\quad n=g_B,\quad \ell=g_{A\triangle B},\quad
 d=1+m^2+n^2+\ell^2,
\]
replica independence gives
\[
 \rho_J(E)=\frac d4=\frac{T}{16Z_{\rm wheel}(J)^2}\ge\frac14,
 \qquad T=4Z_{\rm wheel}(J)^2d.
 \tag{AW4}
\]
Every weight is strictly positive at finite strengths. Equal weights at special parameters are allowed: when all eight strengths vanish, \(F=H=P=Q=1\), \(T=4\), and each conditional probability is \(1/4\). All four weights here are unscaled normalized partitions; they are one quarter of the correspondingly scaled NW weights.

The exact conditional covariance is
\[
 c_{++}:=\operatorname{Cov}_{\rho_J}(K_A,K_B\mid E)
 =\frac{\mathcal N(F,f_A,f_B)}{T^2},
\]
\[
 \mathcal N(F,f_A,f_B)
 =T(Ff_Af_B+Hhk)
 -(Ff_A+Hh+Pa)(Ff_B+Hk+Qb).
 \tag{AW5}
\]
The negative mean-product term remains in full. In particular neither cone-cone opposition nor a potentially negative rim-cone contribution is discarded. The two kernels are not asserted to be increasing functions of the pair-color flags.

## 3. Four inequalities forced by the wheel

### 3.1. Native partition comparison

Put \(t_i=\tanh a_i\). Integrating the central native physical spin gives \(\cosh(\sum_i a_i\sigma_i)\). Its exact even expansion under the native rim law yields
\[
 F=HPQ\left[
 1+\sum_{i<j}t_it_j
             \langle\sigma_i\sigma_j\rangle_{\rm rim}
   +t_1t_2t_3t_4\langle\sigma_{1234}\rangle_{\rm rim}
 \right]\ge HPQ.
 \tag{AW6}
\]
Each coefficient and every displayed rim moment is nonnegative by finite zero-field GKS. This proves root's proposed comparison for all eight strengths. The weaker allocation determinant \(FH\ge PQ\) would not, by itself, sign AW5.

### 3.2. Exact rim disagreement traces

The identity \(1-\sigma_{13}=2\,1_{\{\sigma_3=-\sigma_1\}}\) cancels the probability \(1/2\) of that constraint under uniform counting. On this constraint the rim energy is
\[
 (b_1-b_2)\sigma_1\sigma_2+(b_4-b_3)\sigma_1\sigma_4.
\]
Averaging the three remaining uniform signs therefore gives
\[
 X:=H(1-h)=\cosh(b_1-b_2)\cosh(b_4-b_3)\ge1.
 \tag{AW7}
\]
Similarly, constraining \(\sigma_4=-\sigma_2\) gives
\[
 Y:=H(1-k)=\cosh(b_1-b_4)\cosh(b_2-b_3)\ge1.
 \tag{AW8}
\]
Since GKS gives \(h,k\ge0\), these exact identities imply
\[
 1\le X,Y\le H,\qquad 0\le h,k\le1-\frac1H.
 \tag{AW9}
\]
There is no marked-pair direct edge contributing an extra disagreement factor. Such an edge would change these formulas, so the hypothesis excluding \(13,24\) is substantive.

For reference, expanding the four rim factors and keeping the even edge subsets of this single cycle gives
\[
 H=\prod_{i=1}^4\cosh b_i
       \left(1+\prod_{i=1}^4\tanh b_i\right)\ge1.
 \tag{AW10}
\]
Only the empty edge subset and the complete cycle survive the uniform spin average. For finite nonnegative strengths, \(H=1\) exactly when every \(b_i=0\), since each \(\cosh b_i\ge1\) with equality exactly at zero.

### 3.3. Two path-moment lower bounds

First remove only spokes \(02,04\). Summing the remaining central path from 1 to 3 multiplies the rim density by \(P(1+a\sigma_{13})\). The actual \(13\) moment in that reduced native graph is \((h+a)/(1+ah)\). Adding back the two nonnegative spokes raises this fixed pair moment by GKS. Because
\[
 \frac{h+a}{1+ah}-(h+a-ha)
 =\frac{ah(1-a)(1-h)}{1+ah}\ge0,
\]
we have
\[
 f_A\ge f_A^0:=a+h-ah
       =1-\frac{MX}{PH}.
 \tag{AW11}
\]
The denominator is positive, including zero strengths. Reversing the roles of the two pairs, starting with only spokes \(02,04\), gives
\[
 f_B\ge f_B^0:=b+k-bk
       =1-\frac{NY}{QH}.
 \tag{AW12}
\]
These are simultaneous lower bounds on the two moments of the same full graph, obtained from two separate GKS comparisons. They do not posit a joint model realizing the two lower values. They imply \(f_A^0\ge\max(a,h)\), \(f_B^0\ge\max(b,k)\), supplying the moment information absent from a partition-only argument.

## 4. Monotonicity of the unnormalized numerator

Regard AW5 as a scalar expression in F and its two full-sector moment arguments, holding \(H,P,Q,a,b,h,k\) fixed. Direct differentiation gives
\[
 \begin{aligned}
 \partial_{f_A}\mathcal N
   &=F[H(f_B-k)+P f_B+Q(f_B-b)],\\
 \partial_{f_B}\mathcal N
   &=F[H(f_A-h)+P(f_A-a)+Q f_A].
 \end{aligned}
 \tag{AW13}
\]
Both are nonnegative throughout \(f_A\ge\max(a,h)\), \(f_B\ge\max(b,k)\), \(F>0\). Expanding AW5 cancels its quadratic F terms. The exact affine coefficient is
\[
 \partial_F\mathcal N
 =H(f_A-h)(f_B-k)
   +P f_B(f_A-a)+Q f_A(f_B-b)\ge0
 \tag{AW14}
\]
on this same rectangle.

The entire coordinatewise comparison stays inside that rectangle. Thus with \(F_0=HPQ>0\),
\[
 \mathcal N(F,f_A,f_B)
 \ge\mathcal N(F,f_A^0,f_B^0)
 \ge\mathcal N(F_0,f_A^0,f_B^0)=:\mathcal N_0.
 \tag{AW15}
\]
Only the numerator is being compared. When its argument F is replaced, the occurrence \(F+H+P+Q\) inside that numerator changes as part of the polynomial; the denominator of the actual covariance remains the original \(T^2\). We do not replace the original posterior by a hypothetical law having comparison parameters, or claim monotonicity of normalized covariance as F or an original edge strength changes.

At the comparison arguments, the weighted sums of the two deficits \(1-K_A,1-K_B\) are
\[
 (QM+1)X+M+Q,\qquad (PN+1)Y+P+N.
\]
Their weighted product sum is \((MN+1)XY/H+M+N\). For example the full-sector first-deficit contribution is \(F_0 MX/(PH)=QM X\), the rim contribution is X, and the cone contributions are M and Q. Therefore
\[
 \begin{aligned}
 \mathcal N_0={}&[H(PQ+1)+P+Q]
                  \left[\frac{(MN+1)XY}{H}+M+N\right]\\
 &-[(QM+1)X+M+Q][(PN+1)Y+P+N].
 \end{aligned}
 \tag{AW16}
\]
For fixed \(P,Q,M,N,H\), this expression is affine separately in X and Y.

## 5. The full nonnegative four-corner certificate

Suppose first \(H>1\). Define
\[
 \theta=\frac{H-X}{H-1}=\frac{Hh}{H-1},\qquad
 \phi=\frac{H-Y}{H-1}=\frac{Hk}{H-1}.
 \tag{AW17}
\]
By AW9 both are in \([0,1]\). Exact bilinear interpolation gives
\[
 \mathcal N_0=
 \theta\phi C_{11}+\theta(1-\phi)C_{1H}
 +(1-\theta)\phi C_{H1}+(1-\theta)(1-\phi)C_{HH},
 \tag{AW18}
\]
where the subscripts are the corner values of \((X,Y)\). Every interpolation coefficient is nonnegative and their sum is one.

At \(X=Y=H\), one has \(h=k=0\), \(f_A^0=a\), \(f_B^0=b\). Substitution in AW5 gives \(ab(F_0H-PQ)\), hence
\[
 C_{HH}=(P-M)(Q-N)(H^2-1)\ge0.
 \tag{AW19}
\]
At \(X=1,Y=H\), one has \(k=0\), \(f_B^0=b\), \(h=1-1/H\). After extracting \(bQ\), the remaining difference is
\[
 (H+P)(HP-M)-(HP+1)(H+P-M-1)
 =(M+1)(H-1)(P-1).
\]
Since \(Qb=Q-N\), this yields
\[
 C_{1H}=(Q-N)(M+1)(P-1)(H-1)\ge0.
 \tag{AW20}
\]
Interchanging the marked pairs gives
\[
 C_{H1}=(P-M)(N+1)(Q-1)(H-1)\ge0.
 \tag{AW21}
\]

For the remaining corner set
\[
 \begin{aligned}
 \mathcal B={}&(P-M)(N^2-1)+(Q-N)(M^2-1)\\
     &+(P-M)(Q-N)(M+N)\ge0.
 \end{aligned}
 \tag{AW22}
\]
Writing \(s=P-M\ge0\), \(t=Q-N\ge0\) shows directly that
\[
 \mathcal B=(PQ+1)(M+N)-(P+Q)(MN+1):
\]
the terms linear in s,t are \(s(N^2-1)\), \(t(M^2-1)\), and the mixed term is \(st(M+N)\). At \(X=Y=1\), AW16 simplifies to
\[
 (H-1)\left[(PQ+1)(M+N)
                 -\frac{(P+Q)(MN+1)}H\right],
\]
and therefore
\[
 C_{11}=(H-1)\mathcal B
       +\frac{(H-1)^2(P+Q)(MN+1)}H\ge0.
 \tag{AW23}
\]
In fact \(C_{11}>0\) whenever \(H>1\), since \(P,Q,M,N\ge1\).

Equations AW18–AW23 prove \(\mathcal N_0\ge0\) for \(H>1\). If \(H=1\), AW10 forces every rim strength to vanish. The graph is the four-leaf star, with \(F=PQ\), \(f_A=a\), \(f_B=b\), \(h=k=0\). The four weights \(PQ,1,P,Q\) factor into the two cone choices, giving \(c_{++}=0\) directly. AW16 is still defined and equals zero at \(H=X=Y=1\); no division by \(H-1\) is used.

We have proved the complete conditional theorem
\[
 \boxed{\quad
 c_{++}\ge\frac{\mathcal N_0}{T^2}\ge0
 \quad}
 \tag{AW24}
\]
for every finite nonnegative choice of all eight wheel strengths. The certificate uses the actual H,P,Q,M,N,X,Y and the actual denominator T. It is not positive association of all functions of the four atoms or of all even kernels.

## 6. Conditional strictness: paid statements and zero boundaries

If both rim opposite-pair moments \(h,k>0\), then \(\theta\phi>0\), so AW23 gives \(\mathcal N_0>0\) and \(c_{++}>0\), regardless of zero spokes. This includes every rim with at least three positive edges: that rim contains a positive path for each marked pair, each path moment is a positive product of hyperbolic tangents, and adding other nonnegative edges cannot lower it.

If all four spokes are positive, then \(P-M>0\), \(Q-N>0\), \(P>1\), and \(Q>1\). For \(H>1\), all four expressions AW19–AW23 are strictly positive. Consequently, in this expressly restricted subfamily,
\[
 \bigl[a_1,a_2,a_3,a_4>0\bigr]
 \quad\Longrightarrow\quad
 \left(c_{++}>0\ \Longleftrightarrow\
       \text{at least one }b_i>0\right).
 \tag{AW25}
\]
The reverse zero case is the exact \(H=1\) star computation. For arbitrary zero-spoke patterns, a positive weighted corner in AW18 is a sufficient strictness certificate. A zero certificate does not imply zero actual covariance, because AW11–AW15 may be strict. No full graph-theoretic iff classification for conditional strictness at arbitrary zero-edge patterns is claimed.

## 7. Whole covariance in the actual original law

Let \(D=\ell-mn\ge0\) and \(\lambda=(m^2+n^2)/d\), using the original undoubled moments of AW4. To recall the credited NG identity directly, conditional expectation and replica independence give
\[
 E[K_A\eta_B]=n\ell,\qquad E[K_B\eta_A]=m\ell.
\]
Since \(\eta_AK_A=K_A\), \(\eta_BK_B=K_B\), expanding the two parity indicators gives
\[
 E[K_A1_E]=\frac{m+n\ell}{2},\qquad
 E[K_B1_E]=\frac{n+m\ell}{2},\qquad K_AK_B=1_EK_AK_B.
\]
Thus the conditional means are \(2(m+n\ell)/d\) and \(2(n+m\ell)/d\), and
\[
 \boxed{\quad
 C:=\operatorname{Cov}_{\rho_J}(K_A,K_B)
 =\lambda D+\frac d4c_{++}.
 \quad}
 \tag{AW26}
\]
Indeed \((m+n\ell)(n+m\ell)-mn\,d=(m^2+n^2)(\ell-mn)\). The denominator \(d\ge1\) never vanishes. This is the previously paid actual-law identity, not an assumption about a new posterior.

The entrywise ceiling also has a direct actual-law proof. Set \(Y_S=(\sigma_S+\sigma'_S)/2\). Then \(E[Y_S\mid\eta]=K_S\) and \(\operatorname{Cov}(Y_A,Y_B)=D/2\). Given \(\eta\), \(Y_S=1_{\{\eta_S=+1\}}\sigma_S\), so the residual conditional covariance is a nonnegative indicator times a native GKS monomial covariance. Total covariance yields \(D/2-C\ge0\). This entrywise conclusion is not inferred from a positive-semidefinite matrix inequality.

Combining that ceiling with AW24 and AW26 gives
\[
 \boxed{\quad
 \lambda D+\frac{d\,\mathcal N_0}{4T^2}
 \le C\le\frac D2,\qquad C\ge0 .
 \quad}
 \tag{AW27}
\]
If all rim strengths vanish, the original four star-bond variables \(\sigma_0\sigma_i\) are independent by the direct finite change of variables. The disjoint products defining \(\sigma_A,\sigma_B\) are independent, so \(D=0\) and \(C=0\). This is a credited zero-rim calibration, not a new general forest theorem.

For arbitrary zero patterns there is an exact strictness criterion in original moments:
\[
 \boxed{\quad
 C>0\quad\Longleftrightarrow\quad m>0,\ n>0,\ D>0 .
 \quad}
 \tag{AW28}
\]
If the right side holds, \(\lambda D>0\) in AW27. Conversely \(C>0\) implies \(D>0\) by the ceiling. If either original mean were zero, its nonnegative native kernel would vanish almost surely, forcing C=0. This proves necessity. The criterion does not independently classify the graph configurations for which \(D=0\). The sufficient conditional strictness families from Section 6 imply strict full covariance; with four positive spokes, the full covariance also vanishes exactly at the all-zero rim and is positive for any positive rim edge.

## 8. Credited original-law degree-two refinement, with complete hypotheses

With all eight strengths positive, the wheel has triangles and is not a nearest-neighbor cubic-lattice subgraph. To transfer its bound we use the degree-two special case of TI, fully spelled out in accepted NW22–NW25. The following argument fixes its actual original law and is included to make the application checkable.

Let an unmarked vertex w have at most two distinct positive-strength neighbors i,j in the remaining vertex set W, and no other interactions. For two original strengths r,s≥0, summing only its original physical spin gives
\[
 \begin{aligned}
 2^{-1}\sum_{\sigma_w=\pm1}
       e^{r\sigma_i\sigma_w+s\sigma_w\sigma_j}
 &=\cosh r\cosh s[1+\tanh r\tanh s\,\sigma_i\sigma_j]\\
 &=\frac{\cosh r\cosh s}{\cosh\kappa}
        e^{\kappa\sigma_i\sigma_j},\\
 \kappa&=\operatorname{arctanh}(\tanh r\tanh s)\ge0.
 \end{aligned}
 \tag{AW29}
\]
For finite r,s, \(\tanh r\tanh s<1\), so \(\kappa\) is finite; a zero leg gives \(\kappa=0\). Any existing original edge ij remains and receives the added original strength \(\kappa\). With zero or one positive neighbor the factor is constant. Thus the exact retained original marginal \(\bar\mu\) is again a finite free zero-field pair ferromagnet.

Take two independent original full replicas. Their retained marginal is exactly \(\bar\mu\otimes\bar\mu\). For each even source \(S\subset W\), define the coarse native kernel \(\bar K_S\) under this actual marginal and put \(\xi=\eta|_W\). The conditional-expectation tower gives
\[
 E[K_S\mid\xi]=E[\sigma_S\mid\xi]=\bar K_S(\xi).
 \tag{AW30}
\]
The coarse native graph doubles the resulting original strengths. It is generally different from one obtained by first doubling the two legs and then eliminating w.

Fix the full retained overlap \(\xi\). If the two terminal colors differ, either value of \(\eta_w\) attaches w to at most one retained vertex in its native sector. Summing that free spin gives a factor independent of the attached retained spin; the entire retained sector marginal is unchanged. Both retained kernels and every finite retained even-kernel vector are constant on this fiber. The zero- or one-positive-neighbor cases have the same conclusion.

If the colors agree, one value of \(\eta_w\) leaves w isolated and the other adds it with its two nonnegative native edges to that terminal-color sector. Introduce w first as isolated, then turn on those two native interactions. GKS raises every fixed even moment in that sector. The opposite sector is unchanged and has nonnegative even moments. If a retained source has odd parity in either sector, its kernel is zero for both choices; component-parity zeros are also covered by the same domain GKS comparison. Therefore the two values of any finite retained even-kernel vector have a common coordinatewise ordering \(v_0\le v_1\).

Let \(q_\xi\in(0,1)\) be the actual conditional probability of the larger-value color choice; positivity follows from finite allocation support. If the two vector values coincide, their difference is zero and either choice can be called the larger one. For this fixed fiber,
\[
 \operatorname{Cov}(K\mid\xi)
 =q_\xi(1-q_\xi)(v_1-v_0)(v_1-v_0)^{\mathsf T}.
 \tag{AW31}
\]
It is a nonnegative rank-one Gram matrix, or zero. Averaging and using AW30 yields
\[
 \boxed{\quad
 C_G^{\rm native}-C_{\bar G}^{\rm native}
 =E_\xi\!\left[
 q_\xi(1-q_\xi)(v_1-v_0)(v_1-v_0)^{\mathsf T}
 \right]\ \text{is completely positive}.
 \quad}
 \tag{AW32}
\]
There are finitely many fibers, so this is a finite sum of outer products of nonnegative vectors. In particular every entry of the difference is nonnegative. Empty sources, repeated coordinates, empty vectors, and zero increments cause no exception. This does not sign every entry of an arbitrary coarse baseline matrix.

Now let several such interior vertices have no positive-strength edges between them and attach only to a permanent retained set W. Remove them successively. Each step adds only an original edge between permanent retained vertices, never an edge into an unremoved interior. Each intermediate spin law is the actual original marginal on the vertices still present, and its two replicas are independent. On the same initial probability space, if \(U_j\) is the remaining vertex set, then
\[
 K_S^{(j)}=E[\sigma_S\mid\eta|_{U_j}],\qquad
 E[K_S^{(j-1)}\mid\eta|_{U_j}]=K_S^{(j)},\qquad
 C_{\rm full}^{\rm native}-C_{\rm final}^{\rm native}
       =\sum_j R_j,\quad R_j\ \text{completely positive}.
 \tag{AW33}
\]
All marked vertices stay in W; the overlap sigma-algebras are genuinely nested. The independent original spin marginalization is not an independence assumption on the interior overlap variables. The whole covariance comparison is sufficient below; no monotonicity of \(c_{++}\) under this operation is needed or claimed.

## 9. All twelve strengths on the planar nine-vertex grid

Take exactly the finite graph on \(\{-1,0,1\}^2\times\{0\}\), with every nearest-neighbor edge between these nine vertices and free boundary. Its retained vertices are:

| Label | Coordinate |
|---|---|
| 0 | \((0,0,0)\) |
| 1 | \((1,0,0)\) |
| 2 | \((0,1,0)\) |
| 3 | \((-1,0,0)\) |
| 4 | \((0,-1,0)\) |

Let \(c_1,c_2,c_3,c_4\) be the corners \((1,1,0),(-1,1,0),(-1,-1,0),(1,-1,0)\), respectively. Corner \(c_i\) has retained neighbors i and i+1, with 5 interpreted as 1. The graph has four center-to-midpoint edges and eight corner legs. No two corners are adjacent and no corner meets the center. This is the **nine-vertex planar 3×3 grid with twelve edges**, distinct from the eight-vertex twelve-edge cube.

Give the four original center spokes arbitrary finite strengths \(s_i\ge0\). Give the legs \(i c_i\) and \(c_i(i+1)\) arbitrary finite original strengths \(\alpha_i,\beta_i\ge0\), independently for each corner. By AW29, the exact original retained marginal is the wheel with
\[
 \kappa_i=\operatorname{arctanh}(\tanh\alpha_i\tanh\beta_i),
 \qquad a_i=2s_i,\qquad b_i=2\kappa_i,\qquad i=1,2,3,4.
 \tag{AW34}
\]
The positive constants in the four original spin sums cancel from the normalized retained law. Original elimination comes before doubling, even when the two legs differ. A zero leg simply makes the corresponding effective rim strength zero. The degree-four center remains retained throughout.

The retained original moments \(m,n,\ell\), and therefore \(D,d,\lambda\), are exactly the same in the grid and its effective original wheel. Denote by \(C_{\rm grid}\) the covariance of the full native kernels for A and B conditioned on all nine overlaps, and by \(C_{\rm wheel}\) that of the exact retained wheel kernels. Evaluate the certificate \(\mathcal N_0,T\) using the native strengths AW34. Then AW27, AW32–AW33, and the general conditional-GKS upper ceiling give
\[
 \boxed{\quad
 \lambda D+\frac{d\,\mathcal N_0}{4T^2}
 \le C_{\rm wheel}\le C_{\rm grid}\le\frac D2,
 \qquad C_{\rm grid}\ge0.
 \quad}
 \tag{AW35}
\]
Every quantity is finite and belongs to the displayed actual original laws. No conditional positive increment from a different four-terminal graph is substituted.

The same necessity and sufficiency argument used for AW28, now with the grid's native kernels and the left side of AW35, gives
\[
 \boxed{\quad
 C_{\rm grid}>0
 \quad\Longleftrightarrow\quad m>0,\ n>0,\ D>0.
 \quad}
 \tag{AW36}
\]
This is again an original-moment criterion, not an arbitrary zero-edge graph classification. The wheel's sufficient strictness certificates transfer: for example it suffices that at least three effective rim edges are positive, regardless of zero center spokes; or that all four center spokes are positive and at least one corner has both legs positive. No converse to these sufficient graph conditions is claimed for arbitrary zero patterns.

Every choice with all twelve original edge strengths positive is included. In that case both opposite-pair rim moments are positive, so the certificate is strictly positive. Removing A leaves B connected through \(2-0-4\); removing B leaves A connected through \(1-0-3\). Thus this positive finite example includes pairs which do not separate one another. Equal positive original strengths are a specialization, but no equalities or weak-edge smallness condition are required for AW35.

## 10. Source credit, formation history, and limits

The new mathematical scope is the arbitrary eight-strength wheel certificate AW6–AW25, its full-law consequence AW27–AW28, and the arbitrary twelve-strength grid application AW34–AW36. The exact law, GKS comparisons, simultaneous-parity identity, entrywise ceiling, and original-law degree-two refinement are identified inherited inputs and are reproduced where needed. Finite GKS is a classical input carried by the fully read immediate sources; no new full reading of its primary papers or of every deeper source ancestor is claimed.

Root's earlier four-atom checkpoint isolated the complete signed five-site remainder and explained why a flag-allocation determinant alone was insufficient. Root then derived the equal-spoke two-parameter wheel case. NR and root developed the three-parameter NW result, whose continuing nonauthor review required one correction to universal non-equal-weight prose at its all-zero endpoint. The exact separate v2 resolved that required item, and actual final author reception is complete. The unchanged NW v1/v2, its one continuing review vote, and its historical formation text remain separate from AW.

For AW, root proposed \(F\ge HPQ\); NR derived the path-moment lower bounds, numerator rectangle comparison, and nonnegative corner formulas, first for an equal rim and then for arbitrary rim strengths. The complete eight-strength analytic checkpoint was saved before final NW reception, and root read it and checked its algebra as coauthor. This complete manuscript rechecks that core and supplies the explicit arbitrary-edge grid application. Root and NR are authors and give AW zero independent votes. Old TI/NV/NPR/KR review roles, NG/NW authorship, source reviewers, and any review of an earlier source do not supply a vote on this manuscript. No helper contributes a new independent vote.

This result excludes extra marked-pair edges \(13,24\), other marked even-set combinations, arbitrary five-vertex graphs, covariance monotonicity under arbitrary changes in original couplings, unconditional association of every native kernel, and unrestricted four-terminal marginal closure. The wheel center is not removed by a three-terminal argument. The retained refinement difference is completely positive for the specified degree-two operation; a general native covariance matrix need not have nonnegative entries merely because it is a covariance matrix. The earlier four-leaf-star obstruction to an unrestricted four-terminal refinement remains intact.

No arbitrary exterior is added to either finite graph. The graph bounds are not conditioned critical-box bounds and no infinite-volume or moving-scale passage is taken. There is no R-uniform non-Gaussian or response floor, fixed exponent, pure-power normalization, full-mesh convergence, OS/SCT closure, or construction of the full non-Gaussian three-dimensional critical Ising CFT. The original target remains **OPEN**.

The companion reading ledger, source manifest, formation archive, custody audit, and author freeze lock the exact reviewed object and distinguish full source reading from metadata-only guards. A fresh complete nonauthor review of this entire AW1–AW36 manuscript and its unnumbered proofs and scope statements remains required. All mathematics was derived by hand; Python was used only through uv run --no-project for text/file/JSON/byte metadata. No mathematical, numerical, symbolic, enumeration, scan, simulation or CAS program, received helper, Actions, or AGENTS2 contents was used.

