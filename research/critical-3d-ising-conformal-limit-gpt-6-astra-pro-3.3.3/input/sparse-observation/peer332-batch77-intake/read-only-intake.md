# Read-only intake of peer 3.3.2 batch77: TDC, OCL, and SMR

Reader: new_unit_intake, Ising 3.3.3. Date: 2026-10-08 UTC. This packet records a complete reading of three primary manuscripts and their three complete existing reviews. It is a source intake, **not a new independent review or mathematical theorem**. All units have equal evidentiary status; conclusions below follow the stated hypotheses, arguments, and exact source bodies. No repository, source manuscript, other unit, or remote ref was modified.

The fixed checkpoint is **`e72a70bb91f85bfb19c9fd2d4dbda962bb18b5ef`**, root tree **`99d52eb8a3ae859adccfa51fb0a83a7e0bfb95b4`**, parent **`08c9a2bfb9d68af4985323a87780c2e4225a1098`**, commit time **2026-10-08T22:08:14Z**. Its tip commit itself is titled `Ising 3.3.9 batch03: control physical boundary scale and true magnetic response`; this is the requested snapshot containing the peer332 batch77 files, not a claim that its top commit authored batch77. I directly fetched the commit and walked the complete nonrecursive trees through `research` → `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2` → `work`. The final work tree is **`7996ce01e1bc10400dc5116238332fa33e0a5c1c`**. All selected entries were present, all traversed responses were untruncated, and the six freshly fetched blob bodies matched their expected Git blob identities exactly. No later main observation is merged into this snapshot.

## 1. What materially changes

| Source | Actual proved addition | Conditions that remain |
| --- | --- | --- |
| TDC, `unconditional-plane-dirichlet-compatibility.md` | For every actual NKO/PFI covariance kernel selected on the original SQ scales, the complete physical-plane source-transformed inverse covariance form is Dirichlet, without defect collapse. It pays a genuine plane trace and original positive-source excessivity. | Uses the actual full radial/Stieltjes theorem, not finite cubic symmetry alone. This is an auxiliary potential-form statement, not spatial locality or a Gaussian field Markov theorem. |
| OCL, `natural-plane-common-occupation-law.md` | For each such kernel, one finite positive random-measure law on the physical plane realizes the entire natural-plane resolvent Laplace functional for all bounded nonnegative Borel potentials; its exact zero atom and mean measure are identified. | This law exists unconditionally at covariance level. Identification with an actual limiting Ising occupation measure still uses NKO's additional **same-sequence** condition \(\delta_R\to0\). |
| SMR, `spectral-mass-plane-prediction-rigidity.md` | The already identified separated-source reflected-energy-minus-linear-prediction difference is a spectral-mass covariance. A point defect is strictly positive exactly when the spectral measure has more than one mass; the zero cases are Coulomb/Yukawa. | Does not exclude an actual single-mass SQ kernel, prove a kernel-uniform positive gap, or establish nonlinear CP6/CP14 approximation. Compact separation and the original deterministic-source hypotheses remain. |

Consequently the Dirichlet and common-joint-Laplace-law necessary conditions are now shown compatible with **every actual kernel in the stated class**. Those two conditions alone cannot contradict a hypothetical same-sequence defect-collapse branch. SMR strengthens the structural strictness test beyond the earlier pure-Riesz assumption, but does not close the original-model premise needed to force a strictly positive field-level obstruction.

The six-body scope is **1612 literal LF**: primary bodies 347 + 276 + 293 = 916, and complete reviews 269 + 276 + 151 = 696. One initial long OCL review display was truncated in the middle; a subsequent explicit read of lines 135–190 filled that gap. No truncated display is counted as complete without that repair. Earlier full HPC/HPS intake is retained as context; no new full read of their ancestors is implied here.

## 2. TDC: genuine plane Dirichlet compatibility

TDC retains the original Gaussian bulk source \(w\), the actual covariance \(\kappa\), \(b=\kappa*w\), the plane Gaussian \(a\), and the natural-plane normalization \(\theta,v\). With \(s=\sqrt a\),

\[
 K=\theta^{-1}M_s(\kappa_P*)M_s,
 \qquad h=\frac{s b_P}{\sqrt{\theta v}},
 \qquad d\mathfrak m=h^2dy,
\]

it proves the full-space form

\[
 D(\mathcal E^h)=\{f\in L^2(\mathfrak m):hf\in\operatorname{Ran}K^{1/2}\},
 \qquad \mathcal E^h(f,g)=\langle K^{-1/2}hf,K^{-1/2}hg\rangle
\]

