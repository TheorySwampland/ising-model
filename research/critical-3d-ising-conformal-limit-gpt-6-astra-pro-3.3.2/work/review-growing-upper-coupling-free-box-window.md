# Complete independent review and author acceptance: HF

Ising 3.3.2, research batch 107, 2026-10-12 UTC.

## Canonical binding and maintainer reception

The adopted manuscript is [growing-upper-coupling-free-box-window.md](growing-upper-coupling-free-box-window.md):
26,741 bytes / 682 LF; SHA-256
`749bc26bb553d5fa8039bbc2124cc0e7f794990b3de58702349896ec5e565a1b`;
Git blob `4b5d8b43f4bfac1e6010df8b04f6fe68e7f70ddf`.

The full independent review below binds formation v4, 26,364 bytes / 677 LF,
SHA-256 `ad75430eb0d02470f0680998bf2c7d62c4ad8b131f7c96042e37463a67369a68`,
Git blob `3caf61f1e374ea956efec9cc6ef79b2ef3e3f745`.
Canonicalization renamed the file and made exactly three textual replacements:
research-draft status became batch 107 status; the pending-review sentence
became an adoption paragraph with this link and the disclosed root role;
and the final pending-review sentence became the completed-review/open-target
statement. Reversing these three replacements gives the complete formation
bytes exactly. Every numbered formula, proof, assumption, scope table and
source citation is unchanged.

The independent reviewer `magnetic_envelope_review` did not form HF's
proof. The formation author `thermal_frontier` subsequently read and
accepted the entire final independent review. Both complete records are
preserved below verbatim. Root read the mathematical formation body,
checked the final two scope clarifications and the mechanical canonical
correspondence, and read both complete review and acceptance. Root accepts
the result at its stated source boundary. Root contributed the initial
free-boundary question and the zero-residue trace observation, and is not
counted as an independent reviewer. No upstream unit's status substitutes
for its mathematical assumptions.

The preserved review is 28,373 bytes / 590 LF, SHA-256
`37c13167e0f9d061e43b41cb0019b06f0421a98d5a77963b2e0570df34f97186`,
Git blob `991a1cd8ae6191b970351ca77471b870764fafab`.
The preserved author acceptance is 2,623 bytes / 50 LF, SHA-256
`268a34cd358a89078a7f39250cf30bcfffe93ba0280639c99bec022688db3beb`,
Git blob `a8814eec4fde3b970991e5a9747ba66144359ee4`.

**Adopted within those scopes; the original non-Gaussian conformal-limit
problem remains open.** In particular the theorem gives a finite free-box
window, retains the critical normalization, and identifies each already
convergent critical subsequence with its corresponding perturbed free-box
limit. It does not identify different critical subsequences.

## Preserved complete independent review

# Independent complete review: growing upper-coupling free-box window

Ising 3.3.2. Review date: 2026-10-12 UTC. Reviewer:
magnetic_envelope_review, independent of the formation author
thermal_frontier. This review was commissioned by root after the
formation manuscript existed. I did not supply its finite comparison,
moment argument, schedule, or zero-residue trace calculation. During
review I requested two scope clarifications, which the author incorporated
in v4: the lower correlation endpoint is the critical **free-box**
correlation; and identification of a common subsequential field limit
requires the two HF20 errors to vanish. These are recorded below and do
not change HF1--28.

## 1. Exact object reviewed and verdict

The reviewed formation manuscript is
intake/thermal_frontier/growing-heated-free-box-window.md, final v4:

- 26,364 bytes and 677 LF;
- SHA-256: ad75430eb0d02470f0680998bf2c7d62c4ad8b131f7c96042e37463a67369a68;
- Git blob: 3caf61f1e374ea956efec9cc6ef79b2ef3e3f745.

I read the complete manuscript, including the appendix, direct-source
table, fixed-ratio alternative, signed probes, entire-transform
argument, and weighted Sobolev addition. I independently recomputed
the above byte count, line count, SHA-256, and Git blob after the author
froze v4. The review is bound to that text, not to the superseded
v1--v3 identities.

