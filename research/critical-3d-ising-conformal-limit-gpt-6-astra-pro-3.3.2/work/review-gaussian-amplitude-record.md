# Independent review: nonlinear record constraint for the native Gaussian amplitude

Research batch 14, 2026-10-06 UTC. Reviewer: the complete-source/radial investigator of the independent 3.3.2 unit. The complete author manuscript, RE1–RE31 and all source and limitation sections, was read and reconstructed. This review preserves the exact critical free-state prescription and treats the other research units as read-only peers.

**Decision: accepted after three displayed transcription corrections.** The final manuscript proves the sublinear inverse-memory bound, the nonlinear past record, the location bounds for every maximizing earlier scale, the signed-primitive restriction, the coupled logarithmic-exponent inequality, and the stated strict tail implication. These conclusions do not establish the existence of a critical exponent or a fixed pure-power amplitude.

## 1. Reviewed version and correction history

| Object | Exact value |
| --- | --- |
| Author scratch file | `batch14-amplitude-record-envelope.md` |
| Final bytes | 16,629 |
| Final SHA256 | 6e29709de81c90e46a2546d9eeef8368a37cf0aef15eef65447f70f5f46cac53 |
| Final Git blob identity | 6985510056dc938846b1802e681ea8cc960c22ad |
| Initially reviewed bytes | 16,628 |
| Initially reviewed SHA256 | ca77c3f3ae0082e675b8836a1c5faca9362f9292ce9b08c338fd2e66def32726 |

The initial full reconstruction found the following exact display defects:

1. RE26 omitted the factor two in the numerator of the reciprocal lower-exponent term. The equivalent form of RE25 is \(2/\alpha_-+1/\alpha_+\le2\).
2. RE27 inherited that same omission after the translation \(v_\pm=3+\alpha_\pm\). Its correct first numerator is two.
3. RE29 omitted the plus sign before the fixed-head contribution \(C_LNH_N\). The proof and prose require the sum of two nonnegative terms.

The author corrected exactly these three displays. The complete corrected manuscript was then read again. Reversing exactly those replacements reproduces the original byte count and SHA256; the companion provenance record retains that check. The final verdict concerns the corrected snapshot above. The earlier missing numerator made the claimed equivalence false, even though the displayed weaker inequality was a consequence; that distinction is not erased from this review.

## 2. Native input and the exact inverse-memory formula

The covariance is the prescribed nearest-neighbor, unit-coupling, zero-field Ising covariance obtained by free-box exhaustion at its fixed critical inverse temperature. In particular \(G(0)=1\), \(G\ge0\), and all widths below are real. The quantities are

\[
H_N=\sum_xG(x)e^{-|x|^2/(4N^2)},\qquad
K_N=\sum_x\frac{G(x)e^{-|x|^2/(4N^2)}}{\sqrt{1+|x|^2}},\qquad
I_N=NK_N/H_N.
\tag{RR1}
\]

The fully reread radius-memory proof gives

\[
H_N^2(1+I_N)\ge c_0N^3,
\qquad
V_N=\pi^{3/2}N^3H_N(1+e_N),
\quad |e_N|+|\partial_{\log N}e_N|\le Ce^{-cN^2}.
\tag{RR2}
\]

The state and scale range are important. The primary source retained by that proof is Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.3(1.13), specialized to \(d=3\) and to the free state at criticality, where the sharp length is infinite. The complete denominator is retained as

\[
1\le C q(n)[\chi_{4n}+nJ_{4n}],\quad
q(n)=G(ne_1),\quad J_R=\sum_{j\le R}(j+2)q(j).
\]

MMS and the small cube give \(q(\lfloor N\rfloor)\le CH_N/N^3\); retaining the Gaussian on the larger fixed-ratio cube gives \(\chi_{4\lfloor N\rfloor}\le CH_N\). Grouping \(j=3r,3r+1,3r+2\), then using the exact infinity-shell cardinality \(24r^2+2\), gives \(J_{4\lfloor N\rfloor}\le CK_N\). The \(r=0\) block is absorbed by the \(x=0\) term. These are precisely the estimates needed for the first inequality in (RR2). No pointwise power asymptotic is inserted.

