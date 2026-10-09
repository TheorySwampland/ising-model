# Independent full review of RS: routed FK response and the radial thermal window

Unit **Ising 3.3.7**, batch **009**. Date **2026-10-09 UTC**.
Reviewer: **iic_capacity009**. Author reviewed: **radial_spatial009**.
Disposition: **PASS for the unchanged frozen RS1–RS46 manuscript and the scope below**.

I had no part in the RS candidate, derivation, proof writing, calibration, or source selection before receiving the frozen packet. My own IIC branch was frozen first. Root assigned the independent review and identified sensitive points; that assignment supplied no missing proof step. Root's earlier authorship of GW is disclosed in RS and does not make either root or the RS author an independent reviewer of their own contributions.

I read the complete author proof, complete handoff, complete checker and complete saved output. I also read the complete current GW and RP proofs and their complete independent reviews. The important new arguments were reconstructed independently below. No mathematical or scope defect requiring a change was found. I did not edit any author file and did not execute any mathematical checker.

The original Ising non-Gaussian conformal-limit problem remains **OPEN**. This PASS establishes a comparison theorem and its stated thermodynamic consequences. It does not establish a critical radial scaling family or transfer non-Gaussianity to the original model.

## 1. Frozen input identities and actual reading

The exact author packet was checked against /tmp/ising337-radial-spatial009-freeze.json. Independent metadata verification at **2026-10-09T10:56:40.513922+00:00** gave:

| File | Bytes | LF / CR | SHA-256 | Git blob SHA-1 |
|---|---:|---:|---|---|
| [RS proof](radial-spatial.md) | 37958 | 629 / 0 | c1d52f24d2a3f7e09fd8993e26b83917dffd233f4f0db3198405c76bf493eaac | d52e597df149f0aa0e33a60291e50f4cb4972c73 |
| [RS handoff](../msg/radial-spatial.md) | 20904 | 265 / 0 | 4110e4ed117f57893759517f152970865e7b4a1ad7516aa9b9d210262654d407 | 7b2798ce7c3358649c3e188cff19287777c876e3 |
| [RS checker](../check/radial_spatial.py) | 19720 | 435 / 0 | 1cf3eab463999f077455e14f198a07156a35ba12a48b765bc743ac85040594bb | 5f9867d1e562aa50c51a5a6591c78fd9109e9c41 |
| [RS saved output](../check/radial_spatial.json) | 12381 | 516 / 0 | 05b9a45919d9016543e023e2c990faafd75c9de81390a659397ed7bafb3a213d | a1eb7e55b46063e9441870dde7f96b42d512f0d0 |

The source byte count and source SHA in the saved output match the actual complete checker. The sum of its recorded assertion counts is exactly 18855. These checks only inspect identities and already saved metadata; they do not rerun an assertion about the model.

The full same-unit ancestors read and checked are:

| File | Bytes | LF / CR | SHA-256 | Git blob SHA-1 |
|---|---:|---:|---|---|
| [GW proof](gaussian-wells.md) | 26363 | 679 / 0 | 459be61e0e2f40f336b33d3c2c27769931d805f5c7c00ab7c66a3927a2c9f71f | 7c07936884c3886826403f28cd5f2f535b5981fd |
| [GW independent review](../msg/review-gaussian-wells.md) | 29908 | 357 / 0 | bb7a5a6cdaa4d1805aca61851c1ac58ab1e0b72111415f511c71e05d432e334e | 13d8598daf0bb4cee40c4475c28afe0da84b30fd |
| [RP proof](radial-phase.md) | 42063 | 641 / 0 | 677dda94655e9ad31ec0b9c9c7cd741421cb8a405e250bd0063d4362a617d242 | f32b8eb45ab8e253c9229f15a6eac0782b6c4221 |
| [RP independent review](../msg/review-radial-phase.md) | 31320 | 349 / 0 | 29e76b3d6ec994a96cedc3b4354726266fa789f1d7131e746ab81c9e34a867be | a36d76f75356ef18b684ee694d57f6a314b108b9 |

