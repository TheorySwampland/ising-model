# Down-up source scope and the exact raw-layer drop frame

Scratch research checkpoint, 2026-10-07. No repository change. This note does not establish a raw-degree Jackson inequality, CP17, or boundary sufficiency. The finite algebra in §§2–4 is derived here; the sufficient induction from a linear-in-degree frame bound is being written independently by the old-unit auditor. Existing finite numerical checks are evidence for testing, not estimates for the critical lattice.

## 1. Primary reading scope and dimensional dependence

The directly read primary sources are:

| Source | Direct scope used | Outcome |
|---|---|---|
| Bafna–Hopkins–Kaufman–Lovett, arXiv:2011.04658v3, 2021-07-18, https://arxiv.org/html/2011.04658v3 | Definitions and result statements in §§2, 5; §7.3–7.5 statements and displayed induction proof, §7.6–7.11 statements | The approximate level decomposition depends on the ambient walk level, not only the desired retained polynomial degree. |
| Hopkins, arXiv:2606.29449v1, 2026-06-28, https://arxiv.org/pdf/2606.29449 | §1 result statements; §3.2–3.3; Appendix B proof and Appendix C localization identity | There is a full quadratic-form statement on the correct orthogonal flag, but its supplied weights do not grow with fixed polynomial degree in the required dimension limit. This is a scoped reconstruction, not an audit of the entire paper. |
| Gaitonde–Hopkins–Kaufman–Lovett–Zhang, RANDOM 2022, DOI 10.4230/LIPIcs.APPROX/RANDOM.2022.16 | Primary PDF pp.1–4, abstract, setup and informal Theorems 1–2 only | Its improved spectral-stripping error still has ambient-level dependent constants; no theorem from its unreviewed later proof is imported. |
| Koehler–Lee–Vuong, COLT 2025, https://proceedings.mlr.press/v291/koehler25a.html | Publisher title and abstract only | “Higher-order spectral gap” there concerns finitely many slow spectral modes of a semigroup, not this prescribed raw-polynomial flag. No proof is imported. |

BHKL Lemma 7.4 and Proposition 7.5 require strong local expansion, with the latter assuming \(\gamma\le2^{-\Omega(k)}\). Its displayed error contains
\(\gamma h(k+h)\binom{k}{i}\). Taking the walk level \(k=n\), the number of observed coordinates, does not produce a dimension-free result from a fixed row bound. Their appendix refinement does not remove the strong-expansion regime stated in the paper.

Hopkins Definition 3.5 uses
\(\operatorname{Im}U_i^n\cap\ker D_{i-1}^n\).
Theorem 3.6/Appendix B gives the lower-walk form with the \(i\)-th coefficient
\(1-(n-i+1)^{-1}\prod_{j=i-1}^{n-2}(1-\gamma_j)\).
This is an orthogonal decomposition and a full form estimate, rather than merely a compression estimate on one high subspace. The present note does not import the paper's Boolean globalness or small-set expansion conclusions.

For the actual assignment complex the translation of these expressions is computed next.

## 2. The assignment complex and its exact local spectrum

Let \(\nu\) be a full-support probability measure on \(n\) binary spins. Its \(k\)-faces are pairs \((A,s_A)\), \(|A|=k\), with measure
\[
 \pi_k(A,s_A)=\binom nk^{-1}\nu_A(s_A).                 \tag{DF1}
\]
The up map to the full configuration averages over \(A\); the adjoint down map is conditional expectation given \(\sigma_A\). Therefore
\[
 \operatorname{Im}U_k^n=V_{\le k},\qquad
 \ker D_k^n=V_{\le k}^{\perp},                         \tag{DF2}
\]
where \(V_{\le k}\) is the span of raw spin monomials of degree at most \(k\).
For example each individual function of \(\sigma_A\) is obtained by choosing an up input supported at that fixed coordinate set \(A\).

Consider a link obtained by pinning \(n-m\) spins. Write its conditional means as \(m_i\), variances as \(v_i>0\), and normalized off-diagonal covariance matrix as
\[
 R_{ij}=\frac{\operatorname{Cov}(\sigma_i,\sigma_j)}
                    {\sqrt{v_iv_j}},\quad i\ne j,\qquad R_{ii}=0. \tag{DF3}
\]
Every function on link vertices has the unique form
\[
 h(i,s)=a_i+b_i(s-m_i)/\sqrt{v_i}.
\]
Its two summands are invariant and orthogonal under the link walk. On coordinate constants the walk is the complete-graph walk
\((a_i)\mapsto(\sum_{j\ne i}a_j)/(m-1)\).
On the centered-spin summand it is \(R/(m-1)\). The conditional regression identity for two binary variables proves the latter statement directly. Thus the coordinate sector has eigenvalues \(1\) and \(-1/(m-1)\).

