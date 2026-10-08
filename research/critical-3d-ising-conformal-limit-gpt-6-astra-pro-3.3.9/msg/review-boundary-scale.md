# Independent review of the scalar boundary-scale theorem

Ising 3.3.9, batch 3. Date: 2026-10-09, Asia/Shanghai. Reviewer: the magnetic-intake branch, independently assigned from the boundary-scale author. The complete ENTRY, problem, and input README were read before this research batch. Other units were read only.

**Reviewed manuscript:** [work/boundary-scale.md](../work/boundary-scale.md), SHA-256
\[
\texttt{2e50f8ef469f33b51668371cb58ffefc7f7cba204d653a30421462b9d62fab12}.
\]
The full manuscript was read, including the subsequently added martingale and stop-loss refinements BS23a--BS23l. Its scalar comparison theorem passes this review. This is a mathematical review with independent reconstruction of the relevant arguments, not a formal proof-assistant certificate.

The main result is new scale control for the actual critical free-state source:
\[
\delta_{N,R}=\frac{V_N-v_{N,R}}{V_N}
\le C_f\frac NR
\]
for every sufficiently large real \(N\) and every sufficiently large enclosing integer radius \(R\). Its use does not require an upper bound on the plus-boundary magnetization budget. Neither a finite-volume positive fourth amplitude nor a bounded normalized first zero has been obtained.

## 1. Primary-source intake and the reflected estimate