An initial combined GW display during review preparation was truncated. It was not accepted as a full read: both complete GW files were subsequently read in bounded contiguous ranges. The RS and RP packet reads were likewise split into contiguous ranges with no unrecovered omission. A first inventory guessed the nonexistent names radial-pressure.md and review-radial-pressure.md; the actual radial-phase.md names were located using the file inventory. No conclusion was taken from the failed path lookup.

## 2. Finite FK framework, including the ghost and both constraints

All physical pair couplings are nonnegative and each unordered edge appears once. All external fields in the path and comparison theorems are **nonnegative**, and may be inhomogeneous. The proof does not claim the same monomial comparison in arbitrary signed fields.

The expansion with \(p_e=1-e^{-2J_e}\) yields the cluster weight \(2^{k_0}\), with the ghost cluster assigned a fixed positive sign and omitted from \(k_0\). Conditional on the edge state, a monomial has expectation one precisely when each nonghost cluster contains an even number of its parity marks. This event \(F_A\) is increasing: opening an edge merges components and cannot spoil an already satisfied even-parity condition. A ghost component absorbs any adjacent even component without imposing parity on itself. Odd total mark counts in positive field are consequently included. With no ghost and odd total degree the event is identically false, as required.

The cluster supermodularity proof in RS17 has the correct direction. The incidence-vector spans satisfy
\[
 \dim U_B+\dim U_D
 \ge \dim U_{B\cup D}+\dim U_{B\cap D},
\]
because the span for the intersection is a subspace of the intersection of spans. Subtracting ranks from the vertex count gives supermodularity of cluster count. Removing the one ghost cluster changes the count by a constant. The individual Bernoulli factors have equality in the lattice condition.

The Boolean-cube association proof is complete. Conditional measures on the last coordinate inherit the lattice condition. The ratio of the conditional-one weight to the conditional-zero weight is increasing, so induction and covariance with that ratio imply stochastic ordering of the conditional laws. For an increasing observable its conditional mean then increases with the last coordinate. The decomposition into conditional covariance and covariance of conditional means completes the induction. Zero-weight edges can be removed or reached by a finite-parameter limit.

The two FK normalization identities were independently recalculated. Given all other edges, the open probability is either \(p_e\) or
\[
 \frac{p_e}{p_e+2(1-p_e)}=\tanh J_e.
\]
This lower bound survives conditioning on any subset of other edges by taking conditional averages. Also differentiation of the edge weight gives the score \(2\omega_e/p_e-2\), hence
\[
 D_e:=\partial_{J_e}\langle\sigma_A\rangle
 =\frac{2}{p_e}\operatorname{Cov}_{\varphi}(F_A,\omega_e).
\]
There is no extra factor from ordered edges. Association proves \(D_e\ge0\). At an absent pair the right derivative is the same finite spin covariance, so insertion of that pair is covered.

I separately checked both constraints in RS20–RS22.

* An added coupling \(s\) on \(xy\) gives the exact two-valued tilt. Sending \(s\) to infinity conditions only \(\sigma_x=\sigma_y\) and changes the monomial mean by \(D_{xy}/(1+G_{xy})\).
* Sending every path coupling to infinity conditions every spin on the path to be equal. To compare it with the endpoint condition, first keep \(s\) finite and increase all path couplings. Each increase raises the monomial mean. Once the path constraint holds, the extra endpoint energy is constant and cancels. One may then send \(s\) to infinity. This proves the required ordering without comparing normalized Gibbs weights by pointwise energy.
* Conditioning FK on every path edge being open gives precisely the second spin constraint. On that constraint each path-edge energy and each corresponding factor \(p_e\) are constant. Summing the remaining edges leaves the original spin weights under the equality constraint.

Writing \(Q_\gamma=\prod_{e\in\gamma}\omega_e\), the function \(\sum_{e\in\gamma}\omega_e-Q_\gamma\) is increasing: a coordinate increase changes it by one minus the product of the other path coordinates. Association therefore bounds its covariance with \(F_A\) from below. Combining the resulting covariance sum bound with the path-open probability gives the stronger intermediate estimate
\[
 D_{xy}
 \le \frac{1+G_{xy}}{2\varphi(Q_\gamma)}
       \sum_{e\in\gamma}p_eD_e.
\]
Use \(G_{xy}\le1\), \(\varphi(Q_\gamma)\ge\prod_{e\in\gamma}\tanh J_e\), and \(p_e\le2\tanh J_e\). The result is exactly RS25:
\[
 D_{xy}\le
 2\sum_{e\in\gamma}
 \prod_{f\in\gamma\setminus\{e\}}\coth J_f\,D_e.
\]
The positive background is essential; the three-vertex witness RS46 proves the failure of a background-independent constant. For a one-edge path the uniform factor two is merely nonoptimal, not inconsistent with the exact derivative equality.

