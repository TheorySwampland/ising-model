# Full original-spin prediction for the complete positive current on the old tree family

2026-10-08 UTC. Scratch author-side finite analysis by foundation_audit, Ising 3.3.3. The earlier frozen PL/CI pair is unchanged. This separate calculation strengthens its finite-model diagnosis from leaf mass to the **actual original-covariance capacity and full nonlinear prediction**. It is not a critical-cubic/Gaussian-source theorem.

## 1. Sources and statement

Use exactly the old peer 3.3.2 TB tree family, notation and source: branching integer \(b\ge2\), depth \(L\), \(N=b^L\) leaves, \(t=\tanh J=b^{-1/2}\), \(c=(b-1)/b\), \(\chi=1+cL\), source \(w=1_{\rm leaves}\), \(V=N\chi\). The source-pair law remains \(w_aw_bG_{ab}/V\), including repeated physical marks.

TB is native-tree-potential-information-calibration.md, exact blob 8a52acf6efb56a6af44759c9657bb9befb4802f7 at b8490728fd7e6368fde0f9ba0a750b19ee18b92c; its complete main was read. TB12–TB15 already prove the full prediction formula and its \(\chi^{-2}\) averaged limit for the **odd path**. They are the explicit starting point, not a new discovery here.

The companion NT main, native-thermal-response-and-even-remainder.md, blob 4ecd4d23b52fc9326c8d4e9a282d04e1aca5e241 at that same commit, was also read completely before this freeze. The connected-set Markov/positive-prediction mechanism is already the substance of TB12 and is credited below as such. In these two fully read fixed objects, the exact positive-\(T\) constant and the full-\(C\) constant computed here are not stated; NT18–NT20/TB7 record full-\(C\) leaf occupation, while TB13–TB15 evaluate the odd path's prediction. No exact \(\delta_L\) formula is imported from them, and no wider absence claim is made.

The old SCO parity-plus-Bernoulli representation (a7a78599ff9c6c0a09e032e6a7ca56a605fe14b9, complete main read) and the adjacent PL calculation identify the positive first-current component \(T\) as the source path padded by independent edges of probability

\[
 q=1-\sech J=1-\sqrt c,\qquad bq<1.
 \tag{PC1}
\]

Write \(X=\sum_{\rm leaves}\sigma_i\). For a deterministic current-set realization \(A\), define the fresh-original-spin prediction

\[
 \mathscr P(A)=E_\sigma[E_\sigma(X\mid\sigma_A)^2].
\]

The normalized nonnegative capacity is the one in PT14/RC18,

\[
 \operatorname{Cap}_w(A)
 =\sup_{\substack{\alpha\ge0,\ {\rm supp}\alpha\subset A\\\alpha\ne0}}
      \frac{(\alpha\cdot F)^2}
           {V\,\alpha^{\mathsf T}G\alpha}.
 \tag{PC2}
\]

Here \(G,F,V\) always belong to the original finite tree, not to its free complement. The result is

\[
 \boxed{
 \operatorname{Cap}_w(T)=\frac{\mathscr P(T)}V
 \quad\hbox{on every record},\qquad
 \lim_{L\to\infty}
   \chi^2 E_{\rm original}\operatorname{Cap}_w(T)
 =1+\frac3b+\frac3{b^2}
       +\frac3b\sqrt{1-\frac1b}.
 }
 \tag{PC3}
\]

For \(b=2\), the constant is
\(13/4+3/(2\sqrt2)\).
The old odd-component constant is \(15/4\). The two constants are different, but both means vanish at the same inverse-square leaf-susceptibility scale.

The complete positive component can equal the whole finite tree with positive probability, so no uniform per-record vanishing bound is asserted for \(T\). The conclusion in (PC3) is an exact original-law averaged asymptotic.

## 2. Prediction on an arbitrary connected subtree

Let \(A\) be any nonempty connected vertex set of the finite rooted tree, and let \(v_0\) be its unique vertex of smallest depth \(d\). Connectivity forces \(A\) to contain every path between its vertices. Each component of the complement attaches to \(A\) through one edge, unless empty.

