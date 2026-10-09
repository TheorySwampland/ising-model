# Independent review of the revised spectral/DCP scale obstruction

Ising 3.3.5, batch 24. Reviewer: `spectral_review24` (`/root/spectral_review24`).
This is a nonauthor, nonblind mathematical review. The reviewer did not develop
either frozen author manuscript, propose the new amplitudes, or supply an
author-side repair. The parent/root and `response_frontier22` are development
participants and are not counted as independent reviewers.

The prescribed three-dimensional critical nearest-neighbor, zero-field Ising
free-state problem and its non-Gaussian conformal full-scale-limit goal remain
**OPEN**. This review concerns an explicitly delimited necessary-condition
nonimplication. It is not an actual-Ising counterexample or a closure of the
original task.

## 1. Verdict, frozen objects, and adoption boundary

**PASS for the revised supplement's analytic claims DC1–DC32, with the exact
selective base dependencies specified below. NO blanket whole-file PASS for
the base manuscript.** The base's claim that the only unpaid relation is
precisely joint two-/four-point structure is rejected. The supplement correctly
withdraws it, proves two concrete failures of the old amplitudes, and states
the more limited conclusion that its enlarged, explicitly listed package does
not force the required scale intersection.

I read both author files in full and independently recalculated the adopted
proofs. Their identities, checked before the review and again at completion,
are:

| Role | Frozen author body | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- | --- |
| Selective lemma dependency and historical old example | `batch23-scale-frontier.md` | 36,458 / 888 | `58f960f8dba80f64bf4cf314530e68abdc9cb0a1563b8f04fc8e4a3aa95a5ead` | `232475dd23f00f5977aa6a846a1a43f6fd1c0749` |
| Primary replacement result | `batch23-scale-frontier-dcp-supplement.md` | 28,777 / 681 | `94e61212234e19e58329b470f4f87ac983b9a680bdfccc684b4f4e5be7fc3514` | `84115967f9a00d9442fef6a3bd15119eb040ed82` |

The adopted covariance is DC5, with
\(T_n=3^n\), \(m_n=e^{-2T_n}\), and \(a_n=e^{-T_n/2}\).
Its masses, amplitudes, background and normalizing constant are fixed before
the observation radius varies. The old amplitudes \(e^{-T_n}\) occur only in
the historical example and the failure calculation in supplement Section 3.
They must never be substituted back into the revised result.

The following distinctions are part of this verdict, rather than optional
presentation advice:

1. SF6–SF18, their proofs, the associated normalized logarithmic derivative
   argument, and the source center/cosh comparisons are accepted as lemmas
   for DC5. The proofs use positive summable mass measures, not the old special
   amplitudes. The definition of the covariance itself is replaced by DC5.
2. Old SF19–SF20 are accepted only for the OLD amplitudes and only where the
   old-example failure calculation calls for that profile. Old bounded-H
   conclusions SF23–SF27 are not conclusions about DC5.
3. The positive-transform arguments of base Section 6 are valid proof
   mechanisms; supplement Section 7 supplies the correct new normalizer,
   cutoff, record guard intervals, special profile and gap calculation.
4. The base's optional sign-Gaussian discussion is not needed or imported as
   a DCP-compatible four-point realization. No constructed K is an asserted
   cumulant of either the Gaussian or the sign-Gaussian field.
5. In particular, the two base scope passages at LF77–79 and LF841–847 do
   not receive approval as current scope conclusions. The first explicitly
   overstates exhaustiveness; the closing passage must not be reused to
   suggest that all further pure two-point obstructions have been excluded.
   The author-written replacement scope is supplement Sections 1 and 8.

No missing mathematical lemma was silently supplied to alter an author claim.
The calculations below are the independent verification of the frozen claims.
There is no requested mathematical correction to DC1–DC32. The remaining
publication task is to preserve this explicit adoption boundary.

## 2. Base lemmas: why the constants survive the changed amplitudes

### 2.1 Existence, spectral density, axial moments and reflection positivity

