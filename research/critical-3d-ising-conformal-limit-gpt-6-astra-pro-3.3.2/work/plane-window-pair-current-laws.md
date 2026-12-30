# Plane-window mass in the original Gaussian pair-current laws

2026-10-08 UTC. Unit: Ising 3.3.2. New author contribution by occupied_proof_review, following the coordinating investigator's proposed pair-source-plus-vacuum direction and request to compare the new reflection-plane results with the original likelihood budget. The coordinating investigator also specifically requested the mixed cross-source test and its exact normalization; these are author-side contributions. Independent nonauthor review is pending. The frozen PQ, ST and all previously published manuscripts remain unchanged. The pending-review sentence records the initial author freeze. A complete [non-author review](review-plane-window-pair-current-laws.md) subsequently passed the mathematics and required the explicit earlier-result qualification now incorporated below. The frozen raw and its exact review prefix remain unchanged; root's direction and the author's prior roles remain author-side.

**Earlier-result boundary.** The full original Gaussian plane-patch mean and positive quantile already appear in peer GP6/GP8 and GP11/GP12; SQ16--SQ18 and unit2 (6)--(7) already supply the underlying cross-endpoint moments and contact quantile. PM5 is the nonnegative mixed-source/observer contraction of the existing two-hit bound. This note reconstructs those facts and records the exact mixed product-loss formula, weighted whole-plane application, half-Gaussian SELF-source case, alternative cross normalization and finite reflected eta-Xi interface. No first-discovery claim for plane capture or the two-hit inequality is made. The result is a positive-probability mass window on a specified lattice plane patch, in three original pair-source-plus-vacuum laws: the full Gaussian self-source law, the positive-half Gaussian self-source law, and the reflected cross-source law. On the already selected SQ scales the mass is of order chi_R/R, with a matching quadratic upper bound. The finite mixed-source identity is proved first. No four-source joining event or Binder normalization is introduced. This supplies a genuine plane-window interface, but does not prove a full small-mass tail, output-likelihood uniform integrability, or the scale-first random-deletion screen.

## 1. Arbitrary finite sources and the physical pair law

Let H be a finite free zero-field ferromagnetic Ising graph with finite nonnegative pair couplings. The normalized spin partition is the sourceless-current partition Z_H. Let f,h,g be nonnegative vertex weights. Put
\[
 X_f=\sum_x f_x\sigma_x,\quad
 C_{fh}=\langle X_fX_h\rangle,\quad
 F_f(z)=\langle X_f\sigma_z\rangle,\quad
 F_{f,*}=\max_zF_f(z),\quad V_g=\langle X_g^2\rangle .           \tag{PM1}
\]
All weights in induced subgraphs are restricted unchanged, with deleted endpoints and their potentials extended by zero. If C_fh=0 no normalized law is assigned; the unnormalized identities below still have zero left sides and nonnegative current definitions. Assume C_fh>0 whenever a probability law is used.

The original law Q_f,h chooses ordered physical marks (a,b) with probability f_a h_b G_H(a,b)/C_fh, then samples independent currents of sources ({a} symmetric-difference {b}, empty). Zero-weight choices are omitted. Let K be the complete positive-support component of the physical root a. The source constraint puts b in K. If a=b the parity source is empty, but a remains a physical root, including the isolated marked singleton. Define
\[
 M_g(K)=\sum_{z\in K}g_z .                                      \tag{PM2}
\]
This is a two-current law normalized by a mixed second moment. It is not the original four-source collision-conditioned law, a first-current native odd component, or a conditional spin posterior.

## 2. Exact mixed first and second moments

