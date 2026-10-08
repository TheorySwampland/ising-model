# Independent review of hard-plane conditional Gaussian rigidity

Adopted in Ising 3.3.3, batch 73, as one complete independent nonauthor review of [GR1–GR26](hard-plane-conditional-gaussian-rigidity.md). The frozen 282-LF review is unchanged. Reviewer prior NG/DO authorship and root prior PD/TI contributions are disclosed below; neither is counted as an additional independent review. [Exact identities, later primary access and scope](../input/hard-plane-gaussian-rigidity-source-audit.md).

2026-10-08 UTC. Ising 3.3.3. Reviewer: review_native_initial_cost. Reviewed author: retained_profile_continuation. Logical reviewer directory: review-hard-plane-gaussian-rigidity/.

**Verdict: PASS, with the precise hypotheses and scope in this report. No mandatory mathematical revision is required.** I reconstructed every GR1–GR26 assertion and its substantive Ising dependencies. The result is conditional Gaussian shape for a fixed finite vector of macroscopic observables, under an explicitly assumed branch of the original SQ list on which the original Gaussian-source Binder defect tends to zero. The paper does not construct that branch, recover a limiting plane trace, prove a microscopic response bound, or solve the original conformal-limit problem.

## 1. Independence, fixed objects and actual review boundary

I did not participate in the GR manuscript's derivation and did not read its new proof before the author's freeze. Root coordinated the review and reported a newly accessible official primary paper; that report was not used as proof. I fetched and read the primary text myself. Root's prior PD/TI author contributions and retained_profile_continuation's PD authorship are credited source roles, not independent reviews of those sources. My prior NG and DO authorship does not enter the GR1–GR26 proof. NG is used below only to delimit the unresolved native-gain scope. This is a new complete nonauthor review of GR, not a new independent review of my own NG or DO.

The following author objects were received unchanged, fetched in full through the GitHub plugin, and independently checked by UTF-8 bytes, LF count, SHA-256 and Git blob computation. The author freeze time is 2026-10-08 12:24:02 UTC. No original object, repository path, tree, commit or ref was modified.

| Author object | Bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| hard-plane-conditional-gaussian-rigidity.md | 25,579 / 322 | 25076e8502c2755b4118bd32b87fbd54555f9890f3a82121df7499cb18ccb0b2 | a5dfc8eb52ab7eb8c76c6322f668d92d8d53a47d |
| gaussian-rigidity-source-identities.json | 23,869 / 503 | 91a7e0ee93fffe2a1a4bc16071b999c00c8cd2b84934598b34a6c7e571573b4c | 57a18a5ac42a251646e48b2d76be5d5e7c31fa82 |
| gaussian-rigidity-identity-protocol.json | 5,415 / 44 | 42fb608955542da1f148c5f999f5404177a58c383fd2e6f42f36e534bdefced3 | 45bca9fa00f6c9e83c61fd90c9053e20f3049e35 |
| gaussian-rigidity-primary-retrieval-records.json | 236,662 / 192 | 519712c78c24bcba72ae9c81cb41c9ad7d64b20af4fc4a8aa104bcd842b742d4 | 7c2fb4f2605471697f6f7a81891484a60a5a4f4a |
| frozen.json | 8,338 / 233 | 9d4a09127587a4c7d48c6c4dbe042d17e43ec9ed97d6cfccc9bd5e45a95dcc82 | ab8eb2b9f082b0fa30df9081193db71a3bd60713 |

I read all 322 LF of the manuscript, all 503 LF of its ledger, all 44 LF of its metadata protocol and all 233 LF of its receipt. The metadata protocol was inspected as text, not executed. The 236,662-byte retrieval object was fetched and hashed in full; I inspected its structure and all ten nested record identities, and read the complete failed official-open record at index 2. I did not semantically read every search result or generated secondary synopsis in that object. All ten nested result hashes independently match the author's recorded identities. Fetching or hashing the full object is not reported as a full semantic read of its external content.

