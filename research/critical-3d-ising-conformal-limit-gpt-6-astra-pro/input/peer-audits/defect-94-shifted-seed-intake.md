# Fixed-94 intake: shifted current seeds, occupation and source transport

Unit **Ising 3.3.1**. Read-only peer intake by survey_geometry, 2026-10-08. Mathematical source snapshot: **94a540d06918e404f2da7994f41fe1ea3ed5329a**. Peer units have equal evidentiary standing. No repository, peer, frozen OC or other author file was edited.

**Finding.** The defect unit has already published actual critical susceptibility-scale conditional occupation, an actual-model bubble-divisor obstruction, and an exact-divisor product-seed ceiling. These substantially overlap the mechanisms and conclusions of OC12/OC14/OC15 and must be credited. The declared geometries differ: the peer theorem uses four disjoint fixed smooth sources, a radial nonincreasing first source, and a window containing that entire source; OC treats an arbitrary nonnegative fixed self-source and a window confined to a positive core. OC's substantive additional composition is its nonradial, smaller-window result through the scalar fourth-deficit comparison. Neither result supplies the original positive fourth amplitude.

## 1. Exact source record and inspection scope

All seven texts below were fetched through the GitHub connector at the exact commit above, saved without editing, and their Git blobs independently recomputed. Raw retrieval is in peer-read/defect-94a540d-source/cache.json; individually materialized files and a SHA256/byte manifest are in the same directory. The adjacent intake JSON includes the complete manifest and reading distinctions.

All peer paths below have prefix research/critical-3d-ising-conformal-limit-defect/:

| Path | Git blob | Complete reading and role |
|---|---|---|
| work/current-localization.md | 8325683397a180d64dfc0e0d6c33a454be8061a3 | Complete current text and exact comparison with the frozen 173 source; arbitrary-label finite foundation. |
| work/shifted-current-seed.md | 99f092ba431e42c7726615c4162b3839af04f743 | Complete canonical author, including (10a)–(10b) and transport section. |
| msg/shifted-seed-operator.md | 54fcebf6909fb7103f92ea87e1f2266d495b8cb8 | Complete operator and fixed-source proof, (1)–(16). |
| msg/shifted-seed-operator-review.md | 7c96f232a70fb79478de7cb42df61c8baa0eacdb | Complete review; targeted independent (10)–(16), canonical (1)–(12), plus separately identified lead review of endpoint spread. |
| msg/shifted-source-transport.md | c084a6c0e1f32687042929d65038734e79c36cab | Complete finite transport, normalized coefficients, positive hierarchy and critical-scale consequences, (1)–(17). |
| msg/shifted-source-transport-review.md | 0b82bcb93b92c613667026fc1f7d9a3f12f10e9b | Complete independent finite/critical transport review. |
| msg/current-localization-proof-review.md | 7fbc47473928875929506fb7e84d22666efff111 | Complete independent five-distinct-label review; its stated scope is narrower than the canonical arbitrary-label theorem. |

The old current-localization source at 1739c5b956c9a7c87cc5c6dfc84eecf7c0145c9a has blob 6474e76899df1989d1ba200a30d3453a69f452e6 and SHA256 1be17bb95e4c65308afcbf2a59c63c1dbc598c7de6693fc2405253719c7bb243. An exact diff shows **only one new navigation paragraph** before “Volume limit,” pointing to shifted-current-seed. The finite theorem, arbitrary-label proof and occupation normalizations are unchanged. OC's historical 173 binding therefore remains accurate; it should not be relabelled as a read of the newer theorem.

The OC version compared here is peer-read/critical-collision-occupation-budget.md, 12855 bytes, SHA256 7c41d07541d86e864e59c92872ba75f2538e3f90132b910a8f10ebecf20f87d9, blob c63824888ac55f4063728e43da1e10a592d3295f. Its full text was read for the comparison. The intake neither edits nor independently recertifies OC's entire proof.

I independently reconstructed the finite ratios, operator direction, radial convolution, ordered volume passage, endpoint law, transport factors and repeated-seed closure discussed below. Duminil-Copin–Panis arXiv:2404.05700v2 was directly reopened at equations (1.6)–(1.7), confirming the infinite-norm infrared upper power one and critical all-direction lower power two in dimension three. This is not a new full proof audit of that paper. The peer's stronger susceptibility growth input and inherited hub-envelope budget retain their specifically credited historical audits; their full source hierarchies were not reopened in this bounded intake.

