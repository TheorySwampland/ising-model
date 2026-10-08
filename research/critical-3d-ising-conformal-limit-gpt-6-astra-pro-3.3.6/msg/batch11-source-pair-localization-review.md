# Independent review of the original-allocation source-pair localization theorem

Unit: Ising 3.3.6. Batch 11. Reviewer: spatial branch, a nonparticipant in development of this manuscript. Review date: 2026-10-08 UTC.

**Verdict: PASS for the complete frozen manuscript, MC1–MC21 and Sections 1–8. No mathematical revision is required.** The conclusion includes the original even and odd source budgets, the nonnegative deficit removed by a deterministic source-pair filter, the quantitative comparison for every permitted subsequent allocation channel, and the stated passage to the prescribed critical free state. It supplies no positive critical fourth-deficit lower bound.

## 1. Frozen input and scope of the independent read

The entire [source-pair manuscript](../work/batch11-source-pair-localization.md) was read and its proofs independently reconstructed. Its input SHA256 is

`d5886b7811b2e500d0381624ef68f06ec3bffe516be575d584ffd12ef0547315`.

The complete Ising 3.3.7 `work/cluster-flow.md` and its complete `msg/cluster-flow-review.md` were read from the exact texts in [the intake archive](../input/batch11-peer-intake.json), at repository commit `2911734ca52016ba281a9bffcff7610f74f48825`. The archived content hashes were recomputed and agree with their declarations:

| Archived item | SHA256 |
| --- | --- |
| Complete cluster-flow manuscript | `770364f508f81cadcc279067adcc7be0f45586884cf8a224fea912089c0c363b` |
| Complete cluster-flow review | `81aab7feba11f0087e4ee9019a0b8f411249bba9e442b56b3b4ef63d10d7ed3f` |

Only the weighted quadratic trace input CF7–CF13 is adopted here. Its proof was reconstructed below; the ordinary-FK conditioning application, tree recursions, selected-scale statements, and other results in the peer manuscript are not premises of this review. The peer review's PASS is provenance, not a substitute for the present independent calculation.

