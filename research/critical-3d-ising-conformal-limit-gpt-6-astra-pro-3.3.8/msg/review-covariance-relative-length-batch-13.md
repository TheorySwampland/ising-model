# Complete nonauthor review: covariance endpoint and relative information length

Reviewer: audit_base. Date: 2026-10-12 UTC.
Author: audit_scale. Result: **PASS**, with the hypotheses and source
boundaries stated below. No manuscript amendment is requested.

## 1. Frozen object, role and reading scope

The reviewed object is the complete 606-line author manuscript
[work/covariance-relative-length-batch-13.md](../work/covariance-relative-length-batch-13.md),
including all displayed equations RL1–RL39, both calibration examples,
the actual-field application and the final source/scope section.

Frozen manuscript SHA256:
**30ec3d106503991bbcaf2917074d95a56ef75071096ad9589a0d471b75a6f90b**.

The author supplied this hash and an explicit freeze before I began the
complete review. I read the full main in consecutive untruncated ranges
and checked that the file retained this hash afterward. I also read
the complete
[relative-length-attempt-batch-13.md](relative-length-attempt-batch-13.md)
for authorship, discarded approaches and the comparison boundary.

I did not propose, form, or coauthor RL14–RL22 or either calibration.
My separate authorship of the batch-13 homogeneous-cooling manuscript
is unrelated to this proof; HC is not a mathematical premise of RL.
No author calculation or parent's integration check is counted as this
review. I did not modify the RL manuscript.

The adopted batch-12 JI source was checked at the relevant precise
interfaces: JI1–JI4's locally C¹ source and uniform envelope setting;
JI15–JI17 and the complete section-5 proof of the residual estimate;
JI29–JI38's actual Gaussian normalization, positive-envelope passage
and length criterion. This is a scope/applicability check of those
already reviewed inputs. It is not another independent certification
of every earlier JI cumulant, Lee–Yang, strong-S′ or peer ancestor.
The current external-unit audit results are not premises of RL19;
I do not claim a new independent proof review of those other units.

## 2. RL1–RL13: actual score and the fixed narrow Gaussian space

**The actual probability space is retained.** The coefficient maps
are locally C¹ into ℓ¹ in one fixed Ising measure. On every compact
time interval this supplies deterministic bounds for the source and
velocity, sufficient to differentiate the Gaussian convolution.
The noise matrix D is fixed. The derivative of the Gaussian density
therefore gives the actual conditional score in RL5 with the displayed
positive sign. The moving comparator has covariance C_t+D and its
score contains the full derivative of C_t.

The nonnegative source envelope bounds X and V jointly, so the
coordinate sub-Gaussian proxy for U_i is at most H₀+d₊. The union bound
therefore gives
\[
 P(|U_t|>R)\le2m e^{-R^2/(2m(H_0+d_+))}.
\]
With \(\lambda=1/[4m(H_0+d_+)]\), integrating the tail of
\(|U_t|^2\) gives exactly the permissible uniform constant
\(1+2m\) in RL9. No independence between the coordinates is assumed.

The matrix interval is correct:
\[
 d_-I\le C_t+D\le(d_++mH_0)I.
\]
For \(\kappa=d_-/2\), the exponential in
\(\phi_*/\gamma_t\) is at most one, while the determinant ratio is
bounded by \((M/\kappa)^{m/2}\). This is a fixed measure for every
time, however long the interval. It is not a global comparison of
p_t with its matching Gaussian.

For \(u_t=\sqrt{p_t/\gamma_t}\), differentiating both numerator and
denominator gives exactly
\(\partial_tu_t=\frac12(a_t-g_t)u_t\).
Thus its squared derivative in \(L^2(\phi_*dy)\) is at most
\(K_*{\cal R}_D/4\), as claimed.

The time integration is justified. Conditional Jensen gives
\[
 \int p_ta_t^2
 \le E(V_t^{\mathsf T}D^{-1}G_D)^2
 =E(V_t^{\mathsf T}D^{-1}V_t),
\]
using the independent fixed Gaussian noise in the last equality.
Uniform fourth moments and the bounded covariance derivative control
the comparator score in \(L^2(p_t)\). These supply local integrability
of the derivative, and pointwise differentiation plus Minkowski gives
RL13. No differentiability of the envelope array or its defect is
required. Infinite relative length makes the corresponding upper
bound vacuous, as it should.

The Hellinger normalization, its maximum \(\sqrt2\), and
\(\operatorname{TV}\le{\sf H}\) in RL7 are consistent.

## 3. RL14–RL22: endpoint conversion and uniform tails

This is the essential new argument, and its measure conversion is
paid correctly.

