# Exact two-terminal elimination for the original current Gram and moving observation tensor

Ising 3.3.9, 2026-10-12 UTC. Mathematical author of this manuscript: /root/repeated_sector_bounds. Candidate identity: TCP-author-v1. At its author freeze this is a complete author candidate with no independent review. Root requested continued work on the original joint actual Gram or moving tensor, supplied no proof steps for the results here, and has not read this manuscript during its formation. Source checking and the author's own verification are not an independent review.

The two-terminal spin marginal and positive linear-source projection are **prior results**: the general finite graph version is already proved in Ising 3.3.6, batch13-two-terminal-source.md (called TS below), TP1–TP7 and TP11–TP13. Ising 3.3.5, cactus-source-reduction.md (CA), already organizes positive source projection, the unchanged observation rates, and original-variance transfer to a tree budget. These facts are reproduced with precise conventions because they are needed here; their principle is not a new result of this manuscript.

The additional result is an exact finite pushforward of the original complete sourced-plus-vacuum root component law through this elimination. Connected deletion commutes with elimination. A coefficient-identification argument then proves equality of the full pushed current law, not only of its one-point occupation. Consequently the original initial Gram probability, both deleted-output densities, and the complete moving fourth tensor commute with the same map. The reduced graph can be arbitrary. When that graph is a forest, the previously proved GL forest likelihood domination and TP actual tensor theorem pay the original Gram mass and moving tensor with their original constants. The physical graph may contain arbitrarily many complicated cyclic two-terminal pieces.

This is a finite class theorem. It does not pay the general original graph, a strictly positive observation rate at every vertex of a cyclic graph, or an infinite critical-lattice passage. No physical-current overlap identity is asserted after hidden vertices are discarded. The original all-real-Schwartz non-Gaussian conformal scaling-limit conjunction remains OPEN.

## 1. The original model and the geometric hypothesis

Let \(\Lambda=(V,E)\) be a finite loopless graph with finite pair couplings \(J_e\ge0\), free boundary, and zero initial field. Multiple edges can be combined by summing their couplings. In discussing connected components of the graph, erase zero-coupling edges; they have identically zero current and their erasure changes no law. Write
\[
 X_a=\sum_{x\in V}a_x\sigma_x,\qquad
 w_x\ge0,\qquad
 G^\Lambda_{xy}=E_{\Lambda,0}\sigma_x\sigma_y,\qquad
 F^\Lambda=G^\Lambda w,\qquad V_w=E_{\Lambda,0}X_w^2.
\]
The full original source includes the vertices which will be eliminated. Fix finite nonnegative observation rates and a retained set:
\[
 I=\{i:q_i>0\}\subseteq H\subseteq V,\qquad
 q_iF_i^\Lambda\le w_i,\qquad
 A=\big(\sqrt{q_iq_j}\,G^\Lambda_{ij}\big)_{i,j\in I}.
 \tag{TCP1}
\]
The usual original spectral condition \(\|A\|_{\mathrm{op}}\le1\), when required, will be retained exactly. The elimination identities do not require it; the old forest tensor theorem requires adaptation in TCP1 but no extra spectral or small-time hypothesis. In particular, adaptation is not silently used to cap a source-free observed component.

The geometric hypothesis is that every connected component \(B\) of \(V\setminus H\) has a terminal set
\[
 \partial_H B=\{a\in H:J_{ax}>0\text{ for some }x\in B\}
\]
of size at most two. Components and their interiors may contain arbitrary cycles and branching. The original model already has rate zero on \(V\setminus H\). No existing positive rate is set to zero as part of the theorem. Retaining additional zero-rate vertices in \(H\) is allowed.

For \(H=\varnothing\), the observation tensor is identically zero and no normalized Gram measure is formed. Below take \(H\ne\varnothing\). Disconnected graphs and detached hidden components are allowed.

## 2. The prior spin and positive source projection

For a two-terminal component \(B\), with distinct terminals \(a,b\), let \(\Lambda_B\) have vertices \(B\cup\{a,b\}\) and all the original edges within \(B\) or between \(B\) and its terminals. It excludes any original edge \(ab\) lying wholly in \(H\). Set
\[
 g_B=E_{\Lambda_B,0}\sigma_a\sigma_b,\qquad
 j_B=\operatorname{arctanh}g_B,\qquad
 0\le g_B<1.
\]
Finite couplings give full spin support and hence \(g_B<1\). Spin flip implies that summing the \(B\)-spins gives a positive multiple of \(\exp(j_B\sigma_a\sigma_b)\). A one-terminal or detached component gives a constant, independent of its surviving terminal spin. Thus the retained zero-field law is exactly the free Ising law \(\mu_{\widehat\Lambda}\) on \(H\) with
\[
 \widehat J_{ab}=J_{ab}
       +\sum_{B:\partial_H B=\{a,b\}}j_B .
 \tag{TCP2}
\]
Missing original \(H\)-edges have coupling zero; contributions on the same terminal pair are combined. This is the old TS two-terminal marginal result. In general \(\widehat\Lambda\) is not a forest.

