# Independent complete review: pressure Mellin flow, batch 06

Unit **Ising 3.3.8**. Reviewer: **interface06**. Date: 2026-10-09 UTC.

**Verdict: PASS for the revised frozen manuscript identified below.**
I completely read the pressure-flow manuscript and its complete coauthor
contribution, and independently reconstructed PL1--PL38. The fixed-center
tensor identity, noncommuting ellipsoid order, positive Mellin budget,
original-state thermodynamic passage, unrestricted-aspect-ratio squeeze,
extended-real limit, local covariance production, and the conditional
normalization consequences are valid with their stated quantifiers.
The critical conformal-limit problem and a fixed pure-power normalization
are not claimed to be solved by these results.

## 1. Reviewed objects, role, and revision history

The accepted object is
[pressure-mellin-flow-batch-06.md](../work/pressure-mellin-flow-batch-06.md):

- 773 LF; 31,326 bytes.
- SHA256 `7a10c681a8f81ddc6ff9353f72bc1c54b0256ca09087fb7bed10e08ab0fe5712`.
- Git blob `77c831bb8a33bcf4a4d6a37f3a83c39eb78daa0e`.
- Authors: root and magnetic06, with their contributions distinguished
  in the manuscript.

The completely read common source is
[pressure-mellin-contribution-batch-06.md](pressure-mellin-contribution-batch-06.md):

- 285 LF; 12,463 bytes.
- SHA256 `b86bfa07a42f562c4ffa0f90b7ef7fe8cc0397675c2afcbd42f60c9bff86a574`.
- This is magnetic06's coauthor contribution, not another independent
  review or independent confirmation.

I first read all 737 LF / 29,971 bytes of the initial frozen manuscript,
SHA256 `686d37954e9f1b8b06f91a7f003da7e2b0feba8034cbd7dd9e56a41391679d58`.
During review, magnetic06 reported that PL36 reused the already fixed
Mellin constant `C_p` for a different growth constant. I confirmed that
collision and separately reported that PL36 should explicitly retain
`L >= 2`, the domain paid by PL35. An assertion for all positive L would
fail as L tends to zero, because the fixed reference has psi(0)>0.
Root corrected both items, displayed the actual growth constant, and
added PL37--PL38. I read the revised section and independently checked
both additions. This PASS binds the revised hash, not the earlier file.

I did not contribute to the derivation or drafting of the pressure
manuscript or its Mellin contribution. My authored IG06 branch and my
separate nonauthor MD06 review do not supply a premise of this proof.
I made no edits to the authors' manuscript or contribution and ran no
mathematical program. File-size and hash inspection is metadata work;
it is not a mathematical check or a rerun of an earlier checker.

The complete `AGENTS.md`, `ENTRY.md`, `input/problem.md`, and
`input/README.md` were read in this unit. The intake pin is
`ba331f4cfc94aa2237281fbc65d2e5bcce6d911d`, tree
`dc42a73b5328966c79d36426f5990ca45e2676ad`.
No other unit supplies an adopted theorem here.

The relevant earlier own-unit reading was PF05 Sections 1--2 through
PF14, MC05 Section 2.3 and Sections 3--6 through MC35, and the complete
independent reviews of PF05 and MC05. These were read during the MD06
review and are not falsely described as a fresh complete rereading of
both ancestor manuscripts. The present source-law, differentiation,
factorization, and thermodynamic arguments were checked directly below;
they do not depend on accepting an unexamined ancestor conclusion.

## 2. Fixed original source and actual tilted law: PL1--PL4

For a fixed SPD matrix Q and real center c, the Gaussian source belongs
to l1(Z^3). On compact subsets of the SPD cone and bounded center sets,
its fixed-order real derivatives have a common polynomial-times-Gaussian
summable majorant. Thus Y is deterministically bounded by B and all the
real source derivatives used in PL11--PL12 can be exhausted from finite
sums. The covariance and fixed-order cumulants of bounded spins supply
the other factors needed for those passages.

