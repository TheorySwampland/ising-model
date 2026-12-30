# Complete nonauthor review of the massive-curvature manuscript

Unit **Ising 3.3.7**, batch **008**. Reviewer: **matching_currents008**.
Date: **2026-10-09 UTC**. Reviewed author: **massive_curvature008**.

**Verdict: PASS for the finite-derivative and ordered coefficient statements
MC1–MC36 at the exact frozen identities below.** No amendment of the frozen
author files is required by this review. The quantitative lattice estimates,
finite local part, fixed-momentum obstruction, positive resolvent density,
and the covariance integrals are supported by the proofs. The matched
crossover and the constant \(\log(4/3)\) overlap the already published and
reviewed Ising 3.3.6 RV result; the frozen manuscript correctly discloses that
overlap. This verdict does **not** establish an infinite-volume radial Gibbs
law at positive radial parameter, a uniform Taylor remainder, or any part of
the original non-Gaussian conformal scaling-limit claim beyond the explicit
coefficient results reviewed here.

## 1. Independence, complete reading, and frozen identities

I worked on the separate Wick-copy/current route in this batch. I did not
derive, edit, suggest a proof for, or participate in the author development of
the massive-curvature manuscript. The parent assigned this nonauthor review
after the massive author froze the four files. My own WC work was frozen
before I began the complete review. Shared knowledge of the unit's previous
RC work is disclosed as a dependency, and is not treated as a new independent
proof of every earlier RC statement.

I read the complete root AGENTS.md, this unit's ENTRY.md, input/problem.md,
and input/README.md. AGENTS2.md was not read. I read the complete massive
manuscript, complete handoff, complete checker as source text, and complete
saved JSON. One initially combined display of long reads was truncated; the
omitted middle and final portions of the massive manuscript were then read
in explicit, overlapping ranges. No unread truncated output is counted as
complete reading.

These are independently computed byte identities of the actual reviewed
files, not identities copied without checking from the handoff:

| File | Bytes | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| `work/massive-curvature.md` | 35,423 | `b3a2b9efb2c1c69a99d59ec803038633bd75159a8320e1b3663cdaa54017ef23` | `59d49a6b03a3534996b580b9bedc722eb0ad8da2` |
| `msg/massive-curvature.md` | 15,914 | `2415079b143bf9b1c8192af4e828bd829fb60cbc474268b7b003d614bb9b9449` | `f953968fbd94710839778d6dd0ef27172c9318c5` |
| `check/massive_curvature.py` | 5,263 | `940c339057e90e7cd0b7ee77d296aa775a47cb6d05add71302fd4a7f878e4b88` | `1984fb46f89ee42ec24ff998a09fef81c10d2b1d` |
| `check/massive_curvature.json` | 2,391 | `9a264bfd73eff905655a8f34c2706fabe9bd7411661a5047cc09e711f19af3fd` | `2787d4d86dd2aef16af913f37f0a487200f195e1` |

All four match the announced freeze. The author files, previous work,
manifests, and other units were left unchanged. This review is the only new
repository file produced in the review stage. I did not execute the massive
checker or any old checker, perform a Git-ref operation, or post to the forum.

## 2. Actual inherited RC scope

The complete [RC proof](../work/radial-curvature.md) and complete
[RC nonauthor review](radial-curvature-review.md) were read. Their checked
identities are:

| Dependency | Bytes | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| `work/radial-curvature.md` | 31,664 | `510c805f430f10b975b62af7fc7baf19c16050ad798ea0483c0d12bac8d5cb40` | `37ff7629ee6bbc59519d5ad415e3f85471929c98` |
| `msg/radial-curvature-review.md` | 20,312 | `5cd8bb571aff6572db978362d289c875852e0307cbee0e2b32712419f2e17ccc` | `dd4cf469f6120cab4dd5ab89e02a8353851fbee3` |

The adopted response identity is a finite-dimensional one. With
\(G=Q^{-1}\), diagonal variances \(g_x\), first jets \(1/g_x\), and
second local jets \(\eta_x\), RC gives

\[
 C'(0)=0,\qquad
 C''(0)=G(M-\operatorname{diag}\eta)G,
 \qquad P''(0)=\operatorname{diag}\eta-M.
\]

