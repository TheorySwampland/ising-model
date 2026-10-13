# Two pendant arms separate the source-weighted root mean from the maximum row

Unit Ising 3.3.2. Batch143 conditional companion to the independently accepted RRT143, 2026-10-13 UTC. The complete ARM1--5 manuscript received conditional independent PASS with zero required corrections; root actually read and accepted the full report at2026-10-13 10:45:16 UTC. Its explicit RRT and retained critical-divergence premises remain identified below. Original target OPEN.

## 1. A genuine induced lattice family

Fix0<beta<beta_c, q=tanh(beta) in(0,1), c=q^(-1)>1. Let H be a finite induced lattice cube with distinct boundary vertices a,b on opposite faces. Attach two outward straight lattice arms of length L at a and b. Choose their directions so their only adjacencies to H are the attaching edges and there are no edges between the arms. The resulting full induced set is S_L. Write a_i,b_i for arm vertices at distance i=1,...,L from the core. Every edge has the original homogeneous beta.

Use the connected internal matrix A_H and source row r_H of RRT1, with
d=A_H(u,u)>0 (independent of u), h=A_H(a,b)>0, and R_H=sum_u r_H(u).
Every arm edge is a bridge. When a connected total current has boundary p triangle v, its arm-edge parities are forced by which side contains each source. The core's positive support must itself connect H: the pendant arms cannot join separate core components. RRT3--4 therefore give, after division by
W_L=(sinh(beta))^(4L), the exact factors
\[
\begin{array}{ll}
 A_{S_L}(u,v)/W_L=A_H(u,v), &u,v\in H,\\
 A_{S_L}(a_i,v)/W_L=c^i A_H(a,v), &v\in H,\\
 A_{S_L}(b_i,v)/W_L=c^i A_H(b,v), &v\in H,\\
 A_{S_L}(a_i,a_j)/W_L=d c^{|i-j|},&
 A_{S_L}(b_i,b_j)/W_L=d c^{|i-j|},\\
 A_{S_L}(a_i,b_j)/W_L=h c^{i+j}.&
\end{array}
 \tag{ARM1}
\]
The formula includes i=j: the repeated source cancels but the marked vertex stays. Positivity h>0 follows by using a spanning tree in H with odd counts on its a--b path and positive even counts elsewhere.

Put T_L=sum_(i=1)^L c^i and U_L=sum_(i,j=1)^L c^|i-j|. Summing the complete ordered pair matrix gives
\[
 R_{S_L}/W_L
 =R_H+2[r_H(a)+r_H(b)]T_L+2dU_L+2hT_L^2.
 \tag{ARM2}
\]
Here U_L=L+2sum_(k=1)^(L-1)(L-k)c^k=O_beta(c^L), whereas T_L is of order_beta c^L. With H,beta fixed, the two opposite-arm source sectors therefore dominate.

## 2. The exact limiting root distribution and its spin-row mean

Let rho_L(p)=r_(S_L)(p)/R_(S_L), the reversible source-root distribution from RRT8 on this fixed set. Define the comparison probability
pi_L(a_i)=pi_L(b_i)=c^i/(2T_L), with zero mass on H. The positive opposite-arm contribution to rho_L has exactly the distribution pi_L, and its total weight tends to1 by ARM2. Consequently rho_L and pi_L have total variation distance tending to zero at this fixed H,beta.

Under pi_L, the arm label is equiprobable, and k=L-i has probability c^(L-k)/T_L, k=0,...,L-1. This converges in total variation to the geometric law (1-q)q^k, k>=0. No original-Q reweighting or annealed asymptotic is inferred from this conditional root calculation.

