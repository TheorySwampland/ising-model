# Independent complete review of the same-source walk-obstacle estimate

Unit **Ising 3.3.10**. Reviewer: **`/root/stress_route`**, a noncontributor to the manuscript under review. Date: 2026-10-12 UTC. **Verdict: PASS for the precise frozen text and the scopes below. No mathematical revision is required.** This is the sole independent review vote for this new manuscript. It does not upgrade the conditional Ising comparison to a theorem of the original model.

## 1. Frozen identity, independence, and complete reading

The reviewed file is [work/walk-obstacle-variance.md][WOV]. The byte identity was independently computed before reading and rechecked after completing this report:

| Object | Exact identity |
|---|---|
| Mathematical freeze | 25,873 bytes / 416 LF |
| Git blob | `5ae6dec49b147cf1462049ae1af03a7268737484` |
| SHA256 | `f329d06d7ae627ea5ffde1813741e2a441b5ac7c79343559716dbe60abe09e27` |
| Direct source checkpoint | `70b71b85b207307ffb5df0e468de5aba52c4839e`, the published NCO22 checkpoint |
| Author and mathematical developer | `/root/native_route` |
| Additional mathematical developer | `/root`, who supplied the fractional-moment/Minkowski proof |

I personally read every line of the frozen manuscript in contiguous ranges 1–145, 146–290, and 291–416, including all proofs, qualifications, source statements, and the bibliography. I independently reconstructed every numbered formula WOV1–31 and the unnumbered steps needed between them. The resulting mathematical checks are recorded below. This was not a check of titles, abstracts, selected displays, numerical experiments, or status labels.

I had not read this manuscript, either walk development scratch, or the parent's Minkowski proof before this frozen-review assignment. I did not suggest, derive for its authors, or edit any part of this manuscript. Before the assignment, I independently studied the different original-Ising deletion-response problem in NCO29. My closing messages included an elementary two-endpoint capacity check overlapping with WOV30–31. The parent explicitly confirmed that those messages were neither used in this frozen manuscript nor sent to its author, and that the author had already produced the freeze when those receipts arrived. Independently reaching an overlapping consequence of the common NCO source is disclosed here; it was not a contribution to this manuscript's development.

My earlier batch22 integration read of NCO and its report was editorial integration, not a vote for NCO or this manuscript. The parent and author are contributors to WOV and cannot supply its independent vote. The author's future full reading of this report will constitute acceptance, not a second vote. No subagent was used for this review.

## 2. Direct source and primary-source depth

### 2.1 Complete operative source

I personally read the entire published [native-capacity-next.md][NCO], including every displayed proof and qualification, at the following exact identity:

| Source | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| NCO, `work/native-capacity-next.md` | 37,756 / 462 | `bf5f42cc22f1237ab6aac4946ca192d583b8768f` | `ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a` |

The complete reading was already performed for batch22 integration and was repeated in this continuation in ranges 1–160, 161–234, 235–365, and 366–462. The identity matched the published direct source. In particular I checked the actual marked source law, the ordinary positive-charge capacity, the retained original free-domain variance, the finite Poisson construction NCO23–27, the construction of the infinite obstacle marginal, the deterministic-domain/original-law limit order, NCO28–32, and the revised scope of the straight-segment example.

The walk theorem uses NCO's constructed obstacle marginal, not its completion-test optimizer. The conditional Ising consequence uses the exact original-law comparison and the already retained source, containment, infrared and capacity-to-fourth-deficit interfaces stated there. I reconstructed the displayed finite obstacle calculation and the algebra of the capacity transfer. I did not recursively audit every source cited by NCO. Its NSR, current-component passage, GKS, infrared, and fourth-deficit ancestors retain their documented adopted scope; their appearance in a fully read operative source is not a claim that I newly read or independently proved their entire ancestral chain.

### 2.2 Necessary external convention check

I directly opened the fixed primary [Sznitman, arXiv:0704.2560v3][RI]. The actual read scope was the introductory model and avoidance statements; Section 1 definitions (1.3)–(1.9); the normalization discussion in Remark 1.4; and all of Proposition 1.5 with its proof, including (1.61)–(1.64). The paper uses discrete-time occupation counts. An embedded walk visit lasts on average \(1/6\) in WOV's time convention, so \(g_{\mathrm{disc}}=6g\), its variational capacity is \(\operatorname{cap}_g/6\), and matching its avoidance exponent requires level \(6u\). This agrees with WOV4 and NCO.

