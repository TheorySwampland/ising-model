# Log-free fourth moments for actual linear predictors

Publication navigation: [LFR batch report](../../../../output/continuation-log-free-predictor-moments-2026-10-09.md) · [complete nonauthor review](../../../../work/review-log-free-fourth-moments-and-near-critical-windows.md) · [four exact frozen originals](../../../log-free-predictor-intake/frozen-manuscripts.json). Only this navigation was added; frozen author text and historical status remain unchanged.

Ising 3.3.3. LFR author version 1, 2026-10-09 UTC. Sole new-proof author: retained_profile_continuation. This is an author manuscript pending complete independent nonauthor review. Existing author and review objects are unchanged.

The old FWQ theorem controls the difference between the full-source and supported-source optimal linear predictors by a variance-sensitive subGaussian argument with a logarithmic cost. Here the already published DSS fourth-cumulant matrix theorem removes that logarithm. For the same original Gaussian source and actual observation law, the sufficient condition becomes \(\Theta_I r_I^2\to0\). In particular, cubes of integer radius \(\lceil R\sqrt{2\log R+\omega_R}\rceil\), with any prescribed \(\omega_R\to\infty\), suffice. The general question with merely \(r_I\to0\) is not settled.

## 1. A signed moment bound using two positive spin sources

Start with a finite zero-field Ising model with finite nonnegative pair couplings. Write \(G_{ij}=E\sigma_i\sigma_j\). The existing matrix theorem [LOM, §1; LOMR, §3; LOMR2, §1] states
\[
 -\kappa_4(A,A,\sigma_i,\sigma_j)\ge0
 \quad\text{for every real linear spin function }A
 \text{ and all physical labels }i,j .
 \tag{LFR1}
\]
For clarity, its short derivation is recalled, not claimed as new. DSS v3 Corollary 1.3 bounds each scalar covariance at every signed field by its zero-field value. For \(A=a\cdot\sigma\), the analytic function \(s\mapsto\operatorname{Cov}_{sa}(\sigma_i,\sigma_j)\) has a maximum at zero. Its second derivative is \(\kappa_4(A,A,\sigma_i,\sigma_j)\). This proves LFR1, including repeated labels. It does not convert a fixed entrywise matrix inequality to a Loewner inequality. Summing LFR1 with two nonnegative spin-source coefficient vectors, in particular with the same vector twice, is legitimate.

Let \(N\) be a vector of independent standard Gaussians, independent of the spins. Allow arbitrary deterministic real vectors \(a,c\), of possibly different finite dimensions, and set
\[
 D=a\cdot\sigma+c\cdot N,\quad v=ED^2,\qquad
 P=a_+\cdot\sigma+c_+\cdot N,\quad
 M=a_-\cdot\sigma+c_-\cdot N .
 \tag{LFR2}
\]
Here \(a=a_+-a_-\), \(c=c_+-c_-\) are componentwise positive/negative decompositions, so \(D=P-M\). Both spin sources in \(P,M\) are nonnegative; the auxiliary Gaussian pieces need not be independent of \(D\). Put
\[
 U=EP^2,\quad J=EM^2,\quad
 A_{\rm split}=U+J
 =a_+^{\mathsf T}Ga_++a_-^{\mathsf T}Ga_-+\|c\|_2^2 .
 \tag{LFR3}
\]
All these random variables have mean zero. Joint cumulants add under the independent spin/Gaussian splitting. The fourth cumulants of the joint Gaussian vector vanish, including all terms with overlapping Gaussian coordinates. Thus LFR1 gives
\[
 \begin{split}
 \kappa_4(D,D,P,P)&=\kappa_4(a\cdot\sigma,a\cdot\sigma,
                                a_+\cdot\sigma,a_+\cdot\sigma)\le0,\\
 ED^2P^2&\le vU+2(E[DP])^2\le3vU .
 \end{split}
 \tag{LFR4}
\]
The same proof gives \(ED^2M^2\le3vJ\). The final inequalities are ordinary covariance Cauchy--Schwarz. They do not require regression coefficients to have one sign. Since \((P-M)^2\le2(P^2+M^2)\) pointwise,
\[
 \boxed{\quad ED^4\le6v A_{\rm split}\le6v B_{\rm abs},\qquad
 B_{\rm abs}:=|a|^{\mathsf T}G|a|+\|c\|_2^2 .\quad}
 \tag{LFR5}
\]
The second inequality uses \(G_{ij}\ge0\), hence
\[
 B_{\rm abs}=A_{\rm split}+2a_+^{\mathsf T}Ga_-
             =v+4a_+^{\mathsf T}Ga_- .
 \tag{LFR6}
\]
No division by \(v,U,J\) occurred. In particular zero variance, a missing sign part, an empty spin set, and pure Gaussian variables are covered. Physical spin repetitions may first be combined into \(a\); their algebra, including \(\sigma_i^2=1\), was retained in LFR1. The numerical constant six is sufficient; sharpness is not asserted.

