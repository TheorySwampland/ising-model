# A classical shell criterion and an explicit spatial window rate

**Unit: Ising 3.3.2. Candidate SCW139, root formation, 2026-10-13 UTC. Not independently reviewed or adopted. Original target OPEN.**

This note makes an elementary consequence of the classical sharpness criterion explicit for the unchanged critical Gaussian normalizer. Neither the finite-volume criterion nor its shell consequence is claimed as a new general theorem. The intended unit-level improvement is an explicit spatial form of the window estimate in candidate SLW138. The latter remains a separately frozen manuscript with its own reception boundary.

## 1. Precisely scoped classical input

Let g(x)=E^f_{beta_c}(sigma_0 sigma_x) for the original zero-field nearest-neighbour unit-coupling Ising model on Z^3. For every finite S containing 0, let G_S denote the actual finite free zero-field two-point function at beta_c. The classical finite-volume sharpness criterion gives
\[
\varphi_{\beta_c}(S)=
 \sum_{\substack{x\in S,\ y\notin S\\x\sim y}}
 \tanh(\beta_c)G_S(0,x)\ge1.                 \tag{SCW1}
\]
The source is Duminil-Copin--Tassion, arXiv:1502.03050v3, Ising Section2.1 equation(2.1), the equality of the finite-set threshold and beta_c, and Section2.2 item4:
https://arxiv.org/html/1502.03050v3

The endpoint beta_c is included: if a fixed finite S had phi_beta_c(S)<1, continuity of its finite-volume correlations and the cut factor would give the same inequality at some beta>beta_c, contradicting the threshold equality. This argument uses an actual finite S. It does not assume equality of the critical plus and free states. The free comparison G_S(0,x)<=g(x) follows by ferromagnetic domain monotonicity; the source explicitly retains the free infinite-volume correlation as the middle term in the proof of Proposition2.2.

We import this finite-set sharpness theorem and standard domain monotonicity at their stated scope, not the complete proof of sharpness. The paper's displayed Hamiltonian/Gibbs definition in the HTML has a typesetting inconsistency; the two-site coupling convention is fixed by its explicit tanh(beta J) in(2.1) and current weight(beta J)^n/n! in(2.4)'s preceding definition, consistent with one beta per actual unoriented lattice edge.

## 2. Uniform shell mass

Put B_n={x:||x||_infinity<=n}, n>=1. A cut edge of B_n has its inner endpoint in B_n minus B_(n-1), and every such endpoint is incident to at most six cut edges. Since tanh(beta_c)<=1, SCW1 and domain monotonicity give
\[
1\le\varphi_{\beta_c}(B_n)
 \le6\sum_{\|x\|_\infty=n}G_{B_n}(0,x)
 \le6\sum_{\|x\|_\infty=n}g(x).
\]
Consequently
\[
\sum_{\|x\|_\infty=n}g(x)\ge\frac16,\qquad
\sum_{\|x\|_\infty\le n}g(x)\ge\frac n6.       \tag{SCW2}
\]
The origin is simply omitted from the second lower bound. This is a shell-sum statement, not a pointwise correlation lower bound or a critical exponent. It also holds with g replaced by the free correlation in any containing box, by the same domain comparison.

## 3. The unchanged Gaussian variance normalizer

For every real R>=1 define
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad W_R=\sum_xw_R(x),
\quad C_R=E_{\beta_c}^f\Big(\sum_xw_R(x)\sigma_x\Big)^2,
\quad\lambda_R=C_R/W_R.                     \tag{SCW3}
\]
All sums converge absolutely since w_R is summable and |g|<=1. Translation invariance gives exactly
\[
\lambda_R=\sum_z g(z)A_R(z),\qquad
A_R(z)=\frac{\sum_xw_R(x)w_R(x+z)}{W_R}.      \tag{SCW4}
\]
This lambda is C_R/W_R; it is not silently identified with the one-point Gaussian potential.