I did not completely read the trajectory-space construction in Theorem 1.1, the proof of Proposition 1.3, or the later percolation proofs. None is needed for the elementary marginal construction actually adopted here. I did not import an external annealed-lifetime, range-capacity moment, or Gaussian-source theorem. The additional walk estimates are proved directly in WOV and independently reconstructed below. This review does not claim priority over the random-walk literature or over concurrent units.

## 3. Model and capacity: WOV1–5

The source is exactly
\[
w_R(x)=\exp[-|x|^2/(2R^2)],\qquad x\in\mathbb Z^3,\quad R\ge1\text{ real}.
\]
It is positive and belongs to both \(\ell^1\) and \(\ell^2\) at every such fixed scale. No cutoff, source normalization, boundary trace, or replacement source occurs in the definitions or later limiting steps.

The generator \(\Delta f(x)=\sum_{y\sim x}(f(y)-f(x))\) has six outgoing jumps, each at rate one. This fixes all of the following simultaneously: the Fourier exponent \(2t\sum_j(1-\cos k_j)\), total mean-square displacement \(6t\), first holding-time mean \(1/6\), and the ambient diagonal six in every killed operator. An induced free Ising domain does not change that walk convention.

For finite nonempty \(A\), the probability simplex is compact. The Green quadratic form is continuous and strictly positive on nonzero charges, as separately verified in Section 4 below. Thus the capacity definition in WOV3 has a finite positive minimum. The zero value for the empty set is stipulated separately; no argument divides by an empty-set energy.

For arbitrary deterministic \(D\subset\mathbb Z^3\), the killed kernel is a nonnegative symmetric kernel and satisfies \(g_D\le g\) entrywise. These properties follow first in finite domains and then by killed-path exhaustion. A starting point outside \(D\) has lifetime zero, giving an identically zero row and column. In a finite induced domain, the inverse is \( (6I-\operatorname{Adj}_D)^{-1}\), including the exit rates. It is not the inverse of a free/Neumann graph Laplacian with its diagonal reduced to the retained degree.

NCO constructs the needed infinite obstacle marginal by finite avoidance probabilities and inclusion-exclusion. A single marginal at each \(u>0\) is enough: the review uses no process jointly indexed by \(u\), no independence of obstacle sites, and no percolation claim. The obstacle and the test walk are independent. These conventions establish WOV1–5 as well-defined inputs to the theorem.

## 4. Heat kernel, Green kernel, and capacity bounds: WOV8–12

### 4.1 On-diagonal and off-diagonal heat bounds

Fourier inversion for the independent coordinate differences of two rate-one Poisson variables gives the displayed Fourier representation. Taking the absolute value bounds every \(p_t(x)\) by \(p_t(0)\). The inequality \(1-\cos k\ge c k^2\) on the compact Fourier interval and three one-dimensional integrals then give
\[
p_t(x)\le p_t(0)\le C(1+t)^{-3/2}.
\]
For \(0\le t\le1\), the probability bound by one closes the uniform estimate. There is no discrete-time parity obstruction because time is continuous.

Here is a direct check of the tail step. For one coordinate \(Y_s\),
\[
E e^{\theta Y_s}=e^{2s(\cosh\theta-1)},\qquad
\cosh\theta-1\le C_0\theta^2\quad(0\le\theta\le1).
\]
If \(z\le4C_0s\), choosing \(\theta=z/(4C_0s)\) yields an exponent at most \(-z^2/(8C_0s)\). If \(z>4C_0s\), choosing \(\theta=1\) yields at most \(-z/2\). Apply the same argument to \(-Y_s\) and take a union bound over the three coordinates, one of which has magnitude at least \(r/\sqrt3\). This proves the stated bound with exponent \(-c\min\{r,r^2/s\}\).

In the semigroup decomposition at time \(t/2\), the sets \(\{|y|\ge|x|/2\}\) and \(\{|x-y|\ge|x|/2\}\) cover the summation. On each part the unrestricted factor is at most \(C(1+t)^{-3/2}\), and the other factor is summed using the just-proved tail. This gives WOV9. It does not assume a pointwise Gaussian heat-kernel estimate at ballistic displacements.