The usual tree broadcast construction gives, for each unobserved leaf \(u\),

\[
 E[\sigma_u\mid\sigma_A]
   =t^{d(u,A)}\sigma_{\pi_Au},
\]

where \(\pi_Au\) is its unique gate in \(A\). On observed leaves the formula is simply \(\sigma_u\). Therefore \(E[X\mid\sigma_A]\) is a linear combination of the spins in \(A\) with nonnegative coefficients. This proves

\[
 \mathscr P(A)=V\operatorname{Cap}_w(A).
 \tag{PC4}
\]

This is the same tree Markov/projection mechanism as old TB12, here applied to an arbitrary connected positive subtree.

Orient edges by the original tree root. The vectors

\[
 \sigma_{v_0},\qquad
 \epsilon_v=\sigma_v-t\sigma_{\operatorname{parent}(v)}
             \quad(v\in A\setminus\{v_0\})
\]

span the observed linear space and are mutually orthogonal in \(L^2\). The first has variance 1 and every innovation has variance \(1-t^2=c\). To see orthogonality, condition a descendant spin on the previous vertex along its ancestry; the centered innovation has zero conditional mean. Two distinct descendant branches are conditionally independent given their common ancestor. This is also the direct covariance calculation used in TB13; no Gaussianity of the spins is assumed.

Old TB5 states, at depth \(j\),

\[
 F_v=b^{(L-j)/2}(1+cj).
\]

Consequently

\[
 \operatorname{Cov}(X,\epsilon_v)
  =F_v-tF_{\operatorname{parent}(v)}
  =c b^{(L-j)/2}.
\]

Orthogonal projection therefore gives the following finite identity for **every** connected \(A\):

\[
 \frac{\mathscr P(A)}V
  =\frac1\chi\left[
       b^{-d}(1+cd)^2
       +c\sum_{v\in A\setminus\{v_0\}}
                     b^{-\operatorname{depth}(v)}
             \right].
 \tag{PC5}
\]

Set

\[
 W(A)=\sum_{v\in A}b^{-\operatorname{depth}(v)},\qquad
 J(d)=b^{-d}\bigl[(1+cd)^2-c\bigr].
\]

Then (PC5) is equivalently

\[
 \chi\,\operatorname{Cap}_w(A)=cW(A)+J(d).
 \tag{PC6}
\]

The source is supported on leaves, but the occupation weight in \(W\) charges every vertex. Thus this calculation does not try to infer capacity from the leaf-mass bound.

## 3. Top-vertex distribution under the genuine first current

For distinct source leaves let their most recent common ancestor have depth \(k\), \(0\le k<L\). The forced source path has that ancestor as its top. Above it, all first-current edges are independently q-open. Therefore the top depth \(D\) of \(T\) has the exact law

\[
 \Pr(D=0\mid k)=q^k,\qquad
 \Pr(D=d\mid k)=(1-q)q^{k-d}
                   \quad(1\le d\le k).
 \tag{PC7}
\]

The event \(D=d>0\) requires the \(k-d\) intervening upward edges open and the next one closed. Descendant side branches cannot change the top depth on a tree. Thus

\[
 E[J(D)\mid k]
 =q^kJ(0)+(1-q)\sum_{d=1}^kq^{k-d}J(d).
 \tag{PC8}
\]

This expression is independent of \(L\) for \(L>k\).

For a repeated physical leaf, the same formula holds with \(k=L\). Its empty parity does not erase the root.

## 4. Expected weighted occupation at fixed ancestor depth

Put

\[
 x=\frac1b,\qquad
 r=bq<1,\qquad
 A_0=1+\frac{c q}{1-q},\qquad
 B_0=1+\frac{(b-2)q}{b(1-q)}.
 \tag{PC9}
\]

Here \(A_0\) and \(B_0\) are constants, not random sets. Consider distinct marks with ancestor depth \(k\). As \(L\to\infty\) at this fixed \(k\), their two forced arms become arbitrarily long downward rays. The limiting expected weighted occupation is

