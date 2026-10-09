# A complete weighted posterior budget on stars, including the observed center

Ising 3.3.5. Batch 27 author manuscript, 2026-10-09 UTC. Author: posterior_budget25. Root requested the full unequal-rate payment and explicit verification of the observed-center representation, and checked the scope and bookkeeping during author development. These are author contributions, not independent review. No PASS or independent-review status from batch 26 is assumed.

This manuscript proves the posterior fourth-cumulant budget itself on every finite ferromagnetic star with arbitrary nonnegative linear source and arbitrary finite nonnegative observation rates on all physical vertices. The center may be observed with positive rate. The bound is pointwise for all external fields, so in particular it holds under the actual Gaussian output law at every finite strength. All source-derivative terms are paid. The original three-dimensional lattice PF18, PM22 and the non-Gaussian conformal scaling-limit target remain open.

## 1. Physical graph, weighted tensor and theorem

The physical spin at the center is \(\sigma_0=S\); the physical leaves are \(\sigma_i=L_i\), \(1\le i\le n\). The zero-field prior is
\[
 \mu_0(\sigma)\ \propto
 \exp\left\{\sum_{i=1}^nJ_i\sigma_0\sigma_i\right\},
 \qquad 0\le J_i<\infty.
 \tag{SW1}
\]
There are no leaf-leaf edges. Set \(r_i=\tanh J_i\) for \(i\ge1\), and introduce the notation
\[
 r_0=1,\qquad
 X=\sum_{i=0}^n a_i\sigma_i,\quad a_i\ge0,
 \qquad q_i\ge0\quad(0\le i\le n).
 \tag{SW2}
\]
The rates are finite and otherwise arbitrary; they need not be equal, source proportional, source adapted, or spectrally normalized. The notation \(r_0=1\) is not an extra coupling or an added edge. There is exactly one observed coordinate per physical vertex.

For arbitrary real fields \(h=(h_0,\ldots,h_n)\), let \(\kappa_{4,h}\) denote the fourth cumulant in the original star with those fields. Write
\[
 \mathcal T_q(h)
 =\sum_{i,j,k=0}^n q_iq_jq_k
       |\kappa_{4,h}(X,\sigma_i,\sigma_j,\sigma_k)|^2.
 \tag{SW3}
\]
This sum includes every ordered triple, repeated indices, and all entries involving the center. A zero-rate coordinate contributes zero. Equivalently it is the squared tensor norm with \(s_i=\sqrt{q_i}\sigma_i\).

**Theorem.** Under SW1--2,
\[
 \boxed{\qquad
 \mathcal T_q(h)\le4024\,\mathcal T_q(0)
 \quad\text{for every real }h.
 \qquad}
 \tag{SW4}
\]
The constant is independent of the number of leaves, the couplings, source, rates and fields. It is not claimed to be optimal.

For the actual observation
\[
 Y_i(u)=\sqrt{uq_i}\,\sigma_i+Z_i,
 \qquad Z_i\text{ independent standard Gaussian},\qquad u\ge0,
 \tag{SW5}
\]
finite Bayes' rule gives the true posterior fields
\(h_i=\sqrt{uq_i}\,Y_i(u)\). The likelihood factor
\(\exp(-u\sum_iq_i/2)\) is spin independent and cancels only after keeping the true normalizer. Thus SW4 is being averaged under the actual signal-plus-noise law. Put \(V=E_0X^2>0\) and
\[
 J_3=\frac{\mathcal T_q(0)}{6V},\qquad
 \mathcal Q_4(u)=\frac1{6V}E\mathcal T_q(h(Y(u))).
\]
Then SW4 proves
\[
 \boxed{\qquad \mathcal Q_4(u)\le4024J_3
 \quad\text{for every finite }u\ge0.\qquad}
 \tag{SW6}
\]
Restricting the observation to any subset amounts to putting the other rates equal to zero. The prior spin law and the source are left unchanged.

## 2. Exact partition function with the physical center included