### 4.2 Integrating and lower bounding the Green kernel

For \(r=|x|\ge1\), integrate WOV9 over \(0<t\le r\); the result is at most \(Ce^{-cr}\), because \(\int_0^\infty(1+t)^{-3/2}dt<\infty\). On \(t>r\), bound the integral by
\[
C\int_0^\infty t^{-3/2}e^{-cr^2/t}\,dt=C'/r.
\]
The diagonal is finite by WOV8. This proves the upper part of WOV10, including bounded lattice distances.

The Poisson lower argument is also uniform. For large \(t\) and \(|z|\le\sqrt t\), choose \(c\sqrt t\) integer pairs \(n,n+z\) in a fixed central window about \(t\). Stirling's inequalities lower bound each Poisson probability by \(c t^{-1/2}\), so the sum of the products is at least \(ct^{-1/2}\). The remaining compact \(t\)-interval is handled by finitely many possible \(z\) and strictly positive continuous Poisson probabilities. For \(L=1+|x|_\infty\), every coordinate satisfies this condition when \(L^2\le t\le2L^2\). Independence gives \(p_t(x)\ge ct^{-3/2}\) on that entire interval, whose integral is at least \(c/L\). This proves the lower half of WOV10 with constants independent of the site.

The assertions \(0<g_0<\infty\), \(g_0\ge1/6\), and \(g(x)\le g_0\) now follow respectively from these bounds, the initial holding time, and the integrated Fourier absolute-value bound. On a finite set, the Green quadratic form of a nonzero signed charge has Fourier integrand
\[
\frac{|\sum_x b_xe^{ik\cdot x}|^2}{2\sum_j(1-\cos k_j)}.
\]
The reciprocal denominator is integrable in dimension three. The numerator of a nonzero trigonometric polynomial is positive on a set of positive measure. This proves strict positivity, not merely semidefiniteness, on every finite charge space.

For WOV11, a unit point charge has energy \(g_0\), so the infimum over all probability charges is no larger and the capacity is at least \(1/g_0\). Conversely each pair in \(A\) has distance at most its diameter. WOV10 lower bounds every probability-charge energy by \(c/(1+\operatorname{diam}A)\), giving the stated upper capacity bound. The inequality directions are correct. Monotonicity under set inclusion follows from enlarging the trial class. Only nonnegative probability charges are used for these conclusions.

### 4.3 The fractional moment and its two dimensional restrictions

Fix \(q=5/2\) once. For \(t\ge1\), the inner ball calculation is
\[
\sum_{|x|\le\sqrt t}p_t(x)g(x)^q
\le Ct^{-3/2}\sum_{n\le\sqrt t}C(1+n)^{2-q}
\le C_qt^{-q/2}.
\]
The final exponent uses \(q<3\). Outside the ball, \(g(x)^q\le C_qt^{-q/2}\), and the probability mass is at most one. For \(t\le1\), \(g_0^q\) supplies the bound. Taking \(q\)-th roots proves all of WOV12. This is a one-increment distribution estimate. It entails no independence assumption about two different time differences, and none is later needed.

## 5. Occupation energy and annealed lifetime: WOV13–16

At every fixed \(t>0\), the range \(A_t\) is nonempty and finite almost surely because the jump number is Poisson with mean \(6t\). Its normalized occupation measure is a permitted probability charge. The occupation quadratic energy is \(I_t/t^2\), so the variational direction is
\[
\operatorname{cap}_g(A_t)\ge t^2/I_t.
\]
The integral \(I_t\) is positive and at most \(g_0t^2\). A range vertex that happens to receive zero occupation time does not invalidate a trial charge supported in the range. A prescribed positive time is a jump time with probability zero in any case.

