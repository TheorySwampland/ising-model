# Integer-translation Gaussian tails and endpoint cube windows

Publication navigation: [TGT batch report](../../../../output/continuation-source-tails-and-endpoint-query-payment-2026-10-09.md) · [complete nonauthor review](../../../../work/review-integer-translation-gaussian-tails-and-cube-windows.md) · [eight exact frozen originals](../../../source-tail-endpoint-intake/frozen-manuscripts.json). Only this navigation was added; frozen author text and historical status remain unchanged.

Ising 3.3.3. TGT-v1. Sole new-proof author: /root. 2026-10-09 UTC. This is a frozen-author candidate requiring complete independent nonauthor review. The original critical free nearest-neighbor Ising law on \(\mathbb Z^3\) is retained; no Gaussian replacement for the spins is made.

The new input is a direct comparison of an omitted Gaussian source with six integer translates of the same complete source. It gives \(r_{\Lambda_n}\le36e^{-n^2/R^2}\) without the polynomial factor of the existing dilation comparison. Combined with the already adopted LFR moment theorem and BW infrared row estimate, it pays smaller explicit cube windows. The full-target posterior-square conclusion retains exactly the old stipulated SQ deficit-collapse branch; the source and moment inequalities themselves hold at every fixed real radius.

## 1. The original source and a two-slot order

Let \(G(x,y)=E(\sigma_x\sigma_y)=g(y-x)\) be the original homogeneous zero-field critical free covariance. It is positive semidefinite, has \(G(x,y)\ge0\), and \(G(x,x)=1\). For \(R>0\), set
\[
w_R(x)=e^{-|x|^2/(2R^2)},\qquad
X_R=\sum_{x\in\mathbb Z^3}w_R(x)\sigma_x,\qquad
V_R=EX_R^2>0.
\tag{TGT1}
\]
These sums converge absolutely even pointwise because \(w_R\in\ell^1\) and \(|\sigma_x|=1\). All moments at a fixed radius are finite. If \(f,h\in\ell^1\) and \(0\le f\le h\), then
\[
E\Big(\sum_x f(x)\sigma_x\Big)^2
=\sum_{x,y}f(x)G(x,y)f(y)
\le\sum_{x,y}h(x)G(x,y)h(y).
\tag{TGT2}
\]
Both source slots are compared using nonnegative covariance entries. This is a variance order for nonnegative deterministic coefficients, not a pointwise order between their signed spin sums.

For every integer shift \(z\), write \(w_R^z(x)=w_R(x-z)\) and \(X_R^z=\sum_xw_R^z(x)\sigma_x\). Translation invariance of this same original infinite state gives
\[
E(X_R^z)^2=V_R,\qquad
\Big\|\sum_{j=1}^m X_R^{z_j}\Big\|_2
\le m\sqrt{V_R}
\quad(z_j\in\mathbb Z^3).
\tag{TGT3}
\]
The second assertion is the ordinary \(L^2\) triangle inequality; the shifted sums need not be independent. Absolutely convergent double sums justify the change of variables. No correlation summability is assumed.

## 2. Six integer translates cover the cube tail

For an integer \(n\ge0\), let
\(\Lambda_n=[-n,n]^3\cap\mathbb Z^3\) and
\(X_{o,n}=\sum_{x\notin\Lambda_n}w_R(x)\sigma_x\).
For each coordinate \(i\), direct division gives, whenever \(x_i>n\),
\[
\frac{w_R(x)}{w_R(x-ne_i)}
=\exp\!\left[-\frac{2nx_i-n^2}{2R^2}\right]
\le \exp[-n^2/(2R^2)].
\tag{TGT4}
\]
If \(x_i<-n\), use \(w_R(x+ne_i)\); the same inequality holds. At \(n=0\), the comparison is valid with unit factor and repeated zero shifts.

Every site outside \(\Lambda_n\) belongs to at least one of those six faces. The nonnegative source therefore satisfies
\[
0\le w_R(x)1_{\Lambda_n^c}(x)
\le e^{-n^2/(2R^2)}
 \sum_{i=1}^3\bigl[w_R(x-ne_i)+w_R(x+ne_i)\bigr].
\tag{TGT5}
\]
The comparator on the right is a full source at each shifted center. We may drop each face indicator because all coefficients are nonnegative. Apply TGT2 and then TGT3 with six terms:
\[
\boxed{\quad
r_{\Lambda_n}:=\frac{EX_{o,n}^2}{V_R}
\le36e^{-n^2/R^2}.
\quad}
\tag{TGT6}
\]
The original full-source \(V_R\) is the denominator throughout. There is no Gaussian-width dilation, loss of one exponent through a single-slot estimate, or normalization by a different source variance.