For reviewer identities I used the pre-existing, reviewer-controlled UTF-8/SHA-1/SHA-256 protocol, Git blob ab411dbd45804af85f0ecb50657cea7ca2b03329, rather than evaluating author metadata code. Its exact identity and checks are in the reviewer ledger. No numerical test is needed for this theorem-level review.

## 2. GR1–GR2: what the given random kernel determines

Let \(\eta\) be the given random probability law. This premise already supplies the conditional iid representation; the argument does not need a de Finetti existence theorem. The Gaussian first marginal gives
\[
 \mathbb E\int |x|^2\,d\eta(x)=|\mu|^2+\operatorname{tr}\Sigma<\infty.
 \tag{RGR1}
\]
Thus the integral defining \(M\) and the conditional covariance exist almost surely. Conditional independence and the covariance decomposition give
\[
 \mathbb EM=\mu,\qquad
 A=\operatorname{Cov}M,\qquad
 S=\Sigma-A=\mathbb E\operatorname{Cov}_{\eta}(x).
 \tag{RGR2}
\]
In particular \(A\) and \(S\) are symmetric positive semidefinite. No inverse covariance is required at any later step. It would not be valid to conclude GR2 from the Gaussian barycenter alone: the actual two-replica joint law is essential, and the proof uses it in GR12.

## 3. GR3–GR7: full Hardy equality reconstruction

The Gaussian bound on \(f\) justifies its Fourier transform, its entire extension, and differentiation under its integral on each compact complex set. With the manuscript's Fourier convention, completion of the square gives
\[
 |\widehat f(x+iy)|\le C_1\sqrt{2\pi}\,e^{y^2/2},\qquad
 F(z)=e^{z^2/2}\widehat f(z),\qquad
 |F(x+iy)|\le C e^{x^2/2}.
 \tag{RGR3}
\]
The second bound in GR3 bounds \(F\) on the real axis; the last bound here bounds it on the imaginary axis. These two bounds alone would not justify a critical-angle Phragmén–Lindelöf invocation without a growth argument. The manuscript supplies the missing argument explicitly.

For fixed \(\epsilon>0\), \(F_\epsilon=F e^{i\epsilon z^2}\) in the first quadrant satisfies
\[
 |F_\epsilon(x+iy)|\le C e^{x^2/2-2\epsilon xy}.
 \tag{RGR4}
\]
The exponent is nonpositive when \(y\ge x/(4\epsilon)\). Let \(\theta=\arctan(1/(4\epsilon))<\pi/2\). In the remaining sector of angle \(\theta\), choose \(2<p<\pi/\theta\). This interval is nonempty for every fixed positive \(\epsilon\). The branch multiplier
\[
 \exp[-a e^{-ip\theta/2}z^p],\qquad a>0,
 \tag{RGR5}
\]
has modulus at most \(\exp[-a\cos(p\theta/2)|z|^p]\), because the centered argument ranges between \(-p\theta/2\) and \(p\theta/2\), both strictly inside \((-\pi/2,\pi/2)\).

Apply maximum modulus on an annular sector. The two radial boundaries are bounded by \(\max(C,C_2)\). Since \(p>2\), for fixed \(a,\epsilon\) the outer circular boundary tends to zero against the at-most-quadratic growth. The inner circle tends to \(F_\epsilon(0)\) as its radius tends to zero; it causes no hidden branch singularity. Taking these limits and then \(a\downarrow0\) yields the same bound on \(F_\epsilon\) throughout the sector. The rest of the quadrant was already bounded by RGR4. The resulting constant is independent of \(\epsilon\). At a fixed \(z\), let \(\epsilon\downarrow0\) to bound \(F\).

The other quadrants follow from the corresponding sign in the damping factor and a rotated sector, exactly as written in GR. Equivalently, apply the first-quadrant argument to the entire functions \(F(-z)\), \(\overline{F(\bar z)}\) and \(\overline{F(-\bar z)}\), which obey the same growth and axis bounds. Liouville then makes \(F\) constant. Fourier uniqueness identifies \(f\) as a constant multiple of the Gaussian density. The limits do not exchange a sector depending on \(\epsilon\) with an unproved uniform growth estimate.

