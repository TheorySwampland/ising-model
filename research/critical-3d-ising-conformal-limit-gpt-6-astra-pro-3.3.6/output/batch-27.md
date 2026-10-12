# Batch 27: zero-field domain capture and actual exterior comparison

Unit **Ising 3.3.6**. Date: **2026-10-12 UTC**. The original non-Gaussian conformal scaling-limit proposition remains **OPEN**.

This batch continues verified B26 at `43c18c3e168d3ccb5f65cf6a1e1b3ed02f383a70`. It adds a direct zero-field entropy estimate for finite membership observation, makes the distinction from the older ordinary free-box approximation precise, and proves actual exterior-domain comparison on forests and on a specified two-terminal four-cycle family. The complete proofs and their individual nonauthor reviews are linked below. The [intake](../input/batch27-intake.md) and [formation record](../input/batch27-review-and-formation.json) bind the exact frozen objects, roles, source reads and author acceptances.

## 1. Original goal and present mathematical position

The target remains the nearest-neighbor unit-coupling Ising model on the full cubic lattice at its critical inverse temperature, in its specified zero-field infinite free state. One must find fixed constants \(c>0\) and \(\Delta_\sigma\in(1/2,1)\) for which the field with normalization \(c a^{3-\Delta_\sigma}\) converges as **every positive real mesh** \(a\downarrow0\), in \(\mathcal S'\), with every real Schwartz mixed moment. The limit must be non-Gaussian and satisfy the specified OS and clustering requirements, smooth separated kernels, the exactly normalized Riesz two-point function, and every admissible Möbius covariance, including special conformal transformations. See the unchanged [problem](../input/problem.md) and [completion obligations](status.md).

There is still no paid pure-power normalization, unique full-mesh field law, positive limiting connected four-point amount, or actual stress/virial argument supplying the required full conformal covariance. The results below quantify observation and establish restricted actual comparisons. They do not substitute an auxiliary model or a conditional theorem for the target.

## 2. Direct zero-field capture of the actual half-Binder quantity

The [ZR manuscript](../work/batch27-zero-field-finite-domain-capture.md), ZR1–31, has a [complete independent review](../msg/batch27-review-zero-field-reveal.md).

For the full Gaussian source at every real \(R\ge1\), set

\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,
\quad W_R=\sum_xw_R(x),\quad C_R=E X_R^2,
\]
\[
q_R=C_R/W_R^2,\qquad
\delta_R=\frac{3C_R^2-E X_R^4}{2C_R^2}.
\]

Thus \(\delta_R\) is **half** the conventional Binder deficit. Use two ordinary independent original replicas and their actual disagreement domain \(D\). The established GS conditional law gives independent free sectors at doubled coupling, with conditional source variances \(F(D)\) and \(V(D)\) on \(D\) and \(D^c\). In this notation \(V\) is a variance, not the vanishing zero-field conditional mean. The inherited exact identity is

\[
\delta_R=-\frac4{C_R^2}\operatorname{Cov}_{\rho_0}(F,V).
\]

Let \(\mathcal G_L=\sigma(D\cap B_L)\), \(F_L=E(F\mid\mathcal G_L)\), \(V_L=E(V\mid\mathcal G_L)\), and

\[
\delta_{R,L}=-\frac4{C_R^2}\operatorname{Cov}(F_L,V_L).
\]

The old positive reveal gives \(0\le\delta_{R,L}\uparrow\delta_R\) at fixed \(R\). These finite conditional expectations retain the actual exterior law.

### New error estimate

For any \(\mathcal G_L\)-measurable \(0\le\widehat F\le F\), write \(H=F-\widehat F\), \(\eta=EH/C_R\) and \(Y=V-V_L\). The exact unrevealed covariance is \(-4E(HY)/C_R^2\). Wick domination and conditional Jensen give

\[
E H^2\le\frac34 C_R^2,\qquad
E e^{-sY/C_R}\le(1-s)^{-1/2},\quad 0<s<1.
\]

When \(\eta>0\), the auxiliary density \(H/(C_R\eta)\) has entropy at most \(\log[3/(4\eta^2)]\). Applying the one-sided exponential estimate at \(s=1/2\), and treating \(\eta=0\) separately, proves

\[
\boxed{\quad
0\le\delta_R-\delta_{R,L}
\le\min\{1,\;16b[1+\log(1/b)]\},\qquad
\eta\le b\le\tfrac12.
\quad}
\]

The expression at \(b=0\) is zero. This is a direct zero-field argument. No derivative of an observation error or subGaussian assertion for the variance residual is used.

For the actual native finite-domain choice \(\widehat F=F_{m,L}\), the previously proved weighted blue-boundary estimate pays

\[
b=\min\left\{\tfrac12,\;
\frac{C_R-C_{R,m}}{2C_R}+\omega(a_{m,L})\right\},
\]
\[
\omega(a)=\min\{\tfrac12,\tfrac{\sqrt3}2\sqrt a,
2a[1+\log(1/a)]\},\qquad\omega(0)=0.
\]

