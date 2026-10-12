# A countable inverse-temperature spin coupling and a positive-probe maximal bound

Unit **Ising 3.3.8**, batch **14**. Date: 2026-10-12 UTC.
Primary formation and manuscript: **audit_geometry**. **Root / Lacia**
independently obtained the same merging-colour and Doob mechanism before
receiving the first disclosure, and coordinates its subsequent integration.
Root is therefore a contributor, not a nonauthor reviewer. This complete
author manuscript awaits its designated independent review.

The new organization of the batch-13 two-state construction is a single
coupling on any prescribed countable set of inverse temperatures. Every
coordinate has its actual infinite free Ising law. A chosen positive
probe is a martingale with respect to the entire earlier spin history.
Consequently its maximal deviation from either endpoint is bounded by
one actual variance increase, with no factor for the number of levels.
All pairwise signed-source and Hilbert-valued comparisons remain valid
on that same coupling.

The martingale and its maximal bound concern one chosen positive probe.
The coefficients do not change as the inverse temperature varies.
No physical dilation is identified with this auxiliary index. No
critical covariance endpoint, positive non-Gaussian amplitude, fixed
pure power, or complete conformal limit is proved.

## 1. Finite nested bond configurations and their colour kernels

Let G be a finite nearest-neighbour graph with free boundary and zero
field. More generally, this section allows any finite graph and
ferromagnetic coupling arrays
\[
 0\le J_e^{(0)}\le J_e^{(1)}\le\cdots\le J_e^{(m)}<\infty.
 \tag{GR1}
\]
Each unordered edge is counted once in the Gibbs exponent. Choose a
deterministic source r_x≥0, with at least one positive coefficient, and
write
\[
 R_A=\sum_{x\in A}r_x.
 \tag{GR2}
\]
The source is fixed throughout the chain.

We use the finite FK law with q=2 and p_e=1-exp(−2J_e).
Independent fair colours on its bond components give the stated Ising
law. This is TC2, including its finite spin/bond expansion. There is a
joint bond law with the correct marginal at each level and
\[
 \omega^{(0)}\subseteq\omega^{(1)}
 \subseteq\cdots\subseteq\omega^{(m)}.
 \tag{GR3}
\]
For clarity, the two-state construction also gives this finite-chain
version directly. At a common selected edge, use the same uniform random
number for every level's FK heat-bath update. Its opening probability is
p_e when the endpoints are otherwise connected and p_e/(2−p_e)
otherwise. These expressions increase with p_e and with connectivity,
so the order is preserved. A Cesàro stationary subsequence in the finite
ordered state space has the required FK marginals. Their stationary laws
are the unique finite FK laws; zero-coupling edges are simply closed.

Condition on the entire bond chain. Its component partitions become
coarser as the index increases. For a refinement π of a partition Π,
define the following kernel K_{π,Π} from colours of π to colours of Π.
For each C∈Π with R_C>0, independently choose one A∈π contained in C
with probability R_A/R_C, and give C the colour of A. All choices are
independent of the incoming colours.

Zero-mass clusters cause no ambiguity. Fix a vertex ordering. If R_C=0,
choose the π-cluster containing the first vertex of C. This convention
will be used at every level. Sources and dominated observables vanish
on such clusters, but the convention keeps the whole spin law defined.

Give the finest partition independent fair colours and successively
apply these kernels. At every level its colours are still independent
and fair, conditional on the complete bond chain: different new clusters
use disjoint collections of old fair colours and independent choices.
Forgetting the other bond levels therefore gives the exact Ising
marginal at every index, not just at the two endpoints.

### Skipping levels preserves the colour kernel

For three nested partitions π≼Π≼Λ, the kernels satisfy
\[
 K_{\pi,\Pi}K_{\Pi,\Lambda}=K_{\pi,\Lambda}.
 \tag{GR4}
\]
Indeed, for D∈Λ with R_D>0 and A∈π contained in D, the unique
intermediate C∈Π containing A contributes ancestor probability
\[
 \frac{R_C}{R_D}\frac{R_A}{R_C}=\frac{R_A}{R_D}.
 \tag{GR5}
\]
An intermediate zero-mass C is never selected by a positive-mass D.
When R_D=0, the first-vertex convention also composes: at both stages
one follows the cluster containing the first vertex of D. Selections
leading to different D's depend on disjoint intermediate clusters.
Thus their conditional joint distribution is the product required by
the direct kernel, even when the incoming colours are held fixed.

This proves a genuine projective consistency for colours conditional
on a nested bond chain. It does not assert that arbitrarily selected
stationary FK couplings for different finite temperature lists are
already mutually consistent. The compactness construction in Section 4
will choose a single countable joint law.