This argument uses actual zero-field mixed fourth moments. It does not assert LFR1 after conditioning on an arbitrary noisy record, or a dimension-free bound \(ED^4\le C v^2\) without further control of \(B_{\rm abs}/v\).

## 2. Original critical state and deterministic observation windows

Use exactly the original critical free nearest-neighbor Ising state on \(\mathbb Z^3\) and the FWQ/NQ source and precision:
\[
 w_x=e^{-|x|^2/(2R^2)},\quad X=\sum_xw_x\sigma_x,\quad
 V=EX^2,\quad \lambda=(G*w)_0,\quad q=w/\lambda,\quad
 S=\sqrt q\,\sigma,\quad u=\sqrt{\lambda w},\quad K=\sqrt q\,G\sqrt q .
 \tag{LFR7}
\]
Here \(R\ge1\) is real. Retain the established all-real inputs
\[
 0\preceq K\preceq I,\quad G*w\le\lambda,\quad
 1\le\ell_R:=\lambda\sum w/V\le\ell_*,
 \quad V\ge c\lambda R^3,\quad
 G_{xy}\le C_{\rm IR}/(1+|x-y|_\infty).
 \tag{LFR8}
\]
These are the old native calibration and infrared bounds, not deductions from the new moment lemma.

Let \(I\) be deterministic and first finite. The actual record is
\[
 Z_i=\sqrt t\,S_i+N_i\ (i\in I),\quad
 \mathcal O_{t,I}=\sigma(Z_i:i\in I),\quad 0\le t<\infty .
\]
Keep the full original target and write \(X_I=\sum_Iw_i\sigma_i\), \(X_o=X-X_I\), \(r_I=EX_o^2/V\). Let \(L^{\rm full},L^{\rm in}\) be the orthogonal projections of \(X,X_I\) onto the same actual linear output span, and \(p^{\rm full/in}=E(L^{\rm full/in})^2\). Then
\[
 \begin{split}
 b^{\rm full}&=(I+tK_I)^{-1}\Pi_I Ku,\qquad
 b^{\rm in}=(I+tK_I)^{-1}K_Iu_I,\\
 L^{\rm full/in}&=\sqrt t\,b^{\rm full/in}\cdot Z_I,\\
 D:=L^{\rm full}-L^{\rm in}
 &=P_{\operatorname{lin}(Z_I)}X_o
   =a\cdot\sigma_I+c\cdot N_I,\quad
 a=t\sqrt q\,(b^{\rm full}-b^{\rm in}),\quad
 c=\sqrt t\,(b^{\rm full}-b^{\rm in}),\\
 v:=ED^2&\le r_I V .
 \end{split}
 \tag{LFR9}
\]
These are genuine normal equations under the spin/noise law. The source is not changed when \(I\) changes.

For \(c_\beta=\tfrac12\operatorname{sech}^2(6\beta_c)\), the old checkerboard bound is
\[
 a^{\mathsf T}Ga\ge c_\beta\|a\|_2^2 .
 \tag{LFR10}
\]
Indeed, condition on either parity class in a finite free cubic box. Spins of the other class are conditionally independent and each conditional variance is at least \(\operatorname{sech}^2(6\beta_c)\). Total variance and the larger of the two parity sums prove LFR10. For a fixed finite support, free-box local convergence passes it to the original critical state.

