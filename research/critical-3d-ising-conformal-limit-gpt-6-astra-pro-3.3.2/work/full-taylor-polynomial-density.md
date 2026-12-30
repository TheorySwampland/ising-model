# Polynomial local density for the complete odd Taylor source

Research date: 2026-10-06. Ising 3.3.2, batch 14. The model throughout is the prescribed critical free nearest-neighbor Ising state on Z³. For the complete positive odd Taylor source, the marginal on all internal current counts has a controlled near-list remainder and a polynomial density relative to the rooted current IIC. After either conditioning every occurrence to be outside the observed cube or replacing the discarded near-list marginal by the same mass of IIC, the density satisfies

\[
c_{A,Z,b}R^{-35}\le \frac{d\nu_{N,u,z,R}}{d\pi_{u,R}}\le C_{A,Z,b}R^{35}
\]

for all sufficiently large real \(N\), all \(|u|_\infty\le AN\), all \(0<z\le Z<\infty\), and every integer \(1\le R\le bN^{1/36}\). The independent vacuum color may be included. Both relative-entropy orientations cost at most \(35\log R+O_{A,Z,b}(1)\). The actual near-list probability is bounded separately with its original source normalizer.

The proof sums the partial pairing over the entire Taylor source order before estimating boundary costs. The lower bound uses reverse Simon–Lieb at finite test-source distance. These conclusions are new applications of the completely inspected peer finite-cube reflection theorem. They do not provide growing-window mixing or a centered radial Cauchy estimate. The original fixed-power non-Gaussian conformal-limit proposition remains open.

## 1. Statement and all normalizers

Use the batch-13 Gaussian definitions

\[
f_N(x)=V_N^{-1/2}e^{-|x|^2/(2N^2)},\qquad
Y_N=f_N\cdot\sigma,\qquad
\ell_N(x)=(G*f_N)(x),\qquad
H_{N,u}(z)=\langle\sigma_u\sinh(zY_N)\rangle.
\tag{D1}
\]

Thus \(\langle Y_N^2\rangle=1\), and \(H_{N,u}(z)\ge z\ell_N(u)>0\). The full rooted odd Taylor law gives every ordered occurrence list \(\mathbf p=(p_1,\ldots,p_m)\), \(m\) odd, its mass

\[
\frac{z^m\prod_i f_N(p_i)\,g_{\{u\}\triangle P(\mathbf p)}}{m!\,H_{N,u}(z)},
\qquad P(\mathbf p)=\mathop{\triangle}_{i=1}^m\{p_i\},
\tag{D2}
\]

and then samples independent currents with sources \(\{u\}\triangle P(\mathbf p)\) and \(\varnothing\), with the sourced current first. Every occurrence, including a repeated label, remains in (D2).

Let \(W=u+\Lambda_R\), \(R\ge1\) integer, and let \(d\ge R\) be an integer. Let \(\mathsf F_d\) be the event that every occurrence is outside \(u+\Lambda_d\). Project the subprobability law \(\mathcal Q_{N,u}^z(\,\cdot\,;\mathsf F_d)\) onto all internal counts of the sourced current in \(E(W)\), obtaining \(q^{\mathrm{far}}_{N,u,z;R,d}\). Let \(\pi_{u,R}\) be the corresponding internal-count restriction of the critical current IIC \(\mu_{u\infty}\).

Define

\[
\kappa_R=\frac{t^{18}}{6^{16}(4R+5)^{32}},
\qquad t=\tanh\beta_c,\qquad
s_R=24R^2+2,\qquad
L_N=\sup_x\ell_N(x).
\tag{D3}
\]

The upper density estimate is

\[
\boxed{
\left\|\frac{dq^{\mathrm{far}}_{N,u,z;R,d}}{d\pi_{u,R}}\right\|_\infty
\le
C\,e^{z^2/2}\,
R\,s_R\,\kappa_R^{-1}\frac{L_N}{\ell_N(u)}
\exp\!\left(zL_Ns_R\kappa_R^{-1/2}\right).
}
\tag{D4}
\]