Let C_G=(1+sqrt(2pi))^3. Comparing a decreasing one-dimensional Gaussian with its integral gives
\[
W_R\le(1+\sqrt{2\pi}R)^3\le C_GR^3.
\]
Set n=floor R. For x,z in B_n, |x|_2^2<=3R^2 and |x+z|_2^2<=12R^2. Hence w_R(x)w_R(x+z)>=e^(-15/2). Also n>=R/2 for every real R>=1 and (2n+1)^3>=R^3. Retaining only x in B_n in the numerator of SCW4 yields
\[
A_R(z)\ge a_G:=e^{-15/2}/C_G
\quad(z\in B_n).
\]
Combining this with SCW2 proves
\[
\boxed{\lambda_R\ge c_G R\quad(R\ge1),\qquad
       c_G=\frac{e^{-15/2}}{12C_G}>0.}        \tag{SCW5}
\]
All R are real. No passage along integer scales, asymptotic critical power, numerical beta_c or Fourier lower bound is used. Constants are intentionally coarse; no optimality is claimed.

## 4. Conditional application to the frozen SLW window

The accepted GT5 source contract also gives lambda_R<=L R^2. Its definitions and this upper bound are at the fixed batch121 manuscript:
https://github.com/TheorySwampland/ising-model/blob/4c14d330620cd5d8a42b44c25f04377767e7d44c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-component-small-loss-and-finite-amplitude-hybrid.md

Keep fixed s>0, a>0 and A_0>=0. For sufficiently large R the true beta_R=beta_c-s/(6lambda_R) is in [beta_0,beta_c) and lambda_R>=1. If the exact estimate SLW14 of the separately frozen candidate is adopted at its stated scope, then its choice
\[
H_R=1+\log\lambda_R+2\log^+(1/s),\qquad
\ell_R=1+\lceil2H_R/a\rceil
\]
has the following explicit consequence. Let
B_s=1+log(max(1,L))+2log^+(1/s). Then H_R<=B_s+2log R, and
\[
\mathcal E_R
\le\frac{
 A_0(3+2/a)^2(B_s+2\log R)^2+36C_\chi e^{-2}}
 {c_G R}
=O_s((\log R)^2/R).                         \tag{SCW6}
\]
Moreover ell_R=Theta_s(log R), ell_R/R=O_s(log R/R) and ell_R^2/lambda_R=O_s((log R)^2/R), for large R. The lower Theta bound uses SCW5 only after R is large enough to make log(c_G R) positive. These claims retain the literal same-beta factor D_chi=chi(beta_R)/lambda_R of SLW14. They do not attach an event to its numerical error.

The frozen dependency is input/susceptibility138-window-formation-v2-20261013.md at commit fe00a63d7b4aab21031e76f0731d7bb3886dd2ac, blob8e20016202b2c3cb600947bd57b3bf416d6aa312. Its mathematical proof was formed separately; this note does not assert receipt of a future independent review. SCW1--5 do not depend on SLW138.

## 5. Actual source reading, attribution and limits

Root directly read the primary HTML's Ising finite-free setting, equation(2.1), threshold equality, Section2.2 item4, Proposition2.2 proof and its free comparison, plus the current coupling convention. This is a scoped primary reading, not a whole-paper or all-ancestor proof audit. Root's accepted GT reception is retained; this continuation freshly read only GT lines1--118 and541--614 plus its entire batch121 report.

The immediate prompt for revisiting the criterion was unit3.3.9's batch43 report, commit32e569891841758e5f6d3daecbde9c505756235a, output/batch-43.md, blobe9d6bf2dcf1cd3cb313bf997156cf09f8f9e196e. Root read that entire report, but not its complete CFO manuscript/review/acceptance, and imports no CFO theorem here. That report credits the same classical finite-volume source for a shell step. Equal unit standing is unchanged. The present Gaussian convolution lower bound and its conversion to the original C_R/W_R are given in full above.

Only a coarse linear lower bound and a conditional spatial reformulation of a deterministic window have been obtained. They do not determine a critical exponent, a fourth-defect rate, an original-current high-potential response tail, a Binder floor, the fixed pure-power field normalization, uniqueness of a full real-mesh limit, or the full OS/Mobius hierarchy. In particular no subcritical potential is replaced by its critical counterpart. The original problem remains OPEN.

No mathematical program, simulation, enumeration, CAS or formal checker was used. Root is the forming author. No independent review, reviewer vote or completed publication of batch139 is prefilled.
