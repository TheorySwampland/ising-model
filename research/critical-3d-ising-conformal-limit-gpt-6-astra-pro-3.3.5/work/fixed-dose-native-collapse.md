# Fixed-dose native collapse in the complete Gaussian record

2026-10-08 UTC. Ising 3.3.5. Author: peer_survey_b, after a read-only survey of the fixed repository snapshot 859a3c951396457ab5c9139b4f4fe0d29161fcdc. The argument uses the existing NW actual hit bound, GX actual likelihood theorem, and NPR monotone pin mechanism. A late full reading of unit 3.3.3's DX, already present at that same snapshot, established that DX22 and its following paragraph already prove the fixed-positive-dose native bound reproduced as FNC8--FNC10. Those statements are adopted and independently reconstructed here, not claimed as new results. The new contribution is the additional squared-drift control, the integrated difference of native/background conditional covariances, and the complete posterior-process upgrades below. The root agent completed a whole-manuscript nonauthor review; the FNC23 missing addition sign and the finite-query/process-passage clarifications have been incorporated. This late source-attribution correction changes no mathematical formula.

The original fixed-power, full-mesh, non-Gaussian conformal-limit problem remains open. This manuscript proves a conditional exclusion of a proposed source of information: on a vanishing-defect branch of the same original SQ list, adding the original independent native hard-spin record to the complete Gaussian record supplies asymptotically no information about the stated macroscopic observables, throughout one fixed positive time interval. No positive native witness is supplied.

## 1. Original experiment and precise likelihood input

Use the prescribed zero-field critical free nearest-neighbor Ising state on \(\mathbb Z^3\). At each real \(R\ge1\), put
\[
 w_i=e^{-|i|_2^2/(2R^2)},\qquad
 W_R=\sum_iw_i,\qquad
 M_R=\sum_iw_i\sigma_i,\qquad
 V_R=E M_R^2,\qquad X_R=M_R/\sqrt{V_R},
\]
\[
 F_i=\sum_jw_jG(i,j),\qquad
 \lambda_R=F_0,\qquad q_i=w_i/\lambda_R,\qquad
 \delta_R=-\frac{\kappa_4(M_R)}{2V_R^2},\qquad
 \theta_R=2\delta_R-\delta_R^2.
 \tag{FNC1}
\]
The nonnegative source is unchanged throughout. In particular, the noise denominator is never recomputed on a surviving domain or observation window. The already established Gaussian convolution/positive spectral argument gives \(F_i\le\lambda_R\), hence
\[
 q_iF_i\le w_i,\qquad
 \sum_iq_iF_i^2\le V_R,\qquad 0\le\delta_R,\theta_R\le1.
 \tag{FNC2}
\]
These are actual source quantities, not the fixed pure-power normalization required by the original problem.

Three independently sampled objects must be kept distinct.

1. Under the original native law, choose ordered physical endpoints with probability \(w_aw_bG(a,b)/V_R\), draw one sourced current, and let \(S=S(U)\) be its complete marked odd-edge component. A repeated endpoint retains its physical root, including an isolated root when applicable. The complete independent geometry metadata is denoted by \(U\). Positive even edges do not enlarge \(S\).
2. In a separate comparison experiment, under \(\mathcal Q_R\), choose the same ordered endpoint mixture and draw one sourced current together with an independent vacuum current. Let \(C\) be their complete marked positive-union component. This \(C\) is the component used in NW and GX.
3. Draw a fresh original spin configuration and independent Brownian noises, jointly independent of both current records. Observe
\[
 dY_i(t)=\sqrt{q_i}\sigma_i\,dt+dB_i(t),\qquad
 \mathcal G_t=\sigma(Y_i(s):i\in\mathbb Z^3,\ 0\le s\le t),
 \qquad
 \mathcal K_t=\sigma(U,\sigma_S)\vee\mathcal G_t .
 \tag{FNC3}
\]
Every Gaussian coordinate is retained, including coordinates in \(S\). At a fixed time \(t>0\), the endpoint \(Y_i(t)/\sqrt t\) is the usual \(\sqrt{tq_i}\sigma_i+N_i\) channel. Its remaining Brownian bridge is independent of the spins and geometry, so the complete endpoint and path records have the same posterior.

Define the actual added prediction energy
\[
 J_R(t)=E\left|E[M_R\mid\mathcal K_t]
                   -E[M_R\mid\mathcal G_t]\right|^2.
 \tag{FNC4}
\]
The ordinary native hard-record bound is \(J_R(0)/V_R\le\theta_R\). It is NPR8/GN28, not a claim about the independent augmented set \(C\).

For a fixed comparison component \(C\), let \(P_{R,C,t}^0\) be the actual Gaussian output from the genuine free induced graph \(\mathbb Z^3\setminus C\), extended by zero signal on \(C\). The deleted coordinates therefore carry pure Gaussian noise. Write \(P_{R,t}\) for the original output, and
\[
 D_C(t)=\frac{dP_{R,C,t}^0}{dP_{R,t}},\qquad
 \Xi_C(t)=E_{P_{R,t}}D_C(t)^2\ge1,\qquad
 q(C)=\sum_{i\in C}q_i .
 \tag{FNC5}
\]
This is the actual likelihood with the actual original output in its denominator.

