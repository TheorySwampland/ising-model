# Batch 009 — spatial coupling comparison, IIC deletion, and critical tilt

**Unit:** Ising 3.3.7. **Date:** 2026-10-09 UTC.  
**Original critical non-Gaussian conformal-limit problem: OPEN.**

This batch obtains a nearest-neighbor comparison with no susceptibility or volume factor, an exact random-current deletion remainder that survives the actual IIC limit, and a sharp quantitative fourth-deficit bound along a quadratic Ising tilt. A fourth short proof uses that bound to exhibit a vanishing interaction row norm which still changes critical standardized fluctuations by a definite amount in dimension four.

The most direct advance for the radial route is now
\[
\beta_-(t)\leq\beta_{\rm sp}(t)\leq\beta_+(t),
\qquad \beta_{\rm sp}(t)=\beta_c+O(t^{-1}),
\]

with explicit endpoints and every sufficiently large real \(t\). The missing estimate has moved from replacing the mediated couplings to controlling the original Ising field uniformly across the resulting thermal window. Neither the IIC intersection result nor the critical-tilt floor supplies the original non-Gaussian amplitude.

The complete proofs are [RS](../work/radial-spatial.md), [IC](../work/iic-capacity.md), [LYS](../work/lee-yang-spectrum.md), and [RT](../work/row-norm-tilt.md). Their exact identities and source scopes are bound in [source-009](../input/source-009.json) and [manifest-009](manifest-009.json). Author-freeze headings are historical stages; the separate complete reviews govern final adoption.

## 1. The unchanged target and the actual intake

The target is the critical, zero-field, free infinite-volume nearest-neighbor unit Ising model on \(\mathbb Z^3\). It asks for fixed \(c>0\) and \(\Delta_\sigma\in(1/2,1)\), the full real-mesh law of
\[
c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)
\]
in the stated tempered-distribution space, all real Schwartz mixed moments, a non-Gaussian field, the complete OS conditions including clustering, smooth separated-point correlations with the exactly normalized Riesz two-point function, and full finite-image Möbius covariance. None of the variance normalizations below replaces that fixed-power requirement.

The complete repository guide, ENTRY, problem and input README were read before work. The actual remote intake head was **3f4424e14234e47fa5fc8c49252d5959a7e515cd**, tree **d2d9abf9e45bb480c41a1ca15125c3e335278dad**. All **194** previously published own files still matched the prior receipt, and the two retained unsubmitted caches were preserved. The complete repository inventory was reconstructed from untruncated component trees after two whole-tree transport failures; it contained **11,473** non-tree leaves and **1,007** tree nodes.

The immutable peer AR proof and full review were inspected before use, as were the required FE and reflected-screen ancestors in the IC author/reviewer chain. Other units remained read-only and equal in status. Two current peer reports were read for orientation; their new underlying theorems were not adopted from report summaries. Publication uses a fresh actual parent, not this possibly stale intake head, and overlays only declared own-unit paths.

## 2. Four models and limits that remain distinct

| Object | Actual law and limit | What this batch proves |
|---|---|---|
| Original Ising source | Free critical \(\mathbb Z^3\) spins; fixed source volume limit, then real source scale | New exact IIC interfaces and a thermal comparison obligation; no positive original deficit floor |
| GC radial field | Density proportional to \(\prod_x|\phi_x|^t\exp[-(t+6\beta)\sum_x\phi_x^2/2+\beta\sum_{x\sim y}\phi_x\phi_y]\), with the fixed boundary diagonal | An explicit magnetic boundary window and positive-source moment sandwich |
| Pair-plus-vacuum IIC | One endpoint sent to infinity at a fixed root, with an independent vacuum current; two such IICs use four current colors | Genuine random-hole covariance identities and positive-probability infinite intersection at fixed root displacement |
| Quadratically tilted Ising source | Original source \(X\) with \(EX^2=1\), density multiplied by \(e^{sX^2/2}\) | Sharp deficit growth and a critical-tilt floor in the changed law |

The latent Ising field in the Gaussian–Bernoulli upper comparison is also distinguished from the radial field it bounds. No equality of their measures is asserted.