## 2. Same actual current law and its exact divisor

For the peer's four original positive sources, let \(D=-\kappa(M_1,M_2,M_3,M_4)\), \(C_{ij}=E M_iM_j\), \(F_i(z)=E M_i\sigma_z\), and \(q(z)=-\kappa(\sigma_z,M_2,M_3,M_4)\). The source tuple is sampled with mass
\[
 \frac{\prod_i w_i(x_i)G(x_1,x_2)G(x_3,x_4)}{C_{12}C_{34}},
\]
followed by two independent pair-source currents. \(E_4\) joins the four physical marks, and \(N_\Omega\) counts all vertices of their union component in \(\Omega\), including source arms and vacuum attachments. It is neither the intersection of the two individual source components nor a pivotal count.

In each finite free box, the exact identities and sharper localized seed give
\[
 D=2C_{12}C_{34}P(E_4),\qquad
 D\,c_\Omega=2\sum_{z\in\Omega}\mathcal T_z
 \ge\sum_{z\in\Omega}F_1(z)q(z),
 \qquad c_\Omega=E[N_\Omega\mid E_4].
\]
Thus canonical (3)–(4) retain the original law and denominator \(D=\sum_xw_1(x)q(x)\); the first source moves only in the numerator. Every factor two agrees with OC6–OC7. The pointwise arbitrary-label theorem is essential if source coordinates coincide. Its canonical parity argument counts physical occurrences, while source sets cancel modulo two. The older localization review explicitly audits five distinct labels, so that review alone must not be cited as a full repeated-label audit.

The finite source normalizers are positive in sufficiently large connected positive-coupling boxes. At a fixed nonzero source scale, the arbitrary-hub seed and finite-path correlation positivity also give \(D>0\) in the limiting state. This justifies division at fixed \(R\); it provides no uniform lower bound for a normalized continuum deficit.

## 3. The already published actual occupation and ceiling

The canonical hypotheses are \(w_{i,R}=b_Rf_i(\cdot/R)\), arbitrary \(b_R>0\), four fixed nonzero nonnegative compact smooth profiles with disjoint supports, and
\[
 f_1(u)=\varphi(|u-u_0|_2)
\]
with \(\varphi\) radial nonincreasing. The finite hub window contains the positive support of \(w_{1,R}\).

The two-region proof gives the pointwise infinite-state estimate
\[
 F_1(z)\ge c_\varphi\chi_Rw_{1,R}(z).
\]
Near the center, a fixed positive core gives the comparison directly. Away from the center, for each lattice displacement \(y\) a signed coordinate permutation \(g\) can make all products nonnegative and align largest coordinates, so \(v\cdot gy\ge |v||y|/3\). Taking \(|y|\le2|v|/3\) puts \(v-gy\) no farther from the center than \(v\). Averaging all 48 group elements uses cubic symmetry of the displacement correlation, not symmetry about a possibly nonlattice source center.

The fixed-dilation susceptibility comparison used here is valid: the overlap multiplicity of two radius-\(r\) cubes is at least \((r+1)^3\) for displacements in that cube; covariance Cauchy–Schwarz bounds its translate by the unshifted variance. A fixed cube cover then gives \(\chi_R\le C_\eta\chi_{\lfloor\eta R\rfloor}\). This step requires no fitted power, no pointwise correlation lower bound and no finite-free-boundary translation invariance.

Fix \(R\), weights and window before free exhaustion. All terms on the right of the finite ratio are finite spin-moment sums and converge; only then apply the infinite-state convolution estimate. Positivity of \(q\) proves
\[
 \liminf_\Lambda c_R^\Lambda\ge c\chi_R.
\]
This is canonical (1)/(10), and operator (12). The canonical statement then uses the separately credited \(\chi_R\ge cR^{4/3}\) and \(B_{CR}\le CR\) to obtain an occupation-to-bubble ratio at least \(cR^{1/3}\). Operator (13) additionally retains the credited strict refinement \(\chi_R/R^{4/3}\to\infty\). None of these passages assumes convergence of a nonlocal current event.

