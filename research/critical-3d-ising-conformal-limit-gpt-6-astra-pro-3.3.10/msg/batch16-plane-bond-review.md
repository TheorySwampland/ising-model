# Independent review of the local plane-pair response bound, LP v2

Unit Ising 3.3.10, batch 16, 2026-10-12 UTC.  
Reviewer: /root/survey_early, a noncontributor to LP.  
Authors of the reviewed manuscript: /root/survey_recent and /root.

**Verdict:** the complete frozen v2 mathematical manuscript passes
this review at its stated dependencies and scope. No mathematical
revision is requested. This is a conditional analytic obstruction
for the displayed local quadratic plane witness class; it does not
solve the original non-Gaussian conformal-limit problem.

## 1. Exact reviewed object and independence

The complete file
[work/plane-bond-response-bound.md](../work/plane-bond-response-bound.md)
was read as mathematical text, including every numbered formula
LP1--LP17 and every unnumbered paragraph.

| Freeze property | Value |
|---|---|
| Version | Author draft v2 |
| Bytes | 16,864 |
| LF count | 212 |
| SHA256 | f9c0b714554113b180711eeace72af3bb83b86836c1b3141f370b008ae7797de |
| Git blob | 7b4dc8b68528a240a3a0103acc710cd1a323708b |
| Read baseline for preexisting inputs | caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c |

This reviewer did not contribute the proposed estimate, its
finite-range extension, block-residual argument, or the cylinder
presentation. The assignment supplied the frozen file and the
items requiring audit. The proof was reconstructed independently
below. Only this review note was written; the manuscript and all
peer units were left unchanged. Existing PASS labels and the
authors' exploratory scans are not proof inputs.

## 2. Exact cylinder identity and the signed numerator

The factor \(1/2\) in
\(A_{UV}=(U-\theta U)(V-\theta V)/2\) is correct.
For plane-measurable \(W\), reflection fixes \(W\). It identifies
the covariances of \(\theta U\theta V\) and \(UV\) with \(W\),
and those of \(\theta U V\) and \(U\theta V\) with \(W\).
Hence, directly for finite cylinder functions in the prescribed
state,
\[
\operatorname{Cov}(A_{UV},W)
=\operatorname{Cov}(UV,W)-\operatorname{Cov}(U\theta V,W).
\]
This step requires no conditional independence of infinite halves.

The zero-field one-point means of \(U,V,\sigma_i,\sigma_j\)
vanish. In the covariance of \(UV\) with \(\sigma_i\sigma_j\),
the internal product \(E(UV)G(i,j)\) is subtracted exactly.
The two remaining disconnected products are
\(E(U\sigma_i)E(V\sigma_j)\) and its interchange.
Because \(i,j\) are fixed by reflection,
\(E((\theta V)\sigma_i)=E(V\sigma_i)\) and likewise at \(j\).
Those products therefore cancel in the difference, proving LP8
for arbitrary real signed source coefficients.

For each individual list of four labels, the all-label Ising
pairing inequality gives \(D_4\ge0\), while GKS for the two
monomials \(\sigma_x\sigma_y\) and \(\sigma_i\sigma_j\) gives
\[
D_4(x,y,i,j)
\le G(x,i)G(y,j)+G(x,j)G(y,i).
\]
Repeated labels are covered by the same parity convention.
Taking the absolute coefficient sum in the two cumulants of LP8
gives exactly \(T_e\) in LP2: there are two channels, and the
plane-reflected propagators equal the original attachments.
Thus LP10--LP11 and their factor \(2\) are correct.

The nonnegative-source improvement uses the peer's actual
cylinder sign CC12, passed to the free state at fixed finite
source support. It says the first deficit is at least the
reflected deficit. Subtracting two ordered nonnegative deficits
then costs only the first, giving \(T_e/2\).
There is no extension of this order to arbitrary signed source
vectors or an unproved positive-semidefinite matrix inequality.
The main signed LP4 bound does not need this improvement.

## 3. Finite-range coloring and the conditional residual bound

For a plane vertex the allowed partner count is at most
\(d_r=(2r+1)^2-1\). For a fixed pair \(e=\{i,j\}\), the union
of the two closed nearest-neighbor neighborhoods **in the plane**
has at most ten vertices. Every conflicting pair has an endpoint
in that union. Therefore at most \(10d_r\) pairs, including \(e\)
itself, can occur there. The conflict graph has degree at most
\(10d_r-1\), so the stated greedy coloring with \(K_r=10d_r\)
classes is valid.

Within a class, selected two-site blocks are disjoint and no
original NN edge joins two different blocks. All chosen vertices
are on the plane, so an original NN edge between two of them is
also a plane NN edge; there is no missed normal-direction edge.
Conditioning on every spin outside the finite union of selected
endpoints gives the product of the indicated two-site DLR kernels.
This is a finite conditional calculation in the actual infinite
Gibbs state, without any infinite conditional uniqueness step.

