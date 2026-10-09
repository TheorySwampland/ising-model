# Complete nonauthor review of source-velocity comparison, batch 10

Unit **Ising 3.3.8**. Reviewer: **root (Lacia)**.
Author of the reviewed proof: **velocity10**. Date: 2026-10-09 UTC.

**Verdict: PASS for SV1–SV40 under the stated original-state, fixed-reference,
positive Gaussian-source, and actual-scale hypotheses.** No mandatory
mathematical correction is required. The weighted root estimates, their
all-real-scale probability consequences, and bounded-ratio propagation are
complete. They do not give a non-Gaussian floor or full-sequence selection.

The reviewer did not contribute the Gaussian tail split, small-ball split,
weighted derivative proof, density bounds, or Osgood argument before the
author's original freeze. The parent's assignment and subsequent receipt
of progress summaries do not constitute independent second authorship.
This is one complete nonauthor review of SV10; it is not a second review
of RD09 or an independent vote for the reviewer's own QS10 manuscript.

## 1. Accepted object and actual reads

The accepted main object is
[source-velocity-batch-10.md](../work/source-velocity-batch-10.md):

- 26,808 bytes / 716 LF;
- SHA256 d929516892aa286ce51000cb27b948a186c1b8eb1c95b738f9e28c96619630c5;
- Git blob e4727465f17297a44c7da54300925ba40af78c83.

The entire main text, including its source and failure sections, was
read. An initially overlarge combined main/log display truncated a middle
part of the main. A direct read of main lines 510–630 restored the entire
end of §6 and §7, including SV36–SV40; the combined actual reads cover the
complete 716-LF object. No missing section is treated as read by inference.

The complete author log
[velocity-attempts-batch-10.md](velocity-attempts-batch-10.md)
was also read:

- 13,161 bytes / 233 LF;
- SHA256 876427c45de67648fce6c31c56b06a592fbf0f824ca2854ab13e6e3bff1561f8;
- Git blob 69f5444257ec92d1208a27e4c3fa8798775894fe.

The repository rule and three complete task inputs were read at the start
of batch 10. Their identities match the author's table. AGENTS2.md was
not read, and no rule or original quantifier was modified.

The following predecessor scopes were used. Previously completed own
reviews were reused as prior provenance; fresh reads were limited to
the genuinely relevant new obligations.

| Antecedent | Actual current or retained scope | Exact main/review identity |
| --- | --- | --- |
| RD09 main | Complete prior batch-09 review by this reviewer; fresh lines 451–658 covering the full positive derivative budget, all-real resolvent extension, and physical-root persistence. | Main SHA256 08d372eda41da958007fcdeda3cfee5ca3a421dd53085dd20d69fa6d9a7f3582; blob 848916f16eb5b3327a2efb78b4341c4bca61eaa9. |
| RD09 formal review | This reviewer's already completed 389-LF analytic review, retained as the source-order and collision antecedent, not recounted as another new independent check. | SHA256 5053bf0bf894caa57e5e048264e131994f3558f78069cdba91af3b39932b1b75; blob bc48f5e1c15d897be3bf3247added25709b2ebab. |
| CR08 main | Fresh lines 251–357 and 487–536: complete finite-block row comparison, real-center envelope, reference comparison, and bounded logarithmic derivative. | SHA256 489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b; blob eac5731fcb202449c40567d92f5c63c61cf6dfb1. |
| MR07 main | Fresh lines 1–205. The adopted scope is the fixed bounded positive source product, support/variance bounds, and uniform Gaussian/reference finite-scale floor, not the thermodynamic statements also visible in that range. | SHA256 b4afecbf15e2514287426080bbbbb5dced09df8aa6b3e6bd81ed701fd773f9e3; blob c7bd273ae8ea70851906ae75f338b375192505ce. |
| MR07 formal review | Fresh lines 1–184, including the accepted identity and complete fixed-source/floor check. No new complete reread of its thermodynamic half is claimed. | SHA256 b01f1166d38dbe44ce868a63d6f29fd0ff4b47b23e0935d462a54382be44aa21; blob 1ee9782ea34af1174e70216b092af9766ff27f27. |

The actual critical susceptibility premises are exactly those in the
accepted MR/CR/RD chain. The new proof does not invoke a new theorem from
a peer unit, a first-zero convexity search snippet, or an unverified
strengthening of the original two-point assumptions.

