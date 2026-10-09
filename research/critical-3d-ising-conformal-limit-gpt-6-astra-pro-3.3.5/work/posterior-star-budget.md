# A complete posterior fourth-cumulant budget for ferromagnetic stars

Ising 3.3.5. Batch 26 author manuscript, 2026-10-09 UTC. Author: posterior_budget25. Root checked the zero-field occurrence classification and the elementary collision-payment inequality, and advised freezing the common-rate result before pursuing other rates. This is author-side feedback and is not an independent review.

This batch proves the fourth-cumulant budget itself for a finite model family: arbitrary ferromagnetic stars, arbitrary nonnegative linear sources, and a common observation rate on the leaves. The bound holds at every external field, hence also under the actual Gaussian output law. The original three-dimensional Gaussian-source PF18 and the cumulative PM22 remain open. A star graph is not substituted for the original lattice.

## 1. Statement and observation scope

Let a finite star have center spin \(S\), leaves \(L_1,\ldots,L_n\), nonnegative finite couplings \(J_i\), and zero initial external field:
\[
 \mu_0(S,L)\ \propto\ \exp\left\{\sum_{i=1}^nJ_iSL_i\right\},
 \qquad r_i=\tanh J_i\in[0,1).
 \tag{ST1}
\]
There are no edges between leaves. Let
\[
 X=w_0 S+\sum_{i=1}^n a_iL_i,
 \qquad w_0\ge0,\quad a_i\ge0.
 \tag{ST2}
\]
All sources are deterministic. Write \(V=E_0X^2\), and assume \(V>0\) when normalized budgets are used.

For any external fields \(h_0,h_1,\ldots,h_n\in\mathbb R\), let \(\kappa_{4,h}\) be the fourth joint cumulant under the same star with those fields. Define the complete observed-leaf tensor square
\[
 \mathcal T(h)=\sum_{i,j,k=1}^n
   |\kappa_{4,h}(X,L_i,L_j,L_k)|^2.
 \tag{ST3}
\]
All ordered triples occur, including repeats. The center is not an observed coordinate in ST3. The word complete refers to this entire tensor over the observed leaves, and does not discard any of its three collision classes.

**Theorem.** Under ST1--2,
\[
 \boxed{\qquad
 \mathcal T(h)\le1030\,\mathcal T(0)
 \quad\text{for every }(h_0,h_1,\ldots,h_n)\in\mathbb R^{n+1}.
 \qquad}
 \tag{ST4}
\]
The constant is independent of the number of leaves, couplings, source coefficients and fields. No sharpness is claimed for 1030.

To apply ST4 to the actual observation, give all observed leaves the same deterministic rate \(q\ge0\), set \(s_i=\sqrt q L_i\), and observe
\[
 Y_i(u)=\sqrt{uq}\,L_i+Z_i,
 \qquad Z_i\text{ independent standard Gaussian},\qquad u\ge0.
 \tag{ST5}
\]
The true posterior is exactly the star with
\(h_0=0\), \(h_i=\sqrt{uq}\,Y_i(u)\). This uses the normalized Bayes likelihood; the factor \(\exp(-unq/2)\) is spin independent. In particular the fields are distributed according to the actual signal-plus-noise output, not independently chosen Gaussian fields.

Both squared tensors receive the same factor \(q^3\). Therefore, with the PF/CV normalization,
\[
 J_{3,I}=\frac{q^3}{6V}\mathcal T(0),\qquad
 \mathcal Q_4(u;I)=\frac{q^3}{6V}E\mathcal T(h(Y(u))),
\]
ST4 proves
\[
 \boxed{\qquad
 \mathcal Q_4(u;I)\le1030J_{3,I}
 \quad\text{for every finite }u\ge0.
 \qquad}
 \tag{ST6}
\]
No covariance spectral assumption or source-adaptation assumption is needed for ST4--6. Thus they also hold for members of this family satisfying \(\rho\le1\) and \(q_iF_i\le w_i\). The proof concerns the budget itself; it does not obtain ST6 by assuming another unpaid posterior budget.

## 2. An exact scalar latent-spin representation

