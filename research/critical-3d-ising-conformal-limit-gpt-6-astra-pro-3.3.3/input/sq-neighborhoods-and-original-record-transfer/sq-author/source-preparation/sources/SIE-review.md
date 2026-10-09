# Complete independent review of selected original Gaussian scales and initial overlap

Unit Ising 3.3.3. Reviewer: coordinating /root. Review of the entire frozen SIE manuscript, including its source/role metadata, all SIE1–SIE38, and the unnumbered real-scale, infinite-source and interpretation claims.

**PASS after attribution-only v2.** One complete independent nonauthor review; zero required mathematical corrections. One mandatory attribution finding A1 was resolved by the exact v2 revision; zero findings remain unresolved. The verdict applies to the complete SIE theorem at its stated real-scale and initial-law scope, not to the original conformal-limit goal.

## 1. Frozen objects, actual reading and independence

The first root retrieval of both author objects was at 2026-10-09 12:46:44 UTC, after the author's actual pair freeze and complete pair readback. The v1 main is Git blob 7f77374f741d9d3d3fefb09df776b5c28209d470, 30554 UTF-8 bytes, 487 LF, SHA-256 3abf7ff1881f937489afbff07d8778d9ec39b82ea9ea3060bafdd06baf39800c. Its companion is a6d853951a02ac2991ab0a89e3cfcb7031f9309d, 43223 bytes, 757 LF, SHA-256 de403712a0ca4adcb51adf7355917b2d9d5bb347a720cabd9fed6b0fb02f252b. Both complete actual bodies were personally read and independently hashed by root. No author's helper or checker was executed.

TGT is the sole SIE proof author. Root requested an actual-scale improvement after an unsuccessful all-real initial-integrability search and supplied source navigation, but supplied no SIE derivation, formula, constant selection or proof text before freeze. Root's present reconstruction is a nonauthor mathematical review. Source reading and exact-byte verification are not additional mathematical review votes. Root's earlier role in the RA argument remains collaborative reconstruction; its existing review is not reclassified as an independent review.

Before candidate exposure, root personally read the full SD, SBS, GPS and TV mains and their full existing reviews: 1537 LF in eight files, bound to the actual B125 commit adb560e9319e3dd451c24187cd8e14757efb0d3d and tree b2f5bf945fd63ff03847a0c6a312e7f1be9faea8. For this review root also fetched and read the complete RA, IM and SL mains and reviews, 1743 LF. Thus the fourteen direct repository objects total 3280 LF. The ledger binds each actual blob, byte count, LF count and SHA-256; reading a descendant does not add its unread ancestors to this list.

After v1 freeze root additionally fetched and read, in their entirety, the 3.3.2 FVR and NMS mains and existing reviews: four objects, 49653 bytes, 768 LF, bound to actual main 0c7f9cd6f8fe60090d97f31fb9605d104a560dd3 and tree c517df940e459cd5072ba3be092e00319349a53a. These readings establish the attribution comparison in §10. They do not supply a second review vote or a new audit of their historical source chains.

The adopted primary infrared input was checked directly in Aizenman–Duminil-Copin, arXiv:1912.07973v4: the displayed §5.1 model/MMS setting and Theorem 5.6, equation (5.24), with its proof context. It is the relative susceptibility inequality for nearest-neighbor models in d>2, at the fixed positive beta_c. The isolated rendered intermediate (5.35) has an exponent problem; it is not the statement adopted here. This is a bounded primary-source read, not a full-paper audit.

## 2. Original spin state, four physical marks and normalization: SIE1–SIE10

All spin expectations are in one prescribed critical free nearest-neighbor Z³ state. Gaussian, truncated Gaussian and translated Gaussian sources are deterministic nonnegative l1 sequences. They do not change the state or impose a boundary condition.

The four entries a,b,x,y are ordered occurrences. For repeated labels the actual spin moments cancel repeated spin factors, whereas the labels remain in the source sum. The finite-path lower bound makes every G_ab positive, including G_aa=1. Thus pi is a probability and P_U=pi tensor pi is well defined before any restriction. Direct cancellation gives
\[
 d\Gamma=\frac{w_aw_bw_xw_y g_4}{V_R^2},\quad
 \Gamma(1)=c_R,\quad Q_0=\Gamma/c_R.
\]
Cauchy–Schwarz and the positive-source pairing bound give 1<=c_R<=3. GKS2 gives xi>=1, including coincidences. Therefore B in SIE3 is precisely the nonnegative excess-overlap functional of TV.

