# Initial first-mismatch mass vanishes, although the weak-source hit is usually at time zero

Ising 3.3.1, 2026-10-09 UTC. Complete scratch author candidate by /root/p26_allocation. Root posed the FD follow-up and also proposed the averaged spatial-shift/MMS direction; that contribution is credited. No independent reviewer supplied a derivation. Frozen FD and its completed review are unchanged. This manuscript needs its own complete nonauthor review.

On exactly the original H/IP-H small-deficit family, the FD predictable low-target/both-weak-source region is already present at time zero with original P probability tending to one. Nevertheless its actual **first-mismatch mass at time zero tends to zero**. The second statement follows from an exact initial incident-edge determinant, an averaged four-point defect payment, and original-lattice spatial regularity on compact macroscopically separated marks. Consequently the finite mismatch mass retained by FD can be restricted to queries with k>=1 while retaining n_A-o(1). None of these statements proves a macroscopic time delay or an active remaining-graph energy capture.

## 1. Unchanged laws and inputs

Use the original critical cubic nearest-neighbor free Ising state, t=tanh(beta_c), and the full Gaussian weights w_R(z)=exp(-|z|_2^2/(2R^2)). Write

\[
 W_R=\sum_z w_R(z),\quad
 \Theta_R=\sum_z w_R(z)G(z),\quad
 V_R=\sum_{z,z'}w_R(z)w_R(z')G(z-z'),\quad
 a_R=\Theta_R/R^3.
 \tag{ID1}
\]

P, Gamma, N1, the original nominal NS policy and the original CR stop nu are precisely those of FD. Gamma has density w_aw_bw_xw_y g(a,b,x,y)/V_R^2 and total c<=3. At time zero, L0=1_A xi, with Gamma=xi P_U. Let v0 be the first conditional two-color TV when the first query is reached. Then the FD mass at k=0 is exactly

\[
 \mathfrak D_A(k=0)
 =\sum_U\Gamma_R(U)\mathbf1_A\mathbf1_{\{0<\nu\}}v_0(U).
 \tag{ID2}
\]

The first queried edge is determined only by the original generating marks and the fixed NS orders. When a!=b it is incident to either a or b. When a=b the nominal charges vanish and there is no first query. The second current begins sourceless, and the first-shift comparison still changes only the first color. Initial or later CR stops are never replaced.

All scale-uniform assertions below assume the same IM-H envelope used in CR/HC/FD. The already adopted exact original-lattice consequences needed here are

\[
 W_R\asymp R^3,\quad V_R\asymp R^3\Theta_R,
 \quad\rho_R(z)=w_R(z)\sum_yw_R(y)G(z-y)/V_R
 \le C R^{-3}w_R(z),
\]
\[
 G(z)\ge c_H a_R e^{-C_H|z|_1/R},\qquad
 a_R\le C\delta_R.
 \tag{ID3}
\]

These are IM4/7/13 and HC13 on their stated scopes. In particular no lower bound on a deleted graph is assumed. If delta_R->0, then R->infinity: Theta_R>=1 and HC13 give delta_R>=c R^-3. The strict initial moment bound ||xi||_p<=B_p is CR's original one for fixed 1<p<2, on this same family.

Define the nonnegative four-point defect on the original infinite lattice, including repeated labels,

\[
 U_4(c,d,x,y)=G(c-d)G(x-y)+G(c-x)G(d-y)
             +G(c-y)G(d-x)-g(c,d,x,y)\ge0.
\]

Its full Gaussian contraction is exactly

\[
 \sum_{c,d,x,y}w_cw_dw_xw_yU_4(c,d,x,y)=2\delta_R V_R^2.
 \tag{ID4}
\]

The nonnegative sign is the existing finite Ising four-point inequality used in HC, and all sums converge absolutely at fixed R. No new source-conditioned fourth-defect estimate is used.

## 2. Original-lattice additive regularity, with exact primary scope

Let q(n)=G(ne_1). The original-lattice bound we use is

\[
 |G(z\pm e_i)-G(z)|\le\frac{16}{m}\,q(\lfloor m/4\rfloor),
 \qquad m=|z|_\infty\ge2.
 \tag{ID5}
\]

This additive bound was already reconstructed in the own axial-cone and defect-norm spatial manuscripts. The proof is included to isolate its inputs from any stronger rotation theorem or questionable relative-gradient formula.

At beta<beta_c, use the finite transverse test (delta_0+delta_(z_perp))/sqrt(2) in ADC Proposition 5.3. For z=(n,z_perp), put u_j=G_beta(j,z_perp). The resulting positive Laplace transform is q_beta(j)+u_j. MMS makes both summands nonincreasing for j>=0 and gives u_j<=q_beta(j). Since

\[
 e^{-js}(1-e^{-s})\le(2/j)e^{-\lfloor j/2\rfloor s},
\]

subtracting consecutive Laplace values and using the nonnegative decrement of q gives

\[
 0\le u_j-u_{j+1}\le(4/j)q_\beta(\lfloor j/2\rfloor),\qquad j\ge1.
 \tag{ID6}
\]

For a maximal coordinate n=|z|_infinity>=2, cubic symmetry makes it positive. The two diagonal MMS reflections through y1+yi=n+zi and y1-yi=n-zi compare z-e1, z+ei and z+e1. The origin is on the required same side; at zero offset reflection symmetry gives equality. They sandwich the transverse neighbor between the two axial neighbors. The same argument handles a negative step. Applying ID6 at n-1 and n gives ID5 with the safe constant 16, including coordinate ties.

This derivation needs only the positive finite-test spectral measure in (5.16)-(5.17), whose mass for this test is q_beta(0)+G_beta(0,z_perp)<=2. It does not use a uniform arbitrary-transverse mass claim or a pointwise Fourier-density bound. To reach beta_c in the free state, commute the increasing suprema over beta<beta_c and finite free boxes. Finite-volume analyticity and GKS give

\[
 \sup_{\beta<\beta_c}G_\beta^f(z)
 =\sup_\Lambda\sup_{\beta<\beta_c}G_{\Lambda,\beta}^f(z)
 =\sup_\Lambda G_{\Lambda,\beta_c}^f(z)=G_{\beta_c}^f(z).
\]

Thus ID5 passes pointwise with no beta-dependent diverging constant. Fresh primary reading for this use comprises ADC v4's MMS discussion and Proposition 5.1, and the complete statement of Proposition 5.3. It is not a full-paper or complete Appendix A.3 proof audit. In particular the four-dimensional main theorem and its displayed relative-gradient estimate are not premises.

Fix M>=1 and 0<r<1/4. IM-H, ID3 and ID5 imply, for all sufficiently large R and all z with rR<=|z|_infinity<=2MR,

\[
 c_{H,M}a_R\le G(z)\le C_{H,r}a_R,
 \qquad |G(z\pm e_i)-G(z)|\le C_{H,r}a_R/R.
 \tag{ID7}
\]

Indeed floor(|z|_infinity/4)>=rR/8 for large R. IM-H bounds its axial covariance by C_(H,r) a_R, using the inner or outer branch as appropriate. ID3 supplies the lower bound with |z|_1<=6MR. These are original undeleted correlations only.

## 3. A controlled original four-mark sector

Let E_(M,r,R) be the initial event that all four physical marks have sup-norm at most MR and each of the six pairs of distinct label indices among a,b,x,y has positions separated by at least rR in sup-norm. Thus it excludes coincident labels on this event, but no label is removed from the original experiment.

The same four-point inequality gives the pointwise measure domination

\[
 \Gamma_R(a,b,x,y)
 \le\pi_R(a,b)\pi_R(x,y)
    +\pi_R(a,x)\pi_R(b,y)
    +\pi_R(a,y)\pi_R(b,x).
 \tag{ID8}
\]

In each pairing measure every endpoint has marginal rho_R. ID3 therefore bounds the union of outer endpoint tails by C exp(-cM^2). For a close pair which is directly paired, IM-H and W_R/V_R<=C/Theta_R give

\[
 \pi_R\{|c-d|_\infty<rR\}
 \le C\Theta_R^{-1}\sum_{|z|_\infty<rR}G(z)
 \le C_H(r+R^{-1})^{3/2}.
 \tag{ID9}
\]

The last sum uses the shell count O((j+1)^2), including the onsite term. If the two labels belong to separate pairs in a given pairing measure, they instead have independent endpoint marginals; rho_R<=CR^-3 gives a bound C(r+R^-1)^3. Sum over the three pairings and six label pairs. Consequently

\[
 \boxed{\Gamma_R(E_{M,r,R}^c)
 \le C_H\left[e^{-cM^2}+(r+R^{-1})^{3/2}\right].}
 \tag{ID10}
\]

The constants here do not depend on R or the query record. This is initial-mass control for the original full Gaussian, not a cutoff replacement or a conditioned source law.

## 4. The actual initial query: remove its deleted edge exactly

First establish the following algebra in a finite free graph containing the initial edge e=(c,v), where c is the selected generating endpoint and d the other endpoint. Thus {c,d}={a,b}. The selected direction is one of the six original cubic neighbors. Let D=G without e, d0=1+t g_D(c,v), and use temporary names

\[
 a_0=g_D(c,d),\quad b_0=g_D(v,d),\quad
 a_1=g_D(c,d,x,y),\quad b_1=g_D(v,d,x,y),
 \quad N_j=a_j+t b_j.
\]

The actual first odd probabilities are p=t b0/N0 and q=t b1/N1. Their common second-color kernel cancels. The four-mark mass is w_cw_dw_xw_y N1/(V_R^2 d0), so

\[
 \Gamma_R(U)v_0(U)
 =\frac{w_cw_dw_xw_y}{V_R^2}\,
 \frac{t|a_0b_1-b_0a_1|}{d0^2G(c-d)}.
\]

Restoring e multiplies both source-pair columns by the same matrix [[1,t],[t,1]]/d0. Its determinant is (1-t^2)/d0^2. Therefore the deleted-graph quantities disappear from the exact identity

\[
 \boxed{\Gamma_R(U)v_0(U)
 =\frac{t}{1-t^2}\frac{w_cw_dw_xw_y}{V_R^2}
 \left|g(v,d,x,y)
       -\frac{G(v-d)}{G(c-d)}g(c,d,x,y)\right|.}
 \tag{ID11}
\]

All correlations on the right are on the original graph G. This is not deletion monotonicity applied to an arbitrary source quotient. In the critical infinite lattice, the same identity follows from fixed-source, one-edge-deletion passage. It applies to the would-be first NS query whether or not the CR rule stops before it; the actual mass ID2 retains its factor 1_(0<nu), which may be dropped only for this nonnegative upper bound.

Put A0=G(c-d), B0=G(v-d). GKS and the surviving original edge give A0>=t B0, so B0/A0<=1/t. Expanding ID11 using ID4 cancels the pairing G(c-d)G(x-y) exactly. The absolute value is bounded by

\[
 \begin{split}
 &G(d-y)\left|G(v-x)-(B0/A0)G(c-x)\right|\\
 &+G(d-x)\left|G(v-y)-(B0/A0)G(c-y)\right|\\
 &+U_4(v,d,x,y)+(B0/A0)U_4(c,d,x,y).
 \end{split}
 \tag{ID12}
\]

This is a sum of nonnegative terms. The U4 sign and the exact retained normalizer are essential.

## 5. Payment of the initial mass

On E_(M,r,R), ID7 gives |B0-A0|/A0<=C_(H,M,r)/R. It also gives each original pair correlation between the separated marks at most C_(H,r) a_R and each needed one-site difference at most C_(H,r) a_R/R. Thus the first two terms of ID12 together are at most C_(H,M,r) a_R^2/R. Their weighted sum divided by V_R^2 is at most C_(H,M,r)/R, since W_R^4/V_R^2<=C/a_R^2.

The original U4 term of ID12 contributes at most 2delta_R/t after contraction, by ID4. For the shifted term, separate the two possible choices c=a or c=b and the six possible directions v=c+h, and drop the corresponding nonnegative selection indicators. On the compact sector,

\[
 \frac{w_R(c)}{w_R(c+h)}
 =\exp\!\left(\frac{2c\cdot h+1}{2R^2}\right)
 \le e^{M/R+1/(2R^2)}\le e
\]

for sufficiently large R at fixed M. For each of the at most twelve choices, change the summation variable from c to v and then drop the sector restriction. ID4 bounds that contribution by 2e delta_R. The possible dependence of the actual endpoint/direction on the original mark order is handled by this finite sum; no translation-covariance of the query policy is presumed.

Combining with t/(1-t^2) in ID11 proves, for example with A_t=t(24e+2/t)/(1-t^2),

\[
 \boxed{\mathfrak D_{\rm all}(k=0,E_{M,r,R})
 \le A_t\delta_R+C_{H,M,r}/R.}
 \tag{ID13}
\]

Outside the sector use v0<=1 and the actual initial Gamma mass. ID10 gives the all-mark bound

\[
 \boxed{\mathfrak D_{\rm all}(k=0)
 \le A_t\delta_R+C_{H,M,r}/R
 +C_H\left[e^{-cM^2}+(r+R^{-1})^{3/2}\right].}
 \tag{ID14}
\]

For every fixed M,r, let delta_R->0 along the same H family; then R->infinity. Next let M increase and r decrease. The resulting precise consequence is

\[
 \boxed{\mathfrak D_A(k=0)\le\mathfrak D_{\rm all}(k=0)=o(1)}
 \tag{ID15}
\]

for every initial event A, even if it depends on R. This is an actual original-Gamma weighted first-mismatch estimate. It is not obtained by reversing an entropy inequality or by controlling a query count. The constants in ID14 are quantified at fixed M,r; no unproved simultaneous choice or explicit uniform power rate is asserted.

## 6. The FD weak-source hitting time usually equals zero

This distinguishes ID15 from a claim that the FD residual region is reached late. Take exactly FD's test E_(R,k)={G0(x,y)<delta_R^q, Z_k<delta_R^s}, where q=alpha+theta/2<1, 0<s<1/2, Lambda=delta_R^-theta, and let sigma be its first pre-answer hit before nu.

At the first NS query e=(c,v), deletion and GKS give

\[
 g_{G-e}(c,d)\le G(c-d),\qquad
 g_{G-e}(v,d)\le G(v-d)\le t^{-1}G(c-d).
\]

Therefore Z0<=t^-1 G0(a,b). The closed high-covariance pair estimates from HC17, or HC15 with pi dominated by Gamma's corresponding marginal, imply

\[
 P\{G0(a,b)\ge t\delta_R^s\}\le C_{H,t}\delta_R^{1-s},\qquad
 P\{G0(x,y)\ge\delta_R^q\}\le C_H\delta_R^{1-q}
 \tag{ID16}
\]

for sufficiently small deficit, since a_R<=Cdelta_R. The event G0(a,b)<t delta_R^s<1 already excludes a=b. The full cubic lattice has no bridge, so at such an initial tuple there is neither ordinary completion nor target separation at time zero. The only other ways not to reach the first CR query are its initial crossing or initial covariance guard. Markov applied to the original initial xi gives P(xi>Lambda)<=B_p^p delta_R^(theta p). The original guard estimate CR12 bounds the initial guard event by l/(1-rho)<=delta_R/(1-rho). Hence

\[
 \boxed{\begin{split}
 P(\sigma=0)\ge1
 &-C_{H,t}\delta_R^{1-s}-C_H\delta_R^{1-q}\\
 &-B_p^p\delta_R^{\theta p}-\delta_R/(1-\rho)
 =1-o(1).
 \end{split}}\tag{ID17}
\]

For any initial A, the same union bound gives P(A intersect {sigma=0})>=P(A)-the displayed error. Initial repeated targets are included in the high-G0 exclusion. All strict CR comparisons are respected. ID17 concerns the original predictable region hit, whereas ID15 concerns the finite coupled first mismatch. There is no contradiction: the two conditional query laws can be close even when both post-source correlations are small.

## 7. Noninitial mismatch and a legal later-hit observable

FD20 and ID15 now give, with the same original n_A,

\[
 \boxed{\mathfrak D_A\{k\ge1,\ E_{R,k}\}\ge n_A-o(1).}
 \tag{ID18}
\]

Moreover, for every eta>0 choose fixed M large and r small so ID10 is eventually at most eta. Initial-mass domination FD16 then gives

\[
 \mathfrak D_A\{k\ge1,\ E_{R,k},\ U\in E_{M,r,R}\}
 \ge n_A-\eta-o(1).
 \tag{ID19}
\]

Thus a positive portion can carry four initially macroscopic separated marks and occur after at least one completed original query. This says nothing about the location of the mismatch query relative to those marks.

Define sigma1=inf{k>=1:k<nu, E_(R,k)}, with infinity for an empty set. This is a new observable of the same record, not a changed physical stopping rule. The FD24 first-hit argument applies to the predictable test additionally masked by k>=1. If n_A>=n0>0, ID18 therefore yields eventually

\[
 \boxed{P\{U\in A,\ 1\le\sigma_1<\nu\}
 \ge(n0/(2B_p))^{p/(p-1)}>0.}
 \tag{ID20}
\]

The event is measurable from the legitimate original terminal CR record; it requires at least two answered queries in that record, but no future crossing flag is revealed at sigma1. One may also impose the fixed initial macro sector using ID19 and the corresponding reduced mass. This is a nonzero-index consequence. It is not a growing-time or macroscopic-time conclusion, a claim that the original mismatch is an event under P, or a positive covariance-energy capture.

## 8. Exact stopping point of this mechanism and limit order

This proof pays the first query only. At later prefixes, restoring the current edge returns the actual remaining graph H_k rather than the undeleted translation-invariant lattice. Also S1,k can be a multi-source boundary under the original union-priority rule. The analogous exact local expression still contains

\[
 v_k=\frac{t}{1-t^2}
 \frac{|g_H(S)g_H(S\triangle\partial e\triangle X)
       -g_H(S\triangle\partial e)g_H(S\triangle X)|}
 {g_H(S)g_H(S\triangle X)},\qquad X=xy.
 \tag{ID21}
\]

The actual finite-step remainder is E_P sum_(1<=k<m, k<nu) L_k v_k with these same H_k and S1,k. Neither original-lattice MMS/ID7 nor ID4 supplies a uniform bound for its deleted-graph, possibly multi-source factors. No claim is made that this remainder vanishes for every fixed m, and no unseen original-lattice path or different source law is inserted to assert it. This is the precise boundary of the one mechanism completed here.

ID11 is first a finite-source finite-graph current/parity identity. At each fixed tuple, free-box exhaustion and the fixed one-edge-deletion correlation passage give it in the critical state; denominators are positive by a finite path. The original-lattice gradient is proved below beta_c and passed to the critical free state before any scale limit. The full Gaussian U4 contraction and initial marginal sums are then performed at fixed R, using nonnegative terms and absolute summability. The ordinary source cutoff can equivalently be removed after that fixed-source outer limit. Sector thresholds are defined on the actual resulting lattice/mark law, not passed through a discontinuous weak limit. Only afterward is the same H/IP-H delta-collapse family invoked, with the stated sequential M,r limits for ID15. There is no E nu estimate, terminal entropy-continuity argument, or source-uniform bound on deleted graphs.

Fresh reading: the complete IM proof and its source JSON; own defect-norm spatial converse LF1-178 and its entire source JSON; own axial-cone tangent proof LF60-175, using only its additive-gradient argument. The relevant plan entries were read as navigation/status only. Fresh official primary text was limited to ADC v4's MMS discussion/Proposition5.1 and Proposition5.3 statement (with surrounding metadata and selected additional statements returned); attempts to reopen Appendix A.3 and section3.2 timed out, so no fresh complete reading of those passages is claimed. FD, CR, HC, SD, IH and KS use the exact prior personally read identities recorded in the companion ledger. Their prior reviewers' work is not counted as a review of this new proof.

No peer, canonical, FD author/review freeze, earlier author manuscript or remote file was modified. No finite-graph example catalogue, numerical simulation or mathematical checker was used. The original active-energy capture and O1–O5 remain open.
