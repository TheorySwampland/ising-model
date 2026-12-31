# Late fixed-checkpoint audit: odd-source total-current mixing

Date: 2026-10-06. Reviewer: source branch of the independent 3.3.2 unit.

## 1. Verdict, checkpoint, and reading depth

The new finite comparison and its actual critical application are accepted. They close the previously missing qualitative exterior comparison for each arbitrary fixed odd number of remote sources. In particular, the individual normalized rooted covariance now tends to zero in that fixed-source geometry. It must no longer be listed as an unresolved qualitative fixed-source gap.

The audited checkpoint is exactly 24a0185f8b342206a27ef52c0f932224f965604f in TheorySwampland/ising-model. No later checkpoint was inspected. Both new files were read completely, including the marked-partition addition, the individual covariance consequence, and the two-terminal diagnostic:

| File in the equal-status 3.3.3 unit | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| work/odd-source-total-current-mixing.md | 22182 | d70cd8ba867c3f3d3dfe48806d13d7bb811eb8d4 | 5a104281b49128123dadf5cd230ae96f5a27a9b92dfcad7b31d4bae1fc9765b1 |
| work/review-odd-source-total-current-mixing.md | 22941 | e6554c41af2a6ae6960b533c76a623b5f9b17c37 | 7a3b35513dd9d917bab52878e3637cc4ebfc160444c4000568c1fc3aadc96465 |

Complete byte-identical copies are retained in batch12-source-late-odd-input. Their Git blob hashes were recomputed from the Git header and exact UTF-8 bytes, not inferred from filenames.

Three direct dependencies were also pinned to this checkpoint. Their already retained copies were checked to have the identical Git blobs. The entire adaptive-spectral-regularity.md was reread; source-multiplicity-response.md was reread through all of Sections 1–4, including the complete root-excluding proof, its infinite-volume passage, and (17e); annealed-domain-mixing.md was reread in Section 3 and Section 4c. The earlier three-port conclusion is also explicitly identified in the reread opening of source-multiplicity-response.md. The contextual construction in two-point-and-augmentation-obstruction.md was not freshly recertified here and is not an input to the new theorem.

