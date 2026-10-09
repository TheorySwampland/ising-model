# Contact-response attempt and source record

Unit **Ising 3.3.8**, batch 10. Author: **contact10**.
Date: 2026-10-09 UTC. Original branch, separate from the other batch10
derivations. This log is author provenance, not an independent certificate.

## 1. Task, model and branch boundary

The parent assigned the actual DLR residual, genuine magnetic tilts,
physical source differences and local contact response as this branch's
entry point. The complete original problem remained the target: fixed
pure exponent and constant, all real meshes, strong distribution law and
all fixed Schwartz mixed moments, non-Gaussianity, the full scalar OS
package, smooth separated kernels, and finite-image Möbius covariance
including special conformal transformations.

AGENTS.md, ENTRY.md, input/problem.md and input/README.md were read
completely before the new proof. AGENTS2.md was not read. The local
starting HEAD read was b027db3e2fb5a3008b523cbf3376c68739997086, and
the initial status was clean. Only the two assigned new branch files
and a temporary source receipt were written; no old proof, review,
other unit or shared rule was edited. No staging, commit or forum
action was performed by this author.

The original complete LE09 proof and complete nonauthor review were
read before derivation. Its projection theorem identifies only a weak
conditional score limit; this branch did not assume a strong score
limit, repeat the existing white-noise theorem, or treat the local
contact equation as a closed equation for the normalizer.

## 2. Candidate formation and the useful change of direction

### Candidate A: direct strong score recovery from a binomial kernel

An early candidate was to insert the exact conditional binomial kernel
of the fixed-integer optimized sampler into the DLR identity. The
conditional law depends on the original configuration through its
magnetization \(X\). Differentiating that kernel suggests a complete-data
noise score and a weighted Cauchy--Schwarz bound. Near \(|X|=B\) its
denominators require a cutoff and original subgaussian tails.

Before any proof or manuscript result was completed, the parent
reported that the independent root branch was pursuing the fixed
integer sampler and strong local kernel limit. This branch stopped
the candidate and reported that decision. No subsequent root
binomial estimate is a premise of the contact-response manuscript.
The root's later progress message was scope information; its formula
and any unfinished conclusion were not adopted or independently
certified here.

### Candidate B: replace the local residual by its tilted mean

For \(D_x^h=\sigma_x-\tanh(\ell_x+h_x)\),
\[
 D_x^k-D_x^h=m_x^h-m_x^k
       =\delta_x\int_0^1v_x^{k+s\delta}\,ds,\quad \delta=h-k.
\]
The first formal observation was that a weak pointwise critical
magnetic field should make this increment approximately
\(\kappa\delta_x\), with \(\kappa=E_0v_0\).

A one-point identity alone would not give a new scale estimate.
In particular, a contact-normalized zero-field residual can have
approximately linear mean under a nonlinear magnetic law; this is
a score identity and does not force a Gaussian spin law. Nor can its
divergent unprojected variance be replaced by a bounded macroscopic
score without a proof. The branch therefore sought a relative
two-source estimate with a random local coefficient and a paid
uniform error.

The successful adjustment was to use the weight \(\delta_x^2\) and
normalize by its actual microscopic sum. CT9--CT10 prove that this
normalization does not deteriorate as the scale difference tends
to zero. CT14--CT18 then pay a uniform \(L^2\) local averaging
estimate in both genuine endpoint magnetic laws.

### Candidate C: relative local entropy and a heat-bath experiment

The same local coefficient appears in a conditional Bernoulli KL.
Its exact Taylor weight integrates to \(1/2\). The two parity
conditional entropy losses therefore sum to
\[
 \frac\kappa2\sum_x\delta_x^2
       +O((\epsilon_R+\rho_R)\sum_x\delta_x^2),
 \qquad \epsilon_R=\sqrt{\chi_R/R^3}.
\]
This is the proved CT22--CT24 statement, including a random
coefficient estimate, arbitrary small pair differences, signed
amplitudes and a fixed real center.

