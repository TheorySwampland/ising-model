# Complete nonparticipating review of the Binder-sensitive full-output density theorem

Adopted in Ising 3.3.3, batch 47. Root read the complete 224-LF author and this complete 208-LF review. RD14 is attributed to this reviewer and independently checked as an algebraic consequence; it is not silently inserted into the historical author. [Exact original](../input/density-and-records/frozen-manuscripts.json) and [coordinating reconstruction](review-density-and-smooth-record-chain.md).

2026-10-08. Reviewer: Ising 3.3.3 audit_current_mixing.

**Verdict: accepted as stated; no mandatory mathematical correction.** I read the entire 224-LF actual author object and independently reconstructed BD1–BD19, including the unrooted Binder interpolation, all ordered repeated labels, matched-density pair cancellation, the stronger-channel tail, countable likelihood convergence, uniform strengths, and both entropy directions.

## 1. Exact object and participation

The reviewed author object is root-matched-density/binder-sensitive-output-density.md:

* 14,132 bytes / 224 LF;
* SHA256 20249e59e3ec931c10828d5c1984a5f853d33cfeb95461f31706dd3501a27f84;
* Git blob cb6dcf8ea559d35912acd9b4d1eb788937adafd6.

The adjacent frozen-v1.json was read, and these identities were recomputed from the actual bytes. No author file was edited.

I did not participate in this density proof or its unrooted interpolation, likelihood application, or strength-coupling derivation. I previously reviewed FO and MG in full, authored the older NK and conditional-Hermite interfaces, and authored some spatial Gaussian-source inputs. Those are upstream roles, not participation in BD. My separate current smooth-linear-record candidate was neither read as a premise nor used to justify any step below. MP's target-residual conclusions are not a premise of BD; its similar strength construction is credited rather than conflated with the density identity.

The accepted theorem remains conditional on the actual original Gaussian-source defect tending to zero along a subsequence of the prescribed SQ sequence. Neither that hypothesis nor the original non-Gaussian conformal limit is established.

## 2. Actual source reading and identity checks

I freshly read all of BD and, directly from the adopted FO object, all of FO1–FO22, including the full pair cancellation, fractional matching-family construction, discrete minimum-spanning-tree proof, positive-source absolute mass induction, and normalization. FO's later all-lower Schur argument is not used by BD and was not freshly reread for this review.

The exact adopted FO file is own work/fixed-odd-degree-binder-budget.md at publication commit 0521c6ce300193d6b20476b7a6943584afec9411: 27,308 bytes / 370 LF, SHA256 62e15d5c89d40906138edc6dde384d68bd8e0428c2895c3309a79917cafde9e7, blob 86757448b5cd6219ddf1c062a62f7247c12813b3. My existing full review was preserved with the adoption; it is not a substitute for the fresh proof reading just described.

MG's complete 356-LF author and my complete 244-LF review were read and frozen immediately before this assignment. Their actual author and review hashes were again checked:

* MG author: SHA256 9edc27196bb871537425f35247475dd4f8b08f702ee7e7295fb85b9806b67dde, blob 07c3e6f2085bc0dad4bbc566dd7fe5249176dff4;
* MG review: SHA256 499d6b7b0cd8acda27d3f85f7cf4667e86b41d31fbd0a41f3591bb0551cd6a8a, blob 4389952d496ef2df64180717dff270bf72067aa9.

The retained MG proof supplies its actual finite Fisher anchor, relative Hessian bound, tilted moments and countable likelihood law. Its same-SQ triangle estimate was independently rederived in that review, including the microscopic diagonals. The primary DSS and the older scalar Lee–Yang and SQ source audits retain their recorded reading boundaries; this review does not claim another full reading of those external papers.

No general CJN higher-cumulant coupling monotonicity, actual-spectator inequality, or unproved labelled RH10 is invoked. Ordinary Wick moment domination and the already proved scalar Gaussian-spectator inequality have exactly the narrower roles shown in FO.

## 3. The absolute unrooted L1 mass and its normalization

For a fixed r>=2, the complete original source is w, the source variance is V, D=-kappa_4(X_w)=2V² delta, and mu_x=w_x/W. All labels are formal and all source sums are ordered, including physical coincidences.

