# Coordinating review: SQ geometry and the complete cubic budget

Publication note, Ising 3.3.3 batch 40: this complete frozen text is adopted with the [combined source audit](../input/sq-energy-source-audit.md).

2026-10-07 UTC. Unit **Ising 3.3.3**. Reviewer: root. This is the coordinating mathematical adoption review, not an additional claim of independent authorship. Root suggested investigating the combination of existing SQ scales with BCU. The native/reflection investigator wrote SB, and audit_old_unit supplied its complete non-author review. The current-mixing investigator wrote OE; audit_old_unit supplied its complete non-author review and the later WB/NP intake. Root read each complete manuscript and each of those reviews and independently recalculated the arguments recorded below.

**Decision:** adopt SB1–SB32, OE1–OE20 and the later intake's Propositions A–B in their exact original-law scopes. No mathematical repair is required. The later comparison and native-prediction inputs belong to their published peer sources. They strengthen the current navigation beyond the older standalone OE introduction; they do not retrospectively change that frozen proof.

## 1. Exact objects and actual reading

| Object completely read by root | Lines | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| SB author, square-root-scale-binder-cubic.md | 375 | ae6ae977b07b9664f6d1dcb3377650cdf3ab1795a21e10d586e4f4a1f00a5ae3 | bf436e9ff9c6bb6db0881937822c23a92a3a27cc |
| SB non-author review | 256 | ffeb9b6049bbb210cab81e7f78fab3979b7b67c1bcec40e893e01a88511d65e7 | eabd7aada15bd6b37c67936168c623db8e238a20 |
| OE author, record-scale-occupied-energy.md | 292 | c2558c0c64b72d38b9a2019c347dbf91104b433438cfcc1a8a56fbe950916710 | c5c00031a0d03c191c0cfcf796872035fa4a7929 |
| OE non-author review | 221 | 671aa8c3521bd9f312eb2f049cc8355582de6222d94762926cf4bc77c203ca56 | 9e8579bd4a6669af90e610155c9f53ef477f73ac |
| Initial occupied-branch source audit | 141 | 587ced02874e7e8c8261db21893f038ec3e0c4054398501fd4a5bbddf6fd6bbd | a65168a12b62f7bda23b5d5b811e51e0b67e1693 |
| Follow-up WB/NP intake, source-audit-memo.md | 238 | c63647828618580ceee1bd1b31c3f46ec60fcca8a0434ad5b4a1e95c8998a846 | 4ae09bb482c203d471c65a0d9757f30935d4a519 |

The follow-up's four principal peer objects were also read completely by root at the fixed commit [7a89aed09edef496e26dbd331c6c40e4c0036704](https://github.com/TheorySwampland/ising-model/commit/7a89aed09edef496e26dbd331c6c40e4c0036704): WB 546 lines, its canonical review 359 lines, NP 532 lines and its canonical review 278 lines. Their blobs are respectively eceef2ccac6342183095c8312586b92c7fc0f007, 9a0bdd7aadab1e6a66e734a8b6f1cf0e529c4f76, fe778f350455c9d04d3357d7e81571d00ab7e121 and 0487dcd3619dda5047e12446958ced8483bcabc9. The old NP terminology request is resolved in that canonical version.

Root's additional fresh direct reading for this adoption was: complete SQ 245 lines and its review 274 lines; H2's complete §§1–3, lines 1–174; GHSC lines 1–105; complete OL 347 lines; complete HP 474 lines, GL 314 lines and TH 241 lines at NP's pinned dependency objects; and NA lines 1–217, including the complete finite equations (1)–(11) and the start of its separately conditional power-law application. Only NA's finite original-law comparison is used here. Complete BCU, FA, DS and peer FB/review had already been directly read during this continuation; their exact retained identities are in the source manifests.

The initial intake's complete OA reading, and its additional peer input-audit/review readings, belong to the investigators who actually performed them. Root read the complete intake and complete OL but does not claim a fresh complete reading of those other three source files. OA's activity theorem is not a premise of OE or WB. Similarly the follow-up investigator freshly read SV §9 plus SV11 and GG §§6–7; root reconstructs those finite mechanisms from the complete intake and the already adopted own FE localization, without relabeling this as a new full SV/GG audit. Earlier WC and native-capacity audits are retained with their original scope.

