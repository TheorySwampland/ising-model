# Independent full review of GW: Gaussian–Bernoulli upper comparison and phase stability

Unit **Ising 3.3.7**, batch **008**. Date **2026-10-09 UTC**.
Reviewer **massive_curvature008**.
Verdict: **PASS for GW1–GW38 and the exact objects identified below**.

This reviewer did not participate in the GW candidate, derivation, algebraic cross-check, proof writing or calibration before receiving the frozen manuscript for review. Root authored GW. The RP author’s disclosed check of the candidate and pressure warning were contributions, not a nonparticipant review. My preceding independent review of RP supplies a checked dependency; it is not a substitute for the independent analysis of the new GW comparison completed here.

No mathematical or scope defect requiring an author revision was found. I did not modify the author’s files or run any mathematical checker. The first invocation’s missing dependency, preserved original source, traceback, code-derived counts and matrix-only resumption were reviewed as a two-stage history, not relabeled as one uninterrupted successful run.

## 1. Exact reviewed artifacts

The complete work manuscript, complete handoff, complete final checker, complete first-run record including its full embedded original checker, and complete final output were read. Their independently computed identities are:

| Artifact | Bytes | SHA-256 | Git blob SHA-1 |
|---|---:|---|---|
| [work/gaussian-wells.md](../work/gaussian-wells.md) | 26363 | 459be61e0e2f40f336b33d3c2c27769931d805f5c7c00ab7c66a3927a2c9f71f | 7c07936884c3886826403f28cd5f2f535b5981fd |
| [msg/gaussian-wells.md](gaussian-wells.md) | 14134 | 2ada0a34e16fa56b367ebec3b013c8a9a50d1a4c4cb48f0a5130c36e679b568c | 07f835e56c8af43a8822d6c9827d7500a2cb099f |
| [check/gaussian_wells.py](../check/gaussian_wells.py) | 10042 | 6410d8029c73f671274abf7c7e6194293385c62b8a7bdf714860fb79ee6e835d | 4bf4791fbb60e4dcf34473809428d7db73f089a1 |
| [check/gaussian_wells.json](../check/gaussian_wells.json) | 1765 | 8f0a090c35129678e368b4906e0e52f616d44c20966fecb864bf6ef1b536d7c5 | 1b55de43b4e66fc054091d401ea183c4391a102d |
| [check/gaussian_wells-first-run.json](../check/gaussian_wells-first-run.json) | 9532 | bb432bcb16e6179b405dd35c4dbc194ecb75088df5b5cf06f21b3eded743bc94 | e7bad2cad264995fa18200a7e0a702e0e99fd3bb |

The proof is for every real one-site parameter \(t\ge0,q>0\); its interacting radial phase statements require \(t>0\). No step limits \(t\) to even integers or assumes radial Lee–Yang. The thermodynamic phase boundary is specifically RP’s magnetic threshold for the retained-diagonal, unmodified GC family.

## 2. Exact one-site threshold: the all-index argument is complete

I independently reconstructed the square MGFs and the mixed-moment proof. If
\[
 X=a\varepsilon+q^{-1/2}Z,\qquad
 Y\sim\rho_{t,q},\qquad U=X^2,\quad V=Y^2,
\]
with independent variables, then
\[
 c=2/q,\quad \alpha=\tfrac12,\quad b_0=(t+1)/2,\quad
 \theta=qa^2/2
\]
give the two MGFs in GW14. The symmetric sign mixture has the same square distribution as the single shifted normal \((a+q^{-1/2}Z)^2\). Its Poisson mixture description has central Gamma shape \(\alpha+N\), with \(N\) of mean \(\theta\). This identifies an ordinary positive one-site probability law only; it says nothing about independence after adding spatial interactions.