For an adjacent selected pair its internal strength is \(\beta_c\)
and each endpoint has at most five exterior neighbors. The
absolute exponent is at most \(11\beta_c\).
For a nonadjacent pair the internal strength is zero and each
endpoint has at most six exterior neighbors, giving \(12\beta_c\).
In both cases every one of the four spin states has probability
at least \(p_*=e^{-24\beta_c}/4\).

In its true conditional two-spin inner product, let
\(R_e=st-\operatorname{Proj}_{\operatorname{span}\{1,s,t\}}st\).
Full support makes the projection well-defined. Independently
of the two random boundary fields,
\[
\begin{split}
\|R_e\|_{2,\xi}^2
&=\inf_{b,c,d}E^\xi(st-bs-ct-d)^2\\
&\ge p_*\inf_{b,c,d}
  \sum_{s,t=\pm1}(st-bs-ct-d)^2
\ge4p_*=e^{-24\beta_c}.
\end{split}
\]
This uses counting-measure Walsh orthogonality only inside the
last finite sum; it does not assert that the Ising conditional
law itself is a uniform law.

The potentially problematic terms connecting different selected
blocks have been handled correctly. For a pair term that meets
block \(e\) in one endpoint and another selected block in the
other, conditional independence factors its scalar product with
\(R_e\) into \(E^\xi(R_es)\) or \(E^\xi(R_et)\) times an
expectation in the other block. It is zero. A term meeting \(e\)
and the conditioned exterior is also linear in that block and
has zero scalar product. A term not meeting \(e\) factors against
\(E^\xi R_e=0\). The only term using both endpoints of \(e\) is
its own already aggregated pair.

Consequently
\[
E^\xi(W_\alpha R_e)=\alpha_e\|R_e\|_{2,\xi}^2.
\]
Residuals of different blocks are centered and conditionally
orthogonal. Bessel's inequality applied to
\(W_\alpha-E^\xi W_\alpha\) therefore gives exactly LP15,
including all the cross-block terms of the original observable.
The largest color class carries at least \(K_r^{-1}\sum_e\alpha_e^2\);
total variance proves the first LP4 inequality. Combining it
with LP11 proves the normalized upper bound. No random-dependent
choice of color class or coefficient was used.

The ancillary NN-only constant is also consistent: orientation
and the two anchor coordinates modulo three give eighteen
induced-matching classes. The adjacent-pair bound uses
\(e^{-22\beta_c}/4\) instead of \(p_*\); the same finite Walsh
argument yields \(e^{-22\beta_c}/18\). This sharper constant
is not used in LP6.

## 4. Same-mesh attachments and the exact scaling power

The general attachment use of GG10 is valid. Its proof only
uses a lower bound on the displacement of the two sites, rather
than any requirement that one site be a reflected copy of a
source in the other cap.

For clarity, put \(L=\lfloor1/a\rfloor\). For every displacement
\(\|z\|_\infty\le L\), there are at least
\((2L+1)^3\) choices of \(u\in[-L,L]^3\cap\mathbb Z^3\) for
which both \(au\) and \(a(u+z)\) lie in the M0 platform
\([-2,2]^3\). Positivity of \(G\) therefore gives
\[
\mathfrak M
\ge b_a^2(2L+1)^3\chi(L),\qquad
\chi(L)\le C\mathfrak M a^3/b_a^2
\]
on the original sufficiently small meshes.

For any upper source vertex \(x\) and plane vertex \(i\),
\(\|x-i\|_\infty\ge\eta/a\).
Take \(m=\lfloor c_\eta/a\rfloor\), with a fixed positive
\(c_\eta\le\min(\eta/2,1/2)\). The exact MMS row adopted in
GG10 yields
\[
G(x,i)\le G(me_1)\le Cm^{-3}\chi(m)
\le C_\eta\mathfrak M a^6/b_a^2.
\]
The argument is uniform in the plane vertex, including vertices
far outside the projected source support. It never replaces the
sampled \(a\) by an unobserved mesh.

Since the normalized source coefficients are
\(u_x=b_af(ax)\), the fixed compact source count gives
\[
F_{U_a}(i)
\le |b_a|C_fa^{-3}
          C_\eta\mathfrak M a^6/b_a^2
=C_{f,\eta}\mathfrak M q_a,
\qquad q_a=a^3/|b_a|.
\]
The second source obeys the same bound; each \(T_e\) is at most
\(C\mathfrak M^2q_a^2\).
A fixed bounded physical plane patch contains \(O(a^{-2})\)
vertices, and each has at most \(d_r\) partners. Thus
\[
\left(\sum_{e\in E_a}T_e^2\right)^{1/2}
\le C_{f,g,Q,r,\eta}\mathfrak M^2q_a^2/a.
\]
All factors in LP6 are accounted for. Under the displayed
target normalization, \(q_a^2/a=c^{-2}a^{2\Delta-1}\);
this tends to zero exactly for the required \(\Delta>1/2\).
The upper endpoint restriction \(\Delta<1\) is inherited from
the target and is not needed to make this particular exponent
positive.

## 5. Actual tangential tensor identification and interpretation

