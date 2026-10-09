# Actual nonisolated-root current supermartingale and a squared-mean score payment

2026-10-09 UTC. Ising 3.3.5, development46 author checkpoint. Authors: complex_strip_author and root; same_component_moment_check41 supplied local author-side checking. This file is not frozen or independently reviewed. Proposed canonical destination: `work/nonisolated-root-score-payment.md`. No earlier frozen file is changed.

The new finite result is an all-time conditional payment for one specified rooted current event. Its exact negative drift is obtained by subtracting the singleton-root contribution from the posterior covariance. Together with the already proved author-side RV28 cap, it gives an integrated squared-mean score bound proportional to the square of the original event probability. The full moving Hessian/Gram average in RP5 is still unpaid.

## 1. Original finite law, root law and the singleton subtraction

Let \(\Lambda\) be a finite graph with finite pair couplings \(J_e\ge0\), and let its initial spin law be the zero-field free Ising law. Keep the full source \(X=\sum_xw_x\sigma_x\), \(w_x\ge0\), with \(V=E_0X^2>0\). Write \(G_{ij}=E_0\sigma_i\sigma_j\), \(F_k=E_0(X\sigma_k)\), and \(W_{\rm src}=\sum_xw_x\). For every induced \(U\subseteq\Lambda\), use the normalized partition
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
  \exp\left(\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right),
 \qquad Z_\varnothing=1.
 \tag{MS1}
\]

Use the old NL1--2 weights \(W_{xk}(C)\): two currents inside the induced graph \(C\), with sources \(\{x\}\triangle\{k\}\) and the empty set, whose complete union connects all of \(C\), including both marked endpoints. In particular \(W_{kk}(\{k\})=1\). Set
\[
 M_k(C)=\sum_xw_xW_{xk}(C),\quad
 r_C(h)=\frac{Z_{\Lambda\setminus C}(h)}{Z_\Lambda(h)},\quad
 a_C=r_C(0),\quad R_C(h)=r_C(h)/a_C.
 \tag{MS2}
\]
All \(a_C\) are strictly positive. When \(F_k>0\), the unchanged fixed-root probability law is
\[
 Q_k(C)=\frac{M_k(C)a_C^2}{F_k},\qquad
 c_k(h):=\operatorname{Cov}_h(X,\sigma_k)
       =\sum_C M_k(C)r_C(h)^2
       =F_kE_{Q_k}R_C(h)^2.
 \tag{MS3}
\]
This is NL's source-plus-vacuum root law, whose source endpoint has probabilities \(w_xG_{xk}/F_k\). It is not NW's source-pair law normalized by \(V\), and it is not a posterior spin or output law. Zero-\(G_{xk}\) endpoint channels have zero weight and are omitted without conditioning on a zero probability.

Define the specified mark, its original probability, and its unnormalized posterior mass by
\[
 \phi_k(C)=\mathbf1_{\{C\ne\{k\}\}},\quad p_k=Q_k(\phi_k=1),\quad
 S_k(h)=w_kr_{\{k\}}(h)^2,\quad
 A_k(h)=c_k(h)-S_k(h)=F_kE_{Q_k}[R_C(h)^2\phi_k(C)].
 \tag{MS4}
\]
On a complete root component the mark is equivalently hitting a positive-coupling neighbor of \(k\). We do not replace it by an arbitrary mark or arbitrary hit set. Since \(M_k(\{k\})=w_k\),
\[
 a:=A_k(0)=F_kp_k=F_k-w_ka_{\{k\}}^2,\qquad
 0\le S_k(h)\le c_k(h),\quad 0\le A_k(h)\le c_k(h)\le W_{\rm src}.
 \tag{MS5}
\]
The last crude bound uses \(|\operatorname{Cov}_h(\sigma_x,\sigma_k)|\le1\); covariance nonnegativity follows from finite ferromagnetic positive association, including mixed real fields. It needs no zero-field higher-cumulant sign. If \(F_k=0\), nonnegativity in the zero-field component sum forces every \(M_k(C)=0\); hence \(w_k=c_k=S_k=A_k=0\) for all fields. All undivided assertions below then hold trivially, and no \(Q_k\) or \(p_k\) need be defined.

## 2. The actual whole-record supermartingale

Fix any observed \(I\subseteq\Lambda\) and finite rates \(q_i\ge0\), extended by zero outside \(I\). In the original experiment one keeps \(q=w/\lambda\); this proof never replaces those rates or the full \(X,V\). Couple the observations in time using one original spin sample:
\[
 dO_i(u)=\sqrt{q_i}\sigma_i\,du+dB_i(u),\quad
 h_i(u)=\sqrt{q_i}O_i(u),\quad
 dh_i=q_im_i(h(u))\,du+\sqrt{q_i}\,dW_i(u),
 \tag{MS6}
\]
where the \(B_i\) are independent Brownian motions independent of the spins, \(m_i(h)=E_h\sigma_i\), and the \(W_i\) are the actual innovations in the whole observed filtration \(\mathcal F_u\). At \(u>0\), \(Y_i=O_i(u)/\sqrt u=\sqrt{uq_i}\sigma_i+Z_i\) is the usual whole Gaussian record. Relative to the common standard Gaussian measure \(\gamma_I\), its actual output density is
\[
 \frac{dP_u}{d\gamma_I}(y)
 =e^{-u\sum_{i\in I}q_i/2}\frac{Z_\Lambda((\sqrt{uq_i}y_i)_i)}{Z_\Lambda(0)}.
\]
Every expectation over observations below is under this actual law. The current average stays inside it and uses the fixed zero-field \(Q_k\).

