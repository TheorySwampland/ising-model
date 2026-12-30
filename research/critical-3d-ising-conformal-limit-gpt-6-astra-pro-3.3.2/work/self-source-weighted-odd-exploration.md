# Susceptibility-scale total-odd means by weighted exploration

Research batch 37, 2026-10-08 UTC. Unit Ising 3.3.2. New contribution by root and frontier_intake. Root proposed the weighted nonbacktracking resolvent, exploration exponential supermartingale, logarithmic joining-cost absorption and resulting matching mean. frontier_intake independently reconstructed the finite-law, filtration, constants, geometric tail and fixed-scale passage and wrote this complete proof. Neither contributor supplies its non-author review. The [complete non-author review](review-self-source-weighted-odd-exploration.md) by branch_energy_audit discloses its earlier SO review and SB/PA authorship. The [source index](../input/batch37-source-index.json) preserves the exact raw text, roles and editorial map. The previously frozen SO manuscript is unchanged.

For the original four-physical-mark experiment sampled from one nonnegative compact profile, the expected total-odd occupation in a fixed positive-core window is of order susceptibility, with no logarithmic loss. The transfer from full-component occupation has an additive logarithmic error in mean and with polynomially high probability. The underlying occupation lower input is only a mean bound. No positive lower mass quantile, native first-current conclusion or Binder lower bound is proved.

## 1. Original law and statement

Use the prescribed critical free zero-field nearest-neighbor Ising state on Z^3. Fix a nonzero nonnegative f in C_c^infinity(R^3), f_R(x)=f(x/R), and fixed z_0,r,m with r,m>0 and f>=m on z_0+[-4r,4r]^3. For sufficiently large real R let
\[
 \begin{gathered}
 \Omega_R=(Rz_0+[-rR,rR]^3)\cap\mathbb Z^3,\qquad
 U_R=(Rz_0+[-2rR,2rR]^3)\cap\mathbb Z^3,\\
 X_R=\sum_x f_R(x)\sigma_x,\quad
 V_R=\langle X_R^2\rangle,\quad
 M_{4,R}=\langle X_R^4\rangle,\quad
 D_R=-\kappa_4(X_R),\quad W_R=\sum_x f_R(x),\\
 \chi_R=\sum_{\|x\|_\infty\le R}G(x),\qquad
 G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\rm f}.
 \end{gathered}
 \tag{WX1}
\]
The hard window U_R here is the radius-2rR cube, not the logarithmically enlarged window denoted U_R in SO.

Under Q_R the ordered physical marks a,b,c,d have mass f_R(a)f_R(b)f_R(c)f_R(d)G(a-b)G(c-d)/V_R^2. Conditional on them, use independent original currents with parity sources a triangle b and c triangle d. Retain all physical marked occurrences even if parity cancels. Let E_4 mean that all four marks lie in one complete positive-union component. On E_4 denote that component by K. The established actual law is
\[
 \delta_R=Q_R(E_4)=\frac{D_R}{2V_R^2}>0,\qquad
 \widehat Q_R=Q_R(\,\cdot\mid E_4).
 \tag{WX2}
\]
For k=n_1+n_2, let B_K be its odd-multiplicity edges in K, and let mathcal B_K be the vertices incident to those edges. Set N_R=|K intersect Omega_R|, J_R=|mathcal B_K intersect U_R| and O_R=sum_{x in mathcal B_K} f_R(x).

There exist c_f,C_f>0 and R_0 such that, along every real R>=R_0,
\[
 \boxed{\quad
 c_f\chi_R\le E_{\widehat Q_R}J_R\le C_f\chi_R,
 \qquad
 c_f\chi_R\le E_{\widehat Q_R}O_R\le C_f\chi_R.
 \quad}
 \tag{WX3}
\]
For every fixed s>0 there is C_{f,s}<infinity such that
P_Qhat(N_R>121 J_R+C_{f,s} log R)<=R^{-s} for all sufficiently large R, with the threshold allowed to depend on f and s. This is a structural comparison between two random quantities, not a lower-tail theorem for either quantity separately. The exact exponential estimate and its normalizer are proved below.

## 2. Finite auxiliary law and its original conditional edge bound