## 3. Routing, the infinite walk sum, and finite boundaries

For the general path budget, interpolate \(J^0+(1-s)W+sC\). Every routing edge stays at least \(J^0_e>0\); the derivative cost only decreases when a routing strength increases, since \(\coth\) decreases. Every monomial derivative is nonnegative. Summing RS25 over all routes consequently makes the derivative of the interpolating expectation nonnegative. This proves RS27 simultaneously for all monomials at the identical, fixed nonnegative field.

At a fixed finite \(H\), there are only finitely many distinct pair coordinates, although the representation of \(W_H\) by walks is countably infinite. The original Neumann series converges because \(6\beta/q<1\). The stronger condition \(r<1\) makes the routed response budget finite. One may truncate walks, use the finite interpolation, and take the limit of the finitely many couplings and finite partition functions. Equivalently the nonnegative derivative sums have the displayed convergent majorant. This uses no derivative of an infinite-volume expectation.

For the actual matrices the first walk term is \(\kappa A_H\), with \(\kappa=t\beta/q\). Loops with identical endpoints are constants in the Ising energy and are discarded. Chronological loop erasure of any remaining walk yields a simple path whose edges occur in the original walk. If the walk length is \(\ell\) and the erased length is \(m\le\ell\), then \(0<\rho=\tanh\kappa<1\) gives
\[
 2\rho^{1-m}\sum_{e\in\gamma}D_e
 \le 2\rho^{1-\ell}\sum_{i=1}^{\ell}D_{\{v_{i-1},v_i\}}.
\]
Repeated steps make only the upper bound larger. Reversing a walk need not give the same chronological erased path; that is harmless because the proof routes the two orientations with their own nonnegative half-weights.

The numerical constants in RS30 are correct. At a specified step, an unordered lattice edge has two possible orientations, and the remaining steps have at most \(6^{\ell-1}\) possibilities. Thus its step incidence is at most \(2\ell6^{\ell-1}\). The interaction over unordered endpoints is one half of the oriented walk sum. Multiplying this factor by the factor two in RS25 and the incidence bound yields
\[
 \delta
 =2t\frac{\beta}{q}\sum_{\ell\ge2}
       \ell\left(\frac{6\beta}{q\rho}\right)^{\ell-1}
 =2\kappa\left[(1-r)^{-2}-1\right].
\]
Hence \(\theta=\kappa+\delta=\kappa[2(1-r)^{-2}-1]\), as stated.

This bound works in any finite subset of the cubic lattice. Deleting steps at a boundary only reduces the walk count; it does not change the retained diagonal \(q=t+6\beta\). Disconnected finite sets cause no difficulty. The case \(\beta=0\) is handled directly by vanishing couplings, with no use of a quotient involving \(\tanh0\).

The fixed-\(\beta\) expansion uses \(\kappa=\beta-6\beta^2/t+O(t^{-2})\), \(r=6\beta/[t\tanh\beta]+O(t^{-2})\), and \(F(r)=1+4r+O(r^2)\). It gives precisely the coefficient \(\beta^2(24/\tanh\beta-6)\) in RS6. This is the expansion of an upper comparison parameter, not of the actual transition.

## 4. The actual radial family and positive-field magnetic argument

The used GW upper comparison is valid at nonnegative fields and for all polynomial monomials with repeated coordinates. Its proof gives a noncompact integrability margin \(q-\max_x\sum_yJ_{xy}\ge t>0\). The comparison law is a Gaussian plus Bernoulli a priori field; it is not an exact latent law for the actual radial spins.

Square completion at physical field \(h\) was checked directly. With latent signs \(\varepsilon\), the conditional field has covariance \(\Sigma_H\), mean \(\Sigma_Hh+T_H\varepsilon\), pair interaction \(K_H\), and sign field \(T_Hh\). The sign-independent diagonal terms and determinant cancel from normalized means. Symmetry and the nonnegative Neumann series give
\[
 \Sigma_H\mathbf1\le t^{-1}\mathbf1,\qquad
 T_H\mathbf1\le\sqrt{q/t}\,\mathbf1.
\]

