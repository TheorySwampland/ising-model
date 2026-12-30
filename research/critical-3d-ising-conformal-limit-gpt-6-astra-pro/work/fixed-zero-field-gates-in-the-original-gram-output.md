# Fixed zero-field gates in the original common-output Gram measure

Ising 3.3.1. Sole new mathematical author: `/root/peer_audit_b`. Candidate **ZGE-v1**, formed on 2026-10-13 UTC. This is a bounded method-obstruction result, not a payment of the moving-deletion fee. Root assigned the original growing-core problem and supplied no formula, parameter, proof or repair. No prospective reviewer has received the new derivation before this manuscript's freeze.

The general positive-time fee remains unpaid. The useful conclusion here is more limited: even under the **original likelihood-weighted Gram measure**, a fixed zero-field Euclidean neighborhood loses its relative mass in the critical Gaussian growing-box family. Thus a finite-model Taylor estimate valid only in that neighborhood cannot be combined with a claim that its complement is rare. The conclusion retains the original source mixture, complete currents, Gram normalization, two likelihood squares and common output; it is not an assertion that the signed fee diverges.

## 1. Exact finite experiment and the remaining fee

Use the finite connected free zero-field pair Ising experiment of VMA1–6, GCL1–6 and the accepted MDL1–5. All couplings are finite and ferromagnetic. The source is $X=\sum_xw_x\sigma_x$, $w_x\ge0$, nonzero; $F_k=\sum_xw_xG_{xk}$, $f_k=\sqrt{q_k}F_k$, $s_i=\sqrt{q_i}\sigma_i$. Here $0\le q_i\le1$, with nonempty active block $I$. The critical application below also satisfies the original $q_iF_i\le w_i$ and covariance cap.

The exact root law is
\[
 Q_k=\sum_x\frac{w_xG_{xk}}{F_k}Q_{xk},\qquad
 Q_{xk}(C)=\frac{W_{xk}(C)Z_{\Lambda\setminus C}(0)^2}
                    {G_{xk}Z_\Lambda(0)^2}.
 \tag{ZGE1}
\]
This denotes the induced component law of the original sourced and vacuum **integer** currents, with all positive even counts and physical repeated endpoints retained. It does not replace the full record; any component function below can equally be integrated over that full record. Both exterior vacuum factors and the full source mixture are unchanged.

For every original component $C$, define
\[
\begin{gathered}
 B_C=\operatorname{Cov}_0(s)-\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,0}(s),\quad
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\quad
 T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\quad
 d\Pi_0(k,C,D)=\frac{4f_k^2}{T_0}g_k(C,D)\,dQ_k(C)dQ_k(D).
\end{gathered}
\tag{ZGE2}
\]
These are the original marks and normalization. Active roots have $g_k(C,D)\ge q_k^2>0$. No positive-semidefinite assertion about $B_C$ is used. At inactive roots the outer weight vanishes.

