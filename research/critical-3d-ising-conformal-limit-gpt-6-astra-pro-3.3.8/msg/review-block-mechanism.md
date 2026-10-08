# Independent review of the joint-scale cluster approximation

Date: 2026-10-08 UTC. Reviewer: the amplitude subagent, independently of the block author. Reviewed manuscript: [block-mechanism.md](../work/block-mechanism.md). This review covers the actual-model statement, the complete finite-`J` proof, the short-cluster deletion, the amplitude correction, and root's stronger short-cluster moment estimate. It does not claim a proof of physical scale-law convergence.

**Decision:** the reconstructed mathematical claims pass. No substantive correction was required. One explicit convention, `N in N`, was recommended because the reference block is `{0,...,N-1}^3`; it does not restrict a claimed all-real-mesh theorem, since the manuscript only uses this block family and its dyadic subfamily. The source quantities and all error constants remain attached to a fixed finite list of probes.

## 1. Review scope and source

The complete initial manuscript was read, not only its summary. The highest-risk claims were then reconstructed without using the author's check script: the `1/6` Taylor constant, stability after inserting a bounded retained-record observable, the signed-direction even-moment bound, polarization, the cutoff error, and the normalizer-coboundary sign. The finite check report was inspected for scope; its tests were not rerun because the general deductions were directly verified and no discrepancy arose.

