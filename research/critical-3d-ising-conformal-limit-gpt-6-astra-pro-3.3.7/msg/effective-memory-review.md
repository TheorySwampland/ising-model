# Independent review of Gaussian force and memory

Unit: Ising 3.3.7. Batch: 005. Reviewer: cluster-compensation contributor. Author: effective_memory. Date: 2026-10-09 UTC.

**Focused-addendum update:** Section 11 passes Corollary EM4a and its stated Ornstein–Uhlenbeck consequence, and closes the local-noise rate condition through an exact status-only identity check. The original verdict and Sections 1–10 below are retained as a historical record of the earlier mathematical freeze.

**Verdict: PASS for the qualitative diffuse-force theorem, all stated characteristic and controlled-moment decoupling, the complete real-mesh strong-\(\mathcal S'\) white-noise limit, and the closed-form memory construction with its quantitative screening bounds.** The applications of the separate local-noise rate are correct reductions to that manuscript's LN4–LN7, but remain conditional on its independently approved status, as the reviewed manuscript explicitly states.

Reviewed manuscript: [effective-memory.md](../work/effective-memory.md), 32,014 bytes, SHA-256
5ef2bb49758832f0a09a49f0b7794b84fbcf0ba2b6d5435c7285791c43dd2e7b.

The reviewer first read the complete frozen manuscript 64fbced3b0642d4862adf9d66e2841dcf7a4cc907235dcc4a043b8eb6a53b71e, 31,908 bytes. The sole requested clarification was to define the spectral moments as \(\|H^{j/2}Y\|_2^2\), rather than writing \(\langle Y,H^jY\rangle\) when \(H^3Y\) need not exist. The author made this exact domain-notation change and explicitly distinguished a finite third spectral quadratic-form moment from existence of the vector \(H^3Y\). The amended passage and final file identity were checked. No theorem, numerical constant, or proof estimate needed mathematical correction.

The reviewer did not formulate the force argument, parity exponential bound, or memory construction. Root supplied the sharper parity proof of EM7 to the author; that proof was independently reconstructed in this review. The reviewer is an author of the separate cluster-compensation manuscript, which is not a premise for the effective-memory proof.

## 1. Original state and signed source domain

The model is the exact prescribed critical free Ising state on the full \(\mathbb Z^3\), with the rate-one-per-site heat bath and \(H=-L\). The force is
\[
f_x=H\sigma_x=\sigma_x-\tanh(\beta_c\sum_{y\sim x}\sigma_y).
\]
The field in EM28 is made from these forces, not from the spins of the original scaling-limit question.

The source condition throughout the general theorem is real \(\ell^1\), allowing signs. Each fixed source, its force series, its polynomial, and its exponential are bounded random variables before scale limits. The reviewer read the adopted [spectral-bridge.md](../work/spectral-bridge.md), SB1–SB11, at SHA-256 602d327fb15b91f9238be80ff8602b14dbfc6fcce191c5f0e437d007171475d5. Its proposition expressly covers real \(\ell^1\) sources, not only positive Gaussian profiles. Truncation gives uniform convergence of the spin and force sums; the third spectral-moment estimate for source differences gives convergence in the closed form norm. Thus \(A_b\in D(H^{3/2})\) is an available correctly scoped premise.

The strict original-lattice constant \(\kappa=\nu-6q\ge k_*>0\) is an adopted reviewed result from the full six-neighbor geometry. It is not inferred from the path, cycle or star used in the new finite checker. No previously passed Walsh enumeration was repeated.

## 2. Parity exponential bound

For a fixed finite coefficient truncation, condition on every odd spin. Every even-site conditional mean is then fixed, and the even spins are independent under the bipartite nearest-neighbor Gibbs specification. Each \(b_xf_x\) is centered and lies in an interval of length \(2|b_x|\).

For any centered bounded scalar variable \(U\) in an interval of length \(2|b_x|\),
\[
(\log E e^{tU})''=\operatorname{Var}_t(U)\le b_x^2.
\]
Integrating twice from zero proves the conditional bound \(E e^{tU}\le e^{t^2b_x^2/2}\), for either sign of \(t\). Apply this at \(2t\) to the even part, repeat with parities interchanged, and use unconditional Cauchy–Schwarz:
\[
E e^{tX_b}\le
\sqrt{E e^{2tX_b^{\rm even}}E e^{2tX_b^{\rm odd}}}
\le e^{t^2S(b)}.
\]
The two parity fields have not been claimed independent. Real coefficient signs do not affect the range bound. Uniform convergence for each \(\ell^1\) source justifies restoration of the full source.

Because \(\operatorname{Var}X_b\ge\kappa S(b)\), the unit-variance diffuse-force normalization supplies \(S(b)\le1/\kappa\). EM7 therefore yields all absolute moment bounds needed later, without relying on a sign of the cross carré du champ.

## 3. The random Stein coefficient and its concentration

The reviewer checked the score identity directly by conditioning only \(\sigma_x\):
\[
E[f_xF]=E[v_x\delta_xF].
\]
Since \(\delta_xF\) does not depend on \(\sigma_x\), one can equally use \(B_x=1-\sigma_xm_x\) inside that expectation. Summing with \(b_x\) gives
\[
E[X_bF]=E\Gamma(A_b,F).
\]

The derivative
\[
\delta_x X_b=b_x-\sum_{y\sim x}b_y\delta_xm_y
\]
has the envelope \(u_{b,x}\) in EM5. The \(\ell^2\) adjacency norm six gives all three bounds in EM6. The exact expression for \(J_b=\Gamma(A_b,X_b)\) is a sum of seven local-observable families with weights \(b_x^2\) and \(b_xb_{x+e}\). Their absolute sums are at most \(S(b)\), and their maxima at most \(\delta(b)^2\).

Tail triviality plus translation invariance provides a covariance modulus uniform over distant translates of each fixed bounded local observable. Splitting the weighted covariance sum into near and far pairs proves EM11. With \(S(b)\) bounded and \(\delta(b)\to0\), take the source limit first at fixed distance cutoff and then let the cutoff tend to infinity. This proves EM12 even when the coefficient sets are disconnected, move spatially, or have arbitrary signs. Finite-range covariance of the force is not mistaken for finite-range independence.

The identity \(EJ_b=EX_b^2\) is valid using the form domain:
\[
E\Gamma(A_b,HA_b)=\langle H^{1/2}A_b,H^{3/2}A_b\rangle
=\|HA_b\|_2^2.
\]
The boundedness of \(J_b\) also has the correct factor two from \(B_x\le2\).

## 4. Characteristic functions and all controlled mixed moments

The endpoint exponential estimate EM19 was independently recomputed. If the two endpoint values of \(U\) are \(\bar U\pm h\), then
\[
\delta_x e^{iU}=\frac{ih}{2}\int_{-1}^1e^{i(\bar U+th)}\,dt.
\]
For either actual endpoint \(s=\pm1\),
\[
\left|\delta_xe^{iU}-ih e^{i(\bar U+sh)}\right|
\le \frac{|h|^2}{2}\int_{-1}^1|t-s|\,dt
=|h|^2.
\]
This verifies both the evaluation convention and the constant.

For \(U=sX_b+Z\), the score identity gives the two leading terms \(isJ_b\) and \(i\Gamma(A_b,Z)\). Their error is bounded by
\[
4\delta(b)\{s^2M_\beta^2S(b)+\|a\|_2^2\},
\]
because \((sg+a)^2\le2s^2u^2+2a^2\) and \(B_x\le2\).
The deterministic cross bound
\[
|\Gamma(A_b,Z)|\le2\sqrt{S(b)}\|a\|_2
\]
is valid for signed sources. Multiplication by the integrating factor in the scalar characteristic-function equation gives EM16, uniformly on fixed compact parameter sets. Reversing the interval for negative \(s\) leaves the integrating-factor ratio at most one.

This part needs no moment bound, variance bound or limiting law for the slow source \(Z\). Its coefficient square sum going to zero is the relevant condition. A weak limit of the slow vector, when present, then combines with tightness of the force and factorization of characteristic functions to give independence.

For EM17 the additional uniform absolute moments of every slow source are essential and are explicitly assumed. The reviewer checked the multivariate endpoint Taylor expansion. Uniform moment bounds control the polynomial remainder, and
\[
\sum_x|b_x|\left(u_{b,x}+\sum_j|a_{j,x}|\right)^2
\le C_m\delta(b)\{S(b)+\sum_j s_j\}.
\]
Replacing \(J_b\) by one costs its \(L^2\) error multiplied by a uniformly \(L^2\)-bounded polynomial. Each cross derivative costs \(C\sqrt{s_j}\). This gives the Gaussian moment recurrence in EM22, including the separate \(k=1\) initial case. The recurrence proves the stated uniform comparison with \(\gamma_k E\prod Z_j^{\ell_j}\) even when the latter moments do not converge. No unasserted moment conclusion is attached to the characteristic estimate alone.

## 5. Full real-mesh force field

The force covariance is exactly
\[
E f_xf_y=\nu\mathbf1_{x=y}-q\mathbf1_{x\sim y}.
\]
Consequently the covariance of \(\mathscr F_a(\varphi)\) and \(\mathscr F_a(\psi)\) is EM29, with a main term
\(\kappa a^3\sum_x\varphi(ax)\psi(ax)\) and a discrete-gradient error \(O(a^2)\).
The latter follows by integrating Schwartz derivatives across one mesh step and then summing the uniformly decaying derivative envelope. These are ordinary Riemann-sum statements for arbitrary real mesh.

For a nonzero Schwartz test, the limiting variance is \(\kappa\|\varphi\|_2^2>0\), and the normalized force coefficient maximum tends to zero. A signed linear combination of tests is another real Schwartz test, so EM2 and Cramér–Wold identify every finite-dimensional Gaussian limit. EM7, Hölder and uniform lattice-square sums supply uniform integrability of every mixed monomial.

The reviewer independently opened the primary [Biermé–Durieu–Wang PDF](https://arxiv.org/pdf/1706.09326), retrieved as arXiv:1706.09326v1, and checked:

- The definition of a generalized random field and the strong-dual convergence in Section 2.
- Theorem 2.3 and Corollary 2.4, which expressly conclude convergence with respect to the strong topology.
- Proposition 3.8 and Corollary 3.9, identifying coordinate/cylinder and strong-dual Borel sigma-fields.
- Theorem 5.1 and the complete displayed proof in Section 5, including its tightness reduction and Lemmas 5.2–5.3.

The adopted theorem requires pointwise convergence of characteristic functionals to one continuous at zero in \(\mathcal S\). Here the candidate functional is exactly
\(\exp[-\kappa\|\varphi\|_2^2/2]\), which meets that requirement. At each fixed mesh the bounded force series defines an actual measurable tempered distribution, not merely a formal collection of scalar variables. Thus the use of the continuity theorem is valid. Applying the same argument to every sequence of real meshes approaching zero proves the complete mesh assertion.

The cited continuity theorem supplies strong-dual tightness; scalar Cramér–Wold alone would not have supplied it. No independent tightness of the original spin field is asserted.

For the original candidate spin coefficients \(c\,b^{3-\Delta}\psi(bx)\), the square sum is \(O(b^{3-2\Delta})\), which vanishes for the allowed \(\Delta\in(1/2,1)\). Independence of the force white noise from any eventual spin-field limit therefore follows at the level stated. Existence, uniqueness, fixed normalization and mixed-moment bounds of that spin limit remain separate premises.

## 6. The unbounded compression and its domain

The clarification requested during review matters here. The quantities \(m_j\) are finite spectral quadratic-form moments, not applications of \(H^j\) as an everywhere defined vector operator.

The reviewer reconstructed the compression rather than treating \(QHQ\) as formal matrix multiplication. Since \(Y\in D(H)\subset D(H^{1/2})\), the projection
\(Qu=u-\langle Y,u\rangle Y\) preserves the form domain. Its restriction to the closed subspace \(Q\mathcal H\) is dense and closed, producing a nonnegative self-adjoint \(K\).

Because \(HY\in D(H^{1/2})\), \(r=HY-dY\) belongs to the restricted form domain and
\[
\|K^{1/2}r\|_2^2=m_3-2dm_2+d^3.
\]
For \(u\in D(K)\), decompose every full form-domain test as
\(z=\langle Y,z\rangle Y+Qz\). The full form pairing then equals
\[
\mathcal E(u,z)
=\langle Ku+Y\langle r,u\rangle,z\rangle.
\]
This proves \(u\in D(H)\) with \(Hu=Ku+Y\langle r,u\rangle\). Conversely, restriction of a full operator-domain vector in \(Q\mathcal H\) gives \(Ku=QHu\). Thus
\[
D(H)=\mathbb RY\oplus D(K)
\]
and the off-diagonal block is the bounded rank-one map determined by \(r\).

These facts justify the Duhamel equation on the original infinite-state Hilbert space. The equations for \(z(t)=Qe^{-tH}Y\) give
\[
z(t)=-\int_0^t e^{-(t-s)K}r\,\rho(s)\,ds,
\]
and hence the positive sign in
\[
\rho'=-d\rho+k*\rho.
\]
This is the correct dissipative-generator convention. Positivity and complete monotonicity of \(k(t)=\langle r,e^{-tK}r\rangle\) follow from the spectral theorem for \(K\). No pointwise positivity or Markov property of \(e^{-tK}\) is needed or claimed.

## 7. Resolvent and screening constants

Solving the two blocks of \(s+H\) for \(s>0\) gives
\[
R(s)=\{s+d-M(s)\}^{-1},\qquad
M(s)=\langle r,(s+K)^{-1}r\rangle.
\]
The inequality \(R(s)\le1/s\) from \(H\ge0\) yields \(M(s)\le d\); \(M(s)\ge0\) is spectral positivity. Monotone convergence at \(s\downarrow0\) proves
\[
\int_0^\infty k(t)\,dt=M(0)\le d,\qquad
M(0)=d-\frac1{\int_0^\infty\rho(t)\,dt},
\]
including an infinite correlation time. The proof never assumes \(K^{-1}r\in L^2\).

The variance and form-energy estimates were independently checked:
\[
(k_*/(2\nu))d\le v=m_2-d^2\le2d,\qquad
0\le\xi\le(C_3/\nu)d
\]
once \(d\le k_*/(2\nu)\). The upper bound \(m_2\le2d\) follows from the nearest-neighbor adjacency norm and \(6q\le\nu\), while \(\xi\le m_3\) follows from \(m_2\ge d^2\).

With \(a_*=k_*/(2\nu)\) and \(T_*=k_*/(4C_3)\),
\[
k(t)\ge v-t\xi\ge a_*d/2\quad (0\le t\le T_*),
\]
so the integrated constant is \(k_*^2/(16\nu C_3)\), as stated. Weighted spectral Cauchy–Schwarz gives
\[
M(s)\ge \frac{v^2}{sv+\xi}
\ge d\,\frac{a_*^2}{2s+C_3/\nu}.
\]
At zero the screening fraction is \(p_*=k_*^2/(4\nu C_3)\le1/4\), giving the correct correlation-time factor \(1/(1-p_*)\). This proves a definite microscopic contribution to screening of bare damping; it does not prove complete screening or a sharp dynamic exponent.

Finally
\[
\widehat R=(HY-dY)/\sqrt v,\qquad X=HY/\sqrt{m_2}
\]
differ in \(L^2\) by \(O(\sqrt d)\), since \(v/m_2=1-O(d)\). This is enough for the stated one-time Gaussianity and independence. It supplies no Gaussian-process limit for \(e^{-tK}r\).

## 8. Quantitative local-average dependency

The reviewer read the local-observable bounds LN4–LN7 in [local-noise.md](../work/local-noise.md), at its initial SHA-256 435a60daaa7f7b75bf698a81fe01321d4df98d6faeeb35037f936e1c280cf15a, and checked the required substitution.

For any fixed smooth force profile after normalization, the weights \(b_x^2\) and \(b_xb_{x+e}\) obey
\[
|q_{N,x}|\le C N^{-3}(1+|x|_\infty/N)^{-M}
\]
for a fixed \(M>3\). All seven random factors in \(J_b\) have a fixed finite support independent of \(N\). Thus LN5, if independently approved, gives \(\eta_N=O(N^{-1/2})\). The other terms in EM16–EM17 are \(O(N^{-1/2})\) for \(Y_N\) and \(O(N^{-3/2})\) for the normalized force maximum. The claimed quantitative refinement follows with no missing normalization factor.

The full independent review of the separate local-noise theorem is not duplicated here. The present review approves the reduction to its stated hypothesis while preserving the explicit pending label. All qualitative force limits and all memory inequalities above are proved without that rate.

## 9. Exact checker and a failed positivity shortcut

The reviewer read the complete 10,898-byte [checker](../check/effective_memory.py) and the complete 1,374-byte [stored result](../check/effective_memory.json), without running either the new checker again or any previous checker.

Their identities are:

| File | SHA-256 |
| --- | --- |
| check/effective_memory.py | f7c28513cecf1732d48e418182171bae63efc082a74688f20dce4212f89f5487 |
| check/effective_memory.json | 88796ba00b0bb4b7903135a11fe9d6c247f0e9c3af99aa408929c3dc739cf736 |

The JSON's embedded checker hash agrees. Its one recorded run is PASS: 80 score-polynomial identities, 3,520 endpoint expansions, 12 Schur-complement values with positivity and spectral-Cauchy checks, 20 convolution Taylor identities, and one negative cross-coefficient configuration.

The finite matrix compression uses the correct variance normalization for the unnormalized source and the reversible spin inner product. Its extension has a zero direction along the projected source, which does not affect the resolvent pairing with \(r\). The convolution Taylor formula correctly has no binomial coefficient after integrating the exponential generating series.

The star witness was also checked directly on paper. At center plus with three plus and three minus leaves and \(\tanh J=4/5\), the center term is \(-19/5\). Each leaf derivative is \(21/41\), and the six leaf coefficients \(B_x\) sum to six. Thus
\[
\Gamma(A,HA)=-19/5+6(21/41)=-149/205.
\]
This rejects a proposed pointwise-positive Stein density; it does not reject the averaged identity or any critical-lattice statement. The main proof correctly allows a signed \(J_b\).

## 10. Permitted interpretation and remaining gap

EM46 is exactly the old cubic interface after division by
\(\alpha_N=d_N/\sqrt{v_N}\asymp\sqrt{d_N}\). Leading Gaussian independence only says that its numerator tends to zero before that division. It does not determine the order-\(\alpha_N\) signed correlation, which can still contain the fourth deficit.

The accepted results concern an explicitly normalized microscopic force field and the exact memory of the original heat bath. They do not construct the original static spin field, prove its non-Gaussian amplitude, fix its scaling exponent, or establish Möbius covariance. An independent leading white noise does not imply Gaussianity of the original Ising field, and positive memory does not imply a closed Markov approximation.

No substantive proof error remains in the reviewed mathematical version. Any subsequent status-only change or adoption of the separately approved local-average rate should preserve this distinction and be recorded against its final hash.

## 11. Focused addendum: bare-clock obstruction and closure of the rate dependency

**Addendum verdict: PASS.** This supplement reviews the mathematical additions in the 35,149-byte [effective-memory.md](../work/effective-memory.md), SHA-256
2d0413d819ef94b8bc28a2e3ee2337baf6157be40c954990c044d8cf4c776e39.
The preceding complete review, before this supplement and its introductory status note were added, had SHA-256
b2198ede079872823ce69a8a3fad31e73286632284f4c359e081694691743f23.

The reviewer inspected the complete actual diff from the previously approved mathematical freeze 5ef2bb49758832f0a09a49f0b7794b84fbcf0ba2b6d5435c7285791c43dd2e7b. The additions are Corollary EM4a, equations EM44a–EM44b, the subsequent two-time uniform-integrability argument, and corresponding outcome and failed-candidate descriptions. The other changes close the local-noise pending labels and identify its completed review. No older mathematical estimate, domain assertion, or normalization changed. The review below is restricted to those additions and the dependency transport; previous proofs and checker runs were not repeated.

### 11.1 The varying Laplace argument is controlled uniformly

For each fixed real \(z>0\), put
\[
 b_N(z)=\frac{a_*^2}{2zd_N+C_3/\nu},\qquad
 p_* = \frac{k_*^2}{4\nu C_3}.
\]
The already approved EM39 gives \(d_N>0\) and \(d_N\to0\) along all real \(N\to\infty\). EM43 is an inequality for every \(s\ge0\), with constants and a lower threshold for \(N\) independent of \(s\). Its substitution at the moving argument \(s=zd_N\) therefore gives
\[
 \frac{M_N(zd_N)}{d_N}\ge b_N(z),\qquad
 0<b_N(z)\le p_*\le\frac14,\qquad b_N(z)\longrightarrow p_*.
\]
There is no passage from a fixed-\(s\) asymptotic statement to an uncontrolled shrinking argument.

The change of variables \(\tau=d_Nt\) supplies the necessary Jacobian \(d_N\), and the exact Schur identity yields
\[
 \Lambda_N(z):=\int_0^\infty e^{-z\tau}\rho_N(\tau/d_N)\,d\tau
 =d_NR_N(zd_N)
 =\frac1{z+1-M_N(zd_N)/d_N}.
\]
The exact denominator is at least \(z\), since \(0\le M_N(s)\le d_N\). It is at most \(z+1-b_N(z)\), whose lower bound is \(z+1-p_*\ge z+3/4\). Both are positive, so taking their reciprocals gives the direction in EM44b. Taking a lower limit proves
\[
 \liminf_N\Lambda_N(z)\ge\frac1{z+1-p_*}
 =\frac1{z+1}+\frac{p_*}{(z+1)(z+1-p_*)}.
\]
The second term is a fixed strictly positive gap for each fixed \(z>0\). This proof uses the same all-real-scale bounds as EM43 and does not require an integer-scale or selected-scale subsequence.

### 11.2 The covariance and specified OU exclusions follow

The spectral measure of the variance-one vector \(Y_N\) for \(H\ge0\) is a probability measure. Hence
\[
 \rho_N(t)=\int_{[0,\infty)}e^{-t\lambda}\,d\zeta_{Y_N}(\lambda)
 \quad\hbox{obeys}\quad 0\le\rho_N(t)\le1.
\]
If any scale subsequence had \(\rho_N(\tau/d_N)\to e^{-\tau}\) for Lebesgue-almost every \(\tau\ge0\), the integrable dominating function \(e^{-z\tau}\) would give \(\Lambda_N(z)\to1/(z+1)\). This contradicts the preceding strictly positive gap. Pointwise convergence is a special case. No unproved temporal tightness is used.

For the stated stationary, unit-variance, unit-rate Ornstein–Uhlenbeck finite-dimensional limit, fix any \(\tau\ge0\). Stationarity and the approved Lee–Yang fourth-moment bound imply
\[
 E\left|Y_N(\sigma_0)Y_N(\sigma_{\tau/d_N})\right|^2
 \le\bigl(EY_N(\sigma_0)^4\,EY_N(\sigma_{\tau/d_N})^4\bigr)^{1/2}
 \le3.
\]
The two-time products are uniformly integrable. Convergence of the corresponding two-dimensional distributions to that stationary OU pair would therefore give covariance convergence to \(e^{-\tau}\). Finite-dimensional convergence for every time pair would imply precisely the already excluded pointwise covariance limit. The manuscript correctly restricts the conclusion to this specified rate and clock. It does not exclude another rate, another clock, a corrected source, or a Gaussian limit with nontrivial memory.

### 11.3 The separate local-noise rate now has an approved source identity

The reviewer checked the independent review's verdict, bound source identity, applicable local-average analysis, and scope. [local-noise-review.md](local-noise-review.md), SHA-256
fa59ee0fef76533015281e2085549ee8e6ea33e1ef3bd3315e4d43e7aab7aecf,
records lattice_ward's complete nonauthor **PASS for LN1–LN17** against the 17,136-byte mathematical freeze
435a60daaa7f7b75bf698a81fe01321d4df98d6faeeb35037f936e1c280cf15a.
The present reviewer had already read LN4–LN7 and checked their precise application in Section 8 above; that reduction was not repeated.

The current [local-noise.md](../work/local-noise.md) has SHA-256
00d62851967d95bb0c8d76447d19542969b59cb3b05c966734cf42ec82832ebd.
The reviewer independently reversed the following two text substitutions in memory and computed the exact original mathematical SHA-256 435a60daaa7f7b75bf698a81fe01321d4df98d6faeeb35037f936e1c280cf15a:

1. `**PASS after [nonauthor review by lattice_ward](../msg/local-noise-review.md).**` was restored to `**Draft for independent review.**`.
2. `The complete [independent review](../msg/local-noise-review.md) passed; final file identities are recorded in the batch manifest.` was restored to `Independent review and final source identities will be linked after completion.`

This is an exact byte-level transport of approved mathematics, not a new review of LN1–LN17. No source file was changed by the reversal check. It closes the historical conditional wording in Section 8: EM13's fixed-profile \(O(N^{-1/2})\) concentration rate, its stated characteristic-function and controlled mixed-moment refinements, and the corresponding stated error estimate in EM46 now have an independently approved dependency. The general arbitrary diffuse-source theorem remains qualitative unless the additional spatial weight hypotheses for a quantitative local average are imposed.

### 11.4 Final scope and validation record

The checker and stored-result identities remain those in Section 9. No checker was rerun: the new corollary is an analytic consequence of the already reviewed uniform EM43 and exact Schur formula, with its only additional passage being the explicitly justified dominated-convergence and uniform-integrability arguments above.

**Current final verdict: PASS for the complete mathematical freeze 2d0413d819ef94b8bc28a2e3ee2337baf6157be40c954990c044d8cf4c776e39, including EM44a–EM44b and the now-approved stated local-noise rate applications.** The original spin scaling limit, its non-Gaussian amplitude, and its conformal covariance remain unresolved. An author update that only replaces the pending-addendum status text should be transported to this reviewed identity by an exact reverse diff and hash check.