The tilt is `exp(uY) d mu_0 / Z`; it is not a conditional Gaussian law.
For a finite nonnegative source, take the prescribed finite free boxes
first. The resulting source laws are ferromagnetic Gibbs measures.
Their positive association passes to the infinite original state, and
then to the l1 source by its deterministic tail. In particular the
actual `C_h(x,y)` is entrywise nonnegative. The proof does not require
positive semidefiniteness of `G-C_h` or a comparison between a covariance
at zero field and a posterior covariance.

The average in PL2 is exactly the integral of `log Z` over a unit cell.
Its period-one property follows by translating the original lattice
state and the source together. It is not a logarithm of an averaged
partition function. The reference Gamma is independent of c, and
normalized strength theta equals `Gamma_L u`. Holding u fixed in this
proof therefore has an unambiguous meaning.

## 3. Tensor identity and matrix order: PL5--PL12

I checked the shape derivative directly through the inverse matrix:

\[
 \partial Q^{-1}=-Q^{-1}\dot Q Q^{-1},\qquad
 \dot Q=2Q^{1/2}AQ^{1/2}.
\]

With the physical center fixed this gives
`D_A h_x = 2(v_x^T A v_x) h_x`. No derivative of a changing coordinate
frame is inserted. For the separate center perturbation
`c -> c + Q^{1/2} b`, Q stays fixed, and hence

\[
 \partial_{b_i}h_x=2(v_x)_i h_x,\qquad
 \operatorname{tr}(A\nabla_b^2h_x)
 =[4v_x^TAv_x-2\operatorname{tr}A]h_x.
\]

Pressure has source gradient m_h and source Hessian C_h. Consequently

\[
 u\partial_uD_Ap=D_Ap+2J_A,
\]
\[
 \mathcal A_A=2D_Ap-2\operatorname{tr}A\,u\partial_up+4K_A,
 \qquad W_A=2J_A-2K_A.
\]

Subtracting yields exactly PL12, including its positive `+ A_A/2`
center term. The mixed derivative has not been evaluated at a fixed
dimensionless center. This check is material for nonzero c.

In physical coordinates, the coefficient matrix multiplying the center
Hessian is the constant matrix `Q^{1/2} A Q^{1/2}`. Every component of
that Hessian integrates to zero over the period cell. This cancellation
is done at each fixed u, before any Mellin integral. Near zero,
`p = O(u^2)`, its shape derivative has the same order, and `W = O(u^2)`;
the integral of PL7 in `du/u` therefore has zero integration constant.

For the volume factor,
`D_A log sqrt(det Q) = tr A`. The derivative of F along a shape path is
thus the right side of PL8 divided by the volume. If `dot Q >= 0`, its
congruence `A = Q^{-1/2} dot Q Q^{-1/2}/2` is positive semidefinite.
Every summand in W is then nonnegative: `h_x h_y` is nonnegative,
`C_h(x,y)` is nonnegative, and the separation quadratic form is
nonnegative. The linear path from Q0 to Q1 proves Loewner monotonicity
without requiring that Q0 and Q1 commute. There is no implicit
simultaneous diagonalization or replacement of a matrix inequality by
coordinatewise eigenvalue inequalities.

The path integrations in particular apply to the smooth linear and
isotropic paths used for all the later consequences. For the stated
everywhere differentiable increasing path, scalar quadratic forms of
Q_t are differentiable monotone functions, hence absolutely continuous;
polarization gives the same for the entries of Q_t. One way to justify
the scalar fact is that finite differentiability decomposes a null set
into countably many sets on which the restriction is Lipschitz, giving
the null-set preservation property, which together with monotone
bounded variation gives absolute continuity. The chain rule and the
Lebesgue fundamental theorem therefore also justify that stated path
generality; an almost-everywhere differentiable arbitrary monotone
singular path would not be the same assumption.

## 4. Original Lee--Yang passage and Mellin production: PL13--PL19

