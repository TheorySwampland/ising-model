# Defect 047b: four smooth legs, planar twist cost, and source-law scope

Read-only audit by Ising 3.3.1's geometry worker. Snapshot: **TheorySwampland/ising-model, 047b2744f581ba861fe41424c559588792a20d72**. All files below were fetched through the GitHub plugin at this exact commit. No repository file or peer file was modified. This is scratch evidence for the next research decision; it does not amend the frozen F5 audit.

## Finding

The new allocation theorem supplies a valid **actual, undefected-model four-smooth-source lower certificate**, with no assumed fourth cumulant in its right side. The six-partition cancellation and the conditional connector product are substantive. The required critical-scale lower bound for that certificate is still missing. The companion diluted bond-response theorem also leaves a collective positive lower bound unproved.

The prism theorem genuinely improves the original critical planar twist to perimeter times logarithm. The translated-step theorem supplies an actual allocation-slice entropy bound. Neither theorem controls the relative entropy between our bulk-source current-component count law and the plane-source current-component count law. In fact the full-spin relative entropy from the untwisted model to the finite-patch twisted model still has an area-order asymptotic; its exact calculation is recorded below.

No nonzero limiting fourth amplitude for four prescribed smooth tests, original source-scale physical deletion loss, or full non-Gaussian/conformal limit has been established by these new files.

## Exact intake and actual reading scope

All paths in this table are relative to research/critical-3d-ising-conformal-limit-defect/.

| File | Git blob | This audit |
|---|---|---|
| work/smooth-bulk-allocation.md | 48198d0e86364ef8c23ef8ec5c84163752fdbd06 | Entire 323 lines; independently reconstructed (5)–(24), normalization and fixed-test passage |
| msg/smooth-bulk-allocation.md | 18902db3ed0ddc6a819ca811701d1ab9225d61de | Entire 50 lines |
| work/smooth-bulk-response.md | 4572aada6509f7402ae488ee53060e42696040f6 | Entire 311 lines; reconstructed response algebra, contraction/dilution, optimization and mesh powers |
| msg/smooth-bulk-response-review.md | cdd083734cc1903d701819428a22d11beced8ff0 | Entire 141 lines |
| work/planar-free-energy-fold.md | a6a1fac386722f928dfa155d31286af5ef62bd93 | Entire 221 lines; submodularity/concavity and obstruction scope checked; no fresh cactus enumeration |
| msg/planar-free-energy-fold.md | 1ae2eb628026451deaeeb68b45d0d75244d323cc | Entire 15 lines, a historical report superseded on growth order by the prism theorem |
| work/planar-prism-bound.md | 61fd10a1eeda166376cb027dc6b5f377ce35e992 | Entire 262 lines; independently reconstructed (4), (10)–(15), gauge and endpoint passage |
| msg/planar-prism-bound.md | 548d1f50303c8ad39c60cdd8177d3cb6d8c1eba4 | Entire 60 lines |
| work/boundary-step-response.md | f7745797f6bedbd3261a267c09e5415edb12da13 | Entire 357 lines; profile, integrated response, transport and entropy constants reconstructed |
| msg/boundary-step-response.md | ad2e7231bebc6a2b74ec2a8fa4588dd610737972 | Entire 89 lines |
| work/bulk-bridge.md | d004aebf01fea2a2b307fb3a958d2ccfa93e9450 | Exact diff against old blob 36b60d1ae3ce4c3704828ceac5a72082e7081c35: only two new navigation lines, both read; no new full historical re-audit |
| work/vector-contact-response.md | a8fe0fc0cb1d72e07e5c20a1dc2fdb9959e0edff | Exact diff against old blob 0db6346634a7f9fa7b39bd0badd3a541de23f190: only two new navigation lines, both read |

The allocation companion is a report describing independent reviews, not a separate line-by-line reviewer document. This audit does not turn those attributions into independently inspected reviewer drafts. The smooth-response review explicitly covers its (10)–(19), retaining the earlier single-bond/primary-source audit.

Additional cached navigation was read only in the stated ranges:

- msg/research-direction.md: headings and current response/transport/prism continuation, principally lines 78–102.
- output/status.md: headings and current boundary-step/smooth-source/next-estimate sections, principally lines 196–228 and 274–284.
- work/local-noise-obstruction.md: lines 1–49 and 160–172.
- work/line-distribution-limit.md: lines 1–35 and 156–178.
- work/longitudinal-filter-obstruction.md: lines 1–70 and 139–200.

Those last three concern auxiliary one-dimensional contact/displacement observables. Their full proofs and their historical scalar CLT/moment inputs were not re-audited here. They yield no new bulk-source amplitude claim.

