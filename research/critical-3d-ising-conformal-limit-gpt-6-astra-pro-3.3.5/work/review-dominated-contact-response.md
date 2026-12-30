# Independent review of the dominated contact response

Date: 2026-10-08, batch 12. Reviewer: nonlinear_frontier, a nonauthor of DC. **Verdict: pass within the explicitly dominated coupling domain, after the decay-exponent clarification recorded below.** This review does not close the original non-Gaussian conformal-limit problem.

The reviewed author artifact is [dominated-contact-response.md](dominated-contact-response.md), all 440 lines, 25,722 bytes, Git blob `922ed4e4e72cc6e740ca3abbbe4c992112e67706`, SHA-256 `2488a913bd2975b40c428a5ca26fe40c7aec22c910dd837020fc1b2c5184d1d6`. The author is root; this reviewer did not write or edit its proof. The final version was read in full after the fixes, and the peer finite-group proof, even-Walsh majorant, entropy identities and limiting steps were reconstructed independently. This verdict is bound to those bytes. Source identities and exact reading ranges are preserved in [dominated-contact-review-source.json](../input/dominated-contact-review-source.json).

## 1. Scope and source inheritance

The peer snapshot is `c371505fb782c56d8dc9994101c4b30b297c3179`. The following defect-unit files were read in full and checked against that tree:

- [signed-energy-product.md](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md), blob `4b31d0e121b4678328a042b8ca4518afc62bb4b0`: the finite normalized clock comparison is the adopted input. Its later phase and uniqueness discussions are not needed here.
- [signed-energy-product-review.md](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-defect/msg/signed-energy-product-review.md), blob `ea7d2b39e8d9b95ac7eef359b0dc595babf773ef`.
- [clock-comparison-review.md](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-defect/msg/clock-comparison-review.md), blob `cf6744266139ccba8e8817be3c98dc5d2c19c6a8`.

Own-unit inherited inputs have a narrower reading scope. [EM](even-moment-response.md), blob `15b12eeb88d2fcd67d4b3a36eda922ee6b9a7141`, was read at lines 261–410: the finite source passage and the complete EM32–EM39 Gaussian comparison/summation argument. [NC](nonlinear-contact-response.md), blob `d4138bc32479214632f4f02bba952ba580b17fae`, was read at lines 1–145: the physical coefficient, block geometry, bounded conditional cumulants and start of the actual-tilt discussion. [Scalar contact](scalar-contact.md), blob `65e2b04e7f2a227b3a9d9e9c9790c1ee123b0dbb`, was read at lines 1–115 in this research branch; only its ordinary finite Wick bound is inherited here. These are not claims to have reread the rest of those manuscripts or all their source chains.

For the only spatial bound used in DC, the introduction of [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), including its free-state definition and equation (1.6), was inspected directly. The inherited Gaussian hypercontractivity specialization was checked on Gaussian chaoses; no Ising hypercontractivity is asserted. This reviewer did not freshly inspect Ginibre's paper or its publisher page: the finite-group proof below, with peer attribution, supplies the comparison.

The author check script and all output were read, but were **not executed by this reviewer**. Their rational enumeration remains author calibration. The review's mathematical reconstruction is independent of those enumerations.

## 2. The required clarification and its resolution

The first author version stated the local summation theorem with decay exponent eight and subsequently applied it to raw bond coefficients with decay exponent four. Its first-read blob was `9f8d59d74f45e3f842ebd6700084f421e062bb7f`. That range mismatch was reported before acceptance.

The same proof works for every fixed \(q>3\). For \(w_N(z)=(1+|z|_\infty/N)^{-q}\), one has \(\|w_N\|_\infty\le1\) and \(\sum_z w_N(z)\le C_qN^3\). Uniformly in z,
\[
\sum_w\frac{w_N(w)}{(1+|z-w|_\infty)^2}
\le \sum_{|z-w|\le N}(1+|z-w|)^{-2}
 +N^{-2}\sum_w w_N(w)
\le C_qN.
\tag{RDC1}
\]
This proves the needed degree-two convolution for both exponents. The final DC11–DC14 now state \(q>3\), allow the constant to depend on q, and identify contact \(q=8\) and raw source \(q=4\). DC33 consequently has the required hypothesis.

The final DC17 also explicitly uses one common finite edge cutoff for all source coordinates. It preserves the complete combination \(\sum_jt_jb_{N,j}(e)\) on every retained edge and zero perturbation elsewhere. Independent coordinate cutoffs could destroy admissibility; the accepted passage does not use them.

