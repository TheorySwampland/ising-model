# Nonauthor review of finite conformal auxiliary transport

Unit Ising 3.3.10, batch 06. Date: 2026-10-09.
Reviewer: /root/trace_conformal, not the author of
[finite-conformal-transport.md](finite-conformal-transport.md).

**Verdict: FT1–FT29 are approved after two scope clarifications.**
The reviewer read the complete manuscript, reconstructed its finite-time
and density proofs, and read back the author's amended introduction
and Section 6. No finite-time estimate or matrix formula required a
mathematical correction.

The author and reviewer exchanged the NN stencil and K=M-kappa D
convention while writing complementary finite and infinitesimal notes.
The stencil is shared input, not a blind independent discovery.
This review independently checks the newly developed FT13–FT29:
uniform weighted stability, conjugation, Gaussian coupling, actual
finite density, source-product order and SCT parameter avoidance.
The prior conditional action and exact original-state lift retain
their existing proofs and source audits.

## 1. Scope corrections made before approval

Two qualifications are necessary and now explicit.

First, the exact matrix, density and characteristic identities work for
arbitrary fixed real Delta. To turn the Gaussian factor difference in
FT26 into a uniform O(b_a^2 a^{-3}) error, the family must satisfy
b_a^2 a^{-3}<=C_0. The target b_a=c a^(3-Delta), 1/2<Delta<1, does satisfy
it. The revised introduction states this bound rather than silently
extrapolating the quantitative error to all normalizations.

Second, vanishing of FT29 is requested only when the chosen vector
field or fixed finite product realizes a target similarity/SCT on the
relevant probe trajectories. A general compact diffeomorphism does not
have to preserve a CFT law. For general compact v, FT1 is the proved
response comparison, and its Ward relation includes a stress insertion.
The revised Section 6 no longer lists uncompensated arbitrary
diffeomorphism invariance as an open requirement of the original task.

These changes affect the scope of the proposed next estimate, not the
validity of FT13–FT27. They prevent a stronger, generally inappropriate
invariance condition from replacing the actual conformal problem.

## 2. Skew structure and weighted Sobolev closure

For the extended operator, multiplication by
w_i(z+ae_i/2) followed by the positive shift has adjoint multiplication
by w_i(z-ae_i/2) followed by the negative shift. The two terms in FT10
therefore give a genuinely skew-adjoint operator on L2(R3).
This remains true with the a-dependent corrected coefficient.

The multiplier varpi_a and every fixed derivative are uniformly
bounded and supported in one compact collar. Thus the real part of
the generator A_a=M_a+kappa varpi_a is bounded by the multiplier,
independently of the O(a^{-1}) size of individual edge entries.

Here is a direct reconstruction of FT13. For every multi-index alpha,
the derivative commutator is a finite sum of
\[
 {\cal M}_a(\partial^\beta w_a)
                    \partial^{\alpha-\beta}f,\qquad 0<\beta\le\alpha .
\]
The cancellation between opposite shifts makes each such M a uniformly
first-order operator. Its norm costs at most
|alpha-beta|+1<=|alpha| derivatives of f. No derivative beyond the
chosen Sobolev order is needed.

Next, the coefficient in [z^gamma,M_a] contains
\[
 \frac{z^\gamma-(z\pm ae_i)^\gamma}{2a}
\]
times a shifted compact coefficient. The numerator has a factor a.
On the fixed enlarged compact support the quotient and all needed
derivatives are uniformly bounded. This is an order-zero shift
operator on partial^alpha f. Finally, the derivative commutator with
the multiplier involves fewer derivatives of f and uniformly bounded
coefficient derivatives. Compact support pays every polynomial weight.

It follows that the sum of commutator squared norms is controlled by
the same weighted Sobolev norm used in FT13. The norm includes the
unweighted terms, so the compact-support estimates introduce no
missing lower-order norm. The energy identity for every
z^gamma partial^alpha F then uses skewness for its principal term and
ordinary Cauchy-Schwarz for the commutators. Gronwall proves FT14 with
constants uniform in a for both positive and negative bounded times.

At fixed a the shift operator is bounded on each relevant weighted
Sobolev space. One can prove the estimate for smooth data and complete;
there is no unstated continuum-semigroup existence assumption.
Two extra derivatives in dimension three, including the derivatives
of polynomial weights, give the claimed Schwartz control by Sobolev
embedding.