For completeness, the old positive source formula is explicit. If \(x\in B\) has terminals \(a,b\), write
\[
 r_{xa}=E_{\Lambda_B,0}\sigma_x\sigma_a,\qquad
 r_{xb}=E_{\Lambda_B,0}\sigma_x\sigma_b,
\]
\[
 E[\sigma_x\mid\sigma_H]
   =\alpha_x\sigma_a+\beta_x\sigma_b,\qquad
 \alpha_x=\frac{r_{xa}-g_Br_{xb}}{1-g_B^2},\quad
 \beta_x=\frac{r_{xb}-g_Br_{xa}}{1-g_B^2}.
 \tag{TCP3}
\]
Binary terminal spins and spin flip give the linear representation. Conditional on the terminal values, the hidden law does not depend on any exterior edges or fields supported in \(H\). The two-point equations for its coefficients give TCP3. The zero-field GKS inequality applied to \(\sigma_x\sigma_b\) and \(\sigma_a\sigma_b\), with their repeated \(\sigma_b\) factor cancelled, gives \(r_{xa}\ge r_{xb}g_B\); the other inequality is symmetric. Therefore \(\alpha_x,\beta_x\ge0\). Their sum is \(E[\sigma_x\mid\sigma_a=\sigma_b=+1]\le1\). With one terminal the coefficient is its nonnegative correlation with \(x\), at most one. With no terminal the conditional mean is zero.

Let \(P:\mathbb R^V\to\mathbb R^H\) have the identity columns on \(H\), the two coefficients in TCP3 on a two-terminal hidden column, the analogous single coefficient on a one-terminal column, and zero on a detached column. Every column is nonnegative and has sum at most one. Put \(W=Pw\). For every real deterministic \(a\), every real field \(h\) supported on \(H\), and every retained-spin function \(f\),
\[
 \begin{split}
 E_{\Lambda,h}[X_a f(\sigma_H)]
   &=E_{\widehat\Lambda,h}[X_{Pa}f(\sigma_H)],\\
 0\le a\le w&\ \Longrightarrow\ 0\le Pa\le W,\qquad W_i\ge w_i\quad(i\in H),\\
 \widehat F_i:=
 E_{\widehat\Lambda,0}[X_W\sigma_i]
   &=F_i^\Lambda\quad(i\in H),\qquad
 q_i\widehat F_i\le w_i\le W_i .
 \end{split}
 \tag{TCP4}
\]
The full prior on \(\sigma_H\) is the same at all these fields. Hence every cumulant with **one** source slot \(X_a\) and any number of retained spin slots equals the corresponding cumulant with \(X_{Pa}\) in the effective graph, including repeated labels. The covariance statement follows either directly or by differentiating in retained fields. The rates on \(H\) stay equal to their original values.

This projection preserves neither two source slots nor the full source variance in general:
\[
 E_{\widehat\Lambda,0}X_W^2
 =E_{\Lambda,0}\big(E[X_w\mid\sigma_H]\big)^2\le V_w.
\]
We will not replace \(V_w\) by this smaller variance. These source and normalization distinctions are already present in TS and CA.

## 3. The original complete-current law, including raw zero cases

Use the normalized zero-field partition
\[
 Z_U(0)=2^{-|U|}\sum_{\sigma_U}
          \exp\!\left(\sum_{e\subset U}J_e\sigma_e\right),
 \qquad
 \zeta_U(h)=E_{U,0}\exp\!\left(\sum_{i\in U}h_i\sigma_i\right).
\]
An induced graph is meant whenever vertices are removed.

For \(k\in H\), \(x\in C\), and \(k\in C\subseteq V\), let \(W^\Lambda_{xk}(C)\) sum the weights of two integer currents on the induced graph \(C\). Their boundaries are \(\{x\}\triangle\{k\}\) and \(\varnothing\); their complete positive-support union has the connected root component equal to all of \(C\). The weight of a current is \(\prod_e J_e^{n_e}/n_e!\). Singleton components are allowed. For \(x=k\), the parity sources cancel but the marked root is retained. Positive even currents are kept. No replacement by a single current, an FK cluster, or only a selected connecting path is made.

For a real source \(a\), define the finite signed raw component measure
\[
 \eta^\Lambda_{k,a}(C)=
    \left(\sum_{x\in C}a_xW^\Lambda_{xk}(C)\right)
    \left[\frac{Z_{V\setminus C}(0)}{Z_V(0)}\right]^2.
 \tag{TCP5}
\]
It is supported on connected \(C\) containing \(k\). For \(a\ge0\) it is nonnegative. The old finite RP covariance identity, extended from nonnegative sources by linearity, is
\[
 \sum_C\eta^\Lambda_{k,a}(C)=F^\Lambda_{k,a}:=
        E_{\Lambda,0}X_a\sigma_k,\qquad
 \operatorname{Cov}_{\Lambda,h}(X_a,\sigma_k)
    =\sum_C\eta^\Lambda_{k,a}(C)
       \left[\frac{\zeta_{\Lambda\setminus C}(h)}
                  {\zeta_\Lambda(h)}\right]^2
 \quad(h\in\mathbb R^V).
 \tag{TCP6}
\]
This is an all-real-field finite partition identity. It does not assign a current probability to signed magnetic weights.