These are the two checked clarifications. No further mathematical defect requiring a change was found in the final artifact. Powers r in DC19 are used at positive integer cumulant orders; the bound holds for every \(r\ge1\). No small-real-power assertion is needed.

## 3. DC2–DC6: normalized clock comparison

The map
\[
z=(\sigma+\tau)/2+i(\tau-\sigma)/2
\]
is a bijection from two spins to four clock states. Direct substitution yields \(\sigma_x\sigma_y+\tau_x\tau_y=2\cos(\theta_x-\theta_y)\), including the factor two.

For each coordinate, the parity-matched pairs \(a,b\in\mathbb Z/8\mathbb Z\) number 32. The map \((a,b)\mapsto(\theta,\phi)=\pi(a+b,a-b)/4\) has exactly two preimages for each of the 16 ordered four-state angle pairs. Thus its pushforward is the product of two independent uniform clock configurations.

A cosine sum supplies \(2\cos(q\cdot a\pi/4)\cos(q\cdot b\pi/4)\), while a difference supplies \(-2\sin(q\cdot a\pi/4)\sin(q\cdot b\pi/4)\). After conditioning on the common parity vector, the a and b sums factor into identical real sums. This gives DC5. If the number of differences is odd, inversion \(a\mapsto-a\) preserves the parity class and changes the sign of the inner summand, making its sum zero. If it is even, the prefactor is nonnegative and the remaining expression is a sum of squares.

For \(J_e\ge|\kappa_e|\), the exponential decomposition in DC6 has coefficients \(J_e+\kappa_e\) and \(J_e-\kappa_e\), both nonnegative. Expanding it together with the target cosine sum or difference gives nonnegative integrated terms. The finite graph makes the expansion absolutely convergent.

It is essential that the numerator is divided by \(\mathcal Z_J\mathcal Z_\kappa\). Replacing this mixed product by \(\mathcal Z_J^2\) would not prove the normalized assertion. With the correct product one obtains both
\[
\langle f_q\rangle_J+\langle f_q\rangle_\kappa\ge0,\qquad
\langle f_q\rangle_J-\langle f_q\rangle_\kappa\ge0.
\]
Hence the reference character mean is nonnegative and dominates the absolute signed character mean. Global inversion makes complex character expectations real. The argument applies to finite real signed couplings without invoking a signed FKG principle.

## 4. DC7–DC10: all even sets and one fixed Gaussian polynomial

For distinct labels \(A\), \(|A|=2r\), the Fourier coefficient of the Walsh difference is
\[
2^{-r}\left(e^{i\pi\sum\varepsilon/4}-e^{-i\pi\sum\varepsilon/4}\right).
\]
Its magnitude is \(2^{1-r}\) precisely when \(\sum\varepsilon\equiv2\pmod4\). On the other hand,
\[
\sum_{B\subset A,\ |B|\ {\rm odd}}\sigma_B\tau_{A\setminus B}
=2^{2r-1}\left(\prod_{x\in A}\cos\theta_x-\prod_{x\in A}\sin\theta_x\right).
\tag{RDC2}
\]
The Fourier coefficient of the last expression is
\[
\frac12\left[1-(-1)^r\prod_{x\in A}\varepsilon_x\right].
\]
If j is the number of minus signs, its nonzero case is \(r+j\) odd. Since \(\sum\varepsilon=2(r-j)\), this is exactly \(\sum\varepsilon\equiv2\pmod4\). Multiplication by \(2^{1-r}\) proves DC8, including its normalization for every r.

Formal charges may later coincide modulo four. Combining their coefficients can only decrease their absolute value, so working before this identification is a valid upper bound. Repeated physical labels in the powers must be retained through this step; the proof does so.

Jensen with a second replica gives the centered-to-replica bound. The triangle inequality for formal coefficients and DC4 then give the clock-majorant bound. Formula DC8 is a polynomial with nonnegative coefficients in two independent positive Ising replicas. In an even power, each color has even total degree: every factor had odd degree in each color. The ordinary finite ferromagnetic Wick upper bound can therefore be applied in each replica, including repeated labels.

The resulting Gaussian polynomial has covariance \(G_J\) in each of its two independent colors, and coefficient \(2^{1-|A|/2}\). It is the same polynomial for every m. This factor also agrees with EM32 after rescaling that formula's color covariances from \(G_J/2\) to \(G_J\).

