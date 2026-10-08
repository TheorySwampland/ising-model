# All-order clock response with local constants

Research date: 2026-10-08. This note takes the established [normalized four-state clock comparison](../work/signed-energy-product.md) as an input. It does not repeat the coefficient-one energy audit. The result is a volume-independent bound on every local coupling derivative of a clock character, and hence on higher connected Ising energy cumulants and derivatives of the negative fourth spin cumulant. The proof is a local edge expansion and the ordinary cumulant partition formula; no finite scan or arbitrary-coordinate positivity cone is used.

## Statement

Let \(\kappa\) be any finite real zero-field Ising coupling field on a finite free graph, and let \(J_e\ge|\kappa_e|\). In the associated four-state clock model, the Gibbs exponent is

\[
2\sum_e\kappa_e g_e(\theta),
\qquad
g_e(\theta)=\cos(\theta_u-\theta_v)\in\{-1,0,1\}.
\]

For any integer character vector \(p\), write

\[
f_p(\theta)=\cos(p\cdot\theta),\qquad
c_p(\kappa)=\langle f_p\rangle_\kappa^{\rm clock}.
\]

Fix an ordered list of inserted edges \(e_1,\ldots,e_n\), allowing repetitions, and assume \(J_e>0\) on every inserted edge. The established normalized character theorem gives \(c_p(J)\ge0\) and \(|c_p(\kappa)|\le c_p(J)\).

Put \(a_e=\coth J_e\), and define the exact local insertion factors

\[
L_e(m)=
\begin{cases}
1,&m=0,\\
a_e,&m\text{ odd},\\
(1+a_e^2)/2,&m\ge2\text{ even}.
\end{cases}
\tag{1}
\]

For \(I\subseteq\{1,\ldots,n\}\), let \(m_e(I)\) count occurrences of edge \(e\) among the indexed insertions in \(I\), and set

\[
L(I)=\prod_e L_e(m_e(I)).
\]

Let

\[
F_r=\sum_{k=0}^r k!\,S(r,k),\qquad F_0=1,
\]

where \(S(r,k)\) are Stirling numbers of the second kind. Define

\[
\mathcal B_n(J;e_1,\ldots,e_n)
=
\sum_{I\subseteq\{1,\ldots,n\}}L(I)F_{n-|I|}.
\tag{2}
\]

Then

\[
\boxed{
\left|
\partial_{\kappa_{e_1}}\cdots\partial_{\kappa_{e_n}}
c_p(\kappa)
\right|
\le
2^n\mathcal B_n\,c_p(J).
}
\tag{3}
\]

The convention \(\mathcal B_0=1\) includes the original character comparison. The constants contain no ambient-volume or global partition-ratio factor.

A simpler bound is

\[
\mathcal B_n
\le
A_{n+1}\prod_{r=1}^n\coth J_{e_r},
\qquad
A_m=\sum_{k=1}^m S(m,k)(k-1)!.
\tag{4}
\]

The first values are \(A_1=1,A_2=2,A_3=6,A_4=26,A_5=150\). The sharper formula (2) handles repeated edges without charging one factor of \(\coth J_e\) per repetition.

## Local edge replacement

For a comparison edge \(e=uv\), put

\[
t=\tanh J_e\in(0,1),\qquad
g=\cos(\theta_u-\theta_v),\qquad
h=\cos(2\theta_u-2\theta_v).
\]

On the four-state clock, \(g^2=(1+h)/2\) and \(gh=g\). Thus

\[
e^{2J_eg}
=
\cosh^2J_e\,[1+2tg+t^2h].
\tag{5}
\]

For every positive odd power of \(g\),

\[
g^m e^{2J_eg}
=
\cosh^2J_e\,[t+(1+t^2)g+th].
\tag{6}
\]

For every positive even power,

\[
g^m e^{2J_eg}
=
\cosh^2J_e
\left[
\frac{1+t^2}{2}+2tg+\frac{1+t^2}{2}h
\right].
\tag{7}
\]

Each displayed coefficient is nonnegative. In the formal basis \((1,g,h)\), the coefficient vector in (6) is bounded componentwise by \(t^{-1}\) times the vector in (5). The coefficient vector in (7) is bounded componentwise by \((1+t^2)/(2t^2)\) times that vector. These are precisely the factors in (1); each is also bounded by \(t^{-m}\).

