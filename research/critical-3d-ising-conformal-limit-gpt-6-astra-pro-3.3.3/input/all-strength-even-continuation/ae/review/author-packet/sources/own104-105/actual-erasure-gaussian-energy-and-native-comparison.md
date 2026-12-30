# Actual erasure–Gaussian energy comparison from local posterior bias
Publication navigation: [batch report](../../../../../../../output/continuation-erasure-gaussian-native-comparison-2026-10-09.md) · [complete nonauthor review](review-actual-erasure-gaussian-energy-and-native-comparison.md) · [exact frozen originals](../../../../../../erasure-gaussian-intake/frozen-manuscripts.json). Historical author-stage statements retain their original freeze scope.


2026-10-09 UTC. Ising 3.3.3. Author: retained_profile_continuation. New manuscript EGC, version 1; independent nonauthor review pending. Root supplied the research direction and requested exact-law checks, but did not supply a new step of this proof. Existing author and review roles are separated in the companion source record.

The result below compares the complete original rational-erasure experiment with the complete original Gaussian experiment at the **same fixed dose**, including a common original native odd-component hard record. The error is controlled by a local squared-correlation sum and the initial one-spin posterior bias. An independent exponential reveal process is an intermediate experiment. Its full finite-dose comparison is proved by a two-parameter interpolation; it is not inferred from a single-query limit or applied to an adaptive selection policy.

In the natural-plane calibration, the resulting error tends to zero on the existing SQ scales without a Binder assumption. Combining this comparison with the already proved [MNP] Gaussian-native theorem transfers its fixed-dose native-information disappearance to the original complete rational-erasure background on the same SQ branch with \(\delta_R\to0\). Neither a positive native lower bound nor recovery of the entire hard plane follows. The original non-Gaussian conformal-limit problem remains open.

## 1. Finite experiment and quantities that actually enter the error

Let \(\mu\) be a finite free zero-field pair-ferromagnetic Ising law, with finite nonnegative couplings. Let
\[
 G_{ij}=E_\mu\sigma_i\sigma_j,\quad
 X=\sum_x w_x\sigma_x,\quad w_x\ge0,\quad
 F_i=(Gw)_i,\quad V=EX^2>0.
 \tag{EGC1}
\]
Rates \(q_i\ge0\) are deterministic and are never recalibrated after observation. Write
\[
 A=\sum_iq_iF_i^2,\quad
 B_i=\sum_jq_jG_{ij}^2,\quad
 B=\sup_{i:q_i>0}B_i,\quad q_*=\sup_iq_i .
 \tag{EGC2}
\]
If every rate is zero, all comparison differences below are zero and set \(B=q_*=0\) and \(\eta=0\). No lower bound on a nonzero rate is assumed. If \(K=\sqrt qG\sqrt q\) has operator norm at most \(\rho\), then
\[
 A\le \rho V.
 \tag{EGC3}
\]
Indeed \(d_i=\operatorname{Cov}(X,\sqrt{q_i}\sigma_i)\) satisfies
\((a^{\mathsf T}d)^2\le V a^{\mathsf T}Ka\) for every \(a\); take the supremum over unit \(a\). This is an ordinary covariance Cauchy–Schwarz argument, not a conditional covariance Loewner comparison.

Let \(U\) be geometry metadata independent of the fresh spin sample, Gaussian noises, and all new reveal clocks. A set \(S=S(U)\) is known from \(U\); the common initial hard record is
\(\mathcal H=\sigma(U,\sigma_S)\). Its local bias parameter is
\[
 \eta=\sup_{i:q_i>0}E\{E[\sigma_i\mid\mathcal H]^2\}.
 \tag{EGC4}
\]
The supremum is over expectations, not over realizations of the hard record. In particular it may be small even though sites occasionally belong to \(S\). For no initial pins take \(U\) constant, \(S=\varnothing\), and \(\eta=0\).

