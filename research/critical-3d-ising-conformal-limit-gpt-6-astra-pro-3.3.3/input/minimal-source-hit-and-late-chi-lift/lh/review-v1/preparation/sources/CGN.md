# The capped original completion pays the target-neighbourhood error

Ising 3.3.1; P47 author companion, 2026-10-09 UTC. Authors: p42_signed_bridge, root and p42_active_response. The first author performed the fresh CD source audit and reconstructed this application; root proposed the CD-to-GN application and its scope, and root/p42_active_response supplied the existing original-law GN interface. This is a new complete author candidate, pending a new complete nonauthor review. The old GN manuscript and all peer/frozen files remain unchanged.

**Result.** Ising 3.3.3's CD-v2 completed-density cap applies to the same original CR/FD/OC experiment used in GN. Pulled back to the original complete-current sample space, it pays GN's target-neighbourhood error by \(\Lambda b_R(L)\). At the already fixed logarithmic radius and threshold \(\Lambda_R=\delta_R^{-\theta}\), this is \(O(\delta_R^{1-\theta}\log^3(1/\delta_R))\). This upper estimate needs no initial \(L^p\) assumption. The original PQ positive lower comparison and its other initial-moment uses retain their hypotheses. No upper bound for the remaining source-normalized long-arm mean is obtained.

The new contribution is this application and its full-current measurability check. The cap itself is CD9–11, the neighbourhood mechanism is TH/GN8–9, and the original record, common kernel and completed answer are CR/FD/OC. The source ledger binds the exact immutable reads. Peer review status is provenance, not a new independent review of this companion.

## 1. Keep the original probability space and physical observation

Use GN1–5 at each fixed real Gaussian scale \(R>0\): the genuine free critical nearest-neighbour model on \(\mathbb Z^3\), \(t=\tanh\beta_c\in(0,1)\), all original weights \(w_R(z)=e^{-|z|_2^2/(2R^2)}\), and original \(V,\delta\). Write
\[
 \pi(x,y)=\frac{w_xw_yG_0(x,y)}V,\qquad
 P^{\mathrm{full}}=\mu^{\mathrm{full}}\otimes\pi .
 \tag{CGN1}
\]
Here \(\mu^{\mathrm{full}}\) samples the physical generating marks \(a,b\) with their original pair prior and two complete integer currents with sources \((a\triangle b,\varnothing)\). Its pushforward by the unchanged nominal NS algorithm to the complete ordinary parity record is OC's \(\mu\). Thus the record-and-target pushforward of \(P^{\mathrm{full}}\) is exactly OC2/CD2's \(P\). No extra current is sampled by this pullback.

Let \(\tau\) be ordinary NS completion, \(T\) the original stop before a target-separating answer or at ordinary completion, and \(\nu\le T\) exactly the original CR crossing/guard stop. Its pre-answer likelihood satisfies
\[
 R_k=\frac{g_{H_k}(S_{1,k}\triangle xy)}
              {G_0(x,y)g_{H_k}(S_{1,k})},
 \qquad \xi=R_0,\qquad
 k<\nu\Longrightarrow R_k\le\Lambda .
 \tag{CGN2}
\]
The exact priority tests \(R_k>\Lambda\) first, including at \(k=0,T\), then common termination, then the prospective covariance guard. The last answer that produces a crossing is retained and can overshoot \(\Lambda\).

Here \(H_k\) removes exactly the queried physical edges, \(S_{i,k}\) are the original nominal sources, and \(g_H(S)=\langle\sigma_S\rangle_H\). The proper first-shift measure \(N_1\) retains its actual initial four-source measure and switches only the first current's source by \(x\triangle y\). All physical repetitions remain; symmetric difference is used only for boundaries.

