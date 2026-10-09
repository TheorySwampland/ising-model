# Magnetic response, complete root density, and finite-scale defect

Unit **Ising 3.3.8**. Batch 07. Date: 2026-10-09 UTC.
Proof author: **magnetic07**. **Root independently proposed the complete
pressure-weighted root compactification and contributes the thermodynamic
Gaussian transform and its inverse.** The two root-measure candidates
met during independent exploration; this is one joint manuscript, not
two independent confirmations. A full nonauthor review will be required.

**Status.** The complete proof is prepared for a nonauthor review. It
uses the original critical nearest-neighbor free state and keeps the
already fixed reference normalizer. It proves stronger finite-scale
non-Gaussian bounds, a complete bulk Lee--Yang measure limit, and a
quantitative transfer from a proved joint pressure window to genuine
magnetization. It does not establish a non-Gaussian limit, a fixed pure
power or amplitude, full-sequence critical field laws, or conformal
covariance. No universal novelty claim is made for the scalar inequalities.

## 1. Original source and adopted antecedent

The repository AGENTS.md and the unit ENTRY.md, input/problem.md and
input/README.md were read completely. AGENTS2.md was not read. Only this
unit's assigned new files are written.

Let mu_0 be the prescribed infinite-volume critical free zero-field
Ising state on Z^3, with dimensionless edge coupling beta_c. For a
nonzero nonnegative summable sequence a, write
\[
 Y=\sum_xa_x\sigma_x,\qquad B=\sum_xa_x,\qquad
 V=E_0Y^2>0,\qquad D=-\kappa_4(Y)>0,
 \qquad p_Y(u)=\log E_0e^{uY}.
 \tag{MR1}
\]
The deterministic bound is |Y|<=B. Odd cumulants vanish by spin reversal.
At a fixed source the scalar Lee--Yang product already justified in
PL13, including finite free volume followed by the l1 source passage, is
\[
 E_0e^{zY}=\prod_j(1+\lambda_jz^2),\qquad
 \lambda_j>0,\quad
 2\sum_j\lambda_j=V,\quad12\sum_j\lambda_j^2=D.
 \tag{MR2}
\]
There is no Gaussian exponential at this fixed bounded source. No such
statement is being assumed at a critical scaling limit. The source
has at least one positive lambda, and its largest lambda is attained:
a summable nonempty positive family has only finitely many terms above
half its positive supremum.

The Gaussian family is
\[
 g_{Q,c}(x)=e^{-(x-c)^TQ^{-1}(x-c)},\quad
 Y_{Q,c}=\sum_xg_{Q,c}(x)\sigma_x,\quad
 \mathcal V(Q)=\sqrt{\det Q},\quad
 \ell(Q)=\sqrt{\lambda_{\min}(Q)}.
 \tag{MR3}
\]
Here Q is any real symmetric positive definite matrix; its eigenspaces
need not agree with the lattice axes. The center c is a physical lattice
coordinate. Set p_{Q,c}(u)=p_{Y_{Q,c}}(u), and
\[
 F_Q(u)=\mathcal V(Q)^{-1}\int_{[0,1]^3}p_{Q,c}(u)\,dc.
 \tag{MR4}
\]
The already proved PL results used below are the exact Loewner order
of F_Q and its squeeze
\[
 F_{r^2I}(u)\le F_Q(u)\le P(u),\qquad
 \ell(Q)\ge r,\qquad F_{r^2I}(u)\longrightarrow P(u),
 \tag{MR5}
\]
at every fixed u>0. The limit and its field convention are
\[
 P(u)=\int_{\mathbb R^3}\phi(ue^{-|y|^2})\,dy,
 \qquad \phi(u)=\int_0^u M(v)\,dv.
 \tag{MR6}
\]
M is the free-volume uniform-field magnetization, not an l1 tilt.
FW9--FW10 prove that M is nondecreasing, concave, M(0)=0, and
tanh u<=M(u)<=1. In particular M is continuous at every u>0;
no continuity assertion at zero is needed here. Also
\[
 \tfrac12uM(u)\le\phi(u)\le uM(u),\qquad
 s^2\phi(u)\le\phi(su)\le s\phi(u)\quad(0\le s\le1),
 \tag{MR7}
\]
\[
 a_0\phi(u)\le P(u)\le b_0\phi(u)\le b_0u,
 \qquad a_0=(\pi/2)^{3/2},\quad b_0=\pi^{3/2}.
 \tag{MR8}
\]
Every actual source magnetization on the original graph with
0<=h_x<=u is at most M(u), by the finite graph comparison and free-state
passage in FW. This pointwise upper envelope is the only uniform-field
comparison used below.

The complete PL06, MD06 and FW06 manuscripts and their complete
nonauthor reviews were read before the derivation. Their source and
state conventions are retained. No positive-field Loewner inequality
for a covariance deficit, and no result from the stopped matrix scan,
is a premise of this note.

## 2. A bounded-source defect bound and a real magnetic inequality

### Theorem MR1: fourth defect from support and variance

For every source MR1--MR2,
\[
 \boxed{D\ge\frac32\frac{V^3}{B^2}.}
 \tag{MR9}
\]
For the height alpha_1 of its first positive imaginary zero,
\[
 \boxed{\sqrt{2/V}\le\alpha_1\le2B/V.}
 \tag{MR10}
\]
More generally, for every integer m>=2,
\[
 (-1)^{m-1}\kappa_{2m}(Y)
 \ge\frac{(2m)!}{m\,2^{2m-1}}
             \frac{V^{2m-1}}{B^{2m-2}}.
 \tag{MR11}
\]