## 3. RS: a finite path response pays the spatial interaction

### 3.1 The new finite mechanism

For every finite ferromagnetic pair Ising model, nonnegative inhomogeneous field, spin monomial \(g_A=\langle\sigma_A\rangle\), and simple positive-coupling path \(\gamma:x\to y\), RS25 proves
\[
\boxed{\quad
\partial_{J_{xy}}g_A
\leq2\sum_{e\in\gamma}
\left(\prod_{f\in\gamma\setminus\{e\}}\coth J_f\right)
\partial_{J_e}g_A.
\quad}
\]

The proof starts from the ordinary FK spin-edge expansion, with a fixed-sign ghost for nonnegative fields. A spin monomial becomes the increasing event that every nonghost cluster has even source parity. The function \(\sum_{e\in\gamma}\omega_e-\prod_{e\in\gamma}\omega_e\) is increasing as well. FKG therefore bounds covariance with the path-open indicator by the sum of edge covariances. The cost of conditioning a whole path open is at most the reciprocal of \(\prod_e\tanh J_e\). An exact two-valued tilt identity relates endpoint forcing to the bond derivative.

The argument is finite and self-contained, including the ghost normalization and a proof of the finite FKG implication. It works with arbitrary additional positive pair couplings. Its constants do not contain graph size or susceptibility. A background-dependent cost is necessary: on a weak three-vertex chain the ratio of the long-bond response to the sum of the two edge responses is \((1+u^2)/(2u)\), which diverges as \(u=\tanh J\downarrow0\).

### 3.2 The exact mediated coupling becomes a temperature shift

The prior sharp Gaussian–Wells comparison has
\[
q=t+6\beta,\qquad
K=tJ(qI-J)^{-1},
\]
with the sign-interaction diagonal removed. Its Neumann series is a sum over actual nearest-neighbor walks. Loop erasure provides a simple route for each off-diagonal contribution. Summing the new path cost, with the unordered-endpoint factor and all repeated walk steps retained, gives
\[
\kappa=\frac{t\beta}{t+6\beta},\qquad
r=\frac{6\kappa}{t\tanh\kappa}<1,\qquad
F(r)=\frac{2}{(1-r)^2}-1,\qquad
\theta=\kappa F(r).
\]

Every finite \(K\)-Ising monomial is bounded above by the same monomial in the original nearest-neighbor model at \(\theta\), at the same nonnegative field and on the same vertex set. At fixed \(\beta>0\),
\[
\theta=\beta+
\frac{\beta^2(24/\tanh\beta-6)}t+O_\beta(t^{-2}).
\]
This is a proved comparison coefficient; it is not the first derivative of an unknown critical curve.

### 3.3 Actual magnetic boundary and source moments

The positive-field Gaussian integration, followed by the path comparison, yields
\[
\sqrt{\frac{t+1}{q}}\,
m_{\rm I}^{+}\!\left(\frac{\beta(t+1)}q\right)
\leq m_{\rm sp}(t,\beta)
\leq\sqrt{\frac qt}\,m_{\rm I}^{+}(\theta).
\]
The lower side is the prior RP theorem. The upper side is new and pays the magnetic limit directly; it does not infer absence of magnetization from a merely finite second derivative.

Let
\[
a_c=\frac{6\beta_c}{\tanh\beta_c},\qquad
\beta_-(t)=\frac{\beta_c}{F(a_c/t)-6\beta_c/t},\qquad
\beta_+(t)=\frac{\beta_ct}{t+1-6\beta_c}.
\]
For every real \(t>a_c\), all denominators are positive and
\[
\boxed{\quad \beta_-(t)\leq\beta_{\rm sp}(t)\leq\beta_+(t).\quad}
\]
Their difference is \(\beta_c(4a_c-1)/t+O(t^{-2})\). The proof uses the original Ising critical-continuity theorem at \(\theta=\beta_c\). It does not prove radial critical continuity, Gibbs uniqueness there, or equality of magnetic and susceptibility thresholds.

