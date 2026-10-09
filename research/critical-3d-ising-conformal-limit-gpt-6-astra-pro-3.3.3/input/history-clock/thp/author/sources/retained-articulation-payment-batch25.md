# Retained covariance pays the source-weight mismatch across articulation branches

2026-10-09 UTC. Ising 3.3.4, audit_native. **Author-frozen analytic manuscript; awaiting nonauthor review.** No previous manuscript or repository file is changed. This note keeps the original NS policy and the stopped P/Q laws. It combines an additional predictable retention barrier with the exact articulation factorization credited to peer331 AD. A branch-weight mismatch is paid by ordinary deletion loss; the remaining core occupation is still open.

## 1. Add a real retained-covariance barrier to LB

Use N-v2, TV and LB without changing their source weights, common pre-separation stop T, or original completed law mu. Write
\[
b_0=G_G(x,y)>0,\quad Z_k=\frac{r_k^{xy}}{c b_0},\quad
c=3-2\delta,\quad m=2-2\delta+l,\quad
d=P(E_{\rm sep})\le l\le\delta.
\tag{RB1}
\]
On the original P history let
\[
\kappa_k=G_{H_k}(x,y)/b_0\in[0,1].
\tag{RB2}
\]
It is nonincreasing as edges are deleted, by ordinary two-point GKS. It begins at one. The ordinary complete record satisfies
\[
E_P(1-\kappa_\tau)=l.
\tag{RB3}
\]
Indeed multiplying the original independent target prior w_x w_y b_0/V by kappa_tau gives the actual residual variance divided by V. Separated targets have terminal covariance zero, as in the existing ordinary-loss identity.

Fix 0<rho<1. Starting from LB's common stopping rule with initial mark event A, likelihood band eta<Z<M and prospective Gaussian clock at most s lambda_R, add a retention stop at the first prefix with kappa<rho. Keep the priority: bad initial marks, upper likelihood flag, lower likelihood flag, retention flag, clock flag, and then the original normal/separating stop. Threshold decisions use the current prefix before the next answer. At a normal stop there is no prospective query clock. Denote this earlier common time by sigma_ret.

For any original P history, a retention flag implies 1−kappa_tau>1−rho, even if it occurs before the target's original T. Thus
\[
P(\text{retention flag})\le\frac{l}{1-\rho}.
\tag{RB4}
\]
This proof uses the already defined completed original record only to bound an event of its initial prefix; the flag itself does not inspect that completion. At this flag the upper likelihood flag has not fired, so Z_sigma_ret<M. The exact stopped density gives
\[
Q(\text{retention flag})
\le\frac{M l}{1-\rho}.
\tag{RB5}
\]
An answer that simultaneously causes an upper likelihood hit and a retention failure is an upper hit under the stated priority, so RB5 never applies a false after-query bound to that answer. The last query before any exit remains included in the local cost.

Let J_ret be the Q mean sum of |q−p| over nonbridge queries before sigma_ret. Exactly the proof of LB18, with the additional exceptional mass RB5, yields
\[
\boxed{
c\mathcal J_{\rm ret}\ge
B-\frac{m-l}{M}-c(M-1)d
-(1-M^{-1})[c\eta+e_A+h(s)]
-\frac{c(M-1)}{1-\rho}l.
}
\tag{RB6}
\]
Here B is TV's initial overlap margin, e_A=K(A^c), and h(s)=min(24/s,576/s^2), with K the unnormalized original separation response. The HR clock bound is still used only on its separation response, not on all of Q. No future-conditioned query kernel appears.

Define \(\mathfrak U_{\rm ret}\) and \(\mathfrak W_{\rm ret}\) by LB's exact original-mu positive-excess and transverse sums on this smaller predictable target sector. The canonical part is again at most t^−2 l. With LB22's fixed choices of M,eta,s and its large-R macro-mark event, RB6 gives, on the same H family and 0<delta<=1/2,
\[
\boxed{
\mathfrak W_{\rm ret}\ge\mathfrak U_{\rm ret}
\ge\frac{\beta_H}{2}
-\left[t^{-2}+3(M-1)+\frac{3(M-1)}{1-\rho}\right]\delta.
}
\tag{RB7}
\]
Every retained query-target pair now satisfies the true pointwise comparison
\[
\boxed{
1\le\frac{r_{H_k}^{xy}}{G_{H_k}(x,y)}
\le\frac{cM}{\rho}=:L_R\le\frac{3M}{\rho}=:L_*.
}
\tag{RB8}
\]
The first inequality is GKS for the even source S_(1,k) and target xy. The second uses the actual Z_k<M and kappa_k>=rho. It is an a priori manufactured retained sector, not a graph-uniform even-source Harnack theorem. It gives no lower bound on a source partition correlation or on a next-answer likelihood.

