# Adaptive vacuum exploration and a lower tail for its component count

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Authors: root and hpc_author_sanity. Root proposed complete single-vacuum-component exploration, the first-current queue, and the combination with the original RLS clipped-mass tail. hpc_author_sanity reconstructed the single-color induced-domain conditional law from the actual ID construction, checked the infinite and summable-source passages, and supplied the conditional, stopped-budget and queue proofs below. This is new author work for a subsequent natural batch; it is not a modification or an independent review of VSE, COT, SMR, or root's unrelated bulk bridge/finite-union PCAF manuscript. The canonical links the [complete nonauthor review](review-adaptive-vacuum-exploration-count.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

The actual complete component of an original sourced current plus its independent vacuum must typically contain many distinct positive components of that vacuum. On the prescribed SQ, the probability that at most \(N\) such components suffice is at most \(C\sqrt{N/\Lambda_R}\), capped at one. The proof permits adaptive seeds chosen from the entire first current and the already exposed complete vacuum records. It does not permit a preview of the unexposed vacuum. The lower tail concerns a count of vacuum components, including isolated vertices, not a number of color changes along one path or the mass of one prescribed plane.

## 1. Original law, calibration and retained estimates

Let \(G\) be the two-point function of the original homogeneous nearest-neighbor critical free Ising model on \(\mathbb Z^3\). At each fixed \(R\ge1\) use
\[
 \begin{gathered}
 w_R(s,u)=e^{-(s^2+|u|^2)/(2R^2)},\qquad
 \lambda_R=\sum_xw_R(x)G(x),\\
 a_R(u)=e^{-|u|^2/(2R^2)},\qquad
 \Lambda_R=\|\sqrt{a_R}G_P\sqrt{a_R}\|,\qquad
 q_R(u)=a_R(u)/\Lambda_R,\quad P=\{0\}\times\mathbb Z^2,\\
 W_{1,R}=\sum_s e^{-s^2/(2R^2)},\qquad
 p_{R,s}=e^{-s^2/(2R^2)}/W_{1,R}.
 \end{gathered}\tag{VSA1}
\]
The naturally normalized rate on a translated parallel plane remains \(q_R(u)\); its normal Gaussian factor belongs to \(p_{R,s}\), not to that rate. For a vertex set \(U\), set
\[
 m_{R,s}(U)=\sum_{u:(s,u)\in U}q_R(u),\qquad
 \rho_{R,\alpha}(U)=\sum_s p_{R,s}(1-e^{-\alpha m_{R,s}(U)}),
 \quad \alpha>0 .
 \tag{VSA2}
\]
In particular \(0\le\rho_{R,\alpha}\le1\).

The unchanged original law \(\mathcal Q_{w,R}\) samples ordered physical marks with mass \(w_R(a)w_R(b)G(a-b)/V_R\), where \(V_R=\sum_{a,b}w_R(a)w_R(b)G(a-b)>0\). Given the marks, \(n_1\) is the original current of boundary \(a\triangle b\), and \(n_2\) is an independent original vacuum. Let \(C\) be the complete positive component of \(n_1+n_2\) containing the physical root \(a\). The existing critical complete-record construction makes \(C\) finite almost surely and connects \(a\) to \(b\) in the sourced support when they differ. Repeated marks retain the root, including its isolated-vertex case.

The actual VSE manuscript supplies the following original-model estimates, with constants independent of the seed and of \(R\ge1\):
\[
 \begin{gathered}
 G(x)\le {C\over1+|x|_\infty},\qquad
 \sup_z\sum_{u\in\mathbb Z^2}a_R(u)G(z-(0,u))^2
       \le C\log(2+R),\\
 \sup_z\sum_{x\in\mathbb Z^3}w_R(x)G(z-x)^2\le CR,\qquad
 cR\le W_{1,R}\le CR .
 \end{gathered}\tag{VSA3}
\]
Its proof obtains the pointwise estimate from the actual critical spectral density via the positive Gaussian Poisson sum, \(\chi_r\le Cr^2\), and MMS box averages. The two translated sums follow by splitting at distance \(R\); the near shell cardinalities are \(O(m)\) and \(O(m^2)\), and the far part retains the original centered Gaussian. These are genuine uniform translated estimates, not an inference of pointwise order by Fourier inversion. The same paid SQ also has
\(\Lambda_R\asymp\lambda_R/R\) and \(\Lambda_R\ge c\sqrt R\).
VSE is an actual frozen and saved author object; its independent review is pending at the present draft's preparation. No prospective publication or review conclusion is used as a premise.