Write $S=\sum_{i\in I}q_i$, $h=\sqrt q\,z$, and let $\zeta_A(z)=E_{\mu_{A,0}}\exp(\sum_{i\in A\cap I}z_i\sqrt{q_i}\sigma_i)$, with deleted coordinates zero-extended. Under the actual observation,
\[
\begin{gathered}
 O_t=ts+B_t^{\rm raw},\qquad
 p_t(z)=\varphi_t(z)e^{-tS/2}\zeta_\Lambda(z),\qquad
 R_C(z)=\zeta_{\Lambda\setminus C}(z)/\zeta_\Lambda(z),\qquad
 Z_{CD}(t)=E_{P_t}[R_C^2R_D^2]>0,\qquad
 d\nu_{CD,t}(z)=Z_{CD}(t)^{-1}p_t(z)R_C(z)^2R_D(z)^2\,dz .
\end{gathered}
\tag{ZGE3}
\]
There is one actual output. In particular,
\[
 p_tR_C^2R_D^2
 =\varphi_t e^{-tS/2}\zeta_{C^c}^2\zeta_{D^c}^2\zeta_\Lambda^{-3}
 =e^{-t(M_C+M_D)}(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
 \tag{ZGE4}
\]
Here $M_C=\sum_{i\in C}q_i$. The two deleted-output densities in the last expression retain pure noise in the deleted coordinates. The proof never replaces their common denominator by independent outputs.

VMA has already paid the complete mixed block; GCL has already paid the linear-curl subterm. Its still-unestimated signed expression is
\[
 \mathcal R_{N,\varepsilon}(t)=\frac8{T_0}\sum_kf_k^2E_{P_t}a_k^2
 \big[(1+\varepsilon)\|N_k\|^2-\gamma_k\|\widetilde B_k\|^2
       -\langle\widetilde B_k,K_k(z)-K_k^0\rangle\big],
 \tag{ZGE5}
\]
in GCL18–20's notation. MDL gives its exact finite retained-component transport. This manuscript leaves every term of ZGE5 in place and does **not** bound it. GCL25's fixed-model $O(t^2)$ statement does not itself give a common Taylor neighborhood or a uniform remainder constant.

## 2. A uniform finite pair-output small-ball estimate

For every $C,D$, every $t>0$, and every $\theta\ge0$, one has
\[
 E_{\nu_{CD,t}}e^{-\theta\|\sqrt q\,O_t\|_2^2}
 \le e^{19tS/2}\prod_{i\in I}(1+2\theta tq_i)^{-1/2}.
 \tag{ZGE6}
\]
This elementary estimate uses only the finite zero-field spin-flip symmetry and the bounded spin coordinates; it needs neither an entrywise-to-Loewner comparison nor a new all-field covariance inequality.

Here is the complete normalization check. Spin flip gives $\zeta_A(z)\ge1$ for every deleted domain, and the Gaussian integral of the full partition ratio is exactly $E_{\varphi_t}\zeta_\Lambda=e^{tS/2}$. Jensen, first for the exponential and then for the logarithm, therefore gives
\[
\begin{split}
 Z_{CD}(t)&=E_{\varphi_t}
  e^{-tS/2+2\log\zeta_{C^c}+2\log\zeta_{D^c}-3\log\zeta_\Lambda}\\
 &\ge e^{-tS/2-3E_{\varphi_t}\log\zeta_\Lambda}
 \ge e^{-2tS}.
\end{split}
\tag{ZGE7}
\]
This deliberately weak lower bound is a bound for the exact common-output normalizer, not an assumption that it equals one.

In the numerator of ZGE6, drop only $\zeta_\Lambda^{-3}\le1$. The product $\zeta_{C^c}^2\zeta_{D^c}^2$ is the moment generating function of the sum $v$ of four independent deleted spin vectors. Those four vectors are an algebraic representation of this product, not four independent outputs. For each coordinate, $|v_i|\le4\sqrt{q_i}$. Gaussian integration, for each fixed $v$, gives
\[
 E_{\varphi_t}e^{-\theta\sum_iq_iz_i^2+z\cdot v}
 =\prod_i(1+2\theta tq_i)^{-1/2}
   \exp\!\left(\frac t2\sum_i\frac{v_i^2}{1+2\theta tq_i}\right)
 \le\prod_i(1+2\theta tq_i)^{-1/2}e^{8tS}.
 \tag{ZGE8}
\]
Multiplying by $e^{-tS/2}$, averaging the four spin vectors, and dividing by ZGE7 proves ZGE6 with exponent $8tS-tS/2+2tS=19tS/2$. All integrals are finite, finite-dimensional Gaussian integrals. No infinite-volume interchange occurs.

Set $\theta=1/t$. Concavity on $0\le q\le1$ gives $\log(1+2q)\ge q\log3\ge q$. Thus, for $0<t\le1/40$,
\[
 \boxed{\quad
 \nu_{CD,t}(\|\sqrt q\,O_t\|_2\le r)
 \le \epsilon_{t,S}(r):=
 \min\{1,\exp(r^2/t-S/4)\},\qquad r\ge0.
 \quad}
 \tag{ZGE9}
\]
Indeed $(1-19t)/2\ge21/80>1/4$; the displayed constant is intentionally weaker. The time threshold is a convenient sufficient value, not a sharp endpoint. Since $q_i\le1$, the same upper bound applies to the smaller event $\|O_t\|_2\le r$.

## 3. Restoration of the original Gram, source and inverse weights

Let $H(k,C,D)\ge0$ be any **output-independent** mark for which the following positive mass is finite and nonzero:
\[
 \mathcal L_H(t)=E_{\Pi_0}E_{P_t}[H R_C^2R_D^2].
 \tag{ZGE10}
\]
The original choice $H=1$ is $\mathcal L(t)$. The estimate ZGE9 is uniform in the component pair, so multiplication by its **actual** mass $Z_{CD}(t)$, followed by the original $\Pi_0$ sum, proves
\[
\begin{split}
 E_{\Pi_0}E_{P_t}[H R_C^2R_D^2\mathbf1_{\{\|\sqrt q O_t\|\le r\}}]
 &\le\epsilon_{t,S}(r)\,\mathcal L_H(t),\\
 E_{\Pi_0}E_{P_t}[H R_C^2R_D^2\mathbf1_{\{\|\sqrt q O_t\|>r\}}]
 &\ge(1-\epsilon_{t,S}(r))\,\mathcal L_H(t).
\end{split}
\tag{ZGE11}
\]
Thus no $Z_{CD}$, original root weight or source coefficient has been divided out of the outer average. Output-independent inverse marks may be retained, for example $H=H_0/g_k(C,D)$ with $H_0\ge0$ and finite mass. This is the original single $g/T_0$ times the specified $1/g$, not a law that replaces the Gram weight by a fresh prior.

The equivalent posterior notation retains its mass factor as well. With $a_k=E_{Q_k}R_C^2$ and $\pi_{k,z}=Q_kR_C^2/a_k$, the left side of ZGE11 is exactly
\[
 \frac4{T_0}\sum_k f_k^2E_{P_t}
 \left[a_k^2 E_{\pi_{k,z}\otimes\pi_{k,z}}[g_kH]
                    \mathbf1_{\{\|\sqrt q O_t\|\le r\}}\right].
 \tag{ZGE12}
\]
The factor $a_k^2$ has not been dropped. No conditional probability in this proof has been inserted in place of an unnormalized original integral.

Crucially, $H$ in ZGE10–12 cannot be replaced by the field-dependent signed integrand in ZGE5. The conclusion is a positive-measure gate statement. It neither gives an absolute bound for that integrand nor prevents cancellation outside the gate.

## 4. The actual critical three-dimensional growing-box family

Let $G(x)$ be the prescribed infinite free critical nearest-neighbor covariance on $\mathbb Z^3$, and keep the original Gaussian profile and normalization
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
 \lambda_R=\sum_xw_R(x)G(x),\qquad q_{R,x}=w_R(x)/\lambda_R.
 \tag{ZGE13}
\]
Take any finite free cubic box $\Lambda_L$, $L\ge R\ge1$. Its entire positive Gaussian restriction is the source, with the exact finite $F_k$ and original source prior of ZGE1. The rates are the restriction of ZGE13; neither the source prior nor $\lambda_R$ is renormalized on the box. All vertices are observed and the entire box may be retained as MDL's core. This is not a pendant-block family.

