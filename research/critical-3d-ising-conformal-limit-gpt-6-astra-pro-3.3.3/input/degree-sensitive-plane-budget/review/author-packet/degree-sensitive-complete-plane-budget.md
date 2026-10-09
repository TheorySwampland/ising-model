# Degree-sensitive complete-quotient budgets on the original planes

Ising 3.3.3; author /root/transport_review; 2026-10-09 UTC. New author corollary requiring complete nonauthor review. No previous frozen object or repository file is changed.

The published QNC theorem has a smaller source prefactor than the numerator envelope used in BQ. Combining that precise prefactor with PB's already proved complete-plane mixed-envelope bubble gives a larger sufficient domain for the complete **actual physical quotient**. The fixed matrix-radius cap remains essential. The new vanishing test involves a parameter with logarithm comparable to \(\log R\), rather than merely \(\log\mathfrak b_R\). In the conditional parameter case \(L_R\asymp\sqrt R\), it permits \(S_2=o(R)\), and sufficiently small fixed multiples of \(R\). These are implications in the actual same-SQ parameters, not a proof that the critical state has that parameter asymptotic. This paper gives no raw-record, general WA0 or positive-amplitude theorem.

## 1. Unchanged experiment and the inherited finite theorem

Use the actual critical free nearest-neighbor zero-field Ising state on \(\mathbb Z^3\), its independent replica, and the original full source
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,\quad
 V_R=EX_R^2,\quad F_R(x)=E[X_R\sigma_x],\quad
 \lambda_R=F_R(0),\quad q=\sigma\tau,
