# A reversible source-cluster resampling law and its exact physical meeting probability

Research date: 2026-10-03. Read baseline: `96b36c1e3e4794149fd4059c4cee060f1b97f700`. This continues the occupation-resolvent and genuine-deletion work. It places the physical fourth defect and two marked components in ONE explicit coupling, instead of reversing the independent augmented-cluster comparison. Everything through Section 5 is finite-volume and unconditional. It does not give a positive lower bound on the critical defect.

## 1. Model and retained current input

Let H be a finite free zero-field ferromagnetic Ising graph with finite K_e>=0. Fix nonzero w_i>=0, retain the same weights after every induced-graph deletion, and write

\[
 M=\sum_iw_i\sigma_i,\qquad V=E_H M^2>0,\qquad
 D_4=3V^2-E_H M^4,\qquad \delta=D_4/(2V^2)\in[0,1].
 \tag{1}
\]

Q_H chooses ordered endpoints with probability w_x w_y G_H(x,y)/V, then takes the component of the marked endpoint x in an xy-sourced current plus an independent sourceless current. Repeated endpoints retain their mark. Denote the resulting probability on nonempty vertex sets by q_H(S). It is not a law of a single bare sourced current.

For any induced graph A, let Z_A be its SOURCELESS CURRENT partition sum, with Z_empty=1. Thus Z_A is the spin partition function divided by 2 to the number of vertices. Let

\[
 k_w(S)=\sum_{x,y\in S}w_xw_y
 \sum_{\substack{\partial n_1=xy,\ \partial n_2=\varnothing\\
              \operatorname{supp}(n_1+n_2)\text{ connects }S}}
             w_{H[S]}(n_1)w_{H[S]}(n_2).
\]

Only edges inside S occur in this sum. A single vertex with zero currents is connected by convention. Splitting currents inside their marked component and outside it gives

\[
 \boxed{q_H(S)={k_w(S) Z_{H\setminus S}^{\,2}\over V Z_H^2}.}
 \tag{2}
\]

All crossing current counts are zero. This is the component factorization already retained in the predecessor, rederived here to keep the normalization explicit.

Let V^S=E_(H minus S) M_(H minus S)^2, a(S)=V^S/V and ell(S)=1-a(S). The primary switching/factorization input gives

\[
 \boxed{E_{q_H}\ell(S)=\delta.}
 \tag{3}
\]

Its origin is the first equality in Aizenman--Duminil-Copin, arXiv:1912.07973v4, (A.7), summed over both nonnegative endpoint pairs, together with the fourth-Ursell identity (3.11). Lemma A.1 is a finite current-weight factorization. Its use here is not an application of that paper's four-dimensional Gaussian-limit theorem. The same identity is proved and checked in `source-cluster-collision.md`.

## 2. Sequential deletion becomes an exchangeable subprobability

For disjoint nonempty sets S,T define

\[
 \nu_H(S,T)=q_H(S)\,{V^S\over V}\,q_{H\setminus S}(T),
 \tag{4}
\]

and put it equal to zero for intersecting sets. If V^S=0 the complete expression is zero and no normalized second source law is used. Substituting (2) twice gives

\[
 \boxed{\nu_H(S,T)=
 {k_w(S)k_w(T)Z_{H\setminus(S\cup T)}^2\over V^2 Z_H^2}
 =\nu_H(T,S).}
 \tag{5}
\]

In particular

\[
 \sum_T\nu_H(S,T)=q_H(S)a(S),\qquad
 \boxed{\sum_{S,T}\nu_H(S,T)=1-\delta.}
 \tag{6}
\]

There is an exact sampling interpretation. Sample S from q_H; accept it with probability a(S); on acceptance sample T independently in the freshly deleted graph from q_(H minus S). Failure has probability delta. The conditional accepted law is

\[
 \Pi_H=\nu_H/(1-\delta),\qquad \delta<1.
 \tag{7}
\]

