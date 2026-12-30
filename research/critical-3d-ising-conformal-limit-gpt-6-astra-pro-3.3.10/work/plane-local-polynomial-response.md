# Fixed-range plane spin polynomials have vanishing normalized response

**Unit:** Ising 3.3.10. **Batch:** 18, 2026-10-12 UTC.  
**Author:** Lacia / `/root/survey_recent`.  
**Status:** accepted [independent noncontributor review](../msg/batch18-local-polynomial-review.md), with complete author readback. Only this status sentence changed after the reviewed mathematical freeze; exact identities are in the [batch scope](../msg/review-batch18-scope.md). The complete original problem remains open.

## 0. Result and relation to the existing plane interface

The local plane-pair obstruction extends to every finite sum of fixed-range
plane spin monomials, with arbitrary signs, mixed degrees, and local
counterterms. The range is a fixed number of lattice spacings. The number
of terms and all coefficients may depend arbitrarily on the mesh.

There are two ingredients. First, in any Gibbs state of the same finite
nearest-neighbor interaction, the ordinary variance of the **entire**
polynomial controls the sum of its squared aggregated nonconstant
coefficients. An anchor-block argument prevents higher-degree or exterior
terms from canceling the particular coefficients used in this bound.
Second, two applications of the existing recursive Ising inequality M12
bound the response of any even plane monomial by two bulk-to-plane source
attachments. Their number is bounded when the microscopic range is fixed.

For compact smooth bulk sources a fixed positive physical distance from
the plane, the original sampled one-bump second-moment premise M0 and MMS
therefore give

\[
 \frac{|\operatorname{Cov}_\mu(\tfrac12(U_a-\theta U_a)
                 (V_a-\theta V_a),W_a)|}
      {\sqrt{\operatorname{Var}_\mu W_a}}
 \le C_{r,\beta_c,f,g,Q,\eta}\,\mathfrak M^2\frac{q_a^2}{a},
 \qquad q_a=\frac{a^3}{|b_a|}.
 \tag{PL1}
\]

Here every monomial lies in a fixed bounded physical plane patch Q and
has lattice diameter at most the fixed r. The target choice
`b_a=c_Phi a^(3-Delta)`, with `1/2<Delta<1`, makes the right side a
constant times `a^(2 Delta-1)`, hence zero in the limit.

Peer CC already proves its actual conditional-covariance sign and positive
finite-reveal lower bound for nonnegative bulk sources and **all
nonnegative even plane polynomials**.
That broad polynomial sign is not new here. This note supplies an upper
bound for its normalized witness on the fixed-range subclass, including
arbitrary signed coefficients, signed bulk sources, and mixed-degree
counterterms. It extends the local finite-energy argument of LP; QR
already provides a stronger range-independent variance constant in the
purely quadratic class. No general literature priority is asserted for
finite-range polynomial variance estimates or for M12.

## 1. Polynomial class and simultaneous variance theorem

Let

\[
 P=\{0\}\times\mathbb Z^2,\qquad
 \theta(x_1,x_2,x_3)=(-x_1,x_2,x_3).
 \tag{PL2}
\]

Fix an integer r >= 1. For this section, let mu be any Gibbs state on
`Z^3` for the zero-field nearest-neighbor Ising specification with fixed
finite coupling `beta>=0` on each physical NN edge. It need not be
translation invariant, reflection invariant, extremal, or spin-flip
symmetric. In particular the result holds for every finite convex mixture
of Gibbs states sharing this same specification. Correlation and
reflection inputs will be used only after returning to the prescribed
critical free state in Section 3.

Reduce each product by `sigma_i^2=1`, aggregate identical subsets, and
write the unique squarefree expansion

\[
 W_\alpha=\alpha_\varnothing+
       \sum_{A\in\mathcal F}\alpha_A\sigma_A,
 \quad \sigma_A=\prod_{i\in A}\sigma_i,\quad
 \varnothing\ne A\subset P,\quad
 \operatorname{diam}_\infty A\le r.
 \tag{PL3}
\]

