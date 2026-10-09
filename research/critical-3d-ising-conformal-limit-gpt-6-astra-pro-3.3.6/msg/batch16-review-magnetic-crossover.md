# B16 MC: complete nonauthor review of the magnetic crossover and boundary radius

**Unit:** Ising 3.3.6. **Reviewer:** `/root/b16_cycle`, after completing and freezing the independent CF branch. **Date:** 2026-10-09 UTC.

**Verdict: PASS for the complete frozen MC manuscript, all MC1–MC38, all unnumbered proofs and consequences, and its stated source, domain, normalization and limit boundaries. No amendment to the author manuscript is required.** The exact crossover, its necessary all-scale susceptibility cost, the comparison on arbitrary finite free domains, the variance-defined radius, the actual-current event and the finite-input certificate are valid. Neither a uniform magnetic or boundary amplitude nor the original non-Gaussian conformal field limit has been proved.

## 1. Exact object, independence and reading boundary

The reviewed [author manuscript](../work/batch16-magnetic-crossover-boundary.md) is bound to this exact object:

| Object | UTF-8 bytes | LF | SHA256 | Git blob |
|---|---:|---:|---|---|
| MC main | 31,130 | 466 | `dd80873419d373b647ff45be5b98b74cb40cb87406c5a330d121484ceba32cc3` | `745d0d18dea06c02dfcb33f90e86835889c09a81` |
| [Author freeze](../input/batch16-magnetic-author-freeze.json) | 51,822 | 67 | `1240cdc47e69146a3bd12d4b73f99a9df904fb56a6a282ee39a02ba20fb9a9bb` | `309624d7389286e2a9458319e40eb37e9bb93226` |

The main and development file were each compared with the exact corresponding string in the author freeze; both are byte-identical. All five files bound by that freeze match their advertised byte counts, LF counts, SHA256 and Git blobs. The freeze itself remains unchanged.

The reviewer supplied no MC crossover construction, radius argument, field choice, optimizer, proof repair or boundary comparison during its formation. The review assignment was accepted after the reviewer’s own CF manuscript was frozen at SHA256 `98111d27e882778e97aaf72c5a9929b7f36f3e2c89e658ec6f803130f5efb337`. The MC freeze handoff and root’s list of specific audit questions were visible before the formal reading. This is a post-freeze nonparticipant review, with that synopsis exposure disclosed; it is not represented as blind. The earlier B15 LC review and the separate root review of CF do not count as reviews of MC.

The entire MC main was read in adjoining complete text ranges `[0,16500)` and `[16500,end)`, with its later scope paragraphs also consulted when writing this report. The complete MC development note and source-record JSON were read. All author-freeze metadata were read, and the embedded main/development were authenticated against the separately read originals. All nine peer-entry metadata were inspected; the six mathematical bodies specified below were read completely. The author’s primary-reader archive was authenticated and its metadata inspected, while the actual primary checks for this review used fresh reader results at the stated passages. Authentication of a whole archive is not a claim that every archived primary excerpt was newly read.

The root AGENTS and the complete unit ENTRY, input/problem and input/README had been read during this assignment. AGENTS2 was not opened. Only this new review and its [review intake](../input/batch16-cycle-magnetic-review-intake.json) are written for the MC task. No MC author object, predecessor, peer unit or navigation file is edited.

## 2. Actual dependency and version checks

### 2.1 Immediate local proofs

The following are the actual newly read scopes in this MC review. The reported hashes and Git blobs match the corresponding objects in the saved untruncated B16 intake tree. Partial reading is stated explicitly.

| Local source | Actual reading and use | SHA256 |
|---|---|---|
| [MR main](../work/batch15-spatial-magnetic-response.md) | Complete, all MR1–MR25 and proofs: original source/domain, finite positive-real-source product, homogeneous comparison, retained scales and MR23 | `0325b79f5b61f358f6d1fdab30d575b72dff853bc34b4a6fc194c36474a3cb16` |
| [MR review](batch15-spatial-magnetic-response-review.md) | Complete; source factorization, finite product, original denominator, ordered limits and conditional upgrade | `61d0be5da3c4b4529416a9a63565e7f6e497c54c13f2c83ce97f7d1c80bb1093` |
| [LC main](../work/batch15-relative-deficit-capture.md) | Lines 1–161, complete Sections 1–3: LC1–LC11, especially the all-amplitude Jensen proof and explicit modulus | `fdb09bd0a7a06ede11d68f9fa9bda056f25f0064c1fc0b350b9ad4c7521c87b1` |
| [LC review](batch15-relative-deficit-capture-review.md) | Lines 1–153, complete Sections 1–3: exact binding, finite product/Jensen, field choice and fixed-scale passage | `ebee36acef21a57267b8caed2335db18fe65e7dfd3b9f5dfe56e53fdee29df89` |
| [SD main](../work/batch13-spatial-current-domain.md) | Lines 1–228 and 305–362, complete Sections 1–4 and 6: actual common domain, normalized source insertion, reflected loss, Gaussian variance retention | `3aff986c0398e6912a85508c92e3994ed63aee57425d315be9773381a18fa7b1` |
| [SD review](batch13-spatial-current-domain-review.md) | Lines 1–103, 125–145 and 164–172: source/domain proofs, retained physical interfaces, Gaussian loss and final binding | `c7cd07fb1d60040c0e93b03c4905eaddb23d37db3398146bf8a60f779adb59d8` |