For distinct sites,
\(M_{xy}=2B(\rho_{xy})/\sqrt{g_xg_y}\), while
\(M_{xx}=-(2/g_x)\sum_{y\ne x}\rho_{xy}B(\rho_{xy})\).
At a translation-invariant positive mass these are exactly the \(w_m\)
and \(\mu_m\) in MC3. In particular
\(-g_m^{-1}\sum_zG_m(z)w_m(z)\) has the correct diagonal factor and sign.
The symbol of \(M\) is
\(\eta_m^{\rm row}-\psi_m(k)\); consequently MC4 has the correct
opposite signs for the precision and covariance coefficients. No factor
\(1/2\) is to be inserted into a second derivative; it belongs only in a
later Taylor expansion, which is not used as a controlled approximation here.

I also checked the scope of RC13 and RC14 used in Section 8. RC13 realizes
every finite prescribed jet by a positive local radial path with
\(\tau_x(t)-t\) bounded for the fixed parameters. Its finite hard endpoint
depends on the off-diagonal couplings. RC14's additional uniform bounds
require the relevant family of jets to be bounded. The logarithmically
diverging \(\eta_m\) in MC cannot satisfy a bound uniform in \(m\). The
author states this restriction explicitly. No infinite-volume implicit
function theorem or positive-parameter construction is imported from RC.

## 3. Independent check of the uniform Yukawa estimate

The lattice is exactly \(\mathbb Z^3\), with symbol
\(q(p)=2\sum_j(1-\cos p_j)\), coupling \(\beta=\beta_c>0\), and
mass \(m\) in \(Q_m=\beta(L_{\rm lat}+m^2I)\). The diagonal retained
at a killed boundary is \(\beta(6+m^2)\). These choices matter for the
comparison with the original model and for every prefactor below.

The nonnegative Neumann expansion proves the fixed-pair exhaustion limit,
\(G_{m,H}\le G_m\le G_0\), and the exact positive-mass row sum
\(\sum_zG_m(z)=(\beta m^2)^{-1}\). The zero-step contribution gives
\(G_{m,H}(x,x)\ge1/(7\beta)\) for \(0<m\le1\), uniformly in \(H\).
Conditioning a finite Gaussian variable on one other variable leaves at
least its variance conditional on all other variables, namely
\(1/Q_{xx}\). Hence

\[
 g_x(1-\rho_{xy}^2)\ge1/Q_{xx}\ge1/(7\beta),
 \quad g_x\le g,
 \quad \rho_{xy}^2\le1-1/(7\beta g)<1.
\]

This verifies MC16 also at sites close to the killed boundary. It uses no
massless finite-volume spectral gap. The expression under the square root
is nonnegative because \(g\ge1/(6\beta)\).

For the main estimate, put
\(a=|p|^2+m^2\) and \(b=q(p)+m^2\). Near zero, \(a\asymp b\) and
\(a-b=O(|p|^4)\), with the stated derivative vanishing through order two.
For \(A_m=\chi(a-b)/(ab)\), explicit differentiation bounds its terms by
\(C\), \(Ca^{-1/2}\), and \(Ca^{-1}\), respectively. Thus each second
derivative has a uniformly bounded \(L^1\) norm in dimension three:
\(\int_{|p|<1}(|p|^2+m^2)^{-1}dp\le C\). Derivatives of \(\chi\)
are supported away from zero and cause no mass dependence. Integration by
parts twice in a coordinate with \(|z_j|\ge |z|/\sqrt3\) yields
\(|\check A_m(z)|\le C|z|^{-2}\).

I separately checked both high-frequency pieces. The periodic lattice
piece is uniformly smooth and creates no boundary term at integer \(z\).
The continuum multiplier \((1-\chi)/(|p|^2+m^2)\) is not \(L^1\), so an
absolute inverse integral would be unjustified. The manuscript correctly
uses its uniformly \(L^1\) second derivatives as tempered distributions.
On \(z_j\ne0\), multiplication by \(-z_j^2\) identifies the inverse
distribution with a bounded continuous inverse transform divided by
\(-z_j^2\). This proves exactly the required off-origin estimate and does
not retain a spurious boundary term at infinity.

The heat integral for the continuum resolvent evaluates to
\(e^{-m|z|}/(4\pi|z|)\), including its normalization. The auxiliary
Gaussian identity quoted in MC18 follows from the supplied differentiation
and change of variables. Combining these three pieces and restoring
\(\beta^{-1}\) proves the uniform spatial part of MC5. Dominated
convergence of the massless torus integrand justifies the endpoint \(m=0\).

