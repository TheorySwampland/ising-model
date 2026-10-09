# Independent full review of RP: thermodynamic radial states and phase comparison

Unit **Ising 3.3.7**, batch **008**. Reviewer **massive_curvature008**.
Date **2026-10-09 UTC**. Verdict: **PASS for the complete corrected manuscript and the scope stated below**.

The reviewer did not originate, develop or edit any RP proof before this review. Root and the RP author disclosed shared work on the Ward/infrared question and the one-site high-temperature estimate; neither is counted here as an independent reviewer. This reviewer authored the separate massive-curvature branch, whose results are not premises of RP. The developing Gaussian–Wells upper-comparison branch is also not a premise of this review or of the frozen RP manuscript.

## 1. Exact objects reviewed, correction and disposition

The entire original RP work manuscript, entire original handoff, entire new checker and entire saved checker output were read. The only requested change was insertion of two missing displayed addition signs in RP10. The author made that repair and updated the handoff. The full updated handoff was then read, and an independent byte comparison proved that the work manuscript changed only by those two characters.

The final identities independently computed for this review are:

| Object | Bytes | SHA-256 | Git blob SHA-1 |
|---|---:|---|---|
| [work/radial-phase.md](../work/radial-phase.md) | 42063 | 677dda94655e9ad31ec0b9c9c7cd741421cb8a405e250bd0063d4362a617d242 | f32b8eb45ab8e253c9229f15a6eac0782b6c4221 |
| [msg/radial-phase.md](radial-phase.md) | 18079 | 938d2b63b06d3eba52ca2370ddef0b60267ec0654cac49993d1998145799e973 | f69cff5731af8139211413abf41fadabd9c6e41b |
| [check/radial_phase.py](../check/radial_phase.py) | 7629 | 4bfa9df6e2b40f2b5e038b83be3d024e0230ef038d10fee495229fcefe8fc89d | 981abfc8c05d7d6dcb03a834830a1cddcdeae82f |
| [check/radial_phase.json](../check/radial_phase.json) | 1150 | 68ff77cb25dbd1daf485b62b55d6bfda69d522006060fade2d792fa970ef5dfa | 34ddc66d1fd7deac45564ee38ad3e1aa7c18a961 |

The original work manuscript was 42061 bytes, SHA-256 a3e09fc8798f2ba44935a9e8e9f02c627b20eeee646edfcf739a4d3584fe5a37, blob ae6abc3cbabb6e761e042b576b820cc6b639d76e. It was saved in full by the author at /tmp/ising337-rp008-pre-review-a3e09fc8798f2ba4.md; its identity was independently checked. Reversing the following two insertions reconstructs that complete original, so preservation does not depend solely on the temporary file:

~~~diff
- \sum_{y\sim x}J_{xy}E[\phi_x^{2r-1}\phi_y]
- h_xE\phi_x^{2r-1}.
+ +\sum_{y\sim x}J_{xy}E[\phi_x^{2r-1}\phi_y]
+ +h_xE\phi_x^{2r-1}.
~~~

The subsequent recurrence already used the intended sum. This was a displayed-formula defect, not a change in a bound or a hypothesis. No other mathematical or scope correction was required. The author’s checker was **not rerun**, and its code and output identities are unchanged.

The PASS covers actual positive-\(t\) radial Gibbs states, the explicit high- and low-temperature bounds, the magnetic transition boundary, the Gamma–Wells lower comparison, and the fixed-local critical hard-limit statements. It does not turn the one-sided transition estimate into a two-sided limit, and it does not prove any non-Gaussian conformal scaling limit of the original Ising field.

## 2. Model, moments and the complete thermodynamic construction

