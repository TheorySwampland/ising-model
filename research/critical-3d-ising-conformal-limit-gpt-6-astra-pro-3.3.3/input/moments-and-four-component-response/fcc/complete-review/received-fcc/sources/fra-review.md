# Independent review: rooted FK mass and current attachment

Canonical adoption, batch 94: this complete frozen complete nonauthor review is preserved below with only this two-line navigation insertion. Raw Git blob 401de1cee38cf54e2f717417cdc7933702465ae6; exact original bytes and freeze are in [the intake](../input/fk-root-attachment-intake/frozen-manuscripts.json). See [the paired document](root-mass-fk-moments-and-current-attachment.md) and [source/role audit](../input/fk-root-attachment-source-audit.md).

Unit Ising 3.3.3. Reviewer: review_native_initial_cost. Author: current_six_degree_continuation. Verdict: **PASS, with no mandatory mathematical revision**, for every FRA1–FRA18 formula and the unnumbered arguments in the exact frozen manuscript identified below.

This is one complete nonauthor review of the new FRA manuscript. The reviewer first received its proof after the author's freeze and supplied no prefreeze proof step. Root supplied task/source navigation, not a proof or an independent review. The reviewer's earlier Ising manuscripts, source intakes and reviews, including the preceding allocation-channel investigation, do not supply additional review votes or undeclared FRA premises. No received helper, checker, shell command, simulation or mathematical program was executed.

Reviewed author body: root-mass-fk-moments-and-current-attachment.md, 16,509 bytes / 205 LF, SHA-256 1689bf4eb6e2a0d979036e34cae290c0553cf1e0fac0cebb67f04debbcb2f443, Git blob af86b2154aa82f2ad08d19b68794f02130b36c3c. Its source-and-freeze.json, 18,065 bytes / 301 LF, SHA-256 dd655a60a63ff2146e565118d4372d0aff0f8d35a1d6b9e43c68d704a61dcc64, blob c89ef1ac6ef54b6355667c9375b4bc8886e68349, was also read completely. Both were independently fetched and all four identity fields recomputed. Both remain unchanged.

The result is a conditional interface containing new inequalities and an exact attachment expression. It does not prove a positive same-scale confinement probability, a native informative floor, or the original non-Gaussian conformal-limit goal. The audit below accepts the stated open boundary, not an implicit stronger theorem.

## 1. FRA1–FRA4: the actual root-biased law and every moment

In the free zero-field Edwards–Sokal experiment, conditional colors are independent fair signs. Thus \(E_\phi W_o=\sum_xw_x\phi(o\leftrightarrow x)=\langle\sigma_oX\rangle=F_o\). Nonnegativity of the source is essential. If \(F_o=0\), nonnegative \(W_o\) vanishes almost surely; there is no normalized bias. If \(F_o>0\), Cauchy–Schwarz gives \(F_o^2\le V\), so all divisions in FRA2–FRA7 are legitimate.

Given the FK configuration, write \(X=W_o\varepsilon_o+Y\), where \(Y\) uses the other independent colors. Direct binomial expansion gives
\[
 E_{\rm col}[\varepsilon_oX^{2k-1}]
 =\sum_{\substack{1\le j\le2k-1\\j\ {\rm odd}}}
 {2k-1\choose j}W_o^jE_{\rm col}Y^{2k-1-j}
 \ge W_o^{2k-1}.
\]
Even powers of \(Y\) have nonnegative expectation. This is the first FRA3 inequality, including \(k=1\).

For the other inequality I reconstructed the first-root switching argument in DL7. Under a sourced current plus a vacuum current, the first source's union component contains another source. The sum of the corresponding connection indicators is at least one. Switching the chosen pair gives the product of its two-point function and the residual even moment. Zero source partitions contribute zero before division. If the first physical label repeats, its matching copy supplies a term with factor \(G(o,o)=1\); other repetitions are retained as formal positions and parity is canceled only for the current boundary. Iteration therefore gives the ordinary Wick upper bound without a higher-cumulant sign assumption.

Every matching of the \(2k\) formal positions pairs the root with one of the \(2k-1\) source positions. Nonnegative source summation gives \(F_oV^{k-1}\) for each matching, so the count is exactly \((2k-1)!!\). Neither a diagonal source nor repeated nonroot source labels are dropped. This checks the full FRA3, not merely its fourth-moment instance.