One combined local display was truncated between the later MR review and the beginning of LC. Separate adjoining reads recovered the missing MR review lines and LC’s entire opening and finite-product passage before these complete/partial scope claims were made. No conclusion depends on the missing part of a truncated display.

MC does not need LC’s posterior, FI or SOA conclusions. Those unrelated sections were not newly audited for MC. The GO/WS Gaussian and sliding interfaces behind SD retain their existing proof/review ancestry; the actual SD interface and its explanation were read, and the Gaussian comparison is also checked in Section 3 below. There is no claim of a new full review of every historical spectral, clock, Wick or current-existence source.

### 2.2 Equal-status peer sources and the real-response mismatch

All nine exact UTF-8 bodies in the [MC peer archive](../input/batch16-magnetic-peer-intake.json) had their byte counts, SHA256 and Git blobs recomputed. Every advertised identity matched, and every blob matched the saved fixed-intake tree. The six bodies below were read completely from the archive at revision `3574fcc6fcd9a6843a62c0be5bbbef6c3176560b`.

| Peer body | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| 3.3.9 `work/real-response.md` | 18,411 | `a253a6fcedd029ec83259942d397feaa53fd5584b2ce21432f3b19465586b0b8` | `11da5317724ca6acf22f66e39651bbfabae14733` |
| 3.3.9 `work/review-real-response.md` | 14,647 | `929194204f6734c3b1e1a38a335d5d4197abdb2b3752599665f364ea5f01f91d` | `cb2728487986a070a4d599d2ce4efb1b26c2cc58` |
| 3.3.9 `work/magnetic-scale.md` | 9,647 | `9bae62b5c869115732bcb8f5a3746b87d127b05913b95d12783b03a1cf0fa818` | `2840ecb199fa9f0b4e8c5d84b4e55bf4c5f85095` |
| 3.3.9 `msg/review-magnetic-scale.md` | 8,321 | `f662ce2433b49ed6e37147e8d4bf3934d47279a88cd619903912aff143e07084` | `848220ffa9023af795269bf3307e85659efa1803` |
| Original unit `work/susceptibility-bound.md` | 9,815 | `8d2b8321f90f1905d38bf985f73ece95c7eceff0cd23596d1ff2683139648ecf` | `4e52753101323f8d104c95965d2e9829aebdff97` |
| 3.3.2 `work/review-susceptibility-growth-adoption.md` | 8,468 | `1bbadb9814e272441096295fc158815b0e71328d513f84c28a67d9243356c67a` | `22771a99697143861cf82558d14db4f56ecc305f` |

The old real-response review explicitly names main SHA256 `2c48eff4a4ea910d3fb3104cc5dbd14a1ba68eb82e0bf46c006138733f388174`. That is **not** the current main above. No earlier main was recovered here and no whole-file correspondence between those two versions is asserted. The old review establishes its own stated earlier scope and convenient coefficient \(1/9\) for \(D/V^2\). Its proof also checks the finite-response interface and variance-substitution direction.

The current main’s relevant local comparison and exact optimizer were rederived directly for this review. The later magnetic-scale review binds the actual current magnetic-scale hash and independently checks its use of the improved convenient \(1/8\) coefficient for \(D/V^2\). MC has \(\delta=D/(2V^2)\), hence \(1/16\). Thus the current formula does not rest on assigning the old real-response review to an unreviewed new whole body. The present complete verdict concerns MC; reading a whole peer manuscript is not counted as another complete review vote for every unrelated theorem in it.

The prescribed-gain logarithmic counting, the finite local-response certificate and the square-root-radius power diagnosis are already present in these peer sources and are credited as such by MC. The susceptibility-bound blob agrees with the source named by the adoption review. Its entire \(4/3\) argument was checked, as was the strict-refinement argument actually written in the adoption review. The separate strict-refinement main was not newly read; the stricter conclusion is used only to describe the insufficiency of current input for MC16. Peer archive entries 0, 2 and 3 remain metadata/routing checks for this review, with no mathematical premise imported from their bodies.

### 2.3 Primary passages actually checked

