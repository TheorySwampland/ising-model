# Relative root-mass propagation in the full Gaussian experiment

2026-10-09 UTC. Ising 3.3.5, development47 author checkpoint. Authors: complex_strip_author and root; same_component_moment_check41 supplied local author-side checking. Proposed canonical destination: work/root-mass-relative-propagation.md. This is an unfrozen author manuscript, with no complete independent review of this manuscript. All earlier frozen files remain unchanged.

The new finite estimate is a relative bound on the exact nonisolated-root drift from MS: its coefficient is at most \(2\alpha\), with a sharp universal factor two. It gives a conditional lower propagation bound and a small-time improvement of the original squared-mean score payment. We then pass those conclusions, and MS's conditional identity, to the prescribed critical free state, its full Gaussian source, and the complete countable Gaussian record at each fixed real scale. The existing original-current law and its complete-record exhaustion are credited to DE and its FE/ID inputs. The full moving Hessian/Gram budget RP5, a positive macroscopic fourth amplitude, and the original non-Gaussian conformal-limit problem remain **OPEN**.

## 1. Finite objects, adaptation, and the previously paid identity

Let the initial law be the zero-field Ising model on a finite graph with vertex set \(\Lambda\) and finite ferromagnetic couplings. Keep a nonnegative full source \(X=\sum_xw_x\sigma_x\), \(V=E_0X^2\), \(F_i=E_0[X\sigma_i]\), and nonnegative observation rates \(q_i\), extended by zero at unobserved vertices. The source is not restricted to the observation set. Assume
\[
 q_iF_i\le\alpha w_i\quad\hbox{for every }i,
 \qquad 0\le\alpha<\infty .
 \tag{RM1}
\]
One may use the smallest such \(\alpha\); the original adaptation gives \(\alpha\le1\). A zero \(w_i\) in RM1 is not a permitted division. It requires \(q_iF_i=0\). Define the effective observed block by \(I_*=\{i:q_i>0,\ F_i>0\}\). If this block is empty all source-dependent changes below are zero, and \(\alpha=0\) may be used.

At a real field \(h\), write \(m_i=E_h\sigma_i\), \(C_{ij}=\operatorname{Cov}_h(\sigma_i,\sigma_j)\), \(v_k=1-m_k^2\), and \(c_i=\operatorname{Cov}_h(X,\sigma_i)\). For a fixed root \(k\) with \(F_k>0\), let \(\mathcal Q_k=\mathcal Q_{X,k}\) be NL's original source-plus-vacuum complete-root-component law. Its source endpoint has weight \(w_xG_{xk}/F_k\), with repeated physical root retained when \(x=k\). Set
\[
 r_C(h)=\frac{Z_{\Lambda\setminus C}(h)}{Z_\Lambda(h)},\quad
 R_C(h)=\frac{r_C(h)}{r_C(0)},\quad
 \phi_k(C)=\mathbf1_{\{C\ne\{k\}\}},\quad
 p_k=E_{\mathcal Q_k}\phi_k .
 \tag{RM2}
\]
For every finite domain \(U\), its partition function \(Z_U\) uses normalized counting measure \(2^{-|U|}\). The complement removes the vertices and incident interactions. Its spin means are extended by zero on the removed vertices. Thus \(\delta_i^C=m_i^{\Lambda\setminus C}-m_i\) is unambiguous. Put
\[
 r=r_{\{k\}},\qquad S_k=w_kr^2,\qquad
 A_k=c_k-S_k
     =F_kE_{\mathcal Q_k}[R_C^2\phi_k],\qquad
 a_k=A_k(0)=F_kp_k .
 \tag{RM3}
\]
In particular \(0\le S_k\le c_k\). These equalities, the singleton coefficient \(w_k\), and the unchanged component law are the prior NL/NW/MS identities.

