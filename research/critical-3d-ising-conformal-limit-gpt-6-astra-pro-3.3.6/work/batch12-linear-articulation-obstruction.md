# B12: exact articulation identities and a failed anchored source budget

Unit: Ising 3.3.6. Developer: linear/cycle contributor. Date: 2026-10-09 UTC. Status: complete mathematical draft; independent review pending. The separate unicyclic manuscript remains frozen.

The raw fourth deficit and the raw overlap precision energy have the same exact subtraction when two zero-field Ising blocks are glued at one vertex. This suggests subtracting the shared-vertex source contribution before applying a blockwise budget. The resulting uniform anchored inequality is false, already on a single edge with a nonnegative source. The ordinary unanchored obstacle/deficit comparison is not refuted.

## 1. Exact source convention at an articulation

Let L and R be finite graphs with exactly one common vertex v and disjoint edge sets. There are no other edges between the two sides. Their union H has the free, zero-field ferromagnetic Ising measure, with arbitrary finite nonnegative couplings. Let \(w_x\ge0\) be a nonzero original source on H, and write

\[
X=\sum_{x\in H}w_x\sigma_x,\qquad
C_H=E_HX^2>0,\qquad
F_i=E_H(X\sigma_i),\qquad
K_H=-\frac12\kappa_{4,H}(X).
\tag{AO1}
\]

Split the source weight at the common vertex once and only once: choose \(\alpha\in[0,w_v]\), let \(w_v^L=\alpha\), \(w_v^R=w_v-\alpha\), and retain each other source weight on its own side. Define \(X_L=\sum_{x\in L}w_x^L\sigma_x\), and similarly X_R, so that \(X=X_L+X_R\).

Integrating either side at a fixed sign of \(\sigma_v\) gives a partition function independent of that sign, by zero-field spin-flip symmetry. Consequently the marginal of each block in H is exactly its own free zero-field Ising measure. Set

\[
\mu_L=E_L(X_L\sigma_v),\qquad
\mu_R=E_R(X_R\sigma_v),\qquad
\mu=\mu_L+\mu_R=F_v.
\tag{AO2}
\]

The means \(\mu_L,\mu_R\) are nonnegative by the nonnegative original weights and ferromagnetic two-point correlations. The effective source on L is

\[
\widehat X_L=X_L+\mu_R\sigma_v,
\qquad
\widehat X_R=X_R+\mu_L\sigma_v.
\tag{AO3}
\]

These are physical nonnegative rank-one sources on the two blocks. No variance normalization has yet been applied. A block may have zero effective source; all unnormalized formulas below then still make sense.

Conditionally on \(\eta=\sigma_v\), the two blocks are independent. Spin-flip symmetry gives the representation

\[
X_L=\eta Y_L,\qquad X_R=\eta Y_R,
\tag{AO4}
\]

where \(\eta\) is a fair sign independent of the independent random variables Y_L,Y_R. Indeed, the conditional law of each \(\eta X_b\) is the same at \(\eta=+1\) and \(\eta=-1\), and conditional independence holds at each sign. Their means are \(E Y_b=\mu_b\).

For every \(i\in L\), conditional expectation at v gives

\[
E_H(X_R\sigma_i)=\mu_R G^L_{iv},\qquad
F_i=E_L(\widehat X_L\sigma_i),
\tag{AO5}
\]

and symmetrically on R. Thus the full physical response vector restricts to the effective-source response on each block. This remains true at v, where both effective responses equal \(\mu\).

## 2. The unnormalized fourth-deficit gluing identity

For a centered random variable Z with finite fourth moment, independent of a fair sign eta, direct expansion gives

\[
K\bigl(\eta(\mu+Z)\bigr)
=\mu^4-2\mu E Z^3-\frac12\kappa_4(Z),
\qquad K(W)=-\frac12\kappa_4(W).
\tag{AO6}
\]

To check the normalization, put \(V=EZ^2\). Then the symmetric field has second moment \(\mu^2+V\) and fourth moment \(\mu^4+6\mu^2V+4\mu EZ^3+EZ^4\). Substitution into \((3(EW^2)^2-EW^4)/2\), with \(EZ^4=\kappa_4(Z)+3V^2\), proves (AO6).

Let \(Z_L=Y_L-\mu_L\) and \(Z_R=Y_R-\mu_R\). The original source in H has the law \(\eta(\mu+Z_L+Z_R)\), whereas the effective block sources have the laws \(\eta(\mu+Z_L)\) and \(\eta(\mu+Z_R)\). Since the centered variables are independent, their third moments and fourth cumulants add. Equation (AO6) therefore proves

