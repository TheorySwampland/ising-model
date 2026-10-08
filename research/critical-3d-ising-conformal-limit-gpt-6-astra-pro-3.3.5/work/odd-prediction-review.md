# Independent review of the odd prediction budget

2026-10-08 UTC. Ising 3.3.5, batch 14. Reviewer: coordinating investigator; author: nonlinear_frontier.

**Verdict: OP1–OP30 pass in their stated domains.** The explicit degree constant, the resulting sufficient growing-degree window, the sparse complete-erasure remainder, and the deletion loss are valid. No mathematical repair was required. One bibliographic title in the source ledger was corrected to the primary paper's actual title; it changes no proof or source URL.

The exact author object is [odd-prediction-response.md](odd-prediction-response.md), 458 lines, 29,382 bytes, Git blob 3f5b82316720a6fbe8fb1e981a5f4f626e80a871, SHA256 ce8ae12ffe23e87942d0e5072cb9ba019109bcd060bfd480d436b848df2c65d4. Every line and its complete source ledger were read. The reviewer did not edit the author proof.

The reviewer assigned the broad research task and exchanged progress messages with the author, including the separate Gaussian posterior-tail direction. That interaction is disclosed; the OP deductions were independently reconstructed below. The concurrent PT theorem is not an OP premise and is not used in this review. Previously reviewed own native-source results remain inherited inputs with their original authorship, not newly proved primary results.

Exact reviewed identities, source scopes and the small bibliographic repair are recorded in [odd-prediction-review-source.json](../input/odd-prediction-review-source.json).

## 1. Source actually inspected

The reviewer directly read the full current FO main and its full 101-line review, full SB main and review, full DS main, full AP main and full Hardy-bubble main. The original SQ was directly read through line 190, including the complete SQ5–SQ14 construction needed here; its later current plane proof is not an input. The own EM8 repeated-label Wick proof and NPR6–NPR9 original native geometry/budget were directly reread. Other historical source chains keep their previous review scopes.

The reviewer independently reopened the primary Ding–Song–Sun finite setup, Theorem 1.1 and Corollary 1.3, and Duminil-Copin–Panis Theorem 1.3/(1.13) with its displayed derivation. For the scalar positive-source step, the requested arXiv HTML endpoint failed; the actual PDF of Fröhlich–Rodriguez, arXiv:1205.6643v1, was then opened. Page 2, Theorem 1/(2.1)–(2.4), supplies finite ferromagnetic pair interactions and simultaneous right-half-plane nonvanishing. No failed HTML read is counted as successful, and no complete primary-paper audit is claimed.

The author calibration script was read in full. Its existing exact-rational output is a finite check by the author; the reviewer did not rerun it or label it independent numerical evidence. The mathematical constant and star calculation below are independent analytic checks.

## 2. The common-source absolute cumulant recursion

For a bounded positive spin sum \(Y\), finite multivariate Lee–Yang and spin-flip symmetry imply that the zeros of \(M(z)=E e^{zY}\) lie on the imaginary axis. If some positive-source weights vanish, positive approximation and Hurwitz give the same nonvanishing conclusion off that axis.

Write \(M(z)=F(z^2)\). Boundedness of \(Y\) gives
\(|F(\zeta)|\le e^{C\sqrt{|\zeta|}}\).
Hadamard factorization at order at most \(1/2\) therefore has genus zero and no nonconstant exponential factor. The nonzero roots of \(F\) are negative, so
\[
M(z)=\prod_j(1+b_jz^2),\quad b_j>0,\quad
\sum_jb_j=v/2,\quad \sum_jb_j^2=d/12.
\tag{ROP1}
\]
This factorization concerns the one common nonnegative source, not a signed mixed cumulant.

If \(B=\sum b_j\), the ordered distinct-draw probability in \(m\) independent draws with weights \(b_j/B\) equals \(m!e_m(b)/B^m\). Its complement is at most
\(\binom m2\sum b_j^2/B^2\).
Multiply by \((2m)!B^m/m!\), the Gaussian comparison moment, to recover exactly
\[
(2m-1)!!v^m-EY^{2m}
\le \binom{2m}{4}(2m-5)!!\,v^{m-2}d.
\tag{ROP2}
\]
The fourth case has coefficient one, as required.

