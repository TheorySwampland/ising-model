# Independent review of the actual odd-source gas

**Unit Ising 3.3.9; batch 12. Reviewer: multi_terminal. Author under review: root / Lacia. Date: 2026-10-09 UTC.**

## 1. Decision, objects and independence

**PASS for the corrected frozen main and its complete handoff.** I read the complete main, OSG1–OSG30 including OSG28a–OSG28c, every unnumbered proof and both infinite-source passages, and the complete handoff. I independently reconstructed the identities, probability comparisons, constants, source normalization and limit order. Two scope corrections were requested and accepted before this decision. No displayed formula required correction.

| Final object | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| [odd-source-gas main](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/odd-source-gas.md) | 26,256 / 423 | b4680bf505bc9ae80ec99d987a7d5ee3cf3e45a079e72a6d074fcdead97564b5 | 49e08922eb59f3782205d2d406f34d19ac55e7ec |
| odd-source-gas handoff | 12,908 / 83 | ff5883ce64a6ad4cf17c256b29b253563a1da4eb948099bf3987275931adce24 | 4518824eee66dbe1f1621f5572137237a06c3865 |

Both objects have zero CR and no control characters other than LF. Their actual bytes were checked after the final corrections. The main was displayed completely again in two complementary ranges during final binding; the corrected handoff was also read completely. This vote binds these final objects, not a filename presumed immutable.

I did not contribute an OSG formula or proof before the designated review. My earlier formal review of SR and my authorship of the older MT whole-space potential estimate remain their original roles. They do not create new independent ancestor votes. Reading the OSG author handoff's statement of a peer reading does not transfer that reading to me. This report is the designated OSG mathematical review; it is not a batch assembly vote or a review of the concurrent SFR manuscript.

The accepted result is a collection of exact finite-graph identities and quantitative source/count comparisons, with the stated marginal infinite-state extensions. It separates an independently vanishing quadratic occupation cost from a pressure/fourth-defect cost whose macroscopic size remains unpaid. It does not establish a non-Gaussian conformal limit.

## 2. Corrections made before PASS

The first submitted main had 25,708 B / 423 LF, SHA256 f13bd5ddde19d84fcceb485a3ee93f6ab15f9d8a556f885120086f5b8bb76099, blob 26e6eadd012abba77acc0b1c65dce692ebbd3725. Its handoff had 12,071 B / 81 LF, SHA256 f2815a751b3ab9c47a31fe5b6919ce038bfb45a2ab51c55c706d653ef078821f, blob d32a575e5f856b7b028b32a51e5988111a67f092. These are historical review inputs only.

**Positive-count conditioning and uniform activity.** The earlier prose required only a positive lower bound on v for uniform fixed-count activity. The displayed bound contains an exponential in v, so a finite upper bound is also required. The corrected §7 now assumes fixed t>0 and
\[
 0<v_-\le v\le v_+<\infty
\]
for its uniform statements, and v>0, t>0 for the positive-count conditional laws. It explicitly excludes conditioning on a zero-probability positive-count sector when v=0 or t=0.

This was a mathematical scope issue. For one uncoupled spin with a=r, v=r² and fixed t>0,
\[
 Q_b(J=2)=\frac{t^2r^2}{2\cosh(tr)}\longrightarrow0
 \quad(r\longrightarrow\infty).
\]
A lower bound on v alone cannot give uniform positive activity. Under the corrected assumptions an explicit valid constant is
\[
 Q_b(J=2k)\ge
 \frac{(v_-t^2)^k}{(2k)!}\,e^{-v_+t^2/2}>0.
\]
The original same-denominator restrictions have v_H≤1; only the retained lower variance needs an additional hypothesis there.

**Infinite-current scope.** The initial exhaustion language could have been read as extending OSG28c to the full physical current in infinite volume. The construction actually proves convergence of source/count marginals and spin moments. Both final §8 passages now specify precisely those objects and explicitly leave OSG28c as a finite-graph marked-current theorem, uniform in the finite outer graph. No full infinite physical-current law or disintegration is inferred from convergence of a ghost marginal.

The handoff records both corrections and the final scope. I verified their final text. All formulas and numerical constants remained unchanged.

