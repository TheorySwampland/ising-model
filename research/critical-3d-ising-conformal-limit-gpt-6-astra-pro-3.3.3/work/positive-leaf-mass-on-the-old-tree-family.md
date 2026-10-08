# Complete positive one-current leaf mass on the old tree family

2026-10-08 UTC. Ising 3.3.3 continuation; scratch author-side analysis by foundation_audit. This is not a repository publication and has not received an independent review. The tree family and its odd/augmented contrast are old peer 3.3.2 NT18–NT20 and TB1–TB7. The calculation below concerns the intervening **complete positive component of one integer current**. It does not claim a new critical-lattice counterexample or a new tree family.

## 1. Scope and exact source credit

The following fixed sources were read before making this calculation.

| Source | Fixed object and reading | Used content |
| --- | --- | --- |
| peer 3.3.2, native-thermal-response-and-even-remainder | Blob 4ecd4d23b52fc9326c8d4e9a282d04e1aca5e241 at b8490728fd7e6368fde0f9ba0a750b19ee18b92c; complete Section 7, including NT18–NT20, freshly read | Original leaf-source odd mass, full sourced-plus-vacuum mean, finite-tree counterexample, and its critical-cubic limitation. |
| peer 3.3.2, native-tree-potential-information-calibration | Blob 8a52acf6efb56a6af44759c9657bb9befb4802f7 at the same fixed commit; complete main read | The b-ary family, original ordered endpoint/MRCA distribution TB6, and exact odd/full-augmentation comparison TB7. Its boundary capacity and prediction are different observables. |
| peer 3.3.5, single-current-occupancy and its review | Main a7a78599ff9c6c0a09e032e6a7ca56a605fe14b9; review d01a9d789f10b8e75619e8f78152e8064289d61a; both complete bodies read at that commit | Exact parity plus independent Bernoulli positive padding, complete positive-component exterior factorization, and an already proved pointwise path obstruction. |
| same unit 3.3.3, concurrently published batch 88 PT | Main 5586b35a10d8bdb0cb18f779bf27400ae2d91c76; review bb12222d516babfd6ba623ff1992ef5279d01492; source audit dc8792465cef29d769d43357e7ca6758e8ab2524, all read completely at 3af321246c5c24f3961748deda8c5d8b2675df69 | The complete one-current positive set already has the original predictor/capacity upper budget. This note neither reproves that as new nor obtains a capacity lower bound. |

Exact source copies and byte identities are retained in source-manifest.json and concurrent-pt88-manifest.json beside this note. The additional narrow new-peer intake is recorded separately; it is not a repository-wide absence or priority claim. Among the listed, actually read bodies, the positive-padding leaf average below is not stated. This is a bounded comparison of sources, not a global novelty assertion.

## 2. The unchanged original model and endpoint law

Fix integers \(b\ge2\) and \(L\ge1\). Let \(H_L\) be the complete rooted b-ary tree of depth \(L\), with leaf set \(I_L\) of size \(N=b^L\). Every edge has the same finite coupling \(J>0\) with

\[
 t=\tanh J=b^{-1/2},\qquad
 c=\frac{b-1}{b},\qquad
 s=\sqrt c.
 \tag{PL1}
\]

The symbol \(s\) here is a scalar associated with this tree. It is unrelated to the deleted-variance ratio in PT.

Take \(w=1_{I_L}\), \(X=\sum_{x\in I_L}\sigma_x\), and

\[
 \chi_L=1+cL,\qquad
 V=E X^2=N\chi_L.
 \tag{PL2}
\]

On a free zero-field tree, \(G(x,y)=t^{d(x,y)}\). Choose ordered physical marks \(x,y\in I_L\) with probability \(G(x,y)/V\), and then sample one integer current \(n\) with boundary \(x\triangle y\). Denote its complete positive root component by

\[
 T=C_x(\{e:n_e>0\}).
\]

If \(x=y\), the parity boundary is empty but \(x\) remains a physical root. Thus \(T\) is nonempty even if all incident counts vanish.

For \(x\ne y\), let \(k\) be the depth of their most recent common ancestor, and put \(h=L-k\). The original endpoint mixture gives the old exact TB6 law

\[
 \Pr(k=j)=\frac{c}{\chi_L}\quad(0\le j<L),
 \qquad
 \Pr(x=y)=\frac1{\chi_L}.
 \tag{PL3}
\]