For \(0<m\le e^{-6}\), the massless diagonal Green integral is a uniform
dominating constant in three dimensions because
\(\omega(k)\asymp |k|^2\) on the fixed torus. Both amplitude sequences have
finite positive total mass. Thus the resolvent series and background converge
uniformly in position, the new Z is finite, and normalization gives
\(G(0)=1\), \(0\le G\le1\). Tonelli gives one positive integrable Fourier
density of mass one. Its value at the single point \(k=0\) may be infinite;
there is no zero-frequency atom introduced by this representation. Dominated
convergence, applied to the fixed mass measure, gives \(G(x)\to0\).

The three spectral inequalities in SF8–SF9 were independently checked:
coordinate monotonicity follows from the dispersion; the derivative of
\(t^2/(m^2+2(1-\cos t))\) has the sign of
\(m^2+2(1-\cos t)-t\sin t\), which is nonnegative on \([0,\pi]\);
and the trigonometric addition identity gives
\(\omega(q)\le\omega(\|q\|_1e_1)\) when \(\|q\|_1\le\pi\).
The white term preserves the required inequalities. Passing through positive
partial sums avoids unjustified differentiation of an infinite series. The
right limit of \(t^2h(te_1)\) at zero is indeed zero by domination by the finite
total mass measure. The ordinary Fourier infrared bound also survives with a
fixed changed constant.

The one-dimensional resolvent coefficient
\(e^{-|r|\kappa}/(2\sinh\kappa)\) solves the exact difference equation, with
the correct onsite jump and normalization. It gives both the axial positive
exponential mixture and a positive rank-one reflected kernel after transverse
Fourier transformation. Site reflection uses exponent \(x_1+y_1\); bond
reflection uses \(x_1+y_1-1\). The extra bond factor is positive. The white
covariance contributes a positive kernel on the fixed site plane and zero
across a bond plane. Positive sums and positive mass integrals therefore
preserve both forms of covariance reflection positivity.

The claimed Gaussian field realization is also valid. For a finite positive
half-space vector its joint covariance with its reflected copy has blocks
\(\begin{pmatrix}A&B\\B&A\end{pmatrix}\), with \(B\succeq0\) and
\(A-B\succeq0\). The common-plus-independent Gaussian construction gives
the conditional-square formula for every bounded complex test function.
Boundary sites can yield singular matrices but do not invalidate that
construction. This proves Gaussian reflection positivity and no Ising DLR law.

### 2.2 Uniform axial estimates, MMS and the background

In the transverse resolvent integral, both \(\kappa_m(p)\) and
\(2\sinh\kappa_m(p)\) are uniformly comparable to
\(s=(m^2+|p|^2)^{1/2}\). For the upper bound, radial integration reduces to
\(\int_m^\infty e^{-crs}\,ds\). For the lower bound the disk corresponding
to \(s\in[m,m+1/r]\) is inside the transverse torus even at \(r=1\).
Consequently the constants in SF12 are uniform in every allowed m and r.

The heat-kernel proof of both MMS directions is valid. A log-concave sequence
with interval support has nonnegative ordered Toeplitz two-by-two minors;
Cauchy–Binet and convergent finite truncations preserve these minors under
convolution. The difference of two independent Poisson variables consequently
has a symmetric log-concave mass function \(P_t\). Its decreasing adjacent
ratios imply
\(P_t(a)P_t(b)\ge P_t(0)P_t(a+b)\). Applying this twice and using coordinate
monotonicity gives the two product-kernel comparisons. Integration against
\(e^{-m^2t}\,dt\) preserves their directions. The proof additionally supplies
the coordinate monotonicity later needed to discard unselected terms in DC2.

The background integral in SF13a is uniformly comparable to \(r^{-2}\) for
all integer \(r\ge1\). Its lower constant may contain
\(1-e^{-Cm_*}>0\); that is a fixed small number, not a radius-dependent loss.
Combining this fact with MMS gives the full-space lower envelope. Summability
of the new amplitudes gives the upper envelope. Thus the changed weights do
not destroy either \(c(1+|x|)^{-2}\le G(x)\) or
\(G(x)\le C(1+|x|)^{-1}\).

### 2.3 Exact source quantities on the full real mesh

The Poisson-summation formula retains its \(R^3\) prefactor. Dividing its
images by the nearest Gaussian bounds their sum uniformly for every real
\(R\ge1\). For one mass, the substitution \(p=Rk\) leaves the integral
\(\int e^{-c|p|^2}/((mR)^2+|p|^2)\,dp\). The fixed annulus
\(1/2\le|p|\le1\) is in every scaled torus; its lower bound and the two
regimes \(mR\le1\), \(mR\ge1\) prove uniform SF15.

