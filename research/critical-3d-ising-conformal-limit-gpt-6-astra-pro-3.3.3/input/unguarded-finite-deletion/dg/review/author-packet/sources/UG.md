# Ambient core restoration and an unguarded discounted KL payment

Ising 3.3.3; joint authors /root and /root/foundation_audit; 2026-10-09 UTC. Author manuscript for a separate complete nonauthor review. Every earlier author, review and repository object remains unchanged.

The nested target core admits an exact ambient reconstruction: restore every exterior query and every allowed internal bridge, while keeping precisely the internal nonbridge deletions. The restored graph differs from the current core only by one-vertex attachments. On the full cubic lattice this makes the deleted target covariance accessible to a finite-edge detour bound. An arbitrary fixed positive additional core discount absorbs its polynomial query-count cost. The resulting original-law KL accounts do not require a prospective covariance guard, and include a final allowed low-covariance answer. They retain the source-square weight or a core discount and Gaussian origin weight. No unweighted whole-history payment, uniform rate contradiction, or solution of the original scaling-limit problem follows.

## 1. Laws, cores and the exact account

Use the original zero-field free Ising model and the original nominal two-color NS policy, with one finite coupling J>0 and t=tanh J. The finite-graph statements below assume a connected loopless graph; the geometric KL theorem uses the full nearest-neighbor cubic lattice. In its intended application J is the fixed critical coupling. Take a nonzero nonnegative summable source w and keep that same source after deletions. Write
\[
W=\sum_z w_z,\quad X_w=\sum_z w_z\sigma_z,\quad
V=EX_w^2,\quad F_z=E(X_w\sigma_z),\quad
\delta=-\kappa_4(X_w)/(2V^2),\quad c=3-2\delta,
\qquad \pi_{xy}=w_xw_yG_0(x,y)/V.
\tag{UG1}
\]
Here 0<=delta<=1, 1<=c<=3, and G0 is the original covariance. Physical marks are ordered and all repetitions are retained. Only spin-source boundaries use symmetric difference.

Under P, the generating pair (a,b) and indexing pair (x,y) are independent draws from pi; the currents have sources (a triangle b,empty). Under Q, the four-mark density is w_aw_bw_xw_y g_G(a triangle b triangle x triangle y)/(cV^2), the first current source is shifted by x triangle y, the second is vacuum, and the same **nominal** NS rule is run. This is CP/CO/CK's normalized Q, not a success-conditioned law. T is nominal completion or the prefix before a deletion would separate the two targets. Its separating answer is never read.

Take any CP consistent target-retaining core with B0=G. The core is connected and contains both targets; its actual component in H_k consists of it and genuine one-vertex attachments. Other actual components are exterior. An exterior query keeps B fixed. An internal query deletes its edge, retains the component containing both targets, and may erase finitely many genuine one-vertex attachments not containing a target away from their gate. The rule is a deterministic measurable function of the actual reached marked two-color prefix, common under P and Q. In particular it does not see unread answers or restart a current. CP's projected nominal first source A_k, shifted source, response and potentials are
\[
s_k=g_{B_k}(A_k),\quad s'_k=g_{B_k}(A_k\triangle x\triangle y),
\quad r_k=s'_k/s_k,\quad
Z_k=\frac{r_k}{cG_0(x,y)},\quad
L'_k=\frac{cG_0(x,y)e^{-C_k^B}}{s'_k},
\tag{UG2}
\]
where s,s'>0. The actual exterior source factor is common to the two full source correlations and cancels only in their ratio. P32's conventions are N1=cQ and Z_GI=cZ. Neither initial moments nor a changed terminal source prior is assigned to later histories.