For \(s\ge r\), stationarity of increments gives \(X_s-X_r\) the law of \(X_{s-r}\); for \(s<r\), symmetry gives the same Green distribution. The double-integral Minkowski inequality therefore yields
\[
\begin{split}
\|I_t\|_q
&\le\int_0^t\int_0^t\|g(X_s-X_r)\|_q\,ds\,dr\\
&\le2C_q\int_0^t(t-v)(1+v)^{-1/2}\,dv.
\end{split}
\]
For \(t\ge1\) the last expression is at most \(C_qt^{3/2}\). For \(t\le1\), the stronger direct bound \(C_qt^2\) implies the same asserted estimate. Thus WOV14 is valid for every \(t>0\). The diagonal \(s=r\) has zero area; boundedness by \(g_0\) makes all the relevant integrals well-defined in \(L^q\). No product of different increments is factorized.

For \(z>0\), \(\sup z^qe^{-z}=(q/e)^q\). Since capacity is bounded below by the trial value, the exponential inequality has the required direction:
\[
E e^{-u\operatorname{cap}_g(A_t)}
\le E e^{-ut^2/I_t}
\le C_qu^{-q}t^{-2q}E I_t^q
\le C_q(u\sqrt t)^{-q}.
\]
Combining with the probability bound by one gives WOV15. The bound on \(\|I_t\|_q\) is raised to the \(q\)-th power; there is no missing power of \(t\) or interchange of \(E I_t\) with \(E I_t^q\).

Finally,
\[
\int_0^\infty\min\{1,C_q(u\sqrt t)^{-q}\}\,dt
=u^{-2}\int_0^\infty\min\{1,C_qv^{-q/2}\}\,dv<\infty.
\]
The last integral is finite exactly because \(q>2\). For example splitting at \(v=C_q^{2/q}\) bounds it by a fixed multiple of \(C_q^{2/q}q/(q-2)\). Thus WOV16 is \(Cu^{-2}\) for all \(u>0\). The \(q<3\) constraint arose earlier at the local Green moment, and the \(q>2\) constraint arises here at infinite lifetime. With \(q=5/2\), both constants are fixed; no exponent is varied with \(u\), \(R\), or \(\alpha\).

This is the central new quantitative proof. It is an annealed test-walk estimate under the stated obstacle marginal. It uses no Ising correlation domination, FK comparison, source reweighting, or range-capacity theorem from an unexamined source.

## 6. Full-source upper bound: WOV17–20 and WOV6

Condition first on the independent complete test-walk path up to fixed \(t>0\). Survival in \(D^u\) is precisely the event that its finite range avoids the obstacle. This includes the starting point and handles a deleted starting site correctly. The avoidance probability is WOV4. Therefore
\[
\mathcal K_u(x,y)=\int_0^\infty E_x[1_{\{X_t=y\}}
e^{-u\operatorname{cap}_g(A_t)}]dt
\]
is exactly the averaged killed Green kernel. Nonnegative Tonelli justifies this equality, the row sum, and the source-weighted time integral in WOV17. It does not pass a random-domain covariance through convergence of merely local obstacle laws.

The row sum is independent of \(x\) and equals the lifetime integral in WOV16. Every killed Green kernel is symmetric; finite exhaustion preserves symmetry in infinite domains, and averaging preserves it again. Consequently, for finitely supported real \(f\),
\[
|f^{\mathsf T}\mathcal K_uf|
\le\tfrac12\sum_{x,y}(f_x^2+f_y^2)\mathcal K_u(x,y)
\le Cu^{-2}\|f\|_2^2.
\]
This validates WOV18 as a genuine ordinary quadratic-form bound, with off-diagonal source contributions controlled. It is stronger than a diagonal or trace estimate. It is not an OS stress Gram estimate, and no Ising covariance is present in that inequality.

Apply this inequality to the increasing nonnegative finite restrictions of \(w_R\). Their kernel quadratic forms increase to the full form; their squared norms increase to the full squared norm. The Gaussian lattice sums are comparable to \(R^3\), uniformly for real \(R\ge1\). One-dimensional integral comparisons or fixed-width shell bounds give the upper bounds, while a cube of side proportional to \(R\) gives the lower bound. This proves WOV19 and
\[
\mathcal W_R(u)\le CR^3u^{-2}.
\]
There is no need to normalize, truncate permanently, or replace the full Gaussian.

