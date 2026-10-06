# Thermal reconstruction from an increasing noisy bulk record

Date: 2026-10-06. A posterior FKG comparison gives a quantitative energy-recovery bound for the actual Gaussian observation channel. In the strict critical power range, a natural bulk strength \(\alpha_N\gg N^p\) suffices to reconstruct the complete weak thermal experiment in total variation through one critical posterior kernel. The precision at each observed spin can still tend to zero. The argument uses the accepted [energy exponential and tail estimates](native-energy-independence.md), but has no Gaussian-limit premise. The complete proof passes the [fresh independent review](thermal-noise-reconstruction-review.md).

The [fixed-strength noisy-record theorem](thermal-noisy-record.md) concerns a different limit regime. The present bound supplies no Gaussian likelihood estimate at the increasing strengths used for reconstruction, and does not make the energy variance vanish.

## Finite posterior comparison

Let \(P\) be a ferromagnetic pair-Ising law, allowing arbitrary external fields and hidden spins. The same argument applies to a free infinite-volume law by exhaustion. Let a real observable \(F\) depend on finitely many spins indexed by \(J\), and suppose
\[
 |F(\sigma^{i,+})-F(\sigma^{i,-})|\le2\ell_i,
 \qquad \ell_i\ge0,\quad i\in J.
 \tag{1}
\]
Observe every site with \(\ell_i>0\) through
\[
 Y_i=\sqrt{s_i}\,\sigma_i+\xi_i,\qquad s_i>0,
 \tag{2}
\]
with independent standard Gaussian noises. Extra observed coordinates are permitted. Put \(A=\sum_{i\in J}\ell_i\sigma_i\), omitting zero coefficients.

For every output \(y\), the posterior spin law is the original pair ferromagnet tilted by the site fields \(\sqrt{s_i}y_i\). The terms \(-s_i\sigma_i^2/2\) are constant. Hence this actual posterior is FKG, even though its added fields may have either sign. In the infinite-volume case, take the free exhaustion at fixed finite record and fixed \(y\); the finite field tilt is bounded at that fixed \(y\), and the FKG inequalities pass to the limit.

Both \(A+F\) and \(A-F\) are increasing, by (1). Posterior FKG therefore implies
\[
 0\le\operatorname{Cov}_P(A+F,A-F\mid Y)
   =\operatorname{Var}_P(A\mid Y)-\operatorname{Var}_P(F\mid Y).
 \tag{3}
\]
The linear estimator \(\widehat A(Y)=\sum_i\ell_iY_i/\sqrt{s_i}\) has error equal to a sum of independent noises. Conditional expectation minimizes mean-square error, so
\[
 \boxed{\quad
 E_P\operatorname{Var}_P(F\mid Y)
 \le E_P\operatorname{Var}_P(A\mid Y)
 \le E_P(A-\widehat A)^2
 =\sum_i\frac{\ell_i^2}{s_i}.
 \quad}
 \tag{4}
\]
No bond-covariance inequality under signed fields is used. The finite lemma needs neither a critical covariance estimate nor a Gaussian scaling hypothesis.

## Critical energy recovery

Let \(P_c\) be the actual infinite-volume free critical Ising state on \(\mathbb Z^3\). Assume only
\[
 G_c(z)\le C(1+|z|)^{-p},
 \qquad 1<p<\frac32,
 \qquad \chi_N=N^{3-p}.
 \tag{5}
\]
For a signed profile \(|b_{N,e}|\le B\), supported on bonds with endpoints in one fixed macroscopic box \(I_N\), define the original critically centered energy
\[
 E_N(b)=\frac1{\chi_N}\sum_{e=uv}b_{N,e}
                 [\sigma_u\sigma_v-G_c(u-v)].
 \tag{6}
\]
Use the complete record on \(I_N\) with common precision
\[
 s_N=\frac{\alpha}{\chi_N},\qquad
 Y_{N,i}=\sqrt{s_N}\,\sigma_i+\xi_i.
 \tag{7}
\]
All selected energy endpoints are observed. The profile may depend on \(N\) and need not be smooth.

Flipping \(\sigma_i\) changes (6) by at most \(2\ell_i\), where
\[
 \ell_i=\frac1{\chi_N}\sum_{e\ni i}|b_{N,e}|.
\]
There are at most six incident bonds. Cauchy--Schwarz and counting each bond twice give
\[
 \sum_i\ell_i^2
 \le\frac{12}{\chi_N^2}\sum_e b_{N,e}^2.
\]
Thus (4) proves the quantitative bound
\[
 \boxed{\quad
 E_c\operatorname{Var}_c(E_N(b)\mid Y_N)
 \le\frac{12}{\alpha\chi_N}\sum_e b_{N,e}^2
 \le C\frac{N^p}{\alpha}.
 \quad}
 \tag{8}
\]
The first inequality is finite and remains valid for every \(\alpha>0\). The second constant depends only on the common profile bound and support box. The critical power assumption enters the later uniform exponential estimates; the algebraic comparison itself uses only the displayed normalization.