Here \(C\) is fixed by the actual model and the peer exterior response lower bound, and is independent of \(N,u,z,R,d\). The bound is for a subprobability and has no division by the probability of \(\mathsf F_d\). It also holds for both internal current colors together relative to \(\pi_{u,R}\otimes(\mu_\varnothing|_{E(W)})\), because the vacuum color stays independent under this list restriction.

For \(|u|_\infty\le AN\), \(0<z\le Z<\infty\), the native Gaussian estimates give

\[
\frac{L_N}{\ell_N(u)}\le C_A,\qquad
L_N\le C\sqrt{\frac{\chi_{\lfloor N\rfloor}}{N^3}}\le C N^{-1/2}.
\tag{D5}
\]

Consequently (D4) implies

\[
\boxed{
\left\|\frac{dq^{\mathrm{far}}}{d\pi_{u,R}}\right\|_\infty
\le C_{A,Z}R^{35}
\exp\!\left(CZ R^{18}\sqrt{\frac{\chi_{\lfloor N\rfloor}}{N^3}}\right).
}
\tag{D6}
\]

In particular, for every fixed \(b<\infty\), this is at most \(C_{A,Z,b}R^{35}\) whenever \(1\le R\le bN^{1/36}\). The lower bound in Section 7 supplies the matching coarse power. Neither bound alone asserts total-variation mixing at a growing radius.

## 2. Exact defect factorization

Delete exactly \(E(W)\) from the full lattice, retaining crossing edges, to obtain \(H_W\). Keep isolated interior vertices on the same vertex set in finite volume. Put

\[
F_W=\exp\!\left(-\beta_c\sum_{e\in E(W)}\sigma_{e^-}\sigma_{e^+}\right),
\qquad
a_W=\langle F_W\rangle>0.
\tag{D7}
\]

The selected free defect state has

\[
g_A^{H_W}=\frac{\langle F_W\sigma_A\rangle}{a_W}.
\]

For every odd \(T\subset u+\partial\Lambda_R\), the peer boundary response and exact IIC mass are

\[
\lambda_{H_W}(T)
=\lim_{p\to\infty}\frac{g_{T\cup\{p\}}^{H_W}}{G(u,p)},
\qquad
\pi_{u,R}(T)
=Z_{\{u\}\triangle T}^{W}a_W\lambda_{H_W}(T).
\tag{D8}
\]

For odd \(U\subset T\), its proved lower and product bounds are

\[
\lambda_{H_W}(U)\ge c_0R^{-1}\kappa_R^{(|U|+1)/2}>0,
\qquad
\lambda_{H_W}(T)\ge
g_{T\setminus U}^{H_W}\lambda_{H_W}(U).
\tag{D9}
\]

These are full-space-normalized responses in a finite-defect graph. Their existence uses the fixed-support bulk odd response functional; no IIC theorem is applied to the inhomogeneous graph.

Let \(g(x)=f_N(x)\mathbf1_{\{x\notin u+\Lambda_d\}}\) and \(Y_g=g\cdot\sigma\). Finite current partition factorization, followed by the positive full Taylor sum, gives the exact boundary mass

\[
q^{\mathrm{far}}(T)
=
Z_{\{u\}\triangle T}^{W}a_W
\frac{\langle\sigma_T\sinh(zY_g)\rangle_{H_W}}
{H_{N,u}(z)}.
\tag{D10}
\]

In particular the denominator here is the original full-source \(H_{N,u}(z)\); the exterior defect's partition does not replace it. The source restriction is encoded by \(g\), and the actual mass of (D10) is

\[
p_{\mathrm{far}}
=
\frac{\langle\sigma_u\sinh(zY_g)\rangle}
{H_{N,u}(z)}.
\tag{D11}
\]

The conditional internal current given \(T\) is \(\mu_{\{u\}\triangle T}^{W}\) under both \(q^{\mathrm{far}}\) and \(\pi_{u,R}\). Its parity determines \(T=\{u\}\triangle\partial n_{\mathrm{in}}\), so the kernels have disjoint supports. Thus

\[
\frac{dq^{\mathrm{far}}}{d\pi_{u,R}}(n_{\mathrm{in}})
=
\frac{\langle\sigma_T\sinh(zY_g)\rangle_{H_W}}
{H_{N,u}(z)\lambda_{H_W}(T)}.
\tag{D12}
\]