## 2. Ordered roots and the common derivative set

SV2 uses the already proved ordered, multiplicity-retaining source order,
with all sources in the same Ising state. Therefore any fixed sequence
0≤w_j≤1 defines a monotone functional F_w. For 0≤a≤b each root
increment is nonnegative, so its weighted sum is bounded by the total
sum [V(b)−V(a)]/2. Source homogeneity is exactly quadratic.
No convexity or globally differentiable labeling is needed.

The simultaneity in SV8 is a necessary part of the proof, not merely
a technical convention. At a time where every coordinate has a derivative
and the total density identity Σr'_j=V'/2 holds, the right difference
quotients are nonnegative. Their coordinates converge, and their total
sums converge to V'/2. For any fixed J, their first J coordinates
converge in sum. The remaining mass is total minus that finite sum.
Letting first the increment vanish and then J grow proves convergence
in ℓ¹. The same proof applies to the left difference quotients, written
with nonnegative numerator r_j(t)−r_j(t−h).

Pairing this ℓ¹ derivative with every bounded weight sequence is uniform
over those weights. Thus one common full-measure set works for all w,
including weights chosen after the time is specified. This is stronger
than separate almost-everywhere statements whose exceptional sets could
depend on an uncountable weight family.

Local absolute continuity follows from the same positive total budget:
increments of F_w are bounded by the smooth monotone total variance.
Multiplying by the smooth positive Γ^−2 preserves local absolute
continuity of m_w. This justifies its subsequent differential inequalities.

For the positive linear increment, the original Gaussian source has a
second scale derivative bounded by a fixed Schwartz envelope on each
small ratio window, uniformly in L and real center. Therefore

\[
 V(|g_{t+h}-g_t-hd_t|)^{1/2}\le C h^2\Gamma_L.
\]

The other factor in the root ℓ¹ comparison is at most CΓ_L.
Its resulting O(h²Γ_L²) root-vector error vanishes after dividing
by hΓ_L². This argument uses h>0 when g_t+hd_t is a source;
it does not assume positivity of that linearization for negative h.
The two-sided Taylor estimate for the coefficients itself is harmless.
The proof never differentiates χ_floor(L).

## 3. Upper allocation: the tail optimization

The elementary source inequality

\[
 d_t=2|u|^2g_t\le2R^2g_t+e_R,\qquad
 e_R=2|u|^2g_t1_{\{|u|>R\}}
\]

has two distinct uses. The bulk part is paid by exact quadratic
homogeneity of the weighted root functional, and the tail part is paid
only by the total covariance budget. Differentiation of the bulk factor
(1+2R²h)² gives 4R²m_w. The first derivative of the half-variance
increment by he_R gives exactly Cov(S_g,S_eR)/Γ², with no extra
factor of two.

The pointwise envelope

\[
 e_R\le C e^{-R^2/4}e^{-|u|^2/2}
\]

is valid uniformly in position: one quarter of the exponent pays the
large radius, another pays the polynomial |u|², and the remaining half
is a fixed Schwartz source. CR's positive covariance envelope and
Cauchy–Schwarz therefore give

\[
 b_w\le4R^2m_w+C_0e^{-R^2/4}.
\]

Choosing R²=4log(M/m_w), with fixed M>eK enlarged if needed, pays
both terms by C m_w log(M/m_w). For zero mass, R can tend to
infinity before making any division. This proves SV11 for the entire
infinite family, including small tail subsets.

The logarithm is not a proof artifact silently discarded later. The
ratio d_t/g_t grows quadratically in radius. The displayed estimates
alone do not bound b_w/m_w uniformly. The density consequence proved
below is exponential integrability, which is weaker than a bounded
density and is stated as such.

## 4. Reverse allocation: the small ball and its lattice correction

For q_ρ=g_t1_{|u|≤ρ}, d_t≥2ρ²(g_t−q_ρ). Source order consequently
compares (1+2ρ²h)g_t to g_t+hd_t+2ρ²h q_ρ. Applying the total
budget only to the final q_ρ increment gives, after differentiation,

\[
 b_w\ge4\rho^2m_w-
       2\rho^2\Gamma_L^{-2}\operatorname{Cov}(S_g,S_{q_\rho}).
\]

