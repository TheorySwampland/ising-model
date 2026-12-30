# Independent review of component containment and reflected Hilbert tails

Adopted in Ising 3.3.3, batch 71. The complete frozen 294-LF independent nonauthor review is unchanged below; it is the one new independent review of CT. The reviewer’s older IH/PD/D/HG/CS authorship is disclosed in the text. Root and current remain CT authors. [Source audit and reading scopes](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/component-spatial-tail-source-audit.md); [exact originals and reversible adoption map](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/component-spatial-tail-intake/frozen-manuscripts.json).

2026-10-08 UTC. Unit **Ising 3.3.3**. Reviewer: **retained_profile_continuation**. Authors of CT: **current_six_degree_continuation and root**.

**Verdict: PASS for CT1–CT15 in the exact scopes stated in the frozen author v1. No mandatory mathematical correction was found.** The original complete pair-source-plus-vacuum component has an unnormalized spatial escape bound \(CB^2/M\), uniformly in every sufficiently large real Gaussian width and in the specified containing finite free graph. The actual whole-plane component coordinates have mean squared tail \(CB^2M^{-1/2}\), hence \(L^2\) norm tail \(CBM^{-1/4}\). The separate NW application identifies an already bounded outer-volume quantity with its literal expectation under the established infinite original law; its defect estimate remains restricted to the original SQ scales.

The new spatial estimates do not require Binder vanishing. They do not prove recovery of microscopic plane information from a sparse or Gaussian record in the required \(R\)-first order, a native positive-information floor, or the original non-Gaussian conformal scaling-limit theorem.

## R1. Reviewed objects, roles, and actual reading boundary

The reviewed author v1 is **component-containment-and-reflected-hilbert-tails.md**, frozen at **2026-10-08 12:20:14 UTC**: **20,354 UTF-8 bytes / 241 LF**, SHA-256 **7220fce0a2e67387e7dea7e3ac6253e5d3f148f1fc21e90ca60344954e847977**, Git blob **7b352b51a8e433be6f0793bae165fdeaf47615cc**. Its source intake is 8,603 bytes / 58 LF; primary scope is 3,965 bytes / 83 LF; ledger is 28,422 bytes / 613 LF; freeze is 8,288 bytes / 221 LF. I independently fetched all five exact objects, recomputed bytes, LF, SHA-256 and Git blob identities, and read their complete contents. The companion reviewer ledger preserves every identity.

I did not read or contribute to the new CT argument before its explicit freeze. Root and current are its authors and are not independent reviewers. I authored the older IH precursor, together with earlier PD, D, HG and CS work in this research chain. That upstream authorship is disclosed; this CT review is not another independent review of those results. The lost old IH body remains unrecovered. The new 648-LF IHR reconstruction is current's separately written text, and its complete independent review is by review_native_initial_cost. Neither my old authorship nor the old IH review substitutes for that new review.

The actual CT source reading was bounded as follows. Every one of the nineteen listed source objects was freshly fetched and its complete identity matched; fetching a full blob does not expand the textual reading range.

| Source objects | Fresh textual scope in this review | Use and restriction |
| --- | --- | --- |
| [FE][FE] / complete [FER][FER] | All 215 / 139 LF | Fixed-source full-count and complete-component convergence; the finite reflected free-graph screen |
| [ID][ID] / complete [IDR][IDR] | All 260 / 146 LF | Original summable marked law, finite holes, and bounded descendants of actual random finite components |
| [OL][OL] / complete [OCR][OCR] | All 347 / 301 LF | Full Gaussian source and occupied-record passage; OCR also discusses OA, whose separate manuscript is not a CT premise and was not fetched here |
| [WSO][WSO] | All 360 LF | Only its unconditional finite screen (7)–(11) is a CT input; later white-tangent conclusions are not adopted |
| [NCL][NCL] / its [self-review][NCLR] | All 369 / 37 LF | Prior all-scale localization and exact native-record TV; the second document is explicitly an author self-review |
| [TP][TP] / [TPR][TPR] | LF 1–155 of each, out of 361 / 367 | MMS averaging, free critical passage, and the sliding input; not a complete audit of their later contact and orbit results |
| [QT][QT] / complete [QTR][QTR] | All 374 / 300 LF | Exact SQ and far-field attribution, and distinction between the selected near-field theorem and all-scale inputs |
| [NW][NW] / complete [NWR][NWR] | All 388 / 273 LF | Actual finite four-point and two-visit identities, and the unchanged same-SQ covariance-deletion budget |
| [RS][RS] | All 375 LF | Complete finite squared-plane coefficient comparison, Eq. (8), and its reflected screen |
| IHR raw / [published IHR][IHR] / complete IHRR raw | All 648 / 650 / 329 LF, with exact deduplication | New fixed-source and actual whole-plane proof, and its separate nonauthor review |