The raw, exact cache is **peer-read/defect-047b-source/cache.json**, in the requested [{path,sha,content}] format, with 17 entries. The adjacent **manifest.json** records each SHA256, Git blob, byte/line count and raw-file path. Every UTF-8 content has been checked both against its materialized raw file and against SHA1("blob "+byte_length+NUL+bytes). The two exact old-prefix diffs are saved beside that manifest.

Retained inputs, not newly re-proved from primary papers in this audit: the peer's finite allocation FKG theorem; its critical signed-state existence/local stability where used by the step theorem; the spatial critical infrared bound; classical GKS/Lebowitz/FK association; and the finite pointwise LPS Appendix B current bounds imported by the smooth-response note. In particular this audit did not newly reopen LPS arXiv:2405.17353v2 or re-audit its high-dimensional main theorem. The new finite algebra and limit orders below were checked against the complete written files.

## 1. The actual four-source allocation certificate

The finite experiment is the ordinary zero-field free ferromagnet, folded across a bond reflection plane. The half-graph has two identical layers and positive boundary rungs. Conditional on the allocation A, the two colors are independent free Ising models on complementary induced domains, at coupling 2 beta. This is spatial reflection of one ordinary model, not two independent ordinary full-lattice replicas and not the signed twist allocation.

With positive half-space smears A_i and their reflected copies B_i, write S_i=(A_i+B_i)/2 and D_i=(A_i-B_i)/2. The conditional second moments F_ij(A) and G_kl(A) are respectively increasing and decreasing. Conditional zero means eliminate crossed color covariances, so

\[
\mathfrak D_{ij|kl}=-\operatorname{Cov}(F_{ij},G_{kl})
=-\kappa(S_i,S_j,D_k,D_l)\ge0.
\]

To check the six-partition coefficient independently, expand A_i=S_i+D_i and B_i=S_i-D_i. Odd-D cumulants vanish by reflection. In K_12+K_13+K_14, the zero- and four-D terms have coefficient 3 and the six two-D terms have coefficient -1. Subtracting 3 K_empty gives minus four times the sum of the two-D cumulants. Thus author (7) and the Lebowitz consequence (8) are exactly

\[
4\sum_{|P|=2}\mathfrak D_{P|P^c}
=K_{12}+K_{13}+K_{14}-3K_\varnothing,\qquad
-\kappa(A_1,A_2,A_3,A_4)\ge\frac43\sum\mathfrak D_{P|P^c}.
\]

All arguments of each K_I are positive ordinary-spin smears, so its Ursell sign is legitimate. One-reflected cumulants have genuinely canceled; no monotonicity of the fourth cumulant in the rung field is used.

For a deterministic allocation reveal order, conditional Doob orthogonality gives covariance as
sum E[p_i(1-p_i) delta_i F delta_i H], with H=-G. Conditional FKG gives
delta_i F >= E[partial_i F | past] even though partial_i F itself need not be increasing. The difference is precisely
p_i(E_1 F_0-E_0 F_0)+(1-p_i)(E_1 F_1-E_0 F_1), which is nonnegative.
Full allocation odds are bounded by exp(plus/minus 12 beta): at the fold boundary one missing half-graph neighbor is replaced by the rung. Conditional probabilities given only the past stay in that interval, yielding p_i(1-p_i)>=1/(4 cosh^2(6 beta)).

The exact pivot insertion reweights a color graph by the even-neighbor polynomial Q_B. With t_beta=tanh(2 beta),
1<=E Q_B<=q_6=[(1+t_beta)^6+(1-t_beta)^6]/2.
Retaining the two-neighbor terms in its nonnegative GKS covariance yields t_beta^2/q_6 times the separated two-source connector sum. For four distinct marks, the Edwards–Sokal decomposition is the sum of two separated alternate pairing probabilities plus a nonnegative FK covariance. The sources x,y are ordered and connector neighbors u<v unordered; this introduces no additional factor two. Repeated-label terms are discarded only after their nonnegativity is established.

These steps give author (14):

\[
-\kappa(A_1,A_2,A_3,A_4)
\ge \frac{4b_\beta}{3}\sum_{|P|=2}\mathcal I_{P|P^c},
\qquad
b_\beta=\frac{\tanh^4(2\beta)}
{4\cosh^2(6\beta)\,q_6^2}.
\]

Each I is a sum over pivots of the expectation of a **product of two conditional connector expectations given the same reveal past**. Source coordinates in each connector are independently summed. Replacing this by a product of unconditional influences or by probabilities in independent color domains would alter the theorem.

