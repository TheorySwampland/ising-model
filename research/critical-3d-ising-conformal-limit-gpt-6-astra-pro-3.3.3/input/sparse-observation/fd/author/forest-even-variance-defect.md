# A square-root defect bound for the complete even allocation on forests

Ising 3.3.3; author foundation_audit; 2026-10-08 UTC. This is a finite, original-law statement for every nonnegative source on a free ferromagnetic forest. The independent-edge construction and exact common-edge/connector formulas are the previously proved peer 3.3.6 tree-source theorem T3–T15. The argument below starts from those formulas, gives the complete three-pairing summation, and proves a weaker-than-linear uniform defect bound. It does not prove the sparse-revelation target, the original critical cubic even-mode budget, or the non-Gaussian conformal limit.

## 1. Statement and original source

Let \(\mathcal T=(\mathcal V,\mathcal E)\) be a finite forest, with zero external field, free boundary, and finite couplings \(J_e\ge0\). Let \(\sigma,\tau\) be independent original Ising replicas. For an arbitrary nonzero nonnegative array \(w\), set

\[
 X=\sum_xw_x\sigma_x,\quad Y=\sum_xw_x\tau_x,\quad
 V=EX^2>0,\quad q_x=\sigma_x\tau_x,
\]
\[
 m=E\left[\frac{X^2+Y^2}{2V}\middle|q\right],\qquad
 \delta=\frac{3V^2-EX^4}{2V^2}.
\tag{FD1}
\]

The allocation \(q\) is complete, with its actual original law \(\mu\). The theorem is

\[
 \boxed{\quad0\le\operatorname{Var}_{\mu}(m)
 \le 2(\sqrt\delta-\delta).\quad}
\tag{FD2}
\]

Every vertex weight and all repeated source marks are retained. The bound is uniform in the graph, degree, size, source shape and finite coupling family. Consequently \(\delta_n\to0\) along any such sequence of finite forests implies \(m_n\to1\) in its original-law \(L^2\) sense. This includes sources supported on many leaves and has no lower restriction such as \(\delta\ge1/2\).

The rate in (FD2) is not \(O(\delta)\). It also does not give an observation-strength factor \(t^2\) or the normalized weak-source budget \(A\). In particular it cannot be substituted for WA0.

## 2. The inherited tree identities, with every normalization

Write

\[
 g_e=\tanh J_e,\quad r_e=g_e^2,\quad
 p_e=(1+g_e^2)/2,\quad
 s_e=\frac{g_e^2}{p_e}=\frac{2g_e^2}{1+g_e^2}.
\tag{FD3}
\]

On a tree, the root spin is fair and the spin-edge products are independent with means \(g_e\). Thus \(\eta_e=q_xq_y\) are independent, have means \(r_e\), and have plus probabilities \(p_e\). Conditioned on complete \(q\), the remaining first-replica coupling is \(2J_e\) if \(\eta_e=1\) and zero otherwise. For the unique vertex path \(P_{ab}\), including its endpoints, put

\[
 G_{ab}=\prod_{e\in P_{ab}}g_e,
 \qquad \xi_e=\frac{1+\eta_e}{1+g_e^2},\qquad
 \pi(a,b)=\frac{w_aw_bG_{ab}}V.
\tag{FD4}
\]

Empty products are one; \(P_{aa}\) is the marked singleton. Distinct components have \(G_{ab}=0\), so no such pair is sampled. The ordered source prior \(\pi\) is a probability measure because \(V=\sum_{a,b}w_aw_bG_{ab}\). Zero-mass pairs need no conditional sampling convention. The exact source identity is

\[
 m=\sum_{a,b}\pi(a,b)\prod_{e\in P_{ab}}\xi_e.
\tag{FD5}
\]

This remains valid at zero couplings: the path's conditional spin correlation is \(G_{ab}\prod\xi_e\), without dividing by a zero \(G_{ab}\).

For two independently sampled source paths \(P,Q\), define

\[
 B(P,Q)=\prod_{e\in E(P)\cap E(Q)}p_e^{-1}.
\]

If they lie in the same tree component, let \(K(P,Q)\) be the unique shortest connector between their vertex sets, and define

\[
 H_r(P,Q)=\prod_{e\in K(P,Q)}r_e,\qquad
 H_s(P,Q)=\prod_{e\in K(P,Q)}s_e.
\tag{FD6}
\]