## 3. Actual current law and the quadratic cost: OSG1–OSG9

Let Z_A^cur denote the physical current partition with boundary A, and Z_∅^cur the sourceless physical partition. On the enlarged graph, fixing ghost occupations n forces the physical boundary A(n), with even total ghost count. For even A,
\[
 Z_A^{\rm cur}/Z_\varnothing^{\rm cur}=G_H(A).
\]
Summing the physical current before any parity simplification gives
\[
 Q_b(n)=\frac{G_H(A(n))}{L(t)}
              \prod_x\frac{b_x^{n_x}}{n_x!}.
\]
The sum of its numerators is exactly E_0 exp(Σb_xσ_x). Odd parity lists contribute zero by global spin flip. Thus the normalization is L(t), not a different partition or a pair-source normalizer. There is no extra factor two from the ghost spin: the normalized source expansion already incorporates the same global flip symmetry.

Summing even and odd occupations separately yields cosh b_x and sinh b_x. Factoring all cosh factors proves L=CΞ and the actual odd-set law. Given the entire odd set, each ghost occupation has its prescribed parity-conditioned Poisson series. The mixing measure on odd sets retains its G_H(A) factor. Conditional independence of those series does not imply independent odd-site indicators.

Differentiation is with respect to the exponent field b_x. Since σ_x²=1,
\[
 \partial_{b_x}^2 L=L,\qquad
 E(n_x)_2=b_x^2,\qquad
 E n_x=b_x\,\partial_{b_x}\log L=b_x E_{H,b}\sigma_x.
\]
At b_x=0 the statements hold directly, without division by b_x. Consequently
\[
 Q_b(R_b)\le\frac12\sum_xb_x^2,\qquad
 E(J-|A|)\le\sum_xb_x^2.
\]
The total variation bound uses the same current and its deterministic parity map. It is a joint-space coupling, with no sum over the outer graph beyond the source quadratic norm.

For complex activities with |z_x|≤R, R≥1, the two products agree off R_b. On R_b their absolute difference is at most 2R^J. Direct differentiation of the same generating function gives
\[
 E[(n_x)_2R^J]
 =R^2b_x^2\,\frac{L(Rt)}{L(t)}.
\]
The union bound cancels the factor two against the factorial-moment bound, giving exactly the R²q coefficient in OSG7. Positive-source Gaussian domination gives L(Rt)≤exp(R²vt²/2), while L(t)≥1.

The unnormalized polynomial comparison requires an additional cosh correction. Multiplication of OSG7 by L(t)/C(b) first compares P_b(z) with L(tz)/C(b). Then
\[
 0\le1-C(b)^{-1}\le\log C(b)\le q(b)/2,\qquad
 |L(tz)|\le L(Rt).
\]
This reconstructs the coefficient R²+1/2 in OSG8. Dropping the C factor at the first step would have been an error; the manuscript retains it.

For OSG9, I checked derivatives at z=1 using the radius-one Cauchy circle, contained in |z|≤2. Its constants are uniform for fixed derivative order, bounded t and bounded v. Factorial moments give ordinary moments by finite Stirling expansions. Moreover,
\[
 E r^J=\frac{L(rt)}{L(t)}\le e^{r^2vt^2/2}
 \quad(r\ge1),
\]
and |A|≤J under the coupling. The uniform moment bounds control products of means when comparing variances. Thus the variance conclusion is not an invalid deduction of unbounded moments from TV convergence.

## 4. The two Lee–Yang count representations: OSG10–OSG16

For strictly positive finite u and Re z>0, the Cayley activities
\[
 r_x=\frac{1-zu_x}{1+zu_x}
\]
satisfy |r_x|<1 and the denominator is nonzero. Expanding by the minus-spin locations proves OSG10 exactly. For nonzero r_x one can choose h_x=-(1/2)\log r_x, with Re h_x>0; the exponential prefactor is nonzero. The finite multivariate ferromagnetic Lee–Yang contract therefore applies.