This is an honest geometric lower interface for our original non-Gaussianity objective. It differs from the old mixed-color product slack: the displayed quantity is connected from the start. However, the existing path witness (24) requires specified separated colored paths and has a finite-energy lower factor exponential in their length. At macroscopic separation length is order a^{-1}, so this elementary certificate cannot produce a normalized positive limit. The diagonal term (25) is O(a^{9-4 Delta}) and is zero for disjoint profiles.

Limit order is correct: retain four fixed smooth profiles strictly on one side of a fixed physical reflection; use a_N=(2N+1)^{-1} to realize that reflection exactly on lattice bonds; at each fixed mesh exhaust symmetric free boxes; the local fourth moment converges and bounds the limsup of the nonnegative finite-volume certificate. Only then consider mesh limits. An infinite allocation conditional law is neither asserted nor needed. A positive liminf of the normalized certificate, together with the required moment convergence, would give a nonzero smooth cumulant. Neither input is proved here.

## 2. The diluted smooth-response theorem

The original current source law is normalized P^{x_1 x_2,empty}. Each of the four weights is nonnegative, with pairwise disjoint supports, and all normalizations are held fixed during bond deletion/flip. The conditional-current deletion inequality and the singleton identity
G(x_1,x_2) P(z in C)=G(x_1,z)G(z,x_2)
give author (3), with the correct factor from the endpoint union.

Binary-spin reweighting gives
Delta_e^0 C=t Cov(M_3 M_4,E_e)/(1-t g_e),
Delta_e^- C=tanh(2K_e) Cov/(1-tanh(2K_e)g_e),
and their ratio
gamma_e=(1+t^2-2t g_e)/(2(1-t g_e)).
Since t<=g_e<=1, (1-t)/2<=gamma_e<=1/2. No global sheet ratio is dropped.

In the finite-window interpolation the ordered second-derivative sum has no symmetry divisor. Its repeated-edge term is
kappa(X,E_e,E_e)=-2<E_e> Cov(X,E_e)<=0.
Dropping this term from the subtracted remainder is in the correct direction and leaves only distinct-edge inclusion probabilities p^2. The imported triple-covariance factor 2 cancels the interpolation integral 1/2. The two-current two-hit bound has coefficient 1. The contracted result is exactly

\[
\mathfrak D\ge2p A_{\mathcal E}-2p^2 B_{\mathcal E},\qquad 0\le p\le1.
\]

The maximum is A^2/(2B) for A<=2B, and 2A-2B for A>=2B; B=0 is handled before any quotient. Both A and B have source degree four.

At b_a=c a^{3-Delta}, the actual infrared bound gives F_i<=C a^{1-Delta}. The single-bond witness is O(a^{4-4Delta}) and tends to zero for every candidate Delta<1. For a bounded macroscopic planar window, author (19) yields
A<=C a^{2-4Delta}, B<=C a^{2-4Delta} log(2/a).
These are upper bounds and furnish no positive lower value of A or A^2/B. A partial current-hit deletion is not complete-plane erasure. This theorem therefore offers a second real collective interface, without closing our physical-loss gap.

## 3. What the prism theorem settles

The normalized comparison in prism (4) is valid. Allocation order in fields -h+<=h<=h+ gives S_h>=T_+ and T_h>=T_+, hence
L_+-L_h<=S_+-T_+=M_+.
The comparison uses the cross-layer propagator of the coupled positive reference, not the isolated half-space propagator excluded by the cactus example.

Cutting both layers along a finite prism with trace S makes the signed rungs exactly gauge removable. At the cut endpoint F_R(0)=0. Restoring each paired intralayer edge produces the factor 2 beta. The positive cross-layer propagator is dominated by the full critical G at mirrored separation. The lateral distance is (2r+1,1,0), the cap distance (2R+2,0,0), with P lateral edges at each depth and A cap edges. Therefore

\[
F(S)\le2\beta_c\left[
P\sum_{r=0}^{R}G_c(2r+1,1,0)+A G_c(2R+2,0,0)\right].
\]

The proof stays in symmetric free boxes containing the fixed prism and its full collar. Only the endpoint finite local insertion passes to the critical free-state limit; there is no infinite-volume derivative or infinite-prism gauge operation. With R=floor(A/P), the harmonic estimate yields

\[
F(S)\le\beta_c K_{\rm IR}P[3+\log(1+2A/P)].
\]

Thus square F is O(N log N), and strip pressure is O(log M). Summability of the axial restriction would improve this to a strict perimeter bound, but is not proved. This is a substantial actual critical twist result, while still distinct from a four-spin cumulant or source-count entropy.

### Exact full-spin entropy consequence in the same twist channel

