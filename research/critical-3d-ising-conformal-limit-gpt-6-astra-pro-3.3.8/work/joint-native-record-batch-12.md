# Joint physical dilation from an actual finite spin record

Unit **Ising 3.3.8**, batch 12. Author: **root / Lacia**.
Date: **2026-10-11 UTC**. Status: author proof, independent review pending.

## 1. Scope and original model

This note pays the passage from a **joint** physical dilation score to a
finite observation of the prescribed critical nearest-neighbor Ising field.
Every query uses the same spin configuration. The extra random variables
are sampled locations; independent spin configurations are never substituted
for the different probes. The result retains joint dependence and permits
non-Gaussian limiting laws.

The scalar calculation in [DI11](dilation-information-batch-11.md),
DI23--DI43, is the antecedent. Its exact finite-count correction and local
binomial estimate are adopted with their original normalization. This note
proves the correlated-vector extension, including a common posterior
denominator, the joint information energy, all noise coordinates and a
field-level continuation criterion. No uniformity in a growing number of
probes is claimed. No new numerical program is used as mathematical evidence.

Let mu be precisely the infinite critical free zero-field unit-coupling
nearest-neighbor Ising state on Z^3. For t=log L, L>=2, fix finitely many
positive Gaussian profiles

\[
 f_i(u)=\exp(-|u-\xi_i|^2/s_i^2),\qquad
 \xi_i\in\mathbb R^3,\quad s_i>0,\quad 1\le i\le m.
 \tag{JN1}
\]

The physical centers L xi_i move with L. All derivatives below are of the
displayed functions f_i(x/L); they are not the fixed-lattice-center
derivatives of SC09. Use the single smooth reference

\[
 A_t^2=E_\mu\left(\sum_xe^{-|x|^2/L^2}\sigma_x\right)^2,
 \quad X_i(t)=A_t^{-1}\sum_xf_i(x/L)\sigma_x,
 \quad V_i(t)=\partial_tX_i(t).
 \tag{JN2}
\]

This is an auxiliary variance normalization. It has not been identified
with a fixed pure power. At each fixed t the variables and their fixed
derivatives are bounded spin sums with absolutely summable coefficients.
Spin flip gives EX_i=EV_i=0.

The original-model estimates used below are

\[
 A_t^2\asymp L^3\chi_{\lfloor L\rfloor},\quad
 cL^{4/3}\le\chi_{\lfloor L\rfloor}\le CL^2,\quad
 |\partial_t\log A_t|\le C,
 \tag{JN3}
\]

and, for some finite K depending on this fixed profile family,

\[
 E\exp(u\cdot X+z\cdot V)
 \le\exp\{K(|u|^2+|z|^2)/2\},\qquad u,z\in\mathbb R^m.
 \tag{JN4}
\]

These statements follow in the original state from the SC09/AR10 Gaussian
comparisons, the bounded reference slope, and the signed-source exponential
bound used in DI2. For completeness, every f_i and every
-u dot grad f_i is bounded in absolute value by a constant times a single
broader positive centered Gaussian. After division by A_t its variance is
uniformly bounded by the all-fixed-ratio Gaussian comparison. A linear
combination of the 2m coefficient arrays has a positive envelope with
variance at most K(|u|^2+|z|^2). Integrating the entrywise tilted covariance
inequality against the absolute coefficients gives JN4. This is not a
Loewner comparison of covariances under arbitrary signed fields. It gives
uniform exponential-square bounds for sufficiently small multiples of
|X|^2+|V|^2 and hence all needed joint moments.

Put

\[
 W_i(t)=\sum_x f_i(x/L),\quad B_i=W_i/A_t,\quad
 \pi_i(t,x)=f_i(x/L)/W_i,\quad
 \beta_i=\partial_t\log B_i.
 \tag{JN5}
\]

Gaussian Riemann sums and their derivatives give, with B=min_i B_i,

\[
 B_i\asymp B,\quad B^2\asymp L^3/\chi_{\lfloor L\rfloor}\ge cL,
 \quad |\beta_i|\le C,
 \quad\operatorname{Var}_{\pi_i}(\partial_t\log\pi_i)\le C.
 \tag{JN6}
\]

All constants in this manuscript may depend on the fixed profile family,
m, and a fixed compact noise interval [v_-,v_+] contained in (0,infinity).

