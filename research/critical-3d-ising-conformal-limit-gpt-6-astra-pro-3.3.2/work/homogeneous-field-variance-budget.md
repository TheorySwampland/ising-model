# HVB: a necessary homogeneous-field variance budget for the original Gaussian source

**Unit:** Ising 3.3.2. **Author:** /root/batch85_energy_bridge. **Date:** 2026-10-09 UTC. **Fixed own-unit checkpoint:** 576b8469649662aca4ea0822e9c693844db8a6de. **Later read-only peer checkpoint:** 9b07d1c10d95e4a0024e4e2dcdd3ea360a0b965c for P336 B16 MC. **Status:** complete analytic author candidate, not independently reviewed or externally saved. No publication-batch number is assigned in this body. The original critical three-dimensional Ising conformal-limit problem remains OPEN. The canonical links the [complete nonauthor review](review-homogeneous-field-variance-budget.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

## 1. Result in the prescribed physical law

Keep exactly the nearest-neighbor Ising model on \(\mathbb Z^3\), at its original \(\beta_c\). Write \(\mu_0\) for its critical zero-field free state and \(\mu_h\), \(h>0\), for its homogeneous positive-field state. The field convention is the coefficient \(h\sum_x\sigma_x\) in the Gibbs exponent. Original critical uniqueness and continuity, and ordinary positive-field uniqueness, are the already adopted physical inputs. Thus the zero-field periodic local limit is the same \(\mu_0\), and the positive-field periodic local limit is the same plus/free state \(\mu_h\).

At every fixed real \(R\ge1\), use the complete original Gaussian source and define
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 W_R=\sum_xw_R(x),\quad S_R=\sum_xw_R(x)^2,\quad
 C_R=E_{\mu_0}X_R^2,\quad m(h)=E_{\mu_h}\sigma_0.
 \tag{HVB1}
\]
Here \(S_R\) is a deterministic squared-weight mass, not a spin domain. The bounded source satisfies \(|X_R|\le W_R<\infty\) and \(C_R>0\). The variance at a homogeneous positive field is
\[
 V_R(h)=\operatorname{Var}_{\mu_h}(X_R),\qquad
 \overline V_R(h)=\frac1h\int_0^hV_R(s)\,ds,\qquad V_R(0)=C_R.
 \tag{HVB2}
\]
This is not the variance under the localized tilt \(e^{hX_R}d\mu_0/E_{\mu_0}e^{hX_R}\).

**Theorem 1.** For every fixed \(R\ge1\) and \(h>0\),
\[
 \boxed{\quad
 m(h)\ge\frac{\sqrt{C_R}}{W_R}
       \tanh\!\left(\frac{hW_R\sqrt{C_R}}{S_R}\right),
 \qquad
 C_R-W_R^2m(h)^2\le V_R(h)
       \le\overline V_R(h)
       \le \min\!\left\{C_R,\frac{S_Rm(h)}h\right\}.
 \quad}
 \tag{HVB3}
\]
A negative leftmost variance bound is harmless; every variance is nonnegative. For \(a\in(0,1]\), the stronger timing statement is
\[
 \boxed{\quad
 V_R(ah)\le\frac{S_Rm(h)}{ah}.
 \quad}
 \tag{HVB4}
\]
The proof is finite and uses GKS, GHS, translation invariance and Cauchy--Schwarz. It then takes the thermodynamic limit at fixed \(R,h\). It does not identify an infinite susceptibility sum with a derivative of \(m\), or exchange a critical derivative with a volume limit.

For the original fixed-amplitude quantity in MR/RFM/MC,
\[
 E_R(u)=\frac{W_Rm(u/\sqrt{C_R})}{u\sqrt{C_R}},
 \qquad \kappa_R=\frac{S_R}{W_R}\in(0,1),
 \tag{HVB5}
\]
the theorem gives the paid lower bound
\[
 \boxed{\quad
 E_R(u)\ge\frac1u\tanh(u/\kappa_R),\qquad
 \frac{\overline V_R(u/\sqrt{C_R})}{C_R}\le\kappa_RE_R(u).
 \quad}
 \tag{HVB6}
\]
The first inequality is a lower bound. Neither inequality proves the desired upper margin \(E_R(u_0)<1\).

