# Review of native boundary interaction

Date: 2026-10-06. This independently reviews [native boundary interaction](native-boundary-interaction.md), equations (1)–(35). The finite source-transfer certificate and the power calculation were reconstructed before the full draft was read. The complete draft was then checked against its native potential, occupation, localization, and pinned-GHS dependencies. The original critical free state, source, and physical fourth-defect normalization are retained throughout.

## Verdict

The finite certificate and the final power bound pass review. Under the stated two-sided critical power law with a fixed \(1<p<3/2\), every fixed nonzero nonnegative smooth source has

\[
 \delta_N\ge cN^{-r(p)},\qquad
 r(p)=\frac{4(3-2p)(3-p)^2}{7p^2-27p+27}.
\]

Together with the inherited GHS estimate, this gives \(cN^{-\min\{p,r(p)\}}\). No Gaussian-limit or vanishing-defect hypothesis is required for this final conclusion. The detailed proof first treats a fixed small-defect range, then covers its complement by reducing the constant.

No mathematical correction is required. One suggested clarification is incorporated in equation (32): the specific test quotient \(P(S)^2/E_\partial(S)\), as well as its supremum, explicitly obeys the lower bound. This follows from the displayed numerator and denominator estimates and is the quantity passed through exhaustion.

The bound still vanishes at every fixed exponent in its range. It neither proves a positive limiting fourth defect nor supplies an endpoint conclusion at \(p=3/2\).

## Source transfer

Fix the complete native record of the first sourced current, with odd-component vertex set \(S\), and write \(D=H\setminus S\). The first exterior current is sourceless on \(D\); the first crossing counts are independently even; the second current retains the original source mixture on \(H\). Since the fixed odd graph connects all vertices of \(S\), the remaining conditional meeting probability depends on \(S\), rather than on its particular internal odd graph.

On physical nonmeeting, both second marks lie in \(D\). Their odd connection in the second current cannot visit \(S\), so common-domain switching can transfer their two sources to the first current using only \(D\)-edges. The total current and avoidance event are invariant. This is a switching identity for the weighted current sum, including the repeated-mark case.

The normalizer check is essential. After the original endpoint factor is multiplied by the second-current law, its \(G_H(c,d)\) cancels, leaving denominator

\[
 V Z_D Z_H.
\]

After the switch, summation over the same restricted source weights gives \(V_D\), with the auxiliary normalized denominator \(V_D Z_D Z_H\). Thus

\[
 1-\rho(S)=\frac{V_D}{V}\,P_{\rm mix}^{D,H}(\text{marked component avoids }S).
\]

No physical endpoint distribution is silently replaced by a deleted-domain distribution. The latter occurs only inside this exact identity, with its explicit factor \(V_D/V\). If \(V_D=0\), the nonnegative source has no surviving weight and the claimed separate case \(\rho(S)=\ell(S)=1\) is correct.

## Component ratio

For the ordinary augmented source law with both currents on \(D\), expand by the complete marked positive-support component \(K\). Both exterior currents are sourceless on \(D\setminus K\), giving

\[
 Q_D^{\rm aug}(K)=
 \frac{k_w(K)Z_{D\setminus K}^{\,2}}{V_D Z_D^{\,2}}.
\]

For the mixed avoidance experiment, the second exterior normalizer is instead \(Z_{H\setminus K}\). Every first even crossing count from \(K\) to \(S\) must also vanish, with probability \(\operatorname{sech}\beta\). The relative coefficient is therefore exactly

\[
 \frac{r_H(K)}{r_D(K)}
 \prod_{e:K\leftrightarrow S}\operatorname{sech}\beta.
\]

Converting each current normalizer to its parity normalizer contributes one further \(\operatorname{sech}\beta\) for each such edge. Consequently the coefficient equals

\[
 R_{\rm ev}(S,K)^{-1}
 \prod_{e:K\leftrightarrow S}\operatorname{sech}^2\beta.
\]

The even-partition vertex log-supermodularity has the required direction, \(R_{\rm ev}(S,K)\ge1\). It follows from increasing vertex insertion ratios by GKS, as reconstructed in the cited decoration proof. Thus the mixed avoidance probability is at most the ordinary \(D,D\) expectation of \((1-t^2)^{b_S(K)}\). Taking its complement gives the author's equation (10), including its coefficient \(t^2\).