\[
\boxed{\quad
K_H=K_{L,\mathrm{eff}}+K_{R,\mathrm{eff}}-F_v^4.
\quad}
\tag{AO7}
\]

This identity uses the original source in H and exactly the effective sources of (AO3). It holds for every allowed split \(\alpha\). In fact the effective sources do not depend on that split: increasing \(\alpha\) by h adds \(h\sigma_v\) to X_L and subtracts h from \(\mu_R\), leaving \(\widehat X_L\) unchanged; the same cancellation holds on R. No comparison between the three source variances, and no division by a possibly vanishing block variance, has entered the identity.

## 3. The raw overlap precision gluing identity

Choose observer subsets \(I_L\subseteq L\) and \(I_R\subseteq R\), each containing v, and use their union I in H. Write c for the original overlap covariance, \(c_{ij}=G_{ij}^2\). All these finite covariance matrices are strictly positive definite by finite spin and overlap full support.

For \(i\in L\setminus\{v\}\) and \(j\in R\setminus\{v\}\), conditional independence and spin-flip symmetry give

\[
G^H_{ij}=G^L_{iv}G^R_{vj},
\qquad c^H_{ij}=c^L_{iv}c^R_{vj}.
\tag{AO8}
\]

Inside either observed block, the covariance is unchanged. Index v first, then \(I_L\setminus\{v\}\), then \(I_R\setminus\{v\}\). For vectors u,r of correlations with v, the full covariance is therefore

\[
c_H=\begin{pmatrix}
1&u^T&r^T\\
u&A&ur^T\\
r&ru^T&B
\end{pmatrix}.
\]

The Schur complements \(A-uu^T\) and \(B-rr^T\) are strictly positive definite on their respective index sets. Factoring this block matrix gives, for every real vector z,

\[
\begin{aligned}
z^Tc_H^{-1}z
={}&z_v^2
+(z_L-u z_v)^T(A-uu^T)^{-1}(z_L-u z_v)\\
&+(z_R-r z_v)^T(B-rr^T)^{-1}(z_R-r z_v).
\end{aligned}
\]

The inverse energies on the two blocks each contain one copy of \(z_v^2\). Hence

\[
\boxed{\quad
z^Tc_H^{-1}z
=z_{I_L}^Tc_L^{-1}z_{I_L}
+z_{I_R}^Tc_R^{-1}z_{I_R}-z_v^2.
\quad}
\tag{AO9}
\]

If one observed side consists only of v, its Schur-complement term is empty and defined to be zero. Thus (AO9) also covers that case. This is an identity of finite quadratic forms for arbitrary real z; no entrywise positivity of an inverse is assumed.

In particular, let \(p_i=F_i^2\) and \(\mathcal E_H=p^Tc_H^{-1}p\). Equation (AO5) identifies the restrictions of p with the two effective-source response vectors squared. Therefore

\[
\boxed{\quad
\mathcal E_H=\mathcal E_{L,\mathrm{eff}}
+\mathcal E_{R,\mathrm{eff}}-F_v^4.
\quad}
\tag{AO10}
\]

The identities (AO7) and (AO10) have the same physical counterterm. This is what motivates the anchored candidate below. Equation (AO9) does not assert an analogous formula for separately minimized obstacle energies: their allowed values at v must agree, and need not equal the physical \(p_v\).

## 4. The exact anchored inequality that fails

For a single original source on a finite graph containing an observed vertex v, let

\[
p_i=F_i^2,\qquad
\mathcal O_p=\min_{z\ge p}z^Tc^{-1}z,
\qquad \mathcal E=p^Tc^{-1}p.
\]

A natural sufficient input for cancelling the counterterms under articulation would be a uniform finite M in

\[
\mathcal E-F_v^4\le M(K-F_v^4).
\tag{AO11}
\]

For example, if two effective block sources satisfy this inequality at their common vertex, (AO7) and (AO10) give the same inequality for their union at that vertex. The weaker candidate replacing \(\mathcal E\) by \(\mathcal O_p\) is also of interest. **Neither candidate holds with a universal finite M**, even for a single edge and a nonnegative source.

Fix any \(0<t<1\), let H be the two-vertex graph \(\{v,u\}\) with \(\tanh J_{vu}=t\), and take

\[
X=\sigma_v+\varepsilon\sigma_u,
\qquad 0<\varepsilon\le1.
\]

Both vertices are observed. Direct moment expansion gives