I checked the finite-support, finite-volume order of limits in the
complete contribution. A finite supported nonnegative source is first
placed in finite free outer boxes. Convergence of its finitely many spin
probabilities gives compact-uniform convergence of its entire transform.
The transform has value one at zero; it cannot become identically zero
in either half-plane. Hurwitz therefore retains the absence of zeros
there. The second exhaustion is of the source, with the original outer
volume already taken. For `|z| <= K` its transform error is bounded by
`K exp(KB) sum_{x outside J} g_x`, which tends to zero. This applies to
every fixed ellipsoid just as it does to the isotropic source in the
contribution.

The deterministic estimate `|Z(z)| <= exp(B|z|)` pays the growth
hypothesis for the classical even Lee--Yang factorization. If that
factorization is written with `exp(gamma z^2)`, its `gamma >= 0` and
positive real-axis product would imply `Z(u) >= exp(gamma u^2)`.
Boundedness of Y forces gamma to vanish. Thus PL13 has no missing
Gaussian factor at a fixed source. This argument would not exclude a
new Gaussian factor after loss of the deterministic bound in a later
scaling limit.

Expanding at zero gives `Var Y = 2 sum lambda`. Positive zero-field
diagonal covariances and nonnegative source coefficients make this
variance strictly positive. The root family is therefore nonempty.

For `1 < p < 2`, integration by parts has vanishing endpoint terms:
`t^{-p} log(1+t^2)` behaves as `t^{2-p}` at zero and as
`O(t^{-p} log t)` at infinity. Substitution `s=t^2` gives the beta
integral with parameters `1-p/2` and `p/2`, both positive. The result is

\[
 C_p=\frac{\pi}{p\sin(\pi p/2)}.
\]

The positive product permits Tonelli before fractional-root summability
is known. Independently, symmetry and boundedness give
`0 <= p(u) <= min(B^2 u^2/2, Bu)`. The two pressure Mellin tails are
therefore integrable precisely in the displayed open interval. This
establishes fractional-root summability as a conclusion, not as an
inference from summability of lambda alone. The common compact-parameter
bound also pays the center average. The integral expression in PL16
avoids a continuity or measurable-label assumption for individual zeros.

I reconstructed PL18 in its prescribed order. At a fixed u first write

\[
 F_{Q_1}(u)-F_{Q_0}(u)
 =\int_0^1\frac{dt}{\mathcal V(Q_t)}
       \int_0^u\bar W_{A_t,Q_t}(s)\frac{ds}{s}.
\]

All terms on the right are nonnegative. Integrating against
`u^{-p-1}/C_p` and using Tonelli replaces the u integral above s by
`s^{-p}/p`. The additional `1/s` already present produces
`s^{-p-1}`, with coefficient `1/(p C_p)`. Finite endpoint values of
M_p imply that this production integral is finite. No large-strength
integrable majorant for the unaveraged center Hessian was assumed.
The contribution's first-parameter-derivative bound is also valid:
bounded covariance gives `|partial_t p| <= min(u^2 B B_t, u B_t)`.
It is appropriately not used as a second-center-derivative bound.

For Q=r^2 I the shape tangent for log r is A=I. Thus `dt=dr/r` and
`V=r^3` produce the factor `dr/r^4` in PL19. All real scale endpoints
are covered. These exact density and covariance statements concern
the original model, with no assumption on a critical zero distribution.

## 5. Thermodynamic pressure and the original DLR step: PL20--PL25

The elementary pressure construction is sufficient. For a deleted edge
the interaction in the Gibbs exponent changes pointwise by at most
beta_c. Deleting N_e edges changes a log partition function by at most
`beta_c N_e`, uniformly in its fields. A field-minus-zero-field log
ratio costs at most twice this quantity; the second normalizer cannot
be omitted.

Tiling a side-N cube by side-m cubes when m divides N deletes no more
than `3N^3/m` edges. For raw pressure per site this gives `3 beta_c/m`.
For arbitrary N, the leftover fraction is `O(m/N)` and its raw pressure
is bounded by `log 2 + 3 beta_c + |h|`. Holding h and m fixed, then
sending N to infinity and m to infinity, proves existence of the raw
pressure and hence of phi. Comparing the limiting raw pressure to a
fixed m at h and at zero gives the uniform `6 beta_c/m` bound in PL21.
This is a fixed-h existence proof followed by a bound uniform in h;
it does not exchange an unproved field-dependent limit. Evenness,
convexity and the magnetization bound give all of PL22, including
global 1-Lipschitz continuity and nonnegativity.