Write \(\alpha_i=\tanh h_i\), and define
\[
 g_i(h_i)=\log\cosh h_i+\frac12\log(1-r_i^2\alpha_i^2),
 \qquad v_i(h_i)=\operatorname{arctanh}(r_i\alpha_i),
 \qquad H=h_0+\sum_i v_i(h_i).
 \tag{ST7}
\]
Directly summing each leaf and then the center gives
\[
 \log Z(h)=C_J+\sum_i g_i(h_i)+\log\cosh H,
 \qquad C_J=(n+1)\log2+\sum_i\log\cosh J_i.
 \tag{ST8}
\]
Every derivative below is of this finite positive partition function. Let
\[
 p_i=v_i',\qquad z=\tanh H,\qquad
 c=w_0+\sum_i a_i r_i,\qquad
 C(h)=w_0+\sum_i a_i p_i.
 \tag{ST9}
\]
Applying the source derivative \(w_0\partial_{h_0}+\sum_i a_i\partial_{h_i}\) to ST8 yields
\[
 E_hX=\sum_i a_i g_i'(h_i)+C(h)z.
 \tag{ST10}
\]

The basic derivative bounds, uniform over all real fields and all finite nonnegative couplings, are
\[
 0\le p_i\le r_i,\qquad
 |p_i'|\le2r_i,\qquad |p_i''|\le8r_i,
 \qquad 0\le C(h)\le c.
 \tag{ST11}
\]
Here is a direct proof that does not lose control when \(r_i\) is close to one. For \(J_i>0\),
\[
 p_i(h_i)=\frac{\sinh(2J_i)}{\cosh(2h_i)+\cosh(2J_i)}.
\]
Its maximum at zero is \(r_i\). If \(b_i=\log p_i\), then
\[
 |b_i'|\le2,\qquad
 b_i''=-4\frac{1+\cosh(2h_i)\cosh(2J_i)}
                  {(\cosh(2h_i)+\cosh(2J_i))^2},
 \qquad |b_i''|\le4.
\]
Thus \(|p_i'|\le2p_i\) and
\(|p_i''|\le p_i(|b_i'|^2+|b_i''|)\le8p_i\).
For \(J_i=0\), \(v_i\equiv p_i\equiv0\), so ST11 holds directly without taking a logarithm of zero.

Let \(K_m\) denote the \(m\)-th cumulant of the posterior binary center spin, equivalently the \(m\)-th derivative of \(\log\cosh H\). Then
\[
 K_2=1-z^2,\qquad K_3=-2z(1-z^2),\qquad
 K_4=-2(1-z^2)(1-3z^2),
\]
and
\[
 0\le K_2\le1,\qquad |K_3|\le2,\qquad |K_4|\le2.
 \tag{ST12}
\]
These inequalities follow directly for \(-1\le z\le1\). In particular the bounds allow either sign of the fourth cumulant and do not impose a zero-field sign at a mixed field.

## 3. Diagonal entries and the exact initial tensor

The initial source-leaf covariance is
\[
 F_i=E_0[XL_i]
 =a_i+r_i\left(w_0+\sum_{j\ne i}a_jr_j\right)
 =c r_i+a_i(1-r_i^2).
 \tag{ST13}
\]
It is nonnegative. For this star, the all-field covariance bound needed below has a direct proof. Conditional on the center, the leaves are independent, and
\(E_h[L_i\mid S]=g_i'(h_i)+p_iS\), as follows by differentiating the conditional leaf partition function. Consequently
\[
 \operatorname{Cov}_h(S,L_i)=p_i\operatorname{Var}_h S,
 \qquad
 \operatorname{Cov}_h(L_i,L_j)=p_ip_j\operatorname{Var}_h S
 \quad(i\ne j).
\]
Using \(\operatorname{Var}_h L_i\le1\), \(\operatorname{Var}_h S\le1\) and ST11 gives
\[
 0\le\operatorname{Cov}_h(X,L_i)
 \le a_i+r_i\left(w_0+\sum_{j\ne i}a_jr_j\right)=F_i.
 \tag{ST14}
\]
Thus no external-field covariance theorem is an unproved premise of this argument.

If \(m_i=E_hL_i\), the repeated-occurrence binary identity is
\[
 \kappa_{4,h}(X,L_i,L_i,L_i)
 =(6m_i^2-2)\operatorname{Cov}_h(X,L_i).
 \tag{ST15}
\]
For clarity, condition \(X\) on the binary \(L_i\) while holding all other fields fixed. Its conditional expectation has the form \(A+B L_i\), with \(A,B\) independent of \(h_i\). Differentiating its mean three times and using
\(m_i'=1-m_i^2\) proves ST15. It follows that
\[
 \sum_i|\kappa_{4,h}(X,L_i,L_i,L_i)|^2\le16D,
 \qquad D=\sum_iF_i^2.
 \tag{ST16}
\]

At zero field,
\[
 p_i=r_i,\quad p_i'=0,\quad
 p_i''=-2r_i(1-r_i^2),\quad
 z=0,\quad K_2=1,\quad K_3=0,\quad K_4=-2.
\]
The exact entries in the three collision classes are
\[
 \begin{array}{ll}
 \kappa_{4,0}(X,L_i,L_i,L_i)=-2F_i,&\\[2pt]
 \kappa_{4,0}(X,L_i,L_i,L_j)=-2F_i r_i r_j,&i\ne j,\\[2pt]
 \kappa_{4,0}(X,L_i,L_j,L_k)=-2c r_i r_j r_k,&i,j,k\text{ pairwise distinct}.
 \end{array}
 \tag{ST17}
\]
The mixed formulas also follow by substituting the preceding zero-field derivatives in ST21 and ST23 below. Hence, with an ordered sum over distinct triples,
\[
 \boxed{\quad
 \mathcal T(0)=4D
 +12\sum_{i\ne j}F_i^2r_i^2r_j^2
 +4c^2S_3,
 \qquad
 S_3=\sum_{i,j,k\ {\rm pairwise\ distinct}}r_i^2r_j^2r_k^2.
 \quad}
 \tag{ST18}
\]
The middle factor 12 consists of the squared factor 4 and the three placements of the unique index. The sum \(i\ne j\) already distinguishes which index is repeated. The last sum already contains all six permutations of any three distinct labels.

## 4. Paying the potential spectator sum

Set \(x_i=r_i^2\), \(k=\sum_i x_i\). Since \(0\le x_i\le1\),
\[
 \boxed{\quad k^2\le2k+S_3.\quad}
 \tag{ST19}
\]
If \(k\le2\), this follows from \(k^2\le2k\). If \(k\ge2\), then
\[
 \begin{split}
 S_3
 &=\sum_{i\ne j}x_ix_j(k-x_i-x_j)\\
 &\ge(k-2)\sum_{i\ne j}x_ix_j
 \ge(k-2)(k^2-k)
 \ge k(k-2),
 \end{split}
\]
where \(\sum_i x_i^2\le k\). This proves ST19, including the threshold \(k=2\).

Positivity of the source coefficients also gives
\[
 D\ge c^2 k,\qquad
 \sum_i a_i^2r_i^2
 \le\left(\sum_i a_i r_i\right)^2\le c^2.
 \tag{ST20}
\]
The first inequality follows from \(F_i\ge cr_i\). The second is a square of a sum of nonnegative numbers. These are the precise payments used below. In particular a free spectator sum \(k^2\), which can grow with dimension, is not discarded: ST19 transfers it to the initial diagonal and distinct-index budgets.

## 5. All mixed entries at arbitrary fields

Write \(U_{ijk}=\kappa_{4,h}(X,L_i,L_j,L_k)\). For three distinct labels, differentiate ST8 in the three leaf directions and then in the source direction to get
\[
 \begin{split}
 U_{ijk}={}&C p_i p_j p_k K_4\\
 &+K_3\{a_i p_i'p_jp_k+a_jp_j'p_ip_k+a_kp_k'p_ip_j\}.
 \end{split}
 \tag{ST21}
\]
ST11--12 imply
\[
 |U_{ijk}|\le[2c+4(a_i+a_j+a_k)]r_ir_jr_k.
\]
Square using \((b+d)^2\le2b^2+2d^2\) and
\((a_i+a_j+a_k)^2\le3(a_i^2+a_j^2+a_k^2)\), then sum all ordered distinct triples. Each of the three source terms has the same sum, and
\[
 \sum_{i,j,k\ {\rm distinct}}a_i^2x_ix_jx_k
 \le\sum_i a_i^2x_i k^2\le c^2k^2.
\]
Therefore
\[
 \sum_{i,j,k\ {\rm distinct}}U_{ijk}^2
 \le8c^2S_3+288c^2k^2.
 \tag{ST22}
\]

For a repeated index \(i\) and a different index \(j\), the exact differentiation is
\[
 \begin{split}
 U_{iij}={}&C\{p_i'p_jK_3+p_i^2p_jK_4\}\\
 &+a_i\{p_i''p_jK_2+2p_ip_i'p_jK_3\}\\
 &+a_j\{p_i'p_j'K_2+p_i^2p_j'K_3\}.
 \end{split}
 \tag{ST23}
\]
For example, the third derivative of the log partition function in the leaf directions \(i,i,j\) is
\(p_i'p_jK_2+p_i^2p_jK_3\). Applying the source derivative gives ST23, including the terms where it differentiates the repeated or unique leaf coefficient. Thus no source-leg term is dropped.

ST11--12 and \(r_i\le1\) give
\[
 |U_{iij}|\le(6c+16a_i+8a_j)r_ir_j.
\]
After squaring with three terms and including the three positions of the unique index,
\[
 \begin{split}
 3\sum_{i\ne j}U_{iij}^2
 &\le9\sum_{i\ne j}
       (36c^2+256a_i^2+64a_j^2)x_ix_j\\
 &\le324c^2k^2
       +2880\sum_i a_i^2x_i(k-x_i)\\
 &\le324c^2k^2+2880c^2k.
 \end{split}
 \tag{ST24}
\]
The factors 2304 and 576 multiplying the two source sums combine to 2880 after interchanging \(i,j\) in one of them. This is a sum over every two-equal occurrence, not a selected subcollection.

## 6. Closing the full budget and handling degeneracies

Combine the three exhaustive classes ST16, ST22 and ST24:
\[
 \mathcal T(h)
 \le16D+612c^2k^2+2880c^2k+8c^2S_3.
\]
Use ST19 and then ST20:
\[
 \begin{split}
 \mathcal T(h)
 &\le16D+4104c^2k+620c^2S_3\\
 &\le4120D+620c^2S_3\\
 &\le1030(4D+4c^2S_3)
 \le1030\mathcal T(0).
 \end{split}
 \tag{ST25}
\]
The nonnegative two-equal term of the exact initial tensor ST18 need not even be spent in this last comparison. This proves ST4, and ST6 follows under the actual output law as described in Section 1.

No division by \(c\), any \(r_i\), \(q\), \(k\) or \(\mathcal T(0)\) was made. Consequently zero couplings, zero source coefficients, a zero initial tensor and a zero observation rate are included directly. The distinct-triple sum is zero for fewer than three leaves; the two-equal sum is zero for fewer than two leaves. For no leaves, both sides of ST4 are zero. If all source coefficients vanish then the unnormalized statement still reads zero equals zero; normalized budgets are stated only when \(V>0\).

For an explicit subfamily with \(n\ge1\) and the same algebraic rate prescription \(q_x=w_x/\lambda\), set \(w_0=0\), \(a_i=a>0\) on all leaves, and \(\lambda=\max_x E_0[X\sigma_x]\) over the finite star. Then the center rate is zero and every leaf rate is the same \(q=a/\lambda\). The source-adaptation inequality follows from the definition of \(\lambda\). The leaf covariance matrix has nonnegative entries, and its row sum in row \(i\), after multiplying by \(q\), is \(F_i/\lambda\le1\). Hence \(\rho\le1\). ST6 therefore proves the complete single-spin Gaussian-channel budget within this finite star subfamily, including its zero-rate center coordinate. Its weights and spatial graph are different from the original three-dimensional Gaussian lattice source.

The proof also explains why simply multiplying many weak spectator leaves does not produce a counterexample in this family. Two-equal posterior entries can be much larger than their own zero-field values, but their complete square sum is paid by other initial entries through ST19--20. This does not prove an entrywise tensor comparison or a positivity property of the source Gram matrix.

## 7. Scope and execution record

**Proved:** the pointwise complete observed-leaf HS budget ST4 and its actual-output version ST6, with arbitrary finite ferromagnetic star couplings, arbitrary nonnegative source, common leaf rate and all finite observation strengths. The pointwise statement permits arbitrary real center and leaf fields. The actual Gaussian experiment uses center field zero.

**Not proved:** the corresponding assertion for a general graph, an observed center with a nonzero rate, unequal leaf rates, a signed source, or the original three-dimensional Gaussian source. The general PF18, the moving-source cumulative criterion PM22 and the original non-Gaussian conformal scaling-limit problem remain open. The positivity of the full source Gram matrix entry by entry was not established or used.

The old batch 25 body `batch25-posterior-martingale-budget.md` remains frozen at SHA-256 `bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e`. Its PF/CV notation is retained here, but none of its unpaid posterior criteria is an input to the present theorem. Existing PF, CV and their reviews had been read completely during the immediately preceding author task; this batch did not reread those repository bodies. The batch 25 peer-333 cached body/review and any batch 24 scale manuscript were not read for this proof. Root's messages supplied a proposed direction and author checks, not an imported peer theorem. No new external theorem is needed: the latent representation, derivative estimates, all-field covariance comparison, tensor classification and combinatorial payment are proved directly above.

All mathematical work was analytic. No symbolic or numerical program, finite enumeration, quadrature or mathematical experiment was run. Tools were used only for scratch text creation, readback and content metadata. No repository, remote, peer-unit file or frozen batch 25 body was changed. The root AGENTS instructions already read in the preceding author task remain in force; no AGENTS2 body was read. A later independent review must name the exact frozen body and must not count root's algebra checks as independent review.