\[
 W_k^\infty
 :=\lim_{L\to\infty}E[W(T)\mid k]
 =b^{-k}\left[
       B_0+\frac{2A_0}{b-1}
          +A_0\sum_{\ell=1}^k r^\ell
       \right].
 \tag{PC10}
\]

The three terms have direct disjoint contributions.

- A path vertex at depth \(j\) with one forced child has \(b-1\) unused child branches. Each vertex at distance \(m\ge1\) in them contributes its weight times \(q^m\). Summing the \(b^{m-1}\) positions per unused child gives total side weight \(c\,b^{-j}q/(1-q)\). Including the vertex gives \(A_0b^{-j}\).
- The common ancestor has two forced children and hence \(b-2\) unused child branches. Its vertex plus side-branch contribution is \(B_0b^{-k}\). Summing the two strictly descending forced arms gives \(2A_0b^{-k}/(b-1)\).
- The ancestor \(\ell\) levels above the path is reached with probability \(q^\ell\). Its weight and unused side branches contribute \(q^\ell A_0b^{-(k-\ell)}=A_0b^{-k}r^\ell\).

These groups cover every vertex of the limiting rooted tree exactly once. Finite-depth sums are truncations of nonnegative geometric sums. In particular, for all \(L>k\),

\[
 E[W(T)\mid k]\le
 C_b b^{-k},
 \tag{PC11}
\]

since \(r<1\). No independence among different vertex indicators is needed for these mean calculations.

Combining (PC8) with (PC11), and using
\(q^{k-d}b^{-d}=b^{-k}r^{k-d}\), gives

\[
 E[\chi\operatorname{Cap}_w(T)\mid k]
 \le C_b b^{-k}(k+1)^2.
 \tag{PC12}
\]

This bound is summable in \(k\), uniformly in \(L\).

For repeated marks, the root is a leaf and there are no forced downward arms. The same geometric counting gives

\[
 E[W(T)\mid a=b]\le C_b b^{-L},\qquad
 E[J(D)\mid a=b]\le C_b b^{-L}(L+1)^2.
 \tag{PC13}
\]

In particular, the repeated-mark contribution after multiplying the final original mean by \(\chi^2\) tends to zero.

## 5. The original source average and the exact constant

The old exact TB6 endpoint law is

\[
 \Pr(k=j)=c/\chi \quad(0\le j<L),
 \qquad
 \Pr(a=b)=1/\chi.
\]

Define
\(H_{k,L}=E[\chi\operatorname{Cap}_w(T)\mid k]\).
Equations (PC6)–(PC13) therefore give

\[
 \chi^2 E_{\rm original}\operatorname{Cap}_w(T)
  =c\sum_{k=0}^{L-1}H_{k,L}
       +E[\chi\operatorname{Cap}_w(T)\mid a=b].
 \tag{PC14}
\]

By the summable bound (PC12), dominated convergence yields

\[
 \lim_{L\to\infty}\chi^2 E_{\rm original}\operatorname{Cap}_w(T)
 =c\sum_{k=0}^\infty
       \left[cW_k^\infty+E(J(D)\mid k)\right].
 \tag{PC15}
\]

Every expectation in (PC14) uses the original endpoint mixture; no fixed-total-fiber or capacity-biased law has entered.

The sums in (PC15) are elementary. Since
\(c=1-x\), \(J(0)=x\), and \(r/b=q\),

\[
 c\sum_{k\ge0}W_k^\infty
   =B_0+\frac{2A_0}{b-1}
       +\frac{A_0q}{1-q}.
 \tag{PC16}
\]

Summing (PC8) over \(k\), interchanging nonnegative sums,

\[
 \sum_{k\ge0}E[J(D)\mid k]
 =\frac{J(0)}{1-q}+\sum_{d\ge1}J(d)
 =\sum_{d\ge0}J(d)+\frac{xq}{1-q}.
\]

Using the geometric sums of \(1,d,d^2\),

\[
 \sum_{d\ge0}J(d)
 =\sum_{d\ge0}x^d(x+2cd+c^2d^2)
 =\frac{4x+x^2}{c}.
 \tag{PC17}
\]

Insert (PC16)–(PC17) into (PC15). The resulting constant is