For the positive original source, if \(F_k^\Lambda>0\), set
\[
 Q^\Lambda_k(C)=\eta^\Lambda_{k,w}(C)/F_k^\Lambda.
\]
This is precisely the original sourced-plus-vacuum complete root-component probability of RP and OGM. If \(F_k^\Lambda=0\), the raw nonnegative measure is zero. No normalized \(Q_k^\Lambda\) is then defined. The effective graph has the same constructions, with source \(Pa\) or \(W\).

## 4. Connected deletion commutes with elimination

**Lemma.** If \(C\subseteq V\) is connected and \(S=C\cap H\ne\varnothing\), then the zero-field marginal of the induced complement \(\Lambda\setminus C\) on \(H\setminus S\) is exactly the free Ising law of the induced complement \(\widehat\Lambda\setminus S\). Consequently, for every real \(h\) supported in \(H\),
\[
 \zeta_{\Lambda\setminus C}(h)
   =\zeta_{\widehat\Lambda\setminus S}(h),\qquad
 \zeta_\Lambda(h)=\zeta_{\widehat\Lambda}(h).
 \tag{TCP7}
\]

**Proof.** If \(C\) meets the interior of a hidden component \(B\), a path inside \(C\) from that interior vertex to \(S\) must first leave \(B\) through a terminal of \(B\). Thus at least one terminal belongs to \(S\). In particular, if every terminal of \(B\) survives, then \(B\cap C=\varnothing\). A two-terminal component with both terminals surviving therefore remains intact and contributes its original effective edge \(j_B\).

If at least one terminal is deleted, every remaining part of \(B\setminus C\) has at most one surviving terminal. Summing that part has no dependence on this one spin: simultaneous spin flip of the part and terminal exchanges the two terminal values, and no field acts on the hidden part. Detached remaining pieces are also constants. The same argument applies to originally one-terminal components. Original edges between surviving \(H\)-vertices remain unchanged. Hence precisely the couplings in TCP2 whose two ends survive remain, with no extra field or interaction. All scalar factors cancel in the normalized marginal and in \(\zeta\). This proves the lemma.

The lemma is about a full induced complement, including every remaining hidden spin. It does not assume that \(C\) contains all of an interior piece it touches. Connectedness and a retained root are essential to the proof. An arbitrary set lying strictly inside a two-terminal piece could change its effective edge while deleting no retained vertex; it is not covered.

A supported current \(C\) containing \(k\in H\) satisfies the hypotheses. Its trace \(S\) is connected in the positive-edge effective graph: a positive physical path between retained vertices splits into original retained edges and traversals through hidden pieces; a traversed two-terminal piece has strictly positive transmission and hence a positive effective edge. This also follows from the measure identity proved next.

## 5. Identification of the entire pushed current measure

We first record the elementary coefficient fact used to extract more than an occupation identity.

**Coefficient lemma.** On a fixed finite retained graph, the functions
\[
 \left\{\,\zeta_{\widehat\Lambda[D]}(h_D)^2:
                      D\subseteq H\setminus\{k\}\,\right\}
 \quad\text{are linearly independent over }\mathbb R.
 \tag{TCP8}
\]
To prove this, each function is a finite exponential polynomial with exponents \(-2,0,2\) at its coordinates, and exponent zero outside \(D\). The coefficient of
\(\exp(2\sum_{i\in D}h_i)\) in the \(D\)-function is the strictly positive square of the probability of its all-plus configuration. In a nonzero linear combination choose a set \(D\) maximal by inclusion among those with nonzero coefficient. A term contributing this monomial must contain all of \(D\), so no other set with nonzero coefficient contributes. Linear independence of distinct finite exponentials forces that coefficient to be zero, a contradiction. The empty-set function is one and the same argument includes it. This only uses finite full spin support.

Let \(\pi(C)=C\cap H\). By TCP4 the covariance on the left of TCP6 is the same as the effective covariance with source \(Pa\). By TCP7, every supported original component on the right has the same normalized exterior partition as its trace. Multiply the two covariance expansions by the common \(\zeta_{\widehat\Lambda}(h)^2\). For all real fields on \(H\),
\[
 \sum_{S\ni k}
 \left[\sum_{C:\pi(C)=S}\eta^\Lambda_{k,a}(C)
                 -\eta^{\widehat\Lambda}_{k,Pa}(S)\right]
       \zeta_{\widehat\Lambda\setminus S}(h)^2=0.
\]
Pad the sums by zero for unsupported sets. Apply TCP8 to \(D=H\setminus S\). We obtain the exact finite raw-measure identity
\[
 \boxed{\qquad
       \pi_*\eta^\Lambda_{k,a}
          =\eta^{\widehat\Lambda}_{k,Pa}
       \quad(k\in H,\ a\in\mathbb R^V).
       \qquad}
 \tag{TCP9}
\]
All fields at zero-rate retained sites in this coefficient proof are auxiliary variables for a finite identity. They do not introduce any actual observation.

For the positive source, TCP4 and TCP9 give
\[
 \boxed{\qquad
   \pi_*Q^\Lambda_k=Q^{\widehat\Lambda}_k
       \quad(F_k^\Lambda=\widehat F_k>0),
   \qquad}
 \tag{TCP10}
\]
where the effective law has source \(W=Pw\), the unchanged root \(k\), and its own original complete sourced-plus-vacuum currents. This is equality of probabilities on the retained complete vertex sets. We do not claim an edgewise coupling of the original and effective integer currents, or equality of the hidden parts of their components. For \(F_k=0\), TCP9 gives equality of the zero raw positive measures without division.

