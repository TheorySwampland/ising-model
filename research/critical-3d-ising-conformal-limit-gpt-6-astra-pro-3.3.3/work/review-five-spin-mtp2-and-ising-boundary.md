# Complete nonauthor review of FM-v1

Ising 3.3.3; reviewer transport_review; 2026-10-09 UTC. **Verdict: PASS. Mandatory mathematical corrections: 0. Mandatory model, scope, attribution or limit corrections: 0.** This review covers every FM1–15 and every unnumbered statement in the frozen 174-LF manuscript. The result is an exact boundary for a general binary MTP2 class. It is not an inverse-M counterexample for zero-field pairwise ferromagnetic Ising models or for the actual critical cubic state.

## 1. Frozen object and independence

The root-authored main five-spin-mtp2-and-ising-boundary.md is 15648 B / 174 LF / 0 CR, SHA256 dda596223da7c09d7d5900f02911d0955ae75028b1249cf24727e2ec464ec363, Git blob 217454a44bafdabcb5e5bdead04a541678c2b7cb. Its author freeze is 6d4070d85534341b917105d1c4bc406a330743b3f43078e9b812874abc51f949. All sixteen author objects, including the fifteen bound objects and that freeze, are copied byte for byte under author-packet/. Their identities and the eight source-origin copies are checked independently, without executing the received preparation script.

My independent primary-source preparation was frozen before candidate access: source-preparation/freeze.json, SHA256 4cc19c6ebc36eb6e8d78ebb69f6d98cf49550f3ce1292cd0e18da29285c75608, thirteen files / twelve bound. Before that seal I received only the topic and model-boundary description. I did not read the FM construction, foundation's IM note, NI's RS proof, or a candidate formula. I supplied no FM Hamiltonian, parameter, proof step, repair or numerical check. After formal handoff I read the complete FM main and request, then the full IM source and preparation and the full RS source and existing review.

My prior Ising roles include author of finite-current and posterior results, including F6 and AR, and reviews of other unit continuations. These do not constitute FM authorship. The present packet gives one FM review only, zero new IM/RS/primary/ancestor review votes. IM's adopted small-dimensional proof is reconstructed below because FM reproduces and uses it; this is not a complete independent review of IM's separate observation extensions. RS is read for the exact live-route boundary, not accepted by inheriting its prior PASS.

## 2. General Schur mechanism and dimension at most four: FM1–3

For a centered vector, conditional expectation gives \(P_ZX=P_Zf\), where \(f=E[X\mid Z]\). Decompose
\[
 X-P_ZX=(X-f)+(f-P_Zf)
\]
and similarly for \(Y\). Both cross terms vanish because each conditional noise is orthogonal to every function of \(Z\). The conditional-noise product has expectation \(E\operatorname{Cov}(X,Y\mid Z)\). This proves FM2 with the actual conditional law and the actual linear projection.

The covariance Schur complement is the covariance matrix of these two linear residuals. Positive definiteness of the original covariance gives positive definiteness of both the conditioning block and its Schur complement. Inverting this \(2\times2\) matrix gives \((C^{-1})_{XY}=-s_{XY}/\det S_C\), with strictly positive denominator. No Gaussian distribution is required for these covariance identities.

Strict positivity of the binary law gives nonsingularity: since the means vanish by spin flip, zero variance of a linear combination would make it zero at every sign vector. Comparing two sign vectors differing in one coordinate forces each coefficient to vanish. For at most four coordinates, the conditioning set for a pair has size at most two. Global flip symmetry makes its two conditional means odd. The odd functions on a two-bit cube are exactly the span of its two coordinate characters; the zero- and one-bit cases are immediate. Thus the nonlinear residual term is zero.

For a normalized conditional \(2\times2\) table of two \(\pm1\) spins, the covariance is exactly \(4(p_{++}p_{--}-p_{+-}p_{-+})\). Conditional MTP2 makes this nonnegative. The inverse entry is consequently nonpositive for every selected pair. Dimension one is vacuous. This verifies the adopted result with its full stated general-law scope, and it confirms the attribution to the earlier IM mechanism.

## 3. The constructed law and all MTP2 squares: FM4

The exponent in FM4 has nine pair terms: the three \(XZ_i\), three \(YZ_i\), and three \(Z_iZ_j\), together with one four-body term \(XZ_1Z_2Z_3\). There is no \(XY\) interaction. Every coefficient in the displayed definition is the same finite \(J>0\), and every monomial has even degree. Therefore all thirty-two masses are positive and the global flip is an exact symmetry.

For binary coordinates \(U,V\), a term \(KUV\) in the conditional exponent contributes \(4K\) to the log odds ratio. The ten coordinate pairs exhaust exactly the four table rows: one \(XY\), three \(XZ_i\), three \(YZ_i\), and three \(Z_iZ_j\). Their coefficients are respectively \(0\), \(J(1+Z_jZ_k)\), \(J\), and \(J(1+XZ_k)\). No omitted term can contribute after the other three spins are fixed. Each is nonnegative.