**Proof.** At u>0 differentiation of the paired product is justified
by summability of lambda and gives
\[
 p_Y'(u)=2u\sum_j\frac{\lambda_j}{1+u^2\lambda_j}.
\]
Cauchy--Schwarz for the positive series, first on finite partial sums
and then by monotone passage, yields
\[
 \sum_j\frac{\lambda_j}{1+u^2\lambda_j}
 \ge\frac{(\sum_j\lambda_j)^2}
           {\sum_j\lambda_j+u^2\sum_j\lambda_j^2}.
\]
Consequently
\[
 \boxed{p_Y'(u)\ge
       \frac{uV}{1+u^2D/(6V)}.}
 \tag{MR12}
\]
The actual tilted mean p_Y'(u)=E_uY is at most B. Taking u=2B/V
in MR12 gives 2/[1+2B^2D/(3V^3)]<=1, which proves MR9.
No assumption on how close the bound is to the support endpoint is made.

Since lambda_max<=V/2 and
D<=12 lambda_max sum lambda=6V lambda_max, MR9 gives
lambda_max>=V^2/(4B^2). Taking reciprocal square roots proves MR10.

Let S_m=sum lambda_j^m. Log convexity of positive power sums gives
S_m>=S_2^{m-1}/S_1^{m-2} for m>=2. For example, under probability
weights lambda_j/S_1 this is Jensen applied to x^(m-1).
MR9 implies S_2>=V^3/(8B^2), while S_1=V/2. Expanding log MR2 near
zero gives (-1)^{m-1}kappa_{2m}=(2m)! S_m/m. Substitution gives MR11.
All these are fixed-source statements. The cumulant expansion is used
only within its positive first-zero radius. \(\square\)

For the normalized fixed reference X_L^psi=M_L(psi)/Gamma_L, one has
V=1 and B=B_L^psi/Gamma_L, where B_L^psi=sum psi(x/L).
For the Gaussian X_{L,c}=Y_{L,c}/Gamma_L, keep
v_{L,c}=Var X_{L,c} rather than resetting it to one. The already proved
original comparisons, uniformly for real L>=2 and centers modulo Z^3,
are
\[
 \Gamma_L^2\asymp L^3\chi_{\lfloor L\rfloor},\qquad
 v_{L,c}\asymp1,\qquad
 B_{L,c}:=\sum_xg_{L,c}(x)\asymp L^3,
 \quad B_L^\psi\asymp L^3.
 \tag{MR13}
\]
Thus both the Gaussian and fixed-reference fourth defects satisfy
\[
 \boxed{-\kappa_4(X_{L,c})\ge
 c\frac{\Gamma_L^2}{L^6}\ge
 c\frac{\chi_{\lfloor L\rfloor}}{L^3}
 \ge cL^{-5/3}.}
 \tag{MR14}
\]
The same bound holds with X_{L,c} replaced by X_L^psi. In the last step
only the previously audited chi_n>=c n^(4/3) is used. Constants may
depend on the fixed reference. This improves the old L^(-12) floor used
to divide center remainders, but the new lower bound still tends to zero.
It is not a macroscopic non-Gaussian lower bound. Likewise the normalized
first-zero upper bound is C sqrt(L^3/chi_floorL)<=C L^(5/6), while
MR11 gives order-m lower bounds proportional to
(chi_floorL/L^3)^(m-1). None is a bounded-height zero certificate.

### Theorem MR2: retain the original magnetic envelope

If also 0<=a_x<=1, then for every u>0,
\[
 M(u)\ge\frac{uV/B}{1+u^2D/(6V)},
 \qquad
 \boxed{D\ge\frac{6V}{u^2}
       \left[\frac{uV}{B M(u)}-1\right]_+.}
 \tag{MR15}
\]
Indeed the actual source law has field h_x=u a_x<=u, so
p_Y'(u)=sum a_x m_{ua}(x)<=B M(u). Combine this with MR12.
The positive part is valid because D>=0. This gives a defect-sensitive
rational strengthening of FW24's exponential response lower bound.
In particular, for a normalized Gaussian at u=theta/Gamma_L,
\[
 \frac{M(\theta/\Gamma_L)}{\theta/\Gamma_L}
 \ge\frac{V_{L,c}/B_{L,c}}
            {1+\theta^2\delta_{L,c}/(6v_{L,c})},
 \quad \delta_{L,c}=-\kappa_4(X_{L,c}).
 \tag{MR16}
\]
The bound holds at every positive theta. Small delta permits a much
larger range of theta before the displayed denominator loses information.
It does not supply a uniform bound for M itself in that range.

A precise conditional consequence illustrates the remaining input.
Suppose that for some A,u_0>0 and 1<r<2 the original uniform-field law
obeys
\[
 M(u)\le A u^{r-1}\quad(0<u\le u_0).
 \tag{MR17}
\]
If u_*=(2AB/(rV))^(1/(2-r))<=u_0, MR15 evaluated at u_* gives
\[
 D\ge\frac{6V(2-r)}r
            \left(\frac{rV}{2AB}\right)^{2/(2-r)}.
 \tag{MR18}
\]
For the Gaussian MR13, V/B tends to infinity, so the u_* restriction
is eventually met. After dividing by Gamma_L^4 this yields
\[
 \delta_{L,c}\ge
 c_{A,r,\psi}\frac{\chi_{\lfloor L\rfloor}^{r/(2-r)}}{L^3}.
 \tag{MR19}
\]
Therefore MR17 together with the additional matching lower estimate
chi_floorL>=c L^(3(2-r)/r), equivalently Gamma_L>=c L^(3/r) up to MR13's
comparison constants, would force an original-source fourth-defect floor.
PL38 provides the companion upper growth implication under a pressure
upper bound of exponent r. The original-model estimates MR17 and that
matching variance lower bound have not been proved here. No value for r,
magnetic exponent, or hyperscaling identity has been imported.

