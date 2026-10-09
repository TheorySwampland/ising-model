# A variance-matched Gaussian–Bernoulli Wells envelope and the hard-radius phase boundary

Unit: **Ising 3.3.7**. Batch: **008**. Date: **2026-10-09 UTC**.
Author: **root / Lacia**. Status: complete author manuscript; independent review is required.

The new mechanism is a positive mixed-moment cone for a noncentral Gamma variable against a central Gamma variable. It gives an exact one-site upper comparison by a Bernoulli variable plus Gaussian noise. Integrating that noise produces an ordinary ferromagnetic pair Ising model with explicitly controlled extra couplings. This closes the lower-limit phase-stability question RP45 for the actual GC radial family.

The target critical conformal-limit proposition remains open. The phase boundary below is the magnetic threshold defined and constructed in [RP](radial-phase.md). Its convergence does not prove continuity of the radial transition, a critical scaling family, or a scale-uniform non-Gaussian response.

## 1. Statements and conventions

For real \(t\ge0\) and \(q>0\), let
\[
 d\rho_{t,q}(x)=Z_{t,q}^{-1}|x|^t e^{-qx^2/2}\,dx.
 \tag{GW1}
\]
Let \(\varepsilon\) be an unbiased sign, \(Z\) a standard normal variable independent of it, and let
\[
 \lambda_{a,q}=\operatorname{Law}(a\varepsilon+q^{-1/2}Z),
 \qquad a\ge0.
 \tag{GW2}
\]
Our notation \(\nu\preceq_{\rm W}\mu\) means that, for independent \(X\sim\mu\), \(Y\sim\nu\),
\[
 E(X+Y)^n(X-Y)^m\ge0\qquad(n,m\ge0).
 \tag{GW3}
\]
This defines the direction explicitly, independently of typographic order conventions in the literature.

**Theorem GW-A (exact Gaussian–Bernoulli envelope).**
\[
 \boxed{\quad
 \rho_{t,q}\preceq_{\rm W}\lambda_{a,q}
 \quad\Longleftrightarrow\quad qa^2\ge t.
 \quad}
 \tag{GW4}
\]
At the smallest amplitude \(a^2=t/q\), both measures have second moment \((t+1)/q\). Together with the separately proved canonical lower comparison RP35–RP38,
\[
 b_{\sqrt{(t+1)/q}}
 \preceq_{\rm W}\rho_{t,q}
 \preceq_{\rm W}\lambda_{\sqrt{t/q},q}.
 \tag{GW5}
\]
The upper measure has unbounded support. There is no claim of domination by a fixed-radius Bernoulli measure.

Consider a finite \(H\subset\mathbb Z^3\), keep the zero-exterior boundary diagonal, and put
\[
 J_H(x,y)=\beta\,\mathbf1_{\{|x-y|_1=1\}},\qquad
 q=t+6\beta,\qquad t>0,\quad\beta\ge0.
\]
The actual radial field is
\[
 d\nu_{t,\beta,H}(\phi)\ \propto\
 \prod_{x\in H}|\phi_x|^t
 \exp\left[-\frac q2\sum_{x\in H}\phi_x^2+
                  \sum_{\{x,y\}\subset H}J_H(x,y)\phi_x\phi_y\right]d\phi .
 \tag{GW6}
\]
Each bond in the sum is unordered and counted once. Thus GW6 is exactly
the GC family, and the RP free exhaustion, at variable actual nearest-neighbor coupling \(\beta\). It is not the containing-box-dependent PT family.

Let
\[
 \chi_\beta=\sum_{x\in\mathbb Z^3}
 \langle\sigma_0\sigma_x\rangle_{\beta}^{+},
 \qquad 0\le\beta<\beta_c .
 \tag{GW7}
\]
The standard subcritical sharpness theorem gives \(\chi_\beta<\infty\).
The plus notation makes the domination of finite free correlations explicit; at a subcritical coupling it is the same unique Ising state.
Set
\[
 d_{\beta,t}=\frac{36\beta^2}{t+6\beta},\qquad
 L_{\beta,t}=\frac1t+
 \frac{t+6\beta}{t}\,
 \frac{\chi_\beta}{1-d_{\beta,t}\chi_\beta}.
 \tag{GW8}
\]

