# Independent review of the critical bubble Hardy bound

Reviewed 2026-10-06 by the capacity investigator. The complete reviewed manuscript is [critical-bubble-hardy-growth.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/critical-bubble-hardy-growth.md), Sections 1–5 and equations (H1)–(H21).

| Final author object | Value |
|---|---|
| Bytes | 10546 |
| Lines | 264 |
| SHA256 | 3ee408346c6e3a7f8882b1a16e6b8a5f4cb12cc6a6f82d516772c6e71fc33669 |
| Git blob | fc7b6a9e885b49b49d32bb7dbfece789aa22b1da |

**Verdict: accepted as stated.** The global logarithmic bubble lower bound, the annular bound with its history cost, and the finite-matrix Rayleigh consequence all follow with the stated hypotheses. No mathematical revision is required.

Root proposed summing the unsquared Duminil-Copin–Panis inequality and independently derived the candidate. Before the author manuscript was written, I separately checked its Hardy normalization and shell conversion. This review then reads and reconstructs the entire final manuscript, including the additional annular argument. That earlier collaboration is disclosed; this is not represented as an external or blind review.

The first text I read contained a comma in the exponent of the quotation of Remark 1.9. Root corrected it to \(\mathcal B_{16n}^{2}\) and added the review link. I read back the complete final author object at the fingerprint above. Those changes do not alter any proof.

## 1. Results and their precise scope

All covariances below belong to the one prescribed infinite-volume, zero-field, critical free nearest-neighbor Ising state on \(\mathbb Z^3\):

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},
\qquad q(k)=G(ke_1),
\qquad
\mathcal B_R=\sum_{x\in\Lambda_R}G(x)^2.
\]

The author proves

\[
\boxed{\mathcal B_R\ge c\log(2+R)\qquad(R\ge1).}
\tag{R1}
\]

The radius in (R1) can be real. For the annular conclusion, the author fixes any \(\gamma>2\), then chooses constants independent of the integer radii \(r,M\), and obtains

\[
\boxed{\mathcal B_M-\mathcal B_r
\ge c_\gamma\log(M/r)
\quad(r\ge r_\gamma,\ M\ge r^\gamma).}
\tag{R2}
\]

The stronger intermediate statement keeps the actual inner history rather than replacing it by its infrared upper bound:

\[
\mathcal B_{4N}-\mathcal B_r
\ge c\log\frac{N+1}{m}
-C\frac{A(r)^2}{m-1},
\qquad
A(r)=\sum_{k=0}^{3r}(k+1)q(k),
\tag{R3}
\]

provided \(r,N,m\) are integers, \(r\ge1\), \(N\ge m\), and \(m\ge\max(n_0,3r+1,2)\). This condition on \(m\) is part of the result.

The finite sums in (R1)–(R3) do not use the covariance of an Ising model with free boundary on \(\Lambda_R\). The graph defining the Gibbs state has not been replaced by the summation region. The argument gives neither a near-critical uniform theorem nor a four-dimensional theorem.

## 2. The primary inequality and its prior attribution

For this review I reopened [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), including the introduction's MMS footnote, Definition 1.1 and the statement \(L(\beta_c)=\infty\), Theorem 1.3 with its full derivation (1.13)–(1.19), and the complete Theorem 1.8 proof with Remark 1.9.

At the fixed \(\beta_c>0\), their Theorem 1.3 gives constants \(c_0>0\) and an integer threshold \(n_0\ge1\) such that

\[
c_0\le q(n)\left[
\chi_{4n}+n\sum_{k=0}^{4n}(k+2)q(k)
\right]\qquad(n\ge n_0).
\tag{R4}
\]

One can increase the primary threshold to an integer. The factor \(1/\beta_c\) is fixed and is absorbed into \(c_0\). The sharp length is infinite at this specified critical point, so there is no upper restriction on \(n\) in (R4).

The primary MMS comparison supplies both

\[
q(\|x\|_1)\le G(x)\le q(\|x\|_\infty).
\tag{R5}
\]