The retained diagonal is essential. For each fixed \(t>0,\beta\ge0\), RP uses
\[
 q=t+6\beta,\qquad
 \prod_{x\in H}|\phi_x|^t
 e^{-q\sum_x\phi_x^2/2+
       \beta\sum_{\{x,y\}\subset H,\ x\sim y}\phi_x\phi_y+
       \sum_xh_x\phi_x}\,d\phi .
\]
Boundary sites keep the same \(q\). Thus deletion or interpolation of edges leaves
\[
 q\sum_x\phi_x^2-2\sum_{\{x,y\}}J_{xy}\phi_x\phi_y
 \ge t\sum_x\phi_x^2
\]
whenever \(0\le J_{xy}\le\beta\) and degrees are at most six. This is the actual unmodified GC density at \(\beta_c\), with its well-defined finite-range specification. No containing-volume-dependent PT coefficient is being used.

I checked RP10 by differentiating
\(\phi_x^{2r-1}|\phi_x|^t\) separately on the two half-lines. The resulting corrected identity is
\[
 qE\phi_x^{2r}
 =(t+2r-1)E\phi_x^{2r-2}
 +\sum_{y\sim x}J_{xy}E(\phi_x^{2r-1}\phi_y)
 +h_xE\phi_x^{2r-1}.
\]
The boundary contribution at zero is of size
\(|\phi_x|^{t+2r-1}\), so it vanishes for the whole stated \(t>0\) range. No inverse-spin second moment is needed. At a site maximizing the \(2r\)-th moment, Young’s inequality absorbs at most \(6\beta\) times that maximal moment. This gives RP12. For bounded fields, the pointwise bound
\[
 |h_x||\phi_x|^{2r-1}
 \le \tfrac t2|\phi_x|^{2r}
       +\tfrac{H_0^2}{2t}|\phi_x|^{2r-2}
\]
gives the stated RP13 recurrence and its exact constants. RP14 follows from the second-moment quadratic inequality. The factorial growth of these bounds gives a uniform exponential-square moment at fixed \(t,\beta,H_0\); the claimed positive radii of convergence are valid.

The noncompact GKS argument is also valid. There are two logically separate ingredients:

1. For independent copies of an even one-site law, every \(E u^av^b\), with \(u=x+y,v=x-y\), is nonnegative by copy exchange, joint sign reversal, and the remaining even/even case. RP15 is exactly the odd-\(|B|\) part of the two multinomial expansions.
2. The positive-coefficient expansion is absolutely integrable for this law, including the doubled form used in the covariance proof.

For the second point, a useful explicit audit of the asserted RP9 domination is
\[
 |u_i u_j|+|v_i v_j|
 \le \sqrt{(u_i^2+v_i^2)(u_j^2+v_j^2)}
 \le (x_i^2+y_i^2)+(x_j^2+y_j^2).
\]
After multiplication by \(J_{ij}/2\) and summation, this costs at most
\(3\beta\sum_i(x_i^2+y_i^2)\). The two product measures have Gaussian coefficient \(q/2\), leaving exactly the positive coefficient \(t/2\). The source costs at most \(H_0\sum_i(|x_i|+|y_i|)\); any fixed polynomial is integrable against the remaining Gaussian tail. Termwise integration is therefore justified, rather than merely inferred from existence of polynomial moments.

With \(q\) fixed, adding vertices first as independent variables and then adding edges proves monotonicity of every local monomial expectation for nonnegative fields. The uniform moment bounds imply convergence of the directed net. Exponential-square integrability on every finite set gives moment determinacy as well as uniform integrability, so this yields a full local weak limit along every exhaustion, not only convergence of a selected list of moments along a subsequence. Cofinality under translations gives translation invariance. Negative uniform fields can be obtained by spin reversal.

For the DLR passage, the finite conditional kernel is bounded and continuous in the finitely many relevant exterior coordinates when applied to a bounded continuous observable. Compact exterior sets and the positive quadratic gap supply the necessary domination. Finite-volume DLR identities pass against bounded continuous exterior cylinders, followed by a monotone-class extension. The limiting conditional density also proves absence of an atom at zero at any site. This last fact is needed later when taking the sign map through a weak limit.

The \(h\downarrow0\) construction of \(\nu^\uparrow_{t,\beta}\) uses the same monotone moments and bounded-field estimates. It is a translation-invariant zero-field Gibbs state with the stated moments. No extremality, uniqueness at \(h>0\), or symmetric-mixture identification of the free state is required or silently assumed.