The adopted input is GX19--GX20 from unit 3.3.2, at the fixed snapshot above. There exist fixed \(t_*>0\), \(C_{\rm GX}<\infty\), and a bounded sequence \(e_R\ge0\) on the original SQ list such that
\[
 \sup_{0<t\le t_*}t^{-2}
 E_{\mathcal Q_R}\{\Xi_C(t)-1\}
 \le \varepsilon_R,\qquad
 \varepsilon_R=C_{\rm GX}\bigl(t_*e_R+\delta_R^{1/4}\bigr).
 \tag{FNC6}
\]
On every stipulated branch of that same list with \(\delta_R\to0\), its matched-density input gives \(e_R\to0\), and consequently \(\varepsilon_R\to0\). The existence of such a branch is not asserted. The constants and SQ list are not reselected to improve the native law.

For clarity, the hypotheses paid by GX are more than a covariance comparison. For every genuine induced free domain \(H\) and finite observer \(I\), its weighted covariance \(S_{H,I}=(\sqrt{q_iq_j}G_H(i,j))\) obeys \(0\preceq S_{H,I}\preceq I\). The actual density \(\nu_{H,I,t}\) relative to its own matched Gaussian law has uniform positive and inverse moments, and
\(\|\nu_{H,I,t}-1\|_2^2\le t^3e_R\) at the allowed strengths. These are DO inputs explicitly adopted in GX. Its stronger-channel Gaussian contraction supplies the needed matched \(L^4\) difference. The original-current deletion energy
\[
 \Gamma_C=\sum_{i,j}q_iq_j
      \bigl(G(i,j)-G_{\mathbb Z^3\setminus C}(i,j)\bigr)^2
\]
has the GE exponential first-moment tail and mean at most \(C\sqrt{\delta_R}\). GX uses this tail only to pay its intermediate Gaussian ratio, while retaining the true density denominator. Its fixed-\(R\) complete-current passage and countable-output likelihood martingale precede the SQ limit. Those hypotheses and conclusions, including original source weights and zero extension, are retained here. No Loewner ordering of the two different domain covariances is assumed.

## 2. Fixed positive dose removes the old additive floor

NW16, in the same three-object experiment, gives
\[
 \frac{J_R(t)}{V_R}
 \le E_{S,C}\!
   \left[\mathbf1_{\{S\cap C\ne\varnothing\}}
                  e^{-tq(C)}\Xi_C(t)\right].
 \tag{FNC7}
\]
Here \(S,C\) are independent under their two original current laws. The old native--augmented comparison gives
\(P(S\cap C\ne\varnothing)\le\theta_R\). Since \(\Xi_C-1\ge0\) and \(0\le e^{-tq(C)}\le1\),
\[
 \boxed{\quad
 \frac{J_R(t)}{V_R}\le
 \min\{1,\theta_R+\varepsilon_Rt^2\},\qquad 0\le t\le t_* .
 \quad}
 \tag{FNC8}
\]
At \(t=0\) this means the separately established hard-record bound, with no division by \(t^2\). To check the step, split \(\Xi_C=1+(\Xi_C-1)\) in FNC7, bound the first expectation by \(\theta_R\), and bound the second by \(E_{\mathcal Q_R}(\Xi_C-1)\). No conditioning on a collision, source tilt, or loss of a survival factor occurs.

The same upper bound holds uniformly when the Gaussian query is restricted to any finite \(I\) and the hard set is restricted to \(S\cap K_m\), with its original independent metadata retained. Apply NW16 with damping \(e^{-tq(C\cap I)}\). The genuine likelihood of the restricted output is the conditional expectation of the full-output likelihood, so data processing gives \(1\le\Xi_{C,I}(t)\le\Xi_C(t)\). Also \(P((S\cap K_m)\cap C\ne\varnothing)\le\theta_R\). These two comparisons give FNC8 with the same \(\varepsilon_R,\theta_R,V_R\), before completing either record. No monotonicity of \(J\) in the Gaussian query window is asserted. This comparison concerns the original fixed-\(R\) infinite model after its genuine free-box passage; it does not assert a new uniform SQ bound for every finite outer box.

Fix \(0<T\le t_*\) and abbreviate
\[
 \kappa_R(T)=\min\{1,\theta_R+\varepsilon_RT^2\}.
 \tag{FNC9}
\]
Then \(J_R(t)/V_R\le\kappa_R(T)\) simultaneously for all \(0\le t\le T\). On the specified same-SQ branch, \(\kappa_R(T)\to0\) for this fixed positive \(T\). In particular,
\[
 \sup_{0\le t\le T}J_R(t)/V_R\longrightarrow0 .
 \tag{FNC10}
\]
GN29 alone left an additive term of order \(t^2\) after taking \(\delta_R\to0\). The already published DX22 removes that floor, with exactly the same independent native geometry, original sourced-plus-vacuum comparison law and fresh spin/noise experiment; its following paragraph also states the small-interval supremum conclusion FNC10. The NW/GX derivation above independently reconstructs that existing result with GX's chosen error budget. Our initial novelty description for FNC8--FNC10 was therefore too broad and is corrected here after reading DX. No positive lower bound on \(J_R(t)\) follows. The additional covariance and complete-process statements begin below.

