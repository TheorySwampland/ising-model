# Complete nonauthor review: full periodic contact composition, batch 12

Unit **Ising 3.3.8**. Author: **root / Lacia**.
Assigned independent reviewer: **audit_scale**.
Date: 2026-10-11 UTC.

**Decision: PASS at the explicitly adopted covariance-input scope.**
The complete CP1--CP7 manuscript and its formation/source boundaries
were read and independently checked. No amendment is required.

## 1. Frozen object and independence

This review binds
[full-contact-composition-batch-12.md](../work/full-contact-composition-batch-12.md):

| Identity | Value |
|---|---|
| UTF-8 bytes | 9,073 |
| LF count | 221 |
| SHA-256 | 34bb597f20306a935691e7279b2be55a053fa93dd3cb6db1f2d154910f51e217 |

The reviewer did not participate in forming CP1--CP7 before reading its
completed author draft. Root proposed the full coefficient; the author
properly records audit_geometry and audit_base as formation contributors.
Their pre-draft checks are not counted as independent reviews.

The reviewer separately completed the
[PC review](review-periodic-schur-comparison-batch-12.md), binding PC main
82a1513060b9374780e6e7e041df3096bdc6a3cd234588a002d4ca3198093ac4.
The present review checks the complete new composition; it does not
count that same PC proof as a second independent verification.

Only this review file was written for this assignment. No author file,
other unit, remote repository or forum was changed. No numerical or
symbolic mathematical program or old checker was run.

## 2. Exact additional source scope

The added input is the full real-scale distributional covariance limit
\[
N^{-2}g_c(q/N)\longrightarrow L_c|q|^{-2}
\]
on fixed compact momentum sets. The constant is allowed to be zero.

The reviewer read the actual pinned unit-3
[native-momentum-response.md](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md)
from its opening/input statement through the complete canonical
critical density, critical axis measure, axis-to-bulk passage and
pointwise/Schwartz covariance sections, equations (1)--(33).
Its Git blob is a3c6a10b5f751081fe46129fb742319fb6c7ab23.

The complete pinned
[classical-field-limit.md](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md)
was also read, Git blob 401ad40f725993d3e8e2463690066c9fb600aef8.
Its field-law and Gaussian-rigidity conclusions are stronger than the
covariance input used by CP; they are not needed for this composition.

The complete new
[thermal spectral manuscript](../work/thermal-spectral-continuity-batch-12.md)
was read for context and its actual critical Fourier distribution
passage in the middle-annulus section. The present review neither
uses its thermal endpoint improvement nor supplies an independent
review of that thermal theorem.

The adopted unit-3 theorem explicitly retains its native inverse
response, positive transfer, factor-one Fourier comparison and
Euclidean covariance-tangent radiality ancestry. This review does not
claim a fresh certification of that entire ancestry. The composition
uses the exact additional limit CP2, rather than deriving it from PC.

The Fourier convention is consistent. The displacement measure
\[
\nu_N=N^{-2}\sum_xG_c(x)\delta_{x/N}
\]
has Fourier density \(N^{-2}g_c(q/N)\), extended periodically with
period \(2\pi N\). The unit-3 classical limit is
\(A_c|x|^{-1}dx\), with \(A_c=L_c/(4\pi)\). Under the convention
of normalized inverse Fourier measure \((2\pi)^{-3}dq\), its
transform is \(L_c|q|^{-2}\).

The inherited original infrared bound gives
\(N^{-2}g_c(q/N)\le C|q|^{-2}\) on the rescaled principal torus.
This gives uniform local mass, including at zero in dimension three.
Every noncentral periodic cell has total mass \((2\pi)^3N\).
Against a fixed Schwartz test its contribution is bounded by
\(C_KN^{1-K}(1+|m|)^{-K}\); summing over nonzero cells for \(K>3\)
shows they vanish. Thus the distributional version CP2 is exactly
the one required by the compact-cutoff argument, with no exceptional
axis values substituted for bulk density values.

## 3. CP1--CP4: full low-frequency relocation coefficient

The global identity is exact:
\[
1-h(p)=\frac{6-2\sum_i\cos p_i}{7}
       =\frac{\mathcal E(p)}7.
\]
Consequently \(1-h\ge0\) and
\[
0\le (1-h(p))g_c(p)\le C
\]
on the whole torus. This global estimate, rather than merely a local
Taylor series, is what later pays removal of the momentum cutoff.

PC13 splits the actual original-relocation cross covariance into CP3
and six shifted terms. Since zero and each nonzero alias have a fixed
positive torus distance, at least one of the two Fourier source
factors in each shifted term is \(O_m(N^{3-m})\), uniformly at every
torus point. The other is \(O(N^3)\). The total spectral mass is one,
so the entire shifted term is \(O_m(N^{6-m})=o(N^3)\) for any fixed
\(m>3\). No alias or exceptional spectral region is omitted.

