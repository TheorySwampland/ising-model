# Second radial response, nonlocal precision, and a cubic infrared divergence

Unit **Ising 3.3.7**, batch **007**. Date **2026-10-09 UTC**. Author: **radial_curvature007**. Original full target: **OPEN**. This manuscript contains new finite-volume statements and an ordered limit of their coefficients. It does not construct a positive-parameter infinite-volume critical interpolation.

## 1. Result and relation to the original model

The [PT path](pinning-tangent.md) removes every first covariance variation at its Gaussian start and retains the exact original Ising hard endpoint. This note computes its next covariance derivative, and the corresponding derivative of the inverse covariance, for arbitrary finite ferromagnetic Gaussian precision matrices. The off-diagonal answer is independent of every local quadratic second counterterm. It is negative, has an explicit arcsine formula, and connects every pair in each connected component.

There are two constructive complements. Arbitrary finite local quadratic second jets can be realized by a nonnegative pinning coefficient with the same Ising endpoint. A unique smooth local tuning can even fix all individual coordinate variances on a finite interval. It cannot fix the full covariance matrix when an interaction is present.

At the actual nearest-neighbor coefficients \(Q_H=\beta_c(L_{\mathrm{lat}})_{HH}\), the off-diagonal precision curvature is comparable to the cube of the killed Gaussian Green function. Its infinite-volume coefficient is of order \(|x-y|^{-3}\), with logarithmically divergent row sums in three dimensions. For boxes \(H=\Lambda_L\), **every uniformly bounded choice of local second jets leaves the variance curvature of the continuous coordinate \(\phi_0\) of order \(L\log L\)**. In particular this holds for the published PT path. Keeping even that one variance stationary to second order requires some local second jet at least of order \(\log L\).

These are statements about the auxiliary continuous field at its Gaussian endpoint with the exact original Ising coupling matrix. They are not statements about the variance of an Ising spin, which is identically one. They identify a precise obstruction to a volume-uniform ordinary second-order Taylor continuation of the PT tangent. They do not rule out a nonanalytic or scale-dependent critical adjustment, or a different interpolation.

## 2. Finite paths and the complete curvature formula

Let \(V\) be finite and
\[
 Q=D-J>0,\qquad D_{xx}=d_x>0,\qquad
 J_{xy}=J_{yx}\ge0,\quad J_{xx}=0,\qquad
 G=Q^{-1},\quad g_x=G(x,x).
 \tag{RC1}
\]
Consider a twice continuously differentiable local quadratic path near zero,
\[
 d\nu_t(\phi)=Z_t^{-1}
 \exp\!\left[-\frac12\phi^TQ\phi
       +t\sum_x\log|\phi_x|
       -\frac12\sum_x\tau_x(t)\phi_x^2\right]d\phi,
 \quad \tau_x(0)=0.
 \tag{RC2}
\]
The path is well defined on a two-sided sufficiently small neighborhood of zero: its quadratic form remains positive and \(t>-1\). Differentiating fixed polynomial expectations twice is justified there by a common Gaussian tail bound and coordinate powers with exponent greater than \(-1\), including their squared logarithms. Global sign reversal keeps all means zero. Write
\(C(t)=E_t[\phi\phi^T]\) and \(P(t)=C(t)^{-1}\) near zero.

For \(|r|<1\), define
\[
 F(r)=\frac12\big[(\arcsin r)^2-r^2\big],\qquad
 B(r)=F'(r)=\frac{\arcsin r}{\sqrt{1-r^2}}-r.
 \tag{RC3}
\]
For distinct vertices let \(\rho_{xy}=G(x,y)/\sqrt{g_xg_y}\). Positive definiteness implies \(|\rho_{xy}|<1\). Define a symmetric matrix \(M\) by
\[
 M_{xy}=\frac{2B(\rho_{xy})}{\sqrt{g_xg_y}}\quad(x\ne y),
 \qquad
 M_{xx}=-\frac2{g_x}\sum_{y\ne x}\rho_{xy}B(\rho_{xy}).
 \tag{RC4}
\]

**Theorem 1 — complete second response.** The first derivative is
\[
 C'(0)=G\operatorname{diag}\big(g_x^{-1}-\tau'_x(0)\big)G.
 \tag{RC5}