Before common-source summation, the moment-cumulant identity subtracts the pure pairings and the single full block. Ordinary Wick domination makes the former moment deficit nonnegative for every labelled tuple. Triangle inequality on all remaining products, followed by independent summation of the same nonnegative coefficient array on each block, gives FO21. If a partition has \(k\ge1\) non-pair blocks, its induction cost is \(v^{m-2k}d^k\le2^{k-1}v^{m-2}d\). Repeated physical locations do not alter this labelled identity.

The exponential generating function in OP6 is exact:
\[
U=\frac{x^2}{24}e^{x/2}
+\frac12\big(e^{x/2+2U}-e^{x/2}-2U\big).
\tag{ROP3}
\]
Pair blocks contribute \(x/2\), non-pair blocks contribute \(2U\), and the factor \(1/2\) leaves \(2^{k-1}\). The subtractions remove precisely the all-pair partition and the one full block. They do not remove the proper partitions with one non-pair block plus pairs.

On \(|x|,|u|\le1/16\), the derivative of the right side in \(u\) has modulus at most \(e^{5/32}-1<1/4\); its value at zero is smaller than \(1/4096\). Thus it maps the closed \(u\)-disk strictly into itself and is a uniform contraction. Uniform holomorphic iteration and Cauchy's coefficient estimate give
\[
t_m\le(2m)!\,16^{m-1}.
\tag{ROP4}
\]
The first coefficients \(1,30,1330,100800\) agree with the author's finite calibration. The convergence and the bound for every \(m\) follow from the analytic argument, not that finite list.

## 3. The fractional graph cost is quantitative

The finite pair-avoidance cancellation in FO is valid: fixing a partition of the other labels into \(k\) even blocks gives one coefficient \((-1)^kk!\) and \(k\) coefficients \((-1)^{k-1}(k-1)!\), whose sum is zero. The remainder uses only matching terms avoiding the prescribed pair.

The no-common-edge family uses one matching and at most one avoiding matching for each of its \(m\) edges. There is no need for two disjoint matchings. Its cardinality is at most \(m+1\), and its fractional edge weights have degree two at every vertex and pair weight at most \(2-2/(m+1)\). The crude counts
\[
c_m\le(2m)^{3m},\qquad N_m\le(2m)^m,\qquad
|\mathfrak H_m|\le(m+1)N_m^{m+1}
\tag{ROP5}
\]
are safe: use at most \((2m)^{2m}\) labelled set partitions and at most \(m!\) for each partition coefficient, then overcount matching families.

After multiplying edge weights by \(1+1/(2m)\), a pair's weight is at most \(2-1/(m+1)\), with three-dimensional cluster margin \(3/[2(m+1)]\). For a cluster of \(a\ge3\) vertices, the margin is at least
\[
3(a-1)-\tfrac32a(1+1/(2m)).
\]
Its smallest allowed case is \(m=2,a=3\), giving \(3/8\). Hence the common weaker lower bound \(1/(m+1)\) in OP9 is valid for every nontrivial cluster. Removing the source vertex cannot reduce that margin.

In the ranked minimum-spanning-tree argument, each prefix forest has at least one nontrivial component. The corresponding prefix exponent is the sum of its cluster margins, so is at least \(1/(m+1)\). Its dyadic sum costs at most \(C(m+1)\). There are at most \(2m-1\) such sums. Tree and rank choices cost at most \(n^{n-2}(n-1)!\), \(n\le2m\), and total dyadic rounding costs are exponential in \(m\), since the total fractional exponent is \(O(m)\).

Thus one graph costs \(e^{Cm\log(m+1)}\); the matching-family count raises the total bound to \(e^{Cm^2\log(m+1)}\). Long edges occupy one terminal bin. Physical coincidences occupy the bin of length one, so no infinite or missing diagonal sum is hidden in this calculation.

The absolute source fold is performed before minimizing the forbidden-edge bound. Each matching then contains one source potential, whose total power in the fractional square is exactly two. Removing it with \(F_i\le\lambda\) preserves the graph count and restores the normalization
\[
\int a_m\,d\mu^{2m-1}
=T_m(w)/(W^m\lambda^m)\le 2(2m)!16^{m-1}\delta_R.
\]
Interpolation with the bounded \(L^{2+1/m}\) integral gives exponent \(1/(m+1)\) and the coefficient-square prefactor \(W\lambda^{2m}\) in OP13.

The rooted unfurled estimate costs \((\lambda/W)^{2m}W^{2m-1}=\lambda^{2m}/W\). Its covariance exception \(m=1\) must keep the bound \(CR\). This exception is explicitly preserved in OP14–OP15.

## 4. Contact, Schur correction and the growing-degree window