The primary reading was expanded beyond a theorem lookup. [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Sections 2.1–2.2, the backbone definitions and chain-rule statements in Section 4.2, and the complete Section 5 were read. [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), the infinite-current passage in Section 3.2, the regular-scale definition and complete Theorem 5.12 proof, the dimensional discussion of Theorem 6.4, Proposition 6.6 and its complete proof, and Proposition A.3 with its complete proof were read. The earlier spectral, infrared, MMS, and critical-continuity inputs retain their existing audits; this note does not claim a fresh rereading of every paper behind those inputs.

No checker, graph enumeration, or numerical experiment was run. No other unit or frozen proof was edited. The machine-readable provenance and exact hashes are in batch12-source-late-odd-inputs.json.

## 2. The finite mixture and its inverse normalization

Use a finite connected positive-coupling zero-field ferromagnet. Write \(Z_A\) for its complete current partition with source set \(A\), \(f_x=Z_{\{x\}\cup P}/Z_0\), and \(h_p=Z_{P\setminus\{p\}}/Z_0\). Here \(P\) is an odd set of \(k\) distinct ports and neither root belongs to \(P\).

For each \(p\), switching at fixed integer total current gives the unnormalized identity

\[
Z_{xp}Z_{P\setminus\{p\}}E_{\gamma_{x,p}}F
=Z_0Z_{\{x\}\cup P}E_{\nu_x}
\left[F\,1_{\{x\leftrightarrow p\}}\right].
\tag{LO1}
\]

Its compatibility condition is exactly \(x\leftrightarrow p\): replacing the total source set by its symmetric difference with \(\{x,p\}\) preserves even source parity in every component precisely when the two points belong to the same component. The pair-sourced current on the left forces that connection. Thus the formula applies to arbitrary bounded functions of all integer total counts.

Let \(S_x=\sum_pG_{xp}h_p\) and \(a_{x,p}=G_{xp}h_p/S_x\). Summing (LO1) proves

\[
S_x=f_x\Omega_x,\qquad
\lambda_x=\sum_pa_{x,p}\gamma_{x,p},\qquad
\frac{d\lambda_x}{d\nu_x}=\frac{K_x}{\Omega_x}.
\tag{LO2}
\]

This is a multiplicity-biased law. Replacing it by the original law would be an error, even though \(1\le K_x,\Omega_x\le k\).

For a common window \(W\) containing both roots and no port, retain every edge not wholly contained in \(W\). First entry into \(W\) gives the deterministic equality

\[
\widehat K_W=K_x+M_W^x.
\tag{LO3}
\]

In particular \(h_W=1/\max(1,\widehat K_W)\) is common to both exterior laws and lies in \([1/k,1]\). For any exterior event \(F\),

\[
\Omega_x\lambda_x^{\rm ext}(h_W1_F)
=\nu_x^{\rm ext}(F)
-E_{\nu_x}\left[\frac{M_W^x}{\widehat K_W}1_F\right].
\tag{LO4}
\]

The discarded term is a positive measure of total mass
\(e_x=E(M_W^x/\widehat K_W)\). Its mass need not be estimated through an absolute error divided by a small spin correlation. Normalizing the retained measure gives a probability \(\widehat\nu_x\) such that

\[
\nu_x^{\rm ext}=(1-e_x)\widehat\nu_x+e_x\rho_x,\qquad
\operatorname{TV}(\nu_x^{\rm ext},\widehat\nu_x)\le e_x.
\tag{LO5}
\]

Here \(1-e_x\ge1/k\). The positive-mixture decomposition explains why no additional factor \(1/(1-e_x)\) appears in the error.

The common-tilt estimate has the factor \(k\), with the convention \(\operatorname{TV}=\sup_F|P(F)-Q(F)|\). For general \(m\le h\le M\), put \(q=Q(h1_F)/Q(h)\). The difference of normalized probabilities is

\[
\frac{(P-Q)\{h(1_F-q)\}}{P(h)}.
\]

The test function in braces has oscillation at most \(M\); because \(P-Q\) has mass zero, its integral has absolute value at most \(M\operatorname{TV}(P,Q)\). Division by \(P(h)\ge m\) proves the required factor \(M/m\), without a factor two.

## 3. Exterior TV, multiplicity, spin ratios, and marks

For each fixed \(p\), adding an independent \(\mu_{P\setminus\{p\}}\) current is one common Markov kernel for the two pair-current input laws. It contracts exterior TV. This auxiliary current may have many sources with arbitrary mutual geometry; it is not placed under the hypotheses of a one-near/one-far mixing theorem.

Consequently, with
\[
D_W=\operatorname{TV}(a_u,a_v)+
\sum_pa_{u,p}\epsilon_p(W),
\]
the mixture discrepancy is at most \(D_W\). Applying (LO5) and the common tilt gives
\[
\operatorname{TV}(\nu_u^{\rm ext},\nu_v^{\rm ext})
\le e_u+e_v+kD_W.
\tag{LO6}
\]

The normalization identity
\(\lambda_x^{\rm ext}(h_W)=(1-e_x)/\Omega_x\), and
\(\operatorname{osc}(h_W)\le1-1/k\), give
\[
|\Omega_u-\Omega_v|
\le(1-1/k)\Omega_u\Omega_vD_W+\Omega_ve_u+\Omega_ue_v
\le k(k-1)D_W+k(e_u+e_v).
\tag{LO7}
\]

Every coefficient in author (15)–(16) is therefore correct. For \(k=1\), \(K=\Omega=1\) and the nonroot errors vanish.

If \(|G_{vp}/G_{up}-1|\le\eta<1\), then \(S_v/S_u\) is the \(a_u\)-weighted average of these ratios. Also
\[
\operatorname{TV}(a_u,a_v)\le\eta/(1-\eta),\qquad
f_v/f_u=(S_v/S_u)(\Omega_u/\Omega_v).
\tag{LO8}
\]

This proves the stated spin-ratio bound with its correct orientation. Small \(h_p\), \(S_x\), or \(f_x\) cause no additional denominator loss.

The marked partition uses the formal marks \(P\cup\{\star\}\), with \(\star\) representing the selected root. On \(M_W^x=0\), its value is the common function of exterior counts obtained by wiring \(W\). The failure probability is at most \(\beta_x=\nu_x(M_W^x>0)\). Applying this same map to both exterior laws and retaining the exterior counts as the first coordinate proves
\[
\operatorname{TV}\!\left(
\mathcal L_{\nu_u}(N^{\rm ext},\mathcal R_u),
\mathcal L_{\nu_v}(N^{\rm ext},\mathcal R_v)\right)
\le2(\beta_u+\beta_v)+kD_W.
\tag{LO9}
\]

This is the full joint statement, not only a comparison of expectations of \(K\). It does not retain the unused near root as a second mark, or identify the separate colored currents. Adding a further current can change the marked connectivity and requires another argument.

## 4. Critical passage and the primary pair-mixing proof

### 4.1 The exact input and exterior convention

The applied primary result is Panis Theorem 2.4, equation (2.10), with \(s=t=1\), \(\beta=\beta_c\), a fixed inner box, and one common remote endpoint. Its exterior events concern the counts of a single current on edges whose two endpoints lie outside its outer box. It is an infinite-volume statement. Neither finite-volume-uniform mixing nor a growing number of pair currents is used.

Choose \(R\ge N+1\), where \(N\) is supplied for a tolerance. For nearest-neighbor edges, every edge not wholly inside \(\Lambda_R\) has both endpoints outside \(\Lambda_N\). A port outside \(\Lambda_R\) also satisfies the primary far-source condition. Thus the author's modulus \(\mathfrak m_n(R)\), including crossing edges, decreases to zero. Increasing \(R\) shrinks both the observed sigma algebra and the admissible far-endpoint range.

Before this input is applied, hold every source and the window fixed and take free-box limits. Restrict the finitely many marked components to specified finite vertex sets; their internal connectivity and zero crossing counts are finite-coordinate events. The no-infinite-path statement for each fixed-source two-current union at criticality lets these finite component records exhaust probability one. Passing the finite identities record by record, then using a monotone-class argument, establishes (LO1)–(LO4) as identities of full infinite-volume measures. Only afterward is an exterior-event supremum taken.

### 4.2 The concentration step is valid in dimension three

The relevant regular-scale properties are annular comparability, relative smoothness, a fixed-factor decrease of correlations across sufficiently separated regular scales, and a fixed-factor susceptibility increase. Panis numbers the last two as P4 and P3; ADC numbers them as P3 and P4.

For one pair current and one independent vacuum current, switching gives
\[
P^{xy,0}(x\leftrightarrow u)=a_{xy}(u).
\]
The normalized annular connection count in Panis (5.4) therefore has mean one. The required second-moment bound is \(1+C/L\), where \(L\) is the number of selected, sufficiently separated regular scales.

I checked both cases of the ADC Proposition 6.6 proof. Its two-visit estimate is dimension independent. In a notation that avoids the inconsistent endpoint letters in the printed Appendix A.3 intermediate displays, the needed bound is
\[
P^{xy,0}(x\leftrightarrow u,v)
\le\frac{G_{xu}G_{uv}G_{vy}+G_{xv}G_{vu}G_{uy}}{G_{xy}}.
\tag{LO10}
\]

One can check its underlying deletion argument directly. Under two vacuum currents, record the component of \(v\) avoiding the common root \(u\). Adding each of the pairs \(ux,uy\) multiplies the component-record mass by its respective deleted/full pair-correlation ratio \(r_1,r_2\in[0,1]\), with value zero when a removed endpoint is in the component. Adding both multiplies it by \(r_1r_2\). The inequality \(r_1r_2\ge r_1+r_2-1\), followed by taking complements and switching, gives (LO10). This fixes the endpoint bookkeeping without asserting general current association.

For separated selected scales \(r_i<r_j\), the first normalized term in (LO10) is at most \(1+C r_i/r_j\). The second is bounded by \(C\theta^{j-i}\), for some fixed \(\theta<1\), by iterating the fixed-factor decrease over the selected regular scales. Here \(i,j\) enumerate those selected scales. Sparse dyadic exponent labels must not be treated as consecutive regular-scale indices in the phrase following ADC (6.27). This ordinal estimate is sufficient: both error kernels are summable over \(j-i\).

For a single annulus, split into the two orders of \(G_{uy}\) and \(G_{vy}\). Annular comparability bounds the first short-range ratio in (LO10), and the ordered far-endpoint ratio is at most one. The remaining susceptibility sum is bounded by the annular normalization \(A_{xy}\), using the susceptibility-increase property and the MMS cone contained in \(\mathbb A_y\). This yields the diagonal \(CA_{xy}^2\) bound. Summing the diagonal and the summable off-diagonal errors yields \(C/L\). Independent products then give the stated fixed-number version; only one pair is needed here.

The abundance theorem was also reread in full. Its use requires \(M/2\ge m^\gamma\) with one fixed \(\gamma>2\), not merely an unspecified large fixed ratio \(M/m\). At criticality the correlation length is infinite. Thus after fixing \(m\), one may choose \(M\) to obtain arbitrarily large \(L\). No four-dimensional annular-decoupling estimate is imported.

### 4.3 The three-dimensional annular step and version corrections

The good event permits a supported subcurrent that is zero on the inner observation region and equals the total current on the outer observation region. Switching along it separates the two observed color pieces. Under the switched law, failure is bounded by an inner crossing for the far-source current and an outer crossing for the near-source current.

The inner bound is
\[
P^{uy}(F)\le C r^2/m+
\phi_{\beta_c}(\partial\Lambda_n\leftrightarrow\partial\Lambda_r).
\tag{LO11}
\]

The first term comes from the backbone first visit, the infrared bound, and \(u\in\mathbb A_y\); the residual current on the unexamined graph is vacuum. The second term follows by the vacuum-current/FK comparison and domain monotonicity. The exact backbone factorization uses odd/even edge weights on the explored set and the vacuum partition on its complement; it retains the complete integer counts.

For clarity, the sprinkling comparison can be verified without identifying a current with an FK configuration. Add independent Bernoulli edges of parameter \(1-e^{-\beta}\). For an open edge, summing over allowed even current counts gives \(\cosh\beta-e^{-\beta}=\sinh\beta\), exactly the same as the odd-count sum. For a closed edge the weight is \(e^{-\beta}\). Counting parity solutions on the open graph gives an FK weight times the event that every open component has even source parity. For a pair source this event is that its endpoints are connected. Thus increasing events of the current are bounded by their conditioned FK probabilities; equality of the original current-crossing probability with the FK-crossing probability is unnecessary.

The safe outer bound is
\[
P^{xu}(H)\le
\frac{\phi_{\beta_c}(\partial\Lambda_M\leftrightarrow\partial\Lambda_N)}
{a_M},\qquad
a_M=\min_{z,z'\in\Lambda_M}G_{\beta_c/2}(z,z')>0.
\tag{LO12}
\]

Both endpoints lie in \(\Lambda_M\), so using \(\Lambda_m\) in this minimum is not justified. For vacuum currents, the inner event is bounded by the FK crossing from \(n\) to \(m\), and the outer event by the crossing from \(M\) to \(N\).

The following readings of Panis v1 are required and agree with the peer review:

| Printed location | Reading used |
|---|---|
| (5.10) | The event on the left must contain the complement of the good event, matching the right side. |
| (5.23), (5.26) | The vacuum \(H,F\) labels are exchanged relative to their definitions; attach the bound to the corresponding inner or outer annulus. |
| (5.25) | Use current/FK domination, and the finite minimum over \(\Lambda_M\). |
| Choice following (5.30) | Choose sufficiently many regular scales to make \(C/\sqrt L\) small; for this literal \(C\), \(L\ge4C^2/\varepsilon^2\) suffices. |

The noncircular critical order is: fix \(r\) to make the fixed-inner-box FK crossing small; fix \(m\) large compared with \(r,n\) to make \(r^2/m\) and \(n/m\) small; choose \(M\) with enough regular scales; finally choose \(N\) to make the fixed-\(M\) outer crossings, including their fixed denominator \(a_M\), small. Absence of an infinite critical FK cluster permits the last step. It supplies no rate in \(N\).

### 4.4 Moving the near endpoint

In the resulting mixture approximation, take the inner event to be the whole space. For a common remote endpoint \(y\), the support \(\mathbb A_y\) of the intermediate mixture does not depend on \(x\). The factors \(G_{xy}^{-1}\) cancel inside each normalized annular weight. Annular relative smoothness then compares the \(x\)- and \(x'\)-weights with total error \(O(n/m)\). Their outer component laws are identical. This is exactly the route to (2.10), valid without requiring \(y\) to lie on a regular scale.

These checks establish the qualitative pair input used by the new proof. They do not produce a rate for \(\mathfrak m_n\), near-critical uniformity beyond the cited statement, or any finite-volume-uniform counterpart. ADC Theorem 6.4's quantitative bound and its \(d\ge4\) annular lemma are not used in dimension three.

## 5. The fixed-odd-source parameters and the old gap that is now closed

The root-excluding proof first switches a selected port to a boundary point \(z\). In the remaining sourced current, the component of \(z\) must contain a second source. Since it avoids the near root, that second source is another port. A second switch gives the product \(G_{zs}G_{zt}\) and the smaller spin partition, with the intermediate partition canceling exactly. Summing unordered pairs gives
\[
\beta_x\le C_\kappa R^2\binom{k}{2}(m-R)^{-\kappa}.
\tag{LO13}
\]

Every boundary point is outside the source set and the root lies strictly inside the window. No pair involving the near root is inserted into the remote bridge bound.

The adaptive proof supplies both its needed estimates for every fixed \(0<\kappa<1/3\). Its positive one-site and two-site transfer spectra give the adjustable additive gradient; integer log-convex interpolation between the established \(r^{-2}\) lower and \(r^{-1}\) upper bounds produces the relative exponent below \(1/3\). Its comparable-distance branch keeps both numerator distances, while its far-distance branch multiplies by the nearer-source correlation before bounding the gradient. The floor buffers and fixed auxiliary cutoff are respected. Thus its constants are uniform over all remote-port directions and mutual geometries.

For fixed \(n\), telescoping a bounded path between \(u,v\in\Lambda_n\) yields \(\eta\le C_{\kappa,n}m^{-\kappa}\). Therefore
\[
D_{\Lambda_R}\le\mathfrak m_n(R)+C_{\kappa,n}m^{-\kappa}
\]
for large \(m\). Combining this with (LO6)–(LO8) proves author (26). The dependence on \(k\) is explicit: the nonroot probability has a quadratic port factor, the inverse tilt contributes \(k\), and (LO7) has a quadratic coefficient of \(D\). With the other parameters fixed, the resulting combined bound can be taken polynomial, at most cubic, in \(k\). Nevertheless the stated limit fixes \(k\); no Taylor-list law is defined in that theorem.

Choosing \(R=\lfloor m^{\kappa/4}\rfloor\) makes the explicit window term \(O(m^{-\kappa/2})\), while \(\mathfrak m_n(R)\to0\). No assumption about the diameter of the port set or pairwise separation between its ports is required.

For the individual covariance, the separate exact identity is essential:
\[
\frac{\delta_u}{q_u}=\Omega_v-\Omega_u+\alpha_u,\qquad
q_u=G_{uv}\frac{f_v}{f_u}.
\tag{LO14}
\]

The just-proved multiplicity difference tends to zero. The earlier deterministic augmentation theorem controls \(\alpha_u\) by the same nonroot-window error and \((k-1)b_R\), where \(b_R\downarrow0\) at fixed roots. This proves author (28) in each direction. The unused near root in \(1_{\{u\leftrightarrow v\}}\) is not part of the single-root-sentinel partition; (LO14) correctly supplies the missing information. A finite-separation sign of \(\delta_u\) is not asserted.

## 6. The two-terminal diagnostic

The generic finite diagnostic (29) is correct. Let \(H_u,H_v\) be the complete outside-current sums in the sectors whose unique odd window terminal is respectively \(u,v\), and let \(C=Z_0(W)\). With \(\tau=G_{uv}(G[W])\),
\[
Z_{up}=C(H_u+\tau H_v),\qquad
Z_{vp}=C(\tau H_u+H_v).
\]

Equal root-to-port spin correlations give equal global source partitions. Since \(0<\tau<1\), this forces \(H_u=H_v>0\). The first law has sector masses \(1/(1+\tau),\tau/(1+\tau)\), and the second reverses them. Their conditional laws within each sector agree. Hence their exterior single-current TV is exactly \((1-\tau)/(1+\tau)\).

This proves that matching scalar pair data alone need not match exterior pair-current laws. Adding a common independent vacuum current contracts TV and need not preserve this exact value. The generic identity, not an unreviewed transfer of a thin finite graph to the infinite critical lattice, is what is adopted here.

## 7. Relationship to the frozen full-Taylor theorem TA1–TA44

The two results concern the same actual Ising state and use compatible switching normalizations. They have different strengths.

| Item | Late fixed-source theorem | Frozen TA theorem in this unit |
|---|---|---|
| Source law | A fixed odd set of distinct remote ports | Complete ordered odd/even Taylor lists, unbounded order, repetitions, and internal labels |
| Normalization | \(f_x\), the pair-mixture denominator \(S_x=f_x\Omega_x\), and the normalized inverse tilt | The actual odd marked normalizer \(H_x\), the even MGF \(M\), and exact coefficient cancellation before estimates |
| Law compared | All exterior integer total counts, jointly with the root-port partition | Specific full-mixture responses and individual normalized rooted covariances; no theorem comparing all exterior total-count laws |
| Colors | Only their sum is identified | The vacuum-color parity score is retained explicitly |
| Marks | The finite port set and one root sentinel | Occurrence counts, arbitrary real marks, and the centered radial mark with its absolute envelope |
| Even law | No even Taylor Palm law in the statement | The actual odd-to-even Palm weight and weighted positive local surplus response |
| Rate mechanism | Qualitative pair-current modulus plus explicit remote-source errors | Direct Gaussian-profile and augmentation bounds; no pair-mixing modulus is needed for the stated local observables |

For a deterministic three-port set, the earlier annealed proof already supplied the qualitative spin-channel conclusion. The new contribution is the arbitrary fixed odd source number and the full exterior total-current law, with its marked partition and individual normalized covariance consequences.

For repeated distant spin insertions, parity reduction proves the printed spin-ratio extension. It does not preserve an occurrence-count observable: two identical labels cancel from the source boundary but still contribute two occurrences when their site belongs to the marked component. The new paper explicitly confines its current statements to the surviving source set. TA keeps both the parity boundary and all occurrences.

The explicit polynomial dependence on \(k\) is useful and must not be described as an insurmountable source-count obstruction. It could be combined with appropriate Taylor moment budgets. But a complete Taylor application would still have to retain the list law, its root-dependent \(H_x\), near-source contributions, spatial tails, and marked moments before taking a limit. In particular,
\[
\operatorname{Cov}(K,I)
=E[\operatorname{Cov}(K,I\mid P)]
+\operatorname{Cov}(E[K\mid P],E[I\mid P]).
\]
An average of fixed-list covariances omits the second term. The frozen TA proof handles the whole mixture and its changed list weights under connection conditioning. The late theorem does not supply that identity automatically.

Nor does TV for the sum of two currents imply TV for their colored decomposition. It cannot be directly substituted for the vacuum-color covariance in TA9 or its even Palm version. Conversely, TA's bounded local response estimates do not imply the late theorem's full exterior-law comparison.

## 8. What remains after adopting this checkpoint

There is no longer a qualitative fixed-odd-source exterior-transport gap in the stated geometry. The remaining rate has the actual \(\mathfrak m_n(R)\) term; the covariance also retains \(b_R\). The bound \(\mathfrak m_n(R)\downarrow0\) supplies no bound on
\[
\int^\infty \mathfrak m_n(N^a)\,\frac{dN}{N}
\]
for any fixed \(a>0\), and no \(o(N^{-1})\) estimate needed by a direct first-order divided difference. Fixing the inner lattice box is not uniformity over a growing macroscopic source displacement. A weak derivative might instead be handled through summation by parts, but its needed signed cancellation is not furnished by this theorem.

Our separately audited BD estimate makes \(b_R\) explicit through two-point quantities. It does not, by itself, bound the distinct pair-current modulus \(\mathfrak m_n\) or the critical FK crossing probability used in the primary decoupling argument. Thus even that improvement does not turn the displayed late fixed-source modulus into a radial integrability theorem.

The remote ports may have arbitrarily large diameter, whereas a radial mark grows with that diameter. TV of the finite marked partition alone gives no unbounded radial-moment budget. TA supplies such budgets for the native Gaussian Taylor ensemble, but its absolute local bounds remain distinct from the signed radial primitive of the full even-surplus flow. Relative control after division by a potentially shrinking non-Gaussian defect also needs its own estimate.

Accordingly, the correct update is to credit the new actual-model qualitative theorem and retire its resolved fixed-source gap, while retaining first-order/radial integrability, fixed pure-power amplitude, full-sequence non-Gaussian field convergence, and the conformal/OS package as separate obligations. No failure of the original target is inferred.