## 2. A complete single-color record leaves the actual free vacuum

Here the distinction between a component record and a partially explored path is essential. For a finite hole set \(F\), write \(D=\mathbb Z^3\setminus F\). Let \(P_D^0\) denote the actual single-vacuum free law in \(D\). The actual ID construction defines the two-vacuum law in this domain by conditioning all incident counts at the finitely many deleted vertices to zero. Its one-color marginal is \(P_D^0\). In finite free outer graphs this is exactly the induced-domain current law; the finite-edge-zero event has a uniform positive lower bound and hence passes to local full-count limits. Single-color components are finite almost surely because they are subsets of components after adjoining an independent vacuum in the same domain; the latter finiteness is part of ID's actual construction.

We need the single-color conditional statement, not just ID's displayed two-color one. Its proof is as follows. In a finite free graph \(H\setminus F\), reveal the positive component \(B\) of a present root \(z\), all its internal integer counts \(r\), and all crossing counts, which are zero. Every legal record has even internal boundary, including the singleton zero-count record. If \(\omega(r)=\prod_{e\in E(B)}\beta_c^{r_e}/r_e!\), the current weight of this record and a compatible exterior current \(m\) factors exactly:
\[
 \omega(r)\,\omega(m)\,
 \mathbf1_{\{\partial r=\varnothing\}}
 \mathbf1_{\{\partial m=\varnothing\}},
 \qquad m\hbox{ lives on }H\setminus(F\cup B).
 \tag{VSA4}
\]
There is no interaction across the zero crossing edges and no source left in the complement. Dividing by the probability of the fixed record leaves exactly the free vacuum on the true complement. There is no spin posterior and no additional wiring.

Pass this assertion to \(D\). A fixed finite legal record is a finite-edge event. For each such record with positive limiting probability, conditional local-count convergence applies, using the positive finite-hole construction of ID. For any exterior finite cylinder the finite conditional law just computed converges to the corresponding free law on \(\mathbb Z^3\setminus(F\cup B)\). Equality on the countable cylinder algebra extends to the entire exterior count sigma-field. Records of probability zero may be assigned arbitrary conditional versions. There are only countably many finite holes, roots, component sets and integer records; all needed conditional kernels can therefore be chosen at once. Summing the countable internal records gives the same free exterior if only the complete component set and its zero boundary are retained.

This proves precisely the one-color analogue required below. No stochastic monotonicity of positive current configurations in the domain is claimed. When bounding a connection probability, one instead adjoins an auxiliary independent vacuum in the same domain and uses singleton switching, followed by GKS for spin correlations:
\[
 P_D^0(z\leftrightarrow x)
 \le P_D^{00}(z\leftrightarrow x)
 =G_D(z,x)^2
 \le G(z-x)^2 .
 \tag{VSA5}
\]
The equality includes \(z=x\). If \(x\notin D\), its membership probability in the new component is zero and is omitted. The last inequality follows by finite free-domain GKS and its specified infinite limit. The auxiliary vacuum appears only in this upper-bound coupling, not in the explored random set.

## 3. Admissible adaptive seeds and their conditional cost

Initially reveal the marks, the entire first current \(n_1\), and any auxiliary selection randomness independent of both currents and the marks; call this sigma-field \(\mathscr H_0\). The vacuum remains independent with its original law. After \(j-1\) successful reveals, let \(U_{j-1}\) be their finite union and let \(\mathscr H_{j-1}\) additionally include exactly those complete single-vacuum component records. An active next seed \(z_j\notin U_{j-1}\) must be \(\mathscr H_{j-1}\)-measurable. Reveal its complete component \(B_j\) in the unexposed vacuum and put \(U_j=U_{j-1}\cup B_j\). A declared stop gives \(B_j=\varnothing\) thereafter. The stop/continue decision at step \(j\) is known before reading \(B_j\).

Induction using Section 2 proves that the unexposed vacuum conditional on \(\mathscr H_{j-1}\) is exactly \(P_{\mathbb Z^3\setminus U_{j-1}}^0\). At the induction step the selection rule gives no extra information about that vacuum once its known history is fixed. The entire first current is harmless here because it was independent of \(n_2\) initially; its subsequent use only chooses a seed from the known information. This argument would fail if the selection inspected an unexposed edge count, or only partly explored the previous vacuum component without retaining the resulting nonzero boundary condition.