## 3. Remove the center average without a shape-ratio assumption

### Lemma MR3: lattice Gaussian derivative bound

There is a numerical C such that for every SPD Q with ell(Q)>=1,
\[
 \sup_{c\in\mathbb R^3}\sum_xg_{Q,c}(x)\le C\mathcal V(Q),
 \qquad
 \sup_c\sum_x|\nabla_c g_{Q,c}(x)|
       \le C\mathcal V(Q)/\ell(Q).
 \tag{MR20}
\]
The constants allow arbitrary rotations and unbounded aspect ratios.

**Proof.** Let T=Q^(-1/2), z_x=T(x-c), and let C_x be the unit cube
centered at x. For y in C_x, |T(y-c)-z_x|<=sqrt(3)/2=:a since
the operator norm of T is at most one. Writing z=T(y-c), one has
|z_x|^2>=|z|^2/2-a^2 and 1+|z_x|<=1+a+|z|. Hence
\[
 (1+|z_x|)e^{-|z_x|^2}
 \le e^{a^2}(1+a+|z|)e^{-|z|^2/2}.
\]
Integrate over the unit cube C_x and sum. The resulting integral over
all R^3, with the change of variables z=T(y-c), is C det(T)^(-1)=C V(Q).
This proves the first bound and also bounds sum |z_x| exp(-|z_x|^2).
Finally |nabla_c g|=2|T z_x| exp(-|z_x|^2)
<=2 ell(Q)^(-1)|z_x| exp(-|z_x|^2), proving the second bound.
No Poisson remainder, fixed eigendirection, or axis-aligned ellipsoid
was assumed. \(\square\)

Write F_{Q,c}(u)=p_{Q,c}(u)/V(Q). Source differentiation and the actual
magnetization bound give
\[
 |\nabla_cF_{Q,c}(u)|\le C uM(u)/\ell(Q).
\]
Both pressure and root multisets are period-one in c by lattice
translation invariance. Comparing c modulo the lattice to the center
cell average yields
\[
 \boxed{|F_{Q,c}(u)-F_Q(u)|\le C uM(u)/\ell(Q)
                         \le C P(u)/\ell(Q).}
 \tag{MR21}
\]
The second bound uses MR7--MR8 and is uniform for all u>0. In particular
\[
 \sup_c|F_{Q,c}(u)-P(u)|
 \le P(u)-F_{\ell(Q)^2I}(u)+C uM(u)/\ell(Q).
 \tag{MR22}
\]
For every fixed u>0, the right side tends to zero as ell(Q) tends to
infinity. This proves a full-sequence, uniform-center thermodynamic
pressure limit for every growing ellipsoid, without a shape-ratio bound.
The fixed-u statement does not itself permit arbitrary moving u(Q).

## 4. Complete Lee--Yang root density and quantitative endpoint tails

Define locally finite measures on (0,infinity) by
\[
 \nu_{Q,c}=\mathcal V(Q)^{-1}\sum_j\delta_{\lambda_j(Q,c)},
 \qquad \bar\nu_Q=\int_{[0,1]^3}\nu_{Q,c}\,dc.
 \tag{MR23}
\]
The measure counts inverse squared positive zero heights, with
multiplicity. It is not a probability measure; infinitely many small
lambda values are allowed. Define x(lambda)=lambda/(1+lambda) and
the finite measures on [0,1]
\[
 \mu_{Q,c}=x_\#\left[\frac{\lambda}{1+\lambda}\nu_{Q,c}\right],
 \qquad
 \rho_{Q,c}=x_\#\left[\log(1+\lambda)\nu_{Q,c}\right].
 \tag{MR24}
\]
The bar denotes deterministic center averaging when used on these
measures. The compactification is an analysis device and does not
renormalize the random field.

These center averages are well-defined measure kernels. For fixed Q,
the Gaussian coefficient sequence is continuous in c in ell^1; the
bounded-source exponential and its first u derivative therefore show
that f'_{Q,c}(t), with f_{Q,c}(t)=F_{Q,c}(sqrt(t)), is continuous in c
for each t>0. The resolvents in MR29 and their total mass f'_{Q,c}(1)
determine mu_{Q,c} uniquely by the compact moment argument in MR30;
local boundedness of that mass and subsequence compactness thus make
c -> mu_{Q,c} weakly continuous. Restriction to 0<x<1 and nonnegative
Borel reweighting by 1/x or -log(1-x)/x then make nu_{Q,c} and rho_{Q,c}
measurable kernels, so nonnegative Tonelli defines all the averages.
No labeling, measurable selection, or differentiation of individual
zeros is required.

### Proposition MR4: endpoint bounds paid by actual pressure