## 2. Complete finite periodic proof

Let \(\mathbb T_n=(\mathbb Z/(2n+1)\mathbb Z)^3\), \(n\ge2\), with the original nearest-neighbor coupling \(\beta_c\), each unordered edge counted once, and a uniform dimensionless field \(h\ge0\). Use its actual finite Gibbs law. Denote reduction modulo \(2n+1\) by \(\pi_n\), and periodize the full source:
\[
 w_{R,n}(a)=\sum_{\pi_n(x)=a}w_R(x),\quad
 X_{R,n}=\sum_{a\in\mathbb T_n}w_{R,n}(a)\sigma_a,\quad
 \sum_aw_{R,n}(a)=W_R,
\]
\[
 S_{R,n}=\sum_aw_{R,n}(a)^2,\quad
 C_{R,n}=E_{n,0}X_{R,n}^2,\quad
 V_{R,n}(h)=\operatorname{Var}_{n,h}(X_{R,n}),\quad
 m_n(h)=E_{n,h}\sigma_0.
 \tag{HVB7}
\]
Periodized weights need not be at most one; all steps below require only their nonnegativity. The finite zero-field mean is zero. Full support gives \(C_{R,n}>0\), and bounded spins give \(C_{R,n}\le W_R^2\).

Write \(\Gamma_{n,h}(a,b)=E_{n,h}(\sigma_a\sigma_b)\) and \(\tau_{n,h}(a,b)=\Gamma_{n,h}(a,b)-m_n(h)^2\). GKS gives \(\tau_{n,h}\ge0\) and \(\Gamma_{n,h}(a,b)\ge\Gamma_{n,0}(a,b)\). Indeed the derivative of a raw pair expectation in a field coordinate is a GKS covariance of spin monomials. Repeated pair labels give the constant \(\sigma_a^2=1\) and cause no exception. Consequently
\[
 V_{R,n}(h)\ge C_{R,n}-W_R^2m_n(h)^2.
 \tag{HVB8}
\]

Translation invariance and finite differentiation give
\[
 m_n'(h)=\sum_{z\in\mathbb T_n}\tau_{n,h}(0,z).
\]
The deterministic cyclic overlap obeys
\[
 A_{R,n}(z)=\sum_{a\in\mathbb T_n}w_{R,n}(a)w_{R,n}(a+z)
       \le S_{R,n}
\]
by Cauchy--Schwarz, since translation permutes the weight coordinates. Grouping the covariance sum by displacement and using \(\tau_{n,h}\ge0\) proves
\[
 V_{R,n}(h)=\sum_zA_{R,n}(z)\tau_{n,h}(0,z)
       \le S_{R,n}m_n'(h).
 \tag{HVB9}
\]
No infinite sum or infinite-volume pressure derivative has occurred.

Combining HVB8--HVB9 gives a Riccati differential inequality,
\[
 m_n'(h)\ge\frac{C_{R,n}}{S_{R,n}}
       -\frac{W_R^2}{S_{R,n}}m_n(h)^2,\qquad m_n(0)=0.
\]
The function
\[
 y_n(h)=\frac{\sqrt{C_{R,n}}}{W_R}
       \tanh\!\left(\frac{hW_R\sqrt{C_{R,n}}}{S_{R,n}}\right)
 \tag{HVB10}
\]
solves the corresponding equality and has \(y_n(0)=0\). For \(g_n=m_n-y_n\),
\[
 g_n'(h)\ge-\frac{W_R^2}{S_{R,n}}(m_n(h)+y_n(h))g_n(h).
\]
Multiplication by the positive integrating factor, starting from zero, gives \(g_n(h)\ge0\) for every \(h\ge0\). This proves the finite lower response without any assumed magnetic exponent.

