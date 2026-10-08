# Native mean mass and the ordinary bubble: a source-preserving finite bridge

Research note, Ising 3.3.1, 2026-10-08 UTC. Author: survey_early.
This is an independent derivation from the credited NP, NA and augmented
visit inputs, followed by a deterministic application on the already
reviewed common SQ/H scales. It does not prove a positive native mass or
a positive limiting fourth deficit. The exact observer formulation is
recorded for review; no literature-priority claim is made.

## 1. Result, source checkpoint, and overlap with published work

For a finite zero-field ferromagnet, the original source \(w\), and any
nonnegative deterministic observer \(a\) supported where \(F=Gw>0\), put
\[
 m_a=E_{\mathrm{native},w}\sum_{z\in S}a_z,\qquad
 {\cal B}_a=\sum_{z,u}a_za_uG_{zu}^{\,2},\qquad
 \delta_w={3V_w^2-E M_w^4\over2V_w^2}.
 \tag{NB1}
\]
Then
\[
 \boxed{m_a^2\le 2{\cal B}_a(2\delta_w-\delta_w^2)
                     \le4{\cal B}_a\delta_w.}
 \tag{NB2}
\]
The observer does not change the endpoint distribution. The square on
\(G\) is an entrywise square, not a matrix product.

For the actual infinite critical free state, Gaussian
\(w_N(z)=\exp(-|z|_2^2/(2N^2))\), and the already established H-regular
scales (which include the SQ radii in the deterministic sense below),
\[
 \eta_N:=E_{\mathrm{native},w_N}
       \left[{1\over\chi_N}\sum_{z\in S}w_N(z)\right],
 \qquad
 \eta_N^2\le C\delta_N[1+\log(2+N)].
 \tag{NB3}
\]
Thus a native susceptibility-scale mean lower bound would give a
logarithmic defect certificate. Neither that premise nor a positive
constant deficit is proved here.

The fresh peer checkpoint is
cfa1732925ba7ed3974cf90fec4273e5ef629bcc. Its new NC theorem, fully read
together with its complete non-author review, already transfers the
augmented near-pair upper bound to native adaptive covers. It is credited
separately in the adjacent intake. Its H specialization is the direct
substitution of our already reviewed SI19–SI20, not a new geometry theorem.

NP means Ising 3.3.2, work/native-prediction-hit-kernel.md, exact blob
fe778f350455c9d04d3357d7e81571d00ab7e121. Its NP7, NP10–NP15 give the
deterministic prediction energy and its actual-native average. NA means
unit 2, msg/native-augmented-collision.md, blob
2054dd3117b45bc616415c53e01df5fb7f92c416, read at
140d7bffe8643d9d196b846f1ed2aa037e2b5c74. NA13–NA16 already derive a
square-root-defect native mean bound under an additional two-sided
critical power hypothesis, including an endpoint logarithm and a
conditional log-cubed lower defect. Those conclusions are not new here.

The older unit-2 native-capacity.md, blob
32998b974c7a06e130d0c59549b2e682b873f3c8 at that same checkpoint, instead
uses two independent native components in (9)–(11), hence a fourth power
of a local native mean. NA already replaced that mechanism by a
native–augmented experiment. The present scope is the explicit finite
arbitrary-observer cancellation in NB2, using NP's stronger Schur bound,
and its full Gaussian mean consequence on established H/SQ scales
without a power-law assumption. This is not the first square-root
native mass estimate, first capacity interface, or first native law
comparison.

## 2. Three experiments that must remain distinct

Let \(H\) be a finite free graph with finite nonnegative pair couplings,
zero field, and original Gibbs measure \(\mu\). It has full spin support.
Write \(G_{zu}=E_\mu\sigma_z\sigma_u\), \(M_w=\sum w_z\sigma_z\),
\(V=E M_w^2>0\), and \(F_z=E M_w\sigma_z\), for \(w\ge0\), \(w\ne0\).

The native experiment samples ordered marks with distribution
\[
 p_w(x,y)={w_xw_yG_{xy}\over V},
 \tag{NB4}
\]
then one integer current \(n_1\) of parity boundary \(x\triangle y\).
Let \(S\) be the marked component of the odd edges of \(n_1\). Canceled
marks remain physical marked vertices; \(S\) can be a singleton. For
distinct marks their membership in the same odd component follows from
finite parity. Zero-normalizer pairs have zero mixture weight.

Add an independent original vacuum current \(n_2\) to this same
experiment, and let \(K\) be the marked component of the positive support
of \(n_1+n_2\). This gives the genuine augmented marginal and
\[
 S\subseteq K,\qquad
 P(z\in K)={F_z^2\over V},\qquad
 P(z,u\in K)\le {2G_{zu}F_zF_u\over V}.
 \tag{NB5}
\]
Repeated query sites and repeated marks are included. Only the upper
two-visit bound will be transferred through this coupling.