Use the actual Brownian observation
\[
 Y_i(t)=t\sqrt{q_i}\sigma_i+B_i^{\rm Br}(t)
\]
and its complete history \(\mathcal G_t\). At \(t>0\), the endpoint divided by \(\sqrt t\) is \(\sqrt{tq_i}\sigma_i+N_i\); the additional Brownian bridges carry no spin information. Independently choose clocks \(T_i\sim{\rm Exp}(q_i)\), with \(T_i=\infty\) at zero rate, and let \(\mathcal E_h^{\exp}\) record all reveal indicators and the spins revealed by time \(h\). Knowing the actual clock times adds only independent metadata conditional on their indicators and is also permitted. Put
\[
 \mathcal O_{t,h}=\mathcal H\vee\mathcal G_t\vee\mathcal E_h^{\exp},
 \quad P_{\mathcal H}(t,h)=E\{E[X\mid\mathcal O_{t,h}]^2\}.
 \tag{EGC5}
\]
A Gaussian coordinate is retained even when its spin is already pinned. Each geometry and mask remains independent of the original spin sample before the indicated hard values are revealed.

## 2. The normalized single-pin inequality

In any realized finite Gaussian/hard background, the unpinned spins have the original nonnegative pair couplings on the remaining induced graph and arbitrary real local fields. Known neighboring pins contribute ordinary signed fields. This is the only kind of conditioned Ising law used here.

For an unpinned \(j\), define
\[
 m_j=E[\sigma_j\mid\mathcal O_{t,h}],\quad v_j=1-m_j^2,\qquad
 a_{ij}=\frac{E[\sigma_i\mid\mathcal O_{t,h},\sigma_j=+1]
                   -E[\sigma_i\mid\mathcal O_{t,h},\sigma_j=-1]}2 .
\]
Theorem 1.1 of [DSS], with the added field tending to infinity only at \(j\), followed by zero-field domain monotonicity, gives
\[
 0\le a_{ij}\le G_{ij},\qquad
 0\le a_j^X:=\sum_xw_xa_{xj}\le F_j .
 \tag{EGC6}
\]
This normalized half-difference is the already used mechanism in [GN]9 and [MNP], Section 7. It is stronger than merely writing \(\operatorname{Cov}\le G\) and must not be obtained by dividing that weaker assertion by a small variance. In the remaining zero-field graph the plus/minus half-difference is its two-point function; it is at most the original \(G\). The case \(i=j\) gives the bound \(1=G_{jj}\); pinned target coordinates have half-difference zero.

Binary regression is exact:
\[
 c_{ij}:=\operatorname{Cov}(\sigma_i,\sigma_j\mid\mathcal O_{t,h})
            =v_j a_{ij},\qquad
 c_j:=\operatorname{Cov}(X,\sigma_j\mid\mathcal O_{t,h})
            =v_j a_j^X .
 \tag{EGC7}
\]
For an already pinned \(j\), set every term involving its reveal gain to zero. No division by \(v_j=0\) is made. All remaining finite pin patterns have positive probability; the Gaussian likelihood is strictly positive.

Two useful bounds, including that convention, are
\[
 0\le \frac{c_{ij}^2}{v_j}=a_{ij}^2v_j\le G_{ij}^2,\qquad
 0\le \frac{c_j^2}{v_j}-c_j^2
       =(a_j^X)^2v_jm_j^2\le F_j^2m_j^2.
 \tag{EGC8}
\]
Thus there is no inverse-variance moment or deterministic small-field assumption in the proof.

## 3. Actual local bias under both observation processes