There is no pointwise domination of squared spin polynomials here. There is also no comparison with the centered moment under the positive Ising measure. The finite signed-to-clock-to-Gaussian expectation chain is what has been established.

## 5. DC11–DC14: uniform all-p local moment control

Positive free-domain monotonicity gives entrywise \(0\le G_J\le G_c\). Since the majorant polynomial has nonnegative coefficients and every Gaussian Wick expansion has nonnegative covariance products, its even moments increase under this entrywise replacement. A positive-semidefinite matrix ordering between the two covariances is not needed.

Each local comparison polynomial is odd separately in its two independent Gaussian colors. Internal contractions remove pairs within one color, leaving both color degrees odd. Therefore the homogeneous chaos degrees are \(2,4,\ldots,d\); there is no degree-zero component.

For equal total chaos degree k, Wick orthogonality removes internal contractions between the two Wick-renormalized local factors. All remaining k pairings cross from the z support to the w support. Fixed support offsets and the critical infrared bound give the kernel \(C(1+|z-w|)^{-k}\). For k=2, RDC1 and the outer weight sum give variance \(O(L^2N^{-2})\). For \(k\ge4\), the kernel is summable on \(\mathbb Z^3\); the coefficient \(\ell^2\) norm gives \(O(L^2N^{-3})\).

Applying Gaussian chaos hypercontractivity and summing the finitely many degrees yields
\[
\|Y_N-E_\kappa Y_N\|_p
\le C_{T,q}L\left(pN^{-1}+p^{d/2}N^{-3/2}\right).
\]
Taking the next even integer handles all real \(p\ge2\), with constants independent of p, N, the sampling subset, finite volume and dominated signed field. This works for a fixed local support with varying Walsh coefficients as well as a fixed list of local observables.

At fixed source support, bounded local convergence passes the finite-volume inequality to any indicated free-volume subsequential limit. At fixed N, the full coefficient envelope is summable, so source tails have deterministic bounds tending to zero. The Gaussian tails are Cauchy in every fixed \(L^p\) by the same estimates. Neither signed-state uniqueness nor infinite-volume partition-function differentiation enters this passage.

## 6. DC15–DC22: the actual tilted law and its local contact

For every fixed N, the raw sources have finite \(\ell^1\) coefficient norm; their size need not be uniform in N. Their actual exponential tilt is therefore well defined. Local convergence from the critical free state, followed by deterministic source-tail removal, identifies this tilt with the free-volume limit of the perturbed couplings. The common-cutoff clarification ensures every finite approximant is in the dominated domain.

The admissible parameter set is convex, so its segment from 0 to t is available whenever t is. For large N and bounded t the physical couplings remain positive; the signed theorem also covers possible finite-N negative couplings inside the stated absolute domination region.

The NC two-site blocks have disjoint interiors with no interaction or source edge joining them. Each block has eleven touching edges, counting its internal edge once, and ten distinct exterior neighbors. Assigning each touching edge to its unique block gives the exact source decomposition. Conditional on the complete exterior, the block laws are independent under both the original law and the actual physical tilt.

Centering each block under the original conditional law gives a bounded vector \(\xi_{N,B}\). For every fixed integer \(r\ge1\),
\[
\sum_B \|\xi_{N,B}\|_\infty^r\le C_rN^{3-3r/2}.
\]
In particular its local centered log moment-generating function has size \(O(N^{-3}(1+|b_B|/N)^{-8})\). Jensen makes it nonnegative, and the total K is uniformly bounded.

Simultaneous reversal of a block's ten exterior neighbors and its integrated spins preserves every bond observable and the original local kernel. Thus each log action is an even function of ten exterior spins. Its Walsh expansion has degree at most ten and coefficients bounded by the local supremum.

This is precisely an observable to which DC14 applies **under the actual tilted physical law**, whose couplings have already been shown admissible. The fact that K was defined using the original conditional kernel does not alter this: K is a fixed even local function, while the norm is evaluated in the new pair-Ising law. This establishes DC22 and its variance \(O(N^{-2})\).

There is no application of the signed comparison to the effective exterior law Q, which generally has many-spin interactions.

## 7. DC23–DC34: two entropy directions, the pressure sign and contact drift

