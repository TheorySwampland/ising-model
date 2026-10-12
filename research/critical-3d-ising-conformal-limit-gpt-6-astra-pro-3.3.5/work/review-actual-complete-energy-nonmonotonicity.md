# Independent nonauthor review of AN: actual complete fourth-energy nonmonotonicity

2026-10-12 UTC. Reviewer: `/root/review_source_defect`, acting as a separate nonauthor of this AN manuscript. The derivation author identified by the frozen body and freeze record is `/root/review_sixth_curvature`. That agent's earlier role as an independent reviewer of Z supplies no AN review vote. Root's task direction and separate reception likewise supply no additional vote in this review. I did not participate in the AN derivation or edit its frozen body.

## 1. Decision and exact object

**PASS: one complete independent nonauthor review of the frozen AN object below. No mandatory mathematical correction remains.** I read all AN1–AN18 and every unnumbered paragraph and independently recalculated the posterior identification, all error constants, the scalar generator polynomials, and the explicit strict inequality. This decision is for the complete expected tensor energy under the actual observation law, with the limited all-time conclusion stated in AN. It is not a proof or disproof of the original three-dimensional scaling-limit target, a fixed-small-time relative upper, or its cumulative sufficient condition.

| Object | Exact identity read |
| --- | --- |
| Frozen body | `/workspace/scratch/d781838df207/actual_tensor_research/actual-complete-energy-nonmonotonicity.md` |
| Body SHA-256 | `f3fc2ccc6275f476eaf32e71f33d07296c30663e960c8ff05ba175b77b2ae844` |
| Body size | 12,703 bytes; 328 LF |
| Author freeze | `/workspace/scratch/d781838df207/actual_tensor_research/actual-complete-energy-nonmonotonicity-freeze.md` |
| Freeze SHA-256 | `e0666b8edf1d99a91d28eaf81c9c7d54ba26da1d1b7ab423a0f28bc605665825` |
| Freeze size and stated time | 692 bytes; 12 LF; `2026-10-12T07:06:55.409802+00:00` |

There is one nonblocking notation point: the final initial-energy display uses `s_1` without defining that symbol inside AN. The established PM1 convention is \(s_1=\sqrt{q_1}\sigma_1\). Its intended meaning is also forced by the displayed factor \(q_1^{3/2}\). The initial-energy conclusion can be verified directly from AN1 without that symbol: its 111 contribution is \(q_1^3[2(1+\varepsilon r)]^2=4/\lambda\). Thus no unstated mathematical assumption or substantive correction is needed. A later transcription may define the weighted spin explicitly for editorial clarity.

## 2. Read scope, inputs, and independence boundary

For this review I read the complete frozen AN body and its complete freeze record, and re-read `/workspace/scratch/d781838df207/ising-model/AGENTS.md`. I did not read AGENTS2. I made no repository edit, no edit of another unit, no frozen-body edit, and no external write. Only this designated scratch review is authored by me.

For exact comparison with the existing research target and notation, I additionally read the own-unit file `work/posterior-martingale-budget.md` at local lines 1–180 and 427–552, under `/workspace/scratch/d781838df207/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/`. The first range contains the actual experiment, weighted spin definition, likelihood denominator, and innovations; the second is the complete unchanged-source energy-flow and initial-slope section PM25–PM30. The initial `rg` results were navigation only; the cited ranges were then read as continuous text. This is a target/notation check, not a new PM proof vote or a renewed audit of every PM ancestor.

The AN proof does not require SD, AM, Z, MT, a replica limit, random-current positivity, DSS, positive-field coupling monotonicity, or the old AO/PM single-entry obstruction. I did not substitute an old counterexample for the present complete-tensor proof. Elementary finite Bayes conditioning, the cumulant partition identity, conditional Cauchy–Schwarz, the law of conditional variance, bounded innovations/Itô calculus, and Dynkin's integral formula are the mathematical inputs. Their uses below are checked directly in this two-spin experiment. No critical-lattice estimate is inherited or asserted.

I ran no mathematical program, quadrature, simulation, symbolic algebra, or numerical optimization for this review. Polynomial differentiation and the strict numerical bounds below were checked analytically. Shell operations were limited to reading, search/navigation, identity/size checks, and writing this review. AN's paragraph about the author's earlier 40-sample quadrature search is an author provenance disclosure; I did not inspect or rerun that unused historical search, and it supplies no evidence for the proof or this PASS. The stated negative search is not promoted into a monotonicity theorem. This review makes no publication or remote-receipt claim.