The two directions will be used on different shell families. They must not be interchanged. The Ising onsite value is \(q(0)=1\).

The positive-quadratic spectral justification already recorded in [susceptibility-tangent-budget.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/susceptibility-tangent-budget.md) and [adaptive-spectral-regularity.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/adaptive-spectral-regularity.md) remains the adopted repair of the primary proof's off-axis spectral shorthand. In the relevant normal direction, the positive measure applies to \(w_j=q(j)+v_j\), where \(v_j=G((j,z_\perp))\). Coordinate monotonicity gives

\[
0\le v_j-v_{j+1}
\le w_j-w_{j+1}
\le\frac Cj q(\lfloor j/2\rfloor).
\]

Telescoping gives the constant-form gradient used in the primary (1.17). This review does not separately assume a positive spectral measure for \(v_j\). The subsequent Hardy proof only needs the resulting numerical inequality (R4).

The source distinction is accurate: DCP Theorem 1.8 proves divergence, and Remark 1.9 states \(\mathcal B_{16n}^{2}\ge c\log n\) in dimension three. The manuscript's bound on \(\mathcal B_R\) itself is a strengthened consequence of (R4), not the displayed conclusion of that remark. The local searches for an earlier Hardy or logarithmic-bubble argument concerned the research Markdown files presently downloaded in the shared workspace. They did not establish absence in the full remote repository or the literature. No global priority claim is warranted or made.

No all-scale susceptibility lower bound, Gaussian-width density theorem, or infrared bound is needed for (R1). The infrared bound is introduced only when estimating \(A(r)\) to obtain (R2).

## 3. Independent reconstruction of the rectangular Hardy estimate

For integer \(N\ge1\), the matrix in (H7) has rows \(1,\ldots,N\), columns \(0,\ldots,4N\), and entries

\[
K_{nk}=\frac1n\mathbf1_{\{k\le4n\}}.
\]

Use \(w_j=(j+1)^{-1/2}\) for both index sets. For every row,

\[
\begin{aligned}
\sum_kK_{nk}w_k
&=\frac1n\sum_{j=1}^{4n+1}j^{-1/2}\\
&\le\frac{2\sqrt{4n+1}}n
\le2\sqrt{10}\,(n+1)^{-1/2}.
\end{aligned}
\tag{R6}
\]

For a column set \(m_k=\max(1,\lceil k/4\rceil)\). It satisfies \(m_k\ge(k+1)/8\), including \(k=0\). Therefore

\[
\begin{aligned}
\sum_nK_{nk}w_n
&\le\sum_{n\ge m_k}n^{-3/2}\\
&\le m_k^{-3/2}+\int_{m_k}^\infty x^{-3/2}\,dx\\
&\le3m_k^{-1/2}
\le3\sqrt8\,(k+1)^{-1/2}.
\end{aligned}
\tag{R7}
\]

This directly checks the first few columns as well as the tail; there is no division by \(k=0\). Truncation only decreases the row and column sums.

For an arbitrary real vector \(b\), weighted Cauchy–Schwarz gives

\[
|(Kb)_n|^2
\le
\left(\sum_kK_{nk}w_k\right)
\left(\sum_kK_{nk}\frac{b_k^2}{w_k}\right).
\]

Summing over rows and then using (R6)–(R7) yields

\[
\boxed{\sum_{n=1}^N|(Kb)_n|^2
\le C_H^2\sum_{k=0}^{4N}b_k^2,}
\tag{R8}
\]

with a numerical \(C_H\) independent of \(N\). Positivity of \(b\) is not needed for this lemma. The factor four in the forward range changes only the constant. In particular, no logarithmic factor is lost in the operator norm.

## 4. The global bubble bound and every index conversion

Put \(a_k=(k+1)q(k)\), so \(a_k\ge0\) and \(a_0=1\). The \(\ell^\infty\) sphere of radius \(k\ge1\) has \(24k^2+2\) vertices. Applying the upper half of (R5), and retaining the onsite term, gives

