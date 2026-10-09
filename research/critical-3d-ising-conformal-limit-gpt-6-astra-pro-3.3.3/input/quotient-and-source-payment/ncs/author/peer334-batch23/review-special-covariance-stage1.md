# Nonauthor review: aligned logistic stage-one covariance subclasses

Reviewer: audit_scale, Ising 3.3.4. Date: 2026-10-08 UTC. This review concerns the actual pair-Ising source functions and the frozen stage-one manuscript **together with** its preservation/screening-scope supplement. The reviewer did not participate in the derivation of LC1–11 or in the author's screen. Earlier work on other allocation/source manuscripts is shared background, not a substitute for this review.

The mathematical verdict is **PASS for LC1–11 and precisely the subclasses and conditional implications stated in the two-file package**. The general aligned weak-logistic covariance sign remains open. The late-source attribution and zero-signal scope addendum bound at the end of this review is part of the final package; it leaves the frozen mathematics intact. No author file, prior frozen file, repository file, or peer file was edited by this reviewer.

## 1. Frozen objects and actual reading/execution scope

The reviewer read all of `special-covariance-stage1.md` and `special-covariance-preservation-scope.md`, all of the cached LD manuscript and its complete existing review, and the entire 116-line `finite_gate_screen_v1.py`. The saved result JSON was parsed in full; all 70 stored source records were inspected through their graph/source, exact C, deficit, best ratio, best subset, strength and gate fields, along with the complete result metadata and source/package identity records. This is a static audit, not independent repetition of spin enumeration.

| Object in this directory | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| `special-covariance-stage1.md` | 12347 | `05d1e302de3dc510f5bf6ccb4501ef30dcd14761` | `a6a22c27dc5a4dc7218429646338f54c9a6430916af8b0b698c3e4e8e1f340cd` |
| `special-covariance-preservation-scope.md` | 7098 | `81d6d674176d00190617a9dd33c1b27a66d823ba` | `c2408a88562f2ea482beeed523107a9ef59908a177924c641ad49564081205e1` |
| `finite_gate_screen_v1.py` | 5488 | `95aea2b18b4cb0ee258622cfd6bbe54eb543855a` | `c9dc78461d15c4401612fde10c5296d0b7b0002bf6fc82cd11c953ef560dd33f` |
| `finite_gate_screen_v1_result.json` | 31658 | `cba7632918c3998c4426ebedb7c84fc4c3ef259d` | `b17e805b552eeba6fe56df0a54ac777dd822539dbccdb1346dcc691289f6ade8` |
| `LD.md` | 21111 | `ed194ba400bf7c06c066bc410acaeb54f579e547` | `dbf46ddfff7b5d4b496f5cc8bcca1b26245a5cd292d33a255e0c8016f48c236c` |
| `LD-review.md` | 15886 | `254be039e38eb60fa86a166ad50705645ed53182` | `c530163219316278feabaf25df0a8aa4f1b92a60730b1e44143d623fb48b2fee` |

These identities were independently reconstructed from the actual local bytes. LD and its review are pinned to `3a3508a4335e81173eb42b3517cce6b2e4fddad2`, respectively at `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/low-dimensional-allocation-observation.md` and `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/low-dimensional-allocation-observation-review.md`. I used the supplied, identity-checked source caches, without newly fetching those two files.

I also fully read the late peer336 B10 LC main and complete review, at the different fixed ref and identities in Section 7. This adds attribution and scope comparison; it is not an additional full independent audit of the peer's chain-limit theorem or of all its ancestor sources. The directional-Laplace ancestor was not freshly read in full. Its coefficientwise comparison is an adopted reviewed input at the explicit LD4 extraction, whose matrix algebra I checked. The original allocation lattice/source theorem is likewise an adopted interface; I do not count this review as a new full audit of that ancestor. No fresh complete audit of the SF counterexample is claimed here. The new peer333 sparse/forest manuscripts reported by the coordinator were not read or adopted in this review.

**Reviewer mathematical program executions: zero.** I did not import or execute the author's screen, nor rerun an old checker. I ran only file-byte hashing and JSON/record-consistency inspection. The author's claimed one successful invocation is preserved as the author's execution record; I was not a witness to that past invocation. The saved script hash matches the script's actual bytes. There is no independent replay result or independently enumerated 4,890-design certificate attributed to me.