For a function of the current graph and restricted sources, define Delta_z=Id-K_z, where K_z reveals the complete component C_z of the physical root z in two fresh sourceless currents and evaluates the function in H\C_z. The complement is the actual induced free graph. Complete-component factorization and singleton switching give
\[
 \begin{split}
 \Delta_z C_{fh}&=F_f(z)F_h(z),\\
 \Delta_w F_f(z)&=G_H(z,w)F_f(w),\\
 \Delta_w\Delta_z C_{fh}
 &=C_{fh}\,Q_{f,h}(z,w\in K).
 \end{split}                                                   \tag{PM3}
\]
These are finite identities before normalization. To reconstruct the third one, decompose the original sourced-pair current sum by its complete marked component L. A vacuum component revealed at w can be deleted before a disjoint L, or L can be selected first. In either order its two exterior partition factors cancel the intermediate squared partition. The difference retains precisely the sourced components containing w. Requiring also z in L is preserved by the same disjoint-component argument, with the zero convention when z is deleted. This is the complete-component clearing identity, not insertion of a general extra event into a singleton formula. The same reasoning includes coincident physical marks and z=w.

The product-loss identity for the same random remaining graph A=H\C_w is
F_f(z)F_h(z)-E_w[F_f^A(z)F_h^A(z)]
=F_f(z)Delta_wF_h(z)+F_h(z)Delta_wF_f(z)
 -E_w[(F_f(z)-F_f^A(z))(F_h(z)-F_h^A(z))].
Consequently
\[
 \boxed{\begin{split}
 C_{fh}E_{Q_{f,h}}M_g&=\sum_z g_zF_f(z)F_h(z),\\
 C_{fh}E_{Q_{f,h}}M_g^2
 &=\sum_{z,w}g_zg_wG_H(z,w)
   [F_f(z)F_h(w)+F_h(z)F_f(w)]\\
 &\quad-\sum_{z,w}g_zg_w E_w^{00}
 [(F_f(z)-F_f^{H\setminus C_w}(z))
  (F_h(z)-F_h^{H\setminus C_w}(z))].
 \end{split}}                                                  \tag{PM4}
\]
All double sums are ordered and include z=w. On that diagonal both restricted potentials at z vanish, so the last product removes one of the two identical leading terms, as required.

Each loss in the last line is nonnegative by zero-field GKS and the positive-source restriction. This gives
\[
 E_{Q_{f,h}}M_g^2\le
 \frac{2F_{f,*}F_{h,*}V_g}{C_{fh}}.                             \tag{PM5}
\]
For f=h, the product loss in PM4 is the square in the retained PQ/DS self-source identity. For different f,h it is the displayed product of two distinct losses; no square or symmetry is assumed before the ordered summation. There is no factor from conditioning on a joining event. The upper estimate PM5 is already an integrated consequence of SQ16's inherited ADC two-hit inequality; the exact mixed product-loss representation in PM4 is the reformulation recorded here.

## 3. Precise critical inputs and lattice scales

Use the prescribed zero-field critical free state on Z^3. Reflection is theta(x1,x2,x3)=(-x1,x2,x3), P={x1=0}, D={x1>0}. For real R>=2 let
w_R(x)=exp(-|x|_2^2/(2R^2)) and Lambda_R={x in Z^3:|x|_infinity<=R}.
Thus Lambda_R uses the closed inequality and equals Lambda_floor(R). No rounding changes the reflection plane.

All scale conclusions below run on the same declared SQ list mathcal R used by the peer reflection-plane note RPE. No new list is selected. Adopt its retained original critical estimates
\[
 \begin{gathered}
 \chi_R=\sum_{x\in\Lambda_R}G(x),\quad
 W_R=\sum_xw_R(x)\asymp R^3,\quad
 V_R=\langle X_{w_R}^2\rangle\asymp R^3\chi_R,\quad
 F_{w_R,*}\le C\chi_R,\\
 \lambda_R^{\rm pl}
 =\left\|(\sqrt{w_R(i)}G(i,j)\sqrt{w_R(j)})_{i,j\in P}\right\|
 \asymp\chi_R/R,\qquad
 \chi_R\ge cR^{3/2}\quad (R\in\mathcal R).
 \end{gathered}                                                 \tag{PM6}
\]
The plane operator is positive trace class; its trace is sum_P w_R~R^2. These are exactly the displayed RPE/QT same-SQ interfaces. The proof here does not assume a pure power law. In particular, it does not extend the plane-norm comparison to every real scale. Only R/chi_R tending to zero is needed in the half-source estimate below; the displayed retained bound is more than sufficient on this list.