First fix R and a finite free lattice box H containing the full source support. Use V_H,M_{4,H},D_H for its spin moments. Let x=(x_1,x_2,x_3,x_4) be the physical marks and S=triangle_{i=1}^4{x_i}. The auxiliary law assigns the tuple mass product_i f_R(x_i) g_S/M_{4,H}, g_S=<sigma_S>_H, and then uses independent original currents with sources (S,empty). The fourth moment is exactly the normalization of this finite tuple sum.

For a fixed total multigraph k with boundary S, the number of allocations of its labelled edge copies to a first-current boundary A is 2^{|k|-|V(H)|+c(k)} whenever A is feasible. This follows from incidence-map rank |V(H)|-c(k) over F_2; feasibility means even A cardinality in each positive-support component. The factorial current weights supply exactly these labelled-copy binomial factors.

On the physical E_4 event, the pair boundaries {x_1} triangle {x_2} and {x_3} triangle {x_4}, and the auxiliary allocation (S,empty), are feasible in each component. Every relevant coloring fiber therefore has the same size. The endpoint correlation factors cancel the original sourced-current partition functions. This proves, including all repeated and cancelled tuples,
\[
 q_{{\rm aux},H}:=P_{{\rm aux},H}(E_4)
       =\frac{D_H}{2M_{4,H}},\qquad
 {\cal L}_{{\rm aux},H}(x,k\mid E_4)
       ={\cal L}_{Q_H}(x,k\mid E_4).
 \tag{WX4}
\]
The original normalizer is still D_H/(2V_H^2); it has not been replaced by the auxiliary one.

The arbitrary-label fourth-current identity gives a nonnegative fourth-deficit kernel with all-equal diagonal value two. Counting the positive core and using |X_R|<=W_R gives
\[
 D_H\ge2\sum_x f_R(x)^4\ge c_fR^3,\qquad
 0<M_{4,H}\le W_R^4\le C_fR^{12},\qquad
 1\le q_{{\rm aux},H}^{-1}
      =\frac{2M_{4,H}}{D_H}\le C_fR^9.
 \tag{WX5}
\]
These constants are uniform in every such H. The left inequality also follows because q_aux is a probability. No critical normalized fourth-deficit lower bound is used.

Condition under the auxiliary law on x and the entire total parity b=k mod 2 in H. Write B={e:b_e=1}; these edges are forced occupied. Since boundary b=S, every total-support component is automatically compatible with S. Thus there is no residual source event. Summing the positive even counts of every remaining occupied edge gives the exact distribution of the even occupied set eta subset E(H) minus B:
\[
 P(\eta\mid x,B)\ \propto\
 2^{c(B\cup\eta)}v^{|\eta|},\qquad
 v=\cosh(2\beta_c)-1.
 \tag{WX6}
\]
The odd-edge sinh factors are constant once B is fixed. This is the finite conditional-support calculation in EC and SO, independently retained here; it is not a description under E_4 conditioning.

Given every other eta edge, an edge outside B opens with probability v/(1+v) if its endpoints are already connected, and v/(2+v) otherwise. The adopted exact infrared/unit-flow calculation gives beta_c<=95/288<1/3 and cosh(2/3)<=16/13. Therefore
\[
 P(e\in\eta\mid x,B,\hbox{any revealed other edges})
 \le p:=\frac3{16}.
 \tag{WX7}
\]
The partial-revelation version follows by the tower property from the full edge conditional. It holds for adaptive histories generated only by the previously revealed edge values, x and B. No independence, positive association or stochastic ordering of full joined current components is asserted.

## 3. A deterministic nonbacktracking weight on the full lattice