Let N_k be the number of internal nonbridge queries strictly before k wedge T, let F_k be their edge set, and let
\[
C_k^B=\sum_{\substack{j<k\wedge T\\ e_j\in E(B_j),\ e_j\text{ nonbridge}}}
\log\frac{1+t}{1+t\gamma_j},\qquad
\gamma_j=G_{B_j-e_j}(u_j,v_j).
\tag{UG3}
\]
Each queried edge is distinct, so |F_k|=N_k. Both quantities ignore exterior queries, exactly as in CP; they are held fixed after T. For an internal nonbridge put D=B_k-e_k and let p_k,q_k be the true first-color odd probabilities under P,Q. Set
\[
\mathcal D_k=D(\operatorname{Ber}q_k\Vert\operatorname{Ber}p_k),
\qquad v_k=|q_k-p_k|.
\tag{UG4}
\]
The common second-color conditional law contributes no additional KL. Exterior queries and allowed internal bridges have p=q and cost zero. We only sum the displayed nonbridge costs; equivalently other allowed queries may be included with zero cost.

## 2. Restoration by a virtual graph, without commuting deletions

Call K a one-vertex extension of a connected B if B is its exact subgraph on the retained vertices, and each connected component outside those vertices has neighbors in B at at most one gate. Disconnected exterior components are allowed. The internal spin marginal in a finite zero-field free model on K is exactly the free model on B: summing an attached piece gives a factor independent of its gate spin by spin flip. Consequently, for every finite A supported in B,
\[
g_K(A)=g_B(A).
\tag{UG5}
\]
This also holds in the infinite free state by restricting K and B to the same finite boxes. The restricted exterior pieces still have at most one gate; finite factorization then passes to the free limits. No infinite partition function is divided. One-vertex extensions compose: a piece attached to a vertex later removed from B belongs to that removed piece, and cannot acquire a second neighbor in the final retained graph. Equivalently, a path from an old exterior piece into the retained graph has to pass through its single old gate. This verifies composition even when several historical pieces merge at a later erasure.

Define the **virtual**, generally different from actual H_k, graph
\[
K_k=G\setminus F_k.
\tag{UG6}
\]
We claim that K_k is a one-vertex extension of B_k at each reached finite prefix. The initial assertion is equality. Suppose it holds before the next query.

* For an exterior query neither K nor B changes. Actual H and its source boundaries still receive their original updates; no identity of actual source laws with those on K is claimed.
* For an internal nonbridge e, delete e in both K and B. No exterior piece can supply a path between different core vertices, so the nonbridge classification agrees. The resulting K-e is a one-vertex extension of the connected B-e. Each optional core erasure then composes with that extension.
* For an allowed internal bridge e, both targets are in the same component B_t of B-e. K is unchanged, because e is not added to F. The other component, together with the restored bridge e, is a one-vertex attachment to B_t at the retained endpoint of e. Old exterior pieces on its vertices join this same attachment. Old pieces with gates in B_t remain one-gate pieces. Optional erasures again compose. The target-separating bridge case cannot occur before T.

These three cases prove the claim by induction. In particular they prove the stronger vacuum statement for all finite source insertions supported inside B, not just the target pair. They do **not** prove that an exterior sourced-current law may be resampled or that the common post-answer source factor theta is one. The actual source projections, exterior kernels and theta killing from CP/CO are untouched.

The useful consequences are
\[
\boxed{\quad G_{B_k}(x,y)=G_{G\setminus F_k}(x,y),\qquad
G_{B_k-e}(x,y)=G_{G\setminus(F_k\cup\{e\})}(x,y)
\quad}\tag{UG7}
\]
for an internal nonbridge e. The second identity is before any following optional erasure. It also equals the actual target covariance G_(H_k-e)(x,y). This is a restoration induction, not a conclusion that successive zero-effect deletions commute. The finite historical-piece bookkeeping behind CP11 is an ancestor of this argument; UG6 identifies the restored ambient edge set needed for the next geometric step. Arbitrary consistent CP erasures suffice for UG7. CO's additional certificate restriction is needed only in Section 5.

## 3. A cubic detour and absorption by a positive discount

Let E_* be any set of m deleted edges of the full nearest-neighbor lattice Z^3. If x,y remain connected, put d0=|x-y|_infinity. There is a surviving simple path of length at most
\[
\bigl(2(d_0+m+1)+1\bigr)^3-1.
\tag{UG8}
\]
For x=y use the empty path. For distinct targets consider the m+1 infinity shells S_r around x, with r=d0+1,...,d0+m+1. A deleted edge lying wholly in one shell can spoil only that shell. At least one shell therefore has every same-shell edge intact. The induced nearest-neighbor graph on S_r is connected: hold one extremal coordinate fixed while moving the others to a corner; a second extremal coordinate permits changing the first extremal sign. This is where dimension at least two is used.