\[
\begin{aligned}
\chi_{4n}
&\le1+\sum_{k=1}^{4n}(24k^2+2)q(k)\\
&\le C\sum_{k=0}^{4n}(k+1)a_k
\le Cn\sum_{k=0}^{4n}a_k.
\end{aligned}
\tag{R9}
\]

The last step uses \(k+1\le4n+1\le5n\) for \(n\ge1\). Also \((k+2)q(k)\le2a_k\). The whole bracket in (R4) is consequently at most \(Cn\sum_{k\le4n}a_k\). Dividing the resulting inequality by \(n\), not squaring it, gives

\[
\frac{c_1}{n}
\le q(n)\sum_{k=0}^{4n}a_k
=\frac{a_n}{n+1}\sum_{k=0}^{4n}a_k
\le a_n(Ka)_n.
\tag{R10}
\]

This reproduces the complete factor \(n/(n+1)\) underlying (H13). Nothing has been inferred from a lower bound after an invalid reversal.

For \(N\ge n_0\), positivity permits extending the sum of the products down to row \(1\). Cauchy–Schwarz and (R8) then give

\[
\begin{aligned}
c_1\sum_{n=n_0}^N\frac1n
&\le\sum_{n=n_0}^Na_n(Ka)_n\\
&\le
\left(\sum_{n=1}^Na_n^2\right)^{1/2}
\left(\sum_{n=1}^N(Ka)_n^2\right)^{1/2}\\
&\le C_H\sum_{k=0}^{4N}a_k^2.
\end{aligned}
\tag{R11}
\]

The harmonic sum is bounded below by \(\log N-C_{n_0}\). There is no upper bound on a bubble sum used in this step.

For the reverse spatial comparison, use \(\ell^1\) spheres. Their exact cardinality is \(4k^2+2\) for \(k\ge1\): the points with one, two, and three nonzero coordinates contribute respectively \(6\), \(12(k-1)\), and \(4(k-1)(k-2)\). The formula includes \(k=1,2\).

Every point on that sphere has \(G(x)\ge q(k)\) by the lower half of (R5). The spheres for \(k\le4N\) are disjoint and contained in \(\Lambda_{4N}\). Since \(4k^2+2\ge(k+1)^2\),

\[
\mathcal B_{4N}
\ge1+\sum_{k=1}^{4N}(4k^2+2)q(k)^2
\ge\sum_{k=0}^{4N}a_k^2
\ge c\log N-C.
\tag{R12}
\]

There is no need to replace \(q(k)\) by \(q(3k)\) or enlarge the outer radius to \(12N\).

For real \(R\ge8\), \(N=\lfloor R/4\rfloor\) has \(4N\le R\) and \(N\ge R/8\). Monotonicity transfers (R12) to \(\mathcal B_R\). Increasing a fixed threshold gives \(c'\log(2+R)\) for all sufficiently large \(R\); decreasing \(c'\) further covers the bounded remaining interval using \(\mathcal B_R\ge1\). This verifies the all-radius quantifier of (H2), including noninteger \(R\).

All entries in this proof are finite collections of the already specified infinite-state spin correlations. No global current event is claimed continuous under free-box exhaustion, and no lower bound is asserted uniformly for a changing finite free Gibbs domain.

## 5. Independent audit of the annular history calculation

### 5.1 Why both the cutoff \(3r\) and the row restriction are needed

Take the hypotheses in (H16):

\[
r\ge1,\qquad N\ge m,\qquad
m\ge\max(n_0,3r+1,2).
\]

The original DCP lower bound holds on every summed row because \(m\ge n_0\). Define

\[
A=A(r)=\sum_{k=0}^{3r}a_k,\qquad
b_k=a_k\mathbf1_{\{k>3r\}},\qquad
E=\sum_{3r<k\le4N}a_k^2.
\]

For \(m\le n\le N\), the strict inequality \(n>3r\) implies \(a_n=b_n\), while \(4n>3r\) implies that all removed columns contribute the same complete history \(A\). Thus

\[
(Ka)_n=(Kb)_n+\frac An
\]

is exact on every row being used. The condition \(m>3r\) cannot be omitted from this decomposition of the product \(a_n(Ka)_n\).