For each actual leaf \(i\ge1\), define
\[
 \alpha_i=\tanh h_i,\qquad
 g_i(h_i)=\log\cosh h_i+\frac12\log(1-r_i^2\alpha_i^2),
 \qquad v_i(h_i)=\operatorname{arctanh}(r_i\alpha_i).
\]
Summing the leaves conditional on the physical center, and then summing that center, gives exactly
\[
 \begin{split}
 Z(h)
 &=2^n\prod_{i=1}^n(\cosh J_i\cosh h_i)
   \left[e^{h_0}\prod_{i=1}^n(1+r_i\alpha_i)
        +e^{-h_0}\prod_{i=1}^n(1-r_i\alpha_i)\right],\\
 \log Z(h)
 &=C_J+\sum_{i=1}^n g_i(h_i)
       +\log\cosh\left(h_0+\sum_{i=1}^n v_i(h_i)\right),\\
 C_J&=(n+1)\log2+\sum_{i=1}^n\log\cosh J_i.
 \end{split}
 \tag{SW7}
\]
Now set, solely to write all physical indices in one formula,
\[
 g_0(h_0)=0,\qquad v_0(h_0)=h_0,\qquad
 p_i=v_i',\qquad p_0=1,
 \qquad H=\sum_{i=0}^n v_i(h_i).
 \tag{SW8}
\]
SW7 becomes \(\log Z=C_J+\sum_{i=0}^n g_i+\log\cosh H\). No new spin, copy of an observed spin, limiting infinite coupling, or second observation of the center has been introduced. The source derivative is the physical derivative \(\sum_{i=0}^n a_i\partial_{h_i}\). In particular
\[
 E_hX=\sum_i a_i g_i'(h_i)+C(h)z,
 \qquad z=\tanh H,
 \qquad C(h)=\sum_i a_i p_i,
 \qquad c=\sum_i a_i r_i=a_0+\sum_{i=1}^n a_i r_i.
 \tag{SW9}
\]
Every sum from this point includes the physical center index zero unless stated otherwise.

