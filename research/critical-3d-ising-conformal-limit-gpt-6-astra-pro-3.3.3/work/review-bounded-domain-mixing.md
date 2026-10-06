# Review: absolute exterior mixing and the bounded deleted-domain ratio

Reviewed 2026-10-06. The proposed finite identities and the rare-denominator obstruction are correct. The conclusion is a limitation on an attempted deduction from an absolute mixing estimate, not a lower bound on the actual conformal response.

The bounded representation being tested is [current-endpoint-response.md](current-endpoint-response.md), Eq. (27): for a fixed opposite source pair \(B=\{s,t\}\), the four-current connection probability satisfies

\[
1-p_A=\mathbb E^{\varnothing,B}h_A(C_s),\qquad
h_A(C)=\frac{g_A(G\setminus C)}{g_A(G)}\mathbf1_{C\cap A=\varnothing}.
\tag{1}
\]

Here \(A\) is a source pair and \(C_s\) is the union cluster of \(s\). The common-reference-law identity is finite and exact. The estimate \(0\le h_A\le1\) is useful, but does not turn absolute source mixing into relative control of this ratio.

## 1. Exact probability quotient

Let \(G=(V,E)\) be a finite graph with positive zero-field ferromagnetic couplings \(J_e\). Use the current partition functions

\[
Z_A(G)=\sum_{\partial n=A}\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
g_A(G)=Z_A(G)/Z_\varnothing(G).
\]

For deterministic \(C\subseteq V\), let

\[
E_C=\{e\in E:e\cap C\ne\varnothing\},\qquad
F_C=\{n_e=0\text{ for every }e\in E_C\}.
\tag{2}
\]

All edges incident to \(C\), including edges internal to \(C\), are removed. If \(C\cap A=\varnothing\), the remaining current sum is exactly \(Z_A(G\setminus C)\): the vertices of \(C\) are isolated and carry no sources. Therefore

\[
\mathbb P_G^A(F_C)=\frac{Z_A(G\setminus C)}{Z_A(G)},\qquad
\mathbb P_G^\varnothing(F_C)=\frac{Z_\varnothing(G\setminus C)}{Z_\varnothing(G)}.
\tag{3}
\]

The zero-field current partition function, rather than the spin partition function, is being used here. An isolated nonsource vertex contributes one to a current partition function, so no power of two is missing. Dividing the two positive ratios gives

\[
\boxed{h_A(C)=\frac{\mathbb P_G^A(F_C)}{\mathbb P_G^\varnothing(F_C)}.}
\tag{4}
\]

The same formula extends to \(C\cap A\ne\varnothing\) using the convention in (1). The source-current probability of \(F_C\) is then zero, since a source cannot have all incident current counts zero. No spin correlation on a deleted source site is defined or needed.

For two source sets to which a valid absolute estimate applies,