Indeed, for any fixed \(x\), there are \((b-1)b^{L-j-1}=c b^{L-j}\) possible \(y\) in the \(j\)-sector, each with correlation \(b^{-(L-j)}\). Summing over the \(N\) first marks and dividing by \(N\chi_L\) proves (PL3). This law is neither uniform over second marks nor conditioned on a current collision.

## 3. Exact first-current positive padding

On a tree the prescribed parity configuration is unique. For distinct marks it is the simple \(x\)-to-\(y\) path \(P\), and for repeated marks it is empty. Conditional on this parity, the edge counts are independent. An odd edge is necessarily positive. On an even edge,

\[
 \Pr(n_e=0\mid n_e\ {\rm even})=\frac1{\cosh J},
 \qquad
 q:=\Pr(n_e>0\mid n_e\ {\rm even})=1-\sech J=1-s.
 \tag{PL4}
\]

This integrates all positive even counts exactly; no integer-count cutoff is made. Thus for distinct marks the positive component is obtained from the forced path \(P\) by independently opening all other edges with probability \(q\). For a repeated mark it is ordinary independent q-bond percolation rooted at that physical leaf.

Introduce

\[
 r=bq=\frac1{1+s}<1,\qquad
 z=bq^2=\frac{1-s}{1+s}<1.
 \tag{PL5}
\]

The first equality for \(r\) follows from \((1-s)(1+s)=1/b\). The strict inequality \(r<1\) will be the relevant uniform summability.

For comparison only, adding an independent vacuum current changes the off-path open probability to

\[
 q_{\rm aug}=1-\sech^2J=t^2=\frac1b.
 \tag{PL6}
\]

This comparison uses the same sourced-current and the same endpoint law. The native odd component is the forced path, the complete one-current component is \(T\), and the full augmented component additionally opens the second-current even edges. The different branching factors \(bq<1\) and \(bq_{\rm aug}=1\) explain the different leaf averages proved below.

## 4. Exact conditional leaf expectation

For distinct physical marks with height \(h\) and ancestor depth \(k\), define

\[
 M_{h,k}=E[\,|T\cap I_L|\mid x,y\,].
\]

By tree symmetry it depends on the marks only through \(h,k\), where \(h+k=L\). The exact expression is

\[
 \boxed{
 M_{h,k}
 =2+2c\sum_{j=1}^{h-1}r^j
   +\frac{b-2}{b}r^h
   +c r^h\sum_{\ell=1}^{k}z^\ell .
 }
 \tag{PL7}
\]

Empty sums are zero. Here are the four disjoint types of leaves counted by (PL7).

1. The two physical source leaves are already in the forced path.
2. At height \(j\), \(1\le j<h\), each of its two arms has one path vertex with \(b-1\) unused child subtrees. There are \((b-1)b^{j-1}\) leaves in those subtrees on each arm. Each joins the path through \(j\) off-path edges, with probability \(q^j\), for total \(2c r^j\).
3. The most recent common ancestor has \(b-2\) unused child subtrees. Their total contribution is \((b-2)b^{h-1}q^h=((b-2)/b)r^h\).
4. Its strict ancestor at distance \(\ell\), \(1\le\ell\le k\), has \(b-1\) unused child subtrees with \((b-1)b^{h+\ell-1}\) leaves. A path from the forced source path to any such leaf uses \(h+2\ell\) off-path edges. The resulting expectation is \(c r^h z^\ell\).

The fourth term includes the required upward q-open path; it is not a fresh independent root at the ancestor. Expectation uses only each leaf's path event, so no independence among different leaf indicators is assumed.

For repeated marks, all edges are even and the exact formula is

\[
 \boxed{
 M_{\rm rep}(L)
 =E[\,|T\cap I_L|\mid x=y\,]
 =1+c\sum_{\ell=1}^{L}z^\ell .
 }
 \tag{PL8}
\]

There are \(c b^\ell\) other leaves at distance \(2\ell\) from the physical root, each connected with probability \(q^{2\ell}\). This proves (PL8), including the root's unit contribution.

As a boundary check, \(b=2,L=1\) with distinct marks has the entire tree on the forced path and exactly two leaves; (PL7) gives 2. With repeated marks, (PL8) gives \(1+q^2\), the root plus its sibling joined through two q-open edges.

## 5. A uniform bound under every original endpoint sector

For any physical marks, force the union of their two root-to-leaf paths open. It contains the unique source path, or the retained singleton when the marks repeat. Keeping the same independent q-open variables on all other edges gives a coupling that can only enlarge \(T\).

At each height \(j\), this forced union contains at most two vertices, each with at most \(b-1\) unused child subtrees. There are at most two forced source leaves. Therefore