\]
Thus all covariance first derivatives vanish if and only if
\(\tau'_x(0)=g_x^{-1}\) for every \(x\). Under this necessary and sufficient choice, put \(\eta_x=\tau''_x(0)\). Then
\[
 \boxed{\quad
 C''(0)=G\big[M-\operatorname{diag}\eta\big]G,
 \qquad
 P''(0)=\operatorname{diag}\eta-M.
 \quad}
 \tag{RC6}
\]
In particular,
\[
 \boxed{\quad
 P''(0)_{xy}=-\frac{2B(\rho_{xy})}{\sqrt{g_xg_y}}
 \quad(x\ne y),\qquad
 B(r)=\frac23r^3+\frac8{15}r^5+O(r^7).
 \quad}
 \tag{RC7}
\]
The off-diagonal formula is unchanged by any choices of the \(\eta_x\).

For a ferromagnetic \(Q\), \(G(x,y)>0\) exactly when \(x,y\) lie in the same connected component of the interaction graph. Hence RC7 is strictly negative for every distinct such pair and is zero between different components. A local quadratic correction can remove the diagonal of \(P''\), by choosing \(\eta_x=M_{xx}\). It cannot make \(C''\) vanish when any interaction is present, since that would also force all entries of \(P''\) to vanish. Nonedges in a connected graph already acquire nonzero precision curvature.

Here a negative off-diagonal precision coefficient has the sign of an attractive Gaussian coupling. At positive parameter the law is not Gaussian, so its inverse covariance is not asserted to equal its microscopic Gibbs precision. RC7 concerns the inverse covariance itself.

### 2.1 The logarithmic Gaussian coefficient calculation

Let \(Z\) be standard normal, \(m=E\log|Z|\), and put
\[
 f(z)=\log|z|-\frac{z^2}{2}-m+\frac12.
\]
This is centered, belongs to every finite Gaussian \(L^p\), and has zero second Hermite coefficient. With the probabilists' Hermite convention,
\[
 f(z)=\sum_{n\ge2}c_{2n}H_{2n}(z),\qquad
 c_{2n}=
 \frac{(-1)^{n-1}2^{n-1}(n-1)!}{(2n)!}.
 \tag{RC8}
\]
The equality holds in Gaussian \(L^2\). To derive the coefficients without integrating derivatives of a logarithmic singularity, write \(A(a)=E|Z|^a\), for \(a>-1\). The half-normal moment recurrence gives
\[
 E[|Z|^aH_{2n}(Z)]
 =A(a)\prod_{j=0}^{n-1}(a-2j).
\]
Indeed, after dividing by \(A(a)\), the left side is a monic polynomial of degree \(n\), by the explicit finite Hermite polynomial and the recurrence \(A(a+2)=(a+1)A(a)\). It vanishes at \(a=0,2,\ldots,2n-2\) by Gaussian polynomial orthogonality. Differentiating at zero gives RC8 for \(n\ge2\); the \(n=1\) coefficient of \(\log|Z|\) is canceled by \(Z^2/2\).

If \(X,Y\) are standard normal with correlation \(r\), then
\[
 E[f(X)f(Y)]
 =\sum_{n\ge2}c_{2n}^2(2n)!r^{2n}
 =F(r).
 \tag{RC9}
\]
For completeness, the series including \(n=1\) has initial coefficient \(r^2/2\), and its coefficients \(a_n\) satisfy
\(a_{n+1}/a_n=4n^2/[(2n+2)(2n+1)]\). The function \((\arcsin r)^2/2\) satisfies
\((1-r^2)A''(r)-rA'(r)=1\), with \(A(0)=A'(0)=0\), which gives the same recurrence. Removing its \(r^2/2\) term proves RC9. All displayed differentiated series converge absolutely on every compact subset of \(|r|<1\). Their coefficients show
\(B(r)>0\) for \(0<r<1\), and \(B(r)\ge(2/3)r^3\) for \(r\ge0\).

Let \(\phi_u,\phi_v\) be two additional coordinates of a jointly Gaussian vector, allowing repeated labels and allowing either to equal the coordinates underlying \(X,Y\). Put
\(a_u=E\phi_uX\), \(b_u=E\phi_uY\), and similarly for \(v\). The exact quadratic projection is
\[
 \begin{split}
 E[(\phi_u\phi_v-E\phi_u\phi_v)f(X)f(Y)]
 ={}&-rB(r)(a_ua_v+b_ub_v)\\
 &+B(r)(a_ub_v+b_ua_v).
 \end{split}
 \tag{RC10}
\]
One way to check all multiplicities is to extract the two marked source coefficients from
\[
 E\left[e^{s\phi_u+t\phi_v-\frac12\operatorname{Var}(s\phi_u+t\phi_v)}
          e^{pX-p^2/2}e^{qY-q^2/2}\right]
 =e^{rpq+s(a_up+b_uq)+t(a_vp+b_vq)}.
\]
The terms with one marked leg at each site require equal Hermite degrees \(k\) and contribute
\(k\,k!c_k^2r^{k-1}\), summing to \(B(r)\). The terms with both marked legs at \(X\) require degrees \(k+2,k\) and contribute
\((k+2)!c_{k+2}c_kr^k\). The coefficient relation
\(c_{k+2}=-k c_k/[(k+2)(k+1)]\) makes their sum \(-rB(r)\); the \(Y\) term is identical.

This use of Hermite series does not differentiate \(1/z\) as an integrable random variable. A direct justification of the summation is available from the bivariate Gaussian density: its integral against a fixed quadratic polynomial times \(f(x)f(y)\) is analytic for complex \(|r|<1\). On each smaller disk, the real part of its quadratic form is bounded below by a positive multiple of \(x^2+y^2\), and logarithmic coordinate singularities are integrable. Gaussian regression expresses the left side of RC10 by such integrals, with coefficients analytic on this disk. Mehler's generating identity, differentiated at \(r=0\), gives exactly the finite pairing coefficients above. The absolutely convergent series therefore determines the same analytic function. Coincidences among marked coordinates do not affect the generating identity.

The coincident-site contribution \(X=Y\) must be treated separately; substituting \(r=1\) into RC10 would be invalid. Its exact identity is
\[
 E[(Z^2-1)f(Z)^2]=0.
 \tag{RC11}
\]
For a short proof, the one-coordinate density proportional to
\(|z|^t e^{-(1+t)z^2/2}\) has second moment exactly one, by the half-normal recurrence. Twice differentiating this normalized moment at zero, with logarithmic score \(\log|Z|-Z^2/2\), gives RC11. All required logarithmic moments are integrable. Alternatively their two elementary moment recurrences give the same cancellation explicitly.

### 2.2 Proof of Theorem 1

Gaussian regression on \(\phi_x\) gives
\(\operatorname{Cov}(\phi_u\phi_v,\log|\phi_x|)=G(u,x)G(v,x)/g_x\), while
\(\operatorname{Cov}(\phi_u\phi_v,\phi_x^2/2)=G(u,x)G(v,x)\). This proves RC5 and its necessary-and-sufficient statement by multiplication by \(G^{-1}\).

Under the stationary first jet, the centered score is
\(A=\sum_x f(\phi_x/\sqrt{g_x})\). Normalized second differentiation gives
\[
 C''(0)_{uv}
 =E[(\phi_u\phi_v-G(u,v))A^2]
    -\sum_x\eta_xG(u,x)G(v,x).
 \tag{RC12}
\]
Here the first covariance derivative is zero; the second logarithmic density derivative is \(-\frac12\sum_x\eta_x\phi_x^2\). The centered third-cumulant expression for the square of the score is precisely the first term in RC12.

For equal score sites, regression on their single coordinate and RC11 make the first term zero. For distinct score sites, apply RC10 with
\(a_u=G(u,x)/\sqrt{g_x}\), \(b_u=G(u,y)/\sqrt{g_y}\), and sum over the ordered pairs \((x,y)\). The diagonal coefficients are
\(-2g_x^{-1}\sum_{y\ne x}\rho_{xy}B(\rho_{xy})\), and the off-diagonal matrix coefficients are \(2B(\rho_{xy})/\sqrt{g_xg_y}\). Thus RC12 is RC6's covariance identity. Since \(C(0)=G\) and \(C'(0)=0\), twice differentiating \(C(t)P(t)=I\) gives the inverse identity.

