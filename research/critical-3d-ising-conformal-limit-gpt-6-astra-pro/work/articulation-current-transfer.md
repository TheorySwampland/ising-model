# Exact articulation gluing and a rooted cube current certificate

Research date: 2026-10-05. Starting live main: `4d2fa58b608b6e7172f8bcff68783c5971e24c5b`. Original obligation investigated: O3. Only the existing pro unit is writable; the predecessor is read-only. The all-source isolated-cube and fixed-probe packages were still pending at the start. The checker below contains the needed cube polynomial construction and does not require an unpublished module to run. No original CFT obligation is completed.

This batch proves an exact composition rule for source-averaged current collision on two arbitrary graphs sharing exactly one vertex. Three centered root-response coefficients add under this operation. A stronger rooted inequality, not just the isolated factor-two inequality, is then certified for the homogeneous eight-vertex cube at every finite nonnegative coupling and every nonnegative source. It gives a factor-two reverse comparison, with a retained diagonal margin, for any finite number of independently parametrized cube blocks joined at ONE common vertex and with sources throughout all blocks. This is a genuine source-bearing exterior statement but NOT a theorem for a tree of blocks with different attachment vertices, cubes sharing edges/faces, arbitrary boundary conditions, or the critical cubic lattice.

## 1. Definitions and the root polynomial

Let H be a finite zero-field pair-ferromagnetic Ising graph. All couplings are finite and nonnegative. Keep hidden vertices. For w>=0 put M_w=sum_i w_i sigma_i, v=E M_w^2, D=-kappa4(M_w). Select ordered source endpoints with law w_i w_j G_ij/v, including repetitions, and sample a sourced current and an independent sourceless current. Their full union component at the mark has law Q_w. Set

\[
 A_H(w)=P_{Q_w\otimes Q_w}(C_1\cap C_2\ne\varnothing),
 \qquad F_H(w)=D_H(w)-v_H(w)^2 A_H(w).                 \tag{1}
\]

The same w is used in both endpoint pairs. The physical fourth defect is delta=D/(2v^2), hence F=v^2(2delta-A). In particular F>=0 means the desired factor-two upper comparison for A; it is NOT an assertion that A itself is the two-current physical connection. The ordinary switching/disentangling input gives delta<=A separately. See Aizenman--Duminil-Copin, arXiv:1912.07973v4, Section 3.2 and Appendix A.1, and the preserved [source-average derivation](source-averaged-current-transfer.md).

Multiplying Q_w by v gives a positive finite measure mu_w on marked component sets, quadratic in w. For a vertex r define m=E[M_w sigma_r], the probability measure rho=Q_(e_r), and the positive one-root measure eta_w from the ordered pairs (r,i) with raw weights w_i G_ri. Its total mass is m and every set in its support contains r. Then, as measures on complete components,

\[
 \mu_{w+z e_r}=\mu_w+2z\eta_w+z^2\rho,\qquad z\ge0.   \tag{2}
\]

Both orientations of a mixed pair have the same source parity and full component, explaining the factor two. Repeated marks do not disappear when the parity source is empty. Define the collision bilinear form <a,b>_cap=sum_(S,T) a(S)b(T) 1_(S intersect T nonempty), and write

\[
 j=\langle\mu_w,\eta_w\rangle_\cap,\quad
 k=\langle\mu_w,\rho\rangle_\cap,\quad
 T=-\kappa_4(M_w,M_w,M_w,\sigma_r).                    \tag{3}
\]

Every eta or rho set contains r. The source-weighted one-visit switching identity gives mu_w(r in C)=m^2. Expanding (2), with ordered source pairs retained, therefore gives

\[
 v(w+ze_r)^2 A(w+ze_r)=v^2 A+4jz+(2k+4m^2)z^2+4mz^3+z^4.
\]

The spin identity sigma_r^2=1 gives independently

\[
 D(w+ze_r)=D+4Tz+12m^2z^2+8mz^3+2z^4.
\]

Consequently the entire root profile is

\[
 \boxed{F_H(w+ze_r)=f_0+f_1z+f_2z^2+4mz^3+z^4,\quad
 f_0=F_H(w),\ f_1=4(T-j),\ f_2=8m^2-2k.}            \tag{4}
\]

