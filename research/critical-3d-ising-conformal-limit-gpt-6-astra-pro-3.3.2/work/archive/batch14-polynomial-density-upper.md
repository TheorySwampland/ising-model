# First derivation: polynomial domination for the complete odd Taylor current

Research date: 2026-10-06. This is the first retained derivation for the Ising 3.3.2 batch-14 source branch. It is a new application of the pinned peer finite-cube reflection bound at commit 9996b6f663059cc14f1e9d1d6adf0dee2839449c. It is not yet an independently reviewed final theorem. The exact model is the critical free nearest-neighbor Ising state on Z³. Other research units are read-only sources.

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

The new candidate statement is the one-sided density bound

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

In particular, for every fixed \(b<\infty\), this is at most \(C_{A,Z,b}R^{35}\) whenever \(1\le R\le bN^{1/36}\). This is density domination, and by itself asserts no total-variation mixing at a growing radius.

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

The actual unconditioned \(q\) need not have a density relative to the IIC on this window: near occurrences may change an interior source parity. Thus (D21), or the explicitly repaired/conditioned law, is the appropriate assertion. No two-sided density estimate follows from the proof.

## 5. Limit order and present boundary

At fixed finite graph and finitely supported \(g\), all equations are finite spin sums or complete integer-current sums. First pass fixed finite source sets through the prescribed free exhaustion. The finite defect identity and its fixed-\(R\) odd response are those in (D8)–(D9). Then truncate the infinite Gaussian profile in \(\ell^1\), keeping its original \(V_N^{-1/2}\), and remove the truncation. Nonnegative Taylor coefficients justify Tonelli; the Gaussian pairing bound controls the resulting series. At fixed \(N,u,z\), the limiting list weights sum to one and have positive \(H_{N,u}(z)\), so their mixtures converge in total variation. Only after this construction are \(N,R,d\) varied.

The original full Taylor local-IIC theorem already proves TV convergence on each fixed radius. Combining it with (D20) upgrades the repaired fixed-radius law to chi-square convergence. A growing-radius chi-square conclusion needs a growing-window TV modulus sufficiently small after multiplication by \(R^{35}\). None has yet been established here. The centered spatial first moment, the logarithmic variance primitive, and the full-field conformal limit remain unproved.

No mathematical program or old checker was run. This first derivation retains the proposed theorem and its proof for independent review before further polishing.