The collection F is finite and contains distinct sets. All coefficients
are deterministic and real; zero aggregate coefficients may be removed.
Terms of different degrees occur together in this same W. Set

\[
 n_r=(2r+1)^2,\qquad L_r=3r+2,\qquad
 c_{r,\beta}=L_r^{-2}e^{-12\beta n_r}>0.
 \tag{PL4}
\]

**Theorem PL-A.** Uniformly in the finite support, the coefficients, and
the chosen Gibbs state of the specified interaction,

\[
 \boxed{\quad
  \operatorname{Var}_\mu W_\alpha
       \ge c_{r,\beta}\sum_{A\in\mathcal F}\alpha_A^2.
 \quad}
 \tag{PL5}
\]

Thus a nonzero aggregated nonconstant polynomial has positive actual
variance. The norm on the right is taken **after** all reductions and
cancellations. The constant is deliberately coarse and depends strongly
on r. This note uses r fixed and claims no useful diverging-range
conclusion from PL5.

## 2. Proof of PL5: anchor blocks and exact coefficient retention

Choose the lexicographically least vertex x(A) of every A as its anchor.
For each active anchor x use the square plane block

\[
 B_x=\{(0,x_2+i,x_3+j): |i|,|j|\le r\}.
 \tag{PL6}
\]

Every admissible monomial containing x lies wholly in B_x. Color anchors
by `(x_2 mod L_r,x_3 mod L_r)`. In one color, distinct centers differ by
at least L_r in one plane coordinate, so their blocks are separated in
that coordinate by at least `L_r-2r=r+2`. Consequently the blocks are
disjoint, no physical NN edge joins them, and no monomial of diameter at
most r meets two of them. Only finitely many blocks are selected.

Condition on **all three-dimensional spins outside the union** of these
blocks. For almost every exterior configuration xi, the finite DLR
kernel on the union factors into the actual kernels nu_x^xi on the
individual blocks. This is conditional independence under the original
interaction; it makes no assumption of unconditioned block independence
or of uniqueness of an infinite half-space Gibbs state.

Every original monomial either misses the blocks or meets exactly one.
With the exterior fixed, there are therefore block functions satisfying

\[
 W_\alpha=C(\xi)+\sum_x f_x(\sigma_{B_x};\xi),\qquad
 \operatorname{Var}(W_\alpha\mid\xi)
       =\sum_x\operatorname{Var}_{\nu_x^\xi} f_x.
 \tag{PL7}
\]

Expand each f_x in the counting Walsh basis on its finite block:

\[
 f_x(s;\xi)=\sum_{D\subset B_x}b_{x,D}(\xi)\prod_{i\in D}s_i.
 \tag{PL8}
\]

If x(A)=x, then

\[
                       b_{x,A}(\xi)=\alpha_A.
 \tag{PL9}
\]

Indeed, a different monomial A' could contribute to this coefficient only
if `A' intersect B_x=A`. It would then contain x, since x belongs to A.
The range condition would force all of A' into B_x, so A'=A. This also
excludes contamination by higher-degree monomials whose extra vertices
were conditioned outside the block. Lower-degree terms cannot restrict
to A unless they already equal A. Thus PL9 holds simultaneously for
all degrees and all exterior configurations.

For completeness, let I_x be the number of NN edges with both endpoints
in B_x. There are `6 n_r-2 I_x` edges from B_x to its exterior, counted
once each. The absolute value of its conditional Ising exponent is at
most

\[
 \beta\big(I_x+6n_r-2I_x\big)\le6\beta n_r.
 \tag{PL10}
\]

Each of the `2^n_r` configurations thus has conditional probability at
least `2^(-n_r) exp(-12 beta n_r)`. Let u_x be the uniform counting
probability on the block. For every real block function f,

\[
 \begin{split}
 \operatorname{Var}_{\nu_x^\xi} f
   &=\inf_{d\in\mathbb R}E_{\nu_x^\xi}(f-d)^2\\
   &\ge e^{-12\beta n_r}\inf_{d\in\mathbb R}E_{u_x}(f-d)^2\\
   &=e^{-12\beta n_r}\sum_{\varnothing\ne D\subset B_x}b_D^2.
 \end{split}
 \tag{PL11}
\]