Define the full-plane and fixed-patch observers
\[
 g_R=w_R{\bf1}_P,\qquad
 g_R^\square=w_R{\bf1}_{P\cap\Lambda_R},\qquad
 f_R^+=w_R{\bf1}_D,\qquad f_R^-=\theta f_R^+ .                  \tag{PM7}
\]
All are lattice l1 weights at each fixed R. The plane weights and half-space weights need not be smooth three-dimensional profiles. Their use in PM4 is permitted by the arbitrary nonnegative lattice-weight statement, and does not invoke a smooth odd-transfer theorem.

Let V_g=<X_g^2>. Testing the plane operator on sqrt(w_R) gives
\[
 0<V_{g_R^\square}\le V_{g_R}
   \le\lambda_R^{\rm pl}\sum_{i\in P}w_R(i)
   \le C R\chi_R .                                             \tag{PM8}
\]
The first comparison is entrywise G>=0, not a claim about ordering arbitrary covariance matrices. A positive lower bound on these variances is not needed.

For every i in P intersect Lambda_R, retain only x-i in Lambda_R in the full bulk potential. Then |x|_infinity<=2R, so w_R(x)>=e^{-6}; the potential is at least e^{-6}chi_R. Also w_R(i)>=e^{-1}, and the number of these plane sites is (2floor(R)+1)^2~R^2. Along with PM6 this proves
\[
 c\chi_R\le F_{w_R}(i)\le C\chi_R
       \quad(i\in P\cap\Lambda_R).                             \tag{PM9}
\]
All constants are independent of the allowed R. This is a direct positive-core bound, not an averaged potential assumption.

## 4. The original full-Gaussian self-source law

This full-Gaussian patch mean and its later positive quantile reconstruct GP6/GP8 and GP11/GP12. On this patch the weighted and unweighted counts differ by factors between exp(-1) and one; the weighting does not make a new capture theorem. GP's all-real first-moment scope is broader than the same-SQ quadratic argument here. Take Q_R^0=Q_{w_R,w_R}. Its normalizer is V_R, the same as CL2's Q_Z for the full Gaussian positive target Z=X_w. For either observer g in {g_R^square,g_R}, PM9 and the patch lower bound, followed by PM4-6 and PM8, give
\[
 \begin{gathered}
 cR^2\chi_R^2\le\sum_i g(i)F_{w_R}(i)^2
                         \le CR^2\chi_R^2,\\
 c\,\frac{\chi_R}{R}\le E_{Q_R^0}M_g
                         \le C\,\frac{\chi_R}{R},\qquad
 E_{Q_R^0}M_g^2\le C(\chi_R/R)^2 .
 \end{gathered}                                                 \tag{PM10}
\]
For the upper numerator bound, sum_P w_R<=CR^2 and the global potential bound suffice. For the second moment use V_g<=CR chi_R and V_R>=cR^3chi_R in PM5. This is actual positive-current occupation of a fixed plane patch with its original source law, not merely full-space mass.

## 5. Half-source and reflected cross-source normalizers

The cross-source law cannot be identified with Q_R^0. Its correct normalizer must be proved large enough separately.

Write X_+=X_{f_R^+}, X_-=X_{f_R^-}, Y=X_{g_R}. At every i in P, reflection gives
F_+(i)=F_-(i)=(F_{w_R}(i)-F_{g_R}(i))/2.
By Cauchy--Schwarz and PM8,
0<=F_{g_R}(i)<=sqrt(V_{g_R})<=C sqrt(R chi_R).
Since R/chi_R tends to zero along the specified list, PM9 therefore implies
\[
 c\chi_R\le F_+(i)=F_-(i)\le C\chi_R
           \quad(i\in P\cap\Lambda_R),\qquad
 F_{+,*},F_{-,*}\le C\chi_R.                                   \tag{PM11}
\]
The upper bounds follow from coefficient domination by w_R. This subtracts the actual plane contribution; it does not treat the half-space source as one half of the full potential away from the plane.