Both the raw internal partition and \(a_W\) cancel only in this quotient.

## 3. Sum the partial pairing before estimating the source order

The following finite zero-field ferromagnetic inequality is useful on its own. Let \(T\) be a distinct odd set, and \(g\ge0\) have finite support disjoint from \(T\). Write

\[
\ell_g^H(v)=\sum_xG^H(v,x)g(x),\qquad
v_g^H=\sum_{x,y}g(x)G^H(x,y)g(y).
\]

Then

\[
\boxed{
\langle\sigma_T\sinh(zY_g)\rangle_H
\le
e^{z^2v_g^H/2}
\sum_{\substack{U\subset T\\|U|\ \mathrm{odd}}}
z^{|U|}
\left(\prod_{v\in U}\ell_g^H(v)\right)
g_{T\setminus U}^H.
}
\tag{D13}
\]

To prove it, retain all \(m\) ordered Taylor occurrences. Apply rooted Gaussian pairing repeatedly, always choosing an unpaired Taylor occurrence, until all such occurrences have been removed. Never expand the remaining \(T\)-moment. If an occurrence repeats a physical site, the rooted pairing inequality still holds: pairing it with another occurrence at the same site gives a summand equal to the unpaired moment, while all remaining terms are nonnegative. If it is unique, the usual finite-current source-component identity proves the recurrence. Since \(g\) and \(T\) have disjoint supports, a Taylor occurrence cannot coincide with a boundary mark.

A terminal term has \(j\) cross pairs from Taylor occurrences to distinct boundary marks \(U\), and \(q=(m-j)/2\) pairs entirely among Taylor occurrences. Both \(m\) and \(j\) are odd. At fixed \(U\), its combinatorial coefficient is exactly

\[
\binom mj j!\,(m-j-1)!!
=\frac{m!}{2^q q!}.
\tag{D14}
\]

Summing the occurrence positions supplies \(\prod_{v\in U}\ell_g^H(v)\) and \((v_g^H)^q\). The coefficient \(z^m/m!\) therefore becomes \(z^j(z^2v_g^H/2)^q/q!\). Summing \(q\ge0\) gives (D13), with no residual factorial and no unspecified source-cardinality constant.

In the present application, domain monotonicity and \(0\le g\le f_N\) give

\[
v_g^{H_W}\le1,\qquad
\ell_g^{H_W}(v)\le L_N.
\tag{D15}
\]

Divide (D13) by the denominator in (D12), apply \(H_{N,u}(z)\ge z\ell_N(u)\), cancel \(g_{T\setminus U}^{H_W}\) using (D9), and then apply the first bound in (D9). If \(s=|T|\le s_R\), this gives

\[
\frac{dq^{\mathrm{far}}}{d\pi_{u,R}}
\le
\frac{CRe^{z^2/2}\kappa_R^{-1/2}}
{z\ell_N(u)}
\sum_{\substack{1\le j\le s\\j\ \mathrm{odd}}}
\binom sj\left(zL_N\kappa_R^{-1/2}\right)^j.
\tag{D16}
\]

For every \(x\ge0\),

\[
\sum_{\substack{1\le j\le s\\j\ \mathrm{odd}}}\binom sjx^j
\le sx(1+x)^{s-1}\le sx e^{sx}.
\tag{D17}
\]

Insert \(x=zL_N\kappa_R^{-1/2}\). The factor \(z\) cancels, and (D4) follows. Finally \(Rs_R\kappa_R^{-1}=O(R^{35})\) and \(s_R\kappa_R^{-1/2}=O(R^{18})\), giving (D6).

This argument is not an average of \(C_kR^{20k+17}\). The pinned peer statement controls each fixed \(k\) and has no source-uniform assertion about \(C_k\). Even an explicit pairing estimate for those constants would need to be combined with the actual Taylor coefficients before summation. Equations (D13)–(D17) perform exactly that sum.

## 4. Near-source error, repair, and immediate consequence

For \(1\le d\le N\), the already proved complete occurrence estimate gives