## 3. Duhamel consistency and source conjugation

The midpoint Taylor formula gives M_af=A_v f+O_S(a^2), with
A_v=v.grad+(div v)/2. The diagonal coefficient correction cancels the
second-order error in varpi_a and gives
varpi_a=(div v)/3+O_S(a^4).
Adding kappa=3/2-Delta therefore yields
A_Delta=v.grad+(3-Delta)(div v)/3 with the required sign.

For a compact smooth vector field, its continuum flow F_s is complete.
Differentiating
\[
 U_{s,\Delta}f
 =J_{F_{-s}}^{\,1-\Delta/3}\,f\circ F_{-s}
\]
at zero gives -A_Delta f, and the group property gives its full
propagator. These weighted composition operators are uniformly
continuous on Schwartz space for bounded s.

Apply Duhamel to the two generators. The consistency error maps a
fixed higher Schwartz seminorm into a lower one with coefficient a^2.
The continuum source family has all higher seminorms uniformly
bounded, while FT14 propagates the error at the lower norm without
losing derivatives. This proves FT16. Its s derivative follows either
by differentiating Duhamel or by applying the generator to the already
proved error one seminorm higher; the uniform first-order bound is
sufficient.

The inverse operator C_a is uniformly Schwartz-continuous because the
Neumann coefficients decrease geometrically while all weighted
translation losses grow polynomially. The exact identity
B_a=alpha I+beta a^2 Delta_a then gives
C_a=alpha^{-1}I+O_S(a^2).
Combining this with FT16, without deleting B or C in the exact formula,
proves
\[
 B e^{-sA_a}C f_a=(U_{s,\Delta}f)_a+a^2(g_{a,s})_a.
\]
All seminorms of g and its first s derivative are controlled. In
particular the potentially large matrix norm of the discrete
generator is never used in an estimate of a smooth source error.

## 4. Original-state and Gaussian path estimates

The original signed-source bound has cost
|b_a| a^{-5/2} for a uniformly Schwartz sampled source. Multiplication
by a^2 gives the FT20 rate |b_a| a^{-1/2}. This invokes the ordinary
infrared estimate in the prescribed Ising state, not a conjectured
anomalous spin exponent. The source error is zero at s=0. Integrating
its uniformly controlled s derivative and applying Minkowski puts
the supremum over a bounded time interval inside every fixed Lp norm.

The exact source transpose is
\[
 f_a^{\mathsf T}C L_{a,s}B\psi
  =\psi^{\mathsf T}B L_{a,s}^{\mathsf T}C f_a.
\]
Thus P=B L^T C is correct. Since L^T=e^{-sA_a}, its limiting source
action has the same sign as U_s. A formula C L^T B would be different.

The Gaussian part of the original joint representation is one fixed
eta independent of sigma. The source P_s f and its derivative have
sampled l2 norm O(a^{-3/2}), and C is bounded. The Gaussian value at
zero plus the integral of its derivative therefore has Lp supremum
norm O(|b_a| a^{-3/2}). Adding the spin error gives FT21. No independence
at different times is required, and no conditional-spin redraw at the
changed endpoint is used.

Fixed joint characteristic probes need no (M). For arbitrary fixed
polynomial products, (M) supplies the necessary original field
moments and continuous source seminorms; FT21 does not prove (M).
This distinction is maintained in FT20–FT21 and FT27.

## 5. Determinant and the complete conditional density

The exact edge antisymmetry implies sum_x omega_a(x)=0, so
Tr K_a=-kappa sum_x omega_a(x)=0. Every active row and column is
contained in I_a. Thus det(exp(sK)|_I)=1 exactly, even though K need
not be skew. This is a volume statement, not a Gibbs-invariance
statement.

The conditional action uses C_II from the infinite inverse, together
with
c_out(x)=sum_{y outside I} C_xy phi_y.
Its exponential tails and fixed local moments justify this random
coefficient. The already proved conditional disintegration gives a
true finite probability density, so ordinary change of variables
y=L_s z yields
\[
 R_s(y)=\exp\{S_I(y)-S_I(L_{-s}y)\}.
\]
This has the FT23 sign: it is the density of the pushforward by L_s.
Its conditional integral is one.