For IHR, removing precisely published LF 3–4 gives the complete raw 648-LF body byte for byte. I read that raw body, the additional adoption banner, and the full NI review. This verifies the actual publication binding; it does not recover or identify the lost old IH body. The nineteen objects are at the immutable pins recorded in the ledger. Their common snapshot and full-tree checks are the author's separately recorded checks; my new verification is exact blob retrieval and identity comparison, not a newly claimed full-tree audit.

I freshly opened the official [ADC v4 HTML][ADC], whose header identifies v4 of 17 June 2021. The actual displayed reading includes the entire MMS Proposition 5.1 and immediate comparison at renderer LF 655–680, the complete sliding Theorem 5.6 at LF 825–832, and its displayed proof LF 833–872, with the recorded surrounding passages. The needed published \(d>2\), \(\beta\le\beta_c\) theorem is retained as a primary input. This is not a full-paper or fresh complete spectral-transfer audit. ADS critical continuity/current uniqueness and DSS finite comparison retain their established, explicitly reviewed FE/IHR source chains; I did not relabel those papers as newly reopened in this CT review. Primary-record hashes identify exact tool returns, not full original HTML or PDF bytes.

## R2. Original current law and all normalizing factors

Every present lattice edge has the original coupling \(\beta_c\). The normalized finite spin partition \(Z_H=2^{-|H|}\sum_\sigma e^{\beta_c\sum_e\sigma_e}\) equals the vacuum-current partition. Deleting incident interactions leaves normalized isolated-spin factors equal to one. Thus, for every fixed finite \(C\),
\[
a_{C,H}=Z_{H\setminus C}/Z_H=E_{\mu_H}L_{C,H}\longrightarrow E_\mu L_C=a_C.
\]
Here \(L_C\) cancels every incident edge exactly once. Infinite quantities are local expectations, not infinite partition quotients.

For ordered marks \(x,y\), extracting their complete connected union component leaves two independent vacuum partition sums in the complement. Multiplying the endpoint density \(b_xb_yG_H(x,y)/V_H(b)\) by the original two current probabilities cancels the pair-source normalizer. The unnormalized component mass is therefore precisely
\[
b_xb_yW_{xy}(C)\bigl(Z_{H\setminus C}/Z_H\bigr)^2.
\]
The same formula passes to the original infinite law through FE/ID. When \(x=y\), the source parity is empty but the physical root remains; the singleton internal weight is one. All diagonal terms therefore remain in the variance and escape masses.

FE proves fixed-source complete marked integer-record convergence, not only vertex-set or occupation-cylinder convergence. ID10 then truncates the summable endpoint tuple coefficients, passes each finite source sector, and controls the remaining coefficient tail uniformly. This gives the exact complete marked-law TV statement recalled in CT, together with
\[
\sum_C W_b(C)a_C^2=V(b).
\]
The state space includes the ordered endpoints, finite connected component, and both internal integer-count records, with zero crossing counts implicit in completeness. The statement does not assert TV convergence of both entire infinite current configurations.