For uniform \(h>0\), RS5 is applied with the numerical field vector \(T_H(h\mathbf1)\) held **fixed during that coupling comparison**. It is not differentiated as though it varied with the interpolating pair matrix. Ising field monotonicity then bounds it by the uniform field \(h\sqrt{q/t}\). Every finite free one-point function at that field is bounded by the infinite original plus mean. Multiplication by the nonnegative \(T_H\) and its row sum proves RS33 with the factors \(h/t\) and \(\sqrt{q/t}\).

The actual continuous-spin limit needed here is supplied by RP, not asserted from a susceptibility estimate. At fixed \(t,\beta\), its retained-diagonal moment recursion gives uniform local exponential-square integrability. Adding vertices and bonds at nonnegative fields makes all local monomial moments increase; their bounded limits determine a full translation-invariant state. The same construction with \(h\downarrow0\) defines \(m_{\rm sp}\). Thus taking the finite bound to the thermodynamic state and then to \(h\downarrow0\) follows the actual order of definition.

The upper original-Ising plus mean is right-continuous in its field at zero. To see the needed direction, bound it by a fixed finite plus-box mean, let the field decrease to zero in that finite box, and then enlarge the box. Monotonicity provides the opposite inequality. No radial positive-field uniqueness theorem is required. The lower bound in RS7 is the complete RP39–RP40 canonical Bernoulli comparison with effective coupling \(\gamma=\beta(t+1)/q\).

The magnetic boundary also retains RP's actual definition. Rescaling \(y=\sqrt q\,\phi\) fixes the a priori law and makes the reference pair parameter \(\beta/(t+6\beta)\) increase. This proves that the **positivity set** of physical magnetization is an upper interval. It does not assert monotonicity of its numerical magnitude. Consequently the implication from zero magnetization to \(\beta\le\beta_{\rm sp}(t)\) used in RS9 is justified.

For the lower endpoint put \(a_c=6\beta_c/\tanh\beta_c\). The derivative of \(x/\tanh x\) is positive, and \(F\) increases on \([0,1)\). If \(t>a_c\), its proposed denominator is positive and direct inversion gives
\[
 \beta=\beta_-(t)
 \quad\Longrightarrow\quad
 \kappa=\frac{\beta_c}{F(a_c/t)}<\beta_c,\qquad
 r\le a_c/t<1.
\]
Therefore \(\theta\le\beta_c\). Original nearest-neighbor critical continuity makes the upper side of RS7 vanish even at equality. The old lower comparison makes every \(\beta>\beta_+(t)\) magnetized. These two facts give the explicit two-sided window, without any statement about behavior at the actual boundary. Expanding the two rational endpoint expressions gives all three coefficients in RS35. The relaxation \(\tanh x\ge x/(1+x)\) has the correct direction and supplies the weaker rational endpoint used by the checker.

## 5. Spatial covariance and sources of arbitrary size

The finite entrywise comparison is
\[
 c_tG_{H,\gamma}
 \le C_{{\rm rad},H}
 \le \Sigma_H+T_HG_{H,\theta}T_H.
\]
The lower comparison includes diagonal coordinates and all repetitions. At fixed parameters, extend finite matrices by zero and exhaust the lattice. Resolvent entries increase by their killed-walk series. The original free Ising two-point entries increase by GKS. All summed factors are nonnegative, so monotone convergence passes the whole convolution. Its limit is finite entrywise even at criticality, since \(G_\theta\le1\) and the resolvent row sums are bounded. This step does not need an infinite-volume \(K\)-state or a summable \(G_\theta\).

The kernel \(P=t(tI+\beta L)^{-1}\) has the geometric-walk expansion in RS39 with total mass one. Its geometric mean is \(6\beta/t\), its nonzero-step probability is \(\eta=6\beta/q\), and an endpoint at \(x\) requires at least \(|x|_1\) steps. These facts prove the two bounds in RS40. They express only the kernel in the comparison; they are not a representation of the interacting radial field by independent walks.

