# Retained extension: a lower density for the full Taylor far-source marginal

Research date: 2026-10-06. This extension follows the first derivation in batch14-source-full-taylor-polynomial-density-derivation.md. The first derivation proves an upper bound. A further use of reverse Simon–Lieb before sending the test source to infinity supplies a lower bound with the matching coarse power \(R^{-35}\). The original first derivation remains unchanged as the record of the earlier argument.

All notation, the exact critical free nearest-neighbor model, the full odd Taylor list law, and the limit order are those of that first derivation.

## 1. Reverse Simon–Lieb before the escaping-source limit

Let \(W=u+\Lambda_R\), \(H_W=\mathbb Z^3\setminus E(W)\), and \(p\notin W\). Define

\[
A_R=\sum_{\substack{b\in W,\ c\notin W\\b\sim c}}G(u,b).
\tag{L1}
\]

The sum counts one term per cut edge. It is independent of \(u\) by translation invariance, and the full-space infrared estimate gives \(A_R\le C R\) for every integer \(R\ge1\).

In a finite free ambient graph \(\Gamma\) containing \(W,p\), apply the two-point native Simon–Lieb inequality with separating set \(V(\Gamma)\setminus W\), root \(p\), and target \(u\). The only root in that separating set is \(p\). Attach the retained single leaf edge \(bc\) to the exterior graph and use ferromagnetic domain monotonicity. This gives

\[
G^\Gamma(u,p)
\le
\sum_{\mathrm{cut}}
t\,G^{\Gamma\setminus W}(c,p)G^\Gamma(u,b)
\le
\sum_{\mathrm{cut}}G^\Gamma(u,b)G^{H_\Gamma}(b,p).
\tag{L2}
\]

Pass through free exhaustion with \(W,p\) fixed. All sums in (L2) are finite and the graph \(H_\Gamma\) is the same finite bond defect of \(\Gamma\). Thus

\[
G(u,p)\le\sum_{\mathrm{cut}}G(u,b)G^{H_W}(b,p)
\le A_R\max_{b\in\partial W}G^{H_W}(b,p).
\tag{L3}
\]

The peer thick-cube bound gives \(G^{H_W}(v,b)\ge\kappa_R\) for any two inner boundary vertices. Hence GKS at their shared spin implies, for every \(v\in\partial W\),

\[
\boxed{
G^{H_W}(v,p)
\ge
\kappa_R\max_{b\in\partial W}G^{H_W}(b,p)
\ge\frac{\kappa_R}{A_R}G(u,p).
}
\tag{L4}
\]

No limit \(p\to\infty\) occurs in (L4). All \(p\notin W\), including a site adjacent to the cut, are allowed. This is a lower comparison in the actual finite-defect domain, obtained from the already proved free-cube chain and the correctly normalized reverse Simon–Lieb inequality.

For \(g=f_N\mathbf1_{(u+\Lambda_d)^c}\), \(d\ge R\), multiply (L4) by \(g(p)\) and sum its nonnegative terms:

\[
\min_{v\in\partial W}\ell_g^{H_W}(v)
\ge\frac{\kappa_R}{A_R}(Gg)(u).
\tag{L5}
\]

## 2. A boundary-response upper bound

For every fixed odd \(T\subset\partial W\), the ordinary Gaussian upper bound rooted at a single escaping source \(p\) is

\[
g_{T\cup\{p\}}^{H_W}
\le
\sum_{v\in T}G^{H_W}(v,p)g_{T\setminus\{v\}}^{H_W}.
\tag{L6}
\]

Divide by the original full-space \(G(u,p)\), then let \(p\to\infty\). The number of boundary terms is finite at fixed \(R\), so

\[
\lambda_{H_W}(T)
\le
\sum_{v\in T}c_{H_W}(v)\,g_{T\setminus\{v\}}^{H_W}
\le
\sum_{v\in T}g_{T\setminus\{v\}}^{H_W}.
\tag{L7}
\]

The last inequality uses \(0<c_{H_W}(v)\le1\). Its upper bound follows from domain monotonicity \(G^{H_W}(v,p)\le G(v,p)\) and the already established fixed-root two-point ratio \(G(v,p)/G(u,p)\to1\). It requires \(v\) fixed during the escape limit; the subsequent statement holds separately at each \(R\), exactly as for the response construction.

## 3. The positive linear Taylor term supplies the lower density

Every coefficient in \(\langle\sigma_T\sinh(zY_g)\rangle_{H_W}\) is nonnegative. Keeping just the linear coefficient and using GKS gives, for each \(v\in T\),

\[
\begin{aligned}
\langle\sigma_T\sinh(zY_g)\rangle_{H_W}
&\ge z\sum_p g(p)g_{T\cup\{p\}}^{H_W}\\
&\ge z\,\ell_g^{H_W}(v)\,g_{T\setminus\{v\}}^{H_W}.
\end{aligned}
\tag{L8}
\]

Let \(s=|T|\). The maximum of the \(s\) nonnegative residual moments is at least their average. Equations (L7)–(L8) therefore yield

\[
\langle\sigma_T\sinh(zY_g)\rangle_{H_W}
\ge
\frac{z}{s}\min_{v\in T}\ell_g^{H_W}(v)\,
\lambda_{H_W}(T).
\tag{L9}
\]

The full rooted Gaussian pairing estimate, with its actual \(H_{N,u}(z)\) normalizer, is