The last equality is finite counting orthogonality. The actual
conditional law has not been replaced by a uniform law. Combining
PL7, PL9, PL11 and total variance gives, for each anchor color c,

\[
 \operatorname{Var}_\mu W_\alpha
  \ge e^{-12\beta n_r}
      \sum_{A:\,x(A)\text{ has color }c}\alpha_A^2.
 \tag{PL12}
\]

Sum these L_r^2 inequalities and divide by L_r^2 to prove PL5. The
same full variance occurs on every left side; variances of separate
homogeneous degrees were never added.

A finite convex mixture of Gibbs states for the same specification is
again a Gibbs state: the DLR test-function identity is linear in the
state. Its conditional kernel on this finite union is consequently the
same finite kernel, with the same factorization and density bound.
This proves the asserted mixture scope even when a latent phase creates
unconditioned long-range dependencies. It does not cover mixtures of
different interactions. The same finite-block proof applies in a finite
volume with any fixed boundary condition when the selected blocks are
contained in that volume. No volume limit is needed for PL5. QED.

## 3. Exact monomial covariance bound from the existing M12

From now on let `mu=mu_(beta_c)^f` be precisely the prescribed infinite
zero-field critical free state. Write

\[
 G(i,j)=\mu(\sigma_i\sigma_j),\qquad
 G_B=\mu\sigma_B,\qquad G_\varnothing=1.
 \tag{PL13}
\]

For any finite even set A in P and vertices x,y off the plane, define
`C_(x,y)(A)=Cov_mu(sigma_x sigma_y,sigma_A)`. Repeated x=y is allowed.
For `|A|>=2`, the following exact bound holds:

\[
 \boxed{\quad
 0\le C_{x,y}(A)
   \le\sum_{\substack{i,j\in A\\i\ne j}}
            G(x,i)G(y,j)G_{A\setminus\{i,j\}}.
 \quad}
 \tag{PL14}
\]

**Proof and source scope.** M12 is the recursive inequality, for every
even list of labels, including repeated labels,

\[
 \mu\prod_{k=1}^{2m}\sigma_{z_k}
  \le\sum_{j=2}^{2m}G(z_1,z_j)
                    \mu\prod_{k\ne1,j}\sigma_{z_k}.
 \tag{PL15}
\]

Its finite-current proof is given in full in M Section 3. Apply it first
to the ordered list x,y,A, preserving the term which pairs x with y:

\[
 \mu(\sigma_x\sigma_y\sigma_A)-G(x,y)G_A
       \le\sum_{i\in A}G(x,i)\mu(\sigma_y\sigma_{A\setminus\{i\}}).
 \tag{PL16}
\]

Apply PL15 a second time to each even list `y,A without i`. This gives
the right side of PL14. The lower bound is the second Griffiths
inequality for even sets, whose finite-current proof is included in GG
Section 2: at fixed labelled combined current, feasible prescribed
first-color boundaries have the same cycle-space coloring count; the
boundary A symmetric-difference B is always feasible, whereas A may not
be. Hence `Z_A Z_B<=Z_(A triangle B) Z_empty`, which is precisely the
needed covariance sign. These finite inequalities pass through the
free-box limit with all labels fixed. Duplicate x=y gives a zero
covariance and is already allowed by M12; no distinct-label theorem is
being applied across a diagonal. This proves PL14 in the original
state, before any mesh limit. QED.

For odd A the covariance is exactly zero by spin-flip symmetry. For
A empty it is also zero. Even residual moments in PL14 satisfy
`0<=G_(A without {i,j})<=1`: positivity follows from the current
expansion M10 and the upper bound from the pointwise spin product bound.
The retained moment in PL14 can be useful; no full Wick expansion or
factorial constant is needed here.

## 4. The literal reflected-source cylinder and signed coefficients