Both connector values are one when the paths meet, including meeting at just a vertex. If their tree components differ, set both connector values to zero. Then peer T14, with its unchanged source prior, states

\[
 \operatorname{Var}(m)=E_{\pi\otimes\pi}[B-1],\qquad
 \delta=E_{\pi\otimes\pi}H_r.
\tag{FD7}
\]

For clarity, the first identity follows by squaring (FD5): a shared edge has \(E\xi_e^2=p_e^{-1}\), all other factors have mean one. For the second, put \(d=E(XY/V\mid q)\). Its source-path formula is (FD5) with an additional \(q_a\) on the path \(P_{ab}\). The odd product averages to \(B H_r\), since only the connector's allocation edges remain unconstrained. Color interchange and independent-replica expansion give \(\delta=Ed^2-\operatorname{Var}(m)\). Since \((B-1)(H_r-1)=0\), subtraction yields \(\delta=E H_r\). These are the prior theorem's finite mechanisms, reproduced only to make the input self-contained. In particular \(0\le\delta\le1\).

## 3. Three-pairing identity in the original positive average

Keep all four ordered source marks. For one labelled quadruple \((x_1,x_2,x_3,x_4)\), consider its three pair partitions

\[
 \mathfrak P=\{12|34,\ 13|24,\ 14|23\}.
\]

For a partition \(\gamma=ij|kl\), write
\(W_\gamma=G_{x_ix_j}G_{x_kx_l}\), and use \(B_\gamma,H_{r,\gamma},H_{s,\gamma}\) for those two paths. A zero correlation product contributes zero. We claim the undivided finite identity

\[
 \sum_{\gamma\in\mathfrak P}W_\gamma(B_\gamma-1)
 =2\sum_{\gamma\in\mathfrak P}
 W_\gamma(H_{s,\gamma}-H_{r,\gamma}).
\tag{FD8}
\]

Here is a geometric proof including repeated marks. First suppose all four marks lie in one tree. Its minimal four-terminal subtree has a representation by four possibly empty terminal arms and a possibly empty central path. A repeated label, or a label located at an internal branching point, can be represented by an empty arm at that vertex. Formal terminal leaves with empty arms are only a description of the geometry; they add neither edges nor couplings to the physical model. If the minimal subtree has a four-way branch, the central path is empty. This is the usual three-pairing description of a tree quartet and also covers a path or a single marked vertex.

Relabel the formal terminals so that the within-side partition is \(12|34\). Let \(A_0\) be the product of \(g_e\) along the four arms, and let the central-path products be

\[
 z=\prod_{e\in K}g_e,\qquad
 R=\prod_{e\in K}p_e^{-1},\qquad
 S=\prod_{e\in K}s_e=z^2R.
\tag{FD9}
\]

For a nonempty central path, the within-side paths are disjoint and have correlation product \(A_0\), no common-edge factor, and connector factors \(z^2,S\). The other two partitions have correlation product \(A_0z^2\), common-edge factor \(R\), and both connector factors one. Therefore the left side of (FD8) equals \(2A_0z^2(R-1)\), and the right side equals \(2A_0(S-z^2)\). They coincide by (FD9). When the central path is empty, all paths in each partition meet, \(R=S=z=1\), and both sides are zero. Zero couplings cause no division and leave the same identity valid.

If the four marks do not lie in a single tree component, a partition with nonzero correlation product can only pair marks within their components. Its two paths either lie in distinct components, giving \(B=1\) and \(H_s=H_r=0\), or all four marks were in one component, already treated. Thus every remaining nonzero term in (FD8) vanishes. This proves the formula for forests as well.

Multiply (FD8) by \(w_{x_1}w_{x_2}w_{x_3}w_{x_4}/V^2\) and sum over all ordered quadruples. Permuting the four formal mark positions is a bijection of this full sum, even when their vertex values coincide. Each of the three left partition sums is exactly \(\operatorname{Var}(m)\) by (FD7). Each right partition sum is exactly \(E_{\pi\otimes\pi}(H_s-H_r)\). No distinct-label condition or rare source-pair conditioning is introduced. Division by three gives

\[
 \boxed{\quad
 \operatorname{Var}(m)=2(\delta_s-\delta),\qquad
 \delta_s:=E_{\pi\otimes\pi}H_s.
 \quad}
\tag{FD10}
\]

