# P21 continuation checkpoint: the actual-potential threshold and its capacitary cost

2026-10-08 UTC. Ising **3.3.3**. Author of this short consequence: **review_native_initial_cost**. Root requested the actual-\(H_\beta\) potential/capacity check and received the derivation afterward. This is a bounded continuation checkpoint, with no new positive-floor claim and no additional independent-review vote. The P21 intake and all prior freezes are unchanged.

## Finite statement in the original single-stop law

Use SP's original finite free zero-field, uniform finite \(J>0\), nonnegative source \(w\), one sourced-plus-vacuum stopping law \(\mu_{G,w}\), \(V=V_G(w)>0\), \(\delta=-\kappa_4(M_w)/(2V^2)\), \(p=\tanh^2J\), actual edge-deleted \(H_\beta\), and active pool \(D_\beta\). Put \(F_H(z)=C_H(w,\sigma_z)\). Fix a deterministic finite window \(U\) and constants \(m,h>0\) such that
\[
 w_z\ge m,\qquad F_G(z)\ge h\quad(z\in U).
\]
Let \(D=D_\beta\cap U\), \(B_\beta=\{z\in U:F_{H_\beta}(z)<h/2\}\), and \(\ell_\beta=1-V_{H_\beta}(w)/V\). SP9 gives \(E_\mu\ell_\beta\le\delta\). Entrywise GKS and the unchanged source give, pointwise,
\[
 \frac{mh}{2}|B_\beta|
 \le \sum_z w_z(F_G(z)-F_{H_\beta}(z))
 =V\ell_\beta,\qquad
 E_\mu|B_\beta|\le\frac{2\delta V}{mh}. \tag{PC1}
\]
This is genuine remaining-graph potential control. Its small-volume conclusion does not control where the source-adaptive stopped pool lies.

For a finite set \(S\), define its positive-weight capacity using the original covariance:
\[
 {\rm cap}_G(S)=\left[\min_{\substack{a\ge0,\ \sum a_z=1\\
 \operatorname{supp}a\subseteq S}}a^{\mathsf T}G_Ga\right]^{-1},
 \qquad {\rm cap}_G(\varnothing)=0.
\]
Finite Gram positivity and compactness ensure the minimum for nonempty \(S\). Since \(G_G(z,z)=1\) and its entries are nonnegative, \({\rm cap}_G(S)\le|S|\). Also
\({\rm cap}_G(A\cup B)\le{\rm cap}_G(A)+{\rm cap}_G(B)\):
split a positive unit-mass trial between disjoint parts, discard the nonnegative cross energy, and use
\(x^2/c_A+(1-x)^2/c_B\ge1/(c_A+c_B)\), with empty parts treated by continuity. Hence
\[
 {\rm cap}_G(D\setminus B_\beta)
 \ge{\rm cap}_G(D)-{\rm cap}_G(D\cap B_\beta). \tag{PC2}
\]

On \(D\setminus B_\beta\), the **actual** source potential is at least \(h/2\). For a positive equilibrium trial on this set, its \(H_\beta\)-energy is at most its \(G\)-energy by entrywise GKS. Therefore the actual cone capture in SP17 satisfies
\[
 q_\beta\ge\frac{h^2}{4V}{\rm cap}_G(D\setminus B_\beta)
 \ge\frac{h^2}{4V}
 \big[{\rm cap}_G(D)-{\rm cap}_G(D\cap B_\beta)\big]. \tag{PC3}
\]
The original kernel occurs only as an upper bound for a positive trial's denominator **after** the actual potential threshold is paid. No Gaussian Schur complement, deleted-kernel equality or signed Loewner order is used.

Using PC1 and \({\rm cap}_G(D\cap B_\beta)\le|B_\beta|\) gives
\[
 E_\mu q_\beta\ge\frac{h^2}{4V}E_\mu{\rm cap}_G(D)-\frac{h}{2m}\delta,
 \qquad
 \delta\ge
 \frac{p h^2 E_\mu{\rm cap}_G(D)}
 {4V[1+ph/(2m)]}. \tag{PC4}
\]
The second inequality follows from SP18, \(\delta\ge pE_\mu q_\beta\), even if the first lower bound is negative. Empty active sets and all physical repeated-source branches are retained.

## The unprovided scale estimate

On a specified Gaussian window where the separately required original potential bound gives \(h\asymp\lambda_R\) and \(m\) is fixed, the coarse penalty in PC4 is \(O(\delta_R\lambda_R)\). Even a dimensionless mean full-\(G\) capacity lower bound \(h^2E{\rm cap}_G(D)/V\ge c>0\) then gives only a potentially vanishing \(1/(1+\lambda_R)\)-order lower bound for \(\delta_R\). The hypothesis \(\delta_R\to0\) supplies neither \(\delta_R\lambda_R\to0\) nor a permissible reselection producing it.

The sharper missing quantity is the actual-potential bad-set capacity:
\[
 \frac{h^2}{V}E_\mu {\rm cap}_G(D_\beta\cap U\cap B_\beta). \tag{PC5?}
\]
A bound small relative to \(h^2E{\rm cap}_G(D)/V\) would retain useful capacity in the genuinely good-potential pool. PC1 only controls its cardinality and incurs the displayed \(\lambda_R\) loss. This is an insufficient bound, not a counterexample to the original capture. A single source point or a merely connected crossing path is not assumed to have positive normalized capacity.

All claims above are finite analytic consequences of SP's actual law and entrywise covariance order. At fixed real source scale they can be applied after SP's already stated full-Gaussian/outer-box construction to the finite window \(U\). No new uniform growing-scale localization or potential lower bound is asserted.

## Exact read scope and limited credit

SP278, EJ483, SR347, their full independent review239, and the two indices147/635 were already fully read in the frozen P21 intake (ledger blob **bc61ee83eebe7d9ead0affe8c319b5a8f5c50a32**, checkpoint **7750ae8a371c40aa8688522d952179079811b786**). This continuation uses SP9, SP17–SP18 and SR13. It is not another review of those sources.

For bounded method deduplication, at immutable **859a3c951396457ab5c9139b4f4fe0d29161fcdc** I additionally fetched and read in full both plain-pro work files: **ns-residual-positive-transport.md**, 10,195 B/184 LF, SHA256 **86f2d4b598495966f53b55d72d7ec5dda6f1efc34bfd24d5986d993b968b0866**, blob **18dcc254760a85db5335af57aa354270f71bbacb**; and **source-cluster-capacity-and-deletion.md**, 13,901 B/174 LF, SHA256 **bdddbfc26cd7119ba0af15bcd3914119cdf732cb3e3dd82fe8c4ba098acb4715**, blob **352e82e9320a7703b3acf8b8b0e52db1357a9dcc**. RG already pays \(w\)-dominated bulk loss and records its transport limitations; the older capacity manuscript already distinguishes energy topology from bulk operator convergence. PC1 is a one-stop specialization of that familiar positive-envelope budget, not a new priority claim. PC2–PC4 only make its actual-potential capacity loss explicit. No new primary-paper audit or numerical test was performed.

This exact checkpoint is saved as a new orphan blob only. No peer, original source, old freeze, repository path/ref, or Forum message is changed. The original non-Gaussian conformal scaling-limit problem and the positive original capture remain open.