For every fixed finite hole, ID's positive finite edge-zero event and local spin reweighting identify the actual free induced-complement law. In particular \(G_{H\setminus C}\to G_{\mathbb Z^3\setminus C}^{\,f}\) entrywise, with zeros on removed coordinates. This is the descendant used in CT13–CT15. It is not a spin posterior after revealing a current record.

## R3. All-real far-field estimate: CT1–CT3

I reconstructed the passage from the all-scale inputs themselves. MMS gives \(G(z)\le C\chi_r/r^3\), \(r=|z|_\infty\), by comparing \(G(z)\) with all covariances in a cube whose radius is a fixed fraction of \(r\), and then counting its order \(r^3\) vertices. The fixed small-distance threshold is absorbed into \(R_0\).

ADC Theorem 5.6, Eq. (5.24), applies to the nearest-neighbor ferromagnet in every \(d>2\), including \(d=3\), at every \(\beta\le\beta_c\). At the fixed positive \(\beta_c\), its factor \(1/\beta_c\) is a model constant. No four-dimensional Gaussian scaling theorem from that paper is used.

For real \(R\ge R_0\), set \(m=\lfloor R\rfloor\ge R/2\). On \(Q_m\), \(w_R\ge e^{-3/2}\), so \(\chi_m\le e^{3/2}\lambda_R\). If \(r=|z|_\infty\ge R\), then \(r\) is an integer and the sliding inequality gives
\[
G(z)\le C\frac{\chi_r}{r^3}
\le C\frac{\chi_m}{m^2r}
\le \frac{C\lambda_R}{R^2(1+r)}.
\]
The replacement of \(r\) by \(1+r\) changes only a fixed factor. This proves CT3 at every real \(R\ge R_0\). There is no invocation of \(\lambda_R\ge cR^{3/2}\), no new selected subsequence, and no inference from QT's selected near-field theorem. TP's critical free passage is the justified exchange of two increasing suprema; no periodic-state identification is needed for that particular MMS input.

## R4. Full Gaussian normalization: CT4–CT5

At every real \(R\ge1\), lattice Gaussian sums give \(W_R\asymp R^3\). The covariance sequence \(G\) has a positive spectral measure. The Fourier series of \(w_R\) is nonnegative by Gaussian periodization. Therefore \(F_R=G*w_R\) is positive definite and \(|F_R(x)|\le F_R(0)=\lambda_R\). Since its summands are nonnegative, \(0\le F_R(x)\le\lambda_R\), and \(V_R=\sum_xw_R(x)F_R(x)\le W_R\lambda_R\).

For the lower comparison, complete the square:
\[
(w_R*w_R)(z)
=e^{-|z|_2^2/(4R^2)}
  \sum_y e^{-|y-z/2|_2^2/R^2}
\ge cR^3 w_R(z).
\]
The shifted sum has at least \(cR^3\) terms of uniformly positive size, uniformly in its shift and real \(R\ge1\). Sum against \(G(z)\ge0\) to obtain \(V_R\ge cW_R\lambda_R\). These are the original bulk Gaussian normalizers. No deletion-dependent variance, compact-window variance, or plane precision norm is substituted.

For any deterministic \(0\le b_R\le Bw_R/\sqrt{V_R}\), entrywise positivity implies \(V(b_R)\le B^2\). No lower variance follows from this envelope, and none is needed in the unnormalized CT6. The zero source and a finite restriction with zero mass have the undivided zero interpretation.

## R5. Source truncation without changing the experiment: CT7

Fix real \(R\ge R_0\), \(M\ge4\), and set \(n=\lfloor MR\rfloor\), \(m=\lfloor MR/2\rfloor\), \(d=b_R\mathbf1_{Q_m}\). Nonnegative source coefficients give \(W_{b_R}(C)-W_d(C)\ge0\) for every \(C\). Its total mass, rather than a separately renormalized probability, is exactly \(V(b_R)-V(d)\). Bilinearity and positivity yield
\[
V(b_R)-V(d)=G(b_R-d,b_R+d)
\le 2G(b_R-d,b_R)
\le \frac{2B^2\lambda_R}{V_R}\sum_{x\notin Q_m}w_R(x).
\]
For a finite containing graph the identical argument first uses \(G_H\), with source restricted unchanged to \(H\), then uses \(0\le G_H\le G\). Since \(d\) is supported inside \(H\), all expressions have the prescribed source coefficients.