For the shifted shapes needed after the power tilt, the coefficient of \(u^kv^{n-k}\) in the logarithmic \((U-V,U+V)\) MGF is exactly
\[
 c^n\binom nk
 \left[
 \frac{\alpha+p+j+(-1)^k(b_0+p)}n+\theta
 \right].
\]
For odd \(k\), this is proportional to \(j-t/2+n\theta\); for even \(k\), both shape terms have the positive sign. Thus every coefficient is nonnegative when \(\theta\ge t/2\), including the degree-one equality case \(j=0,\theta=t/2\). Exponentiation preserves nonnegative Taylor coefficients. Joint analyticity in a neighborhood of \(u=v=0\) follows from the square MGFs, so these coefficients are the actual mixed moments divided by factorials.

The crucial power-tilt identity GW18 is correct. Writing
\[
 A_{p,j}=\binom pj(\alpha+j)_{p-j},
\]
differentiation gives the recurrence
\[
 A_{p+1,j}=(\alpha+p+j)A_{p,j}+A_{p,j-1}.
\]
The displayed closed form satisfies it, including the two boundary indices. Differentiating the exponential supplies \(\theta c\) and two additional inverse powers of \(1-cz\); differentiating the power supplies one additional inverse power. These are exactly the shape shifts \(\alpha+p+j\), rather than a single central-Gamma shift. Differentiating the central MGF gives \(c^p(b_0)_p\). Together these prove GW19, with its prefactor \(c^{2p}(b_0)_p\) and nonnegative finite weights. The weights need not sum to one before division by \(E(UV)^p\); the stated unnormalized moment identity is exact.

It follows that
\[
 E(U-V)^r(U+V)^\ell(UV)^p\ge0
\]
for every \(r,\ell,p\ge0\). This is the all-order fact actually required. Positivity of the unweighted odd differences alone would not suffice.

I checked all parity cases in GW20. Independent symmetric signs make odd total degree vanish, and even/even indices give a pointwise nonnegative integrand. For odd indices, reversing the sign of \(Y\) permits the ordering \(m=n+2r\). Averaging the relative sign gives
\[
 (U-V)^n
 \frac{(\sqrt U+\sqrt V)^{2r}+(\sqrt U-\sqrt V)^{2r}}2
 =\sum_{j=0}^{\lfloor r/2\rfloor}
   \binom r{2j}4^j
   (U-V)^n(U+V)^{r-2j}(UV)^j.
\]
Every term is covered by the established cone, so unequal odd indices are fully accounted for.

Necessity is already the \((1,1)\) moment:
\[
 E(X+Y)(X-Y)=a^2-t/q .
\]
Thus \(qa^2\ge t\) is both necessary and sufficient. At equality the second moments match, while the fourth cumulants differ as described by the checker. The endpoint \(t=0,a=0\) is equality of the two Gaussian laws, and the proof also covers larger \(a\) at \(t=0\). No stochastic ordering of the signed variables is asserted or needed.

## 3. Noncompact interacting comparison and signed-source scope

The finite comparison in GW23 requires the explicit margin
\[
 B=\max_x\sum_yJ_{xy}<q.
\]
The Gibbs laws being compared have identical nonnegative pair couplings and identical nonnegative external fields. For upper variables \(x\), lower variables \(y\), the polynomial \(x^A-y^A\) has nonnegative coefficients in \(u=x+y,v=x-y\), by the same odd-index multinomial identity audited in RP. The doubled interaction also has nonnegative coefficients in these variables. GW4 therefore makes every integrated coefficient nonnegative in the direction claimed by GW23.

The tail justification is valid for both unbounded laws. More explicitly,
\[
 |u_i u_j|+|v_i v_j|
 \le\sqrt{(u_i^2+v_i^2)(u_j^2+v_j^2)}
 \le(x_i^2+y_i^2)+(x_j^2+y_j^2).
\]
The absolute exponential series costs at most
\(B\sum_i(x_i^2+y_i^2)/2\). The Gaussian-mixture density contributes a linear factor bounded by \(e^{qa|x|}\), and the radial law contributes \(|y|^t\). At the selected amplitude, \(qa=\sqrt{tq}\). The remaining negative quadratic coefficient is \((q-B)/2>0\); all fixed polynomials and real or complex finite linear sources are integrable. This proves the required termwise integration and entire source dependence rather than merely assuming them from finite moments.

