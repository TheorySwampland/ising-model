# Conditional-covariance response: author handoff

Ising **3.3.7**, batch **014**, 2026-10-12 UTC. Author: `conditional_cumulant014`.

**Frozen author v2; final-byte independent review is pending. No self-signed PASS. The complete original problem remains OPEN.**

## 1. Reviewable result

The main manuscript is [work/conditional-cumulant.md](../work/conditional-cumulant.md). Its strongest result is the exact original-state sign
\[
 \operatorname{Cov}_\pi\!\left(
 \operatorname{Cov}_\mu(U,V\mid\mathcal B),\sigma_A\right)\le0
\]
for finite nonnegative upper-half-space spin sources \(U,V\) and any finite even plane monomial \(\sigma_A\). For a plane pair it is exactly
\[
 \kappa(U,V,\sigma_i,\sigma_j)
 -\kappa(U,\theta V,\sigma_i,\sigma_j)\le0.
\]
This compares two distinct nonpositive four-point cumulants. It is proved by folding the two *physical* halves, not by replacing the actual random signed boundary law with a zero-field boundary kernel.

The frozen package also contains:

1. The complete induced-domain partition log-supermodularity proof and the correct glued-plane couplings: doubled upper and upper-to-plane edges, once-counted plane edges, and no disagreement vertices on the plane.
2. Passage from finite original free boxes to the specified infinite free state using cylinder moments, followed by the already reviewed original full-plane conditional-product identity. It never assumes uniqueness or a free Gibbs law on an infinite doubled-coupling disagreement graph.
3. A positive finite Doob reveal formula and the original-state lower bound CC24, using only finitely many actual disagreement indicators. An infinite complete-reveal equality is deliberately not asserted.
4. A normalized conditional-variance witness CC25–CC32, with a plane-pair variance denominator bounded by original two-point functions. The required positive scale lower bound CC26 remains unpaid.
5. Actual finite plane-bond interpolation and the exact one-pair tilt formula CC19.
6. A six-site free unit-NN Ising cancellation example: at an algebraically specified finite temperature, the antisymmetric fourth cumulant vanishes while the full-plane conditional variance fluctuates. This blocks a fourth-cumulant-only shortcut, not the Gaussian-kernel theorem.
7. An exact original-state finite-energy lower bound on the chi-squared cost of tilting a positive-density induced matching of plane bonds. In particular, the candidate normalization \(s_a=\lambda a^{2-2\Delta}\) has divergent chi-squared cost for \(\Delta>1/2\). This does not assert that the candidate normalization is the actual Ising defect exponent.

The sign is unconditional in H2/G. The scaling consequence uses precisely the unpaid original H2 and the additional Gaussian bulk branch G. Nothing here excludes G or proves non-Gaussianity at a fixed continuum-source scale.

## 2. Formation and attribution

The initial independent candidates were: the original antisymmetric-source identity \(\kappa_4(U-\theta U)=2E\kappa_4(U\mid\mathcal B)+12\operatorname{Var}(v)\); a disagreement-sector susceptibility representation; and a boundary-bond interpolation whose annealed covariance is a variance witness. A local search immediately showed that ordinary CMR duplication had already been used in aperture-response, so I stopped treating that representation as new.

While the boundary-energy interpolation candidate was under consideration, root sent the explicit plane-pair identity
\(\operatorname{Cov}_\pi(v,\sigma_i\sigma_j)=\kappa(U,U,\sigma_i,\sigma_j)-\kappa(U,\theta U,\sigma_i,\sigma_j)\), and asked for an actual sign or a rigorous counterexample. That supplied identity and the response target are root's mathematical contribution. The manuscript records it in Section 1 and Section 5; it must not be omitted from the review-independence decision.

I then independently formed the folded-domain FKG proof and sent its factors and monotonicities to root before drafting. Subsequent source reading found that the general mixed sum/difference-spin inequality, domain partition lemma, and opposite-monotonicity method are in Percus–Lebowitz. Their general mechanism is therefore credited to that classical source. The new claim is limited to the correctly glued physical-plane application and its stated original-model deductions; it does not assert historical priority for a general correlation inequality.

The finite reveal decomposition, the precise infinite-volume lower-bound passage, the six-site cancellation construction, and the induced-matching chi-squared obstruction were formed by this author. Root requested full factors, a complete domain proof, source scope, and a reviewable v1, without supplying those proofs. Root and this author are contributors to the package and should not certify its independent mathematical review. Root has designated `weak_channel014` as the intended noncontributing reviewer.

## 3. Suggested review focus

The main risks worth checking are concrete:

* CC6–CC7: the shared plane is counted once, and the sign variables are traced with the correct domain partition functions. The proof uses the actual single physical configuration, not two independent full samples conditioned to agree on a plane.
* CC8: induced-graph partition functions include absent-vertex conventions and all factors for free spins. The two ambient coupling systems differ on the shared plane but each separately satisfies the domain lattice condition.
* CC10–CC12: domain monotonicity is used after the true plane average. It is not a GHS comparison at fixed signed boundary fields. Nonnegative source coefficients are essential to the stated sign; no signed-source Loewner claim is made.
* CC14–CC16: the full-plane conditional-product theorem is the already reviewed PK input; all crossed pair terms really cancel, including repeated labels.
* CC20–CC24: conditional likelihood-ratio monotonicity follows from the positive finite lattice condition; only finitely many actual overlap labels are transferred to the original state. No infinite doubled-coupling representation or exhaustive equality is required.
* CC26/CC32: the lower bound is explicitly an unpaid target. PK33 forces its normalized witnesses to vanish on H2+G, even for a finite witness whose support grows with the mesh.
* CC35–CC39: verify the two conditional means, the once-counted plane weights, the polynomial root interval, and the factor 12 in total cumulance.
* CC41: the matching is induced, so the selected pairs are conditionally independent after conditioning on all other original spins. The finite-energy argument proves a lower likelihood cost, not an upper one or an original thermal exponent.

No unproved rate, surface exponent, current connectivity lower bound, conditional infinite divisibility, or Gaussian boundary sufficiency is used.

## 4. Full versus targeted reading

Full local reading before research: root AGENTS.md; own ENTRY.md; input/problem.md; input/README.md. AGENTS2.md was never read.

Full adopted local proof reading: all 605 LF of `work/positive-kernel.md` and all 100 LF of `work/review-positive-kernel.md`. The first combined display of four files was truncated; PK and its complete review were subsequently read separately, without truncation. This handoff does not count partially displayed author/review messages or the batch013 audit as independently read theorem inputs.

Targeted local searches/excerpts only: aperture-response duplication and its source/limit warnings; information-flow's conditional-product location; thermal-geometry/thermal-score/pinning-tangent and other search matches used to detect duplication. No further complete-proof adoption is based on those snippets, and no ancestor review is reissued.

### Adopted original external source

