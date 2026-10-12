# Critical Curie–Weiss obstruction to the original soft cut-field fee

Unit **Ising 3.3.9**; 2026-10-12 UTC. Sole new mathematical author **/root/repeated_sector_bounds**. Candidate **CWS-author-v1**, with zero independent reviews at author freeze. This is the full manuscript succeeding the protected 219-LF CWS checkpoint. It was formed after the SCF main/freeze and the actual BIP reception. No parent or sibling supplied a new proof step for this construction. The exact source identities, actual reading depths and version history are recorded below and in the separate author freeze. All prior frozen objects remain unchanged.

The finite conclusion concerns the following explicitly defined fee
\[
 E_{\Pi_0}\exp[3t(\mathscr E_C+\mathscr E_D)],\qquad
 \mathscr E_C=4\sum_iq_i
    (E_{\mathrm{cut},b_C/2}\sigma_i)^2.
\]
In the canonical critical Curie–Weiss sequence this fee diverges for **every fixed \(t>0\)**, with a lower bound of order \(\exp(c_tN^{1/6})\) on an event of original \(\Pi_0\) probability bounded below. The actual original \(\mathcal L(t)\), by contrast, already has the uniform small-time upper bound of OGM20 on every complete graph. Thus this is an obstruction to a particular sufficient fee, not an actual joint Gram-mass counterexample.

## 1. Exact original model

Take the complete graph on \(N\ge2\) spins with each original edge coupling
\[
 J_{ij}=\frac1N,\qquad w_i=1,\qquad
 \chi_N=\sum_jG_N(i,j),\qquad q_i=q_N=\frac1{\chi_N}.
 \tag{CWS1}
\]
Here \(F_k=\sum_xw_xG_N(x,k)=\chi_N\). All sources and rates are positive, \(q_iF_i=1=w_i\), and
\(A_N=q_NG_N\) has every row sum one. Its nonnegative symmetric covariance matrix therefore has \(\rho_N=1\). Every active-root channel is retained. The complete original \(Q_k\), \(B_C=q_N(G_N-G_N^{V\setminus C})\), one-power \(g_k(C,D)=\langle B_C,B_D\rangle_{\mathrm{HS}}\), complete \(T_0\) and original \(\Pi_0\) are exactly those in RP/SCF.

### 1.1 Complete current, Gram and actual-output conventions

For clarity, these are the exact inherited finite definitions. Edge sums below are over unordered pairs, each physical edge counted once. On an induced free graph \(U\), use the normalized partition
\[
 Z_U(0)=2^{-|U|}\sum_{\sigma_U}
       \exp\Big(\sum_{ij\subset U}J_{ij}\sigma_i\sigma_j\Big).
\]
For \(x,k\in C\), let \(W_{xk}(C)\) sum the two integer-current weights on the induced graph \(C\), with boundaries \((\{x\}\triangle\{k\},\varnothing)\), whose complete positive union is connected on all of \(C\). Each weight is \(\prod_e J_e^{n_e}/n_e!\). The physical root is kept even when \(x=k\); a singleton is a valid connected component. The original endpoint prior is \(w_xG_N(x,k)/F_k\), and the resulting component probability is
\[
 Q_k(C)=\frac{\sum_{x\in C}w_xW_{xk}(C)}{F_k}
       \left[\frac{Z_{V\setminus C}(0)}{Z_V(0)}\right]^2.
\]
This is the sourced-plus-vacuum complete-component law. All positive current counts, cycles, repeated marks and both exterior vacuum factors remain. It is not a law on only odd edges or a connectivity law inferred from a different random-graph model.

With \(s_i=\sqrt{q_N}\sigma_i\), \(X=\sum_i\sigma_i\), and every deleted covariance zero-extended on \(C\), define
\[
 B_C=q_N(G_N-G_N^{V\setminus C}),\qquad
 g_k(C,D)=\sum_{i,j}B_C(i,j)B_D(i,j),\qquad
 f_k=E_0Xs_k=\sqrt{q_N}\chi_N.
\]
The existing finite current fourth-cumulant identity gives
\[
 T_0=\sum_{i,j,k}\kappa_{4,0}(X,s_i,s_j,s_k)^2
 =4\sum_k f_k^2\|E_{Q_k}B_C\|_{\mathrm{HS}}^2,
 \qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\]
