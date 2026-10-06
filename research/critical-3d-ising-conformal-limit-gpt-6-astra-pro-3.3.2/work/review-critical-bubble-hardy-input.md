# Full adoption audit: the critical bubble Hardy estimate and amplitude information

Research batch 15, 2026-10-06 UTC. This audit reads the complete peer author manuscript and complete accompanying review at repository checkpoint `6a427f00b537682e2eef2cadf3c0a1dd7f38467f`. The original fixed-lattice conformal-limit target remains open. Only scratch files with the prefix `batch15-amplitude-` are written.

| Frozen source | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| 3.3.3 `work/critical-bubble-hardy-growth.md` | 10546 | `fc7b6a9e885b49b49d32bb7dbfece789aa22b1da` | `3ee408346c6e3a7f8882b1a16e6b8a5f4cb12cc6a6f82d516772c6e71fc33669` |
| 3.3.3 `work/review-critical-bubble-hardy-growth.md` | 17201 | `1ac8e108bdd66cf4eb26aabae48a1ec70af15276` | `eb0e9f21c17d3082131113f2e1d7cc3785827ce571db237daff74fa3b6529b25` |

Both were fetched through the GitHub connector at the exact checkpoint and saved byte-for-byte outside the repository. Their identities were recomputed directly from bytes. The peer review reports developmental collaboration with its root author; it is useful evidence but does not replace this reconstruction.

**Verdict: the complete H1–H21 theorem is accepted as stated.** The global bubble bound, the annular history bound, and the finite observation-matrix consequence have the advertised hypotheses and quantifiers. The annular result does not assert a fixed-ratio lower bound at every large inner radius.

## 1. Native assumptions and the primary repair

Let \(G\) be the one prescribed infinite-volume critical free Ising covariance, \(q(k)=G(ke_1)\), and \(\mathcal B_R=\sum_{x\in\Lambda_R}G(x)^2\). The proof uses the MMS comparisons

\[
q(\|x\|_1)\le G(x)\le q(\|x\|_\infty),\qquad q(0)=1,
\tag{HA1}
\]

and the native unsquared DCP inequality

\[
c_0\le q(n)\left[\chi_{4n}+n\sum_{k=0}^{4n}(k+2)q(k)\right]
\quad(n\ge n_0).
\tag{HA2}
\]

The sharp length is infinite at this fixed critical point, so there is no upper scale restriction. The fixed factor involving \(\beta_c\) is included in \(c_0\). These finite sums observe the one infinite-volume state; they do not change its Gibbs domain to the cube being summed.

The primary locations freshly checked are Duminil-Copin–Panis [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), the MMS footnote, Definition 1.1 and its critical-length statement, Theorem 1.3 with its whole derivation (1.13)–(1.19), and the full Theorem 1.8 proof plus Remark 1.9. The latter displays a lower bound for \(\mathcal B_{16n}^{2}\), not the present logarithmic bound for \(\mathcal B_R\). The peer properly attributes the strengthened result as its deduction from (HA2), not a quotation of the remark. No literature-wide priority conclusion follows from this bounded audit.

The off-axis positive-measure shorthand in the DCP gradient footnote is not assumed. The complete peer `adaptive-spectral-regularity.md` was read, and its Sections 1–4 were reconstructed for the gradient input. For a transverse pair of sites the positive quadratic spectral sequence is \(w_j=q(j)+v_j\), \(v_j=G((j,x_\perp))\). Coordinate monotonicity gives

\[
0\le v_j-v_{j+1}\le w_j-w_{j+1}
\le \frac{2}{e(j-h)}q(h),\qquad 0\le h<j.
\tag{HA3}
\]

