# Bounded intake of peer Ising 3.3.6 Batch 11 and comparison with NCS

Unit receiving the intake: Ising 3.3.3. Reader: foundation_audit. Date: 2026-10-09 UTC. This is source/frontier intake, not a new mathematical review or an historical priority claim. **Zero new independent-review votes are supplied.** Existing SFN, RA, NCS and all peer objects remain unchanged.

The fixed repository commit is `b288d9ac9b6a61c3b1a81bb3cf1efa5c3594380d`. The Git commit API independently confirmed its actual tree `7b92cb48ab5a975879ba951614ed45e7849382c4`. This is the MG publication snapshot preserving the peer content, not an assertion that Batch 11 was first introduced by that commit. All seven requested peer objects were fetched at that ref, their complete returned contents were read, and each local copy was verified against the returned Git blob. No current-main substitution or remote write was made.

## 1. Exact read boundary and review identity

The peer prefix is `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/`. Complete read ranges are recorded below; the source ledger and freeze retain all byte identities.

| Object | Complete LF range | Git blob |
|---|---:|---|
| work/batch11-spatial-global-observers.md (GO) | 1–386 | `7bb4501c27e558f635fb9bba41cf1cb03a17b10a` |
| work/batch11-spatial-growth-criterion.md (HG) | 1–265 | `a227e3b6a25ad4f4771415cb9b54ee829b42b8d6` |
| work/batch11-positive-linear-optimization.md (VO) | 1–293 | `4c0e23e42904fc76ae544f16e34d6f2901fab9be` |
| msg/batch11-spatial-global-review.md | 1–120 | `75be3ac539b4e2047b9ea19379cabdac99947fe4` |
| msg/batch11-spatial-growth-review.md | 1–114 | `291430e509399cca85b447706536d3e3e028af29` |
| msg/batch11-positive-linear-optimization-review.md | 1–232 | `8b0e6ac9c6302cef3fbdd10dec0096ecfe4e45d6` |
| output/batch-11.md | 1–372 | `bdc0da26a20812996cfaab5476b8a0575c2088ab` |

The three complete reviews all state PASS, no mathematical revision. All three name the same **thermal contributor** as their nonparticipant reviewer. They are three reviewed objects, not three distinct independent reviewers of one result. The proof hashes in those reviews match the actual canonical mathematical bytes. Development-freeze headers saying pending are not a conflicting verdict: the batch report explicitly retains the proof headers and records acceptance separately. The auxiliary spatial scope check mentioned in the VO review is not an additional review vote.

NCS's complete 185-LF frozen main was separately read to compare statement, quantity, kernel and limit scope. Its author-freeze identity was checked, and exact copies of that main and its freeze are included under `comparison/`. This is **not** an NCS proof review or adoption of any combined posterior theorem. The primary spectral paper and GO/HG/VO's older direct dependencies were not newly reopened in this intake. Their stated provenance and the complete review's claimed checks are distinguished from work performed here. The other four Batch 11 mathematical manuscripts and their reviews were not read in this task: MC, LF, FM and RU are known here only through the fully read batch output and the inherited interfaces expressly used by VO. No direct intake/review of those four bodies is claimed.

## 2. GO: global geometry within the diagonal class

GO retains the actual critical cubic nearest-neighbour zero-field free state and the full Gaussian source at every real R≥1. Write V=C_R, F_i=E(X_R σ_i), s_i=F_i²/V, λ=Σw_RG and B(r)=Σ_|x|≤r G(x)². For each finite observation set of arbitrary location and cardinality,

\[
M=D_u(G^2)_ID_u\preceq I,\qquad A=\sum_i u_i^2s_i^2,
\qquad r_2=\operatorname{Tr}(M^2).
\]

The complete optimization GO4 is

\[
\sup_{I,u:\,M\preceq I,\,r_2\le\tau} A
\asymp\min\!\left\{\frac{\lambda^2}{R^3B(2R)},
\frac{\sqrt\tau\lambda^2}{R^{9/2}}\right\},\qquad \tau\ge0.
\]