The rounding is safe: \(MR\ge4\) implies \(m\ge MR/4\). Outside \(Q_m\), split the Gaussian exponent in half to obtain
\[
\sum_{x\notin Q_m}w_R(x)
\le e^{-M^2/64}\sum_xe^{-|x|_2^2/(4R^2)}
\le CW_R e^{-M^2/64}.
\]
CT4 then gives the \(CB^2e^{-cM^2}\) source-tail cost. This controls the tail contribution of \(W_b-W_d\) by its complete nonnegative total. There is no division by \(V(d)\), so an arbitrarily small or zero truncated target causes no failure.

## R6. Uniform finite-free reflection and the whole component: CT8–CT9

The inherited WSO11/FE11 inequality is an unnormalized statement. For a source supported in \(Q_m\), and a finite induced free graph \(H\) containing \(Q_n\) and its external vertex boundary, it bounds the mass of components exiting \(Q_n\) by twice the sum of the six reflected spin bilinear forms. Its finite proof has the following order.

For every component wholly inside \(Q_n\), the internal coefficient is unchanged by additions outside that cube. The complement/full partition ratio decreases under each exterior ferromagnetic edge addition, since its logarithmic derivative is a deleted-domain covariance minus the full-domain covariance. The full source covariance increases. Hence the unnormalized exit mass increases under those additions. Embed \(H\) in one sufficiently large even torus and apply all six reflections there, each with both fixed vertex planes. The source lies in the required half for every reflection. Critical Gibbs uniqueness passes the finitely many reflected spin correlations to the prescribed infinite state. Neither a current FKG assertion nor six incompatible free reflection-centered boxes is used.

For the closed \(Q_n\), the relevant face planes are \(x_j=\pm(n+1)\). For \(x,y\in Q_m\),
\[
|x-\theta y|_\infty\ge2(n+1)-2m\ge MR.
\]
Thus CT3 and the unchanged source envelope give, for each of the six terms,
\[
G(d,\theta d)
\le \frac{C\lambda_R}{MR^3}\left(\sum_xd_x\right)^2
\le \frac{C\lambda_R}{MR^3}\frac{B^2W_R^2}{V_R}
\le CB^2/M.
\]
The six faces and the screen's factor two are absorbed into one model constant. Coincident ordered marks are covered by the same unnormalized screen; no diagonal was removed.

Adding the source-tail cost proves CT6 uniformly for every finite graph in its stated class. This class contains no holes inside \(Q_n\); the theorem does not claim the same estimate for an arbitrary punctured or pinned graph. At fixed \(R,M,b_R\), the existing complete-record TV, together with convergence of the total source variance, passes the same unnormalized bound to the infinite law. The uniform finite estimate already exists before this passage, so no \(R\)-dependent outer threshold is exchanged with a scale limit.

For \(b_R=w_R/\sqrt{V_R}\), \(V(b_R)=1\) and the normalized source law equals \({\cal Q}_{w_R}\), proving CT9. For general nonzero CT5 sources the probability estimate must be divided by their actual \(V(b_R)\). CT correctly retains that factor and requires a variance floor for a uniform probability assertion. It does not apply the canonical probability bound to a vanishing-variance envelope target.

## R7. The actual squared plane law: CT10

Now \(b_R\) is supported in \(D=\{x_1>0\}\), with \(P=\{x_1=0\}\). A contributing connected component that avoids \(P\) is wholly in \(D\). CT10 is restricted to such components.

