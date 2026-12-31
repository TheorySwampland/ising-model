# Whole independent review of the arbitrary-strength wheel compensation manuscript

## Disposition and exact object

**PASS for the stated finite scope.** I have reviewed the complete frozen AW1–36 manuscript, every unnumbered argument and qualification, all twelve review requests, and the operative source and formation record. I found **0 required items, 0 optional items, 0 unresolved mathematical blockers, and 0 mathematical proof repairs**. I made **0 candidate edits**. This disposition is one new whole-manuscript nonauthor review, subject to the separate final saved-readback and receipt handoff recorded with this packet.

The candidate is asymmetric-wheel-compensation-development/arbitrary-strength-wheel-native-compensation.md: **29264 bytes, 443 LF, CR0**, SHA256 **3a3b518b361b2a113ac3586d111d74f696ae526929271b9ae9c550693518ecc9**, Git blob **4e0b852b31420f9253564a402d92de84e8e9e626**. Its complete author-freeze.json is **21761 bytes, 258 LF, CR0**, SHA256 **5872f413d324bf31cae45ba6d2b2c584298076147e08dc6a05527212c36c91a7**, blob **8a6eb2340a3691623a5117a780697dabfe7f691b**. The frozen author packet is exactly **42 files, 934569 bytes, 7718 LF, CR0**.

I am /root/two_terminal_review. I did not develop AW. Root and /root/noncollision_response_review are its coauthors and contribute no independent vote. I previously performed the whole NQ and continuing NW reviews; that history is disclosed and supplies no additional AW vote. The original AW checkpoint was only a byte-protection object in my NW task. Its mathematics was first read by me in this new AW review. There is **no current supplemental reviewer or delegated mathematical checker**.

The historical NW disposition remains required1/resolved1/remaining0, with one continuing NW vote. That required endpoint prose correction is not erased by the present AW zero-item outcome. The six AW author changes made before its freeze are also preserved separately. No immutable source, candidate, historical report or formation record was modified during this review.

The substantive result accepted here is an explicit nonnegative conditional covariance certificate for two opposite marked-pair kernels on the finite wheel with arbitrary eight finite nonnegative strengths; its actual whole-law quantitative bound and strict original-moment criterion; and its transfer, through four exact original degree-two marginalizations, to the specified finite nine-vertex planar grid with arbitrary twelve finite nonnegative original strengths. This does not close the original three-dimensional non-Gaussian critical Ising conformal-limit problem.

## 1. Actual model, native kernels and source use

I use the manuscript's normalized partition convention
\[
 Z_J=2^{-|V|}\sum_\sigma \exp\!\left(\sum_{ij}J_{ij}\sigma_i\sigma_j\right).
\]
There are two independent original free, zero-field ferromagnetic replicas with the same finite nonnegative couplings J. Their overlap is \(\eta_i=\sigma_i\sigma'_i\). Substituting \(\sigma'_i=\eta_i\sigma_i\) leaves each monochromatic overlap edge at native strength \(2J_{ij}\), and removes every bichromatic edge. Therefore
\[
 \rho_J(\eta)
 =2^{-|V|}\frac{Z_{\{\eta=+\}}(2J)Z_{\{\eta=-\}}(2J)}{Z_J^2}.
\]
This is an actual allocation density, with positive probability for every finite overlap allocation. No product measure on overlap flags is presumed. Empty induced graphs have normalized partition one.

The native even-source kernel is \(K_S=E[\sigma_S\mid\eta]\), equivalently the product of the two native sector moments. Each even-source kernel lies in [0,1] by finite GKS and spin boundedness. If either sector has odd source parity, the kernel is zero; a component with odd parity likewise gives a zero factor. Replica symmetry gives \(\eta_SK_S=K_S\). Global overlap reversal exchanges the two sectors and preserves the kernel and density. These facts establish all the zero and reversal conventions used in AW1–5.

The actual-law construction and conditional-GKS facts are inherited NQ inputs. The simultaneous-parity decomposition is inherited NG input. TI and accepted NW supply the original-marginal degree-two refinement setting. I independently rederive every instance used below; neither a source's PASS nor a covariance matrix's positive semidefiniteness is used to supply an entrywise sign. The complete immediate source versions and their paired reports were personally read by me earlier and are reused only after exact full-byte comparison, as detailed in the separate reading ledger.

Finite GKS itself remains an explicitly inherited classical input. I do not claim a fresh primary-paper reading, nor a recursive semantic reading of every source ancestor protected by the receipt. Those limits agree with the review request and the finite proof being assessed.