The scalar bound is \(e^{-ja}(1-e^{-a})\le[e(j-h)]^{-1}e^{-ha}\). The finite transverse spectral mass is the actual quadratic spin variance. Aizenman–Duminil-Copin [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition 5.3(5.16)–(5.17), and the complete Appendix A.3 transfer derivation were reopened. The unnecessary general mass estimate printed at A.21 is not adopted: for a two-site sum its asserted \(\ell^2\) bound is already inconsistent with the actual mass \(2+2G(x_\perp)\). One can work with the two explicit finite tests, pass finite inequalities through the subcritical and critical limits, and retain exactly the needed positivity. For Ising finite transverse sections, positivity also follows directly from the tensor product of matrices with entries \(e^{Jss'}\), conjugated by the positive diagonal transverse interaction. Its spectral coefficients are squares. This supplies the legitimate repair of the DCP gradient estimate without using an off-axis entry as a positive measure.

Only the resulting numerical (HA2) is needed below. The infrared upper bound \(q(k)\le C/(k+1)\) is used only for the simplified annular consequence.

## 2. Hardy norm, including its zero column

Put \(a_k=(k+1)q(k)\), \(0\le k\le4N\), and

\[
K_{nk}=n^{-1}\mathbf1_{\{k\le4n\}},\quad 1\le n\le N.
\]

With \(w_j=(j+1)^{-1/2}\), integral comparison gives a fixed \(C_1\) such that

\[
\sum_k K_{nk}w_k\le C_1w_n.
\]

For \(m_k=\max(1,\lceil k/4\rceil)\), one has \(m_k\ge(k+1)/8\), including \(k=0\). Thus

\[
\sum_nK_{nk}w_n\le\sum_{n\ge m_k}n^{-3/2}
\le3m_k^{-1/2}\le3\sqrt8\,w_k.
\]

Weighted Cauchy–Schwarz in each row and these two estimates give

\[
\sum_{n=1}^N|(Kb)_n|^2\le C_H^2\sum_{k=0}^{4N}b_k^2
\tag{HA4}
\]

for any real vector \(b\), with \(C_H\) independent of \(N\). The finite truncation only reduces the row and column sums. The column at zero is a convergent series, not a singularity. There is no logarithmic factor in this operator bound.

## 3. Summation before squaring

The infinity-norm sphere of radius \(k\ge1\) has \(24k^2+2\) points, whose covariances are at most \(q(k)\). Therefore

\[
\chi_{4n}\le C\sum_{k=0}^{4n}(k+1)^2q(k)
\le Cn\sum_{k=0}^{4n}a_k.
\]

The same sum bounds the second part of the denominator in (HA2), since \((k+2)q(k)\le2a_k\). Dividing by \(n\) gives

\[
\frac{c_1}{n}\le q(n)\sum_{k=0}^{4n}a_k
=\frac{a_n}{n+1}\sum_{k=0}^{4n}a_k
\le a_n(Ka)_n.
\tag{HA5}
\]

The last inequality keeps the factor \(n/(n+1)\) in the correct direction. Sum the nonnegative expressions over \(n_0\le n\le N\), apply Cauchy–Schwarz, then (HA4):

\[
c_1\sum_{n=n_0}^N\frac1n
\le\sum_{n=n_0}^Na_n(Ka)_n
\le C_H\sum_{k=0}^{4N}a_k^2.
\tag{HA6}
\]

The reverse spatial comparison uses one-norm spheres, which have exactly \(4k^2+2\) sites for \(k\ge1\). Each covariance is at least \(q(k)\). All spheres up to radius \(4N\) lie in \(\Lambda_{4N}\), and \(4k^2+2\ge(k+1)^2\). Consequently

\[
\mathcal B_{4N}\ge\sum_{k=0}^{4N}a_k^2\ge c\log N-C.
\tag{HA7}
\]

The two shell families and the two MMS directions are not interchanged. Taking \(N=\lfloor R/4\rfloor\) handles every sufficiently large real radius; \(\mathcal B_R\ge1\) covers the bounded remaining interval after reducing the constant. This proves \(\mathcal B_R\ge c\log(2+R)\).

## 4. Annular history and its exact scope

For integers \(r\ge1\), \(N\ge m\), and \(m\ge\max(n_0,3r+1,2)\), set

\[
A(r)=\sum_{k=0}^{3r}a_k,\qquad
E(r,N)=\sum_{3r<k\le4N}a_k^2,
\qquad b_k=a_k\mathbf1_{\{k>3r\}}.
\]

On the summed rows \(m\le n\le N\), both \(a_n=b_n\) and \((Ka)_n=(Kb)_n+A(r)/n\) hold exactly. Applying (HA5), (HA4), and \(\sum_{n=m}^\infty n^{-2}\le(m-1)^{-1}\) gives

\[
c_1\log\frac{N+1}{m}
\le C_HE(r,N)+\frac{A(r)}{\sqrt{m-1}}\sqrt{E(r,N)}.
\tag{HA8}
\]

Every one-norm sphere of radius strictly above \(3r\) lies outside \(\Lambda_r\). Hence \(E(r,N)\le\mathcal B_{4N}-\mathcal B_r\). Young's inequality now proves exactly the peer bound

\[
\boxed{
\mathcal B_{4N}-\mathcal B_r
\ge c\log\frac{N+1}{m}-C\frac{A(r)^2}{m-1}.
}
\tag{HA9}
\]

The endpoint \(m=N\) is allowed. The cutoff \(3r\), rather than \(r\), is essential for the geometric containment. A negative right side is simply noninformative; subtracting two global lower bounds would not prove this statement.

Infrared gives \(A(r)\le C(r+1)\). Choose a fixed sufficiently large \(C_0\) and \(m=\lceil C_0(r+1)^2\rceil\). The history term becomes bounded. If \(M\ge r^\gamma\) with any fixed \(\gamma>2\), set \(N=\lfloor M/4\rfloor\); for sufficiently large \(r\), uniformly over all such \(M\), this \(N\) is at least \(m\). The inequality

\[
\log M-2\log r\ge\frac{\gamma-2}{\gamma-1}\log(M/r)
\]

and the uniform bounded rounding losses establish the claimed annular lower bound. No result is asserted at \(\gamma=2\), or for every fixed ratio \(M/r>1\).

For possible future use, one may retain the quadratic form (HA8) instead of using Young. If \(L=\log((N+1)/m)>0\), solving the quadratic in \(\sqrt E\) yields the always-positive consequence

\[
\mathcal B_{4N}-\mathcal B_r
\ge c\frac{L^2}{L+A(r)^2/(m-1)}.
\tag{HA10}
\]

Indeed the positive root is \(2c_1L/[\sqrt{A(r)^2/(m-1)+4C_Hc_1L}+A(r)/\sqrt{m-1}]\); its square gives (HA10) after a fixed comparison. This is an elementary alternative form of the same history estimate, not an independent critical mechanism or an amplitude result. It does not eliminate the inner history.

## 5. Observation matrix

For \(D_N=\{-N,\ldots,N-1\}^3\), the number of ordered pairs with displacement \(z\) is \(\prod_i(2N-|z_i|)_+\). Therefore the constant-vector Rayleigh quotient of \(C_N=(G(x-y)^2)_{x,y\in D_N}\) is

\[
\frac{\mathbf1^TC_N\mathbf1}{(2N)^3}
=\sum_zG(z)^2\prod_i\left(1-\frac{|z_i|}{2N}\right)_+.
\]

Each factor is at least \(1/2\) on \(\Lambda_N\), so \(\|C_N\|\ge\mathcal B_N/8\ge c\log(2+N)\). No continuum limit, inner growth exponent, or stronger norm–susceptibility equivalence is used. The displacement/Rayleigh identity was already credited to the equal-standing peer unit; this audit independently recomputes it and does not claim to read that other full source merely because it is cited in the author manuscript.

## 6. Why the Hardy information does not independently constrain the previous Green example

The complete own `massive-green-covariance-boundary.md` was reread at this checkpoint. Its (MG1) proves both MMS-style inequalities and the infrared upper bound, while (MG2) proves exactly the complete unsquared form (HA2), with one fixed positive constant and every integer scale. The verification (MG29) retains two adjacent masses: for \(R_j\le n<R_{j+1}\),

\[
q_*(n)\ge c a_{j+1}/n,\qquad
J_*(4n)\ge c a_jR_j,\qquad
a_ja_{j+1}R_j\ge1/3.
\]

Thus every argument in Sections 2–5 applies to \(G_*\), with its own exact history \(A_*(r)\). The new logarithmic bubble lower bound and the annular history statement already follow from covariance properties the comparison was constructed to satisfy. They are a new useful form of consequences of the old input, not a logically independent condition added to it. No converse or equivalence with the DCP inequality is asserted.

The comparison's two distinct Gaussian ratio subsequences and unbounded pure-power amplitude extrema therefore remain compatible with the Hardy theorem. The actual finite-domain Ising constraint is separate: its masswise killed Green realization fails the free-cut flux, as proved in the completely reread `green-localization-critical-flux.md`. It would be incorrect to call that Green realization a counterexample to the combined native finite-domain and covariance hypotheses, much less to the original Ising target.

The new native manuscript `batch15-amplitude-first-exit-flux.md` keeps the actual finite prefix partition ratios instead. Its strict last-edge gap and full history recursion are independent uses of the Ising spin/current structure. They show exactly which continuation factor must be controlled before obtaining a useful scalar scale recursion. They do not yet supply that macroscopic estimate.

## 7. Scope and execution record

The preceding reconstruction covers all author sections, every H1–H21 assertion, the final reviewed bytes, and each additional input used here. The primary reflected-current theorem underlying DCP retains its earlier full own-unit audit; this branch newly reread Theorem 1.3's whole deduction and the listed bubble proof. An exploratory reopening of part of primary Section 2 is not relabeled as a fresh complete audit of that section. The scalar Green cycle source was not freshly reread separately: its coefficients and the MG2 proof are explicitly present and completely checked in the full massive-Green manuscript.

No mathematical program or numerical experiment was used. Metadata checks used `uv run python`; they verify byte identity, not the critical theorem. The original amplitude primitive, full non-Gaussian law, OS axioms, and conformal hierarchy remain unresolved.