For finitely supported \(b\ge0\), GW compares each coefficient of an even moment with nonnegative weights. Exact Gaussian integration and RS5 then produce RS42. The finite killed-walk sources \(T_Hb\) converge **in \(\ell^1\)** to \(\sqrt{q/t}\,Pb\): they increase coordinatewise, and their masses increase to the conservative infinite row mass. Bounded Ising spins let one truncate that transformed source, pass fixed local moments, and remove the uniformly small tail. The Gaussian variance converges as well. No finite-domain translation invariance or unwarranted matrix commutation is invoked.

After this infinite-volume passage, for every fixed spin configuration \(X_\theta(Pb)\) is the \(P\)-average of translated copies of \(X_\theta(b)\). Jensen for the convex function \(u^{2k}\), followed by translation invariance of the original free state, proves RS43. The covariance quadratic form satisfies
\[
 0\le(b,Pb)\le\|b\|_2^2
\]
because \(P\) is a positive resolvent and an average of translations. The independent Gaussian even-power expansion has nonnegative coefficients. Increasing its variance and then each even Ising moment yields exactly RS12.

For a general nonnegative \(b\in\ell^1\), RP's uniform site moments and Minkowski show convergence of source truncations in each finite \(L^p\). Tonelli gives absolute almost-sure convergence. The Ising source is bounded by \(\|b\|_1\). Thus the comparison holds for every stated source, without a relation between its spatial size and \(t\).

When \(\theta\le\beta_c\), GKS raises each original source moment to its critical value. The independently reconstructed GW pairing argument includes repeated labels: in the total current each component contains an even number of marked occurrences, so the component of the first occurrence contains another, even when physical sites coincide. Switching and a union bound give the pairing recursion. Its positive-source sum bounds the critical \(2k\)-th moment by \((2k-1)!!V_c(b)^k\).

Finally \(V_c(b)\ge\|b\|_2^2>0\) uses the positivity of \(b\), nonnegative Ising correlations, and diagonal one. Combining the independent Gaussian variance \(\|b\|_2^2/t\) with \((q/t)V_c(b)\) gives the factor \(1+(6\beta+1)/t\) in RS13. This is the correct coefficient. The moment estimate implies exponential integrability via the cosh series; global flip symmetry removes odd moments and absolute summation gives RS45 for every complex amplitude. A modulus estimate is never differentiated to obtain moment signs.

The restriction to nonnegative sources is preserved. For signed sources the inherited absolute-value argument has \(V_c(|b|)\); nothing here identifies it with \(V_c(b)\).

## 6. Static audit of the one-run finite calibration

The complete 435-line source and 516-line output were read. The program enumerates spin weights proportional to products of denominator plus numerator times spin monomials. Independently, it enumerates all FK edge states with integer numerators and cluster factors. The omitted common denominators cancel separately within each law. Thus the use of rational \(\tanh J_e\) and rational \(\tanh h_x\) gives exact arithmetic, not rounded physical couplings.

The ghost is always present but contributes no extra sign when isolated. Union-find cluster construction, parity masks, physical derivative masks, endpoint conditioning and path conditioning have the correct conventions. All parity sets are tested, including odd sets in nonzero fields. The general finite graphs are not mislabeled as cubic subgraphs. The separate walk stage uses three actual cubic subsets.

The fixed loops account for 192 spin/FK identities and 936 physical edge derivative cases. The 84 path scenarios give 1680 source/path cases for each of the seven recorded response and conditioning statements. The walks of lengths one through seven total 2218; the saved step-incidence, reversal and unordered-pair counts are consistent with those loops. The budget stage deliberately uses the smaller rational lower bound \(\kappa/(1+\kappa)\) for \(\tanh\kappa\), hence a larger valid cost. Formal critical parameters in the window stage are not estimates of the actual \(\beta_c\).

The saved execution began at **2026-10-09T10:48:43.147988+00:00**, ended at **10:48:43.411903+00:00**, and records Python **3.12.14**, **PASS**, and **18855 assertions**. The source first writes a running record, preserves full source and traceback upon failure, and refuses an ordinary rerun once the output exists. There is no recorded failure or resumption in this RS run.