These are polynomial identities, so zero sources and m=0 are treated by continuity, without dividing by them. Recenter the profile at y=z+m:

\[
 F_H(w+(y-m)e_r)=y^4+a y^2+b y+c,                    \tag{5}
\]

where

\[
 a=f_2-6m^2,\quad b=f_1-2mf_2+8m^3,\quad
 c=f_0-mf_1+m^2f_2-3m^4.                             \tag{6}
\]

The recentering is an algebraic operation; it does not apply an Ising inequality at a negative source value.

## 2. Exact gluing at one vertex, including source-bearing exteriors

Let H_1,H_2 share exactly one vertex r, no edges, and no other connections. Let H=H_1 union H_2. Split the nonnegative source as w=w^(1)+w^(2), assigning any root weight between the two sides without double counting. Subscripts on m,v,D,F,j,k,T refer to each block's OWN free model and allocated source.

**Theorem 1 (one-vertex gluing).** All finite nonnegative couplings, sources and internal loop structures satisfy

\[
 \boxed{m_H=m_1+m_2,\qquad a_H=a_1+a_2,\quad b_H=b_1+b_2,\quad c_H=c_1+c_2.} \tag{7}
\]

Equivalently,

\[
 \boxed{F_H(w)=F_{H_1}(w^{(1)}+m_2e_r)
              +F_{H_2}(w^{(2)}+m_1e_r)-(m_1+m_2)^4.} \tag{8}
\]

The added m_j are effective SOURCE weights, not magnetic fields or retuned bonds. Their computation includes all spins and all source weights in the attached block.

Here is a proof retaining the nontrivial collision sectors. Conditional on sigma_r the two spin blocks are independent; their conditional means are sigma_r m_1 and sigma_r m_2. Expanding their second and fourth moments gives

\[
 v_H=v_1+v_2+2m_1m_2,\qquad
 D_H=D_1+D_2+4m_2T_1+4m_1T_2+12m_1^2m_2^2.          \tag{9}
\]

For current configurations, the parity contributed at r by a restricted block is determined by its sources away from r, by the handshaking identity. Thus the two block current laws factor with those prescribed parities. Within-block endpoint pairs use mu_j in that block and a sourceless rooted component in the other whenever they reach r; a cross-block endpoint pair uses eta_1 and eta_2. Their raw source mass is 2m_1m_2.

Put N_j=v_j^2 A_j. Sorting the FOUR labelled source occurrences by their blocks gives

\[
 \boxed{N_H=N_1+N_2+4m_2j_1+4m_1j_2
             +2m_1^2 k_2+2m_2^2 k_1+2m_1^2m_2^2.}   \tag{10}
\]

For the 3+1 sector, the cross-block cluster contains r and its other block does not create a collision unless the internal clusters already meet; this gives 4m_2j_1 and its symmetric term. For the 2+2 sector there are two kinds of pairing. Two cross-block pairs always meet at r, contributing 4m_1^2m_2^2. One within-block pair on each side contributes TWICE

\[
 m_1^2 k_2+m_2^2 k_1-m_1^2m_2^2.
\]

Indeed collision may occur when only the first within-block cluster reaches r and its independent root attachment in the other block hits the other sourced cluster. The reverse possibility must also be included, and their both-root intersection counted once. Equations (9)--(10) prove (8) upon substituting (4). Applying the same identity with an extra root source z and comparing powers gives (7). This is not an independence assertion about the complete spins without conditioning on r, or about clusters inside a looped block.

A concrete guard is the three-vertex path r--u and r--v, both tanh K=1/2, with one source pair fixed repeatedly at u and the other repeatedly at v. The two full augmented clusters meet with probability 5/32. Requiring both initially sourced branches to reach r would retain only 1/16, missing 3/32. Thus replacing the 2+2 sector by two root-visit probabilities is already false on this tree.

Equation (8) shows exactly why independent isolated inequalities F_1>=0,F_2>=0 do not, by themselves, constitute a gluing proof: a quartic subtraction remains. A quantitative root-source margin controls that subtraction below.

## 3. A root-source margin sufficient for an arbitrary one-root bouquet