Extend the complement mean by zero on deleted sites and put
\(\delta_i^C(h)=m_i^{\Lambda\setminus C}(h)-m_i(h)\). Thus \(\delta_k^{\{k\}}=-m_k\). Old NW11--12 give the raw-ratio identities
\[
 dr_C=r_C\sum_i\sqrt{q_i}\delta_i^C\,dW_i-\tfrac12q(C)r_C\,du,
 \qquad q(C)=\sum_{i\in C}q_i,
 \tag{MS7}
\]
\[
 dS_k=2S_k\sum_i\sqrt{q_i}\delta_i^{\{k\}}\,dW_i
       +S_k\left[\sum_iq_i(\delta_i^{\{k\}})^2-q_k\right]du.
 \tag{MS8}
\]
These identities retain the normalized partitions of MS1. No signal is assigned to a deleted spin. In particular its variance is zero, not one.

For brevity write \(c_i(h)=\operatorname{Cov}_h(X,\sigma_i)\), \(C_{ki}(h)=\operatorname{Cov}_h(\sigma_k,\sigma_i)\), and \(v_k=C_{kk}=1-m_k^2\). Posterior means of \(X\), \(\sigma_k\), and \(X\sigma_k\) are martingales. Applying the product rule to their covariance gives the old filtering identity
\[
 dc_k=\sum_i\sqrt{q_i}\kappa_{3,h}(X,\sigma_k,\sigma_i)\,dW_i
           -\sum_iq_i c_iC_{ki}\,du.
 \tag{MS9}
\]
The third cumulant is the centered third mixed moment; physical labels may repeat. This formula is also recorded in NW near NW20.

Subtract MS8 from MS9. The root-coordinate drift is exactly
\(-q_kc_kv_k-q_kS_k(m_k^2-1)=-q_kv_kA_k\). Therefore, at every finite real field on any finite ferromagnetic graph, including graphs with cycles,
\[
 \boxed{\quad dA_k=\sum_i\beta_{ki}(h)\,dW_i-K_k(h)\,du,\quad}
 \tag{MS10}
\]
\[
 \begin{split}
 \beta_{ki}(h)&=\sqrt{q_i}
   \left[\kappa_{3,h}(X,\sigma_k,\sigma_i)-2S_k(h)\delta_i^{\{k\}}(h)\right],\\
 K_k(h)&=q_kv_k(h)A_k(h)
       +\sum_{i\ne k}q_i
          \left[c_i(h)C_{ki}(h)+S_k(h)(\delta_i^{\{k\}}(h))^2\right]\ge0.
 \end{split}
 \tag{MS11}
\]
Every displayed summand in \(K_k\) is nonnegative. The only covariance sign used is positive association for the nonnegative full source and the individual spin. The statement does not assert that a deletion covariance matrix is PSD.

All spins and \(X\) are bounded; \(|\delta_i^C|\le2\); the observation set and rate sum are finite. MS5 consequently bounds every coefficient in MS10 uniformly over real fields. Its stochastic integral is an \(L^2\) martingale on each finite time interval. Thus \(A_k(h(u))\) is a true nonnegative supermartingale, and for \(0\le s\le T<\infty\),
\[
 \boxed{\quad
 E\left[A_k(h(T))+\int_s^T K_k(h(u))\,du\,\middle|\,\mathcal F_s\right]
       =A_k(h(s)).\quad}
 \tag{MS12}
\]
In particular \(E\int_0^T K_k\le F_kp_k\). This retains both the original event rarity and the shared output law. It is conditional propagation from every later observed record, not merely a zero-field initial slope or an unconditional bound from time zero.

Equivalently, applying Itô to each \(M_k(C)r_C^2\) using MS7 and then summing on this event gives the exact all-field identity
\[
 F_kE_{Q_k}\left[R_C(h)^2\phi_k(C)
       \left(\sum_iq_i(\delta_i^C(h))^2-q(C)\right)\right]=-K_k(h)\le0.
 \tag{MS13}
\]
There is no assertion of this sign for individual components or for every increasing mark. If \(q_k=0\), the root term is simply absent, including when \(k\notin I\). If \(w_k=0\), the subtraction vanishes and the result reduces to the already known total posterior-covariance supermartingale. If \(k\) is isolated, \(A_k\equiv0\).

## 3. A score payment that keeps the square after the component mean

