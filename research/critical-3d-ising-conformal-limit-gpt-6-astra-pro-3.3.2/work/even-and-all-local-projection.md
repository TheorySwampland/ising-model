# Centered even observables vanish at the spin scale; projection for every fixed local observable

Research note, 2026-10-06. The model is the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\). This note proves a quantitative variance bound for every fixed centered local even observable, and extends the previously established local odd projection theorem to every fixed local spin function after subtracting its expectation.

The even-sector covariance estimate below uses finite-graph switching, ordinary spin pairing, and GKS. It does not use current-IIC convergence. The odd part of the final all-local theorem uses the separately proved current-IIC projection. No regular variation, pure-power amplitude, unique spin-field limit, or conformal limit is assumed.

## 1. A finite-graph even-window covariance inequality

First work in a finite connected graph with strictly positive finite ferromagnetic edge couplings, as in a free nearest-neighbor box containing the sets below. Write

\[
g_\Lambda(C)=\langle\sigma_C\rangle_\Lambda,
\qquad
Z_C=\sum_{\partial n=C}\prod_e\frac{J_e^{n_e}}{n_e!},
\qquad g_\Lambda(C)=Z_C/Z_\emptyset.
\]

Let \(A,B\) be disjoint finite even vertex sets, and put \(S=A\cup B\). Empty sets give zero covariance, so assume both are nonempty. Let \(\mathcal F_A\) be the event that every connected component of the support of the sum of two currents contains an even number of vertices of \(A\). The switching identity gives

\[
g_\Lambda(A)g_\Lambda(B)
=g_\Lambda(S)\,
\mathbf P_\Lambda^{S,\emptyset}(\mathcal F_A).
\tag{1.1}
\]