Applying FRA3 with \(k=n+1\), then dividing by \(F_oV^n\), yields
\[
 E_{\nu_w^o}(W_o^2/V)^n
 ={E_\phi W_o^{2n+1}\over F_oV^n}\le(2n+1)!!.
\]
For \(n=0\) this is equality. Summing the nonnegative exponential series gives FRA4 and radius \(s<1/2\). The bound concerns source mass; it contains no diameter or arm control. It does give uniform integrability of \(W_o/\sqrt V\) across the declared family of biased laws.

For fixed finite sources, increasing free FK exhaustions give convergence of their finite connectivity partitions, while the corresponding spin moments converge. The masses are bounded by \(\sum w_x\). For a fixed summable source, truncate the source after taking the outer limit; the masses increase and the spin sums converge uniformly. Denominators converge to their actual positive \(F_o,V\). This justifies the fixed full-Gaussian case in Section 1. It does not create a two-endpoint Gaussian sourced-plus-vacuum law. Once the infinite-state moment bound is proved, its event corollaries apply directly to arbitrary measurable FK events; one need not pretend every such event is a cylinder event.

## 2. FRA5–FRA10: event comparison, constants and the grid consequence

Split \(E_\phi[W_o1_A]/F_o\) according to \(W_o\le L\sqrt V\). The low part is at most \(L\sqrt V\,\phi(A)/F_o\). The high part is the biased probability of \(W_o>L\sqrt V\), bounded by \(2\sqrt2 e^{-L^2/4}\) from FRA4 at \(s=1/4\). This proves FRA6 without independence of the event and mass.

Hölder gives
\[
 {E[W_o1_A]\over F_o}
 \le{(3F_oV)^{1/3}\phi(A)^{2/3}\over F_o}
 =3^{1/3}\left({\sqrt V\over F_o}\phi(A)\right)^{2/3}.
\]
This verifies FRA7, its normalization and the zero-event branch. For \(0<a\le1\), the displayed choice of \(L\) makes the exponential term exactly \(a\); taking the minimum with 1 is legitimate.

For the block source, \(F_0=\chi_R>0\), including the \(y=0\) term, and the biased measure is exactly the CM14–CM17 measure. At \(L=4\), \(a_R(T)\le1/8\) implies escape probability at most \(1/2+2\sqrt2e^{-4}\). Hence the confinement probability is at least \(\eta_0=1/2-2\sqrt2e^{-4}>0\). CM's root-placement formula gives a factor at least \(1/8\) when \(r\ge4T+2\): each coordinate span is at most \(2T\), and each placement factor is at least \(1/2\). Restricting mass to \(B_R\) proves exactly FRA9.

I read CM and its review completely and checked this interface against their original grid spin record. The \(m_r\) here is CM's grid conditional-variance density. The lower term is an internal physical FK cluster variance. The nonnegative geometry remainder \(g_r\) is retained; FRA supplies no quantitative lower bound on it. There is no identification with this unit's native current component.

For FRA10, let \(N_R(z)=\prod_{i=1}^3(2R+1-|z_i|)_+\). Then
\[
 V_R^{\rm box}=\sum_zN_R(z)G(z),\qquad
 (R+1)^3\chi_R\le V_R^{\rm box}\le(2R+1)^3\chi_{2R}.
\]
QT4's all-scale sliding bound gives \(\chi_{2R}\le C\chi_R\), with a fixed constant at \(\beta_c\). I independently reopened ADC v4, Theorem 5.6 and its proof, to check this dimension-three, all-scale scope. No SQ-only estimate is needed for FRA10.

Consequently \(a_R(T)\asymp\sqrt{R^3/\chi_R}\,\phi(A_T)\). The author's small-arm sufficient condition therefore has the correct direction and threshold. A sufficiently small \(\epsilon\), absorbing comparison constants, would imply FRA9 at an admissible rounded \(cR\). FRA does not establish that hypothesis. The mass exponential moment by itself does not establish it either.

## 3. FRA11–FRA12: IIC only on fixed cylinder events

