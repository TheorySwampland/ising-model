# Independent review: IIC capacity and the squared deletion remainder

Ising 3.3.7, batch 009. Reviewer: /root/lee_yang009. Author: /root/iic_capacity009. This review began after the author's 2026-10-09 10:50:13 UTC freeze and after the reviewer's separate Lee–Yang author packet was frozen. I did not contribute to the IC derivations, its numerical checker, its source correction, or its dimension-four calibration. Root's latter two contributions remain contributions, not an independent review vote.

**Verdict: PASS for the exact frozen four-file IC author packet, including IC1–IC38, all 726 LF of the main and every unnumbered scope assertion. No mandatory mathematical, source-attribution or limit-order correction was found.** The checker and its retained output are consistent with their stated finite scope. I did not execute a mathematical program or rerun that checker.

The accepted result consists of the finite squared deletion identity, its properly paid fixed-root IIC limit, finite-set second-moment certificates, and positive-probability infinite intersection of two independent vacuum-decorated IIC components at fixed roots in dimensions three and four. The last statement has four current colors and the far-endpoint limit first. It supplies no positive all-real-scale original four-point amplitude. The original non-Gaussian conformal-limit problem remains OPEN.

## 1. Exact reviewed object and independence

The main is 31,920 bytes / 726 LF / 0 CR, SHA256
6f1207e62820c56359cf75accae4690b7659f0be4ef86bb2821b7c11107e3f4f,
Git blob f00a2c28dace6ad589d7073c9679be18ca091cae.
The full handoff, checker and retained JSON are bound in the companion review handoff. I independently recomputed all four byte counts, LF/CR counts, SHA256 values and Git blobs, and matched the author's freeze. Frozen author files were left unchanged.

I read the main, handoff, program and output completely. I then reconstructed the finite algebra, both infinite-limit passages, arbitrary-domain comparison, capacity argument and intersection constants below. Old AR and FE manuscripts and their complete nonauthor reviews were read afresh; their PASS labels were not substituted for the actual proof. I inspected the finite reflected-screen ancestry and the Gaussian comparisons in their necessary source sections. This is one new review of IC and zero new ancestor review votes.

The reviewer's Lee–Yang work concerns a different change of measure and plays no part in the proof below. The separate root proposal concerning small coupling row norms is likewise outside this review. No contribution or conditional approval is inferred from the exchange of frozen packets.

## 2. Finite identities, physical marks and the coefficient of the square

Write \(G_{xy}=G_H(x,y)\), \(g=G_{uv}\), and let \(C\) be the component of the retained physical root \(a\) under \(P_H^{ab,\varnothing}\). Source notation means symmetric difference. The graph is finite, connected, has positive finite couplings on its edges, and therefore \(G_{ab}>0\), including \(a=b\). The deleted covariance is extended by zero if a physical mark is deleted.

At a fixed total integer current, the factorial-weighted color allocations are equal whenever the alternative source allocation is feasible. For sectors \((au,bu)\) and \((ab,\varnothing)\), feasibility in the latter sector is \(u\in C\). Dividing the unnormalized switch by the correct source partitions gives
\[
G_{au}G_{bu}E^{au,bu}F
=G_{ab}E^{ab,\varnothing}[F\,1_{\{u\in C\}}].
\tag{RIC1}
\]
The function \(F\) must depend on the total current, as the manuscript states. In particular
\[
p_u=P(u\in C)=G_{au}G_{bu}/G_{ab}.
\tag{RIC2}
\]
Repeated labels cause no loss of the root. If \(a=b\), the right side is a two-vacuum rooted event; if \(u=a\), its indicator is certain and the switch merely exchanges the two source colors.

