# Forest calibration of shared-current avoidance costs

2026-10-08 UTC. Scratch author-side finite calculation by foundation_audit, Ising 3.3.3. The frozen PL, CI and PC objects are unchanged. This note applies the published SC identities to forests and then to the already credited NT/TB tree family. It supplies no new critical-cubic average bound.

## 1. Exact inputs and attribution

The main identities used here have the following source boundary.

| Source | Exact object | Reading and use |
| --- | --- | --- |
| Same-unit published SC, shared-current-avoidance-affinity | Commit 84be39b1ff138f463055724155c0ae7b0e2f6a8a, blob f5c8ac9e0049df5933a22a5f29b71f324e213ddf | This branch is author-side for SC. The published exact object was fetched, locally rehashed, and compared with the complete previously authored frozen v2. Its sole difference is the announced carriage-return repair in the partition-definition typography. All avoidance measure identities are unchanged. |
| peer 3.3.1 source-averaged-current-transfer | Blob edbc0fe9b40466c788cbda2c66021c358ae8aa7a at 544dd1b0ef02e31d46094f32e09abb2e2819636d | Complete main previously read for SC. Section 4, equations (14)–(18), freshly reread here: original forest correction, positive fourth-defect cavity formula and the already proved forest averaged bound. |
| peer 3.3.2 NT and TB | NT 4ecd4d23b52fc9326c8d4e9a282d04e1aca5e241; TB 8a52acf6efb56a6af44759c9657bb9befb4802f7, at b8490728fd7e6368fde0f9ba0a750b19ee18b92c | Both complete mains read. The tree family, source mixture and odd-path prediction coefficient are old. |
| Adjacent PC v2 | positive-tree-full-prediction.v2.md, SHA256 a05e9e05ccf883e5600038d6b421a38c416e6f5afb92ea09cb144574d84a0d92 | Separate author-side manuscript under independent review; used for the intermediate positive-\(T\) coefficient. PC19's full-\(C\) coefficient is independently checked below from the old forest formulas. |
| Earlier scratch capacity audit | capacity_audit/route-memo.md, A19–A20 | Its connected-tree prediction/hit equality was already explicit. It is rederived below, including the HP partition-ratio explanation; no new general HP theorem is claimed. |

This is a source-specific application, not a global priority claim. In particular, the forest inequality \(A\le(1+t_{\max})\delta\) was already proved by the older source-averaged transfer note. The work below does not repackage it as a new bound or extend it to cyclic graphs.

## 2. Shared-current costs on a uniform-coupling forest

Let \(G\) be any finite forest, with the same finite coupling \(J\ge0\) on every present edge and unchanged nonzero nonnegative source \(w\). All ordered endpoint pairs retain their original weights \(w_aw_bG_{ab}/V\), including repeated physical roots. Define

\[
 t=\tanh J,\qquad s=\sech J,\qquad q=1-s.
 \tag{PF1}
\]

Use the published SC notation:

- \(\delta\) is the original two-sourced-current physical joining probability;
- \(A=\Pr(C\cap C'\ne\varnothing)\) for two independent full sourced-plus-vacuum components;
- \(\rho\) is SC's shared-current intersection probability;
- \(\varepsilon_C=\rho-\delta\);
- \(\mathcal D_C=2\rho-A-\delta\) is SC's nonnegative squared avoidance difference.

Let \(\nu_2\) be SC's unnormalized original two-sourced avoidance measure on ordered disjoint connected vertex sets \((B,D)\), and put \(U=G\setminus(B\cup D)\). Its partition ratio and common-set likelihood difference are

\[
 r(B,D)=\frac{Z_G Z_U}{Z_{G\setminus B}Z_{G\setminus D}},
 \qquad
 h(B,D)=1-\frac1{r(B,D)}.
 \tag{PF2}
\]

SC proves, with these **unnormalized** masses,

\[
 \varepsilon_C=\sum_{B\cap D=\varnothing}\nu_2(B,D)h(B,D),
 \qquad
 \mathcal D_C=\sum_{B\cap D=\varnothing}\nu_2(B,D)h(B,D)^2.
 \tag{PF3}
\]

No conditioning by \(1-\delta\) is needed, so the zero-avoidance-mass case is included without a zero quotient.

On a forest, the vacuum current partition is exactly
\(Z_H=\prod_{e\in E(H)}\cosh J\): empty parity is the unique parity configuration. In (PF2), all factors cancel except edges running directly between \(B\) and \(D\). Two disjoint connected sets in a forest have at most one such edge. If there were two, their two internal connecting paths would create a cycle. Consequently

\[
 r(B,D)=
 \begin{cases}
  1,&\text{there is no edge between }B,D,\\
  \cosh J,&\text{there is one such edge},
 \end{cases}
 \qquad
 h(B,D)\in\{0,q\}.
 \tag{PF4}
\]

All statements concern the common set coordinates of SC's measures. They do not identify a conditional hazard in the original natural three-current coupling.

Substitution into (PF3) gives the exact finite relations

\[
 \boxed{
 \mathcal D_C=q\varepsilon_C,\qquad
 A-\delta=(2-q)\varepsilon_C=(1+s)\varepsilon_C,
 \qquad
 \rho=\delta+\frac{A-\delta}{1+s}.
 }
 \tag{PF5}
\]

For \(J=0\), \(q=0\), and all three excesses vanish. For \(\delta=1\), the avoidance measure has zero mass and the same identities hold. The proof allows arbitrary nonnegative source arrays and all repeated endpoint cases.

## 3. Why the HP remainder vanishes for a connected forest observer

Let \(K\) be a deterministic connected observed vertex set of a forest, and let the spin field be a fresh original sample. Every component of \(G\setminus K\) attaches to \(K\) at at most one edge.

Conditioning on the observed spins creates in each attached exterior component only one nonzero field, whose sign is the sign of its one boundary spin. Global spin reversal on that exterior component makes its partition function independent of that sign. After deleting any further set of exterior vertices, each remaining piece still has at most that one field. Thus both partition functions in every HP exterior ratio

\[
 r_B(\eta)=Z_{(G\setminus K)\setminus B}(h^\eta)/
                 Z_{G\setminus K}(h^\eta)
\]

are independent of the observed boundary assignment \(\eta\). Their actual-boundary variances are zero. This proves that the nonnegative HP remainder vanishes.

A direct pairwise check avoids any dependence on the notation of that remainder. If the unique \(u\)-to-\(v\) path meets \(K\), the two conditional spin means have product expectation \(G_{uv}\), and the sourced-plus-vacuum component certainly meets \(K\). If that path is disjoint from \(K\), let \(z\) be its closest point toward \(K\), and \(k\) the unique gate in \(K\). Both sides equal \(G_{uv}G_{zk}^2\): the spin identity is the tree broadcast rule, and the current identity opens the connector through two even currents with probabilities \(\tanh^2J_e\). Disconnected graph components and repeated sites give the same identity with the appropriate zero or diagonal value. A zero-correlation channel is used only in its undivided zero-weight form, without a separately normalized current law.

Therefore, after nonnegative smearing,

\[
 \frac{\mathscr P_w(K)}V
 =\Pr(C'\cap K\ne\varnothing).
 \tag{PF6}
\]

The conditional mean of \(X_w\) given a connected \(K\) is also a nonnegative spin-linear combination, again by the one-gate broadcast rule. Hence it attains the positive covariance trial quotient:

\[
 \operatorname{Cap}_w(K)=\frac{\mathscr P_w(K)}V.
 \tag{PF7}
\]

This is the existing TB Markov/projection mechanism. Taking \(K=C\) sampled independently of \(C'\) gives

\[
 \boxed{A=E_{\mathcal Q_w}\operatorname{Cap}_w(C).}
 \tag{PF8}
\]

Taking \(K=T\), the complete positive component of one sourced current, likewise identifies its independent augmented hit with \(E\operatorname{Cap}_w(T)\). That latter probability is generally **not** the shared-current quantity \(\rho\).

There is a similar elementary identity for the old odd component \(S\) on a tree. Conditional on its physical marks, \(S\) is the forced simple source path, or the retained singleton for repeated marks. Outside that path, the first current has exactly the same independent even-count law as a vacuum current on the full tree. Replacing its counts inside the path by independent vacuum counts cannot affect whether an independent sourced current first reaches that path. Thus the physical joining probability is exactly the independent augmented hit of this odd path. Averaging and using (PF6)–(PF7),

\[
 \boxed{\delta=E_{\rm original}\operatorname{Cap}_w(S)
             =E_{\rm original}[\mathscr P_w(S)/V]
       \quad\text{on forests}.}
 \tag{PF9}
\]

This is a tree parity identity, not an assertion for cyclic graphs. It retains repeated physical roots.

## 4. Original NT/TB tree: finite defect and correction checks

Take the old b-ary tree of depth \(L\), with \(b\ge2\),

\[
 x=\frac1b,\qquad c=1-x,\qquad t=b^{-1/2},\qquad
 s=\sqrt c,\qquad q=1-\sqrt c,\qquad
 N=b^L,\quad \chi=1+cL,\quad V=N\chi.
 \tag{PF10}
\]

The unchanged source is one on all leaves and zero elsewhere. To check the physical deficit and augmented correction independently of PC's occupation calculation, use the **older** source-averaged transfer formulas (14)–(16).

For an edge with child at depth \(j\), its two cavity source potentials are

\[
 a_j=b^{(L-j)/2},\qquad
 b_j=cj\,b^{(L-j+1)/2}.
 \tag{PF11}
\]

Indeed the descendant leaves contribute \(a_j\), and subtracting the child contribution from the known total parent potential gives \(b_j\). There are \(b^j\) such edges.

The old formula for \(A-\delta\) now gives the exact finite expression

\[
 \boxed{
 \chi^2(A_L-\delta_L)
   =2c^3\sum_{j=1}^{L}j^2x^j.
 }
 \tag{PF12}
\]

The old positive fourth-defect formula similarly gives

\[
 \boxed{
 \chi^2\delta_L
   =\chi^3 x^L
      +c^2\sum_{j=1}^{L}j x^j
      +\frac{c^4}{x}\sum_{j=1}^{L}j^3x^j.
 }
 \tag{PF13}
\]

The first term is the normalized local cavity source term from \(\sum_i w_iF_i^3\); it is not the isolated repeated-mark sector \(a=b\), whose contribution to \(\chi^2\delta_L\) through (PF9) is \(\chi^2x^L\). Thus these formulas use the full original source mixture, rather than removing repeated or nearby labels.

Since

\[
 \sum_{j\ge1}j x^j=\frac{x}{c^2},\quad
 \sum_{j\ge1}j^2x^j=\frac{x(1+x)}{c^3},\quad
 \sum_{j\ge1}j^3x^j=\frac{x(1+4x+x^2)}{c^4},
\]

the exact limits are

\[
 \lim\chi^2\delta_L=K_S:=1+5x+x^2,\qquad
 \lim\chi^2(A_L-\delta_L)=\Delta:=2x(1+x),
 \tag{PF14}
\]

and hence

\[
 \lim\chi^2 A_L=K_C:=1+7x+3x^2.
 \tag{PF15}
\]

The first is consistent with old TB15 and (PF9); the last independently checks PC19 using the earlier cavity formulas. Neither the old cavity identity nor the old odd-path coefficient is claimed as a new method.

## 5. Shared-current fees and actual capacity ratios on that same law

Combining (PF5), (PF14)–(PF15), and the separately proved intermediate positive-\(T\) coefficient from PC, gives the following exact limits.

| Original finite-law quantity | Limit after multiplication by \(\chi^2\) |
| --- | --- |
| \(\delta_L=E\operatorname{Cap}_w(S)\) | \(K_S=1+5x+x^2\) |
| \(E\operatorname{Cap}_w(T)\) | \(K_T=1+3x+3x^2+3x\sqrt{1-x}\) |
| \(A_L=E\operatorname{Cap}_w(C)\) | \(K_C=1+7x+3x^2\) |
| \(\varepsilon_{C,L}\) | \(\Delta/(1+s)\) |
| \(\mathcal D_{C,L}\) | \(q\Delta/(1+s)\) |
| \(\rho_L\) | \(K_S+\Delta/(1+s)\) |

For the binary tree, \(K_S=15/4\), \(K_T=(13+3\sqrt2)/4\), \(K_C=21/4\). In particular,

\[
 \boxed{
 \frac{A_L}{\delta_L}\longrightarrow\frac75,\qquad
 \frac{E\operatorname{Cap}_w(T)}
      {E\operatorname{Cap}_w(C)}
      \longrightarrow\frac{13+3\sqrt2}{21}>0.
 }
 \tag{PF16}
\]

These are ratios of quantities in their unchanged original laws. The physical defect, first-current prediction, shared-current intersection and independent full-component intersection remain distinct observables, even though every one of these normalized quantities tends to zero.

The costs do not disappear relative to the physical defect in this example. Explicitly,

\[
 \frac{\varepsilon_{C,L}}{\delta_L}
    \longrightarrow\frac{4-2\sqrt2}{5},\qquad
 \frac{\mathcal D_{C,L}}{\delta_L}
    \longrightarrow\frac{6-4\sqrt2}{5}.
 \tag{PF17}
\]

The positive squared term is retained in
\(A=\delta+2\varepsilon_C-\mathcal D_C\); deleting it would lose an actual contribution of the same \(\chi^{-2}\) order.

## 6. What this calibration establishes

Uniform-coupling forests make SC's common-set likelihood difference take two explicit values. This produces the exact cost relation (PF5). On the old tree source family, the earlier cavity identities and the new intermediate-\(T\) calculation yield an explicit original-law calibration of those costs and of the actual capacity ratio.

No graph scan, count truncation, simulation or fitted asymptotic is used. All finite partition factors, repeated-source contributions and geometric sums are retained. The earlier global forest bound is fully compatible with (PF16), and no improved optimal forest constant is sought.

The actual three-dimensional critical model has cycles and full bulk Gaussian sources. Neither the two-value likelihood argument nor the tree cavity formulas can be assigned to that model. A uniform original critical capacity or shared-current fee estimate is still missing. The finite calculation does not solve the non-Gaussian conformal scaling-limit problem.