Zero r_x do not cause a gap. Fixing those spins to plus adds nonnegative real fields to the remaining graph, and the residual complex fields retain strictly positive real part. Alternatively, with real u_x>0 the equality r_x=0 forces a positive real z, where the even polynomial with nonnegative coefficients is plainly positive. Zero u_x are spectators obtained by positive approximation and Hurwitz on the right half-plane. Since P_u(0)=1 and the limiting function is a polynomial, it cannot be the identically zero Hurwitz alternative. Evenness gives the left half-plane. The origin itself is not a zero.

The finite polynomial thus has imaginary nonzero roots in conjugate pairs and constant term one:
\[
 P_u(z)=\prod_{\ell=1}^m(1+\gamma_\ell z^2),\quad\gamma_\ell>0.
\]
Its degree is at most the number of active sites; parity gives the stated bound on m. The degree-zero case is the empty product. Factoring its count generating function proves OSG11 and OSG12. The independent Bernoulli variables can be realized on a separate comparison space; no spatial coupling or independent-site law follows.

The original magnetic product in OSG13 is a different product. At each fixed finite or ℓ¹ source, X is deterministically bounded. Its transform has exponential type at most Σa_x; the retained imaginary-zero theorem and paired canonical product have no quadratic Gaussian exponential at that fixed source. Evenness removes a possible linear exponential and L(0)=1 fixes the constant. Expanding its logarithm gives
\[
 \sum_j\lambda_j=v/2,\qquad
 \kappa_4(X)=-12\sum_j\lambda_j^2,\qquad
 D=12\sum_j\lambda_j^2.
\]
This fixed-source assertion does not rule out a Gaussian factor appearing in a growing-source limit.

The generating function L(t√s)/L(t) is an entire power series in s, so no square-root branch choice is needed. Since
\[
 \sum_j\frac{t^2\lambda_j}{1+t^2\lambda_j}
 \le vt^2/2,
\]
the independent Bernoulli sum in OSG14 is almost surely finite. Direct logarithmic differentiation yields the mean and variance in OSG15. The bound λ_j≤v/2 gives the lower denominator (1+vt²/2)², and D/12 gives the numerator. Passing from J to K=J/2, and from |A| to K^o=|A|/2, preserves the O(q) comparison in OSG16 after the fixed factors are included in its constant.

The γ spectrum and the λ spectrum are not equated. A nonnegative count dispersion is an exact finite statement but does not provide a scale-uniform positive dispersion. This distinction is essential for the original non-Gaussian objective.

## 5. Full spatial Wick comparison and entropy: OSG17–OSG22

I reconstructed the classical distinct-label pairing bound from the retained two-current switching argument. In a current with boundary A, the component containing a specified marked vertex contains at least one other marked vertex. Union bounding that possible second mark and switching gives the bound by the sum of a two-point function times the smaller even correlation; induction produces the Wick sum.

For repeated labels, remove one equal pair. The actual spin product is unchanged, while the Wick sum includes the pairing of those two occurrences, whose factor is G_xx=1, times the smaller Wick sum. Every other Wick term is nonnegative. This proves the full repeated-label inequality without discarding diagonal mass. The empty-list convention is W=1; both actual and reference laws assign zero probability to odd total occupation.

The Poisson reference has mean number of pairs
\[
 \Lambda_b=\frac12\sum_{x,y}b_xb_yG_{xy}.
\]
Using ordered pairs with probability b_xb_yG_xy/(2Λ_b) is consistent: the total numerator is 2Λ_b. Each sampled pair creates two endpoints, including when both endpoints coincide. Its generating functional is exactly the quadratic exponential in OSG18. Expanding that exponential yields multiset mass
\[
 P_b^G(n)=e^{-\Lambda_b}W(n)\prod_x\frac{b_x^{n_x}}{n_x!}.
\]
This checks the orientation, loops, multiplicity factorials and factor 1/2. When Λ_b=0 the reference is the point mass at the empty measure.

By Wick domination the actual law is absolutely continuous with respect to this reference on the same multiset space. With h(n)=G_H(A(n))/W(n) on its reference support,
\[
 0\le h\le1,\qquad E_{P_b^G}h=e^{-\Delta_b},\qquad
 Q_b=e^{\Delta_b}h\,P_b^G.
\]
Null reference configurations have zero actual mass as well. Therefore
\[
 P_b^G=e^{-\Delta_b}Q_b+
            (1-e^{-\Delta_b})P_b^{\rm res}
\]
when Δ_b>0, with equality of the two laws at Δ_b=0. This is a rejection/acceptance representation on source multisets; it supplies the TV upper bound 1-e^{-Δ_b}.