For clarity I reconstructed the absolute-mass induction from FO. Let T_r be the positive weighted sum of the absolute 2r-cumulant. The moment-cumulant identity gives, pointwise in the labels,
\[
|\kappa_{2r}|
\le W_{2r}-S_{2r}
+\sum_{\substack{\pi\text{ proper even partition}\\
                 \pi\text{ not all pairs}}}
\prod_{B\in\pi}|\kappa_B|.
\tag{RD1}
\]
Here the first term is nonnegative by ordinary Wick domination. Summing the same positive weights on all labels makes it precisely the scalar moment deficit. FO19 bounds it by C_r V^(r-2)D. Every remaining partition contains k>=1 non-pair blocks of orders less than 2r. The inductive bound is a constant times V^(r-2k)D^k, which is at most C_r V^(r-2)D because D<=2V². The number of partitions is finite at fixed r. The base r=2 is the nonpositive fourth-cumulant theorem. Thus
\[
T_r\le C_r V^{r-2}D.
\tag{RD2}
\]
No sign of a higher cumulant was used to replace its absolute value, and no mixed-source Lee–Yang assertion was introduced.

The Gaussian coefficients are absolutely summable at fixed R. Finite-support source truncation and the bounded-spin moment-cumulant formula justify passage to the full source after the free-state limit, as in FO. All positive absolute-mass sums also have the stated monotone support exhaustion.

For BD5,
\[
\int F_{r,R}\,d\mu^{2r}
=\frac{1}{(W\lambda)^r}
\sum_{\mathbf x}\prod_jw_{x_j}|\kappa_{2r}(\boldsymbol\sigma_{\mathbf x})|.
\tag{RD3}
\]
Using V comparable to W lambda and RD2 proves BD6 with the actual original delta. This explicitly checks both powers of W and lambda; it is not the different rooted source-fold normalization from FO22.

## 4. Higher integrability survives all clusters and all atoms

FO7's forbidden-pair bound and FO8–FO10 give a finite family of fractional matching diagrams for the squared cumulant. For each such graph, the weighted degree at every formal vertex is two, every edge exponent is at most 2-2/(r+1), and its total edge exponent is 2r.

The argument is valid for arbitrary nonnegative matching weights: choose a matching at the threshold and, for each of its r edges, another threshold matching avoiding that edge. This produces at most r+1 distinct matchings with no common edge. It never requires two disjoint matchings, so there is no higher-order use of the false small-matching shortcut.

Raising the square majorant to beta=1+1/(2r) costs only the finite-family factor. The new diagram has
\[
\max_e a_e\le 2-\frac1{r+1},
\qquad
\sum_{\{i,j\}\subset B}a_{ij}\le |B|(1+1/(2r)).
\tag{RD4}
\]
For two vertices its power-counting margin is at least 3/[2(r+1)]>0. For a>=3 vertices the margin is
\[
3(a-1)-\frac32a(1+1/(2r))
=\frac32a\left(1-\frac1{2r}\right)-3>0.
\tag{RD5}
\]
The smallest allowed r and a give 3/8, still strictly positive.

I rechecked the discrete rooted integration behind this conclusion. Assign each graph edge to the largest-ranked edge along its minimum-spanning-tree path. At every prefix of the tree order, the sum of 3 minus 3/2 times the assigned exponent equals the sum of the strict margins of that prefix's nontrivial components. The Gaussian source's uniform ball bound supplies one factor (t/R)^3 for each constrained child. Passing to differences of ordered dyadic scales gives a product of convergent geometric sums with those positive prefix exponents. Edges of length at least R have kernel one; they do not require a compact spatial support. The minimum scale uses 1+distance and includes exact repeated sites and their Gaussian atomic mass.

The original covariance prefactor (lambda/W) on every edge cancels the prefactor of F^(2+1/r), because the diagram's total exponent after raising is 2r+1. Thus this argument proves precisely
\[
\int F_{r,R}^{\,2+1/r}\,d\mu^{2r}\le C_r.
\tag{RD6}
\]
It is a valid application of the full FO geometry, stronger than merely restating FO18's printed square bound. It does not use a continuum kernel representative at a lattice diagonal.