## 6. Exact Gram and moving-matrix transport

For actual observations use only \(I\), set \(s_i=\sqrt{q_i}\sigma_i\), and write \(h_i=\sqrt{q_i}z_i\) there, with zero field on \(H\setminus I\). On every complement extend retained observed means and covariance matrices by zero on deleted coordinates. Put
\[
 \begin{split}
 R_C(z)&=\zeta_{\Lambda\setminus C}(h)/\zeta_\Lambda(h),\\
 d_C(z)&=E_{\Lambda,h}s-\widetilde E_{\Lambda\setminus C,h}s,\\
 \Delta_C(z)&=\operatorname{Cov}_{\Lambda,h}(s)
             -\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,h}(s),\\
 B_C&=\Delta_C(0),\qquad
 \mathscr H_C(z)=\Delta_C(z)-2d_C(z)d_C(z)^{\mathsf T},\qquad
 M_C=\sum_{i\in C\cap I}q_i .
 \end{split}
\]
For \(S=\pi(C)\), TCP4 and TCP7 imply, individually for each supported original \(C\),
\[
 (R_C,d_C,\Delta_C,B_C,\mathscr H_C,M_C)
  =(R^{\widehat\Lambda}_S,d^{\widehat\Lambda}_S,
    \Delta^{\widehat\Lambda}_S,B^{\widehat\Lambda}_S,
    \mathscr H^{\widehat\Lambda}_S,M_S).
 \tag{TCP11}
\]
This includes all mixed and repeated observed labels. Zero-field ferromagnetic domain comparison gives that \(B_C\) is entrywise nonnegative, and its diagonal is \(q_i\mathbf1_{\{i\in C\}}\). No positive-semidefinite order for \(B_C\) or \(\Delta_C\) is asserted.

Let an active root mean \(k\in I\) with \(f_k=\sqrt{q_k}F_k^\Lambda>0\). Define the original ordered tensor and Gram law by
\[
 \begin{split}
 a_{kij}&=-\kappa_{4,0}(X_w,s_k,s_i,s_j)
               =2f_k E_{Q^\Lambda_k}(B_C)_{ij},\\
 T_0&=\sum_{k,i,j\in I}a_{kij}^2,\qquad
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\\
 \Pi^\Lambda_0(k,C,D)
   &=\frac{4f_k^2}{T_0}
        Q^\Lambda_k(C)Q^\Lambda_k(D)g_k(C,D).
 \end{split}
\]
If there is an active root, \(a_{kkk}=2f_kq_k>0\), so \(T_0>0\), and on its supported pairs \(g_k(C,D)\ge q_k^2>0\). Expanding the square of the component average proves that \(\Pi^\Lambda_0\) is a probability. Roots with \(F_k=0\) have zero raw source response. If no active root exists, the whole observed source tensor is zero; we make no \(T_0\)- or \(F_k\)-division.

The prior on observed spins, the effective \(F_k\), and the two factors in the original independent pair \(Q_k\otimes Q_k\) all commute with the trace. TCP10–TCP11 therefore give
\[
 \boxed{\quad
 A^\Lambda=A^{\widehat\Lambda},\qquad
 f^\Lambda=f^{\widehat\Lambda},\qquad
 T^\Lambda_0=T^{\widehat\Lambda}_0,\qquad
 (k,C,D)\mapsto(k,\pi(C),\pi(D)):\ 
       \Pi^\Lambda_0\longmapsto\Pi^{\widehat\Lambda}_0 .
 \quad}
 \tag{TCP12}
\]
There is no Jensen step and no new normalization. In particular a spectral hypothesis on \(A\) is preserved exactly.

Differentiating TCP6 twice in weighted observed fields gives the old RP moving formula
\[
 \begin{split}
 -\kappa_{4,h}(X_w,s_k,s_i,s_j)
    &=2f_kE_{Q^\Lambda_k}
             [R_C(z)^2(\mathscr H_C(z))_{ij}],\\
 \frac{\mathcal T_q^\Lambda(h;w)}{T_0}
    &=E_{\Pi^\Lambda_0}\!\left[
       R_C^2R_D^2
       \frac{\langle\mathscr H_C,\mathscr H_D\rangle_{\rm HS}}
            {g_k(C,D)}\right],\\
 \mathcal T_q^\Lambda(h;a)
    &:=\sum_{k,i,j\in I}
       |\kappa_{4,h}(X_a,s_k,s_i,s_j)|^2 .
 \end{split}
 \tag{TCP13}
\]
Indeed \(\partial_i\log R_C=-(d_C)_i\) and
\(\partial_j(d_C)_i=(\Delta_C)_{ij}\), so the second derivative of \(R_C^2\) is \(-2R_C^2\mathscr H_C\). The moving contraction in TCP13 can have either sign for an individual pair; it is not replaced by a positive static matrix or by an absolute value. TCP11–TCP12 transport its exact complete sum.

## 7. One actual output, with both exterior laws retained