Call a rooted block admissible if for every nonnegative source w with w_r=0 and every z>=0,

\[
 \boxed{F_H(w+ze_r)\ge F_H(w)+z(z+m)^3,\qquad m=E[M_w\sigma_r].} \tag{11}
\]

A sufficient finite algebraic criterion, with f_1,f_2 from (4), is

\[
 U:=f_1-m^3\ge0,\qquad
 4mU-(f_2-3m^2)^2\ge0.                               \tag{12}
\]

In fact the difference between the two sides of (11) is

\[
 z\,[U+(f_2-3m^2)z+m z^2].                           \tag{13}
\]

The quadratic is nonnegative on the real line by its positive-semidefinite 2x2 Gram matrix. If m=0, (12) forces its linear coefficient to vanish, so no division by a zero leading coefficient is required. Criterion (12) is sufficient, not asserted necessary; a nonnegative middle coefficient also suffices with U,m>=0.

**Theorem 2.** Take k admissible finite blocks H_j, disjoint except for the SAME vertex r, with no other interblock edges. Sources w_j are arbitrary nonnegative weights off r; the root itself has weight h>=0. Let m_j=E_(H_j)[M_(w_j) sigma_r] and y=h+sum_j m_j. Then

\[
 \boxed{F_H(w)\ge\sum_j F_{H_j}(w_j)+h y^3.}         \tag{14}
\]

Proof: apply the additive charges (7), including the root-only source h, to obtain

\[
 F_H(w)=\sum_j F_{H_j}(w_j+(y-m_j)e_r)-(k-1)y^4.
\]

Every y-m_j is nonnegative. Apply (11) and use sum_j(y-m_j)=(k-1)y+h. This proves (14), without a small-source expansion, a bound on k, or a discarded weight on any source configuration. The theorem only concerns blocks attached at one common root. It does NOT assert preservation of admissibility at a DIFFERENT vertex after gluing, so it does not automatically iterate over a general tree of blocks.

## 4. An all-source, all-temperature rooted cube certificate

Let Q_3 be the isolated eight-vertex cube with vertices 0,...,7 and edges differing in one binary digit. Give all twelve edges a common t=tanh K, 0<=t<1. The parameters t may differ between different copies in Theorem 2.

**Computer-assisted Theorem 3.** Q_3 is admissible at every one of its vertices. Furthermore F_(Q3)(w)>=sum_i w_i^4 for every w>=0. Consequently every finite one-root bouquet of such cubes satisfies

\[
 \boxed{\delta_H\le A_H\le2\delta_H-
      \frac{\sum_{i\in V(H)}w_i^4}{v_H^2}<2\delta_H.} \tag{15}
\]

All source weights on nonroot vertices of ALL attached blocks are allowed. The root source is counted only once. This is an exterior-stable extension of the pending isolated-cube certificate within this one-vertex geometry, not a certificate for the actual cubic-lattice exterior.

For reproducibility, the complete finite calculation is described here. Let z_S(t) be the even-subgraph polynomial of the induced set S and h_S(w,t)=sum_(i,j in S) w_iw_j z_(ij,S)(t), with repeated i=j included. If e(S) is the number of induced edges, the empty current square and source variance are W(S)=z_S^2/(1-t^2)^e(S), v(S)=h_S/z_S. Connected source-current weights B_w(S), obtained by decomposing their complete marked component, obey

\[
 W(S)v(S)=\sum_{\varnothing\ne T\subseteq S}B_w(T)W(S\setminus T).
\]

Define b_S=(1-t^2)^e(S) B_w(S). Then b_S=z_Sh_S minus the sum over proper T of b_T z_(S\T)^2 (1-t^2)^(e(S)-e(T)-e(S\T)). Define c_S=b_S z_(V\S)^2 (1-t^2)^(e(V)-e(S)-e(V\S)). Thus mu_w(S)=c_S/z_V^2. If h_4=sum_(i,j,k,l) w_iw_jw_kw_l z_(ijkl,V), direct spin moments and the disjoint-cluster sum give

\[
 P(t,w):=z_V^4 F(w)=2h_V^2 z_V^2-h_4z_V^3+
                        \sum_{S\cap T=\varnothing}c_Sc_T. \tag{16}
\]