The spatial statement retains a concrete positive kernel,
\[
P=t(tI+\beta L_{\rm lat})^{-1},\qquad c_t=(t+1)/q,\qquad\gamma=\beta c_t,
\]
\[
c_tG_\gamma\leq C_{\rm rad}
\leq t^{-1}P+(q/t)P*G_\theta*P.
\]
The kernel is simple random walk stopped at an independent geometric time with mean \(6\beta/t\). No critical susceptibility sum is needed for the displayed covariance.

For every nonnegative \(b\in\ell^1(\mathbb Z^3)\), all even source moments obey
\[
c_t^n E X_\gamma(b)^{2n}
\leq E Y_{\rm rad}(b)^{2n}
\leq E\!\left[Z_{\|b\|_2^2/t}+\sqrt{q/t}\,X_\theta(b)\right]^{2n},
\]
where the normal variable is independent. The transformed source tail is paid in \(\ell^1\); Jensen and translation invariance remove the short averaging kernel. On \(\theta\leq\beta_c\), this gives a uniform Gaussian moment envelope after normalization by the **original** critical source variance.

The estimate allows that normalized radial variance to vanish when its source grows at a fixed \(t\). The explicit demagnetized curve \(\beta_-(t)\) is not identified with the radial critical curve. A lower variance and connected fourth-cumulant estimate therefore remain necessary.

## 4. IC: exact occupation minus squared deleted covariance

### 4.1 Finite identity and the actual IIC limit

On a finite free zero-field ferromagnetic graph with \(G(a,b)>0\), under the independent current law \(P^{ab,\varnothing}\), let \(C\) be the component of the retained physical root \(a\), and put
\[
B_C(u,v)=G(u,v)-G_{H\setminus C}(u,v),
\]
with zero extension at deleted vertices. IC2 proves
\[
\boxed{\quad
P^{ab,\varnothing}(u,v\in C)
=\frac{G(u,v)}{G(a,b)}
[G(a,u)G(b,v)+G(a,v)G(b,u)]
-E B_C(u,v)^2.
\quad}
\]
All coincident physical labels are included. The square is inside the expectation.

The ordinary two-chain upper bound is already ADC Proposition A.3. Each individual chain lower bound follows from ADC (A.12) and Remark A.4 (A.17), so the initial half-chain estimate is not new in strength. The retained contribution is the exact square and its identified random-domain limit.

A separate coupling lemma shows uniformly over every induced domain \(D\),
\[
0\leq G_D(u,v)-G_{D\cap\Lambda_L}(u,v)
\leq2[m_{\Lambda_L}^{+}(u)+m_{\Lambda_L}^{+}(v)].
\]
The right side vanishes for fixed marks by original critical continuity. Combined with the paid short-source return bound from the inspected AR/FE input, this passes genuine deleted covariances through the local current-IIC limit. It does not treat full connectivity as a cylinder event.

Write \(\mathsf I_0=P^{0\infty,\varnothing}\), \(g=G(u-v)\), \(A=G(u)+G(v)\). For distinct \(u,v\), IC3 gives
\[
\begin{aligned}
\mathsf I_0(u,v\in C)
&=gA-E_{\mathsf I_0}B_C(u,v)^2\\
&=\frac{gA}{1+g}
-\frac{E_{\mathsf I_0}[B_C(u,v)^2\mathbf1_{\{u,v\notin C\}}]}{1-g^2},
\end{aligned}
\]
\[
g\max\{G(u),G(v)\}
\leq\mathsf I_0(u,v\in C)\leq\frac{gA}{1+g}.
\]
On the diagonal the statement is the inherited one-point identity \(\mathsf I_0(u\in C)=G(u)\). The complement covariance is the actual free Ising covariance in the random induced complement, including when that complement is infinite.

The same passage proves a conditional total-current Palm identity,
\[
E_{\mathsf I_0}[F\mathbf1_{\{u\in C\}}]
=G(u)\,E^{0u,u\infty}F.
\]
The right side contains an independent short source current and a single IIC current. It does not preserve the original named color allocations.

### 4.2 Capacity and the fixed-root intersection conclusion