## 2. Earlier-colour filtration and all pairwise budgets

Let σ^(j) be the resulting spin configuration and set
\[
 M_j=\sum_xr_x\sigma_x^{(j)}.
 \tag{GR6}
\]
Let F_j contain the entire bond chain and all colours and selection
choices made through level j. Conditional on F_j, the fresh choices
in the next level give
\[
 E\!\left[R_C\,\sigma_C^{(j+1)}\mid F_j\right]
   =\sum_{\substack{A\in\pi_j\\A\subset C}}R_A\sigma_A^{(j)}.
 \tag{GR7}
\]
Summing proves
\[
 E[M_{j+1}\mid F_j]=M_j.
 \tag{GR8}
\]
It follows by the tower property that this holds across skipped levels.
The martingale also holds for the smaller filtration consisting only
of the complete earlier spin configurations. In particular, no hidden
Markov assertion about the spin configurations is needed. Future bond
information is harmless in the larger finite filtration because it
was fixed before any of the independent colour choices.

Write V_j(r)=E_{\mu_{J^{(j)}}}M_r². Spin reversal gives zero means.
For i≤j, the martingale identities imply
\[
 E[M_iM_j]=V_i(r),\qquad
 E(M_j-M_i)^2=V_j(r)-V_i(r).
 \tag{GR9}
\]
Martingale increments over disjoint intervals of indices are therefore
orthogonal in L². This orthogonality refers to the chosen envelope
observable and this constructed coupling.

The skipped-level kernel also retains the stronger source comparison
from TC. Fix i≤j, condition on the bond chain, and inside a level-j
cluster C with R_C>0 put p_A=R_A/R_C for its level-i clusters A. Let ε_A be the
incoming colours, τ_C the selected coarse colour, and ζ_A=τ_C−ε_A.
GR4 and the fair-colour property give
\[
 E(\zeta_A\zeta_B\mid\hbox{bond chain})
   =K^C_{AB}=1-p_A-p_B+\mathbf1_{\{A=B\}}.
 \tag{GR10}
\]
The matrix is a covariance matrix, hence positive semidefinite. It is
also entrywise nonnegative: diagonal entries are 2(1−p_A), and for
distinct A,B one has p_A+p_B≤1. Errors from different C's have zero
cross covariance.

For R_C=0, retain the first-vertex colour rule of Section 1 without
forming any ratio p_A. Every source dominated by r vanishes on C.
Such clusters are omitted from the covariance-matrix sums below and
their contribution to GR11 is defined to be zero.

For any real Hilbert space E and coefficients v_x∈E with
∥v_x∥≤r_x, put V_A=Σ_{x∈A}v_x. Entrywise positivity yields
\[
\begin{aligned}
 E\left[\left\|\sum_xv_x
       (\sigma_x^{(j)}-\sigma_x^{(i)})\right\|^2
       \,\middle|\,\hbox{bond chain}\right]
 &\le\sum_C\sum_{A,B\subset C}K^C_{AB}R_AR_B\\
 &=\sum_C\left(R_C^2-\sum_{A\subset C}R_A^2\right).
\end{aligned}
 \tag{GR11}
\]
Averaging gives, simultaneously on this coupling,
\[
 \boxed{\quad
 E\left\|\sum_xv_x(\sigma_x^{(j)}-\sigma_x^{(i)})\right\|^2
 \le V_j(r)-V_i(r),\qquad \|v_x\|\le r_x .
 \quad}
 \tag{GR12}
\]
The same construction works for every such array and every pair.
An additional constant in the domination is squared on the right.
For real signed w this includes the original TC10 inequality.
It does not make the corresponding signed observable a martingale.

## 3. A maximal bound without a number-of-levels factor

The finite martingale in GR8 satisfies
\[
 \boxed{\quad
 E\max_{0\le j\le m}|M_j-M_0|^2
 \le4\{V_m(r)-V_0(r)\}.
 \quad}
 \tag{GR13}
\]
This is the standard L² Doob argument applied to Z_j=M_j−M_0.
Here is its short proof to specify exactly what is used. If
Z*=max_j|Z_j| and λ>0, stop at the first crossing of λ.
Conditional Jensen for the terminal value gives
\[
 \lambda P(Z^*\ge\lambda)
 \le E[|Z_m|\mathbf1_{\{Z^*\ge\lambda\}}].
\]
Integration against 2 dλ and Cauchy–Schwarz imply
E(Z*)²≤2E[|Z_m|Z*]≤2∥Z_m∥₂∥Z*∥₂.
All variables are bounded by a deterministic multiple of Σr_x,
so this integration is legitimate. GR9 finishes the proof.