**Theorem GW-B (uniform actual subcritical control).**
If \(d_{\beta,t}\chi_\beta<1\), then, for every finite \(H\subset\mathbb Z^3\),
every real vector \(b\) supported in \(H\), and every complex \(z\),
\[
 \boxed{\quad
 \left|E_{\nu_{t,\beta,H}}e^{z\sum_xb_x\phi_x}\right|
 \le \exp\!\left(\frac12L_{\beta,t}|z|^2\sum_xb_x^2\right).
 \quad}
 \tag{GW9}
\]
In particular all such finite free laws have susceptibility at most
\(L_{\beta,t}\), uniformly in \(H\). More importantly for the magnetic
criterion, their homogeneous-field pressures obey, for every real \(h\),
\[
 0\le |H|^{-1}\log E_{\nu_{t,\beta,H}}
                  e^{h\sum_x\phi_x}
 \le \frac12L_{\beta,t}h^2.
 \tag{GW10}
\]
Using the pressure and field-limit construction in RP, this implies
\(m_{\rm sp}(t,\beta)=0\). The conclusion uses GW10 at every field amplitude,
not merely a bound on a zero-field second derivative.

**Corollary GW-C (the magnetic boundary reaches the original Ising value).**
For the boundary \(\beta_{\rm sp}(t)\) of RP34,
\[
 \boxed{\qquad \lim_{t\to\infty}\beta_{\rm sp}(t)=\beta_c .\qquad}
 \tag{GW11}
\]
All positive real \(t\) are allowed. Quantitatively, every \(0\le\beta<\beta_c\) satisfies
\[
 t+6\beta>36\beta^2\chi_\beta
 \quad\Longrightarrow\quad
 \beta\le\beta_{\rm sp}(t),
 \tag{GW12}
\]
while RP8 gives
\[
 \beta_{\rm sp}(t)\le
 \frac{\beta_c t}{t+1-6\beta_c}
 \qquad(t+1>6\beta_c).
 \tag{GW13}
\]
No exponent or rate for \(\chi_\beta\) as \(\beta\uparrow\beta_c\) is inserted.

## 2. The noncentral Gamma mixed-moment mechanism

Write \(U=X^2\), \(V=Y^2\), with \(X\sim\lambda_{a,q}\),
\(Y\sim\rho_{t,q}\), independently. Put
\[
 c=2/q,\qquad \alpha=\tfrac12,\qquad
 b_0=(t+1)/2,\qquad \theta=qa^2/2 .
\]
A Gaussian square completion and the ordinary Gamma integral give
\[
 E e^{zU}=(1-cz)^{-\alpha}
          \exp\!\left(\frac{\theta cz}{1-cz}\right),\qquad
 E e^{zV}=(1-cz)^{-b_0}.
 \tag{GW14}
\]
These functions are analytic near zero. One can equivalently obtain the
first formula by taking a Poisson variable of mean \(\theta\) and then a
Gamma variable of shape \(\alpha+N\) and scale \(c\). This representation
is used only to identify a positive probability law; it is not a spatial
independence assertion about an interacting field.

Set
\[
 D=U-V,\qquad S=U+V,\qquad P=UV .
\]
We prove
\[
 \boxed{\quad
 E D^rS^\ell P^p\ge0
 \quad\text{for all }r,\ell,p\in\mathbb N_0,\quad
 \theta\ge t/2 .
 \quad}
 \tag{GW15}
\]
This is stronger than the centered odd-moment comparison \(ED^{2k+1}\ge0\):
the factors \(P^p\) are essential for the full Wells cone.