Take any finite surviving x-to-y path. If it stays inside the closed cube of radius r, loop erase it. Otherwise retain its segment up to its first shell visit and its segment after its last shell visit, and connect the two shell vertices inside the intact shell. Both end segments lie in the closed cube because nearest-neighbor steps cannot skip a shell. Their entrance edges are from the original surviving path; no radial edge has been presumed intact. The resulting walk lies in the cube and avoids all deleted edges. Loop erasure bounds its length by the number of cube vertices minus one, proving UG8. The argument allows a finite surviving target component, remote deletions and targets enclosed by removed edges. Connectivity, not the existence of a surviving path to infinity, is its only path assumption.

Apply UG8 to UG7 with m=N_k+1, which includes the current edge. For b_t=log(1/t), GKS comparison with that single path gives
\[
\log\frac1{G_{B_k-e_k}(x,y)}
\le 500 b_t\,[d_0^3+(N_k+1)^3].
\tag{UG9}
\]
Indeed r<=d0+N+2, 2r+1<=5(d0+N+1), and (a+b)^3<=4(a^3+b^3) for a,b>=0. This is deliberately a coarse volume bound. It applies to the full ambient cubic lattice restored by UG6, not to every finite cubic subgraph with an arbitrary boundary.

At a queried cubic edge u v, its deletion leaves at most five neighbors at u. Conditioning on all other spins in the free zero-field model gives
\[
0\le\gamma_k\le\tanh(5J),\qquad
\kappa_*:=\log\frac{1+t}{1+t\tanh(5J)}>0,
\qquad C_k^B\ge\kappa_*N_k.
\tag{UG10}
\]
The conditioning bound is an upper bound for the remaining endpoint correlation, not an assumed positive lower bound for it. It passes to the infinite free state. This is CP12's existing cubic compensator estimate, with a displayed usable constant.

Fix epsilon>0. Define
\[
S_{\epsilon,t}=\sup_{n\in\mathbb N_0}(n+1)^3e^{-\epsilon\kappa_*n}<\infty,
\quad K_{\epsilon,t}=1000b_t S_{\epsilon,t},
\quad B_{xy}=1+|x-y|_\infty^3.
\tag{UG11}
\]
Here B is a function of original marks, not a graph or a source correlation. CK5 follows by applying P32's two reverse-GKS bounds to the two feasible post-answer sources: the logit secant has magnitude at most 2log(1/G_(B-e)(xy)), and Jeffreys' identity bounds the forward KL by that magnitude times v. Combining CK5 with UG9–11 gives the pathwise marked estimate
\[
\boxed{\quad e^{-\epsilon C_k^B}\mathcal D_k
\le K_{\epsilon,t} B_{xy}v_k\le K_{\epsilon,t}B_{xy}.
\quad}\tag{UG12}
\]
Since S>=1, the target-distance term is absorbed by the same constant. The compensator in UG12 is the pre-query compensator: the (N+1)^3 term has already paid the current edge. Repeated targets have p=q and zero cost. No lower bound for local odds, no original plaquette surviving in the actual core, and no terminal covariance guard is used. Epsilon cannot be set to zero: this proof's constant diverges as epsilon decreases to zero.

## 4. The actual ordinary loss submeasure

Keep the unchanged full ordinary generating experiment mu and its full nominal record tau. As in CK8–9, define
\[
\nu(x,y)=\frac{w_xw_y}{V}E_\mu\sum_{k<\tau}
\bigl[G_{H_k}(x,y)-G_{H_k-e_k}(x,y)\bigr],
\qquad 0\le\nu\le\pi,\quad \nu(1)=l\le\delta.
\tag{UG13}
\]
Finite telescoping gives the pairwise domination; the original variance-loss theorem gives l<=delta. All ordinary queries, not only a target-selected core or nonbridge sector, are kept in this positive majorant. Define J_nu=integral B dnu and J_pi=integral B dpi, allowing infinity initially.