For \(\delta=\|C_t-C_s\|_{\rm op}\), the straight-segment
log-determinant estimate and resolvent identity on the fixed positive
matrix interval give
\[
 |\log\det\Sigma_t-\log\det\Sigma_s|
       \le m d_-^{-1}\delta,\qquad
 \|\Sigma_t^{-1}-\Sigma_s^{-1}\|_{\rm op}
       \le d_-^{-2}\delta.
\]
The factors one quarter in
\(\frac12\log(\gamma_t/\gamma_s)\) then give precisely the constant
choice b in RL14. This uses only the two covariance endpoints.

The smallness choice
\(\delta\le\delta_0\le\lambda/(4b)\) ensures
\(2b\delta\le\lambda/2\). The square of the Gaussian square-root
ratio error is integrated under the **actual p_s**, not under
\(\gamma_s\). The factor
\((1+|U_s|^2)^2e^{2b\delta|U_s|^2}\) is bounded using the uniform
\(\lambda\)-exponential moment, with the remaining half exponent
paying the polynomial. Thus RL16 has a constant independent of s,
t and their separation.

The hybrid in RL17 is not generally normalized. Nevertheless
\[
 \widetilde p_{s,t}=p_s e^{2h_{s,t}}
\]
has the tail asserted in RL18, because
\[
 E_{p_s}[e^{2b\delta|U_s|^2}
          1_{\{|U_s|>R\}}]
 \le e^{-(\lambda-2b\delta)R^2}
           E_{p_s}e^{\lambda|U_s|^2}.
\]
The remaining exponent is at least \(\lambda/2\).
This explicitly pays the mismatch between u_s's original Gaussian
denominator and the \(\gamma_t\) measure in the decomposition.
Substitution of p_s for this hybrid without the ratio would have
been a gap; that substitution is not made.

The decomposition RL20 is exact. On the central ball, the inverse
density ratio is bounded by \(e^{R^2/(2\kappa)}\), with determinant
prefactor at most one; its square-root gives RL21's
\(e^{R^2/(4\kappa)}\eta_{s,t}\). On the complement, p_t and the paid
hybrid tails give RL22's \(K e^{-\lambda R^2/4}\).
Consequently the choice
\[
 R^2=\frac{\log(1/\eta_{s,t})}
                {1/(4\kappa)+\lambda/4}
\]
makes both terms powers with exponent
\[
 \alpha=\frac{\lambda\kappa}{1+\lambda\kappa}.
\]
The \(\eta=0\), \(\eta>1\), and large-\(\delta\) cases are correctly
handled separately by a limit or by the universal Hellinger bound.

It follows that RL19 is valid with constants depending only on the
fixed m, H₀, d₋ and d₊. In particular they do not depend on the length
or total covariance variation of the interval. The first estimate
keeps any cancellation in the endpoint \(u_t-u_s\); the second
estimate uses the actual relative length. Neither estimate has proved
that length to be small in the original critical model.

## 4. RL23–RL26: convergence and exact unpaid hypotheses

The sufficient input in RL23 has two independent parts:

1. the actual covariance matrix has a full endpoint limit;
2. the actual relative information length is finite.

They are not consequences of RL19. Under them, its right side tends
to zero uniformly for all \(t\ge s\ge T\) as T tends to infinity.
The nonnegative square roots of p_t are therefore Cauchy in L² with
norm one. This gives a probability-density limit and total variation
convergence.

The unsmoothed laws are uniformly tight by the envelope bound. Every
subsequential limit has the same convolution with \(N(0,D)\), and the
Gaussian characteristic factor never vanishes. This gives uniqueness
of the unsmoothed subsequential limit. Uniform exponential moments
then pay every fixed mixed moment. The argument does not identify a
limiting density for the unsmoothed law.

The comparison with the older full Fisher-length criterion is valid:
the JI37 inequalities are two-sided under this same bounded envelope,
so full Fisher length is finite exactly when the relative length and
the absolute covariance-derivative integral are both finite, up to
fixed constants. Replacing the latter integral by convergence of its
primitive is an implication in the correct direction. Proper
strictness is established separately in the broader Ising class by
section 6, not asserted without an example.

The fixed-ratio grid version retains its necessary stated intraband
covariance condition RL25. Summability of the band relative lengths
controls a late band's relative term, while RL25 controls its endpoint
covariance term. Grid covariance convergence alone is not promoted to
all-real-time convergence.

RL26 agrees with the unit's existing normalizer
\(e^{-|u|^2}\). The previously paid source-envelope construction
does put every fixed finite Schwartz vector and its velocity in
RL1–RL3. The field-level statement is correctly conditional on the
two RL23 inputs for every finite prefix of a countable determining
family, together with the adopted strong-S′ tightness and Schwartz
moment passage. It claims no uniformity as the list grows or D
vanishes. The reference Gaussian gives a variance-one nonzero
witness, not a non-Gaussian witness.