All sums are ordered and retain repeated physical labels. Since both supported components contain \(k\), \(g_k(C,D)\ge q_N^2>0\); hence \(T_0>0\). The Gram weight has one power of \(g_k\), and \(f_k^2=q_N\chi_N^2=\chi_N\) for this saturated-rate model. These are the RP/OGM definitions, not a new normalization.

For comparison with the actual quantity, write
\[
 \zeta_U(z)=E_{U,0}\exp\Big(\sum_{i\in U}\sqrt{q_N}z_i\sigma_i\Big),
 \qquad R_C(z)=\frac{\zeta_{V\setminus C}(z)}{\zeta_V(z)}.
\]
One original spin sample and one independent standard Brownian vector give
\(z(t)=ts+W(t)\). The joint actual law \(P_t\) of this output supplies both deletion factors, and
\[
 \mathcal L_N(t)=E_{\Pi_0}E_{P_t}R_C(z(t))^2R_D(z(t))^2.
\]
If \(p_t\) is the full actual output density and \(p^0_{C,t}\) the original free-complement signal density with pure noise on deleted coordinates, then for \(t>0\)
\[
 E_{P_t}R_C^2R_D^2
 =e^{-t(S_C+S_D)}
       \int\frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
\]
Thus the retained actual comparison has the original inverse third power. At \(t=0\), the mass and every deletion ratio equal one. None of the lower bounds for the deterministic fee below changes or lower-bounds this actual integrand.

### 1.2 The exact soft fee and deletion convention

For a deterministic \(C\), let \(\mathrm{cut}(C)\) be the full-vertex graph with only edges between \(C\) and \(V\setminus C\) removed. Put
\[
 b_C(i)=\sum_{j:\,ij\in\delta C}J_{ij},\qquad
 \mathscr E_C=4\sum_{i\in V}q_N
       \big(E_{\mathrm{cut}(C),\,b_C/2}\sigma_i\big)^2.
\]
This is precisely the SCF definition. The finite-field spin law in this deterministic definition is auxiliary; the averaging law outside it is the original \(\Pi_0\). This manuscript proves a statement about the displayed function and the original measure directly. It does not need the SCF likelihood theorem as a proof premise. Its own calculation uses the displayed function directly. SCF's separate complete review and actual author reception were received after this derivation's checkpoint and before the present author freeze; that later closure does not alter this proof dependency.

For \(|C|=m\), the cut graph consists of two complete blocks retaining edge coupling \(1/N\). The fields on \(C\) and its complement are respectively \((N-m)/(2N)\) and \(m/(2N)\), at the original rate \(q_N\) on all \(N\) coordinates.

For \(n\ge2\), write \(r_{n,N}\) for the zero-field off-diagonal correlation on the \(n\)-vertex complete graph whose edge coupling remains **\(1/N\)**. Thus a deletion of \(m\) vertices has complement correlation \(r_{N-m,N}\); it is not the critical \(1/(N-m)\) model. All complement observations still have \(q_N\), not a recomputed complement susceptibility rate. Put
\[
 S_C=q_N|C|,\qquad
 r_N=r_{N,N},\qquad
 \chi_N=1+(N-1)r_N.
 \tag{CWS2}
\]

## 2. Existing exact root occupation identities

For every original \(Q_k\), the finite RP trace identity, also proved in QTM7 with the exact first/second consequences in QTM23, is
\[
 F_kE_{Q_k}\{R_C(z)^2(S_C-\|d_C(z)\|^2)\}
   =v(z)^{\mathsf T}f(z).
 \tag{CWS3}
\]
Here \(f(z)_i=\operatorname{Cov}_h(X,s_i)\), \(v(z)_i=\operatorname{Cov}_h(\sigma_k,s_i)\), \(h_i=\sqrt{q_i}z_i\), and \(d_C\) is the full-minus-zero-extended-complement weighted mean. The expectation remains under the initial zero-field complete sourced-plus-vacuum law. This is an existing original current identity; the present note does not claim it as new.