First consider independent noncentral and central Gamma variables
with parameters
\[
 U_{p,j}:\ (\alpha+p+j,\theta,c),\qquad
 V_p:\ (b_0+p,0,c),\qquad 0\le j\le p .
\]
Here the triple denotes shape, Poisson noncentrality, and scale in GW14.
The logarithm of their joint \((D,S)\) generating function is
\[
 -(\alpha+p+j)\log(1-c(u+v))
 -(b_0+p)\log(1-c(v-u))
 +\frac{\theta c(u+v)}{1-c(u+v)} .
 \tag{GW16}
\]
The coefficient of \(u^kv^{n-k}\), \(n\ge1\), equals
\[
 c^n\binom nk
 \left[\frac{\alpha+p+j+(-1)^k(b_0+p)}n+\theta\right].
 \tag{GW17}
\]
For even \(k\) it is nonnegative. For odd \(k\), the bracket is
\[
 \frac{j-t/2+n\theta}{n}\ge0.
\]
Consequently the exponential of GW16 has only nonnegative power-series
coefficients. Every mixed moment
\(E(U_{p,j}-V_p)^r(U_{p,j}+V_p)^\ell\) is nonnegative.

It remains to show that multiplication by \(P^p\) really produces a
positive mixture of exactly these laws. For
\[
 f_\alpha(z)=(1-cz)^{-\alpha}
               \exp\!\left(\frac{\theta cz}{1-cz}\right),
\]
direct differentiation, or induction on \(p\), gives
\[
 f_\alpha^{(p)}(z)=
 c^p\sum_{j=0}^p
 \binom pj(\alpha+j)_{p-j}\theta^j
 (1-cz)^{-\alpha-p-j}
 \exp\!\left(\frac{\theta cz}{1-cz}\right).
 \tag{GW18}
\]
The rising factorial with zero index is one. To check the induction,
differentiate each term: differentiating the power increases its shape
by one; differentiating the exponential increases it by two and supplies
\(\theta c\). The resulting coefficients obey the binomial recurrence
displayed in GW18. For \(p=0\) the formula is GW14.
Similarly,
\[
 \frac{d^p}{dz^p}(1-cz)^{-b_0}
 =c^p(b_0)_p(1-cz)^{-b_0-p}.
\]
Therefore
\[
 \begin{split}
 E P^p e^{uD+vS}
 =c^{2p}(b_0)_p\sum_{j=0}^p
 \binom pj(\alpha+j)_{p-j}\theta^j
 E e^{u(U_{p,j}-V_p)+v(U_{p,j}+V_p)} .
 \end{split}
 \tag{GW19}
\]
This is an equality of analytic functions near zero, with nonnegative
mixture coefficients. Coefficient comparison proves GW15 at every order.
No infinite-order inequality is inferred from the finite checker.

## 3. The complete one-site Wells comparison

If \(m+n\) is odd, simultaneous sign reversal makes GW3 zero.
If both indices are even, the integrand is nonnegative.
When both are odd, symmetry in the sign of \(Y\) permits us to take
\(m=n+2r\), \(r\ge0\). Averaging the two independent signs yields
\[
 \begin{split}
 E(X+Y)^n(X-Y)^{n+2r}
 &=E D^n
 \frac{(\sqrt U+\sqrt V)^{2r}
                +(\sqrt U-\sqrt V)^{2r}}2\\
 &=\sum_{j=0}^{\lfloor r/2\rfloor}
   \binom r{2j}4^j E D^nS^{r-2j}P^j
 \ \ge0 .
 \end{split}
 \tag{GW20}
\]
The positive polynomial identity in the second line follows by writing
\((\sqrt U\pm\sqrt V)^2=S\pm2\sqrt P\).
This proves sufficiency in GW4. Necessity already follows from \(m=n=1\):
\[
 E(X+Y)(X-Y)
 =a^2+q^{-1}-(t+1)q^{-1}
 =a^2-t/q .
 \tag{GW21}
\]
This completes the exact classification GW4, including \(t=0\).

The positive expansion uses the squared variables \(U,V\). It does not
say that the signed mixture dominates \(\rho_{t,q}\) in the ordinary
stochastic order. Both signed laws are symmetric.

## 4. From the one-site cone to the actual interacting field

