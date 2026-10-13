# Biased-color fusion and original moment transfer

Ising 3.3.3. Lacia, 2026-10-13. Status: author derivation with exact finite checks and an author-side audit; no new independent review. The original fixed-power, full-mesh non-Gaussian conformal-limit problem remains open. Source references [S1] through [S7] are pinned in the companion intake. Historical source review labels are not new verification of this manuscript.

## 1. Result and unchanged experiment

Retain the actual critical free zero-field nearest-neighbor Ising model, the complete current/physical-kernel construction of [S1,S2,S5], and the full Gaussian source at every real radius where the original selector is defined:

\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad
 V_R=\langle M_{w_R}^2\rangle,\quad
 \lambda_R=\sum_z w_R(z)G(0,z),\quad
 \pi_R(a,b)=w_R(a)w_R(b)G(a,b)/V_R,\quad
 p=\tanh^2\beta_c\in(0,1).
 \tag{BC1}
\]

The law \(P_R\) draws two independent ordered pairs \((a,b),(x,y)\) from \(\pi_R\), then currents with sources \((a\triangle b,\varnothing)\). All repeated labels remain. Ordinary completion, full queried integer record, pool \(E\) including queried-zero endpoints, and the physical kernel are unchanged. Put \(X_R=W_E/\lambda_R\). Use the actual RPF whole-chi or minimum-hit density, or its stated additional parity-measurable mask, with \(0\le j_R\le B<\infty\) for one fixed B. The sigma-field is exactly RPF's \(\mathscr H_{\rm par}\), not the richer completed integer field.

The original full-pool coefficient and its credited root comparison are

\[
 \mathcal J_R(j)=E_{P_R}\frac{j_R E_N[M_w^1M_w^2M_{w1_E}^1M_{w1_E}^2]}
                                    {\lambda_R V_R W_E},\qquad
 \mathcal J_R(j)\ge p^2 E_{P_R}[j_RX_R r_K(N)].
 \tag{BC2}
\]

The second inequality is RPF7-9 [S1], with its actual padding fee. This manuscript does not extend it to arbitrary integer-sensitive selectors, arbitrary \(j\le\xi\), altered source laws or a fresh observer. No mask is newly defined at an excluded zero-deficit input.

Below a latent finite color function \(h_R\), its absolute amplitude \(A_R=E_q|h_R|\), and its full conditional second moment give the new bounds

\[
 \mathcal J_R(j)\ge p^2 E[j_RX_R B_R^{\rm col}]
       \ge p^3 E[j_RX_R A_R],\qquad
 \mathcal J_R(j)\ge \frac{p^3}{\sqrt{C_4}}\,T_R^{3/2},
 \tag{BC3}
\]

where, for B>0,

\[
 T_R=E[j_RX_R E_qh_R^2],\qquad
 C_4=\frac{2\sqrt2 B}{p}\sqrt{9!}.
 \tag{BC4}
\]

The fourth-moment cost in BC4 is paid by the original law in Section 6, not an additional uniform-moment hypothesis. A scale-uniform positive lower bound for the actual \(T_R\) is still missing. BC3 is a sufficient root route, not an upper bound or necessary characterization of the entire \(\mathcal J_R\).

## 2. Conditioning and the entire color function

Condition on \(\mathscr G=\mathscr H_{\rm par}\vee\sigma(m_1,m_2)\), where \(m_1,m_2\) are the two actual residual integer currents on the queried-edge complement. SP2-5 and RPF3 [S1,S3] supply their true double-vacuum law at ordinary completion. The genuine queried double-even union-positivity bits are independent Bernoulli(p), independent of these residual currents. Both residual sources need not have been empty at earlier prefixes.