\[
\delta_{N,u,z;d}:=1-p_{\mathrm{far}}
\le
C_{A,Z}\left[
\frac{\chi_d}{\chi_{\lfloor N\rfloor}}
+\frac{(1+d)^3}{N^3}
\right],
\qquad |u|_\infty\le AN,\quad 0<z\le Z.
\tag{D18}
\]

This bound counts all near occurrences before parity cancellation. Let \(q\) be the actual local current law, and define the probability

\[
\widetilde q=q^{\mathrm{far}}+\delta_{N,u,z;d}\,\pi_{u,R}.
\tag{D19}
\]

The discarded near-list marginal is a positive measure of mass \(\delta\). Therefore

\[
\operatorname{TV}(q,\widetilde q)\le\delta,\qquad
\frac{d\widetilde q}{d\pi_{u,R}}\le K+1,
\tag{D20}
\]

where \(K\) is the right side of (D4), enlarged to at least one. In particular, for every event \(E\) of all internal counts,

\[
\boxed{q(E)\le K\,\pi_{u,R}(E)+\delta.}
\tag{D21}
\]

The same assertions hold with the independent vacuum color included.

For the far-conditioned probability \(q^{\mathrm{far}}/p_{\mathrm{far}}\), the density is at most \(K/p_{\mathrm{far}}\). Hence its relative entropy is at most \(\log(K/p_{\mathrm{far}})\), and its chi-square divergence is at most \(K/p_{\mathrm{far}}-1\). In the explicit regime \(R\le bN^{1/36}\), take \(d=R\). Then \(\delta\to0\) and

\[
D\!\left(q^{\mathrm{far}}/p_{\mathrm{far}}\Vert\pi_{u,R}\right)
\le 35\log R+C_{A,Z,b}
\tag{D22}
\]

for all sufficiently large \(N\). This controls the cost of local likelihood at growing radii, without claiming that the divergence tends to zero.

The actual unconditioned \(q\) need not have a density relative to the IIC on this window: near occurrences may change an interior source parity. Thus (D21), or the explicitly repaired/conditioned law, is the appropriate assertion. The next section establishes a lower density as well.

## 5. Reverse Simon–Lieb before the escaping-source limit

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

## 6. A boundary-response upper bound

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

## 7. The positive linear Taylor term supplies the lower density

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

## 8. Two-sided local likelihood at an explicit growing radius

Let \(q^{\mathrm{cond}}=q^{\mathrm{far}}/p_{\mathrm{far}}\) and \(\widetilde q=q^{\mathrm{far}}+(1-p_{\mathrm{far}})\pi_{u,R}\). For every fixed \(A,Z,b<\infty\), for all sufficiently large real \(N\), and for every integer \(1\le R\le bN^{1/36}\), take \(d=R\). Section 4 gives \(p_{\mathrm{far}}\to1\) uniformly and the upper density \(O(R^{35})\); equations (L11)–(L13) give a lower density \(cR^{-35}\). Therefore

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

## 9. The original unconditioned local law has a genuine singular part

For the actual positive Gaussian source, \(f_N(u)>0\). The full odd list law assigns the list \(m=1,p_1=u\) the strictly positive mass

\[
\frac{z f_N(u)}{H_{N,u}(z)}.
\tag{L16}
\]

Its sourced current is a vacuum current, whose parity at \(u\) is even. Since \(R\ge1\), every edge incident to \(u\) belongs to \(E(W)\), so this is an observable event on the chosen internal-count space. The IIC rooted at \(u\) has odd parity there almost surely. Thus the unconditioned local Taylor law \(q\) is not absolutely continuous with respect to \(\pi_{u,R}\), for any fixed \(N\) and \(z>0\).

For macroscopic roots and bounded tilts, the mass in (L16) is at least \(c_{A,Z}/\chi_{\lfloor N\rfloor}\): apply (L10), the Gaussian lower bound \(f_N(u)\ge c_A V_N^{-1/2}\), and \(\ell_N(u)\le C V_N^{-1/2}\chi_{\lfloor N\rfloor}\). This does not imply a nonvanishing asymptotic singular mass. It identifies exactly why the actual subprobability restriction, the explicit repair, or the correctly normalized far conditioning must remain in the theorem.