The checker enumerates each high-temperature edge parity, performs this integer polynomial recurrence, and sums ALL source coefficient tensors. No integer-current multiplicity cutoff is introduced. For the cube z_V=1+6t^4+16t^6+9t^8. There are 330 quartic source monomials, in 19 orbits of the 48 explicit cube automorphisms. Their degrees are at most 48. After x=t/(1-t), the coefficients of (1+x)^48 P(x/(1+x),w) in every representative source monomial are nonnegative: 19 arrays of 49 integers, or 931 integers. The diagonal coefficient is exactly z_V^4. These reconstruct the prior isolated-cube result rather than crediting it as new.

For the NEW rooted certificate fix r=0 and w_0=0. Let m_num=sum_(i=1)^7 w_i z_(0i,V), so m=m_num/z_V. Extract f_(1,num) and f_(2,num) from the coefficients with exactly one and two occurrences of root 0 in P. They satisfy f_i=f_(i,num)/z_V^4. Set

\[
 U_{num}=f_{1,num}-m_{num}^3 z_V,\qquad
 A_{num}=f_{2,num}-3m_{num}^2 z_V^2,\qquad
 V_{num}=4m_{num}U_{num}z_V^3-A_{num}^2.               \tag{17}
\]

These clear (12) with denominators z_V^4 and z_V^8, both strictly positive. U_num has 84 cubic monomials on seven source variables and degree at most 48 in t. V_num has 210 quartic monomials and degree at most 96. The six coordinate permutations fixing root 0 give respectively 23 and 51 source orbits. The checker verifies ALL orbit members and every integer coefficient of

\[
 (1+x)^{48}U_{num}(x/(1+x),w),\qquad
 (1+x)^{96}V_{num}(x/(1+x),w).
\]

All 23*49+51*97=6074 integers are nonnegative. Together with the 931 old cube integers, this is a 7005-integer certificate. The optional --certificate argument writes every raw polynomial, orbit and transformed integer array. The checker reconstructs these arrays from (16), rather than accepting a stored pass flag or testing a grid of temperatures. (12)--(14) complete the proof of (15).

The middle coefficient f_2-3m^2 is negative for a source only at the opposite vertex 7 and t=1/10. Thus this is NOT coefficientwise positivity of the root-load polynomial; the Gram discriminant in (12) genuinely matters. Symmetry transports the root-0 theorem to every root of an individual cube.

## 5. Scope, unsuccessful stronger route, and verification

Equation (8) is an all-graph theorem for a ONE-vertex separator, regardless of internal loops. Equation (15) treats unboundedly many source-bearing cubes, but only at one common separator. Cubes sharing an edge or face, and any connected box of the ordinary cubic lattice without this articulation structure, are outside the proof. The family may have large root degree. There is no source-scale-uniform physical connection estimate and no inference about the critical exponent, pure-power amplitude, full limit uniqueness, or special conformal covariance.

A potentially useful stronger local inequality is F_H(w)>=sum_i w_i(Gw)_i^3. The exact gluing rule would make this inequality compatible with general one-vertex block decompositions. An attempted coefficient/SOS construction for that stronger cube assertion was not completed in this batch. No claim of that assertion, no inference from numerical nonviolations, and no general tree-of-cubes theorem is registered. The proved root margin is deliberately narrower.

The checker independently evaluates source moments and complete cluster measures from rational spin sums on small glued graphs, including looped blocks, a hidden vertex, repeated root weights and three-block associativity. Five-state edge-current enumeration independently sums all multiplicities on the smaller gluings. Independent source profiles at two cube temperatures are compared to (17); the symbolic certificate, not those samples, supplies the full parameter range. Every check is exact integer/rational arithmetic. General gluing and bouquet theorems use the written argument; the cube part is computer-assisted and has not been independently agent-reviewed or proof-assistant verified.

Further progress on the original problem needs a multiple-terminal separator/current comparison or an independent native two-current meeting estimate. Repeating single-root decorations or enlarging isolated-box tests does not meet that exit condition. The source warning concerning CJN coupling monotonicity remains unchanged; none of this proof uses it.
