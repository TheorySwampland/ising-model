# Batch 034 — Sparse plane information at the original critical law

**Unit: Ising 3.3.7. Date: 2026-10-12 UTC. Mathematical contributors: root and audit_response.** This is the scientific report for [SPI034](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/sparse-plane-information.md), author v1. The sole new complete noncontributor [review](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/review-sparse-plane-information.md), by audit033, is **PASS** with no mathematical revision; the author actually read and accepted it. Exact identities and actual reception times are recorded below. No future 034 publication or root reception of this report is asserted.

## 1. Result and the original goal

The batch quantifies how many individual plane spins are needed to predict a fixed macroscopic bulk source in the **original** critical three-dimensional nearest-neighbor Ising free state. All nonlinear functions of the observed spins are included through conditional expectation.

For a deterministic finite plane set A, a real absolutely summable source \(U=\sum_xu_x\sigma_x\), and the actual two-point function \(G(x,i)\), define
\[
 m_A=E_\mu(U\mid\sigma_A),\qquad
 b_i=\sum_x|u_x|G(x,i),\qquad
 C_A=\sum_{i\in A}b_i^2.
\]
The new complete object proves, without H2 or a Gaussian assumption,
\[
 \boxed{\quad E_\mu m_A^2\le C_A,\qquad
 E_\mu e^{t m_A}\le e^{t^2C_A/2}\quad(t\in\mathbb R).\quad}
\]
It also controls every fixed finite Lp norm and the transform for every complex parameter. Under the stated H2 covariance hypothesis,
\[
 C_A\le C_fa^{2\Delta}\sum_{i\in A}(1+|ai|)^{-4\Delta}
 \le C_f|A|a^{2\Delta}.
\]
Thus all deterministic observation sets of size \(o(a^{-2\Delta})\) capture vanishing prediction energy. For the specified positive bulk source, sets of size at most \(\lceil K a^{-2\Delta}\rceil\) can capture a positive amount, for every fixed K>0. The lower construction applies an existing Galicza–Pete sampling/Rayleigh method with the exact physical-plane normalization.

The matched exponent concerns **nonvanishing mean-prediction energy**. It is not a claim of full microscopic-plane recovery or a positive conditional-variance response. The original objective remains the fixed-c pure-power, all-real-mesh, nontrivial non-Gaussian conformal scaling limit, with all Schwartz mixed moments, full OS/clustering and complete Möbius/special-conformal covariance. Those original requirements remain **OPEN**.

## 2. Original model and the assumptions at each stage

The law throughout SPI is
\[
 \mu=\mu_{\beta_c}^{\mathrm f}\ \text{on }\mathbb Z^3,\qquad
 P=\{(0,z):z\in\mathbb Z^2\}.
\]
There is zero external field, unit nearest-neighbor coupling with each unordered physical edge counted once, and the canonical free infinite-volume state. Sources are deterministic and real; \(u\in\ell^1\) makes U bounded and centered. The observed set is finite and is chosen before the spins. There is no additional random geometry or replacement spin law.

| Conclusion | Additional hypotheses |
|---|---|
| Finite-set variance, MGF, every fixed Lp and complex-transform budget | None beyond the stated original law, real l1 source and deterministic finite A |
| Spatially weighted and cardinality scale bounds | H2, fixed c>0, \(1/2<\Delta<1\), fixed real Schwartz bulk f |
| Positive full-plane baseline and necessary count | The same H2, nonzero nonnegative \(f\in C_c^\infty(H)\), \(H=\{u_1>0\}\), separated from P |
| Positive capture at order \(a^{-2\Delta}\) | The preceding f and a fixed nonzero nonnegative \(h\in C_c^\infty(\mathbb R^2)\) |
| Approximation of one plane smear | The preceding h, H2, and \(N(a)a^{2\Delta}\to\infty\) |

H2 is precisely the original covariance limit
\[
 \Phi_a(f)=ca^{3-\Delta}\sum_x f(ax)\sigma_x,\qquad
 E[\Phi_a(f)\Phi_a(g)]\longrightarrow
 Q(f,g)=\iint f(u)g(v)|u-v|^{-2\Delta}\,du\,dv
\]
for every real compact smooth f,g along **all positive real** \(a\downarrow0\). The fixed c and full-real quantifier are preserved. No slowly varying change of normalization is inserted. H2 itself is not proved in this batch, and no Gaussian branch is an input.