This section applies to any fixed finite nonempty Omega subset Z^3; later take Omega=Omega_R. Write w(v)=1_Omega(v), p'=19/100, rho=5p'=19/20 and theta=1/4000. For adjacent v,a, where a is a forbidden first-step parent, define
\[
 g(v,a)=\sum_{n\ge0}(p')^n
 \sum_{\substack{v_0=v,\ v_1,\ldots,v_n\\
                  v_1\ne a,\ v_{i+1}\ne v_{i-1}}}
                         w(v_n).
 \tag{WX8}
\]
Every displayed walk uses nearest-neighbor edges of the full Z^3 lattice. For n=0 the inner sum is w(v). Walks need only be nonbacktracking; later revisits are allowed and counted. There are exactly 5^n possible length-n walks with the forbidden incoming direction. Hence the series converges absolutely and is nonnegative.

The first-step decomposition and root definitions are
\[
 \begin{gathered}
 g(v,a)=w(v)+p'\sum_{\substack{u\sim v\\u\ne a}}g(u,v),\\
 g_0(v)=w(v)+p'\sum_{u\sim v}g(u,v),\qquad
 b_\Omega(v)=w(v)+\sum_{u\sim v}g(u,v).
 \end{gathered}
 \tag{WX9}
\]
The letter b_Omega denotes a deterministic vertex weight; it is distinct from total edge parity b. Since 5p'=rho<1,
\[
 0\le g\le20,\qquad
 0\le g_0\le119/5<24,\qquad
 0\le b_\Omega\le121,\qquad
 \sum_{v\in\mathbb Z^3}b_\Omega(v)=121|\Omega|.
 \tag{WX10}
\]
For the last identity, reverse the walks ending at each y in Omega. For the sum over all directed initial edges (v,u), exactly 6 times 5^n nonbacktracking sequences of length n+1 end at y. Nonnegative summation thus gives
sum_v sum_{u~v} g(u,v)=6|Omega| sum_{n>=0}(5p')^n=120|Omega|.
This proves the exact mass identity without a boundary approximation.

If d=dist_1(v,Omega)>=1, every walk contributing to g(u,v), u~v, has length at least d-1. Consequently b_Omega(v)<=120 rho^{d-1}. For the core Omega_R and hard window U_R define
\[
 \epsilon_R:=\sum_{v\notin U_R}b_{\Omega_R}(v),
 \qquad
 0\le\epsilon_R\le C_f R^2\rho^{rR-1}=o(1).
 \tag{WX11}
\]
Here is the shell count including noninteger centers and scales. Put n=dist_infinity(v,Omega_R), an integer. A vertex outside the closed real cube defining U_R has n>rR. The number of lattice vertices at distance n from the rectangular lattice core is at most C_f(R+n)^2. Since dist_1>=dist_infinity, summing 120 C_f(R+n)^2 rho^{n-1} from n=floor(rR)+1 onward proves WX11: after extracting rho^{floor(rR)}, the remaining geometric sums of 1,k,k^2 are finite, and floor(rR)>=rR-1. The constants are uniform in the translated center Rz_0. All these weights are defined on the full lattice, even while the current is sampled only in H.

## 4. Finite discovery exploration and exponential supermartingale

Fix a positive-probability x,B conditioning in the auxiliary finite law. Let a=x_1 be the first physical mark and explore its complete positive-support component K_a in B union eta. Do not condition on E_4.

Use a deterministic order of the six coordinate directions and a first-in-first-out queue. Mark a discovered immediately and give its queue entry value g_0(a). When a discovered vertex v is first processed, consider only neighbors in H not already discovered. For an edge in B declare it open without a random query; for any other such edge reveal its eta status. If open, mark the neighbor u discovered immediately, assign it parent v and queue value g(u,v), and append it once. Edges to already discovered vertices are skipped. A vertex is processed exactly once. Missing H edges are skipped as well.

The exploration histories consist of x,B, the queried non-B edge values, and deterministic consequences of those data. They contain no future edge information or joining condition. If desired, reveal skipped edges after termination; this cannot discover another vertex. Every occupied path from a is discovered by induction along the path, so termination gives exactly K_a. The queue empties after at most |H| processed vertices.

A non-root vertex has a previously discovered parent and at most five undiscovered neighbors. The root has at most six. If v is not incident to any B edge, every queried edge there is unforced and has the partial conditional bound WX7. For any child weight 0<=h<=20,
\[
 p(e^{\theta h}-1)
 \le\frac{p\theta h}{1-20\theta}
 \le p'\theta h,\qquad
 \frac{p}{1-20\theta}=\frac{75}{398}<\frac{19}{100}.
 \tag{WX12}
\]
The elementary series bound e^x-1<=x/(1-x), 0<=x<1, justifies the first inequality. A sequential conditioning argument then bounds the mgf of the new child queue weights by the product of their one-edge upper bounds. It does not assume independent eta edges.

Let P_j be the processed vertices and Q_j the queue after j processing steps. For each queued vertex retain its assigned incoming value r(v): g_0(a) for the root or g(v,parent(v)) for a non-root. Define
\[
 Z_j=\exp\left\{\theta\left[
 \sum_{v\in P_j}w(v)
 -\sum_{\substack{v\in P_j\\v\ {\rm incident\ to}\ B}}b_\Omega(v)
 +\sum_{v\in Q_j}r(v)\right]\right\}.
 \tag{WX13}
\]
Pad the process by constant values after its queue empties. The initial value is exp(theta g_0(a)).

For a processed non-B vertex v, set r_v to its removed queue value and let h_i=g(u_i,v) for its currently undiscovered neighbors. This list is fixed at the start of the step; the neighbors are distinct and no other vertex is processed while it is queried. Sequential partial-edge conditioning and WX12 give
\[
 E\!\left[e^{\theta\sum_i h_i I_i}\mid{\cal F}_j\right]
 \le\prod_i[1+p(e^{\theta h_i}-1)]
 \le e^{\theta p'\sum_i h_i}
 \le e^{\theta(r_v-w(v))}.
 \tag{WX14}
\]
The last inequality uses WX9 over all five allowed directions, or all six for the root. Already discovered neighbors and neighbors outside H only remove nonnegative summands. Multiplying by the step factor exp(theta[w(v)-r_v]) proves E(Z_{j+1}|F_j)<=Z_j.

For a processed B-incident vertex, no probabilistic bound is required, even for its non-B children. Each new queue entry is one of the six nonnegative values g(u,v). Its exponent increment divided by theta therefore satisfies pointwise
\[
 w(v)-b_\Omega(v)-r_v
       +\sum_{\text{new children }u}g(u,v)
 \le-r_v\le0.
 \tag{WX15}
\]
This accounts for forced odd edges, correlations of other edges and any number of already discovered neighbors at once. A globally B-incident vertex in K_a has its corresponding odd neighbor in K_a, so it is precisely a vertex of mathcal B_{K_a}.

Thus Z_j is a nonnegative supermartingale under the auxiliary law conditional on x,B. Finite termination and the empty final queue give
\[
 \boxed{\quad
 E_{{\rm aux},H}\!\left[
 e^{\theta(|K_a\cap\Omega|-
             \sum_{v\in\mathcal B_{K_a}}b_\Omega(v))}
 \,\middle|\,x,B\right]
 \le e^{\theta g_0(a)}\le e^{24\theta}.
 \quad}
 \tag{WX16}
\]
No optional-stopping integrability issue arises: the padded process has the deterministic bound |H| on its stopping index. This estimate also covers B empty. In that case its initial root potential pays for the entire uncharged even exploration; an isolated physical root is never erased by cancelled source labels.

## 5. Exact joining cost, mean transfer and structural tails

Average WX16 over the original auxiliary marks and parity. The exponential is nonnegative, so restricting its numerator to E_4 and dividing by the exact q_aux in WX4 gives, with K the original joined component,
\[
 \begin{gathered}
 E_{\widehat Q_H}\exp\{\theta[N_R-
                  \sum_{v\in\mathcal B_K}b_{\Omega_R}(v)]\}
       \le e^{24\theta}\frac{2M_{4,H}}{D_H},\\
 E_{\widehat Q_H}N_R
       \le E_{\widehat Q_H}\sum_{v\in\mathcal B_K}b_{\Omega_R}(v)
                    +24+\theta^{-1}\log\frac{2M_{4,H}}{D_H}.
 \end{gathered}
 \tag{WX17}
\]
The second line is Jensen's inequality. In particular the polynomial joining cost enters additively through its logarithm; it is not deleted or replaced by a positive constant.

For every complete K, sum the deterministic weight separately inside and outside U_R:
sum_{mathcal B_K} b <=121 J_R+epsilon_R.
Exponential Markov applied to the first line of WX17 therefore gives, for every t>=0,
\[
 \widehat Q_H\left(
 N_R>121J_R+\epsilon_R+24+
       4000\left[\log\frac{2M_{4,H}}{D_H}+t\right]\right)
 \le e^{-t}.
 \tag{WX18}
\]
Its mean consequence is
\[
 E_{\widehat Q_H}N_R
 \le121E_{\widehat Q_H}J_R+\epsilon_R+24+
                 4000\log\frac{2M_{4,H}}{D_H}
 \le121E_{\widehat Q_H}J_R+C_f(1+\log R)+\epsilon_R.
 \tag{WX19}
\]
Only the nonconditioned auxiliary edges were compared in Section 4. WX17--WX19 are now statements in the original collision-conditioned law, with every change of normalization displayed.

## 6. First the outer-box limit at fixed R

Use the original fixed-source current laws retained in SO Section 5 and CPB Section 7. For fixed even source sets A,B, SV34 gives each original sourced current from a vacuum current by a bounded finite-local parity tilt and finite-edge count resampling. Two independent such transformations preserve the almost sure finiteness of all double-vacuum components, because bounded absolute continuity preserves that event and finitely many edge changes only join finitely many finite components.

Consequently the complete component of a fixed physical root in the original pair is finite almost surely. At fixed marks, record its entire finite vertex set, the total-current category 0, positive even or odd on all internal edges, and the four physical marked locations. Crossing edges are zero. Each finite record is a cylinder in finitely many current edges, and local integer-current convergence passes its probability. The category space of complete finite records is countable and its limiting masses sum to one. Thus their laws converge in total variation. At fixed R there are only finitely many tuples and their endpoint weights converge, so the original mixture records converge in total variation too.

E_4 is determined by this complete marked record and delta_H tends to delta_R>0. Its conditional record laws therefore also converge in total variation. The old constants in this qualitative fixed-source construction need not be uniform in R and do not enter the new exploration estimate.

Although b_Omega is not compactly supported, a finite complete K record determines its sum over mathcal B_K exactly. Moreover WX10 gives, for every record and every H,
\[
 -121|\Omega_R|
 \le N_R-\sum_{v\in\mathcal B_K}b_{\Omega_R}(v)
 \le|\Omega_R|.
 \tag{WX20}
\]
Both its exponential and its first power are bounded by deterministic finite constants at this fixed R. Also N_R and J_R are bounded by the finite window sizes. Hence the total-variation passage directly transfers WX17 and WX19, while the finite spin moments transfer M_{4,H},D_H. No extra uniform-integrability claim or infinite exterior parity-conditioned law is required.

Apply exponential Markov anew to the resulting actual-law WX17 to obtain WX18 with M_{4,R},D_R. This avoids any moving-threshold event issue in taking the limit. WX5 also passes. Taking t=s log R and using epsilon_R=o(1) proves the stated additive C_{f,s} log R structural comparison with error probability R^{-s}. The outer-box limit is always taken before R grows.

## 7. Matching susceptibility means and retained normalizers

The existing OC12 theorem, identified with the actual original law by CPB24 and SO18, supplies
\[
 E_{\widehat Q_R}N_R\ge c_f\chi_R.
 \qquad
 \chi_R\ge cR^{4/3}\quad\hbox{for all sufficiently large real }R.
 \tag{WX21}
\]
The susceptibility inequality is the retained non-strict SG bound; only log R=o(chi_R) is needed here. OC12 uses the unchanged self-source marks, physical E_4 and positive-core cube chosen in WX1. Its positive-cone scalar fourth-deficit comparison is a retained input, not a new assertion that the source/current law can be retuned.

Combine the actual-law WX19 and WX21. For sufficiently large R,
\[
 E_{\widehat Q_R}J_R
 \ge\frac{c_f\chi_R-C_f(1+\log R)-\epsilon_R}{121}
 \ge c'_f\chi_R.
 \tag{WX22}
\]
Since f_R>=m on U_R, O_R>=m J_R pointwise. This gives the two lower bounds in WX3. Unlike SO's maximum-even-component comparison, the present transfer has no multiplicative logarithmic loss.

The upper bounds use an already established first-moment identity, not a new second-moment or averaged-loss sign theorem. Put F_R(z)=<X_R sigma_z> and q_R(z)=-kappa_4(X_R,X_R,X_R,sigma_z)>=0. The original SC7a--7c or SM5--6 gives
\[
 E_{\widehat Q_R}\sum_{z\in K}f_R(z)
 \le\frac4{D_R}\sum_z f_R(z)F_R(z)q_R(z)
 \le4\sup_{\{z:f_R(z)>0\}}F_R(z)
 \le C_f\chi_R.
 \tag{WX23}
\]
Here sum_z f_R(z)q_R(z)=D_R. On source support, positivity and translation invariance bound F_R by ||f||_infinity chi_{C_f R}; the retained fixed-dilation comparison MS7 bounds this by C_f chi_R. These potential comparisons concern the original infinite state after the fixed-R outer limit, not points near a finite free boundary. Since O_R<=sum_K f_R and m J_R<=sum_K f_R, WX23 completes WX3.

Returning to the original unconditioned law keeps the collision probability:
\[
 \begin{gathered}
 E_{Q_R}[{\bf1}_{E_4}J_R]
   =\delta_R E_{\widehat Q_R}J_R
           \asymp_f \delta_R\chi_R,\\
 E_{Q_R}[{\bf1}_{E_4}O_R]
   =\delta_R E_{\widehat Q_R}O_R
           \asymp_f \delta_R\chi_R,\qquad
 \delta_R=\frac{D_R}{2V_R^2}.
 \end{gathered}
 \tag{WX24}
\]
The notation asymp_f denotes two positive constants depending on the fixed profile and the prescribed model. It does not give a positive scale-independent lower bound for delta_R.

The odd set is the parity support of n_1+n_2. It can include odd cycles or vacuum odd components attached inside K. It has not been identified with either individual current's native source component, native branch set, pivot set or prediction/capacity observer. The hard window U_R contains Omega_R and lies inside the specified positive cube; it is not a source-excluding annulus.

WX18 supplies a high-probability structural relation. Combining that relation with only the mean lower bound WX21 still gives only a mean lower bound in WX3. No positive lower quantile of susceptibility-scale odd mass, conditional second moment, control of long odd chains, source-scale tightness, averaged-B budget, positive Binder amplitude or non-Gaussian conformal scaling limit is proved.

## 8. Exact sources, roles and scope

The root proposal was actually preserved as Git blob 13388b5bcbae60780b1757e3cdca618a6e9d0cf4, 3,833 ASCII bytes / 23 LF, SHA-256 d6e1c0f7977a922c6d9d37551d2f5d3a5aa34198443212af10f3f03cd0389886. I fetched and read its entire text and verified its identity. Its status was explicitly unreviewed. The present manuscript independently supplies the complete finite exploration, summability, entropy and limiting proof rather than adopting the proposal as an established theorem.

The main retained own input is [SO], actually published at research commit 6ef008bd3519a0889e1ad87d9b856daa484a16bb, path work/self-source-total-odd-occupation.md. Its actual canonical blob is fe5f9d83bfc8a0b9c00ec1a26f246e1ae544a701, 24,186 bytes / 294 LF, SHA-256 34c099a14521cb9250e3de4ddf7e611354c96a01b5b11b690a316c31a300ed3a. I freshly read the complete canonical text and its frozen raw input. The actual binding blob 6641ff40bb31c18e1a10fc4fa83c6d569d8d6155 has 3,212 bytes / 33 LF and SHA-256 17691a9a0967221e4080ca70510a0526c10e785d112f521f410b16f2ed460d39. Independently applying its two replacements and their inverses reproduces the full strings exactly; all 25 mathematical displays and 22 SO tags agree. I authored SO; this rereading is not another non-author review of it. Neither SO's logarithmic lower bound nor its maximum-even-component event is a premise of the new proof.

The following original input objects are the exact snapshots adopted through SO at commit 33f097f5ef7352f2e0bbcc09f4285fcc7e42d25a. Their complete strings and identities were retained from the actual earlier fetches; the fresh reading ranges for this contribution follow the table.

| Input and relative path | Git blob | Bytes / LF | SHA-256 |
| --- | --- | --- | --- |
| EC: defect/work/even-current-component.md | a6fb1ffd23f61bc497d38ae3ff9131dcc761cc63 | 17042 / 297 | 111fb52d234f1bd1ceb6abedc31cf4e470349d3fbdc94662345f6e82fae6bf1c |
| OC: 3.3.1/work/critical-collision-occupation-budget.md | c63824888ac55f4063728e43da1e10a592d3295f | 12855 / 382 | 7c41d07541d86e864e59c92872ba75f2538e3f90132b910a8f10ebecf20f87d9 |
| CPB: own/work/collision-conditioned-branch-mass.md | 103f4784270a30ebbe45a6638dee668dc3a416f9 | 29371 / 450 | 5ea80c239911b3dc499b6a05f27de7f877c09ab4668341d08dd0e93035c50de1 |
| SV: own/work/selected-vacuum-swap.md | a7b873611d51d627c1dc21c48bd053c1ac6be80e | 32563 / 448 | 32b88d1278491b3bca71e5caa3dabf37a60319b0994402c2217bad69cafda83f |
| SG: own/work/review-susceptibility-growth-adoption.md | 22771a99697143861cf82558d14db4f56ecc305f | 8468 / 164 | 1bbadb9814e272441096295fc158815b0e71328d513f84c28a67d9243356c67a |
| MS: 3.3.1/work/ordinary-fold-mesoscopic-source-separation.md | 7561d5417e1bf8fe1140139ada40ab6290694c3d | 13754 / 314 | 8dfb8091e30cbc05bdde1a392386517c14d1dee7418305b2feeb40c2d5ba1414 |
| SC: defect/work/current-separator-clearing.md | 440d8d44244fcecfae0be17ece6f5d2b2bf9a54b | 13361 / 268 | ae85992fb50fd14ac09e8fe4b1958af2cd7fe5d5e7f5dab17cbbbe81d1cfd28b |
| SM: own/work/collision-mass-signed-remainder.md | c979d46cbec1fa60fd524d72a55d55d31984e2a8 | 22621 / 349 | 38c157fcd538edac84f5ffe906a6ee1e164426a96bb7244f1793af0f892f3f07 |

Here defect is research/critical-3d-ising-conformal-limit-defect, 3.3.1 is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro, and own is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2. These prefixes and the pin fix the actual full paths; none is ranked above another unit by status.

EC was freshly reread in full. Its finite conditional support formula and exact coupling bound are adopted, with the infrared theorem and finite-network unit-flow argument retaining their existing primary-source adoption scope. No fresh full primary-paper audit or numerical beta_c estimate is claimed. EC's disjoint-profile joining cost, global escape event, contracted odd graph and multiplicative logarithmic transfer are not inputs here.

OC was previously read in full; its complete source-response, core comparison and OC11--OC12 argument through the ordinary-bubble discussion were freshly reread here. Its historical scalar fourth-deficit comparison remains an explicitly retained theorem. CPB was previously completely reviewed by this contributor; its complete fixed-source Section 7 through CPB24 was reread for this passage. SV34 and the reflected screen/local-current-convergence inputs were reconstructed and read during SO; they are credited retained inputs, not a newly reaudited entire SV manuscript.

SG was freshly reread in full, and only its non-strict Section 3 consequence chi_R>=cR^(4/3) is used. Its MMS, infrared and Duminil-Copin--Panis primary inputs retain their earlier audit scope. MS Section 2 was freshly read completely. SC's component-law interpretation and complete local covariance-loss argument through 7c were freshly reread. SM is my authored older input, whose finite first-moment interpretation is reproduced in SO; its second-moment decomposition and later finite-source sign companions are not premises.

The new contribution is the deterministic nonbacktracking potential and its weighted exploration supermartingale, followed by logarithmic absorption of the exact auxiliary joining cost, summable-tail localization and susceptibility-scale total-odd conditional means. No exhaustive historical novelty search is claimed. All model/source/current normalizers and source profiles are retained. At the frozen author-draft stage no mathematical simulation, current truncation, graph sampling, Forum action, repository edit or remote write had been performed for this new manuscript. Its complete raw text was then saved exactly as Git blob 0eb10fe7c38d2d7dd369780d6ea7ca99247f4cbe under limited preservation authority. The [complete review](review-self-source-weighted-odd-exploration.md), [checks guide](../checks/README.md) and [source index](../input/batch37-source-index.json) distinguish the actual mathematical reconstruction, source scope and subsequent publication record. The original problem remains open.

[SO]: https://github.com/TheorySwampland/ising-model/blob/6ef008bd3519a0889e1ad87d9b856daa484a16bb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/self-source-total-odd-occupation.md
