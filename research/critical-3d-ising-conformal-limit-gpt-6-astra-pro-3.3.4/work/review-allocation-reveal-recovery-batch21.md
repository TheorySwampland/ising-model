# Non-author review of allocation reveal and recovery

Ising 3.3.4, batch 21. Reviewer: audit_scale, 2026-10-08 UTC. **Verdict: PASS in the stated finite-model and fixed-source critical scopes. No mathematical revision is requested.**

The reviewer did not contribute to AR, its physical finite-history construction, its nonphysical block-event family, its dimer application or its executable. The coordinator's dimer contribution is credited as development rather than review. This reviewer authored the separate LL manuscript, which is not a premise of AR and is not independently reviewed here. The earlier MR/MS/RL review is a separate completed action; it is not counted again merely because AR adopts those inputs.

The new decomposition, the genuine conditional 2J example, the strictly positive source perturbation and the dimer inequality were independently reconstructed. The full frozen main manuscript, new Python file and recorded result were read. The new checker was executed exactly once from a temporary copy, and the generated result is byte-for-byte identical to the author result. No frozen author file or old mathematical review was changed.

## 1. Frozen objects and actual source-reading scope

All current-unit paths below are relative to this unit. Git identities were recomputed with the standard blob header and the exact bytes.

| Object | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| work/allocation-reveal-recovery-batch21.md | 24,171 | bb3f1240b91b5e6a17f3b00e199d1f230017edd5 | 69b542f986e2c77a89ecf0bb82f6fb3cbde8827bc75443971d3b01566e9f3bdc |
| check/allocation_reveal_recovery_batch21.py | 9,950 | 2c47bfc65caeb5af73e6c6bcceab16a79e7f0f03 | 7b746ee92b876c0bf535411d9bd526c087a67297e81b42a577d4c6c907fcc54c |
| check/allocation_reveal_recovery_batch21_result.json | 13,717 | 5132aed2a4087120bba981ec5b5af833c6e15827 | 882296def5e0873e229bb639dfa1929ba48f584e6c23596b2f8785c93c99bd49 |
| imported check/replica_recovery_ceiling_batch20.py | 10,956 | b32b230ce40f1619cb8a1667c424f6c8c75ee56f | 53a667fe20f8d92a49b0439f84ad7baa9a4acd5bf85013bf92c01171e32fa15b |
| input check/replica_recovery_ceiling_batch20_result.json | 34,419 | 81b775715a53fd186921157c2e722e54f2222309 | 96d956661b3c22d284ceeffaff204041efa4598070212125db7a325302321c3f |
| check/allocation_reveal_recovery_batch21_independent_stdout.json | 390 | baf82a7601b9bda234331e782d49f20be1b87546 | c81e2a6a17b81792bd93af11960b3b05da76f4d70689e6868262d577863dbdb2 |

The last row preserves the actual one-line stdout of the independent execution, including its terminating newline. It is separate from the author's full result. The independently generated full result remains in the temporary review directory and has the same 13,717 bytes and SHA-256 as the third row.

The complete MR v2 manuscript was freshly reread; its unchanged SHA-256 is 6b30388557bce77aaa1b0756fe4fea56fd75947d3f52ec098a7452191d742e0a. MS1, MS7–8 and LO2–3 were reused as already reviewed definitions and finite projection facts, rather than claimed as newly independently reviewed theorems in this action. Their relevant formulas are also obtained directly in the calculations below.

At the immutable main checkpoint dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef, the reviewer fetched and fully read

- research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md, blob a80f73033dfcb39047a21e33364d5980e2d33ef0.

This includes the source normalization, pinned allocation association consequences, actual query budgets, common even mode, finite-observation identities and the finite-boundary argument for complete-allocation source factorization. Its underlying colored-cluster nonpercolation theorem remains an explicitly adopted predecessor input; that entire original proof and the HJK paper were not freshly opened by this reviewer. The CC source's blob bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8 was checked against the same remote tree, but its complete body is not claimed as freshly read during this review. The original current/sign identification is adopted through the fully read MR and query-bridge source theorem. No stronger unreviewed coupling statement is inserted.

The imported RL module had been fully reviewed earlier. Here its exact unchanged identity, imports, spin_law function and guarded main were checked again. All nine graph inputs and all 26 source vectors in the frozen fixture JSON were inspected. This is not a fresh replay or review of every earlier high-degree RL polynomial test.

## 2. Physical densities and the two history laws

With q=στ, substituting τ_x=q_xσ_x into the original two-replica Boltzmann exponent gives

\[
 \sum_{xy}J_{xy}\sigma_x\sigma_y(1+q_xq_y).
\]

