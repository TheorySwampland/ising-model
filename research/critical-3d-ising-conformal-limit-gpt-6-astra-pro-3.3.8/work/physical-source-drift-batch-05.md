# Real magnetic Fisher deficit in the retained bulk

Unit **Ising 3.3.8**, batch 05. Author: flow05.
Research date: 2026-10-09 UTC.

**Status.** This note proves a quantitative constraint in the positive
fourth-defect region of the original state. A fixed real magnetic source
has a strictly positive susceptibility deficit, controlled above and below
by the original fourth cumulant. The estimate transfers to an explicit
magnetically weighted joint functional of the grid predictor and its
random conditional variance. A spin-flip improvement makes the transfer
error quadratic in magnetic strength for the Fisher quantity and quartic
for pressure and entropy, so the error does not hide a small-source gap.

A second result writes the true physical derivative of the magnetic
entropy deficit as a radial moment of a positive, original-state
covariance-deficit measure. It gives a compensated monotonicity and a
precise remaining signed quantity, not a sign or integrable bound for
uncompensated physical dilation. No positive critical defect floor, fixed
pure-power amplitude, unique field law, or conformal limit is proved.

The complete AGENTS.md (and no AGENTS2.md), ENTRY.md, input/problem.md,
and input/README.md were read. The original model and all its quantifiers
are unchanged.

## 1. The original normalizer and three distinct laws

Keep the compact nonnegative reference psi of the previous batches:
\[
 \Gamma_L^2=E_0M_L(\psi)^2,\qquad
 M_L(f)=\sum_x f(x/L)\sigma_x,\qquad L\ge2.
\]
Use the same Gaussian probe as RF and GD,
\[
 g(u)=e^{-|u|^2},\qquad X_L=\Gamma_L^{-1}M_L(g),\qquad
 v_L=E_0X_L^2,\qquad \delta_L=-\kappa_4(X_L)>0.
 \tag{PF1}
\]
Here mu_0 is the prescribed infinite-volume free critical state,
and v_L is not set equal to one. The already reviewed tile bound gives
\[
 0<v_*\le v_L\le v^*<\infty,\qquad
 0<\delta_L\le2v_L^2,\qquad
 |k_L|\le k_*,\quad k_L=\partial_{\log L}\log\Gamma_L.
 \tag{PF2}
\]
The fourth bound uses EX^4 >= (EX^2)^2. Strict positivity of delta_L
comes from the positive four-point weight and its repeated origin mark,
as established in RF6--RF8.

For every real theta define the genuine magnetic experiment
\[
 p_L(\theta)=\log E_0e^{\theta X_L},\qquad
 d\mu_{L,\theta}=e^{\theta X_L-p_L(\theta)}d\mu_0.
 \tag{PF3}
\]
For a fixed grid spacing 2 <= r <= floor L, put
\[
 P=E_0[X_L\mid\mathcal F_r],\quad
 Q=\operatorname{Var}_0(X_L\mid\mathcal F_r),\quad D=v_L-Q.
 \tag{PF4}
\]
All these records are from the zero-field original state. Positivity of g,
conditional DSS and the original two-point kernel give
\[
 0\le Q\le v_L,\quad 0\le D\le v_L,\quad EP^2=ED,\quad
 E e^{tP}\le e^{v_Lt^2/2}.
 \tag{PF5}
\]

There are two different magnetic laws on the same actual grid. The true
marginal pi_theta of mu_(L,theta) has density proportional to
\[
 \exp K_r(\theta),\qquad
 K_r(\theta)=\log E_0[e^{\theta X_L}\mid\mathcal F_r].
\]
The comparison law nu_hat_theta has density proportional to
\[
 \exp(\theta P+\theta^2Q/2),
\]
or, equivalently, to exp(theta P-theta^2D/2), relative to the original
grid marginal. Define
\[
 \widehat p_{L,r}(\theta)
 =\log E_0e^{\theta P+\theta^2Q/2},\qquad
 A_{L,r}(\theta)=E_0e^{\theta P-\theta^2D/2}.
 \tag{PF6}
\]
Thus log A = p_hat-theta^2 v_L/2. The comparison law retains the full
joint dependence of P and Q. It is the grid marginal obtained by tilting
the conditional Gaussian replacement; it is not the true magnetic grid
law and is never silently identified with it.