No concrete mathematical discrepancy arose to justify another run. **This independent review executed no new or old mathematical checker.** The finite cases calibrate identities and constants; the analytic proofs establish the graph-independent and thermodynamic conclusions.

## 7. Primary-source scope and provenance limits

The new finite framework was checked directly against C. M. Fortuin, P. W. Kasteleyn and J. Ginibre, *Correlation Inequalities on Some Partially Ordered Sets*, CMP 22 (1971), 89–103:
<https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf>.

Fresh reading covered the complete Proposition 1, its lemma and proof, printed pp. 90–93, and the complete random-cluster application, printed pp. 100–102, including (3.29)–(3.33). The retrieved scan has 15 pages. Web records are turn309view0, turn310view0 and turn314view0; renderer ranges include 75–224 and 464–576. These are text-extraction reads, not a claimed screenshot audit. The explicit ghost proof, derivative normalization and routed application were checked directly in RS. FKG association and the cluster-parity representation are classical; this review makes no exhaustive priority assertion for the path corollary.

The original critical input was freshly matched to Aizenman–Duminil-Copin–Sidoravicius, arXiv:1311.1937v3, 29 June 2014:
<https://arxiv.org/pdf/1311.1937v3>.

The definitions (1.1)–(1.4), assumptions C1–C4, transition convention, Theorem 1.2 and the reflection-positive/transient nearest-neighbor specialization in Corollaries 1.4–1.5 were read in turn309view1, turn310view1 and turn314view1, renderer ranges 48–177 and 246–465. The nearest-neighbor model on \(\mathbb Z^3\) meets those assumptions. Its exponent-field convention is obtained by multiplying the source paper's physical field by a fixed positive inverse temperature, leaving the zero-field limit unchanged. No normalization-sensitive numerical coupling or infrared constant is imported.

The long ADCS current proof is a published, already adopted input, not a newly repeated full historical proof audit. Likewise RS41 uses only qualitative strictly-subcritical susceptibility from Duminil-Copin–Tassion, arXiv:1502.03050v3, as identified and audited in the complete GW proof/review; this review does not claim a new rereading of that whole paper or its older backbone ancestors. The complete new finite comparison does not use that susceptibility theorem.

For inherited continuous-spin work, the exact GW and RP proofs and reviews above were freshly read. Their repeated doubled-variable and moment arguments were rechecked where RS uses them. The separately reviewed FSS, MSW, GC and RE chains remain ancestors at their recorded scopes; unrelated infrared, endpoint and checker work was not freshly rerun. In particular no RP local hard-endpoint statement is used to infer an RS critical window.

The root repository guide and own ENTRY, input/problem and input/README had been read fully at this branch's intake. AGENTS2 was not read. No other unit was read for this RS review, and no other unit, author artifact, README, report, git state or forum object was modified.

## 8. Final scope and research consequence

The accepted new mechanism converts the specific Gaussian-mediated walk interactions into an original nearest-neighbor coupling shift with a finite geometric cost. It removes the old global-susceptibility factor from this coupling comparison. Through an actual positive-field bound it yields
\[
 \beta_-(t)\le\beta_{\rm sp}(t)\le\beta_+(t),
 \qquad \beta_{\rm sp}(t)=\beta_c+O(t^{-1}),
\]
for every sufficiently large real \(t\), with the explicit displayed range \(t>a_c\). It also gives an entrywise spatial envelope and even-moment control for every nonnegative \(\ell^1\) source on the stated comparison curve.

The curve \(\beta_-(t)\) is proved demagnetized; it is not proved critical. At fixed \(t\), a growing source may have radial variance negligible relative to its original critical Ising variance. An upper even-moment envelope does not prevent that. Subtracting second-moment products from fourth moments of two different comparison laws would not preserve these inequalities and does not establish a connected-cumulant floor.

The remaining original-model obligation is uniform thermal control of growing-source moments over the displayed \(O(t^{-1})\) interval, or a separate non-Gaussian original-current mechanism. No fixed pure-power exponent, all-real-mesh distributional limit, full Schwartz mixed-moment limit, original non-Gaussianity, full OS/clustering package, smooth off-diagonal kernels or Möbius covariance is proved here.

**Final verdict: PASS, with no requested author revision, for the exact frozen objects in Section 1 and their stated limits.**