In particular, choose
\[
 \alpha_N=N^pL_N,\qquad
 L_N\longrightarrow\infty,\qquad
 L_N=o(N^{3-2p}).
 \tag{9}
\]
Then the residual energy variance is \(O(L_N^{-1})\), while each spin is observed with precision
\[
 s_N=N^{2p-3}L_N\longrightarrow0.
 \tag{10}
\]
For example \(L_N=\log(2+N)\) is permitted. Thus recovery does not require reliable decoding of individual spins.

## Thermal Fisher information

The posterior comparison also controls an actual thermal derivative. Fix \(N,b\), and let \(P_t\) have density proportional to \(e^{tE_N(b)}\) with respect to a reference Ising law. Along every interval on which the resulting pair couplings remain ferromagnetic, the full score is \(E_N(b)-E_tE_N(b)\). The output score of the unchanged Gaussian channel is its conditional mean given \(Y_N\). Consequently
\[
 \begin{aligned}
 \mathcal I_{\rm full}(t)&=\operatorname{Var}_t(E_N(b)),\\
 \mathcal I_{\rm out}(t)&=
       \operatorname{Var}_t(E_t[E_N(b)\mid Y_N]),\\
 0\le\mathcal I_{\rm full}(t)-\mathcal I_{\rm out}(t)
      &=E_t\operatorname{Var}_t(E_N(b)\mid Y_N)
        \le\frac{12}{\alpha\chi_N}\sum_e b_{N,e}^2.
 \end{aligned}
 \tag{11}
\]
At each fixed \(N\), the compact energy is bounded, so differentiation of the density and its finite-dimensional output marginal is legitimate. Equation (4) applies to each actual prior \(P_t\); the bound is independent of the added fields or thermal parameter as long as ferromagnetism remains. No Gaussian limit or energy exponential estimate is needed for this finite identity and bound.

## Complete thermal reconstruction

Retain the observation channel (7), and let
\[
 P_{N,\lambda}^{b}(d\sigma)
   =D_{N,\lambda}^{b}(\sigma)P_c(d\sigma),\qquad
 D_{N,\lambda}^{b}=\frac{e^{\lambda E_N(b)}}{Z_{N,\lambda}^{b}},
 \qquad Z_{N,\lambda}^{b}=E_ce^{\lambda E_N(b)}.
 \tag{12}
\]
This is the actual free state with couplings \(\beta_c+\lambda b_{N,e}/\chi_N\), with the energy still centered at its original critical mean.

Let \(W_N(dy\mid\sigma)\) denote the Gaussian channel and work on the joint reference space
\[
 \mathbb P_{N,0}(d\sigma,dy)=P_c(d\sigma)W_N(dy\mid\sigma).
\]
Write \(K_N^c(d\sigma\mid y)\) for the critical posterior kernel. Draw \(y\) from the actual perturbed output marginal \(P_{N,\lambda}^{b,Y}\), then draw the full spin configuration from this one critical kernel:
\[
 \widehat{\mathbb P}_{N,\lambda}^{b}(d\sigma,dy)
       =K_N^c(d\sigma\mid y)P_{N,\lambda}^{b,Y}(dy).
 \tag{13}
\]
The kernel depends on the critical state and observation channel, but not on \(b\) or \(\lambda\). The actual perturbed joint law
\(\mathbb P_{N,\lambda}^{b}=P_{N,\lambda}^{b}W_N\) has density \(D_{N,\lambda}^{b}(\sigma)\) relative to \(\mathbb P_{N,0}\); the reconstructed joint law (13) has density \(E_0[D_{N,\lambda}^{b}\mid Y_N]\). Keeping this joint space is essential: the latter conditional expectation is a function of the noisy record, not directly a spin-space density.