For nonempty \(I\), put
\[
 H_I=\sup_{i\in I}\sum_{j\in I}G_{ij},\qquad
 \Theta_I=\max\{1,H_I/c_\beta\}.
 \tag{LFR11}
\]
For empty \(I\), use \(H_I=0,\Theta_I=1,D=0\). Whenever \(H_I<\infty\), symmetry, positivity, and \(2|a_i a_j|\le a_i^2+a_j^2\) give
\[
 B_{\rm abs}\le H_I\|a\|_2^2+\|c\|_2^2
              \le\Theta_I v .
\]
Consequently the new uniform-in-strength estimate is
\[
 \boxed{\quad
 \sup_{0\le t<\infty}
   E|L^{\rm full}_{t,I}-L^{\rm in}_{t,I}|^4/V^2
 \le\widehat\eta_I:=6\Theta_I r_I^2 .
 \quad}
 \tag{LFR12}
\]
This replaces FWQ's \(16\Theta_I\log(e\Theta_I)r_I^2\). There is no Binder hypothesis in LFR12.

For the following square comparison one may retain FWQ20's old supported-source moment bound
\[
 E(L^{\rm in})^4\le16\ell_*^2V^2 .
 \tag{LFR13}
\]
Its same-law proof uses the absolute-coefficient proxy and \(K_I\preceq I\): the proxy is at most
\(t(t+1)\|b^{\rm in}\|^2\le\|u_I\|^2\le\ell_*V\), since the scalar multiplier \(t(t+1)k^2/(1+tk)^2\le1\) for \(0\le k\le1\). Gaussian tail integration gives LFR13. This mechanism is credited to AE/NQ/FWQ, and is not a full-target moment assertion.

The difference of the centered squares is the centered version of \(2L^{\rm in}D+D^2\). Centering contracts \(L^2\), and Cauchy--Schwarz with LFR12--13 yields
\[
 \boxed{\quad
 \frac{E|[(L^{\rm full})^2-p^{\rm full}]
              -[(L^{\rm in})^2-p^{\rm in}]|^2}{V^2}
 \le32\ell_*\sqrt{\widehat\eta_I}+2\widehat\eta_I .
 \quad}
 \tag{LFR14}
\]

## 3. The genuinely enlarged full-predictor range

Retain exactly NQ's original UT/PAT/NC SQ list and the hypothetical original deficit-zero branch
\(\delta_R=-\kappa_4(X)/(2V^2)\to0\). Its existence is not claimed; in particular the old designated radii \(R=\lfloor n/16\rfloor\) are retained in that scale limit. Write
\(Q_{t,I}=E[X^2-V\mid\mathcal O_{t,I}]\). The already proved NQ6/NQ18 theorem says that, for every prescribed deterministic \(\epsilon_R\to0\),
\[
 a_R(\epsilon_R):=
 \sup_{\substack{I\ {\rm deterministic},\ r_I\le\epsilon_R\\0\le t<\infty}}
 \frac{E|Q_{t,I}-[(L^{\rm in}_{t,I})^2-p^{\rm in}_{t,I}]|^2}{V^2}
 \longrightarrow0 .
 \tag{LFR15}
\]
Its observer may be countable. We use its actual source/observer law and its stated branch, not a new Gaussian prior.

Combining LFR14--15, for any deterministic class of windows with
\(r_I\le\epsilon_R\to0\) and \(6\Theta_Ir_I^2\le\zeta_R\to0\), gives
\[
 \boxed{\quad
 \sup_{\substack{I\text{ in that class}\\0\le t<\infty}}
 \frac{E|Q_{t,I}-[(L^{\rm full}_{t,I})^2-p^{\rm full}_{t,I}]|^2}{V^2}
 \le2a_R(\epsilon_R)+64\ell_*\sqrt{\zeta_R}+4\zeta_R
 \longrightarrow0 .
 \quad}
 \tag{LFR16}
\]
An empty class has supremum zero. The supremum is of deterministic expected errors, not a pathwise supremum, an adaptive record, or an experiment at infinite strength.