## 3. AN1–AN5: complete energy, rates, and the actual posterior

The pair law \(\frac14(1+r\sigma_1\sigma_2)\), \(0<r<1\), is precisely the zero-field two-spin Ising law with finite ferromagnetic coupling \(J=\operatorname{arctanh}r\). Both marginal means are zero and the cross covariance is \(r\). Thus for the unchanged source \(X_\varepsilon=\sigma_1+\varepsilon\sigma_2\),

\[
F_1=1+\varepsilon r,\qquad F_2=r+\varepsilon,
\qquad F_1-F_2=(1-r)(1-\varepsilon)\ge0.
\]

For \(0<\varepsilon\le1\), the claimed maximum is \(\lambda=F_1\). The rates \(q_1=\lambda^{-1}\), \(q_2=\varepsilon\lambda^{-1}\) are strictly positive, at most one, and satisfy AN4 exactly. In particular, this is the specified algebraic normalization \(q=w/\max F\), rather than independently chosen rates for a different source. The optional operator statement is also valid: for \(A=\sqrt QG\sqrt Q\ge0\), the positive test vector \(v_i=w_i/\sqrt{q_i}\) satisfies \((Av)_i/v_i=q_iF_i/w_i\le1\). The weighted row bound and symmetry give \(\|A\|_{\rm op}\le1\). That fact is not used to establish the energy increase.

AN1 is exactly \(E\sum_{ijk}|\kappa_4(X_\varepsilon,s_i,s_j,s_k\mid Y)|^2\) with \(s_i=\sqrt{q_i}\sigma_i\). There are \(2^3=8\) ordered observer triples; repeated occurrences are included. The source is kept as \(X_\varepsilon\) throughout each fixed experiment, with no conditional source replacement.

From the actual channel \(Y_i=\sqrt{tq_i}\sigma_i+Z_i\), the posterior mass is proportional to

\[
\tfrac14(1+r\sigma_1\sigma_2)
\exp\!\left\{\sum_i\sqrt{tq_i}\,Y_i\sigma_i
-\tfrac t2(q_1+q_2)\right\}.
\]

The final term is spin-independent and cancels in the normalizer. The posterior field is therefore exactly \(h_i=\sqrt{tq_i}Y_i\), averaged over the original spin pair and independent Gaussian noises. Setting \(t=u/q_2\) gives \(tq_2=u\) and \(tq_1=u/\varepsilon\). This is a time choice within the same experiment; it changes neither the likelihood nor the output averaging.

## 4. AN6–AN8: strong-coordinate uncertainty and all seven other entries

The law of conditional variance gives

\[
E\operatorname{Var}(\sigma_1\mid Y_1,Y_2)
\le E\operatorname{Var}(\sigma_1\mid Y_1).
\]

For the unbiased first marginal at channel strength \(v=u/\varepsilon\), its output density is \((p_++p_-)/2\). The posterior variance is \(4p_+p_-/(p_++p_-)^2\), which gives the factor \(2\) in AN6's integral. The inequality \(2ab/(a+b)\le\sqrt{ab}\) and the Gaussian affinity calculation give

\[
2\int\frac{p_+p_-}{p_++p_-}
\le\int\sqrt{p_+p_-}
=e^{-v/2}.
\]

Thus \(\delta_\varepsilon(u)\le e^{-u/(2\varepsilon)}\) is an upper bound for the actual two-coordinate conditional variance, not just for a substituted one-coordinate posterior.

For AN7, center one specified occurrence of \(\sigma_1\) in the joint fourth cumulant. Translation invariance of an order-four joint cumulant permits this even with repeated arguments. In each partition-product term, the block containing that centered occurrence contributes at most \(E[|\sigma_1-E(\sigma_1\mid Y)|\mid Y]\le\sqrt{D(Y)}\), multiplied by the sup norms of its remaining factors. All spin factors have norm one and the single source factor has norm at most two, regardless of which block contains it. The absolute partition coefficient total is