Let
\[
W_4=G_{ab}g+G_{au}G_{bv}+G_{av}G_{bu}
-\langle\sigma_a\sigma_b\sigma_u\sigma_v\rangle_H.
\]
The ordinary four-point switch and decomposition by the complete root component give, with the manuscript's normalizations,
\[
W_4=2G_{ab}g\,P^{ab,uv}
   (\hbox{all four physical marks connected}),\qquad
E^{ab,\varnothing}G_{H\setminus C}(u,v)
=g\,P^{ab,uv}(a\not\leftrightarrow u).
\tag{RIC3}
\]
For the second identity, fixing the component of \(a\) leaves both exterior colors sourceless under the original law. Multiplying one exterior partition by the deleted spin correlation changes that color's source to \(uv\), retaining the event that the component of \(a\) is disjoint from those marks. The crossing currents are zero. Thus no extra boundary field or lost vertex-count factor appears.

With \(B_C=g-G_{H\setminus C}(u,v)\), RIC3 yields
\[
E B_C=W_4/(2G_{ab}),\qquad 0\le B_C\le g.
\tag{RIC4}
\]
A separate switch, now assigning the pair \(uv\) between the two colors, gives
\[
P^{ab,\varnothing}(u\leftrightarrow v)
=g\,\langle\sigma_a\sigma_b\sigma_u\sigma_v\rangle_H/G_{ab}.
\tag{RIC5}
\]
Condition on \(C\). If \(u,v\notin C\), the two exterior currents are independent vacua on \(H\setminus C\), whose connection probability is \(G_{H\setminus C}(u,v)^2\). If either mark is in \(C\), connection of \(u,v\) is equivalent to both being there. The zero-extension convention therefore makes
\[
p_{uv}
=g\,\langle\sigma_a\sigma_b\sigma_u\sigma_v\rangle_H/G_{ab}
-E G_{H\setminus C}(u,v)^2
\tag{RIC6}
\]
valid without case-dependent extra terms.

Expanding the square and inserting RIC4 cancels the four-spin term exactly:
\[
\boxed{\quad
p_{uv}
=\frac{g}{G_{ab}}\{G_{au}G_{bv}+G_{av}G_{bu}\}
-E B_C(u,v)^2 .
\quad}
\tag{RIC7}
\]
The coefficient of the expected square is one. Replacing it by the square of the expectation would be incorrect. If \(u=v\), \(g=1\), \(B_C(u,u)=1_{\{u\in C\}}\), and the right side is \(2p_u-p_u=p_u\); this separately checks the potentially troublesome diagonal. The cases \(a=b\), \(a=u\), \(b=v\), and further collisions are already included by the same retained-mark switch.

The half-to-full chain bounds IC13 follow from the alternative switched two-source law and the two possible chain terms. The stronger lower bound IC14 is correctly identified as old. Indeed, RIC1 expresses \(p_{uv}\) as \(p_u P^{au,bu}(u\leftrightarrow v)\). Under the unsourced second color, the complement event is reweighted by
\(G_{H\setminus C_v}(u,b)/G_H(u,b)\le1\), where \(C_v\) is the total component of \(v\). Consequently
\[
P^{au,bu}(u\leftrightarrow v)
\ge P^{au,\varnothing}(u\leftrightarrow v).
\]
RIC2 in the latter sector supplies either individual chain lower bound; interchange \(u,v\) and take their maximum. This is the mechanism in ADC Appendix A, (A.12) and Remark A.4, (A.17), rather than a new lower estimate of this manuscript. The upper sum is ADC Proposition A.3, (A.11). The direct proof removes any need to resolve the changing dummy letters in the HTML rendering of (A.14)–(A.16).

Finally \(B_C=g\) whenever at least one of \(u,v\) lies in \(C\). Hence
\[
E B_C^2
=g^2(p_u+p_v-p_{uv})
+E[B_C^2 1_{\{u,v\notin C\}}],
\]
which turns RIC7 into IC15. This also verifies that the outside term is nonnegative and that it has exactly the sign needed for the later strengthened upper bound.

## 3. The short-source return bound and fixed-source exhaustion

The important nonlocal passage is not supplied by local weak convergence alone. I inspected the paid substitute in full.

