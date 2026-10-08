# Normalized derivative bound for a four-leg deficit

Research date: 2026-10-08. This note uses the already proved [normalized clock-character comparison](../work/signed-energy-product.md) to control a signed four-leg coupling response. A positive quadratic numerator gives a sharp logarithmic response bound and a corresponding local current-intensity bound. No scan, general-order cumulant monotonicity theorem, or new comparison of unnormalized partition functions is used.

## Notation and result

Work on a finite graph with free boundary and zero field. For a finite real coupling field \(L\), write

\[
Q_L(x_1,x_2,x_3,x_4)=-U_{4,L}(x_1,x_2,x_3,x_4).
\]

The four labels may repeat. For a pair \(e=uv\) of distinct vertices, \(D_e\) means differentiation with respect to the dimensionless coefficient of \(\sigma_u\sigma_v\). An absent edge may be included with coefficient zero. Let \(J\ge|\kappa|\), and put \(G_e=G_J(u,v)\).

The first bound has no division by \(Q_J\) and permits \(J_e=0\):

\[
\boxed{\quad
|D_eQ_\kappa|\le D_eQ_J+4G_eQ_J.
\quad}
\tag{1}
\]

Here \(D_eQ_J\ge0\) and \(Q_J\ge0\). If \(J_e>0\) and \(Q_J>0\), then

\[
\boxed{\quad
0\le D_e\log Q_J
\le2\bigl(\coth J_e-G_e\bigr)
\le\frac4{\sinh(2J_e)}.
\quad}
\tag{2}
\]

Consequently, for \(J_e>0\),

\[
\boxed{\quad
|D_eQ_\kappa|
\le2\bigl(\coth J_e+G_e\bigr)Q_J.
\quad}
\tag{3}
\]

The zero-deficit interpretation of (3) is proved separately below. These statements also hold for a fixed finite four-leg smear with nonnegative weights.

## Clock response identity

For the clock model associated with two identical Ising replicas, define

\[
c_p(L)=\langle\cos(p\cdot\theta)\rangle_L^{\rm clk},
\qquad
p=\mathbf1_{x_1}+\mathbf1_{x_2}+\mathbf1_{x_3}+\mathbf1_{x_4},
\qquad
q=\mathbf1_u-\mathbf1_v.
\]

The established replica identities give

\[
Q_L=2c_p(L),
\qquad
c_q(L)=G_L(u,v).
\tag{4}
\]

Since the clock exponent contains \(2L_e\cos(q\cdot\theta)\), differentiation and the product-to-sum identity yield

\[
D_ec_p(L)
=c_{p+q}(L)+c_{p-q}(L)-2c_p(L)c_q(L).
\tag{5}
\]

All terms are normalized clock expectations. Character comparison gives \(|c_r(\kappa)|\le c_r(J)\) for every integer charge \(r\), with \(c_r(J)\ge0\). Thus

\[
\begin{aligned}
|D_eQ_\kappa|
&\le2[c_{p+q}(J)+c_{p-q}(J)]+4c_p(J)c_q(J)\\
&=D_eQ_J+8c_p(J)c_q(J)\\
&=D_eQ_J+4G_eQ_J,
\end{aligned}
\tag{6}
\]

proving (1). The connected subtraction in (5) is retained in the positive derivative \(D_eQ_J\), rather than replaced completely by a raw six-spin majorant.

For completeness, \(D_eQ_J\ge0\) follows from the same finite-group positivity used in the canonical comparison. In two independent identical positive clock systems, insert the product of differences \([f_p(\theta)-f_p(\phi)][f_q(\theta)-f_q(\phi)]\), and expand the doubled positive Hamiltonian in sums of edge characters. Every integrated term is nonnegative. After normalization, the result is \(2\operatorname{Cov}^{\rm clk}_J(f_p,f_q)\ge0\). Since \(D_eQ_J=4\operatorname{Cov}^{\rm clk}_J(f_p,f_q)\), this proves \(D_eQ_J\ge0\). No general-order Ising Ursell sign or monotonicity statement is invoked.

## Positive cavity polynomial

Keep every positive coupling except that on \(e\) fixed, and delete \(e\) by setting its coupling to zero. Expectations in this deleted-edge clock law are denoted by \(\langle\cdot\rangle_0\). Put

