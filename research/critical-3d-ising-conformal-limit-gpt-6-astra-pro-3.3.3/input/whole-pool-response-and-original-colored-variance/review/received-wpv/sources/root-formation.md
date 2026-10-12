# Formation note: a complete-pool coefficient bound from the original colored-FK variance

Ising 3.3.3, 2026-10-12 UTC. **New unreviewed root derivation**, formed after actual reading of the frozen BFV-v1 candidate. This is a proposed next natural research batch, not a BFV edit or independent review. Root supplied the pointwise four-sign reduction and the following original-measure Cauchy argument. Selected's BFV identities and old CFK/SSG/GM/PPD inputs keep their credit. No repository-wide priority claim is made. The original problem remains OPEN.

## 1. Original probability and exact conditional identity

Use the unchanged original four-mark/current probability `P` and its appended physical kernel from SSG2 and BFV1–3. Retain both full ordered priors, all integer currents, the actual completed record, its original pool `E`, and the actual density `0 <= j <= B`. The selector and pool are determined before the physical cluster signs are sampled. Let `bar P` additionally contain the actual colors and augmented graph. Set `Z = j W_E/lambda` and keep the exact finite-graph norm `L_E = (E_P W_E^2/lambda^2)^(1/2)`.

Conditional on all currents, marks, the completed record, `q` and `Omega`, the first-spin cluster signs are independent fair signs. For every complete augmented component `C` put `a_C = W_C`, `b_C = W_(C intersect E)`, and retain its constant color `q_C`. Thus `0 <= b_C <= a_C` and `sum b_C = W_E`. The classical four-Rademacher expansion, now applied to the two bulk and two actual pool sums, is

\[
\begin{split}
F&=E_\epsilon[M_1M_2M_{E,1}M_{E,2}]\\
 &=\Big(\sum_Cq_Ca_C^2\Big)\Big(\sum_Cq_Cb_C^2\Big)
   +\Big(\sum_Ca_Cb_C\Big)^2
   +\Big(\sum_Cq_Ca_Cb_C\Big)^2
   -2\sum_Ca_C^2b_C^2.
\end{split}
\tag{WPV-seed1}
\]

The last three terms equal `4 sum_(C<D, q_C=q_D) a_C b_C a_D b_D`, so are nonnegative and at most `2 (sum a_C b_C)^2`. Define the complete-field variables

\[
\rho=V^{-1}\sum_Ca_C^2,\qquad d=V^{-1}\sum_Cq_Ca_C^2,
\qquad T_4=V^{-2}\sum_Ca_C^4,\qquad a_*=V^{-1}\sup_Ca_C^2.
\]

Because `abs(sum q_C b_C^2) <= W_E^2` and `sum a_C b_C <= (sup a_C) W_E`, the pointwise bound is

\[
|F|\le V W_E^2(|d|+2a_*),\qquad
|\mathcal J|\le E_{\bar P}[Z(|d|+2a_*)].
\tag{WPV-seed2}
\]

Here `J = E_P[j E_N(M_1 M_2 M_(E,1) M_(E,2))/(lambda V W_E)]` is the **entire original pool coefficient**, with its zero convention when `W_E=0`. No root coefficient is substituted for it. In particular the upper bound is not obtained by reversing RPF's lower bound. `q,Omega` are only used to compute an expectation, not exposed to the Gaussian observer.

## 2. Exact source bias and payment of the two terms

CFK F7–9 gives `Law_barP(q,Omega) = rho B` after the original generating marks and currents are hidden; the independent original target prior integrates to one only in these unselected moments. BFV5–6 and BFV14–15 give

\[
E_{\mathcal B}\rho^4\le24,\qquad
E_{\mathcal B}d^2=s:=\upsilon+\delta,\qquad
E_{\mathcal B}T_4=t:=\tfrac32\upsilon+\delta,
\quad\upsilon=\operatorname{Var}_{\mathcal B}\rho.
\tag{WPV-seed3}
\]

These are unselected original identities, not selected averages. The complete-field two-replica conditional Jensen argument giving 24 is explicitly proved in BFV; its independent review is still pending at formation of this note. The classical fourth-moment identities are also written out there. Since `abs(d)<=rho`, `a_*^2<=T_4<=rho^2`, Cauchy on the base probability gives