For comparison to the maximal inverse-temperature endpoint, the L²
triangle inequality gives
\[
 \left\|\max_j|M_j-M_m|\right\|_2
 \le\left\|\max_j|M_j-M_0|\right\|_2+\|M_m-M_0\|_2.
\]
\[
 \boxed{\quad E\max_j|M_j-M_m|^2
 \le9\{V_m(r)-V_0(r)\}.\quad}
 \tag{GR14}
\]
The constants 4 and 9 are not claimed optimal. Neither bound sums the
square roots of individual variance increments. The right side is
the single actual endpoint variance increase.

## 4. One countable chain of the prescribed infinite free states

Fix
\[
 0\le\beta_-\le\beta_+\le\beta_c,\qquad
 T\subset[\beta_-,\beta_+]\ \hbox{countable},\qquad
 \beta_-,\beta_+\in T,
 \tag{GR15}
\]
and a deterministic nonnegative r∈ℓ¹(Z³), not identically zero.
The comparison always orders inverse temperatures β; no physical
temperature terminology is used to reverse that order.

There is a probability measure Π on
({−1,1}^{Z³})^T with coordinate marginals exactly
\[
 \sigma^{(\beta)}\sim\mu_\beta^{\mathrm f},\qquad\beta\in T.
 \tag{GR16}
\]
Under Π, M_β=Σr_xσ_x^(β) is a martingale for
F^spin_α=σ(σ^(γ):γ∈T, γ≤α). Thus for α≤β in T,
\[
 E[M_\beta\mid F_\alpha^{\rm spin}]=M_\alpha.
 \tag{GR17}
\]
Moreover GR9 and GR12 hold for every pair in T, and
\[
 \boxed{\quad
 E\sup_{\beta\in T}|M_\beta-M_{\beta_-}|^2
 \le4\{V_{\beta_+}(r)-V_{\beta_-}(r)\},
 \quad}
 \tag{GR18}
\]
\[
 \boxed{\quad
 E\sup_{\beta\in T}|M_\beta-M_{\beta_+}|^2
 \le9\{V_{\beta_+}(r)-V_{\beta_-}(r)\}.
 \quad}
 \tag{GR19}
\]

### Construction and passage of the filtration identities

Choose increasing finite sets T_n exhausting T and containing both
endpoints, and increasing finite free boxes Λ_n exhausting Z³.
In Λ_n apply Sections 1–3 to the sorted list T_n, with
J_e^(β)=β and the restricted source r. For large n the restriction
is nonzero. Extend these finite spin arrays to the other coordinates
in T×Z³ by arbitrary deterministic spins. No claim about the marginals
of an as-yet unrepresented coordinate is made.

The countable product spin space is compact and metrizable. Along one
subsequence these joint laws converge weakly to Π. Every fixed
temperature belongs to T_n eventually, so its marginal is the defining
infinite free-box limit μ_β^f. This constructs all countably many
correct marginals on a single law without separately choosing a
coupling for each pair.

Uniform deterministic ℓ¹ tails give
\[
 \sup_\sigma\left|
 \sum_{x\notin\Lambda}r_x\sigma_x\right|
 \le\sum_{x\notin\Lambda}r_x\longrightarrow0.
 \tag{GR20}
\]
Consequently the magnetizations, their products, and every fixed
finite maximum used above are bounded continuous functions on this
product space. The same uniform tail argument works for every Hilbert
array with ∥v_x∥≤Cr_x; its norm-square functional is bounded and
continuous, whether or not the ambient Hilbert space was initially
specified as separable. The series itself lies in the separable closed
span of its countably many coefficients.

To pass GR17, fix α≤β and a bounded cylinder function H of finitely
many earlier spin coordinates with index at most α. All its indices
and α,β lie in T_n eventually. In the finite coloured chain,
E[(M_β−M_α)H]=0, including any intervening levels. GR20 passes this
identity to Π. A monotone-class argument extends it to every bounded
F^spin_α-measurable H, proving GR17 for the full countable past.
There is no need to assume that a spin-only transition is Markov.

The endpoint variances and every pairwise Hilbert inequality likewise
pass by these bounded continuous functionals. For a finite subset of T
containing both endpoints, GR13–GR14 pass to the limit with their
unchanged constants. Increase that finite subset along T_n and apply
monotone convergence to obtain GR18–GR19. The suprema are measurable
because T is countable. The proof uses neither an infinite FK cluster
construction nor a uniform bound on critical cluster size.

One Π works for every deterministic array dominated by the chosen r:
after Π is fixed, each assertion follows from the same tail argument.
No new subsequence is selected for a later array. The martingale
maximal assertion still belongs only to M_r.