Let U and V be finite real linear spin sources strictly in `{x_1>0}`,
and set

\[
 \begin{split}
 U=\sum_xu_x\sigma_x,\qquad V=\sum_yv_y\sigma_y,\qquad
 B_{UV}=\tfrac12(U-\theta U)(V-\theta V),\\
 F_U(i)=\sum_x|u_x|G(x,i),\qquad
 F_V(i)=\sum_y|v_y|G(y,i).
 \end{split}
 \tag{PL17}
\]

For every plane-measurable finite polynomial W, reflection symmetry and
`theta W=W` give the exact cylinder identity

\[
 \operatorname{Cov}_\mu(B_{UV},W)
  =\operatorname{Cov}_\mu(UV,W)
       -\operatorname{Cov}_\mu(U\,\theta V,W).
 \tag{PL18}
\]

For an even monomial A, both `C_(x,y)(A)` and `C_(x,theta y)(A)` lie
between zero and the **same** right side of PL14. Indeed, for a plane
vertex j reflection gives `G(theta y,j)=G(y,j)`. The absolute difference
of two numbers in `[0,t]` is at most t. Taking absolute source
coefficients after this elementary comparison yields

\[
 \begin{split}
 |\operatorname{Cov}_\mu(B_{UV},\sigma_A)|
    &\le T_A(U,V),\\
 T_A(U,V)
    &:=\sum_{\substack{i,j\in A\\i\ne j}}
               F_U(i)F_V(j)G_{A\setminus\{i,j\}}\\
    &\le |A|(|A|-1)\,\sup_{i\in P}F_U(i)\,
                              \sup_{j\in P}F_V(j).
 \end{split}
 \tag{PL19}
\]

For odd A the left side is zero because B_UV is spin-flip even. Constants
also give zero. The elementary common-interval bound in this derivation
avoids a factor two; the coarser factors in the earlier LP and QR bounds
remain valid and those manuscripts are not being amended.

Thus, putting T_A=0 for odd A and using PL5 in the critical state,

\[
 \begin{split}
 \frac{|\operatorname{Cov}_\mu(B_{UV},W_\alpha)|}
      {\sqrt{\operatorname{Var}_\mu W_\alpha}}
 &\le c_{r,\beta_c}^{-1/2}
       \frac{\sum_{A\in\mathcal F}|\alpha_A|T_A(U,V)}
            {(\sum_{A\in\mathcal F}\alpha_A^2)^{1/2}}\\
 &\le c_{r,\beta_c}^{-1/2}n_r(n_r-1)
       \sup_P F_U\,\sup_P F_V\,
       \frac{\|\alpha\|_1}{\|\alpha\|_2}.
 \end{split}
 \tag{PL20}
\]

This is a deterministic-coefficient bound for the actual centered
covariance and the variance of the full mixed polynomial. Odd terms and
other local counterterms have not been discarded from its denominator.
When every nonconstant coefficient is zero, W is constant and its
covariance is zero; no quotient with zero variance is taken.

## 5. Fixed physical patch and the original sampled mesh bound

Use precisely the original mesh set `mathcal A subset (0,1]`, nonzero
real b_a, and M0: for one fixed nonnegative Schwartz function rho_0
with `rho_0>=1` on `[-2,2]^3`, assume

\[
 \sup_{a\in\mathcal A}
 \mu\left(b_a\sum_x\rho_0(ax)\sigma_x\right)^2
      \le\mathfrak M<\infty,
 \qquad q_a=a^3/|b_a|.
 \tag{PL21}
\]

Fix real `f,g in C_c^infinity({x_1>0})` whose supports are at normal
physical distance at least eta>0 from P. Put
`U_a=b_a sum_x f(ax) sigma_x`, and similarly define V_a with g.
GG10, or the explicitly bulk-to-plane version LP16--17, gives at every
sufficiently small mesh in this same set

