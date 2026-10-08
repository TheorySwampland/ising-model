# Independent review of the vacuum enlargement identity

Unit **Ising 3.3.9**, batch 5. Date: 2026-10-09, Asia/Shanghai.
Reviewer: complement_response. Author reviewed: fk_shape.

## Verdict and frozen object

**Pass for CO2--CO22 with the manuscript's stated finite-model scope.**
The same-source reverse comparison CO1 is correctly left unproved and
unrefuted. No mathematical correction is required in this review.

The whole [current-overlap.md](../work/current-overlap.md) was read,
including the convention, factorization proof, exact path computation,
distinct-source correction, and source/limit boundary. The reviewed bytes
are fixed by:

| Item | Value |
| --- | --- |
| Length | 15,353 bytes |
| SHA256 | b36c1f13ad91b72f30bd2d6a603803c230929b299072400a975c45462abd4a14 |
| Git blob | 2a39967fcbdedaebbd4f9980b56d8ae45b0037d0 |

The reviewer already knew the original \(Q_w\) experiment and its
fourth-deficit deletion identity from the preceding work. The review
nonetheless reconstructed the new avoidance factorization and every path
formula directly. The reviewer's own AF occupation manuscript is not a
premise of the conclusions below. Earlier discussion supplied the exact
law and the warning about the deterministic-set inequality direction;
the new manuscript and path proof were authored by fk_shape.

## 1. The avoidance identity includes every retained mark

The finite current partition convention is consistent:
\[
G_H(a,b)=Z_H(a\triangle b)/Z_H(\varnothing).
\]
For a deterministic vertex set \(A\), the new vacuum enlargement
\(\mathcal C(A)\) includes every component of the independent vacuum pair
that meets \(A\), including isolated vertices in \(A\). It is one
enlargement. No iteration with old currents, or identification with the
component of a four-current sum, enters CO5.

Fix \(T\supseteq A\). Its interior pair weight \(c_A(T)\) must impose
that every connected component inside \(T\) meets \(A\); imposing only
that \(T\) contains \(A\) would be insufficient. The manuscript imposes
the correct condition. Every edge from \(T\) to \(H\setminus T\) has
zero count in both colors. The exterior vacuum weights are unrestricted,
so their product is \(Z_{H\setminus T}(\varnothing)^2\). This independently
gives CO6 with denominator \(Z_H(\varnothing)^2\).

For a sourced pair, the event that the retained \(a\)-component avoids
\(A\) places both retained marks outside \(T\). If \(a\ne b\), their
sourced current contains a connecting path; if \(a=b\), the retained
vertex itself determines avoidance. On this event the interior source
sets are both empty, so the same \(c_A(T)\) applies. The exterior product
becomes
\[
Z_{H\setminus T}(a\triangle b)
Z_{H\setminus T}(\varnothing).
\]
Multiplication by \(G_H(a,b)\) cancels the sourced denominator and leaves
exactly the vacuum denominator above. The resulting summand is the
vacuum probability of \(T\), multiplied by the deleted-domain
correlation. Summing proves CO5 independently.

The deleted-diagonal convention is essential and correct:
\[
G_{H\setminus T}(a,a)=\mathbf1_{\{a\notin T\}}.
\]
It keeps the avoidance event even when the parity source set is empty.
The unnormalized proof also handles \(G_H(a,b)=0\): deleting vertices
cannot create a missing connecting source partition. Two extreme cases
give the expected identities. For \(A=\varnothing\), only
\(T=\varnothing\) contributes, and avoidance is certain. For \(A=H\),
\(T=H\), every deleted marked correlation is zero, and avoidance is
impossible.

Multiplication by the original \(w_aw_b/V\) and summation includes all
ordered and repeated marks. The resulting quadratic form is precisely
\(V_{H\setminus\mathcal C(A)}(w)\), proving CO7. It is not a law with
resampled source weights.

## 2. The extra deletion term and its direction

Conditional on the first independent \(K\sim Q_w\), CO7 applies to the
second independent original component. Therefore
\[
I_w=E_{Q_w,\mathrm{vac}}
\frac{V-V_{H\setminus\mathcal C(K)}(w)}{V}.
\]
The component-deletion identity already proved in DG4 gives
\[
K_4/2=E_{Q_w}
\frac{V-V_{H\setminus K}(w)}{V}.
\]
Their subtraction proves CO2, with the same source \(w\) and the same
original denominator \(V\) in both terms. Since
\(K\subseteq\mathcal C(K)\), free-domain GKS and nonnegative source
weights give
\[
V_{H\setminus\mathcal C(K)}(w)
\le V_{H\setminus K}(w).
\]
Thus the sign of the enlargement remainder is nonnegative. In particular
\(K_4/2\le I_w\), and it is the opposite direction from the missing CO1.
Writing the remainder as \(R_w\), the claimed equivalence
\(I_w\le C K_4\) if and only if
\(R_w\le(C-\tfrac12)K_4\) is algebraically exact.

No implication from an overlap lower bound to a fourth-deficit lower
bound follows from this identity alone. This remains true if the overlap
was established by a valid second-moment computation. It is specifically
the enlargement remainder that needs an upper estimate.

The finite-volume limit statement is also appropriately restricted.
At fixed source scale, the spin variance and fourth deficit have their
prescribed free-state limits. The manuscript does not deduce convergence
of the new nonlocal component law from those scalar limits and does not
exchange the outer-volume and source-scale limits.

## 3. Fixed four-mark path calculation

