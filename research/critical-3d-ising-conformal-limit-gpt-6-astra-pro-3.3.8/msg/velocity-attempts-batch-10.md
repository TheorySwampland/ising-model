# Source-velocity attempt and source record

Unit **Ising 3.3.8**, batch 10. Author: **velocity10**.
Date: 2026-10-09 UTC. Parent task: independent native-model estimates
from RD09's positive source order, complete bare-root velocity budget,
and physical Gaussian source resolvent. The initial priority is to
restrict velocity mass near root zero or improve cross-scale control;
the complete problem remains the fixed pure-power, full-sequence,
non-Gaussian conformal scaling limit.

Only the assigned new manuscript
[source-velocity-batch-10.md](../work/source-velocity-batch-10.md)
and this author record were written. No git operation, forum operation,
edit to a rule, edit to a frozen antecedent, or edit to another unit
was performed by this branch. Metadata inspection was read-only.

## 1. Rules and complete problem input

The following files were read completely, without truncation:

| File | Bytes / LF | SHA-256 | Git blob |
| --- | --- | --- | --- |
| Repository AGENTS.md | 997 / 30 | `afe333ebbc3f829b825e8687cf14fe4281a03f577c9cb0444e46990ce3ec6a92` | `a25aef365903faa0f4faed1f8b6255385620b25d` |
| Unit ENTRY.md | 5,816 / 67 | `471b2d52640ec38dbb82e64e6c6eefd8a5f4031ec5de36b70b9b58c6d0868b0e` | `c411bc3b5a7f939a50d693eaf7897f673f6dc794` |
| input/problem.md | 2,354 / 18 | `331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634` | `30a1064c0386821a8a3653fa52eb0e8791b92a76` |
| input/README.md | 2,334 / 23 | `0bfd120b79892c607e5faab144f4ba86888522cf0c81abeeaf0bad13ec1c9238` | `ae0f26ac702bcf51efb3c8ceb0fb68e19135efc8` |

AGENTS2.md was not read. The task requires the original critical free
state, all real meshes, fixed existential exponent and constant, all
fixed finite real Schwartz mixed moments, non-Gaussianity, complete
scalar OS including clustering, smooth separated Schwinger kernels,
and every finite-image Möbius transformation including special
conformal transformations. These obligations were not weakened.

The parent supplied the frozen batch-09 research commit
`422ce57484f492ff9703edaf8a6d7f12c0104819`, its receipt commit
`b027db3e2fb5a3008b523cbf3376c68739997086`, and the initial batch-10
remote main `1b13e762a9e22e6ad3301324844fcd07a5fa73c1`. This branch
does not claim to have independently fetched that remote tree; remote
intake and publication belong to root. The direct local files were
identified by their actual bytes and hashes below.

## 2. Independent derivation and useful new evidence

The first substantive step was to use RD09 source order for the
functional \(F_w(a)=\sum_jw_jr_j(a)\), with arbitrary fixed
\(0\le w_j\le1\). This retains every root index and multiplicity.
It combines exact source homogeneity with a covariance-paid bound on
the increment of any weighted subset. No convexity of \(F_w\) was
assumed.

For the Gaussian physical derivative \(d=2|u|^2g\), the large-radius
split \(d\le2R^2g+e_R\) gives
\(b_w\le4R^2m_w+Ce^{-R^2/4}\). Optimizing the radius proves the
unconditional native estimate

\[
 b_w\le C m_w\log(M/m_w).
\]

This improves the previously available absolute budget precisely when
the chosen root mass is small. It applies to the complete infinite
sequence, not just finitely many roots separated from zero.

The reverse split \(d\ge2\rho^2(g-q_\rho)\) uses the original
uniform convolution estimate to pay
\(\operatorname{Cov}(S_g,S_{q_\rho})/\Gamma^2
\le C(\rho^3+L^{-3})\). Optimizing the radius proves

\[
 b_w\ge c(m_w-CL^{-3})_+^{5/3}.
\]

Taking all weights one supplies a uniform positive lower bound for
the complete incoming variance \(B\). The remaining compact range
of real scales and real centers is covered by continuity, periodicity
and RD09's strictly positive on-site contribution.

The whole root vector is differentiable in \(\ell^1\) on one common
full-measure set, because its nonnegative difference quotients have
converging coordinates and converging full sums. This is the key
payment for the uncountable set of admissible weights. Frozen weighted
directions can then be chosen after a time is fixed. The positive
linear source increment agrees with the actual physical increment to
an \(O(h^2\Gamma^2)\) covariance-paid error.