We record the finite integrability argument, since neither law is compactly
supported. Let \(J_{xy}=J_{yx}\ge0\), \(J_{xx}=0\), on a finite set \(H\),
and assume
\[
 B=\max_x\sum_yJ_{xy}<q .
 \tag{GW22}
\]
At every site put either \(\rho_{t,q}\) or
\(\lambda_{\sqrt{t/q},q}\), and use the same pair interaction
\(\sum_{x<y}J_{xy}\phi_x\phi_y\).
The external fields, when present, are nonnegative and identical
in the two models.

The Ginibre/Wells doubled-polynomial argument gives, for every multiindex
\(A=(A_x)_{x\in H}\) of nonnegative integers,
\[
 E_{\rho,J,h}\prod_x\phi_x^{A_x}
 \le E_{\lambda,J,h}\prod_x\psi_x^{A_x},
 \qquad h_x\ge0.
 \tag{GW23}
\]
For completeness, let \(u_x=x_x+y_x\), \(v_x=x_x-y_x\), with the first
field having upper a priori law. The difference \(x^A-y^A\) has only
nonnegative coefficients as a polynomial in \(u,v\), and so does each
term in the exponential series of the doubled interaction
\[
 \frac12\sum_{x<y}J_{xy}(u_xu_y+v_xv_y)+\sum_xh_xu_x.
\]
Single-site integration of each resulting monomial is nonnegative by
GW4. Dividing by the two positive partition functions proves GW23.

Here termwise integration is justified rather than assumed. Cauchy–Schwarz
in the two coordinates gives
\[
 |u_xu_y|+|v_xv_y|
 \le (x_x^2+y_x^2)+(x_y^2+y_y^2).
\]
Thus the absolute exponential series is bounded by
\[
 \exp\left[\frac B2\sum_x(x_x^2+y_x^2)
                 +\sum_xh_x(|x_x|+|y_x|)\right].
\]
The a priori densities have the bound
\[
 C(1+|y_x|^t)
 \exp[-q(x_x^2+y_x^2)/2+\sqrt{tq}\,|x_x|].
\]
Every fixed polynomial factor is integrable because \(q-B>0\).
This also proves analyticity of all the finite linear-source MGFs.

The same doubled argument with identical even a priori measures proves
nonnegativity of every ferromagnetic monomial expectation at \(h\ge0\).
In particular, at zero field and for real \(b\),
\[
 0\le E_{\rho,J,0}(b\cdot\phi)^{2k}
 \le E_{\rho,J,0}(|b|\cdot\phi)^{2k}
 \le E_{\lambda,J,0}(|b|\cdot\psi)^{2k}.
 \tag{GW24}
\]
The first comparison follows by expanding the even power and bounding each
coefficient by its absolute value. Global sign symmetry makes all odd
linear-source moments vanish. This is the reason the final MGF estimate
also covers signed sources; it does not ascribe imaginary-axis zeros to
the noninteger radial measure.

## 5. Exact integration of the comparison Gaussian field

Let \(a=\sqrt{t/q}\), \(J\) satisfy GW22, and write
\[
 \Sigma=(qI-J)^{-1},\qquad
 T=aq\Sigma=\sqrt{tq}\,\Sigma,\qquad
 K=tJ\Sigma .
 \tag{GW25}
\]
The matrix \(\Sigma\) is entrywise nonnegative by its Neumann series.
The symmetric matrix \(K\) is likewise entrywise nonnegative.
Its diagonal is irrelevant to the sign distribution and is deleted
when regarding \(K\) as a pair-coupling matrix.

Under the interacting upper model, introduce its latent signs
\(\varepsilon\) before integrating the Gaussian coordinates. Completing
the square gives an ordinary zero-field finite pair Ising law
with couplings \(K_{xy}\), \(x\ne y\). Indeed
\[
 a^2[J+J\Sigma J]=a^2qJ\Sigma=tJ\Sigma .
\]
For every real source vector \(b\) and complex \(z\),
\[
 \boxed{\quad
 E_{\lambda,J,0} e^{z b\cdot\psi}
 =e^{z^2b^{\mathsf T}\Sigma b/2}
     E_{{\rm Ising},K,0}e^{z(Tb)\cdot\varepsilon}.
 \quad}
 \tag{GW26}
\]
The identity first follows for real sources, then for complex ones by
entire continuation. All determinant and diagonal-sign constants cancel
between the numerator and the zero-field normalizer. This is an exact
latent-variable identity for the upper model. It does not assert that the
original radial field has this latent Ising law.