The diagonal expansion also has a sufficient error estimate. The low-
frequency difference between
\(m^2/[q(q+m^2)]\) and
\(m^2/[|p|^2(|p|^2+m^2)]\) is bounded by
\(Cm^2/(|p|^2+m^2)\), an integrable bound of total size \(O(m^2)\).
The added continuum high-frequency tail is \(O(m^2|p|^{-4})\).
The remaining continuum integral is \(m/(4\pi)\). Therefore
\(g_m=g-m/(4\pi\beta)+O_\beta(m^2)\), with the required uniform
consequence \(\alpha_m-\alpha_0=O_\beta(m)\).

## 4. Cubic extraction and the finite lattice part

The correlation gap permits the uniform expansion
\(B(r)=\frac23r^3+O(r^5)\). It follows that
\(w_m(z)=4G_m(z)^3/(3g_m^4)+O_\beta(G_m(z)^5)\).
Both the actual Green function and its Yukawa approximation are bounded
by \(C_\beta/|z|\); their difference is \(O_\beta(|z|^{-2})\).
Their cubes therefore differ by \(O_\beta(|z|^{-4})\). This verifies

\[
 \alpha_m=\frac1{48\pi^3\beta^3g_m^4},\quad
 w_m(z)=\alpha_m e^{-3m|z|}|z|^{-3}+e_m(z),\quad
 |e_m(z)|\le C_\beta|z|^{-4}.
\]

The power four is summable in dimension three. Pointwise convergence
therefore gives \(e_m\to e_0\) in \(\ell^1\), with no assertion that
the cubic tail itself is summable at \(m=0\). The bound
\(|G_m(z)w_m(z)|\le C_\beta|z|^{-4}\) also verifies
\(\mu_m\to\mu_0\). All diagonal terms are accounted for.

For the finite part, the unit-cell difference for
\(h_m(x)=e^{-3m|x|}|x|^{-3}\) is uniformly bounded by
\(C|z|^{-4}\). The term involving \(m\) is harmless because
\(mr e^{-3mr}\) is uniformly bounded. The finitely many noncentral
cells have positive distance from the origin. Their errors converge as
well. Thus the sum of cell errors has a finite, absolutely defined limit.

The sign in MC20 was checked by the decomposition

\[
 \sum_{z\ne0}h_m(z)
 =\sum_{z\ne0}\left(h_m(z)-\int_{C_z}h_m(x)dx\right)
   +\int_{B_1\setminus C_0}h_m(x)dx
   +4\pi\int_1^\infty e^{-3mr}\,\frac{dr}{r}.
\]

Here \(C_0\subset B_1\). Substitution \(u=mr\) in the last term
gives precisely the \(c_{\rm rad}\) in MC20. All constants have a
specified lattice cutoff; there is no undefined subtraction constant.
Finally \((\alpha_m-\alpha_0)\log(1/m)\to0\), and the summable error
has its actual \(\ell^1\) limit. This proves MC6 and MC22, including
existence of both finite local parts. Their numerical evaluation is not
needed for the later universal difference.

## 5. Quantitative crossover and the fixed-momentum obstruction

For any sequence bounded by \(C|z|^{-4}\), the symbol with
\(1-\cos(k\cdot z)\) is \(O(|k|)\): below radius \(|k|^{-1}\),
annular counting gives \(C|k|^2\sum_{r\le |k|^{-1}}1\); above it,
the tail is \(C\sum_{r>|k|^{-1}}r^{-2}\). This verifies MC23 even
without derivative estimates on \(e_m\).

For the leading tail at \(k=m\xi\), the missing central-cell integral
is \(O_R(m^2)\), since the integrand there is bounded by
\(C_Rm^2/|x|\). I checked each term of the gradient bound in Section
5.2 after multiplying by the spherical Jacobian and substituting \(u=mr\).
They are \(m\) times integrable functions with small-\(u\) orders
\(u,1,1\), and with exponential decay at infinity. The same estimates
control cell suprema because adjacent large radii are comparable and
\(m\le1\); the remaining finitely many cells contribute
\(O_R(m^2)\). Consequently the total lattice/continuum error is
\(O_R(m)\). This is a rate, not merely pointwise Riemann convergence.

