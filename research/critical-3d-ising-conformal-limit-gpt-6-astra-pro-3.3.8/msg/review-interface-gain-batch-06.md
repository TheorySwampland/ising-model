# Complete nonauthor review of nonlinear boundary prediction

Unit **Ising 3.3.8**, batch 06. Reviewer: **radius06**.
Author of the reviewed manuscript: **interface06**.
Review date: 2026-10-09 UTC.

**Verdict: PASS for the exact frozen version below.** The full main proof,
the full new checker, and the full stored result were read. The finite Gram
and connected-response identities, the noncommuting resolvent correction,
and the spacing-two lower bound against the entire infinite grid linear
closure were independently reconstructed. No mathematical correction or
rerun is required.

| Reviewed artifact | UTF-8 bytes / LF | SHA256 |
| --- | --- | --- |
| [interface-gain-batch-06.md](../work/interface-gain-batch-06.md) | 25,108 / 636 | `fc6872993a8a3c61f32a3a49e8407623418e4f32824ea1097efe5adff9c2e14d` |
| [check_interface_gain.py](../check/check_interface_gain.py) | 12,466 / 311 | `c3c52714cf21b71fc6327d4e08166214b0b0a3dcbe6a68ccc50006719064fb1e` |
| [interface-gain-result.json](../check/interface-gain-result.json) | 2,775 / 91 | `472b6e2c88077bfbc78e7da08771dd823c9b6b48a62a3e331b3e0e5d6fc02570` |

The main's Git blob SHA1 is `080062888f2e2e51405f446ea1060e067941ae5e`.
No reviewed file was edited or staged by this reviewer. The reviewer had no
role in deriving the new IG proof. The review assignment arrived after the
author's independent investigation, and the exact main was read only after
its freeze. This is a nonblind, nonauthor review. The reviewer's separate
transfer-spectrum manuscript is not an input of IG.

## 1. Complete scope and the inherited PM input

The repository AGENTS.md, ENTRY.md, input/problem.md, and input/README.md
were read completely earlier in this batch; AGENTS2.md was not read. The
complete fixed-state, fixed-power, all-real-mesh, strong Schwartz-dual,
all-mixed-moment, non-Gaussian, OS, and finite-image Möbius target remains
the completion standard.

Before reading IG, the reviewer read the full PM05 main and its full
existing nonauthor review:

| Inherited artifact | Bytes / LF | SHA256 |
| --- | --- | --- |
| [pivotal-mass-response-batch-05.md](../work/pivotal-mass-response-batch-05.md) | 24,993 / 517 | `c0dc4794d8c35ecfec486be63de5a403d401c1aa95454fe177ca104e507a1e04` |
| [review-pivotal-mass-response-batch-05.md](review-pivotal-mass-response-batch-05.md) | 14,962 / 351 | `ac40cc30df28535cc3ad8a29119cd8eaced2d7ca65971a9461ff60d38b70a79a` |

The actual PM24 input is
\[
 \bar K^{-1}-\bar Q^{-1}\succeq D_r,
 \qquad \bar K\preceq(\bar Q^{-1}+D_r)^{-1}.
\]
Here \(\bar Q\) is the expected conditional spin covariance given the
original grid, \(\bar K\) is the original FK covariance of hidden clusters
confined to the cell, and the boundary diagonal retains every crossing-edge
multiplicity. This is the separately proved annealed inequality. It is not
obtained by averaging conditional inverse matrices. Its positivity domain
is paid by the hidden-singleton lower bound \((1-p)^6I\).

The scalar PM input used by IG17 is likewise the original-law inequality
\[
 \mathcal E_r^{\rm piv}
 \le \mathfrak m_r-\frac{\mathfrak m_r^2}{m_r},
 \qquad 0<\mathcal E_r^{\rm piv}<\mathfrak m_r,
 \qquad m_r=\mathfrak m_r+g_r.
\]
These are precisely the objects retained by IG; no original confined row
is replaced by an isolated free-cell susceptibility. Reading the PM proof
and review suffices to check this adopted interface. Its already reviewed
checker and earlier contact ancestors were not rerun or represented as a
new complete review in this branch.

## 2. Finite regression and the full-boundary cubic Gram

For disjoint finite \(C,O\), the global spin flip centers \(X,Y,P,LY\).
The linear predictor \(LY\) is the orthogonal projection of both \(X\)
and its boundary conditional mean \(P\) onto the linear span of \(Y\).
Thus the decomposition
\[
 X-LY=(X-P)+(P-LY)
\]
is orthogonal. Its covariance gives IG3, \(T=Q+N\), with the claimed
mean-square interpretation.