The tensor C_ab,xy=g_4-G_ab G_xy is nonnegative entrywise by GKS2. It is the covariance tensor of two spin products. Its positivity allows comparison of nonnegative coefficient arrays in variances of quadratic spin polynomials. It is not the negative connected four-point tensor. In particular, neither signs of individual magnetizations nor pointwise monotonicity of their squares is used.

SIE4 is a bound on c_R-1, the variance of the squared magnetization divided by V_R². Since c_R=3-2 delta_R, its direction is delta_R<=1-kappa/2. It is not a lower bound on delta_R and cannot establish non-Gaussianity. SIE5 uses precisely the existing SD set. The statement's limitation to that set in SIE7–SIE8, and its separate all-real statement in SIE4, have the correct quantifiers.

## 3. Elementary covariance and Gaussian estimates: SIE11–SIE15

For SIE11, the MMS upper envelope q(|z|_infinity) is radially nonincreasing. Its largest sum on (2n+1)^3 sites is the centered cube. The infinity shell has 24j²+2 sites and the l1 sphere has 4j²+2 sites, with the latter contained in Q_n for j<=n and G>=q(j) there. The inequality 24j²+2<=6(4j²+2), together with the origin, proves the asserted uniform translated-cube bound.

Retaining Q_floor(n/3) gives q(n)<=C chi_n/n³; the finitely many small n are absorbed into the constant. To compare larger cubes, retain chi_n and bound each point outside Q_n by q(n). This proves chi_m<=C(m/n)^3 chi_n for integers m>=n>=1. This elementary cubic bound is used for summable Gaussian shells, not substituted for the stronger relative quadratic infrared estimate.

Splitting into a central cube and successive shells, with chi at a shell radius bounded by this cubic estimate, proves Xi(R) comparable to chi_floor(R) for R>=1. The Gaussian lattice sum W_R is comparable to R³. Completing the square in w_R(a)w_R(a+z) leaves exp(-|z|²/(4R²)) times a Gaussian lattice sum with a uniformly bounded lattice phase; its sum is comparable to R³. Hence V_R is comparable to R³ Xi(R), uniformly at real R.

Apply the translated-cube estimate inside the Gaussian shell decomposition to obtain sup_a F_R(a)<=C chi_floor(R). Dividing w_R(a)F_R(a) by V_R gives rho_R(a)<=C R^-3 w_R(a). This marginal bound is uniform in the physical location a and keeps the full Gaussian source.

The same covariance estimates give V_2s and V_sqrt(2)s <= C_v V_s, taking C_v>=1. For 0<a<=1 with aR>=1, cubic growth bounds chi_R/chi_aR by C a^-3; the Gaussian source-volume ratio supplies another a³. Thus V_aR/V_R>=v_* a^6 with a fixed 0<v_*<=1. Floors cause only fixed constants. These are covariance estimates, not comparisons of signed random magnetizations.

## 4. Separated Gaussian probes force a quadratic variance: SIE16–SIE19

Fix R>=2 and r=R/2. The two narrow probes X_0 and X_h have exactly the same variance V_r by integer translation in the same state. Let A_r(h)=E X_0 X_h. Summing over h in Q_n and applying SIE11 before summing both nonnegative source weights gives
\[
 \sum_{h\in Q_n} A_r(h)\le6 W_r^2\chi_n.
\]
Take n=ceil(Mr), k=floor(r)>=r/2. Since V_r>=c r³ chi_k and #Q_n>=c n³, the average of A_r(h)/V_r is at most C r³ chi_n/(n³ chi_k). The actual relative infrared inequality, chi_n/chi_k<=C_IR(n/k)², reduces this to C_0/M. Choose a fixed M>=1 making the mean at most 1/2. Nonnegativity then gives a deterministic integer h_R with A_r(h_R)<=V_r/2. This is an existence argument in the original spin covariance, not random mark selection.

For every z,
w_r(z)<=w_R(z), while square completion gives
\[
 \sup_z\log\frac{w_r(z-h)}{w_R(z)}
 =\frac{2|h|_2^2}{3R^2}.
\]
Since |h_R|_infinity<=ceil(Mr)<=(M+1)r, the chosen A=exp((M+1)²/2) bounds this ratio. The nonnegative quadratic coefficient array of X_0 X_h is therefore bounded by A times the array of M_wR². Entrywise C positivity yields
\[
 \operatorname{Var}(X_0X_h)\le A^2\operatorname{Var}(M_{w_R}^2).
\]
GKS2 also gives E X_0²X_h²>=V_r². Subtracting A_r(h)² yields the opposite lower bound 3V_r²/4. With V_r/V_R>=v_*2^-6 this proves SIE19 and SIE4 with the stated fixed kappa. Taking its minimum with one is harmless. No moment factorization or independence of the two probes has been asserted.