Direct substitution of CS4 gives
\[
\widetilde Q_{22}(x)-\widetilde Q_{33}(x)
=Q^0_{22}(x)-Q^0_{33}(x)
=\frac{\beta_c}{2}
 [\,\sigma_{x-e_3}\sigma_{x+e_3}
    -\sigma_{x-e_2}\sigma_{x+e_2}\,].
\]
The constant and the common trace subtraction cancel.
These plane pairs have \(\ell^\infty\) range two.
The off-diagonal \(\widetilde Q_{23}=Q^0_{23}\) is exactly
the difference of the other two pairs stated in the manuscript,
at its original plaquette center. Their range is one, so the
single choice \(r=2\) covers both channels.
All endpoints lie on the plane when the anchor does.
Finite weighted combinations are covered after unordered-pair
aggregation; the original coefficient evaluation points remain
unchanged. Nonadjacent plaquette pairs are why the finite-range
extension, including the \(J_e=0\) case, is relevant.

The conditional-covariance interpretation is correctly separated.
If the actual reflection-conditional-product theorem quoted by
CC14 is adopted, then
\(E(A_{UV}\mid\mathcal B)=\operatorname{Cov}(U,V\mid\mathcal B)\),
so covariance against a plane observable has the stated
conditional meaning. This ancestor is unnecessary for the
already proved cylinder LP4--LP7.

For nonnegative sources and coefficients, CC24's nonnegative
finite-reveal sum is bounded by its full response \(B_W\).
The LP6 normalized upper bound therefore also bounds that sum.
It follows that this fixed-range, fixed-patch local quadratic
class cannot satisfy CC26 at the target exponent.
Neither an upper bound on \(\operatorname{Var}(v_{UV})\) nor a
statement about its optimal predictor follows: the tested
observable class has not been shown to exhaust that variance.
The distinction from the three-dimensional CS33 geometry is
correct and essential.

## 6. Exact dependency identities and actual reading scope

| Input | Pinned identity | New reading and use in this review |
|---|---|---|
| LP v2 | SHA256 and blob in Section 1 | Entire 212-LF frozen manuscript; all formulas and unnumbered scope statements. |
| [gaussian-gram-response.md](../work/gaussian-gram-response.md) | c76f36b4690670c1ac5b336ea7e867b38ff65cb5 | LF1--330 read; GG1--GG3 normalization, the explicit arbitrary-pair finite-current GKS argument, GG7, and the complete sampled-platform/MMS proof of GG10 are the operative inputs. Local blob matched the fixed remote identity. |
| [moment-transfer.md](../work/moment-transfer.md) | 7bb8d3ce97680dc8e090ef863e077c9bf85d811e | LF1--205 read, including the complete finite-current switching and all-label pairing proof M10--M13 and its free-state passage. LP assumes the platform form of M0 directly, so no fresh M18 transfer claim is needed. Local blob matched the fixed remote identity. |
| [cubic-stress-response.md](../work/cubic-stress-response.md) | ec795479574c975df5d4bf39faf27baa7f34d07a | Fresh LF48--152 read, including the exact original CS4 stencils, trace convention and distinction from the cap geometry. Local blob matched the fixed remote identity. |
| [peer conditional-cumulant.md](https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/conditional-cumulant.md) | 0f31bc91afb452a16bf23c863f7caef3dbb7d0ac | Entire returned body read in two untruncated pieces: CC12 cylinder sign, CC14--CC16 interpretation, CC24--CC26 normalized witness, CC41 induced matching and all scope statements. No fresh independent certification of CC's primary-source or PK/IF/LS ancestry is claimed. |

The exact same-mesh MMS inequality is adopted at the documented
GG10 scope; this review checks its application and the original
platform count, and does not claim a new proof of the classical
MMS theorem. Finite DLR, the prescribed state's symmetries,
and the zero-field positive-coupling current identities remain
the explicit model inputs. The finite-range residual argument
and all its constants were checked directly above.

No numerical scan, simulation, external conditional-law
substitution, Gaussian approximation, or positive signed-source
matrix order is used. No additional assumption is needed
beyond those explicitly retained by LP. The original full
critical non-Gaussian conformal scaling-limit problem remains open.

## 7. Narrow final-identity acceptance

On 2026-10-12 UTC, this same independent reviewer compared the final
LP file byte-for-byte with the separately retained reviewed freeze
at /workspace/scratch/b95d938bf448/batch16-freeze/plane-bond-response-bound.md.
The frozen file independently matched all Section 1 identities.
The only change is the status clause on LF3: pending review is
replaced by the accepted-review and author-readback statement,
with review and batch-scope pointers. All other text, including
every mathematical statement, hypothesis, proof and limitation,
is identical.

| Final LP property | Independently computed value |
|---|---|
| Bytes | 17,059 |
| LF count | 212 |
| Git blob | a0f2e7c08cca11b35589b43b4904a01f833418d0 |
| SHA256 | cfdf0f75ab685d43d146ba6bde695239bbee6c2bef9b20c0f343a550ba81dd6e |

The final status-only identity is accepted. The complete review
above therefore applies unchanged to this final mathematical
body. This appendix is a narrow final-diff check, not a claimed
second full review of the unchanged proof.