For every R,epsilon>0 and every Q>0,
\[
 \boxed{\bar\nu_Q([R,\infty))
       \le\frac{P(R^{-1/2})}{\log2},\qquad
 \int_{(0,\epsilon]}\lambda\,\bar\nu_Q(d\lambda)
       \le\frac{\epsilon P(\epsilon^{-1/2})}{\log2}.}
 \tag{MR25}
\]
For a single center and ell(Q)>=1, both right sides acquire at most
the common multiplier 1+C/ell(Q).

**Proof.** On lambda>=R, log(1+lambda/R)>=log2, and
F_Q(R^(-1/2)) is precisely its integral against bar nu. On
0<=lambda<=epsilon, concavity of log on [0,1] gives
log(1+lambda/epsilon)>=(log2)lambda/epsilon. Apply MR5 in both cases.
For a single center use F_{Q,c}(u)<=(1+C/ell)P(u) from MR21.
All interchanges are of nonnegative summands. \(\square\)

In particular MR8 gives universal C such that
\[
 \bar\mu_Q(x\le\epsilon/(1+\epsilon))\le C\sqrt\epsilon,
 \qquad
 \bar\mu_Q(x\ge R/(1+R))\le C/\sqrt R.
 \tag{MR26}
\]
The same is true uniformly for single centers with ell>=1. For the
pressure weight, log(1+lambda)<=lambda at small lambda gives the
same low-end bound. At the other end, integration of the counting
tail N_Q(s)=bar nu_Q([s,infinity)) gives
\[
 \int_{[R,\infty)}\log(1+\lambda)\,\bar\nu_Q(d\lambda)
 \le \log(1+R)N_Q(R)+\int_R^\infty\frac{N_Q(s)}{1+s}\,ds
 \le C\frac{1+\log(1+R)}{\sqrt R}\quad(R\ge1).
 \tag{MR27}
\]
Atom conventions only make the first displayed inequality weaker.
Thus neither compact endpoint can carry mass in a limiting mu or rho.
These are uniform finite-Q bounds, not an unproved zero-tail assumption.

### Theorem MR5: a complete deterministic root-density limit

There is a unique locally finite measure nu_g on (0,infinity) such that
\[
 P(u)=\int_{(0,\infty)}\log(1+u^2\lambda)\,\nu_g(d\lambda).
 \tag{MR28}
\]
As ell(Q) tends to infinity along any real matrix sequence,
nu_{Q,c} converges vaguely to nu_g, uniformly over c modulo Z^3.
Moreover both finite measures in MR24 converge weakly on the compact
interval [0,1] to the corresponding weights of nu_g, with convergence
of their total masses. The two limiting measures have no endpoint atoms.
The same conclusions hold for the center averages.
Uniformity here means the supremum in c for each fixed continuous test
function (with compact support in the open interval for vague convergence).
It does not mean convergence in total variation.

**Proof.** Put f_{Q,c}(t)=F_{Q,c}(sqrt(t)) and f(t)=P(sqrt(t)).
At each finite Q the product gives a differentiable concave function,
and
\[
 f_{Q,c}'(t)=\int_{[0,1]}\frac{\mu_{Q,c}(dx)}{1+(t-1)x}.
 \tag{MR29}
\]
MR6, continuity of M on the positive axis and dominated convergence
show that P is differentiable for u>0, with
P'(u)=int exp(-|y|^2)M(u exp(-|y|^2))dy. Thus f is differentiable
on (0,infinity). MR22 gives convergence of f_{Q,c} at every positive
t, uniformly in c. The standard concavity squeeze
\[
 \frac{f_{Q,c}(t+h)-f_{Q,c}(t)}h
 \le f_{Q,c}'(t)
 \le\frac{f_{Q,c}(t)-f_{Q,c}(t-h)}h
\]
for 0<h<t proves f_{Q,c}'(t)->f'(t), again uniformly in c:
first take Q to infinity at a fixed h and then h to zero.

The masses of mu_{Q,c} equal f_{Q,c}'(1) and are bounded, so finite
measures on the compact interval admit weakly convergent subsequences.
Every subsequential measure mu satisfies
\[
 f'(t)=\int\frac{\mu(dx)}{1+(t-1)x}\qquad(t>0).
 \tag{MR30}
\]
The kernels are bounded continuous functions of x. This representation
determines mu uniquely: for |t-1|<1 expand the denominator as a uniformly
convergent geometric series, so equal transforms give equal moments
int x^n dmu for every n>=0. Polynomials are uniformly dense in C[0,1],
and hence the finite measures coincide. A sequence contradiction, with
arbitrary chosen centers, proves the stated full-sequence uniformity.

MR26 excludes atoms at x=0 and x=1. Define nu_g by pulling back
x^(-1)mu on the open interval. It is locally finite. The function f
is continuous at zero with f(0)=0, since P(u)<=b_0u. Integrate MR30
from epsilon to t and then send epsilon to zero. Nonnegative Tonelli
and the vanishing endpoint value give
\[
 f(t)=\int_{(0,1)}\frac1x
       \log\left(1+\frac{tx}{1-x}\right)\mu(dx),
\]
which is MR28. In particular the log weight is integrable. This also
shows that no quadratic Gaussian drift or zero-height constant escape
is hidden outside the displayed nu_g. Such a drift would be the x=0
mass in MR30; an x=1 mass would give a 1/t derivative, incompatible
with the endpoint already excluded.