No part of this extension supplies a first-order spatial limit, a centered radial cancellation estimate, or the original fixed-power full-sequence field limit. It supplies the lower side of the growing-window likelihood comparison while retaining the explicit near-list singular part.

## 10. A growing-window chi-square budget with the actual mixing modulus

The new density bound does not supply a rate for local current-IIC mixing. It does give a precise way to use such a rate without first bounding the source order. Fix integers

\[
R+1\le L<d\le N,\qquad 0<\kappa<1/3.
\tag{B1}
\]

Let \(\mathfrak c_R(L)\) and \(\eta_R(d)\) be the actual single-pair inner/outer mixing and local-IIC TV moduli in the pinned odd source-channel theorem, equations (23)–(25). The current in those definitions is a single source current; no mixing theorem for an arbitrary source set or defect domain is being added.

Set

\[
\mathcal S_\kappa(R,L,d)
=L^2(d-L)^{-\kappa}
+R^2(d-R)^{-\kappa}
+\mathfrak c_R(L)+\eta_R(d).
\tag{B2}
\]

For the complete far-list subprobability and its IIC repair, the following bound is unconditional:

\[
\boxed{
\operatorname{TV}(\widetilde q,\pi_{u,R})
\le\min\{1,C_{Z,\kappa}\mathcal S_\kappa(R,L,d)\}.
}
\tag{B3}
\]

To prove it, condition on the exact ordered list on \(\mathsf F_d\). Its parity source set is nonempty and odd, lies outside \(u+\Lambda_d\), and has cardinality \(k\le m\). Apply the fully proved fixed-source bound to the translated window. Its coefficients are \(L^2\binom{k}{2}\), \(kR^2\binom{k-1}{2}\), and \(k\), followed by the two qualitative single-pair moduli. The rooted pairing bound gives

\[
\mathcal Q_{N,u}^z(m=2j+1)\le\frac{(z^2/2)^j}{j!},
\qquad
E_{\mathcal Q_{N,u}^z}(m^r)\le C_{r,Z}
\tag{B4}
\]

for every fixed integer \(r\). Therefore all the displayed coefficients can be averaged over the original far subprobability. Its missing mass is placed exactly on \(\pi_{u,R}\), giving no additional near-list term in (B3). In particular there is no division by \(p_{\mathrm{far}}\) in this step.

Let \(F=dq^{\mathrm{far}}/d\pi\), \(p=p_{\mathrm{far}}\), and let \(K\ge1\) denote the upper bound (D4). Then \(0\le F\le K\), \(E_\pi F=p\), and \(d\widetilde q/d\pi-1=F-p\). Its positive and negative centered parts have the same mean, equal to \(\operatorname{TV}(\widetilde q,\pi)\). Since \(F-p\in[-p,K-p]\), the elementary mean-zero calculation yields

\[
\boxed{
\begin{aligned}
\chi^2(\widetilde q\Vert\pi)
&=E_\pi(F-p)^2\\
&\le
\min\{p(K-p),\,K\operatorname{TV}(\widetilde q,\pi)\}\\
&\le
K\min\{1,C_{Z,\kappa}\mathcal S_\kappa(R,L,d)\}.
\end{aligned}
}
\tag{B5}
\]

For the genuinely conditioned probability, the normalizer is explicit:

\[
\operatorname{TV}(\widetilde q,\pi)
=p\,\operatorname{TV}(q^{\mathrm{cond}},\pi),
\qquad
\chi^2(\widetilde q\Vert\pi)
=p^2\,\chi^2(q^{\mathrm{cond}}\Vert\pi).
\tag{B6}
\]

This follows by substituting \(d q^{\mathrm{cond}}/d\pi=F/p\). Thus (B5) controls the conditional chi-square as well, with the necessary factor \(p^{-2}\).

One explicit sufficient, still conditional, power-window regime is as follows. Fix \(0<\alpha<\kappa/140\), take

\[
R_N=\lfloor N^\alpha\rfloor,\quad
L_N^{\mathrm{buf}}=\lfloor N^{\kappa/8}\rfloor,\quad
d_N=\lfloor N^{1/2}\rfloor.
\tag{B7}
\]