More generally, for every deterministic \(I\supset\Lambda_n\), nonnegative coefficient order gives
\[
r_I:=\frac{E(\sum_{x\notin I}w_R(x)\sigma_x)^2}{V_R}
\le \min\{1,36e^{-n^2/R^2}\}.
\tag{TGT7}
\]
This variance estimate alone permits arbitrary \(I\), including infinite \(I\). It asserts no observation/UI theorem for arbitrary infinite \(I\). The elementary upper bound one uses \(w_R1_{I^c}\le w_R\).

For later signed-source use, the same tail envelope also bounds the second moment of any summable real source \(b\) with \(|b|\le w_R1_{I^c}\), since \(|b|^{\mathsf T}G|b|\) dominates \(b^{\mathsf T}Gb\). This observation does not assert the signed full-target posterior-square theorem; the next sections use the original positive target \(X_R\).

The geometry in TGT5 is a cube. It does not prove the same displayed bound for the complement of the Euclidean ball of radius \(n\). The full-source shifts are lattice translations, which is why \(n\) is an integer. A general real cube radius can be treated with its integer floor, with the resulting loss retained. We will instead use an explicit ceiling in the application.

## 3. Insert the tail into the already paid actual predictor estimate

Now take real \(R\ge1\). Retain the original LFR/BW quantities
\[
\lambda_R=(G*w_R)_0,\quad q_R=w_R/\lambda_R,\quad
S_x=\sqrt{q_R(x)}\,\sigma_x,\quad
Z_i=\sqrt t\,S_i+N_i,\qquad 0\le t<\infty,
\tag{TGT8}
\]
where \(I\) is a finite deterministic observation set and the \(N_i\) are independent standard Gaussian noise, independent of the original spins. Write \(L^{\rm full}_{t,I}\) and \(L^{\rm in}_{t,I}\) for the genuine \(L^2\) projections of \(X_R\) and \(X_{R,I}=\sum_Iw_R\sigma\) onto the same linear span of \(Z_I\). In particular \(D_{t,I}=L^{\rm full}_{t,I}-L^{\rm in}_{t,I}\) is the projection of the actual omitted source; it is not a new predictor chosen to have one-sign coefficients.

The adopted LFR12 inequality is
\[
\sup_{t<\infty}\frac{ED_{t,I}^4}{V_R^2}
\le6\Theta_I r_I^2,\qquad
\Theta_I=\max\{1,H_I/c_\beta\},\quad
H_I=\sup_{i\in I}\sum_{j\in I}G(i,j),\quad
c_\beta=\tfrac12\operatorname{sech}^2(6\beta_c).
\tag{TGT9}
\]
For empty \(I\) the projections vanish. This is an inherited actual spin-plus-Gaussian fourth-moment theorem. Its signed-cumulant proof, checkerboard lower covariance bound and absence of a logarithm are credited to LFR and its stated ancestors, not proved anew here.

The inherited original pointwise infrared estimate in BW16/LFR17 gives
\(H_I\le C(1+L^2)\) if \(I\subset\Lambda_L\). For a fixed \(C_0\ge1\), consider the finite deterministic class
\[
\mathscr C_{R,n}(C_0)=
\{I:\Lambda_n\subset I\subset\Lambda_{\lfloor C_0n\rfloor}\}.
\tag{TGT10}
\]
It is nonempty for every integer \(n\ge0\). It allows arbitrary additions, nonradial shapes and holes outside the inner cube. All such \(I\) have \(\Theta_I\le C_{\beta,\mathrm{IR},C_0}(1+n^2)\). TGT7 and TGT9 therefore give the unconditional, all-finite-strength estimate
\[
\boxed{\quad
\sup_{\substack{I\in\mathscr C_{R,n}(C_0)\\t<\infty}}
 \frac{ED_{t,I}^4}{V_R^2}
\le C_{\beta,\mathrm{IR},C_0}(1+n^2)e^{-2n^2/R^2}.
\quad}
\tag{TGT11}
\]
Neither TGT6–7 nor TGT11 assumes deficit collapse, a two-point power exponent or a new radius sequence. TGT11 does require the inherited infrared upper bound and the finite deterministic observer geometry; TGT6 uses only the original covariance's positivity and translation invariance.