## 2. An actual query core and its one-vertex attachments

At a feasible nonbridge prefix, let H be the query component. Choose a connected core B containing the queried edge e=uv and a decomposition into B and attached graphs H_z, one at each attachment vertex z in B. Each H_z meets B only at z; distinct attached graphs meet only through B; all edges belong to one piece. A vertex with no nontrivial attachment can be assigned the trivial piece {z}. The choice is a deterministic function of the original prefix and next query and is independent of the indexing target pair.

In a finite graph, B may be the block containing e in the standard block-cut decomposition. The exact projection and off-route cancellation in that case are already AD9–12, not new claims here. More generally any such one-vertex decomposition suffices. Since no attached graph gives a path between different core vertices, a nonbridge e in H is also a nonbridge in B. Set D_B=B−e; all attachment graphs remain unchanged when e is deleted.

The core need not be small, and the proof gives no positive probability of a small core. For critical use below only an actual finite collection of one-vertex attachments is required; the remaining graph is kept as B. No unproved choice of an infinite block tree is needed. The trivial choice B=H is always possible and produces no erasure gain.

Let S be the actual first source in this component. For an attachment H_z write
\[
S_z=S\cap(V(H_z)\setminus\{z\}),\qquad
p_z=|S_z|\bmod2,\qquad
S_z^*=S_z\triangle p_z\{z\},\qquad
q_z=g_{H_z}(S_z^*)>0.
\tag{RB9}
\]
Each S_z^* is even and feasible on its connected attachment. Define
\[
\alpha=\prod_zq_z>0,\qquad
S_B=(S\cap B)\triangle\{z:p_z=1\}.
\tag{RB10}
\]
It is an even core source. Zero-field flip symmetry gives
E_(H_z)(sigma_(S_z)|sigma_z)=q_z sigma_z^(p_z). Multiplying these conditional expectations proves
\[
g_H(S)=\alpha g_B(S_B),\qquad
g_{H-e}(S)=\alpha g_{D_B}(S_B).
\tag{RB11}
\]
Toggling u,v in S only toggles the core source, leaving alpha unchanged. This is the spin-normalized version of AD's exact parity factorization. Sources in other connected components cancel as in GS1–2 and need not be added to alpha.

## 3. Source-aware and vacuum target factors

For a vertex x in H let z=pi_B(x) be its attachment projection; if x belongs to B, z=x. Define
\[
R_x=
\begin{cases}
1,&x\in B,\\
g_{H_z}(S_z^*\triangle x\triangle z)/q_z,&x\in H_z\setminus\{z\},
\end{cases}
\qquad
v_x=
\begin{cases}
1,&x\in B,\\
G_{H_z}(x,z),&x\in H_z\setminus\{z\}.
\end{cases}
\tag{RB12}
\]
All factors are positive and the repeated-label convention is automatic. GKS in the actual attachment graph gives
\[
R_x\ge v_x>0.
\tag{RB13}
\]
If S_z is empty then q_z=1, S_z^* is empty, and R_x=v_x exactly. A charged branch need not have this equality, even when its total charge parity p_z is zero.