## 2. Source normalization, LC1, and the actual FKG tail

All expectations below refer to the original allocation law, from two independent zero-field ferromagnetic Ising replicas. The nonnegative nonzero source and its original variance C are unchanged. In particular

\[
m=E(X^2/C\mid q),\quad d=E(XX'/C\mid q),\quad
f=m+d,\quad g=m-d,\quad
\delta=1-Efg=Ed^2-\operatorname{Var}(m).
\]

Global second-replica flip sends q to −q, makes m and fg even and d odd. For finite I, put the aligned coefficient vector \(v_i=u_i s_i/\sqrt A\). Its norm is one. Because \(E(q_iq_j)=G_{ij}^2\), the original operator hypothesis gives

\[
ET^2=v^TMv\le1,\qquad
E(dT)=\frac{\sum_i u_i^2s_i^2}{\sqrt A}=\sqrt A.
\]

This use of v as a vector is distinct from the manuscript's later scalar shorthand \(v=ET^2\). There is no changed normalization. A positive A is required to define the aligned T.

The logistic kernel is normalized separately at each q. The output is fair by parity. Thus, for any integrable F,
\[
E(F\mid Y=y)=E[F(1+y\tanh(\theta T))].
\]
It follows that \(m_Y=1\), \(d_Y=yb_\theta\), and \(E(fg\mid Y=y)=1-\delta\). Subtracting the product of the posterior means gives, separately for each y,
\[
\operatorname{Cov}(f,g\mid Y=y)=b_\theta^2-\delta.
\]
No posterior FKG property was used for this identity.

The actual source theorem makes d increasing, and T is increasing because its coefficients are nonnegative. With \(B(t)=E[d\mathbf1_{T>t}]\), original allocation FKG gives \(B(t)\ge0\). Joint flip symmetry gives the odd tail formula
\[
E[dH(T)]=2\int_0^\infty H'(t)B(t)\,dt
\]
for the functions used here. T is bounded because I is finite, so no tail-integrability gap occurs. Atoms of T do not change a Lebesgue integral.

In particular,
\[
b_\theta=2\theta\int_0^\infty\operatorname{sech}^2(\theta t)B(t)\,dt,
\quad E(dT)=2\int_0^\infty B(t)\,dt.
\]
Consequently LC2 is valid at every \(\theta\ge0\), including zero:
\[
0\le b_\theta\le\theta\sqrt A.
\]
The lower input follows from \(\operatorname{sech}^2x\ge1-x^2\) and \(E(dT^3)\le9\sqrt A\):
\[
b_\theta\ge\theta E(dT)-\frac{\theta^3}{3}E(dT^3)
\ge\theta(1-3\theta^2)\sqrt A.
\]
At \(\theta=1/3\), the coefficient is exactly 2/9. LD's explicit third-coefficient extraction is legitimate from its adopted coefficientwise comparator: the coefficient is \(e^TB^3e+\tfrac12\operatorname{Tr}(B^2)e^TBe\), and multiplication by \(3!\), using \(0\preceq B\preceq I\), gives 9. Neither upper nor lower tail argument presupposes the generally unsupported pointwise sign \(dT\ge0\).

## 3. LC3–5: sufficient conditions and the strict gate

Cauchy–Schwarz and the global bound \(|\tanh(\theta T)|\le\theta|T|\) yield
\[
b_\theta^2\le Ed^2\,E\tanh^2(\theta T)
\le\theta^2(ET^2)[\delta+\operatorname{Var}(m)].
\]
Combining this with LC2 gives LC3 with the minimum of the two upper controls. At \(\theta=1/3\), LC4 follows by subtracting the same original \(\delta\). Thus \(v[\delta+\operatorname{Var}(m)]\le9\delta\), or the stronger sufficient condition \(\operatorname{Var}(m)\le8\delta\), proves the desired special covariance sign. These are conditions, not proved estimates for the macroscopic critical source.

If the covariance is strictly positive, then \(b^2>\delta\) and \(b^2\le A/9\); hence \(A>9\delta\). This verifies the strict necessary gate LC5. Passing this gate is not sufficient and requires subsequent evaluation or analysis of the actual b. Equality \(A=9\delta\) is still paid by the upper bound.

Whenever the sign at \(\theta=1/3\) is paid under any stated subclass or condition, the already proved lower signal combines as
\[
\delta\ge b_{1/3}^2\ge4A/81.
\]
This implication requires both A>0 and the stated operator-normalized aligned channel. It does not say A has a positive scale-independent lower bound. There is no deduction of a critical Binder floor just from these constants.

## 4. LC6–8: at most two observed coordinates, arbitrary strength

For distinct observed coordinates i,j, direct evaluation at \((q_i,q_j)=(+,+),(+,-),(-,+),(-,-)\) proves
\[
\tanh[\theta(aq_i+bq_j)]=c_iq_i+c_jq_j,
\quad c_i=(P+Q)/2,\quad c_j=(P-Q)/2,
\]
where \(P=\tanh[\theta(a+b)]\), \(Q=\tanh[\theta(a-b)]\). If the two labels coincide, their nonnegative coefficients combine into the one-coordinate case. Since \(|a-b|\le a+b\), monotonicity and oddness imply \(|Q|\le P\); therefore \(c_i,c_j\ge0\) and \(c_i+c_j=P\le1\). This is a pointwise identity on the cube, with no assumption that the physical q coordinates are independent.

The inherited LC7 deserves an explicit audit. For a single original coordinate q_k, flip symmetry makes it fair and gives
\[
E(m\mid q_k)=1,\quad E(d\mid q_k)=s_kq_k,
\quad E(fg\mid q_k)=1-\delta.
\]
The identity \(E(dq_k)=s_k\) follows by independence of the two original replicas. Pinning one q coordinate is a legal coordinate conditioning of the actual lattice-condition law. The original f remains increasing and g decreasing on the pinned slice, so its FKG covariance is nonpositive. The covariance is exactly \(s_k^2-\delta\), proving
\[
s_k^2\le\delta.
\]
Equivalently this is LD21 with the independently selected index concentrated at k and \(\lambda=1\). Thus the inheritance is legal and does not assume the still-unproved multi-coordinate logistic posterior FKG property.

Multiplying the exact two-coordinate expansion by d and taking the original expectation gives
\[
0\le b_\theta=c_is_i+c_js_j
\le\max(s_i,s_j)\le\sqrt\delta.
\]
This proves LC8 for every finite \(\theta\ge0\), all nonnegative coefficients, and arbitrary source support. An operator condition is not needed for this sign theorem itself. It is needed only when invoking the specific aligned lower signal to infer the 4/81 bound. Hiding an independently chosen index is justified by this explicit subconvex representation, not by a generic claim that hiding records preserves FKG.

The negative cubic Fourier coefficient at three equal positive observation coefficients is correctly identified: \([\tanh(3x)-3\tanh x]/4<0\). It marks failure of that particular nonnegative linear representation. It is not a three-coordinate positive-covariance counterexample. Under the operator condition and fixed strength 1/3, the trace argument below already pays every component with at most nine observed coordinates.

## 5. LC9–11: true component decomposition and trace cost

On a finite zero-field graph, the replicas and allocations split independently across true connected components. A component with identically zero source has \(C_B=0\), contributes zero to all source statistics, and is omitted. For every other component let \(p_B=C_B/C\).

The source sums have zero conditional mean within each component even after complete allocation is specified: simultaneous flip of both spins in that component fixes q and changes its spin sum's sign. Cross-component contributions to \(E(X^2\mid q)\) and \(E(XX'\mid q)\) therefore vanish. This gives the stronger explicit identities
\[
m=\sum_Bp_Bm_B,\qquad d=\sum_Bp_Bd_B.
\]
Original component independence and \(Em_B=1,Ed_B=0\) then give
\[
\delta=\sum_Bp_B^2\delta_B.
\]
The same identity follows by addition of fourth cumulants. For \(i\in B\), cross-component spin means vanish, so \(s_i=p_Bs_{B,i}\) and
\[
A=\sum_Bp_B^2A_B,\qquad
A_B=\sum_{i\in I\cap B}u_i^2s_{B,i}^2.
\]
LC7 applied to the normalized original source on B gives \(A_B\le\tau_B\delta_B\). This proves LC9; every term uses its own \(C_B\), rather than accidentally retaining the global denominator. Each \(\delta_B\ge0\).