Use the actual Brownian endpoint
\[
 z=O_t=t s+B_t^{\rm raw},\qquad
 p_t(z)=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_\Lambda(h),\qquad
 q_\Sigma=\sum_{i\in I}q_i,\qquad t>0,
\]
where \(\varphi_t\) is the centered Gaussian density of covariance \(tI\). In physical fields this is
\(h_i=tq_i\sigma_i+\sqrt{tq_i}Z_i\). The original joint spin law on \(I\) equals the effective one. One may couple the retained spins and every Gaussian noise coordinate identically; this is the same full observation path as well as the same fixed-time output.

For a deletion \(C\), keep noise on every observed coordinate, including the deleted ones. Its full-space deleted-signal density is
\[
 p^0_{C,t}(z)=\varphi_t(z)
       e^{-t(q_\Sigma-M_C)/2}\zeta_{\Lambda\setminus C}(h).
\]
TCP7 and TCP11 give \(p_t^\Lambda=p_t^{\widehat\Lambda}\) and
\(p^0_{C,t}=p^0_{\pi(C),t}^{\widehat\Lambda}\). In particular the exact original pair density is preserved:
\[
 p_tR_C^2R_D^2
  =e^{-t(M_C+M_D)}
       \frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
 \tag{TCP14}
\]
Both exterior factors, the inverse third power, and the mass with overlap counted twice remain present. The two factors see one common actual output. There is no independent sign field, separate output, replaced amplitude law, or unnormalized integral in this statement.

For a finite model all these integrals exist at every finite \(t\): \(\zeta_\Lambda(h)\ge1\) by zero-field spin flip and Jensen, and finite spin sums have exponential-linear envelopes integrable against a Gaussian. At \(t=0\) the identities have their direct value \(R_C=1\).

Thus, with the unchanged original Gram probability,
\[
 \boxed{\quad
 \mathcal L^\Lambda(t):=
 E_{\Pi^\Lambda_0}E_{P_t^\Lambda}[R_C^2R_D^2]
       =\mathcal L^{\widehat\Lambda}(t),\qquad
 E_{P_t^\Lambda}\mathcal T_q^\Lambda(h;w)
       =E_{P_t^{\widehat\Lambda}}
                         \mathcal T_q^{\widehat\Lambda}(h;W).
 \quad}
 \tag{TCP15}
\]
The first equality concerns the original initial-matrix Gram mass. The second concerns the actual full moving tensor. They are distinct quantities and are both transported exactly.

## 8. Deterministic subordinate sources and the original variance

For any deterministic \(0\le a\le w\), define on positive raw original components
\[
 \theta_{k,a}(C)=
    \eta^\Lambda_{k,a}(C)/\eta^\Lambda_{k,w}(C)\in[0,1],
\]
and set it to zero on zero-mass components. With
\(\widehat\theta_{k,Pa}(S)=
\eta^{\widehat\Lambda}_{k,Pa}(S)/
\eta^{\widehat\Lambda}_{k,W}(S)\)
on its positive support, TCP9 gives
\[
 E_{Q^\Lambda_k}[\theta_{k,a}(C)\mid\pi(C)=S]
       =\widehat\theta_{k,Pa}(S),\qquad
 \mathcal T_q^\Lambda(h;a)
       =\mathcal T_q^{\widehat\Lambda}(h;Pa).
 \tag{TCP16}
\]
The first is a conditional-mean identity, not an assertion that the individual hidden-dependent \(\theta\)'s agree. The second also follows directly from TCP4. In the original version of TCP13 for \(a\), insert \(\theta_{k,a}(C)\theta_{k,a}(D)\) in the pair integrand, retaining \(f_k\), \(T_0\), and \(\Pi^\Lambda_0\) of \(w\). Conditional on their traces, the two original \(Q_k\) components remain independent; their Gram factor depends only on these traces. The conditional means in TCP16 therefore transport that complete expression to the effective one. This records explicitly the original measure for moving subordinate observables.

The source \(a\) changes neither the prior nor the observations. A deterministic source family depending on time is covered pointwise. A source chosen as a function of the observed output is not included in this argument.

When \(V_w>0\), every normalized quantity below uses the **original** \(6V_w\) on both sides. No effective variance is substituted. Extra variance from hidden or detached spins therefore causes no missing denominator factor.

## 9. Forest payment using the prior GL and TP theorems

Suppose now that the positive-edge effective graph \(\widehat\Lambda\) is a forest. The previously proved GL18 gives, on a finite tree, the following unnormalized increasing-mark domination for the original source-weighted root law:
\[
 E_{Q^{\widehat\Lambda}_k}
       [R_S(h)^2\Psi(S)]
       \le E_{Q^{\widehat\Lambda}_k}\Psi(S)
 \quad
 \text{for every nonnegative increasing component mark }\Psi,
 \quad h\in\mathbb R^H .
 \tag{TCP17}
\]
This is an old theorem, not a new stochastic domination claim for a cyclic physical graph. Its proof uses the original forced source path, independent off-path two-vacuum bonds of probability \(\tanh^2 J_e\), and a finite tree recursion whose tilted opening probability decreases; the total root covariance mass is at most one. It does not require a general high-order cumulant monotonicity theorem. Forests are included by connecting components with zero-coupling edges; these edges never carry positive current and change no spin or current law.