Positive integration then gives DC6 for the actual sums, not substitute
normalizers:

\[
\lambda_R\asymp\Lambda(R),\qquad
V_R\asymp R^3\Lambda(R),\qquad
\Lambda(R)=1+R+\sum_n a_n\min(R^2,M_n^2).
\]

Every term of \(\Lambda\) is increasing and has ratio at most \(b^2\).
Hence \(D=V^2/R^3\asymp R^3\Lambda^2\) has lower ratio
\(C_D^{-1}b^3\) and upper ratio \(C_Db^7\), with one fixed \(C_D\) for all
\(R,b\ge1\). This is the origin of the exponent seven. It is not an assertion
that the pointwise logarithmic derivative of D is at most seven.

The exact Fourier inequalities \(\lambda_{bR}\le b^3\lambda_R\) and
\(V_{bR}\le b^6V_R\) also hold, because the Poisson image series decreases
termwise after removal of its prefactor. The position-space lower
monotonicities use \(G\ge0\). Both normalizers are positive Laplace
transforms in \(R^{-2}\), with the actual lattice energies and one G.
Polynomial-times-Gaussian domination bounds every fixed source derivative by
the normalizer at \(\sqrt2R\); the exact Fourier inequalities close all
normalization and reciprocal derivative bounds. The center maximum follows
from positivity of \(\widehat w_Rh\); the lower cosh comparison follows by
pairing z and -z. All these statements are uniform over the entire real
source mesh. Changing Z changes fixed constants only.

## 3. The old example really fails the missing necessary inequalities

Both corrections in supplement Section 3 pass independent recalculation.
Plancherel and the radial identity give
\(\sum_xQ_m(x)Q_l(x)\le C/(m+l)\). The background has finite squared norm
because the double integral of \((m+l)^{-1}\) over its finite mass square is
finite. For old amplitudes \(b_j=e^{-T_j}\), each diagonal mass contribution
has size \(b_j^2/m_j=1\). All off-diagonal contributions are summable because
\(\sum_{j<k}e^{T_j-T_k}<\infty\).

If \(M_N\le R<M_{N+1}\), the past squared norm is therefore \(O(N+1)\).
The remaining tail is at most
\(Ce^{-T_{N+1}}/(1+|x|)\); its squared cube or Gaussian sum is at most
\(CR e^{-2T_{N+1}}\le C\). The squared triangle bound proves DC9. Since
\(N=O(1+\log\log(e^e+R))\), the old bubble violates both a logarithmic lower
bound for the bubble itself and a logarithmic lower bound for its square.
This is compatible with old SF's weaker statement that its bubble diverges.

At old \(r_n\) nearest \(e^{5T_n/2}\), the background gives
\(O(e^{-5T_n})\); past masses are superexponentially suppressed relative to
this bound, and future masses give \(O(e^{-11T_n/2})\). Thus the stated
\(g_{\rm old}(r_n)\le Ce^{-5T_n}\) is valid. The old profile gives
\(\chi^{\rm old}_{4r_n}\le Ce^{3T_n}\). The axial history obeys
\(J^{\rm old}_{4r_n}\le Ce^{T_n}\), because its past is dominated by
\(b_nM_n=e^{T_n}\), its future is at most \(r_ne^{-3T_n}\), and the
background costs only \(O(\log r_n)\). Multiplying gives precisely the
upper bound \(Ce^{-3T_n/2}\to0\) in DC11.

Therefore the old base cannot support a conclusion that all missing
information is joint two-/four-point information. This is a concrete failed
necessary two-point condition, not a speculative limitation added by review.

For completeness, the old bounded-H peak localization and old scalar gap
calculations SF23–SF38 are internally consistent for their weaker listed
package. Their past/future logarithmic gaps are respectively
\(T_n/2-O(1)\) and \(7T_n/2-O(1)\). Those old formulas do not prove any
additional compatibility for the new model and are not transferred to it.

## 4. DCP statement matching and the revised quantitative lower bounds