For GR7 with \(a>0\), measure domination gives a density bounded by that of \(N(0,a)\). Rescaling \(x=\sqrt a\,y\) reduces both Gaussian exponents to RGR3's convention. The nonnegative real Fourier transform in GR7 supplies the required absolute-value Fourier bound. This positivity is an additional hypothesis, not a general property of every positive measure. For \(a=0\), domination by a point mass proves the result directly. Thus all cases of GR7 are proved without relying on the unread parts of any Hardy PDE proof.

## 4. GR8–GR11: the Gaussian convolution factor

When \(s=0\), two independent \(\rho\)-distributed variables coincide almost surely. Their membership indicators in every measurable set agree almost surely, so \(\rho(B)(1-\rho(B))=0\). Applying this to a countable determining family forces \(\rho\) to be a point mass.

For \(s>0\), choose finite \(L\) with \(p=\mathbb P(|Y|\le L)>0\). Independence proves the actual tail estimate
\[
 p\,\mathbb P(|X|>r)\le \mathbb P(|X-Y|>r-L),\qquad r>L.
 \tag{RGR6}
\]
Since \(X-Y\sim N(0,2s^2)\), this implies \(\mathbb E e^{aX^2}<\infty\) for some \(a>0\). Consequently \(L_\rho(z)=\mathbb E e^{zX}\) is entire, with modulus at most \(C e^{C|z|^2}\). Factorization of the real MGF of \(X-Y\), followed by the identity theorem, gives
\[
 L_\rho(z)L_\rho(-z)=e^{s^2z^2}
 \quad\hbox{on }\mathbb C.
 \tag{RGR7}
\]
Neither factor can vanish. Integrating the entire logarithmic derivative yields an entire logarithm \(H(0)=0\), with \(\operatorname{Re}H\le C(1+|z|^2)\).

The coefficient argument in the manuscript is valid and avoids an unproved entire-factorization assertion. Write \(H(z)=\sum_{n\ge1}h_nz^n\). On the circle of radius \(R\), \(\operatorname{Re}H\) has mean zero. Its upper bound \(M_R=C(1+R^2)\) makes \(M_R-\operatorname{Re}H\) nonnegative, with mean \(M_R\). The \(n\)-th nonconstant Fourier coefficient of this nonnegative function has modulus \(|h_n|R^n/2\), at most its mean. Letting \(R\to\infty\) kills every \(n\ge3\).

On the real axis the continuous logarithm is real because the MGF is strictly positive and \(H(0)=0\). Thus the remaining coefficients are real. RGR7 implies \(H(z)+H(-z)=s^2z^2\): the possible \(2\pi i\)-multiple is continuous and zero at the origin. Hence \(H(z)=bz+s^2z^2/2\), and evaluation at imaginary \(z\) proves GR8. No assumption of an initially nonvanishing characteristic function or an initially Gaussian tail of \(\rho\) was smuggled into the argument.

## 5. GR12–GR13: localization of the actual directing law

For \(k=1\), put \(s^2=v-c\). The actual Gaussian two-replica law makes \(U-V\sim N(0,2s^2)\), so \(\mathbb E(\eta*\widetilde\eta)=\gamma_{2s^2}\). For every event \(E\in\sigma(\eta)\), the localized positive measure satisfies
\[
 \nu_E=\mathbb E[\mathbf1_E(\eta*\widetilde\eta)]
 \le\gamma_{2s^2},\qquad
 0\le\widehat\nu_E(t)
 =\mathbb E[\mathbf1_E|\widehat\eta(t)|^2]
 \le e^{-s^2t^2}.
 \tag{RGR8}
\]
Fubini is legitimate for finite measures. The nonnegative Fourier transform is the squared modulus of the individual characteristic function before expectation; the proof never asserts that \(\widehat\eta\) itself is nonnegative.