The initial Gram factor is separately increasing in \(S,T\), since induced zero-field domain comparison makes \(B_S\) entrywise increasing. Applying TCP17 to one component and then the other proves the old GL19 pointwise bound. TCP12 and TCP15 now give its original-graph application:
\[
 \boxed{\qquad
 E_{\Pi^\Lambda_0}[R_C(h)^2R_D(h)^2]\le1
       \quad(h\text{ supported in }I),\qquad
       \mathcal L^\Lambda(t)\le1\quad(t\ge0).
       \qquad}
 \tag{TCP18}
\]
The pointwise inequality is valid before actual integration. It keeps the original \(\Pi^\Lambda_0\), including the square of its original current average. It does not give a uniform bound for an individual component pair.

For the full moving tensor, use the old TP5 theorem on the effective forest. Its only rate/source condition is
\(q_i\widehat F_i(W)\le W_i\), already checked in TCP4. For any deterministic \(0\le a\le w\), the source \(Pa\) is subordinate to \(W\). The original/effective prior and observed output coincide, and \(T_0\) is identical. Therefore
\[
 \boxed{\qquad
 E_{P_t^\Lambda}\mathcal T_q^\Lambda(h;a)
       \le(1+6\sqrt t)^2\,T_0
       \quad(0\le a\le w,\ t\ge0).
       \qquad}
 \tag{TCP19}
\]
The constant and all-time range are those of prior TP5. This is a transfer to the present class of physical graphs, not a new proof or improvement of the tree constant. All ordered triples, including repeated physical labels, remain in the sum.

Set
\[
 J_3^\Lambda(w,q)=\frac{T_0}{6V_w},\qquad
 \mathcal Q_4^\Lambda(a;t\mid w,q)
   =\frac{E_{P_t^\Lambda}\mathcal T_q^\Lambda(h;a)}{6V_w}.
\]
When \(V_w>0\), TCP19 reads
\[
 \mathcal Q_4^\Lambda(a;t\mid w,q)
       \le(1+6\sqrt t)^2J_3^\Lambda(w,q).
 \tag{TCP20}
\]
In particular, for any deterministic measurable family \(a(T,u)\in[0,w]\), \(0\le u\le T\), finite \(T>0\),
\[
 \frac3{T^3}\int_0^T u^2\,
       \mathcal Q_4^\Lambda(a(T,u);u\mid w,q)\,du
 \le\left(1+\frac{72}{7}\sqrt T+27T\right)J_3^\Lambda(w,q).
 \tag{TCP21}
\]
The coefficients are the direct integrals of \(1+12\sqrt u+36u\). This is an integrated actual moving-tensor statement. No further source-response, entropy, or critical-lattice conversion is asserted.

If \(V_w=0\), finite full spin support and \(w\ge0\) force \(w=0\), so the raw source tensor vanishes. If \(V_w>0\) but no active root exists, all the tensors in TCP19–TCP21 are zero. These are raw-zero cases, not normalized Gram probabilities with a zero denominator.

## 10. Arbitrary hidden graphs with at most two actual observed sites

If \(1\le |I|\le2\), take \(H=I\). Every hidden component automatically has at most two terminals, regardless of the complexity of the original physical graph. The effective graph has at most two vertices and is a forest. Therefore TCP18–TCP21 apply to every such original finite adapted model, with the original full source. This is a restriction on the originally specified observation support, not a permission to discard other actual coordinates.

For a direct two-spin calibration, let \(H=\{1,2\}\) and \(g=G^\Lambda_{12}\in[0,1)\). The effective coefficients satisfy
\[
 W_1=\frac{F_1^\Lambda-gF_2^\Lambda}{1-g^2},\qquad
 W_2=\frac{F_2^\Lambda-gF_1^\Lambda}{1-g^2},\qquad W_i\ge w_i.
\]
For a root \(1\) with \(F_1>0\), the effective current trace can be \(\{1\}\) or \(\{1,2\}\), and its exact latter probability is
\[
 p=Q^{\widehat\Lambda}_1(2\in S)
   =\frac{gF_2}{F_1}
   =\frac{W_1g^2+W_2g}{W_1+gW_2}\in[g^2,1].
 \tag{TCP22}
\]
Indeed an endpoint at \(1\) leaves two vacuum currents, whose edge union is occupied with probability \(g^2\); an endpoint at \(2\) forces the edge. The endpoint mixture has weights \(W_1/F_1\) and \(W_2g/F_1\). This also covers \(g=0\) without division by \(g\).

Here
\[
 \zeta_g(h)=\cosh h_1\cosh h_2+g\sinh h_1\sinh h_2,
\]
and the two deletion ratios are \(\cosh h_2/\zeta_g\) and \(1/\zeta_g\). Thus
\[
 E_{Q_1^{\widehat\Lambda}}R_S^2
   =\frac{1+(1-p)\sinh^2h_2}{\zeta_g(h)^2}\le1,\qquad
 \frac{p}{\zeta_g(h)^2}\le p.
 \tag{TCP23}
\]
The first uses
\(\min_{h_1}\zeta_g(h)^2=1+(1-g^2)\sinh^2h_2\)
and \(p\ge g^2\); the second uses \(\zeta_g\ge1\). These are exactly the total-mass and increasing-event inequalities needed on the two possible trace sets. They are a check of the current conventions and an elementary instance of old GL domination, not a substitute law.

## 11. A cyclic physical family whose off-diagonal fee diverges

