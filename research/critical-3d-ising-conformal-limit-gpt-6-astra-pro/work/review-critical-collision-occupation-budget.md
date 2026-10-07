# Independent review of the actual collision-occupation budget

Research date: 2026-10-08. Unit: Ising 3.3.1. Non-author reviewer: survey_early.

**Verdict: OC1–OC15, their source qualifications and all limit paragraphs pass unchanged. No mathematical correction is requested.** The complete frozen author manuscript has 12,855 bytes / 382 lines, SHA256 7c41d07541d86e864e59c92872ba75f2538e3f90132b910a8f10ebecf20f87d9, Git blob c63824888ac55f4063728e43da1e10a592d3295f. It was read in full and left unchanged.

The theorem concerns the actual critical free Ising model and its original same-profile two-current experiment. Its conclusions are a lower bound on conditional union-component occupation, a failure of an ordinary-bubble upper bound for that statistic in the specified ordered limit, and an upper ceiling on one product-seed lower certificate. It does not upper-bound the true fourth deficit or the ordinary-fold connector certificate. The author retains this distinction throughout.

## 1. Sources actually inspected

| Source | Exact identity | Reading and use |
|---|---|---|
| defect/work/current-localization.md | Commit 1739c5b956c9a7c87cc5c6dfc84eecf7c0145c9a; blob 6474e76899df1989d1ba200a30d3453a69f452e6; 12,496 bytes; SHA256 1be17bb95e4c65308afcbf2a59c63c1dbc598c7de6693fc2405253719c7bb243 | Complete canonical author read. It was independently fetched through the GitHub connector at that exact ref, cached and rehashed. Its arbitrary-label switch, two parity arguments, rooted GHS, independent source smearing and occupation normalization were reconstructed. |
| defect/msg/current-localization-proof-review.md | Same source snapshot; blob 7fbc47473928875929506fb7e84d22666efff111; 5,188 bytes; SHA256 429fc7104ce47f35abfd9616556785011f39f8a0ebe4bcfa06167d39f1a989bb | Complete materialized review read. It explicitly covers distinct marks; its approval was not extended by label to the later repeated-mark argument. |
| defect/msg/current-localization-proof.md | Same source snapshot; blob bae76e2705d06a5442bfe48e02b0bf8d2005960f; 2,197 bytes; SHA256 8b40b6cf596dad4ab20c4836e025e3c2dbe5ee0ab1253969fc103a2591eaec63 | Complete handoff read as scope and provenance, not substituted for the canonical proof. |
| Own work/ordinary-fold-mesoscopic-source-separation.md | Available at own publication 2031bf161d8620f4025ae10eba535b5b85d5a195; blob 7561d5417e1bf8fe1140139ada40ab6290694c3d; 13,754 bytes; SHA256 8dfb8091e30cbc05bdde1a392386517c14d1dee7418305b2feeb40c2d5ba1414 | MS4 and complete MS5–MS8 cube/variance argument reopened. The actual infrared and susceptibility-divergence inputs retain the source scopes already recorded in this published proof. The present reviewer authored MS; this is reuse of that established input, not a new independent certification of MS. |
| Own work/positive-source-clock-and-defect-adoption.md | Same own publication; blob 3571a9631fc76917a80bf74ad92fb48e89237c91; 12,381 bytes; SHA256 f7c44e4cdaa8b8fe6e3a6ad11da616aa42fbce76fe639607e67eda2a3e3dc0aa | PC1–PC3 and the complete source-comparison mechanism reopened. Only its unnormalized positive-source fourth-root comparison is needed. No weighted-clock theorem or current source-law transfer is imported. |

Here “defect/” denotes research/critical-3d-ising-conformal-limit-defect/. Full repository-relative paths and all bindings are in the adjacent JSON. All displayed local identities were recomputed. Only the canonical current-localization file was freshly fetched through the connector in this task; the other files were read from their exact materialized source snapshots.

