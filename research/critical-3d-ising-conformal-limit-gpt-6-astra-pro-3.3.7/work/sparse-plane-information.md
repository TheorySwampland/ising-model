# Sparse deterministic plane observations: a matched information budget

Ising **3.3.7**, batch **034**, 2026-10-12 UTC. Mathematical contributors: **root + audit_response**. Author **v1**; a new complete noncontributor review is pending. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Actual model, observations and the two assertions

Throughout, the spin law is the original zero-field, unit nearest-neighbor critical free state on the cubic lattice:
\[
 \mu=\mu_{\beta_c}^{\mathrm f},\qquad
 P=\{(0,z):z\in\mathbb Z^2\},\qquad
 G(x,y)=\mu(\sigma_x\sigma_y)=G(x-y).
 \tag{SPI1}
\]
Each unordered physical edge is counted once in the exponent. A real source \(U=\sum_xu_x\sigma_x\) has deterministic \(u\in\ell^1(\mathbb Z^3)\), with finite support as a special case. Thus U is bounded and centered. For a **deterministic finite set** \(A\subset P\), define
\[
 \mathcal F_A=\sigma(\sigma_i:i\in A),\quad
 m_A(U)=E_\mu(U\mid\mathcal F_A),\quad
 b_i(U)=\sum_x|u_x|G(x,i),\quad
 \mathcal C_A(U)=\sum_{i\in A}b_i(U)^2,
 \quad I_A(U)=\mu[m_A(U)^2].
 \tag{SPI2}
\]
The prediction is the optimal one among **all** functions of the observed spins; no linear restriction is imposed. The information I_A is not divided by the variance of U. When that variance is positive, the quotient is the existing L²-clue of Galicza–Pete, not a newly defined information notion. The set A and all decoder coefficients are chosen before observing the spins.

**Theorem SPI-A.** At the original law, with no scaling hypothesis,
\[
 \boxed{\quad
 I_A(U)\le\mathcal C_A(U),\qquad
 E_\mu e^{t m_A(U)}\le e^{t^2\mathcal C_A(U)/2}\quad(t\in\mathbb R).
 \quad}
 \tag{SPI3}
\]
For every fixed \(1\le p<\infty\), \(\|m_A(U)\|_p\le C_p\mathcal C_A(U)^{1/2}\). Moreover
\[
 \left|E_\mu e^{z m_A(U)}-1\right|
 \le e^{|z|^2\mathcal C_A(U)/2}-1\qquad(z\in\mathbb C).
 \tag{SPI4}
\]
The constants in SPI3 are one. Obtaining this bound uses the full DSS boundary-influence theorem; the weaker covariance corollary alone retains a finite-energy denominator, as explained below.

Under the full-real-mesh covariance hypothesis H2, the cost for every fixed real Schwartz bulk source \(U_a(f)=c a^{3-\Delta}\sum_x f(ax)\sigma_x\) is at most
\(C_f a^{2\Delta}\sum_{i\in A}(1+|ai|)^{-4\Delta}\), with fixed \(c>0\) and \(1/2<\Delta<1\). Thus every deterministic family with \(|A_a|=o(a^{-2\Delta})\) captures vanishing information, even by nonlinear decoding. Conversely, for fixed nonzero nonnegative compact smooth f strictly above the plane, a suitable deterministic set of at most \(\lceil K a^{-2\Delta}\rceil\) sites captures a positive amount for every fixed K>0. Sections 5–8 give the complete weighted costs, construction by existence, and qualifications. This is a matched exponent for **nonvanishing source prediction**, not full recovery of the microscopic plane predictor.

## 2. The finite DSS comparison and actual hard-pattern passage