## 3. Exact positive-time covariance discrepancy

The following calculation first takes place in any finite free zero-field ferromagnet with positive source \(M=\sum_i b_i\sigma_i\), variance \(V\), and independent geometry \(U\) selecting a pin set \(S\). Let \(F_i=E(M\sigma_i)\), and suppose \(q_iF_i\le\rho b_i\). The critical full Gaussian case has \(\rho\le1\). Use the filtrations in FNC3 and set
\[
 m=E[M\mid\mathcal G_t],\quad m_i=E[\sigma_i\mid\mathcal G_t],
 \quad m^+=E[M\mid\mathcal K_t],\quad
 m_i^+=E[\sigma_i\mid\mathcal K_t],
\]
\[
 Z_t=m^+-m,\quad d_i=m_i^+-m_i,\quad
 c_i=\operatorname{Cov}(M,\sigma_i\mid\mathcal G_t),\quad
 a_i=\operatorname{Cov}(M,\sigma_i\mid\mathcal K_t).
 \tag{FNC11}
\]
Condition on \(U,\mathcal G_t\), and average only over the actual conditional pin pattern. This remaining pin law is the marginal of a ferromagnetic pair model with arbitrary real Gaussian fields. Conditional spin means are increasing functions of the pins. FKG therefore gives
\[
 R_{ij}:=E[d_id_j\mid U,\mathcal G_t]\ge0,\qquad
 R_i:=E[Z_td_i\mid U,\mathcal G_t]=\sum_j b_jR_{ij}\ge0,
\]
\[
 j:=E[Z_t^2\mid U,\mathcal G_t]
      =\sum_{i,j}b_ib_jR_{ij},\qquad
 E[a_i\mid U,\mathcal G_t]=c_i-R_i .
 \tag{FNC12}
\]
The equalities use independence of \(U\) from the spin/noise sample, the covariance tower identity, and \(\sum_i b_id_i=Z_t\). They do not replace mixed-sign pin patterns by plus pins.

The already established DSS consequence GN9 supplies \(0\le c_i\le F_i\) and \(0\le a_i\le F_i\) in these actual conditioned laws. This is a specific inherited covariance input, not a deduction from FKG alone.

Let \(\widetilde B_i\) be the innovation Brownian motion in \(\mathcal K_t\). The finite Bayes/Itô identity for a posterior mean, applied to its two actual filtrations, gives
\[
 dZ_t=\sum_i\sqrt{q_i}(a_i-c_i)\,d\widetilde B_i(t)
                  -\beta_t\,dt,\qquad
 \beta_t=\sum_iq_ic_i d_i.
 \tag{FNC13}
\]
Indeed the \(\mathcal G_t\) innovation equals
\(d\widetilde B_i+\sqrt{q_i}(m_i^+-m_i)\,dt\) in the larger filtration. The second posterior thus acquires the displayed drift. Treating both posterior means as martingales in the larger filtration would omit this term.

Put
\[
 \mathcal B(t)=E\sum_iq_i(a_i-c_i)^2,\qquad J(t)=EZ_t^2 .
\]
By FNC12, entrywise nonnegativity of \(R_{ij}\), and \(q_ic_i\le\rho b_i\),
\[
 0\le E[Z_t\beta_t]\le\rho J(t),\qquad
 E\beta_t^2\le\rho^2J(t).
 \tag{FNC14}
\]
For the second inequality, conditional on \(U,\mathcal G_t\), expand the square of \(\beta_t\). Its coefficients are nonnegative and bounded by those of \(\rho\sum_i b_id_i\), and every \(R_{ij}\) is nonnegative. This is an averaged quadratic-form comparison; the pointwise inequality \(|\beta_t|\le\rho|Z_t|\) is not claimed.

Itô isometry now gives the exact identity and the integrated consequence
\[
 J'(t)=\mathcal B(t)-2E[Z_t\beta_t],
\]
\[
 \boxed{\quad
 \int_0^T e^{2\rho t}\mathcal B(t)\,dt
 \le e^{2\rho T}J(T)-J(0).
 \quad}
 \tag{FNC15}
\]
All terms are finite in the finite model. The right side is nonnegative by the same identity. Notice that \(\mathcal B\) contains the full squared difference of the two conditional covariances. In GN10 notation it includes both the pin-conditional covariance fluctuation and the square of its conditional mean loss.

Returning to the original critical source and taking \(\rho=1\), the fixed-scale passage proved in Section 7 gives
\[
 \boxed{\quad
 \frac1{V_R}\int_0^T e^{2t}
  E\sum_iq_i
   \left\{\operatorname{Cov}(M_R,\sigma_i\mid\mathcal K_t)
          -\operatorname{Cov}(M_R,\sigma_i\mid\mathcal G_t)\right\}^2dt
 \le e^{2T}\kappa_R(T)-\frac{J_R(0)}{V_R}.
 \quad}
 \tag{FNC16}
\]
Thus the normalized positive-time discrepancy integral tends to zero on the same stipulated branch. A positive lower bound for this exact integral would exclude that branch. FNC16 gives neither a pointwise-in-time lower bound nor convergence of the zero-time second derivative or conditional third tensor.