### 5.2 The two terms and the Young cost

Apply (R10) on \(m,\ldots,N\). For the first term, the row \(\ell^2\) norm of \(b\) is at most \(\sqrt E\), and the full Hardy norm is at most \(C_H\sqrt E\). For the second,

\[
\sum_{n=m}^N\frac{b_n}{n}
\le\sqrt E\left(\sum_{n=m}^\infty n^{-2}\right)^{1/2}
\le\frac{\sqrt E}{\sqrt{m-1}}.
\]

The last integral comparison requires \(m\ge2\), exactly as imposed. Therefore

\[
c_1\sum_{n=m}^N\frac1n
\le C_HE+\frac A{\sqrt{m-1}}\sqrt E.
\tag{R13}
\]

Young's inequality bounds the final product by \(E+A^2/[4(m-1)]\), for example. The harmonic sum obeys

\[
\sum_{n=m}^N\frac1n\ge\log\frac{N+1}{m}.
\]

It follows that

\[
E\ge c\log\frac{N+1}{m}
-C\frac{A^2}{m-1}.
\tag{R14}
\]

The boundary case \(m=N\) remains valid: the sum contains its single \(1/N\) term, and the logarithm is \(\log(1+1/N)\). There is no hidden assumption \(N\ge2m\). If the right side is negative, the statement is simply a weaker lower bound than \(E\ge0\).

### 5.3 The remaining energy lies outside the inner cube

If \(\|x\|_\infty\le r\), then \(\|x\|_1\le3r\). Consequently every \(\ell^1\) sphere used in \(E\), with radius \(k>3r\), lies entirely outside \(\Lambda_r\). The same spheres lie inside \(\Lambda_{4N}\). Applying the shell comparison from (R12) only on these radii gives

\[
\boxed{E\le\mathcal B_{4N}-\mathcal B_r.}
\tag{R15}
\]

This verifies the direction needed to combine (R14) with the spatial annulus. Cutting at \(k>r\) would not have been sufficient: points in the inner cube can have \(\ell^1\) radius as large as \(3r\). The author correctly cuts at \(3r\).

Equations (R14)–(R15) prove (H18), including all history and endpoint terms. It is not obtained by subtracting two lower bounds on \(\mathcal B\).

### 5.4 Infrared use, small radii, and the threshold \(\gamma>2\)

This is the first step requiring the infrared consequence \(q(k)\le C/(k+1)\). It gives

\[
A(r)\le C(3r+1)\le C'(r+1).
\]

Choose \(C_0\) once, depending only on the model and \(n_0\), large enough that

\[
m=\lceil C_0(r+1)^2\rceil
\]

meets all the earlier restrictions for every integer \(r\ge1\). Indeed \((r+1)^2\ge3r+1\) for such \(r\), and enlarging \(C_0\) handles \(n_0\) and \(m\ge2\). Moreover

\[
\frac{A(r)^2}{m-1}\le C,\qquad
\log m\le2\log(r+1)+C.
\]

Substitution in (R3) proves (H19) for every \(N\ge m\). No infrared estimate was used in the global proof or the unapproximated history statement.

Now fix \(\gamma>2\), let \(M\ge r^\gamma\), and put \(N=\lfloor M/4\rfloor\). For all sufficiently large \(r\), uniformly over all such \(M\), \(N\ge m\). Also \(4N\le M\), and the losses from \(N\ge M/8\) and \(r+1\le2r\) are constants. Hence

\[
\mathcal B_M-\mathcal B_r
\ge c(\log M-2\log r)-C.
\]

Writing \(L=\log(M/r)\), the relation \(M\ge r^\gamma\) gives \(\log r\le L/(\gamma-1)\). Thus

\[
\log M-2\log r
=L-\log r
\ge\frac{\gamma-2}{\gamma-1}L.
\tag{R16}
\]

The coefficient is positive precisely in the stated range. Since \(L\ge(\gamma-1)\log r\), increasing \(r_\gamma\) absorbs the remaining additive constant into the leading term. This proves (H3) for every sufficiently large allowed pair \(r,M\), not merely a subsequence.

