# Independent review of the common Schwartz fourth-defect scale

Unit Ising 3.3.2; batch 21; 2026-10-07 UTC. Reviewer: the defect/forum investigator, independently of the main proof's author.

Reviewed main manuscript: [schwartz-defect-tangent.md](schwartz-defect-tangent.md), **20,416 bytes**, SHA256 **119352355451b4ae3c70dffff9f93532454b38445d1d94556b9e86f4b8eabf79**. The entire main text SD1–SD23 was read and independently checked. This review binds those bytes; later substantive changes require a new check.

**Decision:** the stated deductions pass, conditional only on the explicitly retained Ising inputs. No new signed-source Lee–Yang theorem, scale-independent amplitude or non-Gaussian lower bound is used. The two multiplication punctuation errors originally present in SD5 were reported and corrected before this binding. The raw file's SD14 defines the same scalar u used in SD15–16; there is no distinct nu parameter.

## 1. Exact source and novelty boundary

The review directly read the earlier [fourth-cumulant matrix proof](fourth-cumulant-matrix-and-field-comparison.md), §1 and §7; [uniform real-tilt cumulant control](uniform-real-tilt-cumulant-control.md), UC16–UC24 including the surrounding limit and analytic arguments; and the opening definitions/envelope and relevant polarization of [surplus four-point weighted comparison](surplus-four-point-weighted-comparison.md). Targeted searches of the own work collection also checked the earlier Lee–Yang whole-field criterion, weighted radial moment work and source-audit record.

The old matrix theorem supplies the fixed-mark positive Hessian, including repeated marks, and the positive-cone fourth-root triangle inequality. UC16–UC24 already supplies the scalar power-sum estimate, positive polarization, factorial order control and \(B^{3/2}\) remainders for Gaussian-gradient insertions. The weighted-comparison note already applies analogous estimates to a weighted endpoint measure. None of these mechanisms is a new discovery in SD.

The present proof makes the envelope simultaneous with one Schwartz seminorm, adds the reverse comparison for every fixed positive probe, and explicitly extracts an unweighted positive tempered four-kernel with its prelimit-covariance correction. These precise combined statements were not found in the examined earlier own main proofs. This is a bounded prior-work check, not a claim of historical novelty. In particular Gaussianity from vanishing fourth cumulants is classical; the main manuscript now explicitly credits Newman's Theorems 8 and 10.

For the concurrent 3.3.3 Gaussian heat/scale bridge, the reviewer checked its displayed source law, GHSC9–10 exponential tightness and symmetric-core estimate, and GHSC11–13 normalization while comparing the scope. The root read that entire primary manuscript. Its Gaussian-weighted four-endpoint **probability** compactness is retained prior work; SD19 is the associated unweighted tempered kernel with additional polynomial-envelope control, not the first normalized four-endpoint extraction of any kind.

This reviewer did not independently reopen every historical paper or the full proofs of all imported Ising inequalities in this review. The primary-source reopening stated in the main manuscript belongs to the root author; the present calculations rely on the already separately audited finite-source statements.

## 2. Integer tiling and the original normalization

At real \(N\ge1\), \(L=\lfloor N\rfloor\) satisfies \(1/2\le L/N\le1\). For \(x=Lk+r\), \(r\in\{0,\ldots,L-1\}^3\),
\[
|k|\le2|x/N|+\sqrt3,\qquad
w_N(x-Lk)\ge e^{-3/2}.
\]
Thus the source contribution indexed by that same cube dominates \(|f(x/N)|\) after multiplying by \(C_s p_s(f)(1+|k|)^{-s}\). The coefficient sum is bounded uniformly in \(N\) precisely because \(s>3\). The resulting sum of Gaussian translates is in \(\ell^1\) at each fixed \(N\); summing coefficients and then the lattice Gaussian gives a finite bound. Increasing partial sums converge in \(\ell^1\), which is sufficient for every fixed moment through order four and hence for \(q\).

SD4 follows by positive monotonicity, the two triangle inequalities and **integer** translation invariance of the infinite state. The normalization in both estimates remains \(V_N\); no translated or envelope variance is substituted. Complex \(f\) enters only through absolute source coefficients at this stage.