Use exactly FLR Section 5 [S2]. Analytically zero both counts on queried double-even edges, keep all other actual counts, and call the resulting support \(N_0\). This does not sample a new current law. Its component \(K_0\) contains the connected queried odd core. Let \(C=\{0,1,\ldots,n\}\) comprise \(K_0\) and the distinct other \(N_0\)-components touched by queried double-even edges from that core. It is finite. For each i>0 there are \(m_i\ge1\) such edges; their groups are disjoint. The final actual root fuses exactly the components in

\[
 S=\{0\}\cup\{i:Z_i=1\},\qquad
 (Z_i)_{i>0}\text{ independent},\quad
 s_i=P(Z_i=1\mid\mathscr G)=1-(1-p)^{m_i}\ge p,\quad s_0=1.
 \tag{BC5}
\]

This is the conditional law of originally sampled counts. Internal queried edges cause no additional component. The weights j and X are fixed under this conditioning.

For any specified raw support, the original kernel gives independent fair raw-component colors q and augmentation coins \(\eta=1-e^{-2\beta_c}\) on equal-color original edges. For its augmented components D put

\[
 b_N(q,\zeta)=\sum_D q_D W_D^2,\qquad
 \rho_N(q,\zeta)=V_R^{-1}\sum_D W_D^2,\qquad
 h(q_C)=E_{q_{C^c},\zeta}[b_{N_0}/V_R\mid q_C].
 \tag{BC6}
\]

Zero-source components and isolated vertices are included. The first-spin signs have already been integrated. As in FLR2-5, \(b_N\) is odd under global color reversal and increasing in each raw color at fixed coins. Indeed each ordered source pair contributes its nonnegative weight times the difference between plus-induced and minus-induced connectivity. Flipping minus to plus enlarges the first graph and shrinks the second. Thus h is odd and increasing. Nonnegative source coefficients are essential.

Define a product measure on the *analytic* coordinates \(q_C\), with coordinate means s from BC5, and set

\[
 B_R^{\rm col}=E_s h,\qquad A_R=E_0|h|,\qquad
 M_{k,R}=E_0|h|^k.
 \tag{BC7}
\]

Here \(E_0\) denotes fair colors. These quantities depend on \(\mathscr G\); they are generally not observer-measurable. Their introduction changes neither the physical law nor the observer.

## 3. Genuine padding yields biased colors

Fix one actual padding realization and its included collection S. In the new fused kernel condition its root color to be plus. The outside fair-color law then equals the old law conditioned on \(q_i=+1\) for all i in S. Keep all original augmentation coins. Forcing the padding edges joins only plus augmented components; each merger changes b by nonnegative source cross-mass terms. Therefore

\[
 r_K(N_{\rm pad})
 =E[b_{N_{\rm pad}}/V_R\mid q_K=+1]
 \ge E_0[h\mid q_i=+1\ (i\in S)].
 \tag{BC8}
\]

The equality uses oddness in the new kernel. Conditioning probabilities of the old and new spaces are not identified.

Now average the actual independent Z's. An included old color is fixed plus; an excluded one is fair. The resulting coordinates are independent with means s_i, including the surely included base root. Hence

\[
 E[r_K(N_{\rm pad})\mid\mathscr G]\ge B_R^{\rm col}.
 \tag{BC9}
\]

Multiplication by the unchanged jX, original expectation, and BC2 prove the first inequality of BC3. No division by selected mass, equal-color-event probability or source correlation is made.

## 4. A dimension-free odd-monotone bias inequality

For every bounded odd increasing function f on a finite fair sign cube and every \(0\le\theta\le1\),

\[
 E_\theta f\ge\theta E_0|f|.
 \tag{BC10}
\]

The coordinates under \(E_\theta\) have mean theta. The coefficient theta is sharp for a positive multiple of one coordinate. This is a consequence of classical biased edge isoperimetry; [S7] records the background attribution. A proof is included to fix all constants and directions.

Write \(\mu_r\) for Bernoulli(r) measure on the 0/1 cube. For an increasing event A, let \(a(r)=\mu_r(A)\). Finite-product entropy tensorization applied to \(1_A\) gives