\[
E_{\bar P}d^2=E_{\mathcal B}\rho d^2
\le\sqrt{E_{\mathcal B}d^2\;E_{\mathcal B}\rho^2d^2}
\le\sqrt{24s},\qquad
E_{\bar P}a_*^2\le E_{\mathcal B}\rho T_4
\le\sqrt{E_{\mathcal B}T_4\;E_{\mathcal B}\rho^2T_4}
\le\sqrt{24t}.
\tag{WPV-seed4}
\]

Apply Cauchy to each term of WPV-seed2 on the **same `bar P`**, retaining `E_barP Z^2 <= B^2 L_E^2`. This yields the proposed complete-pool upper bound

\[
\boxed{\quad |\mathcal J|
\le B L_E\,24^{1/4}\big[s^{1/4}+2t^{1/4}\big].\quad}
\tag{WPV-seed5}
\]

The actual correlation of `Z` with the full colored graph is retained in WPV-seed2 and paid by Cauchy, not replaced by an independent or uniform weight. The source-biased factor `rho` is present in both WPV-seed4 moments. For the stipulated actual parity-measurable selectors, RPF also supplies `J>=0`. No such lower sign is needed to prove the displayed absolute bound.

## 3. Critical scale and open consequences to check

Use CFK's actual complete-component critical construction at fixed finite source and then its fixed summable-source passage. For a full fixed Gaussian the source mass is finite; all cluster sums, suprema and spin sums above are absolutely convergent. Source truncation changes cluster masses uniformly by at most the deterministic source tail, including the supremum. Define the actual critical completed selector directly after constructing that law. WPV-seed2 is then pointwise and WPV-seed4 is an unselected moment identity, so no adaptive threshold or growing-hole law is passed through a weak limit.

Restore the original homogeneous Gaussian, original `V_R,lambda_R`, every real `R>=1`, and `p_D=tanh^2(beta_c)`. GM/PPD supplies `L_E<=sqrt(2)/p_D`. Since `delta>=0`, `t<=3s/2`, the proposed consequence is

\[
|\mathcal J_R|\le
\frac{\sqrt2 B}{p_D}\,24^{1/4}
\big[1+2(3/2)^{1/4}\big](\upsilon_R+\delta_R)^{1/4}.
\tag{WPV-seed6}
\]

Thus simultaneous `upsilon_R+delta_R -> 0` with fixed `B,p_D` would force the **complete coefficient** `J_R -> 0`, beyond BFV's sufficient root-route scope. Conversely a positive complete-coefficient floor on a Binder-collapse family would require a positive complete colored-FK variance, quantitatively by raising WPV-seed6 to the fourth power. This does not prove either variance collapse or a positive variance, construct positive `J`, or bound the entire optimal Gaussian prediction or selected bulk `U^2`. A vanishing unit-noise coefficient alone does not control every nonlinear statistic at positive strength. Keep variable `B_R` and the actual mass if normalized statements are made.

## 4. Reading, execution and next step

Root actually read all 343 LF of frozen BFV, its entire roles/request/execution/readback, and completed its separate root intake before forming this note. For this derivation root additionally read the entire 421 LF SSG main and 350 LF CFK main, at the exact local source identities specified in those frozen packets. These are direct main-body reads, not a claim to new primary-paper or underlying ancestor-review reading. Two combined source displays were clipped at the outer tool-output layer; SSG's complete 421 LF was recovered in the second display, and CFK was subsequently recovered in two full consecutive blocks 1–175 and 176–350. The cached source bytes themselves were complete. No mathematical program or received helper was executed, imported or sourced.

After the separate FNC author acceptance is complete, hand this note to selected for a full new author manuscript with all conditioning, constants, finite/critical/full-source/real-scale steps and source/contribution records. If the argument survives that work, root remains a proof contributor and cannot serve as its independent reviewer. Select and prepare a noncontributing reviewer before delivering the resulting new candidate. Leave all frozen BFV, BCR, FNC and other-unit objects unchanged.