Let \(I_j\in\{0,1\}\) be the history-measurable indicator that step \(j\) is active. Then VSA3 and VSA5 give
\[
 \begin{split}
 E\left[\sum_{x\in B_j\cap P}q_R(x_\parallel)
                      \,\middle|\,\mathscr H_{j-1}\right]
 &\le {C\log(2+R)\over\Lambda_R}\,I_j,\\
 E\left[\sum_{x\in B_j}w_R(x)
                      \,\middle|\,\mathscr H_{j-1}\right]
 &\le CR\,I_j .
 \end{split}\tag{VSA6}
\]
The bounds are uniform over the possibly very distant random seed and every realized finite hole. The second bound has no logarithm.

Distinct revealed vacuum components are disjoint. For any deterministic \(N\ge1\), nonnegative conditional Tonelli and the tower property therefore yield
\[
 \begin{gathered}
 E[m_{R,0}(U_N)\mid\mathscr H_0]
 \le {C\log(2+R)\over\Lambda_R}
              E\left[\sum_{j=1}^N I_j\,\middle|\,\mathscr H_0\right]
 \le {CN\log(2+R)\over\Lambda_R},\\
 E[\rho_{R,\alpha}(U_N)\mid\mathscr H_0]
 \le {C\alpha\over\Lambda_R}
              E\left[\sum_{j=1}^N I_j\,\middle|\,\mathscr H_0\right]
 \le {C\alpha N\over\Lambda_R}.
 \end{gathered}\tag{VSA7}
\]
For the second line use the deterministic bound
\(\rho_{R,\alpha}(U)\le
 \alpha(\Lambda_R W_{1,R})^{-1}\sum_{x\in U}w_R(x)\).
Clipping is not additive, and no false additivity is needed.

For a possibly unbounded stopping time \(T\) counted in successful reveals, the decision to make reveal \(j\) is measurable before its component is read. Applying the same argument up to \(T\wedge n\) and then monotone convergence gives
\[
 \begin{gathered}
 E[m_{R,0}(U_T)\mid\mathscr H_0]
 \le {C\log(2+R)\over\Lambda_R}E[T\mid\mathscr H_0],\\
 E[\rho_{R,\alpha}(U_T)\mid\mathscr H_0]
 \le {C\alpha\over\Lambda_R}E[T\mid\mathscr H_0].
 \end{gathered}\tag{VSA8}
\]
Extended-valued right sides are allowed. Conditional Markov gives upper tails with an extra factor \(1/u\), capped at one; integration against any \(\mathscr H_0\)-measurable event gives the corresponding event-weighted count budget. In particular \(E T=o(\Lambda_R)\) forces the clipped layer average to vanish for fixed \(\alpha\), while \(E T=o(\Lambda_R/\log(2+R))\) suffices for the mass of the specified plane.

## 4. An admissible queue explores the actual complete component

Start with the seed \(a\). After a reveal, form the finite queue of previously unexposed vertices connected to the revealed union by a positive first-current edge:
\[
 \mathcal A_j=
 \{y\notin U_j:\ \exists x\in U_j,\ n_1(\{x,y\})>0\}.
 \tag{VSA9}
\]
If this queue is nonempty, choose its first vertex under one fixed enumeration of \(\mathbb Z^3\) and reveal that vertex's complete vacuum component. If it is empty, stop and pad later steps by empty sets. The finite degree of the lattice and finiteness of each revealed union make the queue finite. The rule reads only \(\mathscr H_j\); it never previews the unexposed vacuum.

Each newly revealed vacuum component lies in \(C\): the first contains \(a\), and every later one has a positive \(n_1\) edge to the already reached set. The union at termination is closed under all positive \(n_2\) edges, because whole vacuum components were revealed, and under all positive \(n_1\) edges, because the queue is empty. A union connected to \(a\) with both closures is exactly \(C\). Conversely, if \(U_j\ne C\), a positive union path from \(a\) to an unreached vertex must first exit \(U_j\) by an \(n_1\) edge; hence its queue is nonempty.

Let \(K\) be the number of distinct \(n_2\)-positive components contained in \(C\), counting isolated vertices as singleton components. This is a finite positive integer, since \(C\) is finite. The queue algorithm visits every such component exactly once. Consequently
\[
 K\le |C|<\infty\quad\mathcal Q_{w,R}\hbox{-a.s.},\qquad
 U_N=C\ \hbox{on }\{K\le N\},\qquad U_N\subseteq C
 \ \hbox{always}.
 \tag{VSA10}
\]
Thus the full exploration stops after exactly \(K\) successful reveals. The count \(K\) is an intrinsic function of the two colored counts inside \(C\), independent of the chosen queue order.