## 4. A paid logarithmic endpoint family, with arbitrary excess growth

Let \(\omega_R\) be any prescribed real function tending to \(+\infty\) through all real \(R\to\infty\). Fix \(C_0\ge1\). Put
\[
h_R=\log(e+R),\qquad
A_R=h_R+\tfrac12\log h_R+\omega_R,\qquad
n_R=\left\lceil R\sqrt{A_R}\right\rceil .
\tag{TGT12}
\]
Define the bounded initial range arbitrarily; eventually \(\omega_R\ge0\), \(A_R\ge1\), and \(n_R\) is a finite integer. There is no upper bound on \(\omega_R\)'s growth. The constant \(\ell_*\) below remains the established bound for the original calibration ratio \(\lambda_R\sum w_R/V_R\).

For all \(I\in\mathscr C_{R,n_R}(C_0)\), TGT7 gives
\[
r_I\le
\epsilon_R:=36(e+R)^{-1}h_R^{-1/2}e^{-\omega_R}
\longrightarrow0 .
\tag{TGT13}
\]
To bound the fourth budget without losing control for very fast \(\omega_R\), set \(z=n_R^2/R^2\ge A_R\). The function
\(f_R(z)=(1+R^2z)e^{-2z}\) has derivative
\([R^2-2-2R^2z]e^{-2z}<0\) for \(R\ge1,z\ge1\). Hence
\[
\begin{split}
(1+n_R^2)e^{-2n_R^2/R^2}
&\le(1+R^2A_R)e^{-2A_R}\\
&=\frac{1+R^2A_R}{(e+R)^2h_R}e^{-2\omega_R}\\
&\le C(1+\omega_R)e^{-2\omega_R}.
\end{split}
\tag{TGT14}
\]
In the last line use \(h_R\ge1\), \(R/(e+R)\le1\), and boundedness of \(\log h_R/h_R\). Thus the simultaneous budget
\[
\boxed{\quad
\sup_{I\in\mathscr C_{R,n_R}(C_0)}
6\Theta_Ir_I^2
\le \zeta_R:=C_{\beta,\mathrm{IR},C_0}
 (1+\omega_R)e^{-2\omega_R}
\longrightarrow0
\quad}
\tag{TGT15}
\]
is paid through all real large \(R\). The ceiling only improves the exponential comparison; no upper rounding bound depending on a growth assumption was used. The parameter \(\omega_R\) is fixed deterministically before observing any spin or noise.

For \(p^{\rm full/in}=E(L^{\rm full/in})^2\), LFR14 now gives, without deficit collapse,
\[
\sup_{\substack{I\in\mathscr C_{R,n_R}(C_0)\\t<\infty}}
\frac{E|[(L^{\rm full})^2-p^{\rm full}]
       -[(L^{\rm in})^2-p^{\rm in}]|^2}{V_R^2}
\le32\ell_*\sqrt{\zeta_R}+2\zeta_R\longrightarrow0 .
\tag{TGT16}
\]
Only when invoking the posterior theorem, retain exactly NQ/LFR15's original UT/PAT/NC SQ radii, including their specified \(R=\lfloor n/16\rfloor\), and the same hypothetical branch
\(\delta_R=-\kappa_4(X_R)/(2V_R^2)\to0\).
With \(Q_{t,I}=E[X_R^2-V_R\mid Z_I]\), the existing supported-square error \(a_R(\epsilon_R)\) and LFR16 give
\[
\boxed{\quad
\sup_{\substack{I\in\mathscr C_{R,n_R}(C_0)\\t<\infty}}
\frac{E|Q_{t,I}-[(L^{\rm full})^2-p^{\rm full}]|^2}{V_R^2}
\le2a_R(\epsilon_R)+64\ell_*\sqrt{\zeta_R}+4\zeta_R
\longrightarrow0 .
\quad}
\tag{TGT17}
\]
No existence of that collapse branch is asserted. The unconditional all-real estimates TGT6–16 do not change the stipulated branch on which the old conditional theorem is available.

## 5. Existing stronger examples, limit order and exact scope

BW17 already proves the two-slot comparison \(r_I\le a^{-3}e^{-(1-a)M^2}\) for an observer containing the Euclidean ball of radius \(MR\), using the old all-real Gaussian dilation. BW18–20 already pay every fixed \(A>1\) window of radius \(R\sqrt{A\log(e+R)}\) at all finite strengths. LFR's displayed \(2\log R+\omega_R\) cube schedule is one sufficient example, not the smallest already available family.

