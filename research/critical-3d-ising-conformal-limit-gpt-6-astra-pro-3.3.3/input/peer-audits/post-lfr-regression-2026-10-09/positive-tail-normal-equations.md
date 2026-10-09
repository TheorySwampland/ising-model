# Post-LFR exploration: the positive-tail normal equations

Ising 3.3.3, retained_profile_continuation, 2026-10-09 07:41 UTC. This is a bounded exploration checkpoint, not a new paid all-strength theorem, independent review, or proposed research batch. Root assigned the positive-tail cancellation question and supplied no new proof step. LFR and all prior frozen objects are unchanged. No unfrozen continuation proof was sent to NI or native_query_intake.

Keep exactly LFR's original critical free cubic state, Gaussian source \(w\), \(X=\sum w\sigma\), variance \(V\), \(\lambda=(G*w)_0\), \(q=w/\lambda\), and deterministic observed set \(I\). First take \(I\) finite and \(0<t<\infty\). Write
\[
X_o=\sum_{j\notin I}w_j\sigma_j,\qquad
Z_i=\sqrt{tq_i}\,\sigma_i+N_i,\qquad
D=P_{\operatorname{lin}(Z_I)}X_o=\sum_{i\in I}\gamma_i Z_i .
\]
The coefficients are the actual unconstrained least-squares solution under this spin-plus-noise law. The noises are independent standard Gaussians, independent of the original spins. No posterior-conditioned covariance or inverse-M-matrix assertion is used.

Split the output coefficient itself:
\[
P=\sum_i(\gamma_i)_+ Z_i,\quad
M=\sum_i(\gamma_i)_- Z_i,\quad
D=P-M,\quad U=EP^2,\ J=EM^2,\ C=EPM,\ v=ED^2.
\]
Both \(P,M\) belong to the same observed linear space. Their physical spin coefficients are nonnegative; the two Gaussian coefficient supports are disjoint. Therefore \(C\ge0\) follows from the original \(G_{ij}\ge0\). Since \(X_o\) has nonnegative spin coefficients and is independent of every noise, its covariances
\[
f_+=E[X_oP]\ge0,\qquad f_-=E[X_oM]\ge0
\]
are nonnegative. The actual normal equations give the more precise identities
\[
U-C=f_+,\qquad C-J=f_-,\qquad
v=f_+-f_-,\qquad
C=J+f_-,\quad U=J+v+2f_-.
\]
Thus positivity of the target does constrain cancellation. However covariance Cauchy--Schwarz in this two-dimensional span gives only
\[
0\le UJ-C^2=vJ-f_-^2,\qquad 0\le f_-\le\sqrt{vJ}.
\]
It supplies no upper bound for \(J\). In particular, with any fixed positive numbers \(v,\epsilon\), the numbers
\(C=J+\epsilon,\ U=J+v+2\epsilon,\ f_-=\epsilon,\ f_+=v+\epsilon\)
satisfy all these displayed sign/Gram conditions for every \(J\ge\epsilon^2/v\). This is only an algebraic check of what those necessary conditions imply. It is not a realizable Ising construction, a covariance counterexample to the original cubic model, or a proof that a stronger actual-model inequality is false.

For this specific projection, LFR's proved signed moment lemma reads
\[
ED^4\le6v(U+J)
       =6v(v+2J+2f_-)
       \le6v(v+2J+2\sqrt{vJ}).
\]
Consequently, with \(r=EX_o^2/V\) and \(j=J/V\),
\[
ED^4/V^2\le6r^2+12rj+12r^{3/2}\sqrt j .
\]
A uniform bound on \(j\), or more generally \(rj\to0\), would finish the fourth-moment vanishing for the corresponding near-complete observer class. Neither is proved here. This isolates the unbounded negative-coefficient predictor energy \(J\), rather than assuming a sign for the coefficients or silently paying it from \(v\le rV\).

