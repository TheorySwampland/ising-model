# Six-source edge coefficient: follow-up record

Unit: Ising 3.3.9. Batch 08. Researcher: cycle_scale.
Follow-up requested by root after the completed multi-terminal review.
The author manuscripts of cycle-scale, multi-terminal and edge-field were not modified for this follow-up.

## Question

With \(C_e(A)=\operatorname{Cov}_0(\sigma_u\sigma_v,\sigma_A)\), \(e=uv\), determine whether
\[
C_e(A)\le
\sum_{\{i,j\}\subset A}C_e(\{i,j\})G_{A\setminus\{i,j\}}
\tag{1}
\]
holds for every six-element set \(A\) of distinct source sites in an arbitrary finite zero-field free pair ferromagnet. The current edge-field manuscript proves the two- and four-site cases and records (1) as the next coefficient question. No answer in the full six-site scope was obtained here.

## Two exact positive subclasses, valid for every even cardinality

If both \(u,v\) belong to \(A\), put \(B=A\setminus\{u,v\}\) and \(g=G_{uv}\). Then
\[
C_e(A)=G_B-gG_A,\qquad
C_e(\{u,v\})G_B=(1-g^2)G_B.
\]
The difference of the latter and former is \(g(G_A-gG_B)\ge0\) by GKS. This one pair term already proves (1), because all remaining terms are nonnegative.

There is also a complete proof when \(e\) is an actual bridge, with arbitrary finite strength. Remove the bridge into independent blocks \(L,R\), with \(u\in L,v\in R\), and put \(t=\tanh J_e\). For an even source set \(A\), write \(A_L=A\cap L\), \(A_R=A\cap R\).

If both cardinalities are even, \(G_A=G_L(A_L)G_R(A_R)\) is independent of \(t\), so \(C_e(A)=0\). If both are odd, the exact bridge factor gives
\[
G_A=t\,P_LP_R,\qquad
P_L=G_L(A_L\triangle\{u\}),\qquad
P_R=G_R(A_R\triangle\{v\}),
\]
and
\[
C_e(A)=(1-t^2)P_LP_R.
\]
The same-block source pairs have zero \(C_e\). For a cross pair \(i\in A_L,j\in A_R\),
\[
C_e(\{i,j\})=(1-t^2)G_L(ui)G_R(vj),
\]
\[
G_{A\setminus\{i,j\}}
=G_L(A_L\setminus\{i\})G_R(A_R\setminus\{j\}).
\]
The right side of (1) factorizes. Each factor dominates \(P_L\) or \(P_R\) by the elementary random-current pairing bound
\[
G_L(A_L\triangle\{u\})
\le\sum_{i\in A_L}G_L(ui)G_L(A_L\setminus\{i\}).
\]
If \(u\in A_L\), its \(i=u\) term is already the left side. Otherwise, in a pair of independent currents with sources \(\{u\}\cup A_L\) and empty boundary, the support component containing \(u\) must contain some other source \(i\). A union bound over \(i\), followed by ordinary source switching, proves the displayed pairing bound. This establishes (1) for an actual bridge at every coupling. A prospective edge between initially disconnected blocks is its \(t=0\) derivative case.

These facts do not settle a prospective edge inside a connected loopy graph. Cases with exactly one edge endpoint in \(A\) were not separately closed.

## General-current obstruction

For disjoint \(\{u,v\}\) and \(A\), ordinary two-current switching represents
\[
C_e(A)
=G_{A\cup\{u,v\}}\,
P^{A\cup\{u,v\},\varnothing}(u\not\leftrightarrow v).
\]
The two endpoint components then each contain an odd number of source marks. This suggests choosing one mark from each component. However the right side of (1) includes a further factor \(G_{A\setminus\{i,j\}}\), so a direct comparison introduces a third current. Adding or switching that third vacuum can connect the originally separated endpoint components. The old two-current avoidance event is not automatically preserved by the recoloring.

No valid injection or switching identity resolving this issue was supplied. In particular the sign of an ordinary zero-field sixth cumulant is not identified with (1), and an undifferentiated Wick bound is not differentiated without a proof of its remainder's coupling order.

## New exact finite probe

Script:
/workspace/scratch/4c66b6323be0/ising-six-source-coefficient-probe.py

Result:
/workspace/scratch/4c66b6323be0/ising-six-source-coefficient-probe.json

The code tests (1) itself, not a real-\(h\) approximation. The graph has eight spins, source sites \(0,\ldots,5\), edge ports \(6,7\), seed 3398006, and 3,500 randomized finite ferromagnets. Every retained transmission is an explicitly sampled positive integer divided by 100; all edge weights are therefore positive integers \(100+a\sigma_i\sigma_j\). A complete integer Walsh transform of the 256 configuration weights gives every unnormalized spin moment. Both sides of (1) are compared after multiplication by the same strictly positive \(Z^3\), with no floating-point arithmetic.

No counterexample appeared in that finite search. The minimum nontrivial relative gap attained zero in one tested case. This is exploratory evidence only; it proves neither (1) for the tested size with arbitrary couplings nor the arbitrary-graph statement. The script's candidate distribution, seed and exact arithmetic are retained to avoid repeating the same search without a new reason.

The code is distinct from root's earlier 320-case floating real-pressure search and from the six-spin ladder enumeration used for the multi-terminal counterexample.

## Source lead boundary

Two targeted web searches for generalized Gaussian/derivative correlation inequalities returned source pointers, including Charles M. Newman's 1975 paper, Gaussian correlation inequalities for ferromagnets, Z. Wahrscheinlichkeitstheorie 33, 75--93, DOI 10.1007/BF00538350. The title and citation were located through Newman's author-hosted publication list and citation metadata. Its full proof was not obtained or adopted in this follow-up. No present theorem was attributed to that unread paper.

The main Ising 3.3.9 target remains open. The exact subclasses and the failed current-recoloring step are intended as a continuation record, not an extension of edge-field's proved five-site result.