On a full-support binary cube, these elementary-square inequalities imply the full lattice inequality by telescoping increasing coordinate increments. This is precisely the positive-support criterion prepared from the primary source. Equalities occur, notably for \(XY\), so the manuscript correctly claims a strictly positive mass function rather than strict MTP2 on every square. The four-body term prevents a pairwise Hamiltonian on these five observed coordinates; the stronger hidden-Ising exclusion is deliberately deferred to the moment test.

## 4. Conditional means and strict negative residual covariance: FM5–7

Given \(Z\), the exponent separates into \(JX(S+T)+JYS+JP\), so \(X\) and \(Y\) are conditionally independent. On the aligned orbit, \((S,T)=(3,1)\) or \((-3,-1)\); on the mixed orbit \(S=\pm1\), \(T=-S\). Hence \(f=t_4(S+T)/4\). Solving \(3a+b=t_3\) and \(a-b=t_1\) gives the displayed \(g=aS+bT\), with \(a=(t_3+t_1)/4\), \(b=(t_3-3t_1)/4\). These checks include every orbit and both global signs.

The \(S\) parts belong to the conditioning span. Both residuals are therefore scalar multiples of the same actual random variable \(T-P_ZT\). Their product has coefficient \(t_4(t_3-3t_1)/16\), while the first term of FM2 vanishes by conditional independence. The cubic character cannot equal a linear combination on the full cube: the all-plus configuration gives sum of coefficients one; changing only coordinate \(i\) to minus gives that coefficient one, for each \(i\), a contradiction. Full support makes the residual norm strictly positive.

For \(t=\tanh J\in(0,1)\), direct substitution in the triple-angle formula gives \(t_3-3t=-8t^3/(1+3t^2)<0\), and \(t_4>0\). Thus \(s_{XY}<0\) for every finite \(J>0\). Positive definiteness, rather than a limiting determinant argument, then makes \((C^{-1})_{XY}>0\). At \(J=0\) the strict claim is not made. No zero-temperature or singular-law limit is part of the proof.

## 5. Independent two-orbit reconstruction: FM8–10

Summing \(X,Y\) gives the factor \(4e^{JP}\cosh[J(S+T)]\cosh(JS)\). An aligned configuration has the stated \(A\), and a mixed configuration has \(B\). Thus the full partition function is \(8(A+3B)\), each aligned \(Z\)-configuration has probability \(\rho/2\), and each mixed one has probability \((1-\rho)/6\). In particular \(\rho=A/(A+3B)\) is total aligned probability and satisfies \(0<\rho<1\).

On the mixed orbit, permutation symmetry and \(S^2=1\) give \(E[SZ_i]=1/3\); similarly \(E[Z_iZ_j]=-1/3\) for distinct \(i,j\). On the aligned orbit both values are one after the indicated products. Since \(f\) vanishes on the mixed orbit, these facts give all of FM9:
\[
 s=(4\rho-1)/3,\quad u=\rho t_4,\quad
 v=\rho t_3+(1-\rho)t_1/3,\quad E[XY]=\rho t_4t_3.
\]
Also \(TZ_i=Z_jZ_k\), so \(E[TZ_i]=s\). The conditioning matrix has eigenvalues \(1-s\) on the two-dimensional sum-zero space and \(1+2s=(1+8\rho)/3\) on the constant direction. Hence
\[
 P_ZT=\frac{s}{1+2s}S,\qquad
 \|T-P_ZT\|_2^2=1-\frac{3s^2}{1+2s}
              =\frac{16\rho(1-\rho)}{1+8\rho},
\]
and \(\mathbf1^\top C_Z^{-1}\mathbf1=9/(1+8\rho)\). Directly subtracting \(9uv/(1+8\rho)\) from \(E[XY]\) leaves the FM10 numerator \(\rho t_4(1-\rho)(t_3-3t_1)\). This agrees exactly with FM6. The proof never substitutes an independent-spin covariance for this exchangeable marginal.

## 6. Exact distinct-label Ising exclusion: FM11–13

For the four distinct coordinate labels \(X,Z_1,Z_2,Z_3\), every pairing product is \(us\), while the fourth moment is \(E[XT]=u\). Thus \(U_4=u(1-3s)=2\rho t_4(1-2\rho)\), with all three pairings counted once.

I recomputed the rational certificate by hand. At \(e^{2J_\star}=4/3\),
\[
 t_1=1/7,\quad t_3=(64-27)/(64+27)=37/91,\quad
 t_4=(256-81)/(256+81)=175/337,
\]
so \(t_3-3t_1=-2/91\). Also \(e^{4J_\star}=16/9\), \(\cosh(4J_\star)=337/288\), and \(\cosh(3J_\star)/\cosh J_\star=13/12\). Their product is \(4381/1944\), yielding \(\rho=4381/10213<1/2\). The positive fourth cumulant simplifies as
\[
 \frac{2\cdot4381\cdot175\cdot1451}{337\cdot10213^2}
 =\frac{26\cdot175\cdot1451}{10213^2}
 =\frac{6602050}{104305369}>0.
\]
This checks every sign, integer and normalization in FM12 without a mathematical program.