GR7 gives \(\nu_E=\mathbb P(E)\gamma_{2s^2}\), including the degenerate case. For a fixed member \(B\) of a countable determining class, the bounded \(\sigma(\eta)\)-measurable random difference
\[
 (\eta*\widetilde\eta)(B)-\gamma_{2s^2}(B)
\]
has zero integral on every such \(E\). Taking its positive and negative events proves it vanishes almost surely. Intersect the countably many resulting full-probability events. This step proves equality of the whole random difference law almost surely; an equality only after averaging would be insufficient.

GR8 now identifies \(\eta=N(M,s^2)\) almost surely. The Gaussian barycenter's characteristic function, divided by the nowhere-zero characteristic function of \(N(0,s^2)\), identifies \(M\sim N(\mu,c)\). Its actual mean is justified by RGR1.

For \(k>1\), perform the scalar argument for every \(u\in\mathbb Q^k\). The pushed-forward mean is \(u^\top M\), and its conditional variance is \(u^\top S u\). On one countable full-probability event all the characteristic-function identities hold. Continuity extends them to all real vectors and identifies \(\eta=N(M,S)\). Averaging gives \(M\sim N(\mu,A)\). Singular \(A\), singular \(S\), and zero-variance directions require no separate inversion or density.

## 6. GR14–GR18: compactness and strong integrability of random laws

The random kernels may be viewed as random elements of the Polish space \(\mathcal P_2(\mathbb R^k)\). Their finite second moments hold almost surely by the stated expectation bound; the usual weak-kernel measurability is also measurability for its Wasserstein Borel structure.

For \(p>2\), the set \(K_M=\{\eta:\int|x|^p\,d\eta\le M\}\) is compact in \(W_2\). The \(p\)-moment bound gives tightness, lower semicontinuity preserves it under weak limits, and
\[
 \int_{|x|>L}|x|^2\,d\eta\le M L^{2-p}
 \tag{RGR9}
\]
gives uniform second-moment tails. Thus every weakly convergent sequence in \(K_M\) converges in \(W_2\). Markov's inequality gives tightness of the laws \(Q_n=\mathcal L(\eta_n)\) on this space.

For bounded continuous \(h\) of two variables, \(\eta\mapsto\int h\,d\eta^{\otimes2}\) is bounded and continuous. One proves continuity by controlling mass outside a common compact set and approximating \(h\) there by finite sums of product functions. Therefore every subsequential limit \(Q\) has exactly the pair mixture in GR14. Applying the already established GR2 to a random measure with law \(Q\) identifies \(Q\) uniquely as \(\mathcal L(N(M,S))\), \(M\sim N(\mu,A)\). Tightness and this uniqueness give convergence of the whole sequence \(Q_n\).

The mean map is continuous in \(W_2\); so is
\[
 d(\eta)=W_2^2(\eta,N(\textstyle\int x\,d\eta,S)).
 \tag{RGR10}
\]
For example, use the triangle inequality and Gaussian translation continuity. Hence \(d(\eta_n)\to0\) in probability. The exact integrability estimate used in the manuscript follows by transport through the point mass at zero:
\[
 d(\eta)\le 2\int|x|^2\,d\eta
       +2\left(\left|\int x\,d\eta\right|^2+\operatorname{tr}S\right)
 \le4\int|x|^2\,d\eta+2\operatorname{tr}S.
 \tag{RGR11}
\]
Jensen gives \(\mathbb E(\int|x|^2d\eta_n)^{p/2}\le\mathbb E\int|x|^p d\eta_n\). Since \(p/2>1\), these estimates provide uniform integrability, which upgrades convergence in probability to the expectation convergence GR15. This is a substantive step; weak convergence of random laws alone would not pay the \(W_2^2\) expectation.

With all finite \(p\)-moment bounds, every fixed moment of \(m_n\) converges by Jensen and uniform integrability. The covariance map is continuous in \(W_2\), so its entries converge in probability to \(S\). Their norm is bounded by a constant times the second moment. Choosing \(p>2r\) yields uniform integrability of their \(r\)-th powers and hence convergence in every fixed finite \(L^r\).

