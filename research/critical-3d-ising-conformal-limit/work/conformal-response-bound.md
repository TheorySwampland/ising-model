# A positive-current bound on conformal response

Written 2026-10-02. The normalized Ising current probability has quantitative conformal-response bounds, even though its required vertex derivatives have not been shown to vanish. Positive fractional Poisson smearing gives an exact elliptic equation and a bounded logarithmic response in hyperbolic geometry. At the boundary, positivity and the existing uniform analytic neighborhoods turn one fixed positive bulk current probability \(\delta\) into the estimate

\[
\sup_{x\in K}\frac{|KS_n(x)|}{G_n(x)}
\le C_{K,n}\delta[\log(e/\delta)]^{13}
\tag{1}
\]

for every fixed even order and compact separated configuration set. The same \(\delta\) works at every fixed order; the constants are not uniform in the order or near collisions. The logarithmic power comes from the twelve real coordinates of a four-point configuration and one derivative, with the Ising Wick-defect inequality carrying the result to higher orders.

These are estimates on the actual conditional Ising hierarchy. A positive non-Gaussian current probability need not be small, and none of the estimates forces its conformal response to be zero. No radial entropy upper bound or new reflection-positive bulk representation is obtained.

## Setting

Assume an existing Ising field limit with its inherited moment inequalities, full Euclidean invariance, and exact scale covariance of dimension \(\Delta\), with

\[
C(x-y)=A|x-y|^{-2\Delta},
\qquad A>0,\qquad \frac12<\Delta<1.
\tag{2}
\]

As in the [angular Ward note](angular-conformal-ward.md), this is a conditional setting. It does not construct the pure-power limit or select its normalization. Write \(S_n\) for its separated analytic moment density and

\[
G_n(x)=\sum_{\pi\in\mathcal P_2(n)}
\prod_{\{i,j\}\in\pi}C(x_i-x_j),
\qquad
R_n=G_n-S_n,\qquad d_n=R_n/G_n
\tag{3}
\]

for even \(n\), with \(G_0=1\). The full moment distributions have these locally integrable densities and obey \(0\le S_n\le G_n\), so \(0\le d_n\le1\) on separated configurations. Odd orders vanish.

Put \(D_4=-u_4\), where \(u_4=S_4-G_4\), and fix a labelled channel

\[
p_{12\mid34}(x)=\frac{D_4(x)}{2C_{12}C_{34}}\in[0,1].
\tag{4}
\]