For x,y with distinct projections z,z', set R_xy=R_xR_y and v_xy=v_xv_y. Toggling a target in each attachment changes its parity at the root once, giving the exact source and vacuum formulas
\[
g_{H-e}(S\triangle xy)=\alpha R_{xy}
g_{D_B}(S_B\triangle zz'),
\]
\[
g_{H-e}(S\triangle uv\triangle xy)=\alpha R_{xy}
g_{D_B}(S_B\triangle uv\triangle zz'),
\]
\[
G_H(x,y)=v_{xy}G_B(z,z'),\qquad
G_{H-e}(x,y)=v_{xy}G_{D_B}(z,z').
\tag{RB14}
\]
The formulas also hold with no deletion in the source lines. For x,y in one attachment fiber, toggling them changes only its factor and leaves the core source unchanged. The actual query parity kernels then coincide. The vacuum target correlation also is independent of the core edge. Thus J_xy=J^0_xy=0 and the determinant residual W_xy=0 on such pairs. This is exactly the credited off-route mechanism of AD, including x=y; no formula R_xy for their source insertion is required.

Let a,b,N,A,Bcoef and the local determinants refer to S_B on D_B, with Bcoef the canonical coefficient rather than the core graph B. Write J_B(z,z'), J_B^0(z,z') and T_B(z,z') for the actual weighted parity variation, its canonical comparison and its transverse absolute residual t|W_B|/N^2 from T-v2/GS. Then RB11–14 give for distinct projections
\[
J_H(x,y)=R_{xy}J_B(z,z'),\qquad
J_H^0(x,y)=v_{xy}J_B^0(z,z'),\qquad
\Delta_H(x,y)=v_{xy}\Delta_B(z,z').
\tag{RB15}
\]
To see the middle equality precisely, gamma=G_(H−e)(u,v) equals the core gamma, the full canonical source coefficients are alpha times their core coefficients, and each vacuum target numerator acquires v_xy. Thus its source-weighted canonical determinant divided by the squared source denominator acquires v_xy, whereas the actual determinant acquires R_xy. Treating both factors as R_xy would be incorrect.

The actual pre-query source insertion similarly satisfies
\[
r_H^{xy}=R_{xy}r_B^{zz'},\qquad
r_B^{zz'}\ge G_B(z,z').
\tag{RB16}
\]
Combining RB8, RB13, RB14 and RB16 proves, on each retained query-target pair,
\[
\boxed{1\le\frac{R_{xy}}{v_{xy}}\le L_R\le L_*.}
\tag{RB17}
\]
This is where both real likelihood control and real covariance retention are used. A bound on the initial four-mark prior alone would not imply RB17. No bound on an individual next-answer source ratio has been inserted.

## 4. The branch mismatch is paid by ordinary deletion loss

Write U_H=[J_H−J_H^0]_+ and U_B=[J_B−J_B^0]_+. Since R_xy>=v_xy, the elementary positive-part inequality and RB15 give
\[
R_{xy}U_B(z,z')\le U_H(x,y)
\le R_{xy}U_B(z,z')+(R_{xy}-v_{xy})J_B^0(z,z').
\tag{RB18}
\]
On the retained sector, T-v2's J_B^0<=t^−2 Delta_B and RB17 therefore show
\[
\boxed{0\le U_H-R_{xy}U_B
\le(L_*-1)t^{-2}\Delta_H.}
\tag{RB19}
\]
The actual absolute transverse residual also obeys
\[
\boxed{T_H(x,y)\le R_{xy}T_B(z,z')
+(L_*-1)t^{-2}\Delta_H(x,y).}
\tag{RB20}
\]
For this last inequality, the numerator before its absolute value is R_xy times the actual core determinant minus v_xy times the canonical core determinant. Add and subtract R_xy times the canonical determinant and use the triangle inequality. RB20 does not identify the two transverse residuals exactly.

Thus source-rich erased branches do cause a genuine target-weight mismatch. On this particular original retained sector it is bounded by the actual ordinary deletion drop, not assigned to a new unpaid source ratio. This is the new paid part; the articulation factorization itself belongs to AD.

## 5. Original-law averaging and routed target weights

Let I_k(x,y) be the predictable indicator k<sigma_ret of the retained LB sector, including the good initial marks and all previous nonexit tests. In each original record choose the core as in Section 2. Define
\[
\mathfrak U_{\rm core}=\frac1V E_\mu
\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
\sum_{\pi_B(x)\ne\pi_B(y)}w_xw_y I_k(x,y)
R_{xy}\,U_B(\pi_B(x),\pi_B(y)).
\tag{RB21}
\]
No new probability law or normalized source prior is defined by this expression. All branch ratios, sources, cores and weights are functions of the same original prefix. Let \(\mathfrak D_{\rm branch}\) be the same original weighted query sum of the nonnegative local discrepancy \(U_H-R_{xy}U_B\) from RB19, with zero on equal projections. Summing RB19 and using the ordinary loss telescope yields
\[
\boxed{\mathfrak U_{\rm ret}=\mathfrak U_{\rm core}
+\mathfrak D_{\rm branch},\qquad
0\le\mathfrak D_{\rm branch}\le(L_*-1)t^{-2}l.}
\tag{RB22}
\]
The identity is an equality of nonnegative extended integrals; the branch term is finite. It never subtracts two potentially infinite total occupations. In particular RB7 implies
\[
\boxed{
\mathfrak U_{\rm core}\ge\frac{\beta_H}{2}
-\left[L_*t^{-2}+3(M-1)+\frac{3(M-1)}{1-\rho}\right]\delta.
}
\tag{RB23}
\]
For rho=1/2, one may use L_*=6M; the coefficient is 6Mt^−2+9(M−1). Along a hypothetical delta-to-zero sequence in the same H family, a positive core transverse-excess occupation remains necessary. The exterior branch normalization discrepancy has now been paid by O(delta).

The routed target matrix at a fixed prefix is
\[
\Xi_{zz'}=\sum_{\pi_B(x)=z,\ \pi_B(y)=z'}
w_xw_y I_k(x,y)R_xR_y\qquad(z\ne z'),
\quad \Xi_{zz}=0.
\tag{RB24}
\]
Because I_k depends on the target pair and its history, Xi need not factor as a product of two vectors. Keeping Xi is the exact statement. Define only the vacuum-projected observer
\[
\bar w_z=\sum_{\pi_B(x)=z}w_xv_x.
\tag{RB25}
\]
RB17 gives the termwise upper bound
\[
0\le\Xi_{zz'}\le L_*\bar w_z\bar w_{z'}\quad(z\ne z').
\tag{RB26}
\]
This is domination, not equality of a source-routed and a vacuum target prior. The unrestricted source-routed observer sum w_x R_x would factor only after dropping the target-specific indicator; it is not silently used for Xi.

Apply GS to the actual core source S_B on D_B, with observer bar w, and set S'_B=S_B minus {u,v}. Its conditional two-point matrix K_B is the exact endpoint-pinned Schur covariance of that graph. Let
\[
\bar W=\sum_{z\in B}\bar w_z,\qquad
\bar k_s=\sum_{z\in B}\bar w_z K_B(s,z).
\]
Then the local core excess is bounded by
\[
\sum_{z,z'}\Xi_{zz'}U_B(z,z')
\le L_*\sum_{z,z'}\bar w_z\bar w_{z'}T_B(z,z')
\le L_*\frac{2t(a+b)}{(a+tb)^2}
\bar W\sum_{s\in S'_B}\bar k_s.
\tag{RB27}
\]
The component/core source a,b here contain no product of erased branch correlations. Charges inside an erased branch have become at most its one parity bit at the attachment vertex. This can eliminate arbitrarily many source points from the local source set, but neither a bound on the resulting core size nor a small mean for RB27 is proved.

The observer is also intrinsic: for s in B,
\[
\sum_{z\in B}\bar w_zG_{D_B}(s,z)
=\sum_{x\in H}w_xG_{H-e}(s,x).
\tag{RB28}
\]
It follows by the vacuum one-vertex factorization, so the core potentials are restrictions of actual remaining-graph source potentials. This does not equate their time sum with the ordinary deletion loss.

## 6. Limits and the precise remaining gap

The finite statements allow arbitrary feasible even sources, repeated targets, and source pins at articulation vertices. Branch normalization q_z is positive because S_z^* is an even feasible set on its connected branch. Empty source branches give q_z=1, and source-free vertices/pieces cause no exceptional division. Other connected components cancel as GS proves. All statements concern nonbridge queries; nonseparating bridge kernels have zero discrepancy already.

In the critical model fix the physical marks and a finite actual prefix first. N's fixed-source terminal likelihood is uniformly integrable, so every earlier common stopping rule used in Section 1 has its actual stopped density. The retention flag is defined in that limiting law; no discontinuous threshold indicator is passed through weak finite-box convergence. Its possible equality with rho is retained rather than exited. P's complete original record is used only for RB3–4, exactly as its already proved ordinary loss telescope permits.

For the local erasure choose only actual one-vertex attachments, with a finite number of nontrivial pieces, before reading the next answer. The pieces or the retained core may be infinite. Their free finite-box factorization and source-path feasibility pass exactly as in AD's Section 6: all finite source connections are eventually present and the positive limiting correlation ratios determine the actual pin formulas. This supplies RB9–20 without invoking an infinite block tree or a uniform external-current resampling theorem. If no nontrivial suitable erasure is selected, B=H is valid and the local result remains an identity.

At fixed R, w is summable. Each branch ratio R_x is at most 1/q_z, and finitely many positive branch denominators occur; thus all routed spatial sums are finite. The vacuum weights obey sum bar w<=sum w. On the retained sector RB26 also gives direct summable domination of all off-diagonal routed target terms. The actual core correlation denominators are positive at each prefix. Nonnegative query sums and the ordinary-loss bounds pass by Tonelli, allowing infinite core occupation. No finite mean number of queries, uniform source denominator or source-scale/outer-box exchange is assumed.

The paid conclusion is RB22: outside-core source-routing mismatch costs at most a fixed multiple of the ordinary loss on the retained sector. The remaining term RB21 still depends on the core source and actual core graph. Even its GS upper bound RB27 has no proved vanishing average. The entire original lattice may remain one relevant block, and the theorem does not guarantee a useful nontrivial erasure. A positive critical deficit floor, all-real transfer beyond the stated H family and the original conformal-limit obligations remain open.

## 7. Exact inputs, reading scope, and contribution

The original N/T/TV/LB law and normalization scopes are unchanged. LB's frozen main is `next-batch-likelihood-band-localization.md`, 19570 B, blob `52ccd2aee85aeecb176056c170f3a363aa086059`, SHA256 `41e30ac80935056fbe504cb9733aa64337c3a6d1d91004d022bcb6d4c13278e0`. Its reported complete nonauthor PASS is audit_response's review blob `55cfbdbdb9e8d3964d0c10080b92c96e772c3e3a`, SHA256 `7e1d7923fd10ecf1a54b65d64c1b69cc049365e17c52dda3e27f0c4830bb4293`; native authored LB and has not read that review in this branch. This manuscript reconstructs the new stopping alteration explicitly rather than treating that review as covering it.

GS is `next-batch-general-source-conditional-residual.md`, 19357 B, blob `891e9aea7c195dee5a48aff8e645fe466d5bc72a`, SHA256 `3c9650438685a383de55c5f54258ac8fd5cbaa51e82e3056b9cfeeac5a7cc79a`. Native authored its complete body. Audit_response has reported a complete independent PASS, review blob `d967da8388a76be4a711023a0ea0a8054d1918ad`, SHA256 `0cf6afd7dc4b237834c2c036e4d6e4f64493071616a4f0aac62395317cbcb5ac`. That review was not read here and does not certify the present RB extension. The previously complete T-v2 reading and its credited all-odds canonical bound remain the source of RB19–20; no competing priority is claimed.

The new peer input was fetched at exact ref `a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33` and matched against `batch24-preflight.json`:

* `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-articulation-detour-information.md`, 17325 B / 405 LF, blob `fa12bff38d243fd0cfede5c07e791f51caeae0c7`, SHA256 `86f4fcf82818415fdbcf842ad71787f71c46bda064ddfcdfbf995f82caeed454`, exact cache `native-next-peer331-p27-AD.md`. Freshly read in full, AD1–20 and §§1–7. AD9–12 already prove one-vertex source projection, block-cut factorization and off-route zero; AD §6 supplies its actual critical local passage. These mechanisms are credited to peer331, not claimed as new here.
* The corresponding `work/review-p27-predictable-information.md`, 39843 B / 210 LF, blob `0c8cd1da57bdc00aa4d9b0f4354eede16c89c045`, SHA256 `6ba6ea70a4f8c3bb7bb55450dc3ce0338c6e7d2deadc826c0d28dc1964e7e038`, cache `native-next-peer331-p27-review.md`. Read LF1–77 completely, covering independence, exact AD freeze, source scope and the entire AD verdict. The IH/UF/CB review sections were only located by heading search, not proof-read.
* The same-ref IH and UF main files were fetched and byte-matched but not read. Their blobs are `20a46f1520944cf769ff1b7f05be05c2660df841` and `f55dd2cb2b9f5d8e692660f39f8c609b99ac1bce`; their claims are not premises here. The P27 report was read in full for navigation; it is not substituted for the actual AD proof read.

HR22 and SL's initial mark localization are used only through their exact full-reading and scope records in LB. N/GS's fixed-source critical ancestry remains adopted as recorded; no new full external-paper audit is claimed. All frozen files retain their bytes.

Native developed the additional covariance-retention stopping estimate, the distinction between R_x and v_x, and the ordinary-loss payment of their branch mismatch. Root directed attention to peer331's newly published AD and asked for an actual occupation continuation; that coordination is not authorship of RB's derivation or independent review. The classical one-vertex and monotone-correlation mechanisms, AD factorization and T/GS local bounds retain their credited sources. No literature-wide novelty claim is made.

No mathematical program, simulation, finite enumeration or old checker was executed. File hashes and pinned-tree matches are identity checks only. A complete separate nonauthor review is required before adopting the new RB results.