Let
\[
 q_{L,r}=\frac{\chi_r}{\chi_{\lfloor L\rfloor}}\le1,\qquad
 \epsilon_{L,r}=q_{L,r}^{3/2}(r/L)^{3/2}.
 \tag{PF7}
\]
Every constant below is independent of real L, integer r, and theta in
the displayed fixed magnetic interval. Its allowed dependence is stated
explicitly.

## 2. Exact finite-strength Fisher bounds from the scalar Lee--Yang product

For any nonzero nonnegative summable spin source X, set
v=EX^2, delta=-kappa_4(X)>0, p(theta)=log E exp(theta X).
At this fixed source the paired product is
\[
 Ee^{zX}=\prod_j(1+\lambda_jz^2),\qquad
 \lambda_j>0,\quad
 2\sum_j\lambda_j=v,\quad 12\sum_j\lambda_j^2=\delta.
 \tag{PF8}
\]
This is the classical scalar Lee--Yang/Hadamard input, already used in
GD9. A fixed summable Ising source is bounded, so a quadratic Gaussian
factor is absent at this stage. A limiting Gaussian factor would cancel
from all deficits in this section anyway. Finite free boxes, then fixed
summable-source truncations, pass the product statement by compact
uniform convergence and Hurwitz. The real derivatives below converge
locally uniformly because sum lambda_j is finite.

Write
\[
 S(\theta)=v-p''(\theta)
          =v-\operatorname{Var}_{\mu_\theta}X.
\]
Termwise differentiation gives the exact positive expansion
\[
 \boxed{S(\theta)
 =2\theta^2\sum_j\lambda_j^2
        \frac{3+\theta^2\lambda_j}
             {(1+\theta^2\lambda_j)^2}.}
 \tag{PF9}
\]
This is a scalar response identity, not a claim about signs of a
signed-source high-cumulant tensor.

The function f(q)=(3+q)/(1+q)^2 decreases for q>=0, since
f'(q)=-(5+q)/(1+q)^3. Also
lambda_j <= sqrt(sum_i lambda_i^2)=sqrt(delta/12).
Consequently, for every real theta, with
B(theta)=theta^2 sqrt(delta/12),
\[
 \boxed{
 \frac{\delta\theta^2}{6}
       \frac{3+B(\theta)}{(1+B(\theta))^2}
 \le S(\theta)\le \frac{\delta\theta^2}{2}.}
 \tag{PF10}
\]
One may also cap the upper bound by v, since p'' is a variance.
These statements hold at all finite source strengths and all real L
after applying them to PF1. They assert no sign of a thermal derivative.

For a fixed A<infinity, PF2 permits the completely scale-independent
choice
\[
 B_A=A^2v^*,\qquad
 c_A=\frac{3+B_A}{6(1+B_A)^2}>0,
\]
which is weaker than keeping the displayed B(theta). Then
\[
 c_A\delta_L\theta^2
 \le S_L(\theta)\le\delta_L\theta^2/2,
 \qquad |\theta|\le A.
 \tag{PF11}
\]
The use of B_A is legitimate because sqrt(delta_L/12)<=v^*/sqrt6<=v^*.

Define the Gaussian pressure and source-entropy deficits
\[
 R_L(\theta)=\theta^2v_L/2-p_L(\theta),\qquad
 E_L(\theta)=\theta^2v_L/2-
      D(\mu_{L,\theta}\Vert\mu_0).
 \tag{PF12}
\]
The entropy is finite since X_L is bounded at each fixed L. Exact
exponential-family identities give
\[
 D(\mu_{L,\theta}\Vert\mu_0)=\theta p_L'(\theta)-p_L(\theta),
 \quad R_L''=S_L,\quad E_L=\theta R_L'-R_L,
 \quad E_L'(\theta)=\theta S_L(\theta).
 \tag{PF13}
\]
Both deficits are even. For theta>=0,
R(theta)=integral_0^theta (theta-s)S(s)ds and
E(theta)=integral_0^theta sS(s)ds. Therefore
\[
 \boxed{
 \frac{c_A}{12}\delta_L\theta^4\le R_L(\theta)
       \le\frac1{24}\delta_L\theta^4,\qquad
 \frac{c_A}{4}\delta_L\theta^4\le E_L(\theta)
       \le\frac18\delta_L\theta^4
 }\quad (|\theta|\le A).
 \tag{PF14}
\]
These finite-strength witnesses are quantitatively equivalent to the
fourth defect on every fixed magnetic interval. They do not prove that
the original fourth defect is bounded away from zero.