On every compact subinterval of (0,1), division by x and multiplication
by log(1+lambda) are continuous bounded operations. Vague convergence
of nu and interior weak convergence of rho follow. MR26--MR27 make
both endpoint tails uniformly small, upgrading rho to compact weak
convergence including total masses. Its limiting mass is P(1), also
the limit of F_{Q,c}(1). The same argument applies to deterministic
center averages. Finally, any other nu with MR28 has the same derivative
transform and hence the same compact finite measure, proving uniqueness.
Differentiation under an alternative representation is justified by
lambda/(1+lambda t)<=C_t log(1+lambda), the integrable t=1 weight.
\(\square\)

This result selects the entire bare-source root density, rather than
only a countable collection of fractional sums. It remains a volume
density statement. At criticality its first lambda moment diverges,
and this convergence topology deliberately does not assert convergence
of that moment or of the Gamma-normalized root family.

## 5. Quantitative transfer to actual magnetization

The FW joint pressure theorem, with every spatial cut and source error
already paid, says that for real L>=2, integers 1<=b<=L and fixed
sufficiently large cutoff R,
\[
 \frac{|L^{-3}p_{L,c}(u)-P(u)|}{\phi(u)}
 \le C_R\{\beta_c\chi_{\rm eff}(u)/b+b/L\}
       +C e^{-R^2/16},\qquad
 \chi_{\rm eff}(u)=M(u)/u.
 \tag{MR31}
\]
The letter b is a block length and is distinct from the exponent r
used in MR17. Center uniformity means c modulo Z^3.

Let
\[
 \varepsilon_R(L,u,b)
   =C_R\{\beta_c\chi_{\rm eff}(u)/b+b/L\}
       +C e^{-R^2/16},
 \tag{MR32}
\]
where the numerical constants may be enlarged below, independently of
u,L,b. Applying MR31 at v=u sqrt(t), 1/2<=t<=3/2, gives
\[
 \left|\frac{L^{-3}p_{L,c}(u\sqrt t)}{P(u)}
             -\frac{P(u\sqrt t)}{P(u)}\right|
       \le\varepsilon_R(L,u,b).
 \tag{MR33}
\]
To verify this uniformity, use M(a u)<=max(1,a)M(u), which follows
from monotonicity and concavity, and use P(u)>=a_0 uM(u)/2.
Each original FW cost at v, divided by P(u), is bounded by a fixed
multiple of the corresponding cost in MR32. No unknown small-field
asymptotic is inserted.

### Theorem MR6: a quantitative magnetic derivative bound

