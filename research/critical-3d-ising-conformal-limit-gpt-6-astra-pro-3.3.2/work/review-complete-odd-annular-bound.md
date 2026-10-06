# Independent review of the complete odd-source annular bound

Research batch 15, 2026-10-06 UTC. Reviewer: root of independent Ising unit 3.3.2. The complete original fixed-lattice target remains open. This is an independent mathematical reconstruction within the research collaboration, not external or formal certification.

## 1. Reviewed text and decision

The complete first freeze of the radial manuscript was read, and every OA1–OA25 argument was reconstructed. Root then requested an explicit cylinder-test and monotone-class passage for equality of the limiting total-current measures. The final manuscript incorporates that precision.

Final reviewed author file: batch15-radial-complete-odd-annular-bound.md, 18,285 bytes, SHA256 c2b4b5f392e3569686e0701521a46f6438cd336f3acf36e0b27e898f34c7fc85, computed Git blob e914ebde3788557dea94110e54ba1e09b63390a3. The proof uses the fixed checkpoint 6a427f00b537682e2eef2cadf3c0a1dd7f38467f and the unchanged own batch-14 inputs.

**Decision: accept OA1–OA25 with their stated hypotheses and retained exterior modulus.** In particular, OA24 bounds the actual positive deficit before its complete odd-source average, with the original \(H_{N,u}(z)\) denominator and no normalization by the far-event probability. It supplies no rate for the exterior modulus on growing annuli, no signed radial Cauchy bound, and no all-mesh field limit.

The companion occurrence-level Palm proof was also completely read, including the full-index correction RP13a and the later limiting-measure precision. Its final reviewed version has SHA256 a07afb6222807a51e336c6f5faf2f1fb11c0cf9e13878f827fc48acde720c2f3. The interaction branch independently checks that companion proof separately. The present review does not replace its all-order selected-surplus audit.

## 2. Exact one-sided comparison

Fix the root, an odd list of \(r\) occurrences, a second root, and a connected common window avoiding all occurrences. Source sets are reduced modulo two, while every occurrence remains in the counts. The ordinary switching identity is applied with a test of the complete total current. Thus its sum over possible partner indices gives
\[
 S_x=F_x\Omega_x,\qquad
 \lambda_x=\frac{K_x}{\Omega_x}\nu_x,
 \qquad 1\le\Omega_x\le r.
\]
These are identities of total laws, not equalities of the separate colors.

First-entry localization shows that the number \(\widehat K_B\) of remote occurrences whose components meet the window is a function of the exterior total after wiring the window. The crossing edges remain. It is odd and belongs to \([1,r]\) on either source law. In particular, for \(h_B=1/\widehat K_B\) and
\[
 e_x=E_{\nu_x}\frac{M_B^x}{\widehat K_B},
\]
one obtains
\[
 \lambda_x(h_B)=\frac{1-e_x}{\Omega_x}.
\]
The terms \(M_B^x\) keep the nonroot components that wiring can merge with the root. They are not assumed to vanish.

Set \(R=\Omega_v/\Omega_u\). Direct subtraction gives
\[
 \Omega_v[\lambda_u(h_B)-\lambda_v(h_B)]
 =R-1-R e_u+e_v.
\]
Consequently
\[
 R-1=\Omega_v[\lambda_u(h_B)-\lambda_v(h_B)]+R e_u-e_v.
\]
The oscillation of \(h_B\) is at most \(1-1/r\), and \(R\le r\). The common-spectator Markov kernel gives
\[
 \operatorname{TV}(\lambda_u^{\rm ext},\lambda_v^{\rm ext})
 \le \operatorname{TV}(a_u,a_v)+\sum_i a_{u,i}\epsilon_i(B)
 =\mathfrak d_B.
\]
Discarding only the favorable term \(-e_v\) proves precisely
\[
 R-1\le(r-1)\mathfrak d_B+r e_u.
\]
This check is consequential: estimating \(|\Omega_v-\Omega_u|\) first would pay an unnecessary extra power of \(r\).