These radii are admissible for large \(N\). The density factor is \(O(R_N^{35})\), and the two explicit terms in (B2), after multiplication by this factor, tend to zero: their exponents are at most \(35\alpha-\kappa/4<0\) and \(37\alpha-\kappa/2<0\). Moreover \(p_{\mathrm{far}}\to1\) by the retained susceptibility growth. Therefore the additional condition

\[
R_N^{35}
\left[
\mathfrak c_{R_N}(L_N^{\mathrm{buf}})+\eta_{R_N}(d_N)
\right]\longrightarrow0
\tag{B8}
\]

would imply \(\chi^2(q^{\mathrm{cond}}\Vert\pi_{u,R_N})\to0\) and \(\chi^2(\widetilde q\Vert\pi_{u,R_N})\to0\), uniformly in macroscopic roots and bounded positive tilts. Equation (B8) is not proved. Fixed-radius convergence of the two moduli cannot establish it at \(R_N=N^\alpha\).

For the actual unconditioned law, (D20) adds the explicit near-list error to the TV comparison. Its singular part precludes an unconditioned chi-square statement relative to the IIC at finite \(N\).

## 11. The centered spatial score remains a separate estimate

For a nearest-neighbor \(w\) of \(u\), choose \(R\ge1\) so the edge \(e=\{u,w\}\) lies in \(E(W)\). Define

\[
\Psi_e(n)=t^{1-2(n_e\bmod2)},\qquad
\xi_e=\Psi_e-1,
\]

\[
\mathcal H_W(T)=
\frac{Z_{\{w\}\triangle T}^{W}}{Z_{\{u\}\triangle T}^{W}}-1.
\tag{B9}
\]

The pinned boundary-parity proof gives, under the rooted IIC,

\[
E_\pi\mathcal H_W=0,\qquad
E_\pi\mathcal H_W^2\le(t^{-1}-t)d_{u,w}(W),
\tag{B10}
\]

where \(d_{u,w}(W)\) is the TV distance between the two IIC exterior restrictions. The exterior includes crossing edges. The conditional inner current kernel in (D12) makes

\[
E[\xi_e\mid T,\mathsf F_d]=\mathcal H_W(T).
\]

On the entire actual Taylor law, the exact source-toggle identity gives

\[
E_{\mathcal Q_{N,u}^z}\xi_e
=\frac{H_{N,w}(z)}{H_{N,u}(z)}-1.
\]

Consequently the full response splits as

\[
\boxed{
\frac{H_{N,w}(z)}{H_{N,u}(z)}-1
=
\langle\mathcal H_W,F-p\rangle_{L^2(\pi)}
+\varepsilon_{\mathrm{near}},
\qquad
|\varepsilon_{\mathrm{near}}|
\le (t^{-1}-1)\delta_{N,u,z;d}.
}
\tag{B11}
\]

The last constant bounds \(|\xi_e|\), because \(t^{-1}-1\ge1-t\). The equality uses the actual near-list contribution, rather than a nonexistent projection identity on a list with extra interior sources.

Combining (B5), (B10), and (B11) gives the concrete bound

\[
\boxed{
\left|\frac{H_{N,w}(z)}{H_{N,u}(z)}-1\right|
\le
(t^{-1}-1)\delta_{N,u,z;d}
+\left[
(t^{-1}-t)d_{u,w}(W)
K\min\{1,C_{Z,\kappa}\mathcal S_\kappa(R,L,d)\}
\right]^{1/2}.
}
\tag{B12}
\]

Without \(L<d\), replace the final minimum by one. This is the complete-source version of the finite-port centered boundary budget, with a source-uniform polynomial density at the explicit mesoscopic scale. It is an interface for the missing signed spatial input. No rate has been supplied for \(d_{u,w}(W)\) or for the growing-window moduli.

In particular, multiplication by \(N\) in (B11) still requires control of the signed inner product itself, or a sufficient decay of the product in (B12) after multiplication by \(N^2\). With \(d=R\le bN^{1/36}\), the near term already satisfies \(N\delta\to0\) by \(\chi_N/N^{4/3}\to\infty\); the boundary pairing remains unestimated at that first-order scale.