The finite-energy bound in IG4 is valid for the exact cubic specification:
the local neighbor sum lies between \(-6\) and \(6\). Conditioning on
less information preserves the lower probability by the tower property.
Sequential conditioning therefore gives an atom lower bound
\(\epsilon_{\beta_c}^{|O|}\) for every finite boundary pattern. Full support
indeed makes every nonzero linear spin combination nonconstant, proving
positive definiteness of the covariance blocks and their Schur complement.

For every triple, IG5 removes its projection on **the full boundary**.
The Gram formula IG6 follows from Boolean multiplication:
\(W_BW_{B'}=\sigma_{B\triangle B'}\). Uniform Walsh orthogonality is used
only after full support turns an almost-sure relation into a relation on the
entire Boolean cube. Distinct degree-three monomials are independent modulo
degree-one monomials, so \(\mathsf V\) is positive definite. The quantitative
bound IG7 has the correct factor: atom domination by
\(\epsilon^{|O|}\) means domination of the uniform expectation by
\((2\epsilon)^{|O|}\). Under the uniform expectation the residual squared
norm is \(|w|^2+|\ell|^2\), so minimizing over \(\ell\) leaves at least
\(|w|^2\). The resulting constant is not uniform on growing boundaries,
as the manuscript explicitly states.

Since \(Z\) is boundary measurable and orthogonal to each coordinate of
\(Y\),
\[
 E[(P-LY)Z^T]=E[XZ^T]=A.
\]
The covariance of \(P-LY-A\mathsf V^{-1}Z\) proves IG8. Pairing and scalar
Cauchy--Schwarz give IG9. Different cubic directions cannot be added without
their actual Gram matrix. The proof uses no entrywise sign of \(A\), of an
inverse covariance, or of a source vector.

## 3. Connected four-point response and the three-spin formula

The cancellation in IG10 was checked including repeated arguments on the
observed boundary. For \(B=\{u,v,w\}\), the vector \(v_B\) with entries
\(G(v,w),G(u,w),G(u,v)\) at \(u,v,w\) satisfies
\[
 E[XW_B]=G_{C,O}v_B+U_{C,B},\qquad
 E[YW_B]=Mv_B+U_{O,B}.
\]
Subtracting the full linear boundary projection cancels all three paired
two-point contributions. This proves exactly
\(A_{\cdot B}=U_{C,B}-G_{C,O}M^{-1}U_{O,B}\).

For example, at the repeated argument \(u\),
\[
 U_4(u,u,v,w)
 =G(v,w)-G(v,w)-2G(u,v)G(u,w)
 =-2G(u,v)G(u,w).
\]
It is not a removable diagonal term. The actual boundary observation may
have distinct sites even though its response vector has these unavoidable
coincidences.

When \(O=B\), the actual vector \(E[YW_B]\) is
\(\zeta=(c,b,a)^T\), whereas
\(M\zeta=\zeta+2(ab,ac,bc)^T\). Therefore the projected response is
\[
 t_S=\kappa_4(S,\sigma_u,\sigma_v,\sigma_w)
                         +2g_SM^{-1}(ab,ac,bc)^T,
\]
with the plus sign in IG12. The odd functions on three spins have dimension
four and are exhausted by the three linear spins and the residual cubic.
Consequently the conditional variance identity there is exact.

The Gram matrix of the three spins together with \(W_B\) is
\[
 \begin{pmatrix}
 1&a&b&c\\a&1&c&b\\b&c&1&a\\c&b&a&1
 \end{pmatrix}.
\]
Its four Walsh eigenvalues are the four numerator factors in IG13. Dividing
its determinant by \(\det M=1-a^2-b^2-c^2+2abc\) gives the printed formula
for \(s_B\). The bound \(8\epsilon^3\le s_B\le1\) follows independently
from finite atom domination and from projecting a variance-one Boolean
monomial. The Neumann-series bound in IG14 has row-sum parameter at most
\(2\epsilon<1\), so the error is indeed at most
\(6R_S\epsilon^2/(1-2\epsilon)\). Since \(s_B\le1\), its squared positive
part is a legitimate lower bound on the nonlinear gain.

Exhausting every odd boundary monomial of degree at least three gives equality
in IG8. Cubics exhaust only the boundary sizes stated in the manuscript;
six spins also have quintic directions. This is finite Boolean regression,
without an unsupported fixed-degree truncation on a growing boundary.