The refined two-occupation bound yields a finite-set second-moment capacity certificate with kernel
\[
\mathcal K(u,v)=\frac{G(u-v)}{1+G(u-v)}
\left(\frac1{G(u)}+\frac1{G(v)}\right).
\]
For finite nonempty \(S\),
\[
\mathsf I_0(C\cap S\ne\varnothing)
\geq
\left[\min_{\nu\in\mathcal P(S)}
\sum_{u,v}\nu_u\nu_v\mathcal K(u,v)\right]^{-1}.
\]
No positive-semidefinite claim for this upper kernel, reverse capacity bound, or Markov-range representation is needed.

Using the already known chain bound, published critical bubble divergence and the infrared upper bound, two independent pair-plus-vacuum IIC root components satisfy
\[
\boxed{\quad
P(|C_0\cap C_x|=\infty)\geq1/8
\quad(d=3,\ x\text{ fixed}).
\quad}
\]
The proof uses arbitrarily large radii with a controlled bubble doubling ratio and a second-moment argument. It does not assert probability one. The same proof gives \(1/4\) in dimension four.

The four-dimensional case is a deliberate scope calibration: this fixed-root intersection statement is compatible with ADC Gaussianity of four-dimensional scaling fluctuations. There are **four** current colors, and distant endpoints have already been sent to infinity. WC45 instead needs the original **two** sourced currents with four endpoints at the same growing source scale. Removing the two vacua has no graph-uniform constant cost: the spur calculation IC38 gives an exponentially vanishing undecorated/decorated reach ratio. A fixed-root IIC theorem cannot fill either missing comparison.

## 5. LYS: sharp fourth-deficit amplification by a quadratic tilt

Let \(X\) be an actual nonconstant nonnegative-source Ising variable with original variance one, and define
\[
dP_s=H_s^{-1}e^{sX^2/2}dP_0,\qquad
V_s=E_sX^2,\qquad D_s=3-E_sX^4/V_s^2.
\]
The changed interaction is exactly \(J_{xy}+s w_xw_y/v\), with the original source variance \(v\) in the denominator.

At each tilt the classical normalized Lee–Yang product has positive zero masses \(p_{j,s}\) and a possible Gaussian part. With \(P_{k,s}=\sum_jp_{j,s}^k\), the exact flow is
\[
V_s'=V_s^2(1-D_s/2),\qquad
D_s'=V_s(2D_s+D_s^2-15P_{3,s}),
\qquad
P_{2,s}^2\leq P_{3,s}\leq P_{2,s}^{3/2}.
\]
No differentiability of individual zeros is assumed.

Set \(r_0=\sqrt{D_0/3}\). The new comparison proves, for \(0<D_0\leq4/3\),
\[
\boxed{\quad
D_s\geq
\frac{D_0}{[1-s(1-r_0)(1-3r_0/2)]^2},
\qquad0\leq s\leq1.
\quad}
\]
For \(D_0\geq4/3\), the flow remains at least \(4/3\). For every original deficit,
\[
D_s\leq D_0/(1-s)^2,\qquad 0\leq s<1.
\]

The key step is a directly differentiated quotient. On a horizon \(T\leq1\), put \(\alpha_s=1/V_s\), \(r_s=\sqrt{D_s/3}\), \(b(r)=(1-r)(1-3r/2)\). Below the barrier \(r=2/3\),
\[
\frac{\alpha_s r_s}{\alpha_s-b(r_s)(T-s)}
\]
is nondecreasing. The coefficient multiplying the nonnegative spectral slack is nonnegative because \(\alpha_s\geq1-s\geq T-s\). This supplies the endpoint comparison with no infinite-dimensional zero dynamics.

At critical strength,
\[
\boxed{\quad
D_1\geq
\min\left\{\frac43,\frac{12}{(5-\sqrt{3D_0})^2}\right\}
\geq\frac{12}{25}.
\quad}
\]
The complete lower bound is sharp among the stated actual Lee–Yang probability laws with an integrable Lee–Yang tilt path. The old own-unit Gaussian-polynomial density is an exact extremizer. No realization of that extremizer by finite Ising graphs, or by the original three-dimensional model, is claimed.