For any bounded spin target \(Z\), finite Gaussian filtering gives
\[
 \partial_t E\{E[Z\mid\mathcal O_{t,h}]^2\}
 =\sum_jq_jE\operatorname{Cov}(Z,\sigma_j\mid\mathcal O_{t,h})^2.
 \tag{EGC9}
\]
One way to verify this finite identity is to differentiate the bounded finite Gaussian-mixture likelihood. Equivalently its normalized posterior mean has differential
\(\sum_j\sqrt{q_j}\operatorname{Cov}(Z,\sigma_j\mid\mathcal O_{t,h})\,dI_j(t)\)
in its own innovation Brownian motions; Itô isometry gives EGC9. The common hard record is kept in that same filtration.

For the independent reveal clocks, memorylessness and conditional binary regression instead give
\[
 \partial_h E\{E[Z\mid\mathcal O_{t,h}]^2\}
 =\sum_j q_j E\!\left[
  \mathbf1_{\{j\ {\rm unpinned}\}}
  \frac{\operatorname{Cov}(Z,\sigma_j\mid\mathcal O_{t,h})^2}{v_j}
                    \right].
 \tag{EGC10}
\]
The unrevealed clock has rate \(q_j\); already revealed or initially pinned sites have zero increment. The indicator can be suppressed if the zero convention is retained. The indicators, including every failure flag, are part of the observation. Their probabilities contain no hidden spin-dependent selection factor.

Apply EGC9 to \(Z=\sigma_i\) at \(h=0\), using \(|c_{ij}|\le G_{ij}\), and integrate from \(0\) to \(t\). Then hold the actual Gaussian record fixed and apply EGC10 and EGC8 from hard time \(0\) to \(h\). The result is
\[
 E m_i(t,h)^2\le E\{E[\sigma_i\mid\mathcal H]^2\}
                       +(t+h)B_i .
 \tag{EGC11}
\]
This estimate is averaged over the true spins, noises, native metadata and masks. It is not a claim of small magnetization at each pin history. In particular a revealed \(\sigma_i\) still has \(m_i^2=1\), with its actual small reveal probability included.

## 4. Complete finite-dose comparison, then the original rational erasure

Subtract EGC9 from EGC10 for \(Z=X\). EGC8 and EGC11 give
\[
 0\le(\partial_h-\partial_t)P_{\mathcal H}(t,h)
 \le \sum_iq_iF_i^2 E m_i(t,h)^2
 \le A\{\eta+(t+h)B\}.
 \tag{EGC12}
\]
Integrate this identity along \(h\mapsto (s-h,h)\), for \(0\le h\le s\). Both coordinates remain nonnegative. Endpoint derivatives are understood one-sided, or the identity may first be integrated away from them and then continued. Consequently
\[
 \boxed{\
 0\le P_{\mathcal H}^{\exp}(s)-P_{\mathcal H}^{G}(s)
       \le A\{s\eta+s^2B\},\qquad s\ge0,}
 \tag{EGC13}
\]
where the superscripts mean \((t,h)=(0,s)\) and \((s,0)\). This is a full observation-energy comparison at each finite dose. Its proof controls all intermediate independent-pin histories and does not replace them with the initial history.

Now let the original rational record retain independent flags with
\[
 p_i^{\rm rat}(s)=\frac{s q_i}{1+s q_i};
 \qquad P_{\mathcal H}^{\rm rat}(s)
  =E\{E[X\mid\mathcal H,\mathcal E_s^{\rm rat}]^2\}.
 \tag{EGC14}
\]
The exponential probability \(1-e^{-s q_i}\) is at least \(p_i^{\rm rat}\). Starting with the rational record, add independent flags with probabilities
\[
 \zeta_i(s)=1-(1+s q_i)e^{-s q_i},\qquad
 0\le\zeta_i(s)\le (s q_i)^2/2 .
 \tag{EGC15}
\]
The union has exactly the exponential mask law. The displayed upper bound follows by integrating \(x e^{-x}\le x\). The additional mask decomposition is independent of spins and reveals no further spin information beyond the union values. Revealing these extra flags sequentially, the gain at a newly revealed \(i\) is at most \(F_i^2\), by EGC8. Hence
\[
 0\le P_{\mathcal H}^{\exp}(s)-P_{\mathcal H}^{\rm rat}(s)
 \le \frac{s^2}{2}\sum_iq_i^2F_i^2
 \le \frac{A s^2q_*}{2}.
 \tag{EGC16}
\]
Together EGC13–16 prove the signed interval
\[
 \boxed{\
 -\frac{A s^2q_*}{2}
 \le P_{\mathcal H}^{\rm rat}(s)-P_{\mathcal H}^{G}(s)
 \le A\{s\eta+s^2B\}.}
 \tag{EGC17}
\]
The two channels are not asserted Blackwell-equivalent or close in output total variation.