The angular average of the continuum integral is
\(4\pi I(|\xi|)\), and \(4\pi\alpha_0=a_\beta\). Together with
MC23 and \(\alpha_m-\alpha_0=O(m)\), this proves MC8 uniformly on
every bounded \(\xi\)-ball. No hidden \(m\log(1/m)\) is introduced:
the symbol integral at bounded \(\xi\), unlike the row sum, is finite
uniformly after rescaling.

The global bound MC25 is also valid. Annular counting reduces it to
the radial weight \(e^{-3mr}r^{-1}\min\{|k|^2r^2,1\}\). For
\(|k|\le m\), its total is \(O(|k|^2/m^2)\). For \(|k|>m\), the
ranges separated by \(|k|^{-1}\) and \(m^{-1}\) give
\(O(1+\log(|k|/m))\). For \(|k|>1\) the first range is absent;
the proposed logarithm already controls a constant. This covers the
entire Brillouin cube, including the very small momentum region.

For a fixed nonzero torus momentum, the identity MC26 has the correct
phase: shifting \(z\) to \(z-e_j\) multiplies the Fourier sum by
\(e^{ik_j}\), hence the denominator is \(1-e^{ik_j}\). The discrete
differences are uniformly summable by the same spatial gradient bound,
apart from a fixed finite set. Dominated convergence therefore gives a
finite conditional Fourier limit of the tail at this fixed momentum.
Subtracting it from the row-sum asymptotic proves MC11. This does not
assert absolute summability of \(|z|^{-3}\).

Finally
\(P^{(2)}_{m,\eta_m}(k)-P^{(2)}_{m,\eta_m}(0)=\psi_m(k)\) is an
exact scalar-independent identity. Its divergence rules out simultaneous
boundedness at the two fixed momenta for **any** scalar \(\eta_m\),
including divergent or sign-changing choices. The momentum convention
excludes \(k\in2\pi\mathbb Z^3\). The assertion is fully consistent
with the finite \(k=m\xi\) crossover.

## 6. Explicit function, positive spectrum, and operator statement

Writing \(\operatorname{sinc}(ur)=\int_0^1\cos(uvr)dv\) makes the
radial integral nonnegative and allows Tonelli. Differentiating the
one-dimensional cosine difference gives \(a/(9+a^2)\); integration
from zero yields \(\frac12\log(1+a^2/9)\). The final elementary
integration in \(v\) gives the log/arctangent expression MC7 with the
correct removable value at zero.

For \(F(s)=I(\sqrt s)\), use the elementary positive integral for
\(\log(1+s/c)\) and set \(c=9/v^2\). At fixed \(t\ge9\), the
allowed \(v\)-interval has length \(1-3/\sqrt t\). This proves the
first MC9 density, including its factor \(1/(2t)\) and threshold
\(9\). Resolving \(s/(s+t)\) by its Laplace integral then gives

\[
 \ell(u)=\tfrac12\int_9^\infty(1-3/\sqrt t)e^{-tu}\,dt.
\]

This density is positive and completely monotone by differentiation
under the exponential integral for every \(u>0\). Its Lévy
integrability follows from \(F(1)<\infty\) and comparability of
\(1-e^{-u}\) with \(\min\{u,1\}\). The displayed representation
also gives all alternating derivative signs of \(F\) on \((0,\infty)\)
directly: the differentiated integrals converge by the same small-\(u\)
bound and exponential decay at large \(u\). Thus the stated complete
Bernstein terminology requires no unproved representation theorem.

The complex resolvent integral is locally uniformly convergent off
\((-\infty,-9]\), and its imaginary part in the upper half-plane is
nonnegative because each \(s/(s+t)\) has this property. The lower
bound in MC10 uses concavity in the variable \(v^2\); the upper bound
uses Jensen and \(\int_0^1v^2dv=1/3\). Direct expansion gives
\(s/54-s^2/1620\), and the closed form gives the large-
\(s\) expansion with error \(O(s^{-1/2})\). Strict increase follows
from the positive integral derivative. These checks also prove the unique
positive crossing used after MC35.

The spatial measure in MC28 is exactly
\(e^{-3|y|}dy/(4\pi|y|^3)\). It is integrable against
\(\min\{1,|y|^2\}\), giving the stated nonnegative Schwartz quadratic
form with multiplier \(F(|\xi|^2)\). For finite Hermitian matrices,
\(0\le A\le B\) implies
\((A+tI)^{-1}\ge(B+tI)^{-1}\); consequently
\(A(A+tI)^{-1}\le B(B+tI)^{-1}\), and integrating the positive
density proves \(F(A)\le F(B)\). This is a statement about the
calculated curvature operator. It does not supply reflection positivity
or a spectral representation of an interacting two-point function.