This coefficient comparison can be integrated despite the fact that individual cosines need not be pointwise positive. Under uniform clock measure, every product of real cosine characters has nonnegative expectation: the product-to-sum identity expresses it as an average of characters, whose Haar expectations are either \(0\) or \(1\). Expand the other positive edge weights using (5), include \(f_p\), and apply the componentwise replacement one edge at a time. Division by the same positive comparison partition function gives

\[
0\le
\left\langle f_p\prod_{r\in I}g_{e_r}\right\rangle_J
\le L(I)c_p(J).
\tag{8}
\]

Repeated insertions are grouped into their actual powers before applying (6) or (7). Zero comparison couplings on uninserted edges cause no difficulty.

For the signed background, product-to-sum expresses \(f_p\prod_{r\in I}g_{e_r}\) as a positive average of single cosine characters. Applying the established normalized comparison to each character, followed by the triangle inequality, proves

\[
\left|
\left\langle f_p\prod_{r\in I}g_{e_r}\right\rangle_\kappa
\right|
\le
\left\langle f_p\prod_{r\in I}g_{e_r}\right\rangle_J
\le L(I)c_p(J).
\tag{9}
\]

This is the source-containing raw-moment bound needed below.

## Distinguished-block cumulant bound

Finite-state differentiation gives

\[
\partial_{\kappa_{e_1}}\cdots\partial_{\kappa_{e_n}}c_p(\kappa)
=
2^n\operatorname{cum}^{\rm clock}_\kappa
(f_p,g_{e_1},\ldots,g_{e_n}).
\tag{10}
\]

In the cumulant partition formula, exactly one block contains \(f_p\). Let \(I\) be the indexed edge insertions in that block. Its raw moment is bounded by (9). Every other block is a raw moment of variables bounded by \(1\), and therefore has absolute value at most \(1\).

If the remaining \(n-|I|\) indices form \(k\) blocks, the cumulant coefficient has absolute value \(k!\). There are \(S(n-|I|,k)\) such partitions. Summing first over those partitions, then over \(I\), proves

\[
\left|
\operatorname{cum}^{\rm clock}_\kappa
(f_p,g_{e_1},\ldots,g_{e_n})
\right|
\le c_p(J)\sum_I L(I)F_{n-|I|},
\]

which is (3).

For (4), use \(L(I)\le\prod_{r\in I}a_{e_r}\le\prod_{r=1}^n a_{e_r}\), since \(a_e\ge1\). The identity

\[
\sum_{j=0}^n\binom njF_{n-j}=A_{n+1}
\]

follows by selecting the block that contains one distinguished element in a partition of \(n+1\) elements.

For example,

\[
\mathcal B_1=1+\coth J_{e_1}.
\]

If \(e_1=e_2=e\), then

\[
\mathcal B_2=3+2\coth J_e+\frac{1+\coth^2J_e}{2}.
\]

More generally, if an edge occurs \(m_e\) times in the full insertion list, then

\[
\mathcal B_n\le
A_{n+1}\prod_{e:\,m_e>0}\Gamma_e(m_e),
\qquad
\Gamma_e(m)=
\begin{cases}
\coth J_e,&m=1,\\
(1+\coth^2J_e)/2,&m\ge2.
\end{cases}
\tag{11}
\]

Indeed, (1) is bounded by \(\Gamma_e(m_e)\) for every sublist. Thus repeated derivatives need not incur an exponentially growing local coupling factor.

## Connected energy consequence

Take two probe edges \(e=xy\) and \(f=uv\), and write \(E_e=\sigma_x\sigma_y\), \(E_f=\sigma_u\sigma_v\). The already established clock identity is

\[
\operatorname{Cov}_\kappa(E_e,E_f)
=
c_{p_-}(\kappa)-c_{p_+}(\kappa),
\]

where the two characters are \(\cos(\theta_x+\theta_y-\theta_u-\theta_v)\) and \(\cos(\theta_x+\theta_y+\theta_u+\theta_v)\). Their positive-reference sum is

\[
c_{p_-}(J)+c_{p_+}(J)
=
G_J(x,u)G_J(y,v)+G_J(x,v)G_J(y,u).
\tag{12}
\]