For each fixed \(C\subset D\), IHR proves the actual conditional product of the two halfspaces given the entire microscopic plane. Its proof first controls every finite local halfspace kernel uniformly over the complete plane pattern and all compatible outer fields, using finite DSS and vanishing critical plus magnetization; it then applies finite DLR before averaging the correlated outer patterns. This is the necessary whole-plane input. Finite reflection and local spin convergence alone would not identify that conditional product.

Given the plane, \(L_C\) and \(L_{\theta C}\) are independent with equal conditional means. No nearest-neighbor edge joins the two open halves, so their incident-edge sets are disjoint even when they meet common plane vertices. Hence \(L_CL_{\theta C}=L_{C\cup\theta C}\), and
\[
E_\mu(r_C^P)^2=E_\mu L_{C\cup\theta C}=a_{C\cup\theta C}.
\]
There is one full-box deletion expectation on the right, not its square.

I also reconstructed RS Eq. (8) in its exact finite law. The plane marginal is \(q(\eta)Z_D(g^\eta)^2/Z_H\). For \(U\subset D\), the boundary polynomial \(p_U=Z_U(g^\eta)/Z_U(0)\) has nonnegative Walsh coefficients. The polynomial \(p_D-p_U\) has nonnegative coefficients by zero-field domain GKS and the additional nonnegative edge expansion terms. Their product has nonnegative mean under the ferromagnetic zero-field plane weight \(q\). Restoring constants gives
\[
E(r_{C,H}^{P_H})^2\le s_{C,H}^D E r_{C,H}^{P_H}
=s_{C,H}^D a_{C,H}.
\]
This is an averaged comparison in the original squared plane marginal, not a pointwise bound in arbitrary signed boundary fields.

IHR's fixed-\(C\) uniform-kernel argument passes the left side under changing plane marginals: approximate by one fixed finite halfbox cylinder, then use its uniform error under both laws. The right factors are fixed local deletion expectations. Consequently the limit is exactly \(E(r_C^P)^2\le s_C^Da_C\). The free-halfspace ratio \(s_C^D\) exists through the free spin limit; no new infinite halfspace current probability is required. No estimate uniform in all large \(C\) is hidden in this fixed-component passage.

## R8. Fatou, tail Cauchy–Schwarz, and the two exponents: CT11–CT12

In each finite free halfbox, the complete current expansion for the restricted source equals its variance. For every fixed finite \(C\subset D\), the internal coefficient becomes exactly \(W_{b_R}(C)\), and its ratio tends to \(s_C^D\). Absolute summability at the fixed \(R\) passes the spin variance. Fatou therefore gives only the inequality needed:
\[
\sum_{C\subset D}W_{b_R}(C)(s_C^D)^2
\le V_D^{\,f}(b_R)\le V(b_R)\le B^2.
\]
The second comparison uses nonnegative coefficients and zero-field GKS. Equality in the first relation is unnecessary. In particular no assertion of complete finite-component mass for an independently introduced infinite halfspace current model is used.

For the spatial tail \(\mathcal T=\{C\subset D:C\not\subset Q_{MR}\}\), the preceding comparison and CT10 give
\[
\begin{aligned}
\sum_{\mathcal T}W_{b_R}(C)E(r_C^P)^2
&\le\sum_{\mathcal T}W_{b_R}(C)a_Cs_C^D\\
&\le\left(\sum_{\mathcal T}W_{b_R}(C)a_C^2\right)^{1/2}
     \left(\sum_{\mathcal T}W_{b_R}(C)(s_C^D)^2\right)^{1/2}\\
&\le (CB^2/M)^{1/2}(B^2)^{1/2}
\le CB^2M^{-1/2}.
\end{aligned}
\]
The first factor is bounded by the full-space unnormalized escape mass CT6. All coefficients are nonnegative, so the countable sums and this weighted Cauchy–Schwarz are valid without any matrix order for \(W(C)\).