For the same initial event \(A\), original/shifted joint two-colour kernels \(p_k,q_k\), and supported original answer \(z_k\), set
\[
 \begin{gathered}
 L_0=\mathbf1_A\xi,\qquad
 L_{k+1}=L_k\min\{1,q_k(z_k)/p_k(z_k)\}\quad(k<\nu),\\
 0\le L_k\le\mathbf1_A\min\{\xi,R_{k\wedge\nu}\},\qquad
 \bar h_k=\mathbf1_{\{k<\nu\}}(L_k-L_{k+1}),\\
 h_k=\mathbf1_{\mathcal E_{R,k}}\bar h_k,\qquad
 J_g=\sum_k g_k\bar h_k,\quad 0\le g_k\le1 .
 \end{gathered}
 \tag{CGN3}
\]
Freeze \(L\) after \(\nu\). Only original-supported answers are evaluated; a zero common density stays zero, common forced nonseparating answers create no loss, and target-separating answers are not read. The retained test \(\mathcal E_{R,k}\) is FD's original predictable test. For that choice of \(g\), \(J_g\) is OC's actual completed density and its mass is
\(M_R=E_P\sum_k h_k=\mathfrak D_A(\mathcal E_R)\le E_P[\mathbf1_A\xi]\le3\).
The bounds below also permit a full-sample measurable multiplier \(g\in[0,1]\); only the predictable case is given OC11's compensator identity.

## 2. Pull back the completed cap before using a full-current event

CD9–10 gives, and the same finite-record argument proves here,
\[
 \boxed{\quad
 0\le J_g\le\mathbf1_A\min\{\xi,\Lambda\}\le\Lambda .
 \quad}
 \tag{CGN4}
\]
Indeed, if the selected sum is nonzero, let \(j\) be the first index with \(g_j>0\) and \(\bar h_j>0\). Then \(j<\nu\), so \(L_j\le R_j\le\Lambda\), and pathwise nonnegative telescoping gives
\[
 J_g\le\sum_{k=j}^{\nu-1}(L_k-L_{k+1})
       =L_j-L_\nu\le L_j\le\Lambda .
\]
Independently \(J_g\le L_0=\mathbf1_A\xi\). Outside \(A\) it is zero. Increasing finite partial sums give the same assertion for a countable series. Equivalently, under this exact CR priority, \(\xi>\Lambda\) forces \(\nu=0\); otherwise the total loss is at most \(\xi\). A post-answer likelihood overshoot cannot increase \(L\).

The inequality is a statement on every supported original record. Its pullback therefore holds \(P^{\mathrm{full}}\)-almost surely. For any nonnegative measurable full-current score \(F\),
\[
 E_{P^{\mathrm{full}}}[J_g F]
 \le E_{P^{\mathrm{full}}}
       [\mathbf1_A\min\{\xi,\Lambda\}F]
 \le\Lambda E_{P^{\mathrm{full}}}F .
 \tag{CGN5}
\]
The complete marked positive-union component \(K\) of the original currents need not be measurable from the ordinary terminal parity record. Consequently applying CD11 literally only on that record would not suffice for a test of \(K\). Equation CGN5 instead pulls back CD9's pointwise cap to the already existing full-current space GN uses, and then multiplies by the test. For the original predictable \(g\), this lifted completed measure has exactly OC's record pushforward: \(\bar h_k=L_k(p_k(z_k)-q_k(z_k))_+/p_k(z_k)\), with the original continuation through \(\tau\). A further full-current multiplier is a restriction of this measure; its conditional future is not asserted to remain the unfiltered original continuation.

There is no proper-\(Q\) change of measure here. In particular CD14's common-\(T\) formula is not used for a future full-current event. Nor is an \(L_kv_k\) compensator inserted into such an event. The inequality bounds the actual answered decrement sum, not \(\sum g_kL_kv_k\) pathwise and not \(J_g/R_T\).

## 3. Apply the cap to the unchanged target-neighbourhood error

Keep GN's rooted queried-odd genealogy \(\mathcal C_k\subset K\) and, for integer \(L\ge0\), define
\[
 \begin{gathered}
 \mathsf{Bad}_L=
 \{\operatorname{dist}_\infty(\{x,y\},K)\le L+1\},\\
 \mathsf{Far}_{k,L}=
 \{\operatorname{dist}_\infty(\{x,y\},\mathcal C_k)>L+1\},\\
 \chi_k=P_{H_k}^{S_{1,k}\triangle xy,\varnothing}
                (x\not\leftrightarrow y)\in[0,1],\\
 \mathcal I_R=E_P\sum_kh_k\chi_k,\qquad
 \mathcal I_R^{\mathrm{far}}(L)
   =E_P\sum_kh_k\mathbf1_{\mathsf{Far}_{k,L}}\chi_k .
 \end{gathered}
 \tag{CGN6}
\]
The fixed-prefix probability \(\chi_k\) is not the disconnection indicator in the original sampled currents. Only its bound by one is used here.