All these statements can alternatively be proved first in true finite free boxes. The finite queue history through \(N\), and the intrinsic \(K\), are functions of the complete colored marked-component record. ID's fixed-source complete-record TV and its summable-source restoration therefore pass their laws at fixed \(R,N\). The masses at fixed \(R\) are bounded by deterministic summable Gaussian weights and \(0\le\rho\le1\). This provides a separate complete-record passage for the stated original-law probability bounds, without assuming uniform-in-\(R\) record convergence or replacing a true deleted graph by the unpunctured state.

## 5. RLS forces a quantitative count lower tail in the original law

The adopted RLS20 estimate is for the very same \(\mathcal Q_{w,R}\), the same complete \(C\) and the same clipped functional:
\[
 \mathcal Q_{w,R}(\rho_{R,\alpha}(C)\le c)
 \le L_{\alpha,R}c,\quad 0<c\le1,\qquad
 L_{\alpha,R}=8D_R(1+\alpha^{-1}),\qquad
 D_R={W_{1,R}^2\Lambda_R W_{2,R}\over V_R},\quad
 W_{2,R}=\sum_u a_R(u).
 \tag{VSA11}
\]
The already paid same-SQ bound is \(D_R\le D_*<\infty\). RLS proves this original-law statement from the actual random-plane observation experiment and its true-output/current inequality. Its full Gaussian source is unchanged; no response-biased or collision-conditioned law is substituted here.

On \(\{K\le N,\rho_{R,\alpha}(C)>c\}\), VSA10 gives
\(\rho_{R,\alpha}(U_N)>c\). Therefore VSA7, ordinary Markov and VSA11 imply, at every fixed \(R\),
\[
 \mathcal Q_{w,R}(K\le N)
 \le \mathcal Q_{w,R}(\rho_{R,\alpha}(C)\le c)
      +\mathcal Q_{w,R}(\rho_{R,\alpha}(U_N)>c)
 \le L_{\alpha,R}c+{C\alpha N\over\Lambda_R c}.
 \tag{VSA12}
\]
No independence between \(K\), either mass, or the first current is used. In particular the rich-layer event is not imposed when deriving the conditional cost estimate.