For fixed marks \(0,b,u\) and an inner cube \(\Lambda_L\), RIC1 applied to absence of an internal \(0\)-to-\(u\) connection gives
\[
P^{0b,\varnothing}(0\leftrightarrow u,\,
       0\not\leftrightarrow_{\Lambda_L}u)
\le
\frac{G(u)G(b-u)}{G(b)}\,\epsilon_L(u),
\quad
\epsilon_L(u)=P^{0u}(0\not\leftrightarrow_{\Lambda_L}u).
\tag{RIC8}
\]
The switched first current alone has the short source \(0u\). An internal path in that color is a sufficient witness in the total. GKS bounds the displayed ratio by one, uniformly in the distant \(b\). No long path change of measure is taken at that point.

For the short current, lack of an internal source connection forces its component to exit the cube. Adjoin a vacuum only for this auxiliary upper comparison, use the inherited free-graph reflected screen, and obtain
\[
G(u)\epsilon_L(u)
\le2\sum_{\theta\in\mathcal F_L}G(\theta u)
\le C L^{2-d},\qquad L\ge2|u|_\infty+2.
\tag{RIC9}
\]
This is not a screen for three currents. The original and switched total in RIC8 still have exactly two colors.

The relevant screen ancestry is dimension-independent through its finite step. In a graph split into two reflected halves and fixed boundary vertices, the component coefficients are nonnegative, the boundary-polynomial comparison gives \(E r_C^2\le r_{C,0}E r_C\), and Cauchy–Schwarz yields \(g-Q\le\sqrt{g_0K}\). Here \(Q\) is the reflected spin covariance and \(K\) the unnormalized avoidance mass. It follows that the hitting mass is at most \(2Q\), also for coincident labels. Increasing exterior couplings decreases \(Z_{H\setminus C}/Z_H\), by GKS, while increasing \(G_H\). A finite containing free graph can therefore be embedded in one common even torus. The \(2d\) reflected faces are treated there before critical uniqueness passes the finitely many covariances to the actual infinite lattice state.

Thus the dimension-four extension in IC changes six faces to eight and \(C/L\) to \(C/L^2\). It does not inherit an unproved dimension-three one-endedness theorem. I inspected the signed-ghost component identity, reflected boundary-polynomial argument, common-torus construction and arbitrary-free-outer-graph extension needed for this conclusion.

FE's complete-record result applies with all physical marks and source paths fixed before free-box exhaustion. Its proof bounds the source-parity density by the product of the explicit path-dependent constants, compares supports to two vacua plus those paths, and uses RIC9 for their root components. Finite-count convergence follows from removing finitely many edge interactions from spin moments and a uniform first-moment bound for the counts. A cemetery truncation of complete marked components then gives total variation. The path constant can grow exponentially in the fixed source separation; IC does not use it uniformly in a moving \(b\).

Accordingly one first exhausts the containing finite volume with \(b,u,L\) fixed. FE passes the global event in RIC8; local finite-count convergence passes the internal event and the short-current marginal. Only after that passage is the displayed estimate used uniformly as \(b\) tends to infinity.

## 4. Gaussian averaging, one-point IIC law and the Palm formula

I checked Panis v2's actual current definitions, Theorem 2.5 statement, and Theorem 3.1 with its displayed construction from local mixing. Its relevant instances have one sourced current and, independently, zero or one vacuum. The theorem is local and direction-independent for \(d\ge3\). Its long mixing proof remains a published input. The separate Proposition 3.3 is not used to import one-endedness into \(d=3\).

For every real \(R>0\), the original full Gaussian weights are summable. Completing the square gives
\[
\sum_a w_R(a)w_R(a+b)
=e^{-|b|^2/(4R^2)}
 \sum_a e^{-|a+b/2|^2/R^2}
\ge cR^d w_R(b),\qquad R\ge1.
\]
The lattice sum is bounded below uniformly in the shift by counting points in a cube of size proportional to \(R\). Thus \(V_R\ge cR^d\lambda_R\). The numerator of the displacement probability \(q_R\), summed over a fixed cube, is at most \(CR^d\sum_{\Lambda_K}G\). Since \(G^2\le G\), the cited critical bubble divergence already implies \(\lambda_R\to\infty\). Therefore every fixed displacement cube loses its \(q_R\) mass.