\[
\begin{aligned}
C&=1+2t\varepsilon+\varepsilon^2,\\
F_v&=1+t\varepsilon,\qquad F_u=t+\varepsilon,\\
K&=1+4t\varepsilon+6t^2\varepsilon^2
+4t\varepsilon^3+\varepsilon^4,\\
c&=\begin{pmatrix}1&t^2\\t^2&1\end{pmatrix},
\qquad
c^{-1}=\frac1{1-t^4}
\begin{pmatrix}1&-t^2\\-t^2&1\end{pmatrix}.
\end{aligned}
\tag{AO12}
\]

Substituting \(p=((1+t\varepsilon)^2,(t+\varepsilon)^2)\) into the inverse matrix gives

\[
(c^{-1}p)_v=1+\frac{2t}{1+t^2}\varepsilon>0,
\qquad
(c^{-1}p)_u=\varepsilon^2+\frac{2t}{1+t^2}\varepsilon>0.
\]

Thus \(\mathcal O_p=\mathcal E\) in this example, without relying on a general inverse sign rule. Explicitly, for every \(h\ge0\),
\((p+h)^Tc^{-1}(p+h)-p^Tc^{-1}p=2h^Tc^{-1}p+h^Tc^{-1}h\ge0\).

The same substitution and the expansion of \(F_v^4\) give

\[
\begin{aligned}
K-F_v^4
&=4t(1-t^2)\varepsilon^3+(1-t^4)\varepsilon^4,\\
\mathcal E-K
&=\frac{4t^2(1-t^2)}{1+t^2}\varepsilon^2.
\end{aligned}
\tag{AO13}
\]

The first difference is strictly positive, so the exact ratio is defined:

\[
\begin{aligned}
\frac{\mathcal O_p-F_v^4}{K-F_v^4}
&=\frac{\mathcal E-F_v^4}{K-F_v^4}\\
&=1+\frac{4t^2}
{(1+t^2)\varepsilon\{4t+(1+t^2)\varepsilon\}}\\
&\sim\frac{t}{1+t^2}\varepsilon^{-1}
\longrightarrow\infty
\qquad(\varepsilon\downarrow0).
\end{aligned}
\tag{AO14}
\]

This proves the failure of both versions of (AO11) for every proposed finite M at a fixed finite positive coupling.

For the original normalized quantities, set \(s=p/C\), \(\delta=K/C^2\), and \(\mathcal O(c,s)=\mathcal O_p/C^2\). Then \(s_v^2=F_v^4/C^2\), so (AO14) is exactly

\[
\frac{\mathcal O(c,s)-s_v^2}{\delta-s_v^2}
\longrightarrow\infty.
\tag{AO15}
\]

The same original variance C occurs everywhere; it tends to 1 and stays positive. Meanwhile the ordinary unanchored ratio satisfies

\[
\frac{\mathcal O(c,s)}{\delta}
=\frac{\mathcal E}{K}\longrightarrow1.
\tag{AO16}
\]

Thus this example does not refute any fixed-factor unanchored budget. It refutes the particular attempt to subtract the one-coordinate source contribution and then control the remaining linear observation energy by the remaining fourth deficit with a universal constant.

## 5. Consequences and provenance

The effective-source and raw energy identities apply to the finite one-vertex gluing described in Sections 1–3. Their statements require neither tree blocks nor positive inverse matrices. The obstruction applies already to a two-vertex tree with its physical nonnegative rank-one source, exact overlap covariance and original normalization. It therefore cannot be repaired merely by proving the same anchored assertion on increasingly complicated cyclic blocks.

The failure leaves open an obstacle minimization that retains a variable articulation value above the physical p_v, an inequality with additional cross-block compensation, or another uniform budget for cactus or general graphs. It does not invalidate the accepted forest budget, the newly frozen unicyclic budget, the dominant-source channel result, or any independent positive-time thermal statement. The full critical cubic source-deficit comparison and the original conformal-limit proposition are unaffected and remain unresolved.

The identities and counterexample were developed after the unicyclic proof froze, while exploring a next articulation step. The coordinator received the completed formula announcement and requested a separate self-contained manuscript; no formation steps or proof were supplied by the coordinator. The present proof is direct conditional factorization, finite Schur-complement algebra and exact two-spin moments. No new literature theorem, graph scan or numerical experiment is used. The old two-point weak-channel results are not being retested; the refuted anchored statement is a different prospective induction hypothesis.

Full nonparticipant review of AO1–AO16, including both gluing identities, the zero-effective-source cases and the exact normalized obstruction, is pending.
