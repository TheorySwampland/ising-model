# B18 nonlinear branch: development, failures and handoff

Author: /root/b18_nonlinear. Date: 2026-10-09 UTC. This record belongs to the formation of the accompanying author manuscript, not to an independent review. The original full field problem remains open.

## 1. Task and preservation boundary

The coordinator assigned this branch the original-model boundary-response direction after B17 had already optimized the full common affine radius family. The permitted alternatives included the actual nonlinear plus-box response, joint control of the actual source mass and local slope on an ordinary variance-retaining domain, or a different mechanism paying the original conditional Binder event. The branch was not instructed to assume that the affine bound extends to any of these alternatives, and did not start with that conclusion.

The coordinator supplied the current frozen main revision 21ef5526a928359cec59b66170d99004c56966b8 and the most recent published unit revision 21277f0b6d197d5035ccc7b6703dc06f89cfd48e. This branch worked from the provided mirror, which has no .git directory. It did not make a fresh remote tree request, publish, update navigation, change any old file, or write outside its allowed new batch18-nonlinear names and scratch. The canonical root AGENTS.md, this unit's complete ENTRY.md, input/problem.md and input/README.md were read. AGENTS2 was not opened.

All four available agent slots were occupied when the branch inspected team availability. No extra subagent was spawned. The coordinator retained responsibility for assigning a separate nonparticipant reviewer after the author freeze.

## 2. Actual reading, including display failures

The source JSON preserves complete UTF-8 bodies and independently calculated bytes, LF counts, SHA256 and Git blobs for the twelve local objects read. Git blobs are calculated from the exact byte header and body, without relying on a .git repository.

The initial five-way read requested ENTRY.md, input/problem.md, input/README.md, BC main and BC review. Every shell read exited zero, but the combined tool display was truncated. The three introductory documents were displayed completely. The BC main and review were not called complete reads on that basis. They were each displayed separately afterward and read in full, covering BC1–BC35, every proof and limitation, the source mismatches, actual review independence, common-radius optimization and the exclusion of sharper realized-domain coefficients.

The MC main was read in full in a later call batched only with a filename-routing search. A subsequent three-way read requested MC review, MR main and MR review. Its first displayed item, the MC review, was complete. The combined display cut the MR main and omitted the MR review item. Separate displays then recovered the whole MR main and whole review. The SD main and SD review were each displayed separately and read completely. Thus the final complete semantic-read set is BC main/review, MC main/review, MR main/review and SD main/review. The earlier truncated portions are retained as failed display events, not erased from the record.

The filename routing search used rg --files and an explicit expression for the magnetic, spatial, and review names. It supplied paths only. No mathematical theorem was adopted from a filename, an unread candidate, a partial peer body or a PASS label. No new peer-unit body was read for this branch. The complete local reviews preserve their own historical primary and peer ancestry; reading those histories is not represented as fresh reading of each historical body.

The local main bindings checked before freeze are the actual BC SHA256 a4d89c40b2f0ba345e7528a24b472c9a66f68573db533a368afb5b0730612983, MC dd80873419d373b647ff45be5b98b74cb40cb87406c5a330d121484ceba32cc3, MR 0325b79f5b61f358f6d1fdab30d575b72dff853bc34b4a6fc194c36474a3cb16, and SD 3aff986c0398e6912a85508c92e3994ed63aee57425d315be9773381a18fa7b1. Each matches the main identity bound by its completely read designated review. Their old mathematical checks were not rerun.

## 3. Independent derivation of the paired estimate

The first route examined whether a retained domain can lower its intercept by discarding a large part of the Gaussian source while keeping a large fraction of variance. The full Gaussian row bound immediately gives C_S at most lambda_R W_S. Therefore W_S is at least a constant times r W_R. This already prevents an arbitrarily large source-mass gain at fixed r, but by itself says nothing useful about an improved local slope.

The second step used both omitted endpoints and the finite-domain correlation loss. Writing tilde C_S for the original full-lattice covariance restricted to S, the missing local slope is bounded by C_R minus tilde C_S, which is at most C_R minus C_S. More decisively, replacing G_S by G first gives