Whenever epsilon_R<=1/4,
\[
 \boxed{\left|
 \frac{u\,\partial_u p_{L,c}(u)}{L^3P(u)}
       -\frac{uP'(u)}{P(u)}\right|
       \le8\sqrt{\varepsilon_R(L,u,b)}.}
 \tag{MR34}
\]
In particular, for every function u(L)>0 satisfying
chi_eff(u(L))/L->0,
\[
 \frac{\partial_u p_{L,c}(u(L))}{L^3P'(u(L))}
       \longrightarrow1
 \tag{MR35}
\]
along all real L, uniformly over c. The same assertions hold after
the center average. The derivative is the actual magnetization response
sum_x g_{L,c}(x)m_{u g_{L,c}}(x).

**Proof.** Let A(t) and H(t) denote the first and second normalized
terms in MR33. Both are differentiable concave functions in t. For H,
MR30 gives H''<=0 and -H''(t)<=H'(t)/t. Also H(0)=0 implies
H'(t)<=H(t)/t. From MR7, H(t)<=sqrt(t) for 0<t<=1 and H(t)<=t for
t>=1. Thus |H''(t)|<=4 on [1/2,3/2]. This bound follows from the
positive resolvent representation even if it is first interpreted
through finite positive t differences; that representation makes H
smooth on the positive axis by bounded kernel differentiation.

For 0<d<=1/2, concavity sandwiches A'(1) between its forward and
backward d-secants. MR33 changes either secant by at most 2 epsilon_R/d.
The corresponding H secant differs from H'(1) by at most 2d.
Taking d=sqrt(epsilon_R) gives |A'(1)-H'(1)|<=4 sqrt(epsilon_R).
The chain rule multiplies this difference by two to give MR34.

Finally MR7 and its differentiated pressure formula imply
P(u)<=uP'(u)<=2P(u). Therefore the relative derivative error is at
most the left side of MR34. For chi_eff/L->0 choose the same integer
block b(L)=ceil sqrt(L max(1,chi_eff)) as in FW. At a fixed R its
non-tail contribution tends to zero, and then R can tend to infinity.
This proves MR35 without assuming continuity or monotonicity of u(L).
\(\square\)

MR34 controls a genuine magnetic observable. It does not give a relative
error for the point susceptibility p'' unless its limiting comparison
is bounded below on the required scale. Concavity alone would not
justify that extra denominator. The previously proved FW25--FW26, and
also the stronger MR16, exclude the sufficient window in MR35 at
u=theta/Gamma_L for bounded positive theta.

## 6. Conditional small-field spectral shape

This section gives a conditional theorem, with an original-model lattice
passage supplied by MR31--MR35. Assume, only here, that phi has positive
regular variation at zero with index 1<r<2:
\[
 \phi(a u)/\phi(u)\longrightarrow a^r
       \quad(u\downarrow0),\qquad a>0.
 \tag{MR36}
\]
No fixed amplitude is included in this hypothesis; a slowly varying
factor is permitted.

For each fixed y, MR36 applies to a=exp(-|y|^2), while MR7 bounds
phi(u exp(-|y|^2))/phi(u) by exp(-|y|^2). Dominated convergence gives
\[
 P(u)/\phi(u)\longrightarrow(\pi/r)^{3/2},\qquad
 P(a u)/P(u)\longrightarrow a^r.
 \tag{MR37}
\]
The usual monotone-derivative conclusion is elementary here: secant
bounds for the convex phi at u and a u, followed by a->1, yield
uM(u)/phi(u)->r. The same holds for uP'(u)/P(u), either from the
integral formula or convex secants. Thus MR35's window is equivalently
phi(u(L))/(u(L)^2 L)->0 under MR36.

For a single center define a probability measure on [0,1] by
\[
 \Pi_{L,u,c}=
 \frac{2}{u\,\partial_u p_{L,c}(u)}
 \sum_j\frac{u^2\lambda_j(L,c)}{1+u^2\lambda_j(L,c)}
 \delta_{\,u^2\lambda_j(L,c)/(1+u^2\lambda_j(L,c))}.
 \tag{MR38}
\]
Its denominator is positive, and differentiating the product verifies
that its total mass is one. The weight is the contribution to the
integrated response p'(u)/u, not the contribution to p''(u).
Indeed p'(u)/u=int_0^1 Var_{tu}(Y)dt by the fundamental theorem and
spin reversal. Individual second derivatives of logarithmic root
factors need not be positive.

If L->infinity, u(L)->0 and chi_eff(u(L))/L->0, then uniformly in c,
\[
 \boxed{\Pi_{L,u(L),c}\ \Longrightarrow\
 \frac{\sin(\pi q)}{\pi}
       x^{-q}(1-x)^{q-1}\,dx,
       \qquad q=r/2\in(1/2,1).}
 \tag{MR39}
\]
Thus the conditional limit is the Beta(1-q,q) law. Center averaging
the numerator and denominator gives the same conclusion.

**Proof.** Under MR36 the actual joint pressure theorem applies at
every fixed multiple u sqrt(t) and gives
L^(-3)p_{L,c}(u sqrt(t))/P(u)->t^q for each t>0.
The effective-susceptibility window is stable under fixed multiples,
already from the chord bounds for M. Differentiable concavity transfers
this convergence to derivatives exactly as in Theorem MR5. The finite measures
with weights u^2 lambda/(1+u^2 lambda), divided by L^3P(u), therefore
have limiting resolvent q t^(q-1) and total mass q. Compactness and
the Hausdorff determination in MR30 select a unique limit.

Its explicit form follows from the beta integral:
\[
 \frac{\sin(\pi q)}\pi
 \int_0^1\frac{x^{-q}(1-x)^{q-1}}{1+(t-1)x}\,dx
       =t^{q-1}.
\]
For instance put y=x/(1-x); the integral becomes
int_0^infinity y^(-q)/(1+t y)dy, which is
t^(q-1) pi/sin(pi q). Its parameters 1-q and q are positive.
After division by the convergent positive mass q, this is MR39.
No assertion of MR36 is extracted from the existence of the bulk
measure. \(\square\)

## 7. Escaping variance and the critical scope

The topology in Theorem MR5 controls the pressure and its positive-field
integrated response. It does not control the unbounded first moment
int lambda nu_g(dlambda). That limiting moment does diverge in the
original critical model, but requires a separate argument. In MR15
hold L fixed and send u down to zero. It gives
liminf M(u)/u>=V_{L,c}/B_{L,c}. Sending L to infinity afterwards and
using MR13 and chi_floorL->infinity proves M(u)/u->infinity.
MR7--MR8 then give P(u)/u^2->infinity. In MR28 the integrands
log(1+u^2 lambda)/u^2 increase to lambda as u decreases to zero;
monotone convergence proves int lambda nu_g(dlambda)=infinity.
This does not assert uniform integrability of finite-scale first moments.
The distinction already has an actual
finite-scale estimate. For the centered average, MR25 gives
\[
 \frac{2\int_{(0,R]}\lambda\,\bar\nu_{L^2I}(d\lambda)}
      {L^{-3}\int_{[0,1]^3}V_{L,c}\,dc}
 \le C\frac{R P(R^{-1/2})}{\chi_{\lfloor L\rfloor}}
 \le C\frac{\sqrt R}{\chi_{\lfloor L\rfloor}}.
 \tag{MR40}
\]
The same holds for each center with another constant, using MR21.
Thus every fixed bounded lambda interval carries a vanishing fraction
of the critical variance. More generally this fraction vanishes for
R(L)=o(chi_floorL^2). The divergent variance is carried beyond the
fixed-lambda part on which the bulk root measure is selected.

The critical normalized roots are exactly lambda_j/Gamma_L^2.
Hence a fixed nonzero normalized root is a bare root lambda of order
Gamma_L^2, in a moving tail. Neither Theorem MR5 nor the fixed-field pressure
limit provides uniform control on that tail. MR14 gives only a
polynomially small defect lower bound. MR39 requires the joint
window that FW proved is unavailable at bounded critical normalized
strength. These are concrete limits of the results, and prevent
identifying this complete bulk root-density limit with the original
full-sequence random-field target.

The original full question also still requires a fixed exponent and
constant, all real meshes, all real Schwartz mixed moments, full OS
including clustering, smooth separated kernels and all finite-image
Möbius transformations including SCT. None follows solely from
identifying the single positive-source bulk measure.

## 8. Gaussian transform and recovery of the equation of state

This section incorporates root's complete
[contribution](../msg/root-measure-contribution-batch-07.md), which was
read and its constants and one-sided endpoint conventions recomputed.
It is a coauthor contribution and is not a nonauthor review.

First repeat the proof of Theorem MR5 for finite free cubes B_N,
Y_N=sum_(x in B_N)sigma_x, and
nu_N^th=|B_N|^(-1)sum_j delta_(lambda_N,j). Its potential is the finite
free uniform-field pressure difference per vertex, which converges to
phi(u) by FW9--FW11. The elementary finite bound is p_N(u)/|B_N|<=u,
so the same endpoint bounds MR25--MR27 hold with P(u) replaced by u.
The limiting function phi(sqrt(t)) is differentiable on t>0 because
phi'=M there. Hence the identical concavity squeeze and compact
resolvent determination prove full-sequence convergence to a unique
positive locally finite measure nu_th with
\[
 \phi(u)=\int_{(0,\infty)}\log(1+u^2t)\,\nu_{\rm th}(dt).
 \tag{MR41}
\]
This is a new application to the actual finite free cubes. Uniform
infinite field is not identified with a summable source tilt.

For Borel E contained in (0,infinity) define
\[
 \widetilde\nu_g(E)=\int_{(0,\infty)}\int_{\mathbb R^3}
 1_{\{t e^{-2|y|^2}\in E\}}\,dy\,\nu_{\rm th}(dt).
 \tag{MR42}
\]
Tonelli and MR41 identify its logarithmic potential with P(u).
In particular its integral against log(1+lambda) is P(1)<infinity,
which pays local finiteness before invoking Theorem MR5's uniqueness.
Thus tilde nu_g equals the previously selected nu_g.

For a nonnegative Borel test f, spherical coordinates followed by
s=2r^2 and lambda=t exp(-s) give
\[
 \int_{\mathbb R^3} f(te^{-2|y|^2})\,dy
 =\frac\pi{\sqrt2}\int_0^\infty s^{1/2}f(te^{-s})\,ds
 =\frac\pi{\sqrt2}\int_0^t
      \sqrt{\log(t/\lambda)}f(\lambda)\,\frac{d\lambda}{\lambda}.
\]
Therefore nu_g has the explicit density
\[
 \boxed{\frac{d\nu_g}{d\lambda}(\lambda)
 =\frac\pi{\sqrt2\lambda}\int_{[\lambda,\infty)}
        \sqrt{\log(t/\lambda)}\,\nu_{\rm th}(dt).}
 \tag{MR43}
\]
An atom at t=lambda makes zero contribution at that endpoint. No
density of nu_th is assumed. Its tail bound
nu_th([a,infinity))<=1/(log2 sqrt(a)), from the uniform pressure
bound, makes the logarithmic integral finite for every lambda>0.

Let eta be the pushforward of nu_th by s=log t and put
\[
 H(x)=\frac{\sqrt2}\pi e^x\frac{d\nu_g}{d\lambda}(e^x)
     =\int(s-x)_+^{1/2}\,\eta(ds).
 \tag{MR44}
\]
For x,y>=a, the square-root inequality gives
|H(x)-H(y)|<=eta([a,infinity))sqrt(|x-y|). Thus the Gaussian
root density has a canonical locally Holder-1/2 continuous version,
even if the thermodynamic measure has atoms. This is regularity of
the auxiliary zero density, not of a separated-point Schwinger kernel.

The transform is invertible with explicit one-sided atom conventions.
Set I(x)=int_x^infinity H(y)/sqrt(y-x)dy. The tail bound for eta implies
H(y)<=C exp(-y/2); for example integrate the level sets of the square
root in MR44 against eta([y+s,infinity))<=C exp(-(y+s)/2).
Hence I(x) is finite. Nonnegative Tonelli and
y=x+(s-x)sin^2(theta) give
\[
 I(x)=\frac\pi2\int(s-x)_+\,\eta(ds),\qquad
 \boxed{\nu_{\rm th}((t,\infty))=-\frac2\pi I'_+(\log t),
 \quad\nu_{\rm th}([t,\infty))=-\frac2\pi I'_-(\log t).}
 \tag{MR45}
\]
The tails of eta have finite mass and first logarithmic moment on
each compact lower cutoff. Dominated one-sided difference quotients
therefore justify the derivatives: the right derivative excludes
the atom at s=x; the left derivative includes it. These tails
determine the original nu_th uniquely.

There is also a pressure-only inverse. Put f(x)=phi(exp(x)).
Radial coordinates in MR6 give
P(exp(x))=2 pi int_-infinity^x sqrt(x-y)f(y)dy.
The bound f(y)<=exp(y) pays both following integrals at minus infinity.
The same positive beta integral gives
\[
 \int_{-\infty}^x\frac{P(e^y)}{\sqrt{x-y}}\,dy
       =\pi^2\int_{-\infty}^x(x-z)f(z)\,dz,
 \qquad
 \boxed{\phi(e^x)=\frac1{\pi^2}\frac{d^2}{dx^2}
       \int_{-\infty}^x\frac{P(e^y)}{\sqrt{x-y}}\,dy.}
 \tag{MR46}
\]
Continuity of phi at positive arguments pays the two ordinary
derivatives of the right-hand integral. This exact inverse does not
pay differentiation of an uncontrolled finite-scale error or provide
a small-field stability modulus for the inverse.

As a consistency check, for p>0, with either side allowed to be infinite,
Tonelli directly in MR42 gives
\[
 \int\lambda^{p/2}\nu_g(d\lambda)
       =\left(\frac\pi p\right)^{3/2}
          \int t^{p/2}\nu_{\rm th}(dt).
 \tag{MR47}
\]
For 1<p<2 this reproduces PL's Gaussian factor after the logarithmic
Mellin integral. No new finiteness at a critical Mellin endpoint follows.

The exact normalized root count still is
sum_j 1_{lambda_j^norm in E}=L^3 nu_(L,c)(Gamma_L^2 E), for Borel E
away from zero. The inverse MR45 or MR46 does not control that moving
tail or remove its essential L^3 prefactor. It recovers the full
uniform-field equation of state from the bulk Gaussian pressure.
Selection of the critical Gamma-normalized root law needs a further
estimate at lambda of order Gamma_L^2.

## 9. Source and retained attempt

The manuscript and root's coauthor contribution have not been staged or
committed by this branch. No earlier file or other unit was modified.

The directly read antecedents are the complete PL06, MD06 and FW06
manuscripts and the three complete nonauthor reviews. MR2 uses their
already paid fixed-source Lee--Yang factorization, and MR5--MR8 use
their exact original pressure/magnetization statements. The scalar
root compactification, all support/defect calculations, the
rotation-uniform unit-cube estimate, the derivative error transfer,
and the conditional Beta identification are reconstructed above. The
original-source fourth floor is carried to the actual fixed reference
with the full FW variance comparison; it is not a conditional mean-field
replacement.

The exact antecedents read are recorded here. All six files were read
completely, and their hashes were inspected without rerunning a checker.

| Object | SHA256 |
| --- | --- |
| [PL06 proof](pressure-mellin-flow-batch-06.md) | `7a10c681a8f81ddc6ff9353f72bc1c54b0256ca09087fb7bed10e08ab0fe5712` |
| [MD06 proof](magnetic-dissipation-batch-06.md) | `6288218b8ab8195aafd87e2b52d85ca0d0858368af94e8d0d31bb3251a54b7e2` |
| [FW06 proof](field-weighted-cut-batch-06.md) | `ea4f0546bb27894e20a0d8bab52c0ba035bdf11cecd892d09412582b497dcb02` |
| [PL06 nonauthor review](../msg/review-pressure-mellin-flow-batch-06.md) | `07eac958ecc4804c30e84c42b692f8e0f72333b7323faee652ca2d7404773fb0` |
| [MD06 nonauthor review](../msg/review-magnetic-dissipation-batch-06.md) | `c9afd6bcdf47e601ae97811442d9796153078db70edfe4f1299ab7df1ef5c319` |
| [FW06 nonauthor review](../msg/review-field-weighted-cut-batch-06.md) | `2b3d46fba12bde9847a16c4dafe01a927e5eb8ba6af79fd6659d54efc66a6e41` |
| [Root coauthor contribution](../msg/root-measure-contribution-batch-07.md), complete 245 LF / 9,119 bytes | `5d5333ae875d5ef26b45f4b639f7597e7813438dbb8a07d5ff9d3fb854039842` |

The fresh primary-source checks for this manuscript were:

- Charles M. Newman, *Inequalities for Ising Models and Field Theories
  which Obey the Lee--Yang Theorem*, CMP 41 (1975), 1--9,
  [university-hosted original paper](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf).
  Read the finite ferromagnetic model (1.1), Theorem 1, the growth
  definition, and Proposition 2 and its proof, together with the
  adjacent cumulant expansion. The finite theorem permits
  nonnegative source coefficients, and the factorization allows a
  nonnegative quadratic coefficient before the fixed bounded-source
  growth removes it. PL's two actual limiting passages remain the
  adopted infinite-source justification. No field selection theorem
  later in that paper is used to settle the original full sequence.
- [NIST DLMF 5.12](https://dlmf.nist.gov/5.12), formulas 5.12.1 and
  5.12.3 with the positive-real-part conditions, and
  [NIST DLMF 5.5](https://dlmf.nist.gov/5.5), formula 5.5.3 with its
  noninteger condition. The Beta parameters 1-q and q in MR39 lie
  strictly between zero and one, and give the displayed positive
  normalization. The Abel integrals in Section 8 are also evaluated
  by explicit sine substitutions, with their endpoint integrability
  paid in the proof.

The initial support calculation used the weaker inequality
p_Y(u)>=Vu^2/2-Du^4/24, from log(1+s)>=s-s^2/2, together with
p_Y(u)<=Bu. Optimizing at u=3B/V gives D>=4V^3/(9B^2).
The first-derivative Cauchy bound MR12 improves the constant to 3/2
and retains the actual M(u) envelope. Both calculations were analytic;
neither was inferred from a finite-graph scan.

A targeted primary-source search located Jiang's thermodynamic first
Lee--Yang-zero theorem and several numerical root-density papers.
Only their search excerpts were seen in that intake; no theorem from
those pages is a premise, and no claim is made that first-zero
monotonicity or critical root-height rates were independently audited.
A separate targeted search about possible original small-field power
upper bounds located high-dimensional magnetization references but
did not supply a checked 3D bound for MR17. That estimate remains an
explicit unproved premise. No unspecified delta<=5 or magnetic
hyperscaling statement is adopted.

No mathematical program has been run, and no old checker has been
rerun. A complete nonauthor review is requested before this manuscript is
accepted as a batch result.

Before nonauthor review, a stray comma in MR19's exponent was removed; no mathematical statement changed.
During nonauthor review, retained07 requested the center-kernel measurability argument following MR24; it is now explicit and uses no individual-root regularity.