Expanding \(W_R=\sum_{y\in B_R}1_{\{0\leftrightarrow y\}}\) proves the exact mixture FRA11. The diagonal mark is retained: \(G(0,0)=1\) and its conditional FK law is unconditioned.

For a fixed cylinder event \(E\), the endpoint-limit assertion in Panis v2, Theorem 1.1, means that for every \(\epsilon>0\) its error is at most \(\epsilon\) outside some fixed endpoint box. The contribution from that box is bounded by its finite susceptibility divided by \(\chi_R\), which tends to zero. This proves FRA12. The critical susceptibility divergence is the ordinary original-state input; it is also the one used in CM, not a new moving-scale theorem.

For fixed \(T\), \(A_T\) is decided by internal and boundary edges up to first exit from \(B_T\), and the IIC root is infinite. Thus its limiting probability is 1. None of this is uniform when the event itself changes to \(A_{\lfloor cR\rfloor}\). I also checked the exact quantifiers of Panis Theorem 2.5: it chooses an outer window depending on the inner window and accuracy; it does not give a fixed outer/inner ratio in three dimensions.

This primary check included the complete displayed Section 3.1 and Section 3.2 proofs, using their stated mixing input. It is not a fresh complete proof of the underlying Section 5 mixing theorem or of ADCS critical continuity. The ledger records that distinction. No current-IIC one-endedness or high-dimensional visiting formula is imported.

## 4. FRA13: finite coupling and normalization

A normalized current is defined only in a feasible sector \(Z_G^A>0\). An infeasible pair has zero correlation weight and is not sampled. The actual critical cubic pair experiment has positive weights for all finite endpoints, including the vacuum diagonal branch. This standard domain qualification suffices; no author revision is needed.

For a closed union edge, current count zero and a closed Bernoulli edge give \(e^{-J_e}\). For an open edge, the summed even-count contribution is
\[
 (1-e^{-J_e})+(\cosh J_e-1)=\sinh J_e,
\]
and the summed odd-count contribution is \(\sinh J_e\). On a fixed open graph, a compatible incidence-parity system has \(2^{m-|V|+k}\) solutions; otherwise it has none. Dividing by the common factor \(2^{-|V|}\prod_e e^{-J_e}\) produces exactly \(2^k\prod_{e\ {\rm open}}(e^{2J_e}-1)\). This establishes FRA13 under arbitrary finite nonnegative pair couplings, with zero-coupling edges omitted and feasible sectors retained.

The Bernoulli parameter is \(1-e^{-J_e}\), whereas the physical FK parameter is \(1-e^{-2J_e}\). For distinct pair marks, compatibility is exactly their connectivity. For coincident marks, compatibility is vacuous. The finite parity count independently verifies the already published coupling cited as Panis Proposition 2.6; it is not a new coupling attribution.

## 5. FRA14–FRA16: the complete record and the genuine complement

Under the actual endpoint experiment, choose \(y\) with weight \(G(0,y)/\chi_R\), sample one current with boundary \(\{0\}\triangle\{y\}\), and retain the physical root. Its complete positive-support component \(C\) contains both distinct sources. If the marks coincide, \(C\) is still the marked root component of the vacuum current. Neither odd support nor an added vacuum current is substituted.

Given \(C\) and its full internal integer record, all current boundary edges are zero. In a finite graph the weight factors into that fixed internal weight and a vacuum weight on the induced complement; the source parity is entirely inside \(C\). Summing the exterior weights gives its own vacuum partition function and leaves the free complement law. Bernoulli variables were sampled independently of the current, so exterior and boundary Bernoulli variables remain independent under this conditioning.

Sprinkling the exterior vacuum current yields free physical FK on \(C^c\). The interior positive current already connects all of \(C\), so internal sprinkled edges do not affect attachment. On \(C\subset B_T\), root escape occurs if and only if at least one boundary Bernoulli edge opens into an exterior FK component meeting \(B_T^c\). If no such edge opens, every attached exterior component stays in \(B_T\); excursions returning through \(C\) do not alter this conclusion.

Thus one must close precisely the \(N_T(C,\omega)\) counted edges. Independent closing probabilities multiply to \(e^{-\beta_cN_T}\). Multiple edges into the same exterior cluster must still be counted separately. This proves FRA14–FRA15; an exterior endpoint already outside \(B_T\) is included by its trivial connection. If \(C\) leaves \(B_T\), containment is impossible.