\[
 -a(r)\log a(r)\le-r\log r\,a'(r),\qquad 0<r<1.
 \tag{BC11}
\]

For each pivotal coordinate fiber the conditional entropy is \(-r\log r\); nonpivotal fibers contribute zero. Differentiating the finite product probability gives \(a'(r)\) as the sum of pivotal probabilities. To see tensorization without an extra theorem, use the two-factor entropy identity and convexity of \(\operatorname{Ent}_\mu F\) in nonnegative F, then induct. For positive F that convexity follows from the Hessian quadratic form
\(\sum_i\mu_i u_i^2/F_i-(\sum_i\mu_i u_i)^2/(\sum_i\mu_i F_i)\ge0\), by Cauchy. Approximation handles zeros.

For a nonempty proper event, integration of BC11 yields

\[
 a(r)\ge a(1/2)^{\log r/\log(1/2)}\ (r\ge1/2),\qquad
 a(r)\le a(1/2)^{\log r/\log(1/2)}\ (r\le1/2).
 \tag{BC12}
\]

Specifically, \(d\log(-\log a)/dr\le d\log(-\log r)/dr\); reversing the integration endpoints reverses the bound. Empty and full events follow separately.

For t>=0 the event \(A_t=\{f>t\}\) is increasing, and oddness gives \(a_t=\mu_{1/2}(A_t)\le1/2\) and \(2a_t=\mu_{1/2}(|f|>t)\). Put \(r_\pm=(1\pm\theta)/2\), \(\alpha=\log r_+/\log(1/2)<1\), \(\gamma=\log r_-/\log(1/2)>1\). For 0<theta<1 and 0<a<=1/2,

\[
 \mu_{r_+}(A_t)-\mu_{r_-}(A_t)
 \ge a_t^\alpha-a_t^\gamma\ge2\theta a_t.
 \tag{BC13}
\]

The last inequality follows because \(a^{\alpha-1}-a^{\gamma-1}\) decreases in a and equals \(2\theta\) at 1/2. Layer-cake integration proves BC10: global reversal identifies the negative tail under \(\mu_{r_+}\) with the positive tail under \(\mu_{r_-}\). At theta=0 the mean is zero; at theta=1 the all-plus maximum dominates \(|f|\).

Since every s_i>=p, monotone product coupling and BC10 give \(B_R^{\rm col}\ge E_p h\ge p A_R\). This proves the second inequality of BC3, independent of the number of queried components.

## 5. Relation to FLR and the complete odd expansion

Let \(\widehat h(D)=E_0[h\prod_{i\in D}q_i]\). All even-cardinality coefficients, including the constant, vanish. They are not assumed positive at odd degrees above one. The anisotropic noise operator \(T_s\) multiplies each coefficient by \(\prod_{i\in D}s_i\). It preserves oddness and monotonicity because \(s_i\ge0\), and its all-plus maximum is \(B_R^{\rm col}\). Parseval consequently gives

\[
 B_R^{\rm col}\ge\|T_s h\|_2
 =\left(\sum_{D\subseteq C,\ |D|\ {m odd}}
       \widehat h(D)^2\prod_{i\in D}s_i^2\right)^{1/2}
 \ge p\left(\sum_{i\in C}r_i(N_0)^2\right)^{1/2}=p Q_R.
 \tag{BC14}
\]

Thus BC9 recovers FLR's genuine p fee and retains every odd degree. More strongly, \(B_R^{\rm col}\ge p\max\{A_R,Q_R\}\); neither A nor Q is assumed to dominate the other. A vanishing Q alone cannot discard the nonlinear contribution. These are still lower certificates for the root route, not upper estimates for the full pool response.

## 6. Transferring every fixed moment to the original physical field

There is also a useful upper control, requiring no unlikely all-padding-positive event:

\[
 M_{k,R}\le 2E_{\overline P_R}[\rho_N^k\mid\mathscr G],\qquad k\ge1.
 \tag{BC15}
\]

To prove it, fix the actual included S as in Section 3. The final \(\rho_N\) is unchanged by global color reversal. Its expectation conditional on the fused root being plus therefore equals its unconditioned expectation. On that conditional coupling, \(b_{N_{\rm pad}}\ge b_{N_0}\), so

\[
 E[\rho_N^k\mid S,\mathscr G]
 \ge E[(b_{N_0}/V_R)_+^k\mid q_S=+1,\mathscr G]
 \ge E_0[(h)_+^k\mid q_S=+1].
 \tag{BC16}
\]

The last step is conditional Jensen for the convex function \(u\mapsto u_+^k\), integrating the old outside colors and the unchanged coins. Padding arrangements with the same S have the same support partition and physical kernel. Average the real independent padding: the last expression becomes \(E_s(h)_+^k\). It is at least its fair-color expectation, since \((h)_+^k\) is increasing and every s_i>=0. Oddness makes that fair expectation exactly \(M_{k,R}/2\). This proves BC15. No monotonicity of \(E_N M_w^2\) under arbitrary raw mergers has been asserted.

For clarity the two *old* original-law budgets used next are

\[
 E_{P_R}X_R^2\le2/p^2,\qquad
 E_{\overline P_R}\rho_N^m
 =E_{\mathcal B_R}\rho^{m+1}\le(m+1)!,\quad m\in\mathbb N.
 \tag{BC17}
\]

The first is the original Gaussian pool estimate reconstructed in RPF Section 5 [S1]. The second is the exact output marginal and factorial bound WPV12-14 [S4], with its critical/full-source passage, and CFK F7-11 [S5]. It is not a density formula for full integer records. WPV's factorial constant follows by conditional Jensen applied to \((M_1^2+M_2^2)/(2V)\), independence of the two original base replicas, and nonnegative-source Wick moment domination:
\(2^{-m}\sum_{r=0}^m\binom mr(2r-1)!!(2m-2r-1)!!=m!\).

Multiply BC15 by jX, then use \(j\le B\) *before* the unselected marginal in BC17. Cauchy in the unchanged joint law proves for every integer k>=1

\[
 E[j_RX_R M_{k,R}]
 \le 2B E_{\overline P_R}[X_R\rho_N^k]
 \le \frac{2\sqrt2B}{p}\sqrt{(2k+1)!}=:C_k.
 \tag{BC18}
\]

No independence of pool and field, target summation of j, likelihood-square moment, growing corridor parameter, or new selected normalization is used. The constants are uniform over the real radii of the stated selector domain. They depend on the fixed B and the original fixed p.

In the finite measure \(d\nu=j_RX_R\,dP_R\,d\mu_0(q_C)\), put \(U_R=\int h^4d\nu\le C_4\). Holder with exponents 3/2 and 3 gives

\[
 T_R=\int |h|^2d\nu
 \le\left(\int|h|d\nu\right)^{2/3}
       \left(\int|h|^4d\nu\right)^{1/3}.
 \tag{BC19}
\]

Therefore \(E[jX A]\ge T_R^{3/2}/\sqrt{U_R}\ge T_R^{3/2}/\sqrt{C_4}\), proving BC3-4. If U=0 then T=0 and the quotient is defined as zero. If B=0 the whole measure is zero; no normalization is formed. No positive T is obtained from these upper bounds.

The original block observation in RPF11, with exactly its intensity alpha and original mass \(m_R=Ej_R\), also yields, for m_R>0,

\[
 \mathscr E_{\rm nat,pool}\ge
 \frac{\alpha_R^2p^4 T_R^3}
 {C_4\,[m_R+2B\alpha_R/p+2B\alpha_R^2/p^2]}.
 \tag{BC20}
\]

Indeed its root coefficient is at least \(pT_R^{3/2}/\sqrt{C_4}\). BC20 supplies no unscaled positive energy when alpha tends to zero, and no new hidden coordinate is observed.

## 7. Two precise limitations of color-only shortcuts

The following functions diagnose the abstract odd-monotone class. No realization as the actual critical current kernel, full Gaussian source, ordinary record, or genuine retained family is claimed.

Let f_k be depth-k recursive majority of three, on \(3^k\) independent fair colors. It has \(E_0|f_k|=1\). Each leaf's first-degree coefficient is \(2^{-k}\), so Q_k^2=(3/4)^k. Its biased mean and fixed-noise squared norm are

\[
 E_\theta f_k=F^{\circ k}(\theta)\longrightarrow1,
 \quad F(x)=(3x-x^3)/2;\qquad
 \|T_\theta f_k\|_2^2=H^{\circ k}(\theta^2)\longrightarrow0,
 \quad H(x)=(3x+x^3)/4,
 \tag{BC21}
\]

for fixed 0<theta<1. These follow from the exact majority identity \((x+y+z-xyz)/2\) on disjoint child blocks. F(x)>x and H(x)<x on (0,1), which proves the limits. Thus the dimension-free L1 certificate can retain information missed even by the fixed-noise L2 norm. This does not furnish positive original T.

Conversely \(f=1_{\{q=+\mathbf1\}}-1_{\{q=-\mathbf1\}}\) is odd increasing. With n=9 and theta=1/10,

\[
 E_\theta f=985263601/256000000000
 <\theta\|f\|_2=1/160.
 \tag{BC22}
\]

Consequently replacing \(E_0|f|\) by \(\|f\|_2\) in BC10 with the same coefficient is false. BC19 instead retains its legitimate exponent and paid fourth moment. Arbitrary integer-sensitive selection can also destroy BC5 by conditioning on padding outcomes; UHT's broader weight class [S6] therefore cannot be substituted into this proof.

## 8. Critical passage, checking and next mathematical obligation

At each fixed R, \(W_R<\infty\) and \(|b_N|/V_R,\rho_N\le W_R^2/V_R\). The finite trace makes C finite, even though the full graph is countable. Outside-color expectations are genuine product expectations in the already constructed kernel. Source subsums and bounded convergence preserve the increasing/odd properties and the same-coin merger comparison. All integrations above are therefore legitimate at fixed R. The actual infinite-volume current and complete-component construction is inherited with its explicit source assumptions from [S1,S2,S4,S5]; this manuscript does not replace it by bare cylinder convergence or certify the unread primary ancestry anew. Only then do the original all-real-scale bounds BC17-18 apply.

The accompanying standard-library Fraction script performs 396 bias checks over all 99 ternary-valued odd increasing functions in dimensions 1 through 4, at four rational biases; 18 original finite-Ising kernel/padding cases; and 54 moment-transfer checks at orders 1,2,4. The finite kernels use exact original Ising V and eta=2t/(1+t), p=t^2 for t=tanh J in {1/5,1/2,3/4}. They include zero source mass, multiple ports to one component, nontrivial cycles and empty queries. All tested assertions pass. The test geometries are fixed-kernel/product-padding diagnostics, not certificates that every tested record occurs in the original nominal algorithm. The script's majority decimals are display summaries; its assertions use exact fractions.

This work improves a sufficient lower route from selected first-degree response coefficients to the entire odd conditional color function, and pays its fixed moment cost in the same original law. The precise next obligation is a positive lower liminf of the actual weighted conditional color variance T_R, or of the stronger biased score in BC3, on a specified genuine selector family. Positive selected mass, an unselected color variance, or arbitrary cube examples do not pay it. Even that lower input must be joined to the existing original-model response mechanism with its stated hypotheses; fixed pure power, unique all-mesh field and moments, non-Gaussianity, OS/clustering and full Mobius covariance have not been proved here.