At fixed \(s<1\), \(D_s\sim D_0/(1-s)^2\) as \(D_0\to0\); the same holds when \((1-s)/\sqrt{D_0}\to\infty\). At \(1-s=\lambda\sqrt{D_0}\), the lower bound becomes \(12/(2\sqrt3\lambda+5)^2\). There is no claimed universal crossover function or global monotonicity above the barrier.

The earlier own note already contained canonical coordinates, the heat equation, the Gaussian-polynomial family and qualitative critical-tilt nontransfer. CJN already studies non-Gaussian critical Curie–Weiss perturbations from Gaussian original regimes. The new statement here concerns the explicit standardized-deficit comparison and its sharp constant.

## 6. RT: a precise obstruction to bare row-norm stability

For the original critical \(d=3\) or \(d=4\) state, use the full Gaussian source
\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad M_N=\sum_xw_N(x)\sigma_x,\quad v_N=EM_N^2.
\]
The density \(e^{M_N^2/(2v_N)}\) changes the actual pair interactions by
\[
\Delta J_{xy}^{(N)}=\frac{w_N(x)w_N(y)}{v_N},\qquad x\ne y.
\]
At fixed \(N\) the total added interaction is absolutely summable. Direct conditioning proves the modified DLR specification. Critical susceptibility divergence and an elementary finite-distance convolution lower bound show
\[
\sup_x\sum_{y\ne x}\Delta J_{xy}^{(N)}
\leq\frac{\sum_xw_N(x)}{v_N}\longrightarrow0
\]
through every real \(N\), without a critical exponent.

The standardized source in the changed law nevertheless has deficit at least \(12/25\). In dimension four, ADC Proposition 1.4 gives vanishing original compact-source deficit. RT13–RT18 pay the full Gaussian tail: positivity of the periodized Gaussian Fourier series gives \(v_{\lambda N}\leq\lambda^{2d}v_N\), and a compact Gaussian cutoff has uniform relative \(L^2\) error at most \(2^{d/2}e^{-K^2/4}\). Fixed cutoff, then scale, then cutoff removal proves vanishing original full-Gaussian deficit along integer scales.

If \(P_N,Q_N\) are the original and changed scalar laws, each standardized by its own variance, their fourth moments therefore stay apart. The classical sixth and eighth moment bounds pay uniform integrability and give
\[
\liminf W_2(P_N,Q_N)\geq\frac{3}{25\sqrt{15}},\qquad
\liminf\|P_N-Q_N\|_{\rm TV}\geq\frac{12}{21875}.
\]
This is an unconditional four-dimensional calibration. In dimension three the same distance conclusion is conditional on an original Gaussian branch; that branch is neither proved nor assumed to hold.

CJN is explicitly credited for the qualitative critical Curie–Weiss mechanism. The new comparison is useful because it rules out a proposed transfer based only on vanishing row norm. It does not contradict RS, which uses actual spatial routes and allows a compensating temperature shift.

## 7. Verification, rejected candidates and roles

| Branch | New finite verification | What the computation does not establish |
|---|---|---|
| IC | One exact Fraction run, 3,540 assertions on four small graphs and spur ratios; complete integer-current series compressed into zero/positive-even/odd edge states | IIC convergence, bubble divergence or infinite intersection |
| RS | One exact rational run, 18,855 assertions, including 12 spin/FK scenarios and 2,218 oriented walks on actual cubic subsets | All finite graphs, infinite-volume thermodynamics or a critical scaling theorem |
| LYS | One exact run, 225 assertions: polynomial cancellation, finite spin moments, the exact extremizing family and signed-source failure | General monotonicity or original critical non-Gaussianity |
| RT | Complete analytic proof, no new mathematical program | No finite test is represented as evidence for a critical limit |

The assertion counts include multiple identities on the same configurations; they are not counts of independent research experiments. The earlier LYS floating search examined 9,000 selected finite ferromagnets and found no negative derivative below its numerical threshold. Its actual program and output are retained, it was not rerun, and it supplies no global monotonicity theorem. No old mathematical checker was rerun.

Discarded routes are recorded with their reasons: the initial IIC tree-bound novelty claim was corrected against ADC; a constant-cost removal of vacuum decorations fails on a spur; raw energy comparison does not imply same-strength path correlation comparison; direct current-path insertion required uncontrolled component surgery; initial zero-spectrum and response candidates duplicated existing work; a critical tilted floor cannot witness the original deficit. Formatting and retrieval failures are separately recorded rather than represented as mathematical failures.