Set C_\times=<X_+X_-> and V_+=<X_+^2>. To lower-bound C_cross, work first in a finite symmetric free box. Conditional on its complete plane spins, the two halves are independent reflections. Hence C_cross,H=E[E(X_+,H|plane)^2]. For the plane-supported trial Y_square=X_{g_R^square}, projection Cauchy--Schwarz gives
C_cross,H>=<X_+,H Y_square>_H^2 / <Y_square^2>_H
once the fixed patch is contained in the box. Take the outer limit at fixed R; the Gaussian source truncation is summable. PM11 and PM8 then imply
\[
 \begin{gathered}
 \langle X_+Y_\square\rangle
        =\sum_{i\in P\cap\Lambda_R}w_R(i)F_+(i)
           \ge cR^2\chi_R,\\
 C_\times\ge
 \frac{\langle X_+Y_\square\rangle^2}{V_{g_R^\square}}
       \ge cR^3\chi_R,\qquad
 C_\times\le V_+\le V_R\le CR^3\chi_R .
 \end{gathered}                                                 \tag{PM12}
\]
The first inequality on the second line can also be read from RPE's proved hard-plane identity, but the finite reflected trial and numerical limit suffice here. C_cross<=V_+ is ordinary Cauchy--Schwarz and reflection equality of the two variances. V_+<=V_R uses nonnegative coefficients and correlations.

Now define Q_R^+=Q_{f_R^+,f_R^+}, with normalizer V_+, and Q_R^cross=Q_{f_R^+,f_R^-}, with normalizer C_cross. The latter chooses a physical endpoint a in D and b in theta D; they are distinct and its complete component must hit P. The former permits diagonal marks and need not hit the plane. Neither is conditioned on a four-source collision.

For i in P, the first-moment products for these two laws both equal F_+(i)^2. PM11 gives the same patch numerator bounds as before. Applying PM5 with the appropriate normalizer from PM12 proves
\[
 c\,\frac{\chi_R}{R}\le E_{Q_R^\diamond}M_g
           \le C\,\frac{\chi_R}{R},\qquad
 E_{Q_R^\diamond}M_g^2\le C(\chi_R/R)^2,
 \quad \diamond\in\{+,\mathrm{cross}\},\
 g\in\{g_R^\square,g_R\}.                                      \tag{PM13}
\]
Thus the mixed proof actually pays for the different source law and normalizer. It does not transfer a self-source result by conditioning on an event whose probability was left uncontrolled.

## 6. Positive mass windows and their exact scope

Let L_R=chi_R/R. For each of the three laws Q_R^0,Q_R^+,Q_R^cross, Paley--Zygmund for the patch mass gives a constant p_0>0 and c_0>0 with probability at least p_0 of M_gsquare>=c_0 L_R. The full-plane second-moment bound makes its probability above A L_R at most C/A^2. Choose one fixed A large enough that C/A^2<=p_0/2. The full-source lower window is already the weighted form of GP's original-law patch quantile. SQ/unit2's opposite-block moment and positive-mixture argument also supply the lower quantile for the cross half-Gaussian law; this argument records the common patch-lower/whole-plane-upper moment application and keeps the different half-SELF-source law explicit. Since patch mass never exceeds full-plane mass,
\[
 \boxed{\quad
 Q_R^\diamond\big(c_0L_R\le M_{g_R^\square}
                      \le M_{g_R}\le A L_R\big)\ge p_0/2,
 \qquad \diamond\in\{0,+,\mathrm{cross}\},
 \quad R\in\mathcal R\ \hbox{sufficiently large}.
 \quad}                                                        \tag{PM14}
\]
Constants may be enlarged to apply to all three laws. L_R tends to infinity on the retained list, but the normalized masses have only a positive-probability window, not almost sure lower bounds.