For \(I\subset\Lambda_L=[-L,L]^3\cap\mathbb Z^3\), cubic shells and LFR8 give
\[
 H_I\le C(1+L^2),\qquad
 \widehat\eta_I\le C_\beta(1+L^2)r_I^2 .
 \tag{LFR17}
\]
Thus \((1+L_R^2)\epsilon_R^2\to0\) suffices, without FWQ's extra \(\log(2+L_R)\).

There is a sharper explicit original-source schedule. Let \(\omega_R\) be any prescribed real function tending to \(+\infty\), and, for all sufficiently large real \(R\), set
\[
 A_R=\sqrt{2\log R+\omega_R},\qquad
 n_R=\lceil R A_R\rceil,\qquad I_R=\Lambda_{n_R}.
 \tag{LFR18}
\]
Only the eventually positive square-root argument matters; define the windows in the bounded initial range of real radii arbitrarily. No upper growth restriction on \(\omega_R\) is needed.

For integers \(n\ge1\) and real \(R\ge1\), monotonicity and the elementary Gaussian tail integral give
\[
 \sum_{|k|>n}e^{-k^2/(2R^2)}
 \le2\int_n^\infty e^{-x^2/(2R^2)}\,dx
 \le(2R^2/n)e^{-n^2/(2R^2)},\qquad
 \sum_{k\in\mathbb Z}e^{-k^2/(2R^2)}\le1+\sqrt{2\pi}R.
\]
A union over the three outside coordinates therefore gives
\[
 \sum_{x\notin\Lambda_n}w_x\le C(R^4/n)e^{-n^2/(2R^2)},\qquad
 r_{\Lambda_n}\le C(R/n)e^{-n^2/(2R^2)} .
 \tag{LFR19}
\]
For the second inequality use \(EX_o^2\le\lambda\sum_{x\notin I}w_x\) and \(V\ge c\lambda R^3\), with the original full-source normalization. In particular
\[
 \boxed{\quad
 r_{I_R}\le C R^{-1}A_R^{-1}e^{-\omega_R/2},\qquad
 \widehat\eta_{I_R}\le C e^{-\omega_R}\longrightarrow0 .
 \quad}
 \tag{LFR20}
\]
To verify the last constant without a rounding loss, LFR17 and LFR19 give
\((1+n_R^2)r_{I_R}^2\le C R^2e^{-n_R^2/R^2}\); now \(n_R\ge RA_R\). The ceiling is intentional. LFR16 applies on the unchanged SQ branch. Examples include \(\omega_R=\alpha\log\log R\) for every \(\alpha>0\), and arbitrarily slower prescribed divergence. In contrast, the old logarithmic-cost criterion alone would require the additional logarithmic factor to vanish. No necessity or sharp cutoff claim is made.

## 4. Fixed-radius completion and exact limits of the result

LFR1--5 are first proved on a finite ferromagnet. For finitely supported \(a\), finite-free-box convergence passes every fourth spin moment and covariance to the prescribed critical state. Independent Gaussian moments are unchanged. This proves LFR5 and LFR10 for the actual infinite-volume law before any scale limit.

At fixed \(R,I,t\), restore \(X\) through deterministic \(\ell^1\) Gaussian-source truncation. Every source moment and covariance vector converges; the finite observation covariance \(I+tK_I\) has inverse norm at most one. Hence LFR9 uses the full original target and the fixed original \(q,\lambda,V\). The target cutoff is not a renormalization.

The moment lemma also extends to \(a\in\ell^1\), \(c\in\ell^2\), by deterministic spin-tail domination and Gaussian \(L^4\) convergence. For a countable deterministic \(I\), the actual output linear map \(d\mapsto\sum_I d_iZ_i\) is bounded and bounded below on \(\ell^2(I)\), with covariance \(I+tK_I\). Thus its closed range defines the projections without asserting that the random output vector itself is in \(\ell^2\). The formulas in LFR9 hold there by the bounded inverse. Its spin coefficient \(a=t\sqrt q\,d\) is in \(\ell^1\), since \(\sum q<\infty\) at fixed \(R\), and its noise coefficient is in \(\ell^2\). If in addition \(H_I<\infty\), approximate these coefficients by finite subsets; LFR10--12 pass and give the same estimate. This is the precise row-finite countable extension. No finite \(H_I\) is asserted for a general unbounded observer.