The repeated-root identity is obtained by differentiating
\(\partial_i^2\log Z=1-(\partial_i\log Z)^2\).
Leibniz supplies at most \(2^{2m-2}\) labelled terms; complementary subsets both occur. The root weight stays \(w_i\), not \(w_i^2\). After the fixed-term square inequality, the inside-feature sum is bounded by
\[
C_m\sum_iw_i\sum_{r=1}^{m-1}H_r(i)H_{m-r}(i).
\]
If one factor is the covariance case, this is \(C_mR\lambda^{2m-2}\). If both are higher, it is \(C_m\lambda^{2m}/W\), no larger since \(\lambda^2/W\le CR\). At \(m=2\) it is instead \(CWR^2\), which is handled by the distinct SB base. All binomial and finite-term square factors fit the stated exponential degree cost.

The DS coefficient lower bound was independently checked from its conditional block proof. For a selected top monomial of degree \(d\), the blocks it occupies contain exactly those \(d\) vertices on its isolation event. That yields \(c_*^d\), not a bound involving the full observed cardinality. Hidden spins are conditioned before block independence, so the observed marginal need not have a nearest-neighbor effective interaction.

For the actual good-mask marginal, DSS controls the normalized single-pin influence matrix by the original symmetric covariance off-diagonal matrix. Row and column sums are bounded by \(q_0\). The Hamming coupling therefore gives gap \(g_0=1-q_0\). AP's same-law half-difference identity and ordinary Poincaré recursion give the synthesis-adjoint bound \(d!g_0^{-d}\). Appell representatives need not be orthogonal.

Consequently the multiplier of the already present lower-degree energy is at most
\[
1+2c_*^{-(2m-1)}(2m-1)!g_0^{-(2m-1)}
\le e^{Cm\log(m+1)}.
\tag{ROP6}
\]
The new diagram term costs \(e^{Cm^2\log(m+1)}\). These different estimates are essential: multiplying the latter cost at every earlier degree would give an unnecessary larger loss. Unrolling with ROP6 and bounding the largest new term leaves \(e^{Cm^2\log(m+1)}\), proving OP17.

After division by \(\alpha^3V\), the outside repeated regression contribution has factor at most \(\alpha^{d-2}\lambda/W\le C/R\), and the inside contribution at most \(\alpha^{d-3}R/W\le C/R^2\). The original factorial bad-mask bound is \(C\alpha^3/R\); its entire gain is at most \(V\). No inverse-Gram estimate is used on bad masks, and no new degree-dependent scale threshold is needed.

Finally
\[
\log\!\left(e^{Cm^2\log(m+1)}\delta_R^{1/(m+1)}\right)
=Cm^2\log(m+1)-\frac{\log\delta_R^{-1}}{m+1}.
\]
The first condition in OP18 makes this tend to minus infinity; the second treats the \(R^{-1}\) term. Each chosen degree remains finite during the free/source/mask limits. This proves the sufficient conditional window, without proving that a small-defect subsequence actually meets SQ.

## 5. Actual complete posterior and the witness certificate

For a finite realized mask \(B\), the actual target conditional expectation is odd under simultaneous spin flip. In its full-support marginal it has an exact Walsh expansion containing only odd monomials. If \(|B|\le2m\), its degree is at most \(2m-1\). Therefore the complete posterior remainder above the full degree-\((2m-1)\) projection is bounded by \(VP(|B|\ge2m+1)\).

The original independent countable mask has the factorial estimate
\[
P(|B|\ge2m+1)
\le E\binom{|B|}{2m+1}
\le\frac{(\sum_i\pi_i)^{2m+1}}{(2m+1)!}.
\tag{ROP7}
\]
Monotone convergence handles countably many bits. No site has been deleted, and the spin law is unconditioned by the event defining this estimate.

The normalized remainder is exactly
\(\alpha^{2m-2}(W/\lambda)^{2m+1}/(2m+1)!\).
Under \(\alpha\le(\lambda/W)^{1+\varepsilon}\) it is bounded by
\((\lambda/W)^{\varepsilon(2m-2)-3}/(2m+1)!\).
The strict condition \(m>1+3/(2\varepsilon)\) makes this vanish. This counting argument does not prove a dense-window result; the author correctly states its restriction.

For OP22, decompose the witness into its complete degree-\((2m-1)\) projection and its orthogonal remainder on each geometry/mask fiber. Its lower projection remains orthogonal to the entire linear space. Cauchy–Schwarz first on the spin space, then over geometry and mask, gives
\(|E[XZ]|/\sqrt V\le\sqrt{\mathcal D_m/V}+\epsilon_m\).
Rearranging the squared inequality and OP17 gives OP23 with exactly the exponent \(m+1\). At correlation scale \(\alpha^{3/2}\), an \(o(1)\) approximation error is indeed insufficient.