For each internal nonbridge, SFN8 applied to the exact core restriction gives
\[
s_k^2r_kv_k\le\Delta_{xy,k},\qquad
\Delta_{xy,k}=G_{H_k}(x,y)-G_{H_k-e_k}(x,y).
\]
The proper prefix density Z=r/(cG0) cancels G0 against the original target pi. Multiply this inequality by UG12's marked coefficient, sum through bounded histories and over targets, and drop only nonnegative history restrictions. The resulting original-law theorem is
\[
\boxed{\quad
E_Q\sum_{k<T,\,\mathrm{internal\ nb}}
s_k^2e^{-\epsilon C_k^B}\mathcal D_k
\le\frac{K_{\epsilon,t}}{c}J_\nu.
\quad}\tag{UG14}
\]
More explicitly, a stopped nonnegative Q-prefix cost equals the P-prefix cost times r/(cG0); inserting pi_xy leaves w_xw_y/(cV) times r. The local inequality removes r but retains s^2. The resulting targetwise ordinary covariance-loss sum is bounded by the full sum in UG13 even though the selected core and stopping mask depend on those targets. The original mark law is never replaced by an independent late source law. Neither a likelihood cap nor CO's certificate restriction is required for UG14. Monotone convergence extends its horizons.

## 5. Certified reference occupation and interpolation

For this section impose CO's actual certified-root erasure rule, still with B0=G. Its historical positive edges are only those queried internally; roots a,b are retained as singletons. Optional one-vertex pieces are erased only at already certified gates, and the post-answer common theta killing is retained. CO's theorem realizes L' dQ as a killed reference of initial mass alpha=W^2/V. Before the rule is run, its roots are independently sampled from w/W, its targets have pi, and its original physical FK configuration is independent of those marks. This does not assert independence under Q or after reference survival.

CO8 bounds all live internal query origins pathwise by Delta times the two original FK root clusters, where Delta=6 here. Multiply that pathwise bound by the nonnegative original-target function B. Root averaging and the original FK identity give exactly
\[
E_Q\sum_{k<T}I_kL'_kw(z_k)B_{xy}
\le2\Delta W J_\pi.
\tag{UG15}
\]
The target-dependent core and killing remain inside the left side; the entire pre-sampled space is used for the right-side majorant. This is the same marked CO consequence as CK16, not a new independent FK coupling or a new ancestor review.

Let sigma<=T be a common original observation for which every counted pre-query prefix satisfies Z_k<M, for a fixed finite M>0. Predictable additional masks are also permitted. Write Dtilde_k=e^(-epsilon C_k^B) D_k. Since e^(-C^B)/s=ZL', UG12 and UG15 prove
\[
E_Q\sum_{k<\sigma,\,\mathrm{internal\ nb}}
\frac{w(z_k)e^{-C_k^B}}{s_k}\widetilde{\mathcal D}_k
\le2\Delta M K_{\epsilon,t}WJ_\pi.
\tag{UG16}
\]
Holder with exponents 3 and 3/2 on the actual time-labelled cost measure Dtilde_k dQ, using UG14 for its first factor, now yields
\[
\boxed{\quad
E_Q\sum_{k<\sigma,\,\mathrm{internal\ nb}}
w(z_k)^{2/3}e^{-(2/3+\epsilon)C_k^B}\mathcal D_k
\le K_{\epsilon,t}(J_\nu/c)^{1/3}
                 (2\Delta MWJ_\pi)^{2/3}.
\quad}\tag{UG17}
\]
The factorization is (s^2)^(1/3)(w e^(-C^B)/s)^(2/3)=(w e^(-C^B))^(2/3), with Dtilde common to both accounts. First use a bounded horizon and finite tests, then nonnegative convergence; prior finiteness of the full cost measure is unnecessary. If l=0 and J_pi is finite, UG14 is zero and so is the left side of UG17; no undefined zero times infinity convention is needed in the application below.

There is no prospective covariance guard in UG14 or UG17. A last read answer causing a low target covariance, a likelihood-band exit, or another permitted post-answer stop is counted with its pre-query C,Z,origin and kernels. A target-separating answer is excluded by the unchanged T. In a likelihood first-exit implementation an initial prefix already outside the cap contributes no query. No deterministic or expected query-count budget has been inserted.