This section additionally uses the precise all-field cap already proved in frozen author manuscript RV28:
\[
 0\le A_k(h)\le a\,v_k(h)\le a,\qquad a=F_kp_k.
 \tag{MS14}
\]
Its proof and DSS input remain credited to RV25--28; its independent-review status at this checkpoint is recorded in the source file. The supermartingale MS10--13 needed only the coarse finite bound in MS5 and does not depend on that external strengthening.

Differentiating the finite positive component sum in MS4, with no change of measure, gives
\[
 \beta_{ki}(h)=2F_k\sqrt{q_i}\,
          E_{Q_k}[R_C(h)^2\phi_k(C)\delta_i^C(h)].
 \tag{MS15}
\]
This is the same diffusion coefficient as MS11, with the same \(\delta=m_{\rm comp}-m_{\rm full}\) convention throughout MS7--17.

For a finite horizon, Itô's formula applied to \((a-A_k)^2\), followed by MS12, gives the exact identity and bounds
\[
 \begin{split}
 E\int_0^T\sum_i\beta_{ki}(h(u))^2\,du
 &=E(a-A_k(h(T)))^2
        -2E\int_0^T(a-A_k(h(u)))K_k(h(u))\,du\\
 &\le E(a-A_k(h(T)))^2
 \le a\,[a-E A_k(h(T))]\le a^2.
 \end{split}
 \tag{MS16}
\]
The second line uses only \(K_k\ge0\) and MS14. In particular, for \(F_k>0\),
\[
 \boxed{\quad
 E_{\rm actual}\int_0^T\sum_{i\in I}q_i
  \left(E_{Q_k}[R_C(h(u))^2\phi_k(C)\delta_i^C(h(u))]\right)^2du
 \le\frac{p_k}{4}\left[p_k-\frac{E A_k(h(T))}{F_k}\right]
 \le\frac{p_k^2}{4}.\quad}
 \tag{MS17}
\]
The total nonnegative integral on \([0,\infty)\) is likewise at most \(p_k^2/4\) by monotone convergence. When \(p_k=0\), \(A_k\), \(\beta_k\), \(K_k\) and the payments in MS16--17 vanish; \(c_k=S_k\) can still be positive. No division by the event probability or by a rate is used.

MS17 is a specific original-current squared-mean score payment. Replacing its integrand by \(E_{Q_k}[R_C^4\phi_k\sum_iq_i(\delta_i^C)^2]\) would be a different, larger quantity and is not justified here. The full original source and variance have not been replaced by a two-spin source or by \(F_k^2\); the latter appears only when normalizing this root covariance identity.

## 4. What is new and what remains unpaid

NL's root normalization and signed-field covariance identity, NW11--12's individual-ratio SDE, and the posterior-covariance drift are prior inputs. Old NM20 already proves the finite curvature sign when the query belongs to the hit set. Here the hit set is \(\Lambda\setminus\{k\}\); its nonroot-query sign can be viewed as that mechanism polarized between the nonnegative sources \(X\) and \(\sigma_k\). The remaining root query is paid exactly by the singleton subtraction in MS10--11. Together they close this specified fixed-root mark at every real field. The bounded-supermartingale energy argument itself is elementary; the new paid object is the original marked component mean appearing in MS17.

RV28--30 already bound this event's mean mass from the initial zero-field law, including its exponential scalar-variance upper bound. Those bounds are not counted again. MS12 adds conditional time propagation and the nonnegative explicit drift integral, and MS17 pays one compensated third-response/deletion-score mean in actual time.

The full RP5 expression contains the moving Hessian of the original root component sum and a coupled \(C,D\) Gram factor under the same actual output. MS17 controls one first derivative of the marked root covariance. It supplies no second-derivative bound, no arbitrary marked-matrix propagation, no componentwise likelihood estimate, and no replacement of a square of means by a mean of squares. Neither the complete actual fourth-cumulant tensor budget with observer-independent relative constant nor CV28's fixed-positive-strength original-scale target follows from this result. The original non-Gaussian conformal scaling-limit problem remains open.

## 5. Reading and author status

The source JSON records exact bytes and actual reading ranges. Newly directed overlap reading was NL1--3 and its signed-field paragraph; NW1--3, NW11--15 and the covariance drift near NW20; NM19--20 and their source boundary; and the immutable peer 3.3.3 CL16--19 passage. CL explicitly leaves the general signed-background specified-hit curvature unproved. Only that bounded passage of CL was read in this development, not its full paper or review. The frozen RV28 proof was read directly; this development does not register a fresh review of its DSS or current-switching ancestors.

complex_strip_author found the singleton subtraction and its original-mean score form; root independently checked the drift and proposed using Itô energy; same_component_moment_check41 checked the coefficients, integrability, source-law distinction and the sharpened energy constant. These are author-side contributions, not independent review votes. All mathematics was done by hand. Tools were used only for source retrieval, text handling and metadata. No mathematical program, enumeration, simulation, symbolic checker or old test was run. Only new scratch files were written; all GL44/RV45 and other frozen records, canonical files, other units and remote refs remain unchanged.