IHR identifies \(v_R=(\sqrt{W_{b_R}(C)}r_C^P)_{C\subset D}\) with the component coordinates of its actual Hilbert vector. Nonnegative Tonelli gives the mean squared norm exactly as the displayed sum. Taking one square root proves
\[
E\|v_R^{\rm out}(M)\|_{\ell^2}^2\le CB^2M^{-1/2},
\qquad
\|v_R^{\rm out}(M)\|_{L^2(\mu;\ell^2)}\le CBM^{-1/4}.
\]
The two exponents and the powers of \(B\) are correct. This is a tail of component coordinates; it does not append the scalar conditional-mean coordinate or components hitting \(P\) to the index set.

## R9. What this localization does and does not pay

The previous IHR proof paid a qualitative outer tail with its complete full-box component mass; CT replaces that particular spatial estimate by one uniform in real Gaussian width and envelope source. It therefore supplies a substantive quantitative application. The fixed-\(C\) conditional passage itself remains exactly the one already proved in IHR.

A fixed macroscopic cube still contains an increasing number of microscopic coordinates and internal component records. Its containment does not provide uniform finite-dimensional approximation of their full Hilbert laws. Nor does the displayed squared-plane coordinate estimate pay arbitrary conditional likelihood costs after an actual finite or random pin set. Components hitting the unobserved part of the plane are especially outside the coordinate set controlled by CT11.

Consequently CT does not make IHR's fixed-\(R\), strength-to-infinity theorem uniform in \(R\). It does not bound the actual likelihood growth needed for sparse/noisy recovery. The distinction between an all-real spatial window estimate and the required order \(\lim_{M\to\infty}\limsup_{R\to\infty}\) of observation-strength residuals is preserved.

## R10. Bounded descendants under the original law: CT13

Fix the original \(b,q\in\ell^1\), nonnegative, with \(V(b)>0\), before taking any outer limit. Extend every finite complement covariance by zero on deleted and absent coordinates. Domain GKS gives entrywise
\[
0\le B_{C,H}(i,j)\le G_H(i,j)\le1,\qquad
0\le B_C(i,j)\le G(i,j)\le1.
\]
No Loewner order for these difference matrices is needed or implied.

At fixed finite \(C\), ID's finite-hole spin construction gives convergence of each covariance entry. If both observer indices are restricted to a finite \(J\), the corresponding finite sum converges. The discarded terms obey, uniformly in \(C,H\),
\[
\sum_{i\notin J\ {\rm or}\ j\notin J}q_iq_jB_{C,H}(i,j)^2
\le2\|q\|_1\sum_{i\notin J}q_i.
\]
Thus \(\Gamma_{C,H}(q)\to\Gamma_C(q)\) for each fixed \(C\), with common bound \(\|q\|_1^2\).

Let \(\nu_H,\nu\) be the complete marked-law distributions. Their TV convergence comes from the existing ID theorem. Extend the descendant functions arbitrarily but boundedly on impossible finite-\(H\) records, using \(H\setminus C\) as needed. Then
\[
|E_{\nu_H}\Gamma_H-E_\nu\Gamma|
\le2\|q\|_1^2\operatorname{TV}(\nu_H,\nu)
   +E_\nu|\Gamma_H-\Gamma|\longrightarrow0.
\]
The second term is bounded convergence on the countable limiting record law. This is the full descendant passage, not just convergence at a preselected hole. It requires no common deterministic outer threshold for all random \(C\). Source normalization remains the actual \(V_H(b|_H)\), tending to the same positive \(V(b)\), and \(q\) is not retuned with the outer box.

## R11. The retained finite NW identities and physical repeats: CT14

I freshly read NW and its complete independent review and independently rebuilt the identities used here. In the finite signed-field variance expansion, spin flip at zero field gives \(\partial_i r_C(0)=0\) and
\[
\partial_i\partial_jr_C(0)=-a_CB_C(i,j).
\]
Twice differentiating \(\operatorname{Var}_hX_b=\sum_CW_b(C)r_C(h)^2\) therefore yields
\[
\kappa_4(X_b,X_b,\sigma_i,\sigma_j)
=-2\sum_CW_b(C)a_C^2B_C(i,j).
\]
Division by the original \(V\), then contraction against \(b_ib_j\), gives NW18–NW19 with their factor two and the actual restricted-complement variance.