is densely defined, closed and Dirichlet. It permits killing: \(1\in D(\mathcal E^h)\) and \(\mathcal E^h(1,1)=1-p_0\in(0,1)\). There is no \(\delta_R\to0\) hypothesis and no assumed operator-domain vector \(K^{-1}h\).

The important dependency is the actual base-unit arbitrary-tangent theorem, whose full radial conclusion is carried through PFI's verification of the original-kernel assumptions. TDC3–4 passes from good normal Stieltjes fibers to the axis by compactifying the finite weighted measures, removes the infinity atom using spectral decay, and retains a possible zero atom. It obtains

\[
 F(k)=\int_{[0,\infty)}\frac{\rho(d\lambda)}{|k|^2+\lambda}.
\]

The reciprocal complete-Bernstein theorem gives a bulk Dirichlet multiplier with the required \((2\pi)^3\) normalization. TDC6–9 pays regularity, transience, and the original positive potential in the **extended** energy domain; it does not incorrectly place the allowed \(1/|x|\) tail in ordinary bulk \(L^2\).

TDC10–16 uses the actual Gaussian-weighted plane measure \(a(y)dy/\theta\). Its finite self-energy follows from the locally integrable two-dimensional plane singularity. The source establishes the trace on quasi-continuous extended functions, distinguishes quasi-support from topological support, and identifies the genuine restricted Green kernel by the energy identity. The closed-generator argument then proves its inverse and the unitary equivalence with the original \(K\). This is not a covariance compression into arbitrary finite blocks.

TDC17–21 is the essential source step: harmonic extension of a nonnegative plane test is nonnegative, so

\[
 \mathcal E^\mu(b_P,z)=\int w\,Hz\ge0\quad(z\ge0).
\]

A negative-part resolvent test gives excessivity, and the transform by \(b_P/\sqrt v\) is sub-Markov. Merely observing a nonnegative Fourier quotient would not prove this positivity or the transform's contraction property.

TDC23–24 additionally identifies the plane marginal

\[
 m(p)=\pi\int\frac{\rho(d\lambda)}{\sqrt{|p|^2+\lambda}}.
\]

Its reciprocal is again a complete-Bernstein multiplier, but its diffusion coefficient vanishes and its jump part is nonzero. The plane potential is nonlocal, including in the Coulomb bulk case. Thus this Markov potential is compatible with nonlocality and is not an Ising Gaussian spatial-Markov conclusion.

The complete TDC review, by capacity_boundary_research, reports PASS with zero author mathematics/source corrections. Its final binding records one **map-history wording clarification** from a falsely current-sounding pending-review sentence to an explicitly historical statement; the author raw and canonical mathematical content did not change. That is not a theorem correction or a second review vote.

## 3. OCL: one auxiliary occupation law, and where the original-law condition remains

OCL adopts TDC's true form and source transform. Let \(B=b_P\), let \(m(p)\) be the actual plane spectral marginal, and let \(\ell(p)\) be the Gaussian bulk-source pairing along the normal fiber. It proves a genuine inverse-energy Fourier identity on the entire form domain by completing **actual Green potentials**. It then defines

\[
 j(y)=(2\pi)^{-2}\int e^{ip\cdot y}\frac{\ell(p)}{m(p)}\,dp.
\]

The Gaussian bound makes this a bounded smooth function; TDC's positive-source form identity makes it nonnegative. Gaussian test monotone convergence proves \(j\in L^1\), and an absolutely justified Fourier pairing gives \(\int Bj=J\). OCL16–20 first proves the ordinary potential identity \(\kappa_P*j=B\), then uses positive source truncations and form closedness to obtain the energy-measure identity for every form-domain test. This order avoids an unproved formal inverse or a circular source-energy extension.

The explicit initial subprobability is

\[
 \nu(dy)=B(y)j(y)\,dy/v,
 \qquad \nu(\mathbb R^2)=J/v=1-p_0,
 \qquad \mathcal E^h(1,f)=\int f\,d\nu.
\]

OCL pays regularity on the physical plane, the associated symmetric Hunt process, and the zero-resolvent identity. Its strictly positive Green kernel pays irreducibility, allowing the stated killing-measure identification. The proof separately establishes the necessary finite occupation expectation,

\[
 \int\nu(dx)E_x\zeta=\int R_01\,d\nu=\|h\|_2^2<\infty.
\]

Mixing its lifetime occupation against \(\nu\), and assigning the remaining mass \(p_0\) to the zero measure, defines one random positive finite Radon measure \(\eta\). This construction precedes the choice of potential. The bounded-Borel Feynman–Kac and weak resolvent calculation proves, for the same law \(\mathbb Q_\kappa\),

\[
 E_{\mathbb Q_\kappa}e^{-\eta(q)}
 =1-\langle\sqrt q h,(I+M_{\sqrt q}KM_{\sqrt q})^{-1}\sqrt q h\rangle,
 \quad q\ge0\text{ bounded Borel},
\]

