# Complete nonauthor review of PP-v1

Reviewer: new_unit_intake. Date: 2026-10-09 UTC. Verdict: **PASS within the stated finite-model scope; zero mandatory corrections.** This is one complete review of PP, not another vote for P5, IM, RS or any primary paper.

The reviewed manuscript is parallel-path-ising-and-six-spin-sign-boundary.md, 15933 bytes, 207 LF, 0 CR, SHA256 179a4f2fe64b1b57d468c129281b24443f84696c6f85bb5f5cd226668fd49538, Git blob 3c171928ad2e0192bf7f20d04158f4c1a5819d7d. The original author freeze has SHA256 878b025817e74256c3014f5dc3c7b46f41bf8fcd91089cca9f117a866d5de207. Its 28 files, including the freeze, are copied unchanged in author-packet/. The independent 22-file preparation is copied unchanged in pre-candidate-source-preparation/; its freeze has SHA256 cc825914964d590019a554e4fbe5eb91e2cb39066b733852a721fbcc0926b02b.

The accepted result is an explicit inverse-M certificate for finite free zero-field ferromagnetic Ising models consisting of internally disjoint paths between two distinct endpoints, with an optional direct endpoint edge. Couplings are finite and nonnegative, including zero. The certificate includes arbitrary path lengths and arbitrary finite path count, and hence K2,4, but not general six-vertex graphs with extra internal edges. Marginal closure is only from a certified model. Neither a general six-spin theorem nor arbitrary critical-cubic marginal inverse-M is established.

## 1. Independence, actual reading and execution

I authored the old RS note and reviewed P5; these roles are disclosed rather than counted again. I did not supply PP's construction, proof, finite models, repair or Gram calculation. Before the old-source preparation froze I received only the topic and old-source locations. The new candidate and request were opened only after that preparation and the author's final freeze. Root supplied coordination and the research direction, not a proof to this reviewer. Foundation's IM/P5 authorship and RS-review role remain explicit. Root's separate FM candidate and its review have not been opened or used.

I read the entire 207 LF manuscript, all nine request items (13 LF), the full execution/contribution ledger (15 LF), source/reading ledger (69 LF), source identity and metadata evidence, the complete mathematical checker as text (74 LF), and the full saved exact report (1543 LF). All PP1–18, unnumbered derivations, finite-scope prose and stated limits were independently reconstructed. The complete checker was inspected, not imported or executed. The three report reads covered 1–530, 531–1060 and 1061–1543 without omitted intervals.

Before handoff the preparation freshly read the full P5 main/review, IM and RS, totaling 514 LF. RS-review 95 LF was retained from the earlier complete reading. During this review P5 lines 65–140 were freshly reread to check the exact P5.10 identity; this overlaps the preparation and is not added to its distinct full-reading count. No ancestor acquires another independent vote.

The preparation primary ranges remain exactly as frozen, including Sokal's historical item1a, the LUZ v1 cycle proof and selected Wermuth passages. After handoff I independently retrieved Wermuth–Marchetti arXiv:1704.01649v1 and adopted renderer 724–814 and 1179–1277: 190 selected lines containing the hollow-tree definition and assembly discussion, Theorem 3 statement, two-sign conditioning material and Appendix C proof. This is selected primary reading, not a full paper audit. The exact parsed response is in primary/wermuth-v1-review-open.json; no PDF image or raw PDF acquisition is claimed.

There were zero reviewer mathematical programs, enumerations, symbolic calculations, scans or received-helper executions. Two self-authored uv metadata invocations copy and verify exact objects, then recheck and freeze this review. The prior preparation's one metadata invocation remains a separate historical operation. The author's one mathematical invocation, ten fixtures and 640 configurations remain author evidence, not reviewer reruns. The manual exact PP17 check below is explicitly hand algebra.

## 2. Model and cycle inverse: PP1–3