The first step of PL23 concerns the original infinite-volume law.
For a source supported in a finite Lambda, DLR gives its conditional
exponential moment as

\[
 Z_{\Lambda}^{\eta}(h)/Z_{\Lambda}^{\eta}(0).
\]

The crossing-edge energy relative to the free Hamiltonian is bounded
by `beta_c |partial_E Lambda|`, independently of exterior eta.
Comparison of both normalizers therefore bounds this conditional
ratio between the free ratio times `exp(+-2 beta_c |partial_E Lambda|)`.
Averaging positive ratios over the actual exterior measure keeps both
bounds. Taking the logarithm only afterwards proves the stated error
for the original source pressure. This is not an identification of a
confined original FK law with a free cell, and no exterior mixing or
boundary response estimate is being silently supplied.

For fixed u,R and fixed ellipsoid, the mesoscopic bookkeeping is:

- Gaussian source tail: after division by L^3, uniformly vanishing
  as R tends to infinity.
- Original-state boundary comparison: `O_beta(R^2 L^2)`.
- Removing the leftover strip's field: `O_R(u m L^2)`.
- Cutting between full cells and detaching the strip:
  `O_R(beta_c (L^3/m+L^2))` for the ratio.
- Replacing a smooth field by a constant in each cell:
  `O_R(u m L^2)` by the l1 source Lipschitz bound.
- Replacing constant-field cell pressures using PL21:
  `O_R(beta_c L^3/m)`.

Choosing integer `m=floor(sqrt L)` makes each displayed error, divided
by L^3, vanish for all sufficiently large real L. Zero-field pressure
of the detached strip cancels in the ratio. Phi's Lipschitz bound pays
the Riemann sum and bounded center shifts, while `phi(ug) <= ug` pays
the final R limit. A fixed nonisotropic Q_* changes only the Gaussian
constants in these finite steps. The change of variables
`y=Q_*^{1/2} z` then cancels its volume factor exactly. This proves
PL23--PL24 at fixed bare u, uniformly in bounded c, with no use of a
critical equation of state.

## 6. Shape squeeze and extended-real density: PL26--PL29

For each fixed Q, comparison to L^2 Q and its fixed-shape thermodynamic
limit gives the global upper bound `F_Q(u) <= P_infinity(u)`. If
`lambda_min(Q) >= r^2`, comparison with r^2 I gives the lower bound.
This proves PL26 even for Q whose largest eigenvalue or aspect ratio
grows arbitrarily faster than its smallest one. No uniform error
constant for the fixed-shape tiling proof is needed: that proof is
used separately for each fixed upper comparison ray, and the resulting
upper bound is universal before the shape sequence is taken.

For fixed positive u the isotropic F increases to P_infinity. Monotone
convergence applies to its nonnegative Mellin integral. After Tonelli,
the substitution `h = u exp(-|y|^2)` contributes
`exp(-p |y|^2)`, not its reciprocal. Its integral is `(pi/p)^{3/2}`.
Multiplication by `1/C_p` gives the coefficient in PL27.

The integral over h>=1 is finite from `phi(h) <= h` and p>1. Thus
the finiteness equivalence PL28 isolates exactly the small-field
endpoint. The density's limit is strictly positive and may be infinite.
The upper bound for every fixed Q follows along its own dilation ray;
the minimum-eigenvalue lower bound then gives all sequences of growing
ellipsoids. If the isotropic limit is infinite, that lower bound alone
proves divergence for every such sequence. No finite-valued squeeze
is invoked in that case.