FVR's unconditional translated-probe and mixed-square comparisons are an existing predecessor to this mechanism; the source distinction is detailed in §10.

## 5. Keep positive excess in a fixed central cube: SIE20–SIE23

Write w_s=f+t where f=w_s 1_Q(Ls) and t is its nonnegative tail. Pointwise,
\[
 t\le e^{-L^2/4}w_{\sqrt2s}.
\]
It follows that V_t<=C_v e^{-L²/2}V_s. Let epsilon_L=sqrt(C_v)e^{-L²/4}. The difference D(w_s)-D(f), where D(f)=Var(M_f²), is nonnegative by the coefficientwise positivity of C. It is bounded above by E M_ws^4-E M_f^4 because V_s>=V_f.

Expand the latter difference in f and t. Hölder and the positive-source fourth-moment inequality bound it by
3V_s²(4epsilon_L+6epsilon_L²+4epsilon_L³+epsilon_L^4), at most 45epsilon_L V_s² when epsilon_L<=1. This argument controls spin products after expectation; it does not assert M_ws^4>=M_f^4 configurationwise.

Choose L so that epsilon_L<=kappa/90. Then D(f)>=kappa V_s²/2. For s=uR/L>=2, f<=w_R 1_Q(uR). The original covariance tensor comparison and SIE15 imply
\[
 \frac{D(w_R1_{Q_{uR}})}{V_R^2}
 \ge \frac{\kappa v_*^2}{2}(u/L)^{12}=d_0(u)>0.
\]
On expanding its quadratic variance this is exactly the P_U integral of (xi-1) with all four original marks in the core. The normalization remains V_R², not V_s² or the core variance. This distinction is necessary for all subsequent mark-loss estimates.

## 6. The existing real-scale selector and its local covariance consequence: SIE24–SIE28

The selector is exactly SD at parameter one half. Its established Gaussian spectral estimate gives 1<=Xi(2R)/Xi(R)<=8; the actual critical lower bound gives Xi(R)>=cR. For s_j=log_2 Xi(2^j) and h_j=s_j-j/2, take the strict record indices. Every increase of their running maximum is at most 5/2, whereas its value at J is at least J/2 plus a fixed constant. Hence at least J/5+O(1) strict records occur up to J. The union of the literal real intervals [2^j,2^(j+1)) has lower logarithmic density at least 1/5, including endpoints inside a dyadic interval. This does not give bounded gaps between records.

On those intervals the record comparison gives Xi(t)/Xi(R)<=2 sqrt(t/R) for 1<=t<=R. This is the old SD estimate restated, not a new selector proof claim. No prescribed subsequence is shown to meet the set.

For the new covariance use, take a fixed c_chi>0 with chi_R>=c_chi Xi(R). Choose epsilon<=1/4 such that 2 exp(3/4)sqrt(epsilon)<=c_chi/2. With n=floor(epsilon R), the elementary comparison chi_n<=exp(3/4)Xi(n) and the selected-scale estimate give
\[
 \chi_R-\chi_n\ge(c_\chi/2)\Xi(R).
\]
Every point in Q_R outside Q_n has G(z)<=q(n), and #Q_R<=(3R)^3. Thus q(n)>=alpha Xi(R)/R³ with alpha=c_chi/54. Put u=epsilon/12. If epsilon R>=2, two points in Q_uR have l1 distance at most 6uR=epsilon R/2<=n. The MMS lower inequality gives G_ab>=q(n) for every such pair, even a=b. This proves SIE28 without an H envelope or a post-selection change of the Gaussian source.

## 7. Pay every near coincidence under the original measure: SIE29–SIE33

Under the actual pi_R, square completion and the Gaussian convolution bound yield
\[
 \pi_R(|a-b|_\infty\le t)
 \le C\chi_t/\Xi(R)
 \le C\sqrt{t/R}
\]
on the selected set, for 1<=t<=R. The conversion from chi_t to Xi(t) has a fixed factor because |z|²<=3t² on Q_t.

For two independent rho_R marks, rho_R<=CR^-3 gives a near-pair probability at most C(t/R)^3 for t>=1. Independence is used only for endpoints belonging to different independent pairs under a particular two-pair prior.

Define all three two-pair probability measures with their literal ordered coordinates. Lebowitz gives the positive measure domination Gamma<=P_ab|xy+P_ax|by+P_ay|bx. For each one of the six physical pairs, one of the three measures treats it as a pi pair and the other two treat it as independent rho marks. A union bound over all six pairs therefore proves
\[
 \Gamma(\min_{i<j}|z_i-z_j|_\infty\le t)
 \le C_{\rm near}\{\sqrt{t/R}+(t/R)^3\}.
\]
Gamma is not divided by c here; it is the finite original measure of total mass c. Repeated labels and all partial collisions are included in this event. The estimate does not start from a law conditioned on distinct marks.

