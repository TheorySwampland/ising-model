# Complete nonauthor review of finite-strength deletion energy

Review date: 2026-10-08 UTC. Unit: Ising 3.3.5, batch 22. Reviewer: source_audit22 (/root/source_audit22). Author of the reviewed manuscript: root.

**Verdict: PASS for FD1–FD25 and the accompanying unnumbered arguments, in their stated finite-model, original-law, all-real-scale, and conditional same-SQ scopes. No substantive mathematical, normalization, or limit-passage correction is required.**

The accepted main conclusion is
\[
0\le \frac{P_G(R,t)-P_{\rm lin}(R,t)}{V_R}
 \le t^3J_3(R)+2t^4
 \qquad(R\ge1,\ t\ge0),
\]
for the original full Gaussian source and the actual complete Ising-plus-Gaussian observation. This is an upper bound. It does not extend PE's matching lower approximation or explicit cubic estimator to arbitrary strength schedules, and it supplies no positive non-Gaussian amplitude.

## 1. Exact reviewed version and independence

The complete reviewed [manuscript](finite-strength-deletion-energy.md) has:

| Identity | Value |
|---|---|
| UTF-8 bytes | 16779 |
| Literal LF | 273 |
| Git blob | 8f3f6ab6b46b35a64af11e5e6fbd081345caed0f |
| SHA-256 | edcbd10879e669e1113897d7c43952dd7c10571640b96983a50cfb8d168b2f6a |

All numbered displays FD1–FD25, the additional unnumbered repeated-label switching formula, every proof paragraph, the full-observation passage, and the final source/failed-route discussion were read. The first read was of the preceding 16514-byte /266-LF draft, blob 6a3ed48590c3d8f9abb4178ce0a66a62bd0b3149, SHA-256 8267163131bcb1f6bb7fbfd641a4a7248a30b64942758dd9f55b9a5e60ac5478. Before this freeze the author independently replaced an imprecise source-description phrase by the explicit two-current/four-physical-mark formula. The complete resulting 273-LF version was read again. This review certifies the latter exact body.

This is a nonauthor, nonblind review. Before the manuscript was written, I received the earlier candidate outline while performing a read-only peer-source audit. I reported selected overlap and attribution findings; I did not derive, write, or revise the manuscript, supply its exact-variance cancellation, or author an additional proof. The stronger exact-variance result was communicated as part of the assignment to review the already written manuscript. The author's checks are not counted as independent review, and my earlier source intake is not a prior proof-review vote.

## 2. Full direct-input readings and their boundaries

The following complete bodies were freshly read for this review. Each of their exact identities matches the published own-unit manifest at commit a6b635ee3226ae73f2ccac7c27933a2dcabcc96a, own tree 7a6898ed5d1f33028991edd728a75d9de154ebdc.

| Input | Complete reading | Git blob |
|---|---:|---|
| [NW main](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md) | 21437 B /388 LF | 97a40fe3eafd90e7bdf95ca4692b9f19eacfc132 |
| [NW review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-review.md) | 13614 B /273 LF | ae47ff5ea0ce2ed752f1e1f478031f26c3db62ed |
| [DE main](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-response.md) | 28592 B /371 LF | 17865c6a8961b1b8f948e45893af0626473bb3e1 |
| [DE review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-review.md) | 19987 B /284 LF | c122309bbd558bd0f0f116463b769df2bbc09e92 |
| [PE main](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/posterior-cubic-energy.md) | 18837 B /283 LF | 1839577089baefe3086f2005038ed7e530201b0d |

The corresponding SHA-256 values, in the same order, are:

- NW main: 70db3638d6a06e1d295a67361f0f2c91f6188d0be76ea154b1253d7961681ee3.
- NW review: a710f792e4d997e56893ede0f670362042dc50cf35a128d68046ca42c1010b47.
- DE main: 099df2dbaad112645f2d77241e62549d94b2bcb86e8cd36581e4dff6c72c6070.
- DE review: 80252dd018700ba7337de03ae442516fe8f04165716896d259a6dd4651eea6d3.
- PE main: 327ba2be1cfd1c3f543f8d360ac82964cd24a9373e518a310b428f5df8c2bd55.

The adopted finite interfaces are NW's actual mixture ratio and conditional-variance identity, its original current law and repeated-inclusive second identity, and DE's third identity and fourth-square bound. DE's all-real Gaussian maximum and finite normalization are also used. PE is read to compare the precise strength and conclusion scopes; its high-Hermite machinery is not needed to prove FD1.

