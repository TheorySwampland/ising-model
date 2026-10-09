# Nonauthor review of field-weighted cuts and the joint pressure window

Unit **Ising 3.3.8**, batch 06. Reviewer: **magnetic06**.
Date: 2026-10-09 UTC.

**Verdict: PASS.** The complete frozen
[field-weighted-cut-batch-06.md](../work/field-weighted-cut-batch-06.md)
was read in ranges covering all 657 LF, including FW1--FW31 and its
source and failure record. The checked object is **26,679 bytes**,
SHA256 **ea4f0546bb27894e20a0d8bab52c0ba035bdf11cecd892d09412582b497dcb02**,
Git blob **78c54e22d6933fdb96debead6b51bf054227355e**.
No mathematical or source correction is requested for this version.
No mathematical program or old checker was run for this review.

## 1. Independence, target, and inputs actually read

Radius06 developed the proof after root supplied the finite-graph
candidate. The reviewer did not participate in that candidate, the
weighted-cut derivation, the joint-limit argument, the normalized-window
exclusion, or the independent-block loss proof. The reviewer previously
contributed to the pressure--Mellin manuscript PL, which FW cites as a
baseline. That authorship is disclosed: this is not another independent
review of PL. In FW, the existence of uniform-field pressure and all
estimates needed for FW18 are instead proved by FW9--FW17. Those steps
were reconstructed here without assuming PL's pressure existence,
Lee--Yang factorization, or Mellin results.

The repository `AGENTS.md` and the unit's complete `ENTRY.md`,
`input/problem.md`, and `input/README.md` were read earlier in this
batch; `AGENTS2.md` was not read. The target remains the specified
critical infinite free model with a fixed pure power and constant,
all real meshes, strong Schwartz-dual laws and all fixed real Schwartz
mixed moments, non-Gaussianity, the complete OS/clustering conditions,
smooth separated kernels, and the full finite-image Möbius/SCT law.
FW does not claim that conjunction is proved.

The following precise inherited portions were checked for their actual
use, without repeating the previously audited full ancestor chain.

| Input | Reading in this review and adopted scope |
| --- | --- |
| [block-mechanism.md](../work/block-mechanism.md) | Section 2 through BC6 and the complete Section 5. BC4--BC5 give the elementary sharp-block variance comparison. Section 5 states and reconstructs the constant susceptibility lower exponent, with its existing source chain. SHA256 `5b39e3437bcc1b97a66a16727cc4bfdf7a2506f236bb1aabee1396d01607c6fb`. |
| [review-block-mechanism.md](review-block-mechanism.md) | Complete 184-LF / 16,272-byte nonauthor review, including its express original-state scope and prior full susceptibility reconstruction. SHA256 `22ed149509b6136f058f3086d93c189786fbca5439c46555a687fae3e7c1b736`. |
| [research-source-ledger.json](../input/research-source-ledger.json) | Complete ledger and the susceptibility source/version entries. Its SHA256 is the one cited in FW: `4987d619b90d23a8c35a25a095d9f869d92fa32dd1cda3beb151fc0a3d21866c`. The separate block ledger was also read as a provenance record. |
| [amplitude-mechanism.md](../work/amplitude-mechanism.md) | Section 4 through (4.2), fixing the compact reference and the real-scale variance comparison. SHA256 `931682c864dfee878abd4d2662dac77ea8ea9c7e9cc772fe7eae9a8b6ae13951`. |
| [retained-scale-curvature.md](../work/retained-scale-curvature.md) | Section 1 including RC1: the already fixed compact radial nonincreasing plateau contains the unit cube and is not replaced by the Gaussian. |
| [two-point-scale-response-batch-05.md](../work/two-point-scale-response-batch-05.md) | The square-completion and exact positive Gaussian formulas TP13--TP15. SHA256 `fc421bccf5ba23079d0e48f1f74df3e2c1d02cacd4c162ed654c4bd9795598ab`. No old curvature or Poisson-error check was rerun. |