\[
S(4,1)0!+S(4,2)1!+S(4,3)2!+S(4,4)3!
=1+7+12+6=26.
\]

Consequently the bound is \(52\sqrt{D(Y)}\), including coincident observer indices and the case where the source itself depends on \(\sigma_1\). Squaring and summing seven weighted entries, using \(q_i\le1\), gives \(7\cdot52^2\delta=18928\delta\). This is a valid full sum bound; none of those seven entries is discarded as zero or silently excluded.

## 5. AN9–AN13: the 222 entry and its biased actual-channel limit

For a single spin with mean \(m\), its fourth cumulant is

\[
g(m)=-2+8m^2-6m^4.
\]

Writing \(x=m^2\in[0,1]\) verifies \(|g|\le2\). Differentiating gives \(g'(m)=16m-24m^3\); checking its interior stationary points and endpoints verifies \(|g'|\le8\). Thus \(f=g^2\) has Lipschitz constant at most \(32\). These bounds hold for every possible conditional magnetization, including limits at the endpoints.

Conditional on \((\sigma_1,Y_2)\), \(Y_1\) supplies no additional information about \(\sigma_2\). With the manuscript's \(N=E[\sigma_2\mid\sigma_1,Y_2]\) and \(M=E[\sigma_2\mid Y_1,Y_2]\), the tower identity is therefore \(M=E[N\mid Y_1,Y_2]\). At fixed \(Y_2\), write \(N=a+b\sigma_1\); its two possible values lie in \([-1,1]\), so \(|b|\le1\). It follows directly that

\[
E[(M-N)^2\mid Y_1,Y_2]=b(Y_2)^2D(Y)\le D(Y).
\]

This proves AN9 without requiring any independence between the two posteriors.

For an arbitrary bounded variable \(A\) and a spin \(S\), let \(m=ES\), \(c=\operatorname{Cov}(A,S)\) under any fixed conditional law. The identities \(S^2=1\) and the cumulant formula give \(\kappa_3(A,S,S)=-2mc\). Differentiating this finite tilted expectation in the \(S\) field, using \(\partial m=1-m^2\) and \(\partial c=\kappa_3(A,S,S)\), gives

\[
\kappa_4(A,S,S,S)=-2(1-3m^2)c.
\]

Taking \(A=\sigma_1\), \(S=\sigma_2\) proves AN10 in the actual mixed-field posterior. Conditional Cauchy–Schwarz gives \(|c|\le\sqrt{D(Y)}\), and \(|1-3M^2|\le2\), hence \(|R|\le4\sqrt D\).

Linearity in the unchanged source gives the exact 222 entry \(\varepsilon g(M)+R\). Expanding its square, \(|g|\le2\) bounds the cross term by \(16\varepsilon^{-1}E\sqrt D\le16\varepsilon^{-1}\sqrt\delta\); the remaining square contributes at most \(16\varepsilon^{-2}\delta\). These are precisely AN11's two constants.

Given \(\sigma_1=+1\), the conditional prior on \(\sigma_2\) has mean \(r\), and its \(Y_2\)-posterior mean is \(\tanh(J+uS+\sqrt u Z)\) with the biased weights \(P(S=\pm1)=(1\pm r)/2\). This establishes the actual mixture in AN12. Given \(\sigma_1=-1\), reverse both the spin and Gaussian noise; the conditional posterior mean changes sign, and \(g^2\) is even. Hence both conditional expected squared cumulants agree and \(E g(N)^2=H_J(u)\) exactly. In particular the average is not a centered Gaussian-field average or an unbiased-spin average. AN9 and the Lipschitz bound then yield AN13 with constant \(32\sqrt\delta\).

## 6. AN14–AN15: complete normalization and limit

After division by \(\varepsilon^2q_2^3\), the 222 contribution has precisely the normalization used in AN11. The other seven entries add a nonnegative remainder bounded by

\[
\frac{18928\delta}{\varepsilon^2q_2^3}
=18928\lambda^3\varepsilon^{-5}\delta
\le151424\varepsilon^{-5}\delta,
\]

since \(\lambda\le2\). Combining this with AN11 and AN13, and substituting the variance bound from AN6, gives every term of AN14:

\[
(32+16\varepsilon^{-1})e^{-u/(4\varepsilon)}
+16\varepsilon^{-2}e^{-u/(2\varepsilon)}
+151424\varepsilon^{-5}e^{-u/(2\varepsilon)}.
\]