The primary source was opened directly at fixed arXiv version 2404.05700v2.
Theorem 1.2 uses the plane \(x_1=r\), the map
\(\theta_r(x)=(2r-x_1,x_2,x_3)\), and the sum over ordered nearest-neighbor
pairs **both inside** \(\Lambda_r\). Its factors are full-state correlations.
Theorem 1.3 has precisely the \(\chi_{4r}+r\sum_{k=0}^{4r}(k+2)g(k)\)
denominator in dimension three. The fixed positive temperature prefactor can
be absorbed when comparing the shapes of these inequalities. The supplement
does not assign the example a critical inverse temperature or a sharp-length
family. These matches are direct source checks, not an inferred converse
between the two DCP theorems. genui{"citation":{"ref":"turn54view0"}}

The bubble statement in DCP Remark 1.9 is
\(\mathcal B_{16r}^{2}\ge c\log r\) in dimension three. In the v2 PDF it
is labelled (1.41); in the v2 HTML it is (1.42). The statement and fixed
version, rather than an isolated equation number, bind this review. The
stronger unsquared logarithmic statement has the separate peer-333 Hardy
source identified in Section 9. genui{"citation":{"refs":["turn56view0","turn56view2"]}}

### 4.1 Pointwise/history inequality and bubbles

The revised adjacent-mass identity is exact:

\[
a_{n+1}a_nM_n=e^{-3T_n/2-T_n/2+2T_n}=1.
\]

For integer \(M_n\le r<M_{n+1}\), the next mass gives
\(rg(r)\ge ca_{n+1}\). The current mass, retained on integer
\(k\in[M_n/2,M_n]\), gives
\(\sum_{k\le4r}(k+2)g(k)\ge ca_nM_n\). Rounding loses only a fixed
constant because \(M_1=e^6\). Their product proves DC13 independently of
the nonnegative susceptibility term. For the finite initial set of positive
integer radii, \(g(r)>0\) and the onsite term in the history is two, so one
positive smaller constant covers every radius.

On the annulus \(M_n/4\le\|x\|_\infty\le M_n/3\), MMS and the current
mass give \(G(x)\ge ca_n/M_n\) at at least \(cM_n^3\) sites. The annulus
is inside the radius-R cube and has Gaussian weight at least \(e^{-1/6}\).
Its bubble contribution is \(ca_n^2M_n=ce^{T_n}\). Since
\(\log R<6T_n\), both ratios in DC3 tend to infinity uniformly as R tends
to infinity, including radii between consecutive masses. The conclusion is
stronger than the two quoted logarithmic lower bounds. The deterministic
premises H4–H5 of the peer-333 Hardy argument are indeed available for G;
the supplement's own direct annulus proof does not rely on invoking an Ising
current theorem for this non-Ising field.

### 4.2 One-dimensional kernel and reflected sum

The Poisson estimate DC15 is valid with an absolute constant. For
\(|j-t|\le2\sqrt t\), \(t\ge16\), the elementary factorial upper bound and
Taylor expansion of
\(-t+j+j\log(t/j)\) give a Poisson mass at least \(c/\sqrt t\).
Here \(j/t\in[1/2,3/2]\), and the second derivative is \(-1/j\), so the
exponent is bounded below by a fixed constant. In the specified interval
centered at \(t-k/2\), there are at least \(c\sqrt t\) integers and both
j and j+k remain inside this Poisson range. Summing their products gives
DC15 for every integer \(|k|\le2\sqrt t\), without a continuum approximation.

Fourier integration by parts yields
\(P_t(k-1)-P_t(k+1)=(k/t)P_t(k)\) with the sign and factor exactly as
written. Periodicity kills the boundary term. Summing it at the alternating
indices from \(r-\ell+1\) to \(r+\ell-1\) telescopes to the desired
two-point difference. On \(t\in[r^2,2r^2]\), each summand is at least
\(c/r^2\), giving DC17. The transverse product contributes \(c/r^2\),
the time interval has length \(r^2\), and \(mr\le1\) makes the mass
factor at least \(e^{-2}\). Their product gives exactly
\(c\ell/r^2\) in DC18. Coordinate monotonicity makes the discarded
time integrand nonnegative.