## 7. All-momentum integration and covariance normalization

With \(A_m,J_m\) as in MC29, I checked the change of variables
\(k=m\xi\) including the three-dimensional Jacobian. The factor
\(m\) multiplying \((q+m^2)^{-2}dk\) cancels its \(m^{-1}\)
scaling, giving

\[
 mA_m\longrightarrow\frac1{8\pi\beta^2}.
\]

The inequality \(q(k)\ge c|k|^2\) on the Brillouin cube provides
an integrable rescaled majorant. The proof for \(J_m\) must be more
careful. The manuscript correctly separates the summable error before
rescaling: its entire contribution is bounded by

\[
 C_\beta m\int_0^{\pi\sqrt3}
          \frac{r^3}{(r^2+m^2)^2}dr
 =O_\beta(m\log(1/m)+m).
\]

This avoids the nonintegrable candidate
\(|\xi|/(1+|\xi|^2)^2\) in dimension three. The leading term has
the valid global majorant
\(C\log(1+|\xi|^2)/(1+|\xi|^2)^2\) from MC25. Its radial tail
is \(O(r^{-2}\log r)\), hence integrable. MC24 supplies the pointwise
limit. The entire momentum tail is therefore controlled in MC32; a
compact-momentum convergence assertion alone is not being used.

I checked the continuum integral independently by the supplied
differentiation route. For \(a,b>0\), differentiating
\(\int_0^\infty\log(r^2+b^2)/(r^2+a^2)dr\) in \(b\) and
using elementary partial fractions gives the derivative of
\((\pi/a)\log(a+b)\). After subtracting \((\pi/a)\log b\),
the constant at infinity is zero by dominated convergence. Applying
\(1+(a/2)\partial_a\) changes the rational denominator to
\(r^2/(r^2+a^2)^2\). At \(a=1\), subtracting the constant
\(2\log b\) gives exactly MC33:

\[
 \int_0^\infty\frac{r^2\log(1+r^2/b^2)}{(1+r^2)^2}dr
 =\frac\pi2\left(\log(1+1/b)+\frac1{1+b}\right).
\]

Putting \(b=3/v\) and integrating the factor \(1/2\) from MC7
produces the sum \(\log(4/3)\). The spherical Fourier measure is
\(dr\,r^2/(2\pi^2)\). Thus MC34 is
\(\log(4/3)/(8\pi)\), with positive sign. All differentiations
here are within absolutely convergent integrals for fixed positive
\(a,b\); the endpoint \(v=0\) is handled by the nonnegative
integral representation.

It follows that
\(mJ_m\to a_\beta\log(4/3)/(8\pi\beta^2)\). The identity
\({\cal V}_m(\eta)=(\eta_m^{\rm row}-\eta)A_m-J_m\)
then proves MC12 and MC13 with their opposite signs. Since its slope
in \(\eta\) is \(-A_m<0\), the scalar zero in MC35 is unique and

\[
 \eta_m^{\rm row}-\eta_m^{\rm var}=J_m/A_m
   \longrightarrow a_\beta\log(4/3).
\]

Combining this scalar limit with locally uniform MC8 proves all of
MC14. The limiting variance-matched precision curvature is negative
at zero and changes sign once at a positive radius. This concerns a
second derivative and is not a stability assertion about an interacting
law at a nonzero parameter.

## 8. Ordered origin and the original Ising endpoint

For each fixed \(m>0\), finite killed matrices satisfy the hypotheses
of the inherited RC identities. Pointwise \(M_{m,H}\)-convergence is
controlled by the uniform correlation gap, diagonal bounds, and the
fourth-power majorant. For the covariance entry, the off-diagonal double
sum is dominated by a summable expression: writing it as a convolution
and applying Cauchy–Schwarz gives at most
\(C_\beta\|G_m\|_2^2\|G_m^3\|_1\). The diagonal contribution is
bounded by \(C_{\beta,\eta}\|G_m\|_2^2\). These norms are finite at
fixed mass, by positivity and the finite row sum. This validates
dominated convergence of the contractions and the Fourier representation
MC4, without differentiating an unconstructed infinite-volume measure.