For the actual GW6, \(B=6\beta\), \(q=t+B\), and
\[
 K_H=t\sum_{\ell\ge1}\frac{J_H^\ell}{q^\ell}.
\]
The first term is \((t/q)J_H\le J_H\). If \(\Delta_H\) is the off-diagonal
part of the remaining terms, then
\[
 0\le K_H^{\rm off}\le J_H+\Delta_H,\qquad
 \sup_x\sum_y\Delta_H(x,y)
 \le t\sum_{\ell\ge2}(B/q)^\ell
 =\frac{B^2}{q}
 =d_{\beta,t}.
 \tag{GW27}
\]
Only the diagonal is omitted, so removing it can only improve the row sum.
The extra pair couplings are weighted original nearest-neighbor walks
of length at least two. Every containing domain is handled with the
same upper bound.

The resolvent estimates needed later are
\[
 \|\Sigma\|_{2\to2}\le1/t,\qquad
 \|T\|_{2\to2}\le\sqrt{q/t},\qquad
 \Sigma_{xy}\ge0,\quad T_{xy}\ge0 .
 \tag{GW28}
\]

## 6. The finite Ising estimates used for phase stability

These are classical current consequences, recalled with their proof to
specify normalizations and repeated-label cases. For a finite zero-field
ferromagnetic pair model write \(G_A=E\prod_{x\in A}\sigma_x\), with repeated
labels reduced modulo two only when specifying current sources, and
\(G_{xy}=E\sigma_x\sigma_y\).

Expanding each bond exponential gives
\[
 G_A=\frac{Z_{\partial A}}{Z_\varnothing},\qquad
 Z_B=\sum_{\partial n=B}\prod_e\frac{J_e^{n_e}}{n_e!}.
\]
The finite switching identity follows by fixing the total current and
labeling all its edge copies. Every admissible red boundary has the same
number \(2^{|E_{\rm copies}|-|V|+c}\) of red edge subsets, where isolated
vertices are included consistently in \(c\); it is admissible exactly
when it has even cardinality in each connected component. Moving a pair
of marked labels between the two red boundaries is possible exactly
when they are connected. Summing the fixed-total equality with weights
\(\prod_eJ_e^{N_e}/N_e!\) gives the usual switching identity.
Zero-weight edges can be omitted.

For any multiset \(A=(x_1,\ldots,x_{2k})\), each connected component
of a current with source parity \(\partial A\) contains an even number
of these labels. The component of \(x_1\) therefore contains another
label \(x_j\), including when labels coincide. A union bound and
switching give
\[
 G_A\le\sum_{j=2}^{2k}G_{x_1x_j}G_{A\setminus\{x_1,x_j\}} .
 \tag{GW29}
\]
When \(x_1=x_j\), the connection is tautological and \(G_{x_1x_j}=1\);
no division by a vanishing source partition function is required.
Induction proves the pairing bound. Its two consequences used here are
\[
 \operatorname{Cov}(\sigma_x\sigma_y,\sigma_u\sigma_v)
 \le G_{xu}G_{yv}+G_{xv}G_{yu},
 \tag{GW30}
\]
and, for every nonnegative source \(v\),
\[
 E e^{zv\cdot\sigma}\ \text{has even moments at most those of }
 N(0,v^{\mathsf T}Gv),\qquad
 |Ee^{zv\cdot\sigma}|
 \le e^{|z|^2v^{\mathsf T}Gv/2}.
 \tag{GW31}
\]
The latter follows by summing the pairing bound, including all repeated
source positions, and then the exponential series. These standard facts
are not new results of this batch and require no Lee–Yang theorem for
the radial measure.