Translate a coupling by the actual mean and use the \(|t|\)-Lipschitz exponential to obtain GR18, including its squared expectation. The ensuing assertion about a bounded variable measurable in the conditioning sigma-field is read with a fixed finite bound, or for a uniformly bounded family: if \(|B_n|\le K\), Cauchy–Schwarz bounds the multiplied expectation by \(K|t|\sqrt{\mathbb E d(\eta_n)}\). No rate is available for multipliers whose bounds grow with \(n\). This is the natural bounded-variable scope of the text, not a mandatory correction.

## 7. GR19–GR21: the same original Binder source and all formal labels

Fix the finite collection \(f_1,\ldots,f_k\) in GR19, strictly inside the continuum positive half-space. Compactness of each support gives \(|f_a(x/R)|\le C_a w_R(x)\) uniformly in \(R\), with the identical original Gaussian \(w_R\). The same holds for reflected functions and any fixed real linear combination of the reflected vector. At each fixed \(R\), the target itself has finite lattice support.

Write \(X_w=\sum_xw_R(x)\sigma_x\), \(V= \mathbb E X_w^2\), \(D=-\kappa_4(X_w)=2\delta_R V^2\). FO20 applies to this positive common source:
\[
 \sum_{x_1,\ldots,x_{2m}}\prod_j w_R(x_j)
       |\kappa_{2m}(x_1,\ldots,x_{2m})|
 \le t_m V^{m-2}D .
 \tag{RGR12}
\]
The physical labels need not be distinct. The finite proof sums all labelled cumulants, using pointwise Wick domination and the moment–cumulant expansion; its induction pays every partition with a non-pair block by \(D\), using \(D\le2V^2\). The positive scalar moment-deficit bound is applied only to \(X_w\). No mixed higher-cumulant sign theorem or signed-source Lee–Yang assertion is required.

For a real target combination with coefficients \(a_x\) satisfying \(|a_x|\le C_Tw_R(x)/\sqrt V\), multilinearity and RGR12 give
\[
 |\kappa_{2m}(\textstyle\sum_xa_x\sigma_x)|
 \le 2t_m C_T^{2m}\delta_R .
 \tag{RGR13}
\]
For its even moment, first expand in formal labels, take absolute coefficients, use nonnegative zero-field even spin correlations and then the labelled Wick bound. Summing the pairings gives
\[
 \mathbb E|T_R|^{2m}\le(2m-1)!!\,C_T^{2m}.
 \tag{RGR14}
\]
There is no pointwise comparison \(|\sum a_x\sigma_x|\le|\sum |a_x|\sigma_x|\). The manuscript explicitly avoids that false shortcut. Repeated physical endpoints are retained in both the moment and cumulant estimates; spin flip removes all odd moments.

I rechecked the actual proof of the FO20 induction and the complete automatic-moment manuscript. The finite free-volume limit is taken at fixed finite sources, followed by the absolutely summable \(w_R\) truncation at fixed \(R\). Deterministic \(\ell^1\) tails justify every fixed-order moment and cumulant passage. The displayed normalization remains the original \(V_R\), not a separately calibrated covariance. The automatic-moment manuscript's stronger full-tangent or normalizer hypotheses are not imported.

On the declared branch with \(\delta_R\to0\), the covariance matrices are bounded. Pass to any further sublist along which \(\Sigma_R,A_R\) converge. For each fixed real combination, the moment–cumulant formula and RGR13 give Gaussian limiting moments. The cosine series is uniformly absolutely summable in expectation because
\[
 \frac{\mathbb E|T_R|^{2m}}{(2m)!}
 \le \frac{C_T^{2m}}{2^m m!}.
 \tag{RGR15}
\]
Including the fixed characteristic-function parameter only changes \(C_T\). Thus termwise limits are legitimate; spin flip removes the sine expectation. Lévy continuity and all real combinations prove GR21. The covariance sublist is taken inside the same originally declared branch. No existence of that branch, unique covariance limit, second Gaussianizing list, or full-field convergence is asserted.