The independently prepared original Lebowitz scan states \(u_4\le0\) at zero field under nonnegative pair couplings; its actual printed pages 89 and 91 were visually inspected during preparation. The prepared Aizenman–Duminil-Copin current formula provides a second unambiguous sign check and the finite normalization behind FM13. The current probability is used when its source sectors are nonempty. If a disconnected graph gives a zero source correlation, the fourth-cumulant inequality follows by the usual finite-volume continuity in couplings (or directly by independent-component factorization); no division by a zero source normalizer is needed for the exclusion.

Moments of retained spins do not change under marginalization. On the finite cube, all four moments and their pairing products are continuous under weak convergence. Consequently the sign is necessary also for every marginal and finite-dimensional limit of the stated zero-field pair-ferromagnetic laws. The strict positive certificate rules out the specified \(p_{J_\star}\), including a representation with extra hidden Ising spins. This exclusion is stronger than merely observing its four-body Hamiltonian. It does not exclude every \(J>0\) using the same test: the sign in FM11 depends on \(\rho\), exactly as the manuscript warns.

## 7. Independent Gaussian noise and posterior monotonicity: FM14–15

For predicting \(X\) from \(W=(Y,Z)\), the normal-equation coefficient vector is \(C_W^{-1}\operatorname{Cov}(W,X)\). Block inversion identifies its \(Y\) component with \(-(C^{-1})_{XY}/(C^{-1})_{XX}<0\). Adding independent \(\sqrt hN\) changes the output covariance to \(C_W+hI\) and leaves the cross covariance unchanged. Matrix inversion is continuous for this strictly positive definite finite block, so its strictly negative component remains negative on an interval \(0<h<h_0(J)\). The manuscript asserts only existence of this positive threshold.

For \(\sqrt tW+N\), positive rescaling of the record gives \(h=1/t\); the coefficient vector is \(\beta(1/t)/\sqrt t\). Its sign is therefore the same at all sufficiently large finite \(t\). This is not a posterior limit at infinite strength and involves no dependence between the added noises and the spins.

The nonlinear statement is independently valid. For the record \(W+\sqrt hN=z\), the spin posterior is its prior times \(\exp(h^{-1}z\cdot W)\), since \(\|W\|^2=4\). Multiplication by these positive one-site factors preserves MTP2. Differentiation gives \(\partial_{z_j}E[X\mid z]=h^{-1}\operatorname{Cov}_z(X,W_j)\ge0\) by association. The target \(X\) is an increasing coordinate, or a positive single-coordinate source; its spin value need not be a nonnegative random variable. This proves the stated contrast between nonlinear monotonicity and a negative OLS coefficient within the comparison class. It does not import the comparison law into the physical model.

## 8. Route, sources, attribution, and actual execution

The full RS checkpoint and complete existing review were read here. They retain RS3 as an unpaid hypothesis about all actual finite critical-state marginals, and derive the positive-source fourth-moment consequence only conditionally. FM does not refute RS3 in that class. It demonstrates failure of a proof using only positivity, flip symmetry and MTP2. Its example is also distinct from RS's actual two-spin signed-source calculation. No converse from Lebowitz signs to inverse-M is established.

Fresh full source prose in this review is IM116, its preparation27, RS113 and its existing review95, totaling 351 LF; the FM candidate174 and request15 are counted separately. The author ledgers, source-reading, source-identities, freeze and received ninety-line metadata helper were read as administrative/static evidence. That helper was not executed. My already frozen five-primary selected readings are retained unchanged, with exact ranges and actual visual-delivery distinctions, not counted as new full-paper readings and not replaced by the author's narrower primary receipts.

The main's allocation of contributions agrees with the source bodies: IM supplies the Schur/at-most-four mechanism; root supplies the displayed five-variable construction, its exact certificate, and its noisy consequence. The source copies are selected native objects, not a claim that all native packages were embedded or reviewed. Their original paths and exact byte equality are recorded in identity-evidence.json. The author's disclosed unfrozen display repair, rejected context patch, and marker-regex repair are administrative incidents, not mathematical tests. This review neither reenacts those historical operations nor calls their disclosure a proof.

All mathematical checks above are analytic. **Mathematical programs, numerical tests, finite-state scans, symbolic programs and received-helper executions: 0.** One self-written metadata-only uv invocation copies the author packet, checks every bound author/preparation object, verifies selected source-origin identities, and freezes this new review. It performs no calculation of the five-spin law. No author correction was requested; all sixteen author objects and all thirteen previously frozen preparation objects remain byte-identical.

**Disposition: PASS for the complete stated finite-law result, with zero mandatory corrections.** The sharp dimension statement is limited to strictly positive spin-flip invariant binary MTP2 laws. The actual Ising inverse-M question, the original source/record budgets and the non-Gaussian conformal-limit problem remain open in the senses stated by the manuscript.
