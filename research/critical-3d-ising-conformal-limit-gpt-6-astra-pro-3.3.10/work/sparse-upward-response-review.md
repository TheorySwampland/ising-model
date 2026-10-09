# Independent review of the sparse upward response

**Unit:** Ising 3.3.10, batch 11.  
**Reviewer:** /root/source_exterior; not an author of SU.  
**Date:** 2026-10-09 UTC.  
**Read baseline:** 3f4424e14234e47fa5fc8c49252d5959a7e515cd.

## 1. Scope and verdict

The reviewer read the entire 596-line
[SU manuscript](sparse-upward-response.md), frozen Git blob
**c1b08c1fab7a95d4519eb8f46573198ab05bc74b**, and independently
reconstructed SU1--SU37 and all limit and mixture qualifications.

**Mathematical verdict: PASS.** No mathematical correction is required
for the stated finite resolvent theorem, its complete field coupling,
moment and distributional transfer, or either stated geometric
application. One source label must be corrected before publication:
in §9, the pair-covariance citation **BW25/DS5** must read
**BW26/DS5**. BW25 is the earlier exponential correlation comparison.
The reviewer located both formulas in BW; root separately reported the
same label issue during the review. It does not affect any SU formula.

This is complete nonauthor review, not a blind review. Root sent the
Riccati candidate and the row-sum condition during the parallel branch
work. The reviewer authored EX, not SU, and supplied no SU proof or
geometric criterion before reading the frozen manuscript. The present
reconstruction does not count that earlier communication as an
independent validation.

## 2. Actual covariance and the finite matrix comparison

The exact finite-spin derivative is
\[
 \frac{d}{dt}G_{J_t}(x,y)
 =\sum_{e=\{p,q\}}\dot J_{t,e}
       \operatorname{Cov}_{J_t}(\sigma_x\sigma_y,\sigma_p\sigma_q).
\]
For nonnegative couplings, the unnormalized finite current switching
identity gives the lower covariance bound. The four-label instance
of the ordinary pairing inequality gives
\[
 \mu(\sigma_x\sigma_y\sigma_p\sigma_q)
 \le G(x,y)G(p,q)+G(x,p)G(y,q)+G(x,q)G(y,p).
\]
Subtracting the first pair product proves SU8's upper bound.
Both arguments operate at the finite-graph level and include repeated
labels. At zero coupling, the finite sums remain continuous; the
unnormalized proof also works directly with zero edge weights.
There is no division by a potentially zero sourced partition function.

For \(\dot J_e=\delta^+_e\), the matrix \(A\) has one entry
\(\delta^+_e\) in each of the two orientations of \(e\). Thus
\[
 (XAX)_{xy}
 =\sum_{e=\{p,q\}}\delta^+_e
       [X_{xp}X_{qy}+X_{xq}X_{py}],
\]
which has exactly the two crossed terms and no extra factor two.
This verifies SU9 for the whole finite-box correlation matrix,
including its diagonal. A diagonal entry of the actual matrix is
constant one; allowing its majorant to increase is harmless.

Let \(R_t=(I-t\Gamma A)^{-1}\). The finite matrix \(\Gamma A\)
is entrywise nonnegative. Under \(\operatorname{spr}(\Gamma A)<1\),
the series
\[
 R_t=\sum_{n\ge0}t^n(\Gamma A)^n
\]
converges for every \(0\le t\le1\), is entrywise nonnegative,
and is bounded on that compact interval. This reasoning does not
require diagonalizability. Symmetry follows from
\[
 A R_t=(I-tA\Gamma)^{-1}A=R_t^T A .
\]
In particular, \(A\) need not be positive semidefinite.

For the proposed majorant \(Y_t=\mathcal G_t\), the endpoint blocks are
\[
 Y_t(U,y)=R_tg_y,\qquad
 Y_t(x,U)=g_x^TR_t^T .
\]
The elementary derivative
\(\frac{d}{dt}(tR_t)=R_t^2\) gives
\[
 \dot Y_t(x,y)=g_x^TAR_t^2g_y
             =g_x^TR_t^TAR_tg_y=(Y_tAY_t)(x,y).
\]
This verifies the Riccati equation in SU11 with no inverse of
\(\Gamma\), and no inverse on the infinite lattice.