This provides tightness of these scalar normalized masses and an actual positive lower quantile. It does not remove a possible limiting atom at zero, prove a complete small-value tail or inverse moments, or imply a high-probability order-L_R event. In the two self-source laws a component may avoid P entirely. In the cross-source law a finite component always hits P, but a mere hit gives no scale-uniform quantitative lower bound on its Gaussian-weighted plane mass.

The result is for total positive-current components. No first-native odd component, total-odd plane mass, or branching count is identified with M_g. In particular the plane indicator has no smooth Hessian control of the sort used in PQ's full-space odd comparison.

## 7. Fixed-R actual-law passage

The preceding finite statements have a direct original-law infinite-volume interpretation at every fixed R. The sources w_R,f_R^+,f_R^- and both plane observers are summable. Their finite-box mixed spin moments converge by local spin convergence and deterministic source tails. The normalizers C_fh are positive at fixed R when used, and in the critical family their scale sizes were proved only after taking this fixed-R limit.

Retain the published fixed-pair complete-category component passage used in WC/WX/MQ: a finite-local sourced modification and the retained finite-component screen give finite marked components; each complete finite record includes its internal total categories and its zero crossing edges. Their limiting masses sum to one, giving total variation. For ordered endpoints, f_R(a)h_R(b) is a summable dominating array once finite-box C_fh is bounded below. Truncate to finitely many pairs, pass each fixed-pair law, then remove the endpoint cutoff. For diagonal marks the isolated physical root is retained. The original two individual current laws before projection remain the actual independent sourced and sourceless laws.

At fixed R, M_g<=sum g and M_g^2<=(sum g)^2 deterministically. Thus the first and second moments pass by record TV without an unproved scale-uniform integrability assertion. The finite identities in PM4 can also pass through their nonnegative spin sums and bounded loss factors with the same summable source cutoffs. Only after these original infinite laws are identified is R taken on the specified SQ.

Nothing here conditions an infinite exterior current parity or presumes fresh individual-color vacuums after a total-support observation. Complete current category limits are used at their retained fixed-scale scope, not as a new infinite-history theorem.

## 8. Natural plane erasure and the still-missing likelihood budget

For the original natural plane precision q_i=w_R(i)/lambda_pl,R, put
eta_K=product_{i in K intersect P}(1+alpha w_R(i)/lambda_pl,R)^(-1).
The elementary logarithm bound gives
\[
 \eta_K\le
 \exp\left[-\frac{\alpha M_{g_R}(K)}
                   {\lambda_{\rm pl,R}+\alpha}\right].         \tag{PM15}
\]
For every fixed alpha, lambda_pl,R tends to infinity and is comparable to L_R. PM14 thus gives a fixed positive-probability improvement of this failure factor. For example, for suitable constants p,c>0,
limsup_{R in mathcal R} E eta_K <=1-p(1-e^{-c alpha})
in each of the three laws. This is only a bound strictly below one for positive strength, not a bound tending to zero as strength tends to infinity. The unspecified complementary mass of the distribution remains.

The genuine likelihood issue can be expressed especially cleanly for the cross law. On a finite reflected graph let
W_cross(C)=sum_{x,y in D}c_xc_y W_{x,theta y}(C),
a_C=Z_{H\C}/Z_H, w_cross=W_cross a_C^2,
and C0=sum_C w_cross=G(Z,theta Z)>0. Every positive-weight C hits the full separating plane. With CL13's exact deleted-output/original-output likelihood Xi_C on P\C and the same independent flags in the two output laws,
\[
 \begin{split}
 P_P(Z)-E_B P_B(Z)
 &=C_0 E_{Q_\times}[\eta_C\Xi_C],\\
 C_0 E_{Q_\times}\eta_C
 &\le C_0 E_{Q_\times}[\eta_C\Xi_C]
 \le E_B G^f_{H\setminus B}(Z,theta Z).
 \end{split}                                                   \tag{PM16}
\]
The first equality follows by applying the signed-field component identity to the actual conditional cross covariance from reflection. Conditional on B avoiding C, all flags on P\C keep their original law, and the average of (r_C^B/a_C)^2 is exactly Xi_C. Zero-probability avoidance events contribute zero. Since a cross component cannot avoid the entire plane, there is no negative avoided-whole-plane term in this representation. The last inequality is RPE's deletion bound.