### Editorial errata for the preserved author freezes

The 14 author objects retain their exact pre-review bytes. In the final gap paragraphs of **RS §9** and **LYS §10**, the phrase “original four-current” means the original **two-current, four-physical-source** law in WC45. It does not denote the four-color decorated-IIC law, which is a separate construction with the scope stated in §4 above. In **RT §6 [DCP]**, “C. Panis” is a bibliographic typo for **R. Panis (Romain Panis)**; the fixed paper identifier 2404.05700v2 and the theorem used are unchanged. These three frozen-text errata are explicit parts of final adoption.

The LYS review's initially omitted plus sign in the quadratic expansion was separately repaired by its reviewer, together with its inherited source-count label, before the final review freeze. Its earlier identity and the review-only correction are retained in the review handoff. No author proof or mathematical computation was changed or rerun for these editorial items.

The noncontributor review assignments are:

| Proof | Author | Complete independent reviewer | Final branch status |
|---|---|---|---|
| IC | iic_capacity009; root contributed the \(d=4\) scope calibration and source correction | lee_yang009 | [PASS, full review](../work/review-iic-capacity.md), [handoff](../msg/review-iic-capacity.md) |
| RS | radial_spatial009 | iic_capacity009 | [PASS, full review](../work/review-radial-spatial.md), [handoff](../msg/review-radial-spatial.md) |
| LYS | lee_yang009 | radial_spatial009 | [PASS, editorially corrected review](../work/review-lee-yang-spectrum.md), [handoff and correction history](../msg/review-lee-yang-spectrum.md) |
| RT | root | iic_capacity009 | [PASS with bibliography erratum](../work/review-row-norm-tilt.md), [handoff](../msg/review-row-norm-tilt.md) |

Root fully read all four new main manuscripts and author handoffs, and all four complete branch reviews and handoffs. For the final reviewer-only revisions, complete prior reads were followed by complete checked deltas and the complete final handoffs; unchanged mathematics was not rerun. Root does not supply an independent review vote on an authored or contributed result. The separate [synthesis review](../msg/batch009-review.md) checks the final report, source ledger, manifest, index and completed review bindings. The actual review files, their exact hashes and the explicit errata above determine final adoption.

## 8. Next research allocation and stopping conditions

The main spatial follow-up is now an original Ising thermal-response estimate. RS reduces its radial source comparison to original moments at two couplings separated by \(O(t^{-1})\). A useful estimate must remain quantitative as the source grows and must control a lower variance or normalized fourth deficit. A statement at fixed source size, or an upper moment bound alone, would not close this gap.

The current branch should pursue the actual random-hole remainder or capacity certificates only when they can retain macroscopic source geometry. The exact remaining native witness is still
\[
\liminf_{N\to\infty,\ N\in\mathbb R}
\liminf_{H\uparrow\mathbb Z^3}
\mathbf P_{J_H}^{b_{H,N},b_{H,N}}(\mathcal C_4)>0,
\qquad b_{H,N}(x)=\mathbf1_H(x)e^{-|x|^2/(2N^2)}.
\]
By the previously reviewed WC45 normalization, the fixed-\(N\) inner limit is \(D_N/2\). Fixed-root decorated IIC intersections do not imply this bound. A useful next theorem must pay the two-color law, moving sources, and scale of the observation.

The critical-tilt branch is stopped as an original-amplitude witness unless new evidence controls removal of its rank-one interaction, bounds the original critical tilt normalizer, or gives a positive deficit at a subcritical strength bounded away from one. Re-observing non-Gaussianity at \(s=1\) has no new force after LYS and RT.

The full field construction, a fixed pure-power exponent without an uncontrolled slowly varying factor, all-real-mesh uniqueness, all signed Schwartz mixed moments, a nonzero original fourth cumulant, full OS/clustering, separated-point regularity and full Möbius covariance all remain unresolved. This batch provides rigorous mechanisms and sharper obligations, without changing that status.