Root reopened [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Appendix A.2](https://arxiv.org/html/1912.07973v4), including Proposition A.3 and the finite proof (A.10)–(A.16), as well as its preceding finite component factorization. This directly verifies the one-/two-query input used below. The manuscript's inconsistent dummy labels in the middle of that printed proof do not alter the finite source-ratio reconstruction in GL19/19a. The finite result is used before the independently justified original-current exhaustion. No arbitrary infinite connectivity convergence or bound for more than two queries is inferred from the paper's brief limiting phrase.

## 2. One fixed state and two different experiments

Every actual statement here uses the prescribed free infinite critical nearest-neighbor Ising state on \(\mathbb Z^3\), its covariance \(G\), and the complete positive Gaussian \(w_R(x)=\exp(-|x|^2/(2R^2))\). Put
\[
W=\sum_xw_x,\quad X=\sum_xw_x\sigma_x,\quad F=Gw,\quad
\lambda=F_0,\quad V=EX^2,\quad \delta_R=-\kappa_4(X)/(2V^2).
\tag{RC1}
\]
The strictly positive repeated-site contribution and \(EX^4\ge V^2\) give \(0<\delta_R\le1\). No assumed lower decay rate for \(\delta_R\) is used.

SB's mask consists of independent flags with
\[
\pi_x=\frac{\alpha w_x/\lambda}{1+\alpha w_x/\lambda}.
\tag{RC2}
\]
All presence and absence flags are observed. The target and mask normalizers are never retuned at a truncation. The complete realized mask is finite almost surely since \(\sum\pi_x<\infty\), although its locations have no deterministic finite bound.

OE/WB instead use the actual augmented current law: ordered endpoints \(a,b\) have weights \(w_aw_bG_{ab}/V\), and the two independent currents have sources \(a\triangle b\) and empty. \(K\) is their complete union-support root component, retaining repeated marks and vacuum attachments. Its occupied degree counts distinct positive-support edges. With \(\chi_R=\sum_{\Lambda_R}G\), the measures are
\[
\mu_R=\chi_R^{-1}\sum_{z\in K}w_R(z)\delta_{z/R},\qquad
\ell_R=\chi_R^{-1}\sum_{\substack{z\in K\\d_\omega(z)\ge3}}
w_R(z)\delta_{z/R}.
\tag{RC3}
\]
They satisfy \(0\le\ell_R\le\mu_R\) before taking any limit. Neither is the native first current's marked odd-component measure. NP's latter law is kept separate throughout.

## 3. SQ supplies the scale input without intersecting record sets

H2 gives \(\sum_{\Lambda_n}G^2\ge c_H\log(2+n)\). The MMS comparisons and exact cubic shell sizes imply that \(A(r)=(r+1)^{3/2}q(r)\), \(q(r)=G(re_1)\), has a positive limsup. If \(A\) is unbounded, choose its running records. If it is bounded, use infinitely many values above a fixed positive threshold and the finite ratio of the global supremum to that threshold. In both cases the same finite history constant controls every earlier radius.

For the existing SQ sequence \(R=\lfloor n/16\rfloor\), write \(h=q(n)\). Its complete proof gives
\[
\chi_m\le Ch(R+1)^{3/2}(m+1)^{3/2}\quad(0\le m\le R),
\qquad \chi_R\asymp R^3h\ge cR^{3/2}.
\tag{RC4}
\]
The Gaussian tail is bounded using the constant far envelope \(G(x)\le q(R)\le Ch\), not an invented far power law. Consequently
\[
\lambda\asymp\chi_R,\quad W\asymp R^3,\quad V\asymp W\lambda,
\qquad
(W/\lambda)G(x-y)\le C\max\{1,[R/(1+|x-y|_\infty)]^{3/2}\}.
\tag{RC5}
\]
This includes the onsite term. The infrared bound also gives \(\lambda\le CR^2\) and \(\sup_z\sum_xw_xG(x-z)^2\le CR\). The latter follows by splitting at distance \(R\), using \(w\le1\) inside and the complete Gaussian mass outside.

GHSC2 gives \(w_x\lambda\le F_x\le\lambda\) globally. Its upper proof multiplies the finite positive covariance spectral measure by the positive Gaussian Fourier series; its lower proof uses evenness and the exact cosh expression. All these are properties of the original infinite state. They neither require translation invariance of a finite box nor claim a pure-power covariance.

The SQ sequence here is not intersected with BCU's strict \(\chi_n/n^{4/3}\) records. The common exponent \(3/2\) in the two new arguments comes from this precise SQ construction.

## 4. Complete cubic interpolation and every repeated mask index

Let \(U=-\kappa_4\ge0\), \(U_X(i,j,k)=\sum_xw_xU(x,i,j,k)\), and \(\nu_x=w_x/W\). The ordinary repeated-mark four-point inequality and RC5 give
\[
d(i,j,k):=\frac{W}{\lambda^2}U_X(i,j,k)
\le C\max\{1,[R/(1+\operatorname{diam}\{i,j,k\})]^{3/2}\},
\quad \int d\,d\nu^3\le2\delta_R.
\tag{RC6}
\]
Above a fixed constant, \(d>t\) forces the two relative positions into radius \(R(C/t)^{2/3}\). The bound \(\sup\nu_x\le CR^{-3}\) therefore gives \(\nu^3(d>t)\le Ct^{-4}\), including all coincident positions. If this radius is smaller than one, the event is empty. Splitting \(d^2\) at \(T\), retaining the layer-cake boundary term, yields \(C(T\delta_R+T^{-2})\). Taking \(T=C_0\delta_R^{-1/3}\) proves
\[
\sum_{i,j,k}w_iw_jw_kU_X(i,j,k)^2
\le CW\lambda^4\delta_R^{2/3}.
\tag{RC7}
\]
The identity on the first moment needs this same source on all four legs. It is not automatically an estimate for an unrelated target.

For the four-label square sum, set \(e=W^2U/\lambda^2\). A minimum spanning tree on the four labels, with sorted lengths \(t_1\le t_2\le t_3\), has a perfect matching with lengths at least \(t_2,t_3\). This remains true for labels sharing a lattice site, using lengths \(1+|x-y|_\infty\). The probabilities of the two short edges and the remaining edge are bounded by \(C(s/R)^6(r/R)^3\). At \(p=3/2\), the dyadic contribution is \(C(s/R)^3\), with \(s\le r\). Summing \(s\) first gives \(C(r/R)^3\), whose dyadic sum is bounded. The two-edge forest bound treats \(t_3\ge R\). Thus
\[
\sum_{x_1,\ldots,x_4}w_{x_1}\cdots w_{x_4}U(x_1,\ldots,x_4)^2
\le C\lambda^4.
\tag{RC8}
\]
No endpoint logarithm is lost in this nested sum.

On the original good row event \(\sum_{j\in B,j\ne i}G_{ij}\le q_0<1\), the actual regression \(b=G_B^{-1}F_B\) is signed but satisfies \(|b_i|\le\lambda/(1-q_0)\). For \(Y=X-b^\mathsf T\sigma_B\), its orthogonality to every observed spin cancels all three Wick pairings:
\[
r_{\{i,j,k\}}=E(Y\sigma_i\sigma_j\sigma_k)
=-U_X(i,j,k)+\sum_{\ell\in B}b_\ell U(\ell,i,j,k).
\tag{RC9}
\]
DS's true cubic Schur bound is \(S_{3,B}\succeq2^{-21}e^{-36\beta_c}I\), after all lower-degree optimization. It controls the full increment \(r^\mathsf TS_{3,B}^{-1}r\).

After a pointwise good-mask estimate, positivity permits dropping that event in the coefficient sums. The four annealed contributions are respectively
\[
C\alpha^3V\delta_R^{2/3},\quad C\alpha^5V\delta_R^{2/3},
\quad C\alpha^4\lambda^2,\quad C\alpha^3WR^2/\lambda.
\tag{RC10}
\]
The outside regression diagonal carries one \(\pi_\ell\), not \(\pi_\ell^2\), and is exactly the RC8 term. For an inside index, \(U(i,i,j,k)=2G_{ij}G_{ik}\); only the three distinct feature probabilities occur. This is the last term of RC10. No sign of \(b\) or missing fourth flag is used.

The peer factorial remainder \(e^{sZ}-1-\sum_j\xi_j(e^{sa_j}-1)\) is a nonnegative distinct-index subset sum of orders at least two. Independence and \(a_j\le1/s\), \(EZ\le\alpha\), give a far-row bound \(C(s\alpha)^2e^{-sh/2}\) when \(sh\ge3\) and \(\alpha\) is below a fixed threshold. Its countable passage uses the nonnegative subset expansion; the threshold estimate is applied after that passage.

With \(L=\lceil R^{1/12}\rceil\), bad near rows require three distinct selected sites. In the far union bound the root itself still has its factor \(\pi_z\). Hence
\[
P(\mathsf G^c)\le C\alpha^3
\{WL^6/\lambda^3+WL^2e^{-cL}/\lambda\}.
\tag{RC11}
\]
Charging at most \(V\) on bad masks, and using RC4–RC5 in RC10–RC11, proves the new complete bound
\[
\boxed{\frac{E_B(\|P_{3,B}X\|_2^2-\|P_{1,B}X\|_2^2)}
{\alpha^3V}\le C(\delta_R^{2/3}+R^{-1}),\qquad
R\in\mathrm{SQ},\quad 0<\alpha\le\alpha_0.}
\tag{RC12}
\]
The threshold in \(R\) is independent of positive \(\alpha\). In particular the theorem permits arbitrarily fast positive strength schedules. Its same-source good-mask improvement and its bad-mask factorial improvement have distinct roles.

## 5. OE's spatial energy and the limiting measure topology

The original one-/two-query identities give
\[
Q_R(z\in K)=F_z^2/V,\qquad
Q_R(z,u\in K)\le2F_zG_{zu}F_u/V.
\tag{RC13}
\]
The diagonal is included; its factor two is only a relaxation. Positive summation with RC3 gives, at every real scale, a pair-mass bound by \(C\chi_{\lfloor rR\rfloor}/\chi_R\). On SQ this is
\[
E\,\mu_R^{\otimes2}\{|x-y|_\infty\le r\}
\le C(r+R^{-1})^{3/2},\quad 0\le r\le1,
\qquad E\mu_R(\mathbb R^3)^2\le C.
\tag{RC14}
\]
In particular the self-atoms at \(r=0\) are controlled explicitly.

For \(0<s<3/2\), layer cake for the regularized kernel
\((R^{-1}+|x-y|_\infty)^{-s}\), together with RC14, gives a uniform expected energy. Its near-diagonal part is bounded by \(C_s(\varepsilon+R^{-1})^{3/2-s}\), and its diagonal contribution by \(CR^{s-3/2}\). At \(s=3/2\) this calculation gives only \(C(1+\log R)\).

OL's complete Gaussian intensity tail and bounded second moment give tightness of the two finite positive measures for weak convergence against bounded continuous tests, including the total mass test. This is stronger than vague tightness. The order \(\ell_R\le\mu_R\) is closed in this topology.

For a joint SQ limit, fix \(T<\infty\). The kernel \(\min\{T,|x-y|_\infty^{-s}\}\), assigned value \(T\) on the diagonal, is bounded continuous. Its double integral is continuous under finite-measure weak convergence; as a function of random measures it need not be bounded. Nonnegative-function Portmanteau is sufficient. Compare it to the regularized kernel by the factor \((1+T^{1/s}/R)^s\), let \(R\) tend to infinity first, and then \(T\) increase. This proves
\[
E I_s(\mu)<\infty,\qquad E I_s(\ell)<\infty
\quad (0<s<3/2).
\tag{RC15}
\]
Neither this step nor the spatial near-diagonal estimate asserts uniform integrability of the energy random variables on their large-value tails.

Countably many cofinal \(s<3/2\) hold almost surely on a common event. Finite positive-order energy excludes atoms. Moreover, if a Borel set \(A\) is charged, a positive-mass subset of \(A\) has bounded potential \(U_s^\nu(x)\). For any cover of this subset choose a point in each nonempty covering piece; its mass is bounded by that potential bound times the diameter to the power \(s\). The resulting positive Hausdorff content proves \(\dim_H A\ge s\). The cofinal sequence proves \(\dim_H A\ge3/2\) simultaneously for every charged Borel set. No choice of uncountably many probability-one events is needed.

## 6. Published WB supplies the stronger nonzero branch statement

Root reconstructed WB's proof from the full final manuscript. Conditional on both parities, uncertain double-even union edges are independent with probability \(p=\tanh^2\beta\). The adaptive queue inspects each incident edge exactly once; a nonroot has an already inspected occupied parent, so its fresh degree is at most five. A predictable pair of fresh edges succeeds with conditional probability at least \(q=p^2\).

For a deterministic bounded observer \(f\), complete incident-edge counting gives
\[
T_f\ge M_f/2-(D_{H,f}+\mathcal G_{H,f})/8-5f_a/4.
\tag{RC16}
\]
The boundary deficit \(D\), the full gradient term and the root correction are essential. Closed component-boundary edges contribute to the inspection count. Conditioning on the final component would invalidate the trial argument; the actual proof does not do that.

At each fixed \(\varepsilon>0\), the finite stopped exponential supermartingale yields the stated positive-deficit estimate with
\(\kappa_\varepsilon=q(1-e^{-\varepsilon})/\varepsilon\),
\(\alpha_\varepsilon=\kappa_\varepsilon/2\), and cost \(m/\varepsilon\). The upper moment is for the signed residual exponential; the positive residual is controlled by its tail, not by an incorrectly bounded positive-part exponential.

For \(f_z=w_R(z)g(z/R)\), \(|f_z-f_u|\le C_gR^{-1}w_{2R}(z)\) on adjacent vertices. The wider Gaussian is only an observer under the unchanged \(Q_R\), and RC13 gives \(E_{Q_R}M_{w_{2R}}\le C\chi_R\). The normalized deficit tends to zero at every real width. Nonnegative Portmanteau and a countable smooth determining family pass it to any one joint limit. Only then take the countable parameters \(\varepsilon=1/n\). This proves the published peer result
\[
\boxed{\alpha_*\mu\le\ell\le\mu\ \text{a.s.},
\qquad \alpha_*=\tfrac12\tanh^4\beta_c.}
\tag{RC17}
\]
The finite-width relative-tail rate retains the smaller \((1-e^{-1})\alpha_*\). No vanishing exponential parameter is chosen at zero cost.

WC's original total-mass Laplace estimate and RC17 give almost-sure positive mass and all negative moments of orders \(r<1\) for the limits. Combining with RC15 proves the follow-up's Proposition A: on SQ both measures are nonzero and diffuse almost surely, have the same null sets and support, and every charged Borel set has dimension at least \(3/2\).

For either limiting measure \(\nu\), its normalization \(\widehat\nu=\nu/\nu(\mathbb R^3)\) further satisfies
\[
E I_s(\widehat\nu)^r
\le(E I_s(\nu))^r
\bigl(E\nu(\mathbb R^3)^{-2r/(1-r)}\bigr)^{1-r}<\infty,
\quad 0<s<3/2,\quad 0<r<1/3.
\tag{RC18}
\]
This is Hölder's inequality with exactly the available negative-moment range, without independence. It is a consequence of credited inputs, not a new physical comparison.

Finite-width branch mass can still vanish; its unregularized negative moments are not obtained by passing unbounded powers from the prelimit. The conclusion does not say that each predetermined open cube is charged almost surely. WB37's separate base-padding application remains a finite relative comparison under two original sourced currents; it supplies neither the needed base mass nor a native odd-edge estimate.

## 7. NP's native gate and the exact remaining geometric input

The complete HP signed-ghost component identity has coefficient one, including repeated endpoints. Fixed-total signs are preserved by switching, and absolute convergence permits grouping. Under the true boundary marginal its partition-ratio first moment gives the exact entrywise nonnegative variance remainder \(P(T)=H(T)-S(T)\). Separately, two-vacuum clearing and singleton switching give \(H(T)=E\sum_j u_ju_j^\mathsf T\succeq0\), with \(H_{ta}=G_{ta}\). These imply the signed linear Schur lower bound for \(H(T)\). The entrywise posterior upper comparison uses nonnegative target weights and is not a general Loewner inequality.

For each deterministic \(T\), calculate its linear or full posterior energy under the original spin law. Evaluate that deterministic set function at the independently sampled native odd component \(S\). The current record is not new conditioning information for the spin law. NA's exact inside densities \((1-\ell)a^2\) and \((1-\ell)ab\), with \(0<a\le b\le1\), give the needed Cauchy–Schwarz comparison. The \(\ell=1\) cemetery case is treated without division.

Consequently the published NP theorem gives, for the same source,
\[
0\le c:=\frac{E_{\rm native}\operatorname{Cap}_+(S;F,G)}{V}
\le\mathfrak L\le\mathfrak P\le2\delta_R-\delta_R^2\le1,
\qquad
\boxed{\delta_R\ge1-\sqrt{1-c}\ge c/2.}
\tag{RC19}
\]
This sharpens OE's older sufficient \(c/4\) estimate. The improvement, signed linear enlargement and full posterior enlargement are credited to NP. The positive-cone capacity is bounded by the signed Schur variational supremum; it does not change the endpoint law.

OE's conditional native gate is still correctly scaled. A probability measure supported on the actual native set inside a fixed macroscopic core, with uniformly bounded regularized \(3/2\)-energy, has \(F\)-pairing at least \(c\lambda\) and \(G\)-energy at most \(C\lambda/W\) by RC5. It would therefore have capacity at least \(cV\). A fixed positive probability of such an event would force a positive original deficit by RC19. Neither the strict-subcritical energies of the augmented measures nor their WB comparability supplies that native critical-order premise.

Root also recalculated the full intake's two-hub section from complete NP, HP, GL and TH. Two observed bits have an exactly linear odd posterior. The resulting entrywise upper kernel is
\[
\mathscr B_{ab}(z,x)=
\frac{g(G_{az}G_{bx}+G_{ax}G_{bz})
-g^2(G_{az}G_{bz}+G_{ax}G_{bx})}{1-g^2},
\quad g=G_{zx}<1.
\tag{RC20}
\]
The exact posterior remainder gives \(\mathcal K\le\mathscr B\). Direct subtraction from the older one-sided path bound is a nonnegative product
\(g^2(G_{ax}-gG_{az})(G_{bx}-gG_{bz})/(1-g^2)\).
GKS gives its sign. The two-bit remainder is PSD for this particular observed set; neither \(\mathscr B\) nor the general posterior remainder is declared PSD. For equal hubs use the singleton value, never the singular quotient.

The disjoint gluing ratio is at least one while the source-restriction ratio is at most one; they are different ratios. Their complete factorizations and the independent intersection cap permit the kernel replacement. TH's component parity count gives coefficient two on \(T+D+H\), and its full bond response remains in NP28. The common four-source component has mass \(Q_C/2\), fixing the occupation normalization. All diagonal/repeated-label terms remain. No sixth-sign theorem or derivative sign is used, and the new kernel alone produces no critical-scale gain.

## 8. Limit order, adoption boundary and next gate

For SB, first fix scale, strength, source cutoff and observation window. Use the original infinite-state good rule in finite boxes; covariance monotonicity makes it sufficient there. Finite-energy positivity passes finite projections and their true Schur complements. Remove the target cutoff by deterministic \(\ell^1\) control, and the observation window using one almost-surely finite complete mask and domination by \(V\). Only then choose the scale/strength schedule.

For the current statements, fixed finite endpoint sources and fixed localization precede free-box exhaustion. Complete marked integer/support records pass occupied degrees; native localization additionally retains the first color's parity. Existing FE supplies fixed-source total-variation localization with constants allowed to depend on its finite source paths. At fixed observer/source scale, deterministic summable tails pass the full Gaussian observers, gradients and bounded exponentials. Ordered endpoint cutoff has exactly the unchanged-kernel error \(1-V_{w^{(L)}}/V_w\). Scale limits follow afterwards.

For random native prediction sets, finitely many sets in a fixed localization cube allow uniform passage of their finite matrix inverses or finite-pattern posteriors. Both energies are bounded by \(V\), and target-cutoff errors of their square roots are bounded by the target's \(\ell^1\) tail uniformly in the set. No random infinite inverse, uniform growing-source escape rate or arbitrary punctured-state uniqueness is introduced.

The new batch establishes two compatible SQ results: a stronger complete cubic upper bound and nonzero diffuse augmented occupied geometry. It also incorporates the peer's improved native prediction criterion. The decisive missing statement is a positive native prediction/capacity lower bound, or a compatible positive same-source cubic gain, in the actual critical law. These are not proved by mass, dimension or upper estimates alone. The full posterior degree tail, the fixed-power all-scale field limit and special conformal covariance remain open.

No simulation or automatic proof verification was used. Exact hashes bind the read texts; they do not replace the mathematical reconstructions above. Published adoption may change navigation, role/status wording and provenance only; all mathematical displays and proofs of the frozen contributions remain intact.