Integrating the exact conditional block product gives the exterior density proportional to \(e^{t\cdot M+K}\). The pure residual exterior tilt is proportional to \(e^{t\cdot M}\). Consequently
\[
\frac{dQ}{dP}=\frac{e^{-K}}{E_Pe^{-K}}=\frac{e^{-A}}{B},
\qquad A=K-E_PK,\quad B=E_Pe^{-A}\ge1.
\tag{RDC3}
\]
The bounded centered A satisfies \(B-1\le CE_PA^2\). Direct integration of the logarithmic ratios gives
\[
D(P\Vert Q)=\log B,\qquad
D(Q\Vert P)=-B^{-1}E_P[Ae^{-A}]-\log B.
\tag{RDC4}
\]
Since \(E_PA=0\) and \(|A(e^{-A}-1)|\le CA^2\), both entropies are at most \(CE_PA^2\). DC22 proves their \(O(N^{-2})\) bound. Pinsker then gives \(O(N^{-1})\) total variation with the author's stated convention.

Both likelihood ratios are uniformly bounded because K is. The exponential map on this bounded interval is Lipschitz, so the all-p concentration estimate passes to \(dQ/dP-1\). Bounded density transfer gives its reverse version. No exponential integrability of the raw residual source, uniform in N, is used.

Taking \(P\)-expectation of
\(\log(dP/dQ)=K-(\log Z_X-\log Z_M)\)
gives
\[
\log Z_X-\log Z_M=E_PK-D(P\Vert Q).
\tag{RDC5}
\]
The minus sign in DC29 is correct. A deterministic contact in the Q exponent cancels with its normalization.

The bounded conditional cumulant expansion gives \(K=\tfrac12t^{\mathsf T}V_Nt+O(N^{-3/2})\), uniformly over exterior configurations. Substituting in RDC5 proves DC32. If the cubic term is retained, the fourth-order local remainder totals \(O(N^{-3})\); the entropy bound then leaves a guaranteed \(O(N^{-2})\) total remainder, as stated.

Each entry of \(V_N\) is again an even local sum of size \(N^{-3}\) and decay eight. DC14 gives its centered \(L^2\) bound \(O(N^{-1})\) under every intermediate actual law. The raw source has degree two, decay four and \(L=O(N^{3/2})\), so its centered \(L^2\) norm is \(O(N^{1/2})\). At fixed N all sources are bounded; ordinary finite-tilt differentiation therefore gives
\[
\frac d{ds}E_{N,st}V_N=\operatorname{Cov}_{N,st}(V_N,t\cdot X_N)=O(N^{-1/2}).
\]
Integration proves DC34. Its weaker replacement error concerns the deterministic pressure contact. It does not weaken the normalized exterior entropy estimate.

## 8. DC35–DC38: conditional Gaussian shift and all fixed mixed moments

Under the actual tilt, conditional independence persists and the original centered innovation satisfies the exact conditional characteristic identity
\[
E_{N,t}[e^{iu\cdot I_N}\mid\mathcal F_N]
=\exp\{K_N(t+iu)-K_N(t)\}.
\]
For bounded t and u, the maximum block size is \(O(N^{-3/2})\). Each block generating function is therefore uniformly near one on the required bounded complex set once N is large. Its logarithm can be chosen analytically from zero there. This is a finite block statement; it does not assume a zero-free unconditional partition function.

The quadratic expansion yields the mean shift \(V_Nt\), covariance \(V_N\), and a uniform \(O(N^{-3/2})\) exponent error. The exact exponent has nonpositive real part because it represents a conditional characteristic function. The Gaussian exponent also does, since \(V_N\) is positive semidefinite. The segment between the two exponents remains in that half-plane, giving the Lipschitz exponential bound needed to convert the exponent error to a characteristic-function error.

Actual-law \(L^1\) concentration replaces \(V_N\) by \(v_{N,t}\) with error \(O(N^{-1})\). This proves DC37, including multiplication by any bounded exterior record. No tightness of \(M_N\) is needed.

The moment claim is not obtained by differentiating that \(L^1\) characteristic estimate. Instead, the conditional generating function is differentiated at finite block level. Its first two cumulants are
\[
V_Nt+O(N^{-3/2}),\qquad V_N+O(N^{-3/2}),
\]
and every fixed cumulant of order \(r\ge3\) is \(O(N^{3-3r/2})\). All cumulants used in a fixed moment partition are uniformly bounded. The moment-partition formula therefore differs by \(O(N^{-3/2})\) from the Gaussian moment with random parameters \((V_Nt,V_N)\). Those moments are polynomials on a bounded matrix range, and fixed-p concentration replaces \(V_N\) by \(v_{N,t}\) in \(L^1\) at cost \(O(N^{-1})\). Repeated coordinate labels are included.