## 2. AW1–5: complete four-orbit posterior and normalization

The wheel has center 0, rim vertices 1,2,3,4 in that order, native spokes \(a_i\) on 0i and native rims \(b_i\) on i,i+1, cyclically. All eight strengths are independently finite and nonnegative. The original strengths are their halves. There are no edges 13 or 24. The marked pairs are \(A=\{1,3\}\), \(B=\{2,4\}\).

Let F be the normalized full native wheel partition, H the normalized native rim partition, and
\[
 P=\cosh a_1\cosh a_3,\quad Q=\cosh a_2\cosh a_4,\quad
 a=\tanh a_1\tanh a_3,\quad b=\tanh a_2\tanh a_4.
\]
Unindexed a,b are cone moments, not edge strengths. Let \(f_A,f_B\) be the full wheel pair moments and h,k the rim pair moments.

The event \(E=\{\eta_A=\eta_B=+1\}\) requires each marked pair to be monochromatic. It has eight allocations. Quotienting by global overlap reversal leaves four orbits, which can be represented with \(\eta_0=+\):

| Pair colors relative to center | Sector partition product | Native kernel vector |
|---|---:|---|
| Both pairs with center | F | \((f_A,f_B)\) |
| Both pairs opposite center | H | \((h,k)\) |
| A with center, B opposite | P | \((a,0)\) |
| B with center, A opposite | Q | \((0,b)\) |

The mixed orbit's opposite marked pair consists of two unconnected free spins, explaining its zero coordinate. The cone partition is exactly P or Q; no omitted edge may be restored there. The isolated center in the H orbit contributes one.

For five vertices, each allocation has mass its sector product divided by \(32Z_J^2\); combining its two global-reversal allocations gives orbit mass \(w/(16Z_J^2)\). Hence with \(T=F+H+P+Q\) the conditional orbit probabilities are exactly F/T,H/T,P/T,Q/T.

Write \(m=\langle\sigma_A\rangle_J\), \(n=\langle\sigma_B\rangle_J\), \(\ell=\langle\sigma_{A\triangle B}\rangle_J\), and \(d=1+m^2+n^2+\ell^2\). Replica independence gives \(E\eta_A=m^2\), \(E\eta_B=n^2\), and \(E\eta_A\eta_B=\ell^2\). Expanding the two parity indicators therefore gives
\[
 \rho_J(E)=d/4=T/(16Z_J^2),\qquad T=4Z_J^2d.
\]
All denominators are strictly positive. At all eight zero strengths, \(F=H=P=Q=1\), \(T=4\), \(d=1\), and the four conditional probabilities are 1/4. The factor four relative to NW's scaled weights is real and has been accounted for.

The complete signed conditional covariance is
\[
 c_{++}=\frac{\mathcal N(F,f_A,f_B)}{T^2},
\]
\[
 \mathcal N
 =T(Ff_Af_B+Hhk)
 -(Ff_A+Hh+Pa)(Ff_B+Hk+Qb).
\]
The full mean product, including both mixed cone terms and their cross contributions, remains present. This reconstructs AW5 from the actual law rather than from a flag-association assertion.

## 3. AW6–10: graph constraints with their exact range

Integrating the native center under the rim law gives
\[
 F=H\,E_{\rm rim}\cosh\!\left(\sum_i a_i\sigma_i\right).
\]
The even expansion of this cosh is
\[
 PQ\left[1+\sum_{i<j}\tanh a_i\tanh a_j\,\sigma_i\sigma_j
       +\prod_i\tanh a_i\,\sigma_1\sigma_2\sigma_3\sigma_4\right].
\]
Every coefficient is nonnegative and every displayed rim even moment is nonnegative by GKS. The constant term therefore proves \(F\ge HPQ\). This stronger graph-specific information is usable; a bare four-weight determinant would not sign the signed kernel expression.

The two cone deficits are
\[
 M=P(1-a)=\cosh(a_1-a_3),\qquad
 N=Q(1-b)=\cosh(a_2-a_4).
\]
Thus \(1\le M\le P\), \(1\le N\le Q\). In particular \(P-M=\sinh a_1\sinh a_3\), with no strictness when either of those spokes is zero.