\]
\[
 d=E(X_RX'_R/V_R\mid q),\qquad m=E(X_R^2/V_R\mid q).
 \tag{DP1}
\]
The centered targets are \(d\) and \(m-1\). The scalar \(q_R\) below is distinct from the allocation field \(q\).

At each radius take any finite ordered list of integer heights \((s_j)\), with arbitrary repetitions and no height restriction, and strengths \(\alpha_j\ge0\). All \(u\in\mathbb Z^2\) are observed at each plane copy. The original weak and auxiliary strong precisions are
\[
 \rho^-_{j,u}=\frac{\alpha_j\zeta_R(u)}{\Lambda_R},\quad
 \rho^+_{j,u}=36\rho^-_{j,u},\quad
 \zeta_R(u)=e^{-|u|_2^2/(2R^2)},\quad S_2=\sum_j\alpha_j^2. \tag{DP2}
\]
Here \(\Lambda_R\) is the actual **complete-Gaussian** plane covariance norm. Each copy has its own two independent original Gaussian noises. The output at a copy is
\((|Y_i|,|Y'_i|,\operatorname{sgn}Y_i\operatorname{sgn}Y'_i)\), with \(Y_i=\sqrt{\rho^-_i}\sigma_{x_i}+N_i\) and the analogous primed variable. The complete output \(M\) retains all magnitudes and sign products, and any original independent height metadata. Write
\(J_o=E|E(d\mid M)|^2\) and \(J_e=E|E(m-1\mid M)|^2\).

For a finite observer, QNC defines the strong reliability and spin-covariance operator
\[
 e_i=b(\rho_i^+)^2\le(\rho_i^+)^2,\quad
 t_i=\operatorname{atanh}(2e_i),\quad
 T=D_{\sqrt t}G_I D_{\sqrt t},\quad r=\|T\|,\quad H=\operatorname{Tr}T^2,
\]
\[
 a=\sum_i t_iF_R(x_i)^2/V_R,\qquad
 s_* =\sup_iF_R(x_i)^2/V_R. \tag{DP3}
\]
The factor two in \(\operatorname{atanh}(2e)\) is retained. \(G_I\) is the original spin covariance with all copied rows, not the overlap covariance \(G_I^2\).

Let \(\mu_-\) be QNC's product reference of two independent unbiased one-spin Gaussian mixtures at each weak precision. Its density \(D_-\) is the true weak output density, represented in the balanced local-orientation coordinates and pushed to the quotient. QNC6 and QNC17 give, if \(\rho_i^+\le1/2\), \(e_i\le1/4\), and the finite compression radii have a common bound below one,
\[
 E_{\mu_-}D_-^{-2}\le e^{H/(1-r^2)},\quad
 J_o\le\frac{2s_*a}{1-r^2}e^{H/(1-r^2)},\quad
 J_e\le\frac{2s_*ar}{1-r^2}e^{H/(1-r^2)}. \tag{DP4}
\]
Uniform finite bounds on \(H,a,s_*\) give the corresponding complete-record assertion. Explicitly, one weak coordinate of the reference has density \(\phi(y)e^{-\rho_i^-/2}\cosh(\sqrt{\rho_i^-}y)\,\phi(y')e^{-\rho_i^-/2}\cosh(\sqrt{\rho_i^-}y')\). With \(\theta_i=\tanh(\sqrt{\rho_i^-}y_i)\tanh(\sqrt{\rho_i^-}y'_i)\), the finite density and signed numerator are \(D_-=E_q\prod_i(1+q_{x_i}\theta_i)\) and \(N_{-,h}=E_q[h\prod_i(1+q_{x_i}\theta_i)]\); the actual posterior energy is \(\int N_{-,h}^2/D_-\,d\mu_-\). The original correlated allocation prior stays inside these expectations.

This is the established QNB strong-to-weak bridge with ratio \(1/36\), not a new denominator estimate. The original source, variance, copied locations and plane normalizer are held fixed between the two experiments. The inverse moment is under the weak product-mixture reference, not the actual output density or standard Gaussian measure. No realized numerator sign or pointwise replacement of fluctuating magnitudes by the mean reliability is used.

## 2. Substitution of the paid plane geometry

All spatial statements below are on the **same existing integer SQ list**, with no further subsequence. PB2 gives
\[
 cR^{3/2}\le\lambda_R\le CR^2,\quad
 V_R\asymp R^3\lambda_R,\quad F_R\le\lambda_R,\quad
 \Lambda_R\asymp\lambda_R/R.
\]
Retain PB/BQ's exact parameters
\[
 L=\lambda_R/R^{3/2},\quad \ell=\log(2+L),\quad
 \mathfrak b=R\ell/L^2,\quad q_R=S_2/(\sqrt R L),\quad
 x_R=\mathfrak bq_R^2=S_2^2\ell/L^4. \tag{DP5}
\]
In particular \(c\le L\le C\sqrt R\) and \(c\log R\le\mathfrak b\le CR\). Define two additional deterministic parameters
\[
 \sigma_R=L/R^{3/2},\qquad
 \mathfrak D_R=\frac{\mathfrak b}{\sigma_R^2}
             =\frac{R^4\ell}{L^4}. \tag{DP6}
\]
The symbol \(\sigma_R\) here is a scalar source envelope, not an Ising spin.

For bounded \(q_R\), the physical strong-end hypothesis is automatic on the SQ tail, uniformly over every strength vector and height list with this budget:
\[
 (\max_{j,u}\rho^+_{j,u})^2
 \le36^2 S_2/\Lambda_R^2
 \le C36^2\frac{q_R}{\sqrt R L}\longrightarrow0. \tag{DP7}
\]
Thus eventually \(\rho_i^+\le1/2\), \(e_i\le1/4\), and
\(t_{j,u}\le4e_{j,u}\le4\cdot36^2\alpha_j^2\Lambda_R^{-2}\zeta_R(u)^2\).

QNC21's Schur/source bounds and PB11's uniform full-plane bubble now imply, for all finite copied compressions,
\[
 r\le K_rq_R,\quad a\le K_aq_R,\quad
 H\le K_Hx_R,\quad s_*\le K_s\sigma_R. \tag{DP8}
\]
Here \(K_r,K_a\) absorb the fixed factor \(4\cdot36^2\), and \(K_H\) absorbs its square. These constants are fixed properties of the inherited spatial estimates and the stated strong/weak comparison, not strength-dependent constants. In detail the Hilbert–Schmidt calculation is
\[
 H=\sum_{i,k}t_it_kG(x_i-x_k)^2
 \le C(4\cdot36^2)^2S_2^2\Lambda_R^{-4}R^2\ell
 \le K_H S_2^2\ell/L^4.
\]
PB11 is already uniform in every normal displacement, and includes the full tangential Gaussian tails, diagonal entries and repeated physical sites. No new bubble estimate, extra plane-count factor or compact truncation is being introduced.

Choose fixed \(0<q_0\le\min\{1,(2K_r)^{-1}\}\). With \(q_R\le q_0\), all compression radii are at most \(1/2\). Taking \(A_0=4K_H/3\) and a fixed \(A_1\ge1\) large enough for both source prefactors, DP4 yields the new budget corollary
\[
 \boxed{\quad
 J_o\le U_o:=A_1\sigma_Rq_Re^{A_0x_R}
          =A_1\frac{S_2}{R^2}e^{A_0x_R},\qquad
 J_e\le U_e:=q_RU_o,
 \qquad E_{\mu_-}D_-^{-2}\le e^{A_0x_R}.
 \quad} \tag{DP9}
\]
The common-envelope relation \(U_e=q_RU_o\) is not an identity between actual energies. If all strengths vanish, both energies vanish and the inverse moment is one. At every fixed nonzero budget all constants in DP8 are finite, so QNC17 supplies DP9 for the complete countable output with its actual denominator. There is no degree ceiling or discarded magnitude record.

## 3. The exact new envelope domain and its matrix cap

For nonzero budgets, \(\sigma_Rq_R=\sqrt{x_R/\mathfrak D_R}\). Therefore, subject separately to the fixed matrix cap \(q_R\le q_0\), the full simultaneous vanishing domain of the displayed DP9 envelopes is exactly
\[
 \boxed{\quad
 A_1\sqrt{x_R/\mathfrak D_R}\,e^{A_0x_R}\longrightarrow0,
 \quad\text{equivalently}\quad
 2A_0x_R+\log x_R-\log\mathfrak D_R\longrightarrow-\infty.
 \quad} \tag{DP10}
\]
Zero-budget radii are omitted from the logarithm and have the exact zero conclusion. Because \(q_R\le q_0\le1\), \(U_e\le U_o\). Unlike BQ7, DP10 does not itself force \(q_R\to0\). The radius cap \(x_R\le q_0^2\mathfrak b\) is a separate hypothesis and must not be inferred from source smallness. A failure of DP10 is only a failure of this upper-envelope test, not a lower bound on either actual posterior.

The actual parameter range gives
\[
 cR^2\log R\le\mathfrak D_R\le CR^4,
 \qquad \log\mathfrak D_R\asymp\log R. \tag{DP11}
\]
For the upper bound, \(\ell/L^4\) is bounded on \(L\ge c\). If \(L\le R^{1/4}\), then \(\mathfrak D_R\ge cR^3\); otherwise \(\ell\ge c\log R\) and \(L^4\le CR^2\). This proves the lower bound. Also \(\mathfrak D_R/\mathfrak b=R^3/L^2\ge cR^2\). The extra source prefactor is consequently substantive near regimes where \(\log\mathfrak b\) is much smaller than \(\log R\).

A convenient strict-interior sufficient condition is
\[
 x_R=o(\log R),\qquad\text{equivalently}\qquad
 S_2=o\!\left(L^2\sqrt{\frac{\log R}{\ell}}\right). \tag{DP12}
\]
Since \(\mathfrak b\ge c\log R\), this makes \(q_R\to0\), so DP7 and the radius cap are automatic. If \(x_R\ge1\), then \(\log x_R=O(\log\log R)\); if \(x_R<1\), its logarithm is nonpositive. DP11 therefore proves DP10 also for arbitrarily tiny positive budgets. No lower bound on \(S_2\) is assumed.

Under DP12 the exponent is \(o(\log R)\), so the sharper budget-dependent rates are
\[
 J_o\le\frac{S_2}{R^2}R^{o(1)},\qquad
 J_e\le\frac{S_2^2}{R^{5/2}L}R^{o(1)},\qquad
 E_{\mu_-}D_-^{-2}\le R^{o(1)}. \tag{DP13}
\]
In particular both energies are at most \(R^{-1+o(1)}\) uniformly over all allowed actual \(L\). Indeed \(L^2\sqrt{\log R/\ell}\le CR\): use \(L\le R^{1/4}\) or \(\ell\ge c\log R\) on its complement. Then \(S_2\le CR\) eventually, and the even envelope is at most the odd one. This uniform rate is an alternative upper bound, not a revocation of QNC's sharper rates on its smaller original schedule.

## 4. Fixed endpoint and logarithmic margin

Fix \(0<\vartheta<1/(2A_0)\) and suppose
\[
 x_R\le\min\{q_0^2\mathfrak b,\ \vartheta\log\mathfrak D_R\}.
 \tag{DP14}
\]
Writing \(\eta=A_0\vartheta<1/2\), direct substitution in DP9 gives
\[
 J_o\le C_\vartheta(\log\mathfrak D_R)^{1/2}
             \mathfrak D_R^{-1/2+\eta},\qquad
 J_e\le C_\vartheta\frac{\log\mathfrak D_R}{\sqrt{\mathfrak b}}
             \mathfrak D_R^{-1/2+\eta},\qquad
 E_{\mu_-}D_-^{-2}\le\mathfrak D_R^\eta. \tag{DP15}
\]
The even bound can also be replaced by \(q_0\) times the odd envelope. These estimates use no logarithm of an unknown actual numerator and no FQP square-root/logarithmic bridge. DP7 holds because the matrix cap bounds \(q_R\).

At the formal coefficient \(1/(2A_0)\), let \(\omega_R\to\infty\) and require a nonnegative right side in
\[
 x_R\le\min\left\{q_0^2\mathfrak b,
   \frac{\log\mathfrak D_R-\log\log\mathfrak D_R-\omega_R}{2A_0}
                 \right\}. \tag{DP16}
\]
Since the second entry is at most \(\log\mathfrak D_R/(2A_0)\),
\[
 U_o\le\frac{A_1}{\sqrt{2A_0}}e^{-\omega_R/2},\qquad
 U_e\le q_0\frac{A_1}{\sqrt{2A_0}}e^{-\omega_R/2}. \tag{DP17}
\]
This retains the full logarithmic margin. If one formally substitutes
\(x_R=[\log\mathfrak D_R-\log\log\mathfrak D_R+c]/(2A_0)\) with fixed real \(c\), then \(U_o^2\to A_1^2e^c/(2A_0)>0\). At \(x_R=\log\mathfrak D_R/(2A_0)\), the envelope square is \(A_1^2\log\mathfrak D_R/(2A_0)\). These are calculations about the specified numerical envelope; such endpoint substitutions only describe admissible physical schedules if they also satisfy the matrix cap. They are never physical counterexamples. A zero budget is always allowed independently of a negative proposed endpoint right side.

## 5. Comparison with the existing budget and actual parameter cases

BQ correctly characterized its own PB/FQP envelope \(C_1q_Re^{C_0x_R}\), whose test uses \(\log\mathfrak b\). DP9 instead uses \(\sigma_Rq_R\), QNC's already proved degree-sensitive source factor, and the QNB bridge at the stronger physical precision. The constants \(A_0,A_1,q_0\) here are new fixed comparison constants incorporating \(36^2,36^4\) and \(\operatorname{atanh}(2e)\). They are not BQ's \(C_0,C_1,c_0\). There is no assertion that every schedule accepted by one particular choice of old constants is accepted by every choice of new constants. Both established upper bounds remain available and their minimum or union of sufficient domains can be used.

The following rows are conditional interpretations of actual parameters, not proved critical exponents:

| If the actual parameters satisfy on SQ | DP12 sufficient budget | Energy rates supplied by DP13 under that budget |
|---|---|---|
| \(L\asymp1\) | \(S_2=o(\sqrt{\log R})\) | \(J_o\le R^{-2+o(1)},\ J_e\le R^{-5/2+o(1)}\) |
| \(L\asymp R^\gamma\), fixed \(0<\gamma<1/2\) | \(S_2=o(L^2)\) | \(J_o\le R^{-2+2\gamma+o(1)},\ J_e\le R^{-5/2+3\gamma+o(1)}\) |
| \(L\asymp\sqrt R\) | \(S_2=o(R)\) | \(J_o,J_e\le R^{-1+o(1)}\) |

The last budget is strictly larger as an envelope comparison than BQ's convenient \(o(R\sqrt{\log\log R/\log R})\) range. For instance with \(L\asymp\sqrt R\) and \(S_2=R/(\log R)^{1/4}\), one has \(q_R\asymp(\log R)^{-1/4}\), \(x_R\asymp\sqrt{\log R}\). For any fixed positive old exponent constant, \(q_Re^{C_0x_R}\) diverges. The new envelope is at most \(R^{-1+o(1)}\) and its radius cap is eventually satisfied. This is a strict difference between sufficient upper comparisons, not an assertion that the actual state realizes this parameter case.

There is also an endpoint beyond the small-o description. If \(c_L\sqrt R\le L\le C_L\sqrt R\), then for \(S_2\le\varepsilon R\),
\(q_R\le\varepsilon/c_L\), \(x_R\le C\varepsilon^2\log R\), and \(S_2/R^2\le\varepsilon/R\). Choosing fixed \(\varepsilon>0\) sufficiently small for the radius cap and \(A_0C\varepsilon^2<1\) gives
\[
 J_o,J_e\le C_\varepsilon R^{-1+A_0C\varepsilon^2}\longrightarrow0.
 \tag{DP18}
\]
The exponent and constants depend on the specified comparison bounds \(c_L,C_L\). There is no claim for arbitrary multiples of \(R\), no inference beyond the radius condition, and no identification of these coordinates with the original fixed-strength bulk WA channel.

## 6. Complete-output laws, limit order, and scope of this corollary

For finite copied observers the precise QNC finite theorem applies with the same spin/source law and its true denominator. Its proof already treats repeated coordinates, singular copied covariances, and the strong reference. PB's geometric bounds concern the same original spin kernel and provide uniform finite-compression data. QNC17 then restores the full fixed summable Gaussian source and the complete countable observer: density martingales identify the true output, the inverse bound follows under its product reference, and actual conditional expectations converge in \(L^2\). No infinite determinant, pointwise product or discarded continuous magnitude is assumed. Only afterward is \(R\) varied on the original SQ list. Physical precisions, \(V_R\) and \(\Lambda_R\) remain fixed during each fixed-\(R\) source/free-box passage.

Uniformity over all deterministic ordered height lists permits conditioning on the original independent height metadata and then averaging it. Its law and source normalization are unchanged. Heights chosen using spin or noise outcomes are outside the theorem. The theorem retains every copied coordinate, including coincident heights and arbitrarily distant heights; no extra count-of-planes factor appears.

BQ11–13's source-law conclusions apply unchanged to any upper bounds on these same \(J_o,J_e\). For the true allocation densities \(m\pm d\), the output densities are \(m_M\pm d_M\). In particular the original-output versus mixture total variation is at most \(\sqrt{J_e}/2\), the original-output versus either signed-source total variation at most \((\sqrt{J_o}+\sqrt{J_e})/2\), and the plus/minus distance at most \(\sqrt{J_o}\). The specified equiprobable source-mixture binary label satisfies \(I(B;M)\le2(J_o+J_e)\). These are inherited consequences, not an identification of that label with a current event or the sign of \(X_R\).

The full quotient omits the two individual Gaussian sign orientations. A quotient upper bound does not upper-bound the raw paired record. The target channel is also not an arbitrary overlap-normalized WA BSC; PB19–23 retain their determinant-domain warning. No new uniform even \(Kt^2A\) estimate, native lower bound, positive fourth-deficit amplitude, all-real-radius spatial theorem or conformal-limit result follows. Failure of any displayed envelope condition gives no actual-model obstruction.

The proof uses QNC's published degree cap, doubled coefficient weights and actual-denominator theorem, PB's published mixed-envelope plane bubble and source geometry, and BQ's unchanged output/source-law definitions. NCS, QNB, DL, QT/PC, PAI and the peer335 minimum-envelope mechanism retain their respective authorship. The only new work is this stronger joint source-prefactor/exponent budget calculation, its separately retained matrix cap, and the explicit fixed endpoint and logarithmic margin. The bounded source screening recorded in the ledger found no same composition among the full QNC/PB/BQ proofs; it is not an exhaustive claim about every unpublished or differently named manuscript.

Root supplied the composition question, source checks and current-tree navigation, and received candidate formulas. Root supplied no new DP formula or proof step. This author wrote the NCS ancestor, so adopting its already reviewed mechanism is not an independent re-review of NCS. The present work is new author mathematics awaiting independent review. There were zero mathematical programs, simulations, symbolic computations, finite enumerations or numerical replays; file/source identity operations are recorded separately.