We next state the useful finite perturbation estimate. Suppose a
zero-field pair Ising family has coupling \(J^0+s\Delta\), \(0\le s\le1\),
where \(J^0,\Delta\ge0\), \(\Delta\) is symmetric and has zero diagonal.
Assume the initial row susceptibilities are bounded by \(C\), and
\(\sup_x\sum_y\Delta_{xy}\le d\). If \(dC<1\), then
\[
 \max_x\sum_yG_{J^0+\Delta}(x,y)\le\frac{C}{1-dC}.
 \tag{GW32}
\]
To prove this, put \(r_x(s)=\sum_yG_s(x,y)\), \(R(s)=\max_xr_x(s)\).
Differentiate the finite partition function and use GW30, counting
each unordered perturbation bond once:
\[
 r_x'(s)\le
 \sum_{\{u,v\}}\Delta_{uv}
       [G_s(x,u)r_v(s)+G_s(x,v)r_u(s)]
 \le dR(s)r_x(s).
 \tag{GW33}
\]
The finite maximum is locally Lipschitz and its upper right Dini
derivative is at most \(dR(s)^2\). Comparison with the scalar Riccati
solution, or its elementary integral inequality, proves GW32.
This argument does not require translation invariance in the finite
domain.

## 7. Uniform bounds, pressure, and the phase boundary

For \(0\le\beta<\beta_c\), finite free original Ising correlations are
bounded by the infinite plus-state correlations in GW7. Hence their
row sums are at most \(\chi_\beta\), even for arbitrary finite subsets.
Apply GW32 with \(J^0=J_H\), \(\Delta=\Delta_H\) from GW27.
GKS monotonicity and GW27 yield
\[
 \max_x\sum_yG_{K_H}(x,y)
 \le C_{\beta,t}:=\frac{\chi_\beta}{1-d_{\beta,t}\chi_\beta}.
 \tag{GW34}
\]
Since this matrix is symmetric, its operator norm on \(\ell^2(H)\)
is also at most \(C_{\beta,t}\).
For \(b\ge0\), \(Tb\ge0\); GW26, GW28 and GW31 therefore give
\[
 \begin{split}
 |E_{\lambda,J_H,0}e^{zb\cdot\psi}|
 &\le \exp\!\left[
 \frac{|z|^2}{2}
 (b^{\mathsf T}\Sigma b+(Tb)^{\mathsf T}G_{K_H}(Tb))\right]\\
 &\le \exp\!\left[\frac{|z|^2}{2}
 \left(\frac1t+\frac qt C_{\beta,t}\right)\|b\|_2^2\right].
 \end{split}
 \tag{GW35}
\]
The coefficientwise version of GW31, together with the positive Gaussian
factor in GW26 and GW24, gives the same Gaussian even-moment bound
for every signed radial source. Summing its entire series proves GW9.
Thus the use of a modulus in GW35 is not being differentiated or
mistaken for coefficientwise positivity.