The actual experiment samples one spin configuration from the initial law and independent Brownian motions, then observes
\[
 dO_i(u)=\sqrt{q_i}\sigma_i\,du+dB_i(u),\qquad
 h_i(u)=\sqrt{q_i}O_i(u).
 \tag{RM4}
\]
Let \(\mathcal F_u\) be its complete observation filtration. The actual innovations \(W_i=O_i-\int_0^\cdot\sqrt{q_i}m_i(h(u))\,du\) give the previously proved MS identity
\[
 \begin{aligned}
 dA_k&=\sum_i\beta_{ki}\,dW_i-K_k\,du,\\
 \beta_{ki}
 &=\sqrt{q_i}\{\kappa_{3,h}(X,\sigma_k,\sigma_i)
                         -2S_k\delta_i^{\{k\}}\}
  =2F_k\sqrt{q_i}\,
       E_{\mathcal Q_k}[R_C^2\phi_k\delta_i^C],\\
 K_k&=q_kv_kA_k+
        \sum_{i\ne k}q_i\{c_iC_{ki}
                         +S_k(\delta_i^{\{k\}})^2\}\ge0 .
 \end{aligned}
 \tag{RM5}
\]
The full source and the actual shared output law in this formula are fixed. The expectation over \(\mathcal Q_k\) occurs before any square. MS and RV28 also give
\[
 0\le A_k(h)\le a_kv_k(h)\le a_k,\qquad
 E\!\left[A_k(T)+\int_s^T K_k(u)\,du
                    \,\middle|\,\mathcal F_s\right]=A_k(s),
 \tag{RM6}
\]
and, from time zero,
\[
 E\int_0^T\|\beta_k(u)\|_2^2\,du
 \le a_k\{a_k-EA_k(T)\}.
 \tag{RM7}
\]
These are inputs, not new claims of the present manuscript. The new estimate controls their \(K_k\) from above by the same \(A_k\).

## 2. A deletion-versus-marginal chi-square payment