At zero, \(R_C=1,d_C=0\), \(f_i=\sqrt q\,\chi_N\), \(v_i=\sqrt q\,G_N(k,i)\), and \(Af=f\). Consequently \(v^{\mathsf T}f=F_k=\chi_N\). Evaluating CWS3 and taking one full observation-coordinate Laplacian gives
\[
 E_{Q_k}S_C=1,\qquad
 E_{Q_k}(S_C^2+\|B_C\|_{\mathrm{HS}}^2)=2.
 \tag{CWS4}
\]
For completeness, at zero the Laplacians of \(R_C^2\) and \(S_C-\|d_C\|^2\) are respectively \(-2S_C\) and \(-2\|B_C\|_{\mathrm{HS}}^2\); their first derivatives vanish by spin flip. The left Laplacian of CWS3 is therefore \(-2F_kE(S_C^2+\|B_C\|_{\mathrm{HS}}^2)\). The repeated-spin fourth identity gives \(\Delta v=-2Av\) and \(\Delta f=-2Af\), while both first derivative arrays vanish. The right Laplacian is \(-4v^{\mathsf T}Af=-4F_k\). This proves the stated equality, without a higher-order cumulant-monotonicity assumption or any current-support association.

Paley–Zygmund and Markov, using \(E S_C^2\le2\), yield
\[
 Q_k(S_C\ge\tfrac12)\ge\tfrac18,\qquad
 Q_k(S_C>8)\le\tfrac1{32},\qquad
 Q_k(\tfrac12\le S_C\le8)\ge\tfrac3{32}.
 \tag{CWS5}
\]
This is a statement about the genuine current component. There is no replacement by an auxiliary random graph. These first/second moment methods and bounds retain their earlier RP/QTM lineage.

## 3. Uniform critical zero-field asymptotics by one finite Gaussian integral

Let \(n=N-m\), with \(a=m/\sqrt N\) in a fixed compact subset of \([0,\infty)\). Then \(n\ge2\) for all sufficiently large \(N\), uniformly in this range. Define the scalar spin sum \(M_n=\sum_{i=1}^n\sigma_i\). The exact Gaussian identity for
\(\exp(M_n^2/(2N))\) represents the zero-field \(n\)-spin law by a scalar latent \(y\) with density proportional to
\[
 \exp\{-Ny^2/2+n\log\cosh y\}.
 \tag{CWS6}
\]
Given \(y\), the spins are independent with mean \(\tanh y\). The diagonal constant \(\exp[-n/(2N)]\) cancels from this probability. Thus \(r_{n,N}=E\tanh^2y\). This is the elementary finite Hubbard–Stratonovich identity, not an asymptotic or a new source law for \(Q_k\).

Set \(x=N^{1/4}y\). On every bounded \(x\)-interval, uniformly for bounded \(a\ge0\),
\[
 -Ny^2/2+n\log\cosh y
 =-\frac a2x^2-\frac1{12}x^4+o(1).
\]
Define
\[
 \nu_a(dx)=\frac{e^{-ax^2/2-x^4/12}\,dx}
                  {\int_{\mathbb R}e^{-au^2/2-u^4/12}\,du},
 \qquad v(a)=\int x^2\,\nu_a(dx),\qquad v_0=v(0)>0.
 \tag{CWS7}
\]
The scaled latent law and every fixed absolute moment converge to \(\nu_a\), uniformly on compact \(a\)-intervals. Here are domination details needed for this uniform claim. Choose a small fixed \(\epsilon>0\). For \(|y|\le\epsilon\), the Taylor inequality \(\log\cosh y\le y^2/2-cy^4\), \(c>0\), gives an upper bound \(-c x^4/2\) for all large \(N\), since \(n\ge N/2\) and \(m\ge0\). For \(|y|>\epsilon\), continuity of \((y^2/2-\log\cosh y)/y^2\), its positivity and its limit \(1/2\) at infinity give a uniform positive lower bound. The exponent is then at most \(-c_\epsilon Ny^2/2\). The corresponding \(x\)-tail is smaller than a Gaussian \(\exp(-c_\epsilon x^2/2)\) and vanishes uniformly outside the growing inner interval. On bounded \(x\)-sets the displayed Taylor convergence is uniform in \(a\), and the limiting normalizers have a uniform positive lower bound on every compact \(a\)-interval. Dominated convergence, including polynomial weights, proves the assertion.

