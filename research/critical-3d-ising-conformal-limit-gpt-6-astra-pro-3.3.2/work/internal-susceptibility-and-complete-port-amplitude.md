# Internal susceptibility required by the completed-port amplitude

Unit Ising 3.3.2. Batch141 companion, 2026-10-13 UTC. Complete independent conditional review PASS; root actually read and accepted it at08:20:26 UTC. The [full report and actual reception](review-complete-port-diagonal-cost-ceiling.md) preserve its scope separately from DPC's main review. All mathematical statements and proofs remain identical to the reviewed74-LF author object. Original target OPEN.

Keep the exact DPC setup: beta is subcritical, S finite, D the true induced complement, w_R the full Gaussian, C_R its critical variance, and lambda_R=C_R/W_R. For nonempty S define its actual free induced susceptibility
\[
 \kappa_S=\max_{p\in S}\sum_{u\in S}G_S(p,u);
 \qquad \kappa_\varnothing=0.
 \tag{ISC1}
\]
This is not the ambient chi and is not the susceptibility of a selected backbone inside S.

## Retain the induced row

DPC2's first bound gives sum_j G_S(p_i,p_j)<=6 kappa_S. The same quadratic proof and genuine index-diagonal cost therefore give
\[
 b_S\le\frac{3\kappa_S(F_0^\beta)^2}{C_R},
 \qquad F_0^\beta=\sum_zg_\beta(z)w_R(z).
 \tag{ISC2}
\]
Zero cuts and empty S have b=0. No new normalizer or source law is introduced.

The already paid GT5 bound is lambda_R<=K_lambda R^2 for a fixed finite K_lambda and every real R>=1. Put L_R=F_R^critical(0), W_(2,R)=sum_x w_R(x)^2. The adopted FCM8/BG comparison and GKS give F_0^beta<=L_R and C_R>=W_(2,R)L_R. Also
\[
 W_R\le c_G R^3,\qquad W_{2,R}\ge e^{-3}R^3,\qquad
 c_G=(1+\sqrt{2\pi})^3 .
\]
For the upper bound, the decreasing one-dimensional Gaussian satisfies sum_(n in Z)exp(-n^2/(2R^2))<=1+R sqrt(2pi); take its cube and use R>=1. The lower bound is the elementary Gaussian cube estimate already proved in FCM. Consequently
\[
 \frac{(F_0^\beta)^2}{C_R}
 \le\frac{L_R^2}{C_R}
 \le\frac{C_R}{W_{2,R}^2}
 =\frac{\lambda_R W_R}{W_{2,R}^2}
 \le \frac{K_\lambda c_G e^6}{R}.
 \tag{ISC3}
\]
All critical quantities remain critical; no subcritical chi is inserted into C_R. Combining with DPB19 gives
\[
 \boxed{\quad b_S\le\min\{1/2,A_*\kappa_S/R\},
 \qquad A_*=3K_\lambda c_G e^6.\quad}
 \tag{ISC4}
\]
Thus kappa_S=o(R) forces this certificate amplitude to zero, uniformly over every genuine selected cut and legal weakening in the stated family.

## A precise thin-hole example

Suppose the full induced graph on S is a finite path, a singleton, or a disjoint union of such paths. Write q=tanh beta and q_c=tanh beta_c<1. On a zero-field free path, the root spin is uniform and the edge products are independent with mean q, by the bijection from spins to root spin plus edge products. Hence G_S(p,u)=q^(graph distance) within a path and is zero between paths. There are at most two vertices at each positive distance from a fixed p. Therefore
\[
 \kappa_S\le1+2\sum_{n\ge1}q^n
           =\frac{1+q}{1-q}\le\frac{1+q_c}{1-q_c},
 \qquad
 b_S\le\frac{A_*}{R}\frac{1+q_c}{1-q_c}.
 \tag{ISC5}
\]
This is uniform in the path length, position, number of path components and subcritical beta. The condition concerns the full induced S; retaining a single backbone inside a general current component does not satisfy it.

For the original complete-cut b_S under the unchanged Q, ISC4 also gives, for t>=0,
\[
 Q(b_S\le t)\ge Q(\kappa_S\le tR/A_*).
 \tag{ISC6}
\]
Closed inequalities are preserved. Under nu=D_chi Q both sides multiply by D_chi. No probability estimate for that susceptibility event is supplied.

## Consequence and source boundaries

A constant-order completed-port amplitude needs internal induced susceptibility of order R. This is a necessary condition for this certificate, not a true-response upper bound. Moreover b_S->0 alone does not rule out a growing-field magnetic argument: that argument must still be judged with its simultaneous u,x,epsilon,delta and D_chi budgets. Neither the path example nor ISC6 asserts a frequency of these holes under original Q or closes/refutes the original model.

Root formed this complete companion. DPC1--6 is the explicit premise, frozen blobd963e5826536a8ed0e3f9a20b42429b88c923950 atcommitc616e8203969c935b7207fc9cd41ae7f2b74d13d. Its separate complete independent review was actually read and accepted by root at07:46:58 UTC. ISC's conditional review supplies no second DPC vote. ISC2 may also be read directly as DPC's displayed row proof with its first bound retained.

The critical potential comparison is FCM8 in adopted batch140, commitf7aa633bc4b193829d5b2b9470270d5e44000c34, work/component-forest-cavity-mass-ceiling.md, blobb4a0c2e1ee2e015a13cbf7965a0f3e81930399a8; root wrote and actually received its completed independent review. Its BG source scope remains the stated lines1--96, not an inherited full ancestor audit.

The upper growth input is GT5, work/growing-component-small-loss-and-finite-amplitude-hybrid.md, blob265ace9dfa1c28dd54d889b71c3f3019e238007a atcommit4c14d330620cd5d8a42b44c25f04377767e7d44c. Root actually reread the complete first120 lines, including GT1--5, for this argument. The previously paid complete GT report/source reception remains as recorded in batch138; no new GFR/EFNR primary-ancestor audit is claimed.

The independent ISC reviewer /root/cfr137_focused_review completely read this frozen74-LF object and the73-LF DPC premise, freshly read GT1--120 including GT5, and reused its completed FCM140 review and bounded BG reading. Its actual verification interval was07:57:31--08:13:20 UTC; root received and actually accepted the complete report later, at08:20:26 UTC. No broader ancestor audit or peer-report adoption is attributed to that reviewer.

No mathematical program, numerical work, simulation, graph/current enumeration, CAS or formal checker was used. Other units remain equal and read-only. The original-Q lower-tail and compatible magnetic estimates, Binder amplitude, pure-power normalization, unique full-real-mesh non-Gaussian field and OS/Mobius conclusions remain OPEN.