It is exchangeable and supported on disjoint sets. It is NOT the law of two independent q_H samples conditioned to be disjoint, nor the unweighted sequential law. Each Pi marginal is within total variation delta of q_H: the original experiment is a mixture of its accepted marginal with weight 1-delta and its rejected marginal with weight delta.

A probability coupling with EXACTLY q_H as BOTH marginals is even more useful:

\[
 \boxed{\mathfrak J_H(S,T)=\nu_H(S,T)
                  +q_H(S)\ell(S)\mathbf1_{\{T=S\}}.}
 \tag{8}
\]

Its Markov rule is: given S, hold at S with probability ell(S); otherwise resample a marked component in the induced complement. Symmetry (5) proves detailed balance. Since every marked set is nonempty and every off-diagonal allowed pair is disjoint,

\[
 \boxed{\mathfrak J_H\{S\cap T\ne\varnothing\}=\delta.}
 \tag{9}
\]

This is an exact representation of the physical defect as a meeting probability under a SPECIFIC DEPENDENT, stationary component coupling. It does not identify it with the larger meeting probability of independent augmented clusters. The average holding probability is delta; no spectral gap or mixing time for this chain is asserted. If delta=1 the accepted law is not defined; (8) is still valid and is the holding chain.

## 3. The interaction weight, independent collisions, and a sharp distance identity

For disjoint S,T of positive q_H probability define

\[
 \mathcal R_H(S,T)=
 {Z_H^2 Z_{H\setminus(S\cup T)}^2\over
  Z_{H\setminus S}^2 Z_{H\setminus T}^2}.
 \tag{10}
\]

Then

\[
 \boxed{\nu_H(S,T)=q_H(S)q_H(T)\mathcal R_H(S,T),\qquad
        \mathcal R_H(S,T)\ge1.}
 \tag{11}
\]

Here is a proof of the last inequality rather than an assumed current-FKG principle. On a fixed vertex set with absent edges assigned zero coupling, the mixed derivatives of log Z are covariances of bond-spin products, nonnegative by finite GKS. Thus log Z is supermodular in its nonnegative edge couplings and increasing in each coupling. The edgewise intersection of the coupling vectors for H minus S and H minus T is H minus (S union T). Their union can miss edges joining S to T; adding these edges increases log Z. This proves

\[
 \log Z_H+\log Z_{H\setminus(S\cup T)}
 \ge\log Z_{H\setminus S}+\log Z_{H\setminus T}.
\]

The spin factors 2 to the number of removed vertices cancel, so the statement also holds for the current Z convention. No stochastic monotonicity for sourced currents is needed.

Write P_H=q_H tensor q_H and p_H=P_H(S intersects T). Summing (11) yields

\[
 \boxed{E_{P_H}[\mathbf1_{S\cap T=\varnothing}
                    (\mathcal R_H-1)]=p_H-\delta\ge0.}
 \tag{12}
\]

The old inequality delta<=p_H is thus retained, with an exact nonnegative correction: the interaction weight compensates for some of the independent intersection probability.

For delta<1, Pi_H/P_H equals mathcal R_H/(1-delta)>=1 on disjoint pairs and zero on intersecting pairs. With total variation defined as half the l1 distance, this gives the EXACT identity

\[
 \boxed{\|\Pi_H-P_H\|_{TV}=p_H.}
 \tag{13}
\]

In contrast, \|mathfrak J_H-Pi_H\|_TV=delta, because (8) decomposes into disjoint support and a diagonal holding law. In particular the stationary pair remains at distance at least p_H-delta from independent sampling.

Data processing to the disjointness event, or the log-sum inequality on that event, also gives

\[
 D_{KL}(\Pi_H\Vert P_H)\ge-\log(1-p_H),\qquad
 \chi^2(\Pi_H\Vert P_H)\ge {p_H\over1-p_H}.
 \tag{14}
\]