Suppose all pinned normalized pin influences are dominated by a nonnegative matrix \(C\) with row bound \(q<1\):
\[
 \frac{|\operatorname{Cov}(\sigma_i,\sigma_j)|}{v_i}
 \le C_{ij},\qquad \sum_{j\ne i}C_{ij}\le q.           \tag{DF4}
\]
This is the normalized DSS input available to the clipped actual Ising marginal, not a claim inferred merely from its unpinned covariance. The matrix in DF3 is diagonally similar to the matrix with entries \(\operatorname{Cov}(\sigma_i,\sigma_j)/v_i\). Consequently
\[
 \|R\|_{\rm op}\le q,\qquad
 \gamma_j\le\frac q{n-j-1},\qquad
 \gamma_j^{(-)}=-\frac1{n-j-1}.                       \tag{DF5}
\]
For the last equality \(m\ge2\): the fixed coordinate-sector eigenvalue is the most negative one since \(q<1\). In particular the final two-coordinate link has eigenvalue \(-1\), even for the product law. A uniform two-sided strong-expansion hypothesis on the entire top complex fails already for this structural reason.

With \(H=\sum_v(I-E[\cdot\mid\sigma_{\ne v}])\), the normalized lower walk on top faces is \(I-H/n\). The Hopkins form, with DF5 substituted, supplies degree weights
\[
 w_{n,i}=\frac n{n-i+1}
          \prod_{r=1}^{n-i}\left(1-\frac qr\right),\quad 1\le i\le n,
                                                                  \tag{DF6}
\]
where the empty product is one. For fixed \(i\) and \(q\in(0,1)\),
\(w_{n,i}\sim n^{-q}/\Gamma(1-q)\).
For the product profile \(q=0\), the supplied weight is only
\(n/(n-i+1)\), tending to one for every fixed \(i\). Thus this specific estimate cannot supply a growing degree weight in the limit needed for CP17. The elementary Dobrushin spectral gap is stronger than DF6 on fixed low layers. This observation does not disprove sharper flag estimates.

The statements above explain why neither an eigenvalue count nor the word “high-order” in a random-walk theorem identifies the needed raw-degree estimate. They also avoid discarding Hopkins's form as merely a compression: it is a full form, with quantitatively insufficient supplied weights.

## 3. Exact banded restriction, stronger than a kernel-only condition

Let
\[
 E_i=V_{\le i}\cap V_{\le i-1}^{\perp},\quad
 f=\sum_{i=0}^n f_i,\quad f_i\in E_i.                 \tag{DF7}
\]
Fix \(v\) and a spin value \(s\). Relative to the conditional law
\(\nu(\cdot\mid\sigma_v=s)\), the restriction \(f_i|s\) lies only in the raw layers \(i-1\) and \(i\). At the end layers the absent component is zero.

Indeed restriction cannot increase raw polynomial degree. If \(h\) has degree at most \(i-2\) in the remaining spins, then
\[
 E_\nu[f_i h\,1_{\{\sigma_v=s\}}]=0                  \tag{DF8}
\]
because the test on the left has degree at most \(i-1\). Full support permits division by \(\nu(\sigma_v=s)\). This proves the lower orthogonality as well.

For any fixed weights \(\lambda_0=0,\lambda_1,\ldots,\lambda_n\), cross terms between different global layers vanish after averaging the local weighted norm over \(s\). Nonadjacent layers have disjoint local degrees. Adjacent layers \(i,i+1\) have just the common local degree \(i\), so their weighted cross term is \(\lambda_i\) times their conditional inner product; its average is \(\lambda_i\langle f_i,f_{i+1}\rangle=0\). This uses both the upper raw-degree condition and the lower orthogonality.