## 3. Real-field one-site bound and the uniqueness class

At precision one, direct integration by parts with the factor \(x\) gives
\[
 M_t''(s)=sM_t'(s)+(t+1)M_t(s),
 \qquad
 m_t'(s)=t+1+s\,m_t(s)-m_t(s)^2.
\]
These calculations have no singular boundary term. The identity
\[
 M_t(s)=e^{s^2/2}
 \frac{E|Z+s|^t}{E|Z|^t}
\]
then proves \(m_t(s)\ge s\) for \(s\ge0\). In detail, for \(r\ge0\),
\[
 \frac{d}{ds}\Pr(|Z+s|>r)
 =\varphi(r-s)-\varphi(r+s)\ge0 .
\]
Thus \(E|Z+s|^t\) is increasing for every real \(t>0\). The smooth Gaussian convolution handles \(0<t<1\) without differentiating a singular power at its origin. Since \(m_t(s)\ge s\ge0\), the Riccati equation gives
\(\operatorname{Var}_s X\le t+1\); symmetry covers negative \(s\). This establishes RP19 without a GHS assumption or a statement about complex zeros.

Exponential tilting is ordered by the monotone likelihood ratio. The quantile coupling therefore has \(W_1\) distance equal to the difference of means. Rescaling to precision \(q\) gives the exact asserted Lipschitz bound
\[
 W_1(\rho_{h},\rho_{h'})
 \le\frac{t+1}{q}|h-h'|.
\]
Each neighboring coordinate consequently has influence at most
\(a=\beta(t+1)/(t+6\beta)\).

I checked the finite stationary coupling step: joint quantile heat-bath updates preserve the two prescribed Gibbs marginals; their Cesàro averages are tight, the kernel is Feller, and a subsequential average limit is stationary. The one-site conditional CDF is strictly increasing and continuous, so the quantile continuity required here is available. The fixed marginals have the needed integrable coordinate differences. Stationarity gives the componentwise inequality used in RP21, and iteration of its nonnegative influence matrix is valid when
\[
 \alpha=6a<1
 \quad\Longleftrightarrow\quad \beta<1/6 .
\]
Boundary influence has to cross at least the distance to the complement. Averaging the finite comparison over any coupling of two exterior laws is legitimate when the two infinite states have uniformly bounded first moments. This gives exactly the uniqueness class asserted in RP, including its constructed states.

Differentiating the finite source comparison gives the covariance bound with matrix resolvent \(c(I-A)^{-1}\), \(c=(t+1)/q\). The susceptibility constant comes from summing the matrix series itself, whose row sum is at most \((1-\alpha)^{-1}\); it is not obtained by summing the coarser pointwise geometric bound. Thus
\[
 \chi\le\frac{c}{1-\alpha}
 =\frac{t+1}{t(1-6\beta)}
\]
has the stated constant. Uniform moments justify the finite-to-infinite covariance passage. Uniqueness then forces the two field-limit states to agree and yields zero spontaneous magnetization in this range.

## 4. FSS assumptions, normalization and the zero mode

I checked the original FSS source, rather than a secondary summary. The author-hosted scan was downloaded for this review and the actual page images of printed pp. 81–84 were rendered and read. They contain the definitions, Theorems 2.1–2.3, Lemma 2.4 and the full transfer-matrix/Hölder proof of Gaussian domination. The PDF identity is recorded in Section 10 below.

The paper’s Hamiltonian counts each nearest-neighbor edge once. Its positive Laplacian is
\[
 -\Delta=2d-\sum_{j=1}^d(T_j+T_j^{-1}),
\]
which is precisely RP’s \(L_{\rm lat}\), with symbol
\(\epsilon(p)=2\sum_j(1-\cos p_j)\). Theorem 2.1 has Gaussian MGF coefficient \(1/(2J)\); taking a second derivative gives coefficient \(1/J\) in Theorem 2.2. Substituting \(J=\beta\), and minimizing the squared gradient source norm for a zero-sum source, gives
\[
 E e^{(\phi,f)}
 \le \exp\!\left[\frac1{2\beta}(f,L_{\rm lat}^{-1}f)\right],
 \qquad \sum_xf_x=0 .
\]
This confirms RP’s bound \(C_L(p)\le1/(\beta\epsilon(p))\), with no missing factor of two.

FSS assumes that its a priori measure has every Gaussian exponential moment. The untruncated radial measure does not satisfy that assumption. RP explicitly applies the theorem first to
\(\mathbf1_{\{|x|\le B\}}|x|^t e^{-qx^2/2}dx\). In each fixed finite torus, the \(t\)-gap dominates the untruncated interacting density and every fixed real linear source. Hence both numerator and partition function have finite limits as \(B\to\infty\), which proves the stated bound for the desired measure. This repairs the source hypothesis before taking any thermodynamic limit.

No Lee–Yang input enters this use of FSS. Reflection positivity follows directly by expanding the cross-reflection factor \(e^{\beta\phi_x\theta\phi_x}\) with nonnegative coefficients, first with the cutoff; its tail limit is harmless in finite volume.

The Ward identity and Fourier bookkeeping were checked independently:
\[
 tE\phi_0^2+\beta E(\phi_0L_{\rm lat}\phi_0)=t+1 .
\]
The gradient is nonnegative. Exactly \(V-1\) nonzero modes contribute to its infrared upper bound, giving
\[
 0\le\beta E(\phi_0L_{\rm lat}\phi_0)\le\frac{V-1}{V},
 \qquad
 1+\frac1{tV}\le E\phi_0^2\le1+\frac1t .
\]
Subtracting the nonzero-mode contribution to the on-site variance gives RP26, including its finite \(1/(tV)\) correction.

The singular Riemann sum converges in three dimensions. The estimate
\[
 L^{-1}\sum_{0<|n|\le c\delta L}|n|^{-2}\le C\delta
\]
is uniform in \(L\); away from zero, ordinary Riemann convergence applies. Thus no positive spectral mass can accumulate at zero from the bounded nonzero modes. Every periodic limit point has an absolutely continuous off-zero spectral part, bounded by \((\beta\epsilon)^{-1}\), and an atom at zero of mass at least \(1-\mathfrak g_3/\beta\). The density is integrable, so the Riemann–Lebesgue argument yields the actual large-separation limit of its two-point function. The mean-ergodic contradiction with flip-symmetric translation ergodicity is valid. This does not identify the periodic state with the free state.

## 5. Pressure and spontaneous magnetization without Lee–Yang

The pressure bridge is a substantive and correct part of RP; periodic long-range order alone would not identify the specifically constructed field-limit magnetization.

For every bounded real \(h\), differentiating the finite \(\log Z\) along a bond interpolation gives \(E\phi_x\phi_y\). Its absolute value is uniformly bounded by the second-moment estimate, including during edge deletion. Tiling large boxes by fixed smaller boxes therefore has boundary cost per site \(O(1/\ell)+o_L(1)\); leftover slabs are controlled by the same moment bound and the one-site partition function. This proves existence of \(p(h)\). Removing only the wrap-around bonds proves equality of free and periodic pressures. The argument applies to all real \(h\), and evenness follows from spin reversal.

For \(h\ge0\), volume GKS bounds each finite-site mean above by \(m_h=E_{\nu^0_{t,\beta,h}}\phi_0\). Interior sites dominate a centered finite subbox mean. Taking spatial averages, then the subbox size to infinity, proves convergence of the finite pressure derivatives to \(m_h\). Convexity gives
\[
 p'_-(h)\le m_h\le p'_+(h).
\]
Both one-sided derivatives at positive \(h\) tend to \(p'_+(0)\) as \(h\downarrow0\). Consequently RP’s definition satisfies
\[
 m_{\rm sp}(t,\beta)=p'_+(0).
\]
This uses no analytic-pressure theorem or nonzero-field uniqueness theorem.

The periodic magnetization variable \(M_L\) has uniformly bounded fourth moment by convexity,
\(E M_L^4\le E\phi_0^4\). If its second moment is eventually larger than \(b^2\), Cauchy–Schwarz gives a uniform positive lower bound on \(\Pr(|M_L|>b)\). Spin reversal puts half of that bound on \(M_L>b\). Hence
\[
 \frac{Z_L^{\rm per}(h)}{Z_L^{\rm per}(0)}
 \ge c_b e^{hVb}.
\]
The logarithm and the pressure limit yield \(p(h)-p(0)\ge hb\); then \(h\downarrow0\) and \(b\uparrow\sqrt{1-\mathfrak g_3/\beta}\) give the claimed low-temperature lower bound. At the boundary value where this square root is zero, the assertion is simply nonnegativity.

## 6. The temperature reparameterization and what its monotonicity proves

The original-coordinate measures change their one-site law when \(\beta\) changes. It would be invalid to apply ordinary coupling GKS to those coordinates without accounting for that change. RP34 handles this correctly.

For fixed \(t>0\), the transformation
\[
 y=\sqrt{t+6\beta}\,\phi,\qquad
 k=\frac{\beta}{t+6\beta},\qquad
 \ell=\frac h{\sqrt{t+6\beta}}
\]
puts the family under the fixed precision-one a priori law. The edge coefficient \(k\) increases strictly with \(\beta\) and ranges in \([0,1/6)\); the inverse is
\(\beta=tk/(1-6k)\). GKS makes the reference spontaneous magnetization nondecreasing in \(k\).

Physical spontaneous magnetization is the reference value divided by \(\sqrt{t+6\beta}\). That factor is positive, so its **positivity set** is an upper interval, whether or not its magnitude is monotone. This is enough to define \(\beta_{\rm sp}(t)\) and prove the asserted strict-below/strict-above implications. No behavior at the endpoint of that interval is assumed. The bounds
\[
 1/6\le\beta_{\rm sp}(t)\le\mathfrak g_3
\]
refer to this magnetic boundary; they do not identify it with a susceptibility threshold or prove critical behavior there.

## 7. The complete Gamma–Wells lower comparison and its tails

For \(X\sim\rho_{t,q}\), \(X^2\) is Gamma with shape \((t+1)/2\) and scale \(2/q\). Set \(S^2=(t+1)/q\). The centered-square MGF is analytic near zero and equals
\[
 E e^{z(X^2-S^2)}
 =\exp\!\left[\frac{t+1}{2}\sum_{j\ge2}\frac{(2z/q)^j}{j}\right].
\]
All its Taylor coefficients are nonnegative. This proves every centered-square moment inequality in RP37, including the zero first moment, without extrapolating from the finite checker.

I checked every parity case in the Wells criterion. For independent symmetric \(Y_S=\pm S\), odd \(m+n\) gives zero and even/even gives pointwise positivity. In the odd/odd case, the symmetry \(Y_S\mapsto-Y_S\) permits \(n=m+2j\). The remaining integral is
\[
 E[(X^2-S^2)^mQ_j(X^2)],
 \qquad
 Q_j(u)=\sum_{\ell=0}^j
 \binom{2j}{2\ell}u^\ell S^{2j-2\ell}.
\]
This polynomial is nonnegative and nondecreasing on \([0,\infty)\). Because \(m\) is odd,
\((u-S^2)^m(Q_j(u)-Q_j(S^2))\ge0\). Adding the nonnegative centered-square term proves RP38 in all orders.

MSW’s displayed Wells theorem assumes compact support. RP does not apply that theorem directly outside its hypotheses; it proves the particular criterion and repeats the doubled comparison. The absolute expansion estimate is valid here too. The inequality in Section 2 of this review applies with the second field bounded by \(S\). Its Gaussian-tail cost in the first field is at most \(3\beta\sum x_i^2\); the second-field cost is a finite constant in the finite graph. This leaves
\[
 \prod_i|x_i|^t
 e^{-t\sum_i x_i^2/2+H_0\sum_i|x_i|}
\]
times a polynomial and a finite constant. Thus all termwise integrations in the comparison are justified.

The doubled integral of \(x^A-y^A\) has the correct normalization \(Z_\rho Z_S(E_\rho\phi^A-E_Sy^A)\), and the mixed moment criterion makes it nonnegative. The maximal possible constant lower radius is indeed fixed by the zero-coupling second moment, so \(S\) is optimal in this stated class. This is not an optimality statement about the thermal bound.

At the actual nearest-neighbor interaction the effective Ising coupling and source are \(\beta S^2\) and \(hS\). Sending volume to infinity before \(h\downarrow0\), and using the original Ising plus-state field limit, gives RP40 with the displayed factor \(S\). ADCS uses a physical field multiplied by the inverse temperature in its exponent; for a fixed positive inverse temperature this does not change the direction or value of the zero-field limit. RP explicitly states its own exponent-field convention.

Solving \(\beta(t+1)/(t+6\beta)>\beta_c\) gives
\[
 \beta>\frac{\beta_ct}{t+1-6\beta_c}
\]
exactly when the denominator is positive. This proves the one-sided \(\limsup\) statement. It supplies no eventual absence of magnetization for \(\beta<\beta_c\), and the manuscript explicitly preserves that gap. An upper comparison by a single bounded Bernoulli radius cannot reverse this all-monomial argument for the unbounded radial law, as its even moment roots are unbounded.

## 8. Critical hard limits: two distinct state classes and orders of limits

For the zero-exterior state, I checked the use of the full inherited RE20 proof and its hypotheses. It is uniform in the finite containing set for fixed observation region and \(t\ge1\). The new thermodynamic construction passes it to the infinite zero-exterior radial state at fixed \(t\). The absence of coordinate atoms at zero makes the sign-map passage legitimate. One then takes \(t\to\infty\) at fixed \(K,R\), and only afterwards \(R\to\infty\), using critical Ising plus-magnetization convergence. No rate in \(R\) is manufactured.

The passage from sign cylinders to continuous-coordinate local polynomials also holds. The inherited radial \(L^2\) concentration, together with RP12’s uniform high moments for \(t\ge1\), gives higher fixed \(L^p\) concentration by interpolation and uniform integrability. A finite product telescoping argument then identifies every fixed local polynomial moment with the corresponding Ising moment in the limit.

RP42–RP44 address a larger class through a different argument. Let \(\mu\) be any translation-invariant zero-field radial Gibbs state at \(\beta_c\) with finite second moment. Conditional on the neighbors and the sign at the selected site, the radius has the one-dimensional density from GC36, with
\[
 q=t+6\beta_c,\qquad
 |b|\le\beta_c\sum_{y\sim x}|\phi_y|.
\]
GC37–GC38 give conditional variance at most \(q^{-1}\), a mean Lipschitz constant \(q^{-1}\), and the stated zero-field mean bounds. Applying Minkowski **after returning to the unconditional law**, translation invariance and finite second moment give
\[
 M\le q^{-1/2}+m(0)+(6\beta_c/q)M,
 \qquad M=\|\phi_0\|_2.
\]
Because \(q-6\beta_c=t\), this proves the uniform second-moment bound for \(t\ge1\), and then
\[
 \||\phi_0|-1\|_2\le C_{\beta_c}t^{-1/2}.
\]
It never assumes a uniform moment under conditioning on an entire infinite sign configuration. This resolves the main possible state-class concern.

Disintegrating a finite-set DLR kernel further by its inside radii gives the finite Ising sign kernel at couplings \(\beta_cr_xr_y\), including crossing edges to the fixed outside signs. The original DLR kernel guarantees this conditional identity; no separate infinite-volume Ising law in a random environment is assumed. Edge interpolation has total variation cost at most
\(\beta_c\sum|r_xr_y-1|\). Cauchy–Schwarz and the unconditional radius estimate bound that cost by \(C|\Lambda_{R+1}|/\sqrt t\).

The exact-\(\beta_c\) kernel with any fixed outer signs is bracketed by finite plus and minus kernels. A common monotone coupling bounds the difference on \(K\) by the sum of critical plus magnetizations; the same bracket contains the prescribed infinite critical free state. This proves RP43 uniformly over all states in the stated class. The field-limit state belongs to that class by the earlier construction, so its magnetization tends to zero at \(\beta_c\), as RP44 asserts.

Vanishing magnetization at the single limiting temperature does not rule out positive magnetizations tending to zero from within an ordered phase. Therefore RP44 is not a proof of
\(\liminf_t\beta_{\rm sp}(t)\ge\beta_c\). The reviewer has not adopted the separate developing upper-comparison manuscript to close that gap.

## 9. Complete checker/output audit; no second execution

The checker uses exact rational arithmetic and integer polynomial coefficients. I read its entire source and the entire saved JSON rather than merely accepting the reported PASS. The single recorded execution was at **2026-10-09T07:51:07.723269+00:00**, under Python **3.12.14**.

The parameter grid and loops match the saved counts:

| Algebraic check | Count | Audit |
|---|---:|---|
| Gamma centered moments by direct expansion and cumulant recurrence | 255 | 15 parameter pairs and degrees 0–16; positivity also checked |
| First centered-square moment | 15 | Zero at the canonical radius |
| Wells mixed moments through total degree 16 | 2295 | 153 degree pairs for each of 15 parameters |
| Included odd/odd Wells pairs | 540 | A subset of the preceding group, not 540 additional independent checks |
| One-site MGF ODE coefficients | 65 | Five parameters and 13 coefficient identities |
| Doubled monomial formula | 16 | Degrees 1–16 |
| Higher Ward edge identity | 12 | Degrees \(r=1,\ldots,12\), including the coefficient-collision case |
| Temperature rescaling and contraction algebra | 30 | Five \(t\) values and six coupling values |
| Formal Wells threshold equality | 11 | Only positive-denominator parameter pairs |

The threshold variable in the last test is formal rational data. It is neither an estimate nor an identification of \(\beta_c\). The script’s treatment of the repeated monomial in the lowest Ward degree is correct. The finite checks do not replace the all-order, thermodynamic, DLR, infrared or pressure proofs.

No need for a new numerical issue arose, so neither this checker nor an older checker was run. The two-character formula repair does not change any checked algebra.

## 10. Dependency and primary-source audit

The root guide and this unit’s complete ENTRY, problem and input README had already been read in this research session. AGENTS2 was not read. All other units remained read-only, and no other unit’s theorem is used in RP.

The following dependency identities were independently checked. The reading scope is stated explicitly so that this review does not imply a new full audit of unrelated prior work.

| Dependency | Bytes | SHA-256 |
|---|---:|---|
| ENTRY.md | 5979 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 |
| input/problem.md | 2354 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 |
| input/README.md | 1567 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d |
| work/gaussian-cluster.md | 47436 | 43dc04db079e75efec5b650263ba970f3f70178b025bfbf1ab06766f58e8e846 |
| msg/gaussian-cluster-review.md | 39494 | 6548f0a203859ecee3f35663d2392923e6118c0f578dc1ca09cc8ad6b6290683 |
| work/radial-endpoint.md | 28091 | 1775bb9a0adcc1df2e8309756ff02bc84016bf0fae361734c95df0682d517443 |
| msg/radial-endpoint-review.md | 22766 | 9bb376460c039277ad8776c48ef2cab0f7435fcab07f23345b0ba9d4483d31d0 |
| work/information-flow.md | 12473 | 6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae |
| work/pinning-tangent.md | 14055 | dae4248120f2ef5bbc0553c2fb57427dcc4308c39c03e2d694222116e617ce0d |
| work/radial-zero-class.md | 24684 | 3245c3fa29b158ccb03fc552f854d827e75024a1890719c5200348856e25521a |

Actual adopted local proof scope:

- **GC:** the complete finite radial density/hard-endpoint argument GC23–GC24; the retained-diagonal GC31 definition; the complete one-site and critical local comparison proof GC35–GC40. The relevant existing review Sections 10–12 were read. The GC41–GC42 fixed-graph correction and failure discussion were also read for context; no such expansion supplies an RP phase theorem.
- **RE:** the complete derivation RE1–RE22 through the uniform \(O(|\Lambda_R|/t)\) critical comparison, including its conditional-kernel and changed-edge estimates; existing review Sections 1–5 covering those claims. The later distance-two and source-response developments are not premises.
- **IF:** IF1–IF3 were read to trace the critical plus-boundary input. RP only needs the critical-continuity conclusion in IF3, not the separate infinite-plane conditional-product theorem or its Ding–Song–Sun argument.
- **PT:** the actual finite definition and its volume-dependence distinction were checked. PT tangent and endpoint theorems are not used to prove any RP statement.
- **RZ:** the scalar definition and classification context were checked as a warning against assuming Lee–Yang for general \(t\). Its complex-zero classification is not an RP premise, and this review does not count as a new proof review of that classification.

Primary sources actually checked:

1. **Fröhlich–Simon–Spencer**, *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking*, Communications in Mathematical Physics 50 (1976), original scan at <https://math.caltech.edu/SimonPapers/65.pdf>. The full adopted Section 2 argument, printed pp. 81–84, was read in the original scan, including actual visual inspection of its mathematical formulas. The downloaded PDF was **1404869 bytes**, SHA-256 **108b70f69d707c77c46bb4d4870c9df43be635394d3013be043f8f1a566178e1**, stored for this review at /tmp/rp008-fss-primary.pdf. Web screenshot responses initially contained only placeholders; they were not treated as visual evidence. The later direct PDF render supplied that evidence. RP’s spectral and pressure consequences were independently checked above; no Lee–Yang step from FSS’s examples was adopted.
2. **Madrid–Simon–Wells**, *Comparison of Ising Models Under Change of Apriori Measure*, <https://arxiv.org/pdf/2201.10128v1>. The opening definitions, complete Section 2 comparison framework and proofs, Section 3 Theorem 3.1/Lemma 3.2 and their complete proofs through the Wells mixed-moment criterion, and Section 4 through Proposition 4.1 were read. The source’s compact-support restriction was checked. The noncompact argument in RP was then proved directly for the actual radial law, as audited above; a generic extension of every MSW statement was not assumed.
3. **Aizenman–Duminil-Copin–Sidoravicius**, *Random Currents and Continuity of Ising Model’s Spontaneous Magnetization*, <https://arxiv.org/pdf/1311.1937v3>. The original definitions (1.1)–(1.4), C1–C4, critical-temperature discussion, Theorem 1.2 and Corollaries 1.4–1.5 were freshly read. They match the nearest-neighbor three-dimensional original Ising model and the adopted critical-continuity/field-limit inputs. The long random-current proof is an already-reviewed inherited theorem; no new audit of every page or new critical-continuity rate is asserted here.

## 11. Research significance and remaining original-model gap

The manuscript supplies a consistent positive-\(t\) thermodynamic setting for the original unmodified radial interpolation. The new content includes a real-field bound that works for general \(t>0\), explicit disordered and ordered regions, a pressure proof that selects magnetized states without Lee–Yang, a legitimate transition boundary after fixing the reference measure, and the exact canonical Gamma–Wells lower radius. Its hard-limit argument also covers arbitrary translation-invariant Gibbs states with finite second moment, rather than only a chosen finite-volume exhaustion.

The following remain outside the proved scope:

- A two-sided limit of \(\beta_{\rm sp}(t)\), or a characterization of the state precisely on that boundary.
- Critical scale estimates for any positive-\(t\) radial model, uniformly strong enough to pass through the hard limit.
- A fixed power normalization and convergence along all real lattice meshes for the original Ising random distribution.
- Original-model non-Gaussianity, all Schwartz mixed moments, complete Osterwalder–Schrader properties and clustering, or full Möbius covariance.

Every limiting argument in RP is compatible with these limitations. The finite checker is supporting algebraic evidence, and the independent PASS is an audit of the stated theorem, not an additional solution of the original task.

**Final disposition: the exact corrected RP proof, updated handoff and unchanged checker/output listed in Section 1 pass this nonauthor full review.**

