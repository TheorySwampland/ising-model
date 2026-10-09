# Raw-spin reveal and the complete odd overlap budget

Unit: **Ising 3.3.2**. Batch 85. Authors: root and batch85_energy_bridge. The canonical links the [complete nonauthor review](review-raw-spin-complete-overlap-budget.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

**Status.** Complete author manuscript frozen for a separate full nonauthor review. The original critical three-dimensional non-Gaussian conformal-limit problem remains open. This manuscript proves an upper budget for a precisely specified original-spin observation experiment; it does not identify that experiment with an NS current record.

## 1. Main result and the original denominator

First let \(\mu\) be a finite, zero-field, free, ferromagnetic pair Ising law with finite nonnegative couplings. Let \(w_x\ge0\), not all zero, and define two independent original replicas by
\[
 X=\sum_xw_x\sigma_x,\qquad X'=\sum_xw_x\tau_x,\qquad
 C=E_\mu X^2>0,\qquad H=XX'/C,\qquad q_x=\sigma_x\tau_x.
 \tag{RS1}
\]
Put
\[
 F_x=E_\mu(X\sigma_x),\qquad s_x=F_x^2/C,\qquad
 s_*=\max_xs_x\le1.
 \tag{RS2}
\]
All sources, variances and expectations in these definitions belong to the same original law. In particular \(EH=0\) and \(EH^2=1\).

At each prescribed physical site \(x\), observe a binary symmetric local channel
\[
 K_x(dz\mid q_x)=(1+q_xT_x(z))\,\mu_x(dz),\qquad
 |T_x|\le1,\qquad
 \varepsilon_x=\int T_x^2\,d\mu_x.
 \tag{RS3}
\]
The distribution of \(T_x\) under its balanced reference \(\mu_x\) is symmetric. Local noises are independent conditionally on the complete original spins; each kernel already depends only on \(q_x\), before any source averaging. The schedule is prescribed or consists of independent metadata, conditioned on first. Define \(Y=(Y_x)_x\) and
\[
 {\cal J}(Y)=E\{E(H\mid Y)^2\}.
\]
Equivalently, with \(d(q)=E(H\mid q)\), this is the complete odd posterior energy \(E\{E(d(q)\mid Y)^2\}\). It includes all interactions between observed sites.

**Theorem RS.** In this experiment,
\[
 \boxed{\quad
 {\cal J}(Y)\le
 \min\left\{1,\
       \left(\sum_x\varepsilon_xs_x\right)^2
       +\sum_x\varepsilon_x(1-\varepsilon_x)s_x^2
       \right\}
 \le \min\{1,s_*^2({\cal B}^2+{\cal B})\},
 \qquad {\cal B}=\sum_x\varepsilon_x.
 \quad}
 \tag{RS4}
\]
For a deterministic hard mask \(A\),
\[
 {\cal J}(q_A)\le
 \min\left\{1,\left(\sum_{x\in A}s_x\right)^2\right\}
 \le\min\{1,|A|^2s_*^2\}.
 \tag{RS5}
\]
The weighted form of RS4 is retained even when the unweighted reliability sum is infinite. These assertions extend to the prescribed infinite critical free state, its full nonnegative summable source, grouped repeated observations and complete countable independent records, in the order proved in Section 5.

For a finite observer, the exact original-posterior expression remains
\[
 {\cal J}(Y)=\int_{\{D>0\}}\frac{N(y)^2}{D(y)}\,d\mu_{\rm ref}(y),
 \qquad
 D(y)=E\prod_x(1+q_xT_x(y_x)),\quad
 N(y)=E\!\left[H\prod_x(1+q_xT_x(y_x))\right].
 \tag{RS6}
\]
The proof compares actual conditional projections. It never replaces this denominator by a product-reference numerator norm.

The scalar conditional-response martingale is a close antecedent in P338 CR. P333 EGC6--EGC8 already proves the normalized DSS half-difference and source-reveal gain used below, with its stated GN9/MNP7 ancestry; that coefficient-one pinning mechanism is credited prior work. The channel-to-erasure comparison, including its exact original denominator, is P336 FI. The new composition reveals the two replicas' original spins after erasure and squares the one-replica budget before averaging the mask. It replaces FI22's coarse factor \(3s_*\) by \(s_*^2\). FI's more detailed source-marked FK connection theorem remains a separate bound.

## 2. A pinned one-replica source response

The published Ding--Song--Sun theorem is the primary input. In its finite ferromagnetic graph convention, for every real field \(g\) and nonnegative field increment \(h\),
\[
 \langle\sigma_z\rangle_{g+h}-\langle\sigma_z\rangle_{g-h}
 \le
 \langle\sigma_z\rangle_h-\langle\sigma_z\rangle_{-h}.
 \tag{RS7}
\]
Infinite values implementing pins are allowed by the theorem's stated limiting convention. We use its full boundary-influence statement, Theorem 1.1 of arXiv:2107.09243v3. Its covariance Corollary 1.3 alone, combined with a lower single-site variance, would give an unnecessary graph-dependent factor.

Fix a feasible finite pin history \(\sigma_A=\eta\), and let \(y\notin A\). Remove the pinned vertices from the graph; their incident edges become the real fields
\[
 g_z=\sum_{x\in A}J_{xz}\eta_x
\]
on the remaining graph \(D\). These fields may have either sign. In RS7 on \(D\), choose \(h=\lambda{\bf1}_{\{y\}}\) and let \(\lambda\uparrow\infty\). The left side is the difference between the actual conditional \(+\) and \(-\) pins at \(y\). The right side is \(2G_D^0(z,y)\) by zero-field spin flip and binary conditioning. Finite-state continuity justifies this limit. Thus, including \(z=y\),
\[
 0\le
 \frac{E_\mu(\sigma_z\mid\sigma_A=\eta,\sigma_y=+1)
       -E_\mu(\sigma_z\mid\sigma_A=\eta,\sigma_y=-1)}2
 \le G_D^0(z,y)\le G_\mu(z,y).
 \tag{RS8}
\]
The first inequality is ferromagnetic monotonicity. The final inequality follows by restoring the removed vertices with nonnegative couplings in zero field. Already pinned source contributions are constants and cancel from the difference.

Consequently the half difference of the actual source means satisfies
\[
 0\le a_y(A,\eta):=
 \frac{E_\mu(X\mid\sigma_A=\eta,\sigma_y=+1)
       -E_\mu(X\mid\sigma_A=\eta,\sigma_y=-1)}2
 \le F_y.
 \tag{RS9}
\]
There is no factor involving the probability of the pin history.

Let \(M_A=E_\mu(X\mid\sigma_A)\), and let \(m_y=E_\mu(\sigma_y\mid\sigma_A)\). Exact regression on the next binary spin gives
\[
 M_{A\cup\{y\}}-M_A=a_y(A,\sigma_A)(\sigma_y-m_y),
\]
\[
 E_\mu[(M_{A\cup\{y\}}-M_A)^2\mid\sigma_A]
   =(1-m_y^2)a_y(A,\sigma_A)^2\le F_y^2.
 \tag{RS10}
\]
Finite couplings make both next-pin outcomes feasible. An already observed site contributes zero. Unlike a covariance-only estimate, RS10 first controls the regression coefficient and only then multiplies by the conditional spin variance, which is at most one.

Order any fixed finite mask \(A\) arbitrarily. The source-mean martingale starts at \(EX=0\), and its increments are orthogonal. Summing RS10 proves
\[
 I_A:=\frac{E_\mu\{E_\mu(X\mid\sigma_A)^2\}}C
 \le \min\left\{1,\sum_{x\in A}s_x\right\}.
 \tag{RS11}
\]
This is the entire nonlinear projection onto the raw spin record.

## 3. Two replicas: square before averaging the mask

For a fixed mask \(A\), enlarge the overlap record \(q_A\) to the raw record \((\sigma_A,\tau_A)\). The original replicas are independent, so their conditional distributions given these two separate pin vectors factor exactly. Hence
\[
 E(H\mid\sigma_A,\tau_A)
 =\frac{E_\mu(X\mid\sigma_A)\,E_\mu(X'\mid\tau_A)}C,
\]
\[
 E\{E(H\mid\sigma_A,\tau_A)^2\}=I_A^2.
 \tag{RS12}
\]
Projection onto the smaller \(q_A\) sigma field cannot increase this squared norm. Combining RS11 and RS12 proves RS5.

The square in RS12 is taken for the same deterministic mask before any mask average. This is why a random erasure mask contributes a Bernoulli-variance term in RS4. Replacing \(E_A I_A^2\) by \((E_A I_A)^2\) would be invalid.

The raw reveal is used only to obtain an upper bound. Its spin laws remain the original two independent replicas. No FK partitions, conditioned current sources or auxiliary graph couplings occur.

## 4. Local symmetric channels and independent erasure

For completeness, reproduce the exact scalar comparison used in P336 FI. Let \(B\in\{-1,1\}\), let \(U\in L^2\), and let \(\mathscr F\) be arbitrary side information. An output \(Z\) has balanced symmetric kernel \((1+BT(z))\mu(dz)\), with reliability \(\varepsilon=\int T^2d\mu\), and its noise is independent of \((U,\mathscr F)\) given \(B\). Write
\[
 a=E(U\mid\mathscr F),\quad v=E(B\mid\mathscr F),\quad
 c=E(UB\mid\mathscr F)-av.
\]
For \(|v|<1\), the actual output density is \(1+vT\), and
\[
 E(U\mid\mathscr F,Z)=a+\frac{cT}{1+vT}.
\]
The exact increase in squared conditional mean is
\[
 c^2\int\frac{T^2}{1+vT}\,d\mu
 =c^2\int\frac{T^2}{1-v^2T^2}\,d\mu
 \le\frac{\varepsilon c^2}{1-v^2}.
 \tag{RS13}
\]
The last expression is precisely the gain from independently revealing \(B\) with probability \(\varepsilon\) and otherwise reporting an erasure. If \(|v|=1\), the bit is already known, \(c=0\), and both gains vanish. Conditional Cauchy--Schwarz proves integrability at these endpoints.

Replace the physical channels one at a time, with \(U=H\) and all other current records as side information. The latent spin law remains fixed. Because each original local noise is independent given its own q-bit, the conditional hypothesis of RS13 holds throughout this prescribed-channel replacement. Therefore, for independent Bernoulli variables \(\xi_x\) of means \(\varepsilon_x\),
\[
 {\cal J}(Y)\le E_A{\cal J}(q_A),\qquad A=\{x:\xi_x=1\}.
 \tag{RS14}
\]
The success and failure flags are included; they are independent of the spins. This is a squared-prediction comparison, not a claim of Blackwell ordering at reliability \(\varepsilon_x\).

Use RS5 and compute the exact independent Bernoulli second moment:
\[
 E_A\left(\sum_{x\in A}s_x\right)^2
 =\left(\sum_x\varepsilon_xs_x\right)^2
  +\sum_x\varepsilon_x(1-\varepsilon_x)s_x^2.
 \tag{RS15}
\]
This proves RS4, with the separate cap \(EH^2=1\). No assumption on the smallness of the individual channel strengths is needed.

A useful exact check is one physical site \(x\). Since \(Eq_x=0\) and \(E(Hq_x)=s_x\), its actual posterior is \(E(H\mid Y_x)=s_xT_x(Y_x)\), and
\[
 {\cal J}(Y_x)=\varepsilon_xs_x^2.
 \tag{RS16}
\]
RS4's weighted right side is exactly the same number. This verifies its normalization and the universal coefficient one at this boundary. It does not establish a sharp many-site or critical sampling threshold.

## 5. Repeated sites, infinite free volume and complete countable records

For finite repeated copies at one physical site, first form the complete local record. It is again a binary symmetric experiment for the single latent bit \(q_x\): its balanced reference is the average of its two product output laws, and its statistic \(T_x\) is their normalized difference. Use the actual grouped reliability in RS3.

Alternatively, apply RS13 to each conditionally independent copy with individual reliability \(e_i\). At site \(x\), at least one independent reveal occurs with probability
\[
 p_x=1-\prod_{i:x_i=x}(1-e_i).
 \tag{RS17}
\]
The union masks are independent across distinct physical sites. The detailed copy flags, conditional on their union, carry no further spin information. Thus RS4 holds with \(\varepsilon_x=p_x\). Applying the same scalar comparison with balanced target \(q_x\) also proves that the actual grouped reliability is at most \(p_x\). The right side of RS15 is monotone in each \(\varepsilon_x\), as seen from its expansion
\[
 \sum_x\varepsilon_xs_x^2
 +2\sum_{x<y}\varepsilon_x\varepsilon_ys_xs_y.
\]
Using this upper reliability is therefore legitimate. Grouping a physical quotient record is not identified with pooling its unreduced Gaussian spin observations.

The infinite-state passage is explicit. First fix a finite source support and a finite physical mask. Exhaust \(\mathbb Z^3\) by finite free boxes at \(\beta_c\). Every fixed finite pin atom has strictly positive limiting probability by finite energy. Conditional means and their differences therefore pass as finite ratios of convergent spin moments. The finite remaining-graph bound RS8 is dominated by the prescribed limiting free covariance. The finitely supported source bound RS9 and the full projection identities RS11--RS12 pass. This uses no uniqueness assumption beyond the specified free-box state.

Next, at each fixed real scale, let \(w\in\ell^1_+\) be the complete source and truncate only that source. If its tail mass is \(\eta_K\), then \(|X-X_K|\le\eta_K\) pointwise, \(C_K\to C>0\), and \(X_KX'_K/C_K\to XX'/C\) uniformly. Conditional projections converge in \(L^2\). Also \(F_{K,x}\to F_x\) for every fixed observed site, so all finite-mask bounds pass with the original full \(C\). This restoration precedes the large-scale limit.

For finitely many general local outputs, their joint actual law is a finite mixture over the hard q-bit atoms. RS13--RS14 continue to hold directly in the limiting original spin law. Thus the full-source finite-record theorem does not require an exchange of a singular posterior ratio with a volume limit.

Finally exhaust a countable prescribed observer by finite records. At a fixed source scale the target \(H\) is bounded, and the conditional expectations form an \(L^2\) martingale. Their squared norms increase to \({\cal J}(Y)\). The nonnegative sums in RS15 converge monotonically; an infinite right side is replaced by the cap one. For countably many copies at a fixed site, grouped reliabilities increase by the same bounded-martingale argument and the union probabilities increase while the products of failure probabilities decrease. This proves the complete countable assertion without a trace or inverse-density hypothesis.

If the schedule contains independent random metadata, condition on that metadata before applying these formulas and then average their actual right sides. A random squared budget cannot be replaced by the square of its mean. Spin-adaptive cross-site schedules do not satisfy the prescribed-channel replacement used here and are outside RS4's balanced-reliability theorem. The next section proves a separate adaptive statement using intrinsic total-variation costs. No estimate for an adaptive NS current transcript follows.

## 6. Adaptive channels: a separate total-variation erasure budget

There is a stronger adaptive statement with a different channel cost. Let an algorithm, using an independent seed and its previous outputs, predictably choose a site \(y_k\), a binary-input Markov kernel \(K_k(\cdot\mid q_{y_k})\), or a stop. The kernel may change with that history. Its additional noise has no access to the spins beyond this selected bit. Retain a standard Borel complete record and pad after stopping. Define the predictable intrinsic total-variation cost
\[
 \theta_k=\|K_k(\cdot\mid+1)-K_k(\cdot\mid-1)\|_{\rm TV}\in[0,1],
 \qquad
 \alpha_k=\theta_k s_{y_k},\qquad
 \beta_k=\theta_k(1-\theta_k)s_{y_k}^2,
 \tag{RA1}
\]
with zero costs after stopping. Total variation is supremum over events. In a balanced symmetric kernel,
\[
 e_k:=\int T_k^2d\mu_k
 \le \theta_k=\int|T_k|d\mu_k\le\sqrt{e_k}.
 \tag{RA2}
\]
The earlier prescribed theorem uses \(e_k\); the present adaptive theorem uses \(\theta_k\). They are not interchangeable.

**Theorem RA.** If deterministic finite constants \(a,d\ge0\) satisfy
\[
 \sum_k\alpha_k\le a,\qquad \sum_k\beta_k\le d
 \quad\hbox{almost surely under the original record law},
 \tag{RA3}
\]
then the complete actual posterior satisfies
\[
 \boxed{\qquad {\cal J}(Y)\le\min\{1,a^2+d\}.\qquad}
 \tag{RA4}
\]
No expected lifetime is required. In particular, a hard adaptive overlap record with pathwise \(\sum_ks_{y_k}\le a\) has \({\cal J}\le a^2\). At most \(N\) hard queries give \({\cal J}\le N^2s_*^2\), even with adaptive locations and stopping. A pathwise total-variation budget \(\sum_k\theta_k\le\mathcal T\) gives \({\cal J}\le s_*^2(\mathcal T^2+\mathcal T)\). No corresponding adaptive assertion is made from a balanced \(L^2\) reliability budget alone.

**Actual channel enlargement.** At a fixed predictable history, let \(K_+,K_-\) be the two next-output laws and let \(M=K_+\wedge K_-\) be their common part, formed using their densities with respect to \(K_++K_-\). Its mass is \(1-\theta\). Thus
\[
 K_b=(1-\theta)K_{\rm common}+\theta K_{{\rm residual},b},
 \qquad b\in\{-1,1\}.
 \tag{RA5}
\]
The zero-mass cases omit the unused kernel. This represents the actual next output by an independent Bernoulli opening of probability \(\theta\): if it closes, sample the common output; if it opens, learn the selected bit and sample its residual output. Standard Borel kernels admit measurable versions of this decomposition, so the construction is consistent for the predictable algorithm.

Enlarge an opening by revealing both raw spins \((\sigma_y,\tau_y)\). Run the original policy using only its original simulated outputs; it is not allowed to use the additional raw values to change that policy. The marginal output law remains exactly the stated original adaptive experiment.

Conditional factorization is verified inductively. Initially the two replicas are independent original laws. Conditional on an enhanced finite history they are their separately pinned original laws: a predictable selection or coin adds no unobserved-spin information; a closing output is independent of the selected bit; an opening pins the two raw spins separately; its residual output depends only on those now-known values. Thus every step preserves this conditional product structure. This argument also covers continuously distributed outputs, without treating a zero-probability output value as a finite atom.

Write
\[
 u_k=E(X/\sqrt C\mid\mathscr E_k),\qquad
 v_k=E(X'/\sqrt C\mid\mathscr E_k),
 \qquad E(H\mid\mathscr E_k)=u_kv_k,
 \tag{RA6}
\]
where \(\mathscr E_k\) is the enhanced filtration. On an opening at a fresh site, the two raw-spin mean increments are conditionally independent and centered. Let their conditional variances be \(d_1,d_2\). RS9--RS10 give \(0\le d_i\le s_{y_k}\). Repeated raw pins have zero increment. Consequently, writing \(S=u_{k-1}^2+v_{k-1}^2\),
\[
 E[u_k^2+v_k^2\mid\mathscr E_{k-1}]
   =S+\theta_k(d_1+d_2)\le S+2\alpha_k,
\]
\[
 E[u_k^2v_k^2\mid\mathscr E_{k-1}]
 =u_{k-1}^2v_{k-1}^2+
   \theta_k(d_1v_{k-1}^2+d_2u_{k-1}^2+d_1d_2)
 \le u_{k-1}^2v_{k-1}^2+\alpha_kS+\theta_ks_{y_k}^2.
 \tag{RA7}
\]
The same Bernoulli coin opens both replicas, which is why the last term has \(\theta_k\), rather than \(\theta_k^2\).

Set the nonnegative remaining budgets
\[
 r_k=a-\sum_{j\le k}\alpha_j,\qquad
 t_k=d-\sum_{j\le k}\beta_j.
\]
The original-record budget event has probability one also in the enlargement, since its marginal is unchanged. The process
\[
 \Phi_k=u_k^2v_k^2+r_k(u_k^2+v_k^2)+r_k^2+t_k
 \tag{RA8}
\]
is a nonnegative supermartingale. Indeed \(r'=r-\alpha\ge0\) and \(t'=t-\beta\) are predictable for the next step. Substituting RA7, its conditional drift is at most
\[
 \alpha S+\theta s^2-\alpha S+2(r-\alpha)\alpha
       -2r\alpha+\alpha^2-\beta
 =\theta s^2-\alpha^2-\beta=0.
\]
Initially \(u_0=v_0=0\), so \(E\Phi_0=a^2+d\). In particular \(E u_k^2v_k^2\le a^2+d\) at every finite prefix.

For a full nonnegative summable source, each fixed-scale target is bounded. Conditional expectations of \(H\) along the enhanced filtration converge in \(L^2\) to its complete enhanced posterior. Dropping the other nonnegative terms of \(\Phi_k\) and passing these squared norms proves the same bound for the full record. Projection back to the original record proves RA4. Finite pin identities in the infinite free state have already been justified in Section 5; countably many queries add only this martingale passage. A bound on the mean of an unbounded random budget cannot replace RA3. Independent metadata can be conditioned on first, in which case the final bound is the expectation of its conditional \(a^2+d\).

RA does not identify any NS current exploration with such a q-only kernel. It also does not extend FI's balanced-reliability erasure replacement through arbitrary future adaptive outputs. Its separate total-variation enlargement is an actual channel simulation, which is the additional ingredient needed for the conditional-product proof.

## 7. Critical Gaussian source: a stronger vanishing-information regime

Return to the specified infinite critical free state. For every real \(R\ge1\), put
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad C_R=EX_R^2,\quad W_R=\sum_xw_R(x),
\]
\[
 b_R=W_R^2/C_R,\quad
 \lambda_R=E(X_R\sigma_0),\quad
 a_R=C_R/(\lambda_RW_R).
 \tag{RS18}
\]
Here \(b_R\) is a deterministic query scale, not the reliability budget \({\cal B}_R\). The Gaussian envelope proved in P336 WS and reproduced in LC12 gives
\[
 F_R(x)\le\lambda_R,\qquad
 \lambda_RW_{R/\sqrt2}\le C_R\le\lambda_RW_R,\qquad
 0<\vartheta_0\le a_R\le1,
\]
\[
 s_{*,R}=\lambda_R^2/C_R=\frac1{a_R^2b_R},
 \qquad b_R\longrightarrow\infty.
 \tag{RS19}
\]
For clarity, the maximum uses the positive spectral measure of the original covariance and the nonnegative Fourier series of the sampled Gaussian. The lower envelope follows from
\(F_R(x)=w_R(x)\sum_yG(y)w_R(y)\cosh(x\cdot y/R^2)\ge w_R(x)\lambda_R\).
The Gaussian mass ratio is uniformly positive. The retained all-real-scale infrared estimate \(C_R=O(R^5)\), together with \(W_R\asymp R^3\), proves \(b_R\to\infty\). No power law for \(C_R\) is assumed.

RS4 now yields
\[
 \boxed{\quad
 {\cal J}_R(Y_R)\le
 \min\left\{1,\frac{{\cal B}_R^2+{\cal B}_R}{a_R^4b_R^2}\right\}.
 \quad}
 \tag{RS20}
\]
In particular \({\cal B}_R=o(b_R)\) implies vanishing complete odd information. For a deterministic hard mask of size \(N_R\), replace the numerator by \(N_R^2\). Since \(s_{*,R}=O(R^{-1})\), the coarser explicit bound is \(O(R^{-2}({\cal B}_R^2+{\cal B}_R))\); hence \({\cal B}_R=o(R)\) is an exponent-free sufficient regime. The sharper intrinsic scale in RS20 retains the actual source variance.

This strengthens FI22's occupation-budget corollary. It does not imply that every observation above this scale is informative, that the exponent in a worst-case many-site inequality is sharp, or that this bound dominates FI's full marked-connection geometry or SOA's operator-sensitive alternatives.

## 8. Relative capture and every variance-retaining finite domain

Define the original diagnostic and actual critical magnetic modulus
\[
 \delta_R=\frac{3C_R^2-EX_R^4}{2C_R^2},\qquad
 m_R=m_c(W_R/C_R)\longrightarrow0,
 \tag{RS21}
\]
where \(m_c(h)\) is the homogeneous critical plus-state magnetization in dimensionless field. P336 MR and LC prove, for all sufficiently large real \(R\),
\[
 \delta_R b_R\ge\frac3{4m_R^2}.
 \tag{RS22}
\]
This is an adopted quantitative physical result, with its complete immediate proofs read. Its derivation uses the finite positive-real-source Lee--Yang product, Jensen's all-amplitude response
\(M_X(h)\ge Ch/(1+\delta Ch^2/3)\), homogeneous-field domination, and the field \(h=2m_RW_R/C\). The fixed-scale finite-free-box passage restores the full summable source before \(R\to\infty\). Critical magnetic continuity is the published Aizenman--Duminil-Copin--Sidoravicius input. No magnetic modulus rate is known here.

Combining RS20 and RS22 gives
\[
 \boxed{\quad
 \frac{{\cal J}_R(Y_R)}{\delta_R}
 \le\frac{4m_R^2}{3a_R^4b_R}
       ({\cal B}_R^2+{\cal B}_R).
 \quad}
 \tag{RS23}
\]
Thus \({\cal B}_R=o(\sqrt{b_R}/m_R)\) captures a vanishing fraction of the physical deficit. Conversely fixed fractional capture \({\cal J}_R\ge\alpha\delta_R\), \(\alpha>0\), requires
\[
 {\cal B}_R\ge
 \frac{\sqrt{1+3\alpha a_R^4b_R/m_R^2}-1}{2}.
 \tag{RS24}
\]
For a hard mask,
\(N_R\ge\sqrt{3\alpha}\,a_R^2\sqrt{b_R}/(2m_R)\).
The exact bound before inserting magnetic continuity is
\({\cal B}_R^2+{\cal B}_R\ge\alpha\delta_Ra_R^4b_R^2\).
These are necessary costs, not protocols attaining them.

Now let \(S\) be any finite free induced domain and retain its own Gaussian-source variance \(C_S\), response \(F_S\), diagnostic \(\delta_S\), and actual two-replica observation law. Fix \(0<\eta<1\) and suppose \(r_S=C_S/C_R\ge\eta\). For all sufficiently large \(R\), LC10 and ordinary comparison give
\[
 \delta_S\ge\frac{3C_S}{4m_R^2W_R^2},
 \qquad s_{*,S}\le\frac{\lambda_R^2}{C_S}
              =\frac1{r_Sa_R^2b_R}.
 \tag{RS25}
\]
Therefore the same proof gives the uniform relative budget
\[
 \boxed{\quad
 \frac{{\cal J}_S(Y)}{\delta_S}
 \le\frac{4m_R^2}{3r_S^3a_R^4b_R}
       ({\cal B}_S^2+{\cal B}_S).
 \quad}
 \tag{RS26}
\]
The cube of \(r_S\) comes from two response factors and one inverse deficit. It cannot be replaced by the square in LC's earlier, weaker estimate.

For the actual six-face domain \(S_n\) made from one vacuum current in P336 SD/MR, the adopted retention probability is
\[
 {\bf P}^{\varnothing}(r_{S_n}<\eta)
 \le \frac{K R}{(1-\eta)n},\qquad n\ge8R.
 \tag{RS27}
\]
The full domain definition and this law are retained from MR2--MR4: it is the intersection of the six reflected-plane avoidance sets of that one current. Conditional on a realized domain, choose its ordinary free spin experiment and independent prescribed channel noises. No spin outcome feeds back into the domain law.

If the reliability budget is at most \(\mathcal B_R^{\max}\) on every retaining domain, RS26 implies
\[
 {\bf P}^{\varnothing}\left(
 \frac{{\cal J}_{S_n}(Y)}{\delta_{S_n}}>
 \frac{4m_R^2[(\mathcal B_R^{\max})^2+\mathcal B_R^{\max}]}
      {3\eta^3\vartheta_0^4b_R}\right)
 \le \frac{K R}{(1-\eta)n}.
 \tag{RS28}
\]
Assign ratio zero on the empty domain. Nonempty finite-domain deficits are positive by the finite Lee--Yang product. The quantity \({\cal J}_S\) is an averaged energy for that domain, not a realized posterior-square sample. The current loss pays only the probability of nonretention; it is not divided by a vanishing deficit.

Thus \(n(R)/R\to\infty\) and \(\mathcal B_R^{\max}=o(\sqrt{b_R}/m_R)\) give relative capture tending to zero in the actual vacuum-current probability. This is a family of conditional free-spin experiments, with each actual \(C_S\). It is not an NS source-current posterior or the Binder diagnostic of a mixture over domains.

## 9. What this does and does not pay

The proof provides a stronger upper ceiling on the complete actual odd energy in a legal local overlap experiment. It closes the denominator issue for this budget by two precise enlargements: independent erasure, then raw-spin reveal. Its one-replica input is a source-response inequality under arbitrary mixed pin histories, not a Gaussian assertion about the overlap posterior.

For any proposed certificate of the form
\[
 \Delta_Y={\cal J}(Y)-\operatorname{Var}\{E(X^2/C\mid Y)\},
\]
one always has \((\Delta_Y)_+\le{\cal J}(Y)\). The same necessary costs therefore apply to a claim \(\Delta_Y\ge\alpha\delta\). No new positivity theorem for that certificate is asserted.

The CED/FQD original NS current record has a different conditional law and source weighting. Its late likelihood drawdown is not an RS3 q-only kernel. A transfer would require an explicit joint construction and source-preserving conditional identification; this manuscript supplies neither. Revealing FK or current data can add information not bounded below by the actual spin projection.

The adaptive theorem has the same critical and relative consequences after replacing the prescribed reliability budget by its pathwise intrinsic total-variation budget. For hard adaptive records the sharper square without a diagonal mask term applies. A soft adaptive balanced-reliability cost is not supplied by that substitution.

A fixed positive Binder floor remains unproved. So do a fixed exponent and amplitude, the whole-real-mesh scaling limit and all required mixed moments, and the complete OS/Möbius conclusion. RS23 is still meaningful if \(\delta_R\to0\); it restricts which local-overlap records could capture even a fixed fraction of that diminishing physical deficit.

## 10. Actual sources and formation

All repository sources below were fetched from the immutable actual checkpoint 2b63a3ed6ada2947a7ee7d42574695effad34a52. Immediate main proofs were read completely; whole-body hashes authenticate text identity and are not additional mathematical reviews.

| Source | Actual blob | UTF-8 bytes / LF | Read and adopted scope |
|---|---|---:|---|
| P333 [EGC](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/actual-erasure-gaussian-energy-and-native-comparison.md) | 1c580900428b088547a732aa80c187d01fb04509 | 21,011 / 295 | Complete late read; normalized DSS half-difference and reveal gain antecedent; GN/MNP ancestry credited but not newly fully read here |
| P338 [CR](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/capacity-record-batch-08.md) | eac5731fcb202449c40567d92f5c63c61cf6dfb1 | 29,349 / 688 | Complete; actual pin passage and one-replica source-mean martingale antecedent |
| P336 [FI](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-posterior-fk-incidence.md) | e7cf375ba75829283b56751de12981ef8940a61a | 32,928 / 482 | Complete; exact scalar erasure comparison, original q-only channels, copies and countable scope |
| P336 [MR](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-spatial-magnetic-response.md) | 656b67288e43c8fc86d6941276f735e669c8e25b | 24,531 / 398 | Complete; real Gaussian source, actual domain, finite Lee--Yang and magnetic-response input |
| P336 [LC](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-relative-deficit-capture.md) | 6ab7dd5a4b84df8275e6c5e7d1bee2a661c3b7f6 | 24,714 / 398 | Complete; explicit modulus, Gaussian envelope and domain-uniform relative bound |
| P336 [LC review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch15-relative-deficit-capture-review.md) | 7e994e300933639d36f3e24ab14146bbbbc5c3b8 | 35,023 / 362 | Complete; immediate source and quantifier boundaries |

The coefficient-one pin normalization already appears in EGC6--EGC8 and its credited GN/MNP ancestry. Its primary justification is the actually read DSS Theorem 1.1:
J. Ding, J. Song and R. Sun, [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), model (1.1), Theorem 1.1, Corollary 1.3, the boundary-field paragraph and Remark 1.4, and the complete Section 3 deduction of Corollary 1.3. The complete two-parameter induction proving Theorem 1.1 was not newly audited; the theorem is credited published primary input. Its subcritical strong-mixing conclusion is not used at \(\beta_c\).

For magnetic continuity, the [Aizenman--Duminil-Copin--Sidoravicius author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf), dated 20 February 2014, was opened at its introduction, field convention and decreasing-field limit, Theorem 1.2 and the nearest-neighbor reflection-positive applications in Corollaries 1.4--1.5. Read scope was displayed lines 0--450, not the complete 33-page paper. This supplies no modulus rate. The field in that paper is multiplied by \(\beta\); its \(h\) is the present dimensionless field divided by \(\beta_c\).

P336 SF and P339 CCR were also read completely for route comparison. Their physical coupling and pinned-curvature/cyclic-core results do not identify the NS source-current law with this observation law and are not premises of RS4. The sampled-scalar cumulant theorem developed in parallel in this branch uses another actual observation law and is preserved separately.

The branch first considered FI's FK-partition enhancement, then combined FI's erasure step with CR's original-spin pinning martingale. Root independently checked the composition and the full-DSS constant-one reconstruction, and supplied the adaptive remaining-budget supermartingale. The branch checked the adaptive conditional product law and separated the required total-variation cost from FI's balanced reliability. Both are authors; their correspondence is not counted as independent review. The earlier prescribed-only author freeze is preserved as an uncreated draft; the present complete author enhancement also incorporates the later full EGC source read and credit. No mathematical program, enumeration, symbolic test or simulation was run. Code was used only for source retrieval and complete text identities. A separate reviewer must assess this entire frozen manuscript before it is a batch premise. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 1da2951eeccd5978df3821f4ba189b7665de24ab and fully read back at 2026-10-09 08:11:04 UTC. Its separately actual complete raw-review prefix is ca67489dc768378451bc51ec4d384b06fcf6bb5d, 36017 B /309 literal LF, SHA-256 69119d55c4d7a1774a166510b2093c96088025d80e8f862c2d2ac1279a287401, read back at 2026-10-09 08:21:37 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