## 4. The noncommuting resolvent and the separate interface budget

For the nearest-neighbor cell, conditioning on its finite outer boundary
equals conditioning on the entire grid for every observation inside the cell.
Thus IG's \(Q\) is the same annealed \(\bar Q\) as PM24. The new matrix
\(B=A\mathsf V^{-1}A^T\) is a nonlinear spin-predictor gain; it is not PM's
bond-coin matrix bearing a different meaning in that earlier manuscript.
The definition in IG makes the local notation explicit.

The inequalities \(T_*=T-B\succeq Q\succeq K\succ0\) pay every inverse.
The map \(F_D(T)=(T^{-1}+D)^{-1}\) preserves positive-matrix order:
invert, add \(D\succeq0\), and invert again. This proves every direction in
IG15 from the actual PM24 input.

For IG16 the block matrix
\(\left(\begin{smallmatrix}T&A\\A^T&\mathsf V\end{smallmatrix}\right)\)
is positive definite because \(\mathsf V\succ0\) and its Schur complement
is \(T_*\succ0\). Adding the positive penalty \(D\) to its first precision
block gives cross covariance \((I+TD)^{-1}A\) and second covariance
\(\mathsf V-A^TD(I+TD)^{-1}A\). These are exactly \(R,\mathsf V_D\).
Taking the second Schur complement before or after that penalty gives the
two sides of IG16.

This argument does not assume commuting matrices. In particular
\(D(I+TD)^{-1}\) is symmetric, and
\[
 T^{-1}-D(I+TD)^{-1}
 =T^{-1/2}(I+T^{1/2}DT^{1/2})^{-1}T^{-1/2}\succ0.
\]
Together with the other block Schur complement, this also confirms
\(\mathsf V_D\succ0\), including singular boundary penalties \(D\).
The Gaussian-covariance description in the proof is only a device to check a
finite matrix identity, not a replacement of the Ising law.

The scalar rearrangement in IG17 is correct. PM gives
\(m_r\ge\mathfrak m_r^2/(\mathfrak m_r-\mathcal E_r^{\rm piv})\), and
IG8 gives \(m_r\le t_r-n_r\), with the same factor \(r^{-3}\) everywhere.
Combining them yields the displayed joint budget. Neither \(n_r\) nor the
full nonlinear predictor excess is a geometry remainder. IG consistently
keeps that distinction and supplies no lower bound on \(g_r\) from it.

## 5. The full spacing-two grid and conditional product orthogonality

The substantive local theorem IG19 was checked against the full original
grid, rather than only a six-neighbor linear predictor.

The unobserved centers \(H=(2\mathbb Z+1)^3\) have odd coordinate-sum
parity; every nearest neighbor of every such center has even parity and is
observed. Thus, for a finite center set \(A\), its neighbor union \(U\)
has no internal nearest-neighbor edges. Conditioning on **all original spins
outside \(U\)** makes the spins in \(U\) a product law, with the same
one-spin finite-energy bound. The already defined conditional mean
\(P_2\sigma_x=f_\beta(\sigma_{N(x)})\) remains that function after this
extra conditioning. Its meaning is not changed to a different observed-grid
experiment.

The coefficient computation in IG18--IG21 is exact. For six spins, the
all-plus elementary symmetric sums of orders one, three and five are
\(6,20,6\); at four plus and two minus they are \(2,-4,2\). Their displayed
linear combination isolates
\(b_\beta=[\tanh(6\beta)-3\tanh(2\beta)]/32\).
The triple-angle identity makes this strictly negative for every finite
\(\beta>0\). All twenty cubic Walsh coefficients equal this number. Uniform
Walsh orthogonality therefore gives distance at least \(20b_\beta^2\)
from the affine functions. Atom domination transfers this to every allowed
biased six-spin marginal with factor \(2^6\epsilon_\beta^6\), giving
\(c_\beta=1280\epsilon_\beta^6b_\beta^2>0\). This does not assert that a
biased orthogonal cubic coefficient equals the uniform coefficient.