At zero budget both sides vanish. Uniform weights on the original radius-R ball, scaled by one scalar, attain the order. In particular geometry and cardinality cannot improve the unbudgeted order λ²/[R³B(2R)], nor evade the bounded-trace consequence A≤C√(r₂/R). The constants are uniform in the finite set, its size/location, R and τ. This is a supremum over finite experiments, not an asserted countably infinite observation experiment.

The derivation was read rather than inferred from the title. GO9–15 reconstruct a Gaussian sliding-scale comparison λ_L≤C(L/r)²λ_r from explicitly credited subcritical spectral inequalities, keeping the Fourier L³/r³ factors and then passing to the critical free state. GO16–19 use the inward MMS comparison to obtain F_R(i)≤Cλ_R R/(R+|i|) and Σs_i^p≍λ_R^p/R^(3p−3) for p>3/2. GO20 follows from the local Gram implication cD_(u²)c≤c on translated padded balls; it bounds each R-block's total strength by CR³/B(2R). Summing the s² tail gives GO21. The trace diagonal and the full-space fourth-power sum give GO22. The matching construction retains the finite whole-lattice fourth-correlation sum ΣG⁴. These are spatial and matrix estimates, not an all-degree posterior numerator calculation.

## 3. HG: an equivalence, not paid critical lower growth

For χ(R)=Σ_|x|≤R G(x), χ_n=χ(2^n), h_n=χ_n²/2^(3n), the proof establishes

\[
B(2^n)\asymp\sum_{j=0}^n h_j.
\]

The first direction is a shell convolution with a summable geometric kernel; the other uses the same correctly oriented inward MMS estimate. The resulting four-way equivalence relates: uniform positivity of GO's unbudgeted optimum; B(R)≤Kχ(R)²/R³; a bound χ(R)/χ(r)≥c_g(R/r)^(3/2+ε) for **every** 1≤r≤R with fixed ε>0; and one fixed-dilation lower gain at every scale. Eventual-scale variants are proved by finite-prefix absorption. Conditional on this equivalent condition, the bubble has positive-power relative lower growth as well.

No member of that equivalent family is proved true for the actual critical state. An absolute susceptibility lower envelope, exponent existence, or selected good scales is not substituted for the all-pairs relative bound. Consequently this theorem identifies a precise still-open requirement for the diagonal/positive-linear lower-signal route. It supplies no new H/SQ lower-growth premise for NCS.

## 4. VO: exact positive linear optimization and bounded bit scope

For every finite entrywise nonnegative positive-definite matrix c and s≥0,

\[
\sup_{u\ge0:\,D_ucD_u\preceq I}\sum_i u_i^2s_i^2
=\max_{a\ge0:\,a^Tca\le1}(a^Ts)^2
=\min_{z\ge s}z^Tc^{-1}z=: \mathcal O(c,s).
\]

VO3–8 handle support explicitly: with ℓ=a_*^Ts, z_*=ℓca_*≥s and equality on the positive support, choose u_i²=a_i/(ca)_i there and zero elsewhere. A positive-vector weighted square estimate gives matrix feasibility; the converse uses the original aligned vector D_u²s/√A. The obstacle charge is nonnegative. The unconstrained value s^Tc^-1s equals the obstacle value only when c^-1s≥0; that sign is not assumed on critical cyclic graphs.

For the actual allocation q=στ, c_ij=G_ij² and s_i=E(dq_i)=F_i²/V. Finite-energy full support makes every finite c strictly positive definite, with no uniform spectral gap or infinite inverse asserted. The first-root source bound and original allocation tail/association mechanism give, for every nonnegative variance-normalized linear T=a^Tq,

\[
\theta(1-3\theta^2)E(dT)\le E[d\tanh(\theta T)]
\le\theta E(dT),\qquad 0\le\theta<1/\sqrt3.
\]

The explicitly reconstructed third-source moment bound is E(dT³)≤9(a^Tca)E(dT). At θ=1/3 the optimized bounded signal squared lies between \(4\mathcal O/81\) and \(\mathcal O/9\). GO5 therefore extends the **unbudgeted** global optimized order to all finite nonnegative normalized linear probes and these logistic bits. The optimizer map does not have a proved preservation of GO's additional r₂ constraint. Signed coefficients, arbitrary nonlinear odd functions, complete multichannel posterior regressions and countably infinite observation experiments are not covered by this extension.