The power \(\varepsilon^{-5}\) correctly reflects the full source square \(\varepsilon^2\) and three rate factors \(q_2^3\). No missing weighted observer term has been normalized away. Each term tends to zero for fixed \(u>0\) as \(\varepsilon\downarrow0\), proving AN15. This is convergence of the full squared norm after an explicit error estimate; it is stronger than convergence of a selected component with no control of the rest. There is no infinite-volume passage or exchange of derivatives with limits in this argument.

## 7. AN16–AN17: actual biased filtering and both Dynkin steps

To verify the process used for AN12, couple its marginals by \(\widetilde H_u=uS+B_u\), where \(S\) has the biased prior and \(B\) is independent Brownian motion. Its posterior mean is \(M_u=\tanh(J+\widetilde H_u)\). In the observation filtration the innovation \(W_u=\widetilde H_u-\int_0^uM_v\,dv\) is a continuous martingale with quadratic variation \(u\), hence Brownian. Direct Itô differentiation gives

\[
dM_u=(1-M_u^2)(d\widetilde H_u-M_u\,du)
=(1-M_u^2)dW_u.
\]

This verifies the stated generator under the actual output measure, not under a fictitious drift-free field measure. The initial condition is \(M_0=r\), and all states lie in \([-1,1]\).

I recomputed \(f=g^2=4-32m^2+88m^4-96m^6+36m^8\). Its half second derivative is

\[
\tfrac12f''=-32+528m^2-1440m^4+1008m^6.
\]

Multiplication by \(1-2m^2+m^4\) gives the first AN16 polynomial exactly. Taking half of that polynomial's second derivative gives

\[
592-15168m^2+66240m^4-96768m^6+45360m^8.
\]

Multiplying once more by \(1-2m^2+m^4\) gives the second AN16 polynomial with coefficients

\[
(592,-16352,97168,-244416,305136,-187488,45360).
\]