\[
 \begin{aligned}
 E[\,|T\cap I_L|\mid x,y\,]
 &\le 2+2c\sum_{j=1}^{L}r^j\\
 &\le 2+\frac{2cr}{1-r}
   =2+2\sqrt c.
 \end{aligned}
 \tag{PL9}
\]

This also covers repeated endpoints and endpoints whose most recent common ancestor is the tree root. Forcing extra edges here is an explicit finite-model domination used only for a bound; it does not change the endpoint probability in the theorem.

## 6. Exact original-law mean and its limit

Averaging the exact conditional expressions with (PL3) gives the finite identity

\[
 \boxed{
 E_{\rm original}|T\cap I_L|
  =\frac{M_{\rm rep}(L)+
          c\sum_{h=1}^{L}M_{h,L-h}}
         {1+cL}.
 }
 \tag{PL10}
\]

All sectors in this identity are weighted by the actual sourced-current endpoint law. In particular, it is not an average over arbitrary fixed-total current fibers.

Let

\[
 M_\infty=2+\frac{2cr}{1-r}=2+2\sqrt c .
\]

Subtracting the infinite geometric sum from (PL7),

\[
 M_{h,k}-M_\infty
 =r^h\left[
     \frac{b-2}{b}
     -\frac{2c}{1-r}
     +c\sum_{\ell=1}^{k}z^\ell
       \right].
 \tag{PL11}
\]

The bracket is uniformly bounded in \(k\), with a constant depending only on \(b\), because \(z<1\). Hence

\[
 \sum_{h=1}^{L}\bigl(M_{h,L-h}-M_\infty\bigr)=O_b(1),
 \qquad
 M_{\rm rep}(L)=O_b(1).
\]

Substitute this into (PL10). It proves the exact asymptotic

\[
 \boxed{
 E_{\rm original}|T\cap I_L|
   =2+2\sqrt{\frac{b-1}{b}}+O_b(L^{-1}).
 }
 \tag{PL12}
\]

The global bound (PL9) ensures the limit is approached without violating the stated uniform upper bound. No asymptotic fit or simulation is used.

The old full sourced-plus-vacuum one-visit identity gives, on these same leaves with the same original source law,

\[
 E_{\mathcal Q_w}|C\cap I_L|
   =\sum_{i\in I_L}\frac{F_i^2}{V}
   =\frac{N\chi_L^2}{N\chi_L}
   =\chi_L.
 \tag{PL13}
\]

Combining (PL9), (PL12) and (PL13),

\[
 \frac{E_{\rm original}|T\cap I_L|}
      {E_{\mathcal Q_w}|C\cap I_L|}
 \le\frac{2+2\sqrt c}{1+cL}\longrightarrow0,
 \qquad
 E_{\rm original}\frac{|T\cap I_L|}{\chi_L}\longrightarrow0.
 \tag{PL14}
\]

For the binary tree the positive-component mean tends to \(2+\sqrt2\), while the full augmented mean is \(1+L/2\). The older odd mean tends to 2. Positive even padding thus enlarges the first current's mean by a nonzero but bounded amount in this exact family.

## 7. What this rules out, and what it leaves open

This extends the old finite-tree **source-averaged leaf-mass obstruction** from the odd component to the complete positive component of the first current. In particular, there is no uniform constant \(a>0\) such that

\[
 E_{\rm original}|T\cap I|
 \ge a\, E_{\mathcal Q_w}|C\cap I|
\]

for every finite ferromagnetic graph, with the same original endpoint source and deterministic nonnegative leaf observer. The failure already occurs at one common finite coupling on a graph family of maximum degree \(b+1\), including degree three.

It does not refute such a comparison under the actual three-dimensional critical model and the prescribed full bulk Gaussian sources. The present graphs have exponential volume growth in graph distance, the source is on leaves, and the coupling was chosen for the tree. The old NT20 separately explains why this diverging-susceptibility tree family cannot simply be installed at the actual critical cubic coupling on a degree-at-most-six forest. That limitation is retained, not erased by the present positive-padding calculation.

Leaf occupation alone also does not upper-bound all possible actual-covariance capacities or full nonlinear prediction. Thus (PL14) obstructs direct transfer of the *particular occupation-measure first-moment step* of peer 3.3.5 RC; it is not a proof that every capacity strategy for \(T\) fails. The exact remaining RC interface is recorded in single-positive-capacity-interface.md.

The batch 88 PT upper prediction/capacity budget is already published. The present finite obstruction is fully consistent with it and supplies no contradiction to the original non-Gaussian conformal scaling-limit question.