The historical independent reviews were checked against the actual arguments and definitions, not treated as substitutes for the new proof. I did not freshly read PE's review, the NW/DE input JSONs or old checker bodies, all current/CL/NL/TE/ID/FE ancestors, or their primary literature. Their earlier reading claims remain those authors' records. The standard finite fourth-order sign is used in its explicit displayed form; no higher-Ursell sign or unproved general coupling-monotonicity assertion is imported.

## 3. Finite law, matrices, and the quadratic statistic

FD2–FD7 retain the original finite graph marginal on the observation set. The alternative law has the genuine induced free Ising signal on the complement and zero signal at deleted observed coordinates. Consequently its covariance is exactly \(I+t(A-B_C)\). The original source and its variance are unchanged, and the likelihood direction is alternative relative to original.

Domain comparison supplies entrywise \(B_C\ge0\), not \(B_C\succeq0\). Symmetry of \(B_C\) and \(A\succeq0\) suffice for
\[
T_C=\|B_CA^{1/2}\|_{\rm HS}^2,\qquad
S_C=\|A^{1/2}B_CA^{1/2}\|_{\rm HS}^2.
\]
The bounds \(T_C\le\rho\Gamma_C\) and \(S_C\le\rho^2\Gamma_C\) are therefore valid even if the deletion difference has negative eigenvalues. No commutation of \(A\) and \(B_C\) is assumed.

For \(Q_C(y)=y^{\mathsf T}B_Cy\), centering of both output laws gives
\[
E_PQ_C-E_{P_C^0}Q_C
 =\operatorname{Tr}\!\left(B_C\,tB_C\right)=t\Gamma_C.
\]
The covariance used in the variance of this statistic is the original \(I+tA\). Expanding its fourth moment and subtracting its mean square leaves
\[
2\operatorname{Tr}\!\left(B_C(I+tA)B_C(I+tA)\right)
+t^2\sum_{i,j,k,l}(B_C)_{ij}(B_C)_{kl}
 \kappa_4(s_i,s_j,s_k,s_l).
\]
Cyclic trace invariance makes the first term
\(2(\Gamma_C+2tT_C+t^2S_C)\); neither matrix needs to commute.

Each weighted fourth cumulant has the nonpositive finite zero-field sign. Every coefficient multiplying it is nonnegative entrywise. This is the exact sign needed in FD10. A general positive-semidefinite quadratic test can have negative entries and would not permit this argument; the manuscript explicitly avoids that enlargement.

The displayed two-current formula for the fourth cumulant has the correct factor two and physical-mark convention. For coincident labels the source parity changes by symmetric difference while the connection event keeps its marked vertex. In particular \(i=k\) gives a trivial self-connection, and \(i=j=k=l\) yields the single-spin cumulant \(-2\). Channels with zero source partition have the stated undivided zero interpretation. Thus the proof does not silently discard the repeated indices in its tensor contraction.

Cauchy–Schwarz is taken in \(L^2(P_t)\), using \(E_P(D-1)=0\). The squared mean shift is \(t^2\Gamma_C^2\), so division by the variance bound gives exactly FD8. Finite positive Gaussian-mixture densities and bounded signal vectors give all needed fixed-time integrability. When \(B_C\ne0\), the quadratic is nonconstant on a law with positive density everywhere, hence its variance is positive. When \(\Gamma_C=0\), \(B_C=0\) and \(T_C=S_C=0\); the stated zero lower bound is valid without asserting that all higher output differences vanish. Zero time and zero rates are also covered.

## 4. The global lower remainder and exponential weighting

The step from FD8 to FD12 is an inequality for every finite \(t\), not an expansion:
\[
\frac{\Gamma^2}{\Gamma+d}-(\Gamma-d)
=\frac{d^2}{\Gamma+d}\ge0,\qquad
d=2tT+t^2S\ge0.
\]
Multiplying by \(t^2/2\) gives the exact coefficients
\[
\Xi_C(t)-1\ge
\tfrac12t^2\Gamma_C-t^3T_C-\tfrac12t^4S_C.
\]
In particular the negative cubic coefficient matches DE11, while the remainder is now controlled from below uniformly in the number of observations and total rate, through the stated matrix quantities.

The passage to FD16 handles signs correctly. The positive term uses
\(e^{-tm}\Gamma\ge(1-tm)\Gamma\); the negative terms use
\(-e^{-tm}T\ge-T\) and \(-e^{-tm}S\ge-S\). Therefore
\[
e^{-tm}(\Xi-1)\ge
\tfrac12t^2\Gamma-\tfrac12t^3m\Gamma-t^3T-\tfrac12t^4S.
\]
No product of a signed polynomial by the lower exponential bound is used. A negative right side is harmless. Averaging is in the original independent current experiment, with its original endpoint weights and variance normalizer.