\[
 \begin{split}
 \sup_{x:\,f(ax)\ne0,\ i\in P}G(x,i)
       &\le C_\eta\mathfrak M\,a^6/b_a^2,\\
 \sup_{i\in P}F_{U_a}(i)&\le C_{f,\eta}\mathfrak M q_a,
 \qquad
 \sup_{i\in P}F_{V_a}(i)\le C_{g,\eta}\mathfrak M q_a.
 \end{split}
 \tag{PL22}
\]

The same first bound applies to g's support. For clarity about the
adopted input, GG10 counts source pairs inside the M0 platform to get
`chi(floor(1/a))<=C M a^3/b_a^2`. It then applies the actual MMS axis
comparison at `m=floor(c_eta/a)<=floor(1/a)` and monotonicity of chi.
The resulting distance bound holds for all displacements with norm at
least eta/a, not only reflected copies inside one cap. Finally the
fixed compact source has `sum_x |f(ax)|<=C_f a^(-3)`. These are the
existing sampled-mesh estimates, with no new pointwise power assumption
and no interpolation to an unobserved mesh.

Let every vertex in every A of F_a have its physical location in one
fixed bounded plane patch Q. There are at most `C_Q a^(-2)` possible
anchors. For an anchor x, each admissible A is a subset of B_x which
contains x, so there are at most `2^(n_r-1)` choices. Consequently

\[
 N_{\mathrm{eff}}(\alpha_a):=
       \frac{\|\alpha_a\|_1^2}{\|\alpha_a\|_2^2}
    \le |\mathcal F_a|
    \le 2^{n_r-1}C_Qa^{-2}.
 \tag{PL23}
\]

Insert PL22--23 into PL20 to prove PL1. All source sums and the
polynomial support are finite at each fixed a. No assumption bounds the
sizes or relative signs of the deterministic coefficients. Centering,
an overall mesh-dependent normalization, or adding arbitrary local
lower-degree counterterms leaves the conclusion valid for the resulting
aggregated polynomial.

Under the additional fixed pure-power choice from the original target,

\[
 b_a=c_\Phi a^{3-\Delta},\quad c_\Phi>0,\quad \tfrac12<\Delta<1,
 \qquad \frac{q_a^2}{a}=c_\Phi^{-2}a^{2\Delta-1}\longrightarrow0.
 \tag{PL24}
\]

M0 remains an explicit premise. This calculation establishes neither
the existence of that normalization nor its nonzero two-point limit.
If M0 was available only on a selected mesh sequence, the conclusion
stays on that same sequence.

## 6. Conditional interpretation, local functions, and precise limits

The proof so far concerns the literal finite cylinder B_UV. It needs no
infinite half-space conditional product theorem. If the original
full-plane conditional-product input used in CC14--16 and LP is adopted,
then, with `mathcal B=sigma(sigma_i:i in P)` and pi its marginal,

\[
 E_\mu[B_{UV}\mid\mathcal B]
       =\operatorname{Cov}_\mu(U,V\mid\mathcal B)=v_{UV}.
 \tag{PL25}
\]

The plane covariance and ordinary plane variance in PL1 are then exactly
those in CC25--26. For nonnegative sources and nonnegative coefficients
on even monomials, CC24 bounds each original finite positive reveal sum
by the full response `-Cov_pi(v_UV,W)`. PL1 therefore also forces those
normalized finite lower witnesses to zero within this fixed-range
class at PL24's exponent. Arbitrary signed polynomials do not have the
nonnegative CC reveal summands, and no such sign claim is made for them.

Every function of finitely many Ising spins has an exact finite Walsh
expansion. Hence a finite sum of arbitrary local plane functions, each
depending on a neighborhood of lattice diameter at most r, falls under
PL3 after aggregation. If neighborhoods were described by radius R,
one may use the fixed diameter bound r=2R. This includes mixed-degree
local renormalization terms without requiring a separate variance
comparison for each homogeneous degree.

The range condition belongs to the actual monomials after squarefree
reduction, not merely to the notation used to write W. A nonlinear
function of a macroscopic plane spin sum can generate widely separated
monomials and need not belong to this class. Growing ranges, growing
physical patches, and suitable nonlocal probes remain outside the
conclusion. The much better range behavior of the quadratic QR theorem
is retained; this coarse fixed-r proof does not replace it.