Combining \(b_\theta^2\le\theta^2 A\) with this bound and subtracting the component expression for \(\delta\) gives exactly LC10:
\[
\operatorname{Cov}(f,g\mid Y=y)
\le\sum_Bp_B^2(\theta^2\tau_B-1)\delta_B.
\]
This does not assert that the posterior itself factors across components; original independence is all that was used. Since \(M_{ii}=u_i^2\le1\), at most nine observed coordinates per source-bearing component imply \(\tau_B\le9\). More generally, the weighted right-hand side being nonpositive suffices. The number of components and total observations can be arbitrarily large.

For \(\tau_*>0\), let \(\theta=\min\{1/3,1/\sqrt{\tau_*}\}\). Then \(\theta^2\tau_B\le1\), so the covariance is paid; also \(1-3\theta^2\ge2/3\). Hence
\[
\delta\ge b_\theta^2\ge\frac49\theta^2A
=\frac{4A}{9\max\{9,\tau_*\}},
\]
which is LC11. There is no dropped factor of 9. The package correctly notes that summing LC9 already gives the numerically stronger \(\delta\ge A/\tau_*\). Logistic rephrasing does not remove this trace cost, and an operator-norm bound is not a bound on the trace in a growing connected region.

If every source-bearing component has just one source site, \(X_B^2\) is constant. The preceding conditional decomposition gives \(m\equiv1\), even if there are many such independent components. Then \(Ed^2=\delta\), and every \(|h|\le1\) obeys \(|E(dh)|^2\le\delta\). Oddness is needed for the fair-output/covariance interpretation, not for that Cauchy bound itself. This verifies the final subclass stated in the package.