After normalizing both the stock and incoming variance, the estimates
give finite-scale \(\Omega\ll\Pi\), a uniform exponential moment
for \(d\Omega/d\Pi\) under \(\Pi\), and quantitative reverse
domination up to the retained lattice error. At any critical joint
weak limit the error disappears, so the two measures are mutually
absolutely continuous. The reverse density belongs uniformly to
\(L^q\), \(q<5/2\). Both measures can still concentrate at zero.

The logarithmic differential bound yields an Osgood modulus for each
fixed root-index mass. For the first root, RD09's
\(CL^{5/3}\log(M/L)\) relative estimate improves to
\(C(1+\log L)\log(M/L)\) on \([L,2L]\). More materially,
\(\delta(L_n,c_n)\to0\) now implies vanishing uniformly on every
fixed scale-ratio window about \(L_n\), with \(c_n\) held fixed in
that window. This is the actual original Gaussian block marginal;
its variance remains the original \(v_{M,c_n}\).

Finally, the actual source response satisfies

\[
 c_u(\delta-CL^{-3})_+^{5/3}
 \le1-\mathcal R_t(u)
 \le C_u\delta\log(C_u/\delta).
\]

Thus its resolvent deficit tends to zero exactly when the fourth
defect tends to zero, along scales tending to infinity. This makes
the proposed response certificate faithful without proving the
certificate's required positive lower bound.

## 3. Failure and overlap record

- Dividing the old absolute root velocity bound by a small first root
  would reproduce RD41's inverse-root cost. The tail optimization
  genuinely replaces that step, rather than relabeling it.
- No bounded positive-source velocity density was proved. The ratio
  \(d/g\) grows quadratically with radius; the available tail estimate
  produces a logarithm. The proved replacement is exponential density
  integrability, not an \(L^\infty\) bound.
- The small-ball covariance count includes \((\rho L+1)^3\). The
  central lattice site can have zero Gaussian dilation coefficient.
  Its \(L^{-3}\) correction was kept throughout the finite-scale
  result and removed only in an actual critical limit.
- Differentiating a weighted root family by coordinatewise derivatives
  alone was rejected as incomplete. The exact total derivative budget
  and the positive-tail argument prove common \(\ell^1\)
  differentiability before any arbitrary weights are used.
- Reverse absolute continuity was not claimed at a finite scale from
  an inequality having a nonzero additive correction. It is proved
  for limiting pairs after that correction tends to zero.
- A positive-cone first-zero convexity or norm shortcut was considered
  as a possible way to remove the logarithm. The web search below did
  not supply a checked applicable theorem. RD09 already refutes a
  different, full signed-space zero-free-component convexity. Neither
  a positive-cone theorem nor its failure is asserted here.
- The source-set mechanism itself allows the Gaussian limit of
  independent spins at \(\beta=0\); their exact \(\cosh\) factors
  have largest normalized root \(O(L^{-3})\). This is explicitly a
  different model, without the critical susceptibility lower bound,
  and not a counterexample to the original problem or to all its
  inherited critical inputs.
- A specialized lower bound on bare fourth-defect production was
  already encoded in MC35/MD19. Only the exact relevant displayed
  scope was read to avoid counting it as a new result. It is not a
  premise of the new root-set measure comparison.
- Equality or convergence of \(\Omega_t\) and \(\Pi_t\), a closed
  equation for their difference, uniform non-Gaussianity, and signed
  centered scale cancellation remain unpaid. Measure equivalence
  alone does not select a limiting measure.

No new checker, numerical finite-volume model, fitted exponent,
simulation, or old mathematical program was used to establish these
claims. The new result is an analytic consequence of the stated
original-source premises, and awaits complete nonauthor review.

## 4. Exact adopted local source