This theorem allows an arbitrarily fine predetermined countable
temperature set, including a dense one. It does not assert a càdlàg
spin path indexed by all real β, an uncountable measurable supremum,
or a derivative with respect to β. Those are unnecessary here.

## 5. Original positive probes throughout a countable critical window

Retain the batch-13 original critical Gaussian normalization
\[
 \phi(u)=e^{-|u|^2},\qquad
 A_N^2=E_{\mu_c}\left(\sum_x\phi(x/N)\sigma_x\right)^2,\qquad
 \chi_{\lfloor N\rfloor}=\sum_{|x|_\infty\le\lfloor N\rfloor}G_c(x).
 \tag{GR21}
\]
For every sufficiently large real N, choose
0≤h_N≤β_c/2 and any predetermined countable
T_N⊂[β_c−h_N,β_c] containing its two endpoints. Fix a nonzero
nonnegative Schwartz function f and use the source
r_x=f(x/N)/A_N in Section 4. Its coordinate observable is
\[
 X_{N,\beta}(f)=A_N^{-1}\sum_x f(x/N)\sigma_x^{(\beta)}.
 \tag{GR22}
\]
The whole temperature list uses the same critical denominator.
The choice of joint coupling may depend on N, f, and T_N.

The already proved HC17–HC20 interface, stated as TC14, is
\[
 d_N(f):=
 \frac{V_c(f_N)-V_{\beta_c-h_N}(f_N)}{A_N^2}
 \le C_f\min\{1,\sqrt{h_N\chi_{\lfloor N\rfloor}}\},
 \qquad f_N(x)=f(x/N).
 \tag{GR23}
\]
Positivity here is the real-space positive-source variance ordering;
it is not pointwise ordering of Fourier spectral densities.
Applying GR18–GR19 gives
\[
 \boxed{\quad
 E\sup_{\beta\in T_N}
 |X_{N,\beta}(f)-X_{N,\beta_c}(f)|^2
 \le9d_N(f)
 \le C_f\min\{1,\sqrt{h_N\chi_{\lfloor N\rfloor}}\}.
 \quad}
 \tag{GR24}
\]
The bound relative to β_c−h_N has 4d_N(f). Thus when
h_Nχ_floorN→0 the entire prescribed countable list is simultaneously
close to the critical positive probe in this coupling, in mean-square
maximal error. Its root-mean-square rate is
O_f((h_Nχ_floorN)^(1/4)), with no cardinality or spacing cost.
This is a composition with the old HC endpoint estimate; no stronger
endpoint variance estimate is claimed.

For completeness, fixed higher maximal moments also tend to zero.
The same first-crossing proof with p>1 gives
\[
 E\sup_{\beta\in T_N}|X_{N,\beta}(f)|^p
 \le\left(\frac p{p-1}\right)^p
 E|X_{N,\beta_c}(f)|^p\le C_{f,p}.
 \tag{GR25}
\]
The last step uses the original positive-source subGaussian bound and
HC19's V_c(f_N)/A_N²≤C_f. First apply the inequality to finite
temperature lists, then use monotone convergence. With
D_N=sup_{β∈T_N}|X_{N,β}(f)−X_{N,βc}(f)| and
δ_N=min{1,√(h_Nχ_floorN)}, interpolation with the uniform 2p-th
maximal moment yields
\[
 E D_N^p\le
 \begin{cases}
 C_{f,p}\delta_N^{p/2},&0<p\le2,\\
 C_{f,p}\delta_N^{p/(2p-2)},&p>2.
 \end{cases}
 \tag{GR26}
\]
For p>2 the moment interpolation uses exponents
p/(2p−2) and (p−2)/(2p−2) on ED_N² and ED_N^(2p),
respectively. No dimension-growing family of different probes is
implicit in this one-probe statement.

In particular f=φ is the unchanged original Gaussian probe and has
critical variance exactly one. No H2, stress-tensor hypothesis,
normalized spectral limit, or Binder-collapse assumption enters
GR24. It compares existing original-model laws; it does not give a
limit for any one of those laws as N tends to infinity.

## 6. Why this does not give a field-valued martingale or scale closure

For a different real source w with |w_x|≤r_x, let W_A=Σ_{x∈A}w_x. At one merge,
conditional on the incoming colours ε_A, its expectation changes by
\[
 E[X_{\rm new}-X_{\rm old}\mid\hbox{past}]
 =\sum_{C}\sum_{A\subset C}
 \left(\frac{R_AW_C}{R_C}-W_A\right)\varepsilon_A.
 \tag{GR27}
\]
Positive-mass C's are shown; zero-mass clusters vanish when |w|≤r.
Only the selected envelope, or sources with the needed proportional
cluster masses, make this expression identically zero. Another
nonnegative source also need not have those proportions.