## 2. Exact correlated count experiment

For each i draw N_i independent locations with distribution pi_i. All
location draws, also between different i, are independent of one another
and of the one original spin configuration. Let K_i count the positive
spin answers in group i. Repeated locations return that same spin. Set

\[
 Z_i=B_i(2K_i-N_i)/N_i,\quad v_i=B_i^2/N_i,\quad
 D_v=\operatorname{diag}(v_1,\ldots,v_m).
 \tag{JN7}
\]

Conditionally on the full configuration the count vector has the exact law

\[
 \mathbb P(K=k\mid\sigma)=
 \prod_{i=1}^m {N_i\choose k_i}
 \left(\frac{1+X_i/B_i}{2}\right)^{k_i}
 \left(\frac{1-X_i/B_i}{2}\right)^{N_i-k_i}.
 \tag{JN8}
\]

Its unconditional law p_{t,N}(k) is a mixture under the **joint** law of X.
In particular p_{t,N} is generally not the product of its marginal count
laws. If C=E XX^T, the exact observed covariance is

\[
 E ZZ^{\mathsf T}=C+D_v-\operatorname{diag}(C_{ii}/N_i).
 \tag{JN8a}
\]

In particular every off-diagonal field covariance is retained exactly;
the conditional sampling error changes only the displayed diagonal.
Denote its true physical score, holding the entire integer vector N
fixed during differentiation, by ell_{t,N}(k)=partial_t log p_{t,N}(k).
Define the law-level, count-measurable corrected statistic

\[
 H_{t,N}=\ell_{t,N}(K)
   +\sum_i\frac{\beta_i}{v_i}
       E[X_i(Z_i-X_i)\mid K],
 \qquad
 A_{t,N}(Z)=E\left[\sum_i\frac{V_i(Z_i-X_i)}{v_i}\mid K\right].
 \tag{JN9}
\]

H is not the uncorrected score. The correction removes the motion of all
the output scales B_i. Nor does a single realized record reveal the unknown
mixture probabilities and their derivatives for free.

There is an exact version of the posterior correction using adjacent joint
count laws. With e_i the ith unit vector, put

\[
 q_{1i}(k)=\frac{k_i+1}{N_i+1}
           \frac{p_{t,N+e_i}(k+e_i)}{p_{t,N}(k)},\qquad
 q_{2i}(k)=\frac{(k_i+1)(k_i+2)}{(N_i+1)(N_i+2)}
           \frac{p_{t,N+2e_i}(k+2e_i)}{p_{t,N}(k)}.
 \tag{JN10}
\]

Then E[X_i|K=k]=B_i(2q_{1i}-1) and
E[X_i^2|K=k]=B_i^2(4q_{2i}-4q_{1i}+1). Multiplication of just the ith
binomial factor by its success probability or its square proves these
identities; every other count coordinate is retained. No product assumption
on the posterior is involved. The formulas are evaluated on positive
probability counts.

### Lemma JN-A: correction at a fixed integer vector

Uniformly for v_i in [v_-,v_+] and large real L,

\[
 \|H_{t,N}-A_{t,N}(Z)\|_2\le CB^{-2}.
 \tag{JN11}
\]

**Proof.** Write r_i=X_i/B_i. On |r_i|<1 the ith latent score is

\[
 L_i=\frac{(Z_i-X_i)(V_i-\beta_iX_i)}
             {v_i(1-X_i^2/B_i^2)}.
 \tag{JN12}
\]

The derivative of r_i is the covariance under pi_i of sigma_x with
partial_t log pi_i. Therefore
(partial_t r_i)^2/(1-r_i^2)<=C, by JN6 and Cauchy--Schwarz. At r_i=+/-1
all spins in the positive support are equal, r_i has zero derivative,
and the deterministic conditional count has zero score. Conditional
binomial Fisher information consequently gives E[L_i^2|sigma]<=CN_i.
On the event |X_i|>B_i/2, its squared contribution is at most
CN_i P(|X_i|>B_i/2), hence exponentially small in B^2 by JN4 and JN6.
Conditional on sigma each L_i is centered and the count groups are
independent, but even the triangle inequality suffices for fixed m.