If every pair ratio differs from one by at most \(\eta<1\), then
\[
 \bar r=S_v/S_u\in[1-\eta,1+\eta],
 \qquad \operatorname{TV}(a_u,a_v)\le\eta/(1-\eta).
\]
For the latter inequality, substitute \(a_{v,i}=a_{u,i}r_i/\bar r\) into the half-\(\ell^1\) formula for TV and use \(|r_i-\bar r|\le2\eta\). Since \(F_u/F_v=R/\bar r\), this gives
\[
 \left(\frac{F_u}{F_v}-1\right)_+
 \le \frac{\eta+(r-1)\mathfrak d_B+r e_u}{1-\eta}.
\]
The direction is the one needed for the reciprocal annular mean. At \(r=1\), both \(M_B\) and the exterior-mixing coefficient vanish. This is a useful exact endpoint check, not a numerical test.

## 3. Root exclusion and repeated positions

For a boundary point \(y\) distinct from the root and every remote occurrence, the reviewed two-switch argument bounds
\[
 F_u E_{\nu_u}M_y
 \le 2\sum_{i<j}
 G_{yp_i}G_{yp_j}
 g_{\{u\}\triangle A(\mathbf p\setminus\{i,j\})}.
\]
After the first switch, the sourced component at \(y\) is constrained to avoid the root. Source parity therefore forces it to meet a surviving source represented by another occurrence index. Removing the exclusion before that reasoning would lose the estimate. The auxiliary vacuum in the second step is used only to dominate a single-current connection probability; it is not inserted into the original total law.

The sum runs over indices. When \(p_i=p_j\), removing the two indices toggles their common site twice. The displayed remaining correlation is then the original \(F_u\), and \(G_{p_ip_j}=1\). Thus the repeated-position terms are included rather than discarded.

GKS gives
\[
 G_{p_ip_j}
 g_{\{u\}\triangle A(\mathbf p\setminus\{i,j\})}
 \le F_u.
\]
Division by this actual positive source moment yields
\[
 e_u\le
 2\sum_{y\in\partial_{\rm in}B}\sum_{i<j}
 \frac{G_{yp_i}G_{yp_j}}{G_{p_ip_j}}.
\]
For distinct remote sites, the adopted critical bridge bound has exponent every \(\kappa<1/3\). For repeated sites the quotient is \(G_{yp_i}^2\), and the infrared estimate supplies the weaker required bound immediately. With every occurrence outside the radius-\(D\) cube and \(s\le D/2\), this proves
\[
 e_u\le C_\kappa\binom r2(1+s)^2(D-s)^{-\kappa}.
\]
The factor \(r\) in the preceding relative comparison therefore leaves degree at most three. There is no dependence on the number of even subsets of the list.

## 4. Reciprocal annular mean and complete source sum

The annular reciprocal is
\[
 d_j=\frac{F_u}{\sum_v\ell_j(v)F_v},
 \qquad \ell_j(v)=G_{uv}/V_j.
\]
If \(F_u/F_v\le1+B_j^*\) for every marker, then
\(\sum_v\ell_j(v)F_v\ge F_u/(1+B_j^*)\).
Hence \((d_j-1)_+\le B_j^*\). This argument bounds the source-specific positive part first. It does not replace an average of reciprocals by the reciprocal of an averaged source profile.

The resulting fixed-list estimate is
\[
 (d_j-1)_+
 \le C_\kappa r[\mathfrak m_{2R_j}(s_j)+\eta_j]
 +C_\kappa r\binom r2(1+s_j)^2(D-s_j)^{-\kappa}.
\]
The pair current in the exterior discrepancy keeps its original endpoint. The many-source spectator is the same on both sides, so adding it is a common Markov kernel. No separate mixing premise is needed for that kernel. This does not imply independence of observables of the original two-color total.