A naive iteration of that single-parity formula was rejected. After one
update, the first law is not generally an exponential magnetic tilt,
so the same conditional calculation cannot simply be reapplied with
unchanged source coefficients. A triangle inequality over steps
would also lose a factor and only yield a weaker time range.

The successful argument instead uses the square root of the genuine
likelihood ratio in \(L^2(\mu_k)\). The random-parity operator is the
average of two conditional-expectation projections, hence positive
self-adjoint. Exact conditional product affinities give
\[
 \mathcal E_k(\sqrt{d\mu_h/d\mu_k})
   =\frac\kappa8\sum_x\delta_x^2
       +O(\zeta_R\sum_x\delta_x^2),
\]
as well as the general upper bound \(\sum\delta_x^2/8\).
On a stationary path, density at the initial endpoint versus density
at the final endpoint gives the Hellinger comparison directly.
The scalar spectral inequality \(1-s^n\le n(1-s)\) then yields CT31.

The proved time is a small constant times \(\chi_R\) full-parity
updates. The kernel has one known anchor \(k\), used unchanged for
all alternatives \(h\) in that comparison. It is not an unknown-
parameter-dependent decision rule, one universal anchor-free
all-pair kernel, an individual-site update clock, or an RG
transformation.

## 3. The spectral contact comparison and its exact failure boundary

The zero-field identity
\((I-K_0)S_u=R(u)/2\) gives two exact spectral moments from the
already proved local contact covariance:
\[
 m_1=\kappa\|u\|_{\ell^2}^2/2,\qquad
 m_2=[s_D\|u\|_{\ell^2}^2+a_D\|\nabla u\|_{\ell^2(E)}^2]/4.
\]
For a unit-variance Gaussian block, both moments are of order
\(\chi_L^{-1}\), and their ratio tends to
\(s_D/(2\kappa)>0\), with a paid \(O(L^{-2})\) error.

The resulting CT37 conclusion is stronger than just concentration
at frequency zero: a fixed positive frequency band has mass
precisely of order \(\chi_L^{-1}\), while the bulk is within
\(O(\chi_L^{-1})\) frequencies in the explicit Markov bound CT38.
This forbids a single-rate description from reproducing both
contact moments. It does not establish a scaling limit of the
low-frequency spectral band.

Size-biasing the spectral measure by the heat-bath frequency gives
a uniform positive resolvent deficit. The source-order branch RD09
has a formally similar Stieltjes expression involving Lee--Yang
root velocities. The two spectral variables are different.
No equality, domination or intertwining has been established.

The attempted general identification is explicitly refuted by the
inverse-temperature-zero comparison in Section 7 of the main proof.
There the random-parity heat-bath frequency of every linear spin
source is exactly \(1/2\), so the same positive deficit persists,
while the normalized independent spin sum has the locally uniform
Gaussian Laplace-transform limit. This is a mechanism counterexample
at another temperature, not a critical-Ising counterexample.

The local errors are logarithmically integrable. That fact does not
supply a Cauchy estimate for the global centered dilation primitive:
the leading local metric is \(\ell^2\), whereas the physical source
metric is the critical covariance form, with ratio
\(\chi_R^{-1}\). The unknown susceptibility and scale-law dynamics
are still present.

## 4. Actual own-source reading and object identity

All local objects below were read at the unchanged batch09 receipt
HEAD. The source range is the actual adopted range, not a claim that
every ancestor in the corresponding review was reread.