All denominators here are ordinary variances under the original spin
state or its plane marginal. They are not original cap OS norms,
retained Gram norms, or signed stress response norms. PL1 does not
upper-bound `Var_pi(v_UV)` or exhaust its nonlinear predictors. It
does not provide a positive GG14 Gram discrepancy, a positive MH
restoration mass, an original CS33 bound, or a Gaussian limit.

The original fixed pure-power normalization, full real-mesh field and
mixed-moment limits, non-Gaussian amplitude, scalar OS axioms and
clustering, separated-point smooth kernels, exact Riesz normalization,
and finite-image conformal covariance remain unpaid. This batch closes
one local witness class; it does not solve or refute that original
problem.

## 7. Sources, overlap check, and formation scope

* Owned [M](moment-transfer.md), exact blob
  `7bb8d3ce97680dc8e090ef863e077c9bf85d811e`: all 250 LF personally
  read, including the complete finite-current argument M10--13.
  PL14 uses the intermediate recursion M12 twice, not an inference
  obtained by subtracting terms from a final full Wick bound.
* Owned [GG](gaussian-gram-response.md), exact blob
  `c76f36b4690670c1ac5b336ea7e867b38ff65cb5`: full manuscript read in
  the preceding batch; Sections 1--2 and the GG10 proof in Section 3
  reread for this derivation. The
  adopted scope is the arbitrary-even-set finite-current GKS argument
  preceding GG7, the prescribed state and M0, and GG10's same-mesh MMS
  distance bound. No higher-dimensional triviality theorem is imported.
* Published [LP](https://github.com/TheorySwampland/ising-model/blob/59193a54b7b9fb042aa778fd6536368c4e1a6759/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/plane-bond-response-bound.md),
  blob `a0f2e7c08cca11b35589b43b4904a01f833418d0`: author formation
  and full accepted independent review were personally read. LP's
  actual finite-block residual method and cylinder-first presentation
  are the immediate antecedents. This batch changes no LP statement.
* Published [QR](https://github.com/TheorySwampland/ising-model/blob/7ff512d8cf5a69fa91b8282a1420848d311578e8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/plane-pair-coercivity.md), final status-only blob
  `a9567a4a5df502e379255cda5002241024ddaebe`: authored and frozen in
  the preceding batch; the complete independent review was read and
  accepted before this derivation. QR is used for comparison of scope,
  not as an additional premise in the proof of PL5 or PL14.
* Peer [CC](https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/conditional-cumulant.md),
  blob `0f31bc91afb452a16bf23c863f7caef3dbb7d0ac`: full body read
  during LP formation; Sections 1, 6--7 and 9--10 reread for the exact
  overlap check here. For nonnegative bulk sources, CC3 and CC24 already
  include general finite nonnegative even plane polynomials. CC27--30 give quadratic upper
  variance bounds and CC41 a uniform induced-matching variance and
  likelihood cost. They do not by themselves supply PL5 for the full
  signed mixed polynomial or the fixed-range standardized upper bound
  PL1. The optional conditional interpretation PL25 retains CC's
  stated conditional-product dependency and does not re-certify its
  more distant ancestors.

M and GG are unchanged from the initial read baseline
`caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c`; their exact identities
were checked again locally in this batch. The existing peer CC proof
was used read-only. No modification to another unit was made.

Root requested the fixed-range local-polynomial follow-up and the
explicit mixed-degree, M12, mixture, and CC-scope checks. This author
formed the anchor-block coefficient-retention proof and the two-step
M12 response derivation above. They extend existing elementary
ingredients; no new general correlation-inequality method is claimed.
Independent review must cover the actual proof and exact manuscript
identity before this pending status is changed.

There were no new enumeration programs, floating-point experiments,
Monte Carlo runs, or reruns of old checkers. The conclusions are the
displayed finite DLR, polynomial, and correlation estimates. This
author made no remote write and wrote only this assigned new manuscript
inside Ising 3.3.10.