Choose a fixed theta<=u/10 with the displayed upper bound at t=theta R at most d_0/2. The removed excess (Gamma-P_U) is nonnegative and bounded by Gamma, so the original core excess loses at most that fee. The remaining region Omega therefore satisfies
\[
 E_{P_U}[(\xi-1)1_\Omega]\ge d_0/2=d>0.
\]
No assumption about the correlation between different near-pair events is needed. The small theta is chosen after d_0, not made scale-dependent.

## 8. Bound the density on that sector and restore probability overlap: SIE34–SIE38

For a pair in Omega, let k=floor(theta R)>=theta R/2, assuming theta R>=2. MMS, q(k)<=C chi_k/k³ and chi_k<=C Xi(R) give
\[
 G_{ij}\le C_1\theta^{-3}\Xi(R)/R^3.
\]
The lower bound from §6 gives G_ij>=alpha Xi(R)/R³ for all six pairs. The three-term Lebowitz numerator divided by G_ab G_xy then yields
\[
 1\le\xi\le K_\xi
 :=\max\{2,\;3(C_1\theta^{-3}/\alpha)^2\}
 \quad\hbox{on }\Omega.
\]
The estimate is deliberately crude but finite and independent of R. It does not bound xi outside Omega.

Set Y=xi-1. On Omega, 0<=Y<=K_xi and c-1>=kappa. The elementary inequality
min(c-1,Y)>=min(1,kappa/K_xi)Y
therefore proves B_R>=b=d min(1,kappa/K_xi)>0.

For the exact overlap, with densities 1 and xi/c relative to P_U,
\[
 1-\operatorname{TV}(Q_0,P_U)
 =c^{-1}E_{P_U}\min(c,\xi)
 =c^{-1}\{1+E_{P_U}\min(c-1,\xi-1)\}.
\]
This verifies SIE37 with the actual c, and attributes the identity to TV rather than presenting it as a new probabilistic result. Substituting the new bound on B proves SIE8.

The optional A_R=Omega cap {Y>=d/2} also has the advertised original probability. The integral on Y<d/2 is at most d/2 because P_U is a probability; the other portion is at most K_xi P_U(A_R). Thus P_U(A_R)>=d/(2K_xi), with 1+d/2<=xi<=K_xi there. This is an initial mark sector. It does not identify a stopped-current crossing event or a quantity named n_A in another law.

## 9. Constants, infinite-source passage and actual theorem boundary

The order of choices in the manuscript is sufficient: the fixed covariance constants first; then M,A,kappa; then L; then epsilon,u,d_0; then theta,d,K_xi,b. The displayed
R_0=max{2,2L/u,2/epsilon,2/theta}
ensures every floor and probe condition used above, including s=uR/L>=2, n>=epsilon R/2 and k>=theta R/2. No constant depends on R or on an assumed sequence with small deficit. Discarding the finite initial interval leaves the existing positive lower logarithmic density unchanged.

At fixed real R every spin sum is bounded by its deterministic l1 norm. Products through degree four pass from finite source cutoffs by dominated convergence. All correlation, positive covariance-tensor and initial finite-measure sums also allow Tonelli. The proof invokes established spin inequalities in the already defined critical state; it needs no new passage of a global current event from local weak convergence. This limited passage is adequate for the entire SIE statement.

The smaller deterministic probe is used inside an inequality for the original V_R and full source weights. It is not used to replace the original four-mark prior. Every collision fee is paid before any bounded-sector conclusion. No H, IP-H, bubble-growth hypothesis above exponent 3/2, or deficit-branch assumption enters the proof.

The theorem proves neither all-real B_R positivity nor a uniform p>1 moment of xi. Uncontrolled mass outside Omega is allowed. A positive-density selector need not meet an arbitrary specified Gaussianizing sequence. The all-real lower bound on c-1 is a gap from the Rademacher fourth ratio, not a positive negative-fourth amplitude. Existing current-history comparisons retain their own policy, law, normalizer and conditional likelihoods; this initial result alone proves no late-query response estimate, positive native capture, or inverse-remaining-correlation bound. The original fixed-power, unique non-Gaussian conformal scaling-limit proposition remains OPEN.

## 10. Mandatory attribution finding A1 and bounded novelty comparison

