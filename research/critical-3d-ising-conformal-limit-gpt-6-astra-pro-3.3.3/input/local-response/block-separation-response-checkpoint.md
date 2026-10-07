# Why the direct block-separation to response bridge does not close the amplitude

Scratch failure/scope checkpoint, Ising 3.3.3, 2026-10-07. This note
does not announce a new amplitude theorem. It records the two direct
comparisons tried after the original-source weighted dilution bound.
The source inputs were read directly:

* `fourth-block-collision-separation-v2.md`, all 429 lines, SHA-256
  `f1f5c58e1a902667d7ca58ba32808d8c2c4275c7efef36032d068c7c541c4eb8`,
  Git blob `cba8f94574791df201608d7bb4ccde4b3052923f`;
* own `gaussian-heat-scale-bridge.md`, GHSC2–GHSC4 reread for the exact
  Gaussian endpoint envelope, and its finite DSS Hessian input;
* `weighted-dilution-local-budget.md`, WD1–WD11, SHA-256
  `506c7f46099cc6b20e0426a1472b385dc735b7638ffd875cc845601425675f88`.

The last note's displayed source-unit name requires the already
reported metadata repair: the actual upstream source is
`research/critical-3d-ising-conformal-limit-defect/work/smooth-bulk-response.md`,
blob `4572aada6509f7402ae488ee53060e42696040f6`. Its mathematics is
unchanged. No author source or repository file is edited here.

## 1. Exact repeated-pair mass and what BC implies for it

Keep precisely the original Gaussian source and normalization of BC3:

    w_N(x)=exp(-|x|^2/(2N^2)),  F_N(x)=E[M_N sigma_x],
    V_N=E M_N^2,  mathcalK_N=-kappa_4(M_N),
    B_N=mathcalK_N/V_N^2,
    q_N(x)=w_N(x)F_N(x)/V_N.

The letter q_N here denotes a one-point probability mass, not the
logarithmic derivative denoted q_N in the BC source discussion. The
binary-spin cumulant identity, with all multiplicities retained, is

    K_4(u,u,x,y)=2G(u,x)G(u,y).

Therefore the defect-normalized four-source law has the exact mass

    Pi_N(X_1=X_2)
       = (2/B_N) sum_u q_N(u)^2.                       (BR1)

GHSC3–GHSC4 give global two-sided Gaussian envelopes for this same
one-point mass. Squaring and summing them gives constants independent
of real N>=1 such that

    c N^-3 <= sum_u q_N(u)^2 <= C N^-3,
    c/(B_N N^3)<=Pi_N(X_1=X_2)<=C/(B_N N^3).            (BR2)

In particular there is no hidden source change in this comparison.

For a fixed 0<gamma<59/12, the **finite-width proof** BC19–BC22 at a
record width N yields

    Pi_N(|X_1-X_2|<=epsilon N)<=C_gamma epsilon^(gamma/3)

whenever sqrt(72) epsilon N>=N_0 and epsilon<1/sqrt(72).
One must use this finite-width statement, not substitute a moving
epsilon into only the limsup formulation BC1. Take epsilon=N_0/N
and then N sufficiently large in the record set. Combining with
(BR2) yields just

    B_N>=c_gamma N^(gamma/3-3)                         (BR3)

on that set. As gamma approaches 59/12, the limiting exponent is
-49/36. By contrast BC4 already credits the stronger all-scale input

    N^(3/4) log(2+N) B_N --> infinity.                 (BR4)

For every allowed gamma, the lower bound (BR3) is weaker than (BR4).
Thus this direct exact-diagonal use of the new complete separation
does not improve the known Binder lower budget, much less make it
uniformly positive. The normalized separated kernel can still have
a scalar coefficient B_N tending to zero.

This calculation does not preclude a different use of the spatial
structure proved in BC. It rules out only the indicated inference
from its collision upper bound and the exact binary diagonal.

## 2. A valid local response bound from the same DSS positivity

For any finite free zero-field ferromagnet and nonnegative linear
spin sums M_3,M_4, write F_i(z)=E[M_i sigma_z] and

    H(u,v)=-kappa(M_3,M_4,sigma_u,sigma_v).

The fixed-pair Hessian consequence of DSS, summed with the
nonnegative coefficients of M_3 and M_4, says H is positive
semidefinite. Its exact diagonal is

    H(u,u)=2F_3(u)F_4(u).

The two-by-two principal minor inequality therefore gives

    H(u,v)<=2sqrt(F_3(u)F_4(u)F_3(v)F_4(v)).

On the other hand the cumulant identity gives

    R_34({u,v})=Cov(M_3M_4,sigma_u sigma_v)
       =F_3(u)F_4(v)+F_3(v)F_4(u)-H(u,v).

Consequently there is the actual original-law lower bound

    R_34({u,v})
       >=[sqrt(F_3(u)F_4(v))-sqrt(F_3(v)F_4(u))]^2.     (BR5)

No external field, current tilt, additional vacuum, or alteration of
the source weights enters this inequality. It passes to the fixed
infinite free state by finite-spin limits. Zero F_i values cause no
division in (BR5).

Substitution of WD11 shows that (BR5) bounds the weighted sum of its
two specified native avoidance probabilities. It neither supplies a
separate lower bound on each probability nor identifies these laws
with the defect-normalized four-point law Pi_N. In particular a
constant ratio F_3/F_4 makes the right side zero, regardless of
whether the actual response vanishes.

## 3. The smooth macroscopic gradient witness is itself too small

Here is a quantitative diagnostic under explicitly stronger
two-point hypotheses. Let p in (1,2), use the fixed smooth sources
and b_a=c a^(3-p/2) of the dimension-budget note, and consider a
fixed bounded macroscopic window. Assume (P) and the positive
locally uniform Riesz two-point limit on the same sequence. For
nonzero nonnegative smooth f_3,f_4 these give uniformly on that
window, for all small meshes in this sequence,

    c_K a^(p/2)<=F_(a,i)(z)<=C_K a^(p/2),  i=3,4.

The lower bound follows by choosing a fixed positive-volume part of
each support separated from each observation point, using a finite
cover of the observation window; a pointwise diagonal asymptotic
is unnecessary. The upper bound is DC4. Independently, translation
of the smooth source and (P) give the genuine nearest-neighbor
finite-difference bound

    |F_(a,i)(z+e)-F_(a,i)(z)|<=C_K a^(p/2+1).           (BR6)

Indeed move the lattice shift from G to f_i in its convolution and
bound the source difference by a times a fixed bounded compactly
supported envelope; DC5 applies to that envelope.

Writing the difference of square roots as their squared arguments'
difference divided by their positive sum, these bounds show the
right side of (BR5) is at most C_K a^(p+2). Multiplication by the
F_1 F_2 factor in WD1 makes this explicit lower-response witness at
most C_K a^(2p+2) per edge. A bounded macroscopic bulk window has
O(a^-3) edges. Even before paying any interaction error, its total
contribution is therefore at most

    C_K a^(2p-1) -->0.                                (BR7)

This is again an upper bound on a particular calculable lower
witness, not on the true energy covariance or the true fourth
defect. The argument uses only the stated same-sequence two-point
limit, not a field law or a four-point limit. It confirms why the
obvious DSS ratio-gradient lower bound, although valid, does not
fill the original macroscopic response gap.

The remaining useful input would have to control the non-gradient
part of H's local Cauchy–Schwarz deficit, or directly control the
native fused-terminal avoidance mixture at the required summed
normalization. Neither the BC normalization nor the present local
bound establishes that input.