The covariance sum is over at most C(ρL+1)³ sites. At each such
site the translated convolution row is bounded by Cχ_floor(L).
Dividing by Γ²≈L³χ gives C(ρ³+L^−3). This is a genuine
original-model estimate and does not require radial monotonicity of G.

The lattice correction is indispensable to this proof. A sublattice-scale
ball can contain its central lattice site, where d_t=0.
Replacing C(ρL+1)³ by C(ρL)³ would not be valid.

Writing m_0=(m_w−C_0L^−3)_+ and choosing ρ³=m_0/C_2,
with C_0,C_2 fixed sufficiently large, leaves a positive multiple of
ρ²m_0. The uniform bound m_w≤K ensures ρ≤1. This gives
the exponent 1+2/3=5/3 and proves SV17.

For the total incoming mass choose w≡1. Its root mass S_1=v_t/2
is bounded below. The lattice correction is then absorbable at large
L and gives B≥B_*>0. At a fixed finite scale the strictly positive
on-site contribution to Cov(S_g,S_d) was already established in RD28.
That covariance is jointly continuous in L and center, and periodic
in the center. The remaining compact scale interval times the compact
center torus consequently has a strictly positive minimum. This pays
the stated all-real L≥2 version of SV18, not merely an eventual
almost-everywhere lower bound.

## 5. From weights to two probabilities

At a legitimate derivative time the choice
w_j=f(λ_j(t)) is made after fixing t and then frozen. It is not
the derivative of a moving spectral cutoff. The two weighted quantities
are exactly S_1Π_t(f) and BΩ_t(f). Uniform upper and lower
bounds on S_1 and B convert SV11 and SV17 to SV22.

For continuous f, weak continuity of both probability families passes
that inequality to every exceptional time. For bounded Borel f,
continuous [0,1]-valued functions approximate f in
L¹(Π_t+Ω_t) on the compact interval. Hence the all-Borel version
is justified without differentiating an indicator of a moving root set.
Coincident roots present no difficulty: their same-λ contributions are
summed by the probability measure.

For A_u={dΩ/dΠ>u}, the upper bound gives
uΠ(A_u)≤CΠ(A_u)log(e/Π(A_u)). After cancellation when the
mass is positive this yields Π(A_u)≤exp(1−u/C).
The tail integral identity

\[
 E_\Pi e^{a\varrho}
 =1+a\int_0^\infty e^{au}\Pi(\varrho>u)\,du
\]

then proves the displayed uniform exponential moment for 0<a<1/C.
At a=1/(2C), the author's safe constant 1+e is correct.

A joint critical weak limit is taken first against continuous f; the
L^−3 term tends to zero. The same approximation in the sum of the
two limiting measures then permits all Borel f. The lower bound makes
Π absolutely continuous with respect to Ω; the upper bound gives
the opposite direction. Equality of closed supports and simultaneous
vanishing of an atom at zero follow. The proof does not identify the
two measures pointwise, or assert reverse absolute continuity at finite
scale solely from an inequality with an additive lattice error.

For h=dΠ∞/dΩ∞, the lower bound implies
Π∞(A)≤CΩ∞(A)^{3/5}. Apply it to {h>u}:

\[
 u\,\Omega_\infty(h>u)
 \le C\,\Omega_\infty(h>u)^{3/5}.
\]

This gives the exponent 5/2 in the inverse-density tail. Its integral
is finite for 1≤q<5/2; the endpoint q=5/2 is not asserted.

## 6. Osgood persistence and the first-root improvement

The signed normalized derivative is

\[
                  m_w'=b_w-2k_\Gamma m_w.
\]

The new positive allocation estimate and bounded k_Γ give
−2C_ψm_w≤m_w'≤Cm_w log(M/m_w).
For positive mass, y=log(M/m_w) therefore obeys y'≥−Cy,
which gives the forward Osgood bound in SV30. The lower bound is
ordinary Gronwall. At zero mass, the forward conclusion follows by
approaching the left endpoint of any proposed positive interval:
the integrated positive-mass inequality would force a positive
initial value. Backward vanishing follows from the lower bound.
Thus the zero case does not rely on differentiating log zero.

Since y≥1, the absolute derivative obeys |y'|≤Cy. Integration
on h≤log2 yields