Write \(q_*=\sup_z(\sum_u w_uG_G(z,u))^2/V\). GN8–9, with its original independent target-pair prior and full Gaussian, supplies
\[
 P^{\mathrm{full}}(\mathsf{Bad}_L)\le b_R(L),
 \qquad b_R(L)=\min\{1,2(2L+3)^3q_*\}
 \le\min\{1,16(2L+3)^3\delta_R\}.
 \tag{CGN7}
\]
The two targets need not be independent of each other. Their joint prior is independent of the complete generating currents. The constant eight in \(q_*\le8\delta_R\), and hence the displayed sixteen, are precisely GN's already proved all-real Gaussian calibration.

If \(\mathsf{Far}_{k,L}\) fails, then \(\mathsf{Bad}_L\) holds on the same full original sample. Using \(0\le\chi_k\le1\), CGN4–7 give
\[
 \boxed{\quad
 0\le \mathcal I_R-\mathcal I_R^{\mathrm{far}}(L)
 \le\min\{M_R,\Lambda b_R(L)\}.
 \quad}
 \tag{CGN8}
\]
For clarity the pathwise step is
\[
 \sum_kh_k\mathbf1_{\mathsf{Far}_{k,L}^c}\chi_k
 \le\left(\sum_kh_k\right)\mathbf1_{\mathsf{Bad}_L}
 \le\Lambda\mathbf1_{\mathsf{Bad}_L}.
\]
On exactly the previous IP-H family, with fixed \(1<p<2\), \(r=1-1/p\) and \(\|\xi\|_{L^p(P_U)}\le B_p\), the old GN11 bound remains available. Thus the upper bound in CGN8 may additionally be replaced by
\(\min\{M_R,\Lambda b_R(L),B_p b_R(L)^r\}\).
Only the last member of this minimum invokes IP-H. No \(p=2\) or late-source moment is used.

## 4. The existing radius gives a vanishing error without IP-H

Retain the old parameters
\(0<\theta<1\), \(0\le\alpha<1-\theta/2\), \(0<\sigma<1/2\),
\(\gamma=\alpha+\theta/2>0\),
\(\Lambda_R=\delta_R^{-\theta}\), and the same \(\rho\) and
\(\mathcal E_{R,k}
=\{G_0(x,y)<\delta_R^\gamma\}\cap\{Z_k<\delta_R^\sigma\}\).
For \(0<\delta_R\le\min\{1/2,e^{-12|\log t|/\gamma}\}\) choose exactly GN12,
\[
 L_\delta=\left\lfloor
       \frac{\gamma\log(1/\delta_R)}{12|\log t|}
                    \right\rfloor,\qquad
 \mathcal I_R^{\mathrm{ball}}=\mathcal I_R^{\mathrm{far}}(L_\delta).
\]
These are the previous analytic restriction and radius, not a changed stop or mark cutoff. CGN7–8 imply
\[
 \boxed{\quad
 0\le\mathcal I_R-\mathcal I_R^{\mathrm{ball}}
 \le16(2L_\delta+3)^3\delta_R^{1-\theta}
 =O_{t,\gamma,\theta}
   \!\left(\delta_R^{1-\theta}\log^3(1/\delta_R)\right)=o(1).
 \quad}
 \tag{CGN9}
\]
This is a conditional statement along any specified positive-deficit collapse family in the same original model and observation; no such family is constructed. The error estimate itself requires neither H nor IP-H. Their assumptions remain where the earlier positive-mass or mark-estimate results invoke them. At a fixed scale CGN8 is meaningful for any \(\Lambda>1\); the growing-threshold choice only uses positive \(\delta_R\).

The existing GN ball geometry is preserved: the old mark condition forces \(|x-y|_\infty>4L_\delta\), and \(\mathsf{Far}_{k,L_\delta}\) keeps the complete incident edge layer of each ball unqueried. No Gaussian tails or coincident physical marks have been discarded. If \(x=y\), the response and query-disagreement contribution vanish. If \(a=b\), the original nominal trace completes at zero and query sums vanish while \(K\) remains its true marked current component.

## 5. What remains in the original positive comparison and source cost