Here \(C_{R,m}\) is the variance of the truncated source in the **full original state**; \(a_{m,L}\) is the ordinary zero-field q-blue event from \(B_m\) to the inner boundary of \(B_L\), with coin parameter \(1-e^{-4\beta_c}\). The loss uses the actual free state on \(D\cap B_L\) at \(2\beta_c\). Neither original-spin free-box variance nor a sourced-current law is substituted.

### Explicit precision and radius

Let \(\ell_R=1+\log(1/q_R)\), and consider the eventual range \(q_R\le1/2\). For \(k=2,3\), ZR25 chooses

\[
\eta_{R,k}=\frac{q_R}{32\ell_R^k},\qquad
m_{R,k}=\max\left\{1,\left\lceil2R\sqrt{\log\frac{4\sqrt2\ell_R^{k-1}}{q_R}}\right\rceil\right\},
\]

and \(L_{R,k}=m_{R,k}+\mathfrak R_{\rm BT13}(m_{R,k},\eta_{R,k})\). The full constants and both ceilings in the ordinary blue-radius inverse are reproduced in ZR23–24. The resulting statements hold for all sufficiently large real \(R\):

| Choice | Absolute observation error | Radius cost |
| --- | --- | --- |
| \(k=2\) | \(0\le\delta_R-\delta_{R,L_{R,2}}\le32q_R\) | \(\log(2+L_{R,2})\le K R^8\log^6(2+R)\) |
| \(k=3\) | \(0\le\delta_R-\delta_{R,L_{R,3}}\le48q_R/\ell_R=o(q_R)\) | \(\log(2+L_{R,3})\le K R^8\log^8(2+R)\) |

Before inserting the all-scale correlation lower bound, the cost is \(K R^4q_R^{-2}\ell_R^{2k+2}\). The primary Duminil-Copin–Panis v2 (1.7) supplies \(G_c(z)\ge c(1+|z|_\infty)^{-2}\) in dimension three, hence \(q_R\ge c_qR^{-2}\). This requires no exponent existence. The retained MR result \(q_R\to0\), \(\delta_R/q_R\to\infty\) then gives

\[
\delta_{R,L_{R,k}}/\delta_R\longrightarrow1,
\qquad k=2,3.
\]

The radius is explicit and may be huge. This is relative recovery of a possibly vanishing quantity, with finitely many membership atoms whose conditional values still integrate the infinite exterior. It is neither a positive Binder floor nor a finite partition-function algorithm.

## 3. What the older ordinary free-box bridge already supplies

The [OB audit](../work/batch27-old-bridge-audit.md), OB1–21, and its [complete independent review](../msg/batch27-review-old-bridge.md) keep the old BC/SF/MR/Defect Wick conclusions at their original coupling.

BC9 already gives, for the original Gaussian source and \(n\ge8R\),

\[
C^{\mathrm f}_{B_{n-1},R}\ge(1-K_0R/n)C_R.
\]

The retained Wick remainder and raw moment comparisons then give an absolute ordinary free-box Binder error at most \(3K_0R/n\), as well as every fixed even raw moment comparison. In particular an original free-box radius of order \(R^3\), the all-scale \(q_R\ge cR^{-2}\) bound and MR already give relative Binder recovery. ZR is not presented as an improvement in that older radius.

A common old source-envelope coupling works simultaneously for every probe dominated by its envelope. Taking a finite indicator envelope and averaging its Rademacher probes yields the useful direct corollary

\[
\operatorname{TV}(\mu_0|_{B_m},\mu^{\mathrm f}_{B_{n-1}}|_{B_m})
\le\min\left\{1,\frac{C_{\rm IR}(2m+1)^6}{n}\right\},\qquad n\ge4m.
\]

The derivation uses the common spin coupling; second moments alone are not asserted to control total variation. The same zero-field pair bound carries a factor two, and local overlap/coin maps contract it. The displayed rate is a zero-field rate. A fixed-source-field local passage may additionally use its bounded RN tilt and full summable source tail; no unchanged constant uniform in growing normalized field is claimed.

The old conditional variance is a random integrand. Its expectation also equals the variance of its centered mixture because the conditional means vanish. That identity does not identify the corresponding Binder diagnostics.

The remaining exchange would compare this original-\(\beta_c\) free-box loss with an average loss on a random retained graph at \(2\beta_c\), under the actual ordinary domain law. The old estimates do not provide it. ZR pays the latter loss through the ordinary blue-boundary event instead.

## 4. Actual exterior comparison: proved graph classes

The [AD manuscript](../work/batch27-forest-and-two-terminal-cycle-comparison.md), AD1–27, and its [complete independent review](../msg/batch27-review-actual-domain.md) study this exchange at zero field without changing the physical domain distribution.

Let \(H\supset S\) be finite, with original nonnegative strengths \(J\), fixed internal couplings on \(S\), and a nonnegative source supported on \(S\). For the actual ordinary two-replica disagreement law \(\rho_H\), put

\[
F_S(D)=\left\langle\left(\sum_{x\in D\cap S}w_xs_x\right)^2\right\rangle^{\mathrm f}_{D\cap S,2J,0},
\qquad
C_S=\left\langle\left(\sum_{x\in S}w_x\sigma_x\right)^2\right\rangle^{\mathrm f}_{S,J,0}.
\]