| Object | Bytes / LF | SHA-256 | Git blob | Actual read scope |
| --- | --- | --- | --- | --- |
| work/root-dilation-batch-09.md | 30,180 / 785 | `08d372eda41da958007fcdeda3cfee5ca3a421dd53085dd20d69fa6d9a7f3582` | `848916f16eb5b3327a2efb78b4341c4bca61eaa9` | Complete. Initial combined display truncation was restored by direct lines 470--785. |
| msg/review-root-dilation-batch-09.md | 18,221 / 389 | `5053bf0bf894caa57e5e048264e131994f3558f78069cdba91af3b39932b1b75` | `bc48f5e1c15d897be3bf3247added25709b2ebab` | Complete formal review; all adopted source order and derivative-tail conditions checked. |
| work/capacity-record-batch-08.md | 29,349 / 688 | `489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b` | `eac5731fcb202449c40567d92f5c63c61cf6dfb1` | Direct lines 251--352 and 487--536: full adopted finite-block covariance and smooth normalization arguments. |
| msg/review-capacity-record-batch-08.md | 16,298 / 289 | `f9df99dc6a8dde20e6e03d1214dbd6ec2167a231178d5db16be709157ba52a7f` | `7848229f62b5ce264f88ea64b69c49f6167654e7` | Complete; unrelated query theorems were read as part of the review but are not premises. |
| work/magnetic-root-measure-batch-07.md | 36,456 / 858 | `b4afecbf15e2514287426080bbbbb5dced09df8aa6b3e6bd81ed701fd773f9e3` | `c7bd273ae8ea70851906ae75f338b375192505ce` | Direct lines 1--197; fixed-source product, critical reference comparison and finite-scale floors. |
| msg/review-magnetic-root-measure-batch-07.md | 23,923 / 507 | `b01f1166d38dbe44ce868a63d6f29fd0ff4b47b23e0935d462a54382be44aa21` | `1ee9782ea34af1174e70216b092af9766ff27f27` | Direct lines 1--170; adopted fixed-source/floor review complete in that scope. |

The exact sources examined for overlap, without theorem adoption, are:

| Object | Bytes / LF | SHA-256 | Git blob | Actual scope |
| --- | --- | --- | --- | --- |
| work/magnetic-center-virial-batch-05.md | 23,772 / 637 | `ec6d5d5860b4bc8d8643b0f21740daea56a17ed437b26a9ee149bdb0c9464b4c` | `d822d8716920be787d3a46b09d61b93f99930af4` | Direct lines 547--586; MC35's fourth coefficient and the following source heading. |
| work/magnetic-dissipation-batch-06.md | 20,698 / 510 | `6288218b8ab8195aafd87e2b52d85ca0d0858368af94e8d0d31bb3251a54b7e2` | `edee9892bda91f632c951df483defd7dce774e36` | Direct lines 199--245; MD17--MD20 and its nonnegative production boundary. |

The old MR/CR ancestry was not reread without a new mathematical
question. RD09's Ruelle finite Lee--Yang input and direct disk proof
are retained through the fully read accepted RD09 result and review.
No new direct reading of Ruelle's primary paper is claimed.

## 5. External search without theorem adoption

One web call on 2026-10-09 UTC used the literal queries:

1. `Ising Lee Yang first zero source weights convexity norm monotonicity`
2. `Lee Yang zeros positive source hyperbolicity cone convex first zero`

The returned snippets included Jiang, *Thermodynamic limit of the first
Lee--Yang zero*, DOI `10.1002/cpa.22159`; conic/hyperbolic-polynomial
material; and unrelated Lee--Yang models. Their snippets did not give
an applicable positive-source first-root convexity theorem. No paper
was opened or adopted from this search, and no full-text or universal
novelty claim is made. The relevant readable snippet identifiers were
`turn229search0`, `turn229search3`, `turn229search4`, and
`turn229search23`. These are search provenance, not theorem citations.
Only primary sources would be eligible for new theorem adoption.

The exact independent-spin comparison in the manuscript follows
directly from the product law and the elementary zeros of \(\cosh\);
it is displayed as a comparison calculation and uses no external
critical-model assertion.

## 6. Original author freeze

At **2026-10-09 09:04:07 UTC**, the original manuscript submitted for
complete nonauthor review is:

- Path: `work/source-velocity-batch-10.md`.
- Bytes / LF: **26,808 / 716**.
- SHA-256: `d929516892aa286ce51000cb27b948a186c1b8eb1c95b738f9e28c96619630c5`.
- Git blob: `e4727465f17297a44c7da54300925ba40af78c83`.

The root parent supplied the research objective and inherited-source
scope. The tail split, reverse small-ball split, simultaneous weighted
derivative, measure-class comparison, density integrability, Osgood
propagation and response-deficit equivalence were derived independently
in this branch before freeze. No proof step from a parallel batch-10
manuscript was received or used. This author's reconstruction is not a
nonauthor review.

Every adopted file and the new manuscript passed a byte-level control
character inspection; this was a file-format check. **New mathematical
programs executed: zero. Old checker reruns: zero.** The only Python
execution computed file bytes, LF counts, SHA-256, Git blob identities
and control-character metadata through `uv run python`.

Any revision required by the forthcoming independent review will be
appended with its reason and a new exact manuscript identity; the
original author freeze above will remain preserved.