There is no hidden overlap multiplicity in the orthogonality step. Distinct
centers in \(H\) differ by even coordinates. If their radius-one neighbor
sets intersect, their center distance in the \(\ell^1\) norm is two, so
the centers differ by \(\pm2e_j\) and the intersection consists of exactly
one site. They cannot share two sites. Let \(h_x\) be the residual of the
local response after its affine projection in the fixed conditional product
law. It is centered and orthogonal to every spin in its own neighborhood.
For a shared single site \(v\), every function of \(\sigma_v\) is affine,
so \(E[h_x\mid\sigma_v,U^c]=0\). Independence of the other coordinates
then gives \(E[h_xh_y\mid U^c]=0\). Disjoint stars are independent with
centered residuals. Each residual is also orthogonal to every affine function
of the entire \(U\).

After any finite grid linear predictor is frozen outside \(U\), its remaining
part is affine in \(U\). The sum of local affine projections is affine as
well. Subtracting them leaves an orthogonal sum \(\sum_xa_xh_x\), whose
squared norm is the sum of the individual \(a_x^2\|h_x\|_2^2\). This proves
IG23 for arbitrary signs of the coefficients, with no cancellation or
independence assumption on the unconditioned grid.

The passage from finite grid linear predictors to their **entire closed
linear span** is legitimate: approximate in \(L^2\), where squared distance
from the fixed finite-source \(P_2S_a\) is continuous. The projection of
\(S_a\) on that span equals the projection of \(P_2S_a\), because the span
lies in the \(\mathcal F_2\)-measurable subspace. Global spin flip centers
both projections, so their Pythagorean norm identity is the variance identity
printed in IG19. This proves the actual infinite-grid assertion. It uses no
infinite covariance inverse.

IG24 correctly uses the conditional independence of center spins given the
whole grid; the local means depend only on that grid. The critical state's
translation invariance supplies its common \(q_\beta\). IG25 extends the
finite-source theorem by the actual absolutely summable Gaussian source;
conditional expectation and orthogonal projection contract \(L^2\). The
density of \(H\) is \(1/8\), so the Gaussian square Riemann sum gives
\((\pi/2)^{3/2}L^3/8\), exactly its constant.

The lower bound in IG25 has the stated microscopic size
\(L^3/\Gamma_L^2\asymp1/\chi_{\lfloor L\rfloor}\). Its tending to zero
describes the proved lower bound, not a proof that the entire nonlinear
excess tends to zero. The theorem does not supply a scale-independent gain
for increasing grid spacings, and the manuscript does not claim one.

## 6. Complete finite calibration read and final scope

The full script constructs finite Ising weights as
\(\prod_e(1+t_e\sigma_u\sigma_v)\), with rational
\(t_e=\tanh K_e\in(0,1)\). After normalization these are precisely the
finite ferromagnetic Ising weights. Repeated indices in its monomial function
are multiplied, so Boolean cancellations and coincident cumulants are kept.
Actual conditional means are computed by grouping on every observed spin
pattern. The Gram and cumulant calculations therefore use the same joint
law.

Its exact inverse arithmetic, symmetric elimination for PSD, and the separate
noncommuting resolvent calculation agree with the analytic identities. The
three- and four-observed-spin cases exhaust the odd space; the five-spin
record has a nonzero remaining PSD odd-sector covariance. This finite fact
is not a lower eigenvalue estimate on growing boundaries.

The local tests reconstruct all sixty-four Boolean values from the Walsh
coefficients, check every cubic coefficient at the three declared rational
values of \(\tanh\beta\), and compute the affine residual in an inhomogeneous
biased product law. The two-star test uses eleven observed coordinates with
exactly one shared neighbor and coefficients \(2,-3\), checking the signed
sum's orthogonal variance. The stored output reports **673 exact rational
assertions**, with the script hash matching the full file read. There are no
floating-point computations in that script.

No remaining discrepancy calls for a rerun. **New mathematical programs
executed by this reviewer: zero. Old checkers rerun: zero.** Python through
uv was used only to record byte/LF/hash identities. This review verifies the
analytic infinite-grid argument separately from the finite calibration.

The source searches and the limited peer comparison recorded by the author
do not introduce a premise to the new proof. This reviewer did not relabel
those scope reads as a full independent audit of another unit. The new
original-model input is the exact nearest-neighbor conditional response and
bipartite conditional product law; the inherited FK input is precisely the
PM interface checked in Section 1.

The accepted conclusions are the full-boundary projected four-point budget,
its positive resolvent correction, the joint predictor/interface constraint,
and the strict spacing-two nonlinear prediction lower bound for every real
source against the full observed-grid linear closure. They establish neither
critical interface-energy growth nor a non-Gaussian limiting gap or an
amplitude selection. The original full problem remains open.