The \(\gamma>2\) in this calculation is unrelated to the \(\gamma>3/2\) of [regular-annuli-susceptibility-upgrade.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/regular-annuli-susceptibility-upgrade.md). Here the threshold comes from the history budget \(A(r)^2=O(r^2)\). The conclusion is a lower bound on total annular bubble mass. It does not count regular dyadic annuli or impose a per-annulus lower bound at every fixed ratio.

## 6. Direct reconstruction of the finite observation matrix

For integer \(N\ge1\), let \(D_N=\{-N,\ldots,N-1\}^3\). For each integer displacement \(z_i\), the number of ordered pairs in its one-dimensional coordinate interval with difference \(z_i\) is \((2N-|z_i|)_+\). The three coordinate counts multiply. Therefore

\[
\begin{aligned}
\frac{\mathbf1^TC_N\mathbf1}{(2N)^3}
&=\frac1{(2N)^3}\sum_{x,y\in D_N}G(x-y)^2\\
&=\sum_{z\in\mathbb Z^3}G(z)^2
\prod_{i=1}^3
\left(1-\frac{|z_i|}{2N}\right)_+.
\end{aligned}
\tag{R17}
\]

This is an exact finite displacement count, including the open endpoint at displacement \(2N\). No continuum approximation occurs.

The constant vector has squared Euclidean norm \((2N)^3\). Its Rayleigh quotient is at most \(\|C_N\|_{2\to2}\). Every factor in (R17) is at least \(1/2\) on \(\Lambda_N\), so

\[
\boxed{\|C_N\|_{2\to2}
\ge\frac18\mathcal B_N
\ge c\log(2+N).}
\tag{R18}
\]

This verifies (H20)–(H21). The norm inequality needs no extra conjecture about a continuum operator. In particular the stronger comparison with \(\chi_N^2/N^3\) mentioned in the author's provenance paragraph is not an input to (R17) or (R18).

The author attributes the existing displacement/Rayleigh identity to the equal-standing peer unit at commit 8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61:

| Peer provenance recorded by the author | Git blob |
|---|---|
| selected-bubble-source-scales.md | 52a3cd27eddcf7fa424140b96cbca0f200cf78a4 |
| review-selected-bubble-scales.md | cc81e23db12fb1c36f432c1c103caad135ce81f8 |

Root reports reading both complete peer files in this continuation. I did not newly read those two complete peer texts for this review, and do not count the peer self-review as an additional independent audit. My independent check of the part actually used is the full elementary reconstruction (R17)–(R18). This review does not certify the excluded stronger peer comparison or its other companion manuscripts.

## 7. Consequences, limits, and verification record

The inverse of the bubble, and the reciprocal norm in (R18), are bounded above by a constant times \(1/\log(2+N)\). This is an estimate on actual square-correlation mass and a specified deterministic observation matrix. It is not a source-conditioned meeting probability, a random-deleted-domain capacity estimate, or an upper bound on the odd-source compensated covariance.

In particular, the mass in (R2) could be distributed unevenly inside the annulus. The proof does not convert it into the geometric or signed comparison needed to make \(\mathcal D_P\) small. Nor does a lower bound on \(\mathcal B_R\) imply the sublinear upper bound \(\mathcal B_R=o(R)\) appearing in other flux budgets. No fixed covariance exponent, positive limiting normalized cumulant, all-mesh field limit, or conformal Ward cancellation follows here.

Actual reading and verification for this review comprised the complete final author manuscript, the primary locations listed in §2, and the previously audited own-unit source repairs needed to interpret the DCP input. The whole argument (H1)–(H21) was recalculated analytically, including the zero-index column, all shell directions, the \(m=N\) endpoint, the fixed DCP threshold, and the final radius rounding.

No mathematical checker, graph enumeration, current truncation, or simulation was run. Metadata hashes were recomputed directly from file bytes. The only file written by this reviewer for this task is this review; the author manuscript, peer files, earlier frozen notes, and indices were left unchanged.