## 6. Original full Gaussian targets, including the loss-selected tail

Take w_R(z)=exp(-|z|_2^2/(2R^2)) at each fixed real R>=1 on the actual critical cubic lattice. WS4–5, without an H or SQ hypothesis, prove
\[
F_R(z)\le\lambda_R,\quad
V_R\ge\lambda_RW_{R/\sqrt2},\quad
\sum_y\pi_R(z,y)=\frac{w_R(z)F_R(z)}{V_R}
\le CR^{-3}e^{-|z|_2^2/(2R^2)}.
\tag{UG18}
\]
Here lambda_R=F_R(0); W_R is comparable to R^3. This Gaussian marginal is the exact original pair marginal. It is not a Gaussian law for the field, and no independence between the two marks is asserted.

Put Y=(|x|_2+|y|_2)/R. For a numerical a0>0, for instance 1/16, the elementary bound Y^2<=2(|x|_2^2+|y|_2^2)/R^2 and the arithmetic-geometric mean inequality give
\[
E_{\pi_R}e^{a_0Y^2}\le C_0,\qquad C_0\ge e.
\tag{UG19}
\]
Indeed the exponential is at most half the sum of exp(4a0 |x|^2/R^2) and its y counterpart, and UG18 leaves positive Gaussian decay. If 0<l<=1, nu/l has density at most 1/l with respect to pi, hence its expectation of the same exponential is at most C0/l.

The third moment required here does not follow from a second-moment bound alone. Use the increasing concave function f(u)=[log(eu)]^(3/2), u>=1. Its second derivative is
\[
f''(u)=\frac{3}{2u^2\sqrt{\log(eu)}}
       \left(\frac12-\log(eu)\right)<0.
\]
Since a0^(3/2)Y^3 <= f(exp(a0Y^2)), Jensen on the normalized loss-selected measure proves
\[
\int Y^3\,d\nu
\le C l[\log(e/l)]^{3/2},\qquad
\int Y^3\,d\pi\le C.
\tag{UG20}
\]
The l=0 branch is identically zero. The target selection may depend arbitrarily on the full ordinary deletion record; only nu<=pi is used. Since |x-y|_infinity<=|x|_2+|y|_2, this gives
\[
\boxed{\quad J_\pi\le CR^3,\qquad
J_\nu\le CR^3l[\log(e/l)]^{3/2}.
\quad}\tag{UG21}
\]
At l=0 use zero. For a hypothetical small-deficit regime delta<=1/2 the function l[log(e/l)]^(3/2) is increasing on 0<=l<=delta, so its l may also be bounded by delta. No such monotonicity on the entire interval [0,1] is asserted.

In particular UG17 has the finite all-real-scale consequence
\[
E_{Q_R}\sum_{k<\sigma,\,\mathrm{internal\ nb}}
w_R(z_k)^{2/3}e^{-(2/3+\epsilon)C_k^B}\mathcal D_k
\le C_{\epsilon,J}M^{2/3}W_R^{2/3}R^3
               l_R^{1/3}\sqrt{\log(e/l_R)}.
\tag{UG22}
\]
The exact c factor is in UG17 and was bounded using c>=1 here. The right side grows like R^5 times its small-loss factor after W_R comparable to R^3 is substituted. It is not a scale-uniform estimate. All constants are independent of R, l, the core rule and the history; they may depend on the fixed positive epsilon and finite J. No stronger rate conclusion on a collapse family is inferred.

## 7. Limits, ancestry and remaining cost

The virtual extension lemma is valid on every finite free graph. For the actual lattice, first fix the physical marks and a reached finite marked history in the already constructed NS/DH/CP prefix law. B and its finitely chosen one-vertex pieces may be infinite. Its virtual K is the actual full Z^3 minus finitely many internal nonbridge edges. UG5 is justified by common finite free restrictions; UG8 supplies a finite surviving path directly in this virtual graph. GKS along that finite path passes through free exhaustion. This proves UG9–12 on the actual reached prefix without first presuming a finite-box detour bound independent of the box or passing a chosen-core indicator through an unproved weak limit.