For \(X=H(1-h)\), the factor \(1-\sigma_1\sigma_3\) is twice the indicator of \(\sigma_3=-\sigma_1\). In the normalized four-spin sum its factor two cancels the uniform probability 1/2 of that constraint. The residual rim energy is
\[
 (b_1-b_2)\sigma_1\sigma_2+(b_4-b_3)\sigma_1\sigma_4.
\]
The two remaining sums are independent given \(\sigma_1\), yielding
\[
 X=\cosh(b_1-b_2)\cosh(b_4-b_3).
\]
The same trace under \(\sigma_4=-\sigma_2\) gives
\[
 Y=H(1-k)=\cosh(b_1-b_4)\cosh(b_2-b_3).
\]
These expressions are at least one. Because h,k are nonnegative, they are also at most H. The counting factor and the order of all four b-differences in AW8–9 are correct.

The four-cycle partition is
\[
 H=\prod_i\cosh b_i\left(1+\prod_i\tanh b_i\right).
\]
For nonnegative finite strengths, every factor is at least one. If any rim strength is positive its cosh is greater than one, so \(H=1\) exactly when all four rim strengths vanish. This includes partially disconnected rims.

Absence of the marked-pair edges matters twice: it gives the mixed cone table above, and gives the two uncoupled residual traces just used. Adding 13 or 24 would change those expressions and can introduce an extra factor in the constrained deficit. The proof is correctly restricted to the stated wheel.

## 4. AW11–12: both lower moments belong to the same full graph

Keeping only spokes 1 and 3 over the native rim law, the center sum is \(P(1+a\sigma_A)\). The exact A moment on this comparison graph is
\[
 \frac{h+a}{1+ah}.
\]
Its surplus over \(h+a-ha\) equals
\[
 \frac{ah(1-a)(1-h)}{1+ah}\ge0.
\]
The denominator is the actual comparison normalization and is never dropped. Turning on the other two nonnegative native spokes raises this fixed even moment by GKS, so \(f_A\ge f_A^0=a+h-ah\).

Repeating the argument for spokes 2 and 4 gives \(f_B\ge f_B^0=b+k-bk\), with exact denominator \(1+bk\) and surplus \(bk(1-b)(1-k)/(1+bk)\). The comparisons are two separate GKS statements about the same final full wheel. They do not assert the existence of one physical comparison law simultaneously realizing both lower values.

Since all a,b,h,k lie in [0,1], \(f_A^0\ge\max(a,h)\) and \(f_B^0\ge\max(b,k)\). Equivalently,
\[
 f_A^0=1-\frac{MX}{PH},\qquad
 f_B^0=1-\frac{NY}{QH}.
\]
All these identities and inequalities remain valid when any selected spoke or rim moment is zero. No division by a,b,h,k occurs.

## 5. AW13–16: numerator monotonicity, fixed actual denominator

Differentiating the explicit unnormalized polynomial, I obtain
\[
 \partial_{f_A}\mathcal N
 =F[H(f_B-k)+P f_B+Q(f_B-b)],
\]
\[
 \partial_{f_B}\mathcal N
 =F[H(f_A-h)+P(f_A-a)+Qf_A].
\]
Both are nonnegative on the rectangle \(f_A\ge\max(a,h)\), \(f_B\ge\max(b,k)\), with F positive. Expanding cancels the F-squared terms. Its exact affine coefficient in F is
\[
 H(f_A-h)(f_B-k)+P f_B(f_A-a)+Q f_A(f_B-b),
\]
also nonnegative on that rectangle.

One can first lower \(f_A\), then \(f_B\), remaining in the same rectangle, and finally lower F to \(F_0=HPQ\). Thus
\[
 \mathcal N(F,f_A,f_B)\ge
 \mathcal N(F,f_A^0,f_B^0)\ge
 \mathcal N(F_0,f_A^0,f_B^0)=\mathcal N_0.
\]
The F occurring in the internal polynomial factor F+H+P+Q changes in the last step. The **external actual covariance denominator remains \(T^2\)**. This distinction is essential: differentiating the normalized covariance would introduce additional terms and would not establish the claim proved here.

At the comparison arguments, the weighted sums of the two deficits are respectively
\[
 (QM+1)X+M+Q,\qquad (PN+1)Y+P+N,
\]
and their weighted product sum is \((MN+1)XY/H+M+N\). For example the F-row contribution to the first deficit is \(HPQ\cdot MX/(PH)=QMX\); the H-row contributes X, and the P,Q rows contribute M,Q.

Covariance of two variables equals covariance of their deficits. Consequently
\[
 \mathcal N_0=[H(PQ+1)+P+Q]\left[\frac{(MN+1)XY}{H}+M+N\right]
 -[(QM+1)X+M+Q][(PN+1)Y+P+N].
\]
I checked every weighted contribution; this is AW16 and is separately affine in X and Y. No normalized auxiliary posterior is substituted for the original one.