\[
f=\cos(p\cdot\theta),
\qquad
g=\cos(q\cdot\theta),
\qquad
h=\cos(2q\cdot\theta),
\qquad
m=G_0(u,v)\ge0.
\]

For \(t=\tanh J_e\), the four-state identity is

\[
e^{2J_eg}=\cosh^2J_e\,[1+2tg+t^2h].
\tag{7}
\]

It can also be checked in the two Ising replicas: \(2g=\sigma_u\sigma_v+\tau_u\tau_v\) and \(h=(\sigma_u\sigma_v)(\tau_u\tau_v)\). Replica independence gives

\[
\langle g\rangle_0=m,
\qquad
\langle h\rangle_0=m^2.
\]

Therefore the **exact normalized** source expectation is

\[
\boxed{\quad
c_p(J_e)=\frac{a+bt+ct^2}{(1+mt)^2},
\qquad
a=\langle f\rangle_0,
\quad b=2\langle fg\rangle_0,
\quad c=\langle fh\rangle_0.
\quad}
\tag{8}
\]

All three coefficients are nonnegative. The first is a positive-reference cosine expectation. The product identities give

\[
\langle fg\rangle_0
=\tfrac12[c_{p+q}(0)+c_{p-q}(0)]\ge0,
\qquad
\langle fh\rangle_0
=\tfrac12[c_{p+2q}(0)+c_{p-2q}(0)]\ge0.
\tag{9}
\]

This coefficient positivity concerns precisely the grouped clock characters in (8); it does not assert a general positivity cone for coordinate monomials in another replica representation.

For \(P(t)=a+bt+ct^2>0\) and \(t>0\), nonnegative coefficients imply

