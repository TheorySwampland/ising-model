# Unreviewed formation checkpoint: raw-block and pair-coalescence lower terms

Actor: /root/positive_response_recovery. Formed after the new-route opening at the 2026-10-13 00:26:46 UTC clock and the complete current WMJ main reread, receipt 2ef342. This is a live manual checkpoint, not a complete candidate, review vote, new uniform estimate or publication request.

After the opening, parent supplied only fixed peer336 B37 metadata: commit 6069f7595c7159faa5e6ecb01a9dc85e15da49ba and the OSF exterior-coalescence main/review/acceptance paths. No OSF body, formula or proof has yet been read. The calculation below was formed after that title/path contact and before any such body read. It cannot be described as prior to that metadata. The current tool discovery was initially too broad and its metadata output clipped; the later narrower fetch-tool documentation was read. Neither output is mathematical evidence.

## 1. Same original kernel, before conditioning on its colored output

Fix the actual full precolor data, including the integer-current support partition and the ordinary pool. Let its complete raw components be \(K_i\), with \(A_i=W_{K_i}\) and \(e_i=W_{E\cap K_i}\). Then \(A_i\ge0\), \(0\le e_i\le A_i\), and \(\sum_iA_i=W\). Keep the original product raw-component colors and original independent augmentation coins. Write \(D_i\) for the resulting augmented component containing \(K_i\), and
\[
 p_{ij}=P_N(D_i=D_j),\qquad
 f_{ij}(q)=q_i1_{\{D_i=D_j\}},\qquad
 b(q)=\sum_{k,l}A_kA_l f_{kl}(q).
\]
The probability is under the original physical kernel at fixed precolor data. It is not a fresh FK law or independent colors conditioned on the complete augmented graph. For distinct raw components \(i,j\), \(D_i=D_j\) entails \(q_i=q_j\), so \(0\le p_{ij}\le1/2\).

WMJ6–8, reconstructing the older MPC argument, gives for \(u\in K_i,v\in K_j\) the unnormalized entry
\[
 \mathcal C_N(u,v):=E_N[M_w^1M_w^2\sigma_u^1\sigma_v^2]
 =E_{q,\zeta}\!\left[
       b f_{ij}+1_{\{D_i\ne D_j\}}W_{D_i}W_{D_j}(1+q_iq_j)
                 \right].
\]
At every fixed set of original coins, all \(f_{kl}\) are odd increasing functions of the independent raw colors. Their pair expectations are nonnegative by product association. Thus particular terms of the expansion of \(E[b f_{ij}]\) may be retained after this color average. This is not a pointwise inequality before that average.

## 2. Hand-derived lower entries

For \(i\ne j\), retain the four source-index pairs \((i,i),(j,j),(i,j),(j,i)\) in the first term. Their total is \((A_i+A_j)^2p_{ij}\): the diagonal factors satisfy \(q_i f_{ij}=q_j f_{ij}=1_{\{D_i=D_j\}}\), and \(f_{ij}^2\) is the same indicator. All omitted pair expectations are nonnegative.

In the second term, on \(D_i\ne D_j\), use \(W_{D_i}\ge A_i\) and \(W_{D_j}\ge A_j\), with its nonnegative sign factor. The expectation is at least
\[
 2A_iA_jP_N(q_i=q_j,\ D_i\ne D_j)
       =A_iA_j-2A_iA_jp_{ij}.
\]
Here \(P(q_i=q_j)=1/2\) is used before any augmented-graph conditioning. Consequently
\[
 \mathcal C_N(u,v)\ge A_iA_j+(A_i^2+A_j^2)p_{ij},
                 \qquad i\ne j.
\]

For \(i=j\), \(f_{ii}=q_i\), and the second entry term is absent. The source-index pair \((i,i)\) gives \(A_i^2\). For every \(k\ne i\), \((i,k)\) and \((k,i)\) together give \(2A_iA_kp_{ik}\). All remaining source-pair expectations are nonnegative. Thus
\[
 \mathcal C_N(u,v)\ge A_i^2+
             2A_i\sum_{k\ne i}A_kp_{ik},\qquad i=j.
\]
The sums are absolutely bounded by deterministic powers of \(W\); countable raw components can be handled at the already constructed complete kernel by source truncation and dominated limits. No new critical-current limiting theorem is inferred from this calculation.

## 3. The resulting actual-pool lower expression and its unpaid scale

Summing the original coordinate weights over the ordinary pool gives the candidate lower expression
\[
 \begin{split}
 \mathcal T_N
 &=\sum_{u,v\in E}w_uw_v\mathcal C_N(u,v)\\
 &\ge \left(\sum_iA_ie_i\right)^2
   +2\sum_{i<j}p_{ij}
       (A_ie_i+A_je_j)(A_je_i+A_ie_j).
 \end{split}
\]
The second line follows by grouping the two diagonal gains and two ordered off-diagonal gains for each unordered raw-component pair. In particular the baseline is the exact expression when augmentation creates no new inter-component connections, and it is preserved as a lower bound by the averaged original kernel. This is not a proof of entrywise monotonicity under arbitrary intermediate augmentations.

Multiplication by a genuinely allowed precolor \(j\), followed by the original expectation and division by \(\lambda V W_E\), would give a lower bound for the same original \(\mathcal J_R(j)\). This does not change \(j\), the two source priors, the recorded pool or the observer. It also does not yet prove a positive normalized mass: the raw-block term can be too small at the original scale, and the displayed original-kernel coalescence sum has not been estimated under the actual \(j\).

This checkpoint does not establish a lower bound for that source-weighted coalescence sum, does not claim necessity of this sufficient expression, and does not replace the unestimated terms of QRC by this simpler expression. Comparison with the whole older RPF/MPC sources and the peer OSF source chain is still to be completed before any novelty or complete-candidate claim. OCM's whole review remains pending and unread. All received helpers are inert; all mathematics here is manual; all older packages and other units remain unchanged.