Let S be fixed and finite, E_S its A crossing bonds, and mu+ the original infinite-volume critical free state. In a finite containing free box set
q_{S,Lambda}=Z^S_Lambda/Z^+_Lambda
and
d mu^S_Lambda/d mu+_Lambda=exp(-2 beta_c sum_{e in E_S} sigma_e)/q_{S,Lambda}.
The insertion is bounded above and below by positive constants depending only on this fixed S. Local free-state convergence therefore gives q_S and, for every cylinder observable, the compatible infinite-state reweighting

\[
\frac{d\mu^S}{d\mu^+}
=\exp\left[-2\beta_c\sum_{e\in E_S}\sigma_e+F(S)\right],
\qquad F(S)=-\log q_S.
\]

This defines the full-spin finite-patch twisted law as the local limit of those finite twisted laws. Both densities are bounded at fixed S, so the logarithm and relative entropy formula require no uniform-integrability assumption depending on growing S. The log density is itself a bounded cylinder function. Hence, exactly,

\[
D(\mu^+\Vert\mu^S)
=2\beta_c\sum_{e\in E_S}\langle\sigma_e\rangle_{\mu^+}-F(S)
=2\beta_c g_{\rm nn} A-F(S).
\tag{K1}
\]

Translation and cubic symmetry make g_nn the common ordinary nearest-neighbor two-point function. GKS comparison to one isolated bond gives
g_nn>=tanh beta_c>0.
For an N by N patch, first define each infinite-state finite-patch law as above and only afterwards let N grow. Since 0<=F(S_N)<=C N log N,

\[
\frac{D(\mu^+\Vert\mu^{S_N})}{N^2}
=2\beta_c g_{\rm nn}-\frac{F(S_N)}{N^2}
\longrightarrow 2\beta_c g_{\rm nn}>0.
\tag{K2}
\]

Thus the near-perimeter twist free energy coexists with area-order full-spin relative entropy in this exact channel. This rules out identifying the free-energy upper bound with a small full-spin KL bound. It does **not** supply a lower bound on any count marginal's KL: data processing has the opposite direction, and our bulk-source/plane-source current laws are different experiments altogether.

## 4. The translated allocation-slice entropy is not our count entropy

The boundary-step theorem concerns the signed folded straight twist and its one-unit translation, with allocation I=(1+sigma tau)/2. At depth r, the transverse profile limits are plus/minus g_r=G_c(2r+1,0,0). Thus its variation sums to 2g_r.

Finite partial covariance sums are differentiated in finite folded boxes and integrated over the softened step parameter u before exhausting volume. Positivity permits the remaining infinite sums. The result is an **upper bound**
int_0^1 sum_{y,z} Cov_{nu_u}(alpha_{r,y,0},alpha_{0,1,z}) du <= g_r/beta_c.
The continuous profile response measure dominates that covariance density; equality or a bound at the original endpoint u=0 is not proved.

The monotone allocation coupling attains the coordinatewise minimal disagreement cost, exactly sum_{r<=R} g_r on one longitudinal slice. A physical single-spin flip bounds every finite allocation marginal's log odds by 12 beta_c. The difference of the two log densities is therefore 24 beta_c-Lipschitz in Hamming distance. This proves symmetrized allocation-slice entropy <=24 beta_c sum g_r and affinity >=exp(-6 beta_c sum g_r). The factor 6 uses the entropy/affinity inequality in both directions.

At fixed depth cutoff R, uniform finite-window entropy gives likelihood-ratio uniform integrability and mutual absolute continuity on the infinite transverse strip. R is not sent to infinity under a uniform entropy bound. The whole infinite longitudinal line is not this slice experiment. Coarse graining raises affinity and lowers relative entropy, so an allocation-affinity lower bound cannot be transferred to full spin/Perron affinity.

For our continuation, there is no displayed pushforward, source exchange, or density domination relating these translated allocation laws to Q_uv and the plane-source Q_p count laws. In particular there is no estimate of the C7/C16 dense-count relative entropy at its logarithmic delta scale, and no control of the required original source-scale physical loss. The new ordinary-bulk connector theorem is the relevant candidate for future substantive exploration; the prism/step results should retain their actual but separate source-law labels.

## Recommended handoff

Retain all O1–O5 and the original physical/entropy lower interface as open. Record the prism upper bound as proved and the ordinary-bulk allocation certificate as a new actual finite interface worth considering. A prospective challenger based on it must explicitly seek a normalized collective conditional-connector lower bound, with the common reveal past, fixed smooth profiles, and outer-volume-before-mesh order. It must not assume that strict finite allocation positivity, the twist transport entropy, or the near-perimeter free energy supplies that lower bound.

No new numerical test was run. Only exact content/hash verification was performed; it is provenance verification, not mathematical evidence.