Writing r=dQ_b/dP_b^G, the inequality r≤e^{Δ_b} gives the one-sided entropy bound. The negative part is integrable because r log r≥-1/e, and its positive part is bounded by Δ_b r. The proof thus controls the actual relative entropy without assuming its existence in advance. No reverse entropy claim follows.

The parity map gives OSG21 by data processing. The reference in that entropy bound is the parity of the pair process. The unprojected pair process in OSG22 is a different reference, reached through the triangle inequality and the actual OSG6 coupling. Simple even sets are embedded in the same finite integer-valued point-measure space as the raw and Poisson laws. Neither comparison changes the physical edge currents into independent paths.

## 6. Fourth-defect and empty-event constants: OSG23–OSG26

For u≥0,
\[
 u-\log(1+u)=\int_0^u\frac{s}{1+s}\,ds,\qquad
 \frac{u^2}{2(1+u)}\le u-\log(1+u)\le\frac{u^2}{2}.
\]
Apply this to u=t²λ_j and sum the fixed-source zero product. Since λ_j≤v/2 and Σλ_j²=D/12, it gives exactly
\[
 \frac{t^4D}{24(1+vt^2/2)}
 \le \Delta_b\le \frac{t^4D}{24}.
\]
The lower denominator has first power; the squared denominator belongs to OSG15's count dispersion. Both constants are consistent.

The three empty probabilities are respectively L(t)^{-1}, C(b)/L(t), and e^{-Λ_b}. In particular
\[
 \frac{C(b)}{L(t)}-e^{-\Lambda_b}
 =e^{-\Lambda_b}\bigl(C(b)e^{\Delta_b}-1\bigr)
 \ge e^{-\Lambda_b}(e^{\Delta_b}-1).
\]
Parity erasure increases the empty probability, so the lower bound does not pay a negative q term. This proves OSG25 both for the full point record and for its half-count. The total count of the pair reference is twice Poisson(Λ_b), which gives precisely the Poisson law in OSG26.

At v=1, fixed t>0 and q→0, the lower and upper bounds establish all three stated equivalences: D→0, full odd-source TV convergence to its same-scale reference, and half-count TV convergence to Poisson(t²/2). The reference itself may vary with the two-point function at every scale. These equivalences do not select a limiting spatial kernel or a limiting spin field.

If an event gap ε is separately proved, the upper bound gives D≥24(ε-q/2)_+/t⁴. It is an exact certificate interface. The manuscript does not count this inequality, nonnegative sub-Poisson dispersion, or the Bernoulli factorization as having already supplied that event gap.

## 7. Fixed-count activity, original source lists and physical currents: OSG27–OSG29

The coefficient of t^{2k} in the actual exponential gives
\[
 Q_b(J=2k)=
 \frac{t^{2k}E_0X^{2k}}{(2k)!\,L(t)}.
\]
Jensen applied to (X²)^k gives E_0X^{2k}≥v^k; Gaussian domination gives the stated lower bound. For k=1 equality E_0X²=v produces OSG27. All positive-count conditional statements now have v>0 and t>0. Lists with zero moment have zero probability and do not require a conditional current to be defined.

Uniformly ordering the occurrences of a fixed multiset contributes ∏_x n_x!/(2k)!. Cancelling this factor against its multiset mass and then the sector probability gives
\[
 \frac{\prod_{i=1}^{2k}a_{x_i}\,
           E_0\prod_{i=1}^{2k}\sigma_{x_i}}{E_0X^{2k}}.
\]
This is the original moment-weighted list, including actual repeated labels. Conditional on it, summing over ghost occupations has left the physical current with the original coupling weights and boundary equal to the parity of the list. In the two-insertion sector its ordered prior is a_xa_yG_xy/v, including diagonal mass Σa_x²/v. It is neither a uniform source law nor a newly independently sampled path law.

For OSG28c I reconstructed the joint comparison before marginalizing the physical current. On the same enlarged-current probability space, put E={J=2k}, F={|A|=2k}, p=Q_b(E), and r=Q_b(R_b). Outside R_b, E and F agree and the raw and odd point records agree. Appending the same random ordering there makes the marked outputs, including the existing physical current, identical.