Write s_L(p)=sum_(v in S_L)G_(S_L)(p,v). The spin covariance factors exactly across each bridge of an Ising zero-field tree attachment: conditioning the attaching spin leaves mean q^i times that spin at arm distance i. Hence for p=a_i,
\[
 s_L(a_i)
 =\sum_{j=1}^L q^{|i-j|}
   +q^i\sum_{v\in H}G_H(a,v)
   +q^iG_H(a,b)\sum_{j=1}^Lq^j,
 \tag{ARM3}
\]
and similarly on the other arm. All core and other-arm terms tend to zero for fixed distance k from the outer tip as L grows. The own-arm sum converges to
\[
 s_\infty(k)=\frac{1+q}{1-q}-\frac{q^{k+1}}{1-q}.
\]
For every p,L, induced-graph GKS bounds s_L(p) by the same finite ambient chi_beta. Thus the two total-variation passages and bounded convergence at fixed beta,H are legitimate. Averaging the displayed half-line row under (1-q)q^k gives
\[
 \boxed{\quad
 \sum_{p\in S_L}\rho_L(p)s_L(p)
 \longrightarrow
 c_{\rm arm}(q)=\frac{1+q+q^2}{1-q^2}.
 \quad}
 \tag{ARM4}
\]
Indeed E q^(k+1)=q/(1+q); substituting in s_infinity yields ARM4. The limiting constant is independent of H.

Meanwhile kappa_(S_L)=max_p s_L(p)>=max_(u in H)sum_(v in H)G_H(u,v) by GKS. The source-root mean can therefore stay at the finite arm value while the core maximum is as large as the chosen core allows.

## 3. No deterministic scale-uniform comparison, without an annealed claim

Let q_c=tanh(beta_c)<1 and C_arm=c_arm(q_c)<infinity. The already retained critical susceptibility divergence supplies finite cubes H whose critical free root row is arbitrarily large: first take a finite cutoff with a large infinite critical sum, then a finite containing free box approximating those finitely many correlations. Finite-graph continuity in beta gives a beta<beta_c, as close to beta_c as needed, for which the same H row remains arbitrarily large. This uses no critical exponent.

For any eta>0, choose such beta,H with maximum core row>2C_arm/eta. Then take a finite L so large that the source-root mean in ARM4 is below2C_arm. The genuine induced S_L satisfies
\[
 \boxed{\quad
 \frac{\sum_{p\in S_L}r_{S_L}(p)s_L(p)}
      {R_{S_L}\kappa_{S_L}}<\eta .
 \quad}
 \tag{ARM5}
\]
Place the core so0 lies in it. RRT6 assigns every such finite S_L strictly positive original-Q probability at its chosen beta. Therefore no deterministic positive constant, uniform over the original subcritical parameters and Q-supported finite induced sets, lower-bounds this source-root-average/max-row ratio.

This does not disprove E_Q kappa<=constant B, or any other annealed estimate with an additional probability argument. The example may have a very small actual Q probability. It proves exactly that RRT8 stationarity plus the rooted bubble budget cannot justify replacing the weighted mean by the maximum via a universal pointwise comparison. It supplies neither the needed original-Q tail probability nor a magnetic contradiction.

## 4. Scope and source depth

Root formed ARM1--5 after the RRT143 author freeze15e179be6ac101d4e091834f3d8e7509f8ec8c1a,9674ASCIIbytes/122LF. This companion uses that explicit finite connected-source factorization and its original component-law positivity; the complete RRT main was independently accepted by root at2026-10-13 10:45:16 UTC. The same complete report separately gave ARM conditional PASS, accepted at that actual reception, with zero required corrections. The conditional companion review is not a new independent RRT vote. The [complete review reader](review-original-component-root-bias-and-rerooting.md) preserves exact objects, forming contributions, source depth and the actual reception.

The finite bridge covariance factorization follows directly by summing a zero-field pendant spin and iterating along the arm; it is not a Gaussian replacement. All asymptotics in ARM1--4 fix H and beta first. The subsequent choices of H,beta,L in ARM5 are sequential, not a falsely uniform limit.

Root freshly reread GT1--120, blob265ace9dfa1c28dd54d889b71c3f3019e238007a, work/growing-component-small-loss-and-finite-amplitude-hybrid.md, including GT5's already adopted lambda_R divergence. GT5 and its stated GFR comparison imply the infinite critical susceptibility divergence used here. The usual increasing free-box definition of the critical free state and finite-graph continuity then give the finite-core selection as written. No new whole primary ancestor audit or quantitative critical exponent is claimed.

No mathematical program, numerical probe, simulation, graph/current enumeration, CAS or formal checker was used. No form of unweighted mass transport under Q is assumed. Complete forming scrutiny was actually accepted at2026-10-13 10:00:21 UTC with zero independent votes; the complete independent conditional review was actually accepted at2026-10-13 10:45:16 UTC. No future reception or extra posterior approval is claimed. All other units equal and read-only. Original target OPEN.