Since \(N^{1/2}\tanh^2(N^{-1/4}x)\le x^2\), the same domination gives
\[
 \sqrt N\,r_{N-m,N}\longrightarrow v(a)
 \quad\text{uniformly for bounded }a=m/\sqrt N\ge0,
 \qquad
 \frac{\chi_N}{\sqrt N}\longrightarrow v_0.
 \tag{CWS8}
\]
The convergence notation with varying \(a\) means the supremum of
\(|\sqrt N\,r_{N-m,N}-v(m/\sqrt N)|\) on each indicated compact interval tends to zero. No continuum value of \(m\) is inserted into a finite graph.

Differentiation under the integrable quartic density gives
\[
 v'(a)=-\tfrac12\operatorname{Var}_{\nu_a}(x^2)<0.
 \tag{CWS9}
\]
The strict inequality holds because the positive density is not supported on a fixed value of \(x^2\). These are standard critical Curie–Weiss scalar asymptotics, included with proof to fix the retained \(1/N\) deletion convention; no novelty is assigned to the scalar limit itself.

## 4. A good size window has uniformly positive original Gram probability

For large \(N\), CWS8 gives
\[
 \tfrac12v_0\sqrt N\le\chi_N\le2v_0\sqrt N.
\]
Let \(\mathcal I_N=\{C:\tfrac12\le S_C\le8\}\). Every \(C\in\mathcal I_N\) has
\[
 \delta\le\frac{|C|}{\sqrt N}\le K,\qquad
 \delta=\frac{v_0}{4},\quad K=16v_0.
 \tag{CWS10}
\]
Set \(d=v_0-v(\delta)>0\). The uniform limit CWS8 and CWS9 imply
\[
 r_N-r_{N-|C|,N}\ge\frac{d}{2\sqrt N}
 \quad(C\in\mathcal I_N)
\]
for all sufficiently large \(N\). For \(C,D\in\mathcal I_N\), the set outside \(C\cup D\) has at least \(N/2\) vertices once \(N\) is large. On each ordered distinct pair \(i,j\) in this set,
\[
 B_C(i,j),B_D(i,j)
  \ge q_N\frac{d}{2\sqrt N}\ge\frac{d}{4v_0N}.
\]
Hence
\[
 g_k(C,D)\ge g_*:=\frac{d^2}{128v_0^2}>0
 \quad(C,D\in\mathcal I_N).
 \tag{CWS11}
\]
The numerical constant uses at least \(N^2/8\) ordered distinct pairs outside the union. This bound keeps the actual off-diagonal deletion difference, not merely the common-root diagonal.

The eigenvalues of \(A_N=q_NG_N\) are one and \(q_N(1-r_N)\), the latter with multiplicity \(N-1\). Therefore, for large \(N\),
\[
 0\le g_k(C,D)\le\|A_N\|_{\mathrm{HS}}^2
 =1+(N-1)q_N^2(1-r_N)^2
 \le C_*:=1+\frac4{v_0^2}.
 \tag{CWS12}
\]
Entrywise \(0\le B_C,B_D\le A_N\) proves the first upper bound; it does not require that either deletion matrix be PSD.

All roots have the same \(f_k^2=\chi_N\) and the same
\(D_N=E_{Q_k\otimes Q_k}g_k(C,D)\). Consequently the **exact** original density is
\[
 \Pi_0(k,C,D)=\frac1N
     Q_k(C)Q_k(D)\frac{g_k(C,D)}{D_N}.
\]
The two \(Q_k\)'s are conditionally independent in this base representation before the one-power \(g\) weight. Combining CWS5, CWS11 and CWS12 gives
\[
 \Pi_0(C,D\in\mathcal I_N)
 \ge p_*:=\left(\frac3{32}\right)^2\frac{g_*}{C_*}>0.
 \tag{CWS13}
\]
This lower bound includes the complete \(T_0\): its cancellation into \(D_N\) follows from exact root symmetry, and \(D_N\le C_*\). No comparison to a differently normalized root law is asserted.