Enlarging I changes the split of the quadratic cross terms between
C_II and c_out, but the full action difference is unchanged. The
outside variables themselves are fixed. Omitting their cross terms,
or replacing C_II by a newly inverted finite B_II, would give a
different density; the manuscript makes neither replacement.

The complete log-cosh term remains in R. Normalization only controls
its L1 mass. No uniform higher moment or total-variation convergence
of R is used in the subsequent characteristic calculation.

## 6. Gaussian factor, normal products, and exact subtraction

Under the original independent Gaussian, the transformed source
Y(P_s f) has covariance
q_s=b_a^2(P_s f)^T C(P_s f).
Consequently
\[
 E_\nu[R_s e^{iY(f)}]=e^{-q_s/2}\mu e^{i\Phi(P_s f)}
\]
is exact. In particular its covariance is q_s, not the original q_0.

Subtract the s=0 identity before discarding any factor:
\[
 e^{q_s/2}\nu[(R_s-1)e^{iY(f)}]
 =\mu e^{i\Phi(P_s f)}
       -e^{(q_s-q_0)/2}\mu e^{i\Phi(f)}.
\]
This reconstructs the sign and coefficient of FT26. Since both q's
are O(b_a^2 a^{-3}), their exponential difference costs the same order
under the now explicit uniform normalization bound. The remaining
source replacement costs |b_a| a^{-1/2}. No estimate of a small
Gaussian field error multiplied by R is needed.

For several formal sources, the correct subtraction under R is the
Gaussian normal polynomial with q_s(f_r,f_t). Applying the finite
change of variables first changes the arguments to Y(P_s f_r);
conditional Gaussian integration then leaves exactly the physical
product. This proves FT27, including repeated or overlapping test
functions. An ordinary auxiliary product would retain internal
Gaussian pairings. The chosen subtraction prevents those pairings
from multiplying unknown lower weighted responses.

## 7. Finite-admissible SCT paths and product order

For the rational SCT map g_b one has
I(g_bx)=I(x)-b wherever these expressions are finite. Thus
g_b g_c=g_(b+c), and a fixed nonzero x has exactly one singular
parameter, b=I(x). The origin has none.

If the endpoints 0 and b avoid the finite pole set P, choose c outside
the finite family of rays that would make [0,c] or [c,b] hit a point of
P. Both segments then avoid P with positive distance. The stage-two
trajectory at g_cx equals g_(c+t(b-c))x, so the same avoidance test
really does control the second stage, not just its endpoints.

Compactness of the finite family of trajectories and continuity give
small disjoint initial neighborhoods whose trajectories all stay
finite and uniformly controlled. A compact vector-field cutoff can
equal the polynomial SCT generator throughout an open neighborhood
of that entire trajectory family. ODE uniqueness gives equality of
the flow and all local Jacobians on these probes. Consequently the
test factor is exactly Omega_(g^-1)^(3-Delta), as required.

For the auxiliary product L_1...L_r,
\[
 B(L_1...L_r)^TC=P_r...P_1
\]
because each adjacent C B equals the identity. This is the reversed
source order. The continuum test-density representation obeys
U_(F_r)...U_(F_1)=U_(F_r composed with ... composed with F_1).
Thus the manuscript's ordering realizes the desired point-map
composition. It uses one exact finite product and one RN change of
variables, rather than pretending that a new endpoint has the original
independent Gaussian decomposition. Uniform Schwartz estimates compose
with the same a^2 error for a fixed finite number of factors.

## 8. Final scope

The new theorem provides a concrete finite auxiliary implementation
of the required geometric and scalar source action. Its finite density
contains the unclosed physical response. In the conformal cases FT1
equates vanishing of that response with the corresponding finite
characteristic covariance; it proves neither one.

The amended scope separates general compact vector response from
conformal invariance. A pointwise-in-time infinitesimal statement
would additionally need justified integration in the changed law to
supply FT29. No such uniform response estimate is inferred from
weighted Sobolev source stability.

The same prescribed original model and normalization are maintained.
The field limit, nonzero/non-Gaussian law, (M), canonical Ward contacts,
one common nonzero stress amplitude and signed SCT connecting-region
estimate remain open. No new finite numerical checker was run:
the material risks of FT13–FT29 are analytic uniformity, exact density
and operator order, which the preceding reconstruction directly checks.