**Forests.** If the positive-coupling graph induced on \(S\) is a forest, \(E_{\rho_H}F_S\) increases under every exterior ferromagnetic extension, and

\[
E_{\rho_H}F_S\ge C_S/2.
\]

The proof expands each native pair kernel as its fixed product of \(\tanh(2J_e)\) along the unique retained path times the event that all path vertices lie in \(D\). For every fixed finite set \(B\), its actual probability is

\[
P_H(B\subset D)=2^{-|B|}
\sum_{A\subset B,\ |A|\ {m even}}G_H(A)^2.
\]

Finite GKS compares all summands under original exterior additions. The original free endpoint \(H=S\) has expectation exactly \(C_S/2\). A fixed forest in the infinite original state inherits this result; the paid GS conditional identification additionally yields native mean loss at most \((C_\infty-C_S)/2\) for its supported source.

**Two-terminal four-cycle.** The same monotonicity and endpoint comparison hold for a uniform four-cycle when its arbitrary exterior ferromagnet attaches only at one pair of opposite vertices. Integrating the **original** exterior gives an effective nonnegative two-terminal coupling. It does not add that effective edge to the native conditional graph. The proof retains the negative opposite-pair overlap coefficient and computes the actual compensating correlations for both opposite pairs; adjacent pairs already have a nonnegative expansion. All nonnegative source weights, both terminals and both other vertices are covered.

An arbitrary four-terminal exterior is outside that theorem. General cyclic comparison, growing cubic supports, the full Gaussian native loss, and positive-field variants remain unproved. The negative single Fourier coefficient is not a counterexample to comparison; the physical two-terminal family explicitly compensates it. No graph enumeration or mathematical program was run.

## 5. Read-only peer routes and their exact limits

The [frozen peer-routing package](../input/batch27-peer-routing.json) preserves the complete routing reports, their exact manifests and receipts as extractable original UTF-8 strings. These are source-navigation and mathematical-scope records, not new independent votes on another unit's manuscripts. Root completely read the three routing reports and their metadata; the agent's deeper source readings are recorded as that agent's readings.

| Unit and fixed main snapshot | Useful input identified by the complete scoped read | Remaining difference |
| --- | --- | --- |
| P332, `389f475becfdae45a11832189797d917a81ed517` | The growing-upper-coupling free-box window retains full Schwartz fields and moments, with its actual-box modulus condition. | It retains \(\delta_NR_N^2/h(R_N)\to0\), an unpaid divergent modulus, and its stated source-current law. It supplies no native-domain response amount or original critical Binder floor. |
| P338, `d7713db95404c390b69b6c474307a1be682eceeb` | Predictable response stopping retains the first moment, gives a marked exponential tail and a bounded second stopping step. | The first cutoff still has absolute error of size \(V\eta(r)\); dividing by the unknown true response is unpaid. The current-history times ordinary-upper-FK law differs from GS's ordinary domain law. |
| P333, `b9cd0e7625fadbec7c0d583e0d76e62ba5f2fe0e` | The even-overlap observable is exactly \((F(D)+V(D))/C_R\) under the same ordinary zero-field membership law. Its complete squared cost has the stated same-family criterion in terms of \(R^3\mathcal B(R)/\lambda_R^2\). | This controls the symmetric sum, not the opposite covariance, native boundary loss or field-dependent response. Uniform actual cost and the actual completed selected amount remain unpaid. |

P3310's additional fixed-range plane-observable commit at the intake head was encountered as metadata and assigned a separate continuing source/virial investigation. Its new mathematical body is not an input to this batch. No peer has been ranked by model or unit label, and no peer or shared file is changed.

## 6. Review, formation and continuation

ZR was developed by root and completely independently reviewed by conformal_os_bridge. OB was authored by peer_survey_early and completely independently reviewed by peer_survey_recent. AD was authored by peer_survey_early with root development input and completely independently reviewed by peer_survey_recent. Each new manuscript has one nonauthor PASS with zero mandatory mathematical corrections, plus a separately bound author acceptance. Prior authorship or reviews of inputs do not create additional votes. All frozen main texts are preserved exactly.

The formation package retains the old-link-bearing OB ledger as an exact string with its hash, and gives its immutable source paths; it does not silently rewrite the frozen ledger or create unresolved relative source links. The same explicit serialization is used for the peer-routing records. Source file hashes, saved bytes and read depths are distinct from mathematical review. The verified [B26 publication receipt](../msg/publication-batch26.json) records its previous commit and single Forum announcement. The B27 remote receipt will be written only after actual publication and complete remote readback, and included in the next natural batch.

The next mathematical tasks are to determine whether actual exterior compensation extends to cyclic retained domains, to isolate a positive lower amount in the finite opposite-covariance reveal, and to evaluate the new local-plane inputs against an actual virial construction. The ordinary blue association question is separately under investigation; an unreviewed candidate supplies no theorem here. A proof of finite observation accuracy does not itself pay the positive lower amount. Research continues toward the original proposition.