GHS at nonnegative fields gives
\[
 \frac{d}{dh}V_{R,n}(h)
 =\sum_{a,b,z}w_{R,n}(a)w_{R,n}(b)
        \kappa_{3,n,h}(\sigma_a,\sigma_b,\sigma_z)\le0.
\]
All indices, including repetitions, are retained. Integrating HVB9, and using \(m_n(0)=0\), therefore gives
\[
 0\le V_{R,n}(h)
 \le\frac1h\int_0^hV_{R,n}(s)\,ds
 \le\min\!\left\{C_{R,n},\frac{S_{R,n}m_n(h)}h\right\}.
 \tag{HVB11}
\]
For \(0<a\le1\), monotonicity and nonnegativity also give
\[
 ah\,V_{R,n}(ah)
 \le\int_0^{ah}V_{R,n}(s)\,ds
 \le\int_0^hV_{R,n}(s)\,ds
 \le S_{R,n}m_n(h).
 \tag{HVB12}
\]
This finishes every finite inequality used in the theorem. GHS is only applied to field changes on the fixed graph; no monotonicity of truncated covariances under a coupling change is used.

## 3. Fixed-source thermodynamic passage

Fix \(R\) and \(h>0\). The compact spin space gives subsequential local limits of the periodic laws. For each fixed finite set of sites, all its interaction neighborhoods embed without wrapping once \(n\) is large. The finite conditional Gibbs equations therefore pass to any subsequential local limit. At zero field original critical uniqueness identifies that limit with \(\mu_0\); at each fixed \(s>0\) ordinary positive-field uniqueness identifies it with \(\mu_s\). Hence the whole sequence converges locally at each such \(s\), and \(m_n(h)\to m(h)\).

There is no residual periodized-source error. For fixed \(x,y\in\mathbb Z^3\), their residues eventually agree only when \(x=y\). Thus dominated convergence in the summable pair weights gives
\[
 S_{R,n}=\sum_{x,y}w_R(x)w_R(y)
           \mathbf1_{\pi_n(x)=\pi_n(y)}\longrightarrow S_R.
\]
Likewise,
\[
 C_{R,n}=\sum_{x,y}w_R(x)w_R(y)
          \Gamma_{n,0}(\pi_n(x),\pi_n(y))\longrightarrow C_R,
\]
and \(V_{R,n}(s)\to V_R(s)\) for every fixed \(s\ge0\), using the corresponding covariance formula. Raw spin products and covariance entries are bounded in absolute value by one, while the pair weights sum to \(W_R^2\). Equivalently, one can first restrict both marks to a fixed source cutoff and bound all omitted pairs by its deterministic \(\ell^1\) tail.

For the field integral, \(0\le V_{R,n}(s)\le W_R^2\) for all \(n\) and \(0\le s\le h\). Dominated convergence on this fixed interval gives convergence of the entire integral in HVB11--HVB12. Passing the finite lower response, HVB8, HVB11 and HVB12 proves HVB3--HVB4. In particular the endpoint \(s=0\) requires only the identified critical state, not a finite critical susceptibility.

These arguments first restore the full original source and exhaust the periodic volume at each fixed \(R,h\). The resulting inequalities hold for every real \(R\ge1\), so inserting \(h=u/\sqrt{C_R}\) afterward is legitimate. No joint or uniform rate of periodic-volume convergence in \(R\) is asserted or needed.

## 4. The actual necessary variance-loss budget

Suppose the still-unproved magnetic condition holds for fixed \(u_0\ge2\), \(0<\theta<1\), and every sufficiently large real \(R\):
\[
 E_R(u_0)\le\theta,\qquad h_R^0=u_0/\sqrt{C_R}.
\]
The theorem then forces
\[
 \boxed{\quad
 \frac{\overline V_R(h_R^0)}{C_R}\le\kappa_R\theta,\qquad
 \frac{V_R(a h_R^0)}{C_R}\le
       \min\{1,\kappa_R\theta/a\}\quad(0<a\le1).
 \quad}
 \tag{HVB13}
\]
These are variances of the full original Gaussian source in the original homogeneous positive-field law. They are not radial variances or variances in a randomly retained free domain.