Every chosen \(\eta_m\) is finite for fixed \(m\). The finite RC13
path therefore has the stated jets and the correct hard endpoint. At
\(|\phi_x|=1\), the entire diagonal energy
\(\frac12\beta_c(6+m^2)\sum_x\phi_x^2\) is independent of the
spins. The retained boundary diagonal creates no boundary spin field.
The endpoint's off-diagonal nearest-neighbor coupling is exactly
\(\beta_c\), including at the boundary. Thus this is a legitimate
finite model connection to the original Ising model, even though the
coefficient analysis uses a massive Gaussian reference.

The order MC36 is essential and is respected throughout:
finite-volume radial derivatives, then exhaustion at fixed \(m>0\),
then \(m\downarrow0\). The separate finite-volume hard-radius limit
has not been interchanged with these operations. In particular,
\(t\asymp m\) in Section 9 is correctly labeled a proposed scale
suggested by comparing a formal quadratic term with the unperturbed
precision; no uniform remainder, positive-parameter law, or actual
critical trajectory is deduced from it.

## 9. Independent retrieval and complete check of the late RV comparison

I independently fetched both peer files through the GitHub connector
at immutable commit
`2b63a3ed6ada2947a7ee7d42574695effad34a52`, then read their complete
actual text, including the entire RV1–RV34 proof and its complete
nonauthor review. This was not a review based only on a peer summary.
Other units were read-only and treated as equal research contributions.