For arbitrary real \(b\), the passage to \(|b|\) in GW24 is justified by nonnegativity of each ferromagnetic monomial expectation. Expanding an even power and bounding each coefficient by its absolute value gives the middle inequality; ordinary nonnegativity of an even power gives the first. Global flip symmetry kills all odd source moments. The comparison is therefore sufficient for signed-source bounds without applying a positive-field inequality at a signed field.

This distinction is maintained later: the complex-modulus MGF inequality is not differentiated to infer individual moment inequalities. The even moments are compared before the series is summed.

## 4. Gaussian integration: constants, diagonal and actual pair couplings

The integration in GW25–GW26 was checked directly from the latent joint density. Conditional on the signs before adding the interaction, the upper field has mean \(a\varepsilon\) and precision \(qI\). After including \(\frac12\psi^{\mathsf T}J\psi\), its conditional covariance and mean are
\[
 \Sigma=(qI-J)^{-1},\qquad qa\Sigma\varepsilon.
\]
The sign weight obtained by integration is, up to a sign-independent constant,
\[
 \exp\!\left[
 \frac12\varepsilon^{\mathsf T}
 (q^2a^2\Sigma-qa^2I)\varepsilon
 \right].
\]
Using \(q\Sigma-I=J\Sigma\) and \(qa^2=t\), this is precisely the Ising matrix
\[
 K=tJ\Sigma,\qquad T=qa\Sigma=\sqrt{tq}\,\Sigma.
\]
The diagonal of \(K\) multiplies \(\varepsilon_x^2=1\), so deleting it affects only the normalizer. The source completion gives exactly
\[
 E_{\lambda,J,0}e^{z b\cdot\psi}
 =e^{z^2b^{\mathsf T}\Sigma b/2}
   E_{{\rm I},K,0}e^{z(Tb)\cdot\varepsilon}.
\]
No determinant or sign-dependent constant remains missing. Entire continuation from real \(z\) is valid by the preceding finite tail bounds. This is the upper comparison model’s latent law, not a representation claimed for the original radial measure.

For the cubic retained diagonal, \(q=t+6\beta=t+B\), and the nonnegative Neumann series gives
\[
 K=t\sum_{\ell\ge1}J_H^\ell/q^\ell .
\]
Its first off-diagonal term is \((t/q)J_H\le J_H\). The remaining off-diagonal matrix \(\Delta_H\) is nonnegative, symmetric, and has row sum at most
\[
 t\sum_{\ell\ge2}(B/q)^\ell
 =\frac{tB^2}{q(q-B)}
 =\frac{36\beta^2}{t+6\beta}.
\]
Omitting the nonnegative diagonal can only reduce that bound. The estimate works for arbitrary finite subsets \(H\), including irregular boundaries; \(6\beta\) is a common upper bound, not the actual degree at every boundary site.

The operator and row estimates have separate valid proofs. Symmetry and the row bound on \(J_H\) give
\(\|\Sigma\|_{2\to2}\le1/t\) and
\(\|T\|_{2\to2}\le\sqrt{q/t}\).
Their entrywise nonnegative Neumann series also give the same respective row-sum bounds. The latter, not the operator norm alone, is what is needed for the later susceptibility statement.

## 5. Finite switching, repeated labels, Gaussian moments and the Riccati bound

GW29–GW33 are classical finite-current consequences. I reconstructed their proof rather than relying on an unchecked historical normalization.