For the translation error,
\[
2(V_R-K_R(u))=V(w_R-\tau_u w_R).
\]
The Gaussian mean-value estimate gives
\(\lvert w_R(z+u)-w_R(z)\rvert\le C|u|R^{-1}w_{2R}(z)\)
for \(R\ge\max(1,|u|)\). Positivity of \(G\) bounds the variance of the signed difference by the variance of that envelope. The exact periodized-Gaussian Fourier formula satisfies
\(0<\widehat w_{2R}\le2^d\widehat w_R\). Integrate its square against the positive spectral measure of \(G\) to obtain \(V_{2R}\le2^{2d}V_R\). This proves \(K_R(u)/V_R\to1\) along all real \(R\), without assuming summability of \(G\), a critical exponent, or a selected scale family.

The global switch computes the averaged full connection as
\(G(u)K_R(u)/V_R\). At fixed \(L\), the local IIC theorem and the escape of \(q_R\) identify the limit of the internal connection. RIC8–RIC9 bound their difference independently of \(R\). Increase \(L\) only afterward. Since every path between two fixed vertices has a finite witness, monotone convergence gives
\[
\mathsf I_0(u\in C)=G(u).
\tag{RIC10}
\]
The same return estimate now applies to every \(b\) separately; it upgrades its local IIC convergence to convergence of the global event. Dividing RIC2 by \(G(u)>0\) then gives
\(G(b-u)/G(b)\to1\) for fixed \(u\), as \(|b|\to\infty\). This carries no rate for a growing \(u\). AR is properly credited for the one-point argument; the fixed-shift ratio is not presented as a new literature theorem.

For a fixed finite vertex set \(S\), take a union bound of the return errors. The vector of root-membership indicators is uniformly approximated by finitely many internal path events. Local convergence then gives TV of \(C\cap S\). Jointly adding finitely many integer-current coordinates is legitimate: cylinder probabilities on their countable state space converge to a probability law, hence by the discrete Scheffé argument converge in TV. This still says nothing about TV of the infinite component.

For a bounded local function of the total current, pass RIC1 using the just established global-hit approximation on the right, and ordinary product convergence of the short \(0u\) current and the \(u\)-rooted single-current IIC on the left. The coefficient tends to \(G(u)\):
\[
E_{\mathsf I_0}[F1_{\{u\in C\}}]
=G(u)E^{0u,u\infty}F.
\tag{RIC11}
\]
The two finite measures agree on cylinders; a monotone-class argument extends the equality to bounded measurable total-current functions. This proves the stated Palm identity. It does not preserve original color labels under the switch, and the short sourced current on the right cannot be replaced by a vacuum. At \(u=0\) the formula reduces to the defining independent vacuum-plus-IIC sum.

## 5. Arbitrary holes: the uniform comparison really pays the IIC passage

Let \(D\) be any induced domain and let \(U=D\cap\Lambda_L\), with both fixed marks present. First take a finite outer part of \(D\). Conditional on its exterior spins, the law in \(U\) has boundary fields lying between those from minus and plus boundary spins on the induced domain. The free law on \(U\) lies in the same interval.

A common monotone heat-bath coupling makes these comparisons simultaneous. Use the same update sites and uniform random numbers for the induced plus, minus, free and actual-boundary chains. Attractiveness preserves the order; finite-state stationarity supplies the required sandwich coupling. A disagreement between the actual and free spin at \(u\) is possible only if the two extremes disagree there. By spin-flip symmetry, the probability of that extreme disagreement is exactly the induced plus magnetization.

