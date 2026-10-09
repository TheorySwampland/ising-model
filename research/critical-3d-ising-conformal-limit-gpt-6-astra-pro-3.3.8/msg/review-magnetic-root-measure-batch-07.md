# Independent review of magnetic response and complete root measure, batch 07

Unit **Ising 3.3.8**. Reviewer: **retained07**, 2026-10-09 UTC.
Authors of the reviewed new work: **magnetic07** and **root**.

**Verdict: PASS after an explicit center-kernel measurability addition.**
The bounded-source defect inequalities, actual magnetic-envelope
refinement, uniform-center ellipsoid limit, complete auxiliary root
measure, true positive-field derivative transfer, conditional Beta law,
escaping-variance statement, and Gaussian Abel transform and inverse
are valid with the hypotheses and limitations stated in the manuscript.
The review does not certify the full critical field limit.

The accepted object is the final
[magnetic-root-measure-batch-07.md](../work/magnetic-root-measure-batch-07.md):
**36,456 bytes / 858 LF**, SHA256

    b4afecbf15e2514287426080bbbbb5dced09df8aa6b3e6bd81ed701fd773f9e3

Git blob:

    c7bd273ae8ea70851906ae75f338b375192505ce

The preceding **35,511 bytes / 844 LF** manuscript, SHA256

    a542f06f73e6eaf5ae84f2c8ad9ce6f088d6d49625f7f6dd590fc02705a03e1b

was read completely, including its TeX correction record. The added
center-kernel paragraph following MR24 and its final revision record
were then read directly and checked. These are the changes producing
the accepted 858-LF object. Actual byte counts, LF counts and SHA256
values were inspected from the local files.

The separate
[root-measure-contribution-batch-07.md](root-measure-contribution-batch-07.md)
was also read completely: **9,119 bytes / 245 LF**, SHA256

    5d5333ae875d5ef26b45f4b639f7597e7813438dbb8a07d5ff9d3fb854039842

Its A1--A18 argument was reconstructed, including the two atom
conventions, the pressure-only inverse, and the moving-tail warning.
The review binds both that contribution and its integration into MR.

## 1. Independence and the correction made during review

The reviewer did not develop the MR scalar support argument, complete
root-measure construction, conditional Beta identification, or root's
Gaussian transform and Abel inverse before receiving this review task.
The reviewer is the author of the separate RE07 experiment manuscript;
RE07 and its concentration theorem are not premises of MR. Root's
contribution to both branches does not turn root's own checks into a
nonauthor check. This report supplies the separate nonauthor review of
the new MR argument and of root's incorporated measure contribution.

The only mandatory correction requested here was to justify the
dependence of the zero measures on the Gaussian center before
performing deterministic center averaging. Neither continuity of
individually labeled roots nor a measurable choice of roots was
available as an assumption. The final paragraph after MR24 resolves
this without such assumptions:

1. The Gaussian coefficient sequence varies continuously with the
   center in \(\ell^1\). The bounded-source exponential and its source
   derivative consequently give continuity of \(f'_{Q,c}(t)\), for
   every fixed \(t>0\).
2. The compact measures \(\mu_{Q,c}\) have total mass
   \(f'_{Q,c}(1)\), locally bounded in \(c\). Any subsequential compact
   weak limit has all the limiting resolvent integrals. The moment
   uniqueness proof in MR30 identifies it with \(\mu_{Q,c}\), proving
   weak continuity of this finite-measure family.
3. Restriction to \(0<x<1\), the inverse coordinate map, and
   nonnegative Borel weights \(1/x\) and
   \(-\log(1-x)/x\) give measurable kernels for \(\nu_{Q,c}\) and
   \(\rho_{Q,c}\). Nonnegative Tonelli therefore defines the averages.

The total-mass argument in step 2 covers possible endpoint masses
during compactness; it does not need endpoint exclusion in advance.
The Borel reweighting in step 3 is justified by nonnegative
approximation even though its weights are unbounded. This pays the
previously implicit measurability obligation. A referee's request for
this explicit obligation is recorded separately from authorship of
the core measure and inversion results.

## 2. Fixed-source Lee--Yang input and the scalar defect bounds

The source in Sections 1--2 is a nonzero nonnegative
\(\ell^1\) sequence in the original infinite critical free state.
Thus \(Y=\sum_xa_x\sigma_x\) is bounded by
\(B=\sum_xa_x\), and its moment generating function is entire.
The adopted Lee--Yang and bounded-growth argument gives

\[
 E e^{zY}=\prod_j(1+\lambda_jz^2),\qquad
 \lambda_j>0,\qquad
 \sum_j\lambda_j=V/2,\qquad
 \sum_j\lambda_j^2=D/12,
\]

where \(V=E Y^2>0\) and \(D=-\kappa_4(Y)\).
The absence of a Gaussian factor is a fixed bounded-source statement;
it is not an assertion that Gaussian subsequential field limits are
already excluded. Since the positive sequence is summable, its
positive maximum is attained and all displayed higher power sums
converge.

For MR12, Cauchy applied to the positive summands gives

\[
 p'_Y(u)=2u\sum_j\frac{\lambda_j}{1+u^2\lambda_j}
 \ge \frac{uV}{1+u^2D/(6V)}.
\]

Combining this with \(p'_Y(u)\le B\) at \(u=2B/V\) gives
\(D\ge 3V^3/(2B^2)\), including the stated constant \(3/2\).
The two bounds for the first positive zero height follow from
\(\lambda_{\max}\le V/2\) and
\(D\le6V\lambda_{\max}\):

\[
 \sqrt{2/V}\le\alpha_1\le 2B/V.
\]

The higher-cumulant calculation is also valid. With
\(S_m=\sum_j\lambda_j^m\), Jensen under the probability weights
\(\lambda_j/S_1\) gives
\(S_m\ge S_2^{m-1}/S_1^{m-2}\).
Substituting the support bound for \(S_2\) yields precisely

\[
 (-1)^{m-1}\kappa_{2m}(Y)
 \ge \frac{(2m)!}{m\,2^{2m-1}}
       \frac{V^{2m-1}}{B^{2m-2}},\qquad m\ge2.
\]

For the prescribed compact reference, and for the comparable Gaussian
sources after division by the same \(\Gamma_L\), the accepted
original-state variance comparison converts this to
\(\delta_L\ge c\Gamma_L^2/L^6\asymp c\chi_L/L^3\).
The known lower susceptibility estimate gives the stated
\(cL^{-5/3}\) floor. This is a positive finite-scale estimate that can
decay to zero. Similarly the upper zero-height estimate of order
\(L^{5/6}\) is not a bounded-zero certificate. The manuscript does not
mistake either statement for a non-Gaussian limit proof.

For \(0\le a_x\le1\), original-state field monotonicity gives
\(p'_Y(u)\le B M(u)\). Substitution in the same Cauchy bound proves
MR15--MR16 with the actual uniform-field magnetization envelope;
the source is not replaced by independent blocks. The conditional
power refinement assumes explicitly
\(M(u)\le A u^{r-1}\), \(1<r<2\), for sufficiently small \(u\).
Optimizing at

\[
 u_*=\left(\frac{2AB}{rV}\right)^{1/(2-r)}
\]

within that assumed window gives

\[
 D\ge
 6V\frac{2-r}{r}
 \left(\frac{rV}{2AB}\right)^{2/(2-r)}.
\]

Normalization and \(V\asymp L^3\chi_L\), \(B\asymp L^3\)
then give MR19's exponent
\(\chi_L^{\,r/(2-r)}/L^3\). A positive limiting defect would require,
in addition, the stated matching susceptibility lower bound.
Neither the small-field power upper bound nor that matching growth
has been proved here. The exponent's typographical comma had already
been removed in the fully read 844-LF version.

## 3. Center removal for arbitrarily shaped ellipsoids

MR3's lattice estimate is uniform in rotation and aspect ratio.
Writing \(T=Q^{-1/2}\), the assumption \(\ell(Q)\ge1\) gives
\(\|T\|\le1\). On the unit cube about \(x\), the transformed distance
between \(x-c\) and \(y-c\) is at most \(\sqrt3/2\).
The square comparison and polynomial envelope in the proof therefore
dominate each lattice Gaussian, and its center derivative, by an
integrable enlarged Gaussian on that cube. Summing the cube integrals
gives the factors \(\mathcal V(Q)\) and
\(\mathcal V(Q)/\ell(Q)\), respectively.

Differentiation of the \(\ell^1\) source is legitimate; the actual
nonnegative local magnetizations are bounded by \(M(u)\).
After dividing by volume,
\(\|\nabla_cF_{Q,c}(u)\|\le CuM(u)/\ell(Q)\).
Lattice translation invariance makes the center dependence periodic.
Comparison with the average over a fundamental cube, together with
the accepted lower comparison \(P(u)\ge c uM(u)\), proves MR21.

Combining this bound with the antecedent's Loewner squeeze proves
the full-sequence fixed-\(u\) limit, uniformly in the center and with
only \(\ell(Q)\to\infty\). There is no unmentioned bound on the
ellipsoid's eccentricity. The proof does not automatically allow
arbitrary moving \(u(Q)\); that separate obligation is handled only
in the window of Section 5.

## 4. Complete auxiliary zero measure and endpoint control

The measure \(\nu_{Q,c}\) counts inverse squared positive zero
heights with multiplicity, divided by physical ellipsoid volume.
It need not have finite total mass. Its compactifications in MR24
are finite because their weights are controlled by the fixed-source
logarithmic potential.

Both endpoint estimates MR25 have the correct direction and
normalization. On \(\lambda\ge R\),
\(\log(1+\lambda/R)\ge\log2\); on
\(0\le\lambda\le\epsilon\), concavity gives
\(\log(1+\lambda/\epsilon)\ge(\log2)\lambda/\epsilon\).
Apply the actual pressure upper bound at \(R^{-1/2}\) and
\(\epsilon^{-1/2}\), respectively. Center removal supplies the
uniform \(1+C/\ell(Q)\) factor for a single center.

Since \(P(u)\le b_0u\), these yield \(O(\sqrt\epsilon)\) and
\(O(R^{-1/2})\) endpoint budgets for \(\mu\).
For \(\rho\), the low endpoint is bounded by the same first moment.
At the upper endpoint the counting-tail integral gives
\(O((1+\log(1+R))/\sqrt R)\). The boundary-atom convention can only
weaken the displayed upper bound in MR27. These are uniform
finite-scale estimates, and exclude both compact endpoint atoms in
every subsequent limit.

The proof of Theorem MR5 pays uniqueness of the entire measure:

1. \(f_{Q,c}(t)=F_{Q,c}(\sqrt t)\) is concave for \(t>0\), and
   converges uniformly in centers to the differentiable
   \(f(t)=P(\sqrt t)\). The two concave secants give convergence of
   the derivatives at every positive \(t\).
2. The derivative is the compact resolvent
   \(\int[1+(t-1)x]^{-1}\mu_{Q,c}(dx)\), whose value at \(t=1\)
   is the total mass. Compact subsequences thus exist.
3. Expansion around \(t=1\) identifies every compact moment of any
   two possible limits. Polynomial density in \(C([0,1])\) makes
   the limits equal. The contradiction argument over arbitrary
   centers proves full-sequence convergence, not just uniqueness
   among a preselected subsequence.
4. Endpoint budgets allow the inverse coordinate and weight
   transformations, first on compact subintervals and then with
   controlled tails. They give local vague convergence of \(\nu\)
   and compact weak convergence of the logarithmic measure \(\rho\).
5. Integrating the limiting resolvent derivative down to \(t=0\)
   recovers the logarithmic potential, using \(P(\sqrt t)\to0\).
   No Gaussian drift or extra endpoint term survives.

The uniqueness class is correctly stated: positive measures on
\((0,\infty)\) with finite \(\log(1+\lambda)\) integral and the
specified potential. For any alternate such measure, the derivative
kernel is dominated by a constant times \(\log(1+\lambda)\) on
each fixed positive \(t\) interval. It therefore defines the same
compact resolvent, and the same uniqueness argument applies.

This establishes a complete deterministic auxiliary root measure.
It does not establish total variation convergence or convergence of
the unweighted first moment. The latter actually diverges below.

## 5. The derivative transferred is the genuine magnetic derivative

MR31--MR35 use the original FW pressure error and the genuine
derivative with respect to the bare source parameter \(u\), holding
the physical source fixed. No derivative of \(\Gamma_L\), and no
mesh derivative, is silently substituted.

At \(t\in[1/2,3/2]\), the magnetization comparison
\(M(au)\le\max(1,a)M(u)\) and \(P(u)\asymp uM(u)\) make the
FW error stable for the pressure functions
\(F_{L,c}(u\sqrt t)/P(u)\) and \(P(u\sqrt t)/P(u)\).
These functions are concave in \(t\). For the limiting function
\(H\), the positive zero measure gives
\(-H''\le H'/t\le H/t^2\). The elementary pressure scaling bounds
therefore give the stated uniform bound \(|H''|\le4\).

For a uniform pressure error \(\epsilon\), secants at \(1\pm d\)
bound the derivative error by \(2\epsilon/d+2d\).
Taking \(d=\sqrt\epsilon\) in the stated small-error range gives
\(4\sqrt\epsilon\). Returning from \(t\) to \(u\) supplies the
factor 2, so the constant \(8\sqrt\epsilon\) in MR34 is correct.
The inequality \(P(u)\le uP'(u)\le2P(u)\) then pays the
relative actual-magnetization conclusion.

The joint-window statement is supported by the explicit error:
if \(\chi_{\rm eff}(u(L))/L\to0\), choosing the block length of
order \(\sqrt{L\max(1,\chi_{\rm eff})}\) makes both the cut and
bulk terms vanish, at fixed truncation radius; that radius can
subsequently tend to infinity. This preserves all real \(L\).
The critical \(\theta/\Gamma_L\) experiment is not thereby covered,
and no second-derivative or Fisher estimate follows just by
differentiating this error again.

## 6. Conditional Beta law and its exact hypothesis

Section 6 assumes that the original equation of state is regularly
varying at zero with exponent \(1<r<2\), allowing a slowly varying
factor. The proof does not infer this hypothesis from the newly
constructed root measure.

The comparison
\(\phi(ug)/\phi(u)\le g\) permits dominated convergence in the
Gaussian integral, giving
\(P(u)/\phi(u)\to(\pi/r)^{3/2}\) and the corresponding pressure
ratios. Convex secants give \(uM(u)/\phi(u)\to r\);
the same argument gives \(uP'(u)/P(u)\to r\).
The pressure and \(\chi_{\rm eff}\) window criteria are correctly
compared. The actual finite source must still satisfy the joint
window from Section 5.

The probability measure in MR38 weights each root by
\(u^2\lambda/(1+u^2\lambda)\) and divides by
\(u p'_{L,c}(u)/2\). Its total mass is exactly one.
This is the spectral weight of the integrated response
\(p'(u)/u\), not of \(p''(u)\). The distinction matters because
the second derivative of an individual root factor need not be
positive at all \(u\).

Writing \(q=r/2\), the normalized pressure tends to \(t^q\).
Concave secants transfer this to its derivative, so every compact
limit of the weighted probability measures has resolvent
\(t^{q-1}\). The same compact-moment uniqueness argument now
selects

\[
 \frac{\sin(\pi q)}{\pi}
 x^{-q}(1-x)^{q-1}\,dx,\qquad 0<x<1.
\]

The parameters are \((1-q,q)\), both positive. The substitution
\(y=x/(1-x)\) reduces the required resolvent integral to
\(\int_0^\infty y^{-q}/(1+ty)\,dy\); the beta and reflection
identities give exactly \(t^{q-1}\). There is no missing atom at
either compact endpoint and no parameter reversal. This remains a
conditional theorem and supplies neither the missing magnetic
exponent nor fixed pure-power normalization.

## 7. First-moment escape is an original-model statement

For each fixed Gaussian source, MR15 and \(u\downarrow0\) give
\(\liminf M(u)/u\ge V_L/B_L\).
Only after taking this limit for the fixed source does one send
\(L\to\infty\), using \(V_L/B_L\asymp\chi_L\to\infty\).
Thus \(M(u)/u\to\infty\). The lower pressure comparisons then
give \(P(u)/u^2\to\infty\). Monotone convergence of
\(\log(1+u^2\lambda)/u^2\) as \(u\downarrow0\) proves

\[
 \int\lambda\,\nu_g(d\lambda)=\infty.
\]

For finite scales, MR25 with \(\epsilon=R\) bounds the
variance contributed by \(0<\lambda\le R\), after division by
the total variance density, by \(C\sqrt R/\chi_L\).
This proves the claimed escape for fixed \(R\), or for
\(R=o(\chi_L^2)\), with the center factor already paid.

The exact normalization map is retained:
the normalized root count on \(E\) is
\(L^3\nu_{L,c}(\Gamma_L^2 E)\). It involves both a moving tail
and an essential \(L^3\) prefactor. Compact convergence of the
bulk measures at fixed \(\lambda\) consequently does not control
the critical normalized root experiment.

## 8. Thermodynamic measure and the Gaussian Abel inverse

The uniform-field measure \(\nu_{\rm th}\) is obtained from actual
finite free cubes, their Lee--Yang products, their pressure
bound by \(u\), and their thermodynamic limit \(\phi(u)\).
Repeating MR5's compact-measure proof is legitimate for these
inputs. It does not treat a uniform infinite field as an
\(\ell^1\) perturbation of the zero-field state.

The proposed positive dilation measure in MR42 has logarithmic
potential \(P\), by nonnegative Tonelli. Its finite logarithmic
weight at \(u=1\) pays local finiteness before the uniqueness
theorem is applied. This identifies it with \(\nu_g\).
The radial substitution \(s=2|y|^2\) has coefficient
\(\pi/\sqrt2\), so its density is precisely

\[
 \frac{d\nu_g}{d\lambda}(\lambda)
 =\frac{\pi}{\sqrt2\,\lambda}
   \int_{[\lambda,\infty)}
      \sqrt{\log(t/\lambda)}\,\nu_{\rm th}(dt).
\]

An atom at \(t=\lambda\) contributes zero, as required.
The tail bound \(\nu_{\rm th}([a,\infty))\le C/\sqrt a\)
pays all logarithmic moments used above a positive cutoff.
In logarithmic coordinates, the square-root inequality gives
the stated local Holder-\(1/2\) version of the auxiliary density.
This is not separated-point regularity of a Schwinger function.

For \(\eta=(\log)_\#\nu_{\rm th}\), MR44 gives
\(H(x)=\int(s-x)_+^{1/2}\eta(ds)\).
The tail bound gives \(H(y)\le C e^{-y/2}\), which pays
the half integral to positive infinity. Direct evaluation of
the positive inner beta integral then yields

\[
 I(x)=\frac{\pi}{2}\int(s-x)_+\,\eta(ds).
\]

The right derivative of \((s-x)_+\) excludes the atom at \(s=x\);
the left derivative includes it. Finite cutoff tail mass and
first logarithmic moment justify the respective difference
quotients. The two inverse tail formulas in MR45, with
coefficient \(-2/\pi\), therefore have the correct atom
conventions and determine the whole thermodynamic measure.

For the pressure-only inverse, the first radial formula is
\(P(e^x)=2\pi\int_{-\infty}^x\sqrt{x-y}\,\phi(e^y)\,dy\).
The next half integral produces
\(\pi^2\int_{-\infty}^x(x-z)\phi(e^z)\,dz\).
The bound \(\phi(e^z)\le e^z\) pays the negative-infinity
endpoint. Continuity at positive field pays the two ordinary
derivatives, proving exactly the coefficient \(1/\pi^2\)
in MR46. No stability estimate is supplied by this exact inverse;
in particular it does not justify differentiating an uncontrolled
finite-scale error.

Finally, direct positive integration gives the MR47 factor
\((\pi/p)^{3/2}\), for every \(p>0\), with either moment
allowed to be infinite. This is consistent with the accepted
Mellin identity and does not supply new endpoint finiteness.

## 9. Actual source-reading scope and provenance

The source reading below is the reviewer's own scope, distinct
from the authors' broader read ledger in MR Section 9.

| Source | Actual reading and use in this review |
| --- | --- |
| MR main manuscript | Complete 844-LF pre-addition freeze, then all additions producing the final 858-LF object; every new displayed argument MR1--MR47 reconstructed. |
| Root measure contribution | Complete 245 LF, A1--A18, including the finite free-cube input, both Abel inverses, atom conventions and moving-tail limitation. |
| PL06 proof | Direct reading of the adopted complete proofs in lines 28--247 and 316--455: source/model definitions, fixed-source factorization, pressure bounds, thermodynamic existence, original DLR passage and Loewner squeeze. This is not a claim to have reread the entire 773-LF PL manuscript. |
| PL06 prior nonauthor review | Targeted reading of its identity/PASS and relevant proof/source sections, including factorization and thermodynamic passage; not a new complete review of that older file. |
| FW06 proof | The complete 657-LF proof had already been read in this branch's batch-07 work. Its actual original-source variance, magnetization/pressure comparisons, and joint-window error are the adopted interfaces here. |
| MD06 and its review | They occur in the MR authors' provenance table. This reviewer did not newly read them completely and does not count their unrelated matrix or dissipation claims as premises of the new MR proofs. |
| HG07 and RE07 | Neither is a premise of this MR review. Work on those branches supplies no independent vote on MR. |

The directly used antecedent file identities are:

| Object | SHA256 |
| --- | --- |
| [PL06 proof](../work/pressure-mellin-flow-batch-06.md) | 7a10c681a8f81ddc6ff9353f72bc1c54b0256ca09087fb7bed10e08ab0fe5712 |
| [PL06 prior review](review-pressure-mellin-flow-batch-06.md) | 07eac958ecc4804c30e84c42b692f8e0f72333b7323faee652ca2d7404773fb0 |
| [FW06 proof](../work/field-weighted-cut-batch-06.md) | ea4f0546bb27894e20a0d8bab52c0ba035bdf11cecd892d09412582b497dcb02 |

The following primary sources were actually opened and read for
this review, not adopted from search excerpts:

- Charles M. Newman, *Inequalities for Ising Models and Field Theories
  which Obey the Lee--Yang Theorem*, CMP 41 (1975), 1--9:
  [original paper PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf).
  The read scope is the finite ferromagnetic model (1.1), Theorem 1
  with its nonnegative source coefficients, the Section 2 growth
  definition, Proposition 2 and its proof, and the adjacent cumulant
  expansion. The use here is the fixed-source product/growth input,
  with its infinite-source passage paid in the adopted PL proof.
  Theorem 10 was not used as a full-sequence field theorem.
- NIST [DLMF Section 5.12](https://dlmf.nist.gov/5.12):
  the opening restrictions \(\Re a,\Re b>0\), Euler's beta
  formula 5.12.1, and the positive half-line integral 5.12.3.
  Both beta parameters in the conditional root law are positive.
- NIST [DLMF Section 5.5](https://dlmf.nist.gov/5.5):
  reflection identity 5.5.3 and its noninteger argument restriction.
  Here \(q\in(1/2,1)\), so the use of that identity is valid.

The elementary sine substitutions in the Abel calculations were
also evaluated directly above; no unquoted fractional-inversion
or Tauberian theorem is needed. Search-only first-zero or
numerical-density references, and unspecified three-dimensional
magnetic exponent bounds, are not proof inputs. This review
does not independently certify an unseen result from those pages.

## 10. Retained failed routes and release boundary

The weaker support calculation retained in the manuscript gives
\(4V^3/(9B^2)\) and is correctly superseded by the derivative
Cauchy bound's \(3V^3/(2B^2)\). It was an analytic bound, not a
finite-graph experiment.

The other limitations carry useful information and are kept:
fixed-root compactness does not control moving critical tails;
the full first moment escapes; conditional regular variation
does not follow from bulk zero-measure uniqueness; the real
magnetic derivative estimate has a proved joint window; and
the exact Abel inverse supplies no error-stability modulus.
None of these limitations is repaired by assuming that independent
free blocks reproduce the critical magnetic experiment.

No mathematical program was run for this review. No old checker
was rerun. File identity inspection used the required Python
runtime convention. The final center-kernel addition is recorded
in the accepted manuscript and has been directly read here.

**Final status:** the identified MR manuscript and root measure
contribution pass this complete nonauthor review with no remaining
mandatory correction. The unconditional conclusions concern
finite-source defects, a complete deterministic thermodynamic
root measure, controlled real-field response, and exact recovery
of the original equation of state. The conditional Beta and
non-Gaussian-floor implications retain their additional hypotheses.
Fixed pure-power normalization, full-sequence uniqueness of the
critical random field, non-Gaussianity of that limit, the full
Schwartz mixed-moment target, and conformal/OS conclusions remain
unproved.