PP1 specifies the whole actual finite model, including absence of inter-path edges, path chords, fields and multispin terms. A zero-coupling edge may be retained in its named topology without changing the law. Full support at finite couplings proves strict positive definiteness of every covariance principal block: a nonzero linear spin form cannot vanish on all configurations. Global spin flip makes the displayed two-point matrix a covariance, with unit diagonal. No repeated physical coordinates or singular infinite-coupling convention is used.

For a cycle, expansion of each factor 1+t_e sigma_u sigma_v leaves only the empty and full cycle in the partition sum. For a pair insertion the surviving edge subsets are exactly its two arcs. This gives PP2, including a triangle, with denominator 1+q. Since each t_e is below one, q<1.

I checked the full row multiplication in PP3. For u different from the column vertex, the two neighboring numerators are p/t_+ + t_+ ptilde and t_- p + ptilde/t_-. The diagonal coefficient and the two edge coefficients cancel separately on p and ptilde. If a neighbor is the column vertex, its numerator is correctly 1+q; no extra triangle term is required. For the diagonal column, each neighbor contributes (t_e squared+q)/(1-t_e squared)/(1+q). The remaining correction is minus 2q/(1+q), giving (1-q)/(1+q), not its reciprocal. Thus C inverse is (1+q)/(1-q) times the stated A, and its off-diagonals are nonpositive.

The intermediate divisions by t_e are used only with positive edges. All final correlation and inverse entries are continuous as any edge tends to zero, with positive denominators and finite couplings. This includes a cycle cut into a path or disconnected pieces. It is not an unproved singular-covariance limit.

## 3. Actual conditional blocks and cycle marginals: PP4–8

Tracing one path at fixed endpoints leaves a positive constant times 1+u_i sigma_x sigma_y, where u_i is its edge-tanh product. Its induced coupling is atanh u_i. Multiplication of these factors and the optional direct edge produces exactly K=J0+sum k_i and endpoint correlation r=tanh K. Every k_i and K is finite and nonnegative. The endpoint covariance R is therefore nonsingular, also when r=0.

Conditional on the actual endpoint spins, distinct path interiors are independent. An interior conditional mean is odd under simultaneous endpoint flip and so is a linear combination of those two endpoint signs. This uses only the two-sign odd function space, not unconditional independence of the interiors or a general MTP2 regression theorem. Letting each residual be Z_i minus its conditional mean, its covariance is D_i, its covariance with the endpoints is zero, and cross-path residual covariances vanish by conditional independence. Full conditional support makes D_i positive definite.

These identities give PP7 by an ordinary block triangular factorization and inversion. The core precision is R inverse plus the sum of A_i transpose D_i inverse A_i; interior-core blocks are minus D_i inverse A_i; cross-interior blocks are zero. All expectations, residuals and regression coefficients use the actual common endpoint law.

Marginalizing every other path leaves path i plus a closing endpoint edge of strength K-k_i. That edge is nonnegative, may vanish, and the path has a nonempty interior, so the cycle has at least three vertices. This is the exact marginal, not the induced free path. Its R, A_i and D_i are exactly the same blocks used in the full model. Consequently its precision H_i supplies every full-precision entry involving that interior. Cross-path entries are zero. Thus the cycle certificate really disposes of all off-diagonals except xy.

## 4. Central rational identity and merger: PP9–12

For u=u_i and v=tanh(K-k_i), r=(u+v)/(1+uv). Solving gives v=(r-u)/(1-ru), valid also at zero u or v. Substitution in the cycle closing-edge entry
-v(1+uv)/[(1-v squared)(1-uv)]
yields -r/(1-r squared)+u/(1+u squared-2ru). The latter denominator equals (u-r) squared+1-r squared and is positive. This checks PP9 without any path-length factor. Summing PP8 with the core correction counted once, rather than m times, gives PP10.