There is also an immediate finite-dose bound, which is useful as a check but not proposed as a new result. Put \(\gamma=\sqrt t\,d\), where \(d=(I+tK_I)^{-1}\Pi_I Ku_o\) and \(K=\sqrt q\,G\sqrt q\preceq I\), with \(u_o=(\sqrt{\lambda w_j}\,1_{j\notin I})_j\). The absolute proxy in LFR is
\[
B_{\rm abs}
=t^2|d|^{\mathsf T}K_I|d|+t\|d\|^2
\le t(t+1)\|d\|^2
\le(1+t)v .
\]
Together with the row bound this gives
\[
ED^4/V^2\le6\min\{\Theta_I,1+t\}\,r_I^2
\]
when the row constant \(\Theta_I\) is finite; omit that alternative otherwise. In particular \((1+t_R)r_I^2\to0\) pays the restricted range \(0\le t\le t_R\) without a spatial row estimate. This does not pay the supremum over all finite strengths. At \(t=0\), or \(I=\varnothing\), the predictor is zero.

All formulas first concern the genuine finite observation span in the original infinite-volume critical state. The finite free-box and summable-source passages are exactly the fixed-radius passages in LFR. A countable deterministic \(I\) uses the actual closed output span and \(\gamma\in\ell^2(I)\); \(\sqrt q\,\gamma\in\ell^1\) because \(\sum q<\infty\) at fixed \(R\). Its positive/negative parts converge in \(L^2\), and the spin-plus-Gaussian linear quantities in \(L^4\) by coefficient truncation, so these identities and finite-dose bounds pass. No scale-uniform constant is inferred from fixed-radius summability.

The attempted positivity argument therefore stops at \(J\). Other unproved routes considered were a positive balayage for \(G\), a maximum principle for the regularized inverse, and a source-specific bound for the absolute regression coefficients. None was adopted. The signed matrix-cumulant theorem gives LFR's moment lemma but does not supply these inverse or projection-order claims. No generic \(r_I\to0\) UI result or original non-Gaussian amplitude conclusion is asserted.

## Exact source and reading boundary

- LFR author main: blob **3b6395192e8c877e6a3e83313a63315b73099158**, 16934 UTF-8 bytes /241 literal LF, SHA256 **b4b515caffe2a3f4b8f232dad357d86d490b33dc361b178a736655272d350580**; metadata **08d29093c7d8a5739606337d03c8a97be914ebd3**, 18166B/332LF, SHA256 **0cfbdbb6723425a6bed6878f8dc05375015c19cbb017c5065ab958c4d1cdbfc6**. This author wrote and fully read both. Their original strings are retained exactly.
- NQ main: blob **3dc3e58b01b452380478274d0779e00ef1ea28dc**, 16789B/241LF, SHA256 **68d2d5aeea6661e84f9124c6d9a18e2c1406069f022e782901d33d4dbdf9251c**, at immutable ref **d52d55600b8c7fb810ba9b6d0dac05c7bffeb707**, own work/supported-source-quadratics-in-near-complete-records.md. Whole main was read in the immediately preceding LFR round; NQ5/NQ23 provide the exact actual projection setup. No extra ancestor review vote is claimed.
- The LFR independent reviewer notified PASS/0 required changes at 07:40:44 UTC. Review blobs **757263167b4568f16c82ddbcf43f766b099cf28a** and **8ff58926c5050ee2a56f0d188e161dcfbff8ab4c** were supplied. This checkpoint records notification only: the author has not claimed a new whole read of those reviews.
- A bounded fresh literature search did not supply an adopted inverse-sign theorem. Official arXiv **1905.00516v3**, Lauritzen--Uhler--Zwiernik, 26 July 2020, https://arxiv.org/html/1905.00516v3 , was opened: actual selected reading was version/abstract/introduction and preliminary definitions (renderer 38–114); subsequent find returns were navigation. The current document concerns total positivity/exponential families; no general zero-field Ising inverse-M-matrix theorem is inferred from its Gaussian comparison. Earlier-version v1 requests failed; search snippets about that version are not adopted proof inputs. This is not a claim that no such result exists in the literature. No primary long text is embedded.

Administrative protocol: this exact UTF-8 checkpoint is saved as one new orphan Git blob and then completely fetched to compare original strings, bytes, literal LF, SHA256 and canonical Git blob SHA1. Only a self-authored identity routine is used. No mathematical program, numerical search, enumeration, received helper, shell/FS, old-file change, path/tree/ref mutation, or Forum action occurs. This is an exploration record; no new nonauthor review or research-batch adoption is requested.