## 5. Moment identities, resolvent remainder, and exact cancellation

For \(X=Y\), DE5–DE7 give precisely
\[
Em=a_1,\quad E(m^2+\Gamma)=2a_2,\quad
E(m^3+3m\Gamma+6T)=6a_3+6J_3,\quad
J_3\le\tfrac23a_3.
\]
The definition \(J_3=\mathcal U_3/(6V)\) has the correct six and includes every ordered repeated triple. There is no exchange of a square of a mean with a mean of a square.

The exact resolvent identity is
\[
t(I+tA)^{-1}=tI-t^2A+t^3A^2(I+tA)^{-1}.
\]
Since \(A\) commutes with its own resolvent and has spectrum in \([0,\rho]\), the lower bound in FD17 follows. The scalar upper Taylor polynomial for \(1-e^{-u}\) is valid for every \(u\ge0\).

Substitution gives FD18 with the coefficients checked term by term. The relevant terms occur in both the occupation-minus-linear upper estimate and the likelihood-cost lower estimate:

| Term | Occupation-minus-linear upper estimate | Likelihood-cost lower estimate |
|---|---:|---:|
| \(t^2E\Gamma\) | \(+1/2\) | \(+1/2\) |
| \(t^3E(m\Gamma)\) | \(-1/2\) | \(-1/2\) |
| \(t^3ET\) | \(-1\) | \(-1\) |

FD13 subtracts the second column's likelihood cost from the first bound. All three terms cancel. The likelihood remainder changes sign and leaves \(+t^4ES/2\); the linear-resolvent remainder is \(+t^4\rho a_3/(1+t\rho)\). These are exactly FD19. There is no dropped positive term or reversal of an upper/lower comparison.

The operator argument for \(a_r\le\rho^r\) is valid on the full finite graph after extending rates by zero. With \(z=G^{1/2}w\) and \(K=G^{1/2}D_qG^{1/2}\), the numerator is \(z^{\mathsf T}K^rz\), \(V=\|z\|^2\), and \(K\) has the same nonzero spectrum as the observation matrix. Consequently
\[
E\Gamma\le2a_2\le2\rho^2,\qquad
ES\le\rho^2E\Gamma\le2\rho^4.
\]
Together with \(\rho a_3\le\rho^4\), this proves FD21 with
\(\rho^4(1+(1+t\rho)^{-1})\le2\rho^4\). The factor is \(\rho^4\), not \(\rho^3\). If \(\rho=0\), the diagonal entries of \(A\) force every effective rate to vanish.

## 6. All real scales and the actual complete observation

The Gaussian convolution maximum has an all-real-scale proof already present in DE20. Translation-invariant \(G\) has a positive covariance spectral measure, and the lattice Gaussian has a nonnegative Fourier transform. Their product gives a positive-definite convolution with maximum at the origin. The original \(\lambda_R\) is positive and finite at each fixed \(R\), since \(1\le\lambda_R\le\sum w_R<\infty\).

For each actual finite free subgraph and finite observation set, the Schur calculation with \(v_i=\sqrt{w_R(i)}\) is
\[
(Av)_i
=\sqrt{w_R(i)}\,\lambda_R^{-1}
 \sum_{j\in I}G_H(i,j)w_R(j)
\le\sqrt{w_R(i)}.
\]
It uses \(G_H\le G\) entrywise and preserves the infinite-state normalizer, including when the finite graph has fixed holes. Thus \(\rho\le1\) uniformly in those finite restrictions, without SQ or a small trace bound.

I checked both limit stages separately.

First fix \(R,t,I\) and exhaust the original lattice by free boxes. The deterministic bound \(|X_H|\le W_R:=\sum w_R\) and its summable tail reduce target moments to finite spin marginals. This gives convergence of \(V_H\), \(F_H\), and each fixed-index fourth cumulant. It does not require cumulant monotonicity. For the posterior energy, let \(p_H(y)\) be the output density and \(n_H(y)\) its \(X_H\)-weighted numerator. Both converge pointwise by the same source truncation, while
\[
|n_H(y)|\le W_Rp_H(y),\qquad
n_H(y)^2/p_H(y)\le W_R^2p_H(y).
\]
The finitely many observation signal values provide a common integrable Gaussian times exponential-linear upper envelope for \(p_H\). The limiting density is positive. Dominated convergence therefore passes the full nonlinear predictor energy. The finite linear energy is continuous in \(A_H,f_H\), since \(I+tA_H\) is uniformly invertible. The finite \(J_{3,I}\) sum also converges. This proves the fixed-window infinite-spin inequality.