\[
 |\log(m_w(t+h)/m_w(t))|
 \le Ch\log(M/m_w(t)).
\]

For the first root the actual finite-source MR10 floor, after the
reference comparison and critical χ≥cL^{4/3}, gives
λ_1≥cL^−5/3. Substitution proves the stated
C(1+log L)log(M/L) bound. This is not a uniform-in-L relative
Lipschitz constant and does not by itself make increments summable.

For M≥L inside a fixed ratio window, the Osgood exponent gives
λ_1(M)≤C_bλ_1(L)^{η_b}. For M≤L, the lower forward bound
gives λ_1(M)≤C_bλ_1(L), which is also bounded by a constant
times λ_1(L)^{η_b} on the fixed bounded root range.
Both sides of the window are therefore paid.

The inequalities

\[
 12\lambda_1^2\le\delta=12\sum\lambda_j^2
       \le12S_1\lambda_1\le6v^*\lambda_1
\]

convert this to SV35. Uniform smallness of the largest root makes
the logarithmic product expansion uniform on any fixed complex disk.
Its Gaussian quadratic term is v_{M,c_n}z²/2, with that actual
variance retained. The proof gives neither constancy of that variance
within a window nor joint Gaussianity of all field probes.

## 7. Response deficit and higher root sums

The exact response test is f(λ)=uλ/(1+uλ) in [0,1].
Under Π,

\[
 \Pi(\lambda)=\frac{\sum\lambda_j^2}{S_1}
            =\frac{\delta}{6v_t}.
\]

Bounding 1+uλ between 1 and 1+uK proves SV37 with the
correct factor 6v_t. SV22 then gives SV38.
As L→∞, each direction of the equivalence in SV39 follows
from the corresponding bound and the continuity at zero of
xlog(C/x). The same argument gives equivalence of eventual
uniformly positive floors. Neither floor is constructed.

The separate MR14 fourth-defect floor is δ≥cL^−5/3, not just
the weaker square of the first-root floor. Its proof and formal review
were checked in the fresh MR scope. It absorbs CL^−3 in SV38
at large scales but still leaves a decaying lower bound.

For S_m, fixed m≥2, the chain rule is justified because λ is
locally absolutely continuous in ℓ¹, uniformly bounded, and
λ↦λ^m has bounded derivative on the relevant interval.
The weighted allocation with
w_j=(λ_j/λ_1)^{m−1}, frozen at the fixed time, gives

\[
 m\sum_j\lambda_j^{m-1}b_j
 \le C_mS_m\log(M\lambda_1^{m-1}/S_m)
 \le C_mS_m\log(M_m/S_m).
\]

The normalizer contributes exactly −2mk_ΓS_m.
The constants can be chosen to keep the final logarithm positive.
This verifies SV40. The comparison with the older specialized
fourth-production identity is an attribution boundary, not a new
lower bound supplied by SV40.

## 8. Negative examples, verification, and final boundary

At β=0 the original-source comparison mechanism can be checked
directly using independent spins and the zeros of cosh. Its largest
root scales as O(L^−3) under a volume variance normalization.
This illustrates that the source-order/tail/small-ball mechanism alone
does not force non-Gaussianity. The manuscript explicitly excludes
this different model from the prescribed critical χ premise.
It is not a counterexample to the complete Ising problem.

The positive-cone convexity searches were not promoted from snippets
to premises. The signed-space convexity counterexample belongs to
RD09 and is not silently extended to the positive cone.

**New mathematical programs: zero. Old checker reruns: zero.**
Verification consisted of analytic reconstruction, exact source reads,
and byte/LF/SHA256/Git-blob metadata inspection with uv run python.
No simulation, fitted exponent, or finite-box numerical evidence is
used as a proof. This reviewer wrote only this new review during the
SV audit and did not alter the author's frozen proof.

The accepted new result strengthens actual cross-scale control:
it compares root stock and incoming variance quantitatively and
propagates scalar Gaussian degeneration across bounded ratios.
It does not yet control the signed centered amplitude primitive,
make that primitive Cauchy, provide a positive limiting root mass
away from zero, or identify all original field tangents.
The full fixed-power, strong S′, mixed-moment, non-Gaussian, OS,
clustering, separated-kernel, and finite-image Möbius target remains
unproved and unrefuted.