For the complementary scale, the full walk semigroup is an \(\ell^2\) contraction. Positivity and WOV8 also bound its quadratic form by \(\|p_t\|_\infty\|w_R\|_1^2\). Thus
\[
w_R^{\mathsf T}P_tw_R\le C\min\{R^3,R^6(1+t)^{-3/2}\}.
\]
Integrating up to \(R^2\) gives \(CR^5\). Integrating the second term from \(R^2\) to infinity gives at most another \(CR^5\). Removal of killing increases the kernel entrywise, proving WOV20.

The corresponding unobstructed lower bound also checks out: restrict both endpoints to the Euclidean ball of radius \(R\). Each weight is at least \(e^{-1/2}\), the number of sites is at least \(cR^3\), and WOV10 gives \(g(x-y)\ge c/R\) on those pairs. Hence \(w_R^{\mathsf T}gw_R\ge cR^5\), for every real \(R\ge1\).

Taking the minimum of the two upper bounds and substituting \(u=\alpha/R\) proves exactly
\[
\mathcal W_R(\alpha/R)\le CR^5\min\{1,\alpha^{-2}\}
\]
for all real \(R\ge1\) and all \(\alpha>0\). The proof is valid even when \(\alpha>R\); it is not a statement confined to a fixed macroscopic intensity.

## 7. Matching lower bound and microscopic qualification: WOV7, WOV21–23

For the asserted lower-bound range \(0<\alpha\le R\), set
\[
L=R/\max\{1,\alpha\},\qquad u=\alpha/R.
\]
Both \(1\le L\le R\) and \(uL\le1\) are essential and valid. Fix \(\varepsilon=1/48\) and \(T=2\varepsilon L^2\). The process \(|X_s-x|^2\) is a nonnegative submartingale with expectation \(6s\). Its maximal inequality gives
\[
P_x(\sup_{s\le T}|X_s-x|>L)
\le6T/L^2=12\varepsilon=1/4.
\]
Thus the event of remaining in that ball up to \(T\) has probability at least \(3/4\), uniformly in all the parameters.

If \(|x|\le R\), then for every \(t\in[\varepsilon L^2,2\varepsilon L^2]\) on this event, the endpoint lies in the ball of radius \(2R\); its Gaussian weight is at least \(e^{-2}\). The entire range has diameter at most \(2L\), and its capacity is at most \(C(1+2L)\le3CL\). Hence the avoidance weight is at least \(e^{-3C}\). The initial Gaussian weight is at least \(e^{-1/2}\).

Restricting WOV17 to these starting sites, this time interval, and this event gives
\[
\mathcal W_R(\alpha/R)\ge cR^3 L^2
=cR^5\min\{1,\alpha^{-2}\}.
\]
The event is allowed to depend on the walk after the particular integration time \(t\le T\): it is only a positive lower-bound restriction on the same path space. No independence of that event from the endpoint or the capacity is required. This closes the whole lower proof WOV7, including \(R=1\), \(\alpha=1\), \(\alpha=R\), and arbitrary noninteger scales.

For all \(u>0\), capacity of a nonempty range is at least \(1/g_0\), so
\[
e^{-u\operatorname{cap}_g(A_t)}
\le e^{-u/(2g_0)}e^{-(u/2)\operatorname{cap}_g(A_t)}.
\]
Applying the upper source bound at \(u/2\) yields WOV22; the resulting factor four is absorbed in its constant. Conversely no jump before \(t\) has probability \(e^{-6t}\), the range is the starting singleton, and both source factors equal \(w_R(x)\). Integration produces the exact factor \(1/6\) in WOV23:
\[
\mathcal W_R(u)\ge\tfrac16e^{-u/g_0}\sum_xw_R(x)^2.
\]
These arguments verify the normalization and the exponential qualification independently. At fixed \(R\), the WOV22 upper bound decays exponentially when \(\alpha\to\infty\). Therefore a universal polynomial lower bound cannot hold throughout the whole region \(\alpha>R\). The manuscript makes neither a sharp microscopic asymptotic claim nor a claim that the lower bound fails immediately for every individual \(\alpha>R\).

## 8. Original-Ising normalization and conditional transfer: WOV24–29

WOV24 retains the actual zero-field nearest-neighbor free Ising state at the original \(\beta_c\), with the same unit couplings on every retained bond. Its domain covariance is defined by free exhaustion and extended by zero at deleted sites. This is distinct from the killed walk kernel. All sources are the original \(w_R\) restricted by the domain itself.