Let \(P_0\) denote the experiment without common initial pins. Because \(U\) is independent of its entire base observation, the original native added-information energies are exactly
\[
 J^\bullet(s)
 =E|E[X\mid U,\sigma_S,\mathcal O_s^\bullet]
                         -E[X\mid\mathcal O_s^\bullet]|^2
 =P_{\mathcal H}^\bullet(s)-P_0^\bullet(s).
\]
Use EGC17 with \(\eta\) and with \(0\), retaining the different signs of its two endpoints:
\[
 \boxed{\
 |J^{\rm rat}(s)-J^G(s)|
 \le A\{s\eta+s^2(B+q_*/2)\}.}
 \tag{EGC18}
\]
No monotonicity of \(J^\bullet\) in dose has been used.

## 5. Original native initial bias: the law is not changed

Use exactly the original full Gaussian source and free critical state:
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,\quad
 V_R=EX_R^2,\quad \lambda_R=\sum_xw_R(x)G(0,x).
 \tag{EGC19}
\]
Independently of these spins and noises, choose the original ordered marks with probability
\(w_R(a)w_R(b)G(a,b)/V_R\), sample one sourced current, and retain its complete marked odd-component record \(U,S_w\). Repeated marks remain physical marked roots. Positive even edges do not enlarge \(S_w\); no vacuum is added to the hard record.

The established [HP]/[NP] prediction bound and [NA] mixed comparison, applied with the other positive target equal to \(\sigma_i\), give
\[
 E\{E[\sigma_i\mid U,\sigma_{S_w}]^2\}
 \le 2\delta_{w_R,\delta_i}-\delta_{w_R,\delta_i}^{\,2},
 \qquad
 \delta_{w_R,\delta_i}
 =\frac{F_i^2}{V_R}.
 \tag{EGC20}
\]
The last equality is exact: \(\sigma_i^2=1\), so the two \(V_R\) terms in the mixed fourth-defect numerator cancel. All repeated target marks in that identity are retained. Thus
\[
 \eta_R\le \frac{2\lambda_R^2}{V_R},
 \tag{EGC21}
\]
using the original Gaussian convolution maximum \(F_i\le\lambda_R\).
No Binder-smallness hypothesis was needed for this local estimate. The independent augmented component in the proof of NA is only a comparison device; it never replaces the sampled \(S_w\).

## 6. Complete records and the fixed-radius order

At every fixed \(R\) in either application below, \(\sum q_i<\infty\), \(\sum\sqrt{q_i}<\infty\), and \(\sum w_R<\infty\). The exponential and rational masks therefore contain finitely many revealed sites almost surely at any fixed finite dose; their complete flags are still observed. No full Gaussian sample is asserted to belong to \(\ell^2\).

Here is a finite-to-original passage which does not assume an infinite filtering SDE. Start with finite observation and common-pin restrictions, bounded source restrictions, and genuine finite free outer graphs. EGC6–18 hold there. The current geometry is independent of the spin experiment at every stage. Retain unestimated finite local biases until after the original spin limit.

First fix those restrictions and take the genuine free outer limit. Finite spin atoms converge and have positive limiting probabilities by finite energy. Applying the same finite Gaussian and hard kernels gives convergence of their joint laws and bounded-target prediction energies. The finite conditional formulas can also be passed directly through the positive finite-mixture densities. Thus all integrated comparison inequalities hold in the original state with those restrictions, using its \(G,F,A,B\) as upper bounds.

