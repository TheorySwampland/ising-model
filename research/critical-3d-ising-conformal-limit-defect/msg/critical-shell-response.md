# Critical endpoint response with its vacuum cost

Research date: 2026-10-08. The thermal-shell theorem proves an almost-total relative loss over a vanishing coupling interval. The result below transports that loss to the original endpoint while retaining an exact, source-free fluctuation term. A finite-window positive polynomial representation proves the transport, and a four-cycle calculation attains equality. The current estimates bound the fluctuation cost by \(CR^4\tau^2\) for the macroscopic shell. Inserting the published capped staircase and its guaranteed loss makes that explicit certificate eventually zero; this does not estimate the exact fluctuation cost or the actual critical response from above.

## Positive cavity polynomial

Work first in a finite free zero-field ferromagnetic graph with couplings \(J\). Fix four nonnegative weight functions \(w_1,\ldots,w_4\), retain them throughout, and write

\[
Q(J)=-\kappa_J(M_1,M_2,M_3,M_4),
\qquad M_i=\sum_xw_i(x)\sigma_x.
\tag{1}
\]

Let \(W\) be a finite set of \(m\) edges with \(J_e>0\), put \(t_e=\tanh J_e\), and consider the common tangent scaling

\[
J_e(z)=\operatorname{arctanh}(zt_e)\quad(e\in W),
\qquad J_e(z)=J_e\quad(e\notin W),
\qquad 0<z\le1.
\tag{2}
\]

Assume \(Q(J)>0\). There are polynomials \(P,H\) with nonnegative coefficients and degrees at most \(2m,m\), respectively, such that

\[
\boxed{
Q(J(z))=\frac{P(z)}{H(z)^2},\qquad
\frac{Q(J(z))}{Q(J)}
=\frac{P(z)/P(1)}{[H(z)/H(1)]^2}.
}
\tag{3}
\]

Here \(H\) is source-free. Its explicit expression in the model with the edges of \(W\) deleted is

\[
H(z)=\left\langle\prod_{e\in W}(1+zt_eE_e)\right\rangle_{\rm del}
=\sum_{A\subseteq W}z^{|A|}
\left(\prod_{e\in A}t_e\right)
\langle\sigma_{\partial A}\rangle_{\rm del},
\qquad E_{uv}=\sigma_u\sigma_v.
\tag{4}
\]

The coefficients are nonnegative by the first Griffiths inequality, and \(H(0)=1\). The normalized spin partition ratio is \(\prod_{e\in W}\cosh J_e(z)\,H(z)\).

For completeness, coefficient positivity of the numerator follows directly from the exact clock representation. In the deleted-edge two-replica model write

\[
g_e=\cos(\theta_u-\theta_v),\qquad
h_e=\cos(2\theta_u-2\theta_v),\qquad
f_{\boldsymbol x}=\cos(\theta_{x_1}+\theta_{x_2}+\theta_{x_3}+\theta_{x_4}).
\]

The identity

\[
e^{2J_e(z)g_e}
=\cosh^2J_e(z)
[1+2zt_eg_e+z^2t_e^2h_e]
\]

and the replica relation \(-U_4(\boldsymbol x)=2\langle f_{\boldsymbol x}\rangle^{\rm clk}\) give

\[
P(z)=2\sum_{x_1,\ldots,x_4}
\left(\prod_{i=1}^4w_i(x_i)\right)
\left\langle f_{\boldsymbol x}
\prod_{e\in W}(1+2zt_eg_e+z^2t_e^2h_e)
\right\rangle^{\rm clk}_{\rm del}.
\tag{5}
\]

A product of real cosine characters is a linear combination of real cosine characters with nonnegative coefficients. Every resulting character has nonnegative expectation in the positive deleted-edge clock model, by the [proved clock positivity](../work/signed-energy-product.md). Thus every coefficient in (5) is nonnegative. The denominator of the normalized clock expectation is exactly \(H(z)^2\), because the deleted clock law is a product of two deleted Ising laws. This proves (3). All four source coordinates in (5) are summed independently; no common-source substitution or coefficient extraction from a scalar cumulant is used.

## Exact endpoint transport

Normalize the coefficients of \(H\) and \(P\) at \(z=1\) to obtain integer-valued random variables \(X\in\{0,\ldots,m\}\) and \(Y\in\{0,\ldots,2m\}\):

\[
\mathbb E e^{-\tau X}=\frac{H(e^{-\tau})}{H(1)},
\qquad
\mathbb E e^{-\tau Y}=\frac{P(e^{-\tau})}{P(1)}.
\tag{6}
\]

These are auxiliary positive coefficient laws. In particular, the law of \(X\) comes from the positive subset weights in (4); it is not a conditional Bernoulli law obtained by fixing spin energies.