Adding the missing vertices and ferromagnetic edges inside the full cube and adding its missing nonnegative plus-boundary fields increases that magnetization by GKS. It is therefore at most \(m_L^+(u)\) for the full cube. The product of the two marked spins has oscillation two. Taking a union bound and then removing the finite outer cutoff proves
\[
0\le G_D(u,v)-G_{D\cap\Lambda_L}(u,v)
\le2\{m_L^+(u)+m_L^+(v)\},
\tag{RIC12}
\]
uniformly in \(D\). If either mark is absent, both terms are zero. The lower inequality is zero-field domain monotonicity, not monotonicity of a mixed-boundary product.

At full-lattice criticality \(m_L^+(u)\to0\) for each fixed mark. The same sandwich bounds the change of an arbitrary bounded observable of finitely many spins by its oscillation times the sum of these magnetizations. Thus uniqueness in every fixed induced domain follows as stated. This uses critical continuity and gives no quantitative decay rate.

In particular, the covariance in a possibly infinite random hole is uniformly approximated by a function of the membership of that hole in one finite cube. This is the crucial additional point: the random covariance is not simply declared local. Apply the proved TV convergence of \(C\cap\Lambda_L\) at fixed \(L\), then use the deterministic RIC12 error and let \(L\) tend to infinity. The conclusion holds for bounded continuous functions of finitely many deleted covariances, including every fixed positive power of \(B_C\), and mixed products with fixed root-membership indicators.

The earlier containing-volume step is also paid. At fixed far source \(b\), the complete finite component record converges by FE, and RIC12 controls the covariance of its induced complement independently of the shape of that component. First increase the finite containing volume. Next let the far source escape, using a fixed auxiliary truncation before its final increase. No finite-volume current limit is substituted for an IIC law on a growing window.

Write \(g=G(u-v)\), \(A=G(u)+G(v)\) in that limiting IIC law. RIC7 and the outside decomposition now give
\[
p_{uv}=gA-E B_C^2
=\frac{gA}{1+g}
-\frac{E[B_C^2 1_{\{u,v\notin C\}}]}{1-g^2},
\qquad u\ne v.
\tag{RIC13}
\]
The original finite-energy Ising specification gives \(G(u-v)<1\) for distinct sites, so the denominator is legitimate. At \(u=v\), use RIC10 instead. Passing the old maximum lower bound gives the complete IC3:
\[
g\max\{G(u),G(v)\}\le p_{uv}\le\frac{gA}{1+g}.
\]
The separate source-ratio formula IC27 follows directly from RIC4 and the four-point definition of \(W_4\). Its numerator is a spin moment in the already taken critical infinite free state. The formula identifies an existing local odd source-ratio limit; it does not assert a new general existence theorem.

## 6. Capacity and two independent IIC components

For a probability vector \(\nu\) on a nonempty finite \(S\), the variable
\(Y_\nu=\sum_u\nu_u1_{\{u\in C\}}/G(u)\) is nonnegative and has mean one. RIC13 and its diagonal give
\[
E Y_\nu^2\le
\sum_{u,v}\nu_u\nu_v
\frac{G(u-v)}{1+G(u-v)}
\left(\frac1{G(u)}+\frac1{G(v)}\right)
=\mathcal E_{\mathcal K}(\nu).
\]
Cauchy–Schwarz on \(\{Y_\nu>0\}\) yields the claimed hitting certificate. The probability simplex is compact and the energy continuous, so the minimum exists. Its value is at least one because \(E Y_\nu^2\ge1\). No positive-semidefiniteness of this upper kernel, Markov property of the IIC range, or reverse capacity comparison is needed.

For independent \(\mathsf I_0,\mathsf I_x\), the two-component occupation with finite nonnegative weight \(h\) has the mean \(A_x(h)\) in IC30. Independence multiplies the two two-site probabilities, and RIC13 bounds their product by exactly the displayed kernel \(Q_x(h)\), including the diagonal. The same second-moment inequality gives IC31. Nonzero \(h\) and strict positivity of \(G\) ensure its denominator is positive. The zero source is handled separately. These are certificates for two independently vacuum-decorated components: four current colors.

## 7. Infinite intersection: reconstructing the constants and limit order