On the path \(0,\ldots,\ell+2\), with
\(a=0,b=1,c=\ell+1,d=\ell+2\), the number of gap edges from \(b\) to
\(c\) is exactly \(\ell\). Put \(t=\tanh J\) and \(p=t^2\).
Prescribed parity on a tree fixes the parity of each edge. The current
weight then factors over edges subject only to their fixed parity.
An even edge has zero-count probability \(1/\cosh J\), so the sum of
two independent even currents is occupied with probability \(p\).
All gap edge events are independent.

For the two sourced currents \((ab,cd)\), the terminal edges are
forced occupied. Connection across the gap requires all its edges, so
the probability is \(p^\ell\). Independently, tree spin correlations give
\[
E(\sigma_a\sigma_b\sigma_c\sigma_d)=t^2,\qquad
G_{ab}G_{cd}=t^2,
\]
\[
G_{ac}G_{bd}=G_{ad}G_{bc}=t^{2\ell+2}.
\]
Subtracting the three Wick pairings verifies
\(-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)=2t^2p^\ell\),
including the factor two in CO15.

For the independent enlarged components, let \(L\) be the initial run
of occupied gap edges from \(b\), and \(R\) the terminal run from \(c\).
They use disjoint current pairs and are independent. For \(0\le k<\ell\),
\[
P(L=k)=(1-p)p^k,\qquad
P(R\ge\ell-k)=p^{\ell-k}.
\]
Also \(P(L=\ell)=p^\ell\). Intersection is exactly \(L+R\ge\ell\).
Consequently
\[
P(L+R\ge\ell)
=p^\ell+\sum_{k=0}^{\ell-1}(1-p)p^k p^{\ell-k}
=p^\ell[1+\ell(1-p)].
\]
This verifies CO16--CO17 without a numerical enumeration. The ratio
diverges at every fixed finite positive \(J\); no coupling is tuned with
\(\ell\). Although the path embeds in the cubic lattice, it is not a
three-dimensional free box. The manuscript retains this model boundary.

## 4. Distinct positive sources and the extra terminal-edge contribution

For \(M_u=\sigma_a+\sigma_b\) and
\(M_v=\sigma_c+\sigma_d\), both raw variances are
\(v=2(1+t)\). Direct summation of the four cross correlations gives
\[
E M_uM_v=(1+t)^2t^\ell.
\]
Thus, for \(X_u=M_u/\sqrt v\), \(X_v=M_v/\sqrt v\), and
\(\alpha=(1+t)/2\),
\[
E X_uX_v=\alpha t^\ell.
\]
The squared raw sources depend on different terminal bond variables:
\(M_u^2=2(1+\tau_{\rm left})\) and
\(M_v^2=2(1+\tau_{\rm right})\). These variables are independent on the
free tree, so \(E X_u^2X_v^2=1\). Substitution into the mixed fourth
cumulant gives \(2\alpha^2p^\ell\), as in CO19.

The component events at the terminal dimers were checked directly,
without requiring the companion occupation bound. Under \(Q_u\), the
ordered mark probabilities are
\[
\pi_u(a,a)=\pi_u(b,b)=\frac1{2(1+t)},\qquad
\pi_u(a,b)=\pi_u(b,a)=\frac{t}{2(1+t)}.
\]
The component misses \(b\) only for marks \((a,a)\) when the terminal
edge is absent in the two vacuum currents. Its probability is
\[
\frac{1-p}{2(1+t)}=\frac{1-t}{2}=1-\alpha.
\]
On that event its component is exactly \(\{a\}\). The symmetric right
statement is identical. All gap and opposite-terminal edge parities
remain even and independent of these local decisions.

There are therefore four disjoint cases. When both inner endpoints are
retained, the conditional overlap probability is CO16. When only one
inner endpoint is retained, the corresponding component must traverse
the gap and one additional terminal edge, with probability
\(p^{\ell+1}\). If neither is retained, the two components are distinct
isolated outer vertices. This independently verifies
\[
I_{u,v}
=\alpha^2p^\ell[1+\ell(1-p)]
+2\alpha(1-\alpha)p^{\ell+1}.
\]
The second term is required; omitting it would turn the exact formula
into only a lower bound. CO20 correctly retains both symmetric cases.
Division by the positive mixed deficit proves the diverging lower ratio
in CO21.

## 5. The same-source claim remains open

The fixed-quadruple and distinct-source computations refute stronger
intermediate reverse comparisons. They do not refute CO1.
For \(w=u+v\), same-side mark configurations and cumulants remain in
the source average. As \(\ell\to\infty\), the terminal dimers become
independent. One dimer has fourth moment \(8(1+t)\), variance
\(2(1+t)\), and normalized deficit
\((1+3t)/(1+t)\). Their sum therefore has limiting normalized deficit
\[
\frac{1+3t}{2(1+t)}>0.
\]
This verifies CO22 and the stated reason that this family does not
provide a same-source Gaussianizing counterexample.

Neither the exact component formula nor the path computation proves a
new amplitude in the target critical model. In particular, they use
neither FKG for sourced-current laws nor an unproved monotonicity of a
fourth cumulant in pair couplings.

## 6. Independent source check and verification boundary

The reviewer separately opened the primary
[Aizenman--Duminil-Copin v4 text](https://arxiv.org/html/1912.07973v4),
read Section 3.2 through (3.14), and read Appendix A.1 including the full
statement and proof of Lemma A.1 and Corollary A.2. The component
factorization and the direction of disentangling agree with the
manuscript. The appendix explicitly does not provide a general
sourced-current FKG property. The finite proof of CO5 is sufficient for
the set-union and repeated-mark conventions used here. No four-dimensional
mixing, critical decay, or triviality theorem is adopted in this review.

The entire finite path calculation was reconstructed analytically.
No random scan, new executable test, or repeated old test was performed.
The byte length and hashes above are file-identity checks, not a
mathematical test count. Only this new review file was written; the
reviewed work file and every older proof remain unchanged.