The primary source [Panis, arXiv:2406.15243v2, Section 1.1](https://arxiv.org/html/2406.15243v2#S1.SS1) was directly opened and checked. Its free Ising prescription, FK connection identity, critical zero magnetization and absence of an infinite critical FK cluster match the manuscript. The critical FK law in this section is in dimension `d>=3`, including the exact cubic model. No theorem about the susceptibility for `d>4`, and no IIC/macroscopic scaling assertion, is imported here.

The block covariance comparison is proved within the manuscript. Its native `chi_N >= c N^(4/3)` derivation agrees with the complete frozen susceptibility proof already independently reconstructed for [amplitude-mechanism.md](../work/amplitude-mechanism.md). The model is held at the original critical temperature throughout. Finite examples elsewhere in the manuscript are checks of inference scope, not counterexamples to the specified critical target.

## 2. Conditional coloring and the moment budget

Conditional on the FK bonds, all clusters are finite and have independent symmetric signs. Every sampled Schwartz coefficient family is absolutely summable. Therefore its cluster-weight vector series is absolutely summable at each fixed observation scale and realization. Its square-sum trace `Q=sum_C ||v_C||^2` is finite, the ordering by norm exists, and positive ties are finite. An enumeration of the lattice gives a measurable tie-breaker.

The same cluster `C` contributes to every coordinate, including the coordinates at `N` and `2N`. Thus the conditional covariance is exactly

\[
\mathcal Q=\sum_Cv_Cv_C^{\mathsf T}.
\]

The off-diagonal physical-scale block cannot be dropped. Conditional Jensen gives `E Q^k <= E||Z||^(2k)`, and the signed-probe Ising pairing bound gives a uniform right side for every fixed `k`. This uses the absolute coefficient envelope of a signed probe; it does not require a signed-probe fourth-cumulant sign.

For two reference block sums of variance one, `E Q^2<=12` follows from `EA^4,EB^4<=3` and `EA^2B^2<=3`. The exact overlap formula and an eight-block tiling give the manuscript's constant `Gamma_N^2 >= N^3 chi_N/64`; the factor is correct.

## 3. The replacement constant and retained-record stability

For a fixed vector `v`, expand `H(W+xi v)` to degree three in the scalar `xi`, where `W` is independent of the variable being replaced. The Rademacher and standard Gaussian moments through order three agree. The fourth-order integral remainder has absolute value at most

\[
M_4(H)\|v\|^4|\xi|^4/24.
\]

Since `E epsilon^4=1` and `E gamma^4=3`, the sum of the two remainder bounds is `M_4(H)||v||^4/6`. No extra dimension factor or a factor two is needed. Complex exponentials admit the same integral Taylor bound in absolute value, so the characteristic-function estimate also has `1/6`.

For fixed bonds and fixed retained signs, the entire background and every remaining color have exactly the independence required for each replacement. Summing the conditional errors is legitimate. For ordered vectors,

\[
\sum_{k>J}\|v_k\|^4
\le \|v_{J+1}\|^2\sum_{k>J}\|v_k\|^2
\le Q^2/(J+1).
\]

Consequently conditioning first on bonds **and the retained colors** gives the stated bound pointwise in that retained record. Multiplication by any bounded retained-record-measurable `A`, then expectation, proves the stable estimate. The selection is determined by the geometry and the fixed probes, never by the tail signs. The infinite tail is handled by conditional `L^2` convergence of the Gaussian sum and bounded-observable dominated convergence; `E Q^2<infinity` controls its annealed error.

This establishes a finite-dimensional joint-law approximation. The finite selected cluster list depends on the declared probe vector; it is not a single finite list asserted to approximate every Schwartz test simultaneously.

## 4. The all-even-moment collision bound

Put `a_i=u dot v_i`. In a conditional scalar moment of order `2k`, every nonzero assignment of labels to cluster indices has even multiplicity at each index. Thus its monomial in the `a_i` is nonnegative even when some `a_i` are negative.

Replacing selected tail signs by Gaussians only increases their even moments. A term can change only when a tail index has multiplicity at least four. Its increase is at most the coefficient after replacing all signs, including retained signs, by Gaussians. In a Gaussian Wick expansion, such an index receives at least two of the `k` pair slots. For each fixed Wick pairing, a union bound over these two slots gives

\[
\binom{k}{2}
\left(\sum_{i>J}a_i^4\right)
\left(\sum_i a_i^2\right)^{k-2}.
\]

There are `(2k-1)!!` Wick pairings. This proves the middle inequality in BC19. The bound by `||u||^(2k) Q^k/(J+1)` then follows from the vector ordering. For `k=2`, the actual fourth-moment gap is `2 sum_tail a_i^4`, while the displayed bound is `3 sum_tail a_i^4`, so the numerical constant has the correct direction.

Taking expectations uses the previously proved `E Q^k` bound. The finite-difference polarization identity in BC21 is valid with repeated coordinate indices: in the formal expansion, inclusion-exclusion kills every monomial omitting one of the `s` label slots; at total degree `s`, the only surviving monomial uses every slot once, with coefficient `s!`. Odd total degrees vanish by simultaneous sign symmetry. This proves every fixed polynomial rate without applying an Ising inequality to a selected tail.

The equal-weight independent-spin example has fourth-moment difference `1/(2J)` exactly. It establishes the claimed sharp order within the retained moment class, with no implication of critical sharpness.

## 5. Short-cluster deletion and the actual geometry

The deletion sigma-field contains the full bonds and all long-cluster signs. Conditional expectation onto it removes precisely the independent colors of clusters whose **full** sup-norm diameter is at most `r`. The squared vector error is exactly the annealed sum of their squared vector weights.

For one coordinate, a contributing pair must have sup-norm separation at most `r`. Its probability is at most the original `G(x-y)`. Taking absolute source coefficients and applying lattice Cauchy--Schwarz to each shift gives

\[
\Gamma_L^{-2}\sum_{\|z\|_\infty\le r}G(z)
\sum_x|f(x/L)f((x+z)/L)|
\le \frac{\chi_r}{\Gamma_L^2}\sum_x|f(x/L)|^2
\le C_f\frac{\chi_r}{\chi_L}.
\]

This is valid for both `L=N` and `L=2N` in the same FK sample; summing gives BC26. No marked cluster mass is replaced by a pairwise distance event in the reverse direction. In particular, this does not delete a cluster of large total diameter merely because the portion intersecting the probe is small.

The original BC27 `sqrt(chi_r/chi_N)` fixed-polynomial bound is correct by a polynomial telescoping identity, Cauchy--Schwarz, and uniform high moments. The stronger revision below is also valid and is useful because it exploits conditional cancellation.

## 6. Independent reconstruction of the stronger ultraviolet rate

This section records the substantive revision proposed by root and independently checked by both the block author and this reviewer. Let

\[
B=\sum_{C:\operatorname{diam}C\le r}\|v_C\|^2,
\qquad Q=\sum_C\|v_C\|^2,
\qquad \eta=\mathbb EB.
\]

Then `0<=B<=Q` pathwise and `eta<=C chi_r/chi_N`.

For `H in C_b^2`, the deleted vector `R=Z-Z^{>r}` has conditional mean zero given the bonds and retained colors. Taylor's formula about `Z^{>r}` cancels its linear term. With the uniform Hessian quadratic-form norm `M_2(H)`,

\[
|\mathbb EH(Z)-\mathbb EH(Z^{>r})|
\le\tfrac12M_2(H)\mathbb E\|R\|^2
=\tfrac12M_2(H)\eta.
\tag{R1}
\]

For scalar degree `2k`, a conditional moment term changes under deletion only if at least one cluster is short. Replacing all other signs by Gaussians bounds its coefficient above. In a Wick expansion, at least one of the `k` pair slots must then receive a short-cluster index. The union bound over that slot proves

\[
0\le
\mathbb E[(u\cdot Z)^{2k}-(u\cdot Z^{>r})^{2k}\mid\omega]
\le (2k-1)!!\,k\,\|u\|^{2k}B Q^{k-1}.
\tag{R2}
\]

Signed scalar weights again cause no problem because only even cluster multiplicities survive. At `k=1`, this is just the exact conditional variance deletion.

There is a uniform exponential moment of `Q`. Conditional Jensen gives

\[
\mathbb E e^{cQ}
\le\mathbb E e^{c\|Z\|^2}.
\]

The Ising signed-envelope moment bound gives a uniform subgaussian parameter for every fixed coordinate of `Z`. Each has a finite quadratic exponential moment for sufficiently small positive argument, as follows either by its even-moment series or by integrating its subgaussian tail. Holder across the fixed finite number of coordinates then makes the last display uniformly finite for some `c>0`. No independence between those coordinates is assumed.

For `0<eta<=1`, split `E[B Q^(k-1)]` at `Q=T`. The lower part is at most `eta T^(k-1)`. On the upper part use `B<=Q` and the exponential moment to obtain

\[
\mathbb E[Q^k1_{\{Q>T\}}]\le C_k e^{-cT/2}.
\]

Taking `T=(2/c)(1+log(1/eta))`, with constants enlarged if necessary, proves

\[
\mathbb E[B Q^{k-1}]
\le C_k\eta(1+|\log\eta|)^{k-1}.
\tag{R3}
\]

At `eta=0`, nonnegative `B` vanishes almost surely, so the moment difference is exactly zero. Polarization gives the corresponding fixed mixed-moment bound. This argument uses only `EB`, `B<=Q`, and a uniform exponential moment of `Q`; it does not silently assume the conditional short-cluster variance itself is bounded by its mean.

For the dyadic cutoff `r_j=floor(2^(2j/3)/(1+j)^p)`, one has `eta_j<=C(1+j)^(-2p)`. To pass (R3) to this deterministic upper bound, use eventual monotonicity of `x(1+log(1/x))^(k-1)` near zero. It would be incorrect to upper-bound `log(1/eta_j)` by a multiple of `log j`, because `eta_j` may be much smaller than its upper bound. The valid result is nevertheless

\[
\eta_j(1+|\log\eta_j|)^{k-1}
\le C_k(1+j)^{-2p}(1+\log(1+j))^{k-1}
\]

for all large `j`. Thus `p>1/2` suffices for the sum of smooth-observable errors and every fixed mixed-moment error. The original same-sample `L^2` **norm** bound is of order `(1+j)^(-p)`, so its summability still requires `p>1`. Squared `L^2` errors only need `p>1/2`. These quantifiers are distinct and correctly preserved in the intended revision.

## 7. The normalizer correction and its quantifier

Write `Gamma_N^>=Gamma_N exp(-eta_N)` with `eta_N=-log(1-q_N)/2>=0`. The two scale defects then obey

\[
e_j-e_j^>=\eta_{2^{j+1}}-\eta_{2^j}.
\]

The sign in BC34 is correct. For the quantitative cutoff family, the upper bound on `q_N` makes the correction absolutely summable. More generally, its signed partial sums telescope exactly to the two endpoint values. Therefore `eta_{2^j}->0` alone transfers convergence of the cumulative signed drift and the finite positive pure-power amplitude. Absolute summability of the one-step correction is a useful proved property of the quantitative family, not a necessary assumption for that equivalence.

The endpoint cutoff `r_N=floor(N^(2/3))` has `q_N->0` from the strict all-scale susceptibility refinement even without a rate. The same exponent and same limiting standard-deviation constant occur in the original and retained normalizer whenever either asymptotic exists. This proof does not first assume that either normalizer is regularly varying.

The hybrid approximation error is summable for each fixed observable with the stated choices of `r_j,J_j`; this does **not** prove that the hybrid sequence is Cauchy. Its retained vectors and its random covariance matrix still change with the physical scale. The manuscript correctly retains this missing estimate.

## 8. The exact failure checks

In the two-spin example with open FK probability `3/4`, retaining one cluster leaves a tail that is zero with probability `3/4` and a symmetric sign with total probability `1/4`. Consequently its variance and fourth moment both equal `1/4`, while its fourth cumulant equals `1/16`. Its random conditional variance is Bernoulli with parameter `1/4`, hence has variance `3/16`, larger than `(2/3)*(1/4)=1/6`. This checks the failure of the proposed tail Lebowitz/conditional-variance inference exactly.

For independent zero-coupling spins, the normalized nested block covariance equals the overlap size `N^3` divided by `N^(3/2)(2N)^(3/2)`, namely `2^(-3/2)`. The mean-square same-sample increment remains `2(1-2^(-3/2))`, while the marginal central limit is unique. The conditional innovation variance is `1-1/8=7/8`. These verify the stated distinction between equality of limiting laws and a vanishing particular coupled increment.

The full random tail covariance in the joint approximation is therefore essential. Neither its concentration about its expectation nor a same-sample Cauchy criterion has been imported into the theorem.

## 9. Accepted boundary

The accepted result is an unconditional finite-scale reduction of any fixed joint probe vector to finitely many explicit cluster colors plus one **random** covariance matrix, with verified short-cluster and rank-tail error. It supplies no non-Gaussianity, no universal moment closure, no pure-power exponent, and no actual interscale convergence of that retained record. It is compatible with a future proof of any of those properties but does not presuppose one.

## 10. Final revised-manuscript check

The complete revised manuscript was read again after the author incorporated the stronger ultraviolet rate and the explicit positive-integer scale convention. The reviewed file is `work/block-mechanism.md`, 31,935 bytes and 566 lines, SHA-256 `5b39e3437bcc1b97a66a16727cc4bfdf7a2506f236bb1aabee1396d01607c6fb`. The revision passes independent reconstruction with the limits stated above. In particular BC10a, BC27a--d, BC28a, BC30, and the endpoint-coboundary paragraph after BC35 are accepted. The manuscript takes `eta` to be any deterministic upper bound for `EB`, so its explicit choice `eta_j=C(1+j)^(-2p)` applies the logarithmic modulus directly and avoids the invalid logarithm comparison discussed in Section 6.

The revised finite diagnostic report was inspected, without rerunning checks for which no new failure risk remained. It records 2,106 exact rational assertions and 1,952 cosine diagnostics across its path and cycle examples, together with the selected-tail and independent-spin counterchecks. These finite calibrations are separate from the analytic argument and supply no inference about the critical three-dimensional limit. No other agent's working file was edited during this review.

Integration note: root removed surplus final blank lines and normalized one TeX spacing token. The reviewed mathematical statements and derivations are unchanged. Final publication SHA-256: `5b39e3437bcc1b97a66a16727cc4bfdf7a2506f236bb1aabee1396d01607c6fb`.