The component result is explicitly finite-graph. The single-/two-coordinate and tail results pass at finite I to the actual critical source interface described in LD. For fixed nonnegative summable source, spin sums converge uniformly under truncation, C stays bounded below by a fixed positive source portion, and conditional expectation is an \(L^\infty\) contraction. The finitely many s_i and positive A converge, with final strengths held fixed; the finite-cube statistic and logistic kernels therefore converge uniformly. This is fixed-source passage, with no source-scale-uniform restoration theorem.

## 6. Static screen audit and its strictly limited evidentiary role

The script enumerates finite spin weights \(\prod_e(1+t_e\sigma_i\sigma_j)\) with exact rational arithmetic. Every listed \(0<t_e<1\) makes each spin weight positive; the omitted cosh factors cancel on normalization. It computes original C, fourth moment and G, with
\[
\delta=(3C^2-EX^4)/(2C^2),\qquad s_i=(EX\sigma_i)^2/C.
\]
The normalization agrees with the source deficit throughout the paper, rather than the factor-two variant sometimes used elsewhere.

For each nonempty I, its uniform squared strength is the reciprocal of the largest row sum of the principal matrix \((G_{ij}^2)\). The Schur product theorem makes that matrix positive semidefinite; entrywise nonnegativity and the row-sum norm bound control its top eigenvalue. Thus the script enforces \(M\preceq I\) without a numerical eigensolver. It does not optimize nonuniform diagonal strengths.

The fixture/source loops account exactly for the recorded totals:

- Graphs: \(3\cdot5+1+1=17\).
- Sources: \(15\cdot4+4+6=70\).
- Observation sets: \(15\cdot4\cdot63+4\cdot255+6\cdot15=4890\).
- Original spin atoms, counted once per graph: \(15\cdot64+256+16=1232\).

The parsed saved records contain 70 entries, 17 graph labels, no gate pass, and maximum exact stored ratio \(1024000/857071\) at K3,3 with t=1/3, uniform source and all six observations. This checks the manuscript's transcription and the internal result aggregate; it is not a fresh reconstruction of every underlying spin sum.

The four-dimer calibration also has a short hand check. At t=1/3 each uniform-source dimer has variance 8/3 and fourth moment 32/3. Four independent copies give total \(C=32/3\) and \(\delta=3/16\). At each site \(s_i=1/6\), and full-observation squared strength is 9/10; consequently \(A=1/5\), so \(A/\delta=16/15\), matching the script assertion and saved result. This algebraic reconstruction required no program execution.

Crucially, the preservation supplement is essential: every connected component in every fixture has at most six vertices. The operator diagonal bound therefore already implies \(\tau_B\le6\), and LC9 proves \(A\le6\delta\) before any enumeration. None of the 4,890 sets can pass \(A>9\delta\). The screen does not probe the unpaid region and supplies no general-sign evidence beyond calibration. This remains true for nonuniform admissible strengths on those same fixtures.