On |X_i|<=B_i/2 the difference from replacing the denominator in JN12
by one is bounded in L2 by C B_i^{-2}: use
E[(Z_i-X_i)^2|sigma]=v_i(1-X_i^2/B_i^2) and the uniform joint moments
of X_i,V_i. The tail of the denominator-free expression is exponentially
small by that same conditional variance and exponential-square bounds.
The observed score is E[sum_i L_i|K]. Differentiation of the finite
polynomial mixture is legitimate at every fixed t; the preceding estimates
also give an integrable score version. Conditional expectation is an L2
contraction. Adding all the corrections in JN9 proves JN11. QED.

## 3. Joint Gaussian comparison and posterior control

Introduce an independent standard m-dimensional Gaussian G only as an
analytic comparison and let

\[
 U_{t,v}=X_t+D_v^{1/2}G,\quad
 p_{t,v}(z)=E\gamma_{D_v}(z-X_t),\quad
 a_{t,v}(z)=\partial_t\log p_{t,v}(z)
          =E[V_t^{\mathsf T}D_v^{-1}(z-X_t)\mid U_{t,v}=z].
 \tag{JN13}
\]

Every v_i is **held fixed** in this derivative. The physical information is

\[
 \mathcal J_v(t)=\int a_{t,v}(z)^2p_{t,v}(z)\,dz.
 \tag{JN14}
\]

There is no assumption that the covariance of X is nonsingular, and no
Gaussian assumption on X. Positive observation noise supplies a smooth
strictly positive joint density.

JN4, Jensen and EX=0 imply

\[
 p_{t,v}(z)\ge c\gamma_{D_v}(z)
       \ge c'\exp(-|z|^2/(2v_-)),\qquad
 p_{t,v}(z)\le C\exp(-c|z|^2).
 \tag{JN15}
\]

For the first inequality factor out gamma_{D_v}(z) and apply Jensen to
exp(z^T D_v^{-1}X-X^T D_v^{-1}X/2). For the upper bound split the
expectation into |X|<=|z|/2 and its complement, using Gaussian decay on
the former and the vector sub-Gaussian tail on the latter.

All posterior moments satisfy

\[
 E[|X|^r+|V|^r\mid U=z]\le C_r(1+|z|^r),\quad r\ge1.
 \tag{JN16}
\]

Indeed the same factored posterior denominator is at least a positive
constant. Holder and the small exponential-square moment from JN4 bound
its exponentially weighted numerator by C exp(C|z|^2). Integration of
min(1,C exp(C|z|^2-cR^2)) gives JN16. Differentiating posterior
expectations therefore gives, uniformly in t,v,

\[
 |a(z)|\le C(1+|z|^2),\quad
 |\nabla_z a(z)|\le C(1+|z|^3),\quad
 |\partial_{v_i}a(z)|\le C(1+|z|^4).
 \tag{JN17}
\]

For example a z_j derivative adds covariance with X_j/v_j, and a v_j
derivative adds covariance with (z_j-X_j)^2/(2v_j^2), besides the
explicit derivative. JN16 pays each term. Together with JN15 this bounds
the gradient of a^2p by a polynomial times a Gaussian, also uniformly
on neighborhoods of radius one. These bounds justify both information
integration and the multivariate quadrature below.

### Lemma JN-B: mixture kernel estimate

Write delta_i=2B_i/N_i and delta=product_i delta_i. On the exact product
grid z_i=-B_i+delta_i k_i,

\[
 \left|\frac{p_{t,N}(k)}\delta-p_{t,v}(z)\right|\le CB^{-2},
 \tag{JN18}
\]

\[
 \left|\delta^{-1}E\left[
       \sum_i\frac{V_i(z_i-X_i)}{v_i}\,
       \prod_j K_{X_j,B_j,N_j}(k_j)\right]
       -p_{t,v}(z)a_{t,v}(z)\right|
       \le CB^{-2}(1+|z|).
 \tag{JN19}
\]