\[
 K_b(q)
  =cB_0+2xA_0
       +\frac{c(A_0+x)q}{1-q}
       +4x+x^2
  =A_0^2+xA_0+4x+x^2,
 \tag{PC18}
\]

where the simplification uses
\(cB_0+2xA_0=A_0+x\) and
\(1+cq/(1-q)=A_0\).

For the actual one-current padding \(q=1-\sqrt c\),
\(A_0=x+\sqrt c\). Hence

\[
 K_b
 =1+3x+3x^2+3x\sqrt{1-x},
\]

which is exactly (PC3). As an algebraic boundary check, formally setting \(q=0\) in the same derivation gives
\(K_b(0)=1+5/b+1/b^2\), the existing TB15 odd-path constant. This verifies the normalization and the separation of first-current padding from the old native path.

## 6. The same family has a nonzero capacity ratio despite its vanishing mass ratio

This point matters for using the finite example correctly. In the same original endpoint law, the full sourced-plus-vacuum component \(C\) is obtained from the same forced source path by independent off-path edges of probability

\[
 q_{\rm aug}=1-\sech^2J=t^2=x=\frac1b.
\]

Apply the connected-set identity (PC5) to \(C\). The top-depth and weighted-occupation formulas (PC7)–(PC10) remain valid after replacing \(q\) by \(x\). Now \(r=bq=1\), so the bound (PC11) is replaced by
\(E[W(C)\mid k]\le C_b(k+1)b^{-k}\), while
\(E[J(D)\mid k]\le C_b(k+1)^3b^{-k}\).
These are still summable in \(k\). The repeated-mark contribution is at most \(C_b b^{-L}(L+1)^3\) after the normalization in (PC14), and still tends to zero.

The same nonnegative sums (PC16)–(PC18) therefore apply: they use \(q<1\), which holds here. At \(q=x\), \(A_0=1+x\). Consequently

\[
 \boxed{
 \lim_{L\to\infty}\chi^2
 E_{\mathcal Q_w}\operatorname{Cap}_w(C)
 =1+\frac7b+\frac3{b^2}.
 }
 \tag{PC19}
\]

Full nonlinear prediction again equals the displayed positive capacity times \(V\), since \(C\) is connected. In particular,

\[
 \frac{E_{\rm original}\operatorname{Cap}_w(T)}
      {E_{\mathcal Q_w}\operatorname{Cap}_w(C)}
 \longrightarrow
 \frac{1+3/b+3/b^2+(3/b)\sqrt{1-1/b}}
      {1+7/b+3/b^2}>0,
 \tag{PC20}
\]

whereas the ratio of expected leaf occupations tends to zero by PL14.
Both capacity means vanish, but they are of the same order. Thus this particular finite example **does not disprove an averaged capacity-transfer comparison** between \(T\) and \(C\); in fact, it exhibits why capacity can remain comparable when a chosen occupation mass is not.

For the binary family, the full-\(C\) constant is \(21/4\), and the \(T/C\) mean capacity ratio tends exactly to
\((13+3\sqrt2)/21\).

## 7. The precise consequence and its limitations

The complete positive first-current component has vanishing averaged normalized full prediction E[𝒫(T)/V] and vanishing averaged actual \(G\)-capacity in this unchanged original finite-tree source law, even though the corresponding full sourced-plus-vacuum component has leaf mean \(\chi\). The latter's actual capacity also vanishes at the same rate, and the ratio (PC20) is nonzero. This supplies an actual-capacity diagnosis, beyond the leaf-mass comparison in PL, while explicitly preserving the possibility of a capacity comparison that does not require mass comparison.

It does not show that a nonnegative response certificate is insufficient in the critical cubic model, and it does not turn the finite tree into a three-dimensional counterexample. The old NT/TB limitations are unchanged: exponential tree growth, leaf-only source, and a different fixed coupling. The statement is also compatible with PT's already published capacity upper budget.

The proof is analytic. No numerical fit, current truncation, graph scan, or independent review has been performed for this separate manuscript. The author-side proof uses the complete positive component and the original spin covariance throughout.