## 3. An annealed fourth-order improvement of the cell pressure error

The following is the transfer step needed to retain a positive gap near
theta=0. The older pathwise cubic pressure error alone does not suffice.

For a cell put
\[
 a_C=\chi_r\Gamma_L^{-2}\sum_{x\in C}g(x/L)^2,\qquad
 s_{L,r}=\sum_C a_C^{3/2}.
\]
The previously proved cell budget gives
\[
 s_{L,r}\le C_{\psi,g}\epsilon_{L,r},\qquad
 \sup_Ca_C\le C_{\psi,g},\qquad s_{L,r}\le C_{\psi,g}.
 \tag{PF15}
\]
Under every real additional cell source tilt, its centered source has
variance at most a_C and fourth centered moment at most 16a_C^2.
Thus its third cumulant has absolute value at most 4a_C^(3/2), and its
fourth cumulant at most 19a_C^2. Cell independence, including the exactly
observed grid contribution, proves
\[
 \begin{split}
 K_r(\theta)&=\theta P+\theta^2Q/2+\rho(\theta),\\
 |\rho(\theta)|&\le(2/3)s_{L,r}|\theta|^3,\qquad
 |\rho'(\theta)|\le2s_{L,r}\theta^2,\\
 |\rho''(\theta)|&\le4s_{L,r}|\theta|,\qquad
 |\rho'''(\theta)|\le4s_{L,r},\\
 |\rho''''(\theta)|&\le19\sum_Ca_C^2
                   \le C_{\psi,g}s_{L,r}.
 \end{split}
 \tag{PF16}
\]
The last step uses sum a_C^2 <= sqrt(sup a_C) sum a_C^(3/2).
For fixed L, all sources and fixed derivatives are summable, so truncation
to finitely many cells justifies these identities and their derivatives.
No physical scale or moving grid has been differentiated here.

We claim that for every fixed A there is C_A depending only on
A, psi and g such that
\[
 \boxed{
 |\partial_\theta^j(p_L-\widehat p_{L,r})(\theta)|
 \le C_A\epsilon_{L,r}|\theta|^{4-j},
 \qquad j=0,1,2,3,\quad |\theta|\le A,}
 \tag{PF17}
\]
and the fourth derivative difference is at most C_A epsilon_(L,r).
The C_A in PF17 and later error bounds is unrelated to the explicit
lower constant c_A in PF11.