The complete retained independent memory review was also reread. Its off-axis clarification uses the positive quadratic transverse smear \(\sigma_0+\sigma_a\), a positive finite-Ising transfer matrix, and a positive spectral measure for \(G((k,0))+G((k,a))\). The elementary estimate \(k\lambda^k(1-\lambda)\le2\lambda^{\lfloor k/2\rfloor}\), followed by MMS, gives the required off-axis finite difference. This supplies the dependency without assuming that a single off-axis entry itself has a positive spectral measure. The primary theorem was not freshly re-proved or reread externally by this reviewer in batch 14; the complete retained own proof and this clarification were checked directly.

The gamma identity

\[
(1+|x|^2)^{-1/2}
=\pi^{-1/2}\int_0^\infty s^{-1/2}e^{-s}e^{-s|x|^2}\,ds
\]

and Tonelli yield the exact \(K_N\) integral. With \(u=(1+4N^2s)^{-1/2}\),

\[
s^{-1/2}|ds|=N^{-1}\frac{du}{u^2\sqrt{1-u^2}}.
\]

Hence

\[
I_N=\pi^{-1/2}\int_0^1\frac{H_{uN}}{H_N}
\frac{e^{-(u^{-2}-1)/(4N^2)}}{u^2\sqrt{1-u^2}}\,du.
\tag{RR3}
\]

The factor containing \(u^{-2}\) is essential near zero. It accounts for the additive one inside \(\sqrt{1+|x|^2}\); it is not an optional asymptotic cutoff.

The remaining native input for the main theorem is only

\[
1\le H_N,\qquad H_R\le H_N\ (R\le N),\qquad H_N\le C N^2\ (N\ge1).
\tag{RR4}
\]

Termwise nonnegativity proves the first two assertions. The retained native infrared bound and summable Gaussian shells prove the third. The all-ratio comparison is used only for the explicitly identified tail corollaries, not for the new main record inequality.

## 3. Sublinear record bound: both endpoints and the fixed head

Fix \(a>1\), \(N\ge2\), and define

\[
M_a(N)=\max_{1\le R\le N}H_R/R^a,\qquad
D=D_a(N)=N^aM_a(N)/H_N\ge1.
\]

Continuity gives an attained maximum on this compact interval. At widths \(uN\ge1\), the two independent positive bounds give

\[
H_{uN}/H_N\le\min\{1,Du^a\}.
\tag{RR5}
\]

On \(1/N\le u\le1/2\), remove only the exponential bounded by one, bound the square root below by \(\sqrt3/2\), and enlarge the positive integral to \((0,\infty)\). The crossover is \(u_*=D^{-1/a}\), and direct integration gives

\[
\int_0^\infty\min\{1,Du^a\}\frac{du}{u^2}
=\frac{D^{1/a}}{a-1}+D^{1/a}
=\frac{a}{a-1}D^{1/a}.
\tag{RR6}
\]

The condition \(a>1\) is exactly the integrability condition at the lower end of the first integral. At \(1/2\le u\le1\), the bound by one gives

\[
\int_{1/2}^1\frac{du}{u^2\sqrt{1-u^2}}=\sqrt3.
\]

This handles the singularity at one without a spurious logarithmic loss.

For \(uN<1\), set \(R=uN\) and keep the exponential. The contribution is bounded by

\[
\frac{N}{\sqrt\pi H_N}\int_0^1
\frac{H_Re^{-(R^{-2}-N^{-2})/4}}{R^2\sqrt{1-R^2/N^2}}\,dR
\le C\frac{NH_1}{H_N}.
\tag{RR7}
\]

The integrability of \(R^{-2}e^{-1/(4R^2)}\), \(H_R\le H_1\), and \(N\ge2\) justify the uniform constant. The record includes \(R=1\), so

\[
D^{1/a}\ge N(H_1/H_N)^{1/a}\ge NH_1/H_N,
\]

where the second inequality uses \(H_1/H_N\in(0,1]\). Thus all of (RR3), including the fixed head and both endpoint regions, yields

\[
\boxed{I_N\le C_aD_a(N)^{1/a}.}
\tag{RR8}
\]

This is stronger than the older linear estimate in the same attained record. The gain has a specific source: the second bound in (RR5), \(H_{uN}\le H_N\), permits the crossover split. No new probabilistic model or regular-variation assumption appears.

## 4. Nonlinear record and location of every maximizer

Since \(D\ge1\), the additive one in (RR2) is absorbed in a constant times \(D^{1/a}\). Therefore

\[
D\ge c_a\frac{N^{3a}}{H_N^{2a}},\qquad
\boxed{H_N^{2a-1}M_a(N)\ge c_aN^{2a}.}
\tag{RR9}
\]