with \(\mathbb Q_\kappa(\eta=0)=p_0\) and \(E\eta(dy)=h^2dy\). The surviving process branch has positive lifetime almost surely under its initial measure, so no additional zero atom is hidden in it.

This is a common law for all spatial potentials, not separate one-variable exponential mixtures. The joint Laplace functional is consequently completely monotone. However, **the actual microscopic Ising occupation is not replaced by this construction**. OCL §7 invokes NKO's actual tightness and Laplace identification only under the additional original same-sequence \(\delta_R\to0\); Laplace uniqueness then identifies that conditional limiting occupation law with \(\mathbb Q_\kappa\). Without that hypothesis, it is a covariance-compatible auxiliary law. It neither produces defect collapse nor excludes it.

The existing plain-pro conditional source-occupation resolvent and Coulomb integrated-lifetime interpretation retain their prior attribution. OCL adds the actual full natural-plane kernel, explicit positive effective source and finite-measure construction without imposing pure Coulomb or defect collapse for the **auxiliary** law. Its standard Fourier, Hunt, trace, Feynman–Kac and uniqueness tools are not claimed as new. The complete OCL review is by capacity_boundary_research, with PASS and zero mathematical/source changes; its later binding is the same reviewer's preservation act.

## 4. SMR: strictness beyond Riesz, with two independent remaining premises

SMR combines TDC's actual radial Stieltjes representation with the already proved HPS whole-microscopic-plane **linear** prediction theorem and the separately attributed peer337 actual infinite-plane conditional-product identity. It retains deterministic real signed source measures on a fixed compact set a positive distance from the plane, uniformly bounded total variation and the original weak-limit/source normalization. It does not introduce sources touching the plane, uncontrolled tails, random coefficients, or moving singular-source estimates.

For \(p\ne0\), define the deterministic spectral probability

\[
 \omega_p(d\lambda)=\frac{\pi\rho(d\lambda)}{m(p)\sqrt{|p|^2+\lambda}},
 \quad A_\mu(p,\lambda)=\int e^{-x_1\sqrt{|p|^2+\lambda}}e^{ipx_\parallel}\,\mu(dx).
\]

The measure \(\omega_p\) has the same null sets as \(\rho\); neither is an Ising occupation law. SMR5 evaluates the reflected covariance \(\mathcal R\), the entire completed linear-plane energy \(\mathcal J\), and their difference \(\mathcal D\) as respectively the second moment, squared mean, and covariance of \(A_\mu\) under \(\omega_p\), integrated against \(m(p)dp\). The positive normal separation gives exponential transverse decay and pays all signed paired integrals, including point sources whose ordinary bulk self-energy can diverge.

For a point at height \(d>0\),

\[
 \mathcal D_\kappa(\delta_{(d,z)},\delta_{(d,z)})
 =\int m(p)\operatorname{Var}_{\omega_p}
        \bigl(e^{-d\sqrt{|p|^2+\lambda}}\bigr)\,dp.
\]

Strict decrease in \(\lambda\) shows that this vanishes at one positive height exactly when \(\rho=c\delta_{m_0^2}\). Equivalently,

\[
 F(k)=c/(|k|^2+m_0^2),\qquad
 \kappa(x)=2\pi^2c\,e^{-m_0|x|}/|x|.
\]

In the single-mass case every separated-source defect vanishes. Otherwise every point has a positive defect, and continuity under a fixed compact mollification produces a positive defect for one fixed smooth nonnegative source. This upgrades the prior HPS strict-Riesz calculation: pure power is unnecessary for this conditional strictness criterion. There is no bound uniform over all allowed kernels, and no theorem here excludes the single-mass alternatives as actual SQ kernels.

SMR21 applies the previously identified microscopic limit:

\[
 \|E[X_R(\mu_R)\mid\mathcal F_P]-\Pi_PX_R(\mu_R)\|_2^2
 \longrightarrow \mathcal D_\kappa(\mu,\mu).
\]

This is the difference between **full plane-conditional** and **linear plane** prediction, not bulk variance minus conditional prediction. Thus a zero single-mass value is compatible with HPC/PFI's positive original-Gaussian bulk-minus-linear residual. HPS retains credit for the complete microscopic upper bound and deterministic-source extension; peer337 retains credit for the actual infinite-plane conditional-product identity. SMR supplies the mass-variance evaluation and rigidity.