Put

\[
Q_\tau=Q(J(e^{-\tau})),\quad
L(\tau)=\log\frac{Q_0}{Q_\tau},\quad
\mathcal B_W(\tau)=\log\mathbb E e^{-\tau(X-\mathbb EX)},
\]
\[
\delta_W=-\left.\frac{d}{d\tau}\log Q_\tau\right|_{\tau=0}
=\mathbb EY-2\mathbb EX
=\sum_{e\in W}a_e\partial_{J_e}\log Q(J),
\qquad a_e=\frac{t_e}{1-t_e^2}.
\tag{7}
\]

The established fourth-deficit monotonicity gives \(L(\tau),\delta_W\ge0\). Jensen applied only to the numerator in (6) gives the exact endpoint estimate

\[
\boxed{
\delta_W\ge
\frac{[L(\tau)-2\mathcal B_W(\tau)]_+}{\tau},
\qquad \tau>0.
}
\tag{8}
\]

Indeed,

\[
\begin{aligned}
L(\tau)
&=-\log\mathbb E e^{-\tau Y}
+2\log\mathbb E e^{-\tau X}\\
&\le\tau\mathbb EY-2\tau\mathbb EX+2\mathcal B_W(\tau)
=\tau\delta_W+2\mathcal B_W(\tau).
\end{aligned}
\]

The positive part uses \(\delta_W\ge0\). There is no source-rarity or source-mass factor in (8). The entire correction is an exactly defined quantity of the vacuum cavity polynomial.

More precisely, define the numerator gap \(\mathcal B_P(\tau)=\log\mathbb E e^{-\tau(Y-\mathbb EY)}\ge0\). The exact identity is

\[
\boxed{
L(\tau)=\tau\delta_W+2\mathcal B_W(\tau)-\mathcal B_P(\tau).
}
\tag{8a}
\]

Both centered logarithmic transforms are nonnegative by Jensen. Each also equals the relative entropy of its original coefficient law with respect to its exponentially cooled law: \(\mathcal B_W(\tau)=D(\pi_{X,0}\Vert\pi_{X,\tau})\), and similarly for \(\mathcal B_P\). Thus (8) discards only the nonnegative numerator gap.

Let \(X_u\) and \(Y_u\) denote the two coefficient laws tilted by \(e^{-uX}\) and \(e^{-uY}\). Their finite support justifies all derivatives and yields

\[
\frac{d^2}{du^2}\log Q_u
=\operatorname{Var}(Y_u)-2\operatorname{Var}(X_u)
\ge-2\operatorname{Var}(X_u),
\]
\[
\boxed{
\mathcal B_W(\tau)
=\int_0^\tau(\tau-u)\operatorname{Var}(X_u)\,du.
}
\tag{9}
\]

Thus (8) can equivalently be read as a curvature transport inequality with the actual vacuum variance retained.

## Vacuum variance

Use the multivariate version of (4), and write \(I_e=\mathbf1_{\{e\in A\}}\) under its normalized positive subset law at the current tangent parameters. Put

\[
t_e(u)=t_ee^{-u},\qquad
a_e(u)=\frac{t_e(u)}{1-t_e(u)^2},\qquad
G_e(u)=\langle E_e\rangle_{J(e^{-u})}.
\]

Differentiating the spin partition formula gives

\[
p_e(u):=\mathbb E I_e
=a_e(u)[G_e(u)-t_e(u)]\in[0,1].
\tag{10}
\]

For distinct edges, the mixed derivative has no contribution from the separate \(\cosh J_e\) factors. Therefore

\[
\operatorname{Cov}(I_e,I_f)
=a_e(u)a_f(u)
\operatorname{Cov}_{J(e^{-u})}(E_e,E_f),\qquad e\ne f.
\]

Since \(X_u=\sum_{e\in W}I_e\), the exact identity is

\[
\boxed{
\operatorname{Var}(X_u)
=\sum_{e\in W}p_e(u)(1-p_e(u))
+\sum_{\substack{e,f\in W\\e\ne f}}
a_e(u)a_f(u)
\operatorname{Cov}_{J(e^{-u})}(E_e,E_f).
}
\tag{11}
\]

The second sum is over ordered pairs. Ordinary GKS makes its terms nonnegative. No positive association of general parity events is asserted or needed.

Now take a finite free cubic graph with all reference couplings at most \(\beta_c\). Write

\[
a_c=\sinh\beta_c\cosh\beta_c,
\qquad d(e,f)=\min_{x\in e,\,y\in f}\|x-y\|_\infty.
\]