For SD5–SD8, a nonzero continuous \(f\ge0\) contains a fixed positive cube. Its lattice sampling contains a translated cube of side \(J_N=\lfloor rN/4\rfloor\) once \(N\) is sufficiently large. On this tail \(J_N/N\) is bounded away from zero and above, with constants depending on the chosen bump. Tiling with these cubes gives a uniformly summable sequence of Gaussian suprema. Consequently
\[
v(w_N)\le C_fv(f(\cdot/N)),\qquad
q(w_N)\le C_fq(f(\cdot/N)).
\]
Squaring the first and taking the fourth power of the second gives the reverse halves of SD6–SD7. Division by \(V_{f,N}^2\), with both upper and lower variance comparisons, is necessary for SD8 and is valid. It is not an automatic consequence of comparing raw fourth cumulants alone.

The constants may depend on the fixed positive probe and its bump, and SD5 onward allows a probe-dependent lower scale. The proof correctly makes no uniform assertion as the bump degenerates or for a signed normalizing profile. It also works at noninteger real scales.

## 3. Cumulant constants and analytic continuation

For \(n=2m\ge4\), the positive scalar canonical product gives
\[
|\kappa_n(M_a)|
=\frac{n!}{m}\sum_j\alpha_j^m
\le\frac{n!}{m}12^{-n/4}q(a)^n.
\]
The Gaussian entire factor contributes nothing at these orders. The inequality \(\ell^m\le\ell^2\) for nonnegative sequences is used only for \(m\ge2\).

For \(n\) positive normalized slots, SD10 has coefficient \(1/n!\). Inclusion-exclusion leaves exactly the \(n!\) ordered terms that use every slot once, including when some source functions coincide. Bounding a subset's fourth root by \(nA_sB_N^{1/4}\) and summing \(2^n\) subsets gives
\[
\frac{2^nn^n}{m}12^{-n/4}A_s^nB_N^{n/4}
\le\frac{n!}{m}(2eA_s12^{-1/4})^nB_N^{n/4}.
\]
Splitting every signed slot into its two positive parts multiplies the count by at most \(2^n\), so \(K_s=4eA_s12^{-1/4}\) suffices exactly as stated. Zero slots are handled separately, avoiding division by zero in the seminorm normalization. There is no assertion of alternating signs for these mixed signed cumulants.

The \(m=2\) specialization gives the \(12K_s^4\) in SD13. Covariance is bounded separately by the \(L^2\) comparison; a higher-cumulant bound is not misapplied to order two.

For complex cylinder parameters, multilinearity and the triangle inequality replace \(\prod p_s(f_i)\) by \(r(z)^{2m}\). Thus the absolute \(m\)-th logarithmic term is at most \(u_N(z)^m/m\). This proves locally uniform convergence on \(u_N<1\), a connected convex open set (possibly a cylinder when zero probes are present).

At fixed \(N\) every source sum is bounded because its coefficients are \(\ell^1\), so the joint MGF is entire. It is nonzero near zero and possesses the usual local cumulant logarithm there. The identity theorem extends the equality
\[
\exp\mathcal L_N=\mathcal M_N
\]
through the connected power-series domain. This independently proves zero-freeness there. A signed or multivariate Lee–Yang zero theorem is not needed. The asserted guaranteed radius has order \(B_N^{-1/4}\); the **quartic approximation** has a small error only on the stated fixed compact parameter sets, not throughout that growing boundary scale.

The remainder is
\(\sum_{m\ge3}u^m/m\le u^3/[3(1-u)]\),
with coefficient \(1/3\). The fourth term is
\(-B_NT_N(F_z^4)/24\), so both its sign and normalization in SD16 are correct.

## 4. Mixed moments and the first correction

The moment/cumulant partition formula retains pair partitions and partitions with exactly one four-block. The latter are indexed uniquely by their four-element subset; the rest of the labels are paired by the Wick polynomial. No further factor \(4!\), pairing factor or ordering factor belongs in SD17.

Every remaining nonzero partition has a block of size at least six or at least two four-blocks. SD11 therefore gives at least \(B_N^{3/2}\) or \(B_N^2\), respectively. For each fixed total order there are finitely many such partitions. Since \(0<B_N\le2\), extra positive powers can be absorbed into a fixed-order constant. Repeated probes do not change this combinatorics. At total order four the formula is exactly the cumulant definition.

SD16 and SD22 subtract the **prelimit covariance**. This is essential: convergence \(C_N\to C\) without a rate does not permit replacing \(C_N\) by \(C\) after division by \(B_N\). The manuscript states this limitation explicitly. Exponentiating the logarithmic correction adds \(O(B_N^2)\), and the remainder divided by \(B_N\) is \(O(\sqrt{B_N})\) on fixed compact source sets, proving SD22.

