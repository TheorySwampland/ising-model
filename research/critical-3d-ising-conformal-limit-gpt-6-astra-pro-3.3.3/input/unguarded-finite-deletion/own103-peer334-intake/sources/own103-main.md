# Long nominal sources or large coefficients carry TIP crossing information

Publication navigation: [batch report](../../../../output/continuation-tip-source-distance-2026-10-09.md) · [complete nonauthor review](../../../../work/review-tip-crossing-long-source-information-localization.md) · [exact frozen originals](../../../tip-source-distance-intake/frozen-manuscripts.json). Historical author-stage statements below retain their original freeze scope.

Ising 3.3.3. New combination author: review_native_initial_cost (NI), 2026-10-09 UTC. This is a candidate for a new complete nonauthor review. The coordinating root requested the exact same-observation localization after NI's source intake and short-source calculation; source navigation and this research request are not an independent review. No author of the underlying TPC, RCF or SFN manuscripts supplied a new proof step to this candidate.

The result combines the source-square payment already proved in SFN and RCF with TPC's actual TIP crossing information theorem. On the very same retained TIP observation, the entire actual one-step KL cost with bounded coefficient and short nominal source distance tends to zero. The necessary logarithmic cost is therefore carried by the complementary long-source or large-coefficient queries. The statement is about original-probability weighted information, not event probability, source frequency or a positive Binder floor. The general idea of subtracting a paid sector from an information obligation is already SFN15 for NS; it is not claimed new here.

## 1. Original model, laws and the already constructed crossing record

At fixed real R>=1 use the critical free nearest-neighbor Ising state on Z³ and the complete source
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad X=\sum_xw_x\sigma_x,\quad
 V=\langle X^2\rangle,\quad
 \delta={3V^2-\langle X^4\rangle\over2V^2},\quad
 c={\langle X^4\rangle\over V^2}=3-2\delta,\quad t=\tanh\beta_c\in(0,1).
 \tag{TSD1}
\]
The original normalizers remain unchanged after all deletions. Ordered physical marks may repeat; spin products and current boundaries alone use symmetric difference. V>0, 1<=c<=3, and the all-equal terms in the coefficientwise fourth-deficit inequality give delta>=sum_x w_x^4/V²>0.

Write G0 for the original covariance and vartheta(x,y)=w_xw_yG0(x,y)/V. The TIP law mu samples the generating pair (a,b) from vartheta and currents with boundaries (a triangle b,empty). Its nominal initialization is that same pair and vacuum. At an active prefix it gives priority to the first nominal first-color charge, otherwise to the first second-color charge, and reveals both parities on the first unread incident edge in the fixed orders. The edge is deleted and both nominal source sets are updated. The normal stop tau occurs when both nominal sets are empty.

Let P be mu with an independent target pair (x,y) from vartheta. Let Q be the actual probability with initial four-mark distribution
\[
 Q_U(a,b,x,y)={w_aw_bw_xw_yG_0(ab\triangle xy)\over cV^2}
 \tag{TSD2}
\]
and current boundaries (ab triangle xy,empty). It uses the unchanged nominal TIP policy, not the shifted current's actual sources as a new rule. The common stop T first tests nominal completion and otherwise stops before answering a query that would disconnect x,y. The actual finite-to-critical construction and all-source passage are the adopted TIP/TPC ones. In particular T is finite almost surely under P and Q, and
\[
 {dQ^T\over dP^T}={R_T\over c},\qquad
 R_k={r_k\over G_0(x,y)},\quad
 r_k={g_{H_k}(S_{1,k}\triangle xy)\over g_{H_k}(S_{1,k})},
 \qquad R_{k\wedge T}=E_P(R_T\mid\mathcal F_{k\wedge T}).
 \tag{TSD3}
\]
Here H_k is the original graph with the already queried edges removed, all vertices retained. The last equality includes integrability and uniform integrability of this density process. It is not an assertion that its entropy is finite.

