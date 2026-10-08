# Independent review of the joint boundary response

Ising 3.3.9, batch 3. Date: 2026-10-09, Asia/Shanghai. Reviewer: boundary-scale branch. Reviewed the complete [joint-boundary-response.md](../work/joint-boundary-response.md), Sections 1--9 and JB1--JB24. The review follows a full independent derivation of the reflected-image comparison and the positive scalar coloring proof; it does not treat the manuscript's conclusion as an input.

**Verdict:** the stated common-coupling field bound, fixed signed mixed-moment comparison, joint entire-function comparison, and fixed localized magnetic response transfer follow from the displayed hypotheses. No substantive gap was found. The normalizer remains the actual reference variance \(\Gamma_N\), and the result does not establish its pure-power asymptotic or a non-Gaussian limit.

## 1. One coupling for the complex source family

JB8 is stronger than repeating the positive scalar coupling separately for different probes. Its construction selects a maximal small-cluster mass with respect to one fixed nonnegative envelope \(a\), independently of the later choice of \(b\). This is the needed reason that Fourier integration and evaluation at several probes can use one coupling.

Conditional on the paired FK configurations, write \(a_i=\sum_{x\in C_i}a_x\), \(b_i=\sum_{x\in C_i}b_x\). Since \(|b_x|\le a_x\), one has \(|b_i|\le a_i\), even for complex \(b\). If index \(k\) maximizes \(a_i\), the large-cluster contribution to the difference is
\[
D_C=\epsilon_k\sum_{i\ne k}b_i-\sum_{i\ne k}\epsilon_i b_i.
\]
The small-cluster signs are conditionally independent and fair. Therefore
\[
E(|D_C|^2\mid\omega^-,\omega^+)
=\left|\sum_{i\ne k}b_i\right|^2+\sum_{i\ne k}|b_i|^2.
\]
Triangle inequality bounds this by
\[
(A-a_k)^2+\sum_{i\ne k}a_i^2
=A^2+\sum_i a_i^2-2Aa_k
\le A^2-\sum_i a_i^2,
\]
because \(\sum_i a_i^2\le A a_k\).

Distinct large clusters have independent mean-zero sign contributions. The conditional second moments add, and averaging the FK configuration coupling gives exactly JB9. The small clusters outside the finite box have zero envelope and probe mass, so adding isolated vertices on the common finite graph does not alter the source comparison.

The coloring gives correct Ising marginals: each large cluster takes one of a disjoint family of independent fair small-cluster signs; the maximizing index depends only on the graphs and the fixed envelope. Thus the law of the large signs is also independent and fair conditional on the large graph. No source-dependent sign bias is introduced.

This check confirms the manuscript's important scope distinction: the result is an actual coupling bound for the dominated source family, rather than an unsupported Loewner-order conclusion from entrywise covariance inequalities.

## 2. Image geometry and the envelope budget

For \(x,y\in\Lambda_{\lfloor R/2\rfloor}\), reflection across \(x_i=R\) has separation
\[
|(x-y^{i,+})_i|=|x_i+y_i-2R|\ge R,
\]
and the opposite face is identical after a sign change. The points are strictly inside \(\Lambda_R\) for \(R\ge4N\) and all sufficiently large \(N\). Therefore the scalar image estimate applies without a boundary-endpoint convention.

The required tail covariance bound in JB6 can be obtained directly from MMS:
\[
\sup_{|z|_\infty\ge R}G(z)
\le G(R e_1)
\le \frac{\chi_{\lfloor R/3\rfloor}}{|\Lambda_{\lfloor R/3\rfloor}|}
\le C\frac{\chi_R}{R^3}.
\]
The first comparison uses axial monotonicity and the MMS axial upper comparison; the second uses the inner cube. There is no annular regularity or pointwise critical exponent in this step.

Since \(\rho(u)=(1+|u|_2^2)^{-2}\) is integrable, sampled integrability gives \(W(a)\le C N^3\), independently of \(R/N\). All terms in the source sum have nonnegative weights. Applying the six-image bound, then the sliding infrared comparison and the actual reference variance bound, yields
\[
\begin{aligned}
V_H(a)-v_R(a)
&\le V_\infty(a)-v_R(a)\\
&\le C N^6\frac{\chi_R}{R^3}\\
&\le C\frac{N^4\chi_{\lfloor N\rfloor}}{R}\\
&\le C\Gamma_N^2\frac NR.
\end{aligned}
\]
The replacement of \(\lfloor N\rfloor\) by \(N\) in powers costs only fixed constants for \(N\ge2\). The shape and placement of the fixed reference probe enter its variance comparison constant, not the variable radius ratio.