For the lower source normalization, put \(z=x-y\). The exact Gaussian product identity is
\[
w_R(x)w_R(x-z)
=e^{-|z|^2/(4R^2)}e^{-|x-z/2|^2/R^2}.
\]
At any shift, a cube of radius \(R\ge1\) contains at least \(cR^3\) lattice points; on that cube the last Gaussian is at least \(e^{-3}\). Nonnegative summation therefore proves
\[
V_R\ge cR^3\sum_zG(z)e^{-|z|^2/(4R^2)}
\ge cR^3\lambda_R.
\]
The second Gaussian is wider than the one defining \(\lambda_R\), so the last comparison has the correct direction. WOV25 is unconditional and uniform in real \(R\); it does not itself imply \(\lambda_R\ge aR^2\).

The three hypotheses in Section 5 are separate additional assumptions. The amplitude lower bound holds for every sufficiently large real \(R\). For each permitted fixed \(\alpha\), WOV26 supplies one finite \(C_*(\alpha)\) valid for all real \(R\ge R_0(\alpha)\). The unbounded set \(\mathcal J\subset[1,\infty)\) and WOV27 guarantee arbitrarily large permitted \(\alpha\) with \(C_*(\alpha)/\alpha^2\) arbitrarily small. They do not imply a uniform comparison in \(\alpha\) or a pointwise ordering of kernels.

Combining WOV6, WOV25 and the displayed amplitude assumption gives, at each such fixed \(\alpha\),
\[
\mathcal A_R(\alpha/R)
\le \frac{C}{a}\frac{C_*(\alpha)}{\alpha^2}.
\]
This is WOV28. The constant \(C\) is independent of \(\alpha,R\). Use the liminf condition to choose one \(\alpha\) making the right-hand side, for example, at most \(1/2\); only after that choice take \(R\) beyond the corresponding threshold and the amplitude threshold. This yields a fixed \(\theta<1\) for all sufficiently large real \(R\), exactly as required by NCO29. No substitution \(\alpha=\alpha_R\), exchange of limits, or uniformity of \(R_0(\alpha)\) is assumed. A factor \(O(\alpha^\gamma)\), \(\gamma<2\), indeed suffices. WOV27 is sufficient and is not proved necessary.

For the native conclusion, the law is the original ordered pair prior \(w_R(a)w_R(b)G(a-b)/V_R\), followed by its original sourced current. The component is the complete marked odd-edge component. A diagonal source pair retains its mark and can have a nontrivial odd component; it is not replaced by an automatically singleton record. WOV29 introduces no obstacle bias into this source/current law.

The transfer from NCO is algebraically correct. NCO7 and the fixed contraction give a \(g\)-capacity quantile of order \(R\) by NCO30. The actual bulk infrared upper bound gives the positive-charge capacity comparison NCO31. Intersect with the existing original-law containment event in \(Q_{MR}\), choosing fixed \(M\) large enough. NCO32 then gives a capacity level \(c(\alpha,\theta)\lambda_R/R^2\) on an event of fixed positive probability. The amplitude assumption makes this a positive constant \(b\), proving precisely WOV29 under the three assumptions.

The positive capacity mean would give a fourth-deficit floor through the explicitly retained NCO/NSR inequality \(E c_R(S)\le2\delta_R-\delta_R^2\le2\delta_R\), with the retained moment bounds needed to exclude a Gaussian limit. This remains a conditional implication. Neither the amplitude bound nor WOV26 is supplied by the new walk theorem, and neither the full-mesh field limit nor conformal/OS properties follow from it.

## 9. Endpoint certificate and the precise remaining gap: WOV30–31

For deterministic \(D\), GKS and free exhaustion give the actual-model entrywise inequality
\[
0\le G_D^{\mathrm f}(x,y)\le G(x-y)1_{\{x,y\in D\}}.
\]
After averaging the common obstacle marginal and retaining the full source-pair weights, this proves WOV30. No arbitrary-domain Gaussian comparison is used here.