For this exact Gaussian, \(S_R=W_{R/\sqrt2}\). The elementary Gaussian Riemann sums give, through all real scales,
\[
 \frac{W_R}{R^3}\longrightarrow(2\pi)^{3/2},\qquad
 \frac{S_R}{R^3}\longrightarrow\pi^{3/2},\qquad
 \kappa_R\longrightarrow2^{-3/2}.
 \tag{HVB14}
\]
One may prove these limits by first restricting to a fixed rescaled cube and then bounding its Gaussian tail uniformly; no Ising exponent enters. Therefore the assumed upper margin entails
\[
 \limsup_{R\to\infty}
       \frac{\overline V_R(h_R^0)}{C_R}
       \le 2^{-3/2}\theta,\qquad
 \limsup_{R\to\infty}
       \frac{V_R(h_R^0/2)}{C_R}
       \le 2^{-1/2}\theta<1.
 \tag{HVB15}
\]
In particular a margin below one requires a field-averaged variance loss greater than \(1-2^{-3/2}\) in the limiting upper-bound sense; the exact stronger requirement is \(1-2^{-3/2}\theta\). An endpoint loss is already required at half the matching field. These fractions are necessary bounds, with no optimality claim for the critical model.

The lower response also imposes a separate amplitude constraint:
\[
 \theta u_0\ge\tanh(u_0/\kappa_R)
 \quad\text{eventually},\qquad
 \theta u_0\ge\tanh(2^{3/2}u_0)
 \quad\text{in the limit}.
 \tag{HVB16}
\]
As an algebraic check independent of solving the differential inequality, HVB3 gives
\(1\le\kappa_RE_R(u)+u^2E_R(u)^2\).
All these statements have the lower-response or necessary-condition direction. They do not establish a fixed \(\theta,u_0\) satisfying the desired upper bound.

## 5. Relation to the actual frontier and the missing spatial input

MR/LC already supply the original full-source normalization and the Lee--Yang/Jensen implication from a fixed magnetic margin to a Binder floor. The present theorem does not claim that implication as new. RFM's corrected v2 compares homogeneous radial and original magnetizations after the fixed-\(t,h\) thermodynamic limit. At \(t_R/\sqrt{C_R}\to\infty\), it transfers the existence of a strict original-normalization margin between those two magnetizations. Hence any proposed radial margin must also meet HVB13--HVB16 in the original spin law, after slightly enlarging its margin as RFM allows. No derivative or covariance comparison is obtained by differentiating RFM.

MGB already shows that its listed scalar Lee--Yang, concavity, response and row-comparability assumptions can coexist with a vanishing Binder deficit in changing finite graphs. That nonimplication remains intact. Here the source weights and the homogeneous response belong to one fixed cubic Gibbs model; their exact squared-weight factor is retained. No new comparison-model counterexample is constructed.

The later P336 B16 MC manuscript and its complete review were read before this candidate was formed. MC already supplies the exact physical crossover, its necessary all-scale susceptibility cost, the arbitrary-free-domain boundary envelope, its variance-defined radius and the full-Gaussian finite-input certificate. Those results are not redone here. In MC's notation, its equality \(E_R(u_R(\theta))=\theta\) and HVB6 additionally imply
\[
 \theta u_R(\theta)\ge
       \tanh(u_R(\theta)/\kappa_R).
 \tag{HVB17}
\]
This is a further necessary numerical constraint at each scale, not an upper bound on that crossover and not a replacement for MC15--MC16's growth obstruction.

The distinction between homogeneous and localized fields remains material. Information about the critical zero-field free source, or about a finite or wider Gaussian external field, does not by itself identify \(V_R(s)\) in HVB2. On a fixed graph GHS permits covariances to decrease when additional nonnegative external field is supplied. Neither the critical zero-field free-domain variance-retention theorem nor a pointwise magnetization sandwich quantifies the remaining covariance after a spatially extended field change. The proof here supplies no such quantitative field-localization rate, and uses no covariance monotonicity under adding couplings.