With p=2+1/r, a=(p-2)/(p-1)=1/(r+1) and b=1/(p-1), one has a+b=1 and a+pb=2. Hölder applied to F^a(F^p)^b proves
\[
\int F^2\le(\int F)^a(\int F^p)^b
\le C_r\delta^{1/(r+1)}.
\tag{RD7}
\]
The same reasoning handles delta=0 directly. Restricting an ordered nonnegative square sum to any observation window only decreases it. Multilinearity then gives BD9 with the factor alpha^(2r). The covariance order r=1 is excluded throughout; no logarithmic square budget has been erased by this proof.

## 5. Exact density Fock transform and cancellation of pair blocks

In a finite window, C=I+A, H=C^-1/2 and z=H(u+Z). Conditional on the actual spins, z has mean Hu and covariance H². Therefore
\[
E_\gamma[\nu(z)e^{t^\top z-|t|^2/2}]
=e^{-\frac12t^\top(I-H^2)t}\,Ee^{t^\top Hu}.
\tag{RD8}
\]
Since I-H²=HAH, this is exactly BD10. The second cumulant of Hu is HAH, so its Taylor logarithm cancels the factor in RD8. Odd cumulants vanish by spin flip and the constant term remains one.

At every fixed degree the resulting coefficient is a finite sum over partitions with even block sizes at least four. This follows from a Taylor identity around zero; it does not presume that an infinite cumulant series converges on a dimension-independent complex domain. The finite spin generating function is nonzero in some neighborhood of zero, which is sufficient for the coefficient calculation.

Application of H to every tensor index contracts its ordered Hilbert–Schmidt norm, because ||H||<=1. For a partition with block sizes 2r_j, the squared tensor-product norm is bounded by
\[
C_n\alpha^n\delta^{\sum_j1/(r_j+1)}.
\]
Symmetrization is an orthogonal projection in the ordered tensor space, and the finite sum over partitions costs a degree-dependent constant. For n<=2m each r_j<=m and every nonconstant term has n>=4. Since alpha and delta are at most one, this implies BD12. Degrees one, two and three are exactly zero, not merely small.

These density tensors are not the rooted target tensors from MP or CH. No root-spectator positivity is used, and normal ordering does not get confused with raw spin projection.

## 6. The stronger experiment and the complete tail

For rho=4, the conditional law of
Y_1=rho^-1/2 Y_rho+sqrt(1-rho^-1)Z'
given the spins is exactly the original weak diagonal channel. The same linear transformation between whitened reference variables is
\[
z_1=Mz_\rho+\zeta,\qquad
M^2=\frac{I+\rho A}{\rho(I+A)},\qquad
\operatorname{Cov}\zeta=I-M^2.
\tag{RD9}
\]
All functions of A commute; M is symmetric with norm below one. Under the Gaussian references, the joint pair (z_rho,z_1) has identity marginals and cross covariance M. Consequently the density at the weak output is the reference conditional expectation of the strong density:
\[
\nu_1(z)=E[\nu_\rho(Mz+\sqrt{I-M^2}Z)]
=\Gamma_M\nu_\rho(z).
\tag{RD10}
\]
There is no target to regress or linear target term to subtract. Hence MP's gradient correction is neither required nor admissible in this identity.

MG applies to the stronger precision with covariance rho A and norm at most 1/16. Its q=2 positive moment has a fixed strict admissible margin. The complete same-SQ triangle trace is at most C rho³ alpha³. Because E nu_rho=1 exactly,
\[
\|\nu_\rho-1\|_2^2=E\nu_\rho^2-1
\le e^{C\alpha^3}-1\le C'\alpha^3,
\tag{RD11}
\]
uniformly in window, radius and strength below alpha_0. The last step uses alpha<=alpha_0, so its constant remains fixed as alpha decreases to zero. Omitting the subtraction of one would lose this useful scale.

Reference conditional expectation acts on the n-th Hermite tensor by M to each index. Since ||M||²<=17/65, one has 3||M||²<1. Thus exact Hermite orthogonality gives
\[
\sum_{n\ge1}3^n\|D_n\|_{\rm HS}^2/n!
\le\sum_{n\ge1}\|D_n^{(\rho)}\|_{\rm HS}^2/n!
=\|\nu_\rho-1\|_2^2.
\tag{RD12}
\]
This does not require hypercontractivity or any estimate uniform in the order of an Ising cumulant. The tail past 2m is bounded by C alpha³ 3^-(2m+1). The bound is conservative about parity, which is harmless. Adding it to BD12 by orthogonality, without a cross-term factor, proves BD3 at finite window.