\[
\frac{P'(t)}{P(t)}\le\frac2t.
\]

The restored-edge Ising correlation is

\[
G_e=\frac{m+t}{1+mt}.
\tag{10}
\]

Using \(dt/dJ_e=1-t^2\), equation (8) now gives

\[
\begin{aligned}
D_e\log Q_J
&=(1-t^2)\left[\frac{P'(t)}{P(t)}-\frac{2m}{1+mt}\right]\\
&\le\frac{2(1-t^2)}{t(1+mt)}
=2\left(\frac1t-G_e\right).
\end{aligned}
\tag{11}
\]

Since \(G_e\ge t\), this proves the upper bounds in (2). The lower bound follows from the already established nonnegative derivative. Combining (1) with (11) proves (3).

## Finite weakening

Suppose only edge \(e\) is weakened from \(J_e\) to \(K_e\), with \(0<K_e\le J_e\), while all other positive couplings stay fixed. Write \(t=\tanh J_e\), \(s=\tanh K_e\), and retain the deleted-edge correlation \(m\). Nonnegative coefficients and degree at most two imply

\[
P(s)\ge\left(\frac{s}{t}\right)^2P(t).
\]

Together with monotonicity of \(Q\), this gives the refined **lower** comparison

\[
\boxed{\quad
\left[\frac{s}{t}\frac{1+mt}{1+ms}\right]^2 Q_J
\le Q_K\le Q_J.
\quad}
\tag{12}
\]

The cavity factor strengthens the simpler lower bound \((s/t)^2Q_J\le Q_K\). If the reversed ratio is used, (12) is equivalently an upper bound on \(Q_J/Q_K\). No ratio is required when both deficits vanish. At \(K_e=0\), the undivided monotonicity statement remains valid; the displayed lower factor has the harmless limiting value zero.

## Current intensity and sharpness

For this subsection take four distinct terminals \(T\), and assume their positive all-connected current numerator \(I_J\) is nonzero. Let \(\nu_J^{\rm conn}\) be the normalized positive double-current law with sources \((T,\varnothing)\), restricted to all four terminals lying in one union component. Write \(N_e=n_{1,e}+n_{2,e}\), and let \(z_J\) be the sourceless current partition sum. The exact identity is

\[
Q_J=\frac{2I_J}{z_J^2}.
\]

For \(J_e>0\), differentiating this finite absolutely convergent current sum gives

\[
\boxed{\quad
\mathbb E_{\nu_J^{\rm conn}}N_e
=J_e[D_e\log Q_J+2G_e].
\quad}
\tag{13}
\]

The term \(2G_e\) is the exact vacuum-normalization subtraction restored to the current numerator. Consequently (2) proves

\[
\boxed{\quad
2J_eG_e
\le\mathbb E_{\nu_J^{\rm conn}}N_e
\le2J_e\coth J_e.
\quad}
\tag{14}
\]

This is a bound on the mean total multiplicity at one edge under a rare connected-source conditioning. It is not a claim of positive association of double currents, stochastic domination of their entire law, or a spatial support estimate for the conditioned cluster.

The upper bounds in (2) and (14) are sharp. Take a tree consisting of two hub vertices joined by edge \(e\), attach two distinct source leaves to each hub, and give the four leaf edges positive tangent values \(r_1,r_2,r_3,r_4\). Then

\[
Q_J=2r_1r_2r_3r_4\tanh^2J_e,
\qquad
G_e=\tanh J_e.
\tag{15}
\]

Therefore \(D_e\log Q_J=4/\sinh(2J_e)\) and \(\mathbb E_{\nu_J^{\rm conn}}N_e=2J_e\coth J_e\). This uses four distinct source sites and finite positive couplings.

## Zero deficit and finite smear

Equation (1) is valid without dividing by \(Q_J\). If \(J_e>0\) and \(Q_J=0\), all coefficients in the numerator (8) vanish. Thus \(Q\), and hence its derivative, is zero for every value of that one edge with the other positive couplings fixed.

For any fixed signed background on the other edges satisfying the comparison bounds, normalized character domination also gives \(Q_\kappa=0\) throughout the interval \(\kappa_e\in[-J_e,J_e]\). Analyticity of finite-volume expectations then gives \(D_eQ_\kappa=0\), including at the interval endpoints. This proves the zero-deficit case of (3) without taking a logarithm.

If \(J_e=0\) and \(Q_J=0\), the derivative \(D_eQ_J\) can be nonzero: an absent edge may attach one source leaf to a component containing the other sources. In that case use (1); neither division by \(Q_J\) nor the \(\coth J_e\) formula is asserted.

For finitely supported nonnegative weights \(w_i\), define

\[
\mathcal Q_L=
\sum_{x_1,\ldots,x_4}\prod_{i=1}^4w_i(x_i)
Q_L(x_1,x_2,x_3,x_4).
\]

Summing (1) proves the same inequality with \(Q\) replaced by \(\mathcal Q\). The denominator \((1+mt)^2\) in (8) is common to all source tuples, and their weighted numerator coefficients remain nonnegative. Hence (2), (3), and (12) also hold for \(\mathcal Q\), with the same zero-deficit convention. Repeated source labels cause no change. No factor depending on the number of source tuples or the total source mass is introduced.

## Limit and research use

For fixed sites, a fixed response edge, and fixed finite source weights, every derivative used above is a finite combination of spin moments through order six. These are bounded cylinder functions, so the identities and undivided inequalities pass through free-volume local limits. The derivative in that limit can be defined exactly by the bounded local tilt \(e^{s\sigma_u\sigma_v}\); differentiating its finite-dimensional moment formula gives the same response. No differentiation of a separately selected infinite partition function or interchange with a growing source support is required.

In the critical cubic setting one may take the full homogeneous reference \(J=\beta_c\), use the established canonical signed state, and pass these fixed local statements to that state. A coupling change on one edge is a finite local tilt; the formula does not require assuming a new global scaling limit. If the limiting positive deficit is zero, the undivided bound \(D_eQ_J\le2(\coth\beta_c-G_e)Q_J\) passes directly and forces its local response to vanish as well.

The signed response bound retains the positive four-leg deficit itself. For example, a lower bound on \(|D_e\mathcal Q_\kappa|\) would imply a lower bound on \(\mathcal Q_J\) through (3), with an explicit local constant. Establishing such a response lower bound at macroscopic source separation remains additional work. Likewise, the current-intensity estimate (14) alone does not control the size or geometry of the connected source cluster, and does not by itself improve the earlier hub-occupation scaling budget.

## Review

The parent agent independently checked the response algebra, coefficient positivity, logarithmic bound, weakening direction, and current normalization. The separate [actual-file review](clock-derivative-bound-review.md) passed equations (1)–(15), zero cases, repeated and smeared legs, sharpness, and the fixed-local limit. A wording clarification distinguishes the normalized insertion \(2\operatorname{Cov}^{\rm clk}\) from the derivative \(4\operatorname{Cov}^{\rm clk}\); no displayed formula required correction. No numerical or symbolic scan was used.