Here is a size-uniform application outside physical forests. Fix any finite \(J>0\). For \(m\ge1\), form a chain of \(m\) copies of \(K_4\). The \(j\)-th copy has vertices
\(\{a_{j-1},a_j,b_j,c_j\}\), all six edges of coupling \(J\); distinct copies meet only at the indicated shared \(a_j\). Put
\[
 w_x=1\quad(x\in V),\qquad
 H=I=\{a_0,\ldots,a_m\},\qquad
 \lambda_m=\max_{x\in V}F_x^\Lambda,\qquad
 q_{a_i}=1/\lambda_m,\quad q_{b_j}=q_{c_j}=0.
\]
This is the originally specified full positive source and partially observed channel. The normalization \(\lambda_m\) is taken on the original graph and is not recomputed after elimination.

Let \(g\in(0,1)\) be the pair correlation in one isolated, uniform \(K_4\). Articulation factorization leaves its four-spin marginal unchanged when other blocks are attached at single vertices. Eliminating \(b_j,c_j\) yields an effective chain with edge correlation \(g\), and
\[
 G^\Lambda(a_i,a_\ell)=g^{|i-\ell|},\qquad
 E[\sigma_{b_j}\mid\sigma_H]
 =E[\sigma_{c_j}\mid\sigma_H]
 =\frac{g}{1+g}(\sigma_{a_{j-1}}+\sigma_{a_j}).
 \tag{TCP24}
\]
The latter follows from the four-spin permutation symmetry and the two-terminal coefficient equations. The auxiliary branch excludes the original \(a_{j-1}a_j\) edge, as in Section 2; its contribution plus that original edge gives the stated total effective correlation \(g\). Thus there is no double counting of that edge. The hidden component \(\{b_j,c_j\}\) has exactly two terminals. The physical graph has a multiply cyclic \(K_4\) block at every step and is not a cactus.

The original susceptibilities are uniformly bounded. At \(a_i\), the sum to retained vertices is at most \(1+2g/(1-g)\), and the sum to hidden vertices, two in each block in both directions, is at most \(4g/(1-g)\). At \(b_j\) or \(c_j\), its own spin and its hidden partner contribute \(1+g\); retained vertices contribute at most \(2g/(1-g)\); hidden vertices in other blocks contribute at most \(4g^2/(1-g)\). These estimates follow by multiplying correlations through the intervening articulation vertices; the distance-one interblock hidden correlation is \(g^2\). Consequently
\[
 1\le\lambda_m\le
 \max\!\left\{\frac{1+5g}{1-g},
              \frac{1+2g+3g^2}{1-g}\right\}
       =\frac{1+5g}{1-g}.
 \tag{TCP25}
\]
The adaptation \(q_xF_x^\Lambda\le w_x\) holds at every physical vertex. On the observed coordinates,
\(\sum_{\ell}A_{i\ell}=\lambda_m^{-1}\sum_{\ell}G(a_i,a_\ell)\le1\);
the symmetric nonnegative matrix therefore has \(\|A\|_{\rm op}\le1\). The original spectral assumption is paid without treating \(q\) as a probability vector.

For the OGM off-diagonal fee, retain only the ordered adjacent retained pairs:
\[
 \mathcal S_m=\sum_{\substack{i,\ell\in I\\i\ne\ell}}
                   q_iq_\ell (G^\Lambda_{i\ell})^2
    \ge\frac{2mg^2}{\lambda_m^2}
    \ge\frac{2mg^2(1-g)^2}{(1+5g)^2}
       \longrightarrow\infty.
 \tag{TCP26}
\]
Nevertheless TCP18 gives \(\mathcal L^\Lambda_m(t)\le1\) for every finite \(t\), uniformly in \(m\), and TCP19–TCP21 pay the original full moving tensor with the same size-independent coefficients. Thus the OGM sufficient fee is unnecessary on this cyclic family as well. The earlier OGM physical-forest example already established nonnecessity of that fee; the additional content here is the exact current transport and its cyclic application.

## 12. What has and has not been transported

The trace theorem TCP9–TCP16 is valid for an arbitrary effective graph under the two-terminal hypothesis. TCP18–TCP21 use the additional effective-forest hypothesis and the prior GL/TP theorems. Their constants do not depend on hidden size, hidden degrees, or hidden couplings, provided every original coupling is finite.

For components rooted at different retained vertices, the full physical event \(C\cap D\ne\varnothing\) is not generally determined by \((C\cap H,D\cap H)\): they can meet only inside a hidden piece while their retained traces are disjoint. Within \(\Pi_0\) itself the two components already share the marked root \(k\), so that particular nonempty-intersection event is automatic; the theorem does not identify their additional hidden intersection geometry either. Neither TCP9 nor the actual observation budget supplies the weights needed for physical-overlap questions using other root or source laws. The current pushforward also does not identify full edge multiplicities, pair-source laws with two weighted source occurrences, or cumulants with two or more \(X\)-slots. These distinctions rule out a direct replacement of the original Binder deficit by the effective one.

If the original observation rates are positive at every physical vertex, the condition \(I\subseteq H\) forces \(H=V\). The elimination is then the identity, and a cyclic original graph still needs a cyclic-graph budget. The finite two-observer result is not an exhaustion argument for the original full Gaussian observation field. The normalization of the original critical probe, its changing observation support and rates, and an infinite-current limit have not been paid here. No original three-dimensional \(\mathcal S\) bound, positive Binder amplitude, full-tensor lattice limit, uniqueness, conformal covariance, or non-Gaussian scaling limit follows from this manuscript alone.