Thus the conditional spin law has coupling 2J precisely on agreement edges and no interaction across the two colors. The finite conditional law factors between those domains. This verifies AR4 directly. Positivity of same-color correlations gives

\[
 m=(A_++A_-)/C\ge\sum_xw_x^2/C>0.
\]

The physical source theorem gives the deficit normalization 1−E(fg), while conditional Jensen applied to (X²+Y²)/(2C) gives E m²≤2−δ. The retained even density is therefore a genuine part of the source experiment. Neither the physical moment denominator nor the conditional coupling has been changed.

At an ordinary history of unrevealed allocation bits, the history density under the sign-output mixture is m_t relative to the original allocation history law μ. Consequently the next-bit probability is p_t^ν=p_tm_t^+/m_t, and the posterior is d_t/m_t. Independent policy randomization does not change the initial density or posterior; one can condition on that seed. Pinned-history association supplies the two response signs used in AR7. Adaptive histories are actual cylinders determined by their observed bits and policy, rather than conditions on unobserved current geometry.

For child data (m_+,d_+) and (m_−,d_−), write p for the μ probability of the plus child. The reviewer independently obtains

\[
 p\frac{d_+^2}{m_+}+(1-p)\frac{d_-^2}{m_-}-\frac{d^2}{m}
 =\frac{p(1-p)(d_+m_--d_-m_+)^2}{mm_+m_-}
 =\frac{p(1-p)m}{m_+m_-}(\Delta d-r\Delta m)^2.
\]

This is the μ-history increment i_t. The actual conditional sign-law martingale variance increment is i_t/m_t. AR10–12 retain exactly that distinction.

Telescoping E_μ(f_tg_t) yields the original simultaneous-response cost sum. Telescoping E_μ(d_t²/m_t), or equivalently the ν-posterior variance, yields the total explained sign variance. The initial posterior is zero because the sign is fair. The reviewer therefore confirms AR8 and AR11, including their different normalizations and their finite terminal observation scope.

## 3. The new residual is exactly nonnegative and is not an even-variance increment

Expanding the following identity proves it without a conditional independence assumption:

\[
 (\Delta d-r\Delta m)^2
 =(1-r^2)\bigl((\Delta d)^2-(\Delta m)^2\bigr)
 +(r\Delta d-\Delta m)^2.
\]

Multiplication by the actual positive prefactor p(1−p)m/(m_+m_−) gives AR13. The first square difference is precisely c_t/[p(1−p)], with nonnegative sign from the increasing/decreasing responses. The second term is a separate nonnegative square. Summing over the original μ histories proves AR14, with no law substitution.

The text correctly does not identify this residual with the variance of m_t. For example if m is identically one then Δm=0, yet the residual is r_t²c_t; the sum still gives i_t=c_t. Initially, color symmetry instead gives r_t=0 and Δm=0, so the first deterministic query has no residual. These checks verify both the first-query agreement and the failure of extending that cancellation to later pins.

AR14 is a decomposition, not a payment estimate. Finite energy for the next bit controls its Bernoulli probability; it does not bound either response slope or the normalization square by the simultaneous cost. The subsequent physical example addresses exactly this missing implication.

## 4. The genuine finite-history obstruction and its positive-source limit

The reviewed graph is the three-site path a−v−b and an isolated c, at tanh J=1/3. Its conditional agreement coupling has tanh(2J)=3/5. The source first has weights one at a,b,c and zero at v. Direct original-spin covariance gives C=29/9.

After q_a=q_b=+ and q_c=−, the two queried outcomes have conditional source variances

\[
 (A_+^-,A_-^-)=(2,1),\qquad
 (A_+^+,A_-^+)=(68/25,1).
\]

These values follow from the path correlation (3/5)² in the plus domain and the unchanged isolated minus source. In particular Δf=36/(25C) and Δg=0. This uses the true conditional 2J model; replacing it by J would give incorrect fractions.

There is also a direct independent check of the history weights. On the original tree, the allocation edge correlations are t²=1/9, so its q probability is

\[
 \mu(q)=\frac1{16}
 (1+q_aq_v/9)(1+q_vq_b/9).
\]

The two history atoms therefore have masses 16/324 and 25/324, respectively, and the history has probability 41/324. This gives p=25/41. Equivalently their agreement-domain partition-function ratio is cosh²(2J)=25/16. The independently reconstructed posterior data are

\[
 r_-=1/3,\quad r_+=43/93,\quad
 r=59/141,\quad m=1269/1189,\quad p^\nu=31/47.
\]

Their actual conditional ν variance multiplied by m is

\[
 m\,p^\nu(1-p^\nu)(r_+-r_-)^2
 =\frac{6912}{1732373}>0.
\]