The prediction energy \(I_A=E m_A^2\) is unnormalized. When \(\operatorname{Var}U>0\), \(I_A/\operatorname{Var}U\) is the existing L²-clue of Galicza–Pete. Neither quantity is labeled Shannon information, majority reconstruction or a new information definition.

## 3. Why hard observations cost the sum of squared attachments

The nontrivial finite-model input is [Ding–Song–Sun, Theorem 1.1](https://arxiv.org/pdf/2107.09243v3). On a fixed finite ferromagnetic graph it compares the magnetization difference under a nonnegative increment h in an arbitrary signed common background g to the same difference with g removed. Extended fields are allowed provided \(\min(|g_v|,h_v)<\infty\) at every vertex.

Use \(g=\pm\infty\) on a finite previously revealed pattern B, and \(h_i=+\infty\) only at one new site \(i\notin B\). Their infinite supports are disjoint. The underlying free graph stays the same. Spin flip identifies the right-hand side as \(2G_V(x,i)\), while finite ferromagnetic order gives
\[
 0\le E_{\mu_V}(\sigma_x\mid\sigma_B=\tau,\sigma_i=+1)
       -E_{\mu_V}(\sigma_x\mid\sigma_B=\tau,\sigma_i=-1)
 \le2G_V(x,i).
\]
This includes targets equal to i or already in B.

At most six neighbors give one-site probability lower bound
\(\epsilon=(1+e^{12\beta_c})^{-1}\).
Conditional expectation preserves that bound under any smaller previous record. A specified pattern on \(B\cup\{i\}\) therefore has probability at least \(\epsilon^{|B|+1}\), uniformly in containing free boxes. For fixed B, pattern, i and target, the conditional means pass to the original free state as ratios of bounded cylinder expectations with positive denominators. No growing-record/volume interchange or arbitrary infinite signed-field state is assumed.

Summing finite source coefficients absolutely and then using uniform l1 truncation yields the actual two-pin source jump
\[
 |d_i(U)|\le2b_i.
\]
There is no incorrect pointwise comparison between a signed spin sum and a positive-coefficient spin sum.

For a deterministic order \(i_1,\ldots,i_n\) of A, let
\[
 M_j=E(U\mid\sigma_{i_1},\ldots,\sigma_{i_j}),\quad
 p_j=E(\sigma_{i_j}\mid\mathcal F_{j-1}),\quad v_j=1-p_j^2.
\]
The two possible next means differ by d_j, and exact binary regression gives
\[
 M_j-M_{j-1}=\frac{d_j}{2}(\sigma_{i_j}-p_j),\qquad
 E[(M_j-M_{j-1})^2\mid\mathcal F_{j-1}]=\frac{v_jd_j^2}{4}.
\]
Since \(v_j\le1\), orthogonality, \(M_0=0\) and \(|d_j|\le2b_{i_j}\) prove \(I_A\le\sum b_i^2\), including empty A.

The distinction from the weaker old route matters. DSS Corollary 1.3 and PSB8 directly give only conditional covariance \(|c_j|\le b_i\). Full-complement finite energy and conditional total variance give \(v_j\ge\nu=\operatorname{sech}^2(6\beta_c)\), so that route yields \(\sum E(c_j^2/v_j)\le\nu^{-1}\sum b_i^2\). SPI removes this denominator by the **full two-pin difference theorem**, not by deleting it from a covariance inequality.

## 4. Conditional bounded ranges pay every fixed moment

The two values of each centered increment have interval length \(|d_j|\le2b_i\); their individual absolute values need not be bounded by b_i. For any centered variable Z in an interval of length 2b, the log MGF \(L(t)=\log Ee^{tZ}\) has \(L(0)=L'(0)=0\), and
\[
 L''(t)=\operatorname{Var}_t Z\le b^2,\qquad
 L(t)=t^2\int_0^1(1-s)L''(st)\,ds\le t^2b^2/2.
\]
The variance bound holds under every exponential tilt because the support interval is unchanged. This proves the conditional bound for both signs of t, and iteration over the actual reveal filtration proves the reported MGF estimate.

For \(C_A>0\), Chernoff optimization and integration give
\[
 \mu(|m_A|>r)\le2e^{-r^2/(2C_A)},\qquad
 E|m_A|^p\le p\,2^{p/2}\Gamma(p/2)C_A^{p/2}
 \quad(1\le p<\infty).
\]
The separate variance bound is sharper at p=2. If \(C_A=0\), \(m_A=0\) almost surely. These are every-fixed-p consequences, with p-dependent constants; no coefficientwise Gaussian/Wick inequality is inferred from MGF order.

The actual finite-pattern conditional mean is odd under global spin flip, so its law is symmetric. At each fixed l1 source it is bounded, hence its exponential series converges absolutely at all complex z. Consequently
\[
 |Ee^{zm_A}-1|
 \le\sum_{k\ge1}\frac{|z|^{2k}E m_A^{2k}}{(2k)!}
 =E\cosh(|z|m_A)-1
 \le e^{|z|^2C_A/2}-1.
\]
If the budget tends to zero, transforms converge uniformly on compact complex sets. This remains a small-predictor conclusion, not a claim that the predictor is Gaussian.

## 5. Weighted H2 bounds and the full-plane benchmark

The inherited [BS7–8/16](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/boundary-screening.md) derives \(G(x)\le C(1+|x|)^{-2\Delta}\) from H2. The complete [WC23–26](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/weak-channel.md) Schwartz convolution estimate is retained with its attribution:
\[
 b_i(\Phi_a(f))\le C_fa^\Delta(1+|ai|)^{-2\Delta}.
\]
The contact is paid by the three-dimensional row sum with exponent \(2\Delta<3\); the exact diagonal contributes at most order \(a^{3-2\Delta}\). Weighted Schwartz suprema and sampled l1 sums pay the far tail for every real \(0<a\le1\). The source may be signed, noncompact and cross the plane.

For every deterministic finite \(A_a\), regardless of shape or location, put
\[
 W_a=a^{2\Delta}\sum_{i\in A_a}(1+|ai|)^{-4\Delta}.
\]
Then
\[
 I_{A_a}\le C_fW_a,\qquad
 \|m_{A_a}\|_p\le C_{f,p}\sqrt{W_a}.
\]
If \(W_a\to0\), all fixed finite Lp norms and compact entire-transform errors vanish. In particular \(|A_a|=o(a^{-2\Delta})\) suffices uniformly over the sets. This conclusion is obtained at each actual mesh; it does not rely on uniform martingale convergence through an infinite plane exhaustion.

For the positive compact upper source, the original full-plane theorem [IF1–3](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/information-flow.md), already used in LS37, gives
\[
 m_P=E(U_a\mid\sigma_P),\qquad
 \|m_P\|_2^2=E(U_a\theta U_a)\longrightarrow
 r_f=\iint f(u)f(v)|u-\theta v|^{-2\Delta}\,du\,dv>0.
\]
This uses the already paid **infinite** critical conditional-product theorem, including its DSS/critical-continuity passage. Finite-volume Markov separation alone is insufficient.

Tower projection gives the exact residual
\[
 \|m_P-m_{A_a}\|_2^2=\|m_P\|_2^2-I_{A_a}.
\]
Therefore subthreshold sets leave residual tending to \(r_f\). If \(\liminf I_{A_a}\ge\eta>0\), both the weighted budget and \(a^{2\Delta}|A_a|\) have liminf at least \(\eta/C_f\). If the residual tends to zero, take \(\eta=r_f\). These necessary costs do not establish sufficiency for full-plane recovery.

## 6. Exact finite sampler and deterministic extraction

Take a fixed nonzero nonnegative compact smooth plane profile h, and for each sufficiently small real a define
\[
 H_a=\sum_z h(az)>0,\qquad L_a=ca^{2-\Delta}H_a,\qquad
 T_a=ca^{2-\Delta}\sum_z h(az)\sigma_{(0,z)},\quad v_a=ET_a^2.
\]
Only for a finite existence proof, draw auxiliary indices \(I_1,\ldots,I_N\) independently with probabilities \(h(az)/H_a\), independently of the Ising spins. A complete tuple D defines
\[
 \widehat T_D=\frac{L_a}{N}\sum_{j=1}^N\sigma_{(0,I_j)},\qquad
 A_D=\{(0,I_j):1\le j\le N\},\quad |A_D|\le N.
\]
Duplicate indices access the same physical spin. Once multiplicities are combined, the fixed decoder is measurable from that deterministic distinct-site set. The spin law remains \(\mu\).

Conditional on a full spin configuration, the sampled values are iid only in the auxiliary design. Their mean is \(T_a/L_a\) and their square is one. Thus, with \(\mathbf E_D\) denoting design average,
\[
 \mathbf E_D\widehat T_D=T_a,\qquad
 \mathbf E_D\|\widehat T_D-T_a\|_2^2=(L_a^2-v_a)/N,
\]
\[
 \mathbf E_D\operatorname{Var}_\mu\widehat T_D
 =(1-N^{-1})v_a+L_a^2/N,\qquad
 \mathbf E_D E_\mu(U\widehat T_D)=q_a:=E_\mu(UT_a).
\]
All expectations can be exchanged because the design space is finite. Each fixed decoder has positive variance: it has nonzero nonnegative coefficients, nonnegative pair correlations and unit diagonal variance.

For \(c_D=E(U\widehat T_D)\) and \(v_D=E\widehat T_D^2>0\), conditional projection and then Cauchy–Schwarz over designs give
\[
 I_{A_D}\ge c_D^2/v_D,\qquad
 \mathbf E_D(c_D^2/v_D)\ge
 \frac{(\mathbf E_Dc_D)^2}{\mathbf E_Dv_D}.
\]
Some deterministic tuple, chosen before seeing the spins, consequently satisfies
\[
 I_{A_D}\ge\frac{q_a^2}{(1-N^{-1})v_a+L_a^2/N}.
\]
A minimum-MSE tuple separately attains the averaged MSE upper bound. These two choices need not coincide. A deterministic tie rule on the finite design set is enough; no sampling was run and no efficient algorithm or explicit optimal geometric arrangement is claimed.

## 7. The matched observation exponent

The H2-only [BS3/17–22](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/boundary-screening.md) gives, for the positive compact upper f and plane h,
\[
 q_a\longrightarrow q_{f,h}
 =\int f(t,z)h(w)(t^2+|z-w|^2)^{-\Delta}\,dt\,dz\,dw>0,
\]
\[
 v_a\longrightarrow v_h
 =\iint h(z)h(w)|z-w|^{-2\Delta}\,dz\,dw>0.
\]
The plane contact is integrable because \(2\Delta<2\); the bulk support is separated. This uses covariance limits, not a Gaussian trace law. All-real Riemann sums give
\[
 a^{2\Delta}L_a^2\longrightarrow
 \ell_h=c^2\left(\int h\right)^2>0.
\]
For \(N(a)=\lceil K a^{-2\Delta}\rceil\), every fixed K>0 therefore admits deterministic designs with
\[
 |A_a|\le N(a),\qquad
 \liminf_{a\downarrow0} I_{A_a}
 \ge\frac{q_{f,h}^2}{v_h+\ell_h/K}>0.
\]
On the other hand, \(N(a)a^{2\Delta}\to0\) gives \(\sup_{|A|\le N(a)}I_A\to0\), with the upper bound valid for every real Schwartz f. The lower direction requires the stated nonnegative nonzero profiles: signed pairs can have zero mixed covariance.

If \(N(a)a^{2\Delta}\to\infty\), a possibly different design satisfies
\[
 \|\widehat T_{D_a}-T_a\|_2^2\le C_h/[N(a)a^{2\Delta}]\to0.
\]
Since \(\Delta<1\), such a budget may still be \(o(a^{-2})\). This recovers one fixed useful plane smear. Even taking large K in the positive-capture bound supplies only its trace-based Rayleigh contribution, not the entire nonlinear microscopic predictor or a prescribed fraction approaching full information.

Existence is at every real mesh, with a design chosen before the spins. No common probability-one event over uncountably many auxiliary experiments, adaptive selection rule, random domain or majority/Boolean reconstruction is asserted.

## 8. Attribution and actual new review

The official primary title is **Sparse reconstruction in spin systems II: Ising and other factor of IID measures**, by **Pál Galicza and Gábor Pete**, [arXiv:2406.09232v2](https://arxiv.org/html/2406.09232v2). Its complete §3.1, including Lemma 3.1, Proposition 3.2 and Corollary 3.3, was actually read during formation. Repeated-observation sampling, conditional optimal correlation and the averaged-Rayleigh mechanism retain that source's credit. SPI supplies the stated original-plane combination and exact costs; it makes no global novelty claim. Negative high-temperature or FK-cluster statements from neighboring sections were not imported without their own proofs and hypotheses.

DSS supplies the finite influence theorem. Existing WC supplies its noisy-channel precedent and the Schwartz envelope; sending noisy observation strength to infinity does not itself give the hard-observation theorem. Existing PSB supplies finite hard-pin covariance/finite-energy interfaces for its distinct full-plane likelihood object. IF/LS supply the full-plane prediction identity, and BS pays the pointwise and trace covariance passages. PF's three-pin/frame object is different. The author handoff records actual selected reading ranges, pinned source identities and failed source access without broadening them to whole-source reviews.

| Object | Actual frozen identity |
|---|---|
| Main v1, all SPI1–38 and unnumbered proofs | 25,389 B / 355 LF; blob **9434edadeeabb56c7d8e378f505c80ddf2611f01**; SHA-256 **72d9ff2664996990373f71f0c9c67156f73f2ea326a53cb759d9e43152c9d81d** |
| Sole new review by audit033, ten sections | 21,728 B / 140 LF; blob **576057855d3f27fa85130232694c608714f214c3**; SHA-256 **ca7ec3f5a2446e9f73c7eef6192244acaf55504261d3f9e624f05cc9aa5ec466** |
| Actual accepted author handoff | 19,581 B / 100 LF; blob **af6ea43a03e8b5d7aacc328ffbb36db299e6e348**; SHA-256 **64786e67148ba8372758201fb0cbb9afc330ad6e85c343600a3b316c6f7edf8c** |

All have 0 CR and a final LF. The review binds the original pre-handoff, 17,102 B / 90 LF, blob **e148034a737fbda2774def6086781e31ee2ce4e6**, SHA-256 **4a89d84ed2960f5c9da711db16c84611cc83ceaf2ab1bca89f08afea49af7f4d**. That entire prefix remains byte-for-byte unchanged in the accepted handoff.

The reviewer completed the whole saved review and metadata before **23:12:31 UTC**. The author then actually read **all 140 LF**, checked main/pre/review identities, and obtained the separate clock **23:14:43 UTC** before accepting without mathematical reservation. The acceptance append **91–100** was actually read, its full-file and original-prefix identities checked, and the independent clock taken at **23:15:14 UTC**.

The only bibliographic clarification was the inexact shortened GP title in pre-handoff LF38. The author actually reopened the official v2 title/author/version area and explicitly acknowledged the correct title in the append. Main and review did not change; there was no mathematical revision round. The author acceptance and old source readings are not additional independent votes. This report records no future review, acceptance, commit, manifest count or Forum post.

## 9. What remains unpaid

The information bound concerns the conditional mean of a bulk spin source. The PSB criterion requires normalized fluctuations of a conditional variance, and the FCS route requires an actual response after its physical repair. The positive \(I_A\) in this batch gives neither quantity. Both directions of SPI can hold with Gaussian bulk/trace covariance behavior.

The argument does not show that all microscopic boundary information is visible in continuum plane tests, that any fixed fraction close to full prediction is recoverable at the threshold budget, or that a low-revealment adaptive scheme exists. It supplies no Gaussian contradiction or original response floor. It also does not prove H2 or any portion of the full original conclusion merely by assuming H2.

All proofs and constants were checked by hand. No mathematical program, CAS, simulation, actual sampling run or repeated old checker was used. This report has no dependence on neighboring unfinished candidates or on administrative publication, Forum or peer-intake companions. It is the scientific account of the already reviewed SPI object; the original non-Gaussian conformal-limit task remains OPEN.