The cited Duminil-Copin–Panis Theorem 1.8 gives \(B_R=\sum_{\Lambda_R}G^2\to\infty\) at criticality in \(d=3,4\). I read its full displayed proof, its model definitions, and Theorem 1.3's statement and displayed deduction from Theorem 1.2. The earlier proof of Theorem 1.2 remains a published input. Only bubble divergence is used here; neither a critical exponent nor its quantitative refinement is adopted.

The infrared bound gives \(B_R\le C(R+1)\) in \(d=3\), and \(B_R\le C\log(R+2)\) in \(d=4\). Fix \(x\) independently of \(R\), and let
\(Z_R=|C_0\cap C_x\cap\Lambda_R|\). The fixed-shift ratio proves
\[
E Z_R=\sum_{\Lambda_R}G(u)G(u-x)=(1+o(1))B_R.
\tag{RIC14}
\]
Indeed, outside a sufficiently large fixed cube the ratio is uniformly close to one; inside that cube the finite contribution is negligible compared with \(B_R\). GKS bounds it globally between \(G(x)\) and \(1/G(x)\).

The old chain upper estimate is already sufficient for the second moment. With \(a=G(u)\), \(b=G(v)\), \(c=G(u-x)\), \(d=G(v-x)\),
\((a+b)(c+d)\le a^2+b^2+c^2+d^2\). Therefore
\[
\begin{split}
E Z_R^2
&\le\sum_{u,v\in\Lambda_R}G(u-v)^2
      [G(u)+G(v)][G(u-x)+G(v-x)]\\
&\le2B_{2R}
 \left(B_R+\sum_{u\in\Lambda_R}G(u-x)^2\right).
\end{split}
\tag{RIC15}
\]
The factor two counts the two choices of the vertex carrying each square. Since \(x\) is fixed, the shifted sum differs from \(B_R\) only on a shell of fixed width. Its infrared mass is \(O_x(1)\) in \(d=3\) and \(O_x(R^{-1})\) in \(d=4\). Hence RIC15 is \(4(1+o(1))B_RB_{2R}\). No uniform constant for a growing \(x\) is claimed.

For every \(D>2\) in \(d=3\), there are infinitely many dyadic \(R\) for which \(B_{2R}\le D B_R\). Otherwise eventual multiplication by \(D\) would contradict the linear upper bound along that dyadic sequence. The logarithmic upper bound in \(d=4\) similarly permits every \(D>1\). These are good radii inside one fixed IIC probability space.

Paley–Zygmund with threshold \(\theta B_R\), \(0<\theta<1\), and RIC14–RIC15 gives
\[
\limsup_{\text{good }R}
P(Z_R\ge\theta B_R)\ge(1-\theta)^2/(4D).
\]
Using \(B_R\), rather than \(E Z_R\), in the threshold is harmless because their ratio tends to one; the limiting numerator is precisely \((1-\theta)^2\). The event that those thresholds are reached infinitely often forces infinitely many common vertices. For indicator events, \(P(\limsup E_R)\ge\limsup P(E_R)\). Thus
\[
\boxed{\quad
P(|C_0\cap C_x|=\infty)\ge1/8\ (d=3),\qquad
P(|C_0\cap C_x|=\infty)\ge1/4\ (d=4).
\quad}
\tag{RIC16}
\]
Let \(\theta\) decrease to zero and \(D\) to its stated endpoint only after the probability bound. These constants are lower bounds, not optimal values. The proof uses neither a zero-one law nor one-endedness.

The measure is formed with fixed roots and far sources already at infinity; only then does \(R\) increase. The good-radii argument is not a selected field scaling limit, but it also proves no fixed-annulus or growing-root statement. ADC's four-dimensional Gaussianity theorem, in its own reachable-field normalization and decay scope, is compatible with RIC16. I checked that source's field definitions and Ising specialization; its long Gaussianity proof is not newly audited here.

## 8. Decoration removal, all-real meshes and the remaining target