If μ and ν denote the event-restricted marked laws for E and F, then for every marked event B,
\[
 |\mu(B)-\nu(B)|\le r,\qquad
 |\mu(\Omega)-\nu(\Omega)|\le r.
\]
Whenever F has positive probability,
\[
 \left|\frac{\mu(B)}p-
              \frac{\nu(B)}{\nu(\Omega)}\right|
 \le\frac{2r}{p}
 \le\frac{q(b)}{Q_b(J=2k)}.
\]
This verifies both the factor and the denominator in OSG28c; a missing second normalization error would have given the wrong coefficient. Also Q_b(F)≥p-r. Under the corrected compact v interval, fixed k,t and q→0, F is eventually positive and the comparison is uniform over finite outer graphs.

Conditional on the odd set alone, its parity-summed ghost weight depends only on that set. It therefore cancels when normalizing the physical current, whose original boundary law is retained exactly. No independent vacuum color is introduced. This entire marked-current argument is finite-graph; the final scope does not promote it to an infinite physical-current construction.

For OSG29, GKS/FKG gives nonnegative magnetization and covariance in the actual positive-field spin measure. Along the physical field path sb, GHS makes each covariance nonincreasing:
\[
 0\le \langle\sigma_x\rangle_b
 =\int_0^1\sum_y b_y\operatorname{Cov}_{sb}(\sigma_x,\sigma_y)\,ds
 \le\sum_yb_yG_{xy}.
\]
Together with OSG5 and |A∩B|≤η(B), this gives the stated spatial and total intensity bounds. It uses the exponent-field convention b, with no extra β. The normalized first marginal π_a^{(1)} is defined only when v>0; the unnormalized intensity inequalities cover the zero source directly.

## 8. Critical source scale, finite restrictions and all real N

The independent original-scale input is the retained compact-probe variance and whole-space potential estimate:
\[
 V_N\asymp_f N^3\chi_{\lceil N\rceil},\qquad
 \chi_{\lceil N\rceil}\to\infty,\qquad
 \sup_x\sum_y f(y/N)G(x-y)\le C_f\chi_{\lceil N\rceil}.
\]
The source is the full fixed nonzero nonnegative smooth compact probe, and N ranges over all sufficiently large real numbers. Counting its support and using the original V_N yields
\[
 q(b_N)\le C_f t^2/\chi_{\lceil N\rceil}.
\]
The first marginal is
\[
 \pi_{a_N}^{(1)}(x)
 =\frac{w_{N,x}\sum_yw_{N,y}G(x-y)}{V_N}
 \le C_fN^{-3}w_{N,x}.
\]
No restriction of the potential supremum to source sites, no dyadic-only mesh, and no changed denominator enters this step.

There are three distinct window statements.

1. Parity coupling is uniformly small for 0≤t≤T_N under T_N²=o(χ_{\lceil N\rceil}).
2. The absolute entire-function error on one fixed complex disk |z|≤R vanishes under T_N²=o(log χ_{\lceil N\rceil}). The exponential in OSG8 is why this stronger restriction appears.
3. The full Poisson-pair TV comparison additionally needs the independent condition D_NT_N⁴→0. The independently paid quadratic error alone does not imply it.

Uniform count-moment statements elsewhere use bounded t and v and are not silently extended to growing T_N with the same constants. The complex statement is an absolute comparison and is not a relative bound through complex zeros.

For an actual finite free subgraph H with retained 0≤J_e≤β_c, use w_N restricted to H and keep the original denominator √V_N. GKS comparison gives v_H≤1, and q_H is bounded by the same full-source q. The reference covariance, pressure, D and Poisson mean in each finite theorem belong to H: the mean is v_Ht²/2. There is no uniform lower v_H without an independently retained-variance condition. In particular the normalized first marginal of H cannot be assigned the full-state bound without paying its 1/v_H factor; the manuscript does not assert that extension.

Original fixed-t source intensity is tight in count, and the prescribed compact probe fixes its rescaled spatial support. Positive two-insertion activity and a diagonal sector of order χ^{-1} are valid actual-source facts. They supply no lower bound for a meeting or intersection of different physical currents.