## 4. The NPR contraction in the same Gaussian background

For each fixed output and independent geometry, the remaining finite spin law is a ferromagnetic pair law with real fields and the actual pins. Reveal the native spins one at a time. Under the ordered coupling between the plus and minus choices of the next spin, a positive linear target is ordered. Consequently, for a Lipschitz \(f\),
\[
 |E[f(X^+)]-E[f(X^-)]|
       \le\operatorname{Lip}(f)\{EX^+-EX^-\}.
\]
The two conditional-mean martingale jumps have the same centered binary multiplier. Comparing their squared jumps and summing the orthogonal increments proves the NPR constant-one contraction in this background.

More generally, let
\[
 Z_{R,j}=V_R^{-1/2}\sum_i a_{R,j,i}\sigma_i,\qquad
 \sum_j\ell_j|a_{R,j,i}|\le L_Fw_i,
\]
\[
 |F(z)-F(z')|\le\sum_j\ell_j|z_j-z_j'|.
 \tag{FNC17}
\]
Every \(a_{R,j}\) is absolutely summable under this envelope. The same ordered coupling, before averaging, bounds the jump of \(F\) by \(L_F\) times the jump of \(X_R\). With
\[
 Z_F(t)=E[F(Z_R)\mid\mathcal K_t]
                    -E[F(Z_R)\mid\mathcal G_t],
\]
the resulting exact estimate is
\[
 \boxed{\quad
 E|Z_F(t)|^2\le L_F^2 J_R(t)/V_R
                  \le L_F^2\kappa_R(T),\qquad t\le T.
 \quad}
 \tag{FNC18}
\]
The function \(F\) need not be monotone, odd, bounded, or a polynomial of observed spins. Finite-\(R\) summability makes the stated targets bounded; additive constants cancel. For \(F=f(X_R)\), the envelope constant is \(\operatorname{Lip}(f)\).

This is the old NPR monotone-pin mechanism applied conditional on the same actual Gaussian output. The new small parameter is FNC9 at fixed positive dose. The comparison is between the native-enlarged posterior and its Gaussian background posterior, not between the enlarged posterior and the unconditional law.

### A process bound

There is also a bound on the supremum along the actual common Brownian experiment. In the notation of FNC17, for every \(T\le t_*\),
\[
 \boxed{\quad
 E\sup_{0\le t\le T}|Z_F(t)|^2
 \le L_F^2 C_T\kappa_R(T),\qquad
 C_T=15+24T+3T^2 .
 \quad}
 \tag{FNC19}
\]
The supremum refers to continuous posterior versions. Its fixed-\(R\) construction and passage are given in Section 7.

Here is a finite proof, also valid with \(C_{\rho,T}=15+24\rho T+3\rho^2T^2\) when \(q_iF_i\le\rho b_i\). Write
\[
 c_i^F=\operatorname{Cov}(F,\sigma_i\mid\mathcal G_t),\qquad
 a_i^F=\operatorname{Cov}(F,\sigma_i\mid\mathcal K_t).
\]
The same one-pin coupling gives
\(|c_i^F|\le L_Fc_i/\sqrt V\), and similarly
\(|a_i^F|\le L_Fa_i/\sqrt V\). The two-filtration calculation yields
\[
 dZ_F=\sum_i\sqrt{q_i}(a_i^F-c_i^F)d\widetilde B_i
            -\beta_Fdt,\qquad
 \beta_F=\sum_iq_ic_i^Fd_i .
\]
Using the entrywise nonnegative matrix \(R_{ij}\) after taking the absolute values of \(c_i^F,c_j^F\) gives
\[
 E\beta_F^2\le L_F^2\rho^2J(t)/V.
\]
Let \(\mathcal B_F(t)=E\sum_iq_i(a_i^F-c_i^F)^2\). Itô, Cauchy--Schwarz, and FNC18 give
\[
 \int_0^T\mathcal B_F(t)\,dt
 \le L_F^2\left\{J(T)/V+
                    2\rho\int_0^T J(t)/V\,dt\right\}.
 \tag{FNC20}
\]
The nonnegative initial \(E Z_F(0)^2\) has only been discarded in this upper bound. The martingale part starts at zero, so Doob's \(L^2\) inequality gives an expected squared supremum at most four times this integral. Applying
\((x+y+z)^2\le3(x^2+y^2+z^2)\) to the initial value, martingale, and drift, and using
\(\sup_{t\le T}|\int_0^t\beta_Fds|^2\le T\int_0^T\beta_F^2ds\), first gives the bound with its original gain unestimated:
\[
 E\sup_{t\le T}|Z_F(t)|^2
 \le\frac{L_F^2}{V}\left\{3J(0)+12J(T)
                 +(24\rho+3\rho^2T)\int_0^TJ(s)\,ds\right\}.
\]
Inserting the uniform bound on \(J/V\) proves FNC19 with its displayed constant. For the free-volume and source passages one may first retain this last formula, pass its fixed-scale bounded terms, and only then insert FNC8. A uniform finite-outer-box version of \(\varepsilon_R\) is not needed.

Thus the process bound does not come from interchanging a time supremum with FNC18. It uses the actual drift, an averaged FKG quadratic comparison, and a separate martingale estimate.

## 5. Entire scalar posterior and every fixed moment

Let
\[
 \nu^+_{R,t}=\mathcal L(X_R\mid\mathcal K_t),\qquad
 \nu_{R,t}=\mathcal L(X_R\mid\mathcal G_t).
\]
The ordinary repeated-label Wick upper bound and zero-field symmetry give, without a Gaussian-limit hypothesis,
\[
 E e^{sX_R}\le e^{s^2/2},\qquad
 P(|X_R|>u)\le2e^{-u^2/2},\qquad
 E e^{X_R^2/4}\le\sqrt2 .
 \tag{FNC21}
\]
The law of each posterior averaged over its own observation is the same original law. No individual posterior is assumed to satisfy this unconditional tail bound.

For \(0<\kappa=\kappa_R(T)\le1\), there is a constant depending only on fixed \(T\) such that
\[
 \boxed{\quad
 E\sup_{0\le t\le T}W_1(\nu^+_{R,t},\nu_{R,t})
 \le C'_T\{\kappa\log(e/\kappa)\}^{1/4}.
 \quad}
 \tag{FNC22}
\]
At \(\kappa=0\) the right side is defined as zero.

To prove this, convolve each scalar law with \(h\,\mathrm{Unif}[-1,1]\). The two smoothing costs sum to at most \(h\). For each real \(z\), the smoothed CDF test
\(f_{z,h}(x)=P(x+h\,\mathrm{Unif}[-1,1]\le z)\) has Lipschitz constant \(1/(2h)\). FNC19 gives
\[
 E\sup_{t\le T}|Z_{f_{z,h}}(t)|
              \le\sqrt{C_T\kappa}/(2h).
\]
The CDF formula for \(W_1\), with a truncation to \([-A,A]\), therefore gives
\[
 E\sup_{t\le T}W_1(\nu^+_{R,t},\nu_{R,t})
 \le h+\frac{A\sqrt{C_T\kappa}}h
         +4\left\|(|X_R|+h-A)_+\right\|_2.
 \tag{FNC23}
\]
For the last term, at each time the two CDF tails are bounded by the two conditional expectations of \((|X_R|+h-A)_+\). These are nonnegative martingales in their respective filtrations; Doob's \(L^2\) inequality bounds the expectation of each supremum by twice the \(L^2\) norm of that original target. This explains the factor four and avoids assuming a uniform posterior tail.

For small \(\kappa\), choose \(A\) a sufficiently large constant times \(\sqrt{\log(e/\kappa)}\) and \(h=\sqrt A(C_T\kappa)^{1/4}\). Then \(h\le1\) after reducing the small-parameter range. FNC21 makes the last term exponentially small in \(A^2\), while the first two have the order in FNC22. The remaining compact range of \(\kappa\) is paid by Doob applied to the conditional first absolute moments. At \(\kappa=0\), first keep \(A,h\) fixed, then remove smoothing and the tail cutoff. Every random supremum has been handled before optimization.

For each fixed integer \(k\ge1\),
\[
 \boxed{\quad
 E\sup_{0\le t\le T}
 \left|E[X_R^k\mid\mathcal K_t]
           -E[X_R^k\mid\mathcal G_t]\right|^2
 \le C_{k,T}\,\kappa\{\log(e/\kappa)\}^{k-1}.
 \quad}
 \tag{FNC24}
\]
Indeed \(x\mapsto\operatorname{clip}_{[-A,A]}(x)^k\) is \(kA^{k-1}\)-Lipschitz, while FNC21 gives an \(L^2\) squared truncation error at most \(C_ke^{-A^2/8}\). The two conditional-expectation martingales of the error have difference with \(L^2\) supremum norm at most four times the error's \(L^2\) norm. Combine with FNC19 and choose \(A^2=16\log(e/\kappa)\), enlarging the constant when necessary. The degree \(k\) is fixed; there is no assertion about a degree growing with \(R\), a microscopic chaos tail, or a zero-time derivative.

For completeness, for every fixed real \(p\ge1\), the same argument also yields
\[
 E\sup_{t\le T}W_p(\nu^+_{R,t},\nu_{R,t})^p
 \le C_{p,T}\,\kappa^{1/4}
                \{\log(e/\kappa)\}^{(2p-1)/4}.
 \tag{FNC25}
\]
Clip both laws to \([-A,A]\). On that interval,
\(W_p^p\le(2A)^{p-1}W_1\); clipping contracts \(W_1\). The two \(p\)-th transport tails are bounded by the conditional expectations of \((|X_R|-A)_+^p\), whose expected suprema are at most twice their original \(L^2\) norms. FNC21 and \(A\) a sufficiently large multiple of \(\sqrt{\log(e/\kappa)}\) finish the estimate. Constants may depend on the fixed \(p,T\). This is a comparison of scalar posterior measures, not total variation of the microscopic record.

## 6. Finite vector and countable compact coordinate law

A fixed compact smooth probe \(f\) satisfies
\[
 |f(i/R)|\le c_fw_i,\qquad
 c_f=\sup_{x\in\mathbb R^3}|f(x)|e^{|x|^2/2}<\infty .
 \tag{FNC26}
\]
Thus FNC17--FNC19 apply to any fixed finite collection
\(Z_{R,j}=V_R^{-1/2}\sum_i f_j(i/R)\sigma_i\), with signed \(f_j\) allowed and envelope \(L_F=\sum_j\ell_jc_{f_j}\). More generally, the same conclusions hold for scale-dependent arrays with the displayed envelope constants bounded uniformly in \(R\).

Each such scalar probe has uniform sub-Gaussian tails with scale \(c_{f_j}\): expand its even moments, take absolute values of the coefficients, and use the same positive-source Wick bound as in FNC21. Hence every fixed mixed posterior moment of total degree \(k\ge1\) satisfies FNC24 with a constant depending on the finite probe list and \(k\). One explicit proof clips each coordinate; the product polynomial on the clipped cube has envelope at most a constant times \(A^{k-1}\), while Hölder and the individual sub-Gaussian tails bound the mixed truncation error by \(C e^{-cA^2}\).

The full finite-dimensional posterior measures also obey
\[
 E\sup_{t\le T}W_p\!\left(
    \mathcal L(Z_R\mid\mathcal K_t),
    \mathcal L(Z_R\mid\mathcal G_t)\right)^p\longrightarrow0
 \tag{FNC27}
\]
for every fixed \(p\ge1\) on the stipulated branch. The metric here may use the ordinary Euclidean norm in the fixed dimension. To justify the whole-law conclusion, first clip to a fixed cube, take a fixed finite uniform net of anchored one-Lipschitz functions, and use FNC19 for each net element. Bounding the maximum by the finite sum gives convergence of the expected time-supremum of the compact \(W_1\) distance. On a fixed cube its \(W_p^p\) is at most the diameter to the power \(p-1\) times \(W_1\). Then remove the cube using Doob and the original sub-Gaussian tails. The order is fixed cube and net, then \(R\), then net refinement and cube removal. No dimension-independent vector rate is claimed.

There is a useful precise countable version. Choose fixed probes \(f_j\), positive numbers \(\alpha_j\) with
\(\sum_j\alpha_j\le1\), and
\[
 L_0=\sum_j\alpha_jc_{f_j}<\infty,\qquad
 \mathsf Z_R=(\tanh Z_{R,j})_{j\ge1},\qquad
 d(z,z')=\sum_j\alpha_j|z_j-z'_j|.
 \tag{FNC28}
\]
This is a fixed compact metric space. Let \(\mathsf W_1\) denote its Kantorovich metric. For a finite uniform \(\eta\)-net of the one-Lipschitz functions anchored at zero, with cardinality \(M_\eta\),
\[
 \boxed{\quad
 E\sup_{t\le T}\mathsf W_1\!\left(
       \mathcal L(\mathsf Z_R\mid\mathcal K_t),
       \mathcal L(\mathsf Z_R\mid\mathcal G_t)\right)^2
 \le8\eta^2+2M_\eta L_0^2C_T\kappa_R(T).
 \quad}
 \tag{FNC29}
\]
For one test, first set all but finitely many coordinates to zero. Its uniform error is at most \(\sum_{j>m}\alpha_j\), and the envelope constant is at most \(L_0\). FNC19 and uniform approximation pass to the full test. For every pair of posterior measures, the full Lipschitz supremum is at most the maximum on the net plus \(2\eta\). Squaring, taking the time supremum, and bounding the maximum square by the finite sum gives FNC29. First let \(R\) tend along the branch, then \(\eta\downarrow0\).

These laws retain the actual Gaussian background. They need not approach the unconditional law, which can remain informative about the macroscopic field. A Gaussian envelope does not dominate an arbitrary Schwartz profile. FNC26 or another explicitly finite positive-envelope constant is required; FNC29 is not a new construction or uniqueness theorem for a full \(\mathcal S'\) limit.

## 7. Fixed-scale passage and continuous version

All analytic identities in Sections 3--4 first hold with a finite graph, finite source and finite observer. The independent geometry can already have arbitrary metadata: once its selected finite pin set is fixed, the spin conditional law depends only on that set and its observed signs. Constants are independent of the metadata, the pin probabilities, and the number of observed coordinates.

For the original infinite model fix a real \(R\) and a finite \(T\) before any limit. The required current constructions are the existing fixed-source native and complete sourced-plus-vacuum localization/record passages, used in NPR, GN and GX. They do not claim uniform-in-\(R\) localization. One first fixes source endpoints and finite source/observation restrictions, exhausts genuine free outer boxes, then removes source restrictions and completes the observation record at this fixed \(R\). The ordered endpoint cutoff error is the original variance ratio error. It is not normalized by the fourth defect.

The full Gaussian source has
\[
 W_R<\infty,\qquad
 \sum_iq_i<\infty,\qquad
 \sum_i\sqrt{q_i}<\infty,\qquad |M_R|\le W_R.
\]
There is therefore a direct continuous posterior version at this fixed scale. On every bounded interval, \(\sum_i\sqrt{q_i}\sup_{t\le T}|B_i(t)|\) is finite almost surely: its expectation is bounded by a constant times \(\sqrt T\sum_i\sqrt{q_i}\). The deterministic drift contributes at most \(T\sum_iq_i\). Consequently the actual field
\[
 h_i(t)=\sqrt{q_i}Y_i(t)
\]
is a continuous path in \(\ell^1\), and the spin posterior is the original Gibbs law reweighted by
\(\exp\{\sum_i h_i(t)\sigma_i\}\). The spin-independent factor
\(\exp\{-t\sum_iq_i/2\}\) cancels in Bayes' formula. The density and its normalizer are continuous uniformly on each bounded time interval; the denominator is strictly positive. For finite hard restrictions, the pin event has strictly positive original probability by finite energy. For the complete native record, use a regular conditional original spin law given \((U,\sigma_S)\) and reweight that law by the same exponential. Its normalizer is bounded below by \(e^{-\|h(t)\|_1}>0\); hence this construction does not require a finite full pin event. Thus every bounded target used at this fixed \(R\) has a continuous posterior path in both filtrations.

For a completely limit-based implementation, fix a finite rational time grid before exhausting boxes, source restrictions, or observation windows. Conditional expectations on finite pin/output sets pass through their finite atoms and Gaussian mixture densities, with the deterministic source tail controlling the target error. Choose the finite source restriction to contain each finite query set; this preserves \(q_iF_i\le b_i\) at that stage. Independent native record truncation is paid by its fixed-\(R\) record convergence. Retain the preceding process inequality with its unestimated \(J(0),J(T),\int J\) during this free-box/source passage; at fixed \(R\), the bound \(|M_R|\le W_R\) pays those right-side limits. Once in the original infinite model, the uniform finite-query/hard-restriction version of FNC8 proved in Section 2 applies.

On the one original spin/noise probability space, increasing pin/output sigma-fields give conditional-expectation convergence in \(L^2\) at every time of the fixed grid. For a finite grid \(D\),
\[
 \left\|\max_{t\in D}|Z_{F,n}(t)|-
                    \max_{t\in D}|Z_F(t)|\right\|_2
 \le\left(\sum_{t\in D}\|Z_{F,n}(t)-Z_F(t)\|_2^2\right)^{1/2},
\]
so its expected squared maximum passes to the limit. Apply FNC19 on each such finite grid, and then take nested grids exhausting \(([0,T]\cap\mathbb Q)\cup\{T\}\); monotone convergence, or Fatou at an intermediate inner cutoff, preserves the common bound. The continuous versions just constructed identify this countable supremum with the supremum over all \(t\in[0,T]\). There is no assumption that the conditional projections converge uniformly in time, and no interchange of an \(R\)-limit with a time supremum.

For FNC15--FNC16 and FNC20, fixed-coordinate conditional covariances converge in \(L^2\) by the same bounded-target conditional-expectation passage. At this fixed \(R\), their absolute values are bounded by \(2W_R\), and \(\sum_iq_i<\infty\). Dominated convergence over time and the summable coordinate weights passes the integrated formulas; alternatively nonnegativity suffices for the left-side upper bound after successive finite cutoffs. The field-independent \(F_i\) bound is obtained through the same free-domain DSS passage. The finite free-box source satisfies \(F_{i,\Lambda}\le F_i\le\lambda_R\) with the original noise rates, so the choice \(\rho=1\) remains valid at every stage.

For FNC7, first use the finite NW bound. At fixed \(R,t\), complete native sets and the actual comparison components have their respective original limiting laws. Finite observation likelihoods are conditional expectations of the genuine full likelihood FNC5, so their squared norms increase to \(\Xi_C(t)\). With \(\Xi_C\ge1\), the GX original-law bound pays the limiting expectation; one does not infer actual likelihood convergence from Gaussian covariance convergence. This is the same fixed-scale, original-law extension used in GN and GX, followed by the elementary estimate in Section 2.

Finally, FNC21 and conditional-expectation contraction pay every scalar/vector tail truncation and every fixed posterior moment. A finite family of rational times is kept through each inner limit before its countable supremum is taken. Only after all these fixed-\(R\) objects and estimates exist does \(R\) tend along the prescribed SQ list. The conclusion with \(\delta_R\to0\) uses that same list; it does not intersect separately selected sparse lists or claim an all-real-scale Binder bound.

## 8. Contribution, remaining lower estimate and source boundary

The adopted quantitative starting point is the already published DX22 fixed-positive-dose bound, independently reconstructed as FNC8 by inserting GX's true complete-output likelihood budget into NW16. The additional squared-drift estimate in FNC14 and FNC15--FNC16 give an integrated response estimate for the actual difference of native/background conditional covariances. FNC19 retains the drift of the smaller-filtration posterior and upgrades the existing NPR Lipschitz, scalar-law, fixed-moment and compact-coordinate mechanisms to the supremum over a common positive-time interval. These complete posterior-process estimates, rather than FNC8--FNC10, are the new conclusions of this manuscript. FNC16 concerns the difference between \(\mathcal K_t\)- and \(\mathcal G_t\)-conditional target covariances; it is not the sufficient field-dependent deletion-likelihood integral left open in DX's EH discussion.

The next mathematical input would have to be a positive lower bound in this very experiment. Examples are a scale-uniform positive \(J_R(t_0)/V_R\) at one fixed \(0<t_0\le t_*\), a positive normalized integral on the left of FNC16, or a positive decision or Lipschitz posterior discrepancy covered by FNC19/FNC22. Their existence remains unproved. The lower bound cannot be imported from an independent plane mask, a collision-conditioned current, the complete augmented component alone, or a same-spin current construction not defined here. These results also do not control the pointwise zero-time curvature, its conditional third tensor, arbitrarily large Gaussian strengths, raw-record total variation, or growing polynomial degree.

The complete original problem additionally requires a fixed pure-power amplitude, full-mesh convergence and uniqueness, non-Gaussianity, and the stated Möbius covariance. None follows from collapse of a hypothesized branch's native information. The present process theorem narrows the admissible witness after DX has already removed the fixed-dose additive floor, while preserving these open obligations.

All peer sources below were read from the fixed snapshot 859a3c951396457ab5c9139b4f4fe0d29161fcdc. The GX theorem was originally published in unit 3.3.2's batch 66 at e76467d5a6175214f95206943c43c9bf968512b2.

| Source | Actual use and reading boundary |
| --- | --- |
| [DX: actual original-current output chi-square](https://github.com/TheorySwampland/ising-model/blob/859a3c951396457ab5c9139b4f4fe0d29161fcdc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/actual-original-current-output-chi-square.md) and [its review](https://github.com/TheorySwampland/ising-model/blob/859a3c951396457ab5c9139b4f4fe0d29161fcdc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-actual-original-current-output-chi-square.md) | Late intake after the initial FNC proof/review: the complete DX main was read from the exact pinned cache, Git blob `e6a2eb5c559ad743bced97f962c72803c5cc36f1`; the review's opening scope and complete-output/native sections, including RDX18--RDX22, were directly read. DX22 already gives FNC8, and the following paragraph already gives FNC10; its finite-pin/query passage also precedes this manuscript. This is an attribution correction for an existing result, not a new publication claim or a fresh review of all DX ancestors. |
| [GX: Gaussian-reference gluing for actual deletion likelihoods](https://github.com/TheorySwampland/ising-model/blob/859a3c951396457ab5c9139b4f4fe0d29161fcdc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-reference-gluing-actual-deletion-likelihoods.md) | Complete main manuscript read and its Gaussian \(L^4\), true-denominator gluing, GE averaging, original-current and complete-output passages reconstructed. FNC6 uses GX19--20 with exactly its DO assumptions and SQ list. The underlying DO/FO/MG/BD/ID proofs were not all freshly re-audited here. |
| [GE: static exponential covariance-deletion tail](https://github.com/TheorySwampland/ising-model/blob/859a3c951396457ab5c9139b4f4fe0d29161fcdc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/static-exponential-covariance-deletion-tails.md) | Complete main manuscript read. Its weak-\(L^2\) split, pointwise original-current mean input, exponential first-moment tail and fixed-scale scope checked. Used to assess GX's assumption, not substituted for a posterior-field estimate. |
| [NW](native-witness-response.md) | Its actual likelihood, NW16--NW19 and original three-law conventions are explicit adopted inputs; these proof sections and the fixed-source passage were reread. Its broader specified-hit drift conjecture is not used. |
| [GN](native-gain-response.md) | GN7--GN14 and GN28--GN29, the DSS conditional bound, and fixed-scale passage reread. FNC13--FNC15 rederive the two-filtration calculation while retaining the additional squared-drift control. Its zero-time curvature is not a premise. |
| [NPR](nonlinear-prediction-response.md) and [its review](review-nonlinear-prediction-response.md) | Both read completely. The ordered pin contraction and original hard native bound, ordinary Wick tail, CDF smoothing, clipping and finite-net method are explicitly credited and rederived in the positive-time background. The original NP/HP/NA/SV ancestry retains its stated fixed-source scope rather than becoming a new blanket primary-source certification. |

An author-only finite calibration was actually executed with exact Fraction arithmetic through uv run. The graph was the four-cycle with successive \(\tanh J\) values \(1/3,2/5,1/4,1/5\), source \(b=(1,2,3,1)\), and rates \(q_i=b_i/\max_jF_j\), where \(F\) was computed in its original zero-field law. The three tanh-field arrays were zero, \((1/4,-1/3,1/5,-1/6)\), and \((3/4,-2/3,1/2,0)\). All sixteen pin sets were used. Direct sums over the sixteen spin states checked forty-eight covariance identities \(E\sum q_i a_i^2-\sum q_i c_i^2=\mathcal B-2E[Z\beta]\), the entrywise \(R_{ij}\) sign, \(0\le E[Z\beta]\le J\), and \(E\beta^2\le J\). The three one-Lipschitz tests \(|x|\), \(\operatorname{clip}_{[-3,3]}x\), and \(|x-1|\) added 144 exact background contraction, covariance-slope, and squared-drift checks. All passed. The earlier stdin execution did not leave a script file. A saved reproducible rerun of these same fixtures is now provided as [the exact calibration script](../check/fixed_dose_native_collapse_exact.py) and [its actually executed result](../check/fixed_dose_native_collapse_exact_result.json). This calibrated finite algebra only; it did not integrate a Gaussian output, enumerate currents, or establish a scaling theorem.

No calibration replaces GX's original infinite-model hypotheses or the missing positive witness. The author task wrote this new manuscript and its two new calibration artifacts; existing unit files and peer files were not changed.