## 7. Outer limit and full-record L² martingale

The finite matched-channel calculus follows in containing free boxes. At a fixed observation window, the free spin marginal converges to the prescribed infinite state; the output is an explicit finite Gaussian mixture and the matched covariance matrices stay above the identity. The actual higher-cumulant estimates RD2–RD7 are invoked only in that infinite state after the outer limit. There is no claim of monotonicity of these higher cumulants along outer boxes.

At fixed R and alpha, the reference Gaussian finite marginals are consistent principal-covariance marginals. In the unwhitened coordinates on their countable product space, nu_I=dp_I/dQ_I is a mean-one Q-martingale. The MG construction identifies its L1 limit with the actual complete output law and supplies positivity using inverse moments.

At the present uniform small-strength range, MG's order-three moment is admissible and uniformly bounded, since 3 alpha_0<1. Therefore the same martingale is uniformly bounded in L³ and converges in L². More explicitly, its L1 limit is almost surely the martingale limit; the L³ bound makes the squared differences uniformly integrable, and hence gives L² convergence. This proves convergence of E_Q(nu_I-1)² and passes BD3 to the full countable likelihood.

Window-dependent whitenings do not enter this martingale argument. They are only a device for computing the finite scalar integrals, which are unchanged by invertible coordinate transformations. No random Gaussian record is treated as an ell² vector. The stronger precision is auxiliary; the final countable law still has the exact original weak precisions.

## 8. Uniform strengths and entropy conclusions

For fixed m, the full inequality implies
\[
\sup_{0<\alpha\le\alpha_0}\chi^2(p_{R,\alpha}\Vert Q_{R,\alpha})
\le C_m\alpha_0^4\delta_R^{1/(m+1)}
+C\alpha_0^3\,3^{-(2m+1)}.
\tag{RD13}
\]
On a specified Binder-vanishing subsequence of the same SQ list, take its R limit first with m fixed, then m to infinity. This proves BD4 even though no bound on the growth of C_m is available. No small-strength floor and no rate for delta are required. The reference may depend on both R and alpha, since each comparison is within its own exact probability space.

For clarity, an optional stronger direct consequence of the stated estimate is
\[
\sup_{0<\alpha\le\alpha_0}
\frac{\chi^2(p_{R,\alpha}\Vert Q_{R,\alpha})}{\alpha^3}
\longrightarrow0
\tag{RD14}
\]
under the same conditional scale hypothesis: divide BD3 by alpha³ and bound its first remaining alpha by alpha_0. This is an algebraic observation, not a required repair or a new premise of the reviewed theorem. The frozen author asserts the weaker BD4 and is correct.

The total variation convention and Cauchy–Schwarz give one half the square root of chi-square. Since log x<=x-1 and E_Q nu=1,
D(p||Q)<=E_Q nu(nu-1)=chi-square. MG's inverse second moment is bounded uniformly across this same strength interval. Finally
\[
E_Q|\log\nu|
\le \{E_Q|\nu-1|^2\}^{1/2}
     \{E_Q(1+\nu^{-1})^2\}^{1/2}
\le C\sqrt{\chi^2}.
\tag{RD15}
\]
This proves the reverse relative-entropy bound as well as finiteness of that entropy. Positivity of the full density is already established, so no logarithm on a hidden singular component is being ignored. Both entropies and TV vanish with the declared uniformity.

## 9. Scope of the accepted conclusion

The actual complete noisy output becomes close to the Gaussian law with its own covariance under the stated Binder-vanishing hypothesis. This is a full countable-output conclusion, not just convergence of fixed cylinder marginals. It preserves the interacting spin prior and the original Gaussian diagonal experiment.

It does not prove that delta tends to zero, identify a limiting covariance, prove spin-law TV convergence, or establish erasure-law TV equivalence. Data processing transfers TV to a separately verified Markov degradation, but does not identify another experiment automatically. An unsmoothed latent target is absent from this output vector; posterior statements for arbitrary nonlinear functions of it do not follow from this theorem without an additional joint-law argument. The original plane/boundary CP17 and complete conformal-limit target remain separate.

All BD1–BD19 are accepted within these limits. The author and peer files remain unchanged. Exact author, input and review identities are preserved in the adjacent manifests.