The retained pairs in DC19 satisfy every boundary condition. Their first
coordinate is \(r-\ell\in[7r/8,r-1]\); the transverse shift by \(e_2\)
stays in the cube since \(r\ge e^6\). Different \((\ell,z)\) give different
ordered pairs. Reflection changes their first coordinates to \(r+\ell\),
and \(y-\theta_ry=-2\ell e_1\). Thus the next mass supplies
\(ca_{n+1}\ell/r^2\) in the first factor, whereas the current mass supplies
\(ca_n/\ell\) in the second factor because \(2\ell/M_n\le1/4\).
There are at least \(cr^2M_n\) pairs. Their total is a positive fixed
multiple of \(a_{n+1}a_nM_n=1\).

Every unretained term is nonnegative: for \(-r\le x_1\le r\),
\(|2r-x_1|\ge|x_1|\), and G is coordinatewise decreasing in absolute
coordinates. No cancellation can lower the retained sum. At each of the
finitely many smaller integer radii, the allowed pair \(x=0,y=e_2\) gives
\([G(0)-G(2re_1)]g(2r)\ge Z^{-1}g(2r)>0\). This pays the small-scale
case as well. DC2 therefore has a uniform positive lower bound on its exact
stated domain. No off-axis positive spectral-measure assertion is needed.

## 5. Genuine records, fixed constants, and floor conversion

The upper and lower axial envelopes in DC21 have amplitude
\(A_n=e^{T_n/2}\), since
\(a_nr^{1/2}=A_ne^{(t-2T_n)/2}\). At an integer nearest \(M_n\), the
current term gives \(H(r)\ge cA_n\to\infty\). Therefore true strict
running records are unbounded; their tail passes any fixed positive
threshold. This is the original unbounded-H branch with record constant
one. It does not use the old bounded-H threshold-only argument.

Fix one finite \(C_{\rm rec}\ge1\). On
\(2T_n+B<t<4T_n-B\), the past already contains an integer near \(M_n\),
so \(M_H(r)\ge cA_n\). The earlier masses give at most
\(CA_nf_c(B)\); their amplitudes sum to \(O(A_n)\) and the peak function
is decreasing after one fixed B. The later masses give at most
\(Ce^{t/2}a_{n+1}\le CA_ne^{-B/2}\); the background is smaller.
Choose B once, depending on \(C_{\rm rec}\), so that the ratio in DC22
is strictly below \(1/C_{\rm rec}\). This excludes the entire gap for
every n. It does not choose a new record constant, threshold or B at each
scale. Taking \(B\ge4\) places the finite starting region in the first
displayed band; empty initial gaps are harmless.

DC24 supplies the claimed population statement. The complete earlier
history of masses \(j<n\) has maximum at most \(CA_{n-1}\). For every
earlier time \(u\le t\), the masses \(j\ge n\) contribute at most
\(Ce^{(t-T_n)/2}\); the onsite and background terms are bounded.
The current value has the matching lower bound when \(t\le2T_n\).
On \(4T_n/3\le t\le2T_n\), the growing term dominates \(A_{n-1}\).
Thus one fixed finite \(C_0\) works throughout these intervals, eventually
above every fixed threshold. The author only claims quasirecords there,
not that every such integer is a strict record.

For \(s=\lfloor r/16\rfloor\ge2\), the precise elementary bounds are
\(r/32\le s\le r/16\). They give exactly the asymmetric endpoints in
DC25. After the permitted removal of finite initial records, every original
running-record SQ list is contained in the converted \(C_{\rm rec}=1\)
set. Allowing different fixed thresholds changes only a finite initial
part of that statement. No susceptibility-record density theorem is being
identified with this H-record set.

## 6. Actual plateau, Laplace construction and the two gap directions

### 6.1 The new plateau is shorter, with the correct new denominator

For \(2T_n+1\le t\le5T_n/2\), the current saturated susceptibility term
is \(a_nM_n^2=e^{7T_n/2}\). The past is at most \(Ce^{7T_n/6}\); the
future is at most \(Ce^{2t-3T_n/2}\le Ce^{7T_n/2}\); the background
is smaller. Hence DC26 and
\(D(R_n)\asymp e^{29T_n/2}\) are correct. The next mass catches up at
the right endpoint, so using the old plateau up to \(3T_n\) would be an
error; the supplement explicitly avoids it. The unit lower-integration
interval \([2T_n+1,2T_n+2]\) is within this plateau for all sufficiently
large n, the only range in which it is used asymptotically.