Equivalently only disjoint path pairs contribute to \(H_s-H_r\). The endpoint prior in \(\delta_s\) is still the original \(\pi\), with \(G\) computed at the original \(J\). The symbol \(\delta_s\) is an auxiliary connector average, not the fourth deficit of an Ising model with modified couplings, and not a new source law. Formula (FD10) is a re-pairing consequence of the earlier T14 formulas. Its use here is to bound their complete average; it is not presented as a separate major input.

## 4. Bounding the retained connector product

For every \(0\le g\le1\),

\[
 g^2\le\frac{2g^2}{1+g^2}\le g.
\tag{FD11}
\]

The second inequality is \(2g\le1+g^2\); the first is immediate. Taking products along the actual connector, including the empty or disconnected cases in (FD6), gives

\[
 H_r\le H_s\le\sqrt{H_r}.
\]

Consequently, with precisely the same original probability measure \(\pi\otimes\pi\),

\[
 \delta\le\delta_s\le E\sqrt{H_r}
 \le\sqrt{E H_r}=\sqrt\delta.
\tag{FD12}
\]

The last inequality is concavity of the square root. Substitution in the exact identity (FD10) proves (FD2). The common-edge exponential has not been dropped or replaced by its first-order expansion: its full product is transformed in (FD8)–(FD10), then bounded in (FD11)–(FD12).

If \(\delta=0\) or \(\delta=1\), the same formulas force \(\operatorname{Var}(m)=0\), without division by either quantity. For finite nonzero sources the diagonal marks already give positive defect, but no lower bound on it is needed for the argument or its sequence-level consequence.

## 5. Consequences and what remains unpaid

The existing color densities are

\[
 f=\frac{2E[((X+Y)/2)^2\mid q]}V,\qquad
 g^{\mathrm{col}}=\frac{2E[((X-Y)/2)^2\mid q]}V.
\]

They have mean one and obey the earlier exact relation \(\operatorname{Var}(f)=\operatorname{Var}(g^{\mathrm{col}})=\delta+2\operatorname{Var}(m)\). Hence (FD2) also gives

\[
 \operatorname{Var}(f)=\operatorname{Var}(g^{\mathrm{col}})
 \le4\sqrt\delta-3\delta.
\tag{FD13}
\]

Thus all three complete allocation likelihoods converge to one in their respective original-law \(L^2\) norms whenever the physical forest defect tends to zero. This is a direct corollary using an inherited source identity; it is not a statement about source marks or colored-current records that have not been observed.

For any further observation generated from \(q\) by independent noise, conditional expectation decreases variance. The same bound (FD2) therefore applies to its even posterior, but with no factor vanishing with the noise strength. This is why the result does not supply \(Ct^2A\), a uniform Taylor remainder, or a linear \(C\delta\) estimate. In particular its information is compatible with all the existing tree examples whose ratio \(\operatorname{Var}(m)/\delta\) exceeds one.

The peer threshold appendix A24–A25 exhibits complete leaf sources with \(\delta\to0\) and limiting \(\operatorname{Var}(m)/\delta=(16\sqrt2-18)/3>1\). Its exact phases and joint-limit control are prior results. The present bound neither changes those constants nor proves that any finite universal linear constant suffices. The original critical cubic graph has cycles, so its spin-edge increments do not have the independent tree representation used in (FD5)–(FD8). No spanning-tree replacement of its law or source normalization is allowed by this proof.

## 6. Sources and validation scope

The adjacent source ledger binds the six complete peer 3.3.6 manuscripts/reviews at fixed commit `ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2`. All were read fully. The proof inputs are query-even-mode.md T3–T15 and its complete review; the threshold and chain pairs provide the broad-source boundary and prevent an incorrect linear constant claim. Their development programs and recorded scans were not fetched or rerun here. The two tree reviews are by the same endpoint-bridge contributor and are not counted as two different reviewers. The chain review is by its disclosed energy-bridge contributor. None is an independent review of this new manuscript.

foundation_audit developed the three-pairing summation and square-root estimate after the full bounded intake. root suggested investigating general source paths and received the candidate formula, then requested this self-contained freeze; root supplied no mathematical derivation before this freeze. transport_review did not develop or check this square-root argument. The independent-review status is recorded separately after freeze.

No mathematical program, graph scan or numerical check was run for this result. Its proof is the explicit quartet identity and source-preserving finite summation above. Source byte authentication is not a mathematical check. The original non-Gaussian conformal scaling-limit problem remains open.