## 6. AW17–23: full nonnegative four-corner certificate

For H>1, define \(\theta=(H-X)/(H-1)\), \(\phi=(H-Y)/(H-1)\). Since \(1\le X,Y\le H\), both are in [0,1]. Separate affinity gives the exact convex interpolation over the four corners (1,1),(1,H),(H,1),(H,H), with coefficients \(\theta\phi,\theta(1-\phi),(1-\theta)\phi,(1-\theta)(1-\phi)\).

I checked all four corner values independently, including their degeneracies. At X=Y=H, the comparison values have h=k=0 and \(f_A^0=a,f_B^0=b\). In the covariance numerator, the remaining coefficient is \(ab(F_0H-PQ)\). Therefore
\[
 C_{HH}=(P-M)(Q-N)(H^2-1).
\]
At X=1,Y=H, extract bQ from the numerator. The remaining bracket is
\[
 (H+P)(HP-M)-(HP+1)(H+P-M-1)
 =(M+1)(H-1)(P-1).
\]
Thus
\[
 C_{1H}=(Q-N)(M+1)(P-1)(H-1).
\]
Exchanging the marked pairs gives
\[
 C_{H1}=(P-M)(N+1)(Q-1)(H-1).
\]
Each factor is nonnegative under the actual graph constraints. P=M, Q=N, P=1, or Q=1 is permitted and simply makes some of these corners zero.

For the (1,1) corner, put \(A_0=PQ+1\), \(B_0=P+Q\), \(U_0=MN+1\), \(V_0=M+N\). At X=Y=1, the product of the two weighted deficit sums is \((A_0+B_0)(U_0+V_0)\). Hence
\[
 C_{11}=(HA_0+B_0)(U_0/H+V_0)
 -(A_0+B_0)(U_0+V_0)
 =(H-1)(A_0V_0-B_0U_0/H).
\]
Writing \(s=P-M\), \(t=Q-N\), I obtain
\[
 A_0V_0-B_0U_0
 =s(N^2-1)+t(M^2-1)+st(M+N)=\mathcal B\ge0.
\]
This proves exactly
\[
 C_{11}=(H-1)\mathcal B+
 \frac{(H-1)^2(P+Q)(MN+1)}{H}.
\]
The second term is strictly positive whenever H>1, since P,Q,M,N are at least one. All four corners are therefore nonnegative, and the interpolation proves \(\mathcal N_0\ge0\).

The artificial rectangle corners need not themselves correspond to simultaneous graph parameters. The argument uses separate affinity on a rectangle containing the actual X,Y and algebraic inequalities valid for its fixed actual P,Q,M,N,H. It makes no graph-realizability assumption about corner data. This distinction is correctly respected in the main proof.

## 7. AW24–25: direct zero endpoint and conditional strictness

If H=1, every rim strength is zero. The actual native graph is the four-leaf star, so F=PQ, h=k=0, \(f_A=a,f_B=b\). The weights PQ,1,P,Q factor over the two independent choices of whether each marked pair shares the center's overlap color. The kernels are a and b times the corresponding separate flags. Thus \(c_{++}=0\) directly.

AW16 remains defined at H=X=Y=1 and equals zero. No division by H-1 is used in this branch. Combining it with the H>1 proof establishes
\[
 c_{++}\ge\mathcal N_0/T^2\ge0
\]
for all eight finite nonnegative wheel strengths, including the all-zero endpoint.

If h,k>0, then H>1 and \(\theta\phi>0\); the strictly positive \(C_{11}\) therefore has positive weight. At least three positive rim edges supply a positive rim path for each opposite marked pair. Its path moment is a positive product of hyperbolic tangents, and additional edges cannot lower it by GKS. This proves the stated sufficient condition even when spokes vanish.

If all four spokes are positive, then P-M and Q-N are positive and P,Q>1. For H>1 all four corners are strictly positive, so every convex interpolation is positive. Together with the star endpoint this proves AW25's iff, **within the expressly stated all-four-positive-spokes subfamily**. The candidate does not claim that any positive rim is sufficient when arbitrary spokes can vanish.