The exact logistic-bit covariance is b²−δ. The still-open critical comparison δ≥c₀\mathcal O is separate; δ≥\mathcal O/9 would be sufficient for its sign at one-third strength. VO adopts the separately reviewed forest positive-charge/deficit theorem as an interface, not as a claim that cycles or the critical lattice are forests.

## 5. Precise comparison with the frozen NCS object

The NCS main read here is SHA256 `ca8ddd605454a565ff883176b49c4357541924ada983478bc26912279ed34eb4`, Git blob `ee6d5812a75ac0996553cd04578f272aa238256e`, from its author freeze. The comparison does not pre-empt its ongoing complete nonauthor review.

| Interface | GO/HG/VO in the seven read peer objects | NCS1–16 in the frozen main |
|---|---|---|
| Target quantity | First odd source signal A or its optimized positive linear/logistic realization | Entire square-coefficient numerator N_h(e)=Σ_S e_S[E(hq_S)]², h=d or m−1 |
| Operator | M=D_u(G²)D_u | T=D_(√t)G D_(√t), t_i=atanh e_i |
| Source factor | A=Σu_i²F_i⁴/V² | a=Σt_iF_i²/V |
| Nonlinear summation | A bounded logistic function of a single nonnegative linear statistic; third-source coefficient pays its tail approximation | All subset degrees, copied labels and repetitions retained; coefficient caps contract squared coefficients and DL supplies the Gaussian determinant |
| Trace role | r₂=Tr(M²); exact optimum at each trace budget within the diagonal class | H=Tr(T²); retained exponential exp[H/(2(1−r²))], r=\|T\|<1; H need not be small |
| Critical limit scope | All real R, every finite set; uniform source-relative spatial estimates; the lower-growth equivalence remains conditional | Original SQ and physical whole-plane reliabilities; countable observer exhaustion after uniform finite-observer bounds; S₂²=o(log R), including the retained NDT schedule |
| Full posterior | Not a general posterior bound | Standalone numerator theorem; denominator/full-output adoption is assigned to a separate theorem and its exact combination |

Both use the same original pair-Ising source and the inherited DL first-root/nonnegative coefficient machinery. That common ancestor remains credited to the peer source; it is not new to NCS. VO's third-source expansion is not a sum of NCS's full squared-coefficient series. Neither GO's global title nor VO's exact optimization identifies a complete posterior norm. Conversely NCS's all-degree upper bound is not an optimization of GO's positive linear signal and does not prove HG's lower-growth premise or the critical lower-deficit bridge.

Even if one chooses u_i²=t_i for comparison, the matrices remain different: GO uses the overlap covariance G², NCS uses G, and their source factors differ by s_i versus s_i². Their squared traces are consequently different sums. GO's trace obstruction cannot be substituted for NCS's H in its exponential, nor does NCS establish an unbudgeted positive-signal lower bound. There is therefore no same-conclusion replacement of NCS1–16 in the seven peer objects actually read. This is a bounded statement about this read set, not an all-repository novelty claim. The output's summaries of the four other new proofs do not enlarge this absence conclusion.

## 6. Adoptable frontier and remaining research

GO's source-relative spatial tail and moment sums are useful all-real-scale inputs with their stated external spectral provenance. VO closes the search for a better positive linear direction at the coefficient level: changing that direction or its finite geometry cannot improve the unbudgeted spatial order. HG says exactly which uniform spatial lower growth would be needed to keep that order positive. None pays the full source-response/deficit comparison or SFN's remaining low-source-correlation and extreme-odds entropy sectors in the original stopped NS history. Those tasks retain their source normalizers, channels and filtrations.

No mathematical program, numerical scan, symbolic test or certificate replay was performed. Programs only fetched/copied source bytes, verified identities and prepared this bounded intake. No peer or existing frozen object was edited. The original non-Gaussian conformal-limit target remains unresolved.