For a centered \(E\in L^2(\mathbb P_{N,0})\), put \(m=E_0[E\mid Y_N]\) and \(r=\|E-m\|_2\). The elementary conditional-projection estimate used in [thermal grid localization](thermal-grid-localization.md#reconstruction-in-total-variation) applies to any sigma-field, including that of this stochastic record:
\[
 \begin{aligned}
 \|\mathbb P_\lambda-\widehat{\mathbb P}_\lambda\|_{\rm TV}
 &=\frac{E_0|e^{\lambda E}-E_0[e^{\lambda E}\mid Y_N]|}
          {2E_0e^{\lambda E}}\\
 &\le 2|\lambda|\,r\,
       \frac{(E_0e^{2\lambda E})^{1/2}}{E_0e^{\lambda E}}.
 \end{aligned}
 \tag{14}
\]
Indeed, conditional \(L^1\) contraction bounds the numerator by \(2E_0|e^{\lambda E}-e^{\lambda m}|\). The exponential mean-value inequality, Cauchy--Schwarz, and conditional Jensen bound this by a constant times \(|\lambda|r(E_0e^{2\lambda E})^{1/2}\). The coefficient \(2\) in (14) is a valid upper bound. Critical centering gives \(E_0e^{\lambda E}\ge1\).

The accepted native energy theorem supplies \(E_ce^{2\lambda E_N(b)}\le C\) uniformly over the stated signed compact profiles for \(|\lambda|\le\eta\), with sufficiently small fixed \(\eta>0\). If \(b\ge0\), its all-strength negative estimate gives the same uniform bound for \(\lambda\in[-T,0]\), for every fixed \(T<\infty\) and all sufficiently large \(N\). These parameter ranges are eventually ferromagnetic. Combining (8) and (14) yields
\[
 \boxed{\quad
 \|\mathbb P_{N,\lambda}^{b}
             -\widehat{\mathbb P}_{N,\lambda}^{b}\|_{\rm TV}
 \le C|\lambda|\left(\frac{N^p}{\alpha}\right)^{1/2}.
 \quad}
 \tag{15}
\]
The same bound holds for their full spin-configuration marginals by projection. It is uniform over the bounded profile class and the stated parameter ranges. At the strengths (9), the error is \(O(L_N^{-1/2})\). Thus one parameter-independent critical posterior reconstructs every experiment in that class from its actual output law.

## Decaying profile

There is a finite-record extension to the accepted profile class
\[
 |b_{N,\{x,x+e_\nu\}}|
       \le B(1+|x|/N)^{-m},\qquad m>3.
 \tag{16}
\]
Choose \(3<m_0<m\), and let \(b_N^{(R)}\) keep anchors in \(\Lambda_{RN}\). Observe all its bond endpoints in \(\Lambda_{RN+1}\), at the same precision \(\alpha/\chi_N\). This is a finite record at every \(N,R\).

The squared coefficient sum obeys \(\sum_e(b_{N,e}^{(R)})^2\le C N^3\), with a constant independent of \(R\). Apply (8) to \(E_N(b^{(R)})\). The accepted weighted energy tail estimate gives
\[
 \|E_N(b)-E_N(b^{(R)})\|_2
       \le C\varepsilon_R,\qquad
 \varepsilon_R=(1+R)^{-(m-m_0)}.
\]
Projection contraction therefore proves, for this finite record,
\[
 \left\|E_N(b)-E_c[E_N(b)\mid Y_{N,R}]\right\|_2
       \le C\left[
            \left(\frac{N^p}{\alpha}\right)^{1/2}
                    +\varepsilon_R\right].
 \tag{17}
\]
Apply (14) to the original full energy \(E_N(b)\), using its accepted weighted exponential moment. The reconstruction (13) uses the actual output marginal of the full decaying-profile perturbation, not a truncated thermal law. Its joint and spin-marginal total-variation error is
\[
 \boxed{\quad
 C|\lambda|\left[
       \left(\frac{N^p}{\alpha}\right)^{1/2}
                    +\varepsilon_R\right].
 \quad}
 \tag{18}
\]
Small signed parameters and every bounded interval of weakening parameters have the same scope as before. Taking \(\alpha_N=N^pL_N\) as in (9) and any \(R_N\to\infty\) makes both errors vanish while retaining finitely many noisy coordinates at each \(N\). Absolute summability at fixed \(N\) identifies the full thermal density by free exhaustion; the stochastic tail estimate in (17), rather than a uniform deterministic interaction tail, justifies the scaling conclusion.

## Relation to fixed-strength observation

The result is an actual increasing-strength reconstruction theorem. It does not require a Gaussian spin limit, a positive limiting energy variance, or a pointwise estimate on bond covariances under signed posterior fields. Posterior FKG is used only on the two increasing functions in (3).

Under the hypothetical Gaussian branch, the earlier fixed-strength theorem makes every covered finite energy vector asymptotically uninformative to the complete bounded-region record when \(\alpha\) is fixed. Here \(\alpha_N/N^p\to\infty\). No quantitative Gaussian-likelihood control in this increasing regime has been proved, so the two results do not contradict one another. They leave open energy vanishing, a scale-uniform positive source response, and Gaussian exclusion.