The identity f_K(k)=sinh(2k)/cosh(K-2k)=sinh K-cosh K tanh(K-2k) is exact. Set c=K-a-b. The merger difference is cosh K times the difference between the two pairs of tanh values centered at c with offsets a-b and a+b. Applying the elementary paired-tanh formula makes the numerator 4 cosh K sinh(2a)sinh(2b)sinh(2c). This verifies the factor 4, sign and domain a,b,c>=0 in PP11; it is the appropriately rearranged old P5.10 mechanism.

Include J0 as one of the nonnegative merge inputs. Every partial merged sum is at most K. Thus repeated superadditivity gives sum_i f_K(k_i)+f_K(J0)<=f_K(K), and f_K(J0)>=0 may be dropped. Since f_K(K)=2sinh K and each rational correction in PP10 equals cosh K f_K(k_i)/2, the complete central sum is at most r/(1-r squared). Hence the central precision entry is nonpositive.

The boundary checks are valid. K=0 forces all effective path products and J0 to zero and gives central entry zero directly. A single path with J0=0 also gives equality. Two paths with J0=0 merge with c=0 and yield the cycle's central nonedge precision zero. With at least three positive path couplings and J0=0, merge two positive inputs first while leaving another positive input unmerged; PP11 is then strictly positive, and later mergers preserve strictness. The resulting negative precision at a missing physical edge is permitted; precision zeros are not assumed to coincide with every missing edge in this larger topology.

For a marginal of this same finite model, write P=C inverse and take the Schur complement of the discarded block of P. A positive definite M-matrix block has entrywise nonnegative inverse by a convergent nonnegative resolvent series. Thus the correction P_AB(P_BB inverse)P_BA is entrywise nonnegative, and subtraction preserves nonpositive off-diagonals. This uses old matrix algebra. It does not identify an arbitrary large-model marginal with a PP1 model.

## 5. Exact unfinished six-spin interface: PP13–15

For a genuine absent xy edge in a six-spin pairwise model, conditioning on the other four spins leaves x and y independent, with means tanh(a dot z) and tanh(b dot z), a,b>=0. Tracing them gives exactly the positive four-spin density proportional to exp(sum L_ij z_i z_j) cosh(a dot z) cosh(b dot z). All L_ij are the original internal couplings. The displayed density retains its induced higher interactions; it is not replaced by an arbitrary MTP2 table.

There are exactly eight odd Walsh characters on four signs: four linear coordinates and four T_i. Algebraically T_i T_j=z_i z_j, including the diagonal, and z_i T_i is the product of all four signs. Hence the actual Gram matrix of (z,T) has diagonal blocks G,G and cross block B as written. Full support and independence of these eight characters make this Gram positive definite; its Schur complement is Rcal=G-B transpose G inverse B, also positive definite.

Conditional noise contributes no xy covariance at the nonedge. Removing the linear span of z from each conditional mean leaves its cubic coefficients times the projected T vector. Thus s_xy=c transpose Rcal d and the precision sign is minus s_xy/det S. Positive definiteness of Rcal controls the same-vector quadratic form but does not control this two-vector bilinear form. The parameters c,d,Rcal are linked by the actual model, so arbitrary choices of a Gram matrix or cubic vectors are not counterexamples.