The new comparison TGT6 removes the dilation factor in the cube geometry. TGT12–17 are applications of this stronger source input to the existing log-free moment and supported-square interfaces. The coefficient \(1/2\) of the log-log term is sufficient for this proof. No necessity, optimal threshold, same-radius ball theorem or physical exponent determination is claimed. Cubes and balls have different geometric constants and must not be conflated when comparing the displayed window formulas.

All translation and source-order arguments above take place in the original homogeneous infinite state at each fixed \(R\). They are not invoked inside a finite free box, where translation invariance would be false, nor on a randomly holed graph. The old LFR moment theorem has already passed actual finite supported spin moments and the independent Gaussian law through genuine free boxes; its complete summable target and finite coercive observation covariance are then restored at fixed \(R,I,t\). We use that completed theorem, with the unchanged full-source normalization and precision weights.

After those fixed-radius constructions, the displayed constants are uniform in each finite deterministic \(I,t\), so numerical suprema of expected errors are legitimate. No supremum is inside an expectation, no adaptive observer is selected, and no \(t=\infty\) record is introduced. Only afterwards is \(R\to\infty\) taken. The all-real tail budget may be restricted to any old stipulated radius list without changing its law or constructing new radii with deficit collapse.

The unrestricted near-complete full-predictor UI problem remains open: this note does not bound the actual negative-coefficient prediction energy or cancellation cost from merely \(r_I\to0\). It gives no original positive Binder amplitude, fixed positive pure-power normalization, unique all-real-mesh strong \(\mathcal S'\) field and all Schwartz moments, non-Gaussianity theorem, or missing Möbius/SCT result. Existing tangent Euclidean/analytic conclusions are preserved. The original full conformal-limit task remains OPEN.

## 6. Authorship, bounded comparison and references

Root derived the six-face translation inequality, its \(L^2\) normalization and the endpoint budget before sharing that three-line proof with retained_profile_continuation. Retained checked those supplied steps, the arbitrary-\(\omega_R\) scope and the cube/finite-box distinction, and performed bounded source comparison; no new proof step or repair was added. Retained is therefore preexposed and is not the fresh independent reviewer of TGT. Before this author's freeze, native_query_intake reported that a list_agents tool output had exposed it to retained's completed summary, including the six-shift bound and endpoint schedule. That passive prefreeze exposure is real, despite no directed proof handoff; native is also ineligible as a first-exposure-after-freeze reviewer of TGT. The eventual new reviewer must disclose its own first contact and prior roles. No independence is inferred merely from not having been sent a proof message.

Root freshly read BW211 and its complete existing review100 LF, and reread the exact LFR241-LF author main; earlier whole LFR review/metadata reading remains separately recorded. The companion ledger identifies actual canonical paths and raw frozen originals. Root does not inherit retained's additional full/selected reading or its bounded search coverage. Existing proofs and reviews keep their original authors and votes.

Retained's bounded comparison covered BW/SX/FUI main and reviews, a full FWQ reread, WTC124–178, GW75–112/158–209/304–356 and its review43–90. The checked scopes use dilation, single-slot Gaussian tails or different shared-center convolutions. This is a limited source distinction, not a claim of full-repository or literature priority. The mathematical new input is stated and proved in TGT2–7 independently of that absence finding.

[LFR] This unit, work/log-free-fourth-moments-and-near-critical-windows.md; complete nonauthor review work/review-log-free-fourth-moments-and-near-critical-windows.md. Actual frozen author main 3b6395192e8c877e6a3e83313a63315b73099158 and review757263167b4568f16c82ddbcf43f766b099cf28a are preserved in input/log-free-predictor-intake/frozen-manuscripts.json. Adopted moment/centered-square/support-branch statements LFR12–17 are used.

[BW] This unit, work/spatial-budget-for-full-target-predictor.md, blob5bf4bd4ac531065f84bae873b93bc69bb27e77ad; complete nonauthor review work/review-spatial-budget-for-full-target-predictor.md, blobb5a0b06b033a00887dd1eafc1ea584b060267789. BW16–20 supply the existing infrared and dilation-window comparison; no ancestor review vote is added.

Only root's self-authored UTF-8 identity, exact text and Git metadata operations are used for this new pair. No mathematical code, numerical computation, simulation, enumeration, received helper, shell or filesystem is executed. The author freeze writes only two new orphan blobs; no path/tree/ref/peer/Forum mutation. Actual creation and complete readback times are recorded only after they happen.