Taking \(b=\mathbf1_H\) proves GW10; its lower bound follows from
Jensen and zero-field symmetry. RP has already constructed the
thermodynamic free pressure \(p_{t,\beta}(h)\), shown equal pressure for
its zero-exterior boxes and periodic boxes by a surface comparison,
and proved
\[
 m_{\rm sp}(t,\beta)=p_{t,\beta}'(0+).
 \tag{GW36}
\]
The exact RP definitions and proof are used here, not an assertion that
radial GHS holds. Passing GW10 to pressure and dividing by \(h>0\)
gives \(0\le p'(0+)\le\frac12L_{\beta,t}h\), and then zero as
\(h\downarrow0\). This proves the magnetic statement in GW-B.

The rescaling \(y=\sqrt{t+6\beta}\,\phi\) used in RP fixes the a priori
density \(|y|^te^{-y^2/2}\) while the interaction becomes
\(\beta/(t+6\beta)\). Its increase in \(\beta\) and GKS show that the
set of magnetized parameters is an upper interval. Therefore
\(m_{\rm sp}(t,\beta)=0\) implies \(\beta\le\beta_{\rm sp}(t)\).
For each fixed \(\beta<\beta_c\), the premise of GW12 holds at all
sufficiently large \(t\). Taking the supremum over such \(\beta\) gives
\(\liminf_t\beta_{\rm sp}(t)\ge\beta_c\).
The independent lower Wells comparison RP8 supplies GW13 and
\(\limsup_t\beta_{\rm sp}(t)\le\beta_c\). This proves GW11.

The proof takes the thermodynamic pressure at each fixed \(t,\beta\)
before sending \(t\to\infty\). It pays phase stability through the
finite original subcritical \(\chi_\beta\). Neither a local endpoint
limit nor an interchange of a critical derivative and a limit is used.

## 8. An explicit susceptibility squeeze away from criticality

There is a further uniform consequence in the actual zero-field free
radial thermodynamic state constructed in RP. Let
\(\chi_{\rm rad}(t,\beta)=\sum_xE\phi_0\phi_x\), and set
\[
 c_t=\frac{t+1}{t+6\beta}.
\]
For fixed \(0\le\beta<\beta_c\), whenever the condition of GW-B holds,
\[
 \boxed{\quad
 \frac{c_t\chi_\beta}
      {1+6\beta(1-c_t)_+\chi_\beta}
 \le\chi_{\rm rad}(t,\beta)
 \le\frac1t+\frac{t+6\beta}{t}
       \frac{\chi_\beta}{1-36\beta^2\chi_\beta/(t+6\beta)} .
 \quad}
 \tag{GW37}
\]
In particular
\[
 \chi_{\rm rad}(t,\beta)=\chi_\beta+O_\beta(t^{-1})
 \quad (t\to\infty,\ \beta<\beta_c\text{ fixed}).
 \tag{GW38}
\]

For the upper bound, GW23 and the exact covariance from GW26 give
the entrywise comparison with
\(\Sigma+TG_{K_H}T\). The row sums of \(\Sigma\) and \(T\) are at most
\(1/t\) and \(\sqrt{q/t}\), respectively, by their nonnegative Neumann
series. Apply GW34, then free exhaustion and monotone convergence.
No operator-norm bound alone is used to identify a row sum.

For the lower bound, RP39 gives
\(\chi_{\rm rad}\ge c_t\chi_{\rm I}(\beta c_t)\).
If \(c_t\ge1\), monotonicity suffices. If \(c_t<1\), use GW32 between
the two original Ising couplings \(\beta c_t\) and \(\beta\);
the perturbation row sum is \(d=6\beta(1-c_t)\).
Let \(x=\chi_{\rm I}(\beta c_t)\), \(y=\chi_\beta\), both finite.
If \(dx<1\), GW32 and free exhaustion give
\(y\le x/(1-dx)\), so \(x\ge y/(1+dy)\).
If \(dx\ge1\), the same lower bound follows directly from
\(x\ge1/d>y/(1+dy)\). This proves the left side of GW37 without
differentiating an infinite susceptibility. Expanding the two displayed
bounds at fixed finite \(\chi_\beta\) proves GW38.

The lower comparison and pressure construction belong to RP; the new
upper-envelope estimate is the input that makes this a two-sided
subcritical result. None of GW37–GW38 is uniform as \(\beta\uparrow\beta_c\).

## 9. Failed shortcuts and exact remaining obligations

1. **A bounded upper spin cannot work.** Its zero-coupling even moments
would bound every moment of the unbounded law GW1 by a fixed radius.
GW2 succeeds because its Gaussian tail remains present, with variance
\(1/q\). Deleting that noise invalidates the proof.

2. **Centered differences alone are insufficient.** Nonnegative
\(E(U-V)^{2k+1}\) would check only the equal-index Wells conditions.
GW18–GW20 control every extra \(P^p\) factor required by unequal odd
indices. The sign of all these mixed moments is the central new point.

3. **Small total interaction without a reference state is insufficient
near \(\beta_c\).** The extra coupling cost is multiplied by the actual
\(\chi_\beta\) in GW32. The known \(\chi_{\beta_c}=\infty\) makes GW12
unavailable at the original critical coupling. No finite critical
tuning interval is claimed.

4. **Free susceptibility by itself is not the magnetic argument for a
general continuous-spin system.** GW10 controls all homogeneous
fields and is passed through the RP pressure construction. This is
why a possible discontinuous transition is not silently dismissed.

5. **Threshold convergence is not a critical continuum theorem.**
GW11 does not establish uniqueness or continuity at
\(\beta_{\rm sp}(t)\), a divergence rate there, or a counterterm family
with a controlled four-point function. It does not turn the Gaussian
second-order coefficients of RC/MC into estimates at positive
pinning time.

The next concrete input is a quantitative control at or across this
located boundary, sufficient to integrate a normalized four-point
response on growing sources. The original pure-power exponent,
full real-mesh law, all Schwartz mixed moments, OS and clustering
package, off-diagonal regularity, and special conformal covariance
remain unproved.

## 10. Sources, attribution, and verification scope

**Primary framework.** J. Madrid, B. Simon and D. R. Wells,
*Comparison of Ising Models Under Change of Apriori Measure*,
arXiv:2201.10128v1 (25 January 2022):
<https://arxiv.org/pdf/2201.10128>.
Root read the complete Section 2 algebra and Section 3 comparison
criterion with its proof, and Section 4 through Proposition 4.1.
The finite doubled comparison is classical. The new noncentral/central
Gamma cone GW15–GW20, exact amplitude threshold GW4, and its present
Gaussian-mediated phase application are derived here. No claim of
exhaustive literature priority is made.

**Original subcritical input.** H. Duminil-Copin and V. Tassion,
*A new proof of the sharpness of the phase transition for Bernoulli
percolation and the Ising model*, returned PDF
arXiv:1502.03050v3, 21 January 2018, manuscript date 23 January 2018:
<https://arxiv.org/pdf/1502.03050>.
The actual Ising conventions and Theorem 2.1(2) were checked, with
Section 2.3 and the complete modified-Simon proof and susceptibility
argument in Section 2.5. The threshold identity had already been
adopted in source-002/source-003. This is not a fresh full audit of
the paper's Section 2.4 or its older backbone references. We use
finiteness for each fixed \(\beta<\beta_c\), with no numerical
critical coupling or susceptibility exponent.

**Classical finite currents.** GW29–GW33 give the complete finite
specialization and repeat-label proof actually needed. Switching and
the four-point bound are inherited standard results, also used in the
reviewed CF and RM work; they are not presented as a new inequality.

**Same-batch dependency.** [RP](radial-phase.md), by radial_phase008,
supplies the actual thermodynamic state/pressure construction,
the magnetic threshold convention, and the lower canonical
Gamma/Wells comparison. Root will bind its exact final reviewed
identity in the handoff. RP's own frozen statement leaves the lower
threshold limit open; the resolution is this separate manuscript
and is not retroactively inserted into the earlier author's proof.

**Contributions.** Root formed the Gaussian–Bernoulli upper comparison,
the noncentral Gamma mixed-moment and positive-derivative-mixture proof,
the exact integrated comparison model, and the susceptibility/pressure
closure. radial_phase008 independently checked GW17–GW20 after
receiving the candidate and pointed out the need for a full magnetic
argument rather than a bare susceptibility assertion. That was a
contributing cross-check, not an independent nonparticipant review.
Root adopted the all-field pressure route in GW10/GW36.

A new exact checker tests the finite polynomial and covariance
identities. Its scalar stage completed before a missing optional matrix
dependency stopped the first invocation. That dependency is replaced
by exact standard-library arithmetic; the remaining matrix stage is
resumed while verifying that the completed scalar source is unchanged.
The first source, traceback, and code-derived completed counts are
retained in [the first-run record](../check/gaussian_wells-first-run.json);
the complete execution history is recorded in
[the handoff](../msg/gaussian-wells.md). Universal positivity,
the thermodynamic consequences, and every infinite-order statement
are established by the analytic proofs above.