On precisely the existing PQ/GN16 lower-bound hypotheses, put
\[
 B_{\mathrm{near}}(R)=
 \min\{M_R,\Lambda_R b_R(L_\delta),B_p b_R(L_\delta)^r\}.
\]
The same earlier deduction now gives
\[
 \begin{aligned}
 \mathcal I_R^{\mathrm{ball}}\ge{}&
 \psi\!\left([(1-\Lambda_R^{-1})n_A-\ell_R]_+\right)
 -\mathfrak D_A(\mathcal E_R^c)\\
 &-B_p\!\left[
      n_A/\Lambda_R+\ell_R/(1-\rho)+d_A\right]^r
 -B_{\mathrm{near}}(R),
 \qquad \psi(u)=u-\log(1+u).
 \end{aligned}
 \tag{CGN10}
\]
All symbols and hypotheses in this line are the original ones: \(n_A\) is CR's first-shift crossing mass, \(\ell_R=E_P(1-\kappa_\tau)\le\delta_R\), and \(d_A\) is the old original separating mass. This is an inherited PQ/GN lower comparison with just the final neighbourhood upper error improved. In particular its initial-density control, discarded-query estimate and terminal common-survival estimate are not supplied anew by CD. The old conclusion \(\liminf\mathcal I_R^{\mathrm{ball}}\ge n_0-\log(1+n_0)>0\) still requires the old family and eventual \(n_A\ge n_0>0\). The whole lower theorem has not become a no-IP-H theorem.

The paid upper error does not change GN18/GN23's exact remaining prefix mean:
\[
 \mathcal I_R^{\mathrm{ball}}
 =\sum_{k,\beta_k,x,y}
 W_4G_0t^{n_k+1}\zeta_{F_k+e_k}^{\,2}
 \mathbf1_{\{k<\nu,\mathcal E_{R,k},\mathsf{Far}_{k,L_\delta}\}}
 L_k\frac{s_2}{s'}|\mathfrak d_k|
       \int\Theta_k(\omega)\,\Pi_k^{\mathrm{out}}(d\omega).
 \tag{CGN11}
\]
Here the notation is exactly GN18–23: \(n_k\) is the two-colour odd-edge count, \(\zeta\) the critical finite parity-cylinder probability, \(s'=g_{H_k}(S_{1,k}\triangle xy)>0\), \(s_2=g_{H_k}(S_{2,k})>0\), and \(\mathfrak d_k\) the original edge-insertion determinant. The actual exterior marginal \(\Pi_k^{\mathrm{out}}\) retains all four local source-current factors and their source-dependent normalization. The shifted-source factor \(s_2/s'\) has not canceled.

CD12's \(\Lambda\delta\) terminal spin-variance budget alone does not bound this auxiliary source response or the no-through exterior contribution \(J_0\). The step used here was CD9's completed cap together with GN's actual original-current neighbourhood probability. There is still no original-law vanishing estimate for the remaining auxiliary exterior mixture, no comparison turning its \(\chi_k\) or no-through score into an already paid ordinary terminal score, and no replacement of the original TV/KL or odd-capture obligations.

## 6. Passage, attribution and audit boundary

This proof is defined directly on GN's already constructed critical full-current law at each fixed real \(R\). That law retains the established order: fixed physical sources and finite source support, genuine outer free-volume limit, then restoration of the full summable Gaussian at fixed \(R\). The original \(\tau,T,\nu\), their kernels and the strict threshold tests are evaluated in this actual law. The cap proof is pathwise on finite prefixes and passes by nonnegative sums; its full-current pullback uses only the record map. No discontinuous cap indicator, global component event or growing radius is passed through a new weak-limit claim. No mean lifetime, inverse moment, new current/FK coupling or alternative completion is required.

CD9–11 is credited to peer333's author NI; its complete peer review and v2 future-restriction clarification were freshly read. CR10, FD6–7 and OC9–13 remain the exact original inputs. TH and GN own the neighbourhood and Gaussian calibration used here. Root/p42_active_response/p42_signed_bridge are authors of this application; none supplies its new independent review vote. The prior frozen NT191 positive-source-mixture note remains unreviewed author exploration and is not a proof input.

Fresh complete semantic reads for this companion are CD209, its review87, own FD333, OC245 and GN468; CR was freshly read through LF170. CD's source ledger was used only in the selected ranges and structured navigation recorded separately, and ENTRY only for navigation. No peer primary-paper reading, ancestor re-review or remote status verification is inherited from another agent. No mathematical program, numerical test or symbolic checker was run. Exact source/file identity bookkeeping is separate. The original O1–O5 problem remains open.