\[
C_S-B_L(S)\le\sum_{S\times S}ww(G-Q_L)\le C_R-B_L.
\]

This inequality does not require G_S minus Q_L to be nonnegative. The direction of replacement is what makes the argument valid despite the fact that the completed local cube may contain couplings missing from S. It proves the joint unused-slope bound, rather than separately postulating favorable values of W_S and B_L(S).

Combining it with the reviewed boundary intercept cost and the all-relative-scale sliding bound gave NR2. An initially available pointwise comparison with the full certificate had a worse power of the retained fraction. The final proof instead uses the real intermediate susceptibility radius R/r and obtains the stated r^{-3} profile. This intermediate radius is only an analytic comparison scale; no source or current domain is replaced.

For near-full retention, the simple lower Gaussian row obtained by pairing opposite displacements controls the missing squared source mass. Hölder interpolation against a broader complete Gaussian then proves NR5 for every alpha below one half. This uses the entire tail and avoids a hard cutoff. Applying concavity after the original current expectation gives the mass bound in NR28.

The exact elasticity identity NR24 was then derived analytically from the previously proved H optimizer. Since the logarithmic derivative of H(1-g)^2 with respect to g is 3+y, it lies between three and four. Integration gives the exact pointwise comparison NR4. Combining this with source-mass interpolation on one event d at most t gives the simultaneous all-radius comparison NR29 and its optimized version NR30. This argument does not take a union bound over radii.

The coordinator was informed after these constructions had been developed. In particular the paired-domain inequalities, r^{-3} absolute bound, H elasticity and near-retention interpolation were independently supplied by this branch. They are new additions to the present chain, without a claim of exhaustive literature novelty.

## 4. Nonlinear response: discovery and the corrected domain distinction

The branch separately considered the actual local mean before its derivative is replaced by a free zero-field row. At fixed full Gaussian source and fixed field, plus boxes exhaust a uniquely tilted critical Gibbs state. The bounded summable-field tilt maps Gibbs measures bijectively between the zero-field and inhomogeneous specifications. It follows that the infimum of these actual full-source plus-box responses is M_R itself.

The Jensen certificate evaluated at M_R tends to the actual delta_R as the positive field tends to zero. The small-field coefficient is the original fourth cumulant, with M_R(h)=C_R h minus delta_R C_R^2 h^3/3 plus a fixed-scale fifth-order remainder. Therefore the full nonlinear family is complete at fixed R. This prevents extending the affine certificate bound to the nonlinear family without a new mathematical argument.

The branch reported this full-source recovery to the coordinator before the coordinator's formation message proposing the same idea. That later message additionally suggested that graph-completed plus boxes for arbitrary S should converge to the ordinary free-domain M_S. The branch immediately identified that extrapolation as incorrect: completed cubes add missing couplings and converge to the full-lattice Gibbs response tilted by the source supported on S. Its zero-field variance is tilde C_S, generally strictly larger than C_S.

The coordinator then explicitly agreed with the correction and requested that it remain prominent. This is parallel agreement on the full-source idea and a recorded formation correction of the arbitrary-domain extrapolation. It is not root independent review. The exact root messages and branch responses are summarized in the source record. Root had not supplied the earlier paired-domain construction.

To make the difference concrete within the original model, the author used the ordinary free domain S={0,2e_1}. Its two spins are independent, while the full cubic model has a strictly positive two-point function between them. Thus the completed-domain limit has an unavoidable positive first-order response excess. This example has no claimed variance-retaining large-scale scope.

A separate native local family on S intersected with each translated box, with plus boundary only through edges actually present inside S, does converge to M_S; for finite S it equals M_S once the box contains S. Its nonlinear certificates recover delta_S exactly. This is an actual spin-response identity on each realized domain, without changing the current producing the domain.

## 5. Failed directions and why they were not imported