I also checked the warning about zero certificates by an independent analytic boundary example. Let exactly \(a_1,a_2,b_2,b_4\) be positive and all other strengths zero. The graph is the path \(3-2-0-1-4\). Here a=b=h=k=0, P=M, Q=N, F=HPQ, X=Y=H, and the displayed \(\mathcal N_0\) is zero. But
\[
 f_A=\tanh a_1\tanh a_2\tanh b_2>0,\qquad
 f_B=\tanh a_1\tanh a_2\tanh b_4>0.
\]
Only the F-row has a nonzero coordinate of either kernel. If p=F/T, the actual conditional covariance is \(p(1-p)f_Af_B>0\). The author's refusal to infer a zero actual covariance from a zero lower certificate is therefore necessary. This is a hand consistency check of an existing qualification, not a candidate repair or a new premise.

## 8. AW26–28: original moments, whole covariance and exact strictness

All m,n,\(\ell\) in this part are original half-strength moments. Finite GKS gives \(D=\ell-mn\ge0\). Replica independence and conditional expectation give
\[
 E[K_A\eta_B]
 =E[\sigma_A\sigma_B\sigma'_B]=n\ell,\qquad
 E[K_B\eta_A]=m\ell.
\]
Using \(\eta_AK_A=K_A\) and expanding \(1_E=(1+\eta_A)(1+\eta_B)/4\), I recover
\[
 E[K_A1_E]=(m+n\ell)/2,\qquad
 E[K_B1_E]=(n+m\ell)/2.
\]
Also \(K_AK_B=1_EK_AK_B\). With \(\rho(E)=d/4\), the conditional means are \(2(m+n\ell)/d\) and \(2(n+m\ell)/d\). Multiplying them out and subtracting mn gives
\[
 C=\operatorname{Cov}_{\rho_J}(K_A,K_B)
 =\frac{m^2+n^2}{d}(\ell-mn)+\frac d4c_{++}
 =\lambda D+\frac d4c_{++}.
\]
The cancellation is the identity
\[
 (m+n\ell)(n+m\ell)-mn(1+m^2+n^2+\ell^2)
 =(m^2+n^2)(\ell-mn).
\]
This is the credited NG actual-law decomposition. It does not assert any new conditional independence.

For the entrywise ceiling, set \(Y_S=(\sigma_S+\sigma'_S)/2\). Its conditional mean is \(K_S\), and independence of the two replicas gives \(\operatorname{Cov}(Y_A,Y_B)=D/2\). Conditional on \(\eta\), \(Y_S=1_{\{\eta_S=+\}}\sigma_S\). Its residual covariance is zero if either parity indicator vanishes, and otherwise is a native ferromagnetic monomial covariance, nonnegative by GKS. Total covariance proves \(D/2-C\ge0\) entry by entry.

Together with the certificate, this yields
\[
 \lambda D+\frac{d\,\mathcal N_0}{4T^2}\le C\le D/2,\qquad C\ge0.
\]
Both d and T are positive. No inference from positive semidefiniteness alone is involved.

For an explicit original-strength normalization check, one may pin \(\sigma_0=+\) by global spin reversal and write \(r=\sigma_1\sigma_3\), \(s=\sigma_2\sigma_4\). Define
\[
 A_r=(a_1+r a_3)/2,\quad B_s=(a_2+s a_4)/2,\quad
 C_{rs}=(b_1+r b_2+rs b_3+s b_4)/2,
\]
\[
 z_{rs}=\cosh A_r\cosh B_s\cosh C_{rs}
       +\sinh A_r\sinh B_s\sinh C_{rs}.
\]
The direct two-spin trace makes each \(z_{rs}>0\), and \(L=\sum_{r,s}z_{rs}=4Z_J\). The original parity law is \(z_{rs}/L\). Thus
\[
 D=\frac{4(z_{++}z_{--}-z_{+-}z_{-+})}{L^2}.
\]
This hand trace independently checks that the original determinant uses half-strengths, not native strengths. Its nonnegative sign is already supplied by finite GKS; the main does not need an additional closed graph-theoretic factorization of this determinant.

If m,n,D>0, then \(\lambda D>0\), proving C>0. Conversely C>0 implies D>0 by the ceiling. If either m or n is zero, the corresponding nonnegative native kernel has zero expectation and therefore vanishes almost surely, forcing C=0. This proves exactly AW28:
\[
 C>0\quad\Longleftrightarrow\quad m>0,\ n>0,\ D>0.
\]
For comparison, with only rim edges 12 and 34 positive, m=n=0 but \(\ell=\tanh(b_1/2)\tanh(b_3/2)>0\), so D>0 and C=0. This permitted disconnected example verifies why the original-mean conditions cannot be dropped. It was derived analytically without enumerating configurations by program.

When every rim strength is zero, the original star-bond variables \(\sigma_0\sigma_i\) are independent. A and B are disjoint products of those bonds, so D=0 and C=0. In either stated positive conditional family, \(c_{++}>0\) and d>0 directly imply C>0. The main's strictness scope is accurate and does not classify every zero pattern for D.

## 9. AW29–32: one true original degree-two marginal and the CP increment

For an unmarked vertex w with two distinct possible positive neighbors i,j and original finite nonnegative strengths r,s, direct summation gives
\[
 \frac12\sum_{\sigma_w}
 e^{r\sigma_i\sigma_w+s\sigma_w\sigma_j}
 =\cosh r\cosh s(1+\tanh r\tanh s\,\sigma_i\sigma_j)
 =\frac{\cosh r\cosh s}{\cosh\kappa}e^{\kappa\sigma_i\sigma_j},
\]
where \(\kappa=\operatorname{arctanh}(\tanh r\tanh s)\). The product of the two tanhs is strictly below one for finite r,s, so \(\kappa\) is finite and nonnegative. A zero leg yields \(\kappa=0\). With at most one positive neighbor, the trace contributes a spin-independent constant. An existing ij interaction receives the added original strength \(\kappa\).

This leaves an exact normalized retained original pair-ferromagnetic law \(\bar\mu\), with no field or extra higher-order interaction. The retained pair of independent original replicas has exactly law \(\bar\mu\otimes\bar\mu\). Writing \(\xi=\eta|_W\), for every retained even source S the conditional-expectation tower gives
\[
 E[K_S\mid\xi]=E[\sigma_S\mid\xi]=\bar K_S(\xi).
\]
The coarse native model uses twice the resulting original strengths. Eliminating native legs 2r,2s first would in general give a different effective parameter and is not this tower.

For a fixed complete retained overlap \(\xi\), there are two possible colors for \(\eta_w\), each with strictly positive actual conditional probability. If the terminal colors differ, either color of w has at most one native retained attachment. Summing that free spin gives a constant independent of the attached spin. Therefore the entire retained sector spin law, not merely a selected pair moment, is unchanged across the two choices. The kernel vector is constant on that fiber. The zero- and one-neighbor cases are also constant.

If the terminal colors agree, one color choice leaves w isolated and the other adds its two nonnegative native edges to that common sector. Start from the isolated vertex on the same sector domain, then turn on the two interactions. GKS increases every fixed even moment there. The opposite sector is unchanged and its even moments are nonnegative. Consequently all coordinates of any finite retained even-kernel vector have a common ordering \(v_0\le v_1\).

This includes the parity degeneracies. Odd parity in either complete sector gives zero for both choices; odd parity in a component may disappear when components are joined, but the full-domain GKS comparison still applies and retains the nonnegative direction. One is not multiplying by an uncontrolled signed factor from the other sector.

Let q be the actual conditional probability of the larger-vector choice. For finite strengths \(q\in(0,1)\), although it may depend on all of \(\xi\). The binary conditional covariance matrix is
\[
 q(1-q)(v_1-v_0)(v_1-v_0)^{\mathsf T}.
\]
Each vector difference is coordinatewise nonnegative. Averaging over the finitely many retained fibers gives a finite sum of outer products of nonnegative vectors. Hence
\[
 C_G^{\rm native}-C_{\bar G}^{\rm native}
 =E[\operatorname{Cov}(K\mid\xi)]
\]
is **completely positive**, and in particular is entrywise nonnegative. Empty sources give constant coordinates, repeated sources give repeated coordinates, zero differences give zero summands, and an empty vector is harmless. This does not establish a positive baseline entry for arbitrary marked sources.

## 10. AW33–36: genuine four-step tower and all twelve grid strengths

For several interiors attached only to a permanent retained set W and with no positive edges between interiors, each original elimination adds an edge only inside W. Thus each unremoved interior still has its required at-most-two retained neighbors. Every intermediate law is the actual original marginal, and its two replicas remain independent. On the initial probability space,
\[
 K_S^{(j)}=E[\sigma_S\mid\eta|_{U_j}],\qquad
 E[K_S^{(j-1)}\mid\eta|_{U_j}]=K_S^{(j)}.
\]
The overlap sigma-algebras are genuinely nested. Each covariance difference is the CP residual just proved, so the sum of the steps is CP. No independence of interior overlap variables is assumed. This is a whole-covariance comparison; it does not claim monotonicity of the separately conditioned \(c_{++}\).

The grid is exactly the finite free graph on \(\{-1,0,1\}^2\times\{0\}\). The permanent retained vertices are the center and four side midpoints, labeled east1, north2, west3, south4. Its four corners are northeast, northwest, southwest and southeast, attached respectively to (1,2),(2,3),(3,4),(4,1). There are four center spokes and eight corner legs, hence nine vertices and twelve edges. There are no corner-corner or corner-center edges.

Give the four original spokes arbitrary finite strengths \(s_i\ge0\) and the two legs at corner i arbitrary finite strengths \(\alpha_i,\beta_i\ge0\). All twelve may differ. Each corner is a true unmarked degree-two vertex, and the degree-four center remains retained. Its exact original elimination gives
\[
 \kappa_i=\operatorname{arctanh}(\tanh\alpha_i\tanh\beta_i),\qquad
 a_i=2s_i,\quad b_i=2\kappa_i.
\]
The four trace constants cancel from the normalized retained original law. A zero leg simply gives a zero effective rim. The resulting native wheel is therefore precisely in the family already proved.

Original m,n,\(\ell\), hence D,d,\(\lambda\), agree in the full grid and retained original wheel. Applying the wheel lower bound, the four-step CP increment, and the original replica-average ceiling to the full grid gives every direction in AW35:
\[
 \lambda D+\frac{d\,\mathcal N_0}{4T^2}
 \le C_{\rm wheel}\le C_{\rm grid}\le D/2,\qquad C_{\rm grid}\ge0.
\]
The certificate and T are evaluated at the effective native strengths above. The grid kernels condition on all nine overlaps; the coarse wheel kernels condition on the actual five retained overlaps. Neither is replaced by a kernel under a fictitious law.

The same zero-mean argument as before proves the grid's exact original-moment criterion \(C_{\rm grid}>0\) iff m,n,D>0. Sufficiency follows from the transferred \(\lambda D\) lower bound, and necessity from the full-grid D/2 ceiling and nonnegative kernels.

At least three positive effective rim edges are sufficient regardless of zero spokes. Alternatively, four positive center spokes and one corner with both legs positive are sufficient. All twelve positive original strengths are included, with no equality or weak-coupling requirement. Deleting A leaves the positive path 2–0–4 between B, and deleting B leaves 1–0–3 between A, verifying the stated finite nonseparator example. The nine-vertex planar grid is not the eight-vertex cube. No arbitrary exterior is appended, and no arbitrary zero-pattern graph iff is inferred.

## 11. Formation, sources and independent metadata audit

I personally read the entire current main at LF1–160,161–320,321–443, every current ledger/manifest/request/freeze/checkpoint/history line, all newly encountered AW formation records, the whole first 443-LF draft, and the newly completed NW author reception and its identity record. The separate source-reading-ledger gives exact ranges, identities and prior-role boundaries. Known complete historical sources and formation records are reused only at their exact personally read bytes.

The nine complete immediate source bodies contain 3056 LF and 276800 bytes. NQ/NQR, NG/NGR and TI/TIR are the exact paired source versions. Both complete NW reports are retained: NWR1 targets frozen NWv1 and carries the required R1 finding; NWR2 targets NWv2 and explicitly retains NWR1's complete proof and historical required item. I checked both target SHA256 and blob strings and the full NWR1 hash in NWR2.

NQ/NQR have the preserved GitHub request pin 4286cb6dc07f85934a8f1e381a9a30d622f36933; TI/TIR have e1b8039a7b5697e417034656ee580833b81ded1d, in TheorySwampland/ising-model. These are the four complete returns that I personally fetched in NW, not new AW GETs. I freshly inspected every raw nonbody field and compared each entire decoded UTF-8 body to the current exact source copy. NG/NGR and NW/NWR1/NWR2 retain accepted local provenance; I assign no unobserved remote publication ref.

The current author directory contains 23 complete formation objects: 22 unchanged old copies and one preserved first AW draft. I independently compared all 31 source/old-formation copy edges in complete bytes. The first draft is not miscounted as part of the earlier 22-copy snapshot.

I replayed all six AW author changes forward and backward, checking each intermediate SHA, exact byte position and affected LF. The only changed lines are 34,239,246,255,330,438, adding 89 bytes with unchanged 443 LF and CR0. These name the rim arguments, distinguish scalar \(\mathcal B\) from marked B, qualify the active triangle statement, and specify the excluded covariance-monotonicity assertion. They occurred before this review and do not constitute a reviewer-supplied repair.

I independently replayed the separate NW required correction at LF116, byte offset8255: the 54-byte universal non-equal-weight sentence became the 175-byte actual-weight/all-zero-endpoint sentence. Forward replay gives NWv2 and inverse replay restores the entire NWv1 SHA. The unchanged prefix and suffix hashes also match. NW required1/resolved1 remains explicit.

The still earlier NWv1 prefreeze LF166 form-feed correction has a different transient body identity. I reconstructed that transient byte sequence in memory and verified its exact old byte count, LF/CR, SHA256 and blob, then the corrected frozen NWv1 sequence. It would be incorrect to compare a deliberately historical pre-correction digest to the later live file and call the resulting difference corruption. This replay is text custody, not mathematical computation.

The independent audit rechecked **16 current/archived JSON documents, 1200 literal identity nodes, 1236 live-file path checks and one historical replay identity**. It recomputed all **428 protected actual objects**: 42 current author files plus 386 old guarded files. All stated identity fields, 31 full-copy relationships, four complete canonical-return relationships, five paired targets, and both author-change histories matched. No source or author audit program was executed.

These successful byte checks bind the object reviewed; they do not replace the hand proofs in Sections1–10 or confer new reading credit on deep ancestors. The final receipt will bind all 428 inputs and all saved review outputs with path, bytes, LF, CR, SHA256 and Git-blob identity. Actual receipt self-readback and its external identity are later events, not circular claims inside the file.

## 12. Coverage of the twelve requests and limits of acceptance

| Request | Complete treatment in this report | Finding |
|---|---|---|
| 1. AW1–5 law and posterior | Sections1–2, actual density, four orbits, T and all-zero weights | Correct |
| 2. AW6–10 graph constraints | Section3, center expansion, both deficit traces, rim endpoint | Correct |
| 3. AW11–12 moment floors | Section4, exact denominators, surplus and common final graph | Correct |
| 4. AW13–15 comparison direction | Section5, all three coefficients and unchanged actual denominator | Correct |
| 5. AW16–23 all four corners | Sections5–6, deficit sums and complete algebra | Correct |
| 6. AW24–25 conditional strictness | Section7, direct H=1 and restricted iff, analytic zero-certificate test | Correct |
| 7. AW26–28 whole law | Section8, original parity identity, entrywise ceiling and strictness | Correct |
| 8. AW29–30 original elimination | Section9, arbitrary unequal legs and true retained replicas | Correct |
| 9. AW31–33 CP and nesting | Sections9–10, every retained even coordinate and degenerate fibers | Correct |
| 10. AW34–36 twelve-strength grid | Section10, exact topology, original-to-native map, every bound | Correct |
| 11. Scope and source credit | Sections1,10–12 and reading ledger | Accurate finite scope |
| 12. Exact object and history | Section11, full reading ledger and independent byte audit | Exact; no item required |

The arbitrary eight-strength compensation certificate and arbitrary twelve-strength application are new here. The original overlap density, finite GKS, NG parity identity, conditional-GKS upper bound and degree-two original marginal/tower are credited inherited tools. The complete current proof uses these tools within their stated hypotheses and supplies its new scalar compensation argument rather than borrowing the four-site theorem as a five-site conclusion.

Acceptance does not cover extra marked-pair edges13/24, other even-source combinations, arbitrary five-vertex graphs, covariance monotonicity under arbitrary coupling changes, global native association, unrestricted four-terminal elimination, or removal of the degree-four wheel center by a three-terminal argument. Complete positivity of the specified refinement difference does not imply entrywise positivity of an arbitrary baseline covariance matrix.

The result concerns these finite free graphs with finite nonnegative couplings. It makes no infinite-strength assertion, no arbitrary-exterior or critical-box conditional theorem, and no infinite-volume or changing-scale passage. No uniform macroscopic response or non-Gaussian floor, exponent, pure-power normalization, full-mesh convergence, OS/SCT closure, or construction of the full non-Gaussian three-dimensional critical Ising CFT has been established by this manuscript. The original target remains **OPEN**.

All mathematical checking in this report was hand analytic. Python was used only via uv run --no-project for my own text/file/JSON/byte metadata. No mathematical/numerical/symbolic program, configuration enumeration, parameter scan, simulation, CAS, received helper, Actions, AGENTS2 contents, repository or external write was used. Only the new asymmetric-wheel-compensation-review directory was written.

The outcome is **one whole AW nonauthor PASS in the stated finite scope, with all current issue and repair counts zero**. The historical NW required correction and all source-role exclusions remain intact. Actual writing-author and root reception of this complete frozen packet are separate subsequent acts and add no independent review votes.
