# Independent review of polynomial estimators and spatial observation clocks

Date: 2026-10-07, batch 9. Reviewer: bond_law, a non-author of the reviewed manuscript. **Verdict: PASS within the stated conditional and finite-volume scope.** This review does not certify a solution of the original three-dimensional critical non-Gaussian conformal-limit problem.

## 1. Frozen target and review method

The complete target is [boundary-observation-clock.md](boundary-observation-clock.md), including BO1–BO39 and its limitations. The final mathematical version read in full has:

| Item | Value |
| --- | --- |
| Bytes / lines | 25,805 / 431 |
| SHA256 | 67daa5a8a819a67c2393e41ea66c4ef9aab74a8f70d65f2ccc0149b44c6aafbf |
| Git blob | 34078fee02c309798483fe40f5ca7ac079020ddf |
| Repository baseline | 52d694c8b02206c991d8d7483f129b8eeddcbb41 |
| Header at review freeze | Awaiting independent non-author review |

A subsequent header-only change linking this review does not change the mathematical freeze. The normalization read at BO27 is the existing unit convention
\[
\Gamma_L^2=E\left(\sum_{x\in\{0,\ldots,L-1\}^3}\sigma_x\right)^2,
\qquad L=\lfloor N\rfloor,
\]
with the expectation in the infinite critical free state.

The review independently rederived the finite Bayes/Itô identity, the exact polynomial risk, the single-site variance tail with arbitrary deterministic rates, every power of the mesh, the checkerboard constant, and both outer-volume limit enclosures. It did not use the target's status label as evidence. No numerical experiment is needed for these exact finite identities and lattice-sum estimates.

The source attribution was checked against the fixed repository tree. The six observation sources listed in the target belong to **unit 3.3.3**, with the blob identities displayed there. An initial 3.3.5 attribution was caught and corrected before the freeze. This reviewer completely read the fixed versions of [linear-prediction-observation-cutoff.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/linear-prediction-observation-cutoff.md) and [polynomial-boundary-observation.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/polynomial-boundary-observation.md), and read the relevant block-variance argument in [scale-orbit.md, Section 4](scale-orbit.md). This is not a claim to have independently audited all six source manuscripts and their separate theorem stacks.

The primary sources reopened for the inputs actually used are:

- [Ding–Song–Sun, arXiv:2107.09243v3, Theorem 1.1 and Corollary 1.3](https://arxiv.org/html/2107.09243v3), for finite ferromagnetic graphs under arbitrary signed background fields and the singleton pin consequence.
- [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6 and Corollary 5.8](https://arxiv.org/html/1912.07973v4), for the susceptibility/lower-bound inputs, including the dimension restrictions and the critical infinite correlation length. The same primary source's Lemma 3.3 supplies the finite random-current switching identity used in the moment check below.

No four-dimensional triviality assertion is imported into three dimensions. No high-temperature spatial-mixing corollary of DSS is used at criticality.

## 2. Finite diagonal observation: BO1–BO4

Let the finite nearest-neighbor graph have ferromagnetic couplings \(0\le K_{xy}\le\beta_c\), and observe a finite set \(B\) at deterministic rates \(r_z>0\). For
\[
Y_z(s)=sr_z\sigma_z+\sqrt{r_z}\,W_z(s),
\]
the Gaussian likelihood is
\[
\exp\left(\sum_zY_z(s)\sigma_z-\frac{s}{2}\sum_zr_z\sigma_z^2\right).
\]
The quadratic term is constant on the spin cube. Thus the posterior keeps the original edge couplings and acquires only the fields \(Y(s)\). The path likelihood depends on the terminal vector \(Y(s)\), which verifies the claimed sufficient statistic.

For an arbitrary finite-spin observable \(R\), direct differentiation gives
\[
\partial_z\langle R\rangle_h
=\operatorname{Cov}_h(R,\sigma_z),\qquad
\partial_z^2\langle R\rangle_h
=-2\langle\sigma_z\rangle_h\operatorname{Cov}_h(R,\sigma_z).
\]
Writing \(dY_z=r_z\langle\sigma_z\rangle_Yds+\sqrt{r_z}\,dI_z\), the first-order drift cancels the diagonal second-order Itô term. The innovation martingales have identity quadratic-variation matrix and hence form a vector of independent Brownian motions. This verifies the coefficient \(\sqrt{r_z}\) in BO3 and the energy weight \(r_z\) in BO4.

Every finite-spin observable is bounded. The resulting martingale is square integrable. As \(s\to\infty\), each \(Y_z(s)/(sr_z)\) reveals \(\sigma_z\) almost surely. Conditional on the planted vector \(\sigma_B\), the observations contain no additional information about the other spins. Therefore the terminal conditional expectation is exactly \(E[R\mid\sigma_B]\). Martingale isometry gives
\[
\mathcal T_R^r(T)
=E\left|E[R\mid\sigma_B]-E[R\mid\mathcal F_T]\right|^2
=\int_T^\infty\sum_zr_zE\operatorname{Cov}_{Y(s)}(R,\sigma_z)^2\,ds.
\]
The Bayes projection inequality in BO4 follows because \(E[R\mid\mathcal F_T]\) is also the observation-conditional mean of \(E[R\mid\sigma_B]\).

The squared mean is handled correctly: the integral from zero is
\(\operatorname{Var}(E[R\mid\sigma_B])\). It equals the squared norm only when \(ER=0\). The later formulas for a general polynomial retain this distinction.

## 3. The exact Hermite risk: BO5–BO12

From the observations at a fixed \(T>0\),
\[
Z=C\left(\frac{Y_z(T)}{Tr_z}\right)_{z\in B}
=S+\xi,\qquad
Q=\operatorname{Cov}\xi
=T^{-1}C\operatorname{diag}(r^{-1})C^{\mathsf T}.
\]
The noise \(\xi\) is independent of the planted spin vector. This identity does not involve the Ising prior.

Gaussian expectation applies the forward operator
\(\exp(\tfrac12Q:\nabla^2)\). It cancels the inverse operator in
\(\widehat P_Q=\exp(-\tfrac12Q:\nabla^2)P\). The final BO7 wording has this sign and direction correctly. Since \(P\) has finite degree, both operators are finite expressions on \(P\), so there is no analytic continuation or convergence issue.

For completeness, write \(W_k^Q(\xi)\) for the symmetric degree-\(k\) Wick tensor, normalized by
\[
\exp(t\cdot\xi-\tfrac12t^{\mathsf T}Qt)
=\sum_{k\ge0}\frac1{k!}t^{\otimes k}:W_k^Q(\xi).
\]
The generating function in BO9 then gives the exact finite identity
\[
\widehat P_Q(S+\xi)-P(S)
=\sum_{k=1}^d\frac1{k!}D^kP(S):W_k^Q(\xi).
\]
Conditional on \(S\), unequal Wick degrees are orthogonal. For symmetric \(k\)-tensors \(A,B\),
\[
E[(A:W_k^Q)(B:W_k^Q)]
=k!\,\langle A,Q^{\otimes k}B\rangle.
\]
Squaring the preceding identity therefore leaves coefficient \(1/k!\), not \(1/(k!)^2\):
\[
E_\xi\left|\widehat P_Q(S+\xi)-P(S)\right|^2
=\sum_{k=1}^d\frac1{k!}
\langle D^kP(S),Q^{\otimes k}D^kP(S)\rangle.
\]
Averaging over \(S\) proves BO8. Taking \(\xi=Q^{1/2}g\) proves the same formula for singular \(Q\). The equality holds already conditionally on the planted vector; it requires no Gaussianity or symmetry of that prior. In an extension to an unbounded prior, the indicated derivative moments would need to be finite.

The independent scalar checks agree with BO10:
\[
\begin{array}{c|c|c}
P(s)&\widehat P_q(z)&E|\widehat P_q(S+\xi)-P(S)|^2\\ \hline
s^2&z^2-q&4qES^2+2q^2\\
s^3&z^3-3qz&9qES^4+18q^2ES^2+6q^3 .
\end{array}
\]
These checks also distinguish the estimator's exact noise risk from the posterior Bayes risk: the former is the equality BO8, and the latter is bounded above by it in BO11.

If \(\|C\operatorname{diag}(r^{-1})C^{\mathsf T}\|\le\eta\), then the tensor contraction is at most
\((\eta/T)^k\|D^kP(S)\|^2\). For fixed \(q,d,P\) and uniformly bounded derivative moments, BO12 follows. When \(\eta/T\le1\), the finite sum is bounded by a constant depending on \(P\) times \(\eta/T\).

The experiment has not been changed to a primitive coarse observation. Such an experiment would produce the nonconstant term
\(-s\sigma^{\mathsf T}C^{\mathsf T}C\sigma/2\), generally altering off-diagonal couplings. BO11 uses a coarse statistic only as an estimator constructed from the original diagonal microscopic experiment. This distinction is necessary for the subsequent DSS application and is preserved.

## 4. Single-site finite energy and arbitrary rates: BO13–BO18

The exact binary conditioning formula is
\[
\operatorname{Cov}_h(R,\sigma_z)
=\frac{1-\langle\sigma_z\rangle_h^2}{2}
\left(E_h[R\mid\sigma_z=1]-E_h[R\mid\sigma_z=-1]\right).
\]
For \(R=\sigma_x\), the singleton pin specialization of DSS Theorem 1.1 bounds the bracket by \(2G_{\Lambda,0}(x,z)\). One can set the background field at \(z\) to zero before pinning, since the conditional laws with \(\sigma_z\) fixed do not depend on that field. The theorem then allows the pinning increment at \(z\) to tend to infinity. Ferromagnetism supplies the nonnegative lower bound. At \(x=z\), the bracket is exactly \(2\).

For signed linear coefficients \(a_x\), the triangle inequality gives BO14 with the factor
\[
v_z(h)=1-\langle\sigma_z\rangle_h^2
\]
retained outside the sum. Using only a covariance comparison without this factor would not prove the exponential time tail.

To verify the effective field bound, remove the own-site factor \(e^{h_z\sigma_z}\) and call the two resulting partition sums \(Z_+,Z_-\). For every fixed configuration outside \(z\), their incident-edge factors have ratio between \(e^{-2J_*}\) and \(e^{2J_*}\), where \(J_*\le6\beta_c\). Positive summation preserves this ratio bound. Thus
\[
b_z=\frac12\log(Z_+/Z_-),\qquad |b_z|\le J_*,
\]
uniformly under all signed fields at other sites.

For \(u=r_zs\), conditional on either planted value of \(\sigma_z\), the variable \(Y_z(s)\) has law \(\pm u+\sqrt u\,g\). Its probability of lying in \([-u/2,u/2]\) is at most \(2e^{-u/8}\). On the complementary event,
\[
\operatorname{sech}^4(Y_z+b_z)
\le16e^{4J_*-2u}.
\]
This bound is valid even when its right side exceeds one. Hence BO15 holds for every \(u\ge0\), with for example \(C_\beta=2+16e^{4J_*}\). There is no independence assumption on the random field correction \(b_z\).

The rate cancellation is exact:
\[
\int_T^\infty r_ze^{-r_zs/8}\,ds=8e^{-r_zT/8}.
\]
Consequently BO16 has no additional factor \(r_z\). The boundary linear estimator has risk
\(T^{-1}\sum_zg_z^2/r_z\), verifying BO17. BO18 follows by applying the ordinary squared triangle inequality to the two remaining conditional-mean errors.

## 5. Conditional power regime: BO19–BO26

The assumption
\[
G(x)\le C(1+|x|_\infty)^{-p},\qquad p=2\Delta\in(1,2),
\]
is an explicit additional hypothesis. This review does not supply it for the prescribed critical model. Its two strict endpoint restrictions have different roles.

For the bulk source with a fixed positive physical gap, there are \(O(a^{-3})\) nonzero coefficients of order \(a^{3-\Delta}\). Near the rescaled source, every bulk-plane distance is at least a fixed multiple of \(a^{-1}\), which supplies a factor \(a^p\) from the two-point bound. Thus
\[
A_z(X_a)\le C a^{p-\Delta}(1+|az|_\infty)^{-p}
=Ca^\Delta(1+|az|_\infty)^{-p}.
\]
The far estimate follows by using the distance from the whole compact source support. Squaring and summing over the plane gives
\[
\sum_zA_z(X_a)^2
\le Ca^{2\Delta-2}=Ca^{p-2}.
\]
The plane tail converges because \(2p>2\). This checks BO20, including the otherwise delicate sign of the power \(p-2\).

Each trace coefficient has size \(a^{2-\Delta}\), and there are \(O(a^{-2})\) of them. Since the number of traces is fixed,
\[
\|C_aC_a^{\mathsf T}\|
\le Ca^{4-2\Delta-2}=Ca^{2-p},
\]
which is BO21. This is the covariance scale of the independent observation noise, not the variance scale of the Ising trace itself.

For the trace variance, a plane row of the kernel summed over a compact region of radius \(O(a^{-1})\) has mass \(O(a^{p-2})\). Multiplying by the number of rows and the squared coefficient scale yields
\[
a^{4-p}\,a^{-2}\,a^{p-2}=1.
\]
Here \(p<2\) makes the near-diagonal plane integral finite. The diagonal alone contributes \(O(a^{2-p})\). GKS domination gives all these bounds uniformly in finite free outer boxes containing the supports.

The higher trace moments require an actual spin inequality, which can be checked without the withdrawn spectator-cumulant bound. For a set \(A\) of an even number of distinct sources and \(x\in A\), in the union of an \(A\)-source current and a sourceless current the component containing \(x\) contains another source \(y\in A\setminus\{x\}\). The union bound and the finite switching identity give
\[
\langle\sigma_A\rangle
\le\sum_{y\in A\setminus\{x\}}G(x,y)
       \langle\sigma_{A\setminus\{x,y\}}\rangle.
\]
Induction gives the zero-field Gaussian pairing upper envelope for even spin products. Repeated sites cause no problem: cancel even multiplicities, and retain on the pairing side the pairings of the canceled equal-site pairs, whose factors are \(G(x,x)=1\). All omitted pairing terms are nonnegative.

For a positive-coefficient linear statistic \(H=\sum b_z\sigma_z\), expansion then gives
\[
E H^{2m}\le(2m-1)!!\left(\sum_{z,z'}b_zb_{z'}G(z,z')\right)^m.
\]
For a signed trace, take absolute coefficients in its even-product expansion and use the positive envelope's variance bound. Hölder then controls products of the fixed finite trace list. This proves the derivative moment requirement in BO12 at every fixed polynomial degree. It makes no claim about joint cumulants with arbitrary composite spectators.

Putting the two error bounds together gives BO23:
\[
\mathcal T_{X_a-P(S_a)}(T)
\le C\left[a^{p-2}e^{-T/8}
       +\sum_{k=1}^d(a^{2-p}/T)^k\right].
\]
At \(T_a=8(2-p+\epsilon)\log(1/a)\), the bulk term is exactly \(a^\epsilon\). Since \(2-p>0\), the polynomial sum is \(O(a^{2-p}/\log(1/a))\). Thus BO25 and the degree-independent coefficient in BO24 are correct for each fixed polynomial. The previous coefficient \(8[2+(d-2)p+\epsilon]\) was independently read in the peer source's PO12 and is quoted accurately.

The degree, coefficient vector, trace list, and tests must be fixed before varying the mesh. The proof does not bound its constants uniformly over a growing degree or a growing trace family. The polynomial-only observation times stated after BO25 are valid by BO12 for all \(T>0\); they are not restricted by the \(T\ge1\) convention used for the combined bulk bound.

Finally, site-plane Markov factorization gives \(E[X_a\theta X_a]=E[m_a^2]\). Since \(P(S_a)\) is plane-measurable, \(E[m_aP(S_a)]=E[X_aP(S_a)]\), proving BO26. For a general \(P\), the observation energy is \(D_a(P)-(ER_a)^2\). Odd \(P\) makes this mean vanish. At fixed \(a\), the three zero-field terms and the mean depend on finitely many spins, so their free outer-volume limits exist. The uniform tail bounds then justify the stated ordered enclosures without an infinite observation process.

## 6. Actual block normalization and the complete linear predictor: BO27–BO30

The final block convention is \(\{0,\ldots,L-1\}^3\), not a symmetric cube of side \(2L+1\). The estimates used in the proof remain valid for this exact convention.

At criticality, the primary lower bound with \(\xi(\beta_c)=\infty\) gives \(G(x)\ge c(1+|x|_\infty)^{-2}\) in dimension three. For sufficiently large \(L\), restrict the first point to a central subcube with \(cL^3\) sites and its displacement to a cube of radius \(c'L\) contained in the original block. The lower kernel has displacement mass of order \(L\), giving \(\Gamma_L^2\ge cL^4\). The infrared upper kernel has displacement mass of order \(L^2\), giving \(\Gamma_L^2\le CL^5\). Adjusting constants covers bounded \(L\).

This independently verifies the added argument below BO27. The sliding susceptibility theorem is stated for \(d>2\); the lower estimate is stated for \(d\ge1\). Both hypotheses hold here. The direct block proof needs no conjectural exponent, asymptotic power law, or normalization limit.

For the checkerboard check, put \(s_\beta=\operatorname{sech}^2(6\beta_c)\). Conditional on all spins of one parity in the finite nearest-neighbor box, the opposite parity is a collection of independent spins with conditional variances at least \(s_\beta\). For any deterministic coefficients on the observed plane,
\[
\operatorname{Var}\left(\sum_{z\in B}g_z\sigma_z\right)
\ge s_\beta\sum_{z\in B_{\rm odd}}g_z^2,
\qquad
\operatorname{Var}\left(\sum_{z\in B}g_z\sigma_z\right)
\ge s_\beta\sum_{z\in B_{\rm even}}g_z^2.
\]
Taking the larger lower bound yields
\[
C_B\succeq \frac{s_\beta}{2}I.
\]
Thus the factor \(1/2\) in BO29 is correct. In this argument the conditioning is on an entire graph parity, rather than only on the boundary parity.

To check \(EX_{N,M}^2\le C_f\), first replace signed coefficients by their absolute values in the covariance sum and dominate the finite free two-point function by the infinite one. Because \(N/\lfloor N\rfloor\le2\), a fixed number \(K_f\) of translates of the \(L\)-block covers the test support. Coordinatewise positive covariance sums then bound the positive coefficient envelope by the sum of these block magnetizations. The \(L^2\) triangle inequality gives at most \(K_f^2\Gamma_L^2\), times \(\|f\|_\infty^2\). The division by \(\Gamma_L^2\) proves the claimed uniform bound, including real \(N\).

This step uses nonnegative two-point entries for the coefficient-envelope comparison; it does not make a false pointwise comparison of signed random magnetizations. The resulting complete finite-plane predictor exists uniquely by the Gram lower bound, and ordinary Hilbert projection gives
\[
c_\beta\|g_{N,M}\|_2^2
\le EL_{N,M}^2\le EX_{N,M}^2\le C_f.
\]
Its coefficients may depend on both \(N\) and \(M\). Nothing here asserts their convergence.

## 7. Spatial rates, full-plane summation, and limit order: BO31–BO39

The rates
\[
r_{N,z}=1+\log(1+|z|_\infty/N)
\]
are deterministic, at least one, and chosen before the finite outer box. Each finite experiment has finitely many finite rates. No uniform upper bound on rates or infinite-plane filtering construction is required for BO4–BO18.

At a plane site within distance \(O_f(N)\) of the origin, the physical support gap makes every bulk-plane distance at least \(\delta_fN\). There are \(O_f(N^3)\) source sites, so the infrared bound gives \(A_z\le C_fN^2/\Gamma_L\). Far from the entire support, the bound becomes \(C_fN^3/(\Gamma_L|z|_\infty)\). Combining the two proves BO32 uniformly in the outer box.

The clock factor is exactly
\[
e^{-r_{N,z}T/8}
=e^{-T/8}(1+|z|_\infty/N)^{-T/8}.
\]
Multiplying the squared bulk envelope gives the plane exponent \(2+T/8\). For \(T\ge8\), it is at least three, and
\[
\sum_{z\in\mathbb Z^2}(1+|z|_\infty/N)^{-2-T/8}
\le\sum_{z\in\mathbb Z^2}(1+|z|_\infty/N)^{-3}
\le CN^2
\]
for every real \(N\ge2\). This can also be checked by shells: inside radius \(N\) there are \(O(N^2)\) sites; outside it, the shell sum is bounded by \(CN^3\sum_{j>N}j^{-2}\).

Consequently
\[
\sum_{z\in B_M}A_z(X_{N,M})^2e^{-r_{N,z}T/8}
\le C_f\frac{N^6}{\Gamma_L^2}e^{-T/8}
\le C_fN^2e^{-T/8},
\]
where the last inequality uses \(L^4\ge cN^4\). This verifies both normalization powers in BO33.

For the complete linear predictor, \(r_{N,z}\ge1\) and BO30 give
\[
\mathcal T_{L_{N,M}}^r(T)
\le T^{-1}\sum_zg_{N,M}(z)^2/r_{N,z}
\le C_f/T.
\]
Combining this with the bulk tail and BO18 proves BO35. The total energy is \(D_{N,M}\) because \(R_{N,M}=X_{N,M}-L_{N,M}\) is centered and its conditional mean on the plane is \(m_{N,M}-L_{N,M}\).

For
\[
T_N=8(2+\epsilon)\log(e+N),
\]
one has \(T_N\ge8\) for every real \(N\ge2\), and
\[
N^2e^{-T_N/8}
=N^2(e+N)^{-2-\epsilon}
\le N^{-\epsilon}.
\]
The remaining term is \(O_\epsilon(1/\log(e+N))\). Therefore BO37 holds for every such \(N\) and every sufficiently large finite reflection-symmetric free outer box, with a common constant. It is uniform over those boxes before either limiting operation is taken.

The clock modification is essential to this proof. At the infrared exponent one, the homogeneous squared plane envelope behaves as \(|z|^{-2}\), whose two-dimensional sum has a logarithmic divergence. The new rate supplies the additional power. This does not establish the corresponding unconditional statement for the original homogeneous experiment.

For BO38, the finite reflection Markov identity gives \(E[m_{N,M}^2]=E[X_{N,M}\theta X_{N,M}]\), while linear optimality gives \(E[X_{N,M}L_{N,M}]=EL_{N,M}^2\). Expanding \(\|m-L\|_2^2\) yields the stated formula. The reflected first term has a fixed-\(N\) free-volume limit. A limit for the full optimal projection term is not inferred from coefficient coercivity.

For each fixed \(N\), BO37 gives the pointwise-in-\(M\) enclosure
\[
D_{N,M}-e_N\le I^r_{N,M}(T_N)\le D_{N,M}.
\]
Applying limsup throughout gives BO39, and applying liminf throughout gives its companion. These are valid without convergence of either sequence in \(M\). A limiting value of \(D_{N,M}\), if separately established, gives an interval of width \(e_N\) for the possible retained-energy limits; it does not force a finite-\(N\) limit of the retained experiment. Since \(e_N\to0\), any compatible subsequent large-scale budget transfers with vanishing error.

## 8. Corrections read back and remaining proof boundaries

The reviewer identified two source/text corrections before the final freeze: the six peer paths use unit 3.3.3, and Gaussian expectation in BO7 applies the forward heat operator. Both were read back in the complete final file. The author additionally wrote out the two partition-function derivatives in BO3, made the dimension restrictions explicit, added the direct block-variance proof, and restored the unit's exact \(L\)-block convention at BO27. All were read back and checked. No unresolved coefficient or quantifier error was found.

The accepted advances are precisely:

1. The exact Gaussian polynomial noise-risk identity BO8, and its Bayes upper bound BO11 for any fixed finite prior.
2. The degree-independent homogeneous observation horizon BO25 for each fixed trace polynomial, conditional on the actual two-point upper bound P with \(1<p<2\).
3. The unconditional finite-box cutoff BO37 for the actual \(\Gamma\)-normalized complete microscopic linear predictor under the specified spatial diagonal clock, with all real \(N\ge2\) and all admissible finite outer boxes covered.

The review does not certify a positive retained response, a positive nonlinear defect, convergence of the complete-plane inverse, approximation by a continuum boundary sigma-algebra, or any exchange between coarse and microscopic observation experiments. It does not make the polynomial estimate uniform over mesh-dependent complexity. It also does not identify the auxiliary observation clock with lattice heat evolution.

In particular, a small omitted tail gives no lower bound on the signed residual covariance inside the retained interval. The non-Gaussianity task still requires such a lower bound or another independently justified mechanism producing a nonvanishing normalized connected amplitude. The original fixed-power, full-sequence, non-Gaussian conformal scaling-limit objective remains open.