Since c_t=0, the same value is the residual. This verifies the corrected frozen AR18 fraction from domain variances and exact history probabilities, independently of the new replica enumerator. The history probability is not set to one in an annealed sum.

For weight ε>0 at v, the variance and all four agreement-domain variances in AR19 are correct. In particular

\[
 C_\varepsilon=29/9+4\varepsilon/3+\varepsilon^2,
 \qquad -\Delta g=2\varepsilon^2/C_\varepsilon,
 \qquad \Delta f\longrightarrow36/(25C)>0.
\]

The original allocation law and its history probability do not depend on ε. Therefore c_t is a positive constant times ε² to leading order, whereas i_t and the residual tend to the strictly positive AR18 value. All coefficients are strictly positive for ε>0. This proves the nonexistence of the asserted pointwise constant depending only on the fixed graph and couplings. It is not a conclusion inferred from merely testing two small ε values.

As an additional bounded arithmetic check, the reviewer calculated the domain-variance formulas with rational arithmetic at ε=0,1/10,1/100, without importing the author's reveal functions. They agree with the three frozen local-history result rows. The calculation is saved temporarily as allocation-reveal-review-batch21/independent-agreement-variance-check.json.

The scope limitation is essential and accurately stated: this disconnected finite graph and changing source are not the prescribed critical lattice and Gaussian source. A single bad history does not defeat every annealed inequality, because other histories retain their own deficit costs. The proof rules out the stated source-uniform pointwise estimate and nothing stronger.

## 5. The diluted block-event comparison is nonphysical and satisfies the claimed budgets

The product allocation model has independent blocks of k fair bits. Inclusion–exclusion gives the displayed p and j in AR21: a block cannot be both all plus and all minus. Minimality of b gives 1/2≤p<(1+s)/2. For s=2^−k, the integer 1/s suffices for b because (1−s)^(1/s)<1/2. The numerator difference in D_k is strictly positive and at most bs²; division by p²≥1/4 gives AR22. Also D_k≤1 follows directly from j≥0. Thus the endpoint k=1 is allowed, and no denominator degenerates after 0<α<1 dilution.

The reviewer confirms each separate property used:

- The product law stays associated under arbitrary allocation pins, and each still-unobserved bit has base probability one half. The source densities have opposite monotonicity and color interchange symmetry.
- Dilution makes the densities and all conditional densities lie in [1−α,1+α]. Applying this to the two child mixture densities gives the stated ν finite-energy interval for every actual history, not just for unconditioned single bits.
- For a mean-one variable bounded by two, its ℓ-th moment is at most 2^(ℓ−1). This proves all the factorial and odd-double-factorial bounds in AR27, not only the degrees checked by the program.
- The identity E m²+D=1+E d² and |d|≤α proves AR28. The extra f and g second-moment bound follows from their upper bound two and D≤1. Opposite association applied to f² and g or g² proves the displayed convenient mixed bounds. None uses a physical spin representation.

On A△B the value of m is 1−α+α/(2p), and |d|=α/(2p); elsewhere d=0. Consequently direct summation yields

\[
 \Theta_{k,\alpha}^{\rm all}
 =\frac{\alpha^2(p-j)}{p[2p(1-\alpha)+\alpha]}
 =\frac{\alpha^2(1-p+D_kp)}{2p(1-\alpha)+\alpha}
 \longrightarrow\alpha^2/2.
\]

Meanwhile the total unweighted deficit cost is α²D_k→0, and the first coefficient in AR13 is bounded by (1+α)/(1−α)². Thus that weighted cost tends to zero and the residual sum tends to α²/2, proving AR30 for any complete reveal. This is a rigorous family limit rather than an extrapolation of k=1,2 test outputs.

The manuscript labels the comparison nonphysical at its construction, result and recorded-output levels. In particular it does not supply a source X=w·σ, an actual covariance matrix satisfying the original Ising structure, or a counterexample at criticality. It correctly demonstrates only that the explicitly listed association, finite-energy and density budgets are insufficient by themselves.

## 6. The independent-dimer calculation keeps the true output matrix

For one dimer, C_1=2(1+t) and E X_1⁴=8(1+t). Additivity of fourth cumulants for n independent physical dimers gives

\[
 \delta_n=\frac{1+3t}{2n(1+t)},\qquad
 k_u=\frac{1+t}{2n}.
\]

The actual tilted output matrix has off-diagonal entry t²+(t−t²)/n within each dimer. This follows by keeping the source-induced fourth moment: the own-source block contributes C_1 and each of the other source blocks contributes C_1t, followed by the required original factor G=t and division by nC_1. Entries between different dimers vanish because their original G entry is zero. This is a matrix statement, not an assumption that the whole tilted output law factors into independent blocks.

