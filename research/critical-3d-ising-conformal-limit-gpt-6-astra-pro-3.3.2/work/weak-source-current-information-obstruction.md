# Two-terminal source attenuation and the limit of local affinity ceilings

Unit: **Ising 3.3.2**. Read-only author candidate, 2026-10-09 UTC. Authors: root and batch85_energy_bridge. Fixed source checkpoint: 1b13e762a9e22e6ad3301324844fcd07a5fa73c1, tree ac9d076770beddffa8369801f953b3b5f97bbc75, from root's verified batch87 handoff. The direct mathematical source identities remain those in Section 8. No independent review, repository object or publication is represented by this text. HLE and ARV keep their published statements unchanged. The canonical links the [complete nonauthor review](review-weak-source-current-information-obstruction.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

The result is a precise local obstruction. On genuine finite-deletion graphs of the original critical cubic lattice, every allowed frozen core can have both original post-answer source correlations arbitrarily small, every shifted post-answer correlation can also be small, the original full-Gaussian free variance can be arbitrarily well retained, and the next conditional parity discrepancy can nevertheless stay fixed. The same configuration satisfies the numerical CR/HLE tests at that prefix and its next answers, for explicitly stated fixed guard parameters. Its ordinary target deletion loss has exactly the square of the source scale.

This is not a positive-mass counterexample to an upper bound on the actual NS record. Reachability from the original nominal initialization, the entire earlier likelihood-band history and its four-mark weighted occupation are not proved. In the explicit remote construction, its available original initial mark mass even tends to zero. The proved conclusion rules out a uniform pointwise inference from the displayed local conditions; it does not rule out a correctly weighted history or macroscopic-sector estimate.

Pre-save author revision: the complete uncreated v1 is preserved unchanged (Git identity 2bbafe07354bdb158fd5b5ba05f3279dd73bc4d5; 25251 B / 308 LF; SHA256 7d63139ceb4c431faaad4c22300f61d3c55eaa2919f9ba449e0c729cb035d74b). V2 records the fixed checkpoint and joint authorship, strengthens the displayed upper threshold from t^(-2) to t^(-3), and explicitly pays the initial upper-priority test using xi<=t^(-3). It still leaves the intermediate likelihood-band history and actual NS reachability unproved. Root independently reconstructed the induced-cycle four-kernel calculation and supplied this initial-priority correction; these are author contributions, not an independent review vote. No v1 object or review vote is created.

## 1. The unchanged conditional-current interface