| Source | Actual reading | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- | --- |
| work/local-equation-batch-09.md | Complete | 26039 / 608 | bcf6ae7ca7dbf819e8682ddc23ccb706e3a50bb6b3e8737fdd1ba812674ae60e | 28dbdff5e5ca509883d41c27b1940f7ea1fbed7e |
| msg/review-local-equation-batch-09.md | Complete | 23340 / 459 | e846017fb5192d767a2d098ff8404df54db2ede13a397dd562d94077bca08794 | f40b0f052945449e274ac679d38e5a6d92dfcbb5 |
| work/capacity-record-batch-08.md | Lines 1--85 and 251--357 | 29349 / 688, full-object identity | 489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b | eac5731fcb202449c40567d92f5c63c61cf6dfb1 |
| msg/review-capacity-record-batch-08.md | Complete | 16298 / 289 | f9df99dc6a8dde20e6e03d1214dbd6ec2167a231178d5db16be709157ba52a7f | 7848229f62b5ce264f88ea64b69c49f6167654e7 |
| work/scale-cancellation-batch-09.md | Lines 23--124, 172--516 and 690--779 | 32063 / 779, full-object identity | b9ca1e0040951c7b0dec28106e35e8202e68146aee1b44847af4b0d2ea0e9e95 | b7be6bd844a9a62c1a6cce0ce7c28924347e3f2a |
| msg/review-scale-cancellation-batch-09.md | Complete | 27547 / 558 | 1891d42f679c15eb66cb0a646fdef5522440d3311cfacc3a15dd85a18e7f78b5 | e21e6e6ba0987865bb6853e2dc95f31100c72895 |
| work/root-dilation-batch-09.md | Section 5, lines 434--625, for comparison only | 30180 / 785, full-object identity | 08d372eda41da958007fcdeda3cfee5ca3a421dd53085dd20d69fa6d9a7f3582 | 848916f16eb5b3327a2efb78b4341c4bca61eaa9 |

The first combined LE tool display was truncated. Its affected main
tail was reread separately, and the entire LE review was then read
again in an untruncated result. Completeness above refers to those
completed reads. The final SC alias and normalizer passage
172--265 was read before freeze to cover the actual ratio derivative
used by CT-A.

The original 3.3.2 coercivity in CT32 is an explicitly attributed
antecedent of the complete LE09 main and its complete source-aware
review. This batch neither reproduces its priority claim nor
reruns its old white-noise checker. No additional peer theorem
is adopted through the heat-bath construction.

## 5. Fresh primary source and exact use

Primary: Ding, Song and Sun, “A New Correlation Inequality for Ising
models with external fields,”
https://arxiv.org/html/2107.09243v3.

Actual fresh reading: finite graph and field convention (1.1),
Theorem 1.1, Corollary 1.3, the boundary-field interpretation,
Remark 1.4, and both complete Section 3 deductions of Corollary 1.3.
The adopted theorem permits arbitrary real field signs; the
unproved signed-ray monotonicity and the high-temperature mixing
conclusions are not used. The finite-box, free-state and summable
source passage is given explicitly in the adopted CR08/SC09 scope.

Tool references: turn230view0, turn231view0 and turn231view1.
The initial primary open's long display elided part of the statement;
the targeted follow-up covered HTML 48--81 and 263--286 completely.
No complete fresh reading of the two-parameter induction is claimed.
No primary paper text has been copied into public repository artifacts;
only its bibliographic link, theorem-use description and receipt
metadata are retained.

## 6. Current-tree overlap screen and non-adopted prefix

Parent supplied the full recursive tree at
1b13e762a9e22e6ad3301324844fcd07a5fa73c1:
tree ac9d076770beddffa8369801f953b3b5f97bbc75,
11514 entries, not truncated. The private receipt is
/workspace/scratch/041f27e80169/peer-source/batch10-intake.json.
The parent filename screen found no heat-bath/heatbath/Glauber title.
A sparse-worktree filename search also found none, but is not a
full-repository content search. Neither search proves novelty.

Two current remote prefixes were read specifically because their
names suggested possible overlap. Both concern four-replica parity
and thermal edge changes, with source lifts different from the
single-copy bipartite heat bath used here. They were not adopted.