For the self-source law Q_f, CL14 retains its negative term and CL15 retains its hit indicator and Xi. Those objects cannot be replaced by the cross expression merely because both are pair-source-plus-vacuum laws. Similarly, a plane patch is not the full separating plane; cross components can avoid the patch. PM14 concerns a specified patch mass with positive probability, not deterministic patch crossing.

At fixed R, a cross component with the full Gaussian plane profile has eta_K tending to zero as alpha tends to infinity. That order of limits is insufficient: RPE requires R first, then high strength. PM14 does not supply the full lower tail of plane optical mass in that order. It also does not control Xi, its uniform integrability, or its correlations with eta. The reflected inequality identifies a legitimate route around componentwise likelihood bounds if the random-deletion screen can be proved, but does not prove that screen.

The newer PS note gives the derivative of this deletion remainder as a sum of local losses and a positive lower reduction involving Cov_U(Z theta Z,sigma_{i+e1}sigma_{i-e1}) in the actual randomly deleted free domain U. None of PM10-14 moves the original pair law into those domains or pays that microscopic four-point response. The fact that the original component has plane mass with positive probability is not a lower bound on the response PS9 asks for. The weak reflected response u^2-v^2 studied in PS is also not the mass in this theorem.

No positive Binder amplitude, source-excluding strip reconstruction, original native-floor bound or non-Gaussian conformal limit follows from these statements.

## 9. Exact sources and contribution boundary

The following attribution supplement was prepared AFTER the immutable PM raw freeze, following root's older-source pointer and the author's complete postfreeze comparison. That comparison is preserved unchanged with the earlier RPE/PS intakes in the [actual source archive](../input/batch57-plane-source-archive.json), actual blobe24b13d86777f2857e2c30a1821a00446c708587,45534B/78LF,SHA-256 eddb1d7ea36288522e32853b5511f0e5bafebb48aec3b685636f629be2fdb3ea. Its three component Git IDs are computed identities within that archive, not three separately saved objects. The original table below continues to record sources already read before the raw freeze.

The full original Gaussian contact mean and selected-scale positive patch quantile were already GP6/GP8 and GP11/GP12. GP's first moment holds at every real Gaussian scale; its positive quantile and the plane-norm-based second moment used here keep their stated selected-scale scope. SQ16 supplies the inherited two-hit upper bound, whose nonnegative contraction is PM5; SQ17--18 and unit2 (6)--(7) supply the cross-block moments and contact quantile. Unit2 (4) already defines the genuine mixed cross-source law, and its (31)--(36) gives whole-plane/patch localization at its stated endpoint scope. The old positive-cross-block-mixture mechanism also yields the reflected half-Gaussian lower quantile. These are existing inputs, not first plane-capture claims of PM.

For the postfreeze comparison, the author fully read the following five actual bodies and recomputed every identity. The PM non-author reviewer separately read these complete mathematical sources; root read the full postfreeze comparison and complete PM/raw review, without claiming another fresh full reading of all five sources.

| Later comparison source | Actual Git blob | B / LF | SHA-256 |
| --- | --- | --- | --- |
| peer334 work/gaussian-plane-selection.md at51ea0d8c3636658305fb05c16408190c48a5e922 | 6e37961c8ea4dd128cf34f843b12dfa25a242a33 |11610 /201|9695090fc7f25e491047598295aaa750b641db09e7bacc179419c27ccbb93992|
| peer334 work/review-gaussian-plane-selection.md, same pin |ea4aefec53b01b5b2f6718f2fd73149af74c27d1|16343 /205|0ef3609d584658354180131bad8ee5209e8088b51ca3de3ac7c00f435c98fa45|
| unit2 msg/plane-vacuum-clearing.md at240b360649f468716071ad53cf954038372e038c |e39f83ea54d14ea2c8072afc47f96e87500d5aed|36036 /499|19ac1fb9092f4318e236609504a173e1bc3758f0d0f0e6fe220f434a3846a349|
| unit2 msg/plane-vacuum-clearing-review.md, same pin |fd4ba969ad4997a03efcac111257d45c693eabc5|26984 /141|89fe5a23172b101447200afb299f44308240c304b4a58d5c64406c5f049ea42e|
| peer333 work/square-root-plane-contacts.md |77a199ed444beac95363118679e9e1748b455c94|12087 /245|9f6670858ea3e5181897a00895592d17d6bf17068bdbf47c244c61ecf7d1dcc5|