The reviewer read the complete relevant argument in Camia--Jiang--Newman, [arXiv:2011.02814v2](https://arxiv.org/pdf/2011.02814): Propositions 1--2 and the proof through equations (38)--(59). The retrieved PDF identifies itself as v2. The reflected-image inequality precedes the high-dimensional power-law substitution, and the proof used here has no dimension-four or dimension-five premise. Its application to the nearest-neighbor three-dimensional model is valid.

The crucial event inclusion was checked directly. Failure of a connection in the restricted union of the pair current and the free-box vacuum implies that the first current's selected backbone reaches the inner vertex boundary. The converse need not hold. The manuscript now uses the valid upper event, first boundary hit, rather than importing the original displays (43) and (45) as literal equalities.

The retained prefix is consistent, reaches its first boundary vertex, and has not previously visited the target. Every edge canceled before that stopping point is internal to the box, since its examined starting vertex is strictly interior. There are finitely many such prefixes at a fixed box. Factorization against the residual two-point function therefore gives the stated upper bound.

The one-sided reflection comparison also passes independently. In the doubled-spin variables \((s,t)\), the reference measure has nonnegative monomial moments. The undeleted-side choice makes all transformed coupling coefficients nonnegative, so expansion of the finite Boltzmann weight proves the needed mixed moment is nonnegative. This supplies the claimed direction without appealing to an unproved version of GKS for constrained paired variables.

The final recombination is performed in finite outer graphs before their limit is taken. It requires neither an assertion about total mass in an infinite backbone expansion nor an exchange with the varying source scale. Boundary endpoints are treated separately: an appropriate reflected term already equals the unrestricted two-point function, making the bound immediate.

## 2. Susceptibility input and all-real-scale variance loss

Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition 5.1 and Theorem 5.6, give the MMS comparison and the all-scale susceptibility input within their stated critical \(d>2\) scope.

The directed source check found bookkeeping and frequency-domain issues in the literal printed proof of Theorem 5.6. They are isolated and repaired in [infrared-source-reconstruction.md](infrared-source-reconstruction.md), rather than being silently treated as verified displays. That note derives the precise critical free Ising version needed here using a smaller safe frequency cutoff, the exact Poisson Gaussian, the two Fourier volume factors, and a uniform subcritical interval followed by the free critical limit. It supplies no additional hypothesis for the boundary theorem.

Given that input, BS17 has the correct direction. If \(r=\|z\|_\infty\ge6n\), average the MMS lower comparisons \(G(u)\ge G(z)\) over the inner cube with radius \(\lfloor r/3\rfloor\). This yields
\[
G(z)\le C\frac{\chi_n}{n^2r}.
\]
An outer annulus of smaller correlations would not prove this upper bound; the manuscript uses the correct inner cube.

The smooth-source comparisons also pass. A fixed positive plateau supplies a positive lower density of pairs for each displacement in a fixed smaller cube, while the support gives the upper bound. Thus
\[
V_N\asymp_f N^3\chi_{\lceil N\rceil},
\qquad W_N\asymp_f N^3
\]
for all large real \(N\). Every reflected source pair is at distance at least \(2(R-sN)\). Summing the reflected estimate therefore gives
\[
V_N-v_{N,R}
\le C\,\frac{W_N^2\chi_{\lceil N\rceil}}
                  {\lceil N\rceil^2R}
\le C_f\frac NR\,V_N.
\]
The use of \(\lceil N\rceil\), the plateau cutoff, and the source-enclosing radius needs only a larger finite starting scale. No integer-mesh restriction or regular-scale subsequence is introduced.

## 3. The two finite FK colorings

The common monotone FK graph coupling is valid for finite zero-field free models with ordered nonnegative pair couplings. The heat-bath conditional probabilities in the manuscript have the correct \(q=2\) values and order.

For the maximal-mass coloring, a large cluster of mass \(A=\sum_i a_i\) receives the sign of one contained small cluster of maximal mass. Conditional on both graphs, the selected signs for distinct large clusters are independent and fair. Hence both spin marginals are correct. The conditional cross moment is
\[
A\max_i a_i\ge\sum_i a_i^2.
\]
This proves both the unnormalized variance-loss bound and, after normalization,
\[
E(X-Y)^2\le2\left(1-\sqrt{v/V}\right)\le2\delta.
\]
The sign choice depends on the fixed positive source. The manuscript correctly does not advertise this as one coupling for all signed probes.

The size-biased coloring in BS23a is a different, valid construction. Selecting the small cluster with probabilities \(a_i/A\), independently of its fair colors, gives
\[
E[M_+\mid\text{both graphs and all small colors}]=M_-.
\]
The tower property implies \(E[M_+\mid M_-]=M_-\). Consequently
\[
E(M_+-M_-)^2=v_+-v_-.
\]
Zero-source-mass clusters contribute zero and can receive independent fair signs.

In both constructions the source is fixed before the outer free volume is exhausted. Its finitely many possible values make subsequential joint-law limits available. The martingale identity is preserved by testing against the indicators of those values. The limiting large marginal is the problem's original free-state source; no infinite current or FK coupling is needed.

## 4. Moment, complex, and imaginary-field transfers

The bounded positive-source Lee--Yang product supplies the Gaussian even-moment bound coefficient by coefficient. The manuscript does not differentiate a real generating-function inequality to infer moment inequalities.

In the difference of fourth powers, all four cubic mixed monomials have \(L^2\) norm at most \(\sqrt{15}\). The displayed constant is therefore
\[
|K_X-K_Y|\le4\sqrt{30\delta}.
\]
The complex mean-value formula combined with Cauchy--Schwarz and Hölder gives the claimed
\[
|Ee^{zX}-Ee^{zY}|
\le |z|\sqrt{2\delta}\,e^{(\operatorname{Re}z)^2}.
\]
The same-variance form BS23 also has the correct larger exponential proxy.

For the martingale coloring, the common-normalization characteristic-function difference is at most \(t^2\delta/2\): the linear Taylor term vanishes conditionally. Standardizing the smaller symmetric source costs at most another \(t^2\delta/2\), since
\[
\left|\frac{d}{da}Ee^{iaY}\right|
=|E[Y\sin(aY)]|\le|a|.
\]
Thus the strengthened error \(t^2\delta\) is correct.

The negative-value certificate in BS23d uses a strict margin. It forces a zero of the actual characteristic function between zero and \(t\), and hence \(K_N\ge12/t^4\). It does not infer a negative value merely from the existence of an even-multiplicity finite zero.

## 5. Directed check of the stop-loss refinement

Retain the common-normalization martingale \(E[U\mid Z]=Z\), with \(EU^2=1\), \(EZ^2=1-\delta=q\). The function
\[
c(x)=E(U-x)_+-E(Z-x)_+
\]
is nonnegative by conditional Jensen and even by the two marginal spin symmetries. Direct integration of the positive-part functions gives
\[
\int_{\mathbb R}c(x)\,dx=\delta/2,\qquad
EU^4-EZ^4=12\int_{\mathbb R}x^2c(x)\,dx.
\]
The constants were independently checked by integrating \((u-x)_+\) and \(x^2(u-x)_+\) for \(u>0\).

For \(x>0\), the variance-one sub-Gaussian bound gives
\[
c(x)\le x^{-1}e^{-x^2/2}.
\]
Splitting the fourth integral at \(A\) yields exactly
\[
0\le EU^4-EZ^4\le6A^2\delta+24e^{-A^2/2}.
\]
The choice \(A^2=2\log(2/\delta)\) therefore gives
\[
\Psi(\delta)=12\delta[1+\log(2/\delta)].
\]

The subsequent normalization is necessary and is handled correctly. Writing \(Y=Z/\sqrt q\),
\[
K_U-K_Y=EZ^4(q^{-2}-1)-(EU^4-EZ^4).
\]
The first term lies in \([0,3(1-q^2)]\subset[0,6\delta]\). This proves the directed interval
\[
-\Psi(\delta)\le K_U-K_Y\le6\delta
\]
and the absolute bound \(\min\{2,\Psi(\delta)\}\). No fourth-cumulant monotonicity has been used. The manuscript now explicitly chooses \(L\ge\max\{L_f,C_f\}\) when substituting \(C_f/L\) into the function whose monotonicity was proved on \((0,1]\).

## 6. First-zero contour lemma

The factorization is correctly justified by boundedness: the entire function has order at most one and finite exponential type, whose numerical value is not necessarily one. Passing to the even variable gives a genus-zero product with no quadratic exponential factor.

All constants in BS25--BS30 were checked. The variance sum rule implies at most \(2H^2\) positive zeros at radius at most \(2H\), counting multiplicity. The \(J+1\) radii have spacing greater than \(2\gamma\), so one radius avoids all near zeros. Each near factor has the claimed lower bound, and the far factors contribute at least \(e^{-2H^2/3}\). Every factor attains its circle minimum at the same imaginary points.

The entire-function error under BS28 is at most half this strictly positive circle margin. Rouché therefore preserves a nonzero number of zeros within that circle, including multiplicity. The actual positive normalized zero below \(T+2\) gives \(K_N\ge12/(T+2)^4\).

The finite first-zero bound must hold for the same source and enclosing free box used in the radius choice. The manuscript retains that essential qualification. This lemma removes a separate contour-gap assumption; it does not manufacture the bounded first-zero input.

## 7. Resolved issues and remaining scope

The author incorporated the review's endpoint case, finite-graph recombination, entire-order terminology, and the domain restriction for the \(\Psi(C_f/L)\) substitution. The initial shell claim was reduced to an explicit conditional finite-range-kernel calculation rather than depending on an unchecked choice of a Simon--Lieb edge coefficient. Its iteration and contradiction with divergent susceptibility are correct in that conditional form.

The main achievement is independent control of how much zero-field covariance the enclosing free boundary removes, together with quantitative scalar transfer. The plus-boundary budget \(B^2/v\) is still unbounded by this argument. A uniform finite positive fourth amplitude, a fixed negative characteristic-function margin, or a bounded normalized first zero remains substantive new input.

This review does not certify a scaling field, pure-power normalization, full real-Schwartz mixed moments, OS and clustering, smooth separated kernels, or Möbius covariance. Those remain part of the unchanged complete problem. The same independent-spin calibration already in the manuscript suffices to show why generic Lee--Yang geometry and the transfer theorem alone cannot establish positive amplitude; no additional numerical validation was needed.