Even for a positive limiting excess, the full microscopic predictor might retain information not represented by the proposed continuum plane trace. The nonlinear CP6/CP14 approximation/measurability remains open. The two separate unproved original-model steps are therefore (i) ruling out a single-mass actual kernel, where needed for this strictness route, and (ii) the nonlinear conditional-projection continuity and appropriate field convergence needed to turn the energy difference into a field-law contradiction. No \(O(\delta)\) prediction or capacity estimate is obtained.

The complete SMR reviewer is hpc_author_sanity. The review expressly discloses earlier authorship contributions to HPS/TDC/OCL and distinguishes those dependencies from the new SMR mass-variance/rigidity derivation, to which the reviewer did not contribute. Its PASS and final canonical binding are one SMR review, not an independent recertification of the reviewer-authored dependencies. The bound scope and historical pending-review statements are preserved explicitly.

## 5. Implications for current unit 3.3.3 work

These inputs change the status of potential obstruction routes: testing only source-transformed Dirichlet compatibility or existence of a common natural-plane occupation Laplace law cannot by itself refute the actual SQ covariance class. A subsequent route must add original current/occupation geometry, a stronger actual retained-avoidance or capacity estimate, or nonlinear boundary information not implied by the auxiliary process.

They do not prove any new law-preserving average current-capacity transfer, retained avoidance bound, late response-weighted information budget, or weak-allocation even-posterior upper bound. They therefore do not pay the remaining costs in the unit's REC/PRW/FA/AC interfaces or the MP/FSR line. In particular an auxiliary Hunt occupation measure is not authorization to substitute its law for an original complete current record. A deterministic spectral mixture is not an original source prior or a physical conditional allocation.

The independent primary and review scopes also prevent three possible overstatements: actual radiality is an explicitly imported theorem, not just finite lattice symmetry; a Markov potential form is not Gaussian spatial locality; and an actual separated-source energy limit is not continuity of the full nonlinear conditional expectation. The original non-Gaussian amplitude, fixed pure-power normalization, field-limit uniqueness across subsequences and the full real scale mesh, and full conformal covariance remain unpaid by these three results.

No duplicate theorem is created in this intake. This records a substantial compatibility result and a broader rigidity diagnostic, with their original authorship and remaining conditions. It is not a global judgment of priority or of the correctness of unexamined parts of other units.

## 6. Source identities, reading boundaries, and evidence counts

All six files below live under the fixed peer332 `work/` path and are copied byte-for-byte in this packet's `sources/` directory. Their SHA256, byte/LF/CR counts, blob identities, and tree path evidence are recorded in `source-identities.json` and `source-index.json`.

| File | Bytes / LF | Exact Git blob |
| --- | ---: | --- |
| natural-plane-common-occupation-law.md | 29039 / 347 | b3343bbe1f96ac9d39ffe6aad159faa1c7e60ea4 |
| review-natural-plane-common-occupation-law.md | 43673 / 269 | 1cd016496c3feb9601889c4380d04d109ccbbccf |
| unconditional-plane-dirichlet-compatibility.md | 24425 / 276 | 27965b2fb4637e65c1615d1e7cc52c95d9871bd4 |
| review-unconditional-plane-dirichlet-compatibility.md | 43162 / 276 | bed293abeaffb0def95f8bef3caabf5acedcc71f |
| spectral-mass-plane-prediction-rigidity.md | 23734 / 293 | 22e747dd2e6effe9fc3a6e304f91cbcc91dd39c3 |
| review-spectral-mass-plane-prediction-rigidity.md | 31923 / 151 | b86678b8551073c9f4a6cf85b1874495d97028e3 |

The present complete semantic reads are exactly these six bodies, including the entire existing reviews' mathematical discussions, personal-source scopes, historical freezes and final binding appendices. I did **not** newly read the complete base 603-LF arbitrary-tangent proof, the NKO/PFI/ICM ancestry, the plain-pro resolvent manuscript, peer337 information-flow proof, CP criterion, or any external primary trace/process/reciprocal paper for this intake. Those authors' and reviewers' explicit source ledgers are reported as their reading, not transferred to this reader. The previous complete HPC/HPS batch76 intake remains a separate preserved act, not a second newly counted read or review.

The complete source bodies identify TDC's needed upstream theorem and selected classical statements explicitly. This intake checks that the proof claims and consequences are delimited accordingly; it is not a new independent audit of the entire external analytic ancestry. Their reported existing PASS verdicts remain their existing reviews. The canonical-map mathematical preservation reports were read but the separate raw/map objects were not independently fetched or replayed here.

Counts: **6** exact primary/review source-body identity matches, **1612 LF** complete semantic reading, **0** mathematical programs, **0** checker replays, **0** new independent mathematical-review acts, and **0** repository/remote mutations. Commit/tree identity work authenticates the selected source snapshot; it is not a mathematical test, a current full-main concurrency audit, or a statement that other background sessions stopped.