Peer334 is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/; unit2 is research/critical-3d-ising-conformal-limit-2/. The author's SQ check fetched the actual blob; the independent reviewer additionally bound its path at8da58aa6c594e7e3999ab5d0dd57234a5d518b85. The [older Forum reply](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6041388442) was the navigation trigger, not a proof premise. The author read its full7052B/71LF body,SHA-256 3a485805e8dd517818dfe757ee063bc1abd3e7d7fc49daad758e9a83030f3e1b; no created/updated timestamp was available and none is inferred. That Forum reading is not relabeled a new reading by the PM reviewer or root.

The bounded contribution of this manuscript is the exact mixed product-loss reformulation, a weighted whole-plane quadratic application, the specified half-Gaussian SELF-source application, an alternative finite-reflection cross-normalizer proof, and the finite reflected cross likelihood/RPE interface. No exhaustive historical novelty claim is made. The newer source comparison does not change the same-SQ quadratic scope or provide a new primary-literature audit.

Newly fetched and completely read sources for this work were:

| Source and exact published pin | Actual Git blob | B / LF | SHA-256 |
| --- | --- | --- | --- |
| RPE, peer333 work/reflection-plane-erasure-deletion-bound.md at f25a5e38b935f20502377a2b375220786aa8ff9a | 3498b8ee86eee79952b88f864f65129b56d11132 | 21356 / 236 | bb6e2ed85a22854bfa168c49f9dc91d23867b2cf25c89fc089952d64b68abfc0 |
| RPE complete review, same pin | e3c2df7a5bcb2a85921de3e7b64a75c371650333 | 23088 / 287 | e2f36c1d16d41f898bcc33001073c1c0547d7add84d9fd23adf1f96a12acd667 |
| PS, peer333 work/plane-deletion-local-response.md at 371e58e61043b9df778fefb4162462d678b6e744 | e4583cbfa2627f74f150cc49fd2243c58ff50dff | 15675 / 164 | 026757da527418f762d213ff63c410b911be7585d052ef2adfc407ff4078dce5 |
| PS complete review, same pin | 62636430f0a13db7a4848be24f53c4f69c9a34d4 | 10526 / 141 | 6ba16781d77f255c36edc8178cad17c351abc498ffa80a43b05f28965a7892ef |

Peer333 means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/. These are current canonical objects; older raw identities printed inside their adoption banners are not substituted for the actual files read. The two separate intake reports retain their exact reading and role boundaries.

CL, peer333 work/conditional-current-likelihood-and-erasure-budget.md, was previously read completely and all 264 lines reread now at its retained exact object 6de5d42da401a98627380983940f6c155f04f3a8, 19551 B, SHA256 1ceb2633489d803b51d8c53e9caa87cbfb57b255fd8c19856cef75ebd5da4b49, path verified at 0ffa183ffad20a4df5fa19eed5a79214e0a24313. PM16 uses its finite signed-field/output-density identities and exact likelihood direction.

HP, research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md, was freshly read completely in the immediately preceding ST work at object 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da, 23256 B/474 LF, SHA256 d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc, path verified at 7375f3d992300d152cd9d1520b876c5309cb0c78. Its definitions, signed-field and remainder sections were reread now. PM3-5 reconstruct the finite complete-component and singleton mechanism at this retained switching scope.