There is a precise finite nearest-neighbour obstruction to a universal
signed-source martingale upgrade. On two adjacent vertices with free
zero-field coupling J, take w=(1,−1). Direct summation gives
Eσ₁σ₂=tanh J and
\[
 \operatorname{Var}_J(\sigma_1-\sigma_2)=2(1-\tanh J).
 \tag{GR28}
\]
This variance strictly decreases as J increases. For any martingale
coupling across J_-<J_+, conditional Jensen would require the opposite
variance inequality. Hence no such signed-observable martingale
coupling exists, irrespective of the particular TC construction.
Within TC with r=(1,1), an opposite-colour pair merged to one cluster
also shows the drift directly: its difference observable changes from
2 to 0.

More generally, requiring every finite-source linear spin observable
to be a martingale would require E[σ_x^+|σ^-]=σ_x^- for every x.
Since both spins take only the extreme values ±1, this forces
σ_x^+=σ_x^- almost surely. It cannot compare two distinct spin laws.
These finite calibrations delimit the attempted universal martingale;
they are not counterexamples to the original infinite critical problem.
They also do not prove that another layer-independent maximal
inequality for signed fields is impossible.

All of the pairwise Hilbert comparisons GR12 remain available despite
this obstruction, including any fixed physical-source arrays to which
the existing TC whole-field and dilation-interval arguments apply.
No maximum over β of those Hilbert norms has been obtained here.
A naive sum of separate pair bounds would charge the number of levels.

Finally, increasing β merges clusters while keeping one deterministic
source r fixed. Physical dilation changes the source weights and the
normalizer at the same critical β. GR17 therefore supplies no relation
between the original covariances at N and λN. In a fixed-variance
normalization, declaring two different scalar laws to be an exact
martingale with equal second moments would already force equality
almost surely; it cannot be used to obtain that equality for free.

The unresolved inputs remain actual critical covariance convergence,
finite relative physical-dilation information length or another genuine
scale mechanism, a fixed pure-power exponent and amplitude, a
non-Gaussian witness, and the full kernel, OS/clustering and Möbius
requirements. The countable-chain theorem removes a number-of-levels
loss from an existing comparison, without paying any of those inputs.

## 7. Sources, independent formation and execution

The direct predecessor is this unit's
[TC manuscript](thermal-field-coupling-batch-13.md), SHA256
1386ffe0e9e19a02b5e018dc2af75d3c7ae27e9e5f8e11647481477ac8a4a72a.
This author completed TC's full independent review in batch 13.
For this manuscript TC LF1–330 were read again: its finite FK and
colour construction, positive error kernel, infinite free-state passage
and the exact HC interface. GR4, the full earlier-colour filtration,
the countable joint construction and GR18–GR19 are proved here.
The ordinary Doob maximal mechanism is explicitly derived and carries
no claim of literature-wide novelty.

The numerical cooling cost is inherited from
[HC](homogeneous-cooling-window-batch-13.md), SHA256
aeabe18965a2e31c78027d09955258f01142e27af860d53f67d7945e14ced9df,
through precisely HC17–HC20 / TC14. HC LF260–342 were read again;
this is not a fresh full review of HC or its native spectral ancestors.
Its critical-normalizer and Fourier-class boundaries are retained.

The new peer 3.3.7 AP and peer 3.3.9 CC/TA manuscripts were completely
read at the fixed batch-14 snapshot, as recorded in
[the geometry intake](../msg/read-only-audit-geometry-batch-14.md).
None is a proof premise here. In particular no H2 or Gaussian branch,
no support-contact positive-frequency conjecture, and no collective
trace response lower bound is imported into GR1–GR28. The declined
geometric upgrades and the formation sequence are preserved in
[the attempt record](../msg/geometry-attempt-batch-14.md).

Audit_geometry first disclosed the complete colour-composition,
Doob and signed-source obstruction candidate to root; root then stated
that it had independently obtained the same merging-colour/Doob idea
before the disclosure. Root subsequently accepted the proof scope and
the unoptimized critical-endpoint constant nine. No review vote is
claimed for either contributor. A nonauthor must review the complete
frozen manuscript before it is adopted as a reviewed new result.

New mathematical programs **0**. No simulation, enumeration, symbolic
calculation, formal checker or received helper was executed. Python
through uv is used only for text and static file identities. Other
units and repository rules remain read-only; no remote publication
or external message was made by this branch.