The primary [Duminil-Copin–Lis–Qian paper](https://www.ihes.fr/~duminil/publi/2021XORII.pdf), Section 3.2, Lemma 3.3, printed page 17 (PDF page index 16), was reopened directly. Its source comparison requires the added source set \(A\) to lie in the target set. The needed use is \(A=az\subseteq\{a,z\}\), including \(a=z\). The canonical proof's preliminary display does not explicitly restate that condition, but its actual application satisfies it. The new manuscript states the condition correctly.

No whole new primary audit of GHS, DSS, infrared bounds or critical susceptibility divergence is claimed here. The source-monotonicity lemma and the needed finite same-graph mechanism were freshly inspected; the remaining historical inputs keep their previously qualified audits.

## 2. OC1–OC7: the actual law, repeated marks and every normalizer

At each fixed \(R\), the compact source has finite support. On all sufficiently large real scales it is nonzero on at least one lattice site. The nonnegative four-point kernel has diagonal value 2, so

\[
D_{n,R}\ge2\sum_x f_R(x)^4>0,\qquad
D_R\ge2\sum_x f_R(x)^4>0.
\]

This ensures positive conditioning probability without assuming a uniform lower bound for the normalized defect. The underlying containing free box is connected and has positive nearest-neighbor coupling, so the pair source partition functions occurring in OC2 are positive.

The source sampling mass is exactly

\[
\frac{f_R(a)f_R(b)f_R(c)f_R(d)
 G_n(a,b)G_n(c,d)}{V_{n,R}^2}.
\]

Its sum is one because the numerator factors into two complete ordered pair sums, each equal to \(V_{n,R}\). Thus it can be sampled by two independent source pairs, each with correlated endpoints. It is not four independent site probabilities. The current laws are independent conditional on their selected source sets.

The connectivity event retains all named physical sites even when repeated occurrences cancel modulo two from a current source set. This convention is essential for all four source sums and for the diagonal positivity just used.

For completeness, I checked the canonical arbitrary-label intermediate bound directly. On the event that \(a,b,c,d,z\) are connected, switching the pair \(bz\) changes the current source sets from \((ab,cd)\) to \((az,bcdz)\). This remains valid if \(b=z\), when the switched pair is empty. The first new current forces \(a\leftrightarrow z\), or that connection is automatic if \(a=z\). Hence the switched event is exactly the event that \(b,c,d,z\) are in one union component.

The source comparison is used only with the added first source \(az\) contained in the target \(\{a,z\}\). Its same-graph proof explores components meeting the other target, factors the crossing-zero current weights, and compares the remaining spin-source ratio by GKS. It does not require a general FKG property of double currents.

In either ensemble, the union component containing \(z\) has an even number of sources of the second current \(bcdz\). Counting named occurrences, rather than merely distinct sites, therefore gives

\[
\mathbf1_{b\leftrightarrow z}
 +\mathbf1_{c\leftrightarrow z}
 +\mathbf1_{d\leftrightarrow z}
 =1+2\mathbf1_{\{b,c,d,z\ {\rm connected}\}}.
\]

This identity includes all repetitions: occurrences at the same physical site give equal indicators but still enter with their multiplicities. Applying source monotonicity to each of the three entries and then using this parity identity proves the required comparison of the full four-mark event. The source-free/four-source switching identity gives its mass as one half of the negative fourth cumulant, with the same repeated-mark convention.

The product lower bound also survives all repetitions. Conditioning the pivot spin to be positive yields
\(\kappa_3^+=U_4(b,c,d,z)+2G_{bz}G_{cz}G_{dz}\).
For distinct unpinned marks this is GHS. A pinned mark makes one variable constant and the third cumulant zero. For a repeated unpinned mark it is
\(-2\langle\sigma_v\rangle_+\operatorname{Cov}_+(\sigma_v,\sigma_w)\le0\), including \(w=v\). These cases exhaust the possible triple patterns.

Independent smearing of the sharper bound therefore gives exactly

\[
\mathcal T_{n,R,z}
\ge\tfrac12F_{n,R}(z)L_{n,R}(z)
\ge F_{n,R}(z)^4.
\]

There is no coefficient extraction from an equal-source polynomial: each source coordinate is independently summed against its own copy of \(f_R\).

The physical four-point switching identity gives
\(D_{n,R}=2V_{n,R}^2Q_{n,R}(E_4)\).
Also
\(V_{n,R}^2E_{Q_{n,R}}[\mathbf1_{E_4}N_{\Omega_R}]
=\sum_{z\in\Omega_R}\mathcal T_{n,R,z}\).
Dividing these two exact statements yields OC7 with its factor two:

\[
D_{n,R}C_{n,R}
=2\sum_{z\in\Omega_R}\mathcal T_{n,R,z}
\ge\sum_{z\in\Omega_R}F_{n,R}(z)L_{n,R}(z)
\ge2S_{n,R}.
\]

In the chosen nonempty positive core, \(F_{n,R}(z)\ge f_R(z)>0\) at the hub sites. Thus \(S_{n,R}>0\) and \(C_{n,R}>0\). The normalizer named \(D\) in the peer's probability paragraph is a product of second moments; it is \(V_{n,R}^2\) here, distinct from the fourth deficit \(D_{n,R}\). The manuscript does not conflate them.

## 3. OC8–OC10: geometry and scalar source comparison

A fixed positive cube exists because the nonzero nonnegative smooth profile is strictly positive somewhere. If \(z\in\Omega_R\) and \(\|x-z\|_\infty\le rR\), then \(x/R\) remains in \(z_0+[-2r,2r]^3\), hence inside the declared positive cube with radius \(4r\). Therefore the original infinite-state row obeys
\(F_R(z)\ge m\chi_{rR}\).
The real radius convention is harmless: integer points are retained by the maximum-norm inequality, with floors absorbed in the established doubling constants.

For the upper bound, \(f\) is bounded and compactly supported. Every source displacement from a hub in \(\Omega_R\) is at most a fixed multiple of \(R\). Thus
\(F_R(z)\le\|f\|_\infty\chi_{CR}\).
MS supplies fixed-dilation susceptibility comparison and
\(V_R\asymp_fR^3\chi_R\), all on the full real tail. Its elementary cube proof uses translation invariance, covariance positivity and the \(L^2\) triangle inequality, not a selected-scale power envelope.

These row estimates are used only in the infinite original state after free exhaustion. No finite-box translation invariance or boundary-uniform lower potential estimate is inserted into OC7.

Choose one fixed nonzero \(h\in C_c^\infty\), supported strictly inside the hub cube, with \(0\le h\le\min(f,1)\). It has its own nonempty positive core. Since \(g>0\) and \(f\) is compactly supported, \(f\le A_fg\) for a fixed finite constant. Nonnegativity of the four-point tensor then gives
\(D(f_R)\le A_f^4D(g_R)\).
PC2 for this fixed \(h\) gives
\(D(g_R)\le L_h^4D(h_R)\).
Consequently

\[
D(h_R)\ge(A_fL_h)^{-4}D(f_R).
\]

The scale threshold and constants depend on the two fixed profiles, not on the outer box or random source labels. This is exactly the unnormalized scalar fourth-root comparison. It does not compare or identify the \(Q_f,Q_g,Q_h\) current laws, and it does not assert cumulant monotonicity under changing domains.

## 4. OC11–OC12: the occupation lower bound and the order of limits

At fixed \(R\), both the source support and the hub set are finite. All spin quantities in the right side of OC7 therefore converge by fixed local moment convergence, without a current-connectivity limit:
\(D_{n,R}\to D_R>0\), \(F_{n,R}\to F_R\), and \(L_{n,R}\to L_R\) on \(\Omega_R\).
Taking the lower limit in the inequality for \(C_{n,R}\) gives OC11.

Now \(L_R(z)\ge0\), \(h_R\le1\), and the support of \(h_R\) is inside \(\Omega_R\). Hence

\[
\begin{aligned}
\sum_{z\in\Omega_R}F_R(z)L_R(z)
&\ge c_f\chi_R\sum_z h_R(z)L_R(z)\\
&=c_f\chi_R K_4(f_R,f_R,f_R,h_R)\\
&\ge c_f\chi_R D(h_R)\\
&\ge c'_f\chi_RD_R.
\end{aligned}
\]

The third line uses \(f_R\ge h_R\) in three nonnegative multilinear source slots. It is not a mixed-cumulant inequality for signed sources. Dividing by the strictly positive \(D_R\) proves OC12.

The conclusion is for the lower limit of the actual finite-box conditional occupations at each fixed scale. It asserts neither convergence of those conditional occupations nor existence of an infinite-current conditioned law. There is no need to control the rate at which the outer volume approaches its limit as \(R\) grows.

## 5. OC13–OC14: the ordinary bubble and the growing ratio

The retained three-dimensional infrared bound implies
\(G(x)^2\le C(1+\|x\|_\infty)^{-2}\). Summation of max-norm shells gives
\(\mathcal B_M\le C(1+M)\).
For \(M\ge1\), the outer region also satisfies
\(G(x)^2\le(C/M)G(x)\). Splitting the bubble of radius \(AR\) therefore gives

\[
\mathcal B_{AR}
\le C(1+M)+\frac C M\chi_{AR}
\le C_A\left(M+\frac{\chi_R}{M}\right).
\]

This estimate does not require \(M\le AR\); if \(M>AR\), the exterior part is empty and the enlarged interior upper bound remains valid.

With \(M=\max(1,\lfloor\sqrt{\chi_R}\rfloor)\), one has
\(\tfrac12\sqrt{\chi_R}\le M\le\sqrt{\chi_R}\), since \(\chi_R\ge1\).
This proves \(\mathcal B_{AR}\le C_A\sqrt{\chi_R}\).
The bubble is positive because it contains the origin, so OC12 can be divided by it:

\[
\liminf_n\frac{C_{n,R}}{\mathcal B_{AR}}
\ge c_{f,A}\sqrt{\chi_R}.
\]

Critical susceptibility divergence then makes this lower bound tend to infinity. No \(R^{4/3}\) lower exponent, Gaussian-source asymptotic or Binder lower rate is used. The conclusion rules out a fixed ordinary-bubble upper bound for the specified union-component conditional occupation in precisely this ordered limit.

This concerns the entire collision component, including source arms. It is not a lower bound on the intersection of the two separate current components or on their pivotal count. The theorem also does not assert the same conclusion for four different macroscopically disjoint profiles.

## 6. OC15: the exact-divisor ceiling

At fixed \(R\), \(S_{n,R}\to S_R\), while OC12 supplies an eventually positive lower bound for the denominator along the outer sequence. Therefore

\[
\limsup_n\frac{2S_{n,R}}{C_{n,R}V_R^2}
\le\frac{2S_R}{V_R^2\liminf_n C_{n,R}}.
\]

This use of the reciprocal lower limit is valid; no limit of \(C_{n,R}\) is assumed. The deterministic bounds are

\[
S_R\le|\Omega_R|\sup_{\Omega_R}F_R^4
\le C_fR^3\chi_R^4,\qquad
V_R^2\ge c_fR^6\chi_R^2.
\]

Combining them with \(\liminf_nC_{n,R}\ge c_f\chi_R\) gives
\(C_f\chi_R/R^3\). The actual infrared bound \(\chi_R\le CR^2\) then gives the stated \(C_f/R\) ceiling.

Using \(V_{n,R}\) instead of \(V_R\) gives the same outer result by convergence to the positive original variance. The standardized quantity is \(D_R/V_R^2\); converting to the unit's half-defect convention would divide both its lower certificate and the deficit by two. No such normalization factor is silently lost.

OC7 proves that \(2S_{n,R}/C_{n,R}\) is a lower certificate for the true fourth deficit. The new upper ceiling on this certificate is not an upper bound on that true deficit. If an occupation upper bound \(U_{n,R}\ge C_{n,R}\) is used, the corresponding seed certificate is smaller still. Thus the stated restriction on improving only the divisor is correct.

The ceiling is for this fixed profile and its specified positive-core window. It is not a supremum over arbitrary scale-dependent pivot weights, windows, source profiles or stronger localized seeds. In particular the sharper occupation mass itself can exceed \(S_{n,R}\), and no inequality here upper-bounds \(\Gamma_R\).

A deterministic common positive rescaling of \(f_R\) leaves the endpoint experiment and conditional occupation invariant; \(S\) and \(V^2\) both acquire its fourth power. The author's rescaling observation is therefore exact, without determining any pure-power normalization of the original problem.

## 7. Final scope

The new manuscript supplies an actual critical-model obstruction to one proposed conditional-occupation upper bound, and a resulting ceiling for a precisely named product-seed method. Its positive-core occupation estimate is proved through the stronger shifted fourth-defect seed and scalar positive-source comparison; the weaker product seed alone would not prove it.

All O1–O5 and the original positive limiting fourth amplitude remain open. Current intersections, pivotal statistics, stronger simultaneous current partitions and the ordinary-fold conditional-connector route require their own valid comparisons. No numerical experiment was required or used to certify this exact argument.

The proof is accepted unchanged within those boundaries.