Finally, write \(Q=D^{1/2}(I-T)D^{1/2}\), where \(T=D^{-1/2}JD^{-1/2}\) is symmetric and nonnegative. Positive definiteness implies its largest eigenvalue is less than one; nonnegativity bounds the absolute values of all its eigenvalues by that largest eigenvalue. Therefore \((I-T)^{-1}=\sum_{n\ge0}T^n\) entrywise. A positive entry occurs exactly when a finite positive-edge path joins the vertices, proving the connectivity and strict-sign assertions. \(\square\)

## 3. What local quadratic tuning can construct

### 3.1 Any finite second jet retains the exact hard endpoint

**Proposition 2 — positive realization of arbitrary jets.** For arbitrary real \(\eta_x\) on the fixed finite graph, set
\[
 \alpha_x=\log(g_x^{-1}),\qquad
 \tau_x(t)=t\exp\!\left[
  \frac{\alpha_x}{1+t}
  +\left(\alpha_x+\frac{g_x\eta_x}{2}\right)
       \frac{t}{(1+t)^2}\right],\qquad t\ge0.
 \tag{RC13}
\]
Then \(\tau_x(t)\ge0\), \(\tau_x(0)=0\), \(\tau'_x(0)=g_x^{-1}\), and \(\tau''_x(0)=\eta_x\). Moreover \(\tau_x(t)-t\) is bounded and has a finite limit as \(t\to\infty\). The path RC2 therefore has the same finite Ising endpoint as PT9, with all polynomial moments converging.

**Proof.** The exponent in RC13 has value \(\alpha_x\) and derivative \(g_x\eta_x/2\) at zero. Multiplication by \(t\) gives the required jets. Its exponent is \(O((1+t)^{-1})\), so \(t(e^{O((1+t)^{-1})}-1)\) is bounded and converges; its limiting constant is \(2\alpha_x+g_x\eta_x/2\). Positivity is explicit.

In each sign orthant the leading radial potential remains
\(t\sum_x(\log r_x-r_x^2/2)\), uniquely maximized at \(r\equiv1\). The remaining diagonal coefficients are bounded and converge. Their value at that radius is sign independent. The global Laplace domination in the full [PT review, Section 5](../msg/pinning-tangent-review.md) extends directly to any fixed bounded diagonal coefficient: if its negative part is bounded by \(A\), the exponent is at most
\(-|V|t/2+A|r-1|^2+A|V|\) minus \(t|r-1|^2/2\), and \(t\ge4A\) supplies a fixed Gaussian bound after rescaling. The original \(Q>0\) only improves this upper bound. Dominated convergence, also with any fixed polynomial insertion, leaves the sign weight \(\exp(\sum J_{xy}\sigma_x\sigma_y)\). This proves the endpoint claim. \(\square\)

If a family has \(0<g_-\le g_x\le g_+<\infty\) and \(|\eta_x|\le K\), the construction gives constants depending only on these three bounds such that
\[
 \tau_x(t)\ge c t,\qquad |\tau_x(t)-t|\le C
 \quad(t\ge1).
 \tag{RC14}
\]
Consequently the one-dimensional conditional-radius proof and the local sign-kernel comparison of PT10–PT12 extend verbatim to the actual cubic coefficients for such bounded families: replace \(q_x-d\ge t/2\) by \(q_x-d\ge ct\). This preserves the volume-uniform fixed-cylinder hard endpoint, with modified constants. It does not pay the volume factor for growing source sets.

### 3.2 Exact finite matching of every individual variance

**Proposition 3 — a finite local matching branch.** There is a unique smooth local choice of quadratic coefficients \(\tau^{\mathrm{var}}(t)\), with \(\tau^{\mathrm{var}}(0)=0\), for which
\(E_t\phi_x^2=g_x\) for every \(x\), on a sufficiently small two-sided interval. Its jets are
\[
 (\tau^{\mathrm{var}})'_x(0)=g_x^{-1},\qquad
 (\tau^{\mathrm{var}})''(0)
 =(G\circ G)^{-1}\operatorname{diag}(GMG).
 \tag{RC15}
\]
Here \(G\circ G\) is the entrywise square, and \(\operatorname{diag}\) on a matrix extracts its diagonal vector. For positive sufficiently small \(t\) every coefficient is positive. The branch can be extended smoothly to all \(t\ge0\), agreeing exactly with this variance-matching branch near zero and with the published PT coefficient outside a finite interval, so its finite hard endpoint remains the exact same Ising model.

**Proof.** Regard the local coefficients as independent variables \(s_y\), and let \(V_x(t,s)=E_{t,s}\phi_x^2\). At the Gaussian point,
\(\partial V_x/\partial s_y=-G(x,y)^2\). The matrix \(G\circ G\) is strictly positive definite: for a nonzero real vector \(a\),
\[
 a^T(G\circ G)a
 =\operatorname{tr}(G\operatorname{diag}a\,G\operatorname{diag}a)
 =\|G^{1/2}\operatorname{diag}a\,G^{1/2}\|_{\mathrm{HS}}^2>0.
\]
The finite integrals are smooth jointly in \(t,s\), by the same local domination used in Section 2. The implicit function theorem therefore gives the claimed locally unique branch. Its first derivative is forced by the invertible same matrix; its second follows by taking the diagonal of RC6. Positivity for small positive \(t\) follows from its positive first derivative. To extend, choose a smooth cutoff supported within that positive interval and equal to one closer to zero. Take the convex combination there of \(\tau^{\mathrm{var}}(t)\) and the positive PT coefficient, and use PT elsewhere. The coefficients stay nonnegative, their difference from \(t\) stays bounded, and the finite endpoint follows as before. \(\square\)

This is matching of the separate variances, not full Gaussian covariance matching. RC7 prevents the latter already at order two. An explicit two-site illustration has \(G_{11}=G_{22}=1\), \(G_{12}=r\in(0,1)\). Then the variance-matching second jet and remaining off-diagonal curvature are
\[
 \eta_1=\eta_2=
 \frac{2rB(r)(1-r^2)}{1+r^2},\qquad
 C''(0)_{12}=
 \frac{2B(r)(1-r^2)^2}{1+r^2}>0.
 \tag{RC16}
\]
These follow by direct multiplication of the two-by-two matrices in RC6. Thus even exact finite matching of the coordinate variances leaves a strictly increasing pair correlation to second order in this example.

### 3.3 Row-sum subtraction is another exact finite choice

Set \(w_{xy}=M_{xy}\) for \(x\ne y\), and choose
\(\eta_x=\sum_yM_{xy}\). Then
\[
 P''(0)=\mathcal L_w,
 \qquad
 b^TC''(0)b
 =-\sum_{x<y}w_{xy}\big[(Gb)_x-(Gb)_y\big]^2\le0,
 \tag{RC17}
\]
where \(\mathcal L_w\) is the weighted graph Laplacian with off-diagonal entries \(-w_{xy}\). This removes the row sums of the precision curvature but preserves its nonlocal part. RC17 is a finite algebraic identity. The original killed precision \(Q_H\) does not itself have zero row sums at the boundary, so this is not a claim of a finite or infinite criticality condition. Section 5 shows that this particular local second jet grows logarithmically in the cubic bulk.

## 4. Original-cubic Green estimates used in the volume statement

Fix \(\beta=\beta_c>0\), without using a numerical value. For integer \(L\ge1\), let \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\), and set
\[
 Q_L=\beta(L_{\mathrm{lat}})_{\Lambda_L\Lambda_L},\qquad
 G_L=Q_L^{-1},\qquad d=6\beta,
 \qquad G_\infty(z)=\beta^{-1}G_1(z),\quad g=G_\infty(0).
 \tag{RC18}
\]
The diagonal remains \(d\) also at boundary sites. Thus the Gaussian matrix is killed, while its hard-radius sign law is exactly the original free-boundary Ising model on \(\Lambda_L\). The covariance has a nonnegative killed-walk expansion and increases to \(G_\infty\) on fixed pairs as \(L\to\infty\), as derived in GC31–GC32.