Define
\[
 W_{v,i}=V_{\le i-1}+\sigma_vV_{\le i-1}\subseteq V_{\le i},
 \qquad D_{v,i}=W_{v,i}\cap V_{\le i-1}^{\perp}.        \tag{DF9}
\]
The space \(W_{v,i}\) consists exactly of functions whose two \(v\)-restrictions have degree at most \(i-1\). Orthogonal projection onto \(W_{v,i}\) is therefore projection onto the local degree-\(\le i-1\) space separately on the two slices. Since \(f_i\perp V_{\le i-1}\), it follows that
\[
 E_{\sigma_v}\|\Pi_{i-1}^{(v,\sigma_v)}(f_i|_{\sigma_v})\|^2
       =\|P_{D_{v,i}}f_i\|^2.                         \tag{DF10}
\]
Here the local \(\Pi_{i-1}\) is the exact layer projector; the banding just proved makes it identical to the local cumulative projector on this input.

Combining these identities yields the exact formula
\[
 \frac1n\sum_v E_{\sigma_v}
   \sum_r\lambda_r\|\Pi_r^{(v,\sigma_v)}(f|_{\sigma_v})\|^2
 =
 \sum_i\left[
  \lambda_i\|f_i\|^2
  -\frac{\lambda_i-\lambda_{i-1}}n
       \sum_v\|P_{D_{v,i}}f_i\|^2\right].             \tag{DF11}
\]
Terms with \(i=0\) are zero. No heat-bath invariance of raw degree is asserted.

## 4. A concrete highest-layer frame question

The desired degree drop estimate is exactly
\[
 \sum_v P_{D_{v,i}}\preceq C i\,I_{E_i},              \tag{DF12}
\]
uniformly in \(n,i\) and all further allowed pinnings. This remains unproved for the actual retained Ising family.

There is a useful entirely finite matrix form. Let \(K_i\) be the Schur Gram matrix of all degree-\(i\) monomials after projection off \(V_{\le i-1}\), and \(J_v\) select the monomial coordinates whose support contains \(v\). Full support makes \(K_i\) and every selected principal block positive definite. The frame in DF12 is unitarily represented by
\[
 K_i^{1/2}\left[\sum_v
    J_v(J_v^*K_iJ_v)^{-1}J_v^*\right]K_i^{1/2}.        \tag{DF13}
\]
Each monomial coordinate belongs to exactly \(i\) blocks. Moreover
\[
 \operatorname{tr}\sum_vP_{D_{v,i}}
   =n\binom{n-1}{i-1}
   =i\dim E_i.                                      \tag{DF14}
\]
Thus the average eigenvalue of the frame is exactly \(i\), for every full-support law. The problem is an upper bound on its largest eigenvalue, not the trace. For a product law it is exactly \(iI\).

For \(i=1\), DF12 holds with \(C=1+q\): the \(D_{v,1}\) are the centered one-spin lines, and their projection frame has nonzero spectrum equal to the normalized covariance matrix. DF4 bounds that spectrum by \(1+q\). No extension of this argument through higher Schur quotients has been justified.

The published DS bound gives an exponential-in-\(i\) lower bound on \(K_i\), but by itself does not control DF13 by \(Ci\). Combining that lower bound with a crude ordinary moment upper bound can lose exponentially or factorially in \(i\); summing inverse such constants need not diverge. Likewise an entrywise pairwise influence bound cannot simply be called an angle bound between the quotient spaces \(D_{v,i}\).

The independent old-unit derivation uses DF11 and the common pinned spectral gap to show that DF12 would suffice for a growing whole-form degree weight. The present checkpoint deliberately leaves this implication to that separate proof and does not list DF12 as established.

## 5. Numerical test and exact scope

The separate script check_drop_frame.py enumerates 60 zero-field finite ferromagnetic marginals: 3–7 observed spins, one or two hidden spins, three small graph families, and couplings .04, .08, .12, .18, retaining cases whose observed correlation row is at most .5. For each raw degree it forms DF13 by weighted QR and diagonalizes the resulting finite frame.

The maximum observed ratio \(\|\sum_vP_{D_{v,i}}\|/i\) is 1.4076996152499828. Across these examples the ratio divided by \(1+q\) is at most 1.0000000000000013, within floating-point roundoff. This is only a calibration suggesting a candidate bound. It is not a proof, is not uniform over pins, and does not establish any estimate for the actual critical lattice or its scaling limits.

The script and complete JSON output are saved beside this note. There is no optimizer-tail conclusion, no exchange of degree and mesh limits, and no newly claimed solution of F, non-Gaussianity, or special conformal invariance.