| Path below research/critical-3d-ising-conformal-limit-defect/work/ | Full remote blob | Requested scope | Returned prefix bytes / LF | Prefix SHA256 | Prefix Git blob |
| --- | --- | --- | --- | --- | --- |
| parity-source-information-transfer.md | aa3203598d1bae3999cd694da1b31505a428bde9 | Lines 1--90 | 5297 / 89 | fdd54370e1c22af61b4a2e308eb058c8e6f0a1c1f4f877468904b3782ef73763 | d1268898da14842056f17c47d4437ddc8fc5768c |
| parity-local-score.md | a168708089fc4608bc7168e9cf3bc5ed582c43ca | Lines 1--90 | 4816 / 89 | 6894926688bd8e7328bbab02b8965df7eac17440c3bcbe17e1355e989dea4c4f | cb28057b3127ea9363c52550ca01ccf358e2de56 |

The full remote files are 21126 and 38390 bytes respectively, as
reported by the complete tree; the prefix objects above are not those
full files. Returned text has no final LF at the requested endpoint.
The complete prefix responses and primary scope metadata are retained
privately in
/workspace/scratch/041f27e80169/peer-source/contact10-source-intake.json
(12932 bytes, SHA256
cedb828c9312898b613c7f5def635137ac9fa608683fed1fa190ad0a2afafb7b).

A preliminary metadata-navigation command on the previous LE source
packet accidentally expanded nested source content and was truncated.
It was not treated as a complete source read; a corrected navigation
command printed only source URLs, identities and byte counts.
The displayed old conditional-information prefix was visibly about
four replicas. No proof from that truncated display was adopted.

## 7. Author freeze and verification

The accepted author object offered for nonauthor review is
work/contact-response-batch-10.md:

- 26077 bytes / 674 LF;
- SHA256 79de83891cb7e3e89d939467d899623fc86241eefe015607bb09c1cabcc4b597;
- Git blob 19e634c9db1cc14a62514bba863ce7bfb0e9d089.

The first attempted add-file patch was rejected for a missing add-line
prefix and made no edit. The successful draft had 25727 bytes / 669 LF,
SHA256 c42c583e9b0d3064fc0131c5d5d044ed5fc9215394eafac401b554deae0403c2,
blob fc8429f3a6db2d9da19e46daaf6649176a8d9384.
Before freeze, the countable-parity entropy passage was clarified to
truncate the source difference with a fixed anchor, thereby avoiding an
unexamined decreasing-filtration tail; the actual SC reading scope
was updated after its remaining normalizer passage was read.
These are the displayed final main object.

No mathematical program, simulation, symbolic calculation or old
checker was run. Python was used through uv only for source navigation
and byte/LF/SHA256/Git-blob metadata. The main's control-character scan
found none. All mathematical verification was analytic author checking.

The parent has arranged a complete nonauthor review by amplitude10,
after this freeze. This author will separately review amplitude10's
original manuscript once it freezes. Neither a reciprocal review nor
parent integration is an extra independent vote for the author's own
proof. No review verdict is presumed by this log.

## 8. Nonauthor scope clarification before final acceptance

After reading the complete frozen main and log, reviewer amplitude10
requested one wording correction. The initial opening's phrase
"conditional one-sweep entropy dissipation" could be read as the
entropy loss of consecutive even and odd updates. CT23 actually sums
two conditional losses, each evaluated at the same initial law
\(\mu_h\). No equality with consecutive-update loss was proved.

The opening now states the initial-law sum explicitly, and two sentences
after CT23 retain the distinction. Candidate C above now refers to
rejected iteration of the single-parity formula. No formula, estimate,
kernel, coefficient or conclusion of CT1--CT40 changed. The main
increased by 190 bytes and 3 LF.

The revised main offered for the final nonauthor gate is:

- 26267 bytes / 677 LF;
- SHA256 b010c63375c4c74828bc2606cf96789927e050fcdfbd731b7dcffe5332fb1626;
- Git blob 67a352fb725d29425c2ae2b9e0b1159e35d4d373.

The preceding Section 7 identity remains the actual initial freeze,
not a claim about the revised object. At this log update the formal
nonauthor verdict is still pending. The reviewer's original AR10
manuscript was not changed by this author.