In particular the paid upper estimate \(V_R(s)\le C_R\) is much weaker than HVB13's necessary contraction. The theorem identifies a concrete original homogeneous-field variance loss that a successful magnetic margin must pay. It is not a new equivalent sufficient condition for that margin, and even verifying this necessary loss alone would not prove the margin: the weighted source variance does not upper-bound the complete homogeneous response without further spatial information. No Binder floor, critical magnetic power upper bound, pure-power normalization, all-mesh field law or conformal theorem follows.

## 6. Exact sources, read scope and formation

The following are the actual complete repository bodies read for this investigation or, where indicated, retained earlier complete reads. Reading an existing review is source intake and supplies no new review vote. P336 and P339 denote the equal-status unit directories with those suffixes; own paths lie under the unit directory named in the fixed checkpoint.

| Source and path | Actual Git blob | Bytes / LF | SHA256 | Actual use |
|---|---|---:|---|---|
| Own RFM, work/critical-radial-positive-field-comparison.md | 0a27556c21b770da6955d9be7c88f814bde63bf7 | 24624 / 367 | af5e38d53273bc5af7ab59de3fac7fc5655d14b99c4d61780ac35531c81f30a6 | Complete corrected v2, including all proofs and limits; comparison context only |
| Own RFM review, work/review-critical-radial-positive-field-comparison.md | 4d0660e5ac8994b8ef6cef478d889a53a7174041 | 27876 / 259 | b5b12a290008fb7c57ba111765bb7b5607bf6b509a0219f1c606d2f6eabdc7d0 | Complete review and the actual one-sentence v1 correction history |
| Own MGB, work/scalar-magnetic-envelope-with-uniform-response.md | 9e1052ee6bc9017dd681b7db35f85f705d8caab0 | 36854 / 600 | cd33e44cd82542616700c75e53099da74e573e15832f180248a274e3e045780b | Complete canonical; its scalar nonimplication boundary |
| Own MGB review, work/review-scalar-magnetic-envelope-with-uniform-response.md | b1da1584e4559951e1be8ee9deb8f3a06f8e5401 | 36285 / 378 | a66462dddfd3b58df7a2b96a0d7e82cc89ce83c9ea0838dc789a37f798198648 | Complete review and binding history |
| P336 MC, work/batch16-magnetic-crossover-boundary.md | 745d0d18dea06c02dfcb33f90e86835889c09a81 | 31130 / 466 | dd80873419d373b647ff45be5b98b74cb40cb87406c5a330d121484ceba32cc3 | Complete later main, all MC1--MC38; necessary crossover and overlap check |
| P336 MC review, msg/batch16-review-magnetic-crossover.md | f4afd185c62bfb75db1f7377121010936bf36b1c | 34801 / 329 | d4bb621547fbee740e494e796de4bd129e48ff2cc3c3d9b4e7be651a3ecb3fa0 | Complete direct review and its source-version limitations |
| P336 MR, work/batch15-spatial-magnetic-response.md | 656b67288e43c8fc86d6941276f735e669c8e25b | 24531 / 398 | 0325b79f5b61f358f6d1fdab30d575b72dff853bc34b4a6fc194c36474a3cb16 | Retained complete earlier read; original source, state, field convention and magnetic interface |
| P336 LC, work/batch15-relative-deficit-capture.md | 6ab7dd5a4b84df8275e6c5e7d1bee2a661c3b7f6 | 24714 / 398 | fdb09bd0a7a06ede11d68f9fa9bda056f25f0064c1fc0b350b9ad4c7521c87b1 | Retained complete earlier read; prior Jensen/Binder implication |
| P339 MA, work/magnetic-amplitude.md | c65abcbe3b924c56fd3aaf15108b8d6e78120d76 | 20634 / 310 | 8aabf077b58a7b48e2003dfb01b94d0c00a9f7779fb6f3b918afc8b192c46d25 | Complete bounded overlap read; no thermal-current or forest result is a premise |