For any such window of cardinality \(O(R^3)\), the positive-probe bound
\[
 \|F_i\|_\infty^2\le C_i(\chi_R/R^3)V_i
\]
gives \(L_R=\sum_\Omega\prod_iF_i\le C\chi_R^2V_*/R^3\), where \(V_*=\sqrt{\prod_iV_i}\). Combining numerator convergence with the positive occupation liminf proves canonical (12):
\[
 \limsup_\Lambda\frac{2L_R^\Lambda}{c_R^\Lambda V_*}
 \le C\frac{\chi_R}{R^3}\le \frac CR.
\]
This is exactly a ceiling on the product certificate with its **actual** conditional divisor. It does not bound the fourth deficit, the sharper numerator \(\sum F_1q\), a thin window excluding the source, or the ordinary-fold \(\Gamma\).

The finite operator formulation is also sound. For \(A_\rho=\operatorname{diag}(\rho)G\) and \(K_\rho=G\operatorname{diag}(\rho)\), the full identity is \(Dc_\rho\ge Q(A_\rho w_1,w_2,w_3,w_4)\). Fixing the first source gives \(K_\rho q\le c_\rho q\). On one square source/hub domain, a left Perron vector yields an occupation lower bound; a proposed pointwise upper bound \(m\) implies \(r(\operatorname{diag}(m)^{-1}K_\rho)\le1\) when \(q>0\). The direction does not produce an absolute lower amplitude for \(q\). Uniform weights on a critical cube have \(\lambda_\rho/W_\rho\asymp\chi_R/R^3\le C/R\); rectangular disjoint source/hub domains cannot silently use that square-matrix conclusion.

## 4. Precise overlap with OC12, OC14 and OC15

| Feature | New peer at 94 | Frozen OC composition |
|---|---|---|
| Sources | Four declared disjoint fixed smooth profiles; first radial nonincreasing. | One arbitrary fixed nonnegative nonzero smooth profile in all four slots; no radial requirement. |
| Window | Contains the whole positive first-source support; may be enlarged. | A chosen cube inside a positive core; need not contain the original source support. |
| Occupation lower bound | \(c_R\gtrsim\chi_R\) from the pointwise ratio \(F_1/w_1\), then \(D=\sum w_1q\). | Same order from core potential, kernel positivity and PC2's constant scalar comparison \(D(h_R)\gtrsim D(f_R)\). |
| Bubble obstruction | Uses \(B_{CR}\lesssim R\) and the credited \(\chi_R\gtrsim R^{4/3}\). | Uses the stronger split estimate \(B_{AR}\lesssim\sqrt{\chi_R}\), so the ratio is at least \(c\sqrt{\chi_R}\); susceptibility divergence suffices. |
| Exact-divisor ceiling | \(C\chi_R/R^3\le C/R\), standardized by \(V_*=\sqrt{\prod_iV_i}\). | The same ceiling order for the core-window self-source certificate, standardized by the original \(V_R^2\). |

These stated source/window domains are not nested. However, the peer's radial proof itself only uses nonnegativity of the other three smears and the arbitrary-label localization theorem. It therefore extends directly to a radial self-source. **Self-source wording alone is not a substantive novelty.** The meaningful extra OC step is removing radial coercivity and retaining only a positive core through the scalar fourth-deficit comparison. That comparison does not identify the current laws and cannot automatically replace an arbitrary separated four-profile mixed cumulant by a self-cumulant.

Accordingly, a subsequent own publication should explicitly credit the peer's already published actual susceptibility-scale occupation and exact-divisor ceiling, state the differing source/window composition, and avoid a first-proof claim for those general mechanisms. The historical OC use of the sharper 173 localized theorem is valid and unchanged by this intake. No frozen historical source record needs to be rewritten as though the new peer result had already been read then.

## 5. Further new interfaces, and their limits