For the exact odd Taylor law,
\[
 q(r,\mathbf p)=
 \frac{z^r}{r!\,H_{N,u}(z)}
 \prod_i f_N(p_i)\,
 g_{\{u\}\triangle A(\mathbf p)},
\]
one-mark pairing and the linear term of \(H\) give
\[
 q(r=2j+1)\le\frac{(z^2/2)^j}{j!}.
\]
The factors \((2j+1)!!/(2j+1)!=1/(2^j j!)\) and the same \((Gf_N)(u)\) cancel exactly. Therefore every fixed moment of \(r\), including \(r\binom r2\), is bounded uniformly in the real Gaussian width and the root for \(0<z\le Z\).

Tonelli now passes the fixed-list estimate through the complete series, retaining the original near-list exclusion as a subprobability:
\[
 \overline{\mathcal D}_{N,u}^z(D)
 \le C_{Z,\kappa}\sum_{j<L}w_j
 \bigl[
 \mathfrak m_{2R_j}(s_j)+\eta_j+
 (1+s_j)^2(D-s_j)^{-\kappa}
 \bigr].
\]
No far probability, Binder defect, or truncated-order normalizer is inserted.

For proportional buffers in a geometrically separated family, summing
\((L-j)C_{\rm sep}^{-2(L-j)}\) and
\((L-j)C_{\rm sep}^{-(L-j)}\)
gives the stated \(L^{-2}\) area and pair-gradient gains. For one common enlarged buffer, \(\sum_jw_j=(L-1)/L\); the \(L^{-2}\) gain is unavailable. The \(L=1\) sums are empty. These radius distinctions are correctly retained.

## 5. Critical passage and external theorem scope

The finite proof uses one fixed finite source list and window. In the prescribed critical free state, the retained fixed-source two-current theorem gives finite marked components. Truncating their records to finitely many finite sets, with all zero crossing counts included, passes the switching identity against bounded total-current cylinder tests. The weighted measures have finite mass because the occurrence count is bounded for a fixed list. Equality on cylinders then extends by uniqueness of finite measures and monotone class to every bounded total-current test.

This is the needed justification for using the limiting exterior measures directly. It is not a claim that weak convergence alone passes an arbitrary nonlocal exterior function. In particular, the proof never substitutes an infinite-volume exterior TV distance for a limsup of finite-volume exterior TV distances.

Only after this fixed-source passage are the Gaussian source cutoff and all Taylor orders removed. Their variances remain at most one under the unchanged full-source normalizing constant, and the displayed factorial majorants apply. The exact complete \(H\) denominator is obtained before any width, buffer or source separation grows.

Root freshly reopened Panis, arXiv:2406.15243v1, the ordinary-current definitions, Theorem 2.4 (2.8–2.10), and the full Section 3.1 construction proof. Its exterior theorem is qualitative in dimension three. The one-edge adjustment is necessary because the current exterior here includes crossing edges. Its whole Section 5 proof remains the previously audited theorem input; any additional branch reading is recorded separately, and no fresh whole-paper read by root is claimed.

The current bridge and microscopic ratio bounds are retained at the exact peer version identified in the author and its full source audit. Root's separate full reading of the new three-port manuscript confirmed its source weights, good-record factor two, zero-domain sectors, exterior measurability and source-tail denominator. This all-order deduction does not extend a three-dimensional qualitative input into a quantitative growing-window theorem.

## 6. Remaining boundary

The new inequality controls the actual nonlinear positive deficit in the earlier odd-source local-current budget. Its remaining unknown is the growing-window pair exterior modulus, together with the actual cost of enlarging the buffers. Its nonnegative structure supplies no sign to the macroscopic radial covariance in the companion Palm formula.

In that formula the first factor is the random source-position score \(|u|^2/N^2-k_N\), not a local current observable at fixed sources. Conditional independence of current colors cannot factor it from the translated-window exterior count. Even a scalar Gaussian-source MGF limit would leave joint Schwartz-test uniqueness, fixed pure-power amplitude, a persistent non-Gaussian witness, and the final OS/Möbius statements to prove.

No mathematical executable or finite enumeration was used in this review. Source hashes and publication-scope checks are metadata only.