The comparison argument is genuinely entrywise. With \(D=X-Y\),
\[
 XAX-YAY=DAX+YAD.
\]
If \(m(t)=\max_{i,j}(D_{ij}(t))_+\), every negative entry of \(D\)
has a nonpositive contribution to the right side, because all
remaining factors are nonnegative. The positive contribution is
bounded by \(C(t)m(t)\), where \(C(t)\) is finite on a fixed finite
box and \(0\le t\le1\). The upper Dini derivative of \(m\) therefore
obeys this scalar inequality. Since \(m(0)=0\), Gronwall proves
\(X\le Y\). No Loewner comparison, strict first contact or
positive-semidefinite vector-field property is being assumed.

The finite free reference correlations are bounded by the prescribed
infinite-volume \(G\): enlarge the graph by initially independent
vertices and then turn on its nonnegative edges, applying SU8.
Consequently the comparison starts from the correct order.
Its finite endpoint matrix and bound are independent of the
outer box; the local free-state limit gives SU13.

## 3. The lower-background increment and the resolvent power

The potentially dangerous step SU14 is valid. For
\(0\le L\le\beta\), each interpolating graph satisfies
\[
 L+t\delta^+\le\beta+t\delta^+.
\]
Monotonicity and SU13 therefore give a common majorant for every
factor in its actual derivative. Integrating that derivative yields
\[
 \begin{split}
 G_{L+\delta^+}(x,y)-G_L(x,y)
 &\le\int_0^1(Y_tAY_t)(x,y)\,dt\\
 &=Y_1(x,y)-Y_0(x,y)
   =g_x^TA(I-\Gamma A)^{-1}g_y.
 \end{split}
\]
Both actual endpoints are retained on the left. The manuscript
does not subtract an upper bound for one endpoint from an upper
bound for the other. The derivative is first justified in finite
boxes; at fixed mesh all changed edges are finite in number and
all spin insertions are bounded, so the free limit creates no
parameter or source-sum interchange problem.

The same-mesh source attachment bound SU16 follows directly from
WM5--WM7. Its use of the original correlation kernel is essential:
translation invariance is never reapplied to a changed law.
The envelope \(|f|\), and later \(\rho_H\), only need a finite
cube-majorant sum; this is sufficient for the explicit lattice
spin sums and is not an extension of a limiting distribution's
test class.

Summing SU14 against \(|b_a|^2|f(ax)g(ay)|\) gives exactly the
finite-vector quantity
\[
 \mathcal Q_a(f,g)=h_{a,f}^TA(I-\Gamma A)^{-1}h_{a,g}.
\]
Its entries and its argument vectors are nonnegative; this establishes
the sign used by SU18. The symmetry is the matrix symmetry already
checked above. It is unnecessary, and in general inappropriate, to
interpret this as a positive-semidefinite quadratic form on arbitrary
signed endpoint vectors.

Under the row-sum criterion, \(\|(I-\Gamma A)^{-1}\|_\infty\le
(1-\lambda)^{-1}\), whereas
\({\bf1}^TA{\bf1}=2D_+\). These facts give
\[
 \mathcal Q_a(f,g)
 \le\frac{2D_+}{1-\lambda}
          \mathfrak M^2q_a^2\mathcal W(f)\mathcal W(g).
\]
An independent derivative check reaches the same denominator:
the two endpoint attachments are bounded at time \(t\) by
\((1-t\lambda)^{-1}\), and
\[
             \int_0^1\frac{dt}{(1-t\lambda)^2}
                       =\frac1{1-\lambda}.
\]
At \(\lambda=0\) the integral is one. Replacing the attachments
by their terminal maximum before integrating would unnecessarily
lose a second power, as the manuscript explains.