## 6. Native deletion and the finite star obstruction

Let \(W_A=V_{d,A}\ominus V_{1,A}\). Project
\[
X-P_{1,A}X=(X-P_{1,B}X)+(P_{1,B}-P_{1,A})X
\]
onto \(W_A\). Since \(W_A\subset V_{d,B}\), the first term has norm at most \(\sqrt{D_d(B)}\); its component in \(V_{1,B}\) is irrelevant because the residual is orthogonal to that entire linear space. The second term has norm at most \(\sqrt{L_1(A,B)}\). This proves OP24. The same proof and Minkowski pass to independent geometry and mask averages.

On the three-leaf ferromagnetic star, the center conditional mean is
\[
\tanh(J(\sigma_1+\sigma_2+\sigma_3))
=a(\sigma_1+\sigma_2+\sigma_3)
-\frac{2t^3}{1+3t^2}\sigma_1\sigma_2\sigma_3,\quad t=\tanh J .
\]
The leaf Gram has off-diagonal \(t^2\), and the cubic monomial's residual variance after all leaf linears is
\[
1-\frac{3t^4}{1+2t^2}
=\frac{(1-t^2)(1+3t^2)}{1+2t^2}.
\tag{ROP8}
\]
Multiplication by the squared cubic coefficient gives OP25. Since the full target is a linear combination of all four spins, its full-set above-linear gain is zero. The linear deletion loss equals the center's residual variance
\((1-t^2)/(1+2t^2)\).
At \(t=1/3\), these expressions are exactly \(8/2673\), zero, and \(8/11\). Thus the rejected monotonicity fails even at arbitrarily small leaf row sum. This is a finite ferromagnetic-class example, not a critical-model counterexample.

For OP26, the actual mask trial satisfies
\[
E Z_B^2=\sum_i\pi_id_i^2+
\sum_{i\ne j}\pi_i\pi_jd_id_jG_{ij}
\le(1+\alpha)D_E.
\tag{ROP9}
\]
The last step uses the operator norm of \(\sqrt\Pi G\sqrt\Pi\), after retaining the true diagonal probability. The joint trial is in the mask-adaptive linear class. Weighted Cauchy–Schwarz then gives \(D_G\ge\alpha V/(\lambda W)\), and \(\lambda\ge1\) gives \(D_E\ge D_G/(1+\alpha)\).

The Gaussian convolution lower bound gives \(V/(\lambda W)\ge c\) at every real width \(R\ge1\). The inherited NPR native geometry uses one sourced current's complete marked odd-edge component, including double-marked diagonal roots; it is sampled independently of the fresh spins and mask. Its full hard-spin posterior energy is at most \(2\delta_R-\delta_R^2\). Therefore its erasure subrecord's linear energy is also at most that quantity. This proves the exact loss bound OP28. When \(\delta_R=o(\alpha)\), the loss is at least order \(\alpha\), so it cannot be discarded at order \(\alpha^3\).

Orthogonalizing a native-coordinate witness against every full-mask linear spin can destroy native measurability. The proof does not conceal this extra information.

## 7. Deterministic Gaussian coefficient interface and conclusion

With \(|a_x|\le A w_x/\sqrt V\), positive summation gives
\[
\left|\sum_xa_x\kappa_{2m}(x,\mathbf i)\right|
\le A A_m(\mathbf i)/\sqrt V.
\]
Multiplication by \(\prod s_i=(\alpha/\lambda)^{2m-1}\prod w_i\) and OP13 leaves \(A^2\alpha^{2m-1}(W\lambda/V)\delta_R^{1/(m+1)}\), proving OP29. Every ordered repeated tuple remains included. At \(m=2\), the separately proved SB16 gives the stronger exponent \(2/3\).

The two alternatives in OP30 follow respectively from the logarithmic dyadic square-kernel sum and the actual infrared \(CR\) row bound. The resulting minimum is valid. No endpoint logarithm has been removed, and these deterministic tensors alone are not a complete posterior theorem.

All new claims preserve the original positive source, rational mask, selected-scale quantifier and ordered limits. No positive witness, Binder lower bound, fixed-power field law or conformal statement is inferred. The author main remains frozen at the identity above; any later changed proof requires a new binding.