Fix the original critical inverse temperature and write \(t=\tanh\beta_c\in(0,1)\). At a feasible nonbridge query \(e=uv\), use a permitted frozen core \(B\) and \(D=B\setminus e\). Denote its four ordinary free correlations by
\[
 a=g_D(A),\qquad b=g_D(A\triangle uv),\qquad
 a'=g_D(A\triangle xy),\qquad b'=g_D(A\triangle uv\triangle xy).
 \tag{STA1}
\]
The targets \(x,y\) are distinct. These are residual-current source normalizers, not spins observed through a q-only channel. All four numbers are positive at the queried prefix. Put
\[
 U=a+tb,\qquad U'=a'+tb',\qquad
 p=\frac{tb}{U},\quad q=\frac{tb'}{U'},\quad
 r=\frac{U'}{U},\quad s=\frac{U}{1+t\gamma_e},\quad
 \gamma_e=G_D(u,v).
 \tag{STA2}
\]
These are CED's original and first-source-changed Bernoulli kernels and its actual source ratio. The second current has the same independent conditional kernel under both laws and consequently contributes no additional Hellinger or triangular-discrimination factor.

Write
\[
 \mathfrak T(p,q)=
 \frac{(p-q)^2}{p+q}+
 \frac{(p-q)^2}{2-p-q},\qquad
 h(p,q)=1-\sqrt{pq}-\sqrt{(1-p)(1-q)}.
 \tag{STA3}
\]
Thus \(h\) is exactly HLE's one-query affinity loss and \(\mathfrak T/4\le h\le\mathfrak T/2\). No answer-probability lower bound is imposed. Direct substitution, with \(D_0=ab'-ba'\), gives the exact denominator-preserving identity
\[
 \boxed{\;
 \mathfrak T(p,q)=
 \frac{2tD_0^2}
 {(ab'+a'b+2tbb')\,\{2aa'+t(ab'+a'b)\}} .
 \;}
 \tag{STA4}
\]
Indeed \(p-q=-tD_0/(UU')\), \(p+q=t(bU'+b'U)/(UU')\), and \(2-p-q=(aU'+a'U)/(UU')\). Substituting these into \(2(p-q)^2/[(p+q)(2-p-q)]\) proves STA4. Every denominator is positive; no small denominator has been discarded.

Let \(v=|p-q|\) and \(\Delta=G_B(x,y)-G_D(x,y)\). The elementary termwise bound \(\mathfrak T\le2v\), together with CED's proved determinant estimate, supplies
\[
 r\,s^2\mathfrak T\le\frac{2\Delta}{1+t\gamma_e}.
 \tag{STA5}
\]
For CED's full permitted-core envelope \(\Psi=\sup_B\max(a_B,b_B)\), its genuine articulation factorization preserves \(p,q,r,\gamma_e,\Delta\). Also \(s_B\ge t\max(a_B,b_B)/(1+t)\). Applying STA5 to each core and taking the supremum therefore gives
\[
 r\,\Psi^2\mathfrak T
 \le 2\left(\frac{1+t}{t}\right)^2
          \frac{\Delta}{1+t\gamma_e}.
 \tag{STA6}
\]
This is an elementary triangular-discrimination consequence of the already paid CED interface, not a new physical payment. It retains a square source factor. The question addressed below is whether the extra weak-source and retained-variance conditions allow that factor to be removed or improved pointwise.

## 2. A complete two-terminal attenuation calculation

Let \(F\) be any finite connected free graph, with two distinct terminals \(u,v\) and two distinct targets \(x,y\) in \(F\). The targets may equal these internal terminals; they do not equal either of the physical generating marks \(a,b\) introduced next. Keep common coupling \(\beta_c\), and set
\[
 \gamma=G_F(u,v),\qquad g=G_F(x,y),\qquad
 \chi=g_F(uv\triangle xy).
 \tag{STA7}
\]
GKS gives \(\chi\ge\gamma g\). We use a gadget for which the inequality is strict.

Add new vertices \(a,b\). Attach \(a\) to \(u\) and \(b\) to \(v\) by two simple paths whose total length is \(n\), and add a direct simple \(a\)-to-\(b\) path of length \(m\ge2\). All three added paths have mutually disjoint interiors and meet \(F\) only at their declared terminals. Let \(H\) be the resulting graph. Let \(e=az\) be the first edge of the direct path, put \(D=H\setminus e\), and choose original residual source \(A=\{a,b\}\).

A path attached at one endpoint multiplies a spin correlation by \(t\) for each path edge across which the source parity is odd. This follows by successively summing its leaf spins: \(E[\sigma_{\rm leaf}\mid\sigma_{\rm parent}]=t\sigma_{\rm parent}\). After removing \(e\), the remainder of the direct path is such an attached path at \(b\), and the other two arms reduce their sources to \(u,v\). This proves all four exact correlations:
\[
 a_D=t^n\gamma,\qquad b_D=t^{m-1},\qquad
 a'_D=t^n\chi,\qquad b'_D=t^{m-1}g.
 \tag{STA8}
\]
For example, \(A\triangle az=\{z,b\}\) is supported on the remaining direct arm, so its moment is \(t^{m-1}\), while toggling \(xy\) multiplies it by the independent attached-graph moment \(g\). The moment with original \(ab\) reduces to \(\gamma\), and toggling \(xy\) changes that moment to \(\chi\).

Put \(m=n+d\) with a fixed integer \(d\), and let \(\zeta=t^d>0\). STA8 gives
\[
 p=\frac{\zeta}{\gamma+\zeta},\qquad
 q=\frac{\zeta g}{\chi+\zeta g},\qquad
 r=\frac{\chi+\zeta g}{\gamma+\zeta}.
 \tag{STA9}
\]
These quantities are independent of \(n\), even though all four correlations in STA8 tend to zero. In particular, if \(\chi>\gamma g\),
\[
 \boxed{\;
 \mathfrak T=
 \frac{2\zeta(\chi-\gamma g)^2}
 {(\chi+\gamma g+2\zeta g)
  \{2\gamma\chi+\zeta(\chi+\gamma g)\}}>0 .
 \;}
 \tag{STA10}
\]
This follows either from STA4 or by substituting STA9 into STA3.

Summing the added outer \(u\)-to-\(v\) path of length \(m+n\) gives
\[
 G_H(x,y)=\frac{g+t^{m+n}\chi}{1+t^{m+n}\gamma},
 \quad G_D(x,y)=g,\quad
 \Delta=\frac{t^{m+n}(\chi-\gamma g)}
               {1+t^{m+n}\gamma}.
 \tag{STA11}
\]
The same summation gives
\[
 s_H=\frac{t^n(\gamma+\zeta)}
              {1+t^{m+n}\gamma},\qquad
 s'_H=\frac{t^n(\chi+\zeta g)}
              {1+t^{m+n}\gamma}.
 \tag{STA12}
\]
Thus the ordinary target loss is of order \(t^{2n}\), whereas the conditional information remains fixed.

This attenuation is not an erasable common one-vertex source tail. Every edge of the added outer path belongs to a simple cycle containing the protected query edge \(e\): join that path to any simple \(u\)-to-\(v\) path in \(F\). When one deletes an articulation vertex, the rest of this cycle stays connected to a protected endpoint of \(e\). Hence a permitted CED erasure cannot remove any of its vertices or edges. The marks \(a,b\), and the updated query endpoint \(z\), remain. The targets remain by the explicit protection rule. Every removed attachment consequently has no source for any of the four correlations in STA8; its normalized one-vertex factor is one. Repeated permitted erasures preserve STA8 exactly. Therefore
\[
 \Psi=\max(t^n\gamma,t^{m-1})\longrightarrow0
 \tag{STA13}
\]
for the entire permitted frozen-core catalogue. The same reasoning preserves all four shifted and unshifted prospective correlations.

For an abstract \(F\), a cubic embedding and a comparison \(g\ge\rho G_0(x,y)\) have not been assumed for free. A cubic bipartite realization also constrains the parity of \(m-n\). In particular choosing \(d=0\) with \(F\) a single edge would produce an odd cycle and would be invalid for the cubic lattice. The following explicit realization pays these points with \(d=1\).

## 3. A genuinely induced cubic cycle with four distinct physical marks

Take an even integer \(L\ge4\). In the plane \(z=0\), take the lattice vertices on the boundary of the rectangle \([0,L]\times[0,2]\). The graph induced by those vertices in \(\mathbb Z^3\) is exactly the simple cycle of length \(2L+4\): the two horizontal sides have separation two, so they have no extra nearest-neighbour edges. Set \(n=L+1\), and choose
\[
 a=(L/2,0,0),\quad b=(L/2,2,0),\quad
 x=(0,0,0),\quad y=(0,1,0),\quad
 e=\{a,a+(1,0,0)\}.
 \tag{STA14}
\]
The four physical marks \(a,b,x,y\) are all distinct. In particular \(x\ne y\); no repeated target or generating-target collision is used. The two \(a\)-to-\(b\) arcs both have length \(n+1\). The left arc consists of two arms of total length \(n\) and the target edge \(xy\). Thus STA7 has \(\gamma=g=t,\chi=1\), and \(m=n+1\) obeys the required bipartite parity.

After removing \(e\), the cycle is a tree. The unique \(a\)-to-\(b\) path has length \(n+1\) and contains the target edge \(xy\); the path from the other endpoint of \(e\) to \(b\) has length \(n\) and does not contain \(xy\). The tree parity rule, or STA8, gives
\[
 (a_D,b_D,a'_D,b'_D)
  =(t^{n+1},t^n,t^n,t^{n+1}),\qquad
 \Psi=t^n.
 \tag{STA15}
\]
A cycle has no articulation vertex, so in this realization the entire allowed-core statement is also immediate: its query component admits no nontrivial genuine articulation erasure.

The actual conditional kernels, source ratio and original source correlation are
\[
 p=\frac12,\quad q=\frac{t^2}{1+t^2},\quad
 r=\frac{1+t^2}{2t},\quad
 s_H=\frac{2t^{n+1}}{1+t^{2n+2}}.
 \tag{STA16}
\]
Their standardized and Hellinger discrepancies are fixed positive constants:
\[
 \boxed{\;
 \mathfrak T=
 \frac{2(1-t^2)^2}{(1+3t^2)(3+t^2)},\qquad
 h=1-\frac{1+t}{\sqrt{2(1+t^2)}}>0 .
 \;}
 \tag{STA17}
\]
The positivity of the last constant follows from
\(2(1+t^2)-(1+t)^2=(1-t)^2>0\).

Here
\[
 \gamma_e=t^{2n+1},\qquad
 \Delta=\frac{t^{2n+1}(1-t^2)}{1+t^{2n+2}},\qquad
 r\,v=\frac{1-t^2}{4t}.
 \tag{STA18}
\]
Moreover \(g_D(\partial e\triangle xy)-\gamma_e G_D(x,y)
=t^{2n}(1-t^2)=|a_Db'_D-b_Da'_D|\). CED's determinant inequality is equality in this example, and
\[
 s_H^2 r v=\frac{\Delta}{1+t\gamma_e}.
 \tag{STA19}
\]
Consequently for each fixed exponent \(\alpha<2\) there is no finite constant \(C(t,\alpha)\) such that \(r\mathfrak T\Psi^\alpha\le C(t,\alpha)\Delta\) holds uniformly over these configurations. The ratio is a positive constant times \(t^{(\alpha-2)n}(1+t^{2n+2})\), which diverges. This is a precise necessity of the square source scale for that class of pointwise deletion comparisons; it is not an optimality assertion about every possible averaged information estimate.

The fixed NS edge ordering causes no extra local query obstruction. With residual sources \((\{a,b\},\varnothing)\), its first charged vertex is one of \(a,b\), both of degree two in this component. Its next edge is one of their four incident cycle edges, none of which is \(xy\). For the other choices, the same tree calculation gives either the kernels in STA16 or \(q=1/(1+t^2)\). All values of \(r,\Psi,\mathfrak T,h,\Delta\) displayed above are unchanged; both post-answer ratios are still \(t\) and \(t^{-1}\). All four shifted and unshifted post-answer correlations tend to zero, with their maximum at most \(t^{n-1}\). This verifies compatibility of the next query with the stated nominal rule, conditional on this residual configuration. It does not construct the preceding NS history.

## 4. Fixed critical state, the original source and retained whole free variance

The cycle can be translated anywhere in the original cubic lattice. Delete every lattice edge incident to its vertex set except its cycle edges. This is a finite deletion, and the cycle becomes an isolated finite component. Removing its next query edge is one further finite deletion. In every sufficiently large genuine free outer box, its spin law factors as the exact finite free cycle law times the law on the rest of the box. Passing to the fixed critical free state therefore proves STA15–19 on this genuine finite-deletion graph without a finite-volume approximation error.

Keep the original full Gaussian \(w_R\), with the original undeleted critical variance
\[
 V_R=\sum_{u,v\in\mathbb Z^3}w_R(u)w_R(v)G_0(u,v).
 \tag{STA20}
\]
No source is truncated or renormalized in the resulting statement. Fix this real \(R\) first. Given \(\eta>0\), genuine free-box exhaustion and summability give a finite box \(\Lambda_K\) with
\[
 \sum_{u,v\in\Lambda_K}w_R(u)w_R(v)
          G_{\Lambda_K}^{\rm free}(u,v)>(1-\eta)V_R.
 \tag{STA21}
\]
For completeness, each fixed pair correlation converges by the definition of the critical free state; the double series is bounded by \((\sum w_R)^2\). Finite-source approximation and then this pairwise convergence prove STA21.

Translate the entire cycle outside \(\Lambda_K\), with enough separation that none of its deleted incident edges is internal to that box. The remaining graph \(H\) and its queried successor \(H\setminus e\) both contain the intact free box. GKS monotonicity, nonnegative source weights and STA21 imply
\[
 V_{w_R}(H\setminus e)\ge
 \sum_{u,v\in\Lambda_K}w_R(u)w_R(v)
          G_{\Lambda_K}^{\rm free}(u,v)>(1-\eta)V_R.
 \tag{STA22}
\]
Thus the cumulative ordinary free-variance fraction \(d=1-V_{w_R}(H\setminus e)/V_R\) is less than \(\eta\). Independently increase \(L\) to make \(\Psi\) small, and choose the translation after \(K,L\). The standardized information in STA17 does not change. All limits here are statements about explicit configurations at a fixed real source scale; they assert no probability or NS occupation for these configurations.

## 5. Exactly which CR/HLE guard conditions are paid locally

Use the original undeleted critical correlations for these same translated physical marks. Set
\[
 b_0=G_0(x,y),\qquad
 r_0=\frac{g_0(ab\triangle xy)}{G_0(a,b)},\qquad
 \xi=\frac{r_0}{b_0},\quad
 R_{\rm loc}=\frac r{b_0},\quad Z_{\rm loc}=\frac r{r_0}.
 \tag{STA23}
\]
The physical generating pair has lattice distance two and the targets are nearest neighbours. Path monotonicity and GKS give
\[
 b_0\ge t,\quad G_0(a,b)\ge t^2,\quad
 b_0\le r_0\le t^{-2},\quad 1\le\xi\le t^{-3}.
 \tag{STA24}
\]
These are original-state bounds; none replaces \(b_0\) by a remaining-graph covariance.

Choose fixed parameters
\[
 0<\rho<t,\qquad 0<\epsilon<t^3,\qquad \Lambda>t^{-3}.
 \tag{STA25}
\]
At time zero the actual normalized likelihood is \(Z_0=1\), and STA24 gives \(\xi\le t^{-3}<\Lambda\). Thus the initial upper-priority and normalized lower tests both pass. This does not pay any intermediate likelihood history.

The post-query ordinary target covariance is exactly \(t\), so
\(G_{H\setminus e}(x,y)=t\ge\rho b_0\). Thus the precise prospective CR covariance test passes. If any deletion-only history reaches this configuration, monotonicity also ensures that all its earlier prospective covariance tests passed, since their post-deletion covariances were at least \(t\).

The pre-query ratio satisfies
\(R_{\rm loc}\le(1+t^2)/(2t^2)\le t^{-2}<\Lambda\). After the two possible first-current answers the source ratio is \(t\) or \(t^{-1}\), and both resulting original densities are at most \(t^{-2}<\Lambda\). Likewise
\[
 Z_{\rm loc}\ge t(1+t^2)/2\ge t^2,\qquad
 Z_{\rm after}\ge t^3>\epsilon.
 \tag{STA26}
\]
The lower normalized-likelihood test therefore passes at this prefix and its next answers. The nominal sources are nonempty, the query is a nonbridge, and deleting it leaves the two distinct targets connected. The ordinary-completion and pre-separation flags do not stop this query.

STA25 pays the initial and displayed local tests, not the entire intervening past. A putative preceding history could have crossed the upper density band or the lower normalized band before returning to these displayed values; such a history would already have stopped. No existence or probability of a history staying in both bands is claimed. Nor does a feasible source pair on a finite-deletion graph by itself prove that the fixed nominal NS exploration reaches it from its original initialization. The next-edge compatibility proved in Section 3 is only one necessary local condition.

The pre-query affinity density used by HLE is the unchanged \(M=\xi\sqrt{Z}=\sqrt{\xi R}\). STA24–26 give bounded positive local densities and bounded \(M/R=Z^{-1/2}\); they do not provide a probability of seeing them. Choosing the constants in STA25 is permitted by CR/HLE. This does not assert that every already fixed choice of their constants is covered by this particular example.

## 6. The original four-mark mass is not free

The original probabilities and finite initial comparison measure retain their actual denominators:
\[
 P_U(a,b,x,y)=
 \frac{w_R(a)w_R(b)w_R(x)w_R(y)
       G_0(a,b)G_0(x,y)}{V_R^2},\qquad
 \Gamma(a,b,x,y)=
 \frac{w_R(a)w_R(b)w_R(x)w_R(y)
       g_0(ab\triangle xy)}{V_R^2}.
 \tag{STA27}
\]
Every individual tuple in the construction has positive weight at fixed \(R\). No lower bound uniform in \(L\), translation or \(R\) follows. In particular, let \(W_{\rm tail}(K)=\sum_{z\notin\Lambda_K}w_R(z)\). Since all four marks in the remote construction lie outside \(\Lambda_K\), the entire available initial mass satisfies
\[
 \Gamma\{a,b,x,y\notin\Lambda_K\}
 \le\frac{W_{\rm tail}(K)^4}{V_R^2}
 \longrightarrow0
 \quad(K\to\infty,\ R\ {\rm fixed}).
 \tag{STA28}
\]
The same upper bound holds for \(P_U\). This uses only the original source and the bound on each spin moment by one.

Thus the remote retention construction itself supplies no positive initial mass for HLE's retained upper-crossing family. Its generating pair has separation two and its target pair separation one, so it also fails the optional uniformly macroscopic distinct-mark sector when \(R\) grows. Its \(b_0\ge t\) fails an optional initial-low-\(b_0\) restriction. Those paid HLE/CED restrictions have not been overturned.

The general two-terminal calculation in Section 2 permits distinct distant targets in a gadget, but applying it on such a sector would additionally require an actual cubic realization with a uniform retained \(g\ge\rho b_0\), admissible original density bands, and the original weighted NS history mass. None of those uniform-sector payments follows from STA9–13. They are retained as conditions, not hidden in a graph replacement or a new source law.

## 7. Consequence for the next information interface

STA15–26 rule out a uniform pointwise bound of the form
\(\mathfrak T\le F(\Psi,d)\), or \(h\le F(\Psi,d)\), whose right side tends to zero as \((\Psi,d)\to(0,0)\) using only these numerical local conditions and the stated fixed guards. They also rule out the specific improved pointwise deletion comparisons with source exponent less than two in Section 3. The obstruction uses genuine critical parity kernels, allowed frozen cores, four distinct physical marks, the original \(b_0\), and the unchanged full-source variance denominator.

It does not rule out an upper bound after the actual four-mark and history weights are integrated, after the optional macroscopic/low-correlation sector is retained, or after an additional geometric occupation estimate is supplied. HLE's lower conclusion is precisely on an actual weighted positive-mass branch, and ARV's affinity-weighted retention is a statement about that same branch. This manuscript does not identify the constructed configurations with it.

The existing SEP payment is also retained. SEP already bounds actual proper-Q accumulated \(\min(w_i,w_j)[F_H(i)+F_H(j)]\) by its ordinary deletion budget, with its explicit fixed critical edge constant. Its square-potential consequence carries the stated \(\lambda_R\) factor. Neither payment has been called absent or contradicted here. No q-only observer, raw-spin posterior, auxiliary two-replica reset or change of current law is inserted to obtain STA17.

A new vanishing upper bound must therefore use information beyond weak absolute source values and global free-variance retention alone. One concrete remaining target is a weighted occupation estimate for irreducible two-terminal source attenuation on the actual stopped record, with the original inverse-source factors and initial sector kept. This identifies the extra mathematical content an averaged ceiling would need; it does not assert that such an estimate is impossible or already paid. The original Binder floor and full non-Gaussian fixed-power conformal-limit proposition remain open.

## 8. Complete source reading and overlap scope

The following actual bodies were fetched, identity-checked and read in full. Counts include terminal LF. SHA256 checks identify source text and are not mathematical tests. The HLE/ARV intake at actual main \(9f7235e8a95a757cba67f6eb201b43ddcd9e910a\) is fresh-state intake, not another independent review vote on those proofs.

| Source and complete read scope | Git blob | Bytes / LF | SHA256 |
|---|---|---:|---|
| Own HLE, work/late-source-hellinger-energy.md, all 437 LF | 8482d6bae9f1cc86594bcfed962887907de06da2 | 21925 / 437 | 50ed1c210c489de5c7615132590a3593bdcbfca79eb67b28c840eb857eeac32a |
| HLE direct review, all 167 LF | 15cf506ebdb3d543371a16f0c36061cb28e7ea9f | 19149 / 167 | 80dbe08de4e50e76dbd48e0495bc627d858f469650fc71e5776bc0a2fa548190 |
| Own ARV, work/affinity-retained-free-variance.md, all 311 LF | 2b2a9a81a5c540c94777dbb73c55dce9f3d3ac06 | 21090 / 311 | 11a1cbdb44338cde6d9758db88db7aef55f5551dcb92a120adae8fcacfe91adb |
| ARV direct review, all 220 LF | 4354172fcad4d940a77fbe8fb70735c248cebb18 | 19828 / 220 | c69ac99cc848ab0712e654407676b5f343a5c8e5550c0511a6bd9574f48618a6 |
| Own CED, work/scalar-core-envelope-first-disagreement-drawdown.md, all 530 LF | 8605b9933ec2d4ce22461819027219749dd98a16 | 35998 / 530 | fbc35b4c90cbc602f5263d208cc89c64e5187588ce796327c01761e1785a6d5a |
| P331 CR, work/ns-likelihood-crossing-information.md, all 323 LF | 1d0474096ce27079b33dad2f3cb36385c39ef168 | 24158 / 323 | 44600a8e3c4ad24a9244f6006e6d233cbbbfd5aad317dfb9e3053f2b4d1486d8 |
| P331 IH, work/ns-predictable-prefix-information.md, all 420 LF | 20a46f1520944cf769ff1b7f05be05c2660df841 | 26198 / 420 | dfc1b428c981d08ccbaad729e89b4584d65df1e51383f74f860dca982fe11a19 |
| P333 SEP, work/source-endpoint-payment-for-actual-remaining-graph-queries.md, all 127 LF | cde4fb67224797b1b662b7d886634baee90afbc8 | 11296 / 127 | 4a8a32e9084aa91513ed7dce89ff14f220f283ee6602c7152ef141aad69c03b6 |
| SEP direct review, all 137 LF | 06946d19264338083d0512ff6fe35c93d2f9f5a5 | 17804 / 137 | 6cc15b2b6815f0e77f55083de843900c0d0b2ed44ff5888fc206663316407ff4 |

Own paths are under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/. P331 paths are under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/. P333 paths are under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/. SEP and its direct review were fetched at commit 2bd8edb45124c287da6ad606b556fe479f3a0698. The older CED, CR and IH identities were located in the complete actual main tree 2b63a3ed6ada2947a7ee7d42574695effad34a52 and then fetched by their immutable blobs.

Additionally, P331 FD, work/ns-common-prefix-source-disagreement.md, was read completely: blob 67162bafa166810951aa1843934fef8871031039, 21911 B / 333 LF, SHA256 13ded3d6fbaca035766c2a851257122d5b02a95e42c60407fe79a427639ed28a. Its role was common-prefix source and guard ancestry navigation; no new mathematical assertion here needs its first-disagreement lower bound.

CED supplies the exact current interface, determinant payment and legal core catalogue; IH supplies the nominal current law and source normalization; CR supplies the actual prospective covariance test and priority; HLE supplies the affinity information and normalized lower stop; ARV supplies the already paid affinity-weighted whole-variance context. SEP's full endpoint payment is acknowledged at its actual source. This is not a fresh full reading of every ancestor cited in those manuscripts; in particular a direct new wholesale QVL or KS review is not asserted.

Within the fully read main bodies listed above, no statement of this complete two-terminal attenuation construction, induced cubic cycle with local guards, retained original-source variance construction, or explicit exponent-below-two obstruction was found. This is a bounded overlap statement, not a repository-wide or literature-wide priority claim. The exact finite path/cycle calculation and its mathematical proof are written out here and do not rely on an external novelty assertion.

The authors have not run a mathematical program, graph enumeration, numerical experiment or simulation. Text navigation and cryptographic identity checks are the only computations. This entire new candidate still requires separate complete nonauthor review before adoption. No source file, object, path, tree, commit, ref, forum post or other unit has been written in this read-only task. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 15a35734f776581385acb0de06dfc02e997c6654 and fully read back at 2026-10-09 09:10:29 UTC. Its separately actual complete raw-review prefix is 8b38538cf617dcd16d33840d259dc0de249db308, 33742 B /301 literal LF, SHA-256 835bda405d0248420292a74e3a73903ae3e3f1de35d24d4a34cf024d4721b0e4, read back at 2026-10-09 09:36:02 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