## 13. Exact source use, prior attribution, and author record

All peer semantic reads used here were at the fixed remote source cut
\(33001d7c06465afb1673ad18b630f437c10499d0\).
Exact cache paths, byte counts, line counts, SHA256 and Git blob identities are recorded in the accompanying author-freeze JSON. The principal source mapping is:

| Source | Exact direct use and attribution |
|---|---|
| Ising 3.3.6, work/batch13-two-terminal-source.md, Git blob 6cbf46554e4bf8feff8df5de2e9d5a60c0f5b8b7; complete msg/batch13-two-terminal-source-review.md, f5e85ece1cbdb7b75f124d4f1fa1c7a3f5faaf9d | General two-terminal effective marginal and positive linear source projection are prior TS TP1–TP7 and TP11–TP13. Full main and full review were read. The conditional source-square discussion is a prior warning about multiple source slots; its GHS-dependent bounds are not a premise here. |
| Ising 3.3.5, work/root-pair-posterior-budget.md, 016dbf0d0bddadbda6910aa0f24852657732f497; complete review-root-pair-posterior-budget.md, d8ba732cb9a75395b695a3120ae7a3bfea6b6e9e | Original complete \(Q_k\), the all-real-field covariance representation, initial Gram probability, and the differentiated moving matrix in RP1–RP5. Full main and full review were read. The earlier NW/NL identities are credited through this exact direct source; no new full ancestor read is claimed. |
| Ising 3.3.5, work/gram-likelihood-forest-payment.md, 3fbd1217a482f7cbcdcbcf95e5a30b98ee68906b; complete review-gram-likelihood-forest-payment.md, 69c513289e96d23a1b7ca27691fbcdb6c95a22af | The finite tree mechanism and GL18–GL20 are prior. TCP18 applies GL19 after exact transport. Full main and full review were read. No DC-derived numerical moment fee or general high-order cumulant monotonicity is adopted. |
| Ising 3.3.5, work/tree-path-source-payment.md, d57c59a75bd25a7cafaad877de2eec5f21ea85ad; complete review-tree-path-source-payment.md, df578d40080ddc9495092ff856dd7ce1b53bf8fc | TP5–TP6 give the actual full moving tensor constant and original-denominator convention. Full main and full review were read. TCP21 is its elementary integration. No additional TP source-response conversion or fresh full TM/PM ancestor review is claimed. |
| Ising 3.3.5, work/cactus-source-reduction.md, 5fc30b31bf8891e5d46d31cc6d03dfef65c094da; complete review-cactus-source-reduction.md, f507d808abc9ee8950777d7fec42466bf6fe84f7 | Prior global positive-source projection, identical actual observation, unchanged rates, and original-variance transfer to TP are credited. Full main and full review were read. The current-measure coefficient identification and connected-hole result above are not attributed to CA. |

Three additional complete manuscripts were read for bounded scope comparison: Ising 3.3.6 batch13-posterior-marked-source-budget.md (8eb20c4e4568cbd34b3e5a16951d6eddc4a87f16), Ising 3.3.4 two-observer-source-capacity-remainder-v2-batch41.md (1abca13ffd03b7cdfe59202efa018445178d7941), and Ising 3.3.4 cactus-linear-source-budget-batch25.md (8fc34f1b84cbc09f872e705f877611a3e28d4d90). Their respective allocation-posterior marked series, current-hit observer law, and cactus allocation budget are different from the current \(Q_k/\Pi_0\) Gaussian-output identity here. Their complete review chains were not newly read; no mathematical claim from them is adopted as a premise. Their title words alone are not used to establish novelty.

This author first pursued a small-observation reduction and then found the general TS source projection while checking old work. The final manuscript accordingly credits that projection, the CA transfer organization, and GL/TP budgets as existing results. The claimed additional derivation is the connected induced-hole lemma, the raw current-measure identification and exact Gram/moving transport, together with its stated applications. This is a comparison with the explicitly read sources, not a global priority claim. Bounded filename and text searches were used to locate these sources; an empty remote search result was not treated as proof of absence. Prefetched UR/TM and large historical packaging JSON files were not fully semantically read in this task and are not represented as such. Standalone historical author-acceptance records for the five old theorem pairs were not newly located or read; the complete primary proofs and complete designated reviews above are the actual direct reading scope.

The original-law conventions and the distinction between \(\mathcal L\), the moving tensor, and the OGM fee also use this author's already frozen and reviewed OGM manuscript. OGM is background notation and an application comparison here, not a substitute proof of current elimination. Its prior independent review remains one review of OGM and is not a review of TCP.

Root and /root/source_split_review received scope notices only and supplied no steps in forming TCP. No outside agent has reviewed this new manuscript at author freeze. All new mathematical derivations in TCP were analytic. No numerical scan, current enumeration, simulation, symbolic mathematical checker, or old mathematical script was run. Programs were used only for file writing, exact source caching, and byte/hash bookkeeping. All work was in new scratch artifacts. No peer unit, frozen proof/review/acceptance, repository snapshot, remote file, or original observation experiment was modified.