**Proof.** The adopted scalar local bound DI33 is
|K_{x,B_i,N_i}(k_i)/delta_i-gamma_{v_i}(z_i-x)|
<=C(1+x^2)B_i^{-2} for |x|<=B_i/2, uniformly in all k_i.
Both factors on this event are uniformly bounded: for the binomial factor
this follows from the same Fourier modulus estimate as DI33, or from
the bound C/[sqrt(N_i) delta_i] with success probability in [1/4,3/4].
Telescoping the product gives an error
C B^{-2}(1+|x|^2), since m is fixed. Integrating proves JN18 on this
event. Multiplication by sum_i V_i(z_i-X_i)/v_i and uniform joint
moments prove JN19. Off the event, the crude product bound is
product_i delta_i^{-1}<=CB^m by comparability in JN6. Holder, JN4
and the union bound give an exponentially small contribution, including
after multiplication by |V|(|z|+|X|). Gaussian factors are easier.
This proves the stated uniform mixture bounds. QED.

## 4. An integrable native information error

### Theorem JN-C

For this fixed profile family and noise interval there are C<infinity and
eta>0, independent of the real scale and integer vector N, such that

\[
 \boxed{\|H_{t,N}-a_{t,v}(Z)\|_2\le CB^{-\eta},\qquad
 \left|\sqrt{E H_{t,N}^2}-\sqrt{\mathcal J_v(t)}\right|
       \le CB^{-\eta}.}
 \tag{JN20}
\]

One conservative choice is eta=v_-/(128m(K+v_++1)), after enlarging
the sub-Gaussian constant K in JN4 to at least one. Constants and the
large-scale threshold may depend on eta and the fixed family.

**Proof.** Put R_B^2=v_- log B. On |z|<=R_B, JN15 gives
p_{t,v}(z)>=cB^{-1/2}. For large B, JN18 makes the discrete density
at least half this lower bound. JN17--JN19 and division by this common
denominator give

\[
 |A_{t,N}(z)-a_{t,v}(z)|
 \le CB^{-3/2}(1+R_B^3),\qquad |z|\le R_B.
 \tag{JN21}
\]

Conditionally on sigma the vector Z-X has moment-generating bound
E_J exp(u dot (Z-X))<=exp(sum_i v_i u_i^2/2). Thus Z has vector
sub-Gaussian proxy K+v_+. The same holds for U. In particular
P(|Z|>R),P(|U|>R)<=2m exp[-R^2/(2m(K+v_+))]. Conditional sampling
moments and JN4 give E A_{t,N}^4<=C, by Jensen and a fixed-m sum bound.
JN17 gives E a(Z)^4<=C. Cauchy--Schwarz consequently bounds their
squared L2 tails by C exp[-R_B^2/(4m(K+v_+))]. The central estimate,
these tails and JN11 give the first inequality of JN20 with a power
larger than the stated conservative eta.

For the energy comparison first replace the discrete mixture density by
p_{t,v} on |z|<=R_B, using JN18 and the polynomial score bound. The
error is at most CB^{-2}(1+R_B^{m+4}), since each grid cell has volume
delta and the number of central cells times delta is O((1+R_B)^m).
Use JN15--JN17 to bound the two tails of a^2. It remains to compare
sum_k delta a(z_k)^2p(z_k) with its integral. Over the complete infinite
rectangular lattice, the error is O(max_i delta_i)=O(B^{-1}): integrate
the mean-value bound over each cell and use the polynomial Gaussian
majorant for the supremum of |grad(a^2p)| on neighborhoods of radius one.
Deleting cells outside the actual finite product count grid costs only
an exponentially small term, since each B_i is comparable to B. This
argument avoids invoking an insufficient bare W^{1,1} grid estimate in
dimension m. Taking a square root of the energy error, and combining
with the first inequality, proves the second at the stated eta. QED.

The total number of attempted spin queries is sum_i N_i=O(B^2)
=O(L^3/chi_{floor L}); distinct queries can only be fewer. This is a
fixed-noise experiment. It is not an exact noiseless reconstruction.

## 5. Fixed noise, actual count scheduling and joint uniqueness

Choose once and for all v_0>0. At each t use
N_i(t)=floor(B_i(t)^2/v_0), for t large enough that these are positive.
The derivative defining ell is always the derivative of the experiment
at that **fixed integer vector**, evaluated at the chosen t. No derivative
of the staircase N(t) is asserted. Then

\[
 v_i(t)=v_0+O(B^{-2}).
 \tag{JN22}
\]