In particular, the reference probe need not itself be contained in the smaller field box in order to use \(\Gamma_N\) as a common normalization. It is the true infinite reference variance on both sides. The source to which the image bound is applied is the envelope \(a\), which is contained in the inner half-box.

## 3. Fourier integration, tails and field coupling

Every frequency uses \(b_x=a_xe^{-i\xi\cdot x/N}\), so it satisfies the same pointwise envelope condition and uses the same coloring. The second absolute moment is uniformly bounded in \(\xi\). Tonelli is legitimate because the integrand is nonnegative and measurable, and
\[
\int_{\mathbb R^3}(1+|\xi|^2)^{-s}\,d\xi<\infty
\quad\Longleftrightarrow\quad s>3/2.
\]
This proves JB12 in the stated Sobolev convention.

For a shell at radius \(2^jN\), positivity of the covariance bounds any signed or complex source by its absolute envelope. A source of magnitude at most \(C2^{-mj}\) has variance at most
\[
C2^{-2mj}(2^jN)^3\chi_{\lceil C2^jN\rceil}.
\]
Divide by \(\Gamma_N^2\asymp N^3\chi_{\lfloor N\rfloor}\) and use the sliding-scale bound. The normalized \(L^2\) norm is bounded by \(C2^{(5/2-m)j}\), exactly as in JB14. At \(m=4\), summing over dyadic shells above \(R/2\) gives the normalized tail norm \(C(R/N)^{-3/2}\). The same covariance upper bound holds in every finite free graph by GKS. It also holds when an outer finite free graph is extended by independent spins: the added diagonal covariances are one and all new cross covariances are zero, both dominated by the infinite \(G\).

The weighted Hilbert tail bound follows by the same Fourier integration. The triangle inequality in \(L^2(\Omega;H^{-s})\), with an inner error \(O((N/R)^{1/2})\) and two marginal tail errors \(O((N/R)^{3/2})\), gives JB4 after squaring and adjusting constants. No estimate on the cross covariance of the two tails is needed.

At fixed \(N,R\), the maps from full spin configurations to their weighted fields are continuous in the product topology with values in \(H^{-s}\). Indeed each weighted atom has \(H^{-s}\) norm equal to the same constant, and the deterministic omitted-tail norm is bounded by
\[
c_s^{1/2}\Gamma_N^{-1}\sum_{x\text{ omitted}}\rho(x/N),
\]
which tends to zero. Compactness of the spin product space therefore gives a limiting joint field law from the finite outer couplings, and the uniform estimate passes to it. This constructs the required common coupling of fields with the prescribed first marginal and the finite free second marginal.

No measurability of a joint coupling across all values of \(N\) is needed: the uniform pointwise bound for every real \(N\) supplies the convergence statements. For each fixed \(N\), the outer-volume limit is taken first.

## 4. Hilbert topology and tightness statement

