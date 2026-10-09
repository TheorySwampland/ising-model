# Query-score derivation and failure record, batch 10

Unit **Ising 3.3.8**. Author: **root (Lacia)**.
Date: 2026-10-09 UTC.

This record belongs to the original QS10 branch. It is an author's
provenance and failure record, not an independent review. The root
assignment of three other branches does not make their original
results part of this proof. QS1–QS47 were frozen before the nonauthor
velocity10 review and do not assume any SV10, AR10, or CT10 theorem.

## 1. Objective and preserved original scope

The priority remains the prescribed critical free zero-field nearest-
neighbor Z^3 Ising state, fixed existential pure exponent and constant,
every real mesh, full-sequence strong S′ law, all fixed finite real
Schwartz mixed moments, a non-Gaussian witness, full scalar OS including
clustering, smooth separated kernels, and finite-image Möbius covariance
including special conformal transformations. No part of this target
was replaced by a scalar law or a sampling model.

The root fully reread the actual repository AGENTS.md and this unit's
ENTRY.md, input/problem.md, and input/README.md at batch-10 start.
Their exact identities are retained in the common intake record.
AGENTS2.md was not read.

The local branch began clean at b027db3e2fb5a3008b523cbf3376c68739997086.
The initial remote main was pinned to
1b13e762a9e22e6ad3301324844fcd07a5fa73c1, with complete recursive tree
ac9d076770beddffa8369801f953b3b5f97bbc75 (11,514 entries, not truncated).
The 169 changed non-tree paths since the preceding receipt were all
outside this unit, and repository AGENTS.md was unchanged. This is an
intake comparison, not a prediction that the remote will remain fixed.
Publication requires a fresh complete parent tree and a nonforce CAS.

All repository writes in this branch are new files under the assigned
3.3.8 unit. Peer texts were obtained read-only at exact commits and
kept in a temporary read packet. No root proof from another unit was
edited. No original repository rule or existing frozen proof was changed.

## 2. Original route, then the useful method intake

The first route considered a strong local limit and a discrete Fisher
energy for the fixed-N original sampling channel from RQ08/QZ09.
Conditional on X, the actual success count is Bin(N,(1+X/B)/2).
The hoped-for improvement over LE09 was to identify the contact
projection itself, not only its weak conditional mean in a limit.

Several initially plausible statements were kept separate:

- A local central limit for the sampled count can identify its limiting
  density, but weak convergence alone cannot identify a moving
  conditional expectation in L².
- A triangular or Hellinger discrete energy is well-defined on a pmf,
  but its continuum limit would need its own tail proof.
- Uniform cell jitter yields a piecewise constant density. Assigning it
  classical Fisher information from a zero within-cell derivative
  ignores the jumps and is invalid.
- Extra Gaussian jitter would reproduce a known smoothing experiment
  and change the finite observation channel. It was not needed once
  the binomial weighted identity was found.

The root then fully read unit 3.3.2's
dlr-score-smoothed-projection.md. Its weighted Cauchy estimate and
shifted Gaussian derivative identity already prove a strong projection
for externally Gaussian-smoothed DLR contact. That is explicit method
credit, not a new result claimed here.

This suggested computing the exact counterpart for the native binomial
kernel. The elementary binomial theorem gives

\[
 \sum_k K_{x+s}(k)K_{x+t}(k)/K_x(k)
       =[1+st/(B^2-x^2)]^N .
\]

Differentiating in both shifts gives exact weighted first and second
derivative norms. Those norms are the central new calculation of QS10.
They allow a global quadratic estimate without dividing by a small
uncontrolled mixture density.

The remaining obstacle was the real endpoint X=±B, where the binomial
parameter degenerates. It was not removed by assuming the source law
has no atom there. A smooth cutoff on |X|/B and the original sub-
Gaussian tails instead pay the missing projection by
C√χ exp(−cB²). A cutoff derivative costs only
CB^−1exp(−cB²). This is valid also for the Gaussian ℓ¹ source.

The DLR finite difference was applied to the already averaged binomial
kernel. This preserves all repeated-location effects automatically.
The normalization coefficient remains exactly
\(\bar v=\sum_xw_x^2v_x/(\kappa A)\).
The peer's stronger even-local N^−1 estimate was deliberately not
imported: the accepted own estimate
‖bar v−1‖₂≤C√(χ/L³) is enough.

## 3. What the new proof pays

The finite actual statistic