Fix a total current \(N\) and label its edge copies. The incidence map over the two-element field has rank \(|V|-c\), where \(c\) counts all connected components consistently, including isolated vertices. Every admissible red boundary has exactly
\(2^{|E_{\rm copies}|-|V|+c}\) red subsets; a boundary is admissible exactly when it has even cardinality in every component. Multiplication by \(\prod_eJ_e^{N_e}/N_e!\) and summation over \(N\) gives the finite switching formula, with no factor associated with ordered bonds. Zero couplings can be omitted.

To make the union-bound step in GW29 explicit, let \(A\) be the parity set of the multiset of \(2k\) labels and use two currents with boundaries \(A\) and \(\varnothing\). Every component of their total has an even number of marked labels, counted with multiplicity. The component of \(x_1\) contains another label \(x_j\). Switching therefore gives, for each \(j\),
\[
 \sum_{\substack{\partial n_1=A\\\partial n_2=\varnothing}}
 w(n_1)w(n_2)\,
 \mathbf1_{\{x_1\leftrightarrow x_j\ {\rm in}\ n_1+n_2\}}
 =Z_{A\triangle\{x_1,x_j\}}Z_{\{x_1,x_j\}},
\]
where the pair on the right is reduced modulo two if its entries coincide. Summing these inequalities over \(j\), dividing by \(Z_\varnothing^2\), and retaining the multiset of the remaining labels gives GW29. If \(x_1=x_j\), the event is tautological and the corresponding pair correlation is one. Thus no vanishing partition function or distinct-label assumption is hidden in the proof.

Induction yields the full Gaussian pairing majorant. At four labels, subtracting the pairing \(G_{xy}G_{uv}\) gives GW30, including every overlap of the labels. Summing all pairings against a nonnegative source \(v\) gives
\[
 E(v\cdot\sigma)^{2k}
 \le (2k-1)!!\,(v^{\mathsf T}Gv)^k .
\]
Repeated positions are essential here and were already included. Summing the finite Ising source series proves GW31 for every complex amplitude.

For the perturbation \(J^0+s\Delta\), differentiate the finite partition function with each unordered bond counted once:
\[
 r_x'(s)
 \le\sum_{\{u,v\}}\Delta_{uv}
       \bigl[G_s(x,u)r_v(s)+G_s(x,v)r_u(s)\bigr].
\]
The two endpoint terms convert exactly to one ordered row sum, not twice that row sum. Hence
\[
 r_x'(s)\le dR(s)r_x(s),\qquad R(s)=\max_xr_x(s).
\]
The maximum of finitely many smooth row functions is locally Lipschitz and has upper right Dini derivative at most \(dR^2\). The comparison
\[
 R(s)\le\frac{C}{1-dCs}
\]
is valid throughout \(0\le s\le1\) when \(dC<1\). This proves GW32 with the displayed denominator and without finite-domain translation invariance.

The source theorem needed to initialize \(C\) is only the finite original subcritical susceptibility. For any finite \(H\), adding missing vertices and nonnegative bonds dominates its free two-point function by the original infinite plus two-point function. Thus every initial row is at most \(\chi_\beta\). Applying the finite perturbation result to \(J_H+\Delta_H\), and then using \(K_H^{\rm off}\le J_H+\Delta_H\), yields GW34.

## 6. All-source bound and the actual magnetic conclusion

For \(b\ge0\), entrywise positivity gives \(Tb\ge0\). The exact Gaussian integration and the finite Ising moment majorant imply a coefficientwise Gaussian even-moment bound with variance
\[
 b^{\mathsf T}\Sigma b+(Tb)^{\mathsf T}G_{K_H}(Tb).
\]
The Ising matrix is symmetric with nonnegative entries and row sums at most
\[
 C_{\beta,t}=\frac{\chi_\beta}{1-d_{\beta,t}\chi_\beta},
\]
so its operator norm has the same upper bound. GW28 therefore gives
\[
 b^{\mathsf T}\Sigma b+(Tb)^{\mathsf T}G_{K_H}(Tb)
 \le \left(\frac1t+\frac qt C_{\beta,t}\right)\|b\|_2^2.
\]
The positive Gaussian exponential factor and the Ising even-series majorant multiply to the Gaussian exponential with the sum of these variances. GW24 transfers the even coefficient bound to every signed radial source without changing \(\|b\|_2\). Absolute summation of its entire series then proves GW9 for all complex \(z\).