This comparison concerns complete-component weights and their exact normalizers. It assumes no stochastic ordering of arbitrary current supports and applies a same-domain visit theorem only after reaching the ordinary \(D,D\) comparator.

## Boundary quotient

The augmented visit identities on \(D\) give the exact first moment \(F_D(x)^2/V_D\) and the second-moment upper bound \(2G_D(x,y)F_D(x)F_D(y)/V_D\). The corresponding labelled formulas are [Aizenman–Duminil-Copin, Proposition A.3](https://arxiv.org/html/1912.07973v4); source smearing gives the stated expressions.

For a nonnegative boundary test \(c\), use visit weights \(c_x/F_D(x)\) wherever \(F_D(x)>0\). Then

\[
 EX=\frac{c\cdot F_D}{V_D},\qquad
 EX^2\le\frac{2c^{\mathsf T}G_Dc}{V_D}.
\]

The second-moment inequality gives boundary hitting at least

\[
 \frac{(c\cdot F_D)^2}{2V_D\,c^{\mathsf T}G_Dc}.
\]

Deleting zero-\(F_D\) coordinates leaves the numerator unchanged and cannot increase the denominator, since all coefficients and correlations are nonnegative. Repeated query vertices are included in the second-moment bound. The denominator is positive for every nonzero nonnegative \(c\), by its diagonal terms.

Taking the constrained supremum and restoring \(V_D/V\) proves

\[
 \rho(S)\ge\ell(S)+\frac{t^2}{2V}\mathcal C_D(w;\Gamma_S).
\]

Spin-space Cauchy–Schwarz also gives \(\mathcal C_D\le V_D\), consistent with the probability bound. Averaging uses the unchanged native law and the physical identity \(E\rho=\delta\). No inverse-covariance or differently defined capacity is substituted for this explicitly constrained quotient.

## Critical input

The positive cube \(I_0\) changes only the query region; the source remains the original \(f\). Under the two-sided power law, \(F_u\ge c\chi\) for \(u\in I_N\): sum the original positive source over a fixed cube of order \(N\). The uniform upper bound is \(F_u\le C\chi\), and \(V_N\asymp N^3\chi\).

Hence the augmented first moment over \(I_N\) has order \(\chi\), and its second moment is at most \(C\chi^2\). The existing finite potential-quantile formula, uniform localization, and the native mass estimate yield the localized \(J_{I_N}\ge c\chi\) event whenever \(\delta_N\le\delta_0\), for a fixed sufficiently small \(\delta_0\). The statement needs no asymptotic rate or Gaussian assumption.

The mass estimate

\[
 E|S\cap\Lambda_{LN}|\le C\delta_N^{1/4}\chi
\]

follows by rearranging the reviewed native intersection bound. Its dimensional factor is \(N^3\chi^2B=\chi^4\) for \(1<p<3/2\). The two-visit estimate likewise gives

\[
 Q(y,v\in S)\le C N^{-p}G(y,v),
\]

since \(F_yF_v/V_N\le C\chi/N^3=CN^{-p}\). Both estimates are for the original native law.

The pinned-GHS source bound \(\delta_N\ge V_N/(\sum w_N)^2\ge cN^{-p}\) retains the original source normalization. It justifies positivity of \(\delta_N\) and the lower scale of the distance cutoff; it is also correctly retained when comparing the final exponents.

## Filling estimate

For each crossing edge \(e=(x,y)\), let \(a_u=G_D(u,x)1_{\{u\in I_N\setminus S\}}\) and \(T_x=\sum a_u\). Positivity of the original source on \(I_N\) gives \(T_x\le F_D(x)/m\).

For \(T_x\ge1\), the radius \(T_x^{1/(3-p)}\) balances the two shell bounds

\[
 \sum a_uG(u,y)
 \le C R^{3-2p}+CT_xR^{-p}
 \le C T_x^\alpha,\qquad
 \alpha=\frac{3-2p}{3-p}.
\]

Adjacency changes the power envelope only by a constant. For \(T_x<1\), the direct upper bound \(CT_x\le CT_x^\alpha\) suffices. Summing over edges and applying Hölder gives

\[
 J_{I_N}(S)
 \le C\Big(\sum_xd_x\Big)^{1-\alpha}
          \Big(\sum_xd_xF_D(x)\Big)^\alpha
 \le C M^{1-\alpha}P(S)^\alpha.
\]

This calculation retains the actual deleted covariance. Its only comparison with the full graph is an upper envelope, and no boundary regularity is needed.

## Energy split

For crossing edges \((x,y),(z,v)\), GKS and the two adjacent couplings give \(G(y,v)\ge t^2G(x,z)\ge t^2G_D(x,z)\). Bounded degree therefore yields

\[
 E_\partial(S)\le C\sum_{y,v\in S}G(y,v).
\]

Split the latter sum at a deterministic distance \(R\). The original native two-visit bound gives

\[
 EU_R\le C N^{-p}N^3R^{3-2p}
       =C\chi R^{3-2p}.
\]

On the localization event, the complementary sum is at most \(CM^2R^{-p}\). This split includes coincident vertices in the near term and does not assume geometric regularity of \(S\).

For

\[
 R=N\delta_N^{1/[2(3-p)]},
\]

the GHS bound makes \(R\to\infty\), while \(\delta_N\le1\) gives \(R\le N\). Rounding affects constants only. Two Markov cutoffs can each cost at most \(\eta/4\), so their intersection with the potential event still has probability at least \(\eta/2\). No independence is used.

On that event the mass is at most \(C\delta_N^{1/4}\chi\), and the two energy terms have the same scale:

\[
 \chi R^{3-2p}
 =\delta_N^{1/2}\chi^2R^{-p}
 =\chi B\,\delta_N^{\alpha/2}.
\]

The filling estimate then gives \(P(S)\ge c\chi\delta_N^{-\gamma/4}\), where \(\gamma=p/(3-2p)\). Consequently the specific boundary test obeys

\[
 \frac{P(S)^2}{E_\partial(S)}
 \ge c\frac{\chi}{B}
       \delta_N^{-(\gamma+\alpha)/2}.
\]

This checks the refined near/far argument, including the additional \(\alpha/2\) gain over a scale-independent boundary-energy estimate.

## Infinite passage

The safe passage is the one used in the draft: average the finite physical certificate first, discard its nonnegative loss term, restrict to \(S\subseteq\Lambda_{LN}\), and use the particular charge \(c=d_S\).

For fixed \(N,L\), only finitely many such vertex sets occur. Their boundary charges and original source supports are finite. Free-exhaustion convergence of \(G_{H\setminus S}\) gives convergence of \(F_D\), \(P\), and \(E_\partial\), uniformly over those finitely many sets. The denominator is bounded below by \(\sum d_x^2\) whenever the boundary is nonempty; the quotient is also bounded above by \(V_D\le V\). Complete native-record total-variation convergence therefore passes this localized expectation. The normalizer and physical defect pass through ordinary finite spin moments.

No convergence claim for a nonlocal conditional meeting function is needed, and no unbounded capacity supremum is interchanged with a limit. The lower bound is obtained directly in the original infinite law before \(N\) grows, so no fixed additive localization error is subtracted from a vanishing estimate.

## Exponent and scope

The positive-probability event, the finite certificate, and \(V_N\asymp N^3\chi\) yield

\[
 \delta_N^{1+(\gamma+\alpha)/2}
 \ge \frac{c}{N^3B}
 =cN^{-(6-2p)}.
\]

Direct algebra gives

\[
 \frac{6-2p}{1+(\gamma+\alpha)/2}
 =\frac{4(3-2p)(3-p)^2}{7p^2-27p+27}.
\]

The denominator is positive in the stated interval. The exponent is strictly smaller than \(4(3-2p)\). Comparison with the GHS exponent gives

\[
 r(p)<p
 \quad\Longleftrightarrow\quad
 5p^3-29p^2+57p-36>0.
\]

The polynomial is negative at \(1\), positive at \(3/2\), and strictly increasing there, so it has the unique stated crossover. Combining the two estimates with the smaller constant yields the claimed \(N^{-\min\{p,r(p)\}}\) bound. The reviewed pairing comparison transfers it to original native intersection with factor \(2/3\).

All source shapes and the power exponent are fixed before taking \(N\to\infty\). The argument has not proved the power hypothesis, a nonzero limiting defect, or a uniform statement as \(p\uparrow3/2\). These scope restrictions are necessary and are correctly retained. No numerical scan or simulation was used to establish the result.