Independently sample a fresh augmented component \(K'\) with the same
source \(w\). The NA/NP hitting probability is
\[
 \theta=P(S\cap K'\ne\varnothing),\qquad
 \delta_w\le\theta\le2\delta_w-\delta_w^2.
 \tag{NB6}
\]
The component \(K\) in the coupling is not \(K'\). In particular the
leftmost inequality \(S\subseteq K\) does not create independence.
We do not assign the augmented one-visit identity to \(S\).

For a deterministic set \(T\), let
\[
 {\cal L}_w(T)=
 \sup_{\operatorname{supp}b\subset T}
 { (F\cdot b)^2\over b^{\mathsf T}Gb},\qquad {\cal L}_w(\varnothing)=0.
\]
The finite covariance submatrices are positive definite by full spin
support. This is the ordinary spin linear prediction energy, calculated
before sampling a current record. NP proves
\[
 {E_{\mathrm{native},w}{\cal L}_w(S)\over V}
 \le\theta\le2\delta_w-\delta_w^2.
 \tag{NB7}
\]
We use no spin law conditioned on a sampled current record.

## 3. Proof of the finite observer bound

First assume \(a\ge0\) and \(a_z=0\) whenever \(F_z=0\). Define
\[
 b_z(S)={a_z\over F_z}{\bf1}_{\{z\in S\}},\qquad
 Y(S)=\sum_{z\in S}a_z,\qquad
 Z(S)=b(S)^{\mathsf T}G b(S).
 \tag{NB8}
\]
Terms with \(a_z=F_z=0\) are set to zero. A positive-coupling connected
graph and nonzero \(w\ge0\) have \(F_z>0\) everywhere; disconnected graphs
are allowed under the displayed support condition. If \(Y>0\), then
\(Z>0\). If \(Y=0\), set \(Y^2/Z=0\). The variational formula gives
\[
 {Y^2\over Z}\le{\cal L}_w(S),\qquad
 (E Y)^2\le E(Y^2/Z)\,E Z\le V\theta\,E Z.
 \tag{NB9}
\]
The middle step is Cauchy–Schwarz, including the zero branch.

Every summand of \(Z\) is nonnegative. Therefore NB5, and only its upper
two-visit direction, gives
\[
 \begin{split}
 E Z
 &=\sum_{z,u}{a_za_uG_{zu}\over F_zF_u}
                  P_{\rm native}(z,u\in S)\\
 &\le {2\over V}\sum_{z,u}a_za_uG_{zu}^{\,2}
 ={2{\cal B}_a\over V}.
 \end{split}
 \tag{NB10}
\]
Combining NB9–NB10 with NB6 proves NB2. This calculation cancels both
potentials and the source variance exactly; it does not compare
unrelated source normalizers. Positivity of the observer is essential
to this entrywise use of NB5. No signed-observer or matrix-order
extension is asserted.

For \({\cal B}_a>0\), the slightly stronger inversion is
\[
 \delta_w\ge
 1-\sqrt{1-{m_a^2\over2{\cal B}_a}}
 \ge {m_a^2\over4{\cal B}_a}.
 \tag{NB11}
\]
NB2 itself ensures that the expression inside the square root is
nonnegative. If \(a=0\), both sides of the non-inverted bound vanish.
For a finite observation region \(D\), taking \(a={\bf1}_D\) gives
\(m_D^2\le4\delta_w\sum_{z,u\in D}G_{zu}^2\), with no spatial
asymptotic hypothesis.

## 4. Original infinite law and ordered cutoffs

Fix the source scale \(N\). The retained NP/OI localization construction
first fixes a finite endpoint-source cutoff, exhausts true free outer
boxes, passes the full component record including first-current parity,
and removes the source cutoff using the original ordered-mixture total
variation bound. This yields the native law and its natural
source-plus-vacuum coupling at the prescribed infinite critical free
state. It is the law used by NC, not a collision-conditioned law.

For a fixed finitely supported observer, either pass the finite argument
through that construction, or apply the established infinite NP
inequality to \(S\) intersected with its fixed finite observer support.
Finite covariances and potentials converge; the limiting potentials at
these finitely many vertices are positive. There is no infinite
covariance inverse. The bound uses the actual infinite two-point
function only after outer exhaustion.

For any nonnegative summable observer \(a\), now use
\(a^{(L)}=a{\bf1}_{\Lambda_L}\) and let \(L\to\infty\). The left means
increase to \(m_a\) and are bounded by \(\sum a\); the right bubble forms
increase to \({\cal B}_a\le(\sum a)^2\). Thus NB2 holds for the summable
observer without a summability assumption on \(a/F\). All these limits
are at fixed \(N\). Only subsequently does \(N\) run through a selected
macroscopic sequence. No scale-uniform free-box threshold is claimed.

## 5. The full Gaussian bubble on common H/SQ scales

Use the actual translation-invariant critical free covariance on
\(\mathbb Z^3\), \(q(r)=G(re_1)\), and
\(\chi_N=\sum_{|z|_\infty\le N}G(z)\). The previously reviewed common-scale
input is
\[
 \chi_N\ge cN^{3/2},\qquad
 G(z)\le
 \begin{cases}
 C\chi_N N^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le N,\\
 C\chi_N N^{-3},&|z|_\infty>N .
 \end{cases}
 \tag{NB12}
\]
These are bounds at each chosen \(N\), not a two-sided power law for \(G\).

Precisely, H-regularity means
\(H_m/H_N\le C_H(m/N)^{1/2}\), where
\(H_m=\sum_{k\le m}(k+2)q(k)\).
BR and SI19–SI20 give
\(\chi_N\asymp NH_N\) and
\(\chi_m/\chi_N\le C((m+1)/(N+1))^{3/2}\), including \(m=0\).
MMS then gives the inner pointwise bound in NB12 from
\(q(r)\le C\chi_r/(1+r)^3\). Axial monotonicity gives the outer bound from
\(q(\lfloor N\rfloor)\le C\chi_N/N^3\); bounded radii are absorbed into
constants. SQ radii satisfy this same H condition with a fixed enlarged
constant. This does not assert equality or intersection of prechosen
record lists. Neither an arbitrary branch of scales nor an arbitrary
Gaussianizing subsequence is declared H-regular.

Put \(w_N(z)=e^{-|z|_2^2/(2N^2)}\). Completing the square yields
\[
 \sum_z w_N(z)w_N(z+d)
 =e^{-|d|_2^2/(4N^2)}
    \sum_z e^{-|z+d/2|_2^2/N^2}
 \le CN^3e^{-|d|_2^2/(4N^2)}.
\]
This bound is uniform in the real Gaussian center and in \(N\ge1\).
Consequently
\[
 {\cal B}_{w_N}\le CN^3
 \sum_d e^{-|d|_2^2/(4N^2)}G(d)^2
 \le C\chi_N^2[1+\log(2+N)].
 \tag{NB13}
\]
Here are the three contributions, so the diagonal and distant Gaussian
tail are not silently dropped.

1. The onsite term is at most \(CN^3\le C'\chi_N^2\).
2. The shells \(1\le r\le N\) contain at most \(C(r+1)^2\) sites. NB12
   bounds their squared covariance by
   \(C\chi_N^2N^{-3}(r+1)^{-3}\). Multiplication by the exterior \(N^3\)
   factor and summation give \(C\chi_N^2\sum_{r\le N}(r+1)^{-1}\).
3. For \(r>N\), the outer bound in NB12 gives
   \(G(d)^2\le C\chi_N^2N^{-6}\). The complete Gaussian lattice sum is
   at most \(CN^3\), leaving at most \(C\chi_N^2\).

No variance rescaling or narrower endpoint source has entered NB13.
Substitution of \(a=w_N\) into NB2 proves NB3.

## 6. What has and has not been gained

If along these scales \(\eta_N\ge\eta_0>0\), NB3 proves
\[
 \delta_N\ge {c\eta_0^2\over1+\log(2+N)}.
 \tag{NB14}
\]
This is a conditional logarithmic certificate; it is not a positive
limiting amplitude. Conversely, along any such sequence with
\(\delta_N\log(2+N)\to0\), the actual native normalized total mass
\(\chi_N^{-1}\sum_{S}w_N\) tends to zero in \(L^1\), hence in probability.
The finite normalized second moments remain bounded, since NB5 gives
\[
 E\left({1\over\chi_N}\sum_{z\in S}w_N(z)\right)^2
 \le {2\lambda_N^2\over V_N\chi_N^2}
       \sum_{z,u}w_N(z)G(z-u)w_N(u)
 \le C .
\]
This does not itself upgrade convergence to \(L^2\).

These conclusions coexist with the nonzero diffuse augmented limit:
all of its susceptibility-scale mass may lie in \(K\setminus S\).
The proved strict-subcritical Riesz energies and NC adaptive-cover upper
bounds do not provide the missing native mean lower bound. The bound
NB13 still pays the critical logarithm, so even a native mean lower
bound would not by this argument give a positive constant deficit.
A native endpoint-energy/capacity lower event remains a stronger route.

The new record is a finite observable bridge with an explicitly
controllable deterministic bubble denominator. Its common-scale
application removes the extra power hypothesis of the corresponding
NA mass estimate on those scales; it does not establish the hypothesis
that supplies native mass. No claim about the ordinary-fold same-past
connector \(\Gamma\), a four-source allocation law, full posterior
degree tail, non-Gaussian field, pure-power normalization, full-sequence
limit or conformal covariance follows.

The adjacent source manifest records exact bytes and actual reading
depth. The argument requires no numerical experiment or finite
enumeration. The complete NP, NA and OE histories retain their earlier
review scopes; this note does not claim a fresh full proof audit of their
upstream primary papers.