A variance operator norm alone would not bound every row susceptibility in an irregular finite domain. The paper’s additional entrywise calculation in Section 8 supplies that claim. Indeed,
\[
 G_{\rm radial}\le\Sigma+TG_{K_H}T
\]
entrywise, and the nonnegative row estimates give
\[
 \max_x\sum_y(G_{\rm radial})_{xy}
 \le \frac1t+\frac qt C_{\beta,t}=L_{\beta,t}.
\]
This is uniform in \(H\) and is consistent with the “in particular” statement of GW-B.

Taking \(b=\mathbf1_H\) gives the all-real-field inequality
\[
 0\le |H|^{-1}\log E e^{h\sum_H\phi_x}
 \le\tfrac12 L_{\beta,t}h^2.
\]
The lower bound is Jensen at zero mean. The upper bound is valid for every field amplitude, not merely to second order at the origin.

The exact RP pressure and field-limit construction was fully independently reviewed before this task. Its final text proves existence of the free pressure, equality with periodic pressure, and
\[
 m_{\rm sp}(t,\beta)=p'_{t,\beta}(0+)
\]
by volume GKS and convexity, without radial Lee–Yang or analyticity at \(h>0\). Passing the preceding bound to that pressure and using its convex tangent inequality yields
\[
 0\le p'(0+)\le\frac{p(h)-p(0)}h\le\tfrac12L_{\beta,t}h .
\]
Letting \(h\downarrow0\) gives \(m_{\rm sp}=0\). This supplies the missing magnetic argument; a bare zero-field susceptibility assertion would not by itself establish it for an arbitrary continuous-spin family.

This conclusion concerns the stated field-limit magnetization and the free radial state. GW does not deduce uniqueness of every continuous-spin Gibbs state at these parameters or continuity of its transition.

## 7. Phase-boundary convergence and the susceptibility squeeze

RP fixes the one-site measure by the transformation
\[
 y=\sqrt{t+6\beta}\,\phi,\qquad
 k=\frac{\beta}{t+6\beta}.
\]
For fixed \(t>0\), \(k\) increases with \(\beta\), and GKS makes the reference magnetization’s positivity set an upper interval. The physical rescaling multiplies magnetization by a positive number. Hence the phase-boundary implication used by GW is valid:
\[
 m_{\rm sp}(t,\beta)=0\quad\Longrightarrow\quad
 \beta\le\beta_{\rm sp}(t).
\]
This does not require monotonicity of the physical magnetization’s magnitude.

For each fixed \(\beta<\beta_c\), qualitative sharpness gives finite \(\chi_\beta\), so
\[
 t+6\beta>36\beta^2\chi_\beta
\]
holds for all sufficiently large real \(t\). Thus
\(\liminf_t\beta_{\rm sp}(t)\ge\beta\) for every such \(\beta\), and taking their supremum gives the lower limit \(\beta_c\). The separately proved lower Gamma–Wells comparison in RP supplies the upper limit through GW13. This proves GW11 along all positive real \(t\), with no critical-susceptibility exponent or convergence rate assumed.

I also checked the more quantitative GW37. On its upper side, finite row comparison followed by free exhaustion and monotone convergence gives \(L_{\beta,t}\). All correlations being summed are nonnegative, and RP gives convergence of each fixed local moment, so the sum and exhaustion passage are legitimate.