## 5. Tempered extraction and preserved symmetries

The seminorm-dense extraction is valid. The map \(f\mapsto(1+|u|)^sf(u)\) embeds Schwartz space into the separable metric space \(C_0(\mathbb R^3)\), so the image has a countable dense subset. Diagonal convergence of all pairs and quadruples from that subset extends to all probes using the uniform multilinear bound. No convergence in every Schwartz seminorm of this countable approximation is necessary; convergence in \(p_s\) suffices.

The measure SD19 is positive because the zero-field four-point Lebowitz sign includes repeated lattice sites. The factor \(V_N^2B_N\) equals the actual raw Gaussian fourth defect. Evaluation on \(g^{\otimes4}\) is therefore exactly one. Each compact set has finitely many lattice atoms at fixed \(N\).

The auxiliary function \(a(u)=(1+|u|^2)^{-s/2}\) is positive, has finite \(p_s\) and is lattice-summable for \(s>3\). Although it is not Schwartz, SD3–SD4 were proved for every continuous profile with finite \(p_s\); this is precisely the extension needed for SD20. Positive multilinearity yields its weighted bound without discarding a factor \(B_N\).

Uniform local mass bounds yield a vaguely convergent subsequence of positive Radon measures. Fatou with compact cutoffs passes the weighted bound to the limit. For every Schwartz function \(F\) on \(\mathbb R^{12}\),
\[
\sup_{\text{outside an expanding product cube}}
\frac{|F(u_1,\ldots,u_4)|}{\prod_i a(u_i)}\longrightarrow0.
\]
Multiplication by the common weighted-mass bound controls the tails uniformly, upgrading vague convergence to distributional convergence on every Schwartz test. This also proves temperedness. It prevents the Gaussian normalization mass from escaping at infinity; equivalently one can approximate \(g\) by compact tests in \(p_s\). Thus the limit is nonzero with \(T(g,g,g,g)=1\).

The two extractions are compatible: first extract the forms, then extract a vague measure from that subsequence. Product test limits agree, and density of finite sums of Schwartz tensor products identifies the complete kernel. Positivity on nonnegative four-variable tests follows from the positive measure, while \(T(f,h,r,r)\ge0\) is a distinct consequence of contracting the retained fixed-mark PSD Hessian with nonnegative \(f,h\). It is valid for a real signed \(r\).

For continuum translations, choose the nearest integer vector \(z_N\) to \(Na\). The remaining displacement is \(O(1/N)\), and the mean-value estimate in \(p_s\) is uniform for fixed \(a\). SD13 already controls the **defect-normalized** form, so replacing each translated slot costs \(O(1/N)\) with no factor \(1/B_N\). Lattice invariance then gives simultaneous continuum-translation invariance of the limit. Integer cubic rotations/reflections and slot symmetry pass directly. Full rotations, smooth separated kernels and conformal covariance do not follow and are not asserted.

The resulting \(T\) need not be the fourth Schwinger cumulant of the limiting field when \(B_N\to0\); its normalization changes. The proof is careful about this distinction.

## 6. Gaussianizing sequences and original-target scope

Along a sequence with \(B_N\to0\), the common cumulant bound and covariance convergence give the Gaussian cylinder limit. Pairing supplies all fixed moments and uniform exponential control. The already adopted strong Schwartz-law tightness then identifies the same subsequential field law. Degeneracy in some directions is permitted; \(C(g,g)=1\) prevents the entire Gaussian field from being zero.

Conversely, on an already convergent normalized field sequence, the uniform spin exponential bounds make the fourth moment of the Gaussian probe uniformly integrable, hence \(B_N\) converges. A positive limit gives a genuine fourth witness; a zero limit forces every cylinder Gaussian by the same comparison. Positive limsup produces a non-Gaussian subsequence by tightness; positive liminf makes every subsequential law non-Gaussian. These are valid conditional transfers, not proofs of either positivity condition.

Finally SD23 is an exact substitution at real scales. The four-kernel relation necessarily contains both \((V_{\lambda N}/V_N)^2\) and \(B_{\lambda N}/B_N\). Neither is determined by compactness. The proof therefore supplies no original pure-power amplitude, no all-scale law uniqueness, no signed GS12 primitive and no conformal closure. Its novelty and mathematical scope remain the uniform all-probe comparison and explicitly normalized first correction.