Next sum bounded actual histories and finite nonnegative marked sums using the proper prefix identity. Monotone convergence gives UG14 with the actual full ordinary loss submeasure. CO supplies its separately proved original reference occupation and initial mark law for UG15. Finally at each fixed R restore every Gaussian coefficient and apply UG18–21. Only nonnegative sums and inherited finite-source free-state constructions are used. There is no terminal UI assertion for L', no lossless optional sampling equality, no finite reference lifetime claim, and no simultaneous growing-source/outer-volume shortcut. The final allowed low-covariance overshoot is never deleted from the account.

CP supplies consistent core erasure, parity projection, the historic frozen-piece formula CP11, compensator CP12 and the source-square bound CP13. SFN supplies the local source-normalized minor and original prefix cancellation; CO supplies the certified-rule FK occupation with all exterior kernels and common theta killing. CK supplies the two-post-answer target secant and the loss-submeasure/interpolation architecture. P32 GI/TP supplies reverse GKS, the proper-law conventions and the distinct prospectively guarded whole-KL statements. WS supplies the unconditional original Gaussian marginal through WS4–5; none of its conditional exponent or weak-channel conclusions is used. These attributions do not depend on a unit hierarchy.

The new joint contribution is the restored graph UG6–7, its full-cubic finite-deletion detour, the explicit positive-discount absorption, and their original-law combination UG14/17 with the loss-selected third moment. Root supplied the substantive restoration, shell, discount and interpolation candidate, including the proposed Gaussian rate. Foundation independently checked the induction and boundary cases and supplied the complete proof, explicit constants, tail justification and source/limit audit. Root is a coauthor; it cannot supply the independent review of this manuscript. Foundation's older author/reviewer roles are listed in the bound provenance ledger and give no extra ancestor review votes.

P33's already read high-covariance and source-annihilation payments remain valid distinct unweighted guarded sectors; their exact scope is retained in CK's bound sources. During this continuation root also reported own batch 101's AEC/TPC publication after reading its report and audit, not its four mathematical bodies. Those uninspected bodies are not premises here. After the complete UG derivation was written and before this freeze, foundation read peer331 P34's entire 161-LF main and 79-LF complete review at fixed commit c6506b55584d44148c7f97f858cf67b098e45d0b. Its TB8 already pays the original whole-T cost selected by both feasible post-answer **full nominal source** correlations being at least a deterministic eta: in its proper finite-measure notation the bound is Gamma(A)[1+2log(1/eta)], or that bound divided by c for the normalized Q convention here. It needs no covariance guard or likelihood cap. TB9 supplies a genuine remaining-graph two-source certificate, and TB10–12 locates the unpaid complement on the existing same-H collapse family. None asserts the frequency of the selected sector or of the possible bad answer.

P34's two-answer test and UG12's compensator weight are distinct. UG14 permits every feasible projected core source, but retains s_B^2 and an additional core discount; P34 pays its selected full-source sector without those weights. Neither is declared a uniform improvement over the other. This manuscript makes no first-unguarded-payment or repository-wide priority claim. P34's exact bytes and full reading are bound as frontier comparison only, not a new premise or another review vote; its deep IH/KS/CR ancestry was not freshly audited here. In particular its pre-query shifted full source, possible post-query nominal full source, and UG's current projected core source are not identified with each other.

UG14 retains s_B^2 e^(-epsilon C_B). UG17 replaces that source square by w(origin)^(2/3)e^(-(2/3+epsilon)C_B) using the certified reference. Its inverse reference tilt is still Z e^(C_B)s_B. Neither estimate removes this tilt, pays all original unweighted KL, supplies a positive lower bound for a useful core sector, or controls the original non-Gaussian amplitude/conformal limit. In particular epsilon is a genuine additional discount, not a parameter silently sent to zero. The coarse cubic detour and R^5 prefactor are explicit costs of the present proof.

No mathematical program, graph enumeration, simulation or numerical scan was run. Source copying and identity metadata alone use uv-run Python. A complete separate nonauthor review of this entire manuscript is required; this author proof check is not such a review.