Here is a full uniform fourth-derivative argument. For a random smooth
V(theta), write Z=E exp V and use the law with density exp V/Z. Direct
differentiation yields
\[
 \begin{split}
 (\log Z)''''={}&E V''''+4\operatorname{Cov}(V',V''')
       +3\operatorname{Var}(V'')\\
 &+6\operatorname{cum}(V',V',V'')+\kappa_4(V').
 \end{split}
 \tag{PF18}
\]
The mixed cumulant in the second line has three formal arguments.
This is the usual differentiated log-partition identity, with no
assumption that V is linear in theta.

Apply PF18 to V=K_r and to V=theta P+theta^2Q/2. Their corresponding
laws are pi_theta and nu_hat_theta. By PF16,
\[
 e^{-2d_\theta}\le\frac{d\pi_\theta}{d\widehat\nu_\theta}
                    \le e^{2d_\theta},
 \qquad d_\theta=(2/3)s_{L,r}|\theta|^3.
 \tag{PF19}
\]
Every fixed polynomial moment of P under nu_hat_theta is bounded
uniformly for |theta|<=A. Indeed its denominator is at least one by
Jensen, while its numerator is bounded by
exp(A^2v^*/2) E[|P|^m exp(A|P|)], and PF5 bounds this last expectation
by a constant depending only on A,m,v^*. The same bounds hold under
pi_theta by PF19. In particular moments through degree four suffice
for PF18.

For any such polynomial T(P,Q) with uniformly bounded coefficients,
\[
 |E_{\pi_\theta}T-E_{\widehat\nu_\theta}T|
 \le(e^{2d_\theta}-1)E_{\widehat\nu_\theta}|T|
 \le C_A s_{L,r}.
\]
Here s_(L,r)<=C_(psi,g), so the constant in the exponential difference
is uniform. The derivative replacements are
K'=P+theta Q+rho', K''=Q+rho'', K'''=rho''',
and K''''=rho''''. Every occurrence of a rho derivative in PF18 has
size at most C_A s_(L,r), by PF16; products of two or more such
occurrences remain at most a constant times s_(L,r), since that budget
is bounded. Expanding the cumulants in moments and using the preceding
law-comparison bound proves
\[
 |p_L''''(\theta)-\widehat p_{L,r}''''(\theta)|
 \le C_A s_{L,r}\le C_A\epsilon_{L,r}.
 \tag{PF20}
\]

Finally, both pressures are even by the original spin flip, which maps
(P,Q) to (-P,Q). They agree at theta=0 through second derivative:
both have value and first derivative zero, and their second derivative
is EP^2+EQ=v_L. Their third derivatives at zero vanish by evenness.
Integrating PF20 from zero four times proves PF17, with constants
absorbing the factorials. This improvement is annealed; a particular
signed boundary can have a nonzero conditional third cumulant, so
the pathwise cubic PF16 has not been changed into a pathwise quartic
claim.

## 4. A finite-strength bulk inequality for the full predictor/variance pair

Define the following functional using the comparison magnetic grid law:
\[
 \begin{split}
 \mathfrak F_{L,r}(\theta)
 &:=-\partial_\theta^2\log A_{L,r}(\theta)\\
 &=E_{\widehat\nu_\theta}D-
     \operatorname{Var}_{\widehat\nu_\theta}(P-\theta D).
 \end{split}
 \tag{PF21}
\]
The identity follows by differentiating the exponent theta P-theta^2D/2;
its first derivative is P-theta D and its second is -D.
In particular the random D stays inside both the magnetic weight and
the score variance.

Since log A=p_hat-theta^2v_L/2, PF17 gives
\[
 \boxed{
 |\mathfrak F_{L,r}(\theta)-S_L(\theta)|
 \le C_A\epsilon_{L,r}\theta^2,\qquad |\theta|\le A.}
 \tag{PF22}
\]
Together with PF10 this gives the more informative relative form,
for theta nonzero:
\[
 \boxed{
 \frac{\delta_L}{6}
 \frac{3+\theta^2\sqrt{\delta_L/12}}
      {(1+\theta^2\sqrt{\delta_L/12})^2}
 -C_A\epsilon_{L,r}
 \le \frac{\mathfrak F_{L,r}(\theta)}{\theta^2}
 \le \frac{\delta_L}{2}+C_A\epsilon_{L,r}.}
 \tag{PF23}
\]
The quotient extends continuously to theta=0. Its value there is
J(L,r)/2, with precisely the RF24 retained fourth functional; thus
PF23 also records the correct zero-strength interface.

For example, if
\[
 \epsilon_{L,r}\le\frac{c_A}{2C_A}\delta_L,
 \tag{PF24}
\]
then uniformly for |theta|<=A,
\[
 \boxed{
 E_{\widehat\nu_\theta}D-
 \operatorname{Var}_{\widehat\nu_\theta}(P-\theta D)
 \ge\frac12c_A\delta_L\theta^2.}
 \tag{PF25}
\]
This is a bulk constraint under finite magnetic weighting, not a
near-ceiling event bound. In particular, on a positive-defect family
delta_L>=delta_0>0 and any sublinear r(L), PF24 eventually holds.
If the defect is itself small, the relative requirement in PF24 must
be checked; merely knowing epsilon->0 is insufficient.

Put
\[
 \widehat R_{L,r}=-\log A_{L,r},\qquad
 \widehat E_{L,r}=\log A_{L,r}
          -\theta\partial_\theta\log A_{L,r}.
 \tag{PF26}
\]
These satisfy
\[
 |\widehat R-R_L|\le C_A\epsilon_{L,r}\theta^4,\qquad
 |\widehat E-E_L|\le C_A\epsilon_{L,r}\theta^4.
 \tag{PF27}
\]
Their second and first magnetic derivatives, respectively, are
mathfrak F and theta mathfrak F. Integrating PF25 therefore also gives
\[
 \begin{split}
 \widehat R_{L,r}(\theta)&\ge(c_A/24)\delta_L\theta^4,\\
 \widehat E_{L,r}(\theta)&\ge(c_A/8)\delta_L\theta^4,\\
 \theta E_{\widehat\nu_\theta}(P-\theta D)
 &\le-(c_A/6)\delta_L\theta^4.
 \end{split}
 \tag{PF28}
\]
The last line is a signed, cubic magnetic-response correction with
the sign expressed symmetrically for theta positive or negative.
No inequality conditional on D alone is asserted.

Equations PF23--PF28 do not identify the true tilted conditional
variance with the zero-field Q. In the exact experiment,
\[
 p_L''=E_{\pi_\theta}K_r''+
                   \operatorname{Var}_{\pi_\theta}K_r'.
\]
Equivalently, without any approximation at all,
\[
 S_L(\theta)=v_L-
 E_{\pi_\theta}\operatorname{Var}_{\mu_{L,\theta}}
                         (X_L\mid\mathcal F_r)
 -\operatorname{Var}_{\pi_\theta}
       E_{\mu_{L,\theta}}[X_L\mid\mathcal F_r].
\]
Its two changes, K_r'-(P+theta Q) and K_r''-Q, as well as the change
of grid law, were all paid in PF16--PF20. Dropping any of them would
not justify PF22.

## 5. A positive original-state measure for the physical entropy drift

Now vary h=log L at fixed theta, keeping any auxiliary grid fixed.
Let a_L(x)=Gamma_L^(-1)g(x/L), and
\[
 Y_L=\partial_hX_L
    =\sum_x a_L(x)\{2|x|^2/L^2-k_L\}\sigma_x.
 \tag{PF29}
\]
The exact source-jet bounds from FT justify this derivative in every
fixed moment and on compact real magnetic intervals. The coefficient
array is summable at each fixed L.

Let
\[
 C_{L,\theta}(x,y)=
       \operatorname{Cov}_{\mu_{L,\theta}}(\sigma_x,\sigma_y),
 \qquad H_{L,\theta}(x,y)=G(x-y)-C_{L,\theta}(x,y).
 \tag{PF30}
\]
DSS and FKG imply 0<=H<=G entrywise. For completeness, first work in
a finite free box with a finitely supported real source field. The
DSS inequality holds for that whole finite graph. Take the prescribed
free critical box limit, then the deterministic summable source tail.
Bounded spin moments and bounded source densities pass the inequality.
No Loewner order on the matrix H is claimed.

For theta nonzero, PF9 makes
\[
 S_L(\theta)=\sum_{x,y}a_L(x)a_L(y)H_{L,\theta}(x,y)>0.
\]
Hence
\[
 \pi^{\rm def}_{L,\theta}(x,y)
 =\frac{a_L(x)a_L(y)H_{L,\theta}(x,y)}{S_L(\theta)}
 \tag{PF31}
\]
is a symmetric positive probability measure on ordered lattice pairs.
It uses the covariance in the genuine magnetic experiment, not the
Gaussianized grid law. Let
\[
 T_L(x,y)=\frac{|x|^2+|y|^2}{L^2},\qquad
 m^{\rm def}_{L,\theta}=E_{\pi^{\rm def}_{L,\theta}}T_L.
\]

The full magnetic entropy has the exact physical derivative
partial_h D(mu_(L,theta)||mu_0)=theta^2 Cov_(L,theta)(X_L,Y_L),
as derived independently in SS26. Since v_L'/2=Cov_0(X_L,Y_L),
symmetry of PF31 gives
\[
 \boxed{
 \partial_h E_L(\theta)
 =\theta^2 S_L(\theta)
             \{m^{\rm def}_{L,\theta}-k_L\}.}
 \tag{PF32}
\]
Indeed sum a(x)a(y)H times 2|x|^2/L^2 equals S E_pi T by symmetry.
This identity fixes all factors of two. It is a true physical-scale
response formula for the original source experiment.

Together with E_L'(theta)=theta S_L(theta), it implies
\[
 \boxed{
 (\partial_h+k_L\theta\partial_\theta)E_L(\theta)
 =\theta^2 S_L(\theta)m^{\rm def}_{L,\theta}\ge0.}
 \tag{PF33}
\]
The compensation means keeping the unnormalized magnetic coefficient
theta/Gamma_L fixed while broadening the Gaussian profile. It changes
magnetic strength as well as physical scale. Consequently PF33 is not
a monotonicity theorem at fixed theta, and cannot be used as one.

There is a stronger native radial budget, uniform even as the magnetic
strength tends to zero. The following refinement was proposed by root
and checked here; it uses the classical positive-field GHS inequality
in addition to the preceding DSS input.

Put b_L(x)=Gamma_L^(-1)exp(-|x|^2/(2L^2)), so b_L>=a_L,
and let Z_L=sum b_L(x) sigma_x. The normalizer in b_L remains Gamma_L,
not Gamma_(sqrt2 L). In a finite pair ferromagnet, GHS states that
the third spin cumulant is nonpositive when every external field is
nonnegative. Integrating the covariance derivative along the positive
field segment from theta a_L to theta b_L yields
H_(theta a_L)<=H_(theta b_L) entrywise when theta>=0.
The fixed-source free-box and summable-tail passages used for PF30
preserve this comparison. Negative theta is handled by spin flip.

Multiplication of the PF31 weights by exp(T_L/2) replaces a_L(x)a_L(y)
by b_L(x)b_L(y). Therefore
\[
 \begin{split}
 S_L(\theta)E_{\pi^{\rm def}_{L,\theta}}e^{T_L/2}
 &\le\sum_{x,y}b_L(x)b_L(y)H_{\theta b_L}(x,y)\\
 &=\operatorname{Var}_0Z_L-
                  \operatorname{Var}_{\mu_{\theta b_L}}Z_L\\
 &\le\frac{\theta^2}{2}\{-\kappa_4(Z_L)\}
 \le C_{\psi,g}\theta^2.
 \end{split}
\]
The penultimate step is PF10 for the positive enlarged source.
The last uses -kappa_4(Z_L)<=2(Var Z_L)^2 and its uniform tile variance
budget. The lower bound PF11 cancels theta^2 exactly, giving
\[
 \boxed{
 E_{\pi^{\rm def}_{L,\theta}}e^{T_L/2}
 \le C_A/\delta_L,
 \qquad 0<|\theta|\le A.}
 \tag{PF34}
\]
Increase C_A so that C_A/delta_L>=e. Splitting the exponential tail
at twice its logarithmic budget now gives, for every fixed j>=1,
\[
 \boxed{
 E_{\pi^{\rm def}_{L,\theta}}T_L^j
 \le C_{A,j}[1+\log(C_A/\delta_L)]^j,
 \qquad 0<|\theta|\le A.}
 \tag{PF35}
\]
There is no log(1/|theta|) loss. This is a localization estimate for
the true magnetic covariance deficit, distinct from RF's zero-field
four-mark measure. On delta_L>=delta_0>0 every fixed radial moment
is bounded uniformly over the full punctured magnetic interval.
Combining PF32, PF35 and S_L(theta)<=delta_L theta^2/2 gives
\[
 \boxed{
 |\partial_hE_L(\theta)|
 \le C_A\theta^4\delta_L
          [1+\log(C_A/\delta_L)],\qquad |\theta|\le A.}
 \tag{PF36}
\]
At theta=0 this means the zero identity; the probability PF31 is
only defined for theta nonzero. The positive-field comparison is not
differentiated further: GHS gives no monotonicity of the tensor
-kappa_3 itself under increasing fields, and no higher physical-jet
version of PF34--PF36 is asserted here.

For a further direct cross-scale statement, let c>0 be a fixed bare
magnetic coefficient, and let L_2>=L_1. Set theta_i=c Gamma_(L_i).
Integrating PF33 along that compensated path gives
\[
 E_{L_2}(c\Gamma_{L_2})\ge E_{L_1}(c\Gamma_{L_1}).
 \tag{PF37}
\]
This follows also from the following coordinate identity for a general
nonnegative summable field b:
\[
 \partial_{b_x}
 \left\{\tfrac12 bGb-D(\mu_b\Vert\mu_0)\right\}
   =\sum_y\{G(x-y)-\operatorname{Cov}_{\mu_b}
                         (\sigma_x,\sigma_y)\}b_y\ge0.
 \tag{PF38}
\]
Summable positive interpolation justifies the infinite-field statement.
PF37 is new control of a specified two-parameter source experiment;
its strength grows with Gamma_L, so it does not settle the fixed
theta field limit.

## 6. A useful diagnostic curve, and the remaining signed response

At each fixed L, E_L(theta) strictly increases for theta>0, starts
at zero, and tends to infinity. For the last assertion,
D(mu_(L,theta)||mu_0)<=theta||X_L||_infinity while
theta^2v_L/2 is quadratic. Thus for every e>0 there is a unique
theta_L(e)>0 satisfying E_L(theta_L(e))=e.
Implicit differentiation in PF32 gives
\[
 \boxed{
 \partial_{\log L}\log\theta_L(e)
   =k_L-m^{\rm def}_{L,\theta_L(e)},\qquad
 \partial_{\log L}\log\{\theta_L(e)/\Gamma_L\}
   =-m^{\rm def}_{L,\theta_L(e)}\le0.}
 \tag{PF39}
\]
This is a diagnostic reparametrization of genuine source experiments;
the original problem's field normalization is still Gamma_L in the
intermediate work and a fixed pure power in the final target.
No theta_L is substituted into that target.

On a family delta_L>=delta_0>0, the finite-strength inequalities can
place theta_L(e) inside a fixed compact positive interval, provided
the upper magnetic endpoint A is chosen with
(c_A/4)delta_0 A^4>=e. Such an A exists because this particular lower
bound grows quadratically at large A. The upper bound E<=delta theta^4/8
and PF2 give a positive lower endpoint. Equations PF35 and PF39 then
control the derivative uniformly, but not its integral over the
infinite logarithmic scale axis.

The remaining native response for fixed theta is exactly
\[
 m^{\rm def}_{L,\theta}-k_L.
 \tag{PF40}
\]
Its first term is a radial average in a positive covariance-deficit
measure; its second is the original reference-normalizer response.
Positivity of the measure gives no ordering between them. The
ordinary signed physical derivative in SS25 and SS26 has therefore
not become a proved Lyapunov derivative. A bound making PF32
integrable, or a useful signed cancellation linked to the two-point
normalizer, is still missing.

## 7. Source boundaries and failure record

The scalar product and the kernel differentiation in PF9 are elementary
consequences of the classical Lee--Yang representation. They are not
claimed as a new general Lee--Yang theorem. New work here is their
finite-strength original-state bulk use, the annealed fourth-order
cell-pressure transfer, and the compensated physical covariance-deficit
geometry. The conclusions have no newly proved decay purely from
three-dimensional criticality.

The following tempting shortcuts were excluded.

- A positive four-point defect does not make the unweighted P or Q
  independent. PF21 and PF25 use their complete magnetic joint law.
- The old pathwise O(epsilon |theta|^3) pressure estimate cannot simply
  be differentiated to claim O(epsilon theta^2) for the Fisher error.
  PF18--PF20 and spin flip are needed.
- The true tilted conditional variance is K_r''(theta), not Q.
  The true magnetic grid law is pi_theta, not nu_hat_theta. Both errors
  appear explicitly in the proof.
- The nonnegative entries of H do not imply positive semidefiniteness.
  Only its nonnegative weighted pair measure is used.
- Bounding the radial numerator only by G would give C/S(theta),
  which leaves a spurious logarithmic loss as theta->0. Root's GHS
  enlargement step in PF34 retains a factor theta^2 before division.
- Compensated source monotonicity changes theta with L. It does not
  orient the fixed-theta physical drift or produce full-sequence
  covariance convergence.
- No generic heat-bath time, Gaussian observation-noise strength, or
  bond temperature is identified with the physical or magnetic
  parameters in this note.

At fixed remote main b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9 the
following two unit-3.3.5 manuscripts were read completely, only to
check method and parameter overlap:

| Read-only peer file | Git blob | Scope used here |
| --- | --- | --- |
| work/finite-strength-deletion-energy.md | 8f3f6ab6b46b35a64af11e5e6fbd081345caed0f | Actual Gaussian observation channel, current-deletion likelihood, and a cubic upper bound. No theorem is adopted for the magnetic source experiment. |
| work/uniform-cubic-posterior.md | 29600010dd0c2aa71d48c72d6f1f78b8e368fbbe | A cubic estimator for the source-adapted Gaussian channel, requiring its rate/resolvent conditions. It is not the fixed-grid conditional Gaussianization or its magnetic tilt used in PF6. |

The peer proofs are not independent reviews of this note. Their prior
current and infinite-channel source chain was not re-audited because
none of its conclusions is an additional premise here.

Direct proof inputs were read with the following scope:

- RF, work/retained-joint-flow-batch-04.md, and GD,
  work/gaussian-defect-transfer-batch-04.md: both complete texts at
  published research commit 6593409cab32758207d079c56554d33813c84e42.
  Used original reference, positive four-point defect, tile budgets,
  and scalar positive-source product. The old Osgood result is not
  presented as new.
- SS, work/scale-source-response-batch-04.md: complete text at that
  commit; used the exact full-experiment physical entropy derivative.
- SR, work/source-response-batch-03.md: Sections 1--3, through SR12;
  the all-real conditional derivative and true/comparison grid laws
  were read directly. CQ, work/conditional-covariance-batch-03.md:
  Sections 1--4 through the explanatory examples, to check overlap
  with the previous near-boundary result.
- Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), model (1.1), Corollary 1.3
  and its field/boundary conditions, directly read at the primary
  arXiv HTML. Only the finite-graph covariance bound is adopted,
  followed by the explicit fixed-source passage in Section 5.
- Newman, *Inequalities for Ising Models and Field Theories which
  Obey the Lee--Yang Theorem*, Commun. Math. Phys. 41 (1975), 1--9,
  primary paper from its [university-hosted PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf). Proposition 2 and
  Section 2 were read in the extracted text. Its scalar product and
  Gaussian-factor qualification are credited. No positive-field
  tensor sign is inferred from this scalar source.
- Lebowitz, *GHS and other Inequalities*, Commun. Math. Phys. 35
  (1974), 87--92, [author's Rutgers archive](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf):
  the complete six-page extracted text was read. Some displayed
  formulas are missing in that PDF's extraction. The precise finite
  graph, inhomogeneous nonnegative-field, and repeated-vertex GHS
  statement was therefore cross-checked directly in Camia--Garban--Newman,
  [arXiv:1205.6610v5, Theorem 3.6](https://arxiv.org/html/1205.6610v5#S3.SS1),
  whose displayed three-cumulant inequality is fully readable.
  Only that classical finite-graph inequality is used; no two-dimensional
  scaling theorem is adopted. Screenshot calls returned text placeholders,
  so no successful visual page inspection is claimed. The old Rutgers
  publications path returned 404; the publications-archived path worked.

A targeted [finite exact checker](../check/check_physical_source_drift.py)
and [saved result](../check/physical-source-drift-result.json) accompany
this note: **480 exact Fraction assertions passed**, with no floating
checks. They check the new pressure-jet and retained-score identities
and the positive pair-measure physical coefficients. They do not simulate the
critical state, fit an exponent, or prove an asymptotic by enumeration.
No old checker was rerun. Only this unit's new files were written, and
this branch does not stage, commit or push.