## 8. GR22: the actual complete microscopic plane law

This is the substantive Ising measure identification. The conditioning sigma-field is
\(\mathscr P=\sigma(\sigma_i:i_1=0)\) under the original infinite critical free state. It is neither a finite window nor a soft observation, native record, or vacancy-reweighted law.

I read the complete pinned PD manuscript and its independent review, and reconstructed PD's necessary infinite-volume step. In a finite half-box, fix an arbitrary entire plane pattern, with induced field \(g\), and bound the remaining outer-boundary field \(b\) by \(-h\le b\le h\), \(h\ge0\). The common monotone coupling sandwiches both the \(g+b\) and \(g\) laws between \(g-h\) and \(g+h\). It does not require the two middle laws to be ordered. For each finite set \(K\), the disagreement union bound and the finite DSS comparison give
\[
 d_{\rm TV}\big((\mu_{g+b})_K,(\mu_g)_K\big)
 \le\frac12\sum_{x\in K}[m_x(g+h)-m_x(g-h)]
 \le\sum_{x\in K}m_x(h).
 \tag{RGR16}
\]
The finite DSS theorem permits arbitrary signed \(g\). Only after \(g\) is removed does ferromagnetic graph/field monotonicity compare the last quantity to full plus-box magnetization. Critical plus-magnetization continuity makes it tend to zero, uniformly over every plane pattern and remaining outer pattern.

This uniform estimate constructs a measurable half-space kernel and removes the two possibly correlated outer boundary patterns in the DLR conditional product before averaging them. Reflection gives the same kernel on both sides. Therefore, under the actual original plane marginal, the reflected half-space restrictions are conditionally iid. For every fixed \(R\) the support of the finitely many \(Z_R^a\) is finite, so PD10 proves exactly
\[
 \mathcal L_\mu(Z_R,\theta Z_R)=\mathbb E_\mu\eta_R^{\otimes2},
 \quad
 \eta_R=\mathcal L_\mu(Z_R\mid\mathscr P).
 \tag{RGR17}
\]
Passing only finite-box unconditional laws weakly would not establish this identity; the uniform arbitrary-plane-pattern estimate is what supplies it.

The original critical continuity theorem is a prior established premise. I reuse the precisely recorded prior ADS and DSS primary reading scopes in the ledger; this review does not claim to have audited the entire 33-page critical-continuity paper. I did reconstruct the finite DSS proof and its applicability in that prior reading, and the complete PD implementation afresh here. There is no new rate in RGR16 as \(R\to\infty\); the infinite-state construction is completed first for each fixed \(R\).

Conditional means under this very \(\mathscr P\) give
\(A_R=\mathbb E_\mu m_Rm_R^\top\succeq0\) and
\(\Sigma_R-A_R=\mathbb E_\mu C_R\succeq0\).
All kernels are regular conditional laws on standard Borel spaces. These identities keep the unsquared original plane marginal appropriate to GR; they are not an unproved switch to the plane law from an independent-replica conditioning construction.

## 9. GR23–GR24: strong shape convergence and its exact quantifiers

The all-order moment bounds in Section 7 imply the GR14 hypothesis for \(\eta_R\) with every finite \(p\), because
\(\mathbb E_\mu\int|x|^p d\eta_R=\mathbb E_\mu|Z_R|^p\).
The pair mixture is RGR17, whose Gaussian limit is GR21. Applying Sections 2–6 gives
\[
 \mathbb E_\mu W_2^2\!\left(\mathcal L_\mu(Z_R\mid\mathscr P),
                              N(m_R,\Sigma-A)\right)\to0,
 \quad
 m_R\Rightarrow N(0,A),\quad
 C_R\to\Sigma-A\text{ in every fixed finite }L^r.
 \tag{RGR18}
\]
Every fixed moment of \(m_R\) converges. The random mean is the actual conditional mean at the displayed \(R\); no convergence on a common probability space to a particular realized Gaussian mean is asserted.