Choose the infrared constant \(K_{\rm IR}\ge1\) so that \(G_c(x,y)\le K_{\rm IR}/(1+\|x-y\|_\infty)\), including \(x=y\); enlarging the established constant gives this convention. The [signed energy product bound](../work/signed-energy-product.md), applied here to a positive weakened background, and this critical infrared bound give

\[
0\le\operatorname{Cov}_{J(e^{-u})}(E_e,E_f)
\le\frac{2K_{\rm IR}^2}{(1+d(e,f))^2}.
\]

Consequently a uniform variance envelope is

\[
\operatorname{Var}(X_u)\le\mathcal V_W,
\qquad
\mathcal V_W:=\frac{|W|}{4}
+2a_c^2K_{\rm IR}^2
\sum_{\substack{e,f\in W\\e\ne f}}
\frac1{(1+d(e,f))^2}.
\tag{12}
\]

This holds for every \(u\ge0\). Together with (8)–(9), it proves

\[
\boxed{
\delta_W\ge
\frac{[L(\tau)-\tau^2\mathcal V_W]_+}{\tau}.
}
\tag{13}
\]

For the fixed physical shell \(W_R\), its diameter is \(O(R)\), its cardinality is \(O(R^3)\), and the cubic edge count at distance \(r\) from a fixed edge is \(O((1+r)^2)\). Thus the inner sum in (12) is \(O(R)\), and

\[
\boxed{
\mathcal V_{W_R}\le CR^4,
\qquad
\mathcal B_{W_R}(\tau)\le\tfrac C2R^4\tau^2.
}
\tag{14}
\]

This uses the spatial positions of both energy probes. The higher local response estimates alone, which contain no decay in extra response-edge positions, would not justify the sum.

## Application to the fixed shell

At the homogeneous critical reference, tangent cooling to the actual shell coupling \(\beta_c-s\) means

\[
\boxed{
\tau(s)=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s)}.
}
\tag{15}
\]

This parameter differs from \(\kappa(s)=\log[\beta_c/(\beta_c-s)]\), the current-multiplicity parameter in [fourth-monotone-contact.md](fourth-monotone-contact.md). They are not interchanged. In particular, \(\tau(s)=s/a_c+O(s^2)\) as \(s\downarrow0\).

The coefficient \(a_e\) at the original endpoint equals \(a_c\) on every shell edge. Therefore the actual critical response satisfies

\[
\boxed{
\frac{\sum_{e\in W_R}\partial_{J_e}Q_R(0)}{Q_R(0)}
\ge
\frac{\left[\log\frac{Q_R(0)}{Q_R(s)}
-2\mathcal B_{W_R}(\tau(s))\right]_+}
{a_c\tau(s)}
\ge
\frac{\left[\log\frac{Q_R(0)}{Q_R(s)}
-CR^4\tau(s)^2\right]_+}
{a_c\tau(s)}.
}
\tag{16}
\]

The original four smooth nonnegative disjoint profiles and their normalization are retained on both sides. At the proved mass-based staircase, set \(\tau_R=\tau(s_R)\). The available shell loss gives the valid lower bound

\[
\frac{\sum_{e\in W_R}\partial_{J_e}Q_R(0)}{Q_R(0)}
\ge
\frac{[4\log R-\log C-CR^4\tau_R^2]_+}{a_c\tau_R}.
\tag{17}
\]

For the exact published staircase, the displayed certificate in (17) is zero for every sufficiently large \(R\). Its definition caps \(n_R\le\lfloor R\rfloor\) and sets \(s_R=\beta_c/(2n_R)\), so \(s_R\ge\beta_c/(2R)\). Moreover,

\[
\tau(s)=\int_0^s\frac{du}{\sinh(\beta_c-u)\cosh(\beta_c-u)}
\ge\frac{s}{a_c},
\qquad
\tau_R\ge\frac{\beta_c}{2a_cR}.
\tag{17a}
\]

For the fixed positive envelope constant in (17), the subtracted allowance \(CR^4\tau_R^2\) is therefore at least a positive constant times \(R^2\). It exceeds \(4\log R-\log C\) eventually, making that positive part zero.

This is a limitation of the specified insertion of the guaranteed loss and the \(CR^4\) variance allowance into the published capped staircase. The zero certificate gives no upper bound on the actual response or loss, and does not show that the exact cost \(\mathcal B_{W_R}\) is large: its allowance in (14) may be loose. It also does not obstruct a different vanishing weakening scale. The exact transport in the first inequality of (16) remains available, but its vacuum cost has not been controlled sufficiently to prove a positive critical-endpoint lower bound here.