The homogeneous Gaussian ceiling $0\le(G*w_R)(x)\le\lambda_R$ is old GM5. Together with domain monotonicity it gives $F_k^{\Lambda_L}\le\lambda_R$, hence $q_kF_k^{\Lambda_L}\le w_R(k)$. Also $\lambda_R\ge1$, so $q_k\le1$. If $A_{ij}=\sqrt{q_iq_j}G_{ij}^{\Lambda_L}$, the positive vector $v_i=\sqrt{w_R(i)}$ obeys $Av\le v$. Since $A$ is symmetric nonnegative and positive semidefinite, the elementary Schur bound yields $\|A\|_{\rm op}\le1$. Thus the same family lies in the original VMA/GCL finite contract; it is not obtained by changing its rate cap.

The classical critical continuity theorem of Aizenman–Duminil-Copin–Sidoravicius, together with its stated mixing property of the plus state and uniqueness at zero magnetization, implies $G(x)\to0$ as $|x|\to\infty$ in this model. The exact bounded primary reading is recorded in the ledger. Only this qualitative decay is used; no susceptibility exponent is assumed.

For completeness, it implies
\[
 \lambda_R=o(R^3),\qquad
 S_{R,L}:=\sum_{x\in\Lambda_L}q_{R,x}
 \ge\frac{e^{-3/2}R^3}{\lambda_R}\longrightarrow\infty
 \quad(R\to\infty),\quad\hbox{uniformly in }L\ge R.
 \tag{ZGE14}
\]
To verify the first claim, $\sum_xw_R(x)\le C R^3$ for $R\ge1$, by the one-dimensional integral comparison and its product. For any $\eta>0$, choose a fixed finite cube outside which $G\le\eta$. Then $\lambda_R\le|\Lambda_K|+\eta\sum_xw_R(x)$. Divide by $R^3$, first let $R\to\infty$, then let $\eta\downarrow0$. For the second claim use the subcube $|x|_\infty\le R$: it has at least $R^3$ lattice vertices and $w_R\ge e^{-3/2}$ there. The bound works for every real $R\ge1$, not only an integer or chosen subsequence.