The first frozen version names RA, IM, SL, SD, TV, SBS and GPS but omits the closely related 3.3.2 FVR source. Root's postfreeze full read confirms that FVR §§2–3 already establish unconditional variance comparison for translated positive compact probes, their normalized separated covariance decay using the same relative infrared input, and GKS mixed-square bounds. The positive non-Gaussian anchor appears only when FVR subsequently divides by that anchor to reconstruct relative variances. It would be incorrect to dismiss the entire FVR mechanism as conditional.

SIE's explicit original Gaussian quadratic-variance lower bound, deterministic core excess identity, simultaneous six-pair loss payment and bounded-xi positive sector on SD's selector are not statements of FVR. The added composition can be adopted, but the existing separated-positive-probe/GKS mechanism must receive explicit credit. Root therefore requested one attribution-only repair, preserving all SIE formulas, constants and history scope.

NMS concerns a different positive tensor and normalized measure. If P_1,P_2,P_3 are the three two-pair measures, then
\[
 (3-c_R)\Pi_R=P_1+P_2+P_3-\Gamma_R,
\]
whereas SIE uses Gamma_R-P_1. NMS divides by the unknown negative-fourth amplitude and proves that at least one pair spreads on its own scale set; it does not give SIE's unnormalized excess mass where all six pairs separate. The NMS set is not identified with SD's set, and no intersection theorem is supplied. Its full source chain is not needed for the SIE proof and has not been counted as a fresh root audit.

TV already proves the exact overlap formula unconditionally and positive B under its stated H-moment premise on the small-deficit branch. SIE improves the availability of that initial margin on an explicitly selected actual-model scale set; it does not remove the later history costs from TV. SD's selector and density, SBS's strictly conditional bubble-source result, GPS's different count-biased geometry and IM/SL's H-scope density estimates remain credited in their own scopes. The present review makes no literature-wide priority claim.

The author subsequently froze an attribution-only v2 main, Git blob 46622a1acf6be71d0b5254219edbff829ea23896, 33545 UTF-8 bytes and 497 LF, SHA-256 8f044f3000d49b739320f4b14a195b8f6c2b1155247857f1c412f682faa3e412, and companion f259c2277b99163fa3d64b3e392853240ea24d4b, 42158 bytes and 562 LF, SHA-256 020afe84bcba6c49cb4a13976e3fd2bbaf2bae49e1b55a4d6280d4b3593c8ad2. Root actually fetched both complete objects at 2026-10-09 13:25:17 UTC and 2026-10-09 13:25:17 UTC, respectively, then personally read all 1059 LF. Root completed the exact whole-string and semantic revision check at 2026-10-09 13:25:40 UTC.

The five unique literal substitutions affect only the version paragraph, FVR/NMS predecessor prose, actual source/review chronology, companion-ledger description, and four fixed links. Root independently reapplied every forward substitution to its actual v1 string and obtained the entire actual v2, then reversed all five and recovered the entire v1. The original offsets, UTF-8 offsets and line positions match. Sections 1–9 remain exactly 23482 bytes and 447 LF, SHA-256 ddf223b92eba5bdbb2bcc266793ba7a6610f5c6b5ffdc5318d7cd7b2ed19a234. All 42 display blocks and all SIE1–SIE38 tags remain literally unchanged. These are text comparisons, not a mathematical program or a substitute for the full reconstruction above.

The revised §10 expressly credits FVR's unconditional positive-probe/GKS predecessor, locates its later anchor-dependent inversion, and distinguishes the NMS tensor and selector. It preserves the fact that the author's four complete FVR/NMS readings occurred after v1 freeze and preserves the original mathematical source cutoff. A1 is therefore resolved without altering any mathematical claim. The immutable v1 pair and this v2 pair must both be retained in publication.

## 11. Review disposition

All SIE1–SIE38 and the unnumbered source-passage and scope statements were reconstructed above. The one required correction concerns explicit predecessor attribution, not a mathematical inequality. No numerical experiment, simulated critical covariance, current enumeration, mathematical checker, symbolic program or received helper was run. Root's text/hash/tree operations establish identities only.

**Final verdict: PASS.** The original full Gaussian c_R-1 gap holds at all real R>=2. On the actual SD E_(1/2) set with lower logarithmic density at least 1/5, a fixed original excess mass remains in an all-six-separated core with bounded xi, giving B_R>=b>0 and the exact initial probability overlap (1+B_R)/c_R. This is one complete independent root review of one SIE result across its immutable v1 and attribution-only v2 history. Mandatory findings: 1 attribution finding resolved; mathematical corrections: 0; unresolved findings: 0; extra ancestor votes: 0. No all-real initial likelihood integrability, prescribed-subsequence intersection, current-history response estimate, positive Binder floor, or original scaling-limit closure is certified.