For the deterministic prelimit covariance \(S_R=\Sigma_R-A_R\), finite-dimensional positive square roots are continuous even at singular matrices. Coupling \(S_R^{1/2}G\) and \(S^{1/2}G\), with one standard normal \(G\), bounds their \(W_2\) distance by \(\|S_R^{1/2}-S^{1/2}\|_{\rm HS}\). The squared triangle inequality therefore proves the allowed replacement in GR23. There is no hidden lower-eigenvalue condition.

These conclusions apply to a fixed finite list of fixed smooth sources and a covariance-convergent sublist of a stipulated original \(\delta_R\to0\) branch. They give neither a uniform estimate in the source list nor a rate. In particular, they do not identify \(m_R\) as a measurable function of a limiting continuum trace.

## 10. GR25–GR26: the precise macroscopic square calculation

Use the same original plane law and two members \(Z_R,U_R\) of the fixed macroscopic vector. Set \(z=\mathbb E(Z_R\mid\mathscr P)\), \(u=\mathbb E(U_R\mid\mathscr P)\), \(c=\operatorname{Cov}(Z_R,U_R\mid\mathscr P)\). By the actual conditional iid half-space product,
\[
 \mathbb E[Z_R\theta Z_R\,U_R\theta U_R\mid\mathscr P]
     =\big(\mathbb E[Z_RU_R\mid\mathscr P]\big)^2=(zu+c)^2.
\]
Also \(\mathbb E(Z_R\theta Z_R)=\mathbb Ez^2\), and likewise for \(U_R\). Subtracting proves GR25 exactly at each fixed \(R\), with no Gaussian approximation.

For \(a=A_{ZU}\) and \(s=(\Sigma-A)_{ZU}\), RGR18 gives \(c\to s\) in \(L^2\), while uniform fourth moments of \(z,u\) control \(zu\) in \(L^2\). Thus
\[
 \mathbb Ec^2\to s^2,\qquad
 |\mathbb E[zu(c-s)]|\le\|zu\|_2\|c-s\|_2\to0,\qquad
 \mathbb Ezu\to a.
 \tag{RGR19}
\]
Moment convergence of the Gaussian limiting mean vector gives
\(\operatorname{Cov}(z^2,u^2)\to2a^2\).
Therefore the total limit is \(s^2+2as+2a^2=\Sigma_{ZU}^2+A_{ZU}^2\), as claimed. The off-diagonal \(a,s\) can be signed; the proof never requires the separate mixed term to be nonnegative. Uniform moments, rather than weak convergence alone, justify all products.

The ordinary-site vacancy response has a microscopic adjacent spin and can use a different forced annealed activity law. That spin is not one of GR19's fixed normalized smooth sources. Neither a growing number of such sites nor division by a vanishing plane precision is licensed by RGR18. I checked TI10 and the relevant VT scope in their exact source excerpts; GR26 does not close either microscopic square response. Its final unconditional Wick value also follows from GR21 and is not a new response lower bound.

## 11. Primary-source access and scope audit