The bounds required here are
\[
 \frac1d\le G_L(x,x)\le g<\infty,\qquad
 0\le G_L(x,y)\le G_\infty(x-y)
 \le\frac{C_\beta}{1+|x-y|},\qquad
 G_\infty(z)\ge\frac{c_\beta}{1+|z|}.
 \tag{RC19}
\]
The upper bound is the actual dyadic Fourier proof GC9 at \(s=1\); its argument also applies at that endpoint. The diagonal lower bound is the zero-step killed-walk term. The remaining lower bound and its finite-volume consequence are supplied here.

### 4.1 An elementary lower bound and an interior comparison

Let \(p_t(z)\) be the continuous-time nearest-neighbor kernel with generator \(-L_{\mathrm{lat}}\). The three coordinates are independent differences of two Poisson variables of mean \(t\). For one coordinate and \(|n|\le\sqrt t\), choose integer values \(k\) in an interval of length \(c\sqrt t\) centered at \(t-n/2\). Both \(k\) and \(k+n\) lie within \(C\sqrt t\) of \(t\). The elementary factorial bounds in Stirling's formula show, uniformly in these integers for \(t\ge t_0\), that
\(e^{-t}t^k/k!\ge c/\sqrt t\) and the same for \(k+n\). Summing their independent products over these \(k\) gives \(p_t^{(1)}(n)\ge c/\sqrt t\). Taking products over the coordinates gives \(p_t(z)\ge ct^{-3/2}\) whenever \(t\ge t_0\) and \(|z|_\infty\le\sqrt t\).

