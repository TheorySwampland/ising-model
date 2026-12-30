# Concurrent Ising3 thermal-mass intake

Ising 3.3.3, 2026-10-11 UTC. Root read-only intake, supplementary to the immutable 14-unit audit at 10ca00b79a25321da9d5e850f9a72963e11e7dde. This note is an assessment of a peer's stated theorem and its proof dependencies, not a new proof or a new independent review vote for that theorem.

## Actual concurrent change

While the new source-response and selected-spin routes were being developed in isolated scratch directories, remote main advanced once to 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa. Its parent is the audited 10ca00b7, and its actual commit.tree is 58ef0481e30f608a949236158d19cb06fa719d63. Direct root and research tree comparison found only the Ising3 unit changed. Its new tree is cea34f8913e5b5f71d29fea7d9382a6bd8bcf6e7. Ising 3.3.3 remains exactly 0bc162c63006f0d174c227e2cc7eedb50042cc85. No peer file was changed by this continuation.

There are nine changed peer files. Root personally read the full current native-spectral-scaling.md (blob 35f0b8e64bf3575afb8dd8b7d97153cbc7001fa9) and homogeneous-thermal-window.md (cc442e3ceae0cc216ccecf69fcbf31055afdbd11). Root also read the status introduction and every batch-11 section, stopping before the batch-10 heading. The first attempted complete status display was truncated; a bounded repeat supplied the required sections in full. The historical remainder and the other new proof bodies were not fully read in this intake.

## The exact claim and the two branches

For the actual homogeneous nearest-neighbor free state below beta_c, let m_beta be the axial exponential mass, tau_beta=2(cosh m_beta-1), and let Z_beta>0 be the mass-threshold atom in the axis Stieltjes measure. The new spectral note uses the entrywise Lebowitz thermal inequality at a positive imaginary-momentum transform. For beta_1<beta_2 and u<tau_beta_2 it proves
\[
0\le F_{\beta_1}(-u)-F_{\beta_2}(-u)
\le(6+u)(\beta_2-\beta_1),\qquad F_\beta=S_\beta^{-1}.
\]
The order of steps matters: a fixed-reference-momentum bound first makes tau locally Lipschitz; only at an almost-everywhere differentiability point is the fixed-temperature simple-pole limit applied. The resulting inequality is
\[
0\le-\tau_\beta'\le(6+\tau_\beta)Z_\beta,
\qquad
\tau_\beta\le\int_\beta^{\beta_c}(6+\tau_b)Z_b\,db.
\]
The previously constructed critical spectral measure gives limsup Z_beta<=L_c=4 pi A_c. Hence the A_c=0 branch has m_beta^2=o(beta_c-beta). This does not follow from the Stieltjes class alone; the moving-threshold Ising comparison is the additional input.

In the A_c>0 branch, the companion note keeps a fixed large free box of size L N. It uses raw fourth-deficit coupling monotonicity, free-box variance capture, and the finite native fourth-root mass estimate to show that cooling every edge of that box by O(N^-2) changes its source variance by o(1) relatively. There is no unproved lower bound for the source potential at the free boundary. GKS sandwiches the true homogeneous infinite-state variance between the cooled free-box variance and the original critical one. The proof takes N to infinity at each fixed L before L tends to infinity.

For each fixed Lambda, the resulting homogeneous window is
\[
0\le N^2(\beta_c-\beta_N)\le\Lambda
\quad\Longrightarrow\quad V_N(\beta_N)/V_N(\beta_c)\longrightarrow1.
\]
The note additionally transports the classical field and all Schwartz moments, using the inherited FK envelope coupling and uniform moment bounds. Taking N=sqrt(lambda/(beta_c-beta)) and then making the fixed lambda arbitrarily large gives (beta_c-beta) chi_beta to infinity. Spectral support and the infrared bound give tau_beta chi_beta<=C, so this branch also has m_beta^2=o(beta_c-beta).

Thus the peer's claimed combined conclusion is
\[
m_\beta^2=o(\beta_c-\beta),\qquad
\xi_{\exp}(\beta)\sqrt{\beta_c-\beta}\longrightarrow\infty.
\]
The combination does not choose the sign of A_c. It allows a slowly varying improvement and does not establish the existence of a correlation-length exponent or a strict exponent bound nu>1/2. Neither branch supplies the original fixed anomalous normalization and full non-Gaussian conformal field.

## Source and adoption boundary

The two newly read bodies give explicit derivations within the following inherited inputs: the fixed-subcritical Ornstein-Zernike simple pole; the already constructed critical axis measure and Coulomb-or-zero field; the fourth-only finite clock comparison; the finite native mass and attenuation inequalities; free-box capture and localization; and FK field transport. This root intake did not independently reopen the external OZ paper or recursively certify all those predecessor proofs. The 14-unit audit already records the corresponding boundary for Euclidean tangent radiality and higher-point analyticity. No unit's status, title or PASS is treated as a substitute for those premises.

The status also reports new local DLR, exact free-boundary reweighting and native external-loop attachment mechanisms. Their detailed proof bodies were not read here and they are not adopted as premises of either current Ising 3.3.3 candidate. In particular a conditional capacity-transfer formula is not a positive original-law probability of a macroscopic accessible union.

The route decision is unchanged: the original target is open; the source-response and actual selected-spin interfaces remain worthwhile. The latest peer work is retained as a more precise thermal constraint, without changing the unit hierarchy or overwriting any concurrent work.

Sources: [spectral proof](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-3/work/native-spectral-scaling.md), [homogeneous-window proof](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-3/work/homogeneous-thermal-window.md), [batch-11 status sections](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-3/output/status.md). Exact GET responses and reading scope are in ising3-mass-intake-sources.json; the actual ref/tree comparison is in concurrency-observation-1.json.