\[
\left|\mathbb P_G^A(F_C)-\mathbb P_G^{A'}(F_C)\right|\le\varepsilon
\]

would imply only

\[
\boxed{
|h_A(C)-h_{A'}(C)|
\le\min\left\{1,\frac{\varepsilon}{\mathbb P_G^\varnothing(F_C)}\right\}.
}
\tag{5}
\]

This is a conditional consequence of an absolute estimate if one has such an estimate for the particular measures and event. Equation (5) does not assert that the cited exterior-mixing theorem holds uniformly in finite boxes or for arbitrary source pairs.

## 2. The vacuum denominator is exponentially small in the number of removed edges

Start from the graph with every edge of \(E_C\) turned off, and add those edges one at a time. For an edge \(e=\{x,y\}\) added with coupling \(J_e\), the even/odd current expansion gives

\[
\frac{Z_\varnothing(G_{\mathrm{new}})}{Z_\varnothing(G_{\mathrm{old}})}
=\cosh J_e+\sinh J_e\,g_{\{x,y\}}(G_{\mathrm{old}})
\ge\cosh J_e.
\tag{6}
\]

Only the nonnegativity of the old two-spin correlation is used. This follows from the first Griffiths inequality, or directly from the nonnegative current sum. The old graph may be disconnected; its two-spin correlation can then be zero. Multiplying (6) yields the exact bound

\[
\boxed{
0<\mathbb P_G^\varnothing(F_C)
=\frac{Z_\varnothing(G\setminus C)}{Z_\varnothing(G)}
\le\prod_{e\in E_C}\operatorname{sech}J_e.
}
\tag{7}
\]

For uniform coupling \(J>0\), write \(\lambda_J=\log\cosh J>0\). Then

\[
\mathbb P_G^\varnothing(F_C)\le e^{-\lambda_J|E_C|}.
\tag{8}
\]

Now take \(C=C_s\) under the reference law \(\mathbb P^{\varnothing,\{s,t\}}\) in a finite nearest-neighbor box. The source current connects \(s\) to \(t\), so \(C\) contains a lattice path between them. Every edge of that path belongs to \(E_C\). Hence

\[
|E_C|\ge d_G(s,t)\ge|s-t|_1.
\tag{9}
\]

At mesh \(a\), if \(|as-at|_1\ge\eta>0\), (7) gives for every such cluster

\[
\boxed{
\mathbb P_G^\varnothing(F_{C_s})
\le\exp\!\left[-\frac{\eta\log\cosh\beta_c}{a}\right].
}
\tag{10}
\]

The inequality is applied separately to each deterministic cluster set that can occur. It is not a statement that the reference cluster itself satisfies the zero-current event \(F_{C_s}\). In fact its internal edges are used to connect \(s,t\); \(F_C\) is a different event in a different current law, introduced to represent the deleted-domain ratio.

Connectedness of \(C\) is necessary for the distance argument (9). Two isolated distant vertices would not have that property. A source-pair union cluster does have it, which is why the argument applies here.

## 3. What the exponential bound does and does not imply

The direction of the inequality is essential. From a small upper bound on the denominator, one obtains

\[
\frac{\varepsilon}{\mathbb P_G^\varnothing(F_{C_s})}
\ge\varepsilon\exp\!\left[\frac{\eta\log\cosh\beta_c}{a}\right].
\tag{11}
\]

This is a lower bound on the *available error bound in (5)*, not a lower bound on \(|h_A-h_{A'}|\). In particular, for fixed positive \(\varepsilon\), that estimate eventually reduces to the trivial bound one. It does not show that the actual ratio response is large. The two source probabilities could agree exactly, or differ by much less than their absolute error certificate.

For the quotient argument itself to certify vanishing, it would need

\[
\varepsilon_a=o\!\left(\mathbb P_G^\varnothing(F_C)\right).
\tag{12}
\]

Equation (10) shows that even \(\varepsilon_a=o(e^{-c/a})\), with \(c=\eta\log\cosh\beta_c\), is only a necessary preliminary scale for that argument. It need not be sufficient: a large cluster may have many more incident edges than the connecting path used in (9), and its vacuum probability may be much smaller. There is no asserted lower bound on that probability uniform over all reference clusters.

Thus the fact that \(h_A\) is bounded does not resolve the relative-probability issue. A uniform relative estimate, direct control of the bounded ratio itself, or cancellation after integration over the reference cluster would require additional information. The present calculation supplies none of those estimates and gives no negative conclusion about conformal covariance.

## 4. Finite volume, infinite volume, and the exterior-event hypothesis

The finite identities above are independent of any mixing theorem. Their passage at fixed finite \(C\) can be written entirely in terms of local spin reweighting. With

\[
R_C(\sigma)=\exp\!\left[-\sum_{e=\{x,y\}\in E_C}J_e\sigma_x\sigma_y\right],
\]

one has

\[
\mathbb P_G^\varnothing(F_C)=\langle R_C\rangle_G,
\qquad
\mathbb P_G^A(F_C)=\frac{\langle\sigma_A R_C\rangle_G}{\langle\sigma_A\rangle_G}.
\tag{13}
\]

Turning off the edges produces exactly the ratios in (3); this proves (13). For fixed finite \(A,C\) in a nearest-neighbor model, \(R_C\) is a bounded local function. Free-box exhaustion therefore passes these quantities to the prescribed free state. The source denominator remains strictly positive for fixed finite sources in the connected positive-coupling model. The vacuum denominator is also strictly positive for fixed finite \(C\), for example because \(R_C\ge\exp[-\sum_{e\in E_C}J_e]\). Thus the quotient identity has a well-defined fixed-finite-set limit without requiring an entropy limit or a global current-cluster limit.

This fixed-set argument must not be read as a claim that a random cluster varying with the box converges in a way allowing all these ratios to be interchanged with limits. Equations (7)–(10) are uniform finite inequalities and may be used in that form. No quotient for an infinite deletion set with a zero vacuum probability is introduced.

The coordinator directly checked [Panis, arXiv:2406.15243v1](https://arxiv.org/pdf/2406.15243v1), Theorem 2.4 and Eqs. (2.8)–(2.10), before this review. The relevant input is an **absolute** exterior-event estimate with its specified source ensembles and parameter order, fixing the local window \(n\) before sending the exterior scale \(N\) large. This review does not strengthen that theorem into a finite-volume-uniform statement or a bound uniform for growing source windows.

There are two distinct compatibility requirements before even applying that theorem to (4):

* The source sets \(A,A'\) must satisfy the theorem's allowed source-change hypotheses. An arbitrary pair replacement is not justified by naming it a local change.
* The entire edge set \(E_C\) must lie in the theorem's exterior observation sigma-algebra. The condition \(C\cap A=\varnothing\) alone does not ensure this: a cluster can avoid a source and still approach its window or touch an edge crossing the observation boundary.

Even in a configuration meeting both requirements, the theorem supplies an absolute error of the type in (5), with its own scale quantifiers. It does not supply (12). In particular, choosing a mesh-dependent \(\varepsilon_a\) or letting \(n\) grow like \(a^{-1}\) needs an additional uniform quantitative result. No such choice is inferred from the fixed-window statement.

## 5. Review conclusion

The bounded deleted-domain representation remains exact and useful as an event-specific formulation. The proposed immediate deduction from absolute exterior mixing is not valid: its probability quotient has a vacuum denominator that is already exponentially small for a cluster connecting two macroscopically separated sources. This identifies a precise missing relative or integrated estimate. It neither proves a large actual Ward defect nor obstructs a future conformal argument using additional cancellations.