## 9. Free-volume passage and complete ℓ¹ sources

For each fixed finite source, hold N and t fixed before taking genuine free-volume exhaustion. Its finite spin moments converge to those of the prescribed infinite free state. Boundedness of the fixed source makes the magnetic transform converge locally uniformly in the complex field. The multiset probabilities then converge termwise.

Termwise convergence alone would not suffice for TV on a countable space. Here the limiting probabilities have total mass one, by the actual limiting exponential series. Equivalently uniform count exponential tails control the remainder. Scheffé's countable-space argument therefore gives TV convergence of the ghost marginal. The parity law and the pair reference also converge; the latter's coefficients depend on finitely many convergent two-point functions. Uniform exponential count moments, rather than TV alone, justify passage of count moments.

The final main correctly limits this passage to source/count marginals and spin moments. An infinite physical current is not one of the constructed objects. Uniform finite-volume estimates for OSG28c remain available whenever a finite outer graph is actually used.

For a fixed nonnegative ℓ¹ source, make source truncations after that fixed-source free-volume construction. The deterministic tail controls
\[
 |X-X_F|\le\sum_{x\notin F}a_x
\]
and the corresponding magnetic exponentials on compact disks. For u_x=tanh(t a_x), Σu_x<∞, so the products ∏(1+zu_xσ_x) also converge locally uniformly. This is a genuine complete-source passage, not a replacement by a moving mesoscopic patch.

The multiset state space over the countable lattice remains countable: it is the union over finite ordered lists modulo permutations. The absolute exponential series is bounded by exp(Σb_x), so the actual full-source normalizer and total probability one are valid. Source truncation then gives termwise convergence and TV by the same mass-one argument. There is also an explicit spatial tail bound Eη(F^c)≤Σ_{x∉F}b_x. Finiteness of the total expected count alone would not have proved spatial tightness, but the summable source supplies it.

The full pair intensity has finite mass Λ_b≤(Σb_x)²/2 and defines the same finite Poisson number of pairs on the countable lattice. The full repeated-label Wick bound continues to hold for every individual multiset. Consequently the exact acceptance density still proves the entropy bound; entropy convergence is not being inferred merely from TV convergence. One may also use lower semicontinuity with the convergent pair of probability measures.

The odd-source entire function is even, has value one at zero and exponential type at most Σu_x. Hurwitz retains the imaginary-zero property. Its paired canonical product has no quadratic exponential at this fixed source. The second coefficient is finite, and equals the sum of its paired inverse-zero parameters. Thus the Bernoulli parameters are summable and the countable Bernoulli representation is legitimate; a constant entire function gives zero count.

These observations justify the final count/source, entropy and complex passages. They neither construct a full infinite physical-current disintegration nor automatically prove the compact-source scale estimate OSG30 for every noncompact Schwartz probe. The latter requires the source-tail and variance comparisons identified in the main.

## 10. Actual source reading, attribution and execution

The batch's complete AGENTS.md, ENTRY.md, input/problem.md and input/README.md were restored before the author/reviewer work. AGENTS2 was not read. The original non-Gaussian witness criterion is at least one real Schwartz probe; nonnegative compact probes are a sufficient research route, not a restriction of the target.

The following scopes are my actual reading during this review, or the explicitly identified earlier reading in the same batch. A complete blob identity records bytes, not a claim of complete fresh proof review.