For PL28a, local absolute continuity of the convex Lipschitz phi gives
`phi(h)=int_0^h m_th(s) ds`, where the derivative is chosen almost
everywhere and is between zero and one. Tonelli gives the factor 1/p
also when either side is infinite. This bypasses both a nonzero-field
Gibbs-state selection and unproved endpoint terms in integration by
parts. Under the explicitly additional PL29 asymptotic, the integrand
near zero is comparable to `h^{r-p-1}`. The stated threshold and the
logarithmic integral divergence at p=r follow, but no rate in L follows.

## 7. Actual nearest-neighbor covariance and local flux: PL30--PL32

Conditioning the source law on all spins except an adjacent pair leaves
the actual edge interaction beta_c and two local fields. Each endpoint
has five other neighbors, so for 0<u<=2 those fields have absolute
value at most `2+5 beta_c`. Writing the four pair weights gives

\[
 \operatorname{Cov}(\sigma_x,\sigma_y\mid\mathrm{rest})
 =4\frac{e^{2\beta_c}-e^{-2\beta_c}}{Z_{\mathrm{pair}}^2}.
\]

The bound `Z_pair <= 4 exp(11 beta_c+4)` yields exactly
`d_beta=(1-exp(-4 beta_c)) exp(-20 beta_c-8)/4`.
The conditional means of both endpoints are increasing in each
exterior spin: changing such a spin increases local fields through
positive couplings, and the two-spin covariance is nonnegative.
Positive association of the exterior marginal makes the covariance
of these two conditional means nonnegative. The total covariance
decomposition therefore proves the lower bound for the unconditional
actual C_h. Merely retaining the conditional covariance without this
second sign check would not suffice.

The Gaussian overlap follows by completing the square:
`|x-c|^2+|x+e_j-c|^2 = 2|x+e_j/2-c|^2+1/2`.
Summing over x and averaging over the center cell is an exact integral
over R^3. This gives `(pi/2)^{3/2} L^3 exp(-1/(2L^2))`.
There are six ordered nearest neighbors and the separation quadratic
form for each is 1/L^2, proving PL31 with its stated factor six.

Restricting the Mellin strength integral to [1,2] gives
`(2^{2-p}-1)/(2-p)`. For r>=1, the exponential factor is at least
`exp(-1/2)`. Finally `int_L^M r^{-3} dr=(L^{-2}-M^{-2})/2`, which
checks every factor in PL32. This is strict when M>L and beta_c>0.
The proved local lower bound has an integrable large-scale tail;
the result does not say that the entire production has finite total
scale integral when the Mellin density limit is infinite.

## 8. Fixed Gamma and the new endpoint comparison: PL33--PL38

Since `Z_norm(z)=Z_bare(z/Gamma_L)`, positive imaginary zero heights
are multiplied by Gamma_L and their inverse squares are divided by
Gamma_L^2. Thus `lambda_bare=Gamma_L^2 lambda_norm`, and the fractional
sum scales by Gamma_L^p. Division by L^3 gives PL33. Applying the proved
monotonicity before dividing at the final scale gives PL34 with the
displayed direction and the ratio `(Gamma_L/Gamma_M)^p`.

For the uniform lower bound, compactness and nonnegativity of the fixed
reference allow `psi(y) <= C_psi exp(-2|y|^2)`. The Gaussian inequality
in the manuscript follows from `|x-c|^2 <= 2|x|^2+2|c|^2`.
Entrywise nonnegative zero-field G then gives

\[
 v_{L,c}\ge e^{-4|c|^2/L^2}C_\psi^{-2}
          \ge e^{-3}C_\psi^{-2}\quad(L\ge2,\ c\in[0,1]^3).
\]

For 0<q<1, subadditivity extends from finite partial sums to the
countable root family and yields `sum lambda^q >= (sum lambda)^q`.
This proves PL35. If, and only as an additional premise, M_p^infinity
is finite, substituting this lower bound into PL33 gives the revised
PL36 with its displayed constant and domain. The former conflict with
the exact Mellin constant C_p and the ambiguity at small L are resolved.