J. L. Lebowitz, *GHS and other Inequalities*, CMP **35** (1974), 87–92. [Author PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf); [DOI](https://doi.org/10.1007/BF01646608).

The complete returned renderer text LF0–201 was read. Three web screenshot requests returned text placeholders, not image data; those were not counted as page-image reading. I then actually viewed the existing original-page PNGs for printed pp.88, 89, 90, and 91:

* `/tmp/hg013-lebowitz-page-2.png`
* `/tmp/hg013-lebowitz-page-3.png`
* `/tmp/hg013-lebowitz-page-4.png`
* `/tmp/hg013-lebowitz-page-5.png`

The adopted proof scope is the GKS/FKG setup, Percus transformation, mixed inequality (2.5a), domain partition product (2.8), and complete domain lemma/proof (2.13)–(2.17). Original normalization inconsistencies in (2.1) and (2.10) do not enter the manuscript, which derives its own exact probability identity directly. The existing local PDF's identity was independently recomputed below; no new PDF download or rendering is claimed.

Other search results were discovery only. The official Springer page for Messager–Miracle-Solé, *Correlation functions and boundary conditions in the Ising ferromagnet*, DOI 10.1007/BF01040105, supplied metadata and the abstract; the article text was unavailable and no theorem was adopted. The CMR author PDF was opened; only its returned early representation discussion, through renderer LF145, was inspected, not its complete 507-line text. No CMR theorem or infinite-cluster limit is a new input here.

### Verified input identities

| Object | Bytes / LF / CR | SHA256 | Ordinary Git blob |
| --- | ---: | --- | --- |
| `work/positive-kernel.md` | 35888 / 605 / 0 | `19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548` | `bd7ecb55c8e1e88e30d93ef7287000d8c5630828` |
| `work/review-positive-kernel.md` | 12288 / 100 / 0 | `7c4f71e26eb8f168ba4ef52dad9b94a09379b5a0b415b80953d54b1e4fe3c5db` | `4df3db5d1e7ee2f6c1031aeff8b23b70ea9bfb45` |
| `/tmp/hg013-lebowitz-ghs.pdf` | 545349 / 2759 / 4315 | `6a2d4be706b72c7c1a040b27ce95fbc3e65c4fa05cc975909d61801f36e51e20` | `71843beba8ed45474f6dd0e95bd4e986db7acb78` |

PDF LF/CR values are byte counts, not a claim about pages or readable text lines.

## 5. Fresh numerical exploration and honest limits

There was exactly one new mathematical Python invocation. It used

    uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python

with the heredoc source reproduced below. It made full *floating-point* spin sums on four small reflected slab geometries and five inverse temperatures, then tested the quadratic response for source weights in \(\{0,1,3\}\). It did not sample configurations, estimate critical exponents, or certify a sign by exact arithmetic. In particular, the number `0.221` was just an exploratory input, not a certified value or bound for the three-dimensional critical temperature.

For each plane edge, the program computed the conditional covariance matrix of upper spins and its covariance with that edge product. The displayed value is the maximum of \(w^{\mathsf T}Kw/(w^{\mathsf T}w)\) over all tested edges and nonzero nonnegative grid weights. Every displayed maximum was negative. This supported looking for a sign proof; the proof is entirely analytic in Sections 2–5.

| Plane rectangle | β=0.1 | β=0.221 | β=0.4 | β=0.7 | β=1.2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 × 2 | −0.0001368062825769234 | −0.00630455233266794 | −0.052672204208832174 | −0.011410027047357565 | −0.000027304200827257298 |
| 2 × 3 | −0.0000044013247873786465 | −0.0010462057852898 | −0.020111846687617507 | −0.000956156904118155 | −0.00000017748942895186998 |
| 1 × 3 | −0.000038338602384613285 | −0.0016900350676435916 | −0.01755679478797001 | −0.02664753027895911 | −0.0011052815418898174 |
| 1 × 4 | −0.0000005719593582365068 | −0.00011955858809631348 | −0.0034742152721942143 | −0.006825505126459741 | −0.00010858480630608625 |

Each finite domain consists of this plane rectangle and one identical layer on each side, with all its induced unit NN couplings. The numerical calculation and source search are not assigned separate theorem status.

Executed mathematical source, preserved without modification:

```python
import itertools, numpy as np

def calc(P,H,beta):
    p,u=len(P),len(H)
    ps=np.array(list(itertools.product([-1,1],repeat=p)),dtype=float)
    ss=np.array(list(itertools.product([-1,1],repeat=u)),dtype=float)
    nbr=lambda x,y:sum(abs(a-b) for a,b in zip(x,y))==1
    pe=[(i,j) for i in range(p) for j in range(i) if nbr(P[i],P[j])]
    ue=[(i,j) for i in range(u) for j in range(i) if nbr(H[i],H[j])]
    cross=np.array([[nbr(x,y) for y in H] for x in P],dtype=float)
    base=sum((ss[:,i]*ss[:,j] for i,j in ue),start=np.zeros(len(ss)))
    w=np.exp(beta*(ps@cross@ss.T+base[None,:]))
    Z=w.sum(axis=1)
    means=w@ss/Z[:,None]
    cov=np.einsum('ps,si,sj->pij',w,ss,ss)/Z[:,None,None]-means[:,:,None]*means[:,None,:]
    ep=np.array([ps[:,i]*ps[:,j] for i,j in pe]).T
    prior=np.exp(beta*ep.sum(axis=1))
    prob=prior*Z**2; prob/=prob.sum()
    responses=np.einsum('p,pij,pe->eij',prob,cov,ep)-np.einsum('p,pij->ij',prob,cov)[None,:,:]*np.einsum('p,pe->e',prob,ep)[:,None,None]
    best=(-float('inf'),None)
    for e,K in enumerate(responses):
        for weights in itertools.product([0.,1.,3.],repeat=u):
            ww=np.array(weights)
            if ww.sum()==0: continue
            val=ww@K@ww/(ww@ww)
            if val>best[0]: best=(float(val),(pe[e],weights,K.tolist()))
    return best
for shape in [(2,2),(2,3),(1,3),(1,4)]:
    P=[(0,y,z) for y in range(shape[0]) for z in range(shape[1])]
    H=[(1,y,z) for y in range(shape[0]) for z in range(shape[1])]
    for beta in [.1,.221,.4,.7,1.2]:
        best=calc(P,H,beta)
        print(shape,beta,best[0],best[1][:2])
```

No old mathematical checker was rerun; no Monte Carlo was run; no new exact-rational enumeration was run. The six-spin polynomial and the chi-squared bound were derived algebraically in the manuscript and do not depend on the floating exploration. Later Python invocations computed only raw bytes, newline counts, hashes, and ordinary Git blob identities; these are metadata operations, not new mathematical experiments.

## 6. Original v1 freeze record and write scope

The following v1 record is retained as history; the current v2 identity and repair record are in Section 7. The references to the handoff's self-hash and to the v1 disposition below describe the original freeze, not the current version.

| File | Bytes / LF / CR | SHA256 | Ordinary Git blob |
| --- | ---: | --- | --- |
| `work/conditional-cumulant.md` | 32786 / 475 / 0 | `2b4eb89fc672471a03e13a089a28b25e571ae920eca5cab73f48cfdb823c1851` | `cbded2de6fd33549d43a3e787d80323afc8c577c` |

This handoff does not contain its own hash. The two-file identity will be sent to root after writing the handoff. Any later mathematical edit must be reflected in a new frozen identity and the independent review.

Only `work/conditional-cumulant.md` and this new `msg/conditional-cumulant.md` were written in the repository. No rule, ancestor proof, other unit, shared file, Git reference, or Forum item was modified. The manuscript was written once and then received a small pre-freeze addition spelling out the original normalization and the complete H2/G definitions. No failed mathematical execution or unreported numerical counterexample occurred. A path search included the not-yet-created handoff and therefore reported that missing path; no existing file was removed or overwritten by that search.

**Disposition:** author v1 is complete and ready for independent review. The new exact sign and reductions do not pay the full-scale lower bound and do not resolve or negate the complete original Ising limit target.

## 7. Independent-review repair batch and frozen v2

The noncontributing reviewer `weak_channel014` completed a full analytic reading of the v1 package and reported that the displayed formulas and proofs checked out. The reviewer then requested the following finite repair batch before final-byte certification. Root's contributor synthesis read initially identified the three LaTeX typography errors; the independent reviewer confirmed them and supplied the strictness and scope corrections. This paragraph records the review communication; it does not self-certify the repaired packet.

### Typography: three missing LaTeX backslashes

The literal bare `qquad` occurrences in CC17, CC21, and CC36 were changed to `\qquad`. No coefficient, sign, variable, quantifier, or mathematical relation in a displayed formula changed.

### Scope and strictness: five prose corrections

These are substantive qualifier repairs, separate from typography:

1. Main Section 1 now says “two distinct nonpositive four-point cumulants” instead of “two distinct negative four-point cumulants”.
2. Main Section 6 now says “two nonpositive four-point functions” instead of “two negative four-point functions”.
3. Handoff Section 1 makes the same “distinct negative” to “distinct nonpositive” correction.
4. After CC19, deleting an adjacent original plane edge now “changes \(K_{UV}\) by the nonnegative quantity in CC19”. The v1 wording claimed a positive change, whereas only \(B_e\ge0\) is established and zero sources are permitted.
5. Main Section 10 now begins: “The most concrete unpaid target produced here is CC26. A related sufficient target is a lower bound of the correct scale for a nonnegative combination of the response gaps”. The v1 “or equivalently” was unsupported: CC24 is only a one-sided finite-list lower bound, no exhaustive equality was asserted, and CC26 also permits more general even plane polynomials.

The main and handoff headers are now marked v2. All proof paragraphs and all displayed mathematical content are retained, apart from the three backslashes. The original formation record, source scope, inline exploration code, and numerical table are retained. No mathematical computation was rerun and no new one was performed. Only metadata calculations for identities and exact textual-delta verification were authorized and used during this repair.

### Complete preserved v1 identities

Both v1 files were verified byte-for-byte against these identities immediately before any repair:

| File at v1 | Bytes / LF / CR | SHA256 | Ordinary Git blob |
| --- | ---: | --- | --- |
| `work/conditional-cumulant.md` | 32786 / 475 / 0 | `2b4eb89fc672471a03e13a089a28b25e571ae920eca5cab73f48cfdb823c1851` | `cbded2de6fd33549d43a3e787d80323afc8c577c` |
| `msg/conditional-cumulant.md` | 15444 / 161 / 0 | `bfd56fd10ea25d0380fbdd7e1d6f708b22143bbd8b1e011804082a3ea2c824a5` | `fd3b772ec4f028ac787577647d636e19d9cd0d61` |

The original finite exploration was executed inline, with no standalone source or stdout file created. Its exact executed source remains in Section 5 of this handoff, and the same section retains the twenty numerical maxima. The original tool output also printed the maximizing edge/source tuples; no separate local output path is claimed. These preservation statements refer to the existing run and introduce no new mathematical execution.

### Frozen v2 manuscript identity

| File at v2 | Bytes / LF / CR | SHA256 | Ordinary Git blob |
| --- | ---: | --- | --- |
| `work/conditional-cumulant.md` | 32822 / 475 / 0 | `f15e3df6d24a65f4d1de1518dfb9f7153486c3bc19f7d40345af33b695c2b838` | `0f31bc91afb452a16bf23c863f7caef3dbb7d0ac` |

The current handoff does not contain its own v2 hash. Both exact v2 identities are sent to the independent reviewer and root after the write is complete. The reviewer must bind any final certification to these repaired bytes; the v1 review communication is not silently transferred to a new version.

**Current disposition:** author v2 is frozen for final-byte independent review. No independent PASS is issued here. The full-scale lower bound remains unpaid, and the complete original Ising limit target remains OPEN.