### 6.2 One positive measure, legitimate cutoff and uniform bounds

The guard width \(P>B+\log16+\log2+4\) leaves a unit neighborhood of
every converted quasirecord band outside every removed interval. For
example the previous removed interval ends at \(4T_n/3-P\), below the
lower edge of that neighborhood. Thus the assertion that p is one on
\([\log s-1,\log s+1]\) is valid for the same fixed \(C_{\rm rec}\).

The measure in DC27 is locally finite on \([1,\infty)\) and has at most
polynomial growth by DC7. Its cutoff is necessary: the actual lattice
\(V_R\to1\) as \(R\downarrow0\), so \(D(R)\sim R^{-3}\) there.
F is a positive Laplace transform, including the atom of mass two at zero.
Multiplication by \(R^3=a^{-3/2}\) gives K as the transform of a positive
convolution measure, finite at every \(a>0\).

The diagonal of the actual variance gives
\(V_R\ge\sum_xe^{-|x|^2/R^2}\ge\pi^{3/2}R^3\), hence
\(D(R)\ge\pi^3R^3\). In the substitution \(v=R^2z\), DC7 gives the
upper ratio \(C_Dz^{3/2}\) below one and \(C_Dz^{7/2}\) above one,
only at arguments \(R\sqrt z\ge1\) where it is applicable. Division
by z in the measure produces the integrable powers \(z^{1/2}\) and
\(z^{5/2}\). The stated \(c_*\) therefore gives
\(F/D\le2/D+1/2\) and exactly
\(0<d\le\pi^{-3}+1/4<1/2\).

Increasing F and the upper exponent seven for D give the backward bound.
For the forward bound, Laplace Hölder with
\(\theta=1/(2b^2-1)\), endpoint variance monotonicity, and
\(V_{\sqrt2bR}\le(\sqrt2)^6V_{bR}\) give the target-normalizer constant
64. These are the GW sufficient-window inequalities for the same actual V.
For fixed derivative order j, the F-weighted energy U satisfies
\(E e^{U/2}\le C/d\). Integrating the Markov tail
\(\min(1,(C/d)e^{-u/2})\), and then using the reciprocal jets of D,
proves the stated derivative estimate. There is no differentiation of p
and no assertion of the sharper pointwise derivative constant seven.

Restricting to \(v/s^2\in[e^{-2},e^2]\) at large selected s gives a
positive fixed lower bound for d. The lower D ratio is
\(C_D^{-1}\min(z^{3/2},z^{7/2})\), with the directions correctly
reversed below one. The cutoff is irrelevant when \(s\ge e\).

### 6.3 Bad radii and comparison with the exact GW interface

At \(R_n=e^{5T_n/2}\), the removed h-interval is
\((-T_n/2+P,\,3T_n/2-P)\). The Jacobian is
\(dv/v=2\,dh\), which cancels the factor two in the definition of d;
the coefficient in DC29 is therefore correct. Before the gap the D ratio
is at most \(C_De^{3h}\); after it, at most \(C_De^{7h}\). Their
integrals and the onsite term give exactly the three orders in DC30.
On the fixed past unit interval, the plateau gives a lower D ratio
\(ce^{3h}\) and the Gaussian kernel is bounded below. Thus

\[
d(R_n)\asymp e^{-3T_n/2},\qquad
L_n=\tfrac32T_n+O(1).
\]

The last possible preceding band ends at
\(2T_n-\log16+B\), and the first possible following band begins at
\(4T_n-\log16-B-\log2\). Therefore the past and future logarithmic
distances are respectively \(T_n/2-O(1)\) and \(3T_n/2-O(1)\).
Inserting these bounds into GW15 yields

\[
\sup_{s\le R_n,\,s\in S_C}
\{L_n-7\log(R_n/s)\}\le-2T_n+O(1)\to-\infty,
\]
\[
\sup_{s\ge R_n,\,s\in S_C}L_n(R_n/s)^2
\le CT_ne^{-3T_n}\to0.
\]