I independently checked the new PL37--PL38. On the positive real axis,
finite products satisfy `prod(1+lambda_j u^2) >= 1+u^2 sum lambda_j`;
monotone passage gives the same for the infinite product. Since
`Var Y=Gamma_L^2 v_{L,c}`, PL35's variance comparison makes the
resulting logarithmic lower bound uniform in c. Its center average
is unchanged. The upper bound is precisely the already proved
`F_{L^2 I}(u) <= P_infinity(u)`. Hence PL37 holds for every L>=2 and
every u>0 simultaneously as an inequality.

This quantifier is essential. It is legitimate subsequently to choose
u depending on L in PL37; no fixed-u thermodynamic convergence rate
or exchange of a joint limit is being asserted. Under the stated
additional bound `P_infinity(u) <= A u^r`, take
`u=(A L^3)^(-1/r)`. The right side of PL37 is then at most one,
provided `L >= (A u_0^r)^(-1/3)`. Exponentiating and solving for Gamma
gives exactly

\[
 \Gamma_L\le \sqrt{\frac{2(e-1)}{v_*}}A^{1/r}L^{3/r}.
\]

The separate requirement L>=2 pays the variance comparison. The case
r=2 is allowed here even though the root Mellin construction used
p<2. If `phi(h) <= A_0 h^r` up to u_0, then for u<=u_0 every
`u exp(-|y|^2)` lies in that interval; integrating yields
`A=A_0 (pi/r)^{3/2}`. This checks the stated sufficient hypothesis.
The direct endpoint bound does not require the possibly divergent
M_r^infinity to be finite. It supplies only an upper growth bound
under an actual small-field estimate, not the estimate itself, a
matching lower bound, or a fixed amplitude.

Conversely, a separately known `Gamma_L asymp L^kappa` and PL17 give
the lower divergence of the normalized fractional root sum when
`kappa p<3`. This does not contradict bounded normalized variance:
q<1 is sensitive to a dispersed tail of small lambda. The numerical
interval `(6/5,3/2)` for `p=3/kappa`, with kappa in `(2,5/2)`, is
correct and is stated only as a possible interface, not hyperscaling.

## 9. Primary-source checks and acceptance limits

I independently opened the following primary sources while reviewing
the current proof:

- Charles M. Newman, *Inequalities for Ising Models and Field Theories
  which Obey the Lee--Yang Theorem*, CMP 41 (1975), 1--9,
  [university-hosted paper](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf).
  Read the finite model and Theorem 1, the Section 2 growth definition,
  and Proposition 2 with its proof. The finite theorem allows
  nonnegative source coefficients, including zero. The factorization
  permits a nonnegative quadratic coefficient and a summable inverse
  square root family. The original-state limit and elimination of that
  coefficient are separately paid in the contribution. I did not adopt
  the paper's field-limit theorem to select a full critical sequence.
- [NIST DLMF 5.12](https://dlmf.nist.gov/5.12), formulas 5.12.1 and
  5.12.3 with their positive-real-part conditions, and
  [NIST DLMF 5.5](https://dlmf.nist.gov/5.5), formula 5.5.3 and its
  exclusion of integer arguments. The parameters used above satisfy
  the stated conditions, and the reflection factor gives the required
  positive Mellin constant.

The accepted results are actual original-model pressure inequalities,
an exact covariance budget, and a full-sequence extended-real scalar
density limit. They are stronger than an algebraic rearrangement of
the earlier interface-energy budget. Their limits of use remain
explicit: no arbitrary interchange of L->infinity and u->0, no
center-mixture field substitution, no unproved Loewner sign for a
covariance deficit, no finite critical Mellin endpoint by declaration,
and no promotion of integrable local flux into critical non-Gaussian
production. PL37 is a valid uniform inequality that can accept a
future pointwise equation-of-state estimate, but that estimate and
the fixed pure-power/full-field selection work remain open.

**Final disposition:** complete nonauthor PASS for the revised frozen
hash in Section 1. No unresolved mathematical correction was found.
No mathematical checker was run or rerun, no frozen author file was
edited, and no other unit was modified.