For \(a=3/2\) and \(y_N=H_N/N^{3/2}\), this is

\[
\boxed{y_N^2\max_{1\le R\le N}y_R\ge c.}
\tag{RR10}
\]

It is a relation between actual scales, not merely a conditional assertion about an exponent limit.

For any maximizing \(R=R_a(N)\), monotonicity gives \(M_a(N)=H_R/R^a\le H_N/R^a\). Substitution into (RR9) yields

\[
R_a(N)\le C_aH_N^2/N^2.
\tag{RR11}
\]

For \(1<a<2\), the infrared bound gives \(M_a(N)\le CR_a(N)^{2-a}\), hence

\[
R_a(N)\ge c_a
\left(\frac{N^{2a}}{H_N^{2a-1}}\right)^{1/(2-a)}.
\tag{RR12}
\]

Both estimates hold for every maximizer. In particular \(R_a(N)/N\le C_ay_N^2\), which tends to zero along an assumed small-amplitude sequence. If \(H_N=N^{4/3+o(1)}\) along some sequence, the upper exponent in (RR11) is \(2/3+o(1)\). The lower exponent in (RR12) is also \(2/3+o(1)\), because

\[
\frac{2a-(2a-1)(4/3)}{2-a}=\frac23.
\]

No occurrence of such a sequence is asserted. Strict \(H_N/N^{4/3}\to\infty\) remains compatible with this logarithmic exponent.

## 5. Signed primitive and the corrected exponent relation

Put \(h_N=\partial_{\log N}\log H_N\) and \(k_N=\tfrac12\partial_{\log N}\log V_N\). The maximum identity

\[
\log D_a(N)=\max_{1\le R\le N}
\int_{\log R}^{\log N}(a-h_{e^t})\,dt
\]

is exact. The second part of (RR2) gives \(h_N=2k_N-3+O(e^{-cN^2})\), with uniformly bounded integrated error for every lower endpoint \(R\ge1\). Taking logarithms in the first inequality of (RR9), then dividing by two, proves

\[
\max_{1\le R\le N}\int_{\log R}^{\log N}
\left[\frac{a+3}{2}-k_{e^t}\right]dt
\ge a\log\frac{N^{3/2}}{H_N}-C_a.
\tag{RR13}
\]

Thus the factor \(a\) on the amplitude deficit is correct. At \(a=3/2\), write \(P(T)=\log H_{e^T}-3T/2\). Equation (RR10) becomes

\[
2P(T)+\max_{0\le S\le T}P(S)\ge-C.
\tag{RR14}
\]

Also \(P(T)=2\int_0^T(k_{e^t}-9/4)dt\), up to a fixed constant and the exponentially small endpoint error. This controls a negative excursion by an earlier positive record. It gives no Cauchy estimate for this primitive and does not identify its correct eventual center.

For the exponent conclusion, set \(\alpha_\pm=\limsup/\liminf\log H_N/\log N\). Applying (RR9) at \(a=2\) and using \(M_2\le C\) first gives \(\alpha_-\ge4/3\), while the infrared upper bound gives \(\alpha_+\le2\). Thus all reciprocals used below are legitimate.

For any fixed \(a>\alpha_+\), choose \(b\in(\alpha_+,a)\). The definition of the real-width limsup gives \(H_R\le R^b\) on a full tail. The compact earlier interval is bounded, so \(\sup_{R\ge1}H_R/R^a<\infty\). Equation (RR9) gives \(\alpha_-\ge2a/(2a-1)\). Letting \(a\downarrow\alpha_+\) yields

\[
\boxed{\frac{2\alpha_+}{2\alpha_+-1}\le\alpha_-\le\alpha_+,\qquad
\frac32\le\alpha_+\le2.}
\tag{RR15}
\]

The lower bound \(\alpha_+\ge3/2\) follows by combining the first inequality with \(\alpha_-\le\alpha_+\) and dividing by the positive \(\alpha_+\). For the reciprocal form, multiplication by the positive denominator gives

\[
\alpha_-(2\alpha_+-1)\ge2\alpha_+
\quad\Longleftrightarrow\quad
\boxed{\frac2{\alpha_-}+\frac1{\alpha_+}\le2.}
\tag{RR16}
\]