After these constructions, LFR12, LFR14 and LFR17 are simultaneous inequalities for every finite deterministic strength. Only LFR15--16 invoke the old same-SQ deficit-zero hypothesis. All-real source-tail estimates LFR19--20 themselves do not require it. None of the arguments conditions the Ising prior on the observed Gaussian field when using LFR1.

The remaining quantity in this method is explicit: LFR5 retains
\(B_{\rm abs}=v+4a_+^{\mathsf T}Ga_-\) for the actual regression coefficients. The normal equations do not here bound this cancellation cost by a universal multiple of \(v\). The general \(r_I\to0\) full-predictor/UI problem is therefore still open. No inverse covariance M-matrix property, arbitrary-field Loewner domination by zero field, hard-plane recovery, native information lower floor, adaptive-query theorem, existence of a zero-deficit branch, or original conformal-limit solution follows.

## 5. Credit and review chronology

LOM and its two complete reviews supply the signed-direction fourth matrix theorem. AI was the source-navigation entry that led to it; no inverse-covariance assertion from AI is needed in the new proof. FWQ supplies the actual predictor difference, checkerboard floor, spatial row-sum mechanism and previous logarithmic-cost criterion. NQ and its complete review supply the supported-square approximation and state the exact missing full-predictor issue. SWQ/AE/UT/WTC/PAT retain their prior source, observation and limiting roles.

The new P/M moment argument and the resulting log-free window application were derived by retained_profile_continuation. The coordinating root pointed to the already published AI source and asked whether its mixed-fourth matrix consequence could help; root did not supply the P/M split, moment argument or schedule calculation. Root is recorded as problem/source navigator and later integration coordinator, not as a new proof author or independent reviewer.

At approximately 07:12 UTC on 2026-10-09, before this author's freeze, the author sent NI the three-line P/M argument to avoid duplicating NI's concurrent signed-moment investigation. NI acknowledged exposure and supplied no repair or proof step. NI must not be described as first exposed to that argument after freeze. Root consequently reserved the eventual new nonauthor review for a different agent who had not received this proof. The author previously independently reviewed FWQ and authored/coauthored several older source results; none of those roles supplies an independent review vote for this new manuscript or a new vote for an ancestor.

The exact source ledger distinguishes this round's whole readings, selected primary reading, retained complete ancestor readings and administrative bindings. A fixed complete tree and bounded code-search checks were used for navigation; empty search output is not a claim of repository-wide or literature-wide absence. No mathematical program, enumeration, received helper, shell, local filesystem, peer mutation, branch/ref mutation or Forum action was used. Only the new author pair is intended for orphan-blob freezing.

## References

[LOM] Unit 3.3.2, fourth-cumulant-matrix-and-field-comparison.md, blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7; [LOMR] review-dss-hessian-and-loewner.md, blob e4347d547e57c0f841b66add764f598f306f675b; [LOMR2] review-fourth-cumulant-and-signed-energy.md, blob 3fa3c004019c7f50e84860d23e0ead848cc9e1fa. All at repository TheorySwampland/ising-model, immutable commit b984ce9182c4128a0ad3512f0053fa6624981b74, research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/.

[DSS] Ding, Song, Sun, A New Correlation Inequality for Ising Models with External Fields, arXiv:2107.09243v3, 28 March 2022, https://arxiv.org/html/2107.09243v3 ; the finite arbitrary-real-field Corollary 1.3 is used.

[FWQ] full-target-linear-square-in-logarithmic-windows.md, author blob 4ed3d4fdf67a2f17d864eb5d7be48b3ea7753f7e; complete review blob 2bdd1ca7c990daba9b9e3ccc44a15f179204e57c. [NQ] supported-source-quadratics-in-near-complete-records.md, blob 3dc3e58b01b452380478274d0779e00ef1ea28dc; complete review blob 129b91adf5924d5589c6d8a8f93dc08aab0057ff, at immutable commit d52d55600b8c7fb810ba9b6d0dac05c7bffeb707, this unit's work/ directory. Additional exact identifiers and actual read scopes are in the companion metadata; no unpublished helper is a premise.