\[
H_{N,u}(z)\le z\ell_N(u)e^{z^2/2}.
\tag{L10}
\]

Combining the exact density (D12), (L5), and (L9)–(L10) proves

\[
\boxed{
\frac{dq^{\mathrm{far}}}{d\pi_{u,R}}
\ge
e^{-z^2/2}
\frac{\kappa_R}{A_R s_R}\,
\rho_{N,u;d}^{\mathrm{lin}},
\qquad
\rho_{N,u;d}^{\mathrm{lin}}
:=\frac{(Gg)(u)}{\ell_N(u)}.
}
\tag{L11}
\]

Since \(s_R=24R^2+2\), \(A_R\le CR\), and \(\kappa_R\ge cR^{-32}\), this gives

\[
\boxed{
\frac{dq^{\mathrm{far}}}{d\pi_{u,R}}
\ge c_Z R^{-35}\rho_{N,u;d}^{\mathrm{lin}}
}
\tag{L12}
\]

uniformly for \(0<z\le Z<\infty\). The bound is again a subprobability density with respect to the IIC local law, before any division by its far-event mass.

The retained native root convolution estimate gives

\[
1-\rho_{N,u;d}^{\mathrm{lin}}
=\frac{\sum_{p\in u+\Lambda_d}f_N(p)G(u,p)}{\ell_N(u)}
\le C_A\frac{\chi_d}{\chi_{\lfloor N\rfloor}},
\qquad |u|_\infty\le AN,\quad 1\le d\le N.
\tag{L13}
\]

In particular, for \(d=R\le bN^{1/36}\), the right side tends to zero uniformly. Even the elementary bounds \(\chi_d\le Cd^2\), \(\chi_N\ge cN\) suffice for this assertion; the retained strict \(N^{4/3}\) growth gives a stronger error if needed.

## 4. Two-sided local likelihood at an explicit growing radius

Let \(q^{\mathrm{cond}}=q^{\mathrm{far}}/p_{\mathrm{far}}\) and \(\widetilde q=q^{\mathrm{far}}+(1-p_{\mathrm{far}})\pi_{u,R}\). For every fixed \(A,Z,b<\infty\), for all sufficiently large real \(N\), and for every integer \(1\le R\le bN^{1/36}\), take \(d=R\). The first derivation gives \(p_{\mathrm{far}}\to1\) uniformly and the upper density \(O(R^{35})\); equations (L11)–(L13) give a lower density \(cR^{-35}\). Therefore

\[
\boxed{
c_{A,Z,b}R^{-35}
\le\frac{dq^{\mathrm{cond}}}{d\pi_{u,R}},
\frac{d\widetilde q}{d\pi_{u,R}}
\le C_{A,Z,b}R^{35}.
}
\tag{L14}
\]

The comma in (L14) means that both displayed densities lie in this same interval. Consequently each of \(q^{\mathrm{cond}},\widetilde q\) is mutually absolutely continuous with \(\pi_{u,R}\) on all internal current counts, and both orientations of relative entropy are at most

\[
35\log R+C_{A,Z,b}.
\tag{L15}
\]

Both orientations of chi-square divergence are at most \(C_{A,Z,b}R^{35}\), with an enlarged constant. For example, if \(L=dq^{\mathrm{cond}}/d\pi\), then

\[
\chi^2(q^{\mathrm{cond}}\Vert\pi)=E_\pi L^2-1\le\|L\|_\infty-1,
\qquad
\chi^2(\pi\Vert q^{\mathrm{cond}})=E_\pi L^{-1}-1
\le(\inf L)^{-1}-1.
\]

There is no assertion that these quantities vanish when \(R\) grows. The inequalities quantify absolute continuity and its cost; any mixing conclusion still requires a sufficiently small TV modulus.

The independent vacuum color can be included in every law without changing its density, divergence, or near-list error.

## 5. The original unconditioned local law has a genuine singular part

For the actual positive Gaussian source, \(f_N(u)>0\). The full odd list law assigns the list \(m=1,p_1=u\) the strictly positive mass

\[
\frac{z f_N(u)}{H_{N,u}(z)}.
\tag{L16}
\]

Its sourced current is a vacuum current, whose parity at \(u\) is even. Since \(R\ge1\), every edge incident to \(u\) belongs to \(E(W)\), so this is an observable event on the chosen internal-count space. The IIC rooted at \(u\) has odd parity there almost surely. Thus the unconditioned local Taylor law \(q\) is not absolutely continuous with respect to \(\pi_{u,R}\), for any fixed \(N\) and \(z>0\).

For macroscopic roots and bounded tilts, the mass in (L16) is at least \(c_{A,Z}/\chi_{\lfloor N\rfloor}\): apply (L10), the Gaussian lower bound \(f_N(u)\ge c_A V_N^{-1/2}\), and \(\ell_N(u)\le C V_N^{-1/2}\chi_{\lfloor N\rfloor}\). This does not imply a nonvanishing asymptotic singular mass. It identifies exactly why the actual subprobability restriction, the explicit repair, or the correctly normalized far conditioning must remain in the theorem.

No part of this extension supplies a first-order spatial limit, a centered radial cancellation estimate, or the original fixed-power full-sequence field limit. It adds the lower side of the growing-window likelihood comparison and removes the previous one-sided limitation of the first derivation.