On its lower side, the RP Bernoulli comparison gives
\[
 \chi_{\rm rad}(t,\beta)\ge c_t\chi_{\rm I}(\beta c_t),
 \qquad c_t=(t+1)/(t+6\beta).
\]
If \(c_t\ge1\), ordinary Ising monotonicity is enough to replace the right-hand susceptibility by \(\chi_\beta\). No problematic differentiability of an infinite susceptibility is used. If \(c_t<1\), both original Ising couplings \(\beta c_t\) and \(\beta\) are strictly subcritical. Put \(x=\chi_{\rm I}(\beta c_t)\), \(y=\chi_\beta\) and \(d=6\beta(1-c_t)>0\). When \(dx<1\), applying the finite Riccati bound and exhausting gives
\[
 y\le x/(1-dx),\qquad x\ge y/(1+dy).
\]
When \(dx\ge1\), the same lower bound follows from \(x\ge1/d>y/(1+dy)\). These cases establish the precise denominator in GW37 without assuming the Riccati smallness condition when it may fail.

At fixed \(\beta<\beta_c\), \(c_t=1+O_\beta(t^{-1})\), the perturbation budget is \(O_\beta(t^{-1})\), and \(\chi_\beta\) is fixed finite data. The two bounds therefore imply
\[
 \chi_{\rm rad}(t,\beta)=\chi_\beta+O_\beta(t^{-1}).
\]
At \(\beta=0\), both sides reduce analytically to \(1+1/t\), the exact independent-site radial variance; no numerical recalibration is needed for this check. Nothing in the squeeze is uniform as \(\beta\uparrow\beta_c\).

The thermodynamic state and pressure are taken at each fixed \(t,\beta\) before the hard limit. The argument does not exchange a critical derivative and a limit, or infer phase stability from fixed-cylinder endpoint convergence.

## 8. Static audit of the complete two-stage checker history

The original scalar prefix and final scalar prefix were compared byte for byte, independently of the checker’s own resumption assertions. They are identical:

| Preserved object | Identity |
|---|---|
| Complete original source embedded in first-run JSON | 7526 bytes; SHA-256 2904b1dbd3d79c8154d689b37b7fbf77356349416c43e3649bbe6ae6280bc3d2 |
| Prefix before the matrix function, original and final | 4903 bytes; SHA-256 e38579ca5cb9886b584f1b37772b47370910179ac4e4fd47db77d2614a6cace7 |
| Recorded prefix digest | Exactly matches the independently computed digest |

The preserved source has the matrix function at line 127 and its SymPy import at line 128. Its main block calls scalar_checks at line 169 and matrix_checks at line 170. These positions exactly match the saved traceback, which terminates with the missing SymPy module at the matrix import. Thus the recorded control flow shows that the scalar function returned before the dependency failure; no mathematical assertion failure is recorded.

The first program wrote no output counts before that import. The saved **16221 scalar cases** are therefore correctly described as reconstructed from the preserved fixed loops, with completion evidenced by that traceback. The first-run record gives its saving time, **2026-10-09T08:01:09.613843+00:00**, and explicitly leaves the exact first execution time null. It does not invent an execution timestamp.

The final source replaces the symbolic matrix stage by standard-library Fraction matrices and exact Gaussian elimination. Its resume branch checks the current scalar prefix and original source hashes, restores the code-derived scalar counts, and calls only the matrix function. I checked both its resume and default control flow; the resumed branch does not invoke scalar_checks again. The saved final output records this history and is bound to the complete first-run JSON hash. Its timestamp is **2026-10-09T08:02:11.056611+00:00**, under Python **3.12.14**.

The source loops account for every saved group:

| Group | Source-derived count | What was checked |
|---|---:|---|
| Gaussian squares versus noncentral cumulants | 1368 | 72 parameter triples and 19 moments each |
| Direct Wells moments | 7200 | 72 triples and 100 index pairs |
| Unequal odd-index cone identities | 1800 | 25 odd/odd pairs among those 100, per triple |
| Positive derivative-mixture identities | 2520 | 72 triples, five power tilts and seven further degrees |
| Power-tilted mixed-moment identities | 3240 | 72 triples, five tilts, three odd powers and three sum powers |
| Matched variance/fourth-cumulant equalities | 72 | Three equalities at each of 24 matched parameter pairs |
| Necessary-threshold violations | 21 | Seven positive \(t\) values and three precisions |
| Finite Schur/resolvent identities | 48 | Four matrix assertions for each of 12 graph/parameter cases |
| Finite row-cost assertions | 36 | Three assertions for each of the same 12 cases |
| Budget scalar identities | 18 | Two identities for each of nine pairs |

The first seven groups total 16221; the remaining groups add 102, giving the recorded **16323 cases**. The 1800 odd-index identities are additional algebraic equalities tested at a subset of the direct Wells index pairs, not an independent sample of new parameters. Counts measure the stated checked cases, not an assertion of statistical independence.

The Gaussian-square moments and noncentral cumulant recursion use different exact formulas. The direct Wells expansion has the correct alternating sign for the \(Y\)-power from \(X-Y\), and the parity restrictions and maximum moment degrees suffice for every tested expression. The power-tilt calculation uses shifted shapes and the exact prefactor from GW19. The threshold violation includes small positive noninteger \(t\). The matrix elimination and multiplication formulas are exact over Fraction; the triangle is an admissible finite ferromagnetic matrix test, not a claim about a triangle in the cubic lattice.

There were no new issues requiring another execution. **No checker was rerun during this review.** Finite scalar or matrix calibration does not prove the universal cone, the infinite-volume construction, phase-boundary convergence, or critical scaling.

## 9. Exact dependencies, primary sources and adoption boundaries

The full repository guide and this unit’s ENTRY, problem and input README had been read earlier in this research session. AGENTS2 was not read. No other unit was changed.

The substantive same-batch dependency is the final corrected RP proof, whose full independent review was completed before GW was read:

| Dependency | Bytes | SHA-256 |
|---|---:|---|
| [work/radial-phase.md](../work/radial-phase.md) | 42063 | 677dda94655e9ad31ec0b9c9c7cd741421cb8a405e250bd0063d4362a617d242 |
| [msg/radial-phase.md](radial-phase.md) | 18079 | 938d2b63b06d3eba52ca2370ddef0b60267ec0654cac49993d1998145799e973 |
| [msg/review-radial-phase.md](review-radial-phase.md) | 31320 | 29e76b3d6ec994a96cedc3b4354726266fa789f1d7131e746ab81c9e34a867be |