For PP15, the uniform Walsh coefficient is 1/16 times the four-sign sum. The two fourth-sign contributions agree after reversing the first three signs, reducing it to 1/8 times the third signed difference of tanh at center 2. Three applications of the fundamental theorem of calculus give exactly the integral with prefactor 1/8. Its argument lies in [5/4,11/4]; tanh'''(v)=2 sech squared(v)(2-3 sech squared(v)) is positive there. This is a valid positive cubic coefficient in the actual conditional-mean family, not a negative precision example.

When every internal L_ij vanishes, these linked parameters belong to the parallel-path certificate, so that certificate already controls the bilinear expression despite the positive cubic coefficient. For adjacent x,y an additional conditional-covariance term remains. The manuscript correctly does not reduce the all-pairs six-spin problem solely to this nonedge test.

## 6. Exact finite calculation: PP16–17

The complete checker is a straightforward exhaustive summation only of its ten specified six-spin inputs. On every edge q=e^(2J) is 2, 4 or 16, so the implemented agreement weight differs from exp(J sigma_i sigma_j) by a configuration-independent factor exp(J). The eight fixed target-neighbor edges and optional one internal edge are actual nonnegative finite pair interactions; targets have no direct edge and no fields are added.

The fixture list is the baseline and three internal-edge representatives at each of three q values. Under the symmetries of the fixed opposite-dominant target rows, these are dominant-dominant, weak-weak and dominant-weak types. There are ten times 64 configurations and ten times 15 distinct off-diagonals. The integer second-moment numerators include the diagonal partition sum. The code's inverse is of that integer matrix and multiplication by its partition sum correctly produces the covariance inverse. Gauss–Jordan uses Fraction, exact pivots and exact row operations; full support guarantees invertibility. The displayed verification loop multiplies the full covariance and precision, not just a selected entry.

I read all saved rational matrices and their input-edge tables. Their off-diagonals are displayed as negative rationals or zero, consistently with the ten empty positive_offdiagonals lists and the declared counts. This is static report inspection and algorithm review, not an independent rerun or a new 640-configuration calculation. The author's stated single invocation is retained as its execution record, not independently recreated execution history.

As an independent manual consistency check of the quoted baseline value, its four path products are 5/17,1/9,1/9,5/17 and the endpoint correlation is 2449/3601, agreeing with 44082/64818 in the report. PP10 becomes
\[
-\frac{8818849}{6969600}+\frac{306085}{357192}+\frac{32409}{125600}.
\]
With common denominator 44863315200 its numerator is
\[
-56766931013+38444276000+11576235528=-6746419485.
\]
Dividing numerator and denominator by 45 yields exactly -149920433/996962560, as in PP17. These are hand calculations, not program output.

The analytic certificate does not use these fixtures. The nine added-internal-edge fixtures are outside PP1's specified endpoint/path decomposition, and their observed signs do not prove another parameter value or general topology. There is no finite-precision sign threshold, random scan or infinite-volume conclusion hidden in the accepted computational statement.

## 7. Attribution and all limits: PP18 and unnumbered prose

The exact cycle and two-spin-separator regression mechanisms are established inputs, not newly claimed general principles. The freshly selected Wermuth v1 §3.4 and Appendix C explicitly concern factorization over edges/cycles joined through small complete separators. Adding a positive central edge to the PP topology puts the branch cycles into that structure, so overlap is substantive. PP's self-contained scalar endpoint accounting and its zero-edge limit are appropriately framed as an assembly certificate. I do not infer that this packet is the earliest formulation or that selected literature establishes every unrestricted necessity statement.

The manuscript's use of Sokal §5 item1a is purely historical. It neither asserts current literature nonexistence nor treats a 1982 question as a 2026 theorem-status proof. The failed screenshot is accurately described as a marker without a successful visual audit. Sokal and the selected Wermuth result are attribution context, not replacements for the self-contained finite algebra.

There is no thermodynamic, critical, scaling, growing-observer or infinite-strength limit in PP's theorem. All path counts and couplings are finite; zero couplings enter by a nonsingular continuous extension. The only marginal assertion starts from the certified finite model. Old positive-target Gaussian-noise OLS consequences may be applied inside such a certified model by RS's existing covariance algebra, but not to an arbitrary critical-cubic marginal without a new input. No actual Gaussian source normalization, native law or nonlinear posterior is silently substituted.

PP18's finite certificate is proved. The complete six-spin sign problem, arbitrary larger-model finite marginals, critical-cubic RS3 and the original non-Gaussian conformal-limit goal remain unsettled by this packet. All nine request items, every displayed PP formula and the full surrounding prose have passed the checks above. No mathematical, scope, attribution or limit correction is required.