## 5. RL27–RL36: proper strictness on a fixed Ising product space

The construction is a path of linear observables in one unchanged
zero-coupling Ising measure. The disjoint block sizes \(N_n=4^n\)
can be realized on a fixed countable spin set. At integer joining
times the surviving block coefficients agree and both endpoint
derivatives vanish. Thus the locally C¹-into-ℓ¹ requirement is
satisfied even though no global uniform ℓ¹ source norm is claimed.

The product-measure variance of the positive coefficient/velocity
envelope is uniformly bounded. The scalar interpolation a(t) stays
strictly positive and uniformly bounded. The independent normalized
block variables give exactly
\(C_t=\operatorname{diag}(1,a(t)^2)\to I\).
Monotonicity within each interpolation band makes the total covariance
variation equal to
\(\sum_n|a_{n+1}^2-a_n^2|\). Since
\(|a_{n+1}-a_n|=(n+2)^{-1}+(n+3)^{-1}\), this diverges.

The diagonal fixed Gaussian noise is important: it gives exact product
factorization of both p_t and its matching Gaussian. The stationary
Rademacher coordinate contributes zero to both time scores. Therefore
RL31 legitimately reduces the **relative score** to the second
coordinate, despite the full-vector envelope having a nonvanishing
fourth defect.

For the second coordinate, the displayed coefficient and velocity
bounds give
\[
 \sum r_x^2\le K,\qquad
 2\sum r_x^4\le K4^{-n}.
\]
The scalar JI17 input applies to these finite independent-spin sources
with the uniform variance envelope and fixed positive noise. It gives
\({\cal R}_D\le K16^{-n}\) and a summable relative length. It would
not be valid to use a vanishing defect for the entire vector, and the
proof explicitly avoids doing so.

The direct log-cosine calculation has the correct leading coefficient
and a band-uniform \(O_z(4^{-n})\) error. Together with \(a(t)\to1\)
it gives the joint limit \((\sigma_0,G)\). The first marginal is a fair
sign with fourth cumulant −2, so this limiting vector is non-Gaussian.

Finally RL35 differentiates the actual smoothed second-coordinate
variance. Its centered score identity and a uniform fourth-moment
bound imply
\(\sqrt{{\cal J}_D}\ge c|2aa'|\). Hence the full Fisher length
itself diverges, rather than merely a chosen upper bound for it.
This proves proper strictness in the fixed product-Ising class. It
does not establish such a path for the prescribed critical physical
dilation family.

## 6. RL37–RL39: finite energy and square-summable increments

The second calibration again remains in one fixed two-spin product
space. Its covariance is exactly one and its velocity variance is
\((t+e)^{-2}\). The matching Gaussian is stationary, so its relative
and full scores coincide. Conditional Jensen gives the displayed
\(1/[v(t+e)^2]\) information bound. Thus relative energy is finite and
the information tends to zero.

At angles \(k\pi/2\) the fourth moment is 1; at the shifted
\(\pi/4\) angles it is 2. Both occur at arbitrarily large times.
The laws and their fixed Gaussian convolutions are distinct, so
there is no limiting law. This refutes a generic energy-only
replacement while retaining constant covariance.

The consecutive-grid Hellinger estimate has the correct one-half
factor for RL7's convention and integrates to the logarithm in RL39.
It is \(O(n^{-1})\), so its squares are summable. Choosing the nearest
grid point to each target-angle time gives bounded time error and
vanishing angle error, because \(\vartheta'(t)\to0\).
The same two different limits therefore survive on every such fixed
ratio grid. This example supplies no counterexample to any unproved
specific critical Ising dilation estimate.

## 7. Decision and boundary

All RL1–RL39 assertions pass under their stated assumptions. No
correction to the frozen manuscript is required.

The new content is the endpoint covariance/relative-square-root
estimate, its conditional convergence criterion, and the two
calibrations. The complete covariance derivative remains inside the
Gaussian score. No energy-to-length upgrade or Gaussian-residual
smallness has been smuggled into the original critical application.

The actual normalized covariance convergence and finite relative
length for the critical model remain unproved. Consequently this PASS
does not certify the original pure power, constant amplitude,
non-Gaussian full field, or OS/Möbius conjunction. It also does not add
a fresh independent vote to the JI or external peer ancestors.

Final checked manuscript hash remains
**30ec3d106503991bbcaf2917074d95a56ef75071096ad9589a0d471b75a6f90b**.