Differentiate this identity \(n\) times. The derivative of the Ising covariance is the joint connected cumulant of the two probe energies and the \(n\) inserted energies. Applying (3) separately to its two characters gives

\[
\boxed{
\begin{aligned}
&
\left|
\operatorname{cum}_\kappa
(E_e,E_f,E_{e_1},\ldots,E_{e_n})
\right|\\
&\quad\le
2^n\mathcal B_n
\left[
G_J(x,u)G_J(y,v)+G_J(x,v)G_J(y,u)
\right].
\end{aligned}
}
\tag{13}
\]

This includes repeated probe or insertion edges. It retains the same two-propagator spatial envelope as the original covariance theorem; the added connected energy insertions cost only the explicit local constants. It is not an assertion about integrating a growing number of insertions over a large region.

For a homogeneous critical cubic reference, every inserted comparison coupling is \(\beta_c>0\). The simpler uniform constant is

\[
2^n A_{n+1}\coth^n\beta_c.
\tag{14}
\]

It is independent of the signed geometry, system volume, separation of the probes, and the locations of the extra insertions.

## Four-leg consequence

For four spin sources, let

\[
Q_\kappa=-U_4^\kappa,\qquad
p=\delta_{x_1}+\delta_{x_2}+\delta_{x_3}+\delta_{x_4}.
\]

The established replica identity is \(Q_\kappa=2c_p(\kappa)\). Equation (3) gives

\[
\boxed{
\left|
\partial_{\kappa_{e_1}}\cdots\partial_{\kappa_{e_n}}Q_\kappa
\right|
\le2^n\mathcal B_n Q_J
\le
2^nA_{n+1}Q_J\prod_{r=1}^n\coth J_{e_r}.
}
\tag{15}
\]

Because the constants do not depend on the source positions, the same result holds for \(Q_\kappa=-\operatorname{cum}_\kappa(M_1,M_2,M_3,M_4)\), where each \(M_i\) is a finite linear spin sum with nonnegative weights. Expand in the four source positions, keep every weight fixed, and use the triangle inequality. Four disjoint smooth supports may be retained throughout.

Thus a vanishing normalized positive-reference fourth cumulant forces every fixed-order local coupling derivative of the corresponding signed four-leg cumulant to vanish at least at the same rate, provided the inserted comparison couplings have a fixed positive lower bound. This conditional statement does not prove that the positive-reference cumulant vanishes or survives.

## Order and local Taylor control

The combinatorial constants have the exponential generating function

\[
\sum_{n=0}^\infty A_{n+1}\frac{z^n}{n!}
=\frac{e^z}{2-e^z},
\qquad |z|<\log2.
\tag{16}
\]

For a finitely supported coupling direction \(\delta\), put

\[
s_J(\delta)=\sum_e|\delta_e|\coth J_e,
\]

assuming \(J_e>0\) on its support. Summing the mixed derivatives in (15) gives

\[
\left|
\frac{d^n}{d\lambda^n}Q_{\kappa+\lambda\delta}
\bigg|_{\lambda=0}
\right|
\le
2^n A_{n+1}Q_J\,s_J(\delta)^n.
\tag{17}
\]

The majorant (16) supplies a volume-independent local Taylor radius \(2|\lambda|s_J(\delta)<\log2\). The same statement applies to the two-probe energy covariance with \(Q_J\) replaced by the bracket in (13). These are local analytic bounds, not a volume-independent estimate for perturbations whose weighted support size diverges.

## Limit and scope

All proofs above concern normalized finite-volume laws. For a fixed finite source set and fixed finite insertion list, the critical local convergence and finite-tilt identity pass the raw moments, cumulants, and local derivatives to the canonical infinite signed state with \(|\kappa_e|\le\beta_c\). Equation (14) then keeps the same uniform constant.

Marked comparison edges with \(J_e=0\) are excluded from the local relative bound because \(\coth J_e\) is undefined there. Introducing positive comparison couplings and taking a limit is legitimate only when the resulting bound has a controlled limit; no such uniform zero-coupling assertion is made.

The result controls arbitrarily high but fixed local derivative order. It does not by itself provide extensive-source summability, a continuum defect field, or a non-Gaussian critical limit.