The four own RFM/MGB bodies were actually fetched, fully hashed and completely read by 10:32:46 UTC on 2026-10-09. The two MC bodies were fetched by their exact paths at 9b07d1c10d95e4a0024e4e2dcdd3ea360a0b965c and completely read by 10:38:45 UTC. The P339 MA body was fetched by its exact blob and read completely. P339 real-response, blob 11da5317724ca6acf22f66e39651bbfabae14733, was fetched and hashed (18411 B / 362 LF; SHA256 a253a6fcedd029ec83259942d397feaa53fd5584b2ce21432f3b19465586b0b8), but only keyword-selected navigation passages were read; it is not an additional adopted proof. No complete reread of every ancestor or of the RP/GW proofs behind RFM is claimed.

RFM's historical v1 was fully reconstructed in memory by reversing its review's unique literal sentence replacement, obtaining 24557 B / 367 LF, Git digest 99c886fb8794874d8fdcf9cf094a01f1518db746 and SHA256 9d48d03aaf49396639db3e95ca05a2de0c1a8827a9e5865ca1122c0720bb1787. It was not freshly fetched. The correction distinguishes finite-volume constants from the subsequent thermodynamic relative estimate. No v1 claim of pre-exhaustion relative convergence is adopted. MGB's preserved weaker author draft remains its disclosed history, not a proof premise here.

Primary checks use J. L. Lebowitz, [GHS and other Inequalities](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf), CMP 35 (1974), 87--92: the actual PDF text of Section 1, LF0--61, was read for the ferromagnetic pair, nonnegative-field GKS/GHS scope. Some displayed formulas are damaged by OCR; no visual formula audit or reconstruction of the entire classical proof is claimed. The finite inequalities themselves are the established inputs already used in the completely read MR/RFM/MC sources. The fresh explicit-v4 HTML request for Camia--Garban--Newman was unsuccessful and is not a source read.

For the critical state, Aizenman--Duminil-Copin--Sidoravicius, [Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://www.unige.ch/~duminil/publi/Ising3d.pdf), author version 20 February 2014, was freshly read in PDF-text ranges LF0--179, 337--470 and 1870--1935: model/field convention, the nearest-neighbor application of Corollaries 1.4--1.5, and the complete Appendix B proposition/proof connecting zero plus magnetization to uniqueness. Longer selected earlier reads are retained, but no complete new audit of the 33-page proof is claimed. Its physical field is multiplied by \(\beta_c\); the present dimensionless field absorbs that fixed factor. Ordinary positive-field uniqueness remains the classical input already retained by MR/RFM.

The classical GKS/GHS inequalities, finite fluctuation differentiation, cyclic Cauchy--Schwarz bound and Riccati comparison are not claimed as new general methods or as an exhaustive priority result. The present composition keeps their exact squared-weight coefficient, performs the fixed-source periodic passage to the prescribed original state, and states the resulting necessary homogeneous-field variance and amplitude budgets at the actual Gaussian matching scale. No inspected complete MR, LC, RFM, MGB, MC or MA text states that whole displayed budget. This is a bounded overlap observation only; GitHub keyword search even returned no hits for words known to occur in the read sources, so its empty results are not evidence of absence.

Root selected this separate magnetic task, supplied exact current-source identities and the late MC lead, and commented on the thermodynamic and field-localization scope after the displayed mechanism was proposed. The author derived and wrote the finite overlap, Riccati, integrated-variance and Gaussian-profile arguments. Root's coordination or author-side checking does not supply an independent review vote. No contribution to the simultaneous double-current set-flux construction is claimed or used.

No numerical quadrature, graph enumeration, simulation, parameter scan, symbolic mathematical checker or old-checker rerun was performed. Text retrieval, navigation, preservation and cryptographic identity are the only program operations. All repository sources remained read-only; AGENTS2 was not read. This complete candidate and an independent whole-body backup are held in memory. It needs a separate complete nonauthor review before adoption; the original non-Gaussian conformal-limit goal remains OPEN. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 77f7d177208ba5705078fabdfbebabada57256c0 and fully read back at 2026-10-09 10:51:16 UTC. Its separately actual complete raw-review prefix is 9ce882bb3f30339bc405c9f9ff4e0687604cec3c, 29280 B /333 literal LF, SHA-256 855b6f45ff65f9744a4fdf1f3f6cfa171bbbd5ea5a8edde7824d3fe0d004c6d6, read back at 2026-10-09 11:09:04 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