Next fix \(R\), remove the source cutoff using \(|X_R-X_{R,L}|\le\sum_{x\notin\Lambda_L}w_R(x)\), and increase common-pin restrictions and then both added-observation restrictions. All records are coupled once. Conditional projections onto increasing sigma-fields converge in \(L^2\). For a finite common-pin truncation, its initial one-spin squared projection is bounded by that for the complete \(\mathcal H\), so the same \(\eta_R\) can be used. Finite \(A\)-sums are at most the complete \(A\), and \(B,q_*\) are common upper bounds. Passing the already integrated EGC13 and EGC17–18 needs neither an interchange of infinite derivatives nor a scale-uniform mixture majorant.

For the actual native law, [NA]/[NP] first localize fixed marked pairs and pass free outer boxes, retaining first-current parity to determine the odd component. The full Gaussian endpoint mixture is then obtained by its exact source-cutoff total-variation error \(1-V_{w_R|L}/V_R\). These earlier complete-record passages justify EGC20 for the same infinite \(U\). They do not condition the fresh spins on a current event. Alternatively one can use the established infinite \(U\) throughout the finite spin/pin calculation and then pass its independent geometry average. All current source and observation completions are at fixed \(R\), before a scale limit.

The inequalities hold at every dose \(s\) with the same bounds for \(0\le s\le T\). Their passage for each \(s\), followed by taking a deterministic supremum of these numerical energies, is sufficient below. There is no claim of an expectation of the path supremum for the new hard-record process.

## 7. Bulk and naturally calibrated plane applications

Use only the specified SQ radii with the inherited bounds
\[
 V_R\asymp R^3\lambda_R,\quad cR^{3/2}\le\lambda_R\le CR^2,
 \qquad G(x,y)\le \frac{C}{1+|x-y|_\infty}.
 \tag{EGC22}
\]
They are not promoted to additional all-real-scale hypotheses. EGC13–21 themselves are fixed-radius statements.

For the full bulk rates \(q_i=w_R(i)/\lambda_R\), the original Gaussian Schur estimate gives \(\|\sqrt qG\sqrt q\|\le1\). Moreover
\[
 A_R/V_R\le1,\quad q_*\le1/\lambda_R,\quad
 B_R\le CR/\lambda_R .
 \tag{EGC23}
\]
For the natural plane \(P=\{0\}\times\mathbb Z^2\), use exactly [MNP]'s admitted fixed nonnegative compact smooth profile \(\zeta\), or its full Gaussian profile. Put
\[
 q_i=\frac{\zeta(i_\parallel/R)}{\lambda_\zeta}\mathbf1_{\{i\in P\}},
 \quad \lambda_\zeta=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|
                    \asymp\lambda_R/R .
\]
Then
\[
 A_R/V_R\le1,\quad q_*\le C_\zeta/\lambda_\zeta,\quad
 B_R\le \frac{C_\zeta\log(2+R)}{\lambda_\zeta}
      \le \frac{C_\zeta R\log(2+R)}{\lambda_R}.
 \tag{EGC24}
\]
For completeness, the squared-correlation bounds in EGC23–24 need only the last inequality in EGC22. In a ball of radius \(r\), the translated weighted number of sites is at most \(C\min\{r^d,R^d\}\), with \(d=3\) for bulk and \(d=2\) on the plane. A dyadic decomposition against \((1+r)^{-2}\) sums to \(CR\) and \(C\log(2+R)\), respectively, uniformly in the center. The tails \(r\ge R\) contribute the same order or less. The diagonal and repeated physical sites are included. Division by the stated original \(\lambda\) supplies the displayed rates.