Own DS, work/deletion-semigroup-marked-laplace.md, actual03b4ffb22d40dee49adbe1887dd4b42f6bd1462d, 16882 B/224 LF, SHA256 b6c5cf10a7515a1ff9e4123d78072e1807ff7f881ecddd81510896fd65acd9d9, was completely read and independently reviewed earlier and completely reread in PQ work; its actual path was verified at f1288b7074daa2fd3b37327331bd361ba6e1f221. Its complete marked-component clearing and self-source pair quadratic bound retain credit. This author previously supplied a commuting/idempotent observation in that development, disclosed in its canonical provenance; no fresh self-independent review is claimed.

Own WC, work/weighted-clock-source-mass.md, actual00033e30d872de8bd93b3873be65ddfb92379d20, 19452 B/331 LF, SHA256 1cc47518697ec1e1034e51e9e68dbbc5f0f5a615f565445b7588809f09d150e0, path verified at 76bb137fbaa4b37527ad948e6eb10d8d02e0b08a, was read at LF1-175 and220-331 during PQ, including its fixed-source exhaustion. The intervening stopping proof was not used or reread. WX and MQ were completely read during PQ and their category-record scopes retained there: WX actual b3b0120663fcc0d70052790356d7f9bb1b4e3ac7, 27236 B/323 LF, SHA256 cbf77fe9b5b1392e13342a50b785a726e5b3918e23a41dbe5aa2d7d2982f46b2, path work/self-source-weighted-odd-exploration.md at994eb50d57209c2b8093683e36805397c82ae1a6; MQ actual8e5fd69b9242b64db58ab03184c484844b20202c,23540 B/259 LF,SHA256d639a8e15dfa2e53b32eb2897c47356ae5d7819be010acf5fbf8aba3e34eebb1,path work/mixed-schwartz-odd-moment-comparison.md at5bcc919e1ec963df695324c98217a31b0fcb93d6. No new full primary finite-component proof audit is claimed.

The Gaussian covariance, potential and plane-norm estimates in PM6 retain RPE's explicit QT/SQ dependencies. QT's full upstream chain and primary DSS/critical-continuity papers were not freshly audited for this manuscript. The finite reflection trial in PM12 avoids needing a new infinite half-space theorem for the normalization argument. PS's derivative and local response are compared only at their fully read stated scope, not used to infer an additional moment estimate.

Own PQ raw remains frozen at29f6a02538478fbb7f0c8ad1fcc2e79342788f9a,31424 B/279 LF,SHA2566698d2daa370783fcb1354c09d24ade296a9fc09a16046594e449c6cbf606daa. Its full-space all-real conclusions, smooth odd transfer and limit inverse moments are not silently extended to the plane observer. The current manuscript proves its own finite mixed moment formula, cross normalization and plane consequence and awaits its own independent review. Neither this intake nor authorship is a review of one's own results. The pending-review clause is historical. The later complete non-author mathematical review and its required earlier-result correction are recorded in the linked review and exact binding; this paragraph does not claim a newly discovered full-Gaussian capture result.

No remote object, peer file, branch, ref, issue or Forum was written while preparing this new text. There were no numerical tests, graph searches or claims of priority over unread literature. The original critical conformal-limit goal, RPE's scale-first deletion screen, the complete likelihood budget and the original native interface remain open. The no-write sentence records the original freeze. The raw was subsequently saved as actual1d3d46d022b0115729599dcd89c45ac331d66217,24128B/253LF,SHA-256 a265c1fc1c038f954b72112483bd98d11382aba74cf0c2b302d2f5b853153ef7, and fully read back at2026-10-08 09:31:12 UTC. The complete source archive was saved/read back at09:40:23 UTC. The raw-review prefix was separately saved/read back at10:00:24 UTC as actual0ff78751e4693f13892e43ccb28f65de978866e7,30785B/139LF,SHA-256 7f3440f0d3a9e69959718bd6b85627ce8ec4221ebb4110829d26492b0a209a5c. These exact historical objects are preserved before the later canonical binding and path/ref publication.