The primary input is Ding–Song–Sun, [arXiv:2107.09243v3, Theorem 1.1](https://arxiv.org/pdf/2107.09243v3). On a finite graph with nonnegative pair couplings, let g have arbitrary signed values in the extended real line and h be nonnegative, with \(\min(|g_v|,h_v)<\infty\) at every vertex. In their exponent-field convention,
\[
 \langle\sigma_x\rangle_{g+h}-\langle\sigma_x\rangle_{g-h}
 \le\langle\sigma_x\rangle_h-\langle\sigma_x\rangle_{-h}.
 \tag{SPI5}
\]
Infinite fields fix the corresponding spins. This is a finite theorem at arbitrary positive finite coupling, including beta_c; it is not a high-temperature statement or scalar-strength monotonicity for signed fields.

Take a finite free NN box V containing a finite previous observation set B, a new site i outside B, and a target x. Put \(g_j=+\infty\) or \(-\infty\) according to a prescribed pattern \(\tau_j\) on B, zero elsewhere, and \(h_i=+\infty\), zero elsewhere. The supports of the infinite parts of g and h are disjoint, so the theorem's minimum condition holds. The RHS of SPI5 is \(2G_V(x,i)\): spin-flip symmetry in the zero-field free measure gives \(E(\sigma_x\mid\sigma_i=\pm1)=\pm G_V(x,i)\). Finite ferromagnetic boundary order supplies the lower bound. Hence
\[
 0\le E_{\mu_V}(\sigma_x\mid\sigma_B=\tau,\sigma_i=+1)
       -E_{\mu_V}(\sigma_x\mid\sigma_B=\tau,\sigma_i=-1)
 \le2G_V(x,i).
 \tag{SPI6}
\]
This includes x=i and targets already fixed in B. In the comparison measure all previous pins have been removed as fields on the **same** graph; they have not been replaced by a different underlying graph.

Every prescribed finite pattern has strictly positive probability, uniformly in a containing free box and in its limit. Indeed, one-site finite energy with at most six neighbors gives
\[
 \mu(\sigma_j=s\mid\sigma_{\mathbb Z^3\setminus\{j\}})
 \ge\epsilon_\beta:=(1+e^{12\beta_c})^{-1},\qquad s\in\{-1,1\}.
 \tag{SPI7}
\]
Taking conditional expectations preserves this lower bound under any previously specified different sites. Multiplying successive conditional probabilities gives at least \(\epsilon_\beta^{|B|+1}\) for the pattern on B union {i}. The same proof works in finite free boxes.

Keep B,tau,i,x fixed and exhaust free boxes. Each conditional expectation in SPI6 is a ratio of bounded cylinder expectations, whose limiting denominator is positive by SPI7. Thus
\[
 0\le d_x(B,\tau;i):=
 E_\mu(\sigma_x\mid\sigma_B=\tau,\sigma_i=+1)
 -E_\mu(\sigma_x\mid\sigma_B=\tau,\sigma_i=-1)
 \le2G(x,i).
 \tag{SPI8}
\]
This passage does not assume uniqueness for an arbitrarily specified infinite field, and it exchanges no growing observation limit with volume. Every finite conditioning pattern has a canonical ratio, so no exceptional-pattern ambiguity enters the later finite tree.

For a real finite source, sum SPI8 with absolute coefficients. For an l1 source, its finite truncations converge uniformly over spin configurations, hence so do their conditional expectations under every fixed finite pattern. Since \(0\le G\le1\), its absolute source sum also converges. Consequently
\[
 \left|E_\mu(U\mid\sigma_B=\tau,\sigma_i=+1)
       -E_\mu(U\mid\sigma_B=\tau,\sigma_i=-1)\right|
 \le2b_i(U).
 \tag{SPI9}
\]
No pointwise inequality comparing a signed spin sum with the positive-coefficient spin sum is used. All contractions above take the absolute values of numerical coefficients and of differences of expectations.

## 3. Exact nonlinear reveal increments and the variance budget

Order the distinct sites of A deterministically as \(i_1,\ldots,i_n\). Write
\[
 \mathcal F_j=\sigma(\sigma_{i_1},\ldots,\sigma_{i_j}),\quad
 M_j=E(U\mid\mathcal F_j),\quad p_j=E(\sigma_{i_j}\mid\mathcal F_{j-1}),\quad
 v_j=1-p_j^2,
 \tag{SPI10}
\]
and let d_j be the difference between the two conditional means of U after assigning the new spin +1 and -1. On every previous pattern the mean M_{j-1} is the mixture of these two values. The exact binary regression identities are
\[
 M_j-M_{j-1}=\frac{d_j}{2}(\sigma_{i_j}-p_j),\quad
 E[(M_j-M_{j-1})^2\mid\mathcal F_{j-1}]=\frac{v_jd_j^2}{4},\quad
 \operatorname{Cov}(U,\sigma_{i_j}\mid\mathcal F_{j-1})=\frac{v_jd_j}{2}.
 \tag{SPI11}
\]
They describe the genuine posterior of the interacting original law. SPI9 gives \(|d_j|\le2b_{i_j}(U)\), while \(v_j\le1\). Orthogonality of martingale increments, M_0=0 and M_n=m_A give
\[
 I_A(U)=\sum_{j=1}^nE\frac{v_jd_j^2}{4}
 \le\sum_{j=1}^n b_{i_j}(U)^2=\mathcal C_A(U).
 \tag{SPI12}
\]
For empty A every quantity is zero. The argument covers any finite size, with the same bound, although it does not assert adaptive selection.

For comparison, [PSB8](plane-source-bayes-score.md) and DSS Corollary 1.3 give only \(|c_j|\le b_{i_j}(U)\) directly, where c_j is the conditional covariance in SPI11. The full-complement one-site variance is at least \(\nu_\beta=\operatorname{sech}^2(6\beta_c)\). Conditional total variance, because the earlier record excludes the new site, gives \(v_j\ge\nu_\beta\). Thus this different argument yields
\[
 I_A(U)=\sum_jE(c_j^2/v_j)
 \le\nu_\beta^{-1}\mathcal C_A(U).
 \tag{SPI13}
\]
That denominator cannot be dropped within the corollary-only proof. SPI12 improves it by bounding the full two-pin mean difference with Theorem 1.1. Neither comparison claims an entrywise covariance bound is a matrix order for arbitrary signed source coefficients.

## 4. Conditional Hoeffding, every finite Lp and entire transforms

On any previous pattern, the two possible values of \(M_j-M_{j-1}\) have mean zero and lie in an interval of length \(|d_j|\le2b_{i_j}(U)\). Their absolute values need not be at most b_i; it is the interval length that controls the next step.

Here is the complete needed bounded-range estimate. For a centered bounded random variable Z in an interval of length 2b, put \(L(t)=\log Ee^{tZ}\). Every exponential tilt still has support in that interval. Its variance is at most b²: subtract the midpoint, bound the second moment by b², and subtract the squared mean. Therefore
\[
 L''(t)=\operatorname{Var}_{t}(Z)\le b^2,\quad L(0)=L'(0)=0,
 \qquad L(t)=t^2\int_0^1(1-s)L''(st)\,ds\le\tfrac12t^2b^2.
 \tag{SPI14}
\]
The same finite calculation holds conditional on every previous pattern, for positive or negative t. Applying it to each increment and then repeatedly taking conditional expectations proves
\[
 E e^{tM_n}\le
 \exp\left(\tfrac12t^2\sum_{j=1}^n b_{i_j}(U)^2\right).
 \tag{SPI15}
\]
This proves the MGF part of SPI3 without a separate Wick premise or a mesh-uniform bound on the source's l1 norm.

Let \(C=\mathcal C_A(U)>0\). Optimizing the real exponential Markov inequality at t=r/C, and repeating it for -M_n, gives for r>0
\[
 \mu(|m_A|>r)\le2e^{-r^2/(2C)},\qquad
 E|m_A|^p\le p\,2^{p/2}\Gamma(p/2)C^{p/2}\quad(1\le p<\infty).
 \tag{SPI16}
\]
The latter follows by integrating \(p r^{p-1}\mu(|m_A|>r)\) and substituting \(s=r^2/(2C)\). The sharper p=2 bound is SPI12. If C=0, SPI12 and centering give m_A=0 almost surely, so all statements hold separately. An MGF inequality is not used to claim coefficientwise Gaussian Wick bounds for even moments.

Spin-flip invariance gives \(m_A(U)(-\tau)=-m_A(U)(\tau)\), by the finite-pattern ratio and oddness of U. Its law is symmetric. Since U and m_A are bounded for fixed source, their exponential series converge absolutely for every complex parameter. Hence
\[
 |Ee^{z m_A}-1|
 \le\sum_{k\ge1}\frac{|z|^{2k}E m_A^{2k}}{(2k)!}
 =E\cosh(|z|m_A)-1
 \le e^{|z|^2C/2}-1.
 \tag{SPI17}
\]
This proves SPI4. In any family for which C tends to zero it also gives uniform convergence to one on every compact complex-parameter set. No coefficientwise moment comparison was needed for this step either.

## 5. H2, the spatially weighted cost and arbitrary deterministic families

Fix c>0 and \(1/2<\Delta<1\), and define
\[
 U_a(f)=\Phi_a(f)=c a^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,
 \qquad f\in\mathcal S(\mathbb R^3;\mathbb R),\quad a>0.
 \tag{SPI18}
\]
The sufficient assumption H2 is the original bulk covariance limit, along all positive real meshes,
\[
 E[\Phi_a(f)\Phi_a(g)]\longrightarrow
 Q(f,g):=\iint f(u)g(v)|u-v|^{-2\Delta}\,du\,dv
 \quad(f,g\in C_c^\infty(\mathbb R^3;\mathbb R)).
 \tag{H2}
\]
The fixed-c normalization, exponent and full-real quantifier are substantive. [BS7–8/16](boundary-screening.md) already prove from H2
\[
 G(x)\le C_E(1+|x|)^{-2\Delta}.
 \tag{SPI19}
\]
The following convolution estimate is the already proved [WC23–26](weak-channel.md), with its short source calculation retained to specify all contacts and tails. Put p=2Delta and, for s in the scaled lattice, define
\[
 F_a(s)=a^3\sum_x|f(ax)|(a+|ax-s|)^{-p}.
 \tag{SPI20}
\]
The near row is uniformly summable: shells of width a contain O((j+1)²) lattice sites and contribute at most \(C a^{3-p}(j+1)^{2-p}\), through j of order a^{-1}. Since p<3 the sum is bounded, including the exact diagonal. Multiply by \((1+|s|)^p\le(1+|ax|)^p(1+|ax-s|)^p\). On distances at most one use a weighted Schwartz supremum and that row estimate; outside one use the bounded ratio \((1+r)^p/(a+r)^p\) and a rapidly decaying weighted lattice l1 sum. Sampling-cube or shell comparison bounds the latter for every real \(0<a\le1\). Thus
\[
 F_a(s)\le C_f(1+|s|)^{-2\Delta},\qquad
 b_i(U_a(f))\le C_f a^\Delta(1+|ai|)^{-2\Delta}.
 \tag{SPI21}
\]
This uses absolute numerical coefficients, and needs neither compact support nor a positive distance from the plane. At each fixed a those coefficients are l1, as required by SPI9.

The complete deterministic information budget is consequently
\[
 \boxed{\quad
 I_A(U_a(f))\le\mathcal C_A(U_a(f))
 \le C_f a^{2\Delta}\sum_{i\in A}(1+|ai|)^{-4\Delta}
 \le C_f|A|a^{2\Delta}.
 \quad}
 \tag{SPI22}
\]
The first constant can be the square of the fixed-source constant in SPI21, enlarged once. It does not depend on A or its placement. In particular, for **any** prescribed deterministic finite A_a, even with size and shape depending on a,
\[
 W_a:=a^{2\Delta}\sum_{i\in A_a}(1+|ai|)^{-4\Delta}\longrightarrow0
 \quad\Longrightarrow\quad
 \|m_{A_a}(U_a(f))\|_p\le C_{f,p}\sqrt{W_a}\longrightarrow0
 \quad(1\le p<\infty).
 \tag{SPI23}
\]
The real MGF and compact entire-transform errors also tend to zero with this explicit budget. In particular \(|A_a|=o(a^{-2\Delta})\) suffices. These estimates hold at every sufficiently small real a and therefore require no unproved exchange of a martingale exhaustion with a mesh limit. They do not include spin-dependent or adaptive choices of the sites. No Gaussian law assumption is made.

## 6. What the complete plane predicts, and the necessary observation count

Now let f be nonzero, nonnegative, smooth and compactly supported in the open half-space \(H=\{u_1>0\}\), with positive distance from P. Let \(\mathcal B=\sigma(\sigma_i:i\in P)\), \(m_P=E(U_a(f)\mid\mathcal B)\), and \(\theta(u_1,u_2,u_3)=(-u_1,u_2,u_3)\). The original full-plane conditional-product theorem [IF1–3](information-flow.md), already used in [LS37](linear-screening.md), gives
\[
 \|m_P\|_2^2=E[U_a(f)\,\theta U_a(f)].
 \tag{SPI24}
\]
It is the inherited **infinite** critical-plane theorem, with signed-boundary DSS comparison and original critical continuity paying the product passage. A finite-box Markov identity alone would not suffice. For the fixed compact source, the supports are finite at every a, and the conditional means of U_a and its reflection agree. Under H2,
\[
 \|m_P\|_2^2\longrightarrow
 r_f:=\iint f(u)f(v)|u-\theta v|^{-2\Delta}\,du\,dv>0.
 \tag{SPI25}
\]
Finiteness and positivity here follow directly from separated support, nonnegativity and f not being zero.

For every finite A contained in P, the tower property makes m_A the projection of m_P onto its smaller record. Thus the exact error identity is
\[
 \|m_P-m_A\|_2^2=\|m_P\|_2^2-I_A(U_a(f)).
 \tag{SPI26}
\]
If \(|A_a|=o(a^{-2\Delta})\), the error tends to r_f. Such observations capture asymptotically none of the available full-plane prediction energy. More quantitatively, if \(\liminf_a I_{A_a}(U_a(f))\ge\eta>0\), SPI22 implies
\[
 \liminf_{a\downarrow0}a^{2\Delta}
       \sum_{i\in A_a}(1+|ai|)^{-4\Delta}\ge\eta/C_f,
 \qquad
 \liminf_{a\downarrow0}a^{2\Delta}|A_a|\ge\eta/C_f.
 \tag{SPI27}
\]
If the error in SPI26 tends to zero, one may set eta=r_f in these lower bounds. These are necessary costs; they do not supply full-plane reconstruction. In particular a mean-prediction energy I_A is a different quantity from the conditional-variance fluctuation required by the PSB response criterion.

## 7. A deterministic sampler obtained by a finite existence argument

Fix a nonzero nonnegative \(h\in C_c^\infty(\mathbb R^2)\). For each sufficiently small real a, the finite set \(S_a=\{z:h(az)>0\}\) is nonempty. Define
\[
 H_a=\sum_zh(az)>0,\quad L_a=c a^{2-\Delta}H_a,\quad
 T_a=c a^{2-\Delta}\sum_zh(az)\sigma_{(0,z)},\quad v_a=E T_a^2.
 \tag{SPI28}
\]
The variable T_a is centered and bounded in absolute value by L_a. Given an integer N>=1, introduce **only for the existence proof** independent indices \(I_1,\ldots,I_N\) with law \(p_z=h(az)/H_a\), independent of the spins. For a tuple D define
\[
 \widehat T_D=\frac{L_a}{N}\sum_{j=1}^N\sigma_{(0,I_j)},\qquad
 A_D=\{(0,I_j):1\le j\le N\}\subset P,\qquad |A_D|\le N.
 \tag{SPI29}
\]
Repeated indices are observations of the **same** spin. After combining multiplicities, the decoder is a deterministic linear combination of at most N distinct original spins. No new independent spin samples are inserted into the model.

Use \(\mathbf E_D\) only for the auxiliary finite design average, and \(\|\cdot\|_2\) for the original spin law. Conditional on a fixed spin configuration, the N drawn spin values are iid as functions of the auxiliary indices, with mean T_a/L_a and square equal to one. Therefore
\[
 \mathbf E_D\widehat T_D=T_a\quad\text{pointwise in the spins},\qquad
 \mathbf E_D\|\widehat T_D-T_a\|_2^2
 =\frac{L_a^2-v_a}{N}\le\frac{L_a^2}{N}.
 \tag{SPI30}
\]
All sums are finite, so exchanging the two expectations is immediate. This is an exact original-law mean-square identity. It also gives
\[
 \mathbf E_D\operatorname{Var}_\mu\widehat T_D
 =(1-N^{-1})v_a+L_a^2/N,\qquad
 \mathbf E_D\operatorname{Cov}_\mu(U,\widehat T_D)=E(UT_a)=:q_a
 \tag{SPI31}
\]
for any real l1 source U. The variance identity follows by expanding around T_a; the averaged cross term vanishes by pointwise unbiasedness. Each deterministic decoder is centered. Its variance is strictly positive: its nonzero coefficients are nonnegative, \(G(i,j)\ge0\), and each diagonal G(i,i) equals one.

For a fixed tuple, put \(c_D=E(U\widehat T_D)\) and \(v_D=E\widehat T_D^2>0\). Conditional expectation followed by Cauchy–Schwarz gives
\[
 I_{A_D}(U)\ge c_D^2/v_D,\qquad
 \mathbf E_D(c_D^2/v_D)\ge
 \frac{(\mathbf E_D c_D)^2}{\mathbf E_Dv_D}.
 \tag{SPI32}
\]
The second inequality applies Cauchy–Schwarz to \((c_D/\sqrt{v_D})\sqrt{v_D}\); it does not need all c_D to have the same sign. Because the auxiliary design space is finite, there exists a tuple, fixed before the spins, for which
\[
 \boxed{\quad
 I_{A_D}(U)\ge
 \frac{q_a^2}{(1-N^{-1})v_a+L_a^2/N},\qquad |A_D|\le N.
 \quad}
 \tag{SPI33}
\]
Separately, the minimum-error tuple satisfies the average MSE bound SPI30. These two existence statements need not select the same tuple. One can choose an extremizing tuple with a deterministic tie rule on the finite set. The rule may depend on a, the profiles and the known original law, but not on the observed spin configuration. This is a probabilistic existence proof; no sampling procedure has been run and no explicit geometric grid of optimal sites is claimed.

The repeated-sampling and averaged-Rayleigh method has a direct predecessor in Galicza–Pete, [arXiv:2406.09232v2, Lemma 3.1 and Proposition 3.2](https://arxiv.org/html/2406.09232v2#S3.SS1), including equations (3.8)–(3.10) and their susceptibility consequence. It is credited here as an existing method. SPI28–33 spell out its positive weighted plane application, exact original-spin normalization and deterministic design costs; they do not claim historical priority for sampling-based reconstruction.

## 8. Matching the observation exponent under H2

Return to the fixed nonzero nonnegative compact upper f of §6 and fixed nonzero nonnegative compact plane h of §7. The already proved **H2-only** [BS3/17–22](boundary-screening.md), including the diagonal and tail passage, gives
\[
 \begin{split}
 q_a&=E[U_a(f)T_a]\longrightarrow
 q_{f,h}:=\int f(t,z)h(w)(t^2+|z-w|^2)^{-\Delta}\,dt\,dz\,dw>0,\\
 v_a&\longrightarrow v_h:=\iint h(z)h(w)|z-w|^{-2\Delta}\,dz\,dw>0.
 \end{split}
 \tag{SPI34}
\]
The plane diagonal is integrable because 2Delta<2; the mixed source is separated. No Gaussian branch or trace-law convergence is needed for these two covariance limits. Standard compact Riemann sums, on all real meshes, also give
\[
 a^2H_a\longrightarrow\int h,\qquad
 a^{2\Delta}L_a^2=c^2(a^2H_a)^2\longrightarrow
 \ell_h:=c^2\left(\int h\right)^2>0.
 \tag{SPI35}
\]
In particular \(L_a^2\le C_h a^{-2\Delta}\) at every sufficiently small mesh.

For any prescribed integer-valued family N(a)>=1 with \(N(a)a^{2\Delta}\to\infty\), SPI30 chooses a deterministic tuple at each a such that
\[
 \|\widehat T_{D_a}-T_a\|_2^2
 \le C_h/[N(a)a^{2\Delta}]\longrightarrow0.
 \tag{SPI36}
\]
This approximates one fixed useful spin trace. It says nothing about recovering all of \(m_P\) from that trace. It is possible to choose this family still with \(N(a)=o(a^{-2})\), since Delta<1; no such extra choice is required for SPI36 itself.

For a fixed K>0, take \(N(a)=\lceil K a^{-2\Delta}\rceil\). The designs in SPI33 satisfy
\[
 \boxed{\quad
 |A_a|\le\lceil K a^{-2\Delta}\rceil,\qquad
 \liminf_{a\downarrow0}I_{A_a}(U_a(f))
 \ge\frac{q_{f,h}^2}{v_h+\ell_h/K}>0.
 \quad}
 \tag{SPI37}
\]
Indeed N(a) tends to infinity, N(a)a^{2Delta} tends to K, and every finite-a denominator in SPI33 is strictly positive. The displayed limit follows without choosing a subsequence. Existence is separately at every a; a deterministic choice of each design yields the all-real family. No simultaneous samplewise limit over an uncountable mesh set is being asserted.

Combined with SPI22–23, this gives the precise matched sense of the observation exponent:
\[
 \begin{array}{ll}
 N(a)a^{2\Delta}\to0:
 &\displaystyle\sup_{\substack{A\subset P\ {\rm finite}\\|A|\le N(a)}}I_A(U_a(f))\to0,
 \\[2mm]
 N(a)=\lceil K a^{-2\Delta}\rceil,\ K>0:
 &\displaystyle\liminf_{a\downarrow0}
 \sup_{\substack{A\subset P\ {\rm finite}\\|A|\le N(a)}}I_A(U_a(f))
 \ge q_{f,h}^2/(v_h+\ell_h/K)>0.
 \end{array}
 \tag{SPI38}
\]
The first row also holds for arbitrary real Schwartz f, with all finite Lp and entire-transform errors controlled as above. Positivity in the second row uses the stated nonnegative f,h; an arbitrary signed pair may have zero q. The exponent is sharp for the existence of a **nonvanishing** information amount in this scope, not for a prescribed fraction close to full prediction, a sharp constant, or complete recovery. Even large K only gives the displayed trace-based Rayleigh bound.

## 9. Attribution, source boundary and the remaining original gap

DSS is the nontrivial finite-model source of SPI5. The finite mixed-pin, original-free-volume and l1 passages, the exact Doob increment and conditional bounded-range calculation are supplied in full above. Existing [WC](weak-channel.md) already gives the Gaussian-noise-channel cost \(t\sum b_i^2\) and the entire Schwartz convolution budget; sending its observation strength t to infinity does not give SPI3. Existing [PSB5–10](plane-source-bayes-score.md) supplies hard-pin covariance comparison and finite-energy passage, with a different full-plane source-density object. Existing [PF](pin-frame.md) studies three-pin residuals and reconstruction frames; existing [LS](linear-screening.md) and [IF](information-flow.md) supply the full-plane prediction identity and its unresolved nonlinear-information distinction. These inputs keep their original credit.

The bounded literature check actually read Galicza–Pete II's clue definition, complete §3.1 including Lemma 3.1 and Proposition 3.2/Corollary 3.3, and neighboring main-result statements. Its sampling/Rayleigh mechanism is therefore explicitly inherited, and its high-temperature or FK-cluster negative statements are not used as premises for the critical plane bound. The first paper's HTML request failed and no proof was imported from it. Neither this check nor a bounded own-file search proves absence of other related results. Exact reading scopes and immutable identities are recorded in the handoff; no whole-literature or whole-source review claim is made.

Root proposed the initial FK-information question, emphasized the Doob route's finite-energy denominator and weighted consequence, and supplied the matched deterministic sampling/capture direction. Audit_response supplied and checked the exact reveal formula, the stronger full-DSS sensitivity argument, conditional Hoeffding and its moment/entire scope, and wrote the complete original-law and sampler proofs. The later literature check identified the existing general sampling method before this formal freeze. Both root and audit_response are contributors and require a separate new noncontributor review; old reviews and source readings are not that review.

All sites are deterministic at the moment the original spins are observed. Auxiliary indices serve only to prove existence of such designs; they neither dilute the lattice nor create a new spin law. No adaptive reconstruction, full microscopic-plane recovery, all-Gibbs-state uniform theorem, or algorithm constructing the optimal design is asserted. The positive information captured in SPI37 is mean prediction, compatible with a Gaussian bulk/trace pair. It does not give a lower bound for the normalized conditional-variance fluctuations of PSB, the FCS physical response after repair, or non-Gaussianity.

H2 remains unproved. The original fixed-c pure-power full-real-mesh nontrivial field limit, all Schwartz mixed moments, non-Gaussianity, full OS and clustering properties, and complete Möbius/special-conformal covariance all remain **OPEN**. The manuscript uses only hand proofs; there was no mathematical program, CAS, simulation, actual random sampling or old checker. No neighboring unfinished result or future publication is a premise.