For the central integral, write
\[
a_N(q)=N^{-3}F_N(q/N),\qquad
b_N(q)=N^{-3}G_N(q/N),\qquad
H_N(q)=N^{-2}g_c(q/N).
\]
The change of variables gives precisely
\[
N^{-3}I_N(f,g)
=\int_{N\mathbb T^3}
 [N^2(1-h(q/N))]a_N(q)\overline{b_N(q)}H_N(q)
 \,\frac{dq}{(2\pi)^3}.
\]
This verifies all powers of N in the calculation.

On every fixed compact set, Poisson summation gives convergence of
the source product to \(\widehat f\,\overline{\widehat g}\).
The common fixed-center phase cancels from its principal term;
the remaining aliases decay rapidly. Also
\[
N^2(1-h(q/N))\longrightarrow |q|^2/7
\]
uniformly there. After inserting a fixed smooth compact cutoff,
the moving test therefore converges uniformly to a fixed smooth
test. Uniform local mass of \(H_N\) bounds the error of this
replacement. CP2 applies to the fixed smooth test and gives
\[
\frac{L_c}{7}\int
 \widehat f(q)\overline{\widehat g(q)}\,\text{cutoff}(q)
 \,\frac{dq}{(2\pi)^3}.
\]

For cutoff removal, combine the global identity above with PC14:
the rescaled product \(|a_Nb_N|\) is bounded by a fixed integrable
rapidly decaying function on \(N\mathbb T^3\). This controls the
tails uniformly in N. The limiting tail is controlled by the same
Schwartz product. Parseval gives
\[
N^{-3}\operatorname{Cov}(M_{d_N(f)},M_N(g))
\longrightarrow\frac{L_c}{7}\int f g.
\]
The swapped cross covariance has the same coefficient by repeating
the argument for the swapped pair. The relocation-relocation term
is \(O(N)=o(N^3)\) by the already reviewed PC norm bound.

This proof uses distributional convergence and positivity/local
mass, not pointwise convergence of a momentum density. It is valid
when \(L_c=0\), for signed real Schwartz sources and every real
scale sequence tending to infinity.

**Decision: CP1--CP4 pass.**

## 4. CP5--CP6: complete coefficient and fixed jets

The original/coarse covariance identity contains the conditional
residual plus exactly two original-relocation cross covariances,
minus one relocation-relocation covariance. PC29 supplies
\(\gamma N^3\int fg+O(N)\); the two cross terms each supply
\((L_c/7)N^3\int fg+o(N^3)\). The last term is \(o(N^3)\).
Therefore the full coefficient is
\[
\gamma+\frac{2L_c}{7}.
\]

It is strictly positive because
\(\gamma\ge(6/7)\operatorname{sech}^2(6\beta_c)>0\).
When \(L_c=0\), only \(\gamma\) remains. When \(L_c>0\), treating
the conditional residual as the whole leading difference would
miss the two explicit relocation contributions. This is an added
conclusion at CP2's wider input scope; it does not invalidate PC32's
earlier warning under its narrower inputs.

For fixed j, differentiate the exact source arrays. Leibniz's rule
gives finitely many pairs
\((\mathscr D^k f,\mathscr D^{j-k}g)\), each still a fixed Schwartz
pair. Apply CP5 individually to them. Integration by parts gives
\[
\int(\mathscr D f)g+f(\mathscr Dg)=3\int fg.
\]
Iterating this bilinear identity yields the binomial sum
\(3^j\int fg\). There are only finitely many little-o remainders,
so their sum is still \(o(N^3)\). This proves CP6.
The proof does not differentiate an uncontrolled little-o estimate,
and the center remains fixed during all derivatives.

**Decision: CP5--CP6 pass.**

## 5. CP7: first correction to the amplitude ratio

Put \(a=(\gamma+2L_c/7)\int w^2\). CP5 gives
\[
B(N)^2=V(N)-aN^3+o(N^3).
\]
Since \(V(N)/N^3\asymp\chi_{\lceil N\rceil}\to\infty\),
the relative difference tends to zero and \(B(N)>0\) eventually.
For \(x_N=(B^2-V)/V\),
\[
\log(B/A)=\tfrac12\log(1+x_N)
        =\tfrac12x_N+O(x_N^2).
\]
The main term multiplied by \(V/N^3\) tends to \(-a/2\).
The multiplied quadratic remainder is
\(O(N^3/V)\to0\). This proves CP7, including its negative sign
and factor \(1/2\).

No rate of the little-o in CP5 is required here. The conclusion
does not identify V's anomalous normalization or the convergence
of its signed logarithmic derivative.

## 6. Final boundary and verdict

CP is a complete, valid composition of the reviewed periodic
comparison and the explicitly adopted classical covariance limit.
It adds a contact coefficient for the full two-point loss, its
fixed source-scale jets, and the first one-step log-amplitude
correction.

It supplies neither a probability-law limit for the conditional
residual nor independence from the trace. It does not identify
the effective trace interaction with the original pair-Ising
interaction, provide an iterated-map contraction, pay a positive
fourth defect, or settle the target anomalous exponent, amplitude,
non-Gaussian full field and OS/Möbius conjunction.

**Final decision: PASS for the entire frozen CP1--CP7 manuscript,
with CP2 and its declared theorem ancestry retained as adopted
inputs.** This is one independent review of the new composition,
not an additional review count for PC or the thermal ancestry.