The actually used RP conclusions are: the retained-diagonal radial specification and full free exhaustion, uniform moments and GKS, the free/periodic pressure construction and \(p'(0+)\) identity, the reference-parameter magnetic boundary, and the complete canonical Gamma–Wells lower comparison. Their adopted antecedents and exact identities are recorded in that full RP review; there is no need to repeat unrelated previous checker executions or treat RP’s unresolved lower boundary limit as an existing theorem. GW is the separate proof closing that particular gap.

The following previously adopted primary-source records were inspected at their actual Duminil-Copin–Tassion entries:

| Source record | Bytes | SHA-256 |
|---|---:|---|
| input/source-002.json | 14619 | b4c3a025fc79129efbd9ee32ce1369997499df4429e8553fd9026fd40b169cba |
| input/source-003.json | 14801 | de90961a4415b98b9d322d0bd86398c0b0e852f9c62f8947e2f8fd6fe41f343d |

Their recorded finite-set criterion, threshold identity and original critical-susceptibility source scope were checked against the source. No other peer material from those ledgers is adopted by GW or by this review.

Primary literature actually read:

1. **Madrid–Simon–Wells**, *Comparison of Ising Models Under Change of Apriori Measure*, <https://arxiv.org/pdf/2201.10128v1>. During the immediately preceding RP review, I read the opening definitions, the complete adopted Section 2 framework and its proofs, Section 3 Theorem 3.1/Lemma 3.2 and the complete criterion proof, and Section 4 through Proposition 4.1. The same source and classical doubled comparison are used here. Its compact-support restriction is not silently removed; GW’s new two-law Gaussian-tail proof was checked separately above. The specific noncentral-Gamma upper envelope is proved in GW, not attributed to a theorem in MSW.
2. **Duminil-Copin–Tassion**, *A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model*, <https://arxiv.org/pdf/1502.03050>. The explicit v3 URL failed in this review; the unversioned primary PDF succeeded and its header identified **arXiv:1502.03050v3, 21 January 2018**, with manuscript date **23 January 2018**. I freshly read the original Ising conventions, definition of the plus field limit and critical parameter, Theorem 2.1 including its finite-susceptibility item, the finite-set threshold discussion, Section 2.2’s critical divergence statement/proof, complete Section 2.3 current/backbone setup and switching statement, and the complete Section 2.5 modified-Simon and susceptibility argument. GW adopts qualitative finiteness of the original plus susceptibility at each fixed \(\beta<\beta_c\). Its own pair interaction and current expansion fix the unordered-edge convention. No normalization-sensitive numerical threshold is imported from a differently printed Hamiltonian. The already-adopted threshold equality is used as a theorem; this is not a fresh full proof audit of Section 2.4 or of the older AF86/ABF87 backbone/sharpness chain.

For the actual finite-range model, the susceptibility input is also consistent directly with the recorded finite-set criterion: the zero-field finite modified-Simon argument bounds a finite maximum row by \(|S|+\varphi_\beta(S)\) times that maximum, and \(\varphi_\beta(S)<1\) gives a uniform finite row bound. Exhaustion and the ordinary subcritical Ising state identification yield finite \(\chi_\beta\). This uses no quantitative estimate as \(\beta\) approaches \(\beta_c\).

The finite switching and pairing argument needed inside GW was independently reconstructed in Section 5 of this review. CF/RM historical work and the incompletely extracted Lebowitz scan are not new premises. The massive-curvature theorem, peer matched-multiplier notes and any Gaussian endpoint curvature calculations are likewise not premises of GW.

## 10. Result, research value and the unresolved original problem

The independent audit supports three concrete outcomes.

First, the equal-variance Gaussian plus Bernoulli law is an exact upper Wells envelope for every real \(t\ge0\), with the necessary and sufficient amplitude condition \(qa^2\ge t\). The noncentral-Gamma power-tilt identity is what controls the entire cone, including unequal odd indices.

Second, the upper model integrates to an ordinary finite ferromagnetic pair Ising model. Its additional coupling row sum is explicitly controlled, and a finite original-subcritical susceptibility pays for that perturbation. The resulting all-field pressure bound proves actual absence of the RP field-limit magnetization for each fixed \(\beta<\beta_c\) once \(t\) is sufficiently large.

Third, combining this with RP’s independently proved lower comparison gives the all-real-\(t\) limit \(\beta_{\rm sp}(t)\to\beta_c\), and the two comparisons yield the explicit \(O_\beta(t^{-1})\) susceptibility convergence at each fixed strictly subcritical coupling.

These statements locate a thermodynamic boundary of the actual radial family. They do not establish its continuity or state uniqueness on that boundary. The cost contains \(\chi_\beta\), which diverges at the original critical point; no critical uniform Gaussian bound or shrinking near-critical window follows without additional information.

The original unit target remains **OPEN**: the fixed power normalization, convergence along all real lattice meshes, a non-Gaussian original-Ising limit, all Schwartz mixed moments, the full OS/clustering package, off-diagonal regularity and Möbius covariance have not been proved. The proof contains no step converting the ordered second-order coefficients of RC/MC into positive-pinning-time critical estimates.

**Final disposition: the complete unchanged GW proof, handoff and both-stage checker history identified in Section 1 pass this independent nonparticipant review.**