Apply this actual upward increment with \(L=K^-\).
Its endpoint is precisely \(K\). The independent downward comparison
for \(K^-\le\beta\) then proves SU21 by the triangle inequality.
Arbitrary downward support does not enter \(\Gamma A\) or its
row-sum condition. The zero-upward-endpoint convention is consistent
with every displayed formula.

## 4. The complete Hilbert-space field coupling

The finite FK monotonicity proof in DS10--DS14 only uses the ordered
nonnegative edge parameters. It applies to \(K^-\le K\) just as
to \(K^-\le\beta\). A common-uniform finite heat-bath coupling
orders the edge sets because the conditional edge probabilities are
\(p_e\) or \(p_e/(2-p_e)\), and both increase in the parameter and
in the other open edges. Zero parameters remain closed. No
infinite-volume FK uniqueness or coloring theorem enters.

For completeness, the reviewer reconstructed the coloring cost.
For fine-cluster vectors \(v_i\) and envelope masses
\(w_i\ge\|v_i\|\), select anchor \(i\) with probability \(w_i/W\).
The finer independent symmetric signs remain unchanged, and the
coarse cluster takes the anchor's sign. Coarse clusters use
disjoint sign families, so their signs remain independent and
symmetric. Conditional on anchor \(i\), the mean square difference
is bounded by
\[
  (W-w_i)^2+\sum_{j\ne i}w_j^2.
\]
Its weighted average is
\[
 \frac1W\sum_iw_i\left[(W-w_i)^2+\sum_{j\ne i}w_j^2\right]
                      =W^2-\sum_iw_i^2 .
\]
When \(W=0\) the vectors vanish. Differences across distinct
coarse clusters have mean zero, so no cross term is missing.
The result is valid in any real Hilbert space.

In the fixed weighted \(H^2\) space of SU22, the local Fourier
point-evaluation bound and a translated compact cutoff give
\[
 \|\delta_z\|_{H^*}\le C(1+|z|^2)^{-m_0/2}.
\]
The condition \(m_0>3\) makes its cube majorant summable.
Thus \(\Phi_a=b_a\sum_x\sigma_x\delta_{ax}\) is absolutely
and uniformly convergent in \(H^*\) at each fixed mesh.
Taking \(v_x=b_a\delta_{ax}\) and
\(w_x=|b_a|\rho_H(ax)\), the finite coloring bound is exactly
the positive-envelope variance increase controlled by SU19.
This proves SU23.

Finite-box joint spin laws have subsequential weak limits on the
compact product spin space. Uniform deterministic \(H^*\) tails
at fixed mesh pass the field cost through this limit. Each marginal
is the correct local-RN free state. This constructs the required
coupling without identifying infinite FK clusters.

The ordered upward and downward comparisons meet at \(K^-\).
Wasserstein's triangle inequality therefore proves SU24.
The arithmetic inequality
\((\sqrt{x}+\sqrt{y})^2\le2(x+y)\) gives SU25's constant two;
the separate \(\sqrt2\) constant remains available in a single
direction. At fixed mesh each field is deterministically bounded
in \(H^*\), so all stated Wasserstein laws have finite second
moments even before a mesh-uniform budget is invoked.

## 5. Moment, topology and mixture audit

SU28 uses \(K\le K^+\), followed by the upward increment relative
to the original \(\beta\) state. Its right side is the original
envelope variance plus \(\mathcal Q_a(\rho_H,\rho_H)\).
Since \(\epsilon_a\ge\sqrt{\mathcal Q_a(\rho_H,\rho_H)}\),
\(\epsilon_a\to0\) bounds this variance uniformly on the
sufficiently small original-mesh tail.

For every Schwartz test,
\(|f(z)|\le\|f\|_H\rho_H(z)\). Expand a finite even field
moment, take absolute values term by term using nonnegative spin
correlations, and apply the finite ordinary pairing inequality.
This gives precisely SU29, including repeated positions and
arbitrary signs of the physical test. Absolute summability at
fixed mesh then removes the source cutoff.
No pointwise inequality between a signed spin sum and a positive
spin sum is used, and no Gaussian law is inferred from the
pairing moment bound.