The hashes above and the FW hash were checked directly. The new proof
uses the established constant bounds
\(cn^{4/3}\le\chi_n\le C(n+1)^2\); it does not require the stronger
strict susceptibility refinement or a rate for that refinement.

## 2. Finite GKS, GHS, and the coupling-response inequality

The finite doubled-spin argument in Section 1 was reconstructed.
Under \(\sigma=s+t,\tau=s-t\), a difference of spin monomials has
coefficient 2 on each term containing an odd number of \(t\)'s.
The product of two such differences has nonnegative coefficients.
The doubled Boltzmann factor has exponent
\(2\sum K_{ij}(s_is_j+t_it_j)+2\sum h_is_i\); its power series also
has nonnegative coefficients. A local uniform moment of a monomial
in \((s_i,t_i)\) vanishes if a sign has odd multiplicity or both
coordinates have positive powers, and is otherwise nonnegative.
Absolute convergence in the finite graph pays the expansion. Thus
the GKS covariance sign used for monomials, including overlapping
sets of labels, follows with the correct factor \(1/2\).

The necessary classical GHS statement was directly checked in
[Camia--Garban--Newman, arXiv:1205.6610v5, Theorem 3.6](https://arxiv.org/html/1205.6610v5#S3.SS1).
It is stated for a finite general graph, nonnegative pair couplings,
inhomogeneous nonnegative external fields, and any three vertices.
The displayed third cumulant is exactly \(\partial_{h_z}C_h(x,y)\).
The repeated-label cases are also consistent directly: for example
\(\langle\sigma_i;\sigma_i;\sigma_k\rangle=-2m_iC_h(i,k)\le0\).
No planar scaling result in that paper is used. Auxiliary retrievals
of the DSS HTML page returned an internal error during this review;
its arbitrary-signed-field extension is not a needed premise, and
no successful new DSS full-text audit is claimed here.

Integrating GHS on the segment from zero field to \(h\ge0\) gives
\(C_{K,h}(x,y)\le G_K(x,y)\), entrywise. GKS gives its lower bound.
Consequently the coupling derivative of the pressure ratio satisfies
\[
 0\le\partial_{K_{xy}}p_K(h)
 =m_{K,h}(x)m_{K,h}(y)+C_{K,h}(x,y)-G_K(x,y)
 \le m_{K,h}(x)m_{K,h}(y).
\]
The first sign follows separately by integrating the field derivative
of \(\langle\sigma_x\sigma_y\rangle\), again using GKS. Moreover,
\(\partial_{K_{yz}}m_{K,h}(x)\ge0\), so every interpolating
magnetization is bounded by that of \(K^1\). This verifies FW4 with
the coupling difference, and verifies that a deleted original edge
costs \(\beta_c\) times the endpoint product, without an extra 2.

Integrating a spin mean along the field segment gives FW5. At zero
field its initial mean is zero, and the integral of the covariance
is bounded by \(G_Kh\). This uses the same full graph on both
endpoints; no small-block susceptibility is substituted at this step.

## 3. Infinite free graphs and the actual exterior boundary

Finite zero-field spin monomials are monotone under adding vertices
and ferromagnetic edges. Their limits determine the finite spin laws
through the finite Walsh expansion. This constructs the stated free
limits even for an inhomogeneous or disconnected graph.

For fixed \(h\ge0\) in \(\ell^1\), the source tail is uniformly
bounded over configurations. Approximating by finite sources proves
convergence of both the moment generating function and each tilted
local moment. Positivity of the normalizer pays passage to the
ratios. Therefore finite-graph FW4 can first be used in common free
boxes and then passed to the two infinite free graphs. A finite set
of changed edges causes no summation interchange issue. In FW5,
the convolution tail is bounded by the source tail since \(0\le G\le1\).
These facts establish FW7 in the claimed original source law.

When \(h\) is supported in \(\Lambda\), deleting its crossing edges
disconnects the entire finite interior from the exterior. The free
exhaustion factors, and the zero-source exterior has pressure ratio
one. Hence FW8 compares the actual original infinite graph with the
free law in \(\Lambda\). This is not an application of nonnegative-
field GHS after conditioning on an arbitrary exterior spin pattern.
An exterior source would have its own ratio and is correctly retained
or removed with a separate source cost.

For infinitely many deleted edges, finite exhaustions still give
pressure monotonicity and an extended-real edge upper bound. They
do not give a finite estimate by summing a constant over the whole
grid. The definition of the independent-block pressure later in the
proof avoids that invalid operation.

## 4. Uniform-field magnetization and pressure without a PL premise

Uniform field is treated by its own free-volume limit, not as an
\(\ell^1\) tilt. GKS makes the center magnetization monotone with
the free graph and with the field. Translation and cofinality make
its limit independent of the fixed site. Finite-graph comparison and
the preceding localized-source passage then give the uniform bound
\(m_{K,h}(x)\le M(u)\) whenever \(K\le\beta_c\) and \(0\le h\le u\).
No uniqueness of a uniform positive-field Gibbs state is needed.

Finite-volume GHS gives concavity in uniform field, which survives
pointwise passage. The inequalities \(\tanh u\le M(u)\le1\),
monotonicity, and \(M(0)=0\) hold in this prescription. Concavity
on the closed positive half-line suffices for the chord inequalities
used below; continuity at zero is not assumed.

For the spatial average in \(B_N\), the upper bound is \(M(u)\).
Every site at distance at least \(R\) from the boundary has a free
radius-\(R\) cube as a subgraph, giving the common lower bound by
its center magnetization. Taking \(N\to\infty\) and then
\(R\to\infty\) proves average convergence at each \(u\).
The finite-volume pressure identity integrated in \(u\), followed
by bounded convergence, therefore proves both existence of \(\phi\)
and \(\phi(u)=\int_0^uM(t)dt\).

The chord bound \(M(t)\ge(t/u)M(u)\) gives
\(\phi(u)\ge uM(u)/2\); monotonicity gives the reverse upper bound
\(\phi(u)\le uM(u)\). Similarly,
\(\phi(su)=s\int_0^uM(st)dt\) lies between \(s^2\phi(u)\) and
\(s\phi(u)\). This reconstructs every assertion in FW10.

There are exactly \(3(k-1)k^2r^2\) interfaces in the stated tiling.
FW4 bounds their cost by that count times \(\beta_cM(u)^2\).
After division by \((kr)^3\), the coefficient tends to
\(3\beta_cM(u)^2/r\). The pressure limit already just proved
therefore gives both signs and the constant in FW11, for every
integer \(r\) and every \(u\ge0\).

## 5. Every error in the joint \((L,u)\) window

FW14 follows by integrating along the segment between two fields
in \([0,u]\). The direction can be signed while each intervening
field remains nonnegative. It applies on all the decreased-coupling
graphs in the proof. The same bound for \(\phi\) follows from its
integral formula. Both replacements therefore cost \(M(u)\) times
the absolute source difference.

The following costs in FW15 were checked before division by \(L^3\).
All constants are uniform in \(u>0\), large real \(L\), and
integers \(1\le r\le L\), with fixed cutoff \(R\) and bounded centers.

| Operation | Verified upper cost |
| --- | --- |
| Remove the original Gaussian tail | \(C uM(u)L^3e^{-R^2/16}\) |
| Remove the uncovered lattice strip | \(C_RuM(u)rL^2\) |
| Cut all interfaces, including those adjacent to the exterior of the active region | \(C_R\beta_cM(u)^2(L^3/r+L^2)\) |
| Make each block source constant | \(C_RuM(u)rL^2\) |
| Replace constant-field free-block pressures by volume times \(\phi\) | \(C_R\beta_cM(u)^2L^3/r\) |
| Replace the sum by the local-pressure integral, including the remaining strip | \(C_RuM(u)rL^2\) |
| Restore the continuous Gaussian tail | \(C uM(u)L^3e^{-R^2/16}\) |

For the tail, after enlarging the fixed \(R\), bounded centers and
\(L\ge2\) give \(|x-c|/L\ge R/2\) outside the truncating box.
Keeping part of the Gaussian for summation pays the displayed
exponential bound. The strip occupies \(O_R(rL^2)\) sites. The
selected blocks are finite in number; their complement has zero
source *before* FW7 is applied, so its free factor cancels exactly.
The Gaussian gradient is bounded by \(C/L\), uniformly in its
center, and all replacement field values remain in \([0,u]\).

For the Riemann sum, use the continuous cells corresponding to the
fixed lattice block partition. Rounding their outer boundary changes
only a strip of the same order. The \(M(u)\)-weighted Lipschitz
bound controls each cell error. The full translated integral equals
\(P(u)\) exactly. Finally \(L^{-1}\le r^{-1}\) absorbs the outer
surface term into FW15. No error in this calculation is first
estimated at fixed \(u\) and then asserted uniform without a bound.

Integrating the two Gaussian powers in FW10 gives FW13. Dividing
FW15 by \(\phi(u)\ge uM(u)/2>0\) gives FW16 with the required
ratio \(\chi_{\rm eff}(u)=M(u)/u\). If
\(\chi_{\rm eff}(u(L))/L\to0\), rounding
\(\sqrt{L\max\{1,\chi_{\rm eff}(u(L))\}}\) up to an integer
gives both separations in FW17 and eventually \(r\le L\).
The order of limits, first real \(L\to\infty\) at fixed \(R\)
and then \(R\to\infty\), proves FW18 uniformly over bounded
centers. No regularity of the function \(u(L)\) is necessary.
The explicit power window \(u=L^{-\alpha}\), \(0<\alpha<1\),
follows from \(M(u)\le1\) and has the stated integer block choice.

## 6. Original normalization, Gaussian convolution, and the exclusion

The original sharp-block overlap formula gives
\(\operatorname{Var}T_{2n}\ge n^3\chi_n\). Tiling into eight
side-\(n\) cubes and the \(L^2\) triangle inequality give
\(\operatorname{Var}T_{2n}\le64\operatorname{Var}T_n\).
This verifies the lower constant in BC5 without an unproved
monotonicity in displacement. The upper constant follows directly
by counting overlaps. The plateau, a bounded covering of its support,
and positivity of \(G\) compare \(\Gamma_L^2\) to this block variance.
For the Gaussian upper bound the sum of block suprema is uniformly
finite, since \(n/L\in[1/2,1]\); on the fixed reference support
the Gaussian is bounded below uniformly in bounded centers.
The Gaussian mass sum is comparable to \(L^3\). Thus every
comparison in FW20 applies to real \(L\) and the same \(n=\lfloor L\rfloor\).

For FW21, Herglotz positivity of the original covariance and the
positive Fourier transform of the centered lattice Gaussian make
their convolution maximal at zero. The bound
\(g_{L,c}\le Cg_{\sqrt2L,0}\) reduces to
\(H(L)=\sum G(z)e^{-|z|^2/(2L^2)}\). The exact positive expansion
TP15 gives \(V_{L,0}\ge c_0L^3H(L)\), and FW20 bounds this by
\(CL^3\chi_n\). This uses the same scale \(L\); it does not need
a new comparison with \(\chi_{\lfloor\sqrt2L\rfloor}\).

Each normalized endpoint mean is consequently at most
\(C\theta\chi_n/\Gamma_L\), whose square is at most
\(C\theta^2\chi_n/L^3\). Combining with the finite edge count
verifies FW22. Taking the minimum with \(M(u)^2\) gives FW23
in its bare-field convention. The coarse upper estimate can fail
to vanish while the actual pressure loss remains bounded; the
manuscript explicitly separates those facts.

The stronger exclusion is proved independently of that coarse bound.
GHS gives \(F(u)\le e^{u^2V/2}\), while symmetry and
\(Y\sinh(uY)\ge uY^2\) give \(F'(u)\ge uV\).
Therefore
\[
 S M(u)\ge p'(u)=F'(u)/F(u)
 \ge uV e^{-u^2V/2},
\]
which is exactly FW24. At \(u=\theta/\Gamma_L\),
\(V/S\ge c\chi_n\) and \(u^2V\le CT^2\) hold uniformly on
\(0<\theta\le T\). Thus FW25 is genuinely uniform down to
\(\theta\downarrow0\), without dividing by an unbounded
theta-dependent factor.

The inherited susceptibility lower bound then implies
\(\chi_{\rm eff}(\theta/\Gamma_L)/L\ge c_TL^{1/3}\).
There is no block scale \(r=o(L)\) satisfying FW17 in this window.
This rejects the *sufficient mesoscopic window*, not every possible
joint pressure approximation. It imports no magnetic exponent.
The algebra of the inherited lower bound was also checked: from
\(n^3\le C(X^2+nX^{3/2})\), choosing a sufficiently small constant
rules out \(X<cn^{4/3}\); monotonicity and fixed-factor rounding
give every large integer scale. No strict refinement is needed.

## 7. Genuine loss for independent free blocks

The product of finite free-block laws is a precisely defined different
spin law. Each block pressure is between zero and its source
\(\ell^1\) mass, so the sum in FW27 is absolutely convergent and
is the product-law pressure. Finite exhaustion and GKS give its
ordering below the original pressure. An infinite sum of edge costs
is not used to prove finiteness.

GHS on each free block bounds its pressure by half its zero-field
source variance. Free-domain monotonicity then bounds its pair
correlations above by the original \(G\). Symmetrizing with
\(2h_xh_y\le h_x^2+h_y^2\), and using the separation bound
\(\|x-y\|_\infty\le r-1\), gives precisely
\(p_r^{\rm blocks}(h)\le\chi_r\sum h_x^2/2\).
The susceptibility is used in the valid upper-bound direction.
FW20 and the Gaussian square sum therefore prove FW29.

For the original law, symmetry and \(\cosh t\ge1+t^2/2\)
prove FW30 at the same normalizer. On \(0<\theta\le T\),
\(\theta^2/\log(1+c\theta^2)\le(1+cT^2)/c\); hence the
ratio estimate FW31 is uniform on the stated interval, including
arbitrarily small positive strengths.

If \(\chi_{r(L)}/\chi_{\lfloor L\rfloor}\to0\), the block
pressure is a vanishing fraction of the original pressure. For
fixed positive \(\theta\), its absolute pressure tends to zero,
whereas the original pressure retains the positive lower bound
\(\log(1+c\theta^2)\). This proves the claimed positive liminf
of the loss. The susceptibility bounds give the rate
\(O_T(L^{-2\delta})\) for \(r\le L^{2/3-\delta}\), and give
vanishing without a rate for \(r=o(L^{2/3})\), exactly as stated.

This deletion changes bonds and takes independent free cells. The
previous retained-grid construction instead keeps the actual grid
record and its predictor. These are different operations, so the
new pressure loss is consistent with the earlier small conditional
variance of the discarded interiors. No non-Gaussianity conclusion
is inferred from the loss.

## 8. Final acceptance boundary

The accepted increments are the actual magnetization-weighted edge
estimate, its infinite-free-state and true-boundary passage, the
relative joint pressure theorem on the explicit effective-susceptibility
window, the uniform exclusion of bounded normalized strengths from
that sufficient window, and the actual loss under sufficiently small
independent free blocking. All use the prescribed source convention.

The proof does not supply a fixed pure-power normalizer, an integrable
physical amplitude curvature, convergence of the retained dependence
across scales, a full-sequence field law, or the non-Gaussian conformal
target. The reviewer requests no revision of the frozen object named
at the beginning. Only this new review file was written; no main
manuscript, source ledger, prior proof, or checker was modified.