| Retained source | Verified blob | My actual scope and use |
|---|---|---|
| [six-source-response](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/six-source-response.md) | 21eef4243721a455933591a0d37cbc00df896a25 | LF1–132 displayed and read; the complete §3 SR7–SR8 raw zero-field pairing proof is the adopted scope. The unique-cycle response theorem is not needed here. My original designated SR reviewer role is retained; no new full SR vote is added. |
| [magnetic-scale-10](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/magnetic-scale-10.md) | 6ea0035516a3711a4d1861556b1c0709b2a3ad57 | LF1–120 read, including complete §1–§2. MS10.8's fixed-source product, actual v normalization and order of limits are used. |
| [MS10 review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/review-magnetic-scale-10.md) | 87c67fbda4b2e1bdf79325ef45ffa9d2bf052fee | LF1–140 read, complete §1–§4 and start of §5; the complete §2 product/normalizer audit is relevant. No new review of its remaining crossover claims. |
| [field-scale-07](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/field-scale-07.md) | d930388cc8d84776a8191e8303da838497c12a49 | LF1–110 read, including complete §1 and §2.1, FS7–FS9, and start of §2.2. Only the finite multivariate Lee–Yang contract is needed. |
| [cycle-scale](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/cycle-scale.md) | c2b96eafc86eca0f32854a6834abc84174f35ee7 | Initially LF215–315 read, including the complete CS20–CS22 variance/whole-space row argument; the final source-range check additionally read LF247–345, completing §4. Only CS20–CS22 are adopted here. CS23–CS25 are not additional premises, and the critical-divergence and infrared ancestors are not newly re-proved. |
| [multi-terminal](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/multi-terminal.md) | 67c33dbc74fcf4fdf59bf28889da452f4acd08ba | Complete §7 freshly read earlier in this same batch for LSD restoration; original whole-space potential derivation, with my MT authorship retained. No claim of a new nonauthor vote on MT. |
| [real-response](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/real-response.md) | 11da5317724ca6acf22f66e39651bbfabae14733 | Complete §1–§2 freshly read earlier in the same batch, including the retained finite positive-field GHS contract and its source paragraph. The primary Lebowitz proof was not freshly read in this OSG review. |

The current files in this table were also checked by static byte/hash inspection. I did not freshly read the complete old SR review, FS handoff, source-audit, CS review or PSR for this OSG review. The author's different reading scopes remain its own. The old one-sided pressure-deficit attribution to source-audit is retained; OSG23's two inequalities were independently reconstructed above from the actually read bounded-source product, without importing an unread argument.

I independently opened Barry Simon's [arXiv PDF](https://arxiv.org/pdf/2111.00650), *The Strong Gauss Lucas Theorem and Analyticity of Correlation Functions via the Lee–Yang Theorem*. The observed header is arXiv:2111.00650v1, 1 November 2021, with manuscript date 2 November. My relevant primary reading is the extracted §3 range LF448–529: finite model (3.1)–(3.4), spin-one-half discussion, PN definition and Theorem 3.1 with attribution. The ordered-pair interaction matches an undirected edge by using half its coupling; simultaneous spin flip handles the opposite field sign. The finite spin measure satisfies the stated integrability condition. I did not newly read the full paper or the Lieb–Sokal proof, and did not inspect page images. The additional returned §2 text is not an adopted premise.

The root handoff's peer query-zero, IIC, path-entropy and retrieval-failure records are disclosed author provenance. I do not convert them into my own complete readings or use those peer conclusions in this proof. The simultaneous SFR work is not a premise or an independent corroborating vote here.

Mathematical program executions in this review: **zero**. Numerical probes, symbolic enumerations and old checker reruns: **zero**. Tool operations were source reading, static metadata checks and writing this report. No author manuscript, concurrent file, README, old source or other unit was edited.

## 11. Accepted conclusion and preserved open problem

All actual finite law identities OSG1–OSG30, the full repeated-label and normalization conventions, the corrected finite marked-current sectors, and the stated marginal infinite-source extensions pass this independent review. The strongest independently controlled original-scale error is the source quadratic cost O_f(t²/χ_{\lceil N\rceil}). The Poisson comparison retains the real pressure deficit, quantitatively comparable to D_N at fixed normalized field.

A uniform non-Poisson event gap, a positive sub-Poisson dispersion, a physical-current meeting bound or another independent input would still be required to turn this reduction into a positive original fourth amplitude. None has been proved by this manuscript. Its discussion of the uncoupled-spin example is consistent: there q=t² does not vanish, so the diffuse critical hypothesis used by OSG30 is absent.

The complete original task remains open: a single fixed pure power with the prescribed exponent range, the all-real-mesh field and mixed-moment limit, at least one non-Gaussian real Schwartz witness, full OS and clustering requirements, smooth separated kernels, and full finite-image Möbius covariance. This PASS accepts the stated source-process theorems and their exact boundaries, without assigning completion of any of those unpaid full-field requirements.