At fixed \(R\), deleting or changing \(W_R\) is a finite local perturbation of the unique critical state. The deleted spin and clock expectations defining the finitely many coefficients of \(H\) and \(P\) converge through free boxes. Their limits remain nonnegative, and the limiting \(P(1)=Q_R(0)H(1)^2\) is positive. Hence the polynomial laws, their finite sums, and all displayed derivatives pass to the critical state. This is equivalent to differentiating the bounded normalized local Gibbs tilt. No infinite partition function or infinite parity-current law is differentiated. The uniform variance envelope also passes at fixed \(R\), before the large-scale limit.

## Curvature calibration

The following exact finite cubic subgraphs explain why a curvature sign cannot remove the vacuum term. The four source weights are point masses at four distinct leaves, and every varied edge below misses these source vertices. These are analytic finite-graph calibrations, not claims about the homogeneous infinite critical shell.

First take two hubs, each with two source leaves, and join the hubs by a single variable edge of coupling \(J\). Let \(c>0\) be the product of the four fixed leaf-edge tangents and put \(t=\tanh J\). Directly conditioning on the hub spins gives

\[
Q(J)=2ct^2,
\qquad
Q''(J)=4c(1-t^2)(1-3t^2),
\qquad
(\log Q)''(J)=-\frac{8\cosh(2J)}{\sinh^2(2J)}<0.
\tag{18}
\]

For the opposite sign of \(Q''\), take a four-leaf star and subdivide one leg. Vary only the inner edge of that leg; the four edges incident to the source leaves remain fixed. Then \(Q(J)=2c\tanh J\), so \(Q''(J)=-4c\tanh J\operatorname{sech}^2J<0\). Thus neither a universal convexity nor a universal concavity of \(Q\) holds, even in a common small-coupling range.

For the opposite sign of physical-coupling logarithmic curvature, take the square \(A-C-D-B-A\), attach two source leaves to each of \(A,B\), fix the direct edge \(AB\) at \(\beta>0\), and give the other three square edges common coupling \(J\). Write \(a=\tanh\beta\), \(t=\tanh J\), and retain the product \(c\) of the leaf-edge tangents. The hub correlation and deficit are

\[
r(J)=\frac{a+t^3}{1+at^3},\qquad Q(J)=2c\,r(J)^2.
\]

At \(J=\beta\), putting \(v=\tanh^2\beta\), differentiation gives

\[
(\log Q)''(\beta)
=\frac{6(1-v)^2}{(1+v)^2(1+v^2)^2}
\left(2-5v-2v^2-5v^3+2v^4\right)>0
\quad(0<v\le1/4).
\tag{19}
\]

The polynomial in parentheses decreases on \([0,1/4]\) and equals \(71/128\) at \(1/4\), proving the sign without numerical sampling. This range includes \(\beta=\beta_c(\mathbb Z^3)\): comparison with the square lattice gives \(\tanh\beta_c(\mathbb Z^3)\le\sqrt2-1<1/2\). The square-lattice critical value is recorded in the already inspected [Duminil-Copin–Tassion sharpness paper, Section 2.2, item 3](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf). Both this square with its leaves and the preceding trees embed as finite subgraphs of the nearest-neighbor cubic lattice. Equations (18)–(19) exclude either universal sign for physical-coupling logarithmic curvature.

Finally take a four-cycle with one fixed source leaf attached to each cycle vertex, and vary all four cycle edges together. If their common tangent is \(t\), direct high-temperature expansion gives

\[
Q(t)=\frac{8ct^4}{(1+t^4)^2},
\]

where \(c\) is the product of the four leaf tangents. Along \(t=t_0e^{-\tau}\), set \(p_\tau=t_0^4e^{-4\tau}/(1+t_0^4e^{-4\tau})\). Then

\[
\boxed{
\frac{d^2}{d\tau^2}\log Q_\tau
=-32p_\tau(1-p_\tau)<0.
}
\tag{20}
\]

Thus this thermal curve is not log-convex and cannot be completely monotone, since a positive completely monotone function is log-convex. In its cavity representation, \(H(z)=1+t_0^4z^4\) and \(P(z)=8ct_0^4z^4\). Therefore \(Y\equiv4\) and \(X\in\{0,4\}\). The numerator Jensen step is an equality for every \(\tau\), and

\[
L(\tau)=\tau\delta_W+2\mathcal B_W(\tau).
\tag{21}
\]

This proves that the coefficient two and the full vacuum correction in (8) cannot generally be omitted or reduced. The complete-monotonicity property of the separate vacuum-clearing transform does not transfer to this thermal path.

## Status

The positive finite-window cavity ratio, exact vacuum-cost endpoint transport, and summed \(CR^4\) variance bound are proved above. The explicit certificate obtained from the published capped staircase is eventually zero, with the restricted meaning proved in (17a). The curvature examples are closed-form finite calculations. They supply no critical exponent or continuum-amplitude input. A positive critical-endpoint lower bound at the actual mass-based shell scale remains unproved.
