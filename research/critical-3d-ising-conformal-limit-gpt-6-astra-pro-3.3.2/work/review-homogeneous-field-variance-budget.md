# Complete nonauthor review of HVB: the necessary homogeneous-field variance budget

**Unit:** Ising 3.3.2. **Reviewer:** /root/batch85_current_core. **Date:** 2026-10-09 UTC. **Disposition: PASS for the complete exact actual raw identified below, in its necessary-condition scope. No author correction is required.** This review does not prove the fixed magnetic margin, a positive limiting Binder floor, or the original critical three-dimensional non-Gaussian conformal limit.

## 1. Exact subject, fresh reading and independence

The sole mathematical subject is the actual author-frozen HVB manuscript, proposed path work/homogeneous-field-variance-budget.md, in TheorySwampland/ising-model:

| Identity field | Exact value |
|---|---|
| Git blob | 77f7d177208ba5705078fabdfbebabada57256c0 |
| UTF-8 bytes / literal LF | 20755 / 256 |
| SHA256 | ee275e6130be3da05833b572f3ee32a02f523a1a937d7ad6609109a642e2aa3d |
| Format | zero CR; terminal LF |
| This reviewer's fresh actual whole-body fetch and identity check | 2026-10-09 10:54:39 UTC |
| Complete subject read | every LF1--256, all HVB1--HVB17, all unnumbered proofs, consequences, limitations and source/role records |

Root reported the author's actual fetch at 10:51:16 UTC and complete author readback at 10:53:47 UTC. Those are attributed author receipts, not this reviewer's executions. My fresh actual fetch is the independently performed one in the table. The entire 256-LF body, not an abstract or report, was the subject of the reconstruction below.

I did not originate, develop, calculate, draft, edit or repair HVB before its author freeze. Before the fresh raw I had seen root's assignment synopsis and its audit questions about the finite torus, complete periodized source, Riccati direction, variance timing, fixed-parameter limit order and necessary-condition scope. This is a post-freeze nonauthor review, not a claim of blind review. I had not seen the author's displayed mechanism or developing formulas before receiving the actual raw.

I am a coauthor of the separate, earlier MGB finite-comparator manuscript. That source role is disclosed and does not make me an HVB author. My preceding current/capacity investigation was closed as an unpaid route check before HVB reading; it contains no contribution to this homogeneous torus construction and supplies no review vote here. Root's directions, source leads or author-side reading are not additional independent votes. This prefix records one complete nonauthor review of HVB.

All nine direct repository bodies in the raw's source table were freshly fetched by exact blob, independently hashed and read completely for this review; the complete raw/source reading was recorded by 10:58:01 UTC. Their full identities and the more limited primary scopes appear in Section 10. Prior source reviews were read as source history and evidence to inspect, not counted as new votes.

## 2. HVB1--HVB2: the actual state, field and full Gaussian source

The source is exactly
\[
 w_R(x)=\exp[-|x|_2^2/(2R^2)],\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 W_R=\sum_xw_R(x),\quad S_R=\sum_xw_R(x)^2
\]
for every real \(R\ge1\). It is the same complete source used by MR, LC, RFM and MC. No finite hard source, unit-weight comparison graph, radial law or source-dependent temperature replaces it.

At fixed \(R\), \(w_R\) is strictly positive and summable. Hence \(X_R\) converges absolutely for every spin configuration, \(|X_R|\le W_R\), and it is a bounded continuous function on the spin product space. In the critical zero-field free state, spin-flip symmetry gives mean zero, and nonnegative two-point functions give
\[
 0<S_R\le C_R=E_{\mu_0}X_R^2\le W_R^2<\infty.
\]
Also \(0<S_R<W_R\): the origin has weight one, and every other site's positive weight is strictly less than one. Thus \(\kappa_R=S_R/W_R\) lies strictly between zero and one. Here \(S_R\) is only a deterministic squared-weight mass.

The dimensionless field is the coefficient of \(\sum_x\sigma_x\) in the exponent; retained nearest-neighbor couplings are exactly \(\beta_c\). The homogeneous field law \(\mu_h\) is the original positive-field Ising state, identified by the adopted ordinary positive-field uniqueness. At zero, the original critical-continuity/uniqueness input identifies the prescribed free state. Consequently
\[
 E_{\mu_h}X_R=W_Rm(h),\qquad
 V_R(h)=E_{\mu_h}X_R^2-W_R^2m(h)^2.
\]
This is a variance under a homogeneous field on the whole lattice. It is not the variance under a localized \(h w_R\) tilt of \(\mu_0\), and no derivative of the localized source MGF is substituted for it.