This checks DC38. It supplies fixed moments of the innovation channel, not uniform high moments of the full raw source or its exterior conditional mean.

## 9. DC39–DC40: matrix normalization and all-real-scale limit

For a block of orientation i, its direction-i touching-edge sum has three terms and each other directional sum has four. The eleven touching edges are each counted once. Free-state translation invariance makes the averaged conditional covariance matrix \(\Gamma^i\) independent of its anchor.

Conditioning on the complete exterior of one block and conditioning on the exterior of the entire block family give the same local block kernel: all ten neighbors are recorded and no other block interacts with its interior. Hence the one-block definition of \(\Gamma^i\) is the correct one for the family covariance.

Replacing every touching-edge coefficient by its leading value \(N^{-3/2}f_j(b_B/N)\) gives per-block covariance error \(O(N^{-4})\) times an integrable envelope. The weighted block count is \(O(N^3)\), so the aggregate error is \(O(N^{-1})\). The offsets within the period-twelve cell are bounded; each of its three oriented block families has density \(12^{-3}\). This explains the sum of three matrices and the single factor \(12^{-3}\) in DC40.

The smooth profiles and their derivatives give the usual \(O(N^{-1})\) Riemann error for every real \(N\ge1\). The cutoff \(|12z|_\infty\le N^2\) has physical radius N and a smaller Schwartz tail. Thus \(v_{N,0}=v+O(N^{-1})\). Combining with DC34 gives \(v_{N,t}=v+O(N^{-1/2})\), uniformly over bounded admissible t.

The matrix v is positive semidefinite; neither nonsingularity nor strict positivity is needed or proved. For each fixed t eventually admissible at all real scales, the limiting channel \(\mathcal N(vt,v)\) follows at the claimed weaker rate. No subsequence is silently substituted for that admissibility requirement.

## 10. DC41–DC42 and the failed extensions

For the physical symmetrized pure trace-free source, absolute summability permits shifting the edge-anchor sums. The sum of all coefficients is the discrete sum of the trace, which is exactly zero. Admissibility from the homogeneous critical coupling forces each perturbation coefficient to be nonpositive. A summable nonpositive family with zero total is identically zero.

Therefore a nonzero **physical** pure trace-free tilt cannot lie in the weakening domain. A parameter vector whose physical coefficients vanish is not a counterexample. Adding a thermal weakening source changes the deformation, as the author says. This obstruction prevents a claim that the present entropy argument solves unrestricted tensor response at the critical point.

The triangle shortcut failure can be checked without enumeration. For an edge in a three-cycle with high-temperature parameters \(t_1,t_2,t_3\),
\[
G_{12}=\frac{t_1+t_2t_3}{1+t_1t_2t_3}.
\]
Setting all three to \(1/2\) gives \(2/3\) and variance \(5/9\); changing the first to \(-1/2\) gives \(-2/7\) and variance \(45/49\). Thus a centered positive-Ising-moment comparison would already fail on this finite graph. This is not a counterexample constructed in the homogeneous infinite critical cubic model.

The author's older reference-law rare-event warnings are not bypassed using polynomial moments alone. DC adds an actual tilted-law domination hypothesis and uses it exactly at DC22. No differentiation of the final real total-variation estimate, no uniform complex unconditional pressure control, and no critical spin-field conclusion follows from the stated results.

## 11. Calibration provenance and verdict

The author [script](../check/dominated_contact_check.py), blob `28ea72be5a4902c3ed3cbec8e56ecfaedb6b1f41`, and [output](../check/dominated_contact_check.json), blob `520c55e9d487960594607809c7676d3f9ad2c73e`, were inspected in full. The code checks 84 formal charges on sets of sizes 2, 4 and 6, and 48 signed four-cycle moment chains using one ten-monomial Gaussian polynomial. All probabilities and Wick calculations use exact rational arithmetic. The output records the triangle failure above. Its embedded script SHA matches the script bytes. No new execution by this reviewer is claimed.

The accepted mathematical advance is the same-polynomial, all-p extension to dominated signed couplings and its application to contact concentration under the actual finite physical tilt. The bidirectional entropy estimate and shifted conditional Gaussian channel then follow from exact conditional identities. The trace-free obstruction is an equally necessary part of the result's scope.

**Final verdict:** DC1–DC42 pass at the frozen fingerprint after the resolved \(q>3\) clarification and the verified common-cutoff passage. The original positive Binder amplitude, fixed-power non-Gaussian spin-field law, stress-scale estimates and conformal covariance remain open.