For actual leaves, the elementary derivative formula
\[
 p_i(h_i)=\frac{\sinh(2J_i)}{\cosh(2h_i)+\cosh(2J_i)}
\]
implies, uniformly over all real fields,
\[
 0\le p_i\le r_i,\qquad |p_i'|\le2r_i,\qquad
 |p_i''|\le8r_i,
 \qquad 0\le C(h)\le c.
 \tag{SW10}
\]
For completeness, when \(J_i>0\), the first two derivatives of \(\log p_i\) have absolute values at most 2 and 4: the second derivative is
\(-4[1+\cosh(2h_i)\cosh(2J_i)]/[\cosh(2h_i)+\cosh(2J_i)]^2\).
Therefore \(|p_i''|\le p_i(2^2+4)\). When \(J_i=0\), \(p_i\equiv0\), so the bounds hold directly. At the physical center \(p_0=1=r_0\), \(p_0'=p_0''=0\), and SW10 also holds directly. It does not require assigning a value to \(J_0\).

Use \(B_m\) for the cumulants of the posterior binary center spin. Then
\[
 B_2=1-z^2,\quad B_3=-2z(1-z^2),\quad
 B_4=-2(1-z^2)(1-3z^2),
 \qquad 0\le B_2\le1,\quad |B_3|\le2,\quad |B_4|\le2.
 \tag{SW11}
\]
Mixed-field signs of \(B_3\) or \(B_4\) are not imposed.

## 3. Source covariances, diagonal entries and exact initial budget

The initial source covariance at any physical vertex, including zero, is
\[
 F_i=E_0[X\sigma_i]
 =a_i+r_i\sum_{j\ne i}a_jr_j
 =cr_i+a_i(1-r_i^2).
 \tag{SW12}
\]
Thus \(F_0=c\), \(F_i\ge cr_i\) and \(F_i\ge a_i\). The last inequality will pay the unequal-rate source terms; it is not replaced by just the center contribution.

At arbitrary fields, conditional on the physical center, the actual leaves are independent with
\(E_h[L_i\mid S]=g_i'+p_iS\). The center itself has the identity \(S=S\). It follows that for distinct physical indices,
\[
 \operatorname{Cov}_h(\sigma_i,\sigma_j)=p_ip_j\operatorname{Var}_h S.
\]
This includes \(i=0\) or \(j=0\) because \(p_0=1\). Combining this with the variance bound for each binary spin gives directly
\[
 0\le\operatorname{Cov}_h(X,\sigma_i)
 =a_i\operatorname{Var}_h\sigma_i
    +p_i\operatorname{Var}_h S\sum_{j\ne i}a_jp_j
 \le F_i.
 \tag{SW13}
\]
There is no need to import a general Ising covariance theorem for this step.

For any binary coordinate, including the center, conditioning \(X\) on that coordinate and differentiating its one-field mean three times yields
\[
 U_{iii}:=\kappa_{4,h}(X,\sigma_i,\sigma_i,\sigma_i)
 =(6m_i^2-2)\operatorname{Cov}_h(X,\sigma_i),
 \qquad m_i=E_h\sigma_i.
\]
Indeed \(E_h[X\mid\sigma_i]\) is affine in \(\sigma_i\), with coefficients independent of \(h_i\), and \(\partial_{h_i}m_i=1-m_i^2\). Thus
\[
 \sum_iq_i^3U_{iii}^2\le16D,
 \qquad D=\sum_iq_i^3F_i^2.
 \tag{SW14}
\]

At zero field, for every physical index including zero,
\[
 p_i=r_i,\quad p_i'=0,\quad p_i''=-2r_i(1-r_i^2),
 \quad z=0,\quad B_2=1,\quad B_3=0,\quad B_4=-2.
\]
The center equality for \(p_0''\) reads zero equals zero. The exact initial entries are
\[
 U_{iii}(0)=-2F_i,\qquad
 U_{iij}(0)=-2F_i r_i r_j\quad(i\ne j),\qquad
 U_{ijk}(0)=-2c r_i r_j r_k\quad(i,j,k\text{ distinct}).
 \tag{SW15}
\]
They follow either from the binary repeated identity or from the mixed derivatives displayed in Section 5. In particular they hold when one or more occurrences are at the center; repeated occurrences remain at their physical index.

Define
\[
 x_i=q_i r_i^2,\qquad
 S_3=\sum_{i,j,k\ {\rm pairwise\ distinct}}x_ix_jx_k.
\]
The initial weighted budget is exactly
\[
 \boxed{\quad
 \mathcal T_q(0)=4D
  +12\sum_{i\ne j}q_i^2q_jF_i^2r_i^2r_j^2
  +4c^2S_3.
 \quad}
 \tag{SW16}
\]
The middle term counts the three positions of the unique index after specifying the repeated index \(i\) and the distinct index \(j\). The last sum already includes all six permutations. No diagonal or collision term is removed from the initial norm.

## 4. Weighted collision and source-payment inequalities

Introduce nonnegative finite sums
\[
 K_1=\sum_i x_i,\qquad
 K_2=\sum_i q_i x_i,\qquad
 K_3=\sum_i q_i^2x_i,
 \qquad A_m=\sum_i a_i^2r_i^2q_i^m\quad(m=0,1,2,3).
 \tag{SW17}
\]
Here \(A_0=\sum_i a_i^2r_i^2\); no interpretation of \(0^0\) is needed in that definition. Since \(r_i^2\le1\), \(x_i\le q_i\). Positivity of the source and SW12 give
\[
 A_0\le c^2,\qquad
 D\ge c^2K_3,\qquad
 D\ge\sum_i a_i^2q_i^3\ge A_3.
 \tag{SW18}
\]
Both lower bounds on \(D\) will be used.

**Weighted collision bound.** One has
\[
 \boxed{\quad K_1K_2\le4K_3+S_3,\qquad
 K_1^3\le12K_3+4S_3.\quad}
 \tag{SW19}
\]
If \(K_1=0\), all terms are zero. Otherwise Cauchy--Schwarz with weights \(x_i\) gives \(K_2^2\le K_1K_3\). If \(K_2\ge K_1^2/4\), this implies \(K_1K_2\le4K_3\). If \(K_2<K_1^2/4\), use \(\sum_i x_i^2\le K_2\) to get
\[
 S_3=K_1^3-3K_1\sum_i x_i^2+2\sum_i x_i^3
 \ge K_1^3-3K_1K_2>K_1^3/4>K_1K_2.
\]
This proves the first bound. The same exact expansion gives
\(K_1^3\le S_3+3K_1\sum_i x_i^2\le S_3+3K_1K_2\), which proves the second. Thus sums generated by repeated occurrences are controlled without bounding the number of coordinates or a trace.

**All source terms.** Hölder gives
\[
 A_1\le A_3^{1/3}A_0^{2/3}\le A_3^{1/3}c^{4/3},\qquad
 A_2\le A_3^{2/3}A_0^{1/3}\le A_3^{2/3}c^{2/3}.
\]
These statements hold when any factor vanishes, without division. Put \(B=c^2S_3\). Weighted arithmetic-geometric mean, then SW18--19, yield
\[
 \begin{split}
 A_1K_1^2
 &\le A_3^{1/3}(c^2K_1^3)^{2/3}
 \le\frac13A_3+\frac23c^2K_1^3\\
 &\le\frac{25}{3}D+\frac83B,\\[3pt]
 A_2K_1
 &\le A_3^{2/3}(c^2K_1^3)^{1/3}
 \le\frac23A_3+\frac13c^2K_1^3\\
 &\le\frac{14}{3}D+\frac43B.
 \end{split}
 \tag{SW20}
\]
For the third source term, use both Cauchy--Schwarz inequalities
\(A_1^2\le A_0A_2\le c^2A_2\) and
\(K_2^2\le K_1K_3\). They give
\[
 \begin{split}
 A_1K_2
 &\le\sqrt{(A_2K_1)(c^2K_3)}
 \le\frac12(A_2K_1+c^2K_3)\\
 &\le\frac{17}{6}D+\frac23B.
 \end{split}
 \tag{SW21}
\]
The remaining center term obeys
\[
 c^2K_1K_2\le4D+B.
 \tag{SW22}
\]
Every quantity on the right is part of the initial diagonal or initial distinct-index budget. There is no unbounded spectator moment or rate-dependent constant left in SW20--22.

## 5. Exact mixed derivatives and every weighted square

The partition function SW7--9 gives, for three distinct physical indices,
\[
 \begin{split}
 U_{ijk}={}&C p_i p_j p_k B_4\\
 &+B_3\{a_i p_i'p_jp_k+a_jp_j'p_ip_k+a_kp_k'p_ip_j\}.
 \end{split}
 \tag{SW23}
\]
This is obtained by differentiating the log partition in the three physical coordinates and then applying \(\sum_i a_i\partial_{h_i}\). If one of those coordinates is the center, its derivative of \(v_0\) is one and its second derivative is zero. Therefore SW23 already includes that case without a replacement formula.

SW10--11 imply
\[
 |U_{ijk}|\le[2c+4(a_i+a_j+a_k)]r_ir_jr_k.
\]
Square with \((b+d)^2\le2b^2+2d^2\) and
\((a_i+a_j+a_k)^2\le3(a_i^2+a_j^2+a_k^2)\), then multiply by \(q_iq_jq_k\). Each source contribution, summed over all distinct triples, is bounded by
\[
 \sum_{i,j,k\ {\rm distinct}}a_i^2x_ix_jx_k
 \le\left(\sum_i a_i^2x_i\right)K_1^2=A_1K_1^2.
\]
There are three symmetric source positions, so
\[
 \sum_{i,j,k\ {\rm distinct}}q_iq_jq_kU_{ijk}^2
 \le8c^2S_3+288A_1K_1^2.
 \tag{SW24}
\]

For \(i\ne j\), including either placement of the physical center,
\[
 \begin{split}
 U_{iij}={}&C\{p_i'p_jB_3+p_i^2p_jB_4\}\\
 &+a_i\{p_i''p_jB_2+2p_ip_i'p_jB_3\}\\
 &+a_j\{p_i'p_j'B_2+p_i^2p_j'B_3\}.
 \end{split}
 \tag{SW25}
\]
Indeed the third derivative in coordinates \(i,i,j\) is
\(p_i'p_jB_2+p_i^2p_jB_3\). Its source derivative gives exactly SW25. At a repeated center index \(i=0\), the terms containing \(p_0'\) or \(p_0''\) vanish but the term \(C p_0^2p_jB_4\), and the possible unique-leaf source term, remain. At a unique center index \(j=0\), its coefficient derivatives vanish and the repeated-leaf source terms remain. None of these remaining terms is suppressed.

SW10--11 give
\[
 |U_{iij}|\le(6c+16a_i+8a_j)r_ir_j.
\]
After squaring with three terms, multiply by the rate weight \(q_i^2q_j\) and the three positions of the unique index:
\[
 \begin{split}
 3\sum_{i\ne j}q_i^2q_jU_{iij}^2
 &\le9\sum_{i\ne j}q_i x_ix_j
              (36c^2+256a_i^2+64a_j^2)\\
 &\le324c^2K_1K_2+2304A_2K_1+576A_1K_2.
 \end{split}
 \tag{SW26}
\]
The unequal source sums on this display have different weights and are not merged as though rates were equal. Explicitly,
\[
 \sum_{i\ne j}a_i^2q_i x_ix_j\le A_2K_1,
 \qquad
 \sum_{i\ne j}a_j^2q_i x_ix_j\le A_1K_2.
\]
This is the full repeated-index square sum. Together with SW14 and SW24 it exhausts the physical tensor.

## 6. Closing the bound, constants and degeneracies

Combining the three classes gives
\[
 \mathcal T_q(h)
 \le16D+8B+288A_1K_1^2+324c^2K_1K_2
             +2304A_2K_1+576A_1K_2,
 \qquad B=c^2S_3.
 \tag{SW27}
\]
For an explicit check of every payment, SW20--22 give the following coefficients:

| Term from SW27 | Coefficient of \(D\) | Coefficient of \(B\) |
|---|---:|---:|
| Diagonal and direct distinct term | 16 | 8 |
| \(288A_1K_1^2\) | \(288\cdot25/3=2400\) | \(288\cdot8/3=768\) |
| \(324c^2K_1K_2\) | \(324\cdot4=1296\) | 324 |
| \(2304A_2K_1\) | \(2304\cdot14/3=10752\) | \(2304\cdot4/3=3072\) |
| \(576A_1K_2\) | \(576\cdot17/6=1632\) | \(576\cdot2/3=384\) |
| Total | **16096** | **4556** |

Consequently
\[
 \mathcal T_q(h)
 \le16096D+4556B
 \le4024(4D+4B)
 \le4024\mathcal T_q(0).
 \tag{SW28}
\]
The last inequality uses the exact nonnegative initial decomposition SW16. Its two-equal term is retained there but does not need to be spent. This proves SW4 and hence SW6.

No comparison divides by an individual rate, correlation, source coefficient, \(c\), \(D\) or \(\mathcal T_q(0)\). The sole case split using \(K_1>0\) explicitly treats \(K_1=0\) first. Thus zero rates, zero couplings, zero source coefficients and a zero initial tensor cause no discontinuity or exception. The physical center has \(r_0=1\) throughout the exact proof. If \(n=0\), the proof is simply an inequality for the one physical center spin; all mixed sums are empty. If all source coefficients are zero, SW4 remains valid as a zero statement; normalized budgets are used only when \(V>0\).

For a direct adapted-rate subfamily, take any nonzero nonnegative source on the finite star and set
\[
 \lambda=\max_iF_i>0,\qquad q_i=a_i/\lambda.
 \tag{SW29}
\]
Then \(q_iF_i\le a_i\). On the coordinates with \(a_i>0\), the nonnegative covariance matrix \(A_{ij}=\sqrt{q_iq_j}\,E_0[\sigma_i\sigma_j]\) satisfies
\[
 (A\sqrt a)_i=\sqrt{a_i}\,F_i/\lambda\le\sqrt{a_i}.
\]
The Schur bound therefore gives \(\rho=\|A\|_{\mathrm{op}}\le1\); coordinates with \(a_i=0\) have zero rates and zero rows. This family can have a positive center rate and arbitrary unequal leaf rates. SW6 proves its full actual-output tensor budget. Its finite star geometry and source weights are not those of the original three-dimensional Gaussian lattice experiment.

## 7. Status, input boundary and author execution

**Proved here:** SW4, a pointwise full weighted tensor bound on the original finite star, and SW6, its actual Gaussian-output consequence, for arbitrary finite nonnegative rates and source, including a positive-rate observed center. The proof directly expands the physical partition function, all occurrence classes, and all unequal-rate source terms. No source-Gram entrywise sign, mixed-field fourth-cumulant sign, or posterior entrywise comparison is assumed.

**Still open:** a corresponding complete-tensor budget on general finite ferromagnetic graphs, the original three-dimensional Gaussian-source PF18, the cumulative PM22, CV28's upper direction in that original lattice problem, and the original scaling-limit target. No signed-source version or new infinite-volume conclusion is asserted by this finite-star proof.

The immediately preceding common-rate author body is `batch26-posterior-star-budget.md`, SHA-256 `ac7e4f50f2347c709cebd9a20a2d7913091c63809097d3896c40f81d5a1cf4c6`, 14,752 bytes / 313 LF. It was written and read completely in the preceding author task and is left unchanged. Its independent review was pending while this manuscript was written. Its shared scalar formulas are derived again in Sections 2, 3 and 5 above, rather than imported under an unearned PASS label. The common-rate 1030 theorem is a special-case predecessor; the present larger constant accompanies the wider rate and center-observation scope.

The batch 25 author body remains frozen at SHA-256 `bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e`. PF/CV budget notation is retained, but their unpaid general criteria are not premises here. No repository body, peer-333 cached body, batch 24 scale manuscript or AGENTS2 body was read during this derivation. Root's messages were author development and scope checks. No new external theorem is needed: the bounds are obtained directly from the displayed finite formulas, Cauchy--Schwarz, Hölder and weighted arithmetic-geometric mean.

All mathematical work was analytic. No symbolic or numerical program, finite enumeration, quadrature or mathematical experiment was run. Tools were limited to scratch text edits, full readback and content metadata. Only scratch paths beginning `batch27-posterior-` were written; no repository, remote, peer unit or frozen batch 25/26 body was changed. A subsequent independent review must identify the exact frozen body and must not count root's author checks as its review.