Consequently, for every fixed $0<t\le1/40$ and finite $r$, the relative mass in ZGE11 tends to zero, uniformly over all $L\ge R$, for **each allowed choice of the original output-independent mark**. In particular,
\[
 \frac{E_{\Pi_{0,R,L}}E_{P_{t,R,L}}
  [R_C^2R_D^2\mathbf1_{\{\|\sqrt{q_R}O_t\|\le r\}}]}
 {\mathcal L_{R,L}(t)}\longrightarrow0 .
 \tag{ZGE15}
\]
This ratio is only used to state relative gate mass; no renormalization is made in the fee itself. It remains valid even if the as-yet-uncontrolled denominator varies strongly with scale.

At any one fixed finite model and $r>0$, the same ratio tends to one as $t\downarrow0$. This follows from $O_t\to0$, $R_C(0)=1$, finite component support, and finite Gaussian-mixture domination. Thus fixed-model small-time localization and fixed-positive-time growing-scale localization have opposite iterated limits. If time or radius varies with scale, the explicit sufficient escape condition here is $r_R^2/t_R-S_{R,L}/4\to-\infty$, with $0<t_R\le1/40$; no other order of limits is asserted.

## 5. What has and has not been learned

ZGE6–12 give a finite common-output small-ball bound, and ZGE14–15 apply it to the original critical Gaussian growing boxes. The proof supplies a concrete obstruction to the following *particular* simplification: use only a Taylor estimate on a fixed zero-field Euclidean ball, then claim that the ball's complement has uniformly negligible original Gram-likelihood mass. That complement instead carries asymptotically the full relative mass. A Taylor estimate in the actual $z$ coordinates has the same problem because its fixed ball is smaller than the field-coordinate ball used here.

This does not refute GCL25, whose constant and localization are explicitly finite-model dependent. It does not refute a uniform signed cumulative estimate for ZGE5, prove a lower bound for it, or rule out a global anisotropic, labelwise or cancellation-based proof. A growing Taylor neighborhood with a separately proved uniform remainder bound would also be a different method. No such bound is supplied here.

The remaining mathematical object is still the original signed, field-dependent joint integral ZGE5 (or its exact MDL transported version), including $a_k^2$, $T_0$, the original source prior and the two same-output likelihood squares. A positive-measure escape result gives no control of its tensor amplitude or sign on the complement. Its uniform cumulative payment, the general original likelihood upper bound, positive original response/amplitude and the original non-Gaussian conformal limit remain **OPEN**.

All assertions above are finite-precursor assertions and bounds uniform in the displayed finite boxes. This note does not construct an infinite $\Pi_0$, exchange a derivative with a critical limit, or assert convergence of a nonlocal random-complement functional. If an independently justified fixed-$R$ free-volume limit is later used, the finite gate inequality remains available; no such new passage is claimed here.

## 6. Sources, duplication boundary and execution

The original experiment, paid mixed terms, paid linear curl and unpaid remainder are attributed respectively to [VMA](https://github.com/TheorySwampland/ising-model/blob/ec9fb1b2b71308030761029bf08154f1f190d4fd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/variable-mark-mixed-curl-absorption.md), [GCL](https://github.com/TheorySwampland/ising-model/blob/ec9fb1b2b71308030761029bf08154f1f190d4fd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/gram-covariance-linear-curl-actual-payment.md), and the separately frozen and actually accepted MDL chain. This author wrote MDL and has other earlier author/reviewer roles; this is not a blind review of any ancestor. No old vote is increased.

The homogeneous ceiling is [GM5](https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-root-mass-in-the-original-current-iic.md), used solely as a deterministic convolution bound. None of GM's IIC root laws or mass moments is substituted into the original Gram experiment. Critical uniqueness and decay use the stated results in [ADS, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*](https://www.unige.ch/~duminil/publi/Ising3d.pdf), Corollaries 1.4–1.5, Theorem 1.2, Proposition A.1 and Proposition B.1. The bounded primary reading, not a whole-paper proof audit, is explicit in the ledger.

The bounded local overlap search covered published hydrated own and peer339 Markdown and the actual VMA/GCL/MDL neighborhoods. It found the already stated warning that finite-model Taylor constants are not uniform, but no identical original Gram-output small-ball estimate in those read domains. It is neither an exhaustive repository claim nor a literature priority claim. ZGE6–9 use elementary Gaussian integration and Jensen; no new general Gaussian theorem is claimed.

No mathematical program, numerical experiment, CAS, current enumeration or received helper was run. Tools performed reading and administrative text/JSON/hash operations only. No frozen predecessor, canonical/shared/peer file or Forum object was changed. The two forbidden TCL directories and AGENTS2 were not accessed. The new manuscript is pending a complete noncontributing review at its author freeze.