The old positive-tilt profile theorem already gives its own order-\(1/N\) bound on neighboring Gaussian magnetization profiles and an order-\(z^2/N\) bound on the normalized nonlinear profile. These are prior results, not consequences newly claimed from (B12). They still allow a nonzero macroscopic response and do not determine the centered radial primitive.

## 12. Scope and source

The substantive new argument sums the complete positive Taylor series before estimating its variable source cardinality. It obtains upper and lower local density bounds at an explicit growing radius, with exact defect and source normalizers and an explicit singular near-list remainder. The result concerns internal count marginals after summing every source order. It does not assert convergence or absolute continuity of the full distant label geometry, whole infinite current configurations, or entire IIC component records.

The pinned peer input is [finite-cube-reflection-polynomial-density.md at 9996b6f](https://github.com/TheorySwampland/ising-model/blob/9996b6f663059cc14f1e9d1d6adf0dee2839449c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/finite-cube-reflection-polynomial-density.md), Git blob 08c2cbf173a99bbccb694732d1fc05f3263b3185. Its full proof, its complete independent review, and the predecessor radius-density and source-normalized Simon–Lieb proofs were read and reconstructed. The boundary-parity source-martingale and local odd source-channel proofs were also read completely. Their old fixed-port bound \(C_kR^{20k+17}\) retains its fixed-\(k\) quantifier; it is not averaged without a bound on \(C_k\).

The own-unit input [full-taylor-local-current-limit.md](full-taylor-local-current-limit.md) was read in full. Its complete source law, repeated-label convention, occurrence estimate, and fixed-window local IIC limit are retained. The native Gaussian bounds were checked in [positive-tilt-source-multiplicity.md](positive-tilt-source-multiplicity.md), the Gaussian part of §7 including (PT27)–(PT29a), and [positive-tilt-radial-response.md](positive-tilt-radial-response.md), §§1–3. The complete [susceptibility-growth adoption proof](review-susceptibility-growth-adoption.md) was reread for the strict \(N^{4/3}\) consequence.

The applicable primary portions were reopened: [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2), (1.6)–(1.7) and the sharp-length convention; [ADCTW, 2018 author PDF](https://www.unige.ch/~duminil/publi/2018universality_pfaffian.pdf), Appendix A on PDF indices 47–49; and [Panis v1](https://arxiv.org/html/2406.15243v1), Theorem 2.4, Theorem 3.1 with its local construction, and Section 5. The applicable current-IIC input is qualitative in dimension three. Existing corrections to the displayed good-event complement, FK domination, endpoint box and order of regular-scale choice are retained from the previous own-unit audit. No higher-dimensional quantitative conclusion is imported.

The separate source audit records exact hashes and distinguishes full-document reading from the targeted Gaussian and older-primary checks. These proofs and inequalities are analytical; no finite-current cutoff, mathematical executable or prior checker was run.

## 13. Limit order and collaboration


At fixed finite graph and finitely supported \(g\), all equations are finite spin sums or complete integer-current sums. First pass fixed finite source sets through the prescribed free exhaustion. The finite defect identity and its fixed-\(R\) odd response are those in (D8)–(D9). Then truncate the infinite Gaussian profile in \(\ell^1\), keeping its original \(V_N^{-1/2}\), and remove the truncation. Nonnegative Taylor coefficients justify Tonelli; the Gaussian pairing bound controls the resulting series. At fixed \(N,u,z\), the limiting list weights sum to one and have positive \(H_{N,u}(z)\), so their mixtures converge in total variation. Only after this construction are \(N,R,d\) varied.


The first upper derivation and the subsequent lower derivation were retained separately before this consolidation. The root investigator independently checked the complete first derivation, including its factorial count and full source denominator, and checked the proposed reverse Simon–Lieb orientation. These exchanges are collaboration; a complete final-file review is recorded separately when available. No historical own-unit file, other unit, or remote repository path was changed by this source branch.

The independent amplitude review identified a constant-dependence omission in the first consolidated version: the mixing budgets (B3), (B5), and (B12) inherit the fixed-source constant's dependence on \(\kappa\). These displays now explicitly use \(C_{Z,\kappa}\); the polynomial density constants are unchanged and no uniformity as \(\kappa\) approaches an endpoint is claimed.