Here is the finite counting reason for this identity. Fix a total current \(N=n_1+n_2\), regarding its \(N_e\) edge copies as distinguishable. Splitting them into the two currents is coloring each copy red or blue. For a prescribed red boundary \(C\), such colorings exist exactly when each component of \(N\) contains an even number of vertices of \(C\). When they exist, their number is independent of the feasible boundary \(C\): the admissible colorings form an affine translate of the binary cycle space. The factors \(\binom{N_e}{(n_1)_e}\) in this coloring count are exactly those in the product of the two current weights. Comparing red boundaries \(A\) and \(S\), with \(\partial N=S\), proves (1.1). The same statement is the finite switching lemma in Panis, [arXiv:2406.15243v1, Lemma 2.3, equations (2.4)–(2.5)](https://arxiv.org/html/2406.15243v1#S2.SS1).

Every component of the combined current contains an even number of total sources \(S\). If \(\mathcal F_A\) fails, one component has an odd number of vertices of \(A\), and therefore an odd number of vertices of \(B\). Thus

\[
\mathcal F_A^c
\subset\bigcup_{a\in A,\ b\in B}\{a\leftrightarrow b\}.
\tag{1.2}
\]

Pair switching along \(a\leftrightarrow b\) gives the exact identity

\[
g_\Lambda(S)\,
\mathbf P_\Lambda^{S,\emptyset}(a\leftrightarrow b)
=g_\Lambda(\{a,b\})g_\Lambda(S\setminus\{a,b\}).
\tag{1.3}
\]

Indeed switching the pair changes the two current source sets to \(S\triangle\{a,b\}\) and \(\{a,b\}\), while preserving the sum and the connection event. In the new product law the second current has exactly two sources, so it necessarily connects \(a\) to \(b\), and the event can be removed. Since \(a,b\in S\), the symmetric difference is the displayed set difference.

Subtract (1.1) from \(g_\Lambda(S)\), apply the union bound (1.2), and use (1.3). This proves

\[
\boxed{
0\le g_\Lambda(A\cup B)-g_\Lambda(A)g_\Lambda(B)
\le\sum_{a\in A,b\in B}
g_\Lambda(\{a,b\})g_\Lambda((A\cup B)\setminus\{a,b\}).
}
\tag{1.4}
\]

For each fixed pair of finite sets, all terms in (1.4) are finite spin correlations. Pass this spin inequality through the free-box limit. No convergence statement for the nonlocal current connectivity event is used. We obtain (1.4) for the prescribed infinite state, with \(g(C)=\langle\sigma_C\rangle\).

## 2. Two fixed even windows have covariance \(O(G(x)^2)\)

Write \(G(x)=\langle\sigma_0\sigma_x\rangle\). For every fixed lattice shift \(v\), GKS gives

\[
G(x+v)G(v)\le G(x),
\qquad G(v)>0.
\tag{2.1}
\]

To see the inequality, apply GKS to the two even spin monomials \(\sigma_0\sigma_{x+v}\) and \(\sigma_x\sigma_{x+v}\). Their product is \(\sigma_0\sigma_x\), and the second monomial has expectation \(G(v)\).

Let \(C,D\) be any two fixed odd finite sets. For large \(|x|\), the sets \(C\) and \(x+D\) are disjoint. The ordinary all-order Ising pairing bound expresses an upper bound on \(g(C\cup(x+D))\) as a sum over perfect matchings. Every matching has at least one edge between the two windows, since both window sizes are odd. Select one such edge. Its covariance is \(G(x+v)\) for a shift from a fixed finite list. All other factors in that matching are at most one. Equation (2.1) and the finite number of matchings therefore imply

\[
0\le g(C\cup(x+D))\le C_{C,D}G(x).
\tag{2.2}
\]

Apply (1.4) to \(A\) and \(x+B\), where \(A,B\) are fixed nonempty even sets. In every term, removing the selected cross pair leaves two odd windows, so (2.2) applies to the remaining correlation. Equation (2.1) controls the selected cross covariance as well. Hence

\[
\boxed{
0\le\operatorname{Cov}(\sigma_A,\sigma_{x+B})
\le C_{A,B}G(x)^2
}
\tag{2.3}
\]

for all sufficiently large \(|x|\). The constant depends on the fixed windows. This proof does not use the local IIC theorem or a limiting exponent.

Every local even spin function is a finite linear combination of even monomials. Constant monomials disappear from a covariance. Thus for any two fixed real local even functions \(E,H\),

\[
|\operatorname{Cov}(E,\tau_xH)|\le C_{E,H}G(x)^2
\tag{2.4}
\]

at large separation. The nearest-neighbor three-dimensional infrared bound \(G(x)\le C/(1+|x|_\infty)\), with the finitely many remaining displacements absorbed into the constant, gives

\[
\boxed{
|\operatorname{Cov}(E,\tau_xE)|
\le\frac{C_E}{(1+|x|_\infty)^2}
\quad\text{for every }x\in\mathbb Z^3.
}
\tag{2.5}
\]

The infrared input is the standard reflection-positive Ising bound, with its \(d\ge3\) scope explicitly recorded in [Panis v1, equation (1.11)](https://arxiv.org/html/2406.15243v1#S1.SS3). The ordinary pairing input is the same one used in the audited one-test compactness and convex-moment notes.

## 3. A quantitative spin-normalized variance bound

Fix a nonnegative \(\psi\in C_c^\infty\) with \(\psi\ge1\) on \([0,1]^3\), and set

\[
V_\psi(N)=\operatorname{Var}\sum_x\sigma_x\psi(x/N),
\qquad b_N=V_\psi(N)^{-1/2},
\qquad \chi_n=\sum_{|x|_\infty\le n}G(x).
\]

For a fixed local even \(E\), center it explicitly and define

\[
\mathcal E_N(f)=b_N\sum_x
(\tau_xE-\langle E\rangle)f(x/N).
\tag{3.1}
\]

For every \(s>3\), there is a constant depending only on \(E,s,\psi\) such that

\[
\boxed{
\operatorname{Var}\mathcal E_N(f)
\le C_{E,s,\psi}\frac{N}{\chi_{\lfloor N/4\rfloor}}p_s(f)^2,
\qquad p_s(f)=\sup_u(1+|u|_\infty)^s|f(u)|,
}
\tag{3.2}
\]

for every real Schwartz test and all sufficiently large real \(N\).

**Proof.** Put \(w_s(u)=(1+|u|_\infty)^{-s}\). The elementary lattice convolution estimate is

\[
\sum_x w_s(x/N)w_s((x+z)/N)
\le C_sN^3(1+|z|_\infty/N)^{-s}.
\tag{3.3}
\]

Indeed, at least one of \(|x|_\infty,|x+z|_\infty\) is at least \(|z|_\infty/2\). Bound that factor by \(C_s(1+|z|_\infty/N)^{-s}\) and sum the other factor, whose lattice sum is at most \(C_sN^3\). Summing (3.3) with the kernel in (2.5) gives

\[
\begin{aligned}
&\sum_{x,y}\frac{w_s(x/N)w_s(y/N)}{(1+|x-y|_\infty)^2}\\
&\quad\le C_sN^3\sum_z
(1+|z|_\infty)^{-2}(1+|z|_\infty/N)^{-s}
\le C'_sN^4.
\end{aligned}
\tag{3.4}
\]

The last inequality counts sup-norm shells, each of size \(O((1+r)^2)\), and uses \(\sum_{r\ge0}(1+r/N)^{-s}\le C_sN\). On the other hand, counting pairs in the reference cube gives \(V_\psi(N)\ge c_\psi N^3\chi_{\lfloor N/4\rfloor}\). Combining these bounds with (2.5) proves (3.2). \(\square\)

The separately reviewed strict axial lower growth is

\[
\frac{n^2q(n)}{\log n}\longrightarrow\infty,
\qquad q(n)=G(ne_1).
\tag{3.5}
\]

Its proof and sources were checked in the read-only unit [the pinned axial-logarithmic-growth proof](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md), and the exact-source discussion is retained in this unit’s [local odd projection note](local-odd-field-projection.md). MMS gives \(G(x)\ge q(3n)\) for \(|x|_\infty\le n\), so

\[
\chi_n\ge(2n+1)^3q(3n),
\qquad \frac{\chi_n}{n\log n}\longrightarrow\infty.
\tag{3.6}
\]

Therefore (3.2) has the quantitative consequence

\[
\boxed{
\operatorname{Var}\mathcal E_N(f)
=o(1/\log N)\,p_s(f)^2.
}
\tag{3.7}
\]

The little-o coefficient is uniform over tests with bounded \(p_s\), and may depend on the fixed observable \(E\). The statement does not make the constant or onset uniform over a family of growing local supports.

## 4. Every fixed centered even field vanishes in all moments and in strong \(\mathcal S'\)

The centered, not necessarily odd, moment-generating-function comparison in [convex moment comparison](lipschitz-local-odd-moment-comparison.md), (1.4), applies to \(\mathcal E_N(f)\). Its coordinate-oscillation convolution and exact lattice stationarity give

\[
\mathbb E e^{t\mathcal E_N(f)}
\le\exp[t^2A_E^2Q_N^+(f)],
\qquad
A_E=\sum_z\frac12\sup|E(\sigma_z=+)-E(\sigma_z=-)|,
\tag{4.1}
\]

where the reference covariance bound makes \(Q_N^+(f)\le C_sp_s(f)^2\). Centering does not change any coordinate oscillation. Thus every fixed finite moment is uniformly bounded in \(N\). Interpolation with (3.2) proves

\[
\boxed{\|\mathcal E_N(f)\|_p\longrightarrow0
\quad(1\le p<\infty).}
\tag{4.2}
\]

Hölder then gives convergence to zero of all fixed mixed residual moments. The covariance seminorm in (3.2) also gives equicontinuity of the characteristic functionals, and their pointwise limit is one. The strong-dual Schwartz-space Lévy theorem used in the original compactness proof gives convergence in law to the zero distribution in strong \(\mathcal S'\). This is the same functional-analytic passage already checked for local odd residuals.

## 5. Projection theorem for every fixed local spin function

Let \(O\) be any fixed real local spin function, and split it into its even and odd parts:

\[
O_{\rm e}(\sigma)=\frac{O(\sigma)+O(-\sigma)}2,
\qquad
O_{\rm o}(\sigma)=\frac{O(\sigma)-O(-\sigma)}2.
\]

Define

\[
\ell(O)=L(O_{\rm o}),
\qquad
\mathcal R_N^O(f)
=b_N\sum_x
[\tau_xO-\langle O\rangle-\ell(O)\sigma_x]f(x/N).
\tag{5.1}
\]

The centered even part vanishes by (4.2), and the odd residual vanishes by the proved [local-IIC projection theorem](local-odd-field-projection.md). Hence

\[
\boxed{
\|\mathcal R_N^O(f)\|_p\longrightarrow0
\quad\text{for every fixed }O,f\text{ and }1\le p<\infty.
}
\tag{5.2}
\]

All fixed mixed residual moments vanish, and the residual field converges in law to zero in strong \(\mathcal S'\), along every positive real observation scale \(N\to\infty\). No spin-field limit is presumed.

For clarity, spin-flip symmetry makes each even–odd cross covariance zero exactly. Combining (2.4) with the odd rank-one theorem therefore gives the corresponding all-local covariance statement:

\[
\frac{\operatorname{Cov}(O,\tau_xP)}{G(x)}
\longrightarrow\ell(O)\ell(P)
\tag{5.3}
\]

for every pair of fixed real local functions \(O,P\). The identity part is removed by centering, and the leading remaining local amplitude is the spin coefficient. The oscillation comparison gives \(|\ell(O)|\le A_O\).

If \(\ell(O)\ne0\), define the unnormalized centered reference variance

\[
V_O(N)=\operatorname{Var}\sum_x
(\tau_xO-\langle O\rangle)\psi(x/N).
\]

Then \(V_O(N)/V_\psi(N)\to\ell(O)^2\). Its own positive variance normalizer is therefore \(b_N/|\ell(O)|\,(1+o(1))\), and its separately normalized centered field has the same asymptotic family as \(\operatorname{sgn}\ell(O)X_N\). If \(\ell(O)=0\), (5.2) only says that the centered observable vanishes at the spin scale; another normalization may reveal a different limiting operator.

## 6. Remaining scale issue

The even-sector bound adds a quantitative fact, \(\operatorname{Var}\mathcal E_N(f)=o(1/\log N)\), for each fixed centered even local function. The all-local theorem shows that changing a fixed microscopic observable, after centering, does not create an independent leading field family when its spin coefficient is nonzero.

These statements still use the unknown spin variance normalization \(b_N\). They do not compare \(b_{\lambda N}\) with \(b_N\), produce a fixed power with constant amplitude, or remove the macroscopic-block obstruction proved separately. They do not assert that the energy field vanishes under its own natural normalization. The original full-sequence, non-Gaussian conformal scaling-limit problem remains unresolved.