Next fix the same \(R,t\) and use one product-noise realization for all countably many sites. Conditional expectations over increasing observation sigma-fields converge in \(L^2\); projections onto the increasing closed linear spans converge in \(L^2\) as well. Their energies consequently converge separately. Monotonicity of their difference is neither assumed nor needed. The nonnegative fourth-square sums increase to the full \(J_3(R)\), and the uniform finite bound \(J_{3,I}\le2/3\) passes. Taking these limits in the already uniform inequality proves FD1 for the actual full record.

The fixed-\(R\) constants in the first passage may depend on \(R,t,I\). This does not weaken the final all-real inequality because the finite bound itself has the same constant two for every such choice. No scale derivative or Taylor remainder is interchanged with a volume/observation limit. The main proof has eliminated the deleted likelihood and current geometry before these passages; it does not require constructing a new infinite-dimensional likelihood ratio.

The optional finite-window deleted-set formulation is also consistent. A fixed finite deletion passes by the same mixture argument. If one additionally adopts DE §6's existing complete-current passage, fixed-\(R\) summability controls the separately occurring rate sums for averaging. This is an inherited optional formulation, not an unstated premise of FD1 and not a claim of a new unrestricted full-record density theorem.

## 7. Strength schedules, PE comparison, and scope

Division by \(t_R^3>0\) gives FD24 with error \(2t_R\). On the already specified SQ list, the retained \(J_3(R)\le C\delta_R^{2/3}\) and the explicit hypothesis \(\delta_R\to0\) yield FD25 for every prescribed positive \(t_R\downarrow0\). No comparison of rates with \(\log R\) is used. No existence of such a deficit-collapse branch is claimed.

PE's actual result has a different conclusion: on its specified SQ window \(0<t\le a/(3\sqrt{1+\log R})\), it bounds the absolute energy error and the actual cubic-estimator error by
\(C\{t\sqrt{1+\log R}\,J_3+t^2(1+\log R)^2\}\) after cubic normalization. Its vanishing-error consequence uses \(t(1+\log R)\to0\). FD removes this restriction only for its one-sided upper comparison. It does not prove
\((P_G-P_{\rm lin})/(t^3V)=J_3+o(1)\) or an accurate cubic estimator on every vanishing schedule. The manuscript states this distinction correctly.

The new \(\Xi-1\) estimate is a lower bound, used to subtract a positive cost. It cannot be read as a fixed-positive-time upper likelihood budget from small \(E\Gamma\). FD supplies neither a positive lower bound for \(J_3\), a native component capacity or information floor, a Binder floor, nor the fixed pure-power/full-mesh/Möbius conjunction. These limitations are preserved without retracting any earlier result in its own scope.

## 8. Attribution, closed attempts, and execution

Before this review, my pinned peer intake completely read the two relevant 3.3.2 main texts:

| Related peer manuscript at a6b635ee3226ae73f2ccac7c27933a2dcabcc96a | Git blob | Bytes / LF |
|---|---|---:|
| work/quartic-actual-deletion-likelihood-coefficient.md | 27cd180dd4a2bb95f39571e3319a020af634d08c | 20613 /223 |
| work/two-coordinate-actual-output-deletion-bound.md | 74b5214e97726a03648b9afa47e15d59f4473662 | 15956 /187 |

QL already gives the same negative cubic coefficient and a fixed-finite quartic expansion, explicitly without a uniform positive-time remainder. TO gives an actual-output upper bound for at most two observed coordinates. Their linked reviews were not freshly read in that intake or this review. Neither result supplies FD's lower-cost cancellation, and neither is used as a premise of the new finite proof. The broader occupation-to-Dirichlet source screen was likewise a source intake, not proof authorship. This is a comparison with texts actually read, not a repository-wide or literature-wide priority assertion.

The manuscript correctly distinguishes its productive refinement from two closed shortcuts. Replacing the exact quadratic variance by only \((1+t\rho)^2\Gamma\) loses the exact \(T_C\) coefficient. Reusing DE11 as a uniform remainder would be invalid. Retaining the actual variance and using the global rational inequality avoids both problems. No unproved signed quadratic optimization is included.

**Mathematical programs executed for this review: zero.** No old checker was imported, replayed, or used as new evidence; no numerical Gaussian integration, simulation, or fitted exponent was performed. The review is analytic. Python through uv was used only to snapshot exact bytes, count LF, compute SHA-256/Git-blob identities, and compare the published antecedents with the already fetched manifest. Those are integrity checks, not additional mathematical tests.

The complete analytic result was reported to root before freezing this review; no required correction was found. Only this review file and scratch files named batch22-audit-* were written. The author manuscript, navigation, root guides, and all other units were not edited. No remote mutation, Forum post, or person-directed message was performed. The original research target remains open.

