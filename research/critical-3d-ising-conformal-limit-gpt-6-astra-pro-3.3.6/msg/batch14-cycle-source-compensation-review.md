# B14 complete nonparticipant review: source compensation and the exact cycle correction

Unit: **Ising 3.3.6**. Reviewer: B14 spatial contributor. Date: 2026-10-09 UTC.

**Verdict: PASS for the complete frozen manuscript, CC1–CC32 and Sections 1–8, within its explicitly finite and conditional scopes. No mathematical revision is requested.** The arbitrary-cycle strengthened inequality is not proved. The matching source counterterm, its exact block assembly, the retained forest/represented-class margin, the finite-cycle fourth-deficit identity, the coupled residual reduction, and the exact failure of the separate loop-bracket sign are proved.

Reviewed main: [batch14-cycle-source-compensation.md](../work/batch14-cycle-source-compensation.md), **26026 UTF-8 bytes**, SHA-256
`5ab03b12c53fa79d04282f6b18854ff1e8be890e8f21969bb086e0f47216b511`.

The reviewer did not participate in forming CC. The spatial field-coupling manuscript was developed and frozen separately before this review began. The parent assigned the completed CC freeze and its intended scope; it did not supply a new CC derivation to the reviewer. No author file was edited. Reading and reconstructing previously accepted dependencies does not create new ancestor review votes.

## 1. Complete reading, exact dependencies, and primary boundary

The complete CC main, its complete source index, both new numerical programs and both saved result files were read. Every CC equation and each unnumbered proof step is covered below. The main hash matches the parent's announced freeze.

The following frozen local inputs were checked against their byte counts, SHA-256 values, and Git blob identities recorded in the author's index:

| Input | Actual reading in this review | Main SHA-256 | Complete review SHA-256 |
|---|---|---|---|
| CQ, B13 positive cactus charge | Complete main and complete review; an aggregate-output truncation at their boundary was recovered by separately reading the entire missing main tail and review beginning | `9687cbca1ecfeb94950f7ca9310142e03aaa285d9a0e4d661144d3a17dd8489e` | `e209faff53b35d4d0680428254e7327f92ed6b9f6e3b6e90e37cb020f2055583` |
| AO, B12 articulation identities | Complete main and complete review | `7bdc4aa81ff59431ab80a430fb168da7325311b5997d66d708e1d8e7b12745f0` | `055653f7c92cdc94967c988862d13dc3c96e440b9e37b8c9dbf3d10ac58c0baa` |
| LF, B11 forest budget | Complete main and complete review, including the finite-path identity and positive local remainder actually used by CC | `109a26e0f3912989f2551167100f9eae3453a712ba91c834b52401774d028fd3` | `067ea99afee7c7930be34da912999d3b887a02ad5a2815390edae5a195b75844` |
| TP, B13 two-terminal source | Main Section 3 and its complete heterogeneous GHS reduction; review Sections 1 and 3. The rest was not newly read and no TP posterior statement is adopted | `22b5fe857aa35153d000355507bd58bf3945f6fbe0bdbc0f9dc368a71aa7873b` | `e0f84401b1f3a54df24f3a6b8c82c1ee90a49ceda602b3123d57baf0e5d29fd0` |

UC's recorded main identity was checked, but its body and review were not newly read. Its constant 32 is not a premise of CC. Likewise the earlier VO optimization proof need not be newly imported: the CC use of the obstacle and linear optima follows from the fully read CQ charge theorem, elementary SPD Cauchy–Schwarz, and the explicit obstacle energy increment.

The peer CT main and its entire original review were read from the byte-exact
[B13 peer archive](../input/batch13-cycle-peer-intake.json), repository ref
`ed22ecdeca7b5bc0ad36ad5cde4c2b12efe612e0`:

| Peer 3.3.4 body | Bytes | SHA-256 | Git blob |
|---|---:|---|---|
| `work/cactus-linear-source-budget-batch25.md` | 21487 | `0c5fed8bbe45428b93bb50a33cd1f5ecef2cd2e3e2fd9412583cebd3d98d2d93` | `8fc34f1b84cbc09f872e705f877611a3e28d4d90` |
| `work/review-cactus-linear-source-budget-batch25.md` | 16439 | `88f0d4ffb33a2bb6d455061752a89a3fa3931b6e7dccd7616f472809f4936485` | `6efccc0fe92c6f2b2fee877c9b0c9f0d4fc44eae` |