The map \(T\mapsto\rho T\) identifies \(\mathcal H_s\) with the separable Hilbert space \(H^{-s}\). Its inverse multiplies by the polynomial \(\rho^{-1}=(1+|u|^2)^2\), which maps continuously into the strong dual \(\mathcal S'\). In particular, for every bounded set \(B\subset\mathcal S\),
\[
\sup_{f\in B}|T(f)|
\le \|T\|_{\mathcal H_s}\sup_{f\in B}\|f/\rho\|_{H^s},
\]
and the second factor is finite.

The manuscript correctly distinguishes uniform second moments in \(\mathcal H_s\) from tightness in the same norm. Its weaker space is justified by the compact operator
\[
T\mapsto (1+|u|^2)^{-1}T:
H^{-s}\longrightarrow H^{-s-1}.
\]
For a compactly supported smooth multiplier, local Rellich compactness gives this assertion. Approximate the displayed multiplier by such cutoffs. The tails and finitely many derivatives tend to zero in supremum norm, so the associated Sobolev multiplier norms tend to zero. The full multiplier is therefore a norm limit of compact operators. This is an independent functional-analytic check of the compactness argument; no separate cell-gaussianization conclusion is used.

Consequently the field comparison is meaningful in the specified Hilbert metric, and also implies closeness in the weaker Hilbert space and in \(\mathcal S'\). If one of the field families converges in the stated topology, this closeness transfers its limit. The manuscript does not infer uniqueness or a full-sequence limit from the uniform second moments alone.

## 5. Signed moment and complex-source estimate

At finite volume, every even spin monomial has nonnegative expectation by GKS. Expanding \(M(f)^{2k}\) and taking absolute values of its coefficients therefore bounds it by the corresponding moment with source \(|f|\). For the positive source, the canonical-product coefficient inequality gives the Gaussian moment bound. This is the correct coefficient argument; ordered real moment generating functions alone would not justify it.

The \(|f|\) variance budget is finite because \(m>5/2\) makes the series in JB14 summable. Thus JB18 has the stated seminorm dependence. At each fixed \(N\), the Schwartz source is absolutely summable on the lattice, hence the observable is bounded. Source truncation and outer free-volume limits preserve every moment estimate. Spin symmetry and the nonnegative even moment series give JB19, with no GHS application at a mixed-sign field.

For JB20, telescope the product under the common coupling. Cauchy--Schwarz gives the \(L^2\) norm of the difference factor, and Hölder gives the \(2(k-1)\)-moment norms of the remaining factors. JB17 and JB18 then supply precisely one factor of \(\sqrt{N/R}\) and the product of the displayed probe seminorms.

For JB21, define the real combined probe \(h=\sum_j(\operatorname{Re}z_j)f_j\). Its seminorm obeys
\[
p_m(h)\le\sum_j|\operatorname{Re}z_j|p_m(f_j).
\]
Apply Cauchy--Schwarz to the integral identity for \(e^U-e^W\). Hölder between the two coupled marginals bounds the exponential of \((1-t)\operatorname{Re}W+t\operatorname{Re}U\); JB19 controls both endpoints. The square root then gives the stated exponent with constant \(C_m\). The \(L^2\) source difference contributes \(\sum_j|z_j|\|f_j/\rho\|_{H^s}\sqrt{N/R}\). This proof works on every compact complex polydisk and does not require any zero-free neighborhood.

Each generating function is entire for fixed \(N\) because the source is absolutely summable and the spins are bounded. Cauchy estimates for the difference on a slightly larger compact polydisk consequently transfer each fixed derivative with the same rate.

## 6. Localized magnetic tilt

Both tilted laws in JB22 use the same physical source \(g(x/N)/\Gamma_N\), with the second source restricted to the finite box. For fixed Schwartz \(g\), the infinite field is absolutely summable at each \(N\), so the first law is the actual Gibbs tilt of the prescribed original state. No frozen FK boundary law enters the comparison.

Jensen and the original spin symmetry give \(Z_X,Z_Y\ge1\). The observable difference term in JB23 is bounded by
\[
\operatorname{Lip}(F)
\|X_N-Y_{N,R}\|_{L^2(\mathcal H_s)}
\left(Ee^{2X_N(g)}\right)^{1/2}.
\]
The exponential difference term has \(L^1\) size \(O_g(\sqrt{N/R})\) by the same integral identity as JB21, before taking absolute expectation. For the normalizer term,
\[
\left|
\frac{E[F(Y)e^{Y(g)}]}{Z_X}
-\frac{E[F(Y)e^{Y(g)}]}{Z_Y}
\right|
\le\|F\|_\infty\frac{|Z_X-Z_Y|}{Z_X},
\]
so the lower bounds on the normalizers are sufficient. This establishes JB23.

For JB24, add \(g\) as one more joint source and differentiate at its fixed real coordinate. JB21 and Cauchy's formula bound the differences of the response numerators. The individual numerator is uniformly bounded by Cauchy--Schwarz, the exponential estimate for \(2g\), and the fixed even moment bounds. Thus multiplying by the normalizer difference does not create an uncontrolled factor, and division by \(Z_X,Z_Y\ge1\) yields the displayed response-moment rate. Centered susceptibility then follows by subtracting products of the already controlled lower moments.

The fixed-Schwartz condition is essential to the uniform constants. The proof does not give a bound uniform in a spatially constant field on larger and larger physical supports.

## 7. Final scope

The reviewed manuscript proves a finite-free-domain approximation of the full normalized field, its fixed signed mixed moments, and its actual localized magnetic response with a uniform physical-radius error. This substantially strengthens the scalar boundary mechanism.

Its normalization is still \(\Gamma_N\). No estimate in the proof implies convergence of \(\Gamma_N/N^{3-\Delta_\sigma}\), a positive finite free fourth deficit, a bounded normalized Lee--Yang zero, or conformal covariance. Those remain independent inputs. The reviewer found no hidden use of them.

No additional numerical test was needed for this review. The points at risk were the common coloring, reflection geometry, Hilbert tail passage, signed-source coefficient argument, and tilted normalizers; each was checked analytically above.