## 5. The complementary half-cut field has a larger critical response

If \(|C|=m\), then on its \(n=N-m\) vertex complement the cut graph has edge coupling \(1/N\) and uniform positive field \(h=m/(2N)\). Let
\(M_{n,N}(h)=E_{n,1/N,h}\sigma_i\).
The Gaussian representation at field \(h\), after translating the latent coordinate to \(z=y+h\), has density proportional to
\[
 \exp\{-N(z-h)^2/2+n\log\cosh z\}.
 \tag{CWS14}
\]
The conditional spin mean is \(\tanh z\). For \(a=m/\sqrt N\in[\delta,K]\), set \(u=N^{1/6}z\). After removing the constant \(-Nh^2/2\), the exponent, divided by \(N^{1/3}\), tends on bounded \(u\)-sets uniformly in \(a\) to
\[
 \phi_a(u)=\frac a2u-\frac1{12}u^4.
\]
More explicitly the next quadratic term is \(-aN^{1/6}u^2/2\) before division, with all remaining bounded-\(u\) terms \(O(1)\) or smaller. The unique maximizer of \(\phi_a\) is
\(u_a=(3a/2)^{1/3}>0\).

This Laplace concentration is uniform in \(a\in[\delta,K]\). To check the tails, on \(|z|\le\epsilon\) the same quartic Taylor upper bound as above gives
\[
 -N z^2/2+n\log\cosh z+Nhz
 \le N^{1/3}\{K|u|/2-c u^4/2\}.
\]
On \(|z|>\epsilon\), the strict quadratic gap for \(\log\cosh z\) bounds the exponent by \(-c'Nz^2\) for all large \(N\), since \(Nh\le K\sqrt N/2\). Normalization is bounded below by an interval around \(u_a\), whose exponent is a positive constant times \(N^{1/3}\), uniformly in \(a\ge\delta\). On every large fixed \(u\)-interval, the continuous family \(\phi_a\) has a uniform positive maximum gap off each fixed neighborhood of \(u_a\); the smaller \(N^{1/6}\) term does not close that gap. Outside such intervals the quartic bound supplies uniform moment tails. Thus \(u\) concentrates at \(u_a\), with uniformly integrable first absolute moment. Finally \(N^{1/6}\tanh(N^{-1/6}u)\to u\) locally and is bounded in absolute value by \(|u|\). This proves
\[
 N^{1/6}M_{N-m,N}(m/(2N))
 \longrightarrow (3a/2)^{1/3}
 \quad\text{uniformly for }a=m/\sqrt N\in[\delta,K].
 \tag{CWS15}
\]
All asymptotics use finite Gaussian integrals with the original edge denominator \(N\); there is no thermodynamic-limit law substituted into the finite \(\Pi_0\).

Let \(\ell_*=\tfrac12(3\delta/2)^{1/3}>0\). For every \(C\in\mathcal I_N\) and all large \(N\), CWS15 gives \(M_{N-|C|,N}(|C|/(2N))\ge\ell_*N^{-1/6}\). Retaining only complement coordinates in the definition of the soft fee,
\[
 \mathscr E_C\ge
  4q_N(N-|C|)\ell_*^2N^{-1/3}
  \ge c_*N^{1/6},\qquad c_*=\ell_*^2/v_0>0.
 \tag{CWS16}
\]
The last inequality uses \(q_N\ge(2v_0\sqrt N)^{-1}\) and \(N-|C|\ge N/2\). The inside-cut field can only add nonnegative squared-mean contributions and is not needed for this lower bound.

## 6. Exact scope of the obstruction

From CWS13 and CWS16, for every fixed \(t>0\),
\[
 E_{\Pi_0}\exp[3t(\mathscr E_C+\mathscr E_D)]
   \ge p_*\exp(6c_*tN^{1/6})\longrightarrow\infty.
 \tag{CWS17}
\]
This is divergence under the genuine **joint original Gram probability**, supported on a window of order \(\chi_N\) component sizes. It is not a rare artificial pair with unspecified Gram weight. It rules out a graph-uniform fixed-positive-time payment of this particular fee. It also gives the direct first-moment lower bound \(E_{\Pi_0}(\mathscr E_C+\mathscr E_D)\ge2p_*c_*N^{1/6}\).

The actual mass has a different conclusion already supplied by OGM19–20. This exact complete-graph family has
\[
 \mathcal S_N=N(N-1)q_N^2r_N^2
     =\frac N{N-1}(1-q_N)^2\le2,
\qquad
 \mathcal L_N(t)\le
    \exp\!\left\{\frac3{16}(\log2-\tfrac12)\right\}
 \quad(0\le t\le1/16).
 \tag{CWS18}
\]
This positive-time payment was proved for **every finite uniform complete-graph coupling**, so the choice \(J=1/N\) adds no new actual-\(\mathcal L\) theorem. It is not just the high-temperature MC subfamily. The new CWS17 sufficient-fee obstruction and this old actual-mass payment are compatible.

The earlier CGE result fixes \(0<\beta<1\) before taking \(N\to\infty\), then selects sufficiently large sizes along \(\beta\uparrow1\) to control exact exponential moments. The critical family here takes \(\beta=1\) in \(J=\beta/N\) and concerns the distinct soft score fee, not just \(S_C+S_D\). No CGE uniform critical-window theorem was stated or contradicted.

The precise operative sources and their actual reading depths are recorded in Section 7. The scalar Curie–Weiss Gaussian transform and quartic asymptotics are standard and proved here only to fix the retained original deletion convention. No global or repository-wide priority claim is made.

The original critical three-dimensional fixed-degree nearest-neighbor model is a different geometry and is not refuted. There is no moving fourth-tensor estimate, original \(\lambda_R\) passage, positive non-Gaussian amplitude or conformal-limit solution. SCF's separately accepted actual likelihood upper bound is not contradicted by the failure to pay its right-hand side on all graphs. This frozen-author candidate has no independent review at author freeze. All calculations here were analytic; no mathematical program, numerical scan, quadrature or simulation was run. The original problem remains **OPEN**.

## 7. Direct sources, formation and limits of de-duplication

### 7.1 Mathematical provenance

The original complete component probability, covariance response and Gram normalization are inherited from RP and retained exactly in OGM. The first and second original-root trace identities used in CWS4 are already explicit in QTM23, credited there to RP7 and rooted DG5/CR4. QTM's current proof and its repeated-spin differentiation are sufficient for every trace step used here. Its third-moment constant, its later higher-moment applications and any general cumulant-coupling monotonicity are not used. This manuscript adds no claim of novelty to those identities, to Paley–Zygmund or to Markov.

OGM19–20 already provide the complete-graph actual mass payment, including critical and low-temperature finite couplings; that result is solely an existing comparison boundary in CWS18. No forest theorem, new positive-time theorem, likelihood domination or moving-tensor theorem is assigned to CWS. SCF supplies the definition of the field fee being tested; CWS17 is a direct finite calculation about that function under the original Gram measure, independent of that likelihood inequality. The separate SCF review and actual author reception were completed after the CWS proof checkpoint and before this full author freeze.

The finite Gaussian transform, quartic zero-field critical limit and cubic-root field response are standard scalar Curie–Weiss mechanisms. They are proved in Sections 3 and 5 with the required uniform ranges and the retained edge denominator, rather than adopted from a statement with a different coupling convention. The new finite combination here is the genuine current size window, its uniformly positive one-power Gram probability through the off-diagonal deletion gap, and the resulting divergence of this specific soft-field fee under the original joint probability. This limited attribution is based on the sources actually read; it is not an exhaustive literature or current-remote absence claim.

CGE's exact original Gram analysis is a separate predecessor about occupation mass. It fixes beta below one before its first infinite-size limit and then selects deterministic sizes by an actual exponential-moment condition. Neither its theorem nor its review claims the critical beta=1 soft-field fee considered here. The CGE author is /root/source_split_review; the present CWS author was its designated nonauthor reviewer. That cross-role relationship is disclosed and gives zero additional votes for CWS. The source author's later work or a summary message is not silently adopted as a new premise.

### 7.2 Exact direct objects and actual reading depth

Every path in the following table is relative to /workspace/scratch/8adc72944d9b/. Complete SHA256, Git blob, byte, LF and CR identities and the individual reading record are also bound in the author-freeze JSON. All listed objects have zero CR. Source self-read, source review and actual author reception remain different acts. In particular source authors' historical readings are not copied into the present author's record.

| Object and local path | Bytes / LF | Exact Git blob | Present author's actual reading and use |
|---|---:|---|---|
| RP main: peer_alb_upstream/root-pair-posterior-budget.md | 15,923 / 266 | 016dbf0d0bddadbda6910aa0f24852657732f497 | Earlier complete personal main read, retained at this identity; original complete Q_k, field response and root-Gram convention. |
| RP complete review: peer_two_terminal_reference/review-root-pair-posterior-budget.md | 18,961 / 217 | d8ba732cb9a75395b695a3120ae7a3bfea6b6e9e | Earlier complete personal review read, retained at this identity; no new ancestor vote. |
| QTM main: weighted-current-third-moment.md | 29,924 / 446 | d2c2d13b9574f837e7350e869320bfdd1e511b44 | Current complete personal read in LF 1-155, 156-280 and 281-446; final latter range separately reread. Operative QTM7 and QTM23; third moment not needed. |
| QTM author freeze: weighted-current-third-moment-author-freeze.json | 9,120 / 166 | 7c097fdb17801b8f475dbbe68586c9654bc9f690 | Current complete personal read, all 166 LF; roles and exact inherited source bounds. |
| QTM complete review: weighted-current-third-moment-review.md | 18,723 / 240 | d250e1d21f5105cfa13088205fc750c2783a40de | Current complete personal read in LF 1-120 and 121-240. Earlier combined return was truncated and is not counted as complete. |
| QTM actual acceptance: weighted-current-third-moment-acceptance.md | 9,883 / 84 | 4ed7b59f5d5b1e4e9725e43ba892fb92c4e6be71 | Current complete personal read, all 84 LF. Source author reception does not replace this author reading the proof. |
| OGM main: off-diagonal-gram-mass-payment.md | 33,458 / 470 | 83b12715ebba64c18abbe823cb5ba09babc3a01c | This author earlier formed and fully self-read OGM; current targeted rereads LF 1-115, 210-263 and 340-365. OGM19-20 already pay actual L on every uniform complete graph. |
| OGM author freeze: off-diagonal-gram-mass-payment-author-freeze.json | 13,422 / 273 | 755854128820bfee433f90d61c475c7f7e138bcd | Earlier complete personal author freeze read, retained unchanged; no new theorem vote. |
| OGM complete review: off-diagonal-gram-mass-payment-review.md | 43,249 / 494 | c93ac695535a7690f18f32748facfd0d11d1b71f | Earlier complete personal final-review read before actual author reception, retained unchanged. |
| OGM actual acceptance: off-diagonal-gram-mass-payment-acceptance.md | 12,656 / 126 | a9c1c6e22255ab6a4a83eaf793974d04d9c771c1 | This author wrote after personally reading the final review and fully self-read its 126 LF; no new review. |
| CGE main: curie-weiss-original-gram-mass-exponential-bound.md | 31,388 / 518 | a06298faf4e068ee72e43cc67cc532f8966310bb | Earlier complete personal 518-LF reading and independent reconstruction as designated nonauthor reviewer; now used only for its exact scope comparison. |
| CGE author freeze: curie-weiss-original-gram-mass-exponential-bound-author-freeze.json | 18,660 / 286 | fed98664676d4ca0cfd1446a024ee729414c4cfa | Earlier complete personal 286-LF reading in that review; source author reading is not inherited. |
| CGE complete review: curie-weiss-original-gram-mass-exponential-bound-review.md | 25,776 / 374 | 2bc52c3dea38ff5e6306f2421bc8d73c68bd17c1 | This author wrote the one complete nonauthor review and fully self-read LF 1-185 and 186-374 before final handoff. |
| CGE actual acceptance: curie-weiss-original-gram-mass-exponential-bound-acceptance.md | 13,551 / 90 | 1de8e0a00367fbd1f8704a54ca634962c4353ee0 | Personally read all final 90 LF after source author handoff, before 16:11:57 UTC; no extra review vote. |
| SCF main: soft-cut-field-gram-fee.md | 29,010 / 395 | edc993fdb464068a06657668f63cb5d4d5bd30fb | This author formed and fully self-read final LF 1-200 and 201-395; current targeted reread LF 1-100. The exact fee definition is used; the SCF likelihood theorem is not a proof premise. |
| SCF author freeze: soft-cut-field-gram-fee-author-freeze.json | 34,049 / 499 | 6c9ae83bbb4d49c2df3f36a809217175a0c34739 | This author fully read LF 1-230, 231-460 and 461-499; protected author objects retained; the exact later completed review and reception are individually bound below. |
| SCF complete review: soft-cut-field-gram-fee-review.md | 34,702 / 438 | 689a78854753aec06fe2959f71c3c81903754e99 | Newly personally read all final 438 LF in 1–150, 151–300 and 301–438, before 16:53:43 UTC; after the CWS checkpoint. No additional review of SCF is created. |
| SCF actual acceptance: soft-cut-field-gram-fee-acceptance.md | 10,448 / 84 | 388e5a8dcb02ac9491eded029cd7f576e31a226a | Actually authored after full final review reading; fully self-read all 84 LF before 16:55:45 UTC and identity-frozen 16:55:56.786591 UTC. |

RP's cached remote source is the same original 3.3.5 text previously bound at ref 33001d7c06465afb1673ad18b630f437c10499d0. Own OGM and QTM are already accepted earlier results. The CGE and SCF local objects retain their exact disclosed completed author/review stages; no claim is made here that a later source was on a particular remote commit merely because it exists in scratch. No ancestor beyond the actual read scopes above is promoted to a newly complete reading or review. In particular this task does not freshly review all of GM/HM, DG/CR, ALB or the primary GKS literature. The ordinary finite zero-field entrywise GKS domain comparison is retained explicitly.

### 7.3 Actual new formation, self-check and protected history

The parent assigned the continuing problem of an actual original Gram or moving-tensor fee and asked for a genuine finite limitation when relevant. It did not provide the Curie–Weiss choice, size window, off-diagonal Gram event, field asymptotic or divergence proof. No sibling supplied a proof step, repair, numerical result or current component comparison for CWS. Bibliographic and earlier scope exchanges remain source navigation, not new formation. Root has not been treated as reviewing this candidate through its older task messages.

The protected checkpoint critical-curie-weiss-soft-fee-checkpoint.md has 14,187 B / 219 LF / 0 CR, SHA256 168361cefcd3360df512d49a4ff8689456692c2277972cd88c720d2f7981dafd and Git blob 1df63cea045b6041b2d6c399a9cc8df29d6988b9. Its complete personal readback was LF 1–180 and 181–219. This full manuscript retains CWS1–18 and their mathematical arguments, adds the complete current/actual-output definitions and source ledger, and states the direct first-moment consequence. The checkpoint's earlier pending-source language is historical and is not edited.

All mathematical work was analytic. No finite-model enumerator, mathematical program, quadrature, simulation, numerical search, CAS, symbolic checker or legacy checker was run. Python only saved text, inspected file identities and assembled source records. Text and JSON checks are administrative, not mathematical evidence. A temporary nonmathematical construction marker was removed before freeze; no frozen predecessor was altered.

This candidate and its author freeze are new scratch objects only. The author does not write to the repository or remote, change peer files, complete another reviewer's unfinished ticket, or count a pending review as a PASS. Any completed independent review of CWS requires a new full reading of these exact final objects; the actual author must then personally read that review and separately record reception. Self-reading and source adoption are zero independent review votes. The original Ising 3.3.9 problem remains OPEN.