Both embedded contents reproduce their advertised Git blobs, lengths and SHA-256 hashes. The enclosing archive is 86720 bytes with SHA-256
`6a3ad26350ba863e734e206125009321d445e6879586bc019a1cc115b6cced88`.
Its separate peer B26/B27 report bodies were not read or adopted for this review.

The precise finite classical GHS statement was directly checked in
[Dembo–Montanari, arXiv:0804.4726v3, Section 3](https://arxiv.org/html/0804.4726v3#S3), model (16), Theorem 3.2 and (17), including the explicit permission for repeated vertices and the vertex-dependent nonnegative fields. The retrieval was `turn238view0`, displayed lines 191–207. The original GHS publisher proof was not newly read, and no tree-limit theorem from Dembo–Montanari is used. The heterogeneous extension is the finite reduction checked below.

## 2. CC1–CC3: finite support, the original source, and the GHS margin

Finite couplings give positive mass to every spin configuration. For two independent zero-field replicas, their overlap has mean zero and full support, so its covariance is exactly \(c_{ij}=G_{ij}^2\). A linear form with zero second moment would vanish on every overlap sign pattern, forcing all coefficients to vanish. Thus every nonempty principal overlap covariance is SPD. This justifies each finite inverse without any claimed uniform lower eigenvalue.

The full nonnegative source is retained when the observation window is smaller than its support. Zero source causes no problem before normalization: \(F,p,C,K,D_0,\mathcal E\) all vanish. For a nonzero source, full spin support gives \(C>0\).

For CC3, fix \(i\) and condition on \(\sigma_i=+1\). By zero-field spin flip,
\[
 E^{i+}X=E(X\sigma_i)=F_i,\quad
 E^{i+}X^2=EX^2=C,\quad
 E^{i+}X^3=E(X^3\sigma_i).
\]
The remaining Ising spins have finite nonnegative pair couplings and nonnegative fields generated by the positive pin. The constant \(w_i\) in the pinned source does not affect its third cumulant. GHS, summed over its three nonnegative source coefficients, therefore gives
\[
 E(X^3\sigma_i)-3F_iC+2F_i^3\leq0.
\]
The finite repeated-label statement is essential for this summation and is present in the cited theorem. Multiplication by \(w_i\) and summation give
\[
 EX^4-3C\sum_iw_iF_i+2\sum_iw_iF_i^3
 =EX^4-3C^2+2D_0\leq0.
\]
Hence \(K=(3C^2-EX^4)/2\geq D_0\geq0\), with the correct factor one in front of \(D_0\).

The homogeneous-edge statement in the primary reference is sufficient after the TP reduction. For \(b>0\), choose \(\beta_b\) with
\(\operatorname{atanh}(\tanh^2\beta_b)=b\).
A single new zero-field spin on a two-edge path yields
\[
 \sum_{z=\pm1}e^{\beta_bz(s_i+s_j)}
 =2\cosh^2\beta_b[1+\tanh^2\beta_b\,s_is_j],
\]
so its exact effective coupling is \(b\). Using
\(\lfloor J_{ij}/b\rfloor\) internally disjoint such paths realizes
\(\lfloor J_{ij}/b\rfloor b\) between each original pair. All expanded edges have the same strength; all original nonnegative fields stay in place; new fields are zero. Apply the finite theorem on each expanded graph and let \(b\downarrow0\). The finitely many original-spin moments are continuous in their effective couplings. Their third cumulants converge, proving precisely the heterogeneous version used by CC. High expanded degrees and a growing number of auxiliary vertices introduce no thermodynamic assumption.

The separate cactus sign \(\mathcal E-D_0\geq0\) comes from the credited CQ square-kernel charge decomposition, not from GHS. CC correctly distinguishes the two origins.

## 3. CC4–CC9: the common counterterm and arbitrary block assembly

In a connected component with an edge, the block-incidence graph with all original vertices retained as nodes is a tree. For a fixed vertex \(i\), its incident-block branches partition every other original vertex. Thus
\[
 F_i=w_i+\sum_{B\ni i}\mu_{i,B}
\]
is an exact partition of the original response, without counting a source twice.

When the exterior of a fixed block \(B\) is summed at its attachment signs, each exterior branch contributes a spin-flip-invariant partition factor at its one attachment. Therefore the marginal on \(B\) is its isolated free zero-field block law. Conditional means of the exterior sources are linear in their attachment spins, giving precisely the nonnegative effective weights
\[
 v_i^B=F_i-\mu_{i,B}
 =w_i+\sum_{B'\ni i,\ B'\neq B}\mu_{i,B'}.
\]
Their response on \(B\) is exactly the original \(F_i\). These statements hold for general finite blocks, not only cycles and edges.

Summing the effective weights at a fixed vertex gives
\[
 \sum_{B\ni i}v_i^B
 =d_iF_i-\sum_{B\ni i}\mu_{i,B}
 =w_i+(d_i-1)F_i.
\]
This proves CC6. Since every block response is the same \(F_i\), multiplication by \(F_i^3\) and summation yield
\[
 \sum_BD_{0,B}=D_0+\sum_i(d_i-1)F_i^4,
\]
which is exactly CC8 with the stated sign and multiplicity.

The other two counterterms can also be reconstructed directly. Across an articulation \(v\), conditional independence and spin flip give
\(G_{xy}=G_{xv}G_{vy}\), hence the overlap cross covariance is \(ur^T\) with pivot variance one. Its Schur complement at \(v\) is a direct sum. Completing the precision quadratic form proves the energy sum minus \(p_v^2=F_v^4\), with no inverse sign assumption.

For the fourth deficit, write the two sides in the form
\(X=\eta(F_v+Z_L+Z_R)\), with \(\eta\) a fair sign independent of the two independent centered relative-source variables. A direct fourth-moment expansion gives
\[
 -\tfrac12\kappa_4(\eta(\mu+Z))
 =\mu^4-2\mu EZ^3-\tfrac12\kappa_4(Z).
\]
Third moments and fourth cumulants of the independent centered terms add, so the two effective block deficits sum to the full deficit plus \(F_v^4\). This reproduces AO's exact source and precision identities in the new use.

Iterating leaf-block elimination gives each articulation exactly \(d_i-1\) subtractions. The source weights induced on any eventual block coincide with the response projection above; no block variance replaces the original variance. Thus CC7 is correct, and subtracting CC8 from each of its two lines proves the counterterm-free assembly CC9.

Disconnected components are independent, so fourth cumulants, precision energies and \(D_0\) add before normalization. An isolated vertex has \(K=\mathcal E=D_0=w_i^4\), and source-free components contribute zero. This verifies all degenerate cases in Section 2. The identities on arbitrary finite blocks are stronger in scope than the cactus-specific signs, and CC keeps that distinction.

## 4. CC10–CC13: exactly the conditional transfer that is proved

Assume the same \(0<\eta\leq1/2\) inequality on each actual cycle block and its actual effective nonnegative source. Bridge edges obey it at \(\eta=1/2\); since their \(\mathcal E_B-D_{0,B}\) is nonnegative, they also obey it for every smaller positive \(\eta\). Summing CC9 gives
\[
 K-D_0\geq\eta(\mathcal E-D_0),
\]
or \(K\geq\eta\mathcal E+(1-\eta)D_0\). No factor depending on the number or arrangement of cycle blocks appears.

For a window \(I\), write the inverse energy using the SPD Schur complement of \(c_I\). It is \(\mathcal E_I\) plus a nonnegative quadratic form in the omitted response residual. Thus \(\mathcal E_I\leq\mathcal E\) for the same full source, whether or not its precision charge is positive. Empty \(I\) uses the stated zero convention.

On the actual cactus, CQ separately proves \(c_I^{-1}p_I\geq0\). Then for \(h\geq0\),
\[
 (p_I+h)^Tc_I^{-1}(p_I+h)-p_I^Tc_I^{-1}p_I
 =2h^Tc_I^{-1}p_I+h^Tc_I^{-1}h\geq0.
\]
The physical vector is therefore the obstacle minimizer. SPD Cauchy–Schwarz gives the signed linear optimum, whose maximizing charge is already nonnegative. Division by the one original \(C^2>0\) proves CC12 and its two linear interpretations.

The choice \(\eta=1/2\) gives precisely CC13. Its rewrite
\(\mathcal E_B-K_B\leq(\mathcal E_B-D_{0,B})/2\) is algebraically equivalent. The old AO obstruction subtracts one selected \(F_v^4\), whose residual does not equal the new full \(D_0\) residual. It therefore does not refute this conditional criterion.

There is no unconditional assertion of CC10 or CC13 on all cycle blocks. The full critical cubic graph is not in this finite cactus class in any case.

## 5. CC14–CC18: a retained margin, with the represented class unchanged

For a single edge the complete LF formulas give
\[
 \mathcal E-K=4t^2d\alpha^2\beta^2,\qquad
 \mathcal E-D_0=td\alpha\beta[(1+t^2)(\alpha^2+\beta^2)+4t\alpha\beta].
\]
These are unnormalized physical source formulas. If \(\alpha\beta=0\), both displayed residuals vanish. Otherwise their quotient is CC15; applying
\(\alpha^2+\beta^2\geq2\alpha\beta\) gives
\(2t/(1+t)^2\leq1/2\).
At equal positive source amplitudes and \(t\uparrow1\), that ratio tends to \(1/2\). This proves the stated local sharpness and does not establish sharpness of the different unanchored forest constant.

Subtracting twice the first residual from the second gives
\[
 2K-\mathcal E-D_0
 =td\alpha\beta[
  (1+t^2)(\alpha-\beta)^2+2(1-t)^2\alpha\beta]\geq0.
\]
The exact \(D_0\) assembly then proves the full forest inequality, and the window projection inequality gives CC17. Equivalently, this is the positive \(D_0\) term already present in LF16 retained in the final inequality. CC correctly credits that underlying local remainder.

The passage through an exact finite forest representation is valid only if all source and observed spins remain and hidden spins receive zero source. Under that condition \(X\), all its moments, every \(F_i\) at a source vertex, and therefore \(D_0=\sum_iw_iF_i^3\) are unchanged. The original window covariance and response are also unchanged. Its energy is at most the full representing-forest energy, so the stronger \(D_0\) margin survives.

The credited CT representation has exactly these properties. For a positive triangle, the three high-temperature correlation formulas have denominator \(1+abc\). Direct subtraction yields
\[
 \gamma_{23}-\gamma_{12}\gamma_{13}
 =c(1-a^2)(1-b^2)/(1+abc)^2>0,
\]
and permutations give \(0<x_i<1\) for the star tangents. The three pair correlations and global spin flip determine the entire law on three signs. Equality of the normalized leaf law implies a pointwise Boltzmann-factor identity up to a constant independent of the three signs, so it can be glued into the surrounding graph. Private stars replacing triangle blocks give an actual forest.

For longer cycles, the marked set is the union of the entire source support and all observed vertices. The minimal connecting subtree in the block-incidence forest defines the ports. First remove unmarked exterior branches, whose partition factor is constant at their single attachment. Do not remove nonports inside an active cycle at this stage. Next sum unmarked arc interiors, obtaining finite effective edges. Two ports give parallel edges that combine; three ports give a positive triangle and then a hidden star. Every source and observed spin survives jointly. Components with one marked vertex reduce to that fair spin, while source-free observed components simply have zero response.

Thus CT's exact full-source/observer port hypothesis, including the zero-edge deletion convention, is maintained. CC18 retains the old graph class and old constant two while adding the preserved \(D_0/C^2\) margin. It does not extend that representation to an arbitrary long cycle with a full source.

## 6. CC19–CC26: physical normalization and the local periodic algebra

Every use of \(\mathsf Q_r\) in this section has the admissible range \(0<r_i<1\), namely \(r=t\) or \(r=t^2\), as in the credited CQ definition. The positive quadratic form and its SPD conclusion are used on this range.

Expanding it gives diagonal
\(1+r_{i-1}^2/(1-r_{i-1}^2)+r_i^2/(1-r_i^2)\) and adjacent off-diagonal
\(-r_i/(1-r_i^2)\). Its nullspace is trivial because the zero-energy recurrence has product strictly below one. This includes the triangle: its three edges are distinct.

CQ's inverse has two arc products divided by \(1-\prod r_i\). Combining it with the physical cycle expansion,
\[
 G_{ij}=(A_{ij}+B_{ij})/(1+P),
\]
gives \(G=kH_0^{-1}\). Squaring the two arc terms gives
\[
 c=kL_0^{-1}+\frac{2P}{(1+P)^2}\mathbf1\mathbf1^T,
\]
including its physical unit diagonal. Since
\(2P/(1+P)^2=(1-k^2)/2\), the rank-one inverse is precisely CC21, with outer factor \(1/k\) and denominator \(k+\beta D\). The row-sum formula for \(b_i\) is positive on the stated range, so every displayed denominator is positive.

The amplitudes in CC22 are nonnegative by a finite GKS argument that includes repeated indices:
\[
 G_{ix}-G_{i,i+1}G_{i+1,x}\geq0.
\]
Sum against \(w_x\geq0\), and use \(G_{i,i+1}\geq t_i\), to get
\(F_i\geq t_iF_{i+1}\); reverse the endpoints for the other amplitude. This does not identify them with the physical source of a cut cycle.

The key periodic algebra can be checked locally without assuming a tree. Since \(H_0F=kw\), the contribution of an incident edge \(ij\) with tangent \(t\) to
\((L_0p)_i-F_i(H_0F)_i\) is
\[
 \frac{t}{1-t^4}
 \big[(1+t^2)F_iF_j-t(F_i^2+F_j^2)\big]
 =td\,\alpha\zeta.
\]
Here
\(\alpha=(F_i-tF_j)/(1-t^2)\) and
\(\zeta=(F_j-tF_i)/(1-t^2)\).
Summing these edge terms gives
\[
 (L_0p)_i=kw_iF_i+\sum_{j\sim i}td\,\alpha\zeta.
\]
Multiplication by \(p_i=F_i^2\) and summation prove
\(E_0=kD_0+T\), with exactly one factor \(k\).

The identity
\(F_i=\alpha+t\zeta\), \(F_j=t\alpha+\zeta\) then yields
\[
 T-2Q_0
 =\sum_i t_id_i\alpha_i\zeta_i[
   (1+t_i^2)(\alpha_i-\zeta_i)^2+
   2(1-t_i)^2\alpha_i\zeta_i]\geq0.
\]
This verifies CC25, including the factor two multiplying \(Q_0\).

Finally CC21 minus \(D_0\), followed by CC24, is exactly CC26. Its final sign is the physical CQ charge theorem. Dropping the negative rank-one term would not preserve an equality or yield the sharp comparison sought here; the author does not drop it.

## 7. CC27–CC28: complete reconstruction of the finite transfer identity

The matrix product is the actual finite cycle partition function. Each \(A_i(h)\) attaches the field \(hw_i\) to site \(i\) and its outgoing edge interaction. Taking the trace closes the original cycle. Its determinant is the product of the positive, field-independent edge determinants.

At \(h=0\), the edge transfer matrices share the two vectors \((1,1)\) and \((1,-1)\), giving eigenvalues
\(\prod_i2\cosh J_i\) and \(\prod_i2\sinh J_i\), with ratio \(P\in(0,1)\).
Their separation gives analytic eigenvalues in a small complex neighborhood of zero. They are real, positive and distinct for sufficiently small real \(h\). Global spin flip conjugates \(A(h)\) to \(A(-h)\), so its trace and the selected
\[
 L(h)=\tfrac12\log(\lambda_+(h)/\lambda_-(h))
\]
are even. Since their product is the constant determinant,
\[
 Z_{\rm cyc}(h)=2\sqrt{\mathfrak d}\cosh L(h),
 \qquad \tanh L(0)=k.
\]

The open-path identity also has the correct endpoint factor. In
\(\mathbf1^TA(h)^N\mathbf1\), the last \(T_n\) edge matrix acts on the all-ones vector as multiplication by \(2\cosh J_n\). Removing that otherwise unused final edge leaves exactly the free path on \(nN\) vertices with its repeated original source weights. Thus division by this factor gives the stated \(Z_{{\rm path},N}\).

Write the scalar transfer expression using the two analytic spectral projectors:
\[
 \mathbf1^TA(h)^N\mathbf1
 =a_+(h)\lambda_+(h)^N+a_-(h)\lambda_-(h)^N.
\]
At zero, \(a_+(0)>0\). On a sufficiently small complex neighborhood it is nonzero, and the eigenvalue ratio has modulus uniformly below one. Therefore, for all sufficiently large \(N\), the logarithm of the last bracket after factoring out \(\lambda_+^N\) is analytic there and uniformly bounded. Its derivative contribution divided by \(N\) tends to zero. Cauchy estimates, or direct differentiation, justify the second and fourth derivative passage. Because \(\log\lambda_+=L+\tfrac12\log\mathfrak d\), their limiting derivatives are exactly \(L''(0)\) and \(L^{(4)}(0)\).

The second identification is also explicit. Along the auxiliary infinite path with the fixed period, every complete period contributes correlation factor \(P\). Its periodic response sum is absolutely convergent. Missing responses from the two endpoints of a finite repeated path decay geometrically in the number of periods to the endpoint. Summing those errors over all its sites gives \(O(1)\), with a constant allowed to depend on the fixed finite period and its source.

The bulk response satisfies \(H_0F^\infty=w\), by the same path precision recurrence, while the physical cycle satisfies \(H_0F=kw\). SPD gives \(F^\infty=F/k\). Hence the path second cumulant per period tends to \(C/k\).

For the fourth derivative, LF15 is an exact finite-path identity before normalization:
\[
 K_{\rm path}=\mathcal E_{\rm path}
       -4\sum_e t_e^2d_e\alpha_e^2\zeta_e^2.
\]
The path precision has fixed local polynomial coefficients, and its source responses and edge amplitudes are uniformly bounded for this fixed positive period. The summable response errors therefore give \(O(1)\) errors in the quartic sums as well. The two endpoint precision terms also contribute only \(O(1)\). In the periodic bulk \(p^\infty=p/k^2\), and the edge amplitudes are \(\alpha/k,\zeta/k\). Thus the energy and the edge correction per period tend respectively to \(E_0/k^4\) and \(Q_0/k^4\). It follows that
\[
 L''(0)=C/k,\qquad L^{(4)}(0)=-2(E_0-Q_0)/k^4.
\]
No uniformity over changing cycle lengths or couplings is required to prove this exact identity for each fixed finite cycle.

Finally, evenness removes the odd derivatives when differentiating \(\log\cosh L(h)\):
\[
 C=kL''(0),\qquad
 \kappa_4(X)=kL^{(4)}(0)+3(1-k^2)L''(0)^2.
\]
Multiplying by \(-1/2\) proves
\[
 K=\frac{E_0-Q_0}{k^3}
   -\frac32\,\frac{1-k^2}{k^2}C^2.
\]
This verifies every scale factor, the negative sign, and the coefficient \(3/2\) in CC27. The auxiliary long path computes derivatives of a finite transfer matrix; it does not substitute a different critical state or infinite source for the original problem.

The zero-source case has all derivatives and source quantities zero. For a source concentrated at one site, the direct physical identities
\(K=\mathcal E=D_0=w_i^4\) hold because
\(p=w_i^2c e_i\). Thus the compensated residual can vanish in an allowed nonzero-source case; the manuscript does not assert strict positivity for all sources.

## 8. CC29–CC32: the coupled remainder and an independent exact counterexample check

Start directly with CC21 and CC27:
\[
\begin{split}
 k^3(2K-\mathcal E-D_0)
 ={}&(2-k^2)E_0-2Q_0-k^3D_0\\
 &-3k(1-k^2)C^2+
   \frac{k^2\beta S^2}{k+\beta D}.
\end{split}
\]
Use \(R_{\rm edge}=E_0-kD_0-2Q_0\) and
\(\beta=(1-k^2)/2\). The remaining terms factor as
\[
 (1-k^2)\left[
 E_0+kD_0-3kC^2+
 \frac{k^2S^2}{2k+(1-k^2)D}\right].
\]
This is exactly CC29. If one first substitutes \(E_0=kD_0+T\), the total \(D_0\) coefficient is \(2k(1-k^2)\), which checks the author's warning about losing one copy.

Since \(k^3>0\), the desired compensated inequality is equivalent to CC30. The domain of its response vector remains
\(F=kH_0^{-1}w\) with \(w\geq0\), not an arbitrary nonnegative vector. Nonnegativity of \(R_{\rm edge}\) alone gives no sign for their sum when the loop bracket is negative.

The author supplied an exact sixteen-state script. That script and its result were read completely but were not executed: executing it would rewrite its frozen JSON. Instead one new independent rational calculation used four magnetization/edge-sign classes and the row sum of the circulant covariance.

For a uniform four-cycle, let \(M=\sum_i\sigma_i\) and \(t=4/5\). In the high-temperature weights, the classes are:

| Spin class | Count | \(M^2\) | Unnormalized weight of each state |
|---|---:|---:|---|
| All equal | 2 | 16 | \((1+t)^4\) |
| Three of one sign, one of the other | 8 | 4 | \((1-t^2)^2\) |
| Two adjacent plus and two adjacent minus | 4 | 0 | \((1-t^2)^2\) |
| Alternating | 2 | 0 | \((1-t)^4\) |

Consequently
\[
 Z=2(1+t)^4+12(1-t^2)^2+2(1-t)^4
   =16(1+t^4),
\]
\[
 EM^2=\frac{32(1+t)^4+32(1-t^2)^2}{Z}
      =\frac{13284}{881},
 \qquad
 EM^4=\frac{512(1+t)^4+128(1-t^2)^2}{Z}
      =\frac{210600}{881}.
\]
For \(w=881/3321\), symmetry gives \(F_i=w\,EM^2/4=1\),
\(C=w^2EM^2=3524/3321\), and \(D_0=4w=C\).
The physical nearest and opposite correlations are
\[
 g_1=(t+t^3)/(1+t^4),\qquad
 g_2=2t^2/(1+t^4).
\]
Thus \(c\mathbf1=(1+2g_1^2+g_2^2)\mathbf1\). With \(p=\mathbf1\), its actual precision energy is \(4/(1+2g_1^2+g_2^2)\), requiring neither the author's matrix inverse routine nor a floating inverse.

Exact rational arithmetic from these independent moments and correlations gives
\[
\begin{array}{lll}
 k=369/881,&
 E_0=36/41,&
 T=160/369,\\
 Q_0=6400/29889,&
 R_{\rm edge}=160/29889,&
 \mathcal L=-157811264/27507454443,\\
 K=1647451396804/1501725251601,&
 \mathcal E=3104644/2760961.&
\end{array}
\]
It gives
\[
 2K-\mathcal E-D_0
 =\frac{35129358060352160}{4146204852385548561}>0.
\]
Every value matches the saved exact JSON. Direct exact assertions also confirmed CC27 and CC29 from the independent moments, and the rank-one energy formula from the circulant energy.

This is a genuine finite-coupling, everywhere-positive-source counterexample to the separate assertion \(\mathcal L\geq0\). It is not a counterexample to CC30. The positive edge term compensates the negative bracket in this example, exactly as the author states.

The floating discovery code and saved output were read without execution. Its loops specify ten lengths, three through twelve, and eighty trials each, hence 800 cases. The sources include uniform, sparse, integer-profile and nonuniform positive choices, with a common normalization that does not alter the homogeneous quartic ratio. The code records the largest ratio only when the contrast exceeds its stated numerical threshold. The saved maximum \(0.49992016169109577\) agrees with the manuscript's report. Neither the output nor this read supplies a sign certificate, a general cycle result, or critical-lattice evidence.

## 9. Reproducibility receipts and final disposition

The following complete CC companion bodies were read at these identities:

| File | Bytes | SHA-256 |
|---|---:|---|
| `input/batch14-cycle-source-index.json` | 6148 | `a286ad023a42ac83e1d07430c5e02da22f385490819792e778065efc04698a1d` |
| `check/batch14-cycle-loop-identity.py` | 3524 | `a12cd8551c8b4740741696a7ce4d301886cce81d50272d421849255e0938b268` |
| `check/batch14-cycle-loop-identity.json` | 893 | `b15c4c02cda9c1f4de488a042b961ff137cbbc5f270f1de79b755d76a3b67fb4` |
| `check/batch14-cycle-compensation-probe.py` | 2865 | `a8c3e4c6477e4dca540dcf200fa0d721f3782262d9191e00bede02cf1dbc6d1f` |
| `check/batch14-cycle-compensation-probe.json` | 1541 | `582054796c43296e1740ccb1c464e2ac41bc2956f0073525be88b0d6e2065144` |

There was exactly **one new mathematical program execution** in this review: the independent rational four-class calculation above, run with `uv run --no-project python`. It wrote no files, compared all fractions to the existing saved JSON, and checked the analytic identities exactly. Neither author program was rerun, the 800-case discovery was not repeated, and no old graph scan or checker was executed. Other programs only read sources and computed byte/hash identities.

All new CC assertions pass in their stated scopes. The matching \(D_0\) counterterm and residual additivity are exact on arbitrary finite block decompositions. The strengthened unconditional margin is proved for forests and the already represented triangle-cactus/three-port classes. The heterogeneous cycle transfer identity and its coupled residual are exact. The standalone loop-bracket sign is rigorously false.

The proposed strengthened inequality on **every** finite cycle remains open, so its conditional unrestricted-cactus consequence remains conditional. No original-source posterior budget on the full critical cubic graph, no positive critical fourth amplitude, no fixed-power full-mesh limiting field, and no non-Gaussian conformal scaling limit follows from this review. These limitations are retained explicitly in the unchanged author's stopping point.