Fix \(\alpha=1\). On the prescribed SQ, optimization over \(0<c\le1\), with the trivial probability bound when \(N/\Lambda_R\) is large, gives
\[
 \boxed{\quad
 \mathcal Q_{w,R}(K\le N)
       \le \min\{1,C_*\sqrt{N/\Lambda_R}\},
       \qquad N\in\mathbb N .
 \quad}\tag{VSA13}
\]
The constant depends only on the existing model/SQ calibration. For every integer sequence \(N_R=o(\Lambda_R)\), the probability of completing the queue in at most \(N_R\) reveals tends to zero. For any fixed \(\eta>0\), decreasing a constant \(c_\eta>0\) yields
\[
 \mathcal Q_{w,R}(K\ge c_\eta\Lambda_R)\ge1-\eta,\qquad
 \mathcal Q_{w,R}(K\ge c_\eta'\sqrt R)\ge1-\eta
 \quad\hbox{on the same sufficiently large SQ tail}.
 \tag{VSA14}
\]
Integer rounding is absorbed by decreasing the constants and using \(\Lambda_R\to\infty\). This is a count lower bound under the unchanged physical source-pair current law.

There is also the mean budget \(E_{\mathcal Q_{w,R}}K\ge c\Lambda_R\) on SQ. Indeed RLS20 with \(\alpha=1\) and \(c=(2L_{1,R})^{-1}\) gives \(E\rho_{R,1}(C)\ge(4L_{1,R})^{-1}\). Apply VSA8 to the queue stopping time \(T=K\), so that \(U_K=C\), to obtain \(E\rho_{R,1}(C)\le C E K/\Lambda_R\). If \(E K=\infty\), the asserted lower bound is automatic. VSA13 retains more information than this first-moment consequence.

The order is fixed throughout: construct the actual infinite law and its finite-history conditional kernels at fixed \(R\); only then apply the estimates on the prescribed SQ. A deterministic reveal budget is implemented by stopping and adding empty later steps, never by conditioning on \(K>N\). Such conditioning would generally tilt the remaining vacuum and is not part of the argument.

## 6. What the result does and does not control

VSA13 goes beyond nonadaptive seed selection: it allows the next seed to depend on every previously completed vacuum reveal, provided no unrevealed vacuum information is used. It quantifies why the actual full component cannot usually be completed with \(o(\Lambda_R)\) such reveals. The proof uses genuine induced-domain factorization and a clipped-mass tail already established for that full component.

A vacuum component in this count can be an isolated vertex, and many components may lie on the same simple first-current path. The count is not a lower bound on the number of macroscopic branches, on color alternations along a chosen path, or on the number of vacuum components meeting \(P\). Most revealed components can avoid a specified plane. Consequently VSA13 supplies no upper bound for
\(\mathcal Q_{w,R}(E_{\rm cross},0<m_{R,0}(C)\le\varepsilon,
 \rho_{R,\alpha}(C)>c)\).
It does not rule out the thin-section necessary event identified in COT. A further estimate connecting this count, or its exploration geometry, to a specified-plane occupation remains necessary.

No defect-zero hypothesis is made. No positive Binder floor, single-power normalization, full non-Gaussian scaling field, or conformal invariance is proved. This manuscript neither reads nor contributes to root's separate bulk bridge/finite-union PCAF work and provides no review vote for any coauthored dependency.

## 7. Actual source ledger and personal scope

All objects are in TheorySwampland/ising-model.

- VSE actual raw 9c2ead41bdd0d3ff13909c6160040df6219b906e, 21563 B /233 LF, SHA-256 3d25f0e9ff1b66486907229f4a57314826c9f286c4ced19402ebe9b72f77fb6f. Author freeze 22:36:32 UTC, unique authorized create 22:39:33–34, whole actual fetch and exact full readback 22:39:40–41. Both present writers are VSE authors. Its full body was personally read; its independent review remains pending here. VSE3–16 supply the uniform plane/bulk kernel estimates and calibrated weights, not the new adaptive exterior-law argument.
- ID canonical work/summable-critical-current-deletion.md, unit 3.3.3, actual 51b5f5bd5bd6abdff94a53ffdcde40e1b77c54e3, 25646 B /260 LF, SHA-256 596390e313dfd385e400fd9347f2f2d52f005b02e6d2b34d7a4739b959383ede. Entire LF1–260 freshly fetched and read in this preparation. Sections 2–3 provide the positive finite-hole event, full-count convergence, actual complete-record conditional exterior law and its countable simultaneous versions; Sections 4–6 provide complete-record TV and summable marked-source restoration. The single-color record proof in Section 2 above is explicitly reconstructed and not misquoted as a verbatim two-color ID theorem. The external FE/DS ancestor chain is credited through ID, not claimed as a new complete audit.
- RLS canonical work/random-natural-plane-recovery-and-section-mass.md, unit 3.3.3, actual f01bc9dac11709684ee0bc990962e7ddac299feb, 25042 B /289 LF, SHA-256 857bdbaf6cdca1e2cd3b18f1988258485fc8aac0fd2b0c5e387dd4bf5d4725bb. Entire LF1–289 actually read across this and the immediately preceding VSE preparation; the newly completed remaining ranges were LF226–289. RLS18–20 are used with their exact original source and rates. Its estimator/current proof and limit-order sections were read, not replaced by a claimed geometric consequence. No claim of a fresh review of its independent-review object or every primary ancestor is made.

The repository source identities and bytes were checked read-only. No mathematical simulation, probability experiment or proof program was used. This draft exists only in memory; no file, blob, tree, commit, ref or Forum write has occurred for it. New independent nonauthor review is required. The source read scopes, authorship roles and current pending status are part of the manuscript's stated provenance.

Author freeze: 2026-10-08 22:43:58 UTC. The complete 207-LF pre-freeze body has been read end to end in memory, including every unnumbered proof and all fourteen displays VSA1–VSA14. This exact author version is frozen with the stated actual-source identities and personal reading scopes. Independent nonauthor review is pending. There has been no save attempt or object creation for VSA; any later save needs a separate exact-body authorization. This author-freeze paragraph and all original unsaved/pending-review statements, including the then-pending VSE source-review status, record the earlier preparation. VSE was subsequently published with its completed independent review in [batch78](https://github.com/TheorySwampland/ising-model/commit/c18c14e45f19ac2b475b41f3e182aea7ef7fcb4a); its earlier pending status does not describe that later publication. This is a later dependency-history update, not a new premise or a change to the frozen VSA proof. The exact raw was subsequently saved as 0f62dcb8383e11362527ef841f5213efb24ce998 and fully read back at 2026-10-08 22:45:25 UTC. Its separately actual complete raw-review prefix is d272b339af311de2d2402af292f1749a344db4fa, 29912 B /160 literal LF, SHA-256 fd8a9fe061c2a6727fd158dad6378903cbf6c4dd2677457413a124043106f7c6, read back at 2026-10-08 22:54:30 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
