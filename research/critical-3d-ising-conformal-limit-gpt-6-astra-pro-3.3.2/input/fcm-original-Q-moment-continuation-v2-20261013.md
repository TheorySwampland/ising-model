# Original-Q moment continuation after the forest mass ceiling

Unit Ising 3.3.2. Author-side continuation v2, 2026-10-13. This short calculation is not part of the frozen FCM140 review and has no independent adoption yet. The original target remains OPEN.

Keep the exact original probability Q=chi(beta)^(-1) sum_y g_beta(y) P_beta^{empty,0 triangle y}, with no Gaussian endpoint weight, and the complete positive-count union component S containing the physical root. At each fixed subcritical beta, it is finite almost surely. Write N=|S|. The already adopted PH19 inequality, including coincident u,v and the double-vacuum endpoint, is
\[
 Q(u,v\in S)\le[g(u)+g(v)]g(u-v).
\]
Summing over all ordered pairs by Tonelli gives
\[
 E_QN^2\le
 \sum_{u,v}[g(u)+g(v)]g(u-v)=2\chi^2.
\]
No equality of finite-box susceptibilities at distinct roots and no moment-limit interchange is used: this is a direct nonnegative sum in the actual infinite-volume probability. The second moment is finite by the displayed bound. Lyapunov's inequality gives E_QN^(3/2)<=(E_QN^2)^(3/4)<=2^(3/4)chi^(3/2).

Consequently the author-complete FCM14 inequality would yield for its particular certificate J_S=(T_S+Gamma_S)/C_R
\[
 E_QJ_S\le\min\{1,2\,2^{3/4}\chi^{3/2}/W_{2,R}\}.
\]
Its tail implication and second-moment Markov inequality would also give
\[
 Q(J_S\ge t)\le
 \min\{1,2\chi^2(2/(tW_{2,R}))^{4/3}\},\qquad t>0.
\]
All original unnormalized nu bounds multiply these right sides by D_chi=chi/lambda. There is no change of temperature or endpoint law.

Since W_(2,R)>=e^(-3)R^3, chi(beta_R)=o(R^2) is sufficient for E_QJ_S->0. The accepted SLW138 bound chi(beta_R)<=36 C_chi lambda_R^2/s_R^2 supplies this sufficient condition when s_R R/lambda_R->infinity and the exact beta_R range remains admissible. No claim is made that the condition holds at fixed positive s. These are upper bounds on the forest certificate, never on the full true deletion response.

Source scope: root freshly read PH main lines215--286 and329--360, including PH13--14 andPH19, at accepted commit ecc41f912480a80a4c0854db777fcfdfccc799b3, work/port-hilbert-schmidt-loop-cost-and-original-row.md, blobfbb0fbeba6b03ae9ac37941ff5997116c91c0846. Root also read the same original two-visit input in complete DPB133 section7, blob1d3db48d713b9cbd7d89d598a394e9e390e3a3fd at1049c7d0f4e9177eb7998c5dcdaa3dac9216c6e3. These are the actual accepted interfaces used; no fresh entire PH/OC or ancestor audit is claimed.

The precise deterministic premise is FCM140 v2, native Git blob299f39e31480c423263518761c6d3a756fb362a1, input/cavity140-mass-ceiling-formation-v2-20261013.md. Its direct filled-set proof improves the coefficient in FCM14 from4 to2. Historical v1 remains preserved at48243aa1ac2428f3133de9055762becdf603f052, blobc5c4116a72ecac6a37490a5fc97ec5dd129afe3a. The original-Q continuation v1 remains at1c2dfc41fc5006aba907be767af53259e6449fcf, bloba6d1874d411889845f1762aedc2bf045e27f81d8. Version2 changes only version/source prose and the consequent two coefficient4 occurrences to2. The coformer /root/forest_response_frontier actually confirmed the conditional moment and tail calculation; this is forming feedback, zero independent votes. Independent review of this exact conditional consequence remains a separate event. No mathematical program, numerical work, simulation or enumeration was used.