When delta<1, necessarily p_H<1 by (6). These inequalities are not upper bounds on entropy. For the stationary coupling the corresponding binary-event lower bounds use Bernoulli(delta) relative to Bernoulli(p_H), not Bernoulli(0).

On a visible set D, use B=||(G_ij^2)_(i,j in D)||, A=sum_D(E M sigma_i)^4 and R=A/(BV^2). The previously proved first/two-visit second-moment estimate gives p_D>=R/4 for independent clusters intersecting in D. Since Pi has zero probability for that event, its restricted occupied-cell measures satisfy

\[
 \boxed{\|\operatorname{Law}_{\Pi}(\mu_S,\mu_T)
       -\operatorname{Law}_{P}(\mu_S,\mu_T)\|_{TV}\ge p_D\ge R/4.}
 \tag{15}
\]

The event is measurable from the two finite cell measures. No continuity of this event in a limiting measure topology is asserted.

## 4. A useful bound on the total loss after two deletions

The source-martingale coupling in `source-martingale-deletion-coupling.md` has exact squared source cost L(S)=V ell(S). Its construction and the finite Ising pairing bound imply

\[
 |E_H M^4-E_{H\setminus S}M^4|
 \le4\sqrt{15}\,V^2\sqrt{\ell(S)}.
 \tag{16}
\]

Indeed factor X^4-Y^4=(X-Y)(X^3+X^2Y+XY^2+Y^3). Each cubic term has l2 norm at most sqrt(15) V^(3/2), by Holder and E X^6,E Y^6<=15V^3; Cauchy--Schwarz and E(X-Y)^2=V ell prove (16). In particular the DELETED fourth defect D_4^S satisfies

\[
 0\le D_4^S\le D_4+4\sqrt{15}\,V^2\sqrt{\ell(S)}.
\]

No monotonicity of D_4 in deletion is used. Keeping the UNNORMALIZED packing law avoids division by a very small V^S. Let ell(S union T)=1-V^(S union T)/V. Its exact expectation is

\[
 \int\nu_H\ell(S\cup T)
 =E_{q_H}\left[a(S)\ell(S)+{D_4^S\over2V^2}\right].
\]

The second term follows by applying (3) on the remaining graph; it is zero when V^S=0. Consequently

\[
 \boxed{\int\nu_H\ell(S\cup T)
 \le2\delta+2\sqrt{15}\sqrt\delta=:b(\delta).}
 \tag{17}
\]

One may also take the minimum with 1-delta. This bound is not claimed sharp. Its purpose is to let the existing genuine-deletion transport control the background after TWO successive deletions using only the original defect.

## 5. Small exact example and verification

For one Ising edge with tanh K=1/2 and w=(1,1), q({0})=q({1})=1/4 and q({0,1})=1/2. Here delta=5/6, p_H=7/8, and mathcal R_H({0},{1})=4/3. Thus nu has two atoms of mass 1/12, Pi has two atoms of mass 1/2, and

\[
 \|\Pi-P_H\|_{TV}=7/8,\quad
 \chi^2(\Pi\Vert P_H)=7,\quad
 E_P[\mathbf1_{\rm disjoint}(\mathcal R_H-1)]=1/24.
\]

The stationary law has the same q marginals and intersects with probability 5/6. This checks all three probability spaces separately.

`checks/check_sequential_source_packing.py` separately enumerates spin laws and all doubled-current support/parity states on every needed induced graph. It checks ambient-independent connected weights, (5), (6), (9), (11)--(17), including zero couplings, hidden sources and the zero-acceptance case. Current multiplicities are summed exactly into zero, positive even and odd classes, not truncated. Rational complex phases additionally check the two-deletion characteristic identities used in the companion note.

The finite input is the attributed switching/factorization, GKS and pairing inequalities, plus the rechecked source-specific FK martingale. Evidence is written proof, self-review and exact regression, not independent-agent or proof-assistant certification. Neither (9) nor the distance identity supplies a critical positive defect bound. The companion addresses what this coupling would become under the explicitly hypothetical Gaussian sequence.