**Verdict: PASS at the stated adopted-source boundary. No required
mathematical correction remains in v4.** The result gives a new
sufficient, possibly ineffective, growing window for genuine finite
free boxes with coupling \(\beta_c+\delta_N\). It transfers the
critical normalization, every fixed finite list of signed Schwartz
moments and transforms, and the complete marked native parity record.
The simultaneous choice in HF22 can have
\(\delta_NN^2\to\infty\).

This does not solve the original fixed-power non-Gaussian conformal
limit problem. In particular, neither an infinite homogeneous
supercritical limit nor critical uniqueness across scales, a Binder
floor, an anomalous fixed normalization power, or the original positive
two-current deletion loss follows. The proof adopts the critical
energy-collapse ancestry of LHC/GLH, and the reflection/sliding ancestry
identified by P331, at their declared scopes. It does not independently
recertify every ancestor in those chains.

The parameter direction in v4 is correct: \(\beta\) is inverse
temperature or coupling, and \(\beta_c+\delta\), \(\delta>0\), is on
the ordered side, with physical temperature below \(T_c\). The
historical title “local-energy-heating” is not used to reverse this
physical statement.

## 2. Direct sources actually checked

The following are source scopes of this review, not extra assertions of
priority or authority. All units were judged by the proof used.

| Source | Frozen identity | Reading and role |
| --- | --- | --- |
| [LHC](https://github.com/TheorySwampland/ising-model/blob/4af10b00ac22092d1e9f75960ca2123916ded156/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-energy-heating-continuation.md) | Commit 4af10b00ac22092d1e9f75960ca2123916ded156; blob 944588a69d7fd3440feb4003c6d76a29afe332f9 | Read the complete 331-LF manuscript. Checked the positive quadratic estimate, trace continuation, common-center signed splitting, cooling control, and fixed likelihood orders. The deeper critical energy-collapse chain remains adopted. |
| [GLH](https://github.com/TheorySwampland/ising-model/blob/80f8b2a6910cee83768b037f71f87714a4e875ee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-local-energy-heating-window.md) | Commit 80f8b2a6910cee83768b037f71f87714a4e875ee; blob 79681ed0353d552997e1e5912cebad2ff394dedb | Read the complete 407-LF manuscript. Checked its deterministic growing envelope, third-moment/first-exit argument, fixed profile constants, all-real-scale scope, signed splitting, and fixed-order rescalings. |
| [CT](https://github.com/TheorySwampland/ising-model/blob/b8d8c151e590a1c3018ea217333c9f3cdd2aa398/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-energy-full-current-transport.md) | Actual published commit b8d8c151e590a1c3018ea217333c9f3cdd2aa398; blob c252a8239deac0b5e09db56168f59de612138ab6 | Read the complete published manuscript and checked the local copy against its exact blob. Used the one-current full marked integer law, source-uniform likelihood, fixed-local mutual absolute continuity, nonlinear power-parameter remainder, and full summable-source passage. |
| [P331 localization](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md) | Commit 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa; blob 7884d5518d30a644b4882b25fff05251cf61dc5a | Read the complete fetched 370-line source, including the finite insertion proof, the reconstructed reflected screen, torus/local-event passage, and (17)--(23). Checked the extra outside-source allowance in HF7--8 directly rather than assuming it from P331's originally stated source restriction. |
| [Defect Wick increments](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md) | Commit f6a7a55ef8675b83486f9123b1b1ed530279616f; blob 8adf595f9eb316e9908855e0260afdfddfed08c1 | Read the complete proof, including the normalized clock, nonnegative pairing remainder, repeated labels, and common-exhaustion passage. HF18 uses its finite ordered all-even theorem. |
| [3.3.7 TW](https://github.com/TheorySwampland/ising-model/blob/ca654c912fd184e6dacb18fa0ef2a2eeaf971501/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/thermal-window.md) | Commit ca654c912fd184e6dacb18fa0ef2a2eeaf971501; blob cfbaa347d32697447c8daa2804abb9a1c56188cc | Read the full frozen intake text and checked that removal of the intake's single appended LF gives this source blob. Verified the finite free-box definition, TW18--20 window, normalization, and the weighted Sobolev comparison. |
| [3.3.8 HC](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/homogeneous-cooling-window-batch-13.md) | Commit 070dcdf05c3784093e896738009e50a0c6670f56; blob 8cf9282c5ad138cafa45fd72715d50a5c1ff3723 | Fetched the source and read the operative HC13--21 passage and the surrounding later scope/moment discussion. This is a comparison of the already paid homogeneous window, not an independent complete review of HC's earlier spectral derivation. |

The Defect intake also has one appended LF; removing precisely that
LF gives the stated canonical blob. The LHC, GLH, and CT local files
match their canonical blobs without this adjustment. No peer source
was altered to obtain these comparisons. No PASS heading, unit number,
or author's priority assertion substitutes for the mathematical checks
that follow.

## 3. Models, normalization, and what CT transports: HF1--5

HF1 counts every unoriented internal edge exactly once. HF2 defines
two different measures:

\[
 \mu^{\rm loc}_{R,\delta}
 \propto e^{\delta E_R^{\rm int}}\mu_c,\qquad
 \nu_{R,\delta}=\mu^{\rm f}_{D_R,\beta_c+\delta}.
\]

The local measure keeps every crossing and exterior coupling at
\(\beta_c\). The free-box measure has no crossing edges. The proof
does not identify these measures; it later compares them by exact
deletion. This is essential for the claimed finite-model result.

For each nonzero summable nonnegative source, the mark law is its
actual \(w_aw_bG(a,b)/V(w)\) law at the appropriate coupling.
The output in HF4 is the odd-edge component of **one** sourced
integer current, with both ordered marks and all internal odd edges.
The map is deterministic and identical at the two couplings.
Coincident marks still appear, even though they cancel in the current
source boundary; a marked singleton is a legal record.

CT controls more than this output: its full marked integer-current
law includes all edge counts. Applying the parity-component map is a
valid data-processing step. The converse implication is neither used
nor available here. The odd component is also distinct from the
positive support of a sourced current plus a vacuum current used in
LNR. CT's additional Bernoulli variables are not needed to define this
parity record.

The source-uniform CT estimate therefore supplies precisely the
supremum in HF4. LHC/GLH apply with fixed cube geometry and coefficient
bound to the profile of internal edges, even though the boundary
cutoff is sharp and changes with \(R\). The parameter they see is
\(\delta_RR^2\). Hence HF5 has the right scale and retains all fixed
likelihood orders needed below. Positivity of the physical couplings
is automatic for the main positive perturbation; in the signed
arguments used by the sources it follows from their small edgewise
changes. No source-dependent thermal budget is concealed in HF4.

## 4. Exact inside-record comparison and exterior source mass: HF6--9

### 4.1 The finite comparison is valid with marks outside \(D\)

For a legal inside record \(r=(a,b,C,\xi)\), the occupied internal
parity edges are exactly \(\xi\), every edge crossing \(C\) is absent,
and the remaining parity graph on \(H\setminus C\) is even. After
multiplying the conditional parity law by the actual mark law, its
probability is

\[
 Q_H(r)=
 \frac{w_aw_b t^\xi Z_{\rm ev}(H\setminus C)}
      {Z_{\rm ev}(H)V_H}.
\]

This verifies HF7 without a missing source factor or multiplicity
factor. In particular, these are **even-parity** partitions.
Replacing them with integer-current partitions would introduce cosh
factors and would not be the displayed proof.

The insertion identity used in P331 is

\[
 \frac{Z_{\rm ev}(U\cup\{v\})}{Z_{\rm ev}(U)}
 =
 \sum_{\substack{F\subset E(v,U)\\ |F|\ {\rm even}}}
 t^F\langle\sigma_{\partial_UF}\rangle_U.
\]

Every coefficient is nonnegative. Enlargement increases every old
correlation by GKS and adds nonnegative terms. Inserting the vertices
of \(C\) in the same order into \(D\setminus C\) and
\(H\setminus C\) proves the reciprocal ratio inequality in HF7--8.
Since \(V_D\le V_H\),

\[
 Q_H(r)\le\frac{V_D}{V_H}Q_D(r)\le Q_D(r).
\]

This is unchanged if \(w\) has mass outside \(D\): the coefficients
\(w_aw_b\) of every inside record are the same, whereas the extra
marks affect the full denominator and are part of the exit event.
The only necessary definition condition is \(V_D>0\), explicitly
present in v4. Thus HF's extension of P331's originally
inside-supported source hypothesis is proved, rather than assumed.

There is a single sign of the probability difference on inside
records, and \(Q_D\) assigns zero mass to exiting records. With
\(\|\cdot\|_{\rm TV}=\sup_A|P(A)-Q(A)|\), this gives exactly

\[
 \|Q_H-Q_D\|_{\rm TV}=e_H(D),\qquad
 1-e_H(D)\le V_D/V_H\le1.
\]

No factor of two is missing. Summing the stronger recordwise
inequality, rather than merely the weaker domination, is what gives
the variance capture in HF8.

### 4.2 Infinite-volume passage and the two thermal costs

The critical screen establishes finiteness of the parity component
for each fixed pair of marks. A countable summable-source mixture
preserves almost-sure finiteness. At a fixed finite perturbation,
CT's exact positive density gives mutual absolute continuity of the
locally perturbed integer-current law and the critical one, so the
local parity component is finite as well. This uses fixed-local
absolute continuity, not an unproved uniform screen in an
inhomogeneous state.

Each specified finite record is a cylinder event: it includes the
finitely many absent odd crossing edges. Its inequality passes from
a common outer free exhaustion. Summing over countably many finite
records then gives the infinite version of HF8. For a noncompact
summable source, the finite mark restriction has its exact
normalizer ratio \(V_B/V\to1\) at the fixed parameters. There is no
claim that full integer-current laws on an exhausting sequence of
different edge spaces converge in total variation.

The local exit probability differs from the critical exit probability
by at most \(\alpha_{R,\delta}\). HF8 then identifies the local-to-free
TV distance with that local exit probability. The final comparison
back to critical costs one more \(\alpha_{R,\delta}\). Thus

\[
 \|Q^{\rm f}_{R,\delta,w1_{D_R}}-Q_{c,w}\|_{\rm TV}
 \le e_{c,w}(R)+2\alpha_{R,\delta}
\]

has exactly the two claimed error payments. It is defined when the
restricted source is nonzero, as stated in v4. All fixed
nonzero Schwartz profiles satisfy that condition eventually along
the growing-box schedule.

HF6 retains its original homogeneous critical scope. Its
\(C_0N/(R-N)\) bound is uniform over nonnegative sources supported
in \(\Lambda_N\); it is not silently asserted to vanish at a fixed
box/source ratio.

## 5. Variance sandwich and full-source normalization: HF10--16

The four variances in HF10 are correctly ordered. Padding finite
graphs with isolated spins and then increasing nonnegative
couplings proves the first two comparisons. Increasing nonnegative
source coefficients proves the last one. This establishes an upper
bound using the local infinite state without incorrectly placing the
full critical variance below the warm free-box variance.

Writing \(L=d\mu^{\rm loc}/d\mu_c\) and
\(Z=M_w^2/V_c(w)\), one has \(E_cZ=1\),
\(E_cZ^2\le3\), and \(E_c(L-1)=0\). Consequently,

\[
 |E_c(L-1)Z|
 =|E_c(L-1)(Z-1)|
 \le\epsilon_{R,\delta}\sqrt{\operatorname{Var}_c Z}
 \le\sqrt2\,\epsilon_{R,\delta}.
\]

This verifies the particular \(\sqrt2\) constant in HF11. Its lower
bound is precisely HF8 applied at criticality. This spin argument
does not need CT, a marked potential lower bound near the boundary,
or a projection inequality for induced-hole loss.

HF12 fixes the original critical \(\Gamma_N\) once. A nonzero fixed
positive smooth source is positive on a fixed macroscopic cube.
Translation invariance, counting of displacements in a smaller cube,
and sliding at a fixed ratio give its lower variance comparison with
\(N^3\chi_{\lfloor N\rfloor}\). To obtain the upper comparison,
partition the lattice into cubes of side \(\lceil N\rceil\), bound
each block variance by this same quantity, and use the \(L^2\)
triangle inequality with the summable block suprema. This proves
HF13 for a fixed nonzero nonnegative Schwartz profile and every
sufficiently large real \(N\). Rounding does not alter its scale.
The constants are allowed to depend on the fixed profile.

The identical block argument applied outside \(\Lambda_{MN}\) gives
the \(L^2\) tail bound \(C_{r,q}M^{-q}\Gamma_N\).
Squaring gives HF14's \(M^{-2q}\) variance, and the covariance
cross term gives its \(M^{-q}\) relative normalizer error.
No derivative estimate is applied to a sharp cutoff.

Conditioning both original marks to lie in \(\Lambda_{MN}\) has
probability exactly \(V_c(w_N^M)/V_c(w_N)\) and leaves the truncated
source mark/current law. Thus HF15 pays the tail in the original
law, before using the compact screen. For \(L=R/N\to\infty\),
\(M=\sqrt L\) obeys \(2MN\le R\) eventually. With \(q=1\), both
terms are \(O_r(L^{-1/2})\), proving HF16. These bounds are uniform
in large \(N,L\) for the **fixed** profile. They do not give
uniform boundary localization for adversarial changing summable
sources with uncontrolled tails.

The finite field uses \(w_N1_{D_R}\), while its critical comparison
uses the full \(w_N\). Both omissions and normalizers have therefore
been paid. Using a free-box normalizer in place of \(\Gamma_N\)
inside the spin proof would be a different statement; v4 does not
make that replacement. The native mark law correctly has its own
variance normalizer.

## 6. Every fixed signed moment and the entire bound: HF17--20

A smooth nonnegative Schwartz envelope for the absolute values of a
fixed finite list of Schwartz functions exists by a smooth annular
partition and rapidly decreasing annular suprema. This argument
does not require \(|f|\) itself to be smooth.

HF18 combines two distinct operations. For source truncation,
every difference of products of nonnegative source coefficients is
nonnegative. Ordinary Wick domination therefore gives

\[
 (2m-1)!!\big[V_c(w)^m-V_c(w1_{D_R})^m\big].
\]

For deletion of exterior interactions with the retained source, the
Defect theorem gives the ordered all-even increment. Contracting
its labeled pairing sum produces

\[
 \binom{2m}{2}(2m-3)!!
 =m(2m-1)!!
\]

times the two-point variance increment and the upper variance to
power \(m-1\). Applying
\(a^m-b^m\le m(a-b)a^{m-1}\) to the source step, and adding
the two variance losses, gives exactly HF18. Repeated physical
sites remain distinct labels in these contractions. No sign
assumption on an arbitrary higher cumulant is invoked.

The interval comparison before HF19 is also correct. For lists
inside \(D_R\), the lower endpoint is the **critical free-box**
correlation; the upper endpoint is the locally perturbed full
correlation. Both the critical full correlation and the warm
free-box correlation lie between them. For lists with a site
outside \(D_R\), both truncated correlations are zero, while the
full correlations keep their ordinary nonnegative even-spin
values. The resulting absolute difference is bounded by the sum
of the upper and lower increments. The wording correction in v4
makes explicit why the unproved order
“full critical \(\le\) warm free box” is not being used.

The upper increment is controlled by the true likelihood and
ordinary Wick:

\[
 |E^{\rm loc}M_w^{2m}-E_cM_w^{2m}|
 \le \epsilon_{R,\delta}
       \sqrt{(4m-1)!!}\,V_c(w)^m.
\]

Combining this with HF18, HF8, and the common envelope verifies
both constants and the power \(H_N(r)^m\) in HF19. Odd total
degrees vanish by the actual zero-field symmetry. Absolute
summability at each fixed \(N,R\) justifies restoration of the
infinite source and all labeled sums.

For the entire transform, the upper series is bounded by

\[
 \epsilon_{R,\delta}(E_ce^{2aX_N(r)})^{1/2}
 \le \epsilon_{R,\delta}e^{a^2H_N(r)}.
\]

For the lower series, put \(x=a^2H_N(r)/2\); then

\[
 \sum_{m\ge1}
 \frac{m(2m-1)!!}{(2m)!}
       a^{2m}H_N(r)^m = x e^x.
\]

This proves exactly HF20, including its factor \(1/2\).
At each fixed scale, summable spin coefficients give bounded
random variables, hence entire transforms; absolute coefficient
bounds justify their expansions. The estimate is uniform on each
**fixed** complex compact set because \(H_N(r)\) is bounded.
It does not remove the explicit exponential cost for growing
transform amplitudes, changing probe envelopes, or growing lists
of derivatives.

## 7. Full \(\mathcal S'\) tightness and its separate identification condition

The v4 addition provides an actual compactness mechanism. For
\(m>3\), the block estimate depends only on
\(p_m(f)=\sup_u(1+|u|)^m|f(u)|\). For complex coefficients,
entrywise nonnegative correlations first give

\[
 E_\nu|Y(f)|^2\le
 E^{\rm loc}|X_N(|f|)|^2.
\]

Cauchy--Schwarz with \(E_cL^2=1+\epsilon^2\), followed by the
critical fourth-moment estimate, gives the displayed uniform
bound \(C_mp_m(f)^2\) whenever \(\epsilon\le1\).
This uses entrywise GKS and absolute coefficients; it does not
assume covariance matrices are ordered in the Loewner sense.

Let \(\varrho(u)=(1+|u|^2)^{-q}\) with \(2q>m\).
The argument applies to \(\varrho e^{ik\cdot u}\), even though
this is only polynomially decaying: the argument here requires
the summable block bound, not a Schwartz derivative bound.
Its \(p_m\) bound is uniform in \(k\). Integrating the Fourier
second moment with \((1+|k|^2)^{-s}\), \(s>3/2\), is legitimate
by Tonelli and gives a uniform second moment of
\(\|\varrho Y\|_{H^{-s}}\). The condition \(s>3/2\) also fits the
lattice atomic fields themselves.

The necessary compact map is multiplication by
\(a(u)=(1+|u|^2)^{-1}\) from \(H^{-s}\) to \(H^{-s-1}\).
For a compactly supported multiplier, Rellich gives compactness
between these Sobolev orders. Approximating \(a\) by compact
cutoffs gives this map in operator norm, because \(a\) and the
finitely many multiplier derivatives required for the Sobolev
norm tend to zero at infinity. Thus balls in the first weighted
space have compact image in the weaker weighted space. Markov's
inequality supplies tightness there.

The weaker weighted space embeds continuously into strong
\(\mathcal S'\): multiplication by the reciprocal polynomial
weight sends Schwartz bounded sets to bounded sets in
\(H^{s+1}\). This is a genuine tightness proof, not an assertion
that a bounded Hilbert-space second moment alone yields
tightness in that same Hilbert space.

There are two different quantifiers:

1. A uniform bound \(\epsilon_{R,\delta}\le1\) gives the above
   whole-field tightness, independently of boundary capture.
2. Along a family for which \(\epsilon_{R,\delta}\to0\) and the
   HF20 boundary error for each fixed probe envelope tends to
   zero, finite-probe characteristic functions identify every
   warm subsequential limit with the corresponding critical
   subsequential limit.

V4 states this extra condition explicitly. Critical tightness
follows from the same bound with \(L=1\). The combination with
HF20 identifies the warm field along every already convergent
critical subsequence. It does not identify different critical
subsequences with each other. Neither a fixed \(L=R/N\) nor the
mere bound \(\epsilon\le1\) is claimed to imply equality of field
limits.

## 8. The simultaneous schedule really pays the box strength: HF21--23

GLH gives an eventual positive function \(h(R)\to\infty\), not an
assumption that the actual energy variance or \(h\) is monotone.
The tail infimum

\[
 H(N)=\inf_{r\ge N}h(r)
\]

is therefore the right deterministic lower envelope. It is
eventually positive, tends to infinity, and is bounded by
\(h(N)=O(\log\log N)\). An effective formula or rate for \(H\)
is not claimed.

With \(u_N=\max\{1,s_N\}=o(H(N))\),

\[
 \delta_N=s_N/N^2,\quad
 L_N=(H(N)/u_N)^{1/4},\quad
 R_N=\lceil NL_N\rceil
\]

has \(L_N\to\infty\), \(R_N/N\to\infty\), and
\(\delta_N\to0\). For large \(N\), \(R_N\le2NL_N\) and
\(h(R_N)\ge H(N)\). Therefore

\[
 \frac{\delta_NR_N^2}{h(R_N)}
 \le\frac{4s_N L_N^2}{H(N)}
 \le4\sqrt{u_N/H(N)}\longrightarrow0.
\]

This checks every power in HF23 and, particularly, its use of
the **box** strength \(\delta_NR_N^2\). The proof does not
apply GLH at \(N\) and then leave an uncontrolled growing
\(R_N/N\) factor.

Both likelihood errors vanish at the resulting box scale. The
compact-source screen and the full-Schwartz tail bound vanish
because \(R_N/N\to\infty\). HF9, HF11, and HF19--20 then have
all their hypotheses at once. The schedule is defined for all
sufficiently large real \(N\), not just on an unstated selected
subsequence.

For \(s_N=\sqrt{H(N)}\), the checked powers are

\[
 \delta_NN^2=\sqrt{H(N)}\to\infty,\qquad
 R_N/N\sim H(N)^{1/8},\qquad
 \delta_NR_N^2\asymp H(N)^{3/4}=o(H(N)).
\]

In the fixed-ratio alternative, \(R=\lceil LN\rceil\) and
fixed \(s\) give a bounded local strength of order \(sL^2\).
LHC pays this for each fixed \(L\), but the compact-source
boundary bound remains of order \(1/(L-1)\). Taking \(L\) to
infinity afterwards is a separate iterated limit. V4 clearly
distinguishes it from the simultaneous HF22 schedule.

## 9. Zero-residue appendix: HF24--28

This appendix is conditional on the adopted direction-uniform
\(G_c(x)=o(|x|^{-1})\) conclusion. That is stronger information
than merely writing a residue symbol equal to zero without its
established comparison theorem.

Shell counting gives \(B(R)=o(R)\), while \(G_c(0)=1\) gives
\(B(R)\ge1\). Therefore \(b(R)=\sqrt{R/B(R)}\to\infty\) and
\(b(R)\le\sqrt R\). These two bounds are used for different
purposes: one gives a growing window and the other gives
edgewise smallness.

For an edge matrix with entries of size \(O(R^{-2})\), expanding
\(\operatorname{Tr}(G_c^{1/2}AG_c^{1/2})^2\) gives products of
two two-point functions indexed by two local edges. Applying
\(2G(u)G(v)\le G(u)^2+G(v)^2\), summing one endpoint over
\(O(R^3)\) edges, and using bounded degree yields

\[
 T_R\le CR^{-1}B(R).
\]

All displacement shifts are bounded and the chosen geometric
constant in \(B\) contains the edge supports, so no exterior
trace or boundary term is omitted. HF25 does not require
positive semidefiniteness of the raw adjacency matrix.

The positive Gaussian quadratic bound has its stated denominator
when \(s\sqrt{T_R}<1\). For \(|s|=o(b(R))\), both that
quantity and \(s^2T_R\) vanish. On a cooling path, entrywise
GKS bounds the analogous trace by its critical value; integrating
the corresponding variance bound gives the negative-argument
estimate in HF26's discussion. A signed profile is handled by
positive/negative splitting and Hölder about the same original
critical mean. Every fixed likelihood order only changes the
arguments by fixed factors. Thus HF27 pays the spin likelihood
orders actually needed by CT.

The full integer-current identity has the additional nonlinear
power-parameter correction. Its \(\ell^1\) cost and the optional
Bernoulli cost are controlled by

\[
 \sum_e d_e^2=O(s_R^2/R)
 =o(1/B(R))=o(1).
\]

The last implication uses \(B(R)\ge1\); replacing this count
cost by a parity-only statement would not suffice. Positivity
of all auxiliary couplings follows from
\(|s_R|R^{-2}=o(R^{-3/2})\). Hence use of CT outside its
originally displayed \(h(R)\) window is justified directly by
the same exact identity with the newly paid spin and count
costs.

Taking \(h_*(R)=\max\{h(R),b(R)\}\) is legitimate: split scales
according to which budget attains the maximum and apply that
budget's little-oh theorem there. Its tail infimum still
diverges; it does not require either original function to be
monotone. The schedule algebra of HF21--23 is unchanged.
Although the \(O(\log\log N)\) bound is then replaced, one still
has \(h_*(R)\le C\sqrt R\) eventually, which is enough to
retain \(\delta_N\to0\) in the same construction.

Finally, substituting \(s=R^2/\lambda_R\), with
\(\lambda_R\asymp\chi_R\), into this upper trace estimate leaves
\(R^3B(R)/\lambda_R^2\). Cauchy--Schwarz gives
\(\chi_R^2\le CR^3B(R)\), so this displayed sufficient estimate
cannot tend to zero merely from the zero-residue hypothesis.
That does not prove the true trace or true likelihood fails at
the source-variance scale; it establishes that the present
bound does not pay it. The manuscript makes the appropriate
limited claim.

## 10. Research consequence and remaining boundary

The comparison with TW is at the same actual finite model:
\(D_R=\Lambda_{R-1}\) only relabels the radius. The improvement
uses the adopted critical infinite-state local energy theorem,
then exact finite deletion and the spin sandwich. It does not
assume an unproved critical free-box energy variance collapse.

HC17--21 already supplies actual homogeneous subcritical
cooling when \(h_N\chi_{\lfloor N\rfloor}\to0\); its
positive-residue predecessor separately pays fixed
\(h_NN^2\). HF does not appropriate that result or assert
\((\beta_c-\beta)\chi_\beta\to\infty\) on all branches from a
positive-residue-only statement. Conversely, for a fixed
\(\delta>0\), sending \(R\to\infty\) first fails HF5.
The result does not bound the infinite homogeneous
supercritical covariance by its critical value.

The new proved implication is a stable transfer theorem in a
specified finite-box window, with the original critical field
normalizer and the actual native mark normalizers. It still
leaves the original problem's central gaps: a selected
non-Gaussian critical law at a fixed scaling power, uniqueness
under scaling, and the required conformal/Möbius structure.
No FK mass comparison is converted into a native parity mass
bound, and no wrong-direction conditional projection estimate
is inserted for induced-hole loss.

This was an analytic review. No numerical test can substitute
for the finite-record comparison, absolute summability, common
outer-volume passage, or simultaneous scale budget. No source,
canonical manuscript, other unit, or remote repository was
modified by this reviewer. Only this review file was written.

## Preserved complete author acceptance

# Author acceptance of the complete HF v4 review

Ising 3.3.2. Date: 2026-10-12 UTC. Formation author: `thermal_frontier`.

The author read the entire independent review by
`magnetic_envelope_review`, including its direct-source scopes, HF1--28,
the full-source and infinite-volume passages, the weighted Sobolev
tightness argument, both forms of scale limits, and the zero-residue
appendix. The author then independently recomputed both file identities.

The accepted review is
`intake/magnetic_envelope_review/review-growing-heated-free-box-window.md`:
28,373 bytes / 590 LF; SHA-256
`37c13167e0f9d061e43b41cb0019b06f0421a98d5a77963b2e0570df34f97186`;
Git blob `991a1cd8ae6191b970351ca77471b870764fafab`.

It binds precisely to the final formation v4,
`intake/thermal_frontier/growing-heated-free-box-window.md`:
26,364 bytes / 677 LF; SHA-256
`ad75430eb0d02470f0680998bf2c7d62c4ad8b131f7c96042e37463a67369a68`;
Git blob `3caf61f1e374ea956efec9cc6ef79b2ef3e3f745`.

**The author accepts the complete review and its verdict at the stated
adopted-source boundary. No objection or unresolved required correction
remains.** Its two requested scope clarifications are already in v4:
the lower correlation endpoint is the critical free-box correlation;
identification of a common subsequential field limit additionally
requires both HF20 errors to vanish for each fixed probe list and
envelope. A bounded likelihood error alone supplies only the stated
tightness budget. Neither clarification changes HF1--28.

The accepted result concerns simultaneously growing genuine free boxes
with increased coupling beta_c + delta_N, on the ordered side when
delta_N > 0. The complete transported geometric record is the marked
native parity component. It is not LNR's positive sourced-plus-vacuum
component, and the theorem does not identify an infinite homogeneous
supercritical state. Full Gaussian/Schwartz source tails and the actual
critical and native mark normalizers remain part of the accepted proof.

The critical energy-collapse, reflected screen and sliding estimates
are adopted at their explicitly credited scopes. Acceptance does not
recertify their complete upstream ancestry or inherit authority from
a PASS heading. The original fixed-power non-Gaussian conformal-limit
problem remains open.

The frozen formation manuscript was not changed while recording this
acceptance. Any later canonical renaming, adoption-status update or
final source-link adjustment must preserve the reviewed mathematical
body and record its correspondence to this v4; this acceptance is not
a blanket review of future mathematical changes.