After the author freeze, I independently retrieved the official [Zheng–Zhou v1 HTML](https://arxiv.org/html/2606.25976v1). The displayed ranges, including gap-filling reads, cover renderer lines 0–417; the paper's complete main body and proofs are at lines 31–405. The renderer reports 421 total lines, but I do not claim to have seen unreturned trailing lines 418–420 or original HTML bytes. Its Gaussian-directing-law result, scalar event localization and vector extension agree with the manuscript's use and attribution. GR14–18's strong random-law stability is audited from the manuscript's complete argument, not attributed to a stability theorem in that paper. The paper cites Hardy and Cramér results; reading this paper does not mean reading all those original foundational proofs. GR supplies the needed analytic arguments, which Sections 3–4 above reconstruct. The author's earlier failed-access record remains historically correct and unchanged.

I also independently read the primary author PDF [Cowling–Escauriaza–Kenig–Ponce–Vega, The Hardy uncertainty principle revisited](https://web.math.ucsb.edu/~ponce/co-es-ke-po-ve.pdf) in the exact returned ranges 0–646 and 1021–1286 of the 1612-line renderer. This includes the full Theorem 2 statement at 208–220 and its complete printed proof at 1097–1188, but not the complete preceding Theorem 1 proof or the entire 15-page paper. The equality scaling matches GR7: \(\beta^2=2a,\alpha^2=8/a,\alpha\beta=4\), with Fourier normalization affecting constants only. Theorem 2's proof invokes its preceding result; GR's complete complex-sector argument is the relevant self-contained proof here.

The parsed PDF line (3.1) displays an \(L^2\) symbol where Theorem 2's statement and context use \(L^\infty\). Screenshot calls returned text placeholders, not pixels actually inspected by me. I therefore retain the exact parsing caveat rather than claiming a visual correction. This typography issue is not a premise of any GR step. The 1933 Hardy article, the original Cramér article, the Newman antecedent paper and the 2026 survey were not newly read by me and are not imported as unaudited proof steps.

Every recorded web identity in the ledger hashes an exact serialized tool-returned object, not the official PDF or HTML file. The new retrievals supplement the author's historical source record; they do not retroactively change its access status or its disclosed exposure to secondary summaries. No independent priority or repository-wide novelty claim is added by this review.

## 12. Repository source scope and adoption disposition

I freshly fetched and independently verified eight exact repository/blob sources. The complete FO 370-LF manuscript and 101-LF independent review were already read during my immediately preceding DO task; here I reused those exact full reads and additionally reread FO LF 120–136 and 198–230 for the common-source induction. I freshly read all AT 155 LF, all PD 236 LF and all PD independent-review 287 LF. The new scope-only reads were TI LF 221–263; VT LF 1–42 and 219–267; and NG LF 224–268. NG's full text is my prior authored source, not a newly independent source audit. All eight exact identities and pinned paths are in the companion ledger.

The remaining eight entries in the author's bounded route-selection/dedup ledger were inspected as metadata, not newly fetched or re-audited in this GR review. This includes SA, FA, LC and the three earlier comparison topics with their associated reviews. None is a missing premise of GR1–GR26. I do not inherit the author's whole-file reading assertions as my own, and I do not certify a repository-wide priority search.

| Author assertions | Independent result |
|---|---|
| GR1–GR2 | Given-kernel moment identities and singular Gaussian rigidity: PASS |
| GR3–GR7 | Entire Fourier extension, subcritical sector control, all quadrants, measure scaling and zero variance: PASS |
| GR8–GR11 | Gaussian-tail extraction, zero-free entire MGF, logarithm coefficient bound and factor identification: PASS |
| GR12–GR13 | Event localization before averaging, countable full-probability law identity and rational-vector extension: PASS |
| GR14–GR18 | Random-\(\mathcal P_2\) tightness, unique mixture limit, mean/covariance continuity, UI and bounded-multiplier scope: PASS |
| GR19–GR21 | Same positive Binder source, arbitrary signed fixed targets, all repeated labels, moment passage and covariance sublist: PASS |
| GR22 | Actual complete-plane conditional product after uniform boundary removal, under the original critical state: PASS |
| GR23–GR24 | Average \(W_2^2\), all fixed mean moments, every finite covariance \(L^r\), singular prelimit covariance replacement: PASS |
| GR25–GR26 | Exact conditional square identity and justified fixed-macro product limits: PASS |

**Adoption recommendation:** adopt this frozen manuscript and the present independent review with the explicit same-branch/fixed-vector scope. A later adoption note may record the reviewer's newly obtained official full-paper access, without editing the author's historical freeze. No required mathematical correction remains.

The unresolved work is still the actual microscopic mean-screen response, trace sufficiency and the original native recovery mechanism, together with the positive non-Gaussian critical amplitude, scaling-limit existence and uniqueness, and conformal invariance. GR supplies a strong necessary shape description on a hypothetical vanishing-defect branch; it supplies no contradiction to that branch by itself.
