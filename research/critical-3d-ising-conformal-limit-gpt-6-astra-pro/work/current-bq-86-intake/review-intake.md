# Independent review of the BQR intake and H/compact fifth-degree composition

Research date: 2026-10-08 UTC. Unit **Ising 3.3.1**.
Reviewer: coordinating research lead, nonauthor of the BI manuscript and the
peer BQR reconstruction. **PASS for BI1–BI16 in their stated scope.** No
mathematical revision is requested. The reviewed [intake](intake.md) and
[authoring manifest](intake.json) remain unchanged; exact identities are in
the adjacent review JSON.

## 1. Roles, source readings and the object being approved

I read the complete 20,524-byte BI manuscript and its complete manifest,
the complete 24,727-byte current BQR author manuscript, the complete
21,758-byte current RBR nonauthor review, and the complete fixed-86ff source
audit and manifest. I reconstructed the finite scalar estimate, common-source
six-point bounds, endpoint interpolation, four mask strata, complete Appell
correction and both new composition steps. The BQR publication is fixed at
[86ff8d0](https://github.com/TheorySwampland/ising-model/commit/86ff8d0bd715e1985fde91b003d56257eb9bc960).
The new H and compact-target results are BI12–BI16, written by
survey_geometry, and are not attributed to the peer's Gaussian/SQ theorem.

I coordinated the previously published BR, PC, FS, AS and CQ packages.
Their earlier full readings and independent reviews retain their actual
roles; this is not a claim of a new independent review of every antecedent.
For the present composition I freshly reopened the required BR spatial,
four-point-square, compact-source and bad-mask passages, the scalar PC1–PC5
argument, and NK finite Sections 1–3 through NK12. The later planar NK
hypotheses are not inputs. The review independently checks this new proof's
use of the already recorded finite DS and AP/FI interfaces; no global
primary-source recertification is claimed.

I directly reopened Fröhlich–Rodriguez
[Theorem 1 and (2.1)–(2.4)](https://arxiv.org/pdf/1205.6643), including the
finite pair-ferromagnet hypotheses and the Ising two-atom prior. I also
read Newman–Wu's [Definition 6 and Proposition 13 with its displayed
proof](https://link.springer.com/article/10.1007/s00220-019-03453-0).
The arbitrary positive weighted ray is justified by the former's
multivariate half-plane statement. My new Newman–Wu reading is specifically
its product representation and hypotheses, not an independently located
weighted-Ising statement or the entire paper. Historical switching,
continuity, DSS, infrared and MMS source qualifications remain in force.

The two inverse publication edits were checked against the BQR manifest:
removing the declared author status replacement gives the frozen
24,479-byte author; removing the single review adoption banner gives the
frozen 21,417-byte review. Both hashes match. The unavailable historical
BQ manuscript and old checker are neither used nor represented as recovered.

## 2. Finite scalar input and absolute six-point mass

For a finite zero-field pair ferromagnet and a bounded positive weighted
sum Y, its MGF is even and has imaginary zeros. Positive weights are a
weighted field ray in the multivariate theorem. Zero weights follow by
locally uniform approximation and Hurwitz, using M(0)=1. Boundedness gives
order at most one for M; writing M(z)=H(z²) gives order at most one half
for H. Its canonical product therefore has no nonconstant exponential
factor. This finite bounded-source argument must not be substituted for
the general limit representation, which may contain a Gaussian factor.

Write M(z)=product_j(1+b_j z²), b_j>=0, s1=sum b_j=v/2 and
s2=sum b_j²=d/12, where v=EY² and d=-kappa4(Y). The third elementary
symmetric coefficient is e3=EY6/720. Sampling three independent zero
indices with probabilities b_j/s1 and bounding their collision probability
by three times s2/s1² gives

\[
0\le s_1^3/6-e_3\le s_1s_2/2,
\qquad 0\le15v^3-EY^6\le15vd. \tag{RBI1}
\]

The constants agree exactly: 720(s1 s2/2)=15vd. This is the
Gaussian-spectator inequality and uses no stronger actual-Ising-spectator
comparison or unjustified mixed-source polarization.

Put U4=-kappa4>=0, T6=sum over the fifteen distinguished pairs of
G_ij U4(remaining labels), and let W6 be the Wick sum. The finite recursion
gives W6-M6>=0, including repeated physical marks. The exact centered
cumulant expansion is

\[
\kappa_6=T_6-(W_6-M_6). \tag{RBI2}
\]

The combinatorial coefficient is correct because sum_pair G_ij W4(rest)
counts every Wick matching three times. All six labels integrated against
the same nonnegative source g give sum T6=15V_g D_g and, by RBI1,
sum(W6-M6)<=15V_g D_g. Consequently

\[
\sum_{x_0,\ldots,x_5}\prod_i g(x_i)
|\kappa_6(x_0,\ldots,x_5)|\le30V_gD_g. \tag{RBI3}
\]

No pointwise sign of the sixth cumulant is needed. Repeated marks are
handled by the finite separate-leaf limit preserving the parent marginal;
the proof does not apply the cubic-lattice degree bound to the enlarged
leaf graph. Fixed-source free exhaustion and then the positive summable
source cutoff pass these estimates in the stated order.

## 3. The logarithm and the contact budgets are retained

For a five-label set S, first fold the absolute cumulant over the root:
A(S)=sum_x g(x)|kappa6(x,S)|. Finite NK pair avoidance holds separately
for every forbidden pair; folding each positive matching expression before
taking its minimum is valid. The NK matching lemma concerns arbitrary
nonnegative matching weights, so the folded weights need not factor over
edges. Its factor 144 and the factor four from the absolute NK estimate
give 576. Two edge-disjoint six-matchings form a six-cycle; removing the
root gives a four-edge path on the five feature labels, with the two root
factors bounded by lambda². There is no illegitimate exchange of a minimum
and an integral in the reverse direction.

On the geometric hypotheses of BI5, the Gaussian probability measure has
ball mass at most C(r/N)³, atomic masses at most CN^-3, and normalized
kernel k bounded by max(1,(N/(1+distance))^(3/2)). An individual edge has
weak-L2 tail. Conditioning successively on leaves of a j-edge tree gives
a t^-2(1+log t)^(j-1) bound. Hence the rescaled root fold
a=W² A/lambda³ has tail Ct^-4(1+log t)³. RBI3 gives E a<=C delta.
Splitting the second moment at M yields

\[
E a^2\le CM\delta+C M^{-2}(1+\log M)^3.
\]

For small positive delta choose M=delta^-1/3(1+log(1/delta)); the large
and small parts both give the displayed delta^(2/3) logarithm. The remaining
compact delta interval changes only a constant. At delta=0 the nonnegative
first moment vanishes. Thus, with omega(0)=0,

\[
A_5:=\sum_{|S|=5}\prod_{i\in S}g_i A(S)^2
\le C W\lambda^6\omega(\delta),\qquad
\omega(t)=t^{2/3}(1+\log(1/t)). \tag{RBI4}
\]

The six-label budget is separately A6<=C lambda6. A two-kernel convolution
has an integrable logarithmic singularity. The diagonal contribution is
controlled by the atomic bound; annuli give the logarithm, and the Gaussian
tail gives a uniform remainder. Its square is integrable under the Gaussian
pair measure. In a finite cutoff, the real symmetric weighted kernel has
uniform operator norm and Tr K4 bounded, so
Tr K6<=||K||² Tr K4. Positivity of all eigenvalues is unnecessary. Increasing
cutoffs pass the positive cycle sums. This checks BQR's six-cycle argument
without replacing it by a false PSD assumption.

When the source index i is already in the distinct feature set, the repeated
root identity follows by differentiating partial_i² log Z=1-m_i². The
four derivatives distribute as odd 1+3 splits and give the exact factor
-2 in kappa6(i,i,j,k,l,m). After squaring and summing,
Ain<=C N lambda4 uses the full four-point square budget and the infrared
row sum sup_i sum_a g_a G_ia²<=CN. Only one Gaussian weight g_i is present
for that inside feature index. Adding another independent mask factor or
another g_i would change the contact counting and is not done.

## 4. Complete fifth projection for every positive strength

The mask is the original independent rational mask
pi_i=(alpha g_i/lambda)/(1+alpha g_i/lambda). On the original good event,
the actual signed regression coefficient satisfies |b_i|<=lambda/(1-q0).
For each five-feature S, split the source residual into its direct part,
outside observations and inside feature observations before dropping the
good indicator from nonnegative deterministic envelopes. Conditional on
the five feature bits, the outside bits remain independent with their
actual pi_i. The four resulting costs are

| Contribution | Bound |
| --- | --- |
| Direct root fold | C alpha5 V_g omega(delta_g) |
| Outside mean | C alpha7 V_g omega(delta_g) |
| Same outside index | C alpha6 lambda² |
| Inside feature | C alpha5 N lambda |

The same outside index uses a single Bernoulli probability; the inside
feature has already been selected. Random signed coefficients are bounded
pointwise, never factored from their own mask by multiplying expectations.

The same-law Appell synthesis bound is ||J5||²<=120(1-q0)^-5. It gives the
full correction from u3=(P3-P1)X, not a raw-degree surrogate:

\[
r_{5,S}=\kappa_6(X-P_1X,S)-E[u_3 A_S],\qquad
\sum_S|E[u_3A_S]|^2\le120(1-q_0)^{-5}\Delta_3. \tag{RBI5}
\]

The true fifth Schur complement after all lower degrees has the finite DS
lower bound c_*5. Squaring the two summands and using that Schur bound gives
the complete fifth increment. The law's sign symmetry accounts for even
features; no cross-degree Appell orthogonality is assumed. Only q0<1 is
needed. The entire degree-five-over-linear gain on bad masks is at most V_g,
so its probability is paid once. The established original bad-mask bound
is C alpha3/N, uniformly for all 0<alpha<=alpha0 on a common spatial tail.

After division by alpha3 V_g and insertion of the full cubic Binder bound,
the first two costs give C alpha² omega(delta_g), the outside contact gives
C alpha³ lambda/W<=C/N, and the inside contact gives C alpha² N/W<=C/N².
All constants are uniform on the allowed strength interval. This confirms
BI1, with neither an alpha-dependent spatial threshold nor a residual
1/(alpha lambda). The old CQ result remains true but is weaker for this
normalization. Its compatible schedule is no longer a necessary premise
for alpha3-normalized vanishing in the adopted experiment.

## 5. Independent check of the new H and compact compositions

Assume BI12 with one fixed finite C_H on an unbounded set of widths. The
retained H lower bound and BR7–BR11 supply the same normalized covariance
envelope, lambda>=cN^(3/2), lambda<=CN², and V_g comparable to W lambda.
BR15 gives A4<=C lambda4; the row square bound is the original infrared
bound. BR5 and BR18 give the complete cubic and bad-mask estimates. The
Gaussian ball counts do not depend on the scale selector. The finite
scalar and matching results have no SQ premise. These are every geometric
input of Sections 2–4, so the BQR proof applies on this abstract H set.
No extra power law or sparse-list intersection is inserted.

The separately retained SQ-to-H calculation applies at the same width:
with h=q(n) and N=floor(n/16), the upper H_m bound and lower H_N bound
give H_m/H_N<=C sqrt((m+1)/(N+1))<=C' sqrt(m/N), for 1<=m<=N.
The onsite term and floors are absorbed in fixed constants. This is an
implication of hypotheses, not equality or intersection of two prescribed
record lists. It gives no meeting with an arbitrary Gaussianizing sequence.

For fixed nonzero nonnegative smooth compact f, a finite A_f satisfies
f(x/N)<=A_f g_N(x) uniformly in x,N. In the actual infinite free state,
the fixed positive core and the scalar positive-cone PC comparison give
V_f comparable to V_g and delta_g<=C_f delta_f. This uses the fourth-root
triangle and positive-source monotonicity with translated profiles after
free exhaustion. It is not a comparison of optimal projection increments.

Keep the Gaussian mask and good event unchanged. The target potential is
bounded by A_f lambda, so its actual signed coefficients satisfy the same
profile-multiplied envelope. Its folded absolute root is at most A_f times
the Gaussian fold. Repeating each of the four mask strata therefore gives
BI14, after dividing by the target's own V_f. Apply the same Appell adjoint
to u3 for this target and use the BR cubic bound with its own delta_f; pay
V_f on bad masks. All target domination has occurred before projection.

The conversion of omega(delta_g) is correct despite omega's failure to be
globally increasing. Its derivative has the sign of
-1/3+(2/3)log(1/t), changing at exp(-1/2). If t<=Cs and
s<=exp(-1/2)/C, monotonicity on the small interval gives
omega(t)<=omega(Cs)<=C^(2/3)omega(s). On the remaining compact s interval
the denominator has positive minimum and the numerator finite maximum.
This proves BI15 with a constant depending only on C. The zero endpoint
follows from the positive-source comparison and omega(0)=0.

Consequently the actual fixed compact target satisfies

\[
\frac{E_B(\|P_5X_f\|^2-\|P_1X_f\|^2)}{\alpha^3V_f}
\le C_f\{\delta_f^{2/3}+\alpha^2\omega(\delta_f)+N^{-1}\},
\quad 0<\alpha\le\alpha_0, \tag{RBI6}
\]

on the abstract H set, and hence on the existing SQ widths. The common
tail may depend on C_H and the fixed profile but not on alpha. This is
the newly reviewed BI12–BI16 composition. It does not cover signed,
moving or shrinking profiles, plane traces, or a uniform class of arbitrary
summable targets.

## 6. Limit order, provenance qualification and disposition

Fix width and positive strength, finite source support and observation
window; first take the original free outer limit. The infinite-state
covariance mask and sufficient good rule remain sufficient in the finite
boxes by ferromagnetic domain comparison. Finite Gram limits and the
finite-energy lower bound justify fixed-dimensional projections. Remove
the magnetic cutoff at fixed width by its deterministic summable tail,
then use the infinite-state geometric and positive-source comparisons.
Finally remove the observation window in a common coupling of the full
mask. Its realized set is almost surely finite, so its complete polynomial
spaces and good event eventually stabilize. The gains are bounded by the
target variance. Only then pass through the scale set or choose a varying
positive strength. No simultaneous outer/scaling limit or uniform bound on
all random optimizer coefficients is asserted.

The historical PC bytes used by the BI manifest differ from the current
own PC file by one relative link only. Their exact 12,378-byte object is
the source used here and must be archived under its own identity; a new
archive path must not receive an invented older publication locator.
NK's exact d8e193 object and the other retained identities are recorded
separately from the scopes of their actual readings. Source identity is
not proof certification. This review leaves all frozen files untouched.

PASS for the published Gaussian/SQ BQR theorem as reconstructed in BI1–BI11
and for the distinct abstract-H/fixed-compact proof BI12–BI16. Original
credit for scalar Lee–Yang, FS's direct cut, BR's cubic geometry and
AP/QF/FI's complete correction is preserved. This gives an upper budget,
not positive prediction gain or positive Binder amplitude. Dividing RBI6
by alpha² introduces delta_f^(2/3)/alpha², so no uniform alpha5-normalized
vanishing is implied. No unbounded-degree tail, full posterior estimate,
native mass lower bound, original same-past Gamma, pure-power full-sequence
field law or conformal covariance is proved. **O1–O5 all remain open.**

I wrote only this scratch review and its manifest. I did not modify a peer
or frozen author file, run historical numerics, change validators or claim
a successful publication before its immutable readbacks.