Thus \(\eta_R\le C/R\), \(q_*\to0\), and \(B_R\to0\). For either calibration, EGC17 yields same-dose complete Gaussian/rational prediction-energy equivalence divided by \(V_R\), uniformly on each fixed dose interval. No assumption \(\delta_R\to0\) is needed for this comparison, with or without the common original native hard record. In the plane case its error is \(O_{\zeta,T}(R^{-1/2}\log(2+R))\); the bulk case has no logarithm.

Finally let \(J_R^G\) and \(J_R^{\rm rat}\) be the two original native added-information energies for target \(X_R\) and the natural plane. [MNP]12–14 already proves, on the same SQ branch with the original \(\delta_R\to0\),
\(\sup_{s\le T}J_R^G(s)/V_R\le k_R^G(T)\to0\).
Here \(k_R^G(T)\) may be taken as the bound in MNP12 multiplied by \(15+24\rho T+3\rho^2T^2\) from MNP14. Since \(w_R\le a_R\), that positive-envelope target assertion includes \(X_R/\sqrt{V_R}\). EGC18 proves the new transfer
\[
 \boxed{\
 \sup_{0\le s\le T}\frac{J_R^{\rm rat}(s)}{V_R}
 \le k_R^G(T)+T\eta_R+T^2(B_R+q_*/2)
 \longrightarrow0,\qquad T<\infty\ {\rm fixed}.}
 \tag{EGC25}
\]
The source of \(S_w\), all current labels, the original spin law, natural plane rates, and every rational failure flag are unchanged.

## 8. Target extension and remaining boundary

The finite proof also applies to a bounded target \(F\) with the ordered envelope
\[
 |F(\tau)-F(\sigma)|
 \le \frac{L}{\sqrt{V_R}}\{X_R(\tau)-X_R(\sigma)\}
 \quad(\sigma\le\tau).
 \tag{EGC26}
\]
The actual plus/minus conditional Ising laws admit an ordered coupling, for example by the common-uniform finite heat-bath construction. Applying EGC26 within that coupling bounds the absolute target half-difference by \(L F_i/\sqrt{V_R}\). Equations EGC9–10 hold for any bounded target, so EGC13–18 apply with \(A\) replaced by \(L^2A_R/V_R\). The local bias calculation remains about the actual spins and is unchanged. Fixed-\(R\) source tails pass finite Lipschitz functions of a fixed finite list of signed Gaussian-envelope probes. [MNP]13–14 supplies their Gaussian-native upper bound, hence EGC25 transfers to this class with the corresponding \(L^2\) factors.

This result concerns whole independent-mask experiments at fixed finite doses. It does not assert equivalence of adaptive queried sets, of the actual retained/pruned erasure record, or of the entire hard plane. It does not take dose to infinity after or with \(R\), give a positive native capture/capacity floor, compare two augmented current components, or pay PF18's linear-\(J_3\) tensor budget. The PAT manuscript motivated the search but is not a premise of EGC.

[DSS] supplies the normalized single-pin bound; [HP], [NA] and [NP] supply the original native initial prediction bound; [MNP] supplies its already proved complete Gaussian-native vanishing. [CS] previously gave fixed-constant Gaussian/erasure sandwiches and equality of their unproved large-dose hard gaps. The new ingredient here is the averaged local-bias interpolation paying the same-dose discrepancy, followed by the explicit original rational-mask coupling. No new independent-review vote is assigned to any ancestor.

[DSS]: https://arxiv.org/html/2107.09243v3
[GN]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-gain-response.md
[HP]: https://github.com/TheorySwampland/ising-model/blob/140d7bffe8643d9d196b846f1ed2aa037e2b5c74/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md
[NA]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md
[NP]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-prediction-hit-kernel.md
[MNP]: https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/0a6e28318bba935bfc0a0f2c7211ebf7063d2205
[CS]: https://github.com/TheorySwampland/ising-model/blob/7375f3d992300d152cd9d1520b876c5309cb0c78/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/finite-energy-channel-sandwich.md