A nearly optimal whole-field coupling changes each test pairing
in \(L^2\) by at most \(\|f\|_H\epsilon_a\).
Telescoping a fixed product and using Hölder on the remaining
factors proves SU30. The required moment orders are fixed,
and each factor is controlled by its own marginal; no coupling
independence is necessary. The manuscript explicitly restricts
uniform constants to the sufficiently small tail when appropriate.
Odd total moments are zero in each zero-field state.

For topology, the weighted \(H\) norm is bounded by a fixed
Schwartz seminorm. The usual Hermite ladder estimates therefore
give a polynomial seminorm bound on \(h_\alpha\).
There are \(O(N^2)\) indices of total degree \(N\), so
\(s>r+3/2\) makes SU31 summable. Balls in the exponent-\(s\)
negative Hermite space are relatively compact in the exponent-\(s+1\)
space. Markov and the continuous inclusion into strong
\(\mathcal S'\) prove tightness. The argument does not identify
bounded Hilbert second moments with strong Hilbert tightness.

The Wasserstein comparison controls finite Hermite-coordinate
vectors. Their joint coordinates generate the Borel sigma-algebra
of the common separable weaker Hilbert space; hence tight limits
along the same mesh sequence coincide. This establishes the
stated transfer and does not establish uniqueness of the original
limit across different mesh sequences.

For mixtures, averaging couplings preserves the original marginal
because that marginal is the same in every term. Thus the field
quadratic cost is bounded by \(E\epsilon_a(K)^2\).
Higher moment transfer needs extra averaged higher moment budgets
or the uniformly bounded SU28 version stated in the text.
An \(L^1\) bound on the variance budget alone would not bound all
mixture moments; the manuscript does not make that error.
The experiment first choosing \(K\), then sampling its free state,
is stated explicitly. Nothing in this review or SU identifies it
with an arbitrary source-selected posterior or a microscopic
stress insertion.

## 6. The geometric example and its mesh hypothesis

The reviewer read the owned bubble note's §§1--4, including
the complete proof of its Theorem 4.1, and §§7--8.
Its all-small-mesh implication is correct in the scope used by SU.
One fixed positive bump gives
\(\chi(r/a)\le Ca^{-(3-2\Delta)}\).
Having every sufficiently small mesh permits the choice
\(a\asymp R^{-1}\) at every large radius.
MMS then gives, for \(n=\|x\|_\infty\),
\[
 G(x)\le G(ne_1)
        \le Cn^{-3}\chi(\lfloor n/3\rfloor)
        \le Cn^{-2\Delta}.
\]
Indeed every \(y\) in the smaller cube has
\(\|y\|_1\le n\), so
\(G(y)\ge G(\|y\|_1e_1)\ge G(ne_1)\).
This independently verifies the exact SU32 implication.
No bubble estimate or later arbitrary-subsequence result is needed.

The reviewer independently checked the cited primary source's
actual Ising/free-limit definitions, norm convention, footnote 1
and equation (1.6). The source states the required MMS comparison,
axis monotonicity, and real-space upper bound for
\(\beta\le\beta_c\). It is the nearest-neighbor model on
\(\mathbb Z^d\), and \(d=3\) gives the exponent one in SU36.
The source's \(x\ne0\) formulation becomes
\(C_{\rm IR}/(1+\|x\|_\infty)\) after increasing its constant
and using \(G(0)=1\). No Fourier inequality is inverted pointwise.

Under SU33, separate the unit ball from dyadic annuli:
each annulus contributes at most
\(CC_Uw_*2^{j(\alpha-2\Delta)}\).
The geometric series converges precisely under the stated strict
inequality \(\alpha<2\Delta\). Thus SU34 holds uniformly in
mesh and total support length.

A fixed finite number of coordinate segments has at most
\(2\lfloor R\rfloor+3\) vertices per segment in a radius-\(R\)
cube, regardless of its location or length. Hence \(\alpha=1\)
is valid. At most six NN edges meet one endpoint, giving
\(w_*\le6\delta_*\). Choosing the fixed strength small enough
gives a uniform row-sum gap. For \(O(a^{-1})\) edges the dose is
\(O(a^{-1})\), and \(q_a^2=c^{-2}a^{2\Delta}\).
This yields all three rates in SU35.

For the separate IR version, parameterize a segment by one integer
coordinate. If \(k_0\) is the coordinate of a point nearest to \(u\),
the sum is bounded by a constant times
\[
                 \sum_{|k-k_0|\le N}\frac1{1+|k-k_0|}
                         \le C\log(2+N).
\]
Moving the segment away from \(u\) only lowers the largest possible
sum. If the closest point is an endpoint the same one-sided bound
applies. A fixed finite union and \(N=O(a^{-1})\) give
\(\lambda_a\le C\delta_a\log(2+a^{-1})\).
The stated logarithmic strength, dose and square-root rate in
SU37 follow. This argument uses only the original mesh set for
the field moment input; it does not interpolate that input.

Finally, the two-vertex witness in §8 is correct:
\(\Gamma=\left(\begin{smallmatrix}1&t\\t&1\end{smallmatrix}\right)\),
\(A=\delta\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\).
The eigenvalues of \(\Gamma A\) are \(\delta(t+1)\) and
\(\delta(t-1)\), so its spectral radius is
\(\delta(1+\tanh\beta)\), while the physical correlation
is \(\tanh(\beta+s\delta)\) along the actual interpolation.
The majorant pole is not asserted to be a physical singularity.

## 7. Source scope and final requirement

The reviewer read in full:

- The repository AGENTS.md, owned ENTRY.md, input/problem.md
  and input/README.md at the stated baseline; AGENTS2 was not read.
- The frozen SU manuscript, all 596 lines.
- The complete DS manuscript, all 656 lines, Git blob
  **385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353**.
  This reading occurred earlier in the same batch for EX and is
  reused here with its exact scope; it is not counted as a second
  independent review of DS.
- The complete CF manuscript earlier in this batch.
  SU does not depend on EX or a new CF conclusion.

The reviewer additionally read the complete required source sections:
WM §1 through WM7 (the original-mesh translated-box proof);
M §3 through M15 and its full fixed-mesh infinite-sum justification;
BW's positive-polynomial comparison through BW27, locating BW25
and reconstructing the covariance proof BW26; and the bubble note
§§1--4 and §§7--8. No claim of a fresh complete BW, WM, M or bubble
review is made.

Primary source:
H. Duminil-Copin and R. Panis,
*New lower bounds for the (near) critical Ising and
\(\varphi^4\) models' two-point functions*,
arXiv:2404.05700v2, **10 January 2025**,
https://arxiv.org/html/2404.05700v2 .
The reviewer read the version/title, definitions (1.1)--(1.3),
the \(\ell^\infty\) convention, footnote 1 in full and (1.6)
with its preceding quantifiers. Other results returned on that
page are not adopted. The original MMS and infrared references
listed there were not separately reread.

No numerical or symbolic checker was run; every new bound above
was checked analytically. The only required revision is the
source label **BW25/DS5 → BW26/DS5**. After that correction,
the same proof verdict applies without changing any equation,
power, constant or hypothesis.

## 8. Final source-label correction and approval

The reviewer checked the final manuscript Git blob
**527dfe5f7158b5b9242a423b6236a9bcdd077fba**,
23920 bytes, 597 lines. Its only differences from the reviewed
proof freeze are the corrected **BW26/DS5** source label and the
top status/link referring to this completed review.
Reversing exactly those two changes reproduces
**c1b08c1fab7a95d4519eb8f46573198ab05bc74b**,
23879 bytes, 596 lines. Thus the mathematical body is unchanged.

**Final verdict: PASS, including the corrected source citation.**
The new MI-based moment-response improvement being investigated
elsewhere in this batch is not part of this SU1--SU37 proof freeze
or of this approval. It requires its own proof and review scope.