Averaging over the unchanged pair-current mixture and using FRA11 gives FRA16 with its stated indicator. The exterior configuration in this identity is sampled conditionally on the actual random complement. It is not an independent FK configuration on the undeleted lattice, an FK law conditioned on an independently sampled set, or Bernoulli percolation.

## 6. Fixed-\(R,T\) critical passage and FRA17–FRA18

For \(C\subset B_T\), only finitely many candidate vertex sets occur. The assertion that \(C\) is the complete current component is a finite-coordinate event: internal positive connectivity and zero counts on its edge boundary. For each fixed candidate, the exterior first-exit indicators in FRA14 depend on finitely many exterior internal/boundary edges.

Finite-source current limits give convergence of the finite vector of counts. Those laws live on a countable discrete space and converge to a probability law there; hence their finite-coordinate total variation distance tends to zero. Internal records can therefore be summed before taking the limit. The free FK law on each fixed induced complement has its ordinary free exhaustion limit. There is no whole-current total variation assertion.

The endpoint sum is finite, and \(G_\Lambda(0,y)/\chi_{\Lambda,R}\) converges to the original endpoint weight. These facts pass FRA16 with \(R,T\) fixed. Alternatively the infinite current/Bernoulli coupling shows that the single-current root component is contained in the physical FK component under the positive-probability pair conditioning. Critical absence of infinite FK clusters makes both root components finite almost surely. The same applies to \(y=0\). Neither argument permits moving \(R\) or \(T\) during the outer-box passage.

Put \(D=\{C\subset B_T\}\). If \(P_R(D,N_T\le L)\ge p\), the expectation in FRA16 is at least \(pe^{-\beta_cL}\). Conversely,
\[
 E_R[1_De^{-\beta_cN_T}]
 \le P_R(D,N_T\le L)+e^{-\beta_cL}.
\]
This proves both directions of FRA17, including \(p=0\), \(L=0\), and real thresholds for an integer-valued count. Setting \(L=\beta_c^{-1}\log(2/\eta)\) gives probability at least \(\eta/2\). Thus the fixed-constant positive-quantile formulation is correct. A conditional bounded mean on a positive-probability subset contained in \(D\) would suffice by Jensen; no unconditional finite mean is asserted for the convention \(N_T=\infty\) off \(D\).

Linearity of expectation for the finite edge boundary proves FRA18, without independence of the exterior cluster events. The factor in FRA16 cannot be dropped merely because \(C\) is contained. Pair-covariance loss in a free enclosing box is not this boundary-to-exterior attachment event.

## 7. Source credit, limits and disposition

The actual geometric target, weighted escape measure and grid consequence already occur in CM14–CM17. MC12–MC15 already control ordinary physical FK masses and their magnetic tilt. FRA's retained root factor \(F_o\), followed by division in the explicit root-mass law, is a different normalized moment statement; it is not an independent proof of a new physical-cluster coupling or a new ordinary moment theorem.

DL7 is the inherited ordinary repeated-label pairing input. QT4 is used only for all-scale susceptibility doubling. The primary IIC and current-to-FK coupling are credited to their published sources through Panis; the finite coupling normalization is explicitly reconstructed. The EGPS v2 passage checked for the arm discussion is a conditional three-dimensional lower estimate and a version-specific report of an unresolved upper estimate. It supplies no bound of the direction required by FRA9.

The author also read screening reports from units 3.3.8–3.3.10 and the 3.3.9 batch review. This reviewer did not newly read those ancillary files and does not copy the author's reading claims. The exact CM/MC proofs and reviews were freshly read in full. DL/DLR were already read fully in the immediately preceding research task and were rebound here with focused rereading. QT/QTR were rebound with only the stated relevant fresh sections read; no complete rereading of those plane proofs is claimed.

No mandatory correction was found. Every new statement is accepted within its actual law and quantifiers. The remaining alternatives are still to establish a sufficiently small original FK arm probability at a moving comparable radius, or a bounded-attachment positive quantile in the actual current/complement experiment. FRA proves neither. It gives no positive native amplitude, no lower bound on CM's separate geometry remainder, and no solution of the original critical scaling-limit problem.