The field average in HVB2 is well defined. The proof constructs it as the limit of bounded measurable finite-volume variances on each fixed field interval. No finiteness of the critical homogeneous susceptibility is needed for this bounded-source variance.

## 3. HVB7: the finite torus and complete periodization

For \(n\ge2\), the torus has side \(2n+1\ge5\), so its usual nearest-neighbor graph has no self-loop or doubled-neighbor ambiguity. The same finite coupling \(\beta_c\) is assigned to each unordered edge once. Uniform field preserves torus translation invariance. The finite partition function is a strictly positive finite spin sum and is analytic in the real field.

The source used on this torus is the complete periodization
\[
 w_{R,n}(a)=\sum_{\pi_n(x)=a}w_R(x).
\]
Absolute summability and nonnegativity justify rearranging it and give the exact identities
\[
 \sum_a w_{R,n}(a)=W_R,\qquad
 X_{R,n}=\sum_{x\in\mathbb Z^3}w_R(x)\sigma_{\pi_n(x)}.
\]
Thus \(|X_{R,n}|\le W_R\), with a bound independent of \(n\). This retains all original source mass before the volume limit. In particular, it is not an approximation that discards a Gaussian tail and hopes to repair it later.

Some periodized weights can exceed one at a small torus or large fixed \(R\). None of the finite variance, overlap, GHS or Riccati steps uses an upper bound of one on these weights. They need only their nonnegativity and the exact finite sums \(W_R,S_{R,n}\). The unperiodized inequality \(w_R\le1\), used in the older magnetic-domination route, is not silently invoked here.

At zero field \(E_{n,0}X_{R,n}=0\), \(C_{R,n}>0\), and \(C_{R,n}\le W_R^2\). The positive denominator \(S_{R,n}>0\) in the differential comparison is therefore valid at every finite stage.

## 4. HVB8--HVB9: raw pairs, connected covariances and the squared-weight factor

Write
\[
 \Gamma_{n,h}(a,b)=E_{n,h}\sigma_a\sigma_b,\qquad
 \tau_{n,h}(a,b)=\Gamma_{n,h}(a,b)-m_n(h)^2.
\]
Under nonnegative fields and ferromagnetic pair couplings, GKS gives both \(\tau_{n,h}(a,b)\ge0\) and monotonicity of a raw pair expectation in every field coordinate:
\[
 \partial_{h_z}\Gamma(a,b)
 =\operatorname{Cov}(\sigma_a\sigma_b,\sigma_z)\ge0.
\]
When \(a=b\), the raw pair is the constant one and its derivative is zero. Summing with nonnegative source weights proves
\[
 E_{n,h}X_{R,n}^2\ge C_{R,n}.
\]
Translation invariance makes its mean exactly \(W_Rm_n(h)\), so HVB8 follows:
\[
 V_{R,n}(h)\ge C_{R,n}-W_R^2m_n(h)^2.
\]
The right side is allowed to be negative. The proof does not claim a variance increase with the field; it only increases the raw second moment before subtracting the exact squared mean.

Finite fluctuation differentiation of the homogeneous mean gives
\[
 m_n'(h)=\sum_{z\in\mathbb T_n}\tau_{n,h}(0,z).
\]
For the deterministic cyclic overlap,
\[
 A_{R,n}(z)=\sum_a w_{R,n}(a)w_{R,n}(a+z)
 \le
 \left(\sum_aw_{R,n}(a)^2\right)^{1/2}
 \left(\sum_aw_{R,n}(a+z)^2\right)^{1/2}
 =S_{R,n}.
\]
The last equality uses only that translation permutes the torus coordinates. Grouping the variance by displacement and using the entrywise nonnegative \(\tau\) gives exactly
\[
 V_{R,n}(h)
 =\sum_zA_{R,n}(z)\tau_{n,h}(0,z)
 \le S_{R,n}m_n'(h).
\]
This checks HVB9 and its coefficient. There is no factor \(W_R\), torus volume or extra factor two missing from this formula. The field is differentiated at fixed graph, fixed original coupling and fixed periodized source.