The required GW quantities would instead have to tend to positive infinity.
Both sufficient conditions therefore fail, with the correct directions.
This is only a failure of the stated GW sufficient windows. It is not a
necessary characterization of all propagation mechanisms or a refutation
of every possible Ising scale-intersection argument.
In particular the uniform GW16 interval is disjoint from this selected set
for every \(\omega_n\to\infty\), \(\omega_n<L_n\), eventually. This is a
consequence of the verified bounds, not an identification with a different
record set.

The covariance is fixed independently of \(C_{\rm rec}\). For each chosen
finite \(C_{\rm rec}\), the scalar K is then fixed through its guard width P.
The manuscript does not assert one K simultaneously valid for all finite
record constants; it selects K after fixing one such constant. This
quantifier order is sufficient for the stated obstruction and is retained
in the verdict.

## 7. Mathematical scope and remaining obligations

The approved result is an explicit single covariance satisfying the listed
spectral, reflection-positive, MMS, envelope and actual-Gaussian-source
properties; it also satisfies both critical DCP inequality shapes and has
the quantitative bubble growth in DC3. Its genuine H-record set still has
the displayed gaps. A separate positive scalar K, using this covariance's
actual V, is positive on all sufficiently large selected scales and tends
to zero in normalized form along bad radii while respecting the GW and
fixed-order response inequalities.

Those statements prove the asserted nonimplication from that finite package.
They do not show that every known or possible Ising two-point condition is
implemented. No finite-domain or parameter-dependent Ising structure, DLR
law, reflected-current law, lattice four-tensor energy support,
repeated-index spin identities or joint two-/four-point compatibility is
constructed. The Gaussian realization has zero fourth cumulant and cannot
provide the positive K. The optional sign map in the base does not identify
the rebuilt scalar K with that spin field's cumulant either.

Thus an actual-Ising route can still exclude the example using further
two-point conditions or a genuinely joint relation. Nothing in this review
supports replacing that statement by “only a four-point relation remains.”

The already existing peer-333 Hardy theorem, its H-based scale selection,
the peer-336 spectral/sliding reconstruction, and the previously frozen GW
window mechanism retain their priority. The direct DCP current theorem
remains an external actual-Ising input. This review does not claim new
priority for any of those results, or a complete independent review of all
their ancestors.

## 8. Approved form of final adoption packaging

The coordinator's proposed **current main plus scope-rejected source archive**
is acceptable and is the recommended packaging. It does not require changing
either frozen author body:

1. Copy the supplement exactly to
   `work/spectral-dcp-scale-obstruction.md`. Its decoded file bytes must retain
   the supplement identity in Section 1. This is the sole current main
   manuscript for the revised DC5 construction and DC1–DC32.
2. Copy this final review exactly to
   `work/review-spectral-dcp-scale-obstruction.md`, bound to the final review
   identity in the companion freeze.
3. Store the complete old base as historical source material inside
   `input/batch24-source.json`, or a separately named JSON archive with the
   same explicit rejected-scope role. The archive must contain all 888 LF of
   the original UTF-8 body and its original bytes/LF/SHA256/blob. Decoding
   that JSON body and re-encoding UTF-8 must recover the exact original
   36,458 bytes; hashing the JSON serialization itself is a different check.
4. In that archive and its manifest, whitelist only supplement Section 2's
   base lemmas and the old failure-profile dependency. Mark both base scope
   passages LF77–79 and LF841–847 as not adopted/superseded. Do not publish
   the old SF as a second current main or assign its complete body PASS.
5. The report and navigation should provide explicit entry points to the
   new main, this review and the historical base archive, including a map
   from the cache filename cited in the unchanged supplement to its archived
   body. Preserve the source ledger and exact dependency identities there.

The archive need not masquerade as a corrected author manuscript. It records
the original dependency and the rejected historical scope honestly. The
mathematical approval applies to the specified frozen bodies and selective
dependency graph; the coordinator must verify the actual copies/archive
against those identities when assembling the final package.

The manifest should distinguish these roles explicitly:

| Object | Adoption status |
| --- | --- |
| Supplement at the frozen identity above | Primary revised result; analytic claims DC1–DC32 independently passed |
| Base at the frozen identity above | Selective SF6–SF18/source-jet/center-cosh dependency; old SF19–SF20 only for the old failure calculation; no whole-file scope pass |
| Base LF77–79 and LF841–847 | Both scope passages excluded/superseded; no exhaustive pure-two-point conclusion adopted |
| Gaussian/sign-Gaussian field and scalar K | Separate objects; no cumulant identification |
| Original Ising task | OPEN |