Its meaning as the locally uniform limit of the original sourced-current connection probability is the [separated-current theorem](lattice-higher-point-convergence.md#a-pointwise-current-consequence). The [all-order Ising comparison](coulomb-probe-modulus.md#every-mixed-moment-and-characteristic-function) gives

\[
0\le R_n(x)\le\frac32
\sum_{\substack{I\subset\{1,\ldots,n\}\\|I|=4}}
D_4(x_I)G_{n-4}(x_{I^c}).
\tag{5}
\]

For each \(I=\{i_1<i_2<i_3<i_4\}\), use channel \(i_1i_2\mid i_3i_4\). Each product \(C_{i_1i_2}C_{i_3i_4}G_{n-4}(x_{I^c})\) is a subsum of \(G_n(x)\). Thus

\[
d_n(x)\le
\min\left(1,3\sum_{|I|=4}p_I(x_I)\right).
\tag{6}
\]

The [quantitative analytic theorem](quantitative-higher-analyticity.md#quantitative-statement) supplies holomorphic neighborhoods and bounds uniform on each compact separated set, depending only on the fixed covariance, order, and set. The proof below uses this uniform statement, not analyticity without a controlled neighborhood.

Use the scalar special-conformal generator

\[
K_\mu=\sum_i
\left(2x_{i\mu}x_i\cdot\nabla_i
-|x_i|^2\partial_{i\mu}+2\Delta x_{i\mu}\right).
\tag{7}
\]

The Wick hierarchy has \(KG_n=0\). Therefore \(KS_n=-KR_n\); at order four it also equals \(Ku_4\).

## Positive bulk current

Retain the actual deterministic lift from the [hyperbolic audit](hyperbolic-lift-obstruction.md):

\[
\begin{gathered}
\beta=3-\Delta,\qquad \alpha=3-2\Delta\in(1,2),\\
K_X(u)=c_\Delta
\left(\frac{z}{z^2+|x-u|^2}\right)^\beta,
\qquad X=(z,x)\in\mathbb H^4,\\
c_\Delta^{-1}=\int_{\mathbb R^3}(1+|u|^2)^{-\beta}\,du,
\qquad B_X=\Phi(K_X),\\
ds_H^2=\frac{dz^2+|dx|^2}{z^2}.
\end{gathered}
\tag{8}
\]

Covariance completion defines \(B_X\); positive cutoff approximation passes every fixed moment to the limit. Thus all the following integrals are finite and are actual field moments. Denote their covariance by

\[
\mathcal C(X,Y)=\mathbb E[B_XB_Y]>0.
\]

It is invariant under every common hyperbolic isometry, although the full law is not known to be invariant. The lift fails reflection positivity, as the earlier audit proves; no reflection-positive bulk argument is used here.

For a bulk quadruple \(\mathbf X=(X_1,\ldots,X_4)\), possibly with repeated bulk points, put

\[
\begin{aligned}
Z(\mathbf X)&=\mathcal C(X_1,X_2)\mathcal C(X_3,X_4),\\
N(\mathbf X)&=-\frac12\kappa_4(B_{X_1},B_{X_2},B_{X_3},B_{X_4}),\\
p_B(\mathbf X)&=N(\mathbf X)/Z(\mathbf X).
\end{aligned}
\tag{9}
\]

Writing \(C_{ij}=C(u_i-u_j)\) inside boundary integrals gives

\[
\begin{aligned}
Z(\mathbf X)&=\int \prod_iK_{X_i}(u_i)\,C_{12}C_{34}\,du,\\
N(\mathbf X)&=\int \prod_iK_{X_i}(u_i)\,C_{12}C_{34}
p_{12\mid34}(u)\,du.
\end{aligned}
\tag{10}
\]

The collision sets have Lebesgue measure zero. Equation (10), including its complement with \(1-p\), proves \(0\le N\le Z\). Equivalently, \(p_B\) is the average of the actual limiting current probability under the probability density proportional to \(\prod_iK_{X_i}C_{12}C_{34}\). At the lattice level the corresponding positive weighted-current averages are the same normalized cumulant ratios; positive approximation gives the continuum formula. No additional random-field model is introduced.

More generally define the bulk moment, Wick moment, and defect by

\[
\mathcal S_n(\mathbf X)=\mathbb E\prod_iB_{X_i},
\qquad
\mathcal G_n(\mathbf X)=
\sum_\pi\prod_{\{i,j\}\in\pi}\mathcal C(X_i,X_j),
\qquad
\mathcal R_n=\mathcal G_n-\mathcal S_n.
\tag{11}
\]

Both \(\mathcal R_n\) and its complement \(\mathcal S_n\) are nonnegative boundary integrals against \(\prod_iK_{X_i}\). Their ratio \(q_n=\mathcal R_n/\mathcal G_n\) is therefore another number in \([0,1]\).

## Kernel score and conformal response

The hyperbolic gradient of the kernel has an exact bound:

\[
\begin{aligned}
\partial_z\log K_X(u)
&=\frac{\beta(|x-u|^2-z^2)}
{z(z^2+|x-u|^2)},\\
\nabla_x\log K_X(u)
&=-\frac{2\beta(x-u)}{z^2+|x-u|^2},\\
|\nabla_H\log K_X(u)|&=\beta.
\end{aligned}
\tag{12}
\]

Fix an endpoint \(i\) and differentiate the probability average (10). For a unit hyperbolic tangent vector, let \(a(u_i)\) be the corresponding logarithmic kernel derivative. It lies in \([-\beta,\beta]\). If \(\mathbb E_+\) and \(\mathbb E_-\) denote tilting this probability measure by \(p/p_B\) and \((1-p)/(1-p_B)\), respectively, then

\[
\partial\log\frac{p_B}{1-p_B}
=\mathbb E_+[a]-\mathbb E_-[a].
\tag{13}
\]

This identity holds when \(0<p_B<1\); its undivided form extends to the endpoints. Consequently,

\[
\boxed{
|\nabla_{H,i}p_B|\le2\beta p_B(1-p_B).
}
\tag{14}
\]

The vector statement follows either by applying the directional bound to every unit tangent or by subtracting the two conditional mean score vectors. The same proof applies to \(q_n\), using its two positive boundary integrands.

There is a sharper bound along a common hyperbolic isometry. Let \(G_t\) be a smooth path of such isometries and \(X_i(t)=G_tX_i\). Its pair-covariance denominator \(Z\) is constant. The total score

\[
a_t(u)=\sum_i\frac{d}{dt}\log K_{X_i(t)}(u_i)
\]

satisfies

\[
|a_t(u)|\le b(t):=
\beta\sum_i|\dot X_i(t)|_H,
\qquad \mathbb E[a_t]=0.
\]

Differentiating both positive numerators in (10) gives

\[
\boxed{
|p_B'(t)|\le b(t)\min\{p_B(t),1-p_B(t)\}.
}
\tag{15}
\]

In particular, both \(\log p_B\) and \(\log(1-p_B)\), when defined, vary by at most \(\int b(t)\,dt\). For independently moving endpoints with \(0<p_B<1\), (14) instead gives

\[
\left|\operatorname{logit}p_B(\mathbf Y)
-\operatorname{logit}p_B(\mathbf X)\right|
\le2\beta\sum_i d_H(X_i,Y_i).
\tag{16}
\]

Integrate along separate geodesics to obtain (16). These statements are relative response bounds, not constancy.

For all orders, common isometries leave \(\mathcal G_n\) constant, and the same positive-score argument gives

\[
\left|\frac{d}{dt}\mathcal S_n(\mathbf X(t))\right|
\le b(t)\min\{\mathcal R_n(\mathbf X(t)),\mathcal S_n(\mathbf X(t))\}.
\tag{17}
\]

Integrating (5) against the product of kernels and factoring the complementary labels yields

\[
\mathcal R_n\le3\sum_{|I|=4}
\mathcal C_{i_1i_2}\mathcal C_{i_3i_4}
p_B(\mathbf X_I)\mathcal G_{n-4}(\mathbf X_{I^c}).
\]

Every covariance product here is again a subsum of \(\mathcal G_n\). Hence

\[
\boxed{
\frac{\left|\frac{d}{dt}\mathcal S_n(\mathbf X(t))\right|}
{\mathcal G_n(\mathbf X)}
\le3b(t)\sum_{|I|=4}p_B(\mathbf X_I(t)).
}
\tag{18}
\]

This is linear control of an actual bulk Ward response by fourth-order current probabilities at the same bulk tuple.

## Elliptic equation

Each kernel satisfies

\[
(\Delta_H+\lambda)K_X(u)=0,
\qquad \lambda=\Delta(3-\Delta).
\tag{19}
\]

Differentiation under the integrals is justified on compact bulk sets by the kernel derivative envelopes in the earlier lift proof. Thus \(N\) and \(Z\) in (9) solve (19) separately in each endpoint. Their ratio satisfies the exact equation

\[
\boxed{
\left(\Delta_{H,i}
+2\nabla_{H,i}\log\mathcal C(X_i,X_{i^*})
\cdot\nabla_{H,i}\right)p_B=0,
}
\tag{20}
\]

where \(1^*=2\), \(2^*=1\), \(3^*=4\), and \(4^*=3\). This follows by expanding \(\Delta_H(Zp_B)\) and cancelling the common eigenvalue. It is an elliptic equation with a positive normalizing function, often called a Doob transform.

For \(q_n\), replace \(\mathcal C(X_i,X_{i^*})\) in (20) by \(\mathcal G_n(\mathbf X)\). The numerator and denominator are again positive kernel integrals satisfying the same endpoint eigenvalue equation.

The drift has the uniform bound

\[
|\nabla_{H,i}\log\mathcal C(X_i,Y)|\le\Delta,
\qquad
|\nabla_{H,i}\log\mathcal G_n|\le\Delta.
\tag{21}
\]

To establish it and the boundary statements below, write \(K_X=z^\Delta P_z(\,\cdot-x)\). The normalized kernel is

\[
P_z(h)=c_\Delta\frac{z^\alpha}{(z^2+|h|^2)^\beta},
\qquad \int P_z=1.
\]

It has the exact shadow identity

\[
\boxed{
(P_z*|\cdot|^{-2\Delta})(r)
=(z^2+|r|^2)^{-\Delta}.
}
\tag{22}
\]

Here is a direct calculation. At height one, use Gamma integrals for the two powers, integrate their product of Gaussians, and set their parameters equal to \(t(1-q)\) and \(tq\). Tonelli's theorem applies to the nonnegative integrands. With \(s=3/2-\Delta\), the result is

\[
\begin{aligned}
&\int(1+|v|^2)^{-\beta}|r-v|^{-2\Delta}\,dv\\
&\quad=
\frac{\pi^{3/2}\Gamma(3/2)}
{\Gamma(\beta)\Gamma(\Delta)}
\int_0^1
q^{\Delta-1}(1-q)^{s-1}
(1+q|r|^2)^{-3/2}\,dq\\
&\quad=
\frac{\pi^{3/2}\Gamma(s)}{\Gamma(\beta)}
(1+|r|^2)^{-\Delta}.
\end{aligned}
\]

For the last equality use the substitution \(w=q(1+|r|^2)/(1+q|r|^2)\) and \(\Delta+s=3/2\). The prefactor is \(c_\Delta^{-1}\). Scaling gives (22).

Consequently,

\[
\mathcal C(X,Y)
=A\int K_Y(v)
\left(\frac{z}{z^2+|x-v|^2}\right)^\Delta\,dv.
\tag{23}
\]

The logarithmic hyperbolic gradient of the displayed exponent-\(\Delta\) kernel has norm exactly \(\Delta\), by the same computation as (12). Positive averaging proves the first assertion in (21). At endpoint \(i\), every term of \(\mathcal G_n\) contains exactly one covariance factor involving \(i\); another positive average proves its second assertion.

Equations (12) and (21) also give

\[
|\nabla_{H,i}\log p_B|,
\ |\nabla_{H,i}\log(1-p_B)|\le\beta+\Delta=3
\tag{24}
\]

whenever the logarithms are defined, and the same bounds hold for \(q_n\). The logit estimate (14) and the common-isometry estimate (15) retain their different, sometimes sharper, constants.

Neither boundedness nor (20) is being used as a Liouville theorem. The equation retains the original boundary current data, and its common-isometry response is precisely the quantity still to be controlled.

## Boundary recovery with a rate

The bulk ratios recover the original current and Wick-defect ratios on separated configurations. More precisely, for every compact \(K\subset\operatorname{Conf}_n(\mathbb R^3)\), there are \(C_K,z_K>0\) such that, independently for \(0<z_i<z_K\),

\[
\boxed{
\sup_{x\in K}
\left|
\left(\prod_i z_i^{-\Delta}\right)
\mathcal S_n((z_1,x_1),\ldots,(z_n,x_n))
-S_n(x)
\right|
\le C_K\sum_i z_i^\alpha.
}
\tag{25}
\]

The same rate holds for the normalized cumulants and for \(p_B-p\) and \(q_n-d_n\), with their corresponding separated compact sets. No ratio restriction on the heights is needed.

To prove (25), choose a fixed \(\rho>0\) smaller than one quarter of the minimum pair separation on \(K\). The normalized moment on its left is the product-\(P_{z_i}\) convolution of \(S_n\). Inside the product of centered balls \(|u_i-x_i|\le\rho\), the first-order Taylor terms integrate to zero because each truncated kernel is even. The uniform second-derivative bound on a larger separated set controls the remainder by \(C_K\sum_i|u_i-x_i|^2\). Direct radial integration gives

\[
\int_{|h|>\rho}P_z(h)\,dh\le C_\rho z^\alpha,
\qquad
\int_{|h|\le\rho}|h|^2P_z(h)\,dh\le C_\rho z^\alpha
\tag{26}
\]

for \(z\le\rho\), since \(1<\alpha<2\). These estimates control the core Taylor remainder and its missing mass.

For the complement, use the Wick bound and a union over endpoints outside their centered ball. If endpoint \(i\) is paired with \(j\), integrate endpoint \(j\) first and use (22). The remaining bad-pair integral is at most

\[
A c_\Delta z_i^\alpha
\int_{|u-x_i|>\rho}
|u-x_i|^{-2\beta}|u-x_j|^{-2\Delta}\,du
\le C_K z_i^\alpha.
\tag{27}
\]

The singularity at \(x_j\) is locally integrable because \(2\Delta<3\), while the power at infinity is \(2\beta+2\Delta=6\). Separation and compactness make the bound uniform. For every other pair, applying (22) twice bounds its double-smearing integral by \(C(x_k-x_l)\), uniformly in both heights. Summing proves the tail bound required by (25).

Cumulants are finite polynomials in moments. Their bulk normalization factors match term by term. The normalized pair denominators converge to strictly positive functions on a separated compact set, so division proves the ratio assertions.

This recovery does not pass the bulk gradient bound uniformly to the boundary. For example, the bulk extension of a special-conformal vector with parameter \(b\) is

\[
\xi_b(z,x)=
\left(2(b\cdot x)z,\,
2(b\cdot x)x-b(|x|^2+z^2)\right),
\qquad
|\xi_b(z,x)|_H
=|b|\frac{|x|^2+z^2}{z}.
\tag{28}
\]

The coefficient in (15) can therefore diverge as heights vanish. The next analytic argument supplies a separate boundary estimate.

## Analytic interpolation from positive mass

Two elementary estimates will be used. Their proofs are included to make the logarithmic power in (1) explicit.

First let \(f\) be holomorphic on \(|z|<R\), bounded there by \(M>0\), with \(|f(t)|\le\varepsilon\le M\) on \([-r,r]\), \(q=r/R<1\). For \(0<\varepsilon\le M\) and every fixed derivative order \(k\ge1\),

\[
|f^{(k)}(0)|
\le C_{k,q}\varepsilon r^{-k}
[1+\log(M/\varepsilon)]^k.
\tag{29}
\]

The zero case follows from the identity theorem. Otherwise truncate the Taylor series at degree \(N\). Its real-interval tail is at most \(Mq^{N+1}/(1-q)\); choose \(N\ge k\) of order \(1+\log(M/\varepsilon)\) so the tail is at most \(\varepsilon\).

For a polynomial \(P\) of degree at most \(N\), put \(A_P=\sup_{[-r,r]}|P|\). The polynomial

\[
Q(\zeta)=\zeta^N P\!\left(\frac r2(\zeta+\zeta^{-1})\right)
\]

has degree at most \(2N\). On the unit circle its modulus is at most \(A_P\). Applying the maximum principle to its reciprocal polynomial gives \(|Q(\zeta)|\le A_P|\zeta|^{2N}\) for \(|\zeta|\ge1\). For a given \(w\), choose the root of \(\zeta+\zeta^{-1}=2w/r\) with modulus at least one. Then

\[
|\zeta|\le |w|/r+\sqrt{1+|w|^2/r^2}\le e^{|w|/r},
\]

so \(|P(w)|\le A_Pe^{N|w|/r}\). Cauchy's estimate on radius \(r/N\) gives

\[
|P^{(k)}(0)|\le e\,k!(N/r)^k A_P.
\]

The truncated polynomial has \(A_P\le2\varepsilon\) and preserves \(f^{(k)}(0)\) exactly, proving (29).

Second, let \(f\) be holomorphic on a \(d\)-dimensional polydisk \(|z_j|<R\), bounded by \(M\), and nonnegative on the real box \(Q_r=[-r,r]^d\). Put

\[
a=(2r)^{-d}\int_{Q_r}f(t)\,dt.
\]

Then

\[
\boxed{
f(0)\le C_{d,q}a[1+\log(M/a)]^d,\qquad
|\partial_jf(0)|
\le C_{d,q}\frac a r[1+\log(M/a)]^{d+1}.
}
\tag{30}
\]

If \(a=0\), positivity and continuity give \(f=0\) on the real box, and successive one-variable identity theorems give the same conclusion. Hereafter \(0<a\le M\).

Here are the needed polynomial bounds. Let \(P_m\) be the usual Legendre polynomial. Its orthogonality and recurrence give the reproducing kernel

\[
L_N(x,t)=\sum_{m=0}^N(m+\tfrac12)P_m(x)P_m(t).
\]

The integral representation

\[
P_m(t)=\frac1\pi\int_0^\pi
\left(t+i\sqrt{1-t^2}\cos\theta\right)^m\,d\theta
\]

follows by summing the generating series and integrating its geometric sum. It gives \(|P_m(t)|\le1\) for \(|t|\le1\), and, for \(|t|\le1/2\),

\[
|P_m(t)|\le\frac1\pi\int_0^\pi
e^{-3m\sin^2\theta/8}\,d\theta
\le C(m+1)^{-1/2}.
\]

The identity \((1-t^2)P'_m=m(P_{m-1}-tP_m)\) also gives \(|P'_m(0)|\le C\sqrt{m+1}\). These facts, obtained equally from Rodrigues' formula and the recurrence, bound \(L_N(0,t)\) by \(C(N+1)\) and \(\partial_xL_N(0,t)\) by \(C(N+1)^2\) when \(|t|\le1/2\).

For \(|t|\ge1/2\), subtracting the recurrence at \(x\) and \(t\) and telescoping gives

\[
L_N(x,t)=\frac{N+1}{2}
\frac{P_{N+1}(x)P_N(t)-P_N(x)P_{N+1}(t)}{x-t}.
\]

At \(x=0\), the preceding value and derivative estimates give the stronger bounds \(C(N+1)^{1/2}\) and \(C(N+1)^{3/2}\), respectively. Thus the claimed \(O(N)\) and \(O(N^2)\) kernel bounds hold on the full interval.

Tensor reproduction now shows that every polynomial \(P\) of degree at most \(N\) in each coordinate obeys

\[
|P(0)|\le C_d(N+1)^d\|P\|_{L^1([-1,1]^d)},\qquad
|\partial_jP(0)|\le C_d(N+1)^{d+1}\|P\|_{L^1([-1,1]^d)}.
\tag{31}
\]

Rescaling adds factors \(r^{-d}\) and \(r^{-d-1}\). To apply this, truncate the multivariate Taylor series of \(f\) to \(0\le\nu_j\le N\). Polydisk Cauchy estimates bound its omitted tail on \(Q_r\) by

\[
E_N\le\frac{dM q^{N+1}}{(1-q)^d}.
\]

Choose \(N\ge1\) of order \(1+\log(M/a)\) so that \(E_N\le a\). The polynomial preserves the value and first derivatives at zero exactly, and positivity gives its \(L^1(Q_r)\) norm at most \(2(2r)^da\). Equation (31) proves (30).

## One bulk value controls the boundary response

Fix once and for all a bulk quadruple \(\mathbf X^0\), and set

\[
\delta=p_B(\mathbf X^0),\qquad Z_0=Z(\mathbf X^0)>0.
\tag{32}
\]

The points may all coincide: then \(\delta\) is the normalized negative fourth cumulant of one positive field smear \(B_{X^0}\). The choice is held fixed throughout the following estimates.

For every fixed compact real four-point box \(Q\), strict positivity of the kernels gives

\[
\kappa_Q:=\inf_{u\in Q}\prod_{i=1}^4K_{X_i^0}(u_i)>0,
\qquad
\int_QD_4(u)\,du\le2Z_0\kappa_Q^{-1}\delta.
\tag{33}
\]

The multiplier depends on the fixed bulk tuple, covariance, and box. It is independent of the field law within the stated class. This is the positive input that a signed moment bound would not provide.

Fix a compact separated four-point set \(T\) and a slightly larger separated compact neighborhood. The quantitative analytic theorem supplies a common complex polydisk radius and bound for \(D_4\) at every point of that neighborhood. Apply (30) in its twelve real coordinates, using (33) to bound each normalized local mass by \(C\delta\). For small \(\delta\), monotonicity of \(a[1+\log(M/a)]^k\) in the relevant range gives

\[
\boxed{
\sup_T D_4\le C_T\delta[\log(e/\delta)]^{12},
\qquad
\sup_T|\nabla D_4|\le C_T\delta[\log(e/\delta)]^{13}.
}
\tag{34}
\]

For the remaining values of \(\delta\), increase the constants using the uniform analytic bound. At \(\delta=0\), (10) and strict positivity of every kernel imply \(D_4=0\) almost everywhere, and analyticity gives zero at every separated configuration. Interpret both right sides in (34) as zero there.

On a compact separated set the covariance products in (4) have a positive lower bound. Thus (34) also gives \(C_T\delta\log^{12}(e/\delta)\) control of each current probability. On a compact set of nondegenerate tetrahedra, the smooth squared-length coordinates of the angular Ward note convert its derivative estimate to

\[
|L_ip|\le C_T\delta[\log(e/\delta)]^{13},
\qquad L_i=\sum_{j\ne i}s_{ij}\partial_{s_{ij}}.
\tag{35}
\]

The constant in this length-coordinate statement may diverge near a degenerate tetrahedron.

For every fixed even \(n\ge4\), let \(K\subset\operatorname{Conf}_n(\mathbb R^3)\) be compact. Write

\[
k_bx=\frac{x-b|x|^2}{D_b(x)},\qquad
D_b(x)=1-2b\cdot x+|b|^2|x|^2.
\]

For \(|a|=1\), sufficiently small complex \(t\), and \(x\in K\), define

\[
f_{n,x,a}(t)=
\frac{\prod_iD_{ta}(x_i)^{-\Delta}\,
R_n(k_{ta}x_1,\ldots,k_{ta}x_n)}{G_n(x)}.
\tag{36}
\]

There is a common disk and bound for these functions. Indeed the denominators \(D_{ta}(x_i)\) stay close to one, the transformed tuple stays in the quantitative complex neighborhood, and the primary branches equal one at \(t=0\). The strictly positive real \(G_n(x)\) has a positive minimum on \(K\). No division by a potentially vanishing complex Wick function is used.

On a real interval, (36) equals \(d_n(k_{ta}x)\). Its derivative is exactly

\[
f'_{n,x,a}(0)=-\frac{a\cdot KS_n(x)}{G_n(x)}.
\tag{37}
\]

Choose a fixed separated neighborhood containing all these short real orbits. Its four-point projections form a compact separated family, so (34) and (6) give the uniform real bound

\[
0\le f_{n,x,a}(t)\le
C_{K,n}\delta[\log(e/\delta)]^{12}.
\]

Applying (29) with \(k=1\) proves (1). For small \(\delta\), the extra logarithm is bounded by \(C\log(e/\delta)\); the remaining range follows from the uniform complex bound. The estimate holds for every real unit \(a\), hence for the Euclidean norm of the Ward vector. Unlike (35), it includes planar separated configurations.

This transfer uses the four-point estimate before the one-dimensional orbit estimate. Direct interpolation in all \(3n\) variables would give a needlessly order-dependent logarithmic power.

## Pointwise endpoint estimate

There is also a bound using only the defect at the same boundary configuration, rather than one positive smear. If \(f\) is real on \([-r,r]\), satisfies \(0\le f\le1\), and \(|f''|\le M_2\), Taylor's theorem and nonnegativity imply

\[
|f'(0)|^2
\le4(M_2+r^{-2})f(0)(1-f(0)).
\tag{38}
\]

For completeness, replace \(f\) by either \(f\) or \(1-f\) so its value at zero is \(d=\min(f(0),1-f(0))\). Taylor's theorem in the direction opposite its derivative gives \(|f'(0)|\le d/h+M_2h/2\). If \(h=\sqrt{2d/M_2}\le r\), the square is at most \(2M_2d\). Otherwise \(h=r\) gives a square at most \(2d/r^2\), since \(d\le1/2\). The zero and \(M_2=0\) cases follow by the same inequality or a limit. Finally \(d\le2f(0)(1-f(0))\).

The uniform complex bounds for (36) supply a uniform second-derivative bound. Equations (37)–(38) prove

\[
\boxed{
|KS_n(x)|^2\le C_K G_n(x)^2d_n(x)(1-d_n(x)),
\qquad
\frac{|KS_n(x)|}{G_n(x)}
\le C_K\left(\sum_{|I|=4}p_I(x_I)\right)^{1/2}.
}
\tag{39}
\]

For four points, apply the same argument to the local vertex flow

\[
s_{jk}(t)=
e^{t(\mathbf1_{\{i=j\}}+\mathbf1_{\{i=k\}})}s_{jk}.
\]

On a compact nondegenerate tetrahedral domain its Gram-matrix reconstruction and the analytic current function give a uniform complex germ. Its derivative is \(L_ip\), so

\[
\boxed{|L_ip|^2\le C_Tp(1-p).}
\tag{40}
\]

Uniform smallness \(p\le\varepsilon\), \(0<\varepsilon\le1\), on a fixed neighborhood gives \(|L_ip|\le C_T\varepsilon\log(e/\varepsilon)\) by (29). This neighborhood assumption differs from the same-point premise of (40); neither should be substituted for the other.

## Scope and review

The bulk estimates use positive boundary integrals and exact covariance geometry. The elliptic equation, logarithmic response, and boundary recovery require no spherical reflection positivity and do not repair the known failure of reflection positivity for this lift. The boundary estimate (1) instead uses the actual Ising fourth-current sign, its all-order Wick-defect comparison, and uniform separated analyticity.

All constants retain dependence on the fixed covariance, compact configuration set, order, and chosen positive bulk quadruple. In particular (1) is not uniform as the chosen bulk tuple approaches the boundary, as insertions collide, or as the number of probes grows. It provides no \(o(n/\log n)\) upper bound for radial reversal entropy.

If \(\delta=0\), (5) already gives the Gaussian hierarchy; the new estimates quantify stability near that case. They do not supply exact Ward cancellation at a nonzero current probability. The full non-Gaussian conformal limit, its pure-power normalization, and its unique full convergence remain unresolved.

The component derivations received independent checks before drafting. Two independent reviewers then read the complete unified note and passed the positive-score normalization, common-isometry cancellation, endpoint elliptic equation, shadow-integral constants, independent-height recovery rate, Legendre and Taylor interpolation, one-bulk-value normalization, all-order logarithmic power, and endpoint estimates. Review made the interpolation range \(0<\varepsilon\le M\), the logarithm domain, and the unsquared derivative statement explicit. Both reviewers rechecked those refinements and found no remaining required correction. Certification retains the stated reliance on the linked quantitative-analytic, Ising-hierarchy, and covariance-completion results.