To compare information energies at this noise vector with v_0 I, realize
both observations using the same X,V,G. Their displacement in every Lp
is O(B^{-2}). JN17 and posterior derivative bounds give
||a_{t,v}(X+D_v^{1/2}G)-a_{t,v_0I}(X+sqrt(v_0)G)||_2=O(B^{-2}).
Hence JN20 also compares sqrt(E H_{t,N(t)}^2) with
sqrt(J_{v_0I}(t)), at error CB^{-eta}. By JN6,

\[
 \int_{t_0}^{\infty}B(t)^{-\eta}\,dt<\infty.
 \tag{JN23}
\]

Therefore the following equivalence is proved for each fixed finite
profile family:

\[
 \boxed{\int_{t_0}^{\infty}\|H_{t,N(t)}\|_2dt<\infty
 \quad\Longleftrightarrow\quad
 \int_{t_0}^{\infty}\sqrt{\mathcal J_{v_0I}(t)}\,dt<\infty.}
 \tag{JN24}
\]

Either condition is sufficient for the **joint** vector X_t to have a
full-sequence limiting law and all fixed mixed moments. Indeed
||partial_t sqrt(p_{t,v_0I})||_2=sqrt(J_{v_0I})/2. Integrable length
makes sqrt(p) Cauchy in L2; the nonnegative limit has norm one, giving a
joint probability density and convergence in total variation. Uniform
sub-Gaussian tightness of X supplies subsequential limits. Gaussian
convolution is injective on finite-dimensional laws, since its Fourier
transform never vanishes, so all these limits agree. Uniform moments
give every mixed-moment limit.

There is a field-level sufficient criterion. Fix a countable collection
of positive Gaussians whose real linear span is dense in Schwartz space,
and require the left side of JN24 for each finite subfamily, using the
same A_t normalization. Such a collection exists: centered Gaussian
translates have Hermite derivatives in the Schwartz closure of their
span; finite-difference quotients approximate those derivatives, and
Hermite expansions are dense in Schwartz space. Rational translates
already give the same closure by Schwartz continuity of translation.
The original normalized field tightness and uniform Schwartz seminorm
moment bounds, inherited from the unit's fixed-reference construction
and A_t asymp Gamma_L, then imply full-sequence field convergence and
all fixed real Schwartz mixed moments. Any two tangent laws agree on
each finite subfamily; continuity extends agreement to the dense span
and hence all Schwartz tests. This is a sufficient hypothesis on an
explicit countable collection, not a bound uniform in m and not an
assertion that finitely many probes determine the field.

## 6. Remaining estimate and unsuccessful shortcuts

JN20 and JN23 are new paid errors in the **original joint experiment**.
The finiteness condition in JN24 has not been proved. It can hold for a
stationary non-Gaussian normalized law; no Gaussianity assumption or
vanishing fourth defect appears in that condition. Conversely it is a
sufficient finite-length criterion, not a necessary characterization of
convergence: a convergent curve may have infinite total length.

Several tempting shortcuts are invalid. Marginal binomial approximations
do not justify replacing the correlated count mixture by a product law.
Separate scalar score convergence does not give the joint posterior score.
Ignoring the beta_i corrections differentiates a different experiment.
Uniform weak convergence alone does not control a Fisher quotient or its
tail. The common denominator, fixed positive noise, explicit lattice
quadrature and all-coordinate tail payment above are therefore essential.

Nothing here determines the fixed exponent or constant, compares A_t with
a pure power, pays the physical information length, proves a positive
non-Gaussian witness, or establishes special conformal Ward identities.
The original full non-Gaussian conformal-limit problem remains unproved
and unrefuted. The natural next step is a signed estimate for these actual
joint physical scores, allowing cancellation, or another mechanism selecting
the joint scale orbit.

## 7. Source scope

All repository inputs are read at fixed main
`36dd5e1c01205d9a62dc71c9704ccd316e4aabaa` unless an inherited result's
own source attribution is being described. Root read this unit's complete
ENTRY.md, input/problem.md and input/README.md. For this proof, actual
own-unit reading included DI11 sections 1--2 and 4--6, SC09 sections 1--3,
PR08 sections 1--2, and RQ08 sections 1--4. The specific DI33 local
Fourier calculation is adopted, not rebranded as a new scalar theorem.
The arbitrary-sign source exponential estimate has exactly the entrywise
Ding--Song--Sun scope retained in DI2 and PR08. Other units' new Euclidean,
thermal and decimation results are not premises of this manuscript.