For distinct endpoints, the energy of the two-point probability charge with mass \(v\) is
\[
g_0[v^2+(1-v)^2]+2g(x-y)v(1-v).
\]
The spectral expression gives \(g_0-g(x-y)>0\) for distinct lattice sites. Hence the minimum occurs at \(v=1/2\), with value \((g_0+g(x-y))/2\). For a repeated endpoint the charge is a singleton, and the same numerical expression yields \(1/g_0\). Thus the formula and bounds for the pair capacity include all physical diagonal source pairs.

The pair weights in WOV30 are nonnegative and normalized by the actual \(V_R\) to total mass one. Applying the two capacity bounds proves
\[
e^{-2u/g_0}\le\mathcal P_R(u)\le e^{-u/g_0}.
\]
At each fixed \(\alpha>0\), both bounds tend to one when \(u=\alpha/R\) and real \(R\to\infty\), proving WOV31 without an amplitude or exponent premise.

This calculation concerns the available upper certificate \(\mathcal P_R\). From \(\mathcal A_R\le\mathcal P_R\) and \(\mathcal P_R\to1\), there is no lower bound forcing \(\mathcal A_R\to1\). The manuscript preserves this direction explicitly. The missing comparison must account for the response of correlations between retained endpoints to deletion elsewhere in the domain.

The straight-segment calculation in the revised NCO rules out a uniform entrywise killed-Green comparison only. The same segments admit the displayed uniform ordinary quadratic-form comparison. WOV correctly refrains from using that example to reject WOV26, a general PSD comparison, or an averaged same-source variance comparison.

## 10. Completeness, verdict, and adoption boundary

| Numbered scope | Result of the independent reconstruction |
|---|---|
| WOV1–5 | Definitions, source, rate, positive-charge capacity, obstacle marginal and killed-domain conventions are consistent. |
| WOV6 | Unconditional upper bound for every real \(R\ge1\) and every \(\alpha>0\), from WOV19 and WOV20. |
| WOV7 | Matching unconditional lower bound on exactly \(R\ge1, 0<\alpha\le R\), with both original Gaussian endpoints. |
| WOV8–12 | Direct heat/Green bounds, finite strict positivity, capacity inequalities and the fixed \(q=5/2\) moment all hold. |
| WOV13–16 | Occupation trial, integral Minkowski, exponential estimate and \(Cu^{-2}\) lifetime are valid without increment independence. |
| WOV17–20 | Exact annealed path representation, symmetric row-sum bound, ordinary quadratic-form bound and full-source/unobstructed scales are valid. |
| WOV21–23 | Maximal-event lower proof and both large-intensity exponential qualifications have the correct constants and domains. |
| WOV24–25 | Original Ising source retained; the lower normalization is proved without the separate amplitude assumption. |
| WOV26–29 | Correct sufficient conditional interface; WOV26 and the amplitude premise remain unpaid. The fixed-\(\alpha\), then real-\(R\) order is essential. |
| WOV30–31 | Correct original-model upper certificate; its limit to one does not lower bound the actual annealed variance. |

There are **no requested mathematical changes** and no unresolved tool-read failure. All 416 LF of the frozen main text and all 462 LF of its exact direct operative source were personally read. The necessary primary convention check was made at the bounded scope recorded above. The report's own text was then read back in full, and the main/source identities were rechecked unchanged. Only this review file was created by this review task; the main manuscript, source manuscript, previous reports, navigation, peers, remote repository, and Forum were not edited.

The **PASS** binds only the 25,873-byte mathematical freeze identified in Section 1. It establishes the analytic walk benchmark and the explicitly conditional Ising/native implications stated in the manuscript. It does not prove NCO29 for the actual original Ising model, WOV26, a positive Coulomb-amplitude lower bound, any unconditional native-capacity floor, SF16/CS33, or the original non-Gaussian conformal scaling-limit target. Those limitations are part of this verdict, not optional qualifications to remove during publication.

The author must read this entire report and expressly accept its model, source, normalization, parameter-domain, limit-order, conditionality and adoption boundaries before the parent performs publication integration. That acceptance does not add an independent vote. Reversible publication-status statements may subsequently identify this precise reviewed freeze; any mathematical alteration would require a new frozen identity and an appropriate rereview.

[WOV]: ../work/walk-obstacle-variance.md
[NCO]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md
[RI]: https://arxiv.org/html/0704.2560v3