The signal vector is constant on each two-site block. Inverting its symmetric eigenvalue therefore gives AR33. Cross multiplication shows the difference from δ_n is positive exactly when

\[
 t(1-t)[2nt-(1+3t)]>0,
\]

which is the condition stated for 0<t<1. At n=4,t=1/3, the independently reconstructed values are 4/21 and 3/16, with difference 1/336. This refutes only the coefficient-one finite-model guess, and the manuscript correctly retains all the listed stronger unresolved possibilities. The coordinator and author are development contributors to this calculation; the present reconstruction is the non-author check.

## 7. Fixed-source critical passage and its exact prerequisite

For fixed finite source and finite observation, the source densities are ratios of finite replica-moment numerators and positive allocation-cylinder probabilities. Free-box passage gives the actual specified state. At a fixed summable Gaussian source width, deterministic source tails control all bounded replica polynomials, so source truncation can then be removed. No uniform rate in the source width is implied.

For complete countable allocation, the adopted peer theorem proves the source factorization using a finite FK boundary approximation and averaged colored-cluster nonpercolation. It does not merely commute finite conditional independence with conditioning on infinitely many bits. The reviewer read this source theorem's complete argument; its antecedent nonpercolation proof remains an explicitly retained input. The extension from finite to a fixed summable source uses the same bounded source-tail passage.

Bounded fixed-source martingale convergence then gives δ_K↑δ along a deterministic exhaustion. Under the actual mixture law, the posterior is a bounded martingale and its squared norm increases to the full-observation value. All terms in AR14 are nonnegative, so monotone summation legitimately extends that identity. This proves the asserted fixed-source statement without revealing the marks, assuming a uniform cluster tail, or making a simultaneous infinite-component coupling claim beyond the adopted finite-observation law.

## 8. Independent executable verification and preservation

The reviewer copied exactly the frozen AR Python file, the unchanged RL module and the frozen RL fixture JSON into the separate directory

    /workspace/scratch/8e5a123ef71e/allocation-reveal-review-batch21/

and executed once:

    uv run --offline python allocation_reveal_recovery_batch21.py

The exit code was zero. The output result equals the author JSON byte-for-byte, with the SHA-256 in §1. The raw stdout has been preserved separately in this unit's check directory and is bound there. No author result was overwritten. The imported module's executable main is guarded; only spin_law is imported, so the old RL checker is not rerun as an import side effect.

The new program constructs exact original spin weights as products of 1+t_eσ_xσ_y, then aggregates actual independent replica atoms to obtain each allocation density. Its reveal tree conditions on the same allocation rows and correctly multiplies each node increment by its base history mass. Both telescopings, the ν posterior probability and the decomposition are checked using Fraction arithmetic. The dimer test separately reconstructs its physical moments and output matrix entries from original spins. The abstract block-event rows are marked nonphysical.

| Reproduced scope | Count |
|---|---:|
| Original physical replica atoms, including the three local-history source choices | 6,776 |
| Full ascending/descending reveal orders | 64 |
| Reveal nodes | 988 |
| Comparison factorial moments, degrees 1–8 | 48 |
| Comparison finite-energy checks with all other bits fixed | 1,158 |
| Exact block-parameter checks, k=1 through 10 | 10 |
| Genuine four-vertex local-history cases | 3 |
| Original four-dimer spin atoms | 256 |

There are 26 physical fixtures and six nonphysical comparison choices, giving 52+12 full orders. The 228 zero-cost positive-information nodes in the combined output are not all labeled physical and are not critical examples. The complete-pin finite-energy checks are complemented by the analytic conditional-density argument for all partial histories. The finite k, α and moment-degree tests do not replace the all-parameter proofs in §5.

The author reports four drafting invocations, including two failed hard-coded calibration fractions, and one execution of the final version. This reviewer did not witness or recover the unpublished intermediate artifacts and does not certify their exact edit history. What is independently established here is the frozen corrected fraction, final code, final output and the one independent replay. No intermediate identity or nonexistent archived draft is invented.

## 9. Licensed conclusion

AR1–34 and the stated fixed-source passage are accepted. The actual query decomposition has a nonnegative normalization residual; true conditional 2J physics does not make it pointwise payable by a source-uniform multiple of simultaneous cost; and the named abstract budgets alone do not force its disappearance. The finite dimer guess fails by the exact amount stated. Each assertion retains its correct physical or nonphysical scope.

The review does not supply an averaged critical Gaussian-source payment, a useful actual recovery lower bound above a sufficient threshold, a uniform positive fourth amplitude, or the original fixed-power full-mesh conformal limit. The author manuscript's pre-review status sentence remains part of its frozen history; this separate document supplies the current non-author verdict without rewriting it.