For completeness, the second-order filtering calculation in NW also has the required coefficients. At zero field, the deleted/full mean difference \(d_i^C\) vanishes and its derivative in field \(j\) is \(-B_C(i,j)\). For \(\rho_C=W_b(C)r_C^2\), the exact actual-output drift is
\(\rho_C[\sum_iq_i(d_i^C)^2-q(C)]\). Its second mean derivative at zero is consequently
\[
(E\rho_C)''(0)=W_b(C)a_C^2
 \left[q(C)^2+\sum_{i,j}q_iq_jB_C(i,j)^2\right].
\]
The diffusion terms that might produce extra products vanish at zero by spin flip. Independently the original posterior covariance \(c_i=\operatorname{Cov}(X_b,\sigma_i\mid Y)\) starts at \(F_i\), has zero initial third-cumulant diffusion, and drift \(-\sum_jq_jF_jG_{ij}\). Differentiating the true MMSE identity gives
\[
-P_G''(0;X_b)=2\sum_{i,j}q_iq_jF_iG_{ij}F_j.
\]
Equating the complete component sum with that MMSE proves NW20. The identity is a quadratic polynomial for all nonnegative \(q\), so coefficient comparison gives NW21, including repeated query labels.

At \(i=j\), the complement spin variance is one exactly when \(i\) survives and zero when it is deleted. Thus \(B_C(i,i)=\mathbf1_{\{i\in C\}}\), and the left side of the point identity is \(2{\cal Q}_b(i\in C)\). The resulting occupation identity is exactly \(F_i^2/V\). Repeated source slots also remain in the cumulant expansion and need no separate exclusion.

CT13 passes \(B_C\) and its square; record TV passes the indicators; fixed-\(\ell^1\) spin convergence passes the cumulants and source contractions. Observer contractions are dominated by their fixed summable coefficients. This proves all four actual infinite-law identities in CT14 without introducing a new infinite current construction or changing the finite NW law.

## R12. Same-SQ defect budget and the unchanged bulk rate: CT15

NW28 already supplies the stated finite-outer limsup. Its proof has a separate SQ input and is not part of the all-real deduction CT3. I checked its normalization and truncation mechanism because this separation is essential.

For the complete Gaussian source at a fixed SQ radius, put \(a=\lambda_R/W_R\), \(\mu_R(i)=w_R(i)/W_R\), and \(c(i,j)=E_{\cal Q}B_C(i,j)/a\). The fourth-cumulant identity and GKS give \(0\le c\le C\) and \(\int c\,d\mu_R^{\otimes2}\le C\delta_R\). Since \(B_C^2\le G B_C\) entrywise, the SQ spatial envelope with weak-\(L^2\) kernel tail gives
\[
E_{\cal Q}\Gamma_C(w_R/\lambda_R)
\le C\int K_Rc\,d\mu_R^{\otimes2}
\le C(L\delta_R+L^{-1}).
\]
Taking \(L=\delta_R^{-1/2}\) gives \(C\sqrt{\delta_R}\); at zero defect the nonnegative mean of \(c\) makes the same conclusion immediate. The pointwise infrared envelope has weak-\(L^3\) scale \(\rho=R^2/\lambda_R\), yielding the alternate \(C\rho\delta_R^{2/3}\) bound. The finite proof keeps the full \(\mu_R\), extends finite differences by zero, and only needs \(V_{R,H}\ge V_R/2\) on a sufficiently large outer tail at this fixed \(R\).

CT13 identifies the limit of the left side with the exact existing infinite \({\cal Q}_{w_R}\) expectation. It does not change the constant, rate, or source calibration in NW28. Specifically \(q=w_R/\lambda_R\) is the original **bulk** rate, not \(w_R/\lambda_R^{\rm pl}\). A plane substitution can have a growing normalization ratio and is not permitted by this result.

