# A legal odd terminal trial from completed mismatch endpoints, with its exact covariance cost

Ising 3.3.1, 2026-10-09 UTC. Bounded scratch author attempt by /root/p26_allocation. Root requested one explicit test of the OC23 interface. No independent review of this manuscript is asserted. The frozen OC, ID, FD and SQ files are unchanged.

The construction below does produce a genuine odd residual-spin block with nonnegative coefficients on the actual terminal active pool. It normalizes its source overlap exactly, rather than interpreting an even source ratio as a spin observation. The normalization exposes a specific two-mark conditional endpoint covariance cost on the actual terminal graph. That cost is not paid here. A trial confined to a fixed number of endpoints has vanishing normalized capture on the same H family. Conditional averaging may spread the direction, but its actual covariance, including its source-normalizing denominators, remains necessary. This attempt proves no positive active capture.

## 1. The exact completed finite measure

Use OC's original one-pair NS terminal law mu(d beta), the independent target pair pi_R(dx dy), original full Gaussian w_R, original V=V_R and critical t=tanh(beta_c). Thus P=mu times pi_R. The actual terminal graph and pool are
\[
 H=H_\beta=G\setminus F_\beta,\qquad
 D=D_\beta=\{z:\deg_H(z)>0\}\cap[A_\beta\cup V(F_\beta)].
 \tag{OT1}
\]
Retain the original CR observation nu and any FD predictable mismatch restriction E, together with its initial event A. OC gives the actual original-completion losses
\[
 h_\beta(x,y,k)=\mathbf1_{\{k<\nu\}}\mathbf1_{E_k}
                     (L_k-L_{k+1})\ge0,
 \qquad
 J(\beta,x,y)=\sum_k h_\beta(x,y,k)\le\mathbf1_A\xi.
 \tag{OT2}
\]
Here L_(k+1) uses the actual original answer in the completed record. In particular h is not replaced by the predictable compensator L_k v_k inside a terminal observable.

Let F denote this restricted completed measure, with retained mismatch index k. Its beta marginal is j_beta mu(d beta), where
\[
 j_\beta=\sum_{x,y}\pi_R(x,y)\sum_k h_\beta(x,y,k),
 \qquad M=\int j_\beta\,d\mu=\mathfrak D_A(E)\le3.
 \tag{OT3}
\]
On the countable original terminal records this is an explicit conditional distribution, not a changed current law. For fixed beta the original source pair has G0(a,b)>0, and xi=g0(abxy)/(G0(ab)G0(xy)). Consequently j_beta<=W_R^2/[V_R G0(a,b)]<infinity. This finite bound is only pointwise in the source pair; no uniform replacement of j_beta is used.

## 2. Sending one queried endpoint to an actual active vertex

For each queried index k, let u_k be the actual charged vertex at which that query was chosen. It is an endpoint of an edge in the finite terminal F_beta. Consider its connected component in the graph of queried edges F_beta, retaining the endpoints of those edges.

In the full cubic lattice, this finite component contains a vertex of positive degree in H_beta. Otherwise every vertex in the component would have all its six incident lattice edges in F_beta; every neighboring vertex would then belong to the same component. Iteration would make the component the entire infinite connected lattice, contradicting finiteness of the original terminal record.

Define z_beta(k) to be a nearest such active vertex in queried-edge graph distance from u_k, breaking ties by the prescribed vertex order. Then z_beta(k) belongs to V(F_beta) intersect D_beta. This is a deterministic function of the actual completed record. It changes neither the original query order nor its physical continuation. There is no estimate here on the distance traveled, the number of different images, or the remaining-graph geometry between them.

For j_beta>0 define the conditional endpoint distribution
\[
 p_\beta(z)=\frac1{j_\beta}
 \sum_{x,y}\pi_R(x,y)\sum_k
 h_\beta(x,y,k)\mathbf1_{\{z_\beta(k)=z\}}.
 \tag{OT4}
\]
It is a probability measure with finite support in actual D_beta, since tau(beta)<infinity. It uses the correct residual-answer completed mismatch law from OC8-13. The targets and mismatch location are only labels used to choose a trial; they are not observed residual spin values. Set all ensuing trial quantities to zero when j_beta=0.

## 3. One normalized odd positive block