The first unpaid region for the specified normalized channel must contain a source-bearing component with \(\tau_B>9\), hence at least ten observed coordinates, and must actually satisfy \(A>9\delta\). Neither condition is sufficient. The separate three-coordinate Fourier observation does not override this stronger necessary gate at strength 1/3.

Some screened subsets have A=0, such as observations entirely in a source-free dimer component. Those are legitimate zero-valued necessary-gate entries, but the normalized aligned statistic is undefined there. The zero-signal addendum excludes them from statements about that normalized channel (or permits the independent fair bit as a separate degenerate convention). No result or count needs changing, and no extra screening run is justified.

## 7. Late peer336 source and attribution boundary

After the stage-one files froze, the coordinator supplied these exact remote-main source caches at ref `2911734ca52016ba281a9bffcff7610f74f48825`. I read both completely and independently reconstructed their cached byte identities:

| Remote path under `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/` | Cache | Bytes | Git blob | SHA-256 |
|---|---|---:|---|---|
| `work/batch10-logistic-source-covariance.md` | `../batch23-peer336-LC.md` | 16613 | `0edc05aa54b570630add700f08c48fe1f7fea372` | `2790daebf75a00e3621ee14eaf165ef44d1c224a680c0045a66d2f135fe9df97` |
| `msg/batch10-logistic-source-review.md` | `../batch23-peer336-LC-review.md` | 11684 | `d78d37230d9e72af2e271f571205e5177d7d64e4` | `9413d8e2ef20216b6898c5f8df3d9def588569716c48fc63b000edd95dc2353b` |

The overlap is exact: this stage-one LC2 and peer B10 LC23 have the same all-strength upper bound \(b_\theta\le\theta\sqrt A\) and the same FKG tail proof. That result must be credited as a parallel independently derived result already present in peer336's published manuscript, not advertised as a new exclusive theorem of this unit. The one-coordinate inequality is also explicit in peer B10 LC6, though the earlier LD21 already provides the sufficient source for this package.

The two distinct uses of “two” must not be merged. This manuscript pays at most two **observed q coordinates** for every source, via the exact subconvex expansion. Peer B10 pays a **dominant source**, including every source supported on at most two spin sites, for every bounded odd observation. Either theorem can apply when the other does not. The source functions, not merely the graph sizes, distinguish their scopes. The component trace and even-variance sufficient conditions are not stated there as the same general theorems; this limited comparison is not an exhaustive repository priority search.

The peer's long-path result concerns \(h=\operatorname{sign}d\), or a strong logistic function of the nonlinear d, and proves positivity of the source covariance on a genuine finite model. Its own LC23–25 show that its stated weak aligned linear channel remains paid. Thus it neither contradicts the present two-observation/trace subclasses nor settles the general weak aligned channel. I read that proof and its review for this scope distinction, without claiming to have newly audited the entire earlier chain-calibration dependency or to add another independent vote to that separate limit theorem.

## 8. Final package binding and verdict

The author subsequently froze `post-freeze-peer336-attribution.md`: 11038 bytes, 103 LF and zero CR; Git blob `bace3bf2cccf636a2647af8891e590cb15e622f3`; SHA-256 `4131ef3b304488bbaf912e27b0daedd783d09ca5ddb3cea5e17fb2e06755959d`. I read that entire final byte sequence, checked its identities and source/own-file transcription, and accepted its attribution and zero-signal scope statements. It must accompany the two original prose files when reporting this package's current result. The original manuscript, preservation note, script and saved result retain the identities in Section 1. The addendum introduces no mathematical claim requiring a new program execution.

The reviewer requested only explicit late-source attribution and clarification of the screened A=0 degeneracies, supplied by the separately frozen addendum rather than edits to the original frozen files. No mathematical revision of LC1–11 was required.

**PASS**, with the two original files and the final addendum read as one package. The established conclusions are exact finite/fixed-source covariance subclasses, conditional even-variance control, the trace-cost budget, and a correctly bounded calibration record. The general aligned logistic sign, a scale-uniform positive A or fourth deficit at the actual three-dimensional critical Gaussian sources, fixed-pure-power full-mesh field uniqueness, and full conformal covariance remain unresolved. This review contains no new mathematical program execution and no claim that the already-paid finite screen supplies evidence on the missing general sign.