At normal completion both actual nominal source sets are empty. The original ordinary loss and density identities are
\[
 0\le l=E_\mu[1-V_{H_\tau}(w)/V]\le\delta,\quad
 E_\mu\sum_{k<\tau}\sum_{x,y}w_xw_y
       [G_{H_k}(x,y)-G_{H_{k+1}}(x,y)]=Vl,
 \quad N:=cQ,\quad N(E)=m=c-1+l ,
 \tag{TSD4}
\]
where E is the target-separating type at T. Also P(E)<=l and N restricted to normal completion has density at most one relative to P. These statements refer to TIP's actual common record, not the NS record with the same initial marks.

Fix Lambda>1 and rho in (0,1). Use exactly TPC's nu=nu_(Lambda,rho): test R_k>Lambda first and stop with crossing flag C; next test the original T termination; next stop before the answer if the prospective target covariance fraction kappa_(k+1)<rho; otherwise retain both answers and continue. Equality at either threshold does not trigger its strict test. Thus
\[
 \nu\le T,\qquad k<\nu\Longrightarrow
 R_k\le\Lambda,\quad \kappa_k,\kappa_{k+1}\ge\rho,\quad
 \kappa_k={G_{H_k}(x,y)\over G_0(x,y)},\qquad
 {dQ^\nu\over dP^\nu}=R_\nu/c .
 \tag{TSD5}
\]
An answer that produces the crossing is included at k<nu, even if R_nu has an unbounded overshoot. This candidate introduces no extra stopping or omitted last answer.

## 2. The local distance and the exact source-square payment

At an answered nonbridge let C_k be the entire queried component of H_k, e_k=uv, and D_k=C_k-e_k. Let S_k=S_(1,k) intersect C_k be its actual nominal first-color source. The TIP pair invariant says S_k is either empty or a pair {u,z}, with the queried edge incident to a pair endpoint u in the latter case. Positive Q-prefix mass is dominated by P-prefix mass through the proper density, so nominal feasibility is retained under both laws. It implies those two endpoints lie in the same component. If the global first nominal source is empty, the policy can continue on the second color; the local first-color KL need not vanish in that case.

Define the pre-deletion source correlation and joining length by
\[
 s_k=g_{C_k}(S_k)>0,\qquad
 d_k^{\rm src}=
 \begin{cases}0,&S_k=\varnothing,\\
 \operatorname{dist}_{C_k}(u,z),&S_k=\{u,z\}.
 \end{cases}
 \tag{TSD6}
\]
This distance is in the actual remaining graph before deleting the next edge. It is not Euclidean separation, distance in D_k, the edge's alternate-path length, or distance between the actual shifted current's four source occurrences. It is finite at every such prefix. It is predictable and target-independent. Repeated nominal endpoints mean the empty source and distance zero.