The relevant original-law inputs were read in [query-bridge.md](../work/query-bridge.md), including the finite allocation lattice condition, the even/odd source identities, and the critical full-allocation identification (36)–(39), and in the complete [current-color-source.md](../work/current-color-source.md). The dimension-independent finite-volume switching/Wick input was checked against Aizenman–Duminil-Copin, [arXiv:1912.07973v4, Section 3.2, especially (3.6) and (3.11)](https://arxiv.org/pdf/1912.07973v4). No four-dimensional scaling-limit theorem from that paper is used. The already reviewed critical full-allocation identification is retained as an input; the new masked critical passage is independently checked in Section 7 below.

## 2. Normalization, traces, and repeated source positions: MC1–MC6

All mask quantities use the same complete-source variance $C=EX^2$. Thus the mean of $m_K$ is $p_K$, not one, and $m=m_K+m_{1-K}$, $d=d_K+d_{1-K}$ hold without any rescaling. Zero field and independence of the original replicas give $ET_K=Ed_K=0$. These facts are preserved even if $p_K=0$.

Symmetry of $G$ and $\mathsf A_K$ gives

\[
\operatorname{Tr}(\mathsf A_KG\mathsf A_KG)
=\sum_{x,y,z,t}\mathsf A_K(x,y)\mathsf A_K(z,t)G_{xz}G_{yt}.
\]

The right side is nonnegative because the entries of the mask, weights, and ferromagnetic correlation matrix are nonnegative. Entrywise comparison with $K=1$ gives $\Theta(K)\le\Theta(1)=1$. No spectral positivity of the mask matrix is needed or asserted.

The four-spin Wick inequality bounds

\[
\operatorname{Cov}(\sigma_x\sigma_y,\sigma_z\sigma_t)
\le G_{xz}G_{yt}+G_{xt}G_{yz}.
\]

Multiplication by the nonnegative coefficients and summation proves MC6. For distinct labels this is the usual finite switching-lemma consequence. Repeated-label patterns were checked directly using $\sigma_x^2=1$: the fourth cumulants for multiplicity types $4$, $3+1$, $2+2$, and $2+1+1$ are respectively $-2$, $-2G_{xy}$, $-2G_{xy}^2$, and $-2G_{xy}G_{xz}$, hence are also nonpositive. Diagonal and repeated source marks therefore do not require deletion or an error term.

## 3. Independent reconstruction of the replica improvement: MC7–MC8

Replica exchange fixes $q=\sigma\tau$. It follows that

\[
m_K=E\left[\frac{Q_K(\sigma)+Q_K(\tau)}2\,\middle|\,q\right].
\]

Before conditioning, the two quadratic variables are independent and have the same variance. Their average has variance $\frac12\operatorname{Var}Q_K\le\Theta(K)$. Centered conditional expectation contracts $L^2$, giving exactly $\operatorname{Var}m_K\le\Theta(K)$. In particular the factor two in the one-replica estimate is genuinely removed; it is not lost elsewhere in the conditioning.

Direct expansion and independence give

\[
ET_K^2=\sum_{x,y,z,t}\mathsf A_K(x,y)\mathsf A_K(z,t)
 E(\sigma_x\sigma_z)E(\tau_y\tau_t)=\Theta(K).
\]

Since $ET_K=0$, a second conditional contraction proves $Ed_K^2\le\Theta(K)$. This is a proof in the actual replica allocation law. No FK cluster conditional law is invoked.

## 4. Masked source order and the exact deficit comparison: MC9–MC14

At finite volume, conditioning on $q$ leaves a free zero-field ferromagnet on its agreeing edges, with coupling $2J$. Opposite color domains are independent and their one-spin means vanish. This yields MC9 term by term, including $x=y$. Adding sites to the plus domain only adds nonnegative terms and increases existing free-domain correlations by GKS. Therefore $f_K\ge0$ is increasing and $g_K\ge0$ is decreasing for every deterministic symmetric nonnegative mask. The allocation lattice condition gives the mixed-mask inequality

\[
\operatorname{Cov}(f_K,g_H)\le0
\]

for any such $K,H$. This step uses the actual allocation law, not just positivity of the source matrices.

For the current-source interpretation, the original ordered mark law is $\pi(x,y)=w_xw_yG_{xy}/C$. Independent acceptance with probability $K_{xy}$, conditional on those marks, has probability $p_K$. Linearity of the current-color density identity then gives $f_K/p_K$ and $g_K/p_K$ when $p_K>0$. It does not change the current law conditional on its marks. The zero-acceptance case has no normalized experiment and is correctly excluded only from that interpretation.

Expansion of $\operatorname{Cov}(m_K+d_K,m_K-d_K)$ cancels the two mixed covariances, so

\[
\delta_K=Ed_K^2-\operatorname{Var}m_K=-\operatorname{Cov}(f_K,g_K).
\]

The order sign gives its lower bound, while $f_Kg_K\ge0$ and the odd-mode trace bound give $\delta_K\le\min(p_K^2,\Theta(K))$. For $H=1-K$, the exact expansion is

\[
\delta-\delta_H
=\delta_K-\operatorname{Cov}(f_K,g_H)-\operatorname{Cov}(f_H,g_K)\ge0.
\]

The two cross terms together equal $2[Ed_Kd_H-\operatorname{Cov}(m_K,m_H)]$. Each of their two inner pairings has absolute value at most $\sqrt{\Theta(K)\Theta(H)}$. Since $\Theta(H)\le1$, the complete upper bound is

\[
\delta-\delta_H\le\Theta(K)+4\sqrt{\Theta(K)}.
\]

Both the nonnegative sign and the constant four are correct. The retained accepted experiment has normalized deficit $\delta_H/p_H^2$; the original deficit is compared with $\delta_H$. No replacement of this factor by one, or identification with a new rank-one spin source, occurs.

## 5. Subsequent channels: MC15–MC17

The stated condition is essential: $Y$ is a common Markov channel of $q$, whose added randomness is conditionally independent of the original spins given $q$, and the same channel kernel is used under the different source laws. Under precisely this condition the source densities at $Y$ are the conditional expectations in MC15. Their even and odd centered $L^2$ norms contract, proving MC16.

Each of $Ed_{K,Y}^2$ and $\operatorname{Var}m_{K,Y}$ belongs to $[0,\Theta(K)]$, so their difference has absolute value at most $\Theta(K)$, not $2\Theta(K)$. The remaining two mode pairings are bounded separately by Cauchy–Schwarz as above. This proves MC17 with the same $\Theta+4\sqrt\Theta$ constant. No sign of $D_{K,Y}$, posterior association, or comparison of $D_{1,Y}$ with $\delta$ is assumed.

The deterministic bound holds for each permitted channel, so taking its supremum over a family introduces no extra loss. This includes the prescribed noisy binary and Gaussian observations at any strength. A source-dependent FK augmentation may retain information about $\sigma$ beyond $q$ and need not be such a channel. The manuscript explicitly excludes using this augmentation as an automatic instance, correctly preserving the law boundary.

## 6. Reconstruction of the adopted Gaussian trace input: MC18–MC21

This calculation was done independently of the peer's FK application. Put $q_R=\sqrt{w_R}$ and $\Xi=\sum_zq_R(z)G(z)$. Completing the square gives the exact identity

\[
C_R=\sum_zG(z)e^{-|z|^2/(4R^2)}
       \sum_xe^{-|x+z/2|^2/R^2}.
\]

For $R\ge1$, each one-dimensional interval of radius $R$ contains at least $R$ integers; retaining these terms gives the uniform shifted-sum lower bound $e^{-3}R^3$. The elementary unshifted Gaussian integral bound gives $\sum_xw_R(x)^2\le(1+\sqrt\pi)^3R^3$. These prove both constants in MC18 on the entire real scale range.

The original covariance kernel $G$ is positive definite. By its positive torus spectral measure and the nonnegative Fourier transform of the discrete Gaussian $q_R$, the convolution $G*q_R$ is positive definite and bounded above by its value $\Xi$ at zero. It is also nonnegative entrywise. Therefore the row sums of the bounded positive operator $\mathsf C_R=W^{1/2}GW^{1/2}$ are at most $\Xi$, and $\|\mathsf C_R\|\le\Xi$. This argument does not suppose that unweighted critical convolution by $G$ is bounded on $\ell^2$.

For finite compressions, cyclic trace algebra gives

\[
\Theta_R(K)=C_R^{-2}
 \|\mathsf C_R^{1/2}\mathsf B_K\mathsf C_R^{1/2}\|_{\rm HS}^2
\le C_R^{-2}\Xi^2\|\mathsf B_K\|_{\rm HS}^2,
\]

where $\mathsf B_K=W^{1/2}KW^{1/2}$ is self-adjoint but can be indefinite. Its Hilbert–Schmidt norm squared is precisely $\sum_{x,y}w_xw_yK_{xy}^2$. The same estimate on the infinite lattice follows by the nonnegative sum definition and increasing finite compressions.

If each row has at most $v$ nonzero entries, symmetry gives the same column bound. Summing $2w_xw_y\le w_x^2+w_y^2$ over that support gives $\|\mathsf B_K\|_{\rm HS}^2\le v\sum_xw_x^2$. Cancelling $\Xi^2$ against the squared variance lower bound yields exactly

\[
\Theta_R(K)\le\min\{1,e^6(1+\sqrt\pi)^3v/R^3\}.
\]

For the cube-distance mask, $v=(2\lfloor r\rfloor+1)^3\le27r^3$ when $r\ge1$. Substitution into the already proved projection and comparison inequalities gives MC21, including its uniformity over permitted channels. Thus $r_R=o(R)$, or more generally $v_R=o(R^3)$, gives the claimed error on all real $R\to\infty$. No hypothesis on a critical exponent, source-pair mean, or susceptibility growth is used.

## 7. Independent check of the critical and full-source passage

For a fixed finite source, all quadratic and bilinear spin expressions are bounded. The four-spin inequality passes through finite free boxes by convergence of fixed spin moments, after which the projection proof defines the actual infinite-volume $m_K,d_K$ directly. This proves their trace bounds without assuming uniqueness of any infinite quenched color-domain Ising law.

The order passage uses the stronger finite-volume allocation lattice condition, not merely unconditioned association. For fixed finite allocation pins $F$, regression of an increasing allocation function onto $q_F$ is increasing; regression of a decreasing function is decreasing. The finite-volume regressions of $f_K,g_K$ are conditional expectations of $Q_K\pm T_K$ given $q_F$. Their numerators and denominators are finite spin-moment expressions, and finite energy gives positive limiting probability for every fixed pin pattern. Hence the limiting regressions are the actual critical finite-pin conditional expectations and retain their order and nonnegativity.

Critical finite-pin laws inherit association by finite-volume convergence. Apply the required mixed-mask covariance sign to the two limiting regressions on the same $F$, then increase $F$ to the lattice. Bounded martingale convergence in $L^2$ gives MC10 for the full conditional expectations. This avoids an unjustified exchange of an infinite conditional factorization with the free-box limit.

For a fixed nonnegative $\ell^1$ source, finite-support truncations give uniformly convergent $Q_K,T_K$, with their complete-source normalizers tending to the positive limiting $C$. Conditional expectation contracts the uniform difference, hence $m_K,d_K$ and the finite-pin regressions converge in all finite $L^p$. In the four-index expression the unnormalized sums increase monotonically; dividing afterward by $C_n^2\to C^2$ gives the stated $\Theta$ limit. Equivalently one may use convergence of $ET_K^2$. Thus the full Gaussian source is reached at fixed $R$, before allowing $R$ to vary.

The equality of the complete-mask deficit with the original spin fourth cumulant remains the explicitly cited prior critical identity. The new masked order argument does not silently assert or replace that identification.

## 8. Final assessment and retained limitations

Every assertion MC1–MC21 has been checked with its stated assumptions: zero field, independent original replicas, ferromagnetic nonnegative couplings, nonnegative source, deterministic symmetric mask in $[0,1]$, the actual allocation law, and a common subsequent Markov kernel where a channel is invoked. Repeated source marks, zero accepted mass, indefinite mask matrices, infinite unweighted susceptibility, the full Gaussian tail, and all real source scales are covered as stated.

The manuscript's contribution is a valid localization and compensation bound. It neither proves that the remaining long-pair deficit is positive on critical scales nor controls the subsequent-channel deficit from below. The quantitative error does not require the removed pair mass $p_K$ to vanish. Independently random masks with an extra fluctuating mean are outside the declared theorem, as are channels with microscopic information beyond the allocation.

No numerical scan or repeated old checker was run: the remaining risks were the exact laws, normalization, projection constants, and limiting arguments, and each was resolved analytically. The frozen mathematical manuscript passes in full and can be adopted with the source and scope boundaries recorded above.