On \(I_*\), put \(G_{ij}=E_0\sigma_i\sigma_j\) and
\(\mathsf C_0=(\sqrt{q_iq_j}G_{ij})\). With \(f_i=\sqrt{q_i}F_i>0\),
\[
 (\mathsf C_0f)_i
 =\sqrt{q_i}\sum_{j\in I_*}q_jF_jG_{ij}
 \le\alpha\sqrt{q_i}\sum_xw_xG_{ix}
 =\alpha f_i .
 \tag{RM8}
\]
The nonnegative symmetric Schur test gives \(\rho:=\|\mathsf C_0\|_{\rm op}\le\alpha\). [DSS Corollary 1.3](https://arxiv.org/html/2107.09243v3) gives \(0\le C_{ij}(h)\le G_{ij}\) for every real field, where the lower sign is FKG. Consequently the weighted posterior covariance is PSD and has norm at most \(\rho\) on this effective block. This uses PSD of a covariance, and does not assert PSD for a difference of two covariances.

If \(F_i=0\), no positive-coupling path connects \(i\) to the source support: the elementary path lower bound for \(G\) proves the contrapositive. The corresponding source-free connected component factorizes under every field. Its coordinates contribute neither \(c_i\) nor \(\delta_i^{\{k\}}\). Their actual observations can remain in the filtration; no source-dependent term is lost by using \(I_*\) in the operator bound.

Fix \(h\), and write
\[
 H_k(\sigma_{\ne k})=h_k+\sum_{j:j\sim k}J_{kj}\sigma_j,\qquad
 \nu=\mu_{\Lambda\setminus\{k\},h},\qquad
 \pi=(\mu_{\Lambda,h})_{\ne k}.
\]
Here \(\nu\) is the deleted-root spin law and \(\pi\) is the rest marginal of the full posterior. Normalized spin summation gives
\[
 r=\{\nu(\cosh H_k)\}^{-1},\qquad
 \frac{d\pi}{d\nu}=r\cosh H_k,\qquad
 L:=\frac{d\nu}{d\pi}=\frac1{r\cosh H_k}.
 \tag{RM9}
\]
These are two expressly defined rest-spin laws at the same field. They are not replacements for the actual output law or for \(\mathcal Q_k\).

Since \(\pi L=1\), the exact chi-square identity and the total-variance formula give
\[
 \begin{aligned}
 r^2\{1+\chi^2(\nu\Vert\pi)\}
 &=r^2\pi(L^2)=r\,\nu(\operatorname{sech}H_k)\\
 &=E_h[\operatorname{Var}_h(\sigma_k\mid\sigma_{\ne k})]
 \le v_k .
 \end{aligned}
 \tag{RM10}
\]
In particular \(v_k-r^2\ge0\). Write \(s_i=\sqrt{q_i}\sigma_i\), and let \(\delta_{\rm out}\) denote the vector
\((\sqrt{q_i}\delta_i^{\{k\}})_{i\in I_*,\,i\ne k}\). For any real unit vector \(u\), including signed coordinates, Cauchy--Schwarz under \(\pi\) gives
\[
 (u\cdot\delta_{\rm out})^2
 =\{\pi[(L-1)(u\cdot s_{\rm out}
                         -\pi(u\cdot s_{\rm out}))]\}^2
 \le\chi^2(\nu\Vert\pi)\operatorname{Var}_{\pi}(u\cdot s_{\rm out})
 \le\rho\,\chi^2(\nu\Vert\pi).
\]
Taking the supremum over \(u\) and using RM10 proves the new payment
\[
 \boxed{\quad r^2\|\delta_{\rm out}\|_2^2
                  \le\rho(v_k-r^2).\quad}
 \tag{RM11}
\]
The conditional-variance argument proves this directly; no two-spin cosh comparison or new external correlation theorem is needed for RM10.

Keep the same nonnegative difference
\[
 D_k=w_k(v_k-r^2),\qquad
 A_k=D_k+\sum_{x\ne k}w_xC_{kx},\qquad 0\le D_k\le A_k.
 \tag{RM12}
\]
DSS gives \(0\le c_i\le F_i\). Applying RM1 to the covariance part of RM5 and RM11 to its singleton part yields
\[
 \begin{aligned}
 K_{\rm cov}
   &:=\sum_{i\ne k}q_ic_iC_{ki}
       \le\alpha\sum_{x\ne k}w_xC_{kx}
       =\alpha(A_k-D_k),\\
 K_{\rm sing}
   &:=w_kr^2\sum_{i\ne k}q_i(\delta_i^{\{k\}})^2
       \le\rho D_k\le\alpha D_k .
 \end{aligned}
 \tag{RM13}
\]
The sum over all source sites in the first line includes any unobserved ones. Retaining the same \(D_k\) in both lines is essential. Therefore
\[
 \boxed{\quad
 0\le K_k-q_kv_kA_k\le\alpha A_k,\qquad
 0\le K_k\le(\alpha+q_kv_k)A_k
          \le(\alpha+q_k)A_k\le2\alpha A_k .
 \quad}
 \tag{RM14}
\]
For the last inequality, \(F_k\ge w_k\); if \(w_k>0\), RM1 implies \(q_k\le\alpha w_k/F_k\le\alpha\), and if \(w_k=0<F_k\), RM1 forces \(q_k=0\). An unobserved root simply has \(q_k=0\).

## 3. Conditional propagation, score improvement, and sharpness

Write \(b_k=\alpha+q_k\). RM6 and RM14 bound the stochastic-integral parts of the integrating-factor processes on each finite time interval, so those parts are true martingales; the processes themselves have the indicated sub/supermartingale drifts. Applying RM14 to RM5 gives
\[
 \boxed{\quad
 e^{-b_k(T-s)}A_k(s)
 \le E[A_k(T)\mid\mathcal F_s]\le A_k(s),
 \qquad 0\le s\le T<\infty .
 \quad}
 \tag{RM15}
\]
More precisely, retaining the random root variance gives
\[
 e^{-\alpha(T-s)}A_k(s)
 \le E\!\left[
    e^{q_k\int_s^T v_k(u)\,du}A_k(T)
       \,\middle|\,\mathcal F_s\right]
 \le A_k(s).
 \tag{RM16}
\]
Indeed \(e^{q_k\int_0^u v_k}A_k(u)\) has drift between minus \(\alpha\) times itself and zero. RM15 follows also by bounding \(v_k\le1\). An unconditional scalar variance estimate from the zero-field initial law is not being substituted for this conditional assertion.

Combining RM7 with RM15 at \(s=0\), and then using RM5's exact source-current score, proves
\[
 \begin{aligned}
 E\int_0^T K_k(u)\,du
   &\le a_k(1-e^{-b_kT}),\\
 E\int_0^T\|\beta_k(u)\|_2^2\,du
   &\le a_k^2(1-e^{-b_kT}),\\
 E_{\rm actual}\int_0^T\sum_iq_i
   \left(E_{\mathcal Q_k}[R_C(h(u))^2
                 \phi_k(C)\delta_i^C(h(u))]\right)^2du
   &\le\frac{p_k^2}{4}(1-e^{-b_kT})
     \le\frac{p_k^2}{4}\min(1,b_kT).
 \end{aligned}
 \tag{RM17}
\]
The time factor occurs once, not squared. The integral to infinity remains bounded by \(p_k^2/4\), as already supplied by MS. The new conclusion is the explicit relative propagation and the small-time improvement. If \(p_k=0\), \(A_k,\beta_k,K_k\) vanish while \(c_k=S_k\) may not. If \(F_k=0\), the undivided source identities are zero and no normalized \(\mathcal Q_k\) is assigned.

The universal factor two in RM14 cannot be lowered. Take two spins with coupling \(J>0\), \(\theta=\tanh J\in(0,1)\), \(w_1=w_2=1\), and \(q_1=q_2=\alpha/(1+\theta)\), with \(0<\alpha\le1\). Then
\[
 F_1=F_2=1+\theta,\quad V=2(1+\theta),\quad
 \rho=\alpha,\quad r_{\{1\}}(0)^2=1-\theta^2,\quad
 a_1=\theta(1+\theta),\quad p_1=\theta .
\]
All zero-field scores vanish, so RM5 gives
\[
 K_1(0)=2\alpha\theta,\qquad
 \frac{K_1(0)}{A_1(0)}=\frac{2\alpha}{1+\theta}\longrightarrow2\alpha
       \quad(\theta\downarrow0).
 \tag{RM18}
\]
At \(\alpha=1\) this is the graph's original calibration \(q=w/\lambda\), \(\lambda=1+\theta\). The ratio is taken only for \(\theta>0\); at \(\theta=0\) both numerator and denominator are zero. This proves sharpness of a universal drift coefficient, and is not a counterexample to an averaged fourth-order budget.

## 4. The existing original current law and its full-source use

Fix a real \(R\ge1\) before every outer-volume or observation limit. In the prescribed critical free state \(\mu=\mu_{\beta_c}^{f}\) on \(\mathbb Z^3\), keep exactly
\[
 w_i=e^{-|i|^2/(2R^2)},\quad W=\sum_iw_i,\quad
 X=\sum_iw_i\sigma_i,\quad
 \lambda=\sum_iw_iG(i),\quad q_i=w_i/\lambda,\quad
 F_i=\mu(X\sigma_i),\quad V=\mu(X^2).
 \tag{RM19}
\]
The already established [DE20](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-response.md)/FD22 Gaussian positive-spectral argument gives \(0<F_i\le\lambda\), \(\lambda\ge1\), \(V>0\), and hence \(q_iF_i\le w_i\). The same fixed \(q\) is used in all finite free boxes, where \(F_i^H\le F_i\). We never choose a box-dependent \(\lambda_H\). Also \(\sum_iq_i<\infty\) and \(\sum_i\sqrt{q_i}<\infty\). These summability facts follow directly from the Gaussian weights and do not use a pure-power susceptibility law.

The original law \(\mathcal Q_{X,k}\) and its fixed-\(R\) complete-record convergence already occur in own DE Section 6, via peer FE and ID. This manuscript does not construct a new current law. To identify the law precisely, ID13's original ordered pair-plus-vacuum experiment first chooses \((x,y)\) with weight \(w_xw_yG_{xy}/V\), then one current with sources \(\{x,y\}\) modulo parity and one independent vacuum current. The complete positive-union component retains repeated physical marks. Conditioning the **second ordered endpoint** on \(y=k\) has probability
\[
 \Pr(y=k)=\frac{w_kF_k}{V}>0,
 \qquad
 \Pr(x=z\mid y=k)=\frac{w_zG_{zk}}{F_k}.
 \tag{RM20}
\]
This is exactly \(\mathcal Q_{X,k}\). Conditioning both endpoints on \(k\) would be a different law. The full Gaussian profile supplies summable tuple weights, not infinitely many simultaneous physical mark slots.

For clarity about the retained exhaustion input: [FE15--18](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-source-current-exhaustion.md) give local full-count convergence and total variation of the complete finitely marked records for exactly two currents. [ID4--5 and ID10--13](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md) give the finite-hole free spin/current laws using a positive finite interaction-removal or edge-zero event, and pass summable marked mixtures by first truncating their tuple list. Those proofs, their complete reviews and source audits were freshly read here. The needed qualitative current finiteness is also stated for finite-source two-current laws in [ADC Section 3.2, footnote 3](https://arxiv.org/html/1912.07973v4); the official primary statement was checked. Its four-dimensional scaling-limit theorem is not used. The actual critical-state scope is retained, with [ADS Corollaries 1.4--1.5](https://arxiv.org/html/1311.1937v3) checked at their original three-dimensional nearest-neighbor scope. No new infrared decay estimate is adopted.

Consequently the full record of \(C\) under the finite-box \(\mathcal Q_{X_H,k}^{H}\) converges in total variation to the same \(\mathcal Q_{X,k}\), and \(C\) is finite almost surely. In particular \(\phi_k(C)=\mathbf1_{\{C\ne\{k\}\}}\) is one ambient-independent record event, so its probability passes. This is an old current-law interface being used for a new field-dependent observable. The source \(X_H=\sum_{x\in H}w_x\sigma_x\) is only a finite-volume approximation to the fixed full \(X\), with deterministic error controlled by the original source tail.

## 5. Normalized tilts and the complete actual Brownian record

For each finite \(C\), let \(\mu_{-C}^{f}\) be the exact induced-complement free state from ID4--5. For \(h\in\ell^1(\mathbb Z^3)\), define
\[
 M(h)=\mu(e^{\sum_i h_i\sigma_i}),\qquad
 M_C(h)=\mu_{-C}^{f}(e^{\sum_{i\notin C}h_i\sigma_i}),\qquad
 R_C(h)=M_C(h)/M(h).
 \tag{RM21}
\]
Both expectations are finite and positive, and
\(e^{-2\|h\|_1}\le R_C(h)\le e^{2\|h\|_1}\), uniformly in the finite set \(C\). These are normalized spin expectations, not infinite partition-function quotients. Their finite-volume versions are exactly the ratios in RM2. Fixed-coordinate derivatives are bounded by constants times \(e^{2\|h\|_1}\), independently of \(C\). The deleted state is the fresh induced-complement kernel used in these expectations, not the conditional law of the original spin given its current component.

For fixed finite \(C\), finite-hole spin convergence passes \(M_C\), \(M\), the full-source covariance, and every fixed-coordinate derivative: first truncate the \(\ell^1\) field and source, pass the bounded finite spin cylinders, then remove the deterministic tails. The complete-record TV passage and the uniform exponential envelope in RM21 pass the average over \(\mathcal Q_k\) by bounded convergence on its countable finite-record space. No uniform outer-box threshold over all possible \(C\)'s is required.

For the singleton define without an infinite partition function
\[
 r_k(h)=
 \left\{\mu_{-\{k\},h}^{f}
       \cosh\!\left(h_k+\beta_c\sum_{j\sim k}\sigma_j\right)\right\}^{-1}.
 \tag{RM22}
\]
Local spin insertion gives \(r_k(h)=r_k(0)R_{\{k\}}(h)\). It is the limit of the finite raw singleton ratios. Thus \(S_k=w_kr_k^2\), \(A_k=c_k-S_k\), \(a_k=F_kp_k\), RM3, and the coordinate identity for \(\beta_{ki}\) pass with their exact normalizations. The RV/MS cap in RM6 passes as well.

Here is an explicit whole-path measure justification. On a reference probability space \(\mathbb P_{\rm ref}\), let all \(O_i\) be independent standard Brownian motions and set \(h_i(u)=\sqrt{q_i}O_i(u)\). For \(T<\infty\), let \(M_i^T=\sup_{u\le T}|O_i(u)|\), and \(A_q=\sum_i\sqrt{q_i}<\infty\). Then \(\sum_i\sqrt{q_i}M_i^T<\infty\) almost surely and
\[
 h\in C([0,T],\ell^1),\qquad
 \mathbb E_{\rm ref}e^{c\sup_{u\le T}\|h(u)\|_1}
 \le\sum_i\frac{\sqrt{q_i}}{A_q}
                   \mathbb E_{\rm ref}e^{c A_q M_i^T}<\infty
 \quad(c>0).
 \tag{RM23}
\]
The first assertion follows from the finite expectation of the nonnegative sum and uniform absolute convergence of continuous paths. The second is Jensen with the displayed deterministic weights; the ordinary Gaussian tail of the Brownian maximum gives its finite exponential moment. If \(A_q=0\), use the constant zero field directly.

The full actual observation law through \(T\) has reference density
\[
 L_T(O)=e^{-\frac T2\sum_iq_i}\,M(h(T)).
 \tag{RM24}
\]
To verify this rather than posit a new experiment, condition on one original spin sample \(\sigma\). The deterministic drift vector \((\sqrt{q_i}\sigma_i)\) has squared norm \(\sum_iq_i\). The finite-coordinate Gaussian exponential identities, followed by the RM23 envelope, give expectation one for its full density and its usual shifted Brownian finite-cylinder laws. Averaging over the original \(\mu\) gives RM24 and precisely RM4 on every finite cylinder. The consistent densities define the complete actual law. Bayes's formula gives the tilted spin state \(\mu_h\) as the posterior given the whole path; the terminal field is sufficient.

Write \(q(C)=\sum_{i\in C}q_i\). For comparison only, the deleted-spin experiment with zero signal on \(C\) and the same reference record has density
\[
 L_T^C=e^{-\frac T2(\sum_iq_i-q(C))}\,M_C(h(T)),\qquad
 R_C(h(T))=e^{-Tq(C)/2}\,L_T^C/L_T .
 \tag{RM25}
\]
This retains all output coordinates. It identifies the normalized ratio in the original shared-noise calculation, and does not replace the actual outer expectation by a deleted law or an independently sampled output.

## 6. Passing the conditional identity and the original square

Use finite free boxes \(H\uparrow\mathbb Z^3\), source \(X_H\), and the same rates \(q1_H\), on the common reference record of Section 5. Outside \(H\), the auxiliary finite-model record is independent pure Brownian noise. Its density is
\[
 L_{H,T}=e^{-T\sum_{i\in H}q_i/2}\,
        \mu_H(e^{\sum_{i\in H}h_i(T)\sigma_i}).
\]
For each reference path, \(L_{H,T}\to L_T\); the source, fixed-spin, finite-hole and complete-current averages described above converge as well. RM23 dominates all fixed finite powers of the required density/tilt envelopes. No observation or source calibration is changed in the limiting object.

There are also simple deterministic bounds that control the countable sums. With the fixed \(W=\sum_iw_i\) and \(Q=\sum_iq_i\), all these finite models and their limits satisfy
\[
 |\kappa_{3,h}(X,\sigma_k,\sigma_i)|\le8W,\quad
 0\le S_k\le W,\quad|\delta_i^C|\le2,\quad
 |\beta_{ki}|\le12W\sqrt{q_i},\quad
 0\le K_k\le5WQ .
 \tag{RM26}
\]
The first is the bounded centered third moment; the others follow from the displayed formulas, FKG, and \(r_k\le1\). Thus every coordinate of \(\beta_k^H\) converges, its squared \(\ell^2\) tail is at most \(144W^2\sum_{i\notin J}q_i\), and \(\beta_k^H\to\beta_k\) strongly in the time/path \(\ell^2\) space under the common integrable density envelope. The nonnegative series for \(K_k\) passes by the same summable tail bound. Repeated physical labels require no distinct-site argument.

To retain conditional propagation, fix a bounded test \(G_s\) depending on finitely many observation coordinates and times up to \(s\). In the finite model, multiply RM6 by \(G_s\), and express the expectation under \(\mathbb P_{\rm ref}\) with density \(L_{H,T}\). The finite identity applies also with unused independent record coordinates adjoined. The preceding convergence and bounds pass this equality to
\[
 \mathbb E_{\rm ref}\!\left[
 L_TG_s\left\{A_k(T)+\int_s^T K_k(u)\,du-A_k(s)\right\}\right]=0 .
 \tag{RM27}
\]
A monotone-class argument extends it to every bounded \(\mathcal F_s\)-measurable test; completions do not change the equality. This proves the full actual conditional identity RM6, rather than just its expectation from time zero. The same bounded-test argument passes RM15. For RM16, its extra random factor is at most \(e^{q_k(T-s)}\), and \(\int_s^T v_k^H\to\int_s^T v_k\) by bounded convergence, so both conditional inequalities pass as well. This proof uses no convergence assertion for countable stochastic integrals and does not identify finite-prefix innovations with whole-record innovations.

In particular RM17 passes as a strong squared-score limit. Its integrand is identified first, coordinate by coordinate, by
\[
 \beta_{ki}
  =2F_k\sqrt{q_i}\,
       E_{\mathcal Q_k}[R_C^2\phi_k\delta_i^C],
\]
using the same original complete-record law. Only after that average is identified do we pass its square and sum, by RM26. The integral to infinity follows by monotone convergence after every finite \(T\) has been treated. No Jensen step interchanges the current mean with the square.

For the original complete Gaussian calibration, \(\alpha=1\), so the explicit conclusions for every fixed real \(R\ge1\), every physical root \(k\), and \(0\le s\le T<\infty\) are
\[
 \boxed{\quad
 e^{-(1+q_k)(T-s)}A_k(s)
 \le E_{\rm actual}[A_k(T)\mid\mathcal F_s]\le A_k(s),\qquad
 E_{\rm actual}\int_0^T\sum_iq_i
 \left(E_{\mathcal Q_k}[R_C^2\phi_k\delta_i^C]\right)^2du
 \le\frac{p_k^2}{4}(1-e^{-(1+q_k)T}).
 \quad}
 \tag{RM28}
\]
The full \(V\) is unchanged. As an elementary aggregate consequence, summing the unsimplified score estimate against \(q_k\), and using
\(\sum_kq_kF_k^2\le\sum_kw_kF_k=V\), yields
\[
 \frac1V E_{\rm actual}\int_0^T
    \sum_{k,i}q_kq_i
      \{\kappa_{3,h}(X,\sigma_k,\sigma_i)
                    -2S_k\delta_i^{\{k\}}\}^2du
 \le1-e^{-2T}.
 \tag{RM29}
\]
Tonelli applies to this nonnegative sum. RM29 is an absolute full-source normalization, not a bound relative to the zero-field fourth energy \(\mathcal T_0=6VJ\).

## 7. A quadratic small-time score payment

The positive component sum supplies a further finite-dimensional curvature bound. Work on the effective scaled coordinates \(h_i=\sqrt{q_i}z_i\), and suppose \(a_k>0\). Then \(A_k(z)>0\) at every finite \(z\). For each component with positive coefficient, the Hessian of its logarithmic summand is
\[
 \nabla_z^2\log R_C(h)^2
   =2(\mathsf C_{\Lambda\setminus C,h}-\mathsf C_{\Lambda,h})
   \succeq-2\mathsf C_{\Lambda,h}\succeq-2\rho I .
 \tag{RM30}
\]
Here both \(\mathsf C\)'s are covariances of the same weighted observation spins, extended by zero on deleted sites; each is PSD. The Hessian of the logarithm of a positive finite sum is the weighted mean of its summands' log-Hessians plus the covariance of their log-gradients. That covariance is PSD. Hence \(\nabla_z^2\log A_k\succeq-2\rho I\). This is an exact differentiation of the positive sum, not a change of the current law in the score budget.

For \(\rho>0\), integrate this Hessian lower bound along a line and use \(A_k\le a_k\) at the point displaced by \(\nabla\log A_k/(2\rho)\). It follows that
\[
 \|\beta_k\|_2^2=\|\nabla_z A_k\|_2^2
 \le4\rho A_k^2\log(a_k/A_k)
 \le4\rho A_k(a_k-A_k)
 \le4\rho a_k(a_k-A_k).
 \tag{RM31}
\]
The scalar step is \(\log(a/A)\le(a-A)/A\). If \(\rho=0\), the effective covariance's diagonal gives no positive effective rate, so \(\beta_k=0\) directly; no division by \(\rho\) is used. If \(a_k=0\), use the zero interpretation from Section 3.

Combining RM31 with \(EA_k(u)\ge a_ke^{-b_ku}\) gives
\(E\|\beta_k(u)\|_2^2\le4\rho a_k^2(1-e^{-b_ku})\). Define
\(\psi_b(T)=T-(1-e^{-bT})/b\) for \(b>0\), and \(\psi_0(T)=0\), its continuous value. Since \(\psi_b(T)\le bT^2/2\), RM17 improves to
\[
 \boxed{\quad
 \mathcal E_k(T):=
 E_{\rm actual}\int_0^T\sum_iq_i
 \left(E_{\mathcal Q_k}[R_C^2\phi_k\delta_i^C]\right)^2du
 \le p_k^2\min\!\left\{
       \frac{1-e^{-b_kT}}4,\ \rho\,\psi_{b_k}(T)\right\}
 \le p_k^2\min\!\left\{
       \frac{1-e^{-b_kT}}4,\ \alpha^2T^2\right\}.
 \quad}
 \tag{RM32}
\]
The two bounds are combined by a minimum, not multiplied. The last inequality uses \(\rho b_k/2\le\alpha^2\). If \(b_k=0\), RM14 and the effective-rate condition give \(K_k=\beta_k=0\), consistent with the stated continuous value.

The precise passage in Section 6 applies to this new integral inequality as well. In particular the actual original complete Gaussian experiment has
\[
 \mathcal E_k(T)\le p_k^2
       \min\!\left\{\frac{1-e^{-(1+q_k)T}}4,\ T^2\right\},
 \qquad
 \frac1V E_{\rm actual}\int_0^T
    \sum_{k,i}q_kq_i
      \{\kappa_{3,h}(X,\sigma_k,\sigma_i)
                    -2S_k\delta_i^{\{k\}}\}^2du
 \le\min\{1-e^{-2T},\,4T^2\}.
 \tag{RM33}
\]
For the second bound, multiply the undivided \(\beta_k\) energy by \(q_k\), sum, and retain \(\sum_kq_kF_k^2p_k^2\le V\). This is still the original mean-before-square, time-integrated first-field-derivative payment. No instantaneous fourth tensor or \(J\)-relative estimate is inferred.

## 8. Exact increment and remaining interface

RM11--18 are the new finite relative drift and propagation payment, with the factor-two sharpness family. RM21--28 provide the new original-law, full-field and full-path passage of MS and that payment; RM30--33 combine the positive-sum curvature with the relative drift to obtain quadratic small-time control. The original current's existence, finite-hole law and complete-record TV belong to FE/ID and their earlier own DE adoption. DE20/FD22--23 already fix the original Gaussian calibration, and FD's complete-posterior \(L^2\) passage is prior work. The present conditional marked-path assertion is not identified with ID's different deletion jump semigroup. UC's uniform arbitrary-mask spin theorem is not required or adopted here.

The passage is performed at each fixed \(R\). Its domination constants \(W_R,Q_R,\sum\sqrt{q_R}\) may depend on \(R\); no uniform rate of outer-volume/current-TV convergence is claimed. The displayed constants in RM28 remain the same for every \(R\), because finite inequalities with those constants were passed at each fixed scale. This distinction avoids inserting an unproved macroscopic coupling.

The score is one field derivative of the marked component mean. RP5 still asks for the actual moving Hessian/Gram square with its original initial fourth-energy denominator. Neither RM17, RM29 nor RM32--33 pays that quantity or controls arbitrary marks. In particular, the source-sensitive fourth-tensor relative estimate uniform in a growing observation set, a positive macroscopic fourth amplitude, fixed-power full scaling, and conformal covariance remain unpaid.

The source record separates each author's actual reading from peer review history. Root is a substantive coauthor of the chi-square/relative-drift argument; the child supplied local checks and limit details. None supplies an independent review vote for this manuscript. All mathematics was done by hand. Source retrieval, text processing and byte/hash metadata were the only tool-assisted tasks; no mathematical program, simulation, enumeration, symbolic checker or old test was executed. Only new scratch files were written.