The fresh primary checks were limited to the needed theorem domains and displayed arguments:

* [Duminil-Copin–Tassion, v3](https://arxiv.org/html/1502.03050v3): Proposition 2.2, Proposition 2.3, the ghost-field convention \(J_{x,g}=h/\beta\), and Section 2.6 through Lemma 2.8. The displayed differential inequalities imply the required lower magnetic bound on a sufficiently small interval \(0<h\le h_0\). The proposition’s literal unrestricted \(h>0\) wording cannot hold with a fixed positive coefficient when magnetization is bounded by one; MC explicitly uses only the valid small-field form.
* [Aizenman–Duminil-Copin, v4](https://arxiv.org/html/1912.07973v4): the susceptibility definition, Theorem 5.6, equation (5.24), and its surrounding proof through (5.37), plus the displayed regular-scale statement. The theorem covers \(d>2\), \(\beta\le\beta_c\) and every \(L\ge\ell\ge1\). At the fixed positive \(\beta_c\), its \(1/\beta_c\) is absorbed in the constant. The known erroneous intermediate display (5.35) is not substituted for the theorem or treated as a newly verified spectral proof.
* [Duminil-Copin–Panis, v2](https://arxiv.org/html/2404.05700v2): the free-state/model definitions, MMS/infrared statement, sharp-length definition with \(L(\beta_c)=\infty\), Theorem 1.3 and its displayed proof (1.14)–(1.19). This checks the actual denominator used by the adopted susceptibility argument. The bubble-divergence statement was also visible; no complete new audit of the paper’s current or Griffiths–Simon proof is claimed.
* [Aizenman–Duminil-Copin–Sidoravicius, author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf): Hamiltonian/Gibbs convention, free/plus states, decreasing-field relation (1.3), Theorem 1.2 and Corollaries 1.4–1.5 with the nearest-neighbor application. The paper’s physical field is multiplied by \(\beta\); MC’s dimensionless field therefore corresponds to its \(h/\beta_c\). These passages establish the needed critical uniqueness/continuity scope, with no rate and no new review of the full 33-page proof.
* [Lebowitz, GHS and other Inequalities](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf): Section 1, the ferromagnetic pair/nonnegative-field domain surrounding (1.8), and the beginning of Section 2. The reader’s OCR damages some formulas. A screenshot request returned only a textual image marker through this interface, so no separate visual formula audit is claimed. The established finite GHS theorem is used in exactly its nonnegative-field domain; repeated labels and the FKG/GKS/GHS order are checked explicitly below.

The review intake preserves retrieval metadata, exact text-receipt hashes and actual selected reading ranges for the fresh primary checks; primary bodies are not duplicated. A receipt’s text hash is not advertised as a hash of the original full PDF or HTML. No external theorem is represented as a new theorem of this unit.

## 3. MC1–MC5: the original source and finite all-amplitude input

At each fixed real \(R\), the full Gaussian source is positive and in \(\ell^1\). Thus \(X_R\) is bounded by the deterministic \(W_R\); all displayed source moments exist. The target state remains the prescribed critical nearest-neighbor zero-field free state on \(\mathbb Z^3\). For each finite induced \(S\), \(C_{S,R}\) is instead the variance under its ordinary finite free law. Positivity gives \(C_{S,R}>0\) when \(S\ne\varnothing\). GKS, nonnegative weights and zero extension give \(0\le C_{S,R}\le C_R\), so \(r_S=C_{S,R}/C_R\in[0,1]\). The empty-set convention is harmless and never enters a denominator on \(r_S\ge\eta>0\).

The normalization \(\delta=(3C^2-EX^4)/(2C^2)\) is consistent everywhere. The zero-field Wick inequality and \(EX^4\ge C^2\) give \(0\le\delta\le1\). No statement of monotonicity of this normalized diagnostic under coupling changes is needed.

The retained MC3 comparison has its actual Gaussian meaning. Put \(\lambda_R=\sum_x w_R(x)G(x)\) and \(F_R(a)=\sum_b w_R(b)G(a-b)\). The Gaussian’s nonnegative Fourier series and positive definiteness of \(G\) give \(F_R(a)\le\lambda_R\). Pairing the terms at \(z,-z\) also gives \(F_R(a)\ge w_R(a)\lambda_R\). Consequently

\[
\lambda_R\sum_a w_R(a)^2\le C_R\le\lambda_R W_R.
\]

Both lattice Gaussian masses are of order \(R^3\). A fixed inner cube and the Gaussian shell sum, using the retained sliding bound, give \(\lambda_R\asymp\chi(R)\). This verifies \(C_R\asymp R^3\chi(R)\), with real \(R\) and the cube/floor convention intact. Susceptibility divergence and the critical infrared bound then yield precisely MC3. There is no assumed power exponent.

MR’s finite disk contraction and Hadamard proof apply to the actual strictly positive real Gaussian coefficients; integer or rational weights are unnecessary. If \(a_j>0\) are the paired inverse-square zeros, then

\[
\sum_j a_j=C/2,\qquad
\sum_j a_j^2=\delta C^2/6.
\]

Under probabilities \(2a_j/C\), the mean of \(a_j\) is \(\delta C/3\). Jensen for \((1+h^2a)^{-1}\) gives \(M_X(h)\ge Ch/(1+\delta Ch^2/3)\) for every \(h>0\). Countable Jensen is legitimate because this mean is finite. This reconstructs LC7 with MC’s factor \(1/3\), without a Taylor approximation. The finite product has a nonempty zero list and no quadratic Gaussian factor, so a nonempty finite source has strictly positive \(\delta\).

Increasing each field \(hw_R(x)\) to \(h\), then adding missing sites, nonnegative fields/couplings and finally plus boundary, gives the MC5 upper bound \(M_{S,R}(h)\le W_Rm_c(h)\). The homogeneous comparator is the actual plus state with dimensionless field \(h\), not a law assigned to the current selecting \(S\).

For the full source, first fix \(R,h\), truncate the source and exhaust free boxes. On \([-W_R,W_R]\), the functions needed for the second/fourth moments and the response, including \(e^{hx}\) and \(xe^{hx}\), have finite Lipschitz constants at this fixed \(h,R\). The deterministic \(\ell^1\) tail therefore controls all limits. Spin-flip symmetry gives the Laplace denominator at least one. The two finite inequalities pass to the full response before \(R\) or \(h\) is varied. MC does not need an infinite-source Lee–Yang factorization or an interchange of thermodynamic derivatives with a moving source limit.

## 4. MC6–MC13: exact crossover, domain fraction and the LC recovery

GHS gives concavity of the homogeneous magnetization on the nonnegative field ray, first in finite plus boxes and then in their limit. Critical continuity supplies \(m_c(0+)=0\). Hence \(Q(h)=m_c(h)/h\) is nonincreasing and continuous for \(h>0\); \(m_c\le1\) gives \(Q(h)\to0\) at infinity.

For its small-field limit, the homogeneous infinite plus mean dominates the finite free-box mean at the center. Dividing by \(h\) and sending \(h\downarrow0\) gives a lower bound by that box’s free susceptibility. Increasing the box makes these susceptibilities diverge. Therefore \(Q(h)\to\infty\), with no interchange of a derivative of the infinite magnetization and an infinite sum.

For any fixed \(0<\theta<1\), the sublevel set in MC7 is a nonempty closed ray bounded away from zero. Continuity gives
\[
Q(h_R(\theta))=\theta C_R/W_R.
\]
The definition works even if \(Q\) has a plateau. Since \(C_R/W_R\to\infty\), the crossing tends to zero through every sufficiently large real scale. MC8 uses the deterministic original normalization \(u_R(\theta)=\sqrt{C_R}h_R(\theta)\).

At the crossing, insert the **actual** \(C_S=r_SC_R\) into the Jensen denominator and compare with \(W_Rm_c(h_R)=\theta C_Rh_R\):

\[
\frac{r_S}{1+\delta_Sr_Su_R^2/3}\le\theta.
\]

For \(r_S\ge\eta>\theta\), this gives
\[
\delta_S\ge\frac3{u_R^2}
\left(\frac1\theta-\frac1{r_S}\right)
\ge\frac3{u_R^2}
\left(\frac1\theta-\frac1\eta\right),
\]
exactly MC9. There is no replacement of \(C_S\) by \(C_R\) inside its response formula. The fixed-scale full-source passage gives MC10 at \(r=1\). Together with \(\delta_R\le1\), it also gives the consistency lower bound MC11, \(u_R^2\ge3(1-\theta)/\theta\). This in particular proves positivity of the full-source \(\delta_R\) at each fixed \(R\).

The unnumbered equivalence with MR23 concerns the **physical comparator hypothesis**. MC12 is the same \(E_R(u)\) as MR13:
\[
E_R(u)=\frac{W_R}{C_R}Q(u/\sqrt{C_R}).
\]
By the closed-ray characterization, \(E_R(u)\le\theta\) exactly when \(u\ge u_R(\theta)\). Eventual boundedness of the crossings for one fixed \(\theta<1\) permits selecting a fixed \(u_0\ge2\) and \(\eta\in(\theta,1)\), while MR23 immediately bounds the same crossings. This is not an equivalence between a homogeneous-response condition and every possible route to non-Gaussianity.

Finally put \(m_R=m_c(W_R/C_R)\). When \(m_R\le\theta\), the trial field \(\widehat h=m_RW_R/(\theta C_R)\) is at most \(W_R/C_R\), so monotonicity gives \(Q(\widehat h)\le\theta C_R/W_R\). Hence \(h_R\le\widehat h\). Substituting into MC10 gives MC13:
\[
\delta_R\ge3\theta(1-\theta)\frac{q_R}{m_R^2}.
\]
At \(\theta=1/2\) this is the already credited LC11 coefficient \(3/4\). It does not assert a new optimal physical constant.

## 5. MC14–MC16: the necessary all-real-scale \(3/2\) cost

Only a small-field lower bound is used in MC14. Since \(h_R(\theta)\to0\), it applies at the crossing for all sufficiently large real \(R\). Combining it with the crossing equality yields

\[
\theta(C_R/W_R)h_R\ge c h_R^{1/3},
\qquad
h_R\ge\left(\frac{cW_R}{\theta C_R}\right)^{3/2}.
\]

Therefore
\[
u_R(\theta)\ge c_\theta\frac{W_R^{3/2}}{C_R}
\ge c'_\theta\frac{R^{3/2}}{\chi(R)}.
\]

These are precisely the powers and directions in MC15. A uniform upper bound on \(u_R\) forces \(C_R\ge cW_R^{3/2}\), and then \(\chi(R)\ge cR^{3/2}\) for **every** sufficiently large real \(R\), as MC16 states. All constants may depend on the fixed \(\theta\), never on the scale or selected domain.

The weaker current information is correctly distinguished. The adopted susceptibility proof supplies \(cN^{4/3}\); its strict refinement still allows growth below \(N^{3/2}\). Bubble divergence can rule out an eventual power upper bound of exponent strictly below \(3/2\), yielding a limsup exponent statement, without establishing a \(3/2\) lower bound at every scale. None of these implications manufactures a sequence with \(\chi(R)/R^{3/2}\to0\). MC states the consequence **if** such a sequence occurred, and does not assert that it exists in the original Ising model.

## 6. MC17–MC21: arbitrary free domains and the optimizer

The local kernel \(Q_L\) is the zero-field **free cube** two-point function, extended by zero beyond the cube. It is not an infinite-state or plus-state covariance. Positivity and ordinary free-volume comparison give \(0\le B_{R,L}(S)\le B_{R,L}\le C_R\). There is no automatic comparison \(B_{R,L}(S)\le C_{S,R}\), and MC expressly does not use one.

For \(x\in S\), condition the actual finite free law on the spins in \(S\setminus(x+\Lambda_L)\). The induced boundary fields on \(S\cap(x+\Lambda_L)\) can initially have either sign. FKG first replaces all these exterior spins by plus spins. Only then are all comparison fields nonnegative.

Complete the remaining graph to \(x+\Lambda_L\): first add missing sites with zero source field, then add the missing ferromagnetic edges and the remaining nonnegative plus-boundary fields. GKS increases the center’s mean at these steps. This handles every finite induced \(S\), including holes, disconnection, irregular boundaries and source sites close to the cube boundary. It is a comparison of means; no coupling-monotonicity theorem for covariances is being assumed.

Differentiate the completed plus-cube mean along the source field \(h w_R\mathbf1_S\). GHS permits lowering all nonnegative source and plus-boundary fields to zero in each pair covariance. The resulting bound is exactly the local free \(Q_L(y-x)\), summed only over \(y\in S\). Repeated labels present no exception: for example,
\[
\kappa_3(\sigma_x,\sigma_x,\sigma_z)
=-2\langle\sigma_x\rangle\operatorname{Cov}(\sigma_x,\sigma_z)\le0.
\]
The boundary fields are finite, since the model has finite nearest-neighbor coupling; no derivative at an infinite magnetic field is required.

At \(h=0\), the completed plus mean is \(b_L\). Integrating, multiplying by the unchanged \(w_R(x)\), and summing proves
\[
M_{S,R}(h)\le W_{S,R}b_L+hB_{R,L}(S)
\le W_Rb_L+hB_{R,L}.
\]
This is MC18. The same fixed-\(R,L,h\) source/volume passage from Section 3 proves its full-source version. Strict positivity of \(b_L\), its decrease with \(L\), and its limit zero are the standard finite plus comparison and the credited critical continuity input.

For \(0\le\rho<1\), differentiating
\(s/(1+s^2)-\rho s\) gives
\(\rho=(1-y)/(1+y)^2\), where \(y=s^2\). The positive maximizing solution is
\[
y=\frac{2(1-\rho)}{1+2\rho+\sqrt{1+8\rho}},
\qquad
H(\rho)=\frac{2y^{3/2}}{(1+y)^2}.
\]
This includes \(y=1,H=1/2\) at \(\rho=0\), and proves MC19. Evaluating the same expression at \(s=1/\sqrt3\) shows \(H(\rho)\ge1/(4\sqrt3)\) when \(\rho\le1/2\). Thus the convenient constant is valid without needing to locate its exact endpoint maximum.

For \(\rho=B_{R,L}(S)/C_S<1\), set \(k=\delta_SC_S/3>0\) and \(s=\sqrt{k}h\). The lower and upper response bounds imply
\[
W_Sb_L\ge\frac{C_S}{\sqrt{k}}H(\rho),
\]
which rearranges to MC20, \(\delta_S\ge3H(\rho)^2C_S/(W_S^2b_L^2)\). Finite positivity was justified by the finite product; full-source positivity follows from MC10.

If \(B_{R,L}\le\rho_0\eta C_R\) and \(r_S\ge\eta\), then
\(B_{R,L}(S)/C_S\le\rho_0\). Using \(C_S\ge\eta C_R\), \(W_S\le W_R\), and monotonicity of \(H\), MC21 follows with \(3H(\rho_0)^2\eta q_R/b_L^2\). At \(\rho_0=1/2\) its coefficient is \(\eta/16\). This is the correctly converted peer constant, and the domain hypothesis pays exactly the missing comparison with \(C_S\).

## 7. MC22–MC27: the actual variance-defined radius

For fixed \(R\), \(B_{R,L}\) increases with integer \(L\), by GKS and extension of the displacement set. It converges to \(C_R\): each local free kernel converges pointwise to the prescribed free-state \(G\), and the full positive source is summable. At \(L=1\), \(B_{R,1}\le W_R\chi(1)=o(C_R)\). Therefore for every fixed \(0<\gamma<1\), MC22’s admissible integer set is nonempty at large \(R\) and has a finite maximum. No strict monotonicity is needed.

Since \(w_R\le1\),
\[
B_{R,L}\le W_R\chi(L),\qquad
\frac{B_{R,L}}{C_R}\le A\frac{\chi(L)}{\chi(R)}
\le A'\frac{(L+1)^2}{\chi(R)}.
\]
These are MC23. Choosing a sufficiently small fixed multiple of \(\sqrt{\chi(R)}\), then rounding down, proves MC24. Susceptibility divergence absorbs the rounding and ensures an admissible radius at least one.

The upper radius MC25 is where the **actual** reflected domain is used. Its proof does not replace \(S_n\) by a newly chosen or independent domain. Pointwise, the original \(S_n\subset\Lambda_{n-1}\) and free-volume GKS give
\[
C_{\Lambda_{n-1},R}\ge C_{S_n,R}.
\]
For \(x,y\in\Lambda_{n-1}\), the translated cube \(x+\Lambda_{2n}\) contains \(\Lambda_{n-1}\). Hence
\[
Q_{2n}(y-x)\ge
\langle\sigma_x\sigma_y\rangle_{\Lambda_{n-1}}^{\mathrm f}.
\]
Summing these pairs inside the full \(B_{R,2n}\), and only then using the actual-current expectation, gives
\[
B_{R,2n}\ge C_{\Lambda_{n-1},R}
\ge\mathbf E^\varnothing C_{S_n,R}
\ge(1-KR/n)C_R.
\]
Choose integer \(n\ge8R\) and \(n\ge2KR/(1-\gamma)\), with \(n\le C_\gamma R\) after rounding. Then the final ratio is at least \((1+\gamma)/2>\gamma\). This proves \(L_R(\gamma)<2n\le C'_\gamma R\).

The source estimate used here was checked from SD’s actual proof: normalized internal/exterior factorization leaves the same two-source denominator; six reflected losses are combined on one current; the inner Gaussian pair contribution is \(O((R/n)C_R)\), and the outer contribution retains the other endpoint’s full convolution and is \(O(C_Re^{-n^2/(64R^2)})\). The expectation in the preceding display is an ordinary finite-domain variance, not a posterior or a conditional full-source spin variance.

Taking \(\gamma=\eta/2\) in the already established comparison proves MC26. The normalized boundary amplitude \(A_R(\eta)=W_Rb_{L_R(\eta/2)}/\sqrt{C_R}\) in MC27 is therefore a sufficient remaining quantity: its eventual boundedness gives a fixed positive deficit on every retaining finite domain. MC does not prove that boundedness, claim it follows from the radius bounds, or equate it with the homogeneous comparator condition.

## 8. MC28–MC31: prescribed gains and real-scale logarithmic density

The adopted \(4/3\) susceptibility argument is compatible with the exact DCP denominator. Writing \(a_k=G(k e_1)\), MMS makes \(\chi(N)\) comparable to \(\sum_{k\le N}(k+1)^2a_k\). Infrared control and a split at a radius of order \(\sqrt{\chi(N)}\) give \(\sum_{k\le N}(k+2)a_k\le C\sqrt{\chi(N)}\), with the endpoint case handled by the trivial infrared sum. Set \(X=\chi(4n)\). DCP and the inward MMS bound \(a_n\le CX/n^3\) yield
\[
cn^3\le X^2+nX^{3/2}.
\]
The infrared bound \(X\le Cn^2\) absorbs the first term into the second and gives \(X\ge cn^{4/3}\). Monotonicity and fixed dilation cover all large integers. This is the peer’s actual proof, not a presumed critical exponent.

For completeness, the strict refinement as written in its adoption review first turns a bounded subsequence of \(\chi(N)/N^{4/3}\) into \(\chi(N)/N^2\to0\) by the all-ratio sliding bound. Splitting the axial sum beyond a fixed radius then improves its estimate to \(o(\sqrt{\chi(N)})\); the same denominator contradicts that bounded subsequence. This verifies the narrower use of the stricter fact in Section 5, without promoting it to an all-scale \(3/2\) statement.

The second MC28 inequality is the actual all-ratio sliding infrared theorem, not a dyadic-only estimate. Choose \(A\ge1\) in MC23, set \(a=\log(A/\gamma)>0\), and take \(N_j=2^{mj}\). For
\(d_j=\log\chi(N_j)-\log\chi(N_{j-1})\),
monotonicity and sliding give
\[
0\le d_j\le U_m:=2m\log2+\log C_{\mathrm{IR}},
\quad
\sum_{j=1}^n d_j\ge(4/3)mn\log2+O(1).
\]
If \(g_n\) counts indices with \(d_j\ge a\), then
\[
\sum_{j=1}^n d_j\le na+g_n(U_m-a).
\]
For sufficiently large fixed \(m\), division yields MC29’s lower density
\[
\liminf_{n\to\infty}\frac{g_n}{n}\ge
\frac{(4/3)m\log2-a}{2m\log2+\log C_{\mathrm{IR}}-a}.
\]
Its limit as \(m\to\infty\) is \(2/3\); choosing \(m\) once proves every stated \(\zeta<2/3\), without asserting an endpoint density.

Put \(\lambda=2^{-2m}\). On each good interval \(R\in[N_j,N_{j+1})\), one has \(\lfloor\lambda R\rfloor\le N_{j-1}\) and \(\chi(R)\ge\chi(N_j)\). Hence MC23 gives \(B_{R,\lfloor\lambda R\rfloor}\le\gamma C_R\), proving MC30. These intervals have the same finite logarithmic length. A terminal partial interval has bounded logarithmic cost, so discrete lower density passes to the stated lower logarithmic density for real \(R\).

Only sufficiently large scales are used, so \(\lfloor\lambda R\rfloor\ge1\). A formulation \(L_R\ge cR\) absorbs the floor into a slightly smaller constant. Since \(b_L\) decreases with \(L\), MC26 weakens in the correct direction to MC31 at the prescribed fraction. Positive lower logarithmic density does not mean eventual validity, bounded gaps, a fixed Binder floor or a power law for \(b_L\). The earlier peer’s ownership of this counting mechanism is retained.

## 9. MC32–MC36: unchanged current law and full-tail finite certificates

All domain inequalities above are deterministic statements about **every** finite ordinary free \(S\) satisfying \(r_S\ge\eta\). Under the original one-current law,
\[
\mathbf P^\varnothing(r_{S_n,R}<\eta)
\le\frac{\mathbf E^\varnothing(1-r_{S_n,R})}{1-\eta}
\le\frac{KR}{(1-\eta)n}.
\]
Applying MC26 on the retaining event gives exactly MC32. The crossover and logarithmic-density variants use the same event and same law. Consequently \(n/R\to\infty\) suffices for their stated high-probability forms. No comparison \(R/n=o(q_R)\), favorable resampling, independence of directions or Binder diagnostic of a mixed spin law is introduced.

For MC33, a one-dimensional Gaussian tail satisfies, for integer \(M\ge1\),
\[
2\sum_{k=M+1}^{\infty}e^{-k^2/(2R^2)}
\le2\int_M^\infty e^{-x^2/(2R^2)}\,dx
\le\frac{2R^2}{M}e^{-M^2/(2R^2)}.
\]
The one-dimensional full mass is at most \(1+\sqrt{2\pi}R\). A union bound over the three coordinates gives the displayed
\[
\overline T_{R,M}
=\frac{6R^2}{M}e^{-M^2/(2R^2)}
(1+\sqrt{2\pi}R)^2.
\]
Overcounting the corner tail is harmless. The bound retains every site outside the cube; it does not discard the Gaussian tail.

In MC34, every term inside the finite sum is a plus-cube mean with the full local nonnegative Gaussian field \(hw_R\). For a given finite \(S\), the earlier boundary comparison first gives fields only on its sites; increasing the missing fields to the full Gaussian values gives the stated upper comparator by GKS. Missing center terms are nonnegative, and the response of the source centers outside \(\Lambda_M\) is at most the remaining source mass. This proves the bound by \(U_{M,L,R}(h)\) for every such \(S\) and for the full source. Each summand and the tail are finite; at positive \(h\) the denominator \(U\) is positive.

Combining \(Ch/(1+\delta Ch^2/3)\le U(h)\) and rearranging gives
\[
\delta\ge \frac3{hU(h)}-\frac3{Ch^2}.
\]
If a finite free calculation proves \(0<v\le C_R\), then
\(-1/C_R\ge-1/v\). The replacement by \(v\) therefore lowers the right side, exactly as required for MC35. It is not an upper variance bound being used in the wrong direction. For a retaining domain, \(C_S\ge\eta C_R\ge\eta v\), which gives MC36 with \(\eta v\). Nonnegativity of \(\delta\) permits the positive part in both statements.

These are finite-input inequalities, not evaluated uniform certificates. A numerical use at the actual \(\beta_c\) would have to provide rigorous finite-input bounds, including any coupling enclosure needed for the chosen \(v,U\). No such computation or positive all-scale certificate is claimed in MC.

## 10. MC37–MC38, all remaining passages and the original problem

The powers in MC37 are explicitly hypothetical and local to the diagnostic argument. From
\(C_R\asymp R^{6-2\Delta}\) and
\(m_c(h)\asymp h^{\Delta/(3-\Delta)}\),
the equation for \(Q(h_R)\) gives \(h_R\asymp R^{-(3-\Delta)}\), so \(u_R\asymp1\) for each fixed \(\theta\). In contrast,
\[
q_R/m_c(W_R/C_R)^2
\asymp R^{-2\Delta^2/(3-\Delta)}\to0,
\]
which verifies MC38. Optimizing only LC’s trial-field constant cannot change this exponent.

Under the additional hypothetical \(b_L\asymp L^{-\Delta}\), a square-root susceptibility radius gives
\(W_R^2b_L^2/C_R\asymp R^{\Delta(2\Delta-1)}\to\infty\)
for \(1/2<\Delta<1\), whereas \(L=\lambda R\) gives a bounded ratio of order \(\lambda^{-2\Delta}\). The attribution to the earlier magnetic-scale diagnosis is correct. Compatibility of MC14 with the hypothetical equation of state requires \(\Delta/(3-\Delta)\le1/3\), equivalently \(\Delta\le3/4\). This does not establish the existence or value of an exponent for the original model.

The unnumbered scalar passage is also valid. For a finite nonnegative source, GHS along its positive ray gives
\[
M_X'(h)=\operatorname{Var}_h(X)\le\operatorname{Var}_0(X)=C.
\]
Integrating twice from the symmetric zero-field law yields
\(Ee^{tX/\sqrt C}\le e^{t^2/2}\) for \(t\ge0\), and spin flip gives negative \(t\). The fixed-scale source passage preserves this bound for the full source. The variance-one source family is therefore tight and uniformly integrable in every fixed moment. Along a sequence with \(\delta_R\ge\delta_*>0\), any scalar weak subsequential limit has variance one and fourth moment at most \(3-2\delta_*<3\), and so is non-Gaussian.

That conclusion requires a positive deficit sequence, which MC has not supplied unconditionally. It concerns scalar subsequential laws, not the field required in input/problem. If the full field and its required moments were separately known to converge with positive Gaussian-probe variance, deterministic rescaling leaves the normalized deficit unchanged, and a positive sequence would rule out a Gaussian common limit. This is the explicitly conditional final passage in MC, not a construction of that limit.

The accepted additions are the exact inverse crossover and its normalized domain bound, the necessary all-scale \(3/2\) susceptibility cost of that comparator, the arbitrary-domain extension, and the deterministic linear upper bound on the radius defined by the original variance. The source-specific full-tail and current-domain compositions are sound; their prior optimizer/counting/certificate ingredients remain credited. The fixed magnetic amplitude, fixed boundary amplitude, native SD boundary payment, pure-power field normalization, full convergence, non-Gaussian field law, OS/clustering properties, separated smoothness and full Möbius covariance remain open as stated.

No numerical or symbolic mathematical checker, graph enumeration, simulation, quadrature, or previously settled test was run for this review. Programs were used only for reads, exact source/byte authentication, report construction and final structural integrity checks. The author’s main, development record and freeze were not changed. **Final PASS is bound only to the exact complete MC object in Section 1, with all MC1–MC38 and unnumbered arguments covered above.**