Their absolute sum is \(896512\). At \(r^2=1/3\), \(g(r)=0\) and \(g'(r)=8r\), so \(f''(r)=2(8r)^2=128/3\). Therefore \(\mathscr Lf(r)=\frac12(2/3)^2(128/3)=256/27\), agreeing with AN16's evaluated slope.

The second Dynkin step is an actual integral remainder:

\[
H_J(u)=f(r)+u\mathscr Lf(r)
+\int_0^u(u-v)E[\mathscr L^2f(M_v)]\,dv.
\]

All functions involved are polynomials bounded on the compact state interval, so the martingale expectations and both integral steps are justified for every finite \(u\ge0\). The coefficient sum bounds \(\sup|\mathscr L^2f|\le896512\). Integrating \(u-v\) gives the factor \(u^2/2\) in AN17. No analytic Taylor radius, uncontrolled small-noise expansion, or unproved derivative continuity is required.

## 8. AN18 and AN3: strict finite arithmetic

For \(a=10^{-6}\), the lower bound at \(2a\) and upper bound at \(a\) give

\[
H_J(2a)-H_J(a)
\ge\frac{256}{27}a-\frac{896512}{2}(4a^2+a^2)
=7.24020148\ldots\times10^{-6}.
\]

The strict comparison to \(7.2\times10^{-6}\) can be verified rationally: after division by \(10^{-6}\), the excess over \(7.2\) is

\[
\frac{256}{27}-\frac{29504}{3125}
=\frac{3392}{84375}>0.
\]

Thus the two positive strengths in AN18 have a proved, finite positive difference. A positive derivative at zero is not being used as a substitute for this quantitative comparison.

For \(\varepsilon=10^{-10}\) and \(u_1=10^{-6}\), \(u_1/(4\varepsilon)=2500\) and \(u_1/(2\varepsilon)=5000\). The elementary strict bounds \(e>2\), \(2^{10}>10^3\) imply \(e^{-2500}<10^{-750}\), \(e^{-5000}<10^{-1500}\). The three prefactors in AN14 are respectively less than \(2\times10^{11}\), \(2\times10^{21}\), and \(2\times10^{55}\). Consequently

\[
\mathfrak D_\varepsilon(u_1)
<2\times10^{-739}+2\times10^{-1479}+2\times10^{-1445}
<10^{-100}.
\]

The same bound holds at \(u_2=2u_1\), since all exponentials decrease and the prefactors are unchanged. The complete energy comparison therefore yields

\[
\frac{\mathcal E_\varepsilon(u_2/q_2)-\mathcal E_\varepsilon(u_1/q_2)}
{\varepsilon^2q_2^3}
>7.2\times10^{-6}-2\times10^{-100}
>7\times10^{-6}.
\]

Both denominators are the same strictly positive number for this fixed model. Finally \(u_1/q_2=10^4\lambda\) and \(u_2/q_2=2\cdot10^4\lambda\). This proves AN3 for exactly the finite parameters in AN2. No limit-only existence claim, floating-point quadrature, or implicit choice of an unspecified sufficiently small \(\varepsilon\) is needed.

## 9. Initial normalization and the scope of the obstruction

As a direct check of the last unnumbered energy discussion, zero-field cumulants for the four observer types are

| Observer type | Multiplicity in AN1 | Unweighted source cumulant |
| --- | ---: | --- |
| 111 | 1 | \(-2(1+\varepsilon r)=-2\lambda\) |
| 112 | 3 | \(-2r(1+\varepsilon r)=-2r\lambda\) |
| 122 | 3 | \(-2r(r+\varepsilon)\) |
| 222 | 1 | \(-2(r+\varepsilon)\) |

These follow from \(\kappa_4(\sigma_1,\sigma_1,\sigma_1,\sigma_1)=-2\), \(\kappa_4(\sigma_1,\sigma_1,\sigma_1,\sigma_2)=-2r\), and \(\kappa_4(\sigma_1,\sigma_1,\sigma_2,\sigma_2)=-2r^2\), with occurrence labels understood. The weighted 111 square is \(4/\lambda\), so the claimed initial lower bound is correct. Every other observer type contains a factor \(q_2\), while the cumulants stay bounded as \(\varepsilon\downarrow0\); hence the initial complete energy tends to \(4\). This also establishes the initial statement independently of the undeclared weighted-spin notation mentioned in Section 1 of this review.

Since \(|g|\le2\), \(H_J(u)\le4\). AN14 then gives the stated upper bound \(\mathcal E_\varepsilon(u/q_2)\le\varepsilon^5\lambda^{-3}(4+\mathfrak D_\varepsilon(u))\). At fixed \(u_1,u_2>0\), their positive normalized difference remains bounded away from zero as \(\varepsilon\downarrow0\), while both energies have this order-\(\varepsilon^5\) upper scale. Their physical observation times are \(u_j\lambda/\varepsilon\), which diverge as \(\varepsilon^{-1}\). For the explicit model they are near ten thousand and twenty thousand, as stated.

The valid obstruction is therefore a failure of **general all-time nonincrease of the complete actual fourth-tensor energy** in the finite ferromagnetic class with the specified positive source and adapted rates. It does not show a large ratio to the initial energy, does not put the increase into a common small interval, and does not carry the geometry or full Gaussian source of the original critical cubic lattice. It neither refutes a fixed-positive-small-time relative upper nor proves or disproves the PM cumulative sufficient criterion. The initial nonpositive slope recorded in PM30 is entirely compatible with this late, small residual increase.

The stated mechanism is correctly qualified: in the conditional limiting experiment the first spin is learned, and at \(r=1/\sqrt3\) the remaining biased spin has zero fourth cumulant before its weak observation. The actual finite model is not assumed to learn the first spin exactly; AN6–AN14 explicitly pay its remaining uncertainty in every observer component. This distinction is essential, and the manuscript maintains it.

## 10. Final review disposition

All AN1–AN18, the explicit finite parameter choice, the full ordered tensor accounting, the actual posterior law, and the unnumbered time/normalization/limitation paragraphs pass this independent audit. There are no mandatory corrections. The sole editorial notation point does not change any claim, hypothesis, normalization, or proof estimate.

This file supplies **one AN nonauthor PASS** tied to the body SHA-256 in Section 1. It supplies no new SD, AM, Z, MT, or PM vote, no peer-unit endorsement, and no publication receipt. The original three-dimensional non-Gaussian conformal scaling-limit problem and the missing positive-time relative posterior payment remain open.