The Green representation \(G_1(z)=\int_0^\infty p_t(z)\,dt\) follows by integrating the nonnegative semigroup kernel, or by its Fourier multiplier \(q(k)^{-1}\). Integrating the preceding lower bound over
\([T,2T]\), with \(T\) a fixed sufficiently large multiple of \((1+|z|)^2\), proves the last inequality in RC19. No precise Green asymptotic or local central limit theorem is being imported.

Let \(S\) be the embedded discrete nearest-neighbor walk and \(T_L\) its first exit time from \(\Lambda_L\). Splitting visits at that time gives the exact identity
\[
 G_L(x,y)=G_\infty(x-y)
          -E_xG_\infty(S_{T_L}-y).
 \tag{RC20}
\]
The Green normalization is consistent: \(G_\infty=(6\beta)^{-1}\sum_{n\ge0}P^n\), and the strong Markov decomposition uses the same factor on both sides.

If \(|x|_\infty,|y|_\infty\le\delta L\), the exit term is at most \(C_\beta/L\), while \(G_\infty(x-y)\ge c_\beta/(1+|x-y|)\). Taking one sufficiently small fixed \(\delta>0\), depending only on these constants, makes the exit term at most half the latter bound for all such pairs, after increasing a fixed minimum \(L_0\). Therefore
\[
 G_L(x,y)\ge\frac{c_\beta'}{1+|x-y|}
 \quad\text{if }|x|_\infty,|y|_\infty\le\delta L,
 \qquad L\ge L_0.
 \tag{RC21}
\]
For example, use \(|x-y|\le2\sqrt3\delta L\) and choose \(\delta\) so that \(C_\beta/L\le c_\beta/[2(1+2\sqrt3\delta L)]\) for large \(L\). This proves the uniform interior bound used below.

### 4.2 Uniform separation of correlations from one

For distinct \(x,y\in\Lambda_L\), Gaussian conditioning gives
\(G_L(x,x)(1-\rho_{L,xy}^2)=\operatorname{Var}(\phi_x\mid\phi_y)\ge1/d\), since conditioning on every other coordinate has variance exactly \(1/d\). Thus
\(0\le\rho_{L,xy}\le r_*:=\sqrt{1-1/(dg)}<1\), uniformly. The strict inequality \(dg>1\) follows already from a positive return term of the unrestricted walk.

The positivity and expansion of \(B\), together with continuity of \(B(r)/r^3\) on \([0,r_*]\), imply
\[
 c_\beta G_L(x,y)^3\le w_{L,xy}
       :=\frac{2B(\rho_{L,xy})}{\sqrt{G_L(x,x)G_L(y,y)}}
       \le C_\beta G_L(x,y)^3\quad(x\ne y),
 \qquad |M_{L,xx}|\le C_\beta.
 \tag{RC22}
\]
For the last statement, RC4 is bounded by a constant times
\(\sum_{y\ne x}G_L(x,y)^4\), which is uniformly finite by RC19 and the summability of \((1+|z|)^{-4}\) on \(\mathbb Z^3\).

## 5. Ordered limits and the precise infrared cost

**Theorem 4 — original-cubic second-order infrared statements.** The following assertions hold with the fixed original \(\beta_c\).

**(a) Entrywise precision curvature and its nonsummable tail.** For every fixed \(z\ne0\), the off-diagonal coefficient has the outer-volume limit
\[
 w(z):=\lim_{L\to\infty}w_{L,0z}
 =\frac2g B\!\left(\frac{G_\infty(z)}g\right)
 =\frac{4}{3g^4}G_\infty(z)^3+O_\beta(G_\infty(z)^5).
 \tag{RC23}
\]
Consequently \(w(z)\) is comparable to \((1+|z|)^{-3}\) for \(z\ne0\). The diagonal coefficient \(M_{L,00}\) has a finite limit by dominated convergence in its fourth-power bound. The positive off-diagonal row mass satisfies
\[
 c_\beta\log(2+R)
 \le\sum_{0<|z|\le R}w(z)
 \le C_\beta\log(2+R),\qquad R\ge2.
 \tag{RC24}
\]
The same two-sided logarithmic order holds for \(\sum_{y\ne0}w_{L,0y}\) as \(L\to\infty\), by the upper bound RC22 and the interior lower bound RC21. These are limits and estimates of finite derivative coefficients; no inverse-covariance operator for a positive-time infinite-volume path is presupposed.

**(b) Diverging variance curvature for bounded local jets.** Suppose that for each \(L\) the path has the stationary first jet and
\(\max_{x\in\Lambda_L}|\eta_{L,x}|\le K\), with one fixed finite \(K\). Then constants \(0<c_{\beta,K}\le C_{\beta,K}<\infty\) and \(L_{\beta,K}\) exist such that
\[
 \boxed{\quad
 c_{\beta,K}L\log L
 \le \left.\frac{d^2}{dt^2}E_{t,L}\phi_0^2\right|_{t=0}
 \le C_{\beta,K}L\log L
 \quad(L\ge L_{\beta,K}).\quad}
 \tag{RC25}
\]
In particular, the published PT coefficient has
\(\eta_{L,x}=2(1-g_{L,x}^{-1})\), uniformly bounded by RC19, so RC25 applies to it. It also applies to the bounded tuning \(\eta_{L,x}=M_{L,xx}\) which removes the diagonal precision curvature.

**(c) Necessary cost of second-order variance matching.** If arbitrary local jets are instead chosen to make only \(C_L''(0)_{00}=0\), then
\[
 \max_{x\in\Lambda_L}\eta_{L,x}
 \ge c_\beta\log L-C_\beta
 \quad\text{for sufficiently large }L.
 \tag{RC26}
\]
In particular the finite variance-matching branch of Proposition 3 cannot have volume-uniformly bounded second jets. The row-sum subtraction in RC17 also has \(\eta_{L,0}\) of logarithmic order by part (a) and the bounded diagonal term. Its finite endpoint realization from Proposition 2 is valid, but the bounded-family uniform estimate RC14 cannot be inferred for that sequence of jets.

### Proof

For (a), killed Green monotonicity gives \(G_L(x,y)\to G_\infty(x-y)\) and \(g_{L,x}\to g\) for each fixed pair. The uniform correlation gap allows continuity in RC22, giving RC23. The Taylor expansion in RC7 has a remainder bounded by a constant times its fifth power on the fixed compact correlation interval. RC19 and annular counting give RC24. For the diagonal, extend the finite sum by zero outside \(\Lambda_L\); its terms converge pointwise and are bounded by \(C(1+|z|)^{-4}\), proving dominated convergence. The finite row upper bound uses the same annular count up to diameter \(O(L)\), and its lower bound restricts to \(|y|_\infty\le\delta L\) in RC21.

For (b), let \(q_x=G_L(0,x)\). RC6 gives
\[
 C_L''(0)_{00}
 =\sum_{x\ne y}q_xw_{L,xy}q_y
   +\sum_xq_x^2(M_{L,xx}-\eta_{L,x}).
 \tag{RC27}
\]
All \(q_x\) and all off-diagonal weights are nonnegative. From RC19,
\(\sum_xq_x^2\le C_\beta L\). The absolute value of the second sum is therefore at most \(C_{\beta,K}L\). By RC22 every off-diagonal row has sum at most \(C_\beta\log(2+L)\); the symmetric Schur bound, or \(2q_xq_y\le q_x^2+q_y^2\), bounds the first sum by \(C_\beta L\log(2+L)\).

For the lower bound, take \(x\) in the cubic shell
\(\delta L/4\le |x|_\infty\le\delta L/2\), and put \(y=x+z\) with
\(1\le|z|_\infty\le\delta L/8\). Both vertices lie in the interior region of RC21, and there are at least \(c_\beta L^3\) choices of \(x\). RC21 gives \(q_x,q_y\ge c_\beta/L\), while RC22 and RC21 give \(w_{L,xy}\ge c_\beta(1+|z|)^{-3}\). The sum over those \(z\) is at least \(c_\beta\log L\). Hence the first sum in RC27 is at least \(c_\beta L\log L\). Subtracting the \(O_{\beta,K}(L)\) diagonal term and increasing the minimum \(L\) proves both sides of RC25.

For (c), setting RC27 to zero forces
\[
 \sum_x\eta_{L,x}q_x^2
 =q^TM_Lq\ge c_\beta L\log L-C_\beta L.
\]
Divide by the positive sum \(\sum_xq_x^2\le C_\beta L\) to obtain RC26. This argument permits arbitrary signs and spatial dependence of the individual jets. It only lower-bounds their maximum positive value; it does not assert that every site needs the same correction. \(\square\)

## 6. Interpretation, failed shortcuts, and the next exact interface

The finite covariance expansion is
\[
 C_L(t)=G_L+\frac{t^2}{2}G_L
       [M_L-\operatorname{diag}\eta_L]G_L+o_L(t^2).
 \tag{RC28}
\]
The subscript on the remainder is essential. RC25 proves that, for bounded local second jets, its displayed second derivative is not uniformly bounded even for the fixed continuous coordinate \(\phi_0\). A volume-uniform \(C^2\) bound around zero is therefore impossible for these paths. It does not prove that \(C_L(t)_{00}\) diverges at a fixed positive \(t\), since no uniform control of the remainder has been obtained. It does not justify exchanging two parameter derivatives with a thermodynamic limit. It also does not determine the sign of a macroscopic fourth-response integral.

Several candidate shortcuts have now been decided within precise scopes:

- **Remove all two-point drift using local quadratic jets:** possible to first order, impossible already at second order for the full finite covariance when an interaction is present. RC7 is the invariant off-diagonal witness.
- **Keep all one-site variances fixed:** possible on a finite local branch, by Proposition 3; its cubic second jets cannot stay bounded as the containing box grows. This distinguishes a valid finite construction from an unproved uniform one.
- **Use only a bounded diagonal precision adjustment:** it can delete \(M_{xx}\), but leaves the entire positive \(|x-y|^{-3}\) off-diagonal kernel and the \(L\log L\) continuous variance curvature.
- **Subtract row sums:** RC17 gives an exact finite nonnegative weighted Laplacian and a nonpositive source-variance curvature. Its local coefficient has logarithmic bulk size, and the nonlocal coefficient remains. An infinite-volume critical interpretation is additional work.
- **Infer the finite-volume hard endpoint from a chosen local jet:** Proposition 2 gives a constructive positive path with arbitrary finite jets and the unchanged Ising endpoint. This endpoint freedom supplies no uniform middle-path bound.

The leading off-diagonal term in RC23 contains three Gaussian propagators between the two insertion sites. It comes directly from pairing the fourth Hermite components of the two logarithmic scores. Higher Hermite components give the explicitly controlled higher odd powers in \(B\). This structural identification is derived here; no perturbative continuum field-theory theorem or renormalization-group transfer is being invoked.

A next usable estimate must therefore control a genuinely scale-dependent continuation, rather than promote PT's single zero-time cancellation to a uniform path. One concrete possibility is to choose finite volume-dependent local coefficients beyond the first jet, prove a positive-parameter thermodynamic construction with its own covariance bounds, and estimate the normalized fourth-response integral for the actual growing source. RC26 quantifies the first unavoidable cost of insisting on finite variance matching. The finite row-subtracted Laplacian RC17 is another explicit coefficient-level object to investigate; its cutoff and endpoint estimates still need to be made compatible before it supplies a critical interpolation.

No conclusion here supplies the original Ising fourth-deficit gap, a fixed pure-power field normalization, all-real-mesh field or mixed-moment convergence, clustering, smooth off-diagonal Schwinger kernels, or full Möbius covariance. Those remain the exact original targets.

## 7. Sources, checks, and reading boundary

The complete repository guide, own ENTRY.md, input/problem.md and input/README.md were read. AGENTS2.md was not read. The complete actual [PT manuscript](pinning-tangent.md) and [nonauthor PT review](../msg/pinning-tangent-review.md) were read, including the corrected-path nonmonotonicity counterexample and its finite scope. From the actual [GC manuscript](gaussian-cluster.md), the following portions were read in full: Sections 2–3, Section 4.1 with its definition and normalization context, Section 7, and Sections 9–11. These supply the finite Gaussian/Ising dictionary, retained-diagonal killed precision, actual Fourier upper bound, first fourth-response tangent, endpoint context, and the already recorded failure limits. The unrelated auxiliary sign-field topology theorem is not adopted or independently re-reviewed here. The present fixed-cylinder endpoint extension uses the complete proof in PT10–PT12; it imports no new critical-continuity or quantitative mixing theorem.

The curvature formula, positive jet realization, finite variance-matching construction, logarithmic tail, and \(L\log L\) second-derivative estimate are derived in this manuscript. Gaussian moment recurrence, finite Gaussian generating functions, the finite-dimensional implicit function theorem, elementary Poisson/factorial estimates, and the killed-walk decomposition are the tools used. A broad exploratory search for logarithmic Gaussian covariance and a three-propagator infrared comparison returned mostly different settings; no returned theorem or unexamined source is adopted. There is no novelty claim relative to the entire literature.

The new [exact-arithmetic checker](../check/radial_curvature.py) ran once, with [stored PASS output](../check/radial_curvature.json). Its 351 rational equalities cover 300 finite marked Hermite pairings, 19 adjacent logarithmic coefficient relations, 20 arcsine-kernel coefficients, four coincident-site cancellations, and eight two-site matrix identities. It is supplementary to the analytic proof. No old checker was run, no value of \(\beta_c\) was approximated, and no finite experiment is presented as an infinite-volume proof. The [handoff](../msg/radial-curvature.md) records exact identities and the actual checker execution. A separate nonauthor review remains necessary before adopting these results into the batch synthesis.