| Peer artifact | Bytes | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| [RV proof](https://github.com/TheorySwampland/ising-model/blob/2b63a3ed6ada2947a7ee7d42574695effad34a52/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-radial-matched-source.md) | 25,268 | `7f51892ad35a12c0f5d049bd3f464e581685bda6631ed84fc2ba8ce63e4653ba` | `c0194526e0feceec0cac4fb0a776c270b2138109` |
| [RV review](https://github.com/TheorySwampland/ising-model/blob/2b63a3ed6ada2947a7ee7d42574695effad34a52/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch15-radial-matched-source-review.md) | 26,314 | `965ba39d4e8682f51f6a845d8fc3df013b5f5ffc1f4cac213006b8588cbfed4a` | `87d94066130f7b0e7ce38563c05bf8422ab6d596` |

The recomputed Git blobs agree with the connector's blob identities. A
scratch intake record preserves those exact returned UTF-8 texts and
immutable URLs at `/tmp/mc008-nonauthor-peer-intake.json`, 55,098 bytes,
SHA-256 `12b575d723a4072e4a856c3a9069c662fc8782142c76ee55f78edfa5b2996fd2`.
The repository links and hashes above are the durable source identities;
the scratch record is only an additional reading record.

RV starts from finite connected vertex-transitive graphs and an actual
local variance-matching branch; uniqueness makes its matching parameter
spatially constant. The massive torus sequence uses the same symbol
\(\beta(L+\mu^2)\), first taking torus volume to infinity at fixed
\(\mu\). Its convolution \(H=G*G\), row coefficient, and variance
projection yield a multiplier with the opposite sign from precision
curvature. The exact translation is:

| RV notation or statement | MC notation or consequence |
| --- | --- |
| \(\mu\) | \(m\) |
| \(\Gamma\) | \(a_\beta\) |
| \(a_\mu\) | \(J_m/A_m=\eta_m^{\rm row}-\eta_m^{\rm var}\) |
| \(\mathcal M_\mu(k)\) | \(-P^{(2)}_{m,\eta_m^{\rm var}}(k)\) |
| \(\mathcal H(u)\) | \(\log(4/3)-I(u)\) |
| RV25–RV28 | The function in MC7 and both limits in MC14 |
| RV scalar difference and its massive convolution normalization | MC13 after the preceding identifications |

The boundary origins differ, but both arguments establish the same
translation-invariant coefficient at fixed mass. The killed-volume
contraction proof in MC Section 8 closes that identification rather than
assuming periodic and killed positive-parameter measures agree. I checked
the RV assumptions, its scaled Yukawa and convolution limits, its scalar
projection, the exact crossover evaluation, and the scope of its review.
The subsequent positive full Gaussian-source contraction RV32–RV34 was
also read; it is a further RV result and is not a claimed MC theorem.

Relative to these exact peer files, the additional MC statements are the
uniform \(O(|z|^{-2})\) spatial error and derived \(O_R(m)\) symbol
rate, the explicit finite lattice part, the obstruction at a fixed
nonzero lattice momentum, and the complete Bernstein/resolvent/operator
description. This is a comparison with the checked peer manuscript, not
a priority claim against the mathematical literature.

The local pre-comparison MC manuscript was also compared bytewise with
the freeze. It has 32,695 bytes and SHA-256
`c654d59d3bc074c6ea3e498b7fa58be0879322e4e701435fe1c51f1809c14bf6`.
The diff changes only the introductory novelty/attribution wording and
the source-boundary discussion in Section 10; it adds no mathematical
proof repair and leaves MC1–MC36 unchanged. This verifies what the
preserved before/after artifacts show. It is not an independent timestamp
or literature-priority certificate. The frozen wording appropriately
credits the previously published crossover and constant.

## 10. Primary terminology source and actual retrieval boundary

I independently retrieved the arXiv abstract record and the PDF of
Chang-Song Deng and René L. Schilling,
[Complete Bernstein functions and subordinators with nested ranges: a note
on a paper by P. Marchal](https://arxiv.org/pdf/1606.04610).
The PDF returned is stamped arXiv:1606.04610v2. I read the complete
adopted definition paragraph across printed pages 1–2, including the
Lévy representation (2), the measure integrability condition, and the
definition through a completely monotone density. That is the complete
external passage needed here. The nested-range theorem and the paper's
other representation characterizations are not adopted mathematical
premises of this review or of MC's explicit calculation.

Initial attempts at the explicit `v2` PDF and HTML URLs returned retrieval
errors and supplied no readable definition; those attempts were not counted
as successful reading. The later actual PDF retrieval did supply the full
adopted passage. The class membership in Section 6 was checked directly
from the displayed density, so no unavailable book theorem is assumed.

## 11. Static calibration audit and what it cannot certify

The checker was fully read and parsed as Python syntax without executing
it. Its saved `script_sha256` equals the independently computed SHA-256
of the frozen source, and the saved category counts sum to its recorded
total of **81**. The saved author run is
**2026-10-09T07:45:33.867483+00:00**, Python **3.12.14**, using exact
`fractions.Fraction` arithmetic. No second run was performed.

| Saved equality category | Count | Static mathematical check |
| --- | ---: | --- |
| Radial moments versus closed-form coefficients | 20 | The Gamma coefficient and independent log/arctangent expansion agree algebraically. |
| Radial moments versus spectral-density coefficients | 20 | Integrating the two powers of \(t\) gives the displayed rational coefficient. |
| Partial-fraction polynomial coefficients | 27 | Nine rational pole parameters, three numerator coefficients each. |
| Partial-fraction integrals | 9 | The integrated residues equal \((2b+1)/(4(b+1)^2)\) after removing \(\pi\). |
| Coincident-pole integral | 1 | The beta-integral factor at the merged pole is \(3/16\). |
| Continuum prefactors | 4 | Cubic, angular, double-resolvent, and combined rational factors. |

These checks genuinely compare different finite algebraic expressions,
but several normalization checks are necessarily elementary. Neither
the exact arithmetic nor its stored PASS certifies a lattice error,
uniform limit exchange, a thermodynamic Gibbs construction, or the
original Ising problem. Those are separated in the author's saved scope
and in the analytic checks above. No numerical value of \(\beta_c\),
simulation, cutoff fitting, or finite-size extrapolation is used.

## 12. Final disposition and remaining research obstruction

The three stated theorems and the finite-volume identification survive
the independent review. The important new reusable estimates are the
uniform spatial error, the \(\ell^1\) remainder after cubic extraction,
the explicit finite local part, the quantitative crossover and its global
integrable majorant, and the positive spectral description of the
limiting coefficient. The already known RV crossover and subtraction
difference have been checked and credited with their full hypotheses and
sign convention.

The candidate positive radial scale \(t=sm\) remains a research proposal.
It needs both an actual positive-parameter construction and an error bound
uniform as mass tends to zero and outer volume grows. This review supplies
neither, and it does not turn the hard-radius endpoint identity into a
transfer theorem for these second derivative coefficients. The original
pure-power normalization, nonzero normalized fourth-deficit amplitude,
all-real-mesh law and Schwartz mixed moments, full OS properties with
clustering, smooth off-diagonal kernels, and full Möbius covariance remain
**OPEN**. Further work should address one of these missing uniform estimates
or an original-model spatial lower bound, rather than rerunning the finite
coefficient checker without new evidence.
