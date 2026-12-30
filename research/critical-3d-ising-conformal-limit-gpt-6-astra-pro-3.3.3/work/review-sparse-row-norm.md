# Independent review: sparse covariance row norms and cubic cross pairings

Date: 2026-10-07. Reviewer: audit-old-unit branch, Ising 3.3.3.

This is a nonauthor review of the complete frozen `audit-mixing/sparse-cubic-probe/sparse-row-norm.md`, SR1–14, 7,422 bytes / 201 lines, SHA-256 `9d0953e2f6fe03123191a96d50dba31d52eaf14329c60e244cd9ebae3237df67`, Git blob `62edd493f4c00dc80d825b5365f7bf39086c29e1`. All 201 lines were read and the inequalities below were independently recomputed. The author file and every previously frozen file remain unchanged.

**Verdict.** SR1–14 hold with their stated conditional scope. No mathematical repair is required. The row-tail estimate additionally implies uniform moments of every fixed positive order and arbitrarily high polynomial suppression of bad-mask contributions, with a fixed threshold chosen for the requested exponent. These deductions are made explicit in §3; the original author note asserts the weaker operator bound in probability and need not be changed to remain correct.

## 1. Sources and exact approval boundary

| Source | Fixed identity and reading scope |
|---|---|
| SR author candidate | Identity above; all 201 lines, including assumptions and remaining-scope statements. |
| Own SL | `work/sparse-plane-linear-observation.md`, 15,560 bytes / 263 lines, SHA-256 `5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19`, blob `7fc53abfeee95250f5fd8c4670724ccffe7121cc`; previously fully reviewed, bytes rechecked here. Only its independent-mask normalization is relevant to SR. |
| Finite four-point identity | Aizenman–Duminil-Copin, [arXiv:1912.07973v4, §3](https://arxiv.org/html/1912.07973v4#S3), finite switching (3.6)–(3.7). The finite four-source consequence is reconstructed in §4 below. The printed (3.11) is presented in infinite-volume notation; no infinite-current path assertion is used here. The primary finite source and this distinction were directly read in the immediately preceding NK audit. |
| Peer Ising 3.3.4 labelled repetition argument | [contact-removal.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/contact-removal.md), fixed commit `f245ef496b4de1c8fba44871c6b1f1f2afa9163c`, blob `e3a32559d05ae9c9627b264246d94293fdd4fef3`, SHA-256 `5c0d781a2bfdabbbe9b792d1dfb6c28a55618fbfacc4acd1148634fa982faad4`, 19,340 bytes / 260 lines. The exact fixed blob was fetched again; §1 was read in full. Later contact-removal or reflection conclusions are not dependencies of SR. |
| TC normal ordering | `audit-mixing/sparse-cubic-probe/top-degree-coercivity.md`, SHA-256 `946460d967d38fef26a5f2d2a1cb8bf0a7c2caf9bc9761a77ec48b1109dddf8e`, blob `0d4faac4f9abaabb042ddbfd07ad4f5507d2b107`; all 371 lines were independently reviewed in the immediately preceding NK audit. Bytes and lines 270–371 were rechecked here, including TC17–19. |
| NK scope boundary | `audit-mixing/sparse-cubic-probe/normal-ordered-kernel-notes.md`, SHA-256 `772ae11f613ce91a855d49d1270bfa41aed8278474df0a5c53b322752753aa51`, blob `93dc5cace74b63ef73d407937f148d9cff052f6f`; all 524 lines were independently reviewed before this task. Bytes and the continuum/cross-Gram interface were rechecked. Its six-label volume bound is not treated as a bound on every shared-mask stratum. |

All correlations appearing within a finite formula below are from one finite free, zero-field Ising law. The infinite free state is used only as a dominating correlation bound. The hypothesis

\[
0\le G_\infty(z,w)\le C_P(1+|z-w|_\infty)^{-p},\qquad 1<p<2,
\tag{RS1}
\]

is an actual-model assumption. This review does not establish that hypothesis, choose the critical exponent, identify a field limit, or infer a nonlinear prediction theorem.

## 2. SR1–8: finite mean, logarithmic tilt, and the whole row maximum

Write \(q_a=a^{2-p}\), \(0<a\le1/2\), and \(\pi_w\le C_\pi q_a\). Since \(K\) is bounded, there are at most \(C_Ka^{-2}\) possible sites in the observation window, and the difference of any two such sites lies in a box of radius \(C_K/a\). GKS and the bounded-spin diagonal give

\[
0\le G_N(z,w)\le\min\{1,C_P(1+|z-w|_\infty)^{-p}\}.
\]

Consequently

\[
\sum_{w\in\Lambda_a}G_N(z,w)\le C a^{p-2},\qquad
\sum_{w\in\Lambda_a}G_N(z,w)^2\le s_2<\infty.
\tag{RS2}
\]

The first estimate uses the two-dimensional shell sum \(\sum_{r\le C/a}(r+1)^{1-p}\). The second uses \(\sum_{r\ge0}(r+1)^{1-2p}<\infty\). Both include the diagonal. Finite-box translation invariance is unnecessary: domination by the translation-invariant infinite state suffices. Thus \(\mu_z=\sum_w\pi_wG_N(z,w)\le M_0\) uniformly in box, mesh, and possible row.

For \(V_z=\sum_w\xi_wG_N(z,w)\), independence gives the exact product moment generating function. With \(g=G_N(z,w)\in[0,1]\),

\[
\begin{split}
\log E_Be^{t(V_z-\mu_z)}
&=\sum_w\bigl[\log(1+\pi_w(e^{tg}-1))-t\pi_wg\bigr]\\
&\le\sum_w\pi_w(e^{tg}-1-tg)\\
&\le C_\pi q_as_2(e^t-1-t),\qquad t\ge0.
\end{split}
\tag{RS3}
\]

The final inequality follows term by term from \(g^m\le g^2\), \(m\ge2\). The diagonal Bernoulli variable is included; neither conditioning on \(z\in B\) nor dropping its contribution is necessary.

Choose a fixed \(0<\theta<2-p\) and \(t=\theta\log(1/a)\). For every real \(R\ge0\), Chernoff yields

\[
P_B(V_z\ge\mu_z+R)
\le \exp[-\theta R\log(1/a)+C a^{2-p-\theta}]
\le C_1a^{\theta R}.
\tag{RS4}
\]

Because \(2-p-\theta>0\) and \(a\le1/2\), the final constant is independent of \(R,a,N\). This independence is essential to the moment upgrade below.

Put \(Y_{a,N}=\max_{z\in\Lambda_a}V_z\), with value zero for an empty window. A union bound over all possible rows, not just selected ones, gives

\[
P_B(Y_{a,N}>M_0+R)
\le\min\{1,C_2a^{\theta R-2}\}.
\tag{RS5}
\]

For \(X_{a,N}=\|G_{N,B}\|_{\mathrm{op}}\), symmetry and nonnegative matrix entries imply \(X_{a,N}\le Y_{a,N}\). Hence SR8 follows. Empty masks have \(X_{a,N}=0\). A fixed \(R>2/\theta\) yields a bounded good-mask event whose probability tends to one. There is no limit involving \(\alpha\) or any other parameter in \(C_\pi\).

All steps are finite and hold for arbitrary real meshes. At a fixed mesh the observation window is finite. The same proof applies directly to its infinite-state covariance matrix, or free-box exhaustion can be taken entrywise first. No infinite-dimensional covariance inverse or exchange of an outer-box limit with a supremum is used.

## 3. Consequences: every fixed positive moment and polynomial bad-mask budgets

These are deductions from RS5, not extra assumptions.

### 3.1 Uniform positive moments

If \(R\ge2/\theta\), then \(\theta R-2\ge0\), so

\[
\sup_{a\le1/2,N}P(Y_{a,N}>M_0+R)
\le4C_2\exp[-\theta(\log2)R].
\tag{RS6}
\]

Below that threshold use the bound one. Tail integration therefore proves, for every fixed real \(q>0\),

\[
\boxed{\sup_{0<a\le1/2,N}E_B Y_{a,N}^{q}<\infty,
\qquad \sup_{0<a\le1/2,N}E_B X_{a,N}^{q}<\infty.}
\tag{RS7}
\]

In fact uniform exponential moments follow for every fixed rate less than \(\theta\log2\). RS7 is valid for noninteger positive orders; it is not restricted to moment orders supplied by spin Wick bounds.

### 3.2 A fixed large cutoff absorbs an arbitrarily prescribed power of the mesh

Fix \(R>2/\theta\), set \(L=M_0+R>0\), and let \(\mathcal E_R=\{Y_{a,N}>L\}\). For \(q>0\), exact tail integration and RS5 give

\[
\begin{split}
E_B[Y_{a,N}^{q}\mathbf1_{\mathcal E_R}]
&=L^qP(Y_{a,N}>L)+\int_L^\infty q u^{q-1}P(Y_{a,N}>u)\,du\\
&\le C_2a^{\theta R-2}
 \left[L^q+\int_0^\infty q(L+s)^{q-1}
                   e^{-\theta\log(1/a)s}\,ds\right]\\
&\le C_{q,R}a^{\theta R-2}.
\end{split}
\tag{RS8}
\]

The last integral is bounded by replacing \(\log(1/a)\) with \(\log2\). This also works for \(0<q<1\), since \(L>0\). The case \(q=0\) is RS5 itself. Thus, for any prescribed \(m>0\), choosing a fixed \(R>(m+2)/\theta\) gives an \(O(a^m)\) contribution in every chosen fixed positive moment. The constants and threshold may depend on \(m,q,p\) and the observation data. Neither the moment order nor the requested polynomial rate may silently grow with the mesh.

For example, any nonnegative random quantity satisfying \(Z_{a,N}\le C a^{-b}(1+Y_{a,N})^d\), with fixed \(b,d\ge0\), obeys

\[
E_B[Z_{a,N}\mathbf1_{\mathcal E_R}]
\le C_Ra^{\theta R-2-b}.
\tag{RS9}
\]

The same statement holds with expectation over spins when the displayed bound holds for the conditional first absolute moment given the mask. A sufficiently large fixed \(R\) absorbs any fixed deterministic polynomial loss. If only a separate moment bound for \(Z\) is available, Hölder and RS5 provide the corresponding version after accounting for its exact exponent.

This is a reusable bad-mask budget. It does not establish an unproved bound for a new matrix, optimal coefficient family, or normal-equation residual. Such a quantity must first satisfy the stated growth or moment premise. In particular, SR alone does not bound the full sixth-cumulant matrix.

## 4. The actual four-point inequality with repeated labels

For distinct finite-graph labels \(1,2,3,4\), write \(S_4=E\sigma_1\sigma_2\sigma_3\sigma_4\) and let \(E_*\) be the event that all four source labels lie in one component of the union of the four-source and sourceless currents. Component parity gives

\[
\sum_{j=2}^4\mathbf1\{1\leftrightarrow j\}=1+2\mathbf1_{E_*}.
\]

Finite switching converts its expectation into

\[
U_4=-2S_4P^{1234,\varnothing}(E_*).
\]

Switching with the same union-connectivity indicator also gives, for every pairing \(\{ij,kl\}\),

\[
S_4P^{1234,\varnothing}(E_*)
=G_{ij}G_{kl}P^{ij,kl}(E_*).
\]

Consequently

\[
-2\min\{G_{12}G_{34},G_{13}G_{24},G_{14}G_{23}\}\le U_4\le0.
\tag{RS10}
\]

Connected positive-coupling finite graphs can be used first to avoid zero normalizers; continuity extends the identity and inequality to arbitrary nonnegative couplings and disconnected finite graphs. This is a finite switching consequence; the dimension and any critical scaling theorem play no role.

If parent labels coincide, attach a distinct leaf to each labelled occurrence with coupling \(K>0\). Summing an unobserved leaf gives the constant \(2\cosh K\), so the original graph marginal is unchanged. Conditional leaf means are \((\tanh K)\sigma_{\mathrm{parent}}\). Every term of the four-label inequality is therefore multiplied by the same positive factor \((\tanh K)^4\). It can be divided out already at finite \(K\), or one may use the peer's \(K\to\infty\) argument. Thus RS10 holds for labelled repetitions. This auxiliary proof does not change the target model or impose a new coupling bound on it.

## 5. SR9–12: the unordered normalization and signed operator action

Let \(\mathcal T_B=\binom B3\). For a triple \(S\),

\[
Je_S=\frac1{\sqrt6}\sum_{(i,j,k)\in\operatorname{Ord}(S)}e_i\otimes e_j\otimes e_k.
\]

The six ordered tensors are orthonormal, and different unordered triples have disjoint supports. Thus \(J\) is an isometry. In the matrix element of \(J^TG_B^{\otimes3}J\), there are 36 ordered pairs of permutations and the prefactor is \(1/6\). Each bijection \(S\to T\) occurs exactly six times, once for every ordering of its domain. Therefore

\[
W_B=J^TG_B^{\otimes3}J,\qquad
0\le W_B,\qquad \|W_B\|\le\|G_B\|^3.
\tag{RS11}
\]

There is no additional factor six. Covariance positivity supplies \(G_B\ge0\) and hence the displayed positive semidefiniteness. The counting remains valid when \(S\) and \(T\) share one, two, or three physical vertices: occurrences on the two sides remain separate labels.

For a distinguished pair \((i,j)\in S\times T\), the remaining labels form two from each triple. Denote their two cross-pair products by \(v_1,v_2\). RS10 permits both cross pairings, so

\[
G_{ij}|U_4(S\setminus i,T\setminus j)|
\le2G_{ij}\min(v_1,v_2)\le G_{ij}(v_1+v_2).
\]

The nine distinguished pairs produce 18 labelled complete cross-pair terms. Each of the six complete bijections is counted exactly three times, once for its distinguished edge. Hence

\[
|D_B(S,T)|\le3W_B(S,T).
\tag{RS12}
\]

Since \(D_B\) is a real symmetric matrix, for arbitrary signed real \(b\),

\[
|b^TD_Bb|\le3|b|^TW_B|b|
\le3\|W_B\|\|b\|^2.
\tag{RS13}
\]

This proves \(\|D_B\|\le3\|G_B\|^3\). It is an absolute-kernel domination argument acting on \(|b|\), followed by the ordinary operator norm bound. It does not infer positive semidefinite order from entrywise order. The same norm bound holds after complexification, by applying the absolute-kernel inequality to the sesquilinear quadratic form or by real-symmetric spectral theory.

Combining RS7–8 with RS11–13 proves every fixed positive moment of \(\|W_B\|\) and \(\|D_B\|\) uniformly, and their polynomially small bad-mask contributions on \(\mathcal E_R\). This statement concerns the genuine unordered matrices, including all overlaps; no continuum tensor normalization has been substituted for their finite counting.

## 6. SR13–14 and what the row estimate still does not prove

In the centered spin-flip finite law, set

\[
\zeta_{ijk}=\sigma_i\sigma_j\sigma_k-G_{ij}\sigma_k-G_{ik}\sigma_j-G_{jk}\sigma_i.
\]

The cumulant expansion of \(E[\zeta_S\zeta_T]\) leaves the six cross Gaussian pairings, nine cross \(G U_4\) terms, and \(U_6\). Internal Gaussian and internal \(G U_4\) contractions cancel. Odd cumulants vanish by spin flip. This gives exactly

\[
H_B^\zeta=W_B+D_B+\mathsf U_{6,B},\qquad
\|H_B^\zeta\|\le4\|G_B\|^3+\|\mathsf U_{6,B}\|.
\tag{RS14}
\]

The same-law qualification is essential to these cancellations. Normal ordering does not make \(\zeta\) orthogonal to the linear features: their cross covariance is \(U_4\). The coefficient 4 in RS14 is \(1+3\), as obtained above; no sign assumption on \(U_6\) has entered.

The SR result therefore supplies more than mere tightness for the Gaussian and fourth-cumulant cross pieces, while leaving the sixth-cumulant shared-label strata to their separate analysis. A six-independent-label volume Hilbert–Schmidt bound does not control the complete random matrix when a selected site appears in both triples: that site contributes one mask probability, not two. Operator convergence, dense trial residual estimates, convergence of optimal cubic coefficients, and identification of the whole nonlinear posterior are also outside SR.

No numerical implementation test or PASS label is used as proof evidence. The reviewed argument is finite probability, combinatorial counting, and Hilbert-space inequalities with the source assumptions and limit order explicitly retained.


## 7. Adoption record

The root read the complete 201-line author manuscript and this complete 234-line review, including the explicit positive-moment and bad-mask arguments. The [adopted SR text](sparse-row-norm.md) changes only the opening review status and appends links to the published or same-batch source successors. SR1–SR14 and their proofs are unchanged. The preceding review text preserves its frozen bytes; its source table identifies the original author.