For targets in C_k put
\[
 \begin{gathered}
 a=g_{D_k}(S_k),\ b=g_{D_k}(S_k\triangle uv),\
 a'=g_{D_k}(S_k\triangle xy),\
 b'=g_{D_k}(S_k\triangle uv\triangle xy),\
 \gamma=G_{D_k}(u,v),\ N_0=a+tb,\\
 p={tb\over N_0},\quad q={tb'\over a'+tb'},\quad
 r={a'+tb'\over N_0},\quad s={N_0\over1+t\gamma},\quad
 \Delta=G_{C_k}(x,y)-G_{D_k}(x,y).
 \end{gathered}
 \tag{TSD7}
\]
Here p,q are the true first-bit kernels under P,Q. All denominators are positive on the actual nonbridge support. Component source factors cancel before using these local quantities. Targets in another component have q=p; target labels already separated never contribute a live score. Targets x=y also have q=p. These cases are assigned score zero without a 0/0 probability.

For completeness, the finite mechanism credited to SFN1 and RCF12 is
\[
 |g(A)g(A\triangle U\triangle W)-g(A\triangle U)g(A\triangle W)|
 \le g(U\triangle W)-g(U)g(W).
 \tag{TSD8}
\]
At fixed integer total current of boundary U triangle W, each feasible first-color boundary has the same number of labeled allocations. Feasibility means even parity in every positive-support component, including isolates. The feasibility indicators for A and A triangle U agree where U is feasible. Bounding their difference by the indicator that U is infeasible proves TSD8, including overlaps and repeated labels. If the reference source mass is zero, the undivided identity has both products zero; no impossible conditional current probability is used. This is the existing finite proof, not a new switching theorem.

Apply TSD8 on D_k with A=S_k, U=uv, W=xy. With g=G_D(x,y), h=g_D(uv triangle xy), the one-edge formula gives Delta=t(h-gamma g)/(1+t gamma), whereas r|q-p|=t|ab'-ba'|/N0². Hence
\[
 s_k^2r_k|q_k-p_k|
 \le {\Delta_k^{xy}\over1+t\gamma_k}\le\Delta_k^{xy}.
 \tag{TSD9}
\]
This is SFN8/RCF14 with trivial core B=C_k. Its branch ratio is exactly one, not merely at most Lambda/rho. No source factor has been discarded.

For every predictable mask I_k(U) in [0,1] on k<nu, the proper TIP density in TSD3 cancels the original target factor G0:
\[
 \begin{split}
 cE_Q\sum_{\substack{k<\nu\\e_k\ {\rm nonbridge}}}
   I_k s_k^2|q_k-p_k|
 &= {1\over V}E_\mu\sum_{\substack{k<\tau\\e_k\ {\rm nonbridge}}}
    \sum_{x,y}w_xw_y\,1_{\{k<\nu(U)\}}I_k
                 s_k^2r_k^{xy}|q_k^{xy}-p_k|\\
 &\le {1\over V}E_\mu\sum_{k<\tau}\sum_{x,y}w_xw_y\Delta_k^{xy}
 =l.
 \end{split}
 \tag{TSD10}
\]
These are nonnegative sums. The same target-dependent stopping mask stays inside the sum; no future crossing event is conditioned into the next-answer kernel. This proves the required TIP use of the credited source-square inequality directly, rather than relabeling SFN's NS probability. It is also exactly the trivial-core case of RCF18a.

A shortest finite u-z path in C_k is a T-join of its pair source. GKS and the single-edge lower bound therefore yield, including the empty-source case,
\[
 s_k\ge t^{d_k^{\rm src}}.
 \tag{TSD11}
\]
The path may include the queried edge. Infinite components cause no problem: it is a finite path witness.

## 3. A finite paid part of the complete actual KL

For a nonbridge let ell_k be the shortest alternate u-v path length in D_k. The actual TPC coefficient is
\[
 \alpha_k=\min\{2\ell_k b_t,C(p_k)\},\quad b_t=\log(1/t),\quad
 C(p)=\max\{\log(1/p)/(1-p),\log(1/(1-p))/p\}.
 \tag{TSD12}
\]
It is finite at each prefix. The path-toggle log-odds bound and Bernoulli endpoint secants, as proved in TPC30, give h_k:=D(Ber(q_k)||Ber(p_k))<=alpha_k|q_k-p_k|. Retained nonseparating bridges have identical forced first bits and zero KL; no alpha or nonbridge formula is assigned there. The second-color and conditional multiplicity kernels agree under both laws.

For an initial four-mark event A, deterministic K>0 and integer L>=0, let
\[
 \begin{split}
 I_{\rm good}&=E_Q1_A\sum_{k<\nu}1_{\{\alpha_k\le K,\ d_k^{\rm src}\le L\}}h_k,\\
 I_{\rm long}&=E_Q1_A\sum_{k<\nu}1_{\{\alpha_k\le K,\ d_k^{\rm src}>L\}}h_k,\qquad
 I_{\rm tail}=E_Q1_A\sum_{k<\nu}1_{\{\alpha_k>K\}}h_k .
 \end{split}
 \tag{TSD13}
\]
Sums here and below run over nonbridge terms only, with bridge terms zero. The three classes are disjoint and exhaustive; equality belongs to the good/low-coefficient class. TSD10--12 prove the finite whole-KL bound
\[
 \boxed{I_{\rm good}\le {K t^{-2L}l\over c}.}
 \tag{TSD14}
\]
It bounds the entire actual h_k on this class, not only a canonical determinant, core residual or an auxiliary comparison kernel. It does not need a likelihood cap to obtain its constant, though the observation remains the original nu with its cap.

Let I_A^nu=E_Q1_A sum_(k<nu) h_k. The terminal density TSD3 restricted to nu is the proper density TSD5. Conditional on U, the shifted history probability has likelihood R_nu/xi(U), where
xi=G0(ab triangle xy)/(G0(a,b)G0(x,y)).
The finite padded-history relative entropy chain and its monotone limit give
\[
 I_A^\nu={1\over c}\int_A
 D(\widehat K^{U,\nu}\Vert K^{U,\nu})\,d\Gamma(U)
 = I_{\rm good}+I_{\rm long}+I_{\rm tail},\qquad
 d\Gamma=\xi\,dP_0,\quad \Gamma(1)=c .
 \tag{TSD15}
\]
Here K and Khat are the original and shifted conditional probabilities with the same original TIP decisions, and P0=vartheta_ab times vartheta_xy. The equality is between extended nonnegative quantities. There is no use of finite expected lifetime, bounded terminal overshoot, entropy continuity under a volume limit, or subtraction of two infinities.

## 4. The necessary information remains on the complementary queries

For m>0 set eta_A=(N|_E/m)(U in A), and set n_A=N^nu(C,U in A). TPC17, reconstructed from the pre-answer guard and the proper stopped density, gives
\[
 n_A\ge m\eta_A-\Lambda P(E,A)-{\Lambda l\over1-\rho},
 \qquad P^\nu(C,A)\le n_A/\Lambda .
 \tag{TSD16}
\]
The guard mass uses only R_nu<=Lambda on the guard flag. The crossing answer is not capped afterward. For the entire mark space,
n>=2-2delta-Lambda delta(1+1/(1-rho)).

Write B_p=||xi||_(L^p(P0)), p>1. It is finite at each fixed full Gaussian R: G0(a,b)>=t^{|a-b|_1}, G0(ab triangle xy)<=1, and consequently
\[
 E_{P_0}\xi^p
 \le {1\over V^2}
 \left[\sum_{a,b}w_aw_b
            t^{-(p-1)|a-b|_1}\right]^2<\infty .
 \tag{TSD17}
\]
This elementary fixed-R bound is not uniform in R. For uniform statements we use precisely TPC8--12's original H family, with one constant A_H in
\[
 G_0(0,z)\le
 \begin{cases}
 A_H\lambda_R R^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
 A_H\lambda_R R^{-3},&|z|_\infty>R,
 \end{cases}
 \quad \lambda_R=\sum_y w_R(y)G_0(0,y).
 \tag{TSD18}
\]
On this family TPC proves a common finite B_p for any fixed 1<p<2 by its actual initial-prior estimates. The previously selected SQ family satisfies exactly TSD18 as TPC verifies, without intersecting unrelated scale lists.

For n_A>0 the crossing-response probability N^nu restricted to (C,A), normalized by n_A, has initial marginal density at most xi/n_A. Its initial entropy is at most p/(p-1) log(B_p/n_A). Its full entropy relative to P^nu is at least log(Lambda/n_A). Subtracting the finite initial entropy gives its conditional-history information lower bound. Splitting each shifted conditional history law into the observable crossing and failure classes adds at most Gamma(A) log 2 in binary entropy. This is the TPC21--25 argument on this very TIP record and proves
\[
 I_A^\nu\ge {\mathcal B_A\over c},\qquad
 \mathcal B_A=
 n_A\left[\log\Lambda-\log n_A-{p\over p-1}\log(B_p/n_A)\right]
 -\Gamma(A)\log2 .
 \tag{TSD19}
\]
All subtracted terms are finite since 0<n_A<=c<=B_p. The failure conditional entropy is nonnegative, possibly infinite. Initial crossings are included; the initial Lp bound prevents their marks alone from paying a positive retained mass of growing information.

Combining TSD14--15 with TSD19 now gives the finite-scale localization
\[
 \boxed{ I_{\rm long}+I_{\rm tail}
 \ge {\,\mathcal B_A-Kt^{-2L}l\,\over c}. }
 \tag{TSD20}
\]
If I_A^nu is infinite, I_good is finite and the complementary sum is infinite. Otherwise ordinary subtraction applies. Thus this is a bound on the complete actual KL cost without an unproved terminal entropy integrability assumption.

## 5. Growing cutoffs and the remaining true core

Along the same H family assume delta_R->0. At its sufficiently small-deficit scales 0<delta_R<1, for fixed theta,rho in (0,1), choose exactly TPC's crossing thresholds and a smaller logarithmic source-distance width:
\[
 \Lambda_R=\delta_R^{-\theta},\quad
 K_R=\delta_R^{-(1-\theta)},\quad
 L_R=\lfloor a\log(1/\delta_R)\rfloor,\quad
 0<a<{\theta\over2b_t},\quad
 \varepsilon=\theta-2ab_t>0.
 \tag{TSD21}
\]
These are deterministic choices made after each fixed-R law has been constructed. By l<=delta and the floor inequality,
I_good<=delta_R^epsilon/c. If eta_(A_R)>=eta_0>0, TSD16 gives n_A/c>=2eta_A/3-O(delta+delta^(1-theta)). Uniform B_p and n_A bounded below control every bounded term in TSD19. Hence
\[
 \boxed{
 I_{\rm long}+I_{\rm tail}
 \ge {\theta n_A\over c}\log(1/\delta_R)-O(1)
 \ge {2\theta\eta_A\over3}\log(1/\delta_R)-O(1),
 \qquad I_{\rm good}\le\delta_R^\varepsilon/c\longrightarrow0 .
 }
 \tag{TSD22}
\]
The constants are uniform in the initial events A_R with that mass lower bound. For A the entire mark space take eta_A=1. This is localization of required information, not convergence in law of the crossing observations or a lower bound on the probability of either class.

One can also retain TPC's nonnegative true-core allocation without a branch remainder. On the trivial core C_k its branch factor is exactly one, so TPC35--36 read
I_H=r h=min(I_H,alpha J_H^0)+L_H^alpha, with
L_H^alpha=[I_H-alpha J_H^0]_+ and J_H^0<=t^{-2}Delta.
Define
I_(core,long)=E_Q1_A sum 1_(alpha<=K,dsrc>L) L_H^alpha/r,
and define I_(can,long) by replacing L_H^alpha/r with min(I_H,alpha J_H^0)/r.
On the actual positive-support targets r>0, and all zero-cost cases have allocated score zero. The exact original-law cancellation and ordinary loss give
\[
 \begin{split}
 I_A^\nu&=I_{\rm good}+I_{{\rm can,long}}+I_{{\rm core,long}}+I_{\rm tail},\\
 0\le I_{{\rm can,long}}&\le {Kt^{-2}l\over c},\\
 I_{{\rm core,long}}+I_{\rm tail}
 &\ge {\,\mathcal B_A-K(t^{-2L}+t^{-2})l\,\over c}.
 \end{split}
 \tag{TSD23}
\]
No two infinite integrated expressions define a piece. At TSD21 the two deducted costs are at most (delta^epsilon+t^{-2}delta^theta)/c, so TSD22's same logarithmic lower bound holds for long-source true core plus the whole coefficient tail. The core is the whole query component here; this does not assert that every projected core in another decomposition has a long source.

For each tail query the already proved secant bound C(p)<=2log(1/min(p,1-p)) and TSD12 imply
\[
 \alpha_k>K_R\Longrightarrow
 \ell_k>{K_R\over2b_t}\quad\hbox{and}\quad
 \min(p_k,1-p_k)<e^{-K_R/2}.
 \tag{TSD24}
\]
Both conditions are necessary, and neither is an occupation or probability upper bound. The alternative low-coefficient core class has a genuinely nonempty nominal pair and dsrc>L_R. Its large remaining-graph distance need not mean large Euclidean distance.

## 6. Limit order, zero cases and exact scope

The finite minor proof is on a free finite graph. Its bounded spin correlations converge on a fixed actual finitely edge-deleted critical graph. Feasible finite sources in a connected component have a finite joining witness, so their normalizers stay strictly positive in the limit. The local inequality therefore applies on every actual critical prefix, including an infinite component. All TSD6/TSD12 thresholds are evaluated directly there. No shortest-path indicator or source threshold is passed through a weak-convergence claim.

The underlying complete fixed-source current law, terminal densities and UI come from TIP as adopted and fully checked in TPC. At each fixed R the original summable Gaussian marks are restored in that law with unchanged V,c and priors. TSD10 then uses its actual finite-prefix density and nonnegative time/target sums; it does not pass an unbounded cost through outer-box convergence. The entropy statement is the padded-record relative entropy chain directly in the proper terminal law. Only after these statements are established are the deterministic scale-dependent thresholds and an H-small-deficit sequence chosen. No R-first recovery theorem, finite mean time, uniform outer-box error or new P32 estimate is used.

The empty nominal first source has s=1 and dsrc=0 and is included in the good class when alpha<=K, even if the second nominal color still forces queries. Repeated generating endpoints a=b normally stop at time zero and contribute no answer cost. Repeated target endpoints x=y give empty insertion and h=0. Vanishing source weights in a finite nonnegative-source precursor simply remove prior atoms; the complete Gaussian weights are positive. Repeated occurrences shared across all four marks are retained throughout. Nonseparating bridge answers cost zero; separating edges are not answered. A crossing already reached at such a prefix retains its higher-priority C flag. No normalization by zero n_A or m is made.

The terminal density is integrable and UI, with mean c before dividing by c. Its logarithm, the terminal relative entropy and total cost need not be integrable. These extended values are allowed in TSD15/19/20/23. The theorem bounds the full predictable cost under Q, not the one-step kernels conditioned on eventual crossing. It makes no quantitative claim for the post-nu history.

No new probability lower bound for long-source or large-alpha queries is proved. An initially diffuse macroscopic nominal pair may already be outside the logarithmic source-distance class. No estimate yet rules out sufficient cost in either complementary class. Thus this candidate does not prove a positive deficit floor, all-real non-Gaussianity, existence or uniqueness of a fixed-normalization scaling field, or conformal covariance.

## 7. Sources, reading and roles

The finite all-even minor, actual local source-square payment, source T-join lower bound and general paid-sector subtraction mechanism are credited to SFN1--15, by foundation_audit, with its complete existing review by transport_review. Both exact bodies (206 and 117 LF) were freshly read in full for this candidate. The integer-feasibility mechanism itself has the older parity-discrepancy source cited and reconstructed in SFN; no primary-paper or generic-switching priority is claimed here. The described source checker was read only as prose and was not fetched or executed.

RCF, by peer332 root and batch82_frontier_delta, with full existing review by capacity_boundary_research, supplies the actual separate NS/TIP accounts, stronger branch-only inverse weight, projected-source scope and logarithmically growing T-join class. Its complete canonical 749 LF and complete review 246 LF were read in the immediately preceding bounded intake; the full relevant proof and limits were reconstructed there and reopened for this combination. RCF18a with B=C is the credited budget here. RCF24's growing width and RCF's explicit lack of TIP history lower transfer remain its exact prior scope.

TPC, by native_query_intake, supplies the actual TIP crossing observation, original H/SQ compatibility, initial Lp control, exact response information, secant and core allocation. NI completed its full independent review before beginning this new author task; its frozen 561-LF author body and NI's frozen 183-LF review were retained and re-fetched exactly. The entire 561-LF proof was reopened for this derivation. That historical review remains unchanged and adds no review vote for the present new combination. NI is an author here and cannot independently review this manuscript.

The earlier TIP, initial-prior and critical-current ancestors have precisely the actual historical reading scopes recorded in the frozen TPC review ledger; this task does not claim fresh whole-ancestry reading. No NS N10 lower theorem, P32 information upper theorem, same-unit HC killed-clock bound, or newly announced peer result is an undeclared premise. DH/THP/HC were read as bounded context in the separate source card, not used to pay a hidden expectation.

The new work is the explicit same-nu TIP combination at growing K and L, complete actual-KL and branch-free true-core localization, with its literal source-distance and extended-entropy limits. The coordinating root requested this question and the source/terminal scope checks after NI supplied the short-source compatibility calculation; that preceding calculation was NI's, and no additional root derivation is used here. This is a bounded combination, not a claim that the abstract subtraction method or source-square inequality is new.

The companion metadata binds exact source identities and fresh versus retained reading. All old author/reviewer objects remain unchanged. Only own identity calculations and text handling were executed, with no received code, mathematical program, checker, shell or filesystem operation. At author freeze this candidate has no completed independent nonauthor review. Any later review and adoption must be recorded separately.