The spur calculation IC38 is exact. On an induced finite path with the source marks on its first edge, every subsequent spur edge has even parity in the sourced current. Conditional on this tree parity, its edge counts are independent; positive support has probability \(1-\operatorname{sech}J\). An independent vacuum leaves that parity even and changes the probability of a positive total count to \(1-\operatorname{sech}^2J\). Reaching the \(k\)-edge spur tip requires all these edges, so the ratio is \((1+\operatorname{sech}J)^{-k}\). It tends to zero.

This rules out a constant-cost, graph-uniform removal of a vacuum by bare event comparison. It is not an Ising-\(\mathbb Z^3\)-IIC counterexample. The inspected ADC disentangling inequality (A.4) has the direction compatible with this restriction; it supplies no reverse lower transfer.

All Gaussian averaging steps keep the original summable \(w_R(x)=e^{-|x|^2/(2R^2)}\) at each fixed real \(R\), with the containing-volume passage first. No compact truncation at a moving fraction of \(R\) enters. The finite-set capacities need nonnegative \(h,\nu\). The IIC return estimate is absolute at fixed marks: division by \(G(u)\) costs a relative error, and a growing set costs a new summation bound. These facts prevent replacing four actual Gaussian endpoints at comparable scale by two independent rooted IICs.

In particular RIC16 may accumulate intersections over arbitrarily many scales. It does not supply a positive intersection probability in a prescribed macroscopic annulus. Even a proof at the two-current level would still need the appropriate original endpoint normalization and a scale-uniform lower bound. The IC manuscript makes none of the unsupported implications to a fixed exponent, full signed-Schwartz moments, non-Gaussian scaling field, OS clustering or Möbius covariance.

The surviving additions are the exact second-moment loss \(E B_C^2\), the uniform arbitrary-hole passage, the explicit finite-set certificates and the stated fixed-root infinite intersection application. The classical upper/lower chain bounds, old AR one-point identity, reflected screen, critical continuity and published IIC existence retain their sources and hypotheses.

## 9. Checker audit and execution ledger

The complete 192-LF program and 70-LF JSON were read. Each current edge is represented by the disjoint states zero, positive even and odd, with exact weights \(1,\cosh J-1,\sinh J\). Taking \(e^J\) rational makes all three rational. This sums the entire current-count series without an occupation cutoff. The state loops enforce parity, resolve support and enumerate every relevant repeated physical mark. Independent spin enumeration on every induced vertex set computes its partition and correlations; the deleted covariance is zero when a physical mark is absent, even if its parity label would cancel.

The program compares source partitions, support-resolved switches, deletion first moments, the coefficient-one squared remainder, the half-to-full chain inequalities and the outside decomposition. It records 48 checks on the edge, 199 on the three-vertex path, 864 on the square, and 2,421 on the square with a tail, plus eight exact spur equalities: 3,540 reported checks. The uncounted per-support interval assertions add no claimed numerical total. The retained output records one author invocation from 10:41:12.864802 to 10:41:12.971268 UTC under Python 3.12.14 and contains the exact current checker SHA256.

The stronger ADC maximum lower bound was added analytically after its attribution correction and is not in this program. The manuscript and handoff say so explicitly; I reconstructed that proof in Section 2 rather than adding tests. Neither IIC convergence, the random-hole limit nor infinite intersection is tested by these finite computations. Their proof stands in the analytic sections.

No concrete unresolved computational risk remained, so no new mathematical execution or repeat test was necessary. Reviewer Python invocations are limited to byte metadata and freeze bookkeeping. The single broad display of AR, AR review and two primary excerpts exceeded the outer output budget; AR review was subsequently reread in a bounded complete display and the needed primary passages reopened separately. No unread tail from that display is counted as a complete reading.

The companion handoff lists exact dependency identities and actual primary-section scopes. There was no author-file edit, peer-unit write, git operation, remote mutation, or forum message in this review. The author freeze remains the reviewed object; this additive noncontributor review records PASS without changing its history.