Navigation, the report and check summaries must not say merely “both spectral
files PASS.” They must describe DC1/DC2 as compatibility with the tested
critical necessary-inequality shapes, without an Ising/current/near-critical
realization, and DC32 as excluding the two GW sufficient windows only. Nor
should they treat the old bounded-H example as compatible with the newly
checked DCP/Hardy inputs. A new consolidated author manuscript would be an
acceptable alternative, but it would be a new author object: the
author/coordinator must make and freeze it, and its precise changed body must
receive review. This reviewer has not deleted, rewritten or silently repaired
the old author's assertions.

## 9. Sources, exact reading scope, and methods

The companion `batch24-sf-review-source-ledger.json` contains the exact local
identities and primary-source locators. The human-readable boundary is:

| Source | Actual reading and use |
| --- | --- |
| `ising-model/AGENTS.md` | Complete LF1–31, read first. `AGENTS2.md` not read. |
| Frozen SF base | Complete LF1–888. Adopted lemmas, old failure-profile dependency, and nonadopted historical/scope material separately assessed above. |
| Frozen DCP supplement | Complete LF1–681; all mathematical claims DC1–DC32 and scope independently checked. |
| `batch22-response-late-336-work-batch11-spatial-global-observers.md` | LF1–245 of 386, including the stated spectral inequalities and reconstructed sliding/source interface. Its remaining optimization proof and primary-paper ancestors were not freshly audited. |
| `batch22-response-own-original-component-riesz-capacity.md` | LF1–180 of 251, including RC1–RC2 and the exact H/quasirecord/floor rule. No current-capacity theorem was imported into the example. |
| `batch23-dcp-peer333-square-root-plane-contacts.md` | LF1–155 of 245, including SQ5–SQ11 and both bounded/unbounded selection branches. The current-contact proof was not a premise of the construction. |
| `batch23-dcp-peer333-critical-bubble-hardy-growth.md` | Complete LF1–264. Checked the deterministic H4–H5 premises and their unsquared Hardy consequence. No complete reread of its linked independent review or original reflected-current ancestry is claimed. |
| Own `work/growing-scale-defect-propagation.md` | LF1–475 and LF700–930 of 1,018: exact source conventions, variance bounds, propagation proofs and GW15–GW19, plus the prior scalar construction. This body's blob was checked against the batch-22 publication manifest. Section 6's unrelated cubic/posterior results and the GW review were not freshly read. |
| `batch22-publication-manifest.json` | Relevant owned-entry records and metadata extracted structurally. An earlier whole-file display was truncated; no complete human reading of all 3,381 LF is claimed. Used only to bind the GW blob, not as mathematical proof. |
| Duminil-Copin–Panis, arXiv:2404.05700v2 | Direct HTML reads include LF63–141 (MMS, sharp-length boundary, Theorems 1.2/1.3 and displayed 1.3 derivation) and LF215–254 (bubble proof and Remark 1.9). Direct PDF extracts checked the corresponding theorem statements at LF249–258 and LF290–298, and bubble/remark material LF552–647, including the differing remark equation number. No full-PDF byte hash, full-paper reading or new independent audit of the current proof is claimed. |

Primary fixed locators are
[DCP v2 HTML](https://arxiv.org/html/2404.05700v2) and
[DCP v2 PDF](https://arxiv.org/pdf/2404.05700v2).
The exact retrieval identifiers are preserved as metadata in the companion
source ledger. Screenshot requests for PDF pages 3, 4 and 7 returned
identifiers but were not needed as separate mathematical premises or counted
as a full visual paper audit.

Verification was analytic. No simulation, numerical experiment, finite
enumeration, theorem-checker substitute, or old numerical checker was run.
Python was used only through `uv run` for identities/ledger serialization.
Hash checks establish which text was read; they are not mathematical proof.
All review output is in scratch. This reviewer modified no author body,
repository unit, peer unit, AGENTS file, or remote object. The final exact freeze is recorded
separately in `batch24-sf-review-freeze.json`.