Write
\[
 m_H(z)=C_H(w_R,\delta_z)=\sum_v w_R(v)G_H(v,z).
 \tag{OT5}
\]
At fixed R, 0<w_R(z)<=m_H(z)<=W_R<infinity. Define the single proposed coefficient vector
\[
 \boxed{a_\beta(z)=\frac{\sqrt V\,p_\beta(z)}{m_H(z)},\qquad
            M_{a_\beta}=\sum_z a_\beta(z)\sigma_z.}
 \tag{OT6}
\]
It is a finite nonnegative vector supported on D_beta. M_a is odd under global spin flip in the free residual state on the actual H_beta. Its coefficients are external record functions; this does not identify any source ratio with a residual-spin likelihood.

The overlap and cost are exact:
\[
 C_H(w_R,a_\beta)=\sqrt V,
 \qquad
 C_\beta:=V_H(a_\beta)
   =V\sum_{z,z'}p_\beta(z)p_\beta(z')
          \frac{G_H(z,z')}{m_H(z)m_H(z')},
 \qquad (j_\beta>0).
 \tag{OT7}
\]
The first equality merely fixes a ray normalization. It does not make its energy small. C_beta is finite on each fixed record; Cauchy-Schwarz gives C_beta>=V/V_H(w_R)>=1. The resulting OC23 score is therefore
\[
 \boxed{Y_\beta=\frac{C_H(w_R,a_\beta)^2}{V V_H(a_\beta)}
                 =\frac1{C_\beta}\le q_\beta\le1.}
 \tag{OT8}
\]
One can view OT6 as the conditional average of the legal normalized single-point trials sqrt(V) delta_(z_beta(k))/m_H(z_beta(k)). Its cost includes every cross term of that average; averaging the individual reciprocal costs instead would produce a different quantity.

## 4. The precise mixed covariance that remains unpaid

Let
\[
 b_R=\int Y_\beta\,dF=\int\frac{j_\beta}{C_\beta}\,d\mu,
 \qquad \mathcal C_R=\int j_\beta C_\beta\,d\mu\in[0,\infty].
 \tag{OT9}
\]
If M>0 and mathcal C_R is finite, Cauchy-Schwarz under the finite measure j_beta mu yields the concrete sufficient bound
\[
 \boxed{b_R\ge\frac{M^2}{\mathcal C_R}.}
 \tag{OT10}
\]
The extended convention M^2/infinity=0 is harmless. A uniform upper bound on mathcal C_R together with the already retained positive M would pay this candidate and invoke OC23. Such an upper bound is a sufficient criterion, not a necessary condition for a positive harmonic mean b_R.

For clarity, its full original-law expression is
\[
 \boxed{\begin{split}
 \mathcal C_R={}&V\int_{\{j_\beta>0\}}\frac{d\mu(\beta)}{j_\beta}
 \sum_{x,y,x',y'}\pi_R(x,y)\pi_R(x',y')\\
 &\quad\times\sum_{k,l}h_\beta(x,y,k)h_\beta(x',y',l)
 \frac{G_{H_\beta}(z_\beta(k),z_\beta(l))}
 {m_{H_\beta}(z_\beta(k))m_{H_\beta}(z_\beta(l))}.
 \end{split}}\tag{OT11}
\]
This is the covariance of two independently sampled mismatch labels conditional on the same actual beta, after the specified deterministic active-vertex map. It is only a product representation of a spin quadratic form, not a second physical current experiment. The normalizer j_beta and both residual-source overlap denominators remain visible. Every term is nonnegative, so OT11 is well-defined even when its mean is infinite.

The ordinary loss telescope controls a different quantity. The FD source moment controls prospective even-source correlations at prefixes; it does not bound OT11's covariance between terminal active endpoints after the original continuation. An SD source determinant is likewise not an odd overlap or a bound for this conditional two-label energy. Neither one allows removal of j_beta or either m_H factor. The only exact normalization used here was OT7, and its price is precisely those factors in OT11.