The first attempted direct bound on missing source mass used the coincident-source reflected-current estimate inside a core and a Gaussian tail outside it. For n at a fixed multiple of R, the latter tail is a fixed small number rather than a source-normalized factor that vanishes with q_R. A boundary layer closer to the planes also prevents casually inserting the far-distance susceptibility estimate at every site. No improved q_R factor was proved by this route. The final interpolation uses variance loss instead and supplies a genuine all-real-scale estimate.

Bounded-spin saturation gives M(h) at most W. Optimizing 3/(hW) minus 3/(C h^2) over h gives 3C/(4W^2). This is a fixed-scale lower certificate of order q_R, already weaker than MR's proved divergence relative to q_R. It does not pay a fixed Binder threshold.

A possible tanh of an affine effective field was considered from the exact one-site conditional formula. Ordinary GHS concavity of a local mean does not by itself prove the required concavity of its inverse hyperbolic tangent. No such strengthened theorem was established, and the candidate envelope is not used anywhere in the manuscript.

Retaining a finite free nonlinear response beneath the plus response would reintroduce its own actual fourth-order curvature. No uniform lower curvature estimate for that response was obtained. The exact nonlinear exhaustion identifies rather than pays this cost.

Source mass interpolation does not establish its alpha=1/2 endpoint. At that endpoint the companion Gaussian mass in the written Hölder argument becomes infinite. No endpoint rate, optimized logarithmic correction, or exponent assumption is asserted.

The slope B_L(S) may exceed C_S. Every certificate statement retains the zero branch for that case. The positive branch never assumes monotonicity of a normalized Binder diagnostic under adding couplings.

The upper comparison of optimized certificates in probability has no proved matching lower ratio. In particular a small variance error can be comparable to a very small unused slope at a far-out radius. The manuscript does not promote pointwise coefficient convergence to an unproved two-sided relative certificate theorem.

Finally, no step constructs a low-susceptibility sequence. The stated implication conditional on such a sequence is a method limitation, not an original-model Gaussianity theorem.

## 6. Fresh primary scope and execution boundary

One primary web open was made: Aizenman–Duminil-Copin–Sidoravicius, author PDF dated 20 February 2014, at https://www.unige.ch/~duminil/publi/Ising3d.pdf. The reader returned the first displayed text through line 454, covering the model and field conventions, Theorem 1.2, Corollaries 1.4–1.5 and the nearest-neighbor reflection-positive application. These passages were read. The complete 33-page proof was not newly audited. The theorem is an adopted external input, already present in MC; the summable-field tilt proof is supplied directly in the new manuscript.

The complete tool receipt was saved in scratch and its exact serialized receipt identity is retained in the source JSON. That hash is not advertised as the hash of the full original PDF. The publication source record stores scope and receipt metadata, not a bulk reproduction of the primary article.

There were two combined-display failures and no failed shell command or failed primary retrieval. Both display failures were recovered by complete individual reads before mathematical adoption. An initial file-format inspection found three missing backslashes before qquad caused by construction-string escaping, and an overly broad O_R notation in the fixed-domain expansion. A narrow prefreeze patch repaired those three separators and changed the latter remainder to O_{S,R}. No mathematical claim changed.

No graph enumeration, parameter scan, numerical optimization, symbolic algebra run, numerical integration, stochastic simulation, or old mathematical test was executed. The new calculus and probability arguments are analytic. The single Python execution at the freeze stage uses uv run --no-project python and performs source authentication, structural checks, archive construction and freeze construction only. Its exact command, execution count and output are saved alongside the freeze. Shell commands otherwise performed text reads, a filename search, one formatting inspection and a uv version check.

## 7. Review handoff

The complete main contains NR1–NR41 and every proof, consequence, failure boundary and law distinction. The frozen object must be reviewed in full by a contributor who did not develop these arguments. The coordinator's nonlinear formation messages disqualify treating the coordinator as that independent reviewer for this manuscript.

The strongest proved content remains the realized-domain joint coefficient theorem and its same-current affine consequences, together with precise nonlinear completion identities. No uniform original-model Binder floor or original full-field conclusion is claimed. Future work would need quantitative actual nonlinear response information, a native-domain nonlinear estimate with a controlled scale, or another mechanism that directly pays the actual conditional fourth-cumulant event.