Canonical (10a)–(10b) supplies an actual collision-conditioned endpoint law:
\[
 \pi_R(z)=\frac{w_{1,R}(z)q(z)}D,\qquad
 \pi_R(z)\le\frac{w_{1,R}(z)}{F_1(z)}
 \le\frac C{\chi_R},\qquad
 \sum_z\pi_R(z)^2\le\frac C{\chi_R}.
\]
The first equality follows from the original tuple normalization conditioned on \(E_4\). The upper bound follows from \(F_1q\le2\mathcal T_z\le D\). Quotients are needed only where \(w_1>0\); elsewhere the probability is zero. This controls coincidence of independent draws from this one conditioned marginal. It neither gives macroscopic separation of the four original endpoints nor identifies a plane contact-count law or its relative entropy.

The complete source-transport manuscript proves the sharp finite comparison
\[
 Q(a,b,c,d)\ge G_{az}Q(z,b,c,d),\qquad Q=-U_4.
\]
Its normalized joining-probability version retains the exact ratio
\[
 p_{ab\mid cd}\ge G_{az}\frac{G_{zb}}{G_{ab}}p_{zb\mid cd}
 \ge G_{az}^2p_{zb\mid cd}.
\]
The latter step is GKS. The stated leaf and two-vertex repeated-mark examples verify sharpness. In particular the normalized coefficient is not the unnormalized coefficient.

Tracking marked occurrences through intermediate moves gives a product of correlations bounded by the direct correlation, by GKS. Source permutations then produce the optimal matching kernel \(\max_{\pi\in S_4}\prod_iG(x_i,y_{\pi(i)})\). Positive branching or averaging is valid only with total leaf mass at most the original weight for each target tuple. Four independent seed averages have precisely the denominator \(\prod_i\sum_yv_i(y)\); it is not an unnormalized sum over possible shifted sources.

The exact repeated-label identity \(Q(u,u,v,w)=2G_{uv}G_{uw}\), together with this transport, closes exactly to
\[
 2\sup_h\prod_iG(x_i,h).
\]
The reverse attainment uses the seed \((h,h,x_3,x_4)\), so this is an exact certificate-class closure. The cited critical hub-envelope ceiling then applies in its stated fixed separated-profile geometry. It is not an upper bound on all possible fourth-cumulant seeds or on \(\Gamma\). A separately established strong separated seed remains legitimate input to the full-correlator transport inequality.

Directly reopened Duminil-Copin–Panis (1.7) gives the actual all-direction \(G(a,z)\gtrsim R^{-2}\) for an \(O(R)\) displacement. Thus the new transport improves nearest-neighbor path costs from exponential to polynomial: \(R^{-2}\) per unnormalized moved leg, or \(R^{-4}\) for the displayed normalized move. The independently rederived smooth average gives
\[
 D_R\ge c\left(\frac{b_RR}{b_rr^3}\right)^4D_r.
\]
The unconditional repeated-source/star specialization yields \(D_R\gtrsim b_R^4R^6\), matching the previously credited source-star order rather than improving its power. Pair denominators telescope in a sequence of normalized moves. These are useful actual-law comparisons, but homogeneous positive transport supplies no missing additive amplitude.

## 6. Review boundary and next original-model gap

The current-localization review covers distinct marks only; the canonical unchanged arbitrary-label proof and the existing OC-specific checks supply the relevant repeated-mark formulation. The operator review independently covers its stated radial/critical sections and canonical normalization; its earlier finite operator audit is credited, not reproduced as a second new historical audit. The endpoint-spread addendum is explicitly a research-lead review. The transport review covers finite coefficients, the allowed positive operations, critical powers and the imported hub-budget scope. Those distinctions have been preserved here.

This intake found no blocking algebra or limit-order error in the newly reconstructed statements. It did not reopen the complete susceptibility-growth proof, complete hub-budget history or every primary correlation proof. The direct primary read was confined to the two stated Duminil-Copin–Panis bounds; no numerical test was run.

For the original task, this is a stronger reason to stop seeking a bubble-only upper bound for union-component occupation in source-containing windows. It also clarifies why a product numerator remains insufficient even with an exact divisor. The new endpoint and source-transport estimates give no positive amplitude, no \(\Gamma\) lower bound, and no bulk-to-plane count-entropy transfer. Progress still needs genuinely collective shifted fourth-kernel information, a different correctly normalized witness such as an intersection or pivotal statistic with a valid comparison, or the ordinary-fold common-record/order estimate. No original O1–O5 obligation is closed.