\[
 R_N(Z_N)=v_N^{-1}E[Z_N-X\mid Z_N],\qquad v_N=B^2/N,
\]

is endpoint-safe. It differs from the formal binomial parameter score
by an exactly controlled factor 1−X²/B². At native query density,
the resulting main theorem gives

\[
 \|E[T\mid Z_N]-R_N(Z_N)\|_2
 \le C\sqrt{\chi/L^3}.
\]

The complete nonasymptotic bound QS10 includes its v dependence, the
spin-flip second derivative, B^−2 correction, and exponential tails.
The finite pairing check E[R_NZ_N]=1−B^−2 while E[TZ_N]=1
shows that exact equality at finite scale would be false.

The same bound permits v→0 whenever v is bounded above and
N=o(B⁴). The example N=ceil(B²log(2+L)) uses
O(L^{5/3}log L)=o(L³) original queries and has vanishing
endogenous noise. It compares same-scale quantities only; it does
not provide an unsmoothed density or a limiting Fisher bound.

A second exact identity relates the N and N+1 success-count laws.
With the same original source and B,

\[
 R_N(z_k)=\frac2B\left[k-
       \frac{N(k+1)}{N+1}\frac{p_{N+1,k+1}}{p_{N,k}}\right].
\]

The integer success labels matter because the physical Z grids change
with N. This is intrinsic at the law level; no assertion is made about
estimating those unknown arrays from one record.

For the strong limiting identification at v→v_0>0, the Fourier
inversion proof pays a uniform local binomial limit on bounded latent
source values. The conditional characteristic function has the
integrable majorant exp(−cv_0t²) on its whole lattice Fourier
interval. Sub-Gaussian truncation then handles unbounded latent X,
including |X|>B/2, using the trivial 1/δ=O(B) endpoint bound.

The local posterior convergence alone was not enough. Conditional
Hoeffding supplies every fixed moment of R_N, uniformly at native
density, and sub-Gaussian tails of Z_N. The limiting Gaussian-
convolution score has a proved linear growth bound. These two facts
pay the global L² tails, so the limit projection is exactly the score,
and its second moment converges to Fisher information.

The same-scale formulation QS43 uses subsequential compactness only
to prove approximation to the current comparison-score function.
It does not infer that these functions have one limit. The finite
observed Fisher excess is nonnegative by the exact linear contact
pairing, and its vanishing is equivalent to a Gaussian spin limit
within the scalar positive-source Lee–Yang class. No positive excess
is proved.

## 4. Exact peer texts and adoption decisions

All three main texts below were read completely at the initial pinned
commit 1b13e762a9e22e6ad3301324844fcd07a5fa73c1.
Their full exact returned contents are in the temporary packet
/workspace/scratch/041f27e80169/peer-source/batch10-root-peer.json.
Independent byte computation agrees with every advertised Git blob.

| Peer main | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| 3.3.2 dlr-score-smoothed-projection.md | 10,374 / 290 | 1c7c47af0ad86ea2eb8da32bb4c8e3b0d18f6813daf631d54d0c2616f4cd18d3 | 6b1f10341aab768dc1a23f2adf4c945b11691f6e |
| 3.3.2 gaussian-law-flow-entropy-and-score.md | 19,668 / 420 | 34f23c1a8e2a190c2031664fe823b49af0acd100be3ec6b614793c651691a16a | 543f20d59f014c964fbc96ef9c2c4fbc8fdf90af |
| 3.3.3 sparse-trial-score-stability.md | 14,155 / 326 | 7417362c95aeffa051184fd99d3dbab05a06e6825ee842628ac17a6dc9e51f58 | 63eddbf7ec08ed1451aa5e607aafa7ba8ad37973 |

The first text supplies the explicitly credited method. The second
already connects Gaussian-smoothed contact scores to fourth defects
and a signed conditional dilation covariance; these are not renamed
as new generic facts. Its sharper local estimate and extra native
fourth-defect growth theorem are not premises of QS10.

The third text has a different planar Bernoulli mask, cubic feature
space, and a conditional limiting residual hypothesis. It is only
overlap screening and supplies no theorem to QS10. Its cited
ancestors and review were not read by root for this branch.

No universal priority or complete literature-exhaustion claim is made.
The absence of the words binomial or Jensen in a filename scan was
only a way to choose source reads, never evidence that a theorem was
new in the literature.

## 5. Own-unit proof and review scope

The original sampling construction and Lee–Yang product were already
reviewed in the prior batches. Root's current fresh reads are:

- LE09 main lines 1–260 and 330–608, covering the exact DLR/parity
  input and the entire scalar contact-projection proof and limitation.
  The unused field-valued middle section was not freshly reread for QS.
- The complete 459-LF LE09 formal review, including its translated
  covariance proof, repeated-query count, and weak-limit boundary.
- CR08 main lines 251–357 and 487–536, including all adopted
  translated Schwartz row bounds and reference comparison.
- MR07 main lines 1–205 and review lines 1–184, paying the
  positive bounded-source product, Gaussian/reference normalization
  comparison, and finite-scale floor. Thermodynamic material in those
  windows is not used by QS10.
- Prior complete QZ09/RQ08 and SC09 proofs and formal reviews are
  retained provenance for the actual sampler, product, and Gaussian
  comparison. QS30–QS40 also directly prove the local/scalar sampling
  limit needed here, so a conditional-expectation limit is not imported.

The complete source ledger retains exact own-source hashes. In
particular LE09 main is SHA256
bcf6ae7ca7dbf819e8682ddc23ccb706e3a50bb6b3e8737fdd1ba812674ae60e
and blob 28dbdff5e5ca509883d41c27b1940f7ea1fbed7e; its review is
SHA256 e846017fb5192d767a2d098ff8404df54db2ede13a397dd562d94077bca08794
and blob f40b0f052945449e274ac679d38e5a6d92dfcbb5.
The new proof uses their accepted hypotheses unchanged.

## 6. Primary external check and searches not adopted

The technical search on 2026-10-09 used:

1. “binomial kernel Fisher information Gaussian approximation conditional
   score convergence Bernstein polynomial”, restricted to arxiv.org;
2. “binomial distribution Fisher information parameter p formula
   exponential family”, restricted to academic statistics sites.

The arXiv results were not needed and no theorem was adopted from
their snippets. The elementary parameter score was checked against
Charles J. Geyer, Stat 5421 Notes: Likelihood Inference,
https://www.stat.umn.edu/geyer/5421/notes/likelihood.html ,
specifically §7.5 “Binomial Examples”, the score and expected Fisher
formula in web text line 383. The final focused read included lines
357–424; only the binomial formula and its section title are used.
The neighboring likelihood/Wilks/Wald asymptotics are not inputs.

Its I_N(p)=N/[p(1−p)] transforms under p=(1+x/B)/2 into
N/(B²−x²), agreeing with QS22. The weighted second derivative
and Fourier local limit are directly proved in the manuscript.
No external CLT, statistical regularity theorem, or high-dimensional
mixing result is substituted for those proofs.

Private exact retrieval responses are saved in
/workspace/scratch/041f27e80169/peer-source/batch10-root-primary-private.json.
The repository ledger contains metadata and scoped URLs, not copied
primary-paper bodies. Tool search references are provenance only;
the final source link is the primary academic page itself.

## 7. Author freeze and corrections before review

The object sent to velocity10 for complete nonauthor review is:

- work/query-score-batch-10.md;
- 25,648 bytes / 776 LF;
- SHA256 b0b7c50cd69d7bf980f16c97648479b83ac511d83953246e9c68311af096a0de;
- Git blob 7b7088289a94f80ac0bc176a9a268cc113105c0c.

During author proofreading, before that freeze, the prose preceding
QS19 was corrected to retain the v_x factor and identify its sum as
bar v, rather than mistaking the unweighted coefficient sum for one.
The actual displayed QS19 already had the correct bar v. A primary
section-number placeholder §7.4 was corrected to the observed §7.5.
Neither pre-review draft was published as an accepted object.

The nonauthor review is separate and will bind its final accepted
object. Any later change will preserve this original freeze and
state the exact reason.

## 8. Execution and preservation record

**New mathematical programs executed: zero. Old checker reruns: zero.**
All mathematical claims were derived analytically. Python was used
through uv run python for bytes, LF counts, SHA256, Git-blob identities,
and control-character checks. No numerical Ising experiment, fitted
exponent, or binomial simulation is evidence for the theorems.

One combined read was too large for the tool display; its missing
relevant range was reread explicitly. A later read-only shell request
failed with “exec-server transport disconnected”. No write or approval
was involved, and a subsequent read-only pwd succeeded. No reset,
cleanup, or deletion was used in recovery.

The native score proof, author records, and concurrent original files
remain in their separate new paths. Natural-batch publication and the
fresh-remote compare-and-swap belong to root's later publication stage.
This record does not claim a commit or upload before it occurs.