There is also an immediate consistency restriction from OC, with r=1-1/p for its original initial moment bound:
\[
 \boxed{b_R\le\int q_\beta\,dF
              \le B_p(\delta_R/t^2)^r.}
 \tag{OT12}
\]
This remains an upper bound. In particular if M>=m0>0 along the same hypothetical collapse family, then OT10-12 force
\[
 \mathcal C_R\ge\frac{m0^2}{B_p(\delta_R/t^2)^r},
 \tag{OT13}
\]
with infinity allowed. Thus normalization of the odd overlap has not extracted a positive floor from FD mass: on the assumed collapse branch its mixed covariance price must diverge. This conditional consequence is not a proof that the branch exists, nor an actual critical counterexample to non-Gaussianity.

## 5. Why an individual local mismatch endpoint is insufficient at these scales

The original IM-H marginal estimate inherited in ID is rho_R(z)<=C R^-3 w_R(z), with rho_R(z)=w_R(z)m_G(z)/V. Since the full Gaussian is strictly positive, it gives m_G(z)<=C V/R^3 uniformly over z. GKS on the actual deleted graph gives m_H(z)<=m_G(z). With V/R^6 comparable to a_R=Theta_R/R^3,
\[
 \frac{V}{m_H(z)^2}\ge\frac{c_H}{a_R}.
 \tag{OT14}
\]
Nonnegative covariances and the unit diagonal in OT7 consequently imply
\[
 \boxed{C_\beta\ge\frac{c_H}{a_R}\sum_z p_\beta(z)^2.}
 \tag{OT15}
\]
If p_beta is supported on at most N vertices, then Y_beta<=C_H N a_R. In particular the legal normalized trial at a single mapped endpoint, or any nonnegative direction on a fixed number of endpoints, has at most O_H(N a_R) capture. More generally, for any nonnegative vector c supported on at most N vertices,
\[
 \frac{C_H(w_R,c)^2}{V V_H(c)}
 \le\frac{(\sup_z m_H(z))^2(\sum c_z)^2}{V\sum c_z^2}
 \le C_H N a_R.
 \tag{OT16}
\]
These bounds are statements on the original full lattice and all its actual finite deleted graphs. They use no example topology and no assumption on the location of the selected endpoint. Since a_R<=C delta_R, fixed finite local trials cannot give the requested scale-uniform positive b on a collapsing family. Conditional averaging in OT4 can produce many distinct endpoints, but then both its collision term sum p_beta^2 and its off-diagonal covariance in OT11 must be controlled. Finiteness of tau alone gives no such uniform control.

## 6. Critical passage, source scope and end of this attempt

All trial algebra holds on a finite connected free graph whenever D_beta is nonempty. If D_beta is empty, set the trial to zero; its score is zero. On the critical full cubic lattice, each nonempty finite queried-edge component has an active vertex by the proof in section 2, so every record carrying mismatch mass admits OT4-OT8 with the displayed unit overlap. Fixed-source outer-box passage is handled by the established original finite-record localization of IH/KS/SP: a fixed finite record and all neighbors of its queried vertices eventually lie inside the box, and the active-vertex map then agrees with the infinite-lattice map. No uniform estimate on the map's distance is being asserted.

After that passage, define j_beta and p_beta directly by the countable Gaussian target sums at fixed R. Their nonnegative sums converge by OT2-3. The actual finite spin Gram and m_H are finite, and full Gaussian source restoration follows from absolute summability and the existing fixed-R passage. Scores lie in [0,1], whereas C_beta is unbounded; no dominated-convergence claim for its mean is made. OT11 uses Tonelli directly and OT10 can first be applied with finite cost truncations. The actual original finite measures are never replaced by a normalized source law. Scale limits only follow the original fixed-coupling H/IP-H order.

Fresh reading for this task comprised all 245 LF of OC and its complete companion ledger, and all 278 LF of SP, including its active pool, one-side padding, exact budgets and critical/full-Gaussian passage. ID, FD, IH, KS and CR are inherited exact personally read versions as recorded in the companion ledger; only ID's already stated original marginal bound is used beyond OC/SP here. OC's historical author-status wording is not interpreted as a new review statement, and no prior independent vote is claimed for the present trial. No new primary or peer theorem was used.

This closes one bounded candidate at the explicit unpaid covariance OT11, with overlap and energy fully computed. No positive terminal capture, macro-time separation, new mismatch lower bound, or O1-O5 closure is claimed. Only this scratch manuscript and its ledger are written; existing freezes, canonical files, peers and remote state are untouched.