The conclusion neither assumes nor proves that \(\delta_R\to0\). If a previously specified same-SQ branch has that property, it gives the stated averaged covariance-deletion smallness on that branch. It supplies no true deleted-output \(\chi^2\) bound, positive-time likelihood budget, or order-\(tV\) native information lower bound.

## R13. Attribution and limits of certification

The full original law and summable extension are credited to FE/ID, with OL's separately proved full-source record passage. The finite free-graph reflection screen is WSO/RS/FE input. NCL already combines reflection, sliding infrared control and positive-source normalization for its compact native parity record, including exact free-box TV. CT's explicit attribution is accurate; no all-scale novelty claim can be based merely on the selected-scale scope of QT. OL26's weighted intensity tail is correctly distinguished from escape of any part of a complete component.

The plane transfer uses the exact existing RS coefficient inequality and IHR's fixed-\(C\) actual conditional law. The new quantitative contribution is its application to the all-real, full-Gaussian-envelope unnormalized tail. The NW appendix is an actual-law identification of existing finite estimates, not a new visit inequality. Reading a complete accompanying review is not an extra independent vote for that older result, and NCLR remains a self-review.

No graph enumeration, simulation, old checker, finite current-count truncation, or numerical search was run or needed in this review. The analytic proof treats the infinite events through the actual established complete-record laws and explicit ordered limits. Byte and source-identity checks serve provenance, not as mathematical evidence.

## R14. Complete disposition

| Author range | Independent reconstruction | Disposition |
| --- | --- | --- |
| CT1–CT3 | Original Gaussian definitions, integer sliding theorem, MMS and real-radius rounding | Pass for all real \(R\ge R_0\) |
| CT4–CT5 | Positive Gaussian convolution, original \(V_R\), and nonnegative envelope without a variance floor | Pass |
| CT6–CT9 | Unnormalized source tail, common-torus finite-free screen, all marks, uniform geometry and fixed-\(R\) passage | Pass; general probability bound retains \(V(b_R)^{-1}\) |
| CT10 | Actual squared plane marginal, uniform fixed-component passage, one union-deletion expectation | Pass only for \(C\subset D\) |
| CT11–CT12 | Finite halfbox Fatou bound and weighted tail Cauchy–Schwarz | Pass; mean square \(M^{-1/2}\), norm \(M^{-1/4}\) |
| CT13–CT14 | Original countable complete law, bounded random descendants, cumulants and repeated-label two-visit identity | Pass at fixed summable source/rate |
| CT15 | Literal infinite expectation of NW28 with original bulk rate | Pass on original SQ only |
| Final scope | No sparse/noisy \(R\)-first recovery, native floor, or original conformal-limit solution inferred | Correctly open |

**Required mathematical changes: none.** This exact new application is suitable for adoption with the present full independent review. The author v1, its four companion artifacts, all existing source blobs and all old freezes remain unchanged. The reviewer manuscript, ledger, identity protocol, primary retrieval capture and freeze are separate new exact UTF-8 blobs; no tree, commit, reference, peer path or external discussion is modified by this review.

[ADC]: https://arxiv.org/html/1912.07973v4#S5.SS3
[FE]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-source-current-exhaustion.md
[FER]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-fixed-source-current-exhaustion.md
[NW]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md
[NWR]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-review.md
[QT]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sq-plane-trace-and-profile-height.md
[QTR]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-sq-plane-trace-and-profile-height.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[IDR]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-summable-critical-current-deletion.md
[OCR]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-occupied-source-components.md
[OL]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/occupied-branch-local-mass.md
[WSO]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit/work/white-source-occupation.md
[TP]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/two-point-kernel.md
[TPR]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-two-point-kernel.md
[NCL]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md
[NCLR]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-native-component-localization.md
[RS]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit/work/reflected-current-screen.md
[IHR]: https://github.com/TheorySwampland/ising-model/blob/40103922a67f8efc16cd962fcb676396711ec181/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-plane-hilbert-reconstruction.md