This explicitly verifies the repaired factor two. Since \(v_\pm=3+\alpha_\pm\), the variance form is \(2/(v_--3)+1/(v_+-3)\le2\). If the \(H\) logarithmic exponent exists, it belongs to \([3/2,2]\); the corresponding variance exponent belongs to \([9/2,5]\). The already known conditional restriction on the spin scaling dimension is credited as such. None of these statements supplies either exponent's existence or the convergence of the corresponding amplitude.

## 6. Fixed-head tail version and order of limits

Fix \(L\ge1\), take \(N\ge2L\), and let \(M_{a,L}(N)=\max_{L\le R\le N}H_R/R^a\). The exact \(R\)-integral for \(K_N\) on \((0,L)\) is at most a finite \(C_L\). This bound uses its exponential at zero and \(\sqrt{1-R^2/N^2}\ge\sqrt3/2\); it is uniform in \(N\ge2L\).

On the remaining widths the same minimum integral gives

\[
K_N\le C_L+C_aM_{a,L}(N)^{1/a}H_N^{1-1/a}.
\]

The \(R=N\) member of the record implies that the second term also dominates a constant times \(H_N/N\). Accordingly substitution into the native inequality gives the sum

\[
c_0N^3\le C'_a N M_{a,L}(N)^{1/a}H_N^{2-1/a}
+C_LNH_N.
\tag{RR17}
\]

The plus sign is essential. If \(H_N/N^2\to0\), then for each fixed \(L\) the head term is eventually at most \(c_0N^3/2\). Raising the resulting inequality to the power \(a\) gives

\[
H_N^{2a-1}M_{a,L}(N)\ge c_a'N^{2a}
\quad (N\ge N_1(L,a)).
\tag{RR18}
\]

The constant \(c_a'>0\) is independent of \(L\); the threshold \(N_1\) may depend on \(L\). This distinction is precisely what permits the subsequent double limit.

If \(1<a\le2\) and \(H_N=o(N^a)\), then \(H_N/N^2\to0\) and \(\varepsilon_L=\sup_{R\ge L}H_R/R^a\to0\). First hold \(L\) fixed, use \(M_{a,L}\le\varepsilon_L\) in (RR18), and let \(N\to\infty\). Only then send \(L\to\infty\). This gives

\[
\liminf_{N\to\infty}
\frac{H_N}{N^{2a/(2a-1)}}
\ge(c_a')^{1/(2a-1)}\varepsilon_L^{-1/(2a-1)}
\longrightarrow\infty.
\tag{RR19}
\]

Thus RE31 is correct. For values of \(a\) whose premise contradicts the preceding native bounds, the implication is simply vacuous; it does not assert existence of that regime.

The ancillary all-ratio assertion was checked against the complete variance-density-envelope proof. The single uniform comparison

\[
H_M/M^2\le C_AH_N/N^2\qquad(M\ge N\ge1)
\]

implies that one sequence with \(H_N/N^2\to0\) forces the whole tail to zero. A sequence with \(H_N/N^{3/2}\to0\) is such a sequence. Conversely, if the coefficient fails to converge to zero, its lower limit must be positive. No repeated fixed-ratio loss is used. At \(a=2\), this recovers the already retained strict \(4/3\) growth, with the previous attribution preserved.

## 7. Reading depth, provenance, and remaining target

The companion `batch14-radial-amplitude-review-input.json` records exact author and dependency bytes, SHA256 values, Git blob identities, and this reviewer's read scope. Complete own-file reads used for this audit were ENTRY.md, input/problem.md, the full current status, gaussian-radius-memory.md, review-gaussian-radius-memory.md, variance-density-envelope.md, and weighted-radial-moment-growth.md. The complete massive-green-covariance-boundary.md was also read to assess the stated comparison boundary and overlap. The author record-envelope manuscript was read completely both before and after correction.

All adopted repository files are at the parent checkpoint `9996b6f663059cc14f1e9d1d6adf0dee2839449c`; the own-unit files are unchanged from `838bf2522e1695c77efdb9f81b54dd37334822e6`. No fresh external primary-proof read is claimed. No mathematical checker, numerical test, simulation, or finite-graph enumeration was run. Provenance computation checks exact bytes only.

The new finite record law strengthens the allowed relation between native variance troughs and earlier peaks. The preserved massive-Green comparison still has equal logarithmic exponents \(3/2\) and unbounded amplitude extrema, so the scalar exponent restriction does not by itself remove the known amplitude obstruction. A model-specific signed cancellation or another estimate controlling the full centered primitive remains necessary. The fixed pure-power normalization, unique full-sequence non-Gaussian field, final OS properties, and Möbius covariance remain open.