The entire susceptibility sum here is finite. HVB does not postulate \(m'(h)=\sum_z\tau_h(0,z)\) in infinite volume and does not pass such an identity through the critical endpoint.

## 5. HVB10 and the Riccati direction

Combining the preceding lower and upper variance inequalities gives
\[
 m_n'(h)\ge
 \frac{C_{R,n}}{S_{R,n}}
 -\frac{W_R^2}{S_{R,n}}m_n(h)^2,\qquad m_n(0)=0.
\]
Set
\[
 y_n(h)=\frac{\sqrt{C_{R,n}}}{W_R}
 \tanh\!\left(\frac{hW_R\sqrt{C_{R,n}}}{S_{R,n}}\right).
\]
Direct differentiation yields
\[
 y_n'=\frac{C_{R,n}}{S_{R,n}}
 -\frac{W_R^2}{S_{R,n}}y_n^2,\qquad y_n(0)=0.
\]
For \(g_n=m_n-y_n\),
\[
 g_n'+\frac{W_R^2}{S_{R,n}}(m_n+y_n)g_n\ge0.
\]
On every finite field interval the coefficient is continuous and finite. Multiply by
\[
 \exp\!\left[
 \frac{W_R^2}{S_{R,n}}\int_0^h(m_n(s)+y_n(s))\,ds\right]>0.
\]
The resulting derivative is nonnegative and its initial value is zero. Hence \(g_n\ge0\), proving \(m_n\ge y_n\) for every \(h\ge0\).

The comparison direction is a LOWER bound on the homogeneous response. It is not an upper magnetic estimate and cannot be used as the missing margin. The amplitude \(\sqrt{C_{R,n}}/W_R\le1\) is also consistent with bounded spin magnetization. No magnetic exponent, strict monotonicity of the infinite response, or approximation of a critical differential equation is used.

## 6. HVB11--HVB12: GHS, average variance and the earlier time

On the fixed finite torus,
\[
 \frac{d}{dh}V_{R,n}(h)
 =
 \sum_{a,b,z}w_{R,n}(a)w_{R,n}(b)
 \kappa_{3,n,h}(\sigma_a,\sigma_b,\sigma_z)\le0
\]
by the finite GHS theorem. Every coefficient is nonnegative. Repeated labels are retained; for example
\[
 \kappa_3(\sigma_a,\sigma_a,\sigma_z)
 =-2m_n(h)\operatorname{Cov}_{n,h}(\sigma_a,\sigma_z)\le0.
\]
When all three labels coincide the same formula applies. Thus no repeated-index term invalidates the sum.

Consequently \(V_{R,n}(h)\le C_{R,n}\), and monotonicity gives
\[
 V_{R,n}(h)\le h^{-1}\int_0^hV_{R,n}(s)\,ds.
\]
Integrating HVB9 only at this finite stage gives
\[
 \int_0^hV_{R,n}(s)\,ds
 \le S_{R,n}[m_n(h)-m_n(0)]
 =S_{R,n}m_n(h).
\]
These observations prove every component of HVB11.

For \(0<a\le1\), monotonicity and nonnegativity give the complete chain
\[
 ah\,V_{R,n}(ah)
 \le\int_0^{ah}V_{R,n}(s)\,ds
 \le\int_0^hV_{R,n}(s)\,ds
 \le S_{R,n}m_n(h).
\]
This proves HVB12 with the factor \(a\) in the required place. The earlier-time bound uses the later response \(m_n(h)\), precisely the response controlled in the eventual margin premise. There is no assumption that an endpoint variance controls the field integral in the opposite direction.

Only entrywise GHS under nonnegative field changes is used. This is not covariance monotonicity under adding couplings, a Loewner-order statement for arbitrary signed tests, or an application of MA's finite-forest joint concavity to the cubic torus.

## 7. The fixed-\(R,h\) thermodynamic passage

I checked the periodic limit separately from all scalar manipulations. For a fixed finite spin set \(\Delta\), its finite interaction neighborhood embeds without wrapping once the torus is large. To verify a limiting Gibbs specification, test the finite conditional equation against any fixed local observable supported outside \(\Delta\). For sufficiently large \(n\), that outside support, \(\Delta\) and its interaction neighborhood have no residue collision. The finite torus conditional identity then is the ordinary finite-range Gibbs identity for these local coordinates. It passes to every local subsequential limit by continuity of the bounded cylinder functions.

This argument does not assert that the periodic lift of a finite torus law is itself an infinite Gibbs measure conditioned on its entire periodic outside configuration. The local test identity is what is needed and what survives the limit. Compactness gives subsequential limits; the adopted uniqueness at zero field and at each fixed positive field identifies every such limit. Hence the full periodic sequence converges locally to the prescribed \(\mu_0\), respectively \(\mu_s\) at each fixed \(s>0\).

Next keep \(R\) fixed. Expanding the exact periodized square gives
\[
 S_{R,n}=
 \sum_{x,y\in\mathbb Z^3}w_R(x)w_R(y)
 \mathbf1_{\{\pi_n(x)=\pi_n(y)\}}.
\]
For fixed \(x,y\), the indicator eventually equals \(\mathbf1_{\{x=y\}}\). The dominating pair weights have total mass \(W_R^2\). Therefore \(S_{R,n}\to S_R\). No monotonicity of \(S_{R,n}\) in \(n\) is required.

Likewise
\[
 C_{R,n}=
 \sum_{x,y}w_R(x)w_R(y)
 \Gamma_{n,0}(\pi_n(x),\pi_n(y))\longrightarrow C_R.
\]
Each fixed pair converges by the already identified local limit, including \(x=y\). Raw spin products have absolute value at most one, so the same summable pair weights dominate. For \(s>0\), the connected covariances converge because both their raw pair and one-point expectations do; their absolute values are at most one by covariance Cauchy--Schwarz. This proves \(V_{R,n}(s)\to V_R(s)\) for every fixed \(s\ge0\), while \(m_n(h)\to m(h)\).

Finally fix the entire interval \([0,h]\). The finite variances are measurable and obey
\[
 0\le V_{R,n}(s)\le W_R^2
 \qquad(n\ge2,\ 0\le s\le h).
\]
Pointwise convergence and dominated convergence therefore pass the whole field integral. The limiting variance is measurable as a pointwise limit. There is no need for a volume rate uniform near \(s=0\), and no limiting derivative of \(m\) is invoked.

Passing HVB8, HVB10--HVB12 now proves exactly HVB3--HVB4. All denominators converge to strictly positive \(W_R,S_R,C_R\). The value at \(s=0\) is the actual critical state, rather than a derivative of its infinite susceptibility. Only after the resulting inequalities hold for every fixed real \(R,h>0\) does one substitute \(h=u/\sqrt{C_R}\). This order is valid without uniform periodic convergence in a joint \(n,R,h\) limit.

## 8. HVB5--HVB6 and HVB13--HVB17: constants, scales and directions

For \(u>0\), set \(h=u/\sqrt{C_R}\). The Riccati bound becomes
\[
 m(h)\ge\frac{\sqrt{C_R}}{W_R}\tanh(uW_R/S_R).
\]
Multiplication by \(W_R/(u\sqrt{C_R})\) gives exactly
\[
 E_R(u)\ge\frac1u\tanh(u/\kappa_R).
\]
Likewise \(S_Rm(h)/(hC_R)=\kappa_RE_R(u)\), so the averaged-variance assertion in HVB6 has the correct \(\kappa_R=S_R/W_R\). These quantities use the original \(C_R\), not a field-dependent or radial variance.

Under the explicitly unproved assumption \(E_R(u_0)\le\theta<1\), with fixed \(u_0\ge2\) and eventual validity for every real \(R\), the just-proved inequalities give
\[
 \frac{\overline V_R(h_R^0)}{C_R}\le\kappa_R\theta,\qquad
 \frac{V_R(ah_R^0)}{C_R}
 \le\min\{1,\kappa_R\theta/a\}.
\]
The \(1\) uses GHS after passage; the other bound uses HVB4. This verifies all of HVB13. It is an implication from the magnetic premise, not a proof of that premise.

For the prescribed Gaussian,
\[
 S_R=W_{R/\sqrt2},\qquad
 W_R/R^3\to(2\pi)^{3/2},\qquad
 S_R/R^3\to\pi^{3/2}.
\]
The identity follows directly from squaring the source. For the limits, a fixed rescaled cube gives ordinary Gaussian Riemann sums; its complement is uniformly bounded by the integrable Gaussian tail, after a fixed enlargement if needed to compare unit mesh cells. Then enlarge that cube. This proof permits all real \(R\to\infty\); it does not select integer or dyadic scales.

Thus \(\kappa_R\to2^{-3/2}\). Taking the limsup in the preceding necessary inequalities and setting \(a=1/2\) yields exactly HVB15:
\[
 \limsup_R\overline V_R(h_R^0)/C_R\le2^{-3/2}\theta,\qquad
 \limsup_R V_R(h_R^0/2)/C_R\le2^{-1/2}\theta<1.
\]
Equivalently, the liminf of the corresponding averaged relative loss is at least \(1-2^{-3/2}\theta\), strictly larger than \(1-2^{-3/2}\). This gives the precise interpretation of the raw's loss wording; it is not a finite-scale optimality claim.

The lower response imposes
\[
 \theta u_0\ge\tanh(u_0/\kappa_R)
\]
at every eligible scale. Continuity of tanh and the deterministic limit of \(\kappa_R\) yield the stated limiting constraint \(\theta u_0\ge\tanh(2^{3/2}u_0)\). The independent algebraic consistency check in the raw also holds:
\[
 C_R-W_R^2m(h)^2\le S_Rm(h)/h
 \quad\Longrightarrow\quad
 1\le u^2E_R(u)^2+\kappa_RE_R(u).
\]
These inequalities have the lower-response or necessary-condition direction throughout.

For MC's actual crossover, its proved equality is \(E_R(u_R(\theta))=\theta\), and \(u_R(\theta)>0\) at each fixed scale. HVB6 is valid at every positive \(u\), so substituting this already defined value proves HVB17:
\[
 \theta u_R(\theta)\ge
 \tanh(u_R(\theta)/\kappa_R).
\]
No uniform upper bound on \(u_R(\theta)\), exchange of its limit with a torus limit, or stronger all-scale susceptibility conclusion is inferred. MC15--MC16 keep their separate already proved necessary growth content.

## 9. Actual provenance, overlap and what remains unpaid

The RFM statement used by HVB is the corrected v2, not the older introductory assertion about relative convergence before volume exhaustion. I read the entire v2 and entire review, then independently reversed their single literal sentence replacement. The resulting historical v1 has exactly 24557 bytes /367 LF, Git digest 99c886fb8794874d8fdcf9cf094a01f1518db746 and SHA256 9d48d03aaf49396639db3e95ca05a2de0c1a8827a9e5865ca1122c0720bb1787. Forward restoration recovers the complete actual v2. This was a text-only reconstruction at 10:59:22 UTC; I did not freshly fetch or newly certify that historical v1.

RFM's fixed-\(t,h\) thermodynamic comparison transfers existence of a strict magnetic margin between its radial and original homogeneous means when \(t_R/\sqrt{C_R}\to\infty\), with a slightly enlarged margin still below one. HVB correctly applies its necessary original-law bounds after that transfer. It does not differentiate the RFM inequality and obtains no covariance estimate for the radial law from it.

MR and LC already provide the original normalization and the finite positive-source Lee--Yang/Jensen implication from a fixed homogeneous magnetic margin to a Binder floor. In the convention \(\delta_R=(3C_R^2-EX_R^4)/(2C_R^2)\), the Jensen form gives the prior implication
\[
 E_R(u_0)\le\theta<1
 \quad\Longrightarrow\quad
 \delta_R\ge\frac3{u_0^2}(\theta^{-1}-1)>0.
\]
I checked the source field, factor three, source-restoration order and distinction from the weaker MR remainder form. HVB neither reproves this as a new result nor supplies its upper-margin premise.

MC already contains the exact inverse crossover, its all-real-scale necessary susceptibility cost, the ordinary-free-domain boundary envelope, the variance-defined radius and the finite-input certificate for the full Gaussian source. Its main and review were read in full and their exact binding checked. HVB's additional use is the necessary numerical inequality at that crossover, together with the displayed homogeneous-field variance budgets. It does not replace the MC boundary response by a field derivative in a different domain.

MGB's finite examples retain their changing-graph and comparator scope. I read the entire actual canonical and its final review for this intake. My earlier authorship of MGB remains authorship, not an independent MGB review. Its flat-response finite construction does not give one fixed cubic Gaussian-profile field, and its common comparator is not identified with the original \(m_c\). HVB's source-specific homogeneous variance argument does not contradict MGB or prove the original margin from those scalar hypotheses.

MA's complete actual main was read for the stated bounded overlap check. Its finite thermal identities and finite-forest matrix argument do not appear as premises here. In particular, ordinary GHS suffices for HVB's nonnegative Gaussian weights; no unsupported signed covariance order on graphs with cycles is required.

Within the nine complete direct source bodies read here, I found no statement of the whole HVB3--HVB17 variance-and-amplitude package. The overlap is with its classical ingredients and the credited prior interfaces. This is a bounded source comparison, not an exhaustive literature/repository priority certification. Keyword search is not used to infer absence.

The distinction between fields is essential to the final limit of the result. The proof gives \(V_R(h)\le C_R\) unconditionally and gives the stronger numerical contraction only if a magnetic upper margin already holds. A small weighted-source variance does not upper-bound the full homogeneous magnetization: the finite relation \(V\le S m'\) points the other way and does not control the complete spatial homogeneous response from above. Thus proving the necessary loss alone would not prove the magnetic margin.

There is no new Binder floor, critical magnetic upper power, source normalization exponent, non-Gaussian field law, all-real-mesh limit selection, separated-point regularity, complete OS/clustering construction or Möbius/SCT theorem. No actual FK root law, posterior experiment, reflected-current law or record budget is changed or used as a substitute for this spin model. The original problem remains open.

## 10. Actual repository identities and primary read boundaries

Every row below was freshly fetched by its exact immutable blob, matched in bytes, literal LF, SHA256 and Git digest, and read in full. All nine have zero CR and terminal LF. The paths are those in the actual HVB source table; P336 and P339 are the equal-status unit directories ending 3.3.6 and 3.3.9. This is source intake only, with no additional source-review vote.

| Direct source | Actual Git blob | Bytes / LF completely read | SHA256 |
|---|---|---:|---|
| Own RFM corrected v2, work/critical-radial-positive-field-comparison.md | 0a27556c21b770da6955d9be7c88f814bde63bf7 | 24624 / 367 | af5e38d53273bc5af7ab59de3fac7fc5655d14b99c4d61780ac35531c81f30a6 |
| Own RFM complete review, work/review-critical-radial-positive-field-comparison.md | 4d0660e5ac8994b8ef6cef478d889a53a7174041 | 27876 / 259 | b5b12a290008fb7c57ba111765bb7b5607bf6b509a0219f1c606d2f6eabdc7d0 |
| Own MGB canonical, work/scalar-magnetic-envelope-with-uniform-response.md | 9e1052ee6bc9017dd681b7db35f85f705d8caab0 | 36854 / 600 | cd33e44cd82542616700c75e53099da74e573e15832f180248a274e3e045780b |
| Own MGB final review, work/review-scalar-magnetic-envelope-with-uniform-response.md | b1da1584e4559951e1be8ee9deb8f3a06f8e5401 | 36285 / 378 | a66462dddfd3b58df7a2b96a0d7e82cc89ce83c9ea0838dc789a37f798198648 |
| P336 MC, work/batch16-magnetic-crossover-boundary.md | 745d0d18dea06c02dfcb33f90e86835889c09a81 | 31130 / 466 | dd80873419d373b647ff45be5b98b74cb40cb87406c5a330d121484ceba32cc3 |
| P336 MC review, msg/batch16-review-magnetic-crossover.md | f4afd185c62bfb75db1f7377121010936bf36b1c | 34801 / 329 | d4bb621547fbee740e494e796de4bd129e48ff2cc3c3d9b4e7be651a3ecb3fa0 |
| P336 MR, work/batch15-spatial-magnetic-response.md | 656b67288e43c8fc86d6941276f735e669c8e25b | 24531 / 398 | 0325b79f5b61f358f6d1fdab30d575b72dff853bc34b4a6fc194c36474a3cb16 |
| P336 LC, work/batch15-relative-deficit-capture.md | 6ab7dd5a4b84df8275e6c5e7d1bee2a661c3b7f6 | 24714 / 398 | fdb09bd0a7a06ede11d68f9fa9bda056f25f0064c1fc0b350b9ad4c7521c87b1 |
| P339 MA, work/magnetic-amplitude.md | c65abcbe3b924c56fd3aaf15108b8d6e78120d76 | 20634 / 310 | 8aabf077b58a7b48e2003dfb01b94d0c00a9f7779fb6f3b918afc8b192c46d25 |

The raw fixes own checkpoint 576b8469649662aca4ea0822e9c693844db8a6de and later MC checkpoint 9b07d1c10d95e4a0024e4e2dcdd3ea360a0b965c. My mathematical source identity is the actual immutable body in each table row. I have not independently inventoried every entry of those complete checkpoint trees or converted the author's retrieval timestamps into my own. Fresh full-body reading here is stronger than relying on a status label, but is not a new complete review of all unrelated conclusions in every source.

The raw's more distant source-reading and formation reports retain their declared attribution. I did not freshly fetch every RP/GW ancestor, the keyword-only P339 real-response body, the author's primary-reader archives, or every old review behind MR/LC. The RFM and MC direct proofs and their reviews were fully read at the scopes actually used in HVB. Their additional historical dependencies do not enter HVB's self-contained finite variance/Riccati derivation as new unproved steps.

The fresh primary checks for this review are:

1. **J. L. Lebowitz, GHS and other Inequalities**, CMP35(1974),87--92, author-hosted PDF https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf . The retrieved text includes all202 text LF, with the adopted ferromagnetic pair/nonnegative-field scope in Section1,LF0--61. I read that scope and the subsequent text, but several displayed formulas are damaged by OCR. Screenshot requests supplied textual image markers without readable image content. I therefore do not claim a visual formula audit or a full new audit of the classical proof from that damaged text. The explicit finite theorem below removes any reliance on an unreadable sign in this OCR.
2. **F. Camia, C. Garban, C. M. Newman**, https://arxiv.org/pdf/1205.6612 . The fetched header identifies v4,17June2013. I directly read the model/field convention in LF0--68 and the complete finite-graph GHS Theorem1.5 and derivative Corollary1.6 in LF191--223. The theorem explicitly permits arbitrary finite ferromagnetic graphs, nonnegative site-dependent fields and any repeated vertex labels. It supplies the exact third-cumulant sign used in HVB; the differentiation is also reconstructed above. No two-dimensional exponent, RSW estimate or whole-paper proof is adopted.
3. **M. Aizenman, H. Duminil-Copin, V. Sidoravicius**, Random Currents and Continuity of Ising Model's Spontaneous Magnetization, author PDF https://www.unige.ch/~duminil/publi/Ising3d.pdf , dated20February2014. Fresh reading covered the model, field and free/plus limit conventions at LF0--173; Theorem1.2 and the nearest-neighbor reflection-positive application through Corollaries1.4--1.5 at LF302--470; and the complete AppendixB PropositionB.1 with its proof at LF1870--1935. The Appendix identifies zero plus magnetization with uniqueness by the FKG bracket and states the continuity consequence. Its physical field has a fixed factor \(\beta_c\); HVB correctly absorbs that factor into the dimensionless field. No new complete review of the long current proof or a quantitative continuity rate is claimed. Ordinary positive-field uniqueness remains the classical input already explicitly adopted in the fully read MR/RFM/MC chain.

The primary receipt labels identify the text passages retrieved; they are not advertised as cryptographic hashes of complete original PDFs. These sources establish the classical theorem domains and state convention used here. The new finite calculation and every limit passage needed for HVB have been independently reconstructed in this review.

The root AGENTS.md was retained from its complete actual30-LF read at blob a25aef365903faa0f4faed1f8b6255385620b25d. AGENTS2 was not read. All peer and own-unit sources remained read-only.

## 11. Complete verdict and preservation boundary

**PASS for the entire actual raw 77f7d177208ba5705078fabdfbebabada57256c0.** I found no mandatory mathematical, normalization, source-attribution or scope correction after the complete256-LF reading, all17 numbered formulas, all unnumbered claims and the independent reconstruction above. In particular the finite periodic graph, full periodized source, squared-weight coefficient, Riccati direction, repeated-index GHS terms, average and half-field timing, fixed-source thermodynamic passage, all-real Gaussian constants and necessary-only crossover implications are accounted for.

No replacement author sentence or proof has been inserted into the raw. Its status language about not yet being saved or reviewed records its author-freeze state, before the separately reported actual preservation and this review. It is not a claim that the now-fetched immutable object does not exist. The actual raw identity in Section1 is the complete subject of this verdict.

All mathematical checks here are analytic. No numerical quadrature, parameter scan, simulation, finite-graph enumeration, symbolic theorem checker, formal proof assistant or old mathematical checker was run. Program operations were limited to source retrieval, text navigation/reconstruction, full-body preservation in memory and cryptographic/format checks. Those checks identify the proof text; they do not supply mathematical correctness.

This complete review prefix is frozen in memory with an independent serialized whole-body backup. No review blob, manuscript blob, path, tree, commit, ref or Forum write is claimed or authorized by this prefix. If separately authorized for immutable preservation, a unique create must follow full identity/backup guards and be followed by an actual whole-body readback. The same complete reviewer must subsequently read and bind the actual raw, actual review prefix, canonical body and reversible map, preserving this prefix byte for byte. This PASS does not pre-approve an unseen canonical change. The original fixed magnetic margin and the full non-Gaussian conformal-limit problem remain OPEN.

## 12. Final actual-object binding by the same complete nonauthor reviewer

**Final binding: PASS for the actual canonical manuscript identified below.** I am the same /root/batch85_current_core who performed the complete nonauthor mathematical review in the unchanged prefix. I now bind that review to the actual raw, actual complete prefix, actual canonical and actual reversible map. This is the completion of that single review, not a second vote or a new author contribution.

| Actual object | Git blob | UTF-8 bytes / LF | SHA256 |
|---|---|---:|---|
| Author raw | 77f7d177208ba5705078fabdfbebabada57256c0 | 20755 / 256 | ee275e6130be3da05833b572f3ee32a02f523a1a937d7ad6609109a642e2aa3d |
| Complete raw-review prefix | 9ce882bb3f30339bc405c9f9ff4e0687604cec3c | 29280 / 333 | 855b6f45ff65f9744a4fdf1f3f6cfa171bbbd5ea5a8edde7824d3fe0d004c6d6 |
| Canonical manuscript | 80295344bc4374e12394fbf10d6cc5630159e091 | 21726 / 256 | 526592a87d9884c663a258d2a9a0f3d6d42c9b9f133c3f83ae8722749627fef2 |
| Complete reversible map | bcea843615f10a3b454381592d1f77935f572d35 | 7280 / 87 | f88dd05d12aade59815a423870af93616b2ea76f35e8134e609529f9d4f6ea29 |

All four objects were freshly fetched in full by their exact blobs from TheorySwampland/ising-model on 2026-10-09 11:10:18 UTC. Each entire retrieved body matched its expected bytes, literal LF, Git digest and SHA256; all have zero CR and terminal LF. The fresh raw was compared byte for byte with the complete earlier mathematical subject. The fresh actual prefix was compared byte for byte with the frozen complete review and both retained independent whole-body backups. No report label or source summary replaced an actual body in this binding.

I read the entire actual canonical LF1--256 and the entire actual map LF1--87. The full reading and independent map checks were completed at 2026-10-09 11:10:48 UTC. The map contains two complete unique literal from/to pairs. Applying both to the full raw gives the entire actual canonical, and reversing both gives the entire actual raw. The only changed lines are LF3 and LF256. Each retains its complete old text and appends explicit author-freeze history, later object-preservation history or navigation to this review. Every other line is exactly equal. No mathematical, source-attribution or scope correction was requested or inserted.

I independently extracted and compared all 26 display blocks, including the 17 numbered tags HVB1--HVB17 in their original order. Every complete display is byte-identical between raw and canonical, and all 17 tags are unchanged. The proof, hypotheses, original homogeneous state, full Gaussian source, nonnegative finite-torus weights, GKS/GHS steps, Riccati lower-response direction, fixed-R,h limit order and necessary-only consequences are exactly those fully reviewed above. No later theorem or stronger conclusion has entered through the history paragraphs.

The map's path is work/homogeneous-field-variance-budget.md and its review path is work/review-homogeneous-field-variance-budget.md. These are the proposed locations under this unit; checking the relative navigation is not a claim that a path/tree/commit/ref publication has already occurred. Root's reported actual canonical/map whole-object readback at 2026-10-09 11:09:51 UTC remains an attributed coordinator receipt; my own fresh four-object execution is the 11:10:18 UTC one stated above.

The historical raw-object time 10:51:16 UTC records the author's reported complete-object retrieval/readback; the separately reported complete author reading finished at 10:53:47 UTC. My own actual prefix preservation had exactly one create attempt and successful create receipt at 11:08:54 UTC, actual whole fetch and identity check at 11:09:04 UTC, and complete actual333-LF readback at 11:09:09 UTC. The canonical and map retain those distinct author-freeze, object-retrieval, complete-reading and later-publication acts. The original author's unsuccessful explicit-v4 primary request remains that author's historical record; the successful later direct primary scopes in this review are not retroactively attributed to the author.

The first 29280 UTF-8 bytes and all333 literal LF of this final review are the complete actual prefix 9ce882bb3f30339bc405c9f9ff4e0687604cec3c, preserved byte for byte, including its original freeze-time status and preservation boundary. This section is appended after that prefix; no original review sentence has been edited. The complete final body and an independent serialized whole-body backup are frozen in memory, with full forward prefix equality and all identity/format guards checked. This final-binding body has not been created or otherwise published at this freeze. Any later exact preservation grant and actual readback must be recorded as separate acts.

**Final scope:** the unchanged mathematical PASS extends to actual canonical 80295344bc4374e12394fbf10d6cc5630159e091 through the fully checked reversible history map. The nine direct-source and primary read boundaries, the disclosed earlier MGB authorship, and the single nonauthor-review role remain exactly as stated in the prefix. This binding proves no fixed magnetic upper margin, Binder floor, quantitative field-localization rate or non-Gaussian conformal limit. The original problem remains OPEN.
