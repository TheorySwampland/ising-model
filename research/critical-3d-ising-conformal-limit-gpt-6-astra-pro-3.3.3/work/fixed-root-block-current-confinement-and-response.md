# Fixed-root block-current confinement and small deletion response

Adopted in Ising 3.3.3, batch96, with the [complete nonauthor review](review-fixed-root-block-current-confinement-and-response.md). All frozen RBC1–17 and original proof bytes are unchanged. Root's earlier CT authorship and the original-current/FK distinction are retained. [Source audit](../input/rooted-block-current-source-audit.md); [exact originals](../input/rooted-block-current-intake/frozen-manuscripts.json).

Ising 3.3.3. Author: current_six_degree_continuation. New manuscript following FRA; no earlier frozen object is modified. Root selected the research question and read proof summaries, but supplied no new deduction or repair. Independent review is pending.

The result transfers the existing all-scale Gaussian current containment and exact fourth-defect deletion budget to the **fixed-root block-endpoint single-current law used by FRA**. The transfer uses a positive translation average of unchanged source kernels. It does not identify a single-current component with a two-current component or with an FK cluster, and does not pay the exterior FK attachment count.

## 1. Actual state, normalizers and the two current experiments

All spin covariances refer to the original zero-field nearest-neighbor critical free state on \(\mathbb Z^3\), with each present edge at coupling \(\beta_c\). Write \(G(x,y)=G(y-x)\). Take a real \(R\ge1\), and put
\[
 B_t=\{x:|x|_\infty\le t\},\quad
 b_R=1_{B_R},\quad \chi_R=\sum_{z\in B_R}G(z),\quad
 V_B=G(b_R,b_R),\quad n_R=|B_R|.
 \tag{RBC1}
\]
A real subscript on \(B_t\) is interpreted by this exact lattice inequality. The full Gaussian quantities, never cut off or renormalized, are
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 \lambda_R=\sum_xw_R(x)G(x),\quad
 V=G(w_R,w_R),\quad
 \delta_R=-\frac{\kappa_4(X_{w_R})}{2V^2}.
 \tag{RBC2}
\]
Every denominator is positive. At the fixed scale these sums and spin moments are finite because \(w_R\) is summable.

The rooted probability \(\mathbb P_R\) first samples \(z\in B_R\) with probability \(G(z)/\chi_R\), then one actual critical current with sources \(\{0\}\triangle\{z\}\). Let \(C\) be its complete positive-support component of the physical root 0. The current is not conditioned on any geometric event. When \(z=0\), it is a vacuum current with a retained root, with probability \(1/\chi_R\). This is the current marginal of FRA's exact joint experiment. Appending its actual free FK law in \(C^c\) does not change any current-only probability below.

For comparison, the existing original Gaussian law \(\mathcal Q_R\) first samples ordered marks with probability
\[
 \pi_R(a,b)=w_R(a)w_R(b)G(a-b)/V,
 \tag{RBC3}
\]
then samples independent currents \(n_1^{a\triangle b},n_2^0\) in the same original state. Write \(C_a\) for the single-\(n_1\) positive component of \(a\), and \(K_a\) for its positive component in \(n_1+n_2\). Their genuine coupling gives \(C_a\subseteq K_a\) almost surely, including \(a=b\). Both components are finite almost surely under the already constructed critical laws.

For a finite vertex set \(A\), use the true zero-field free covariance \(G_{A^c}\) on the induced complement, extended by zero on deleted coordinates, and define for a nonnegative summable source \(u\)
\[
 \Delta_u(A)=G(u,u)-G_{A^c}(u,u).
 \tag{RBC4}
\]
Domain GKS gives \(0\le G-G_{A^c}\) entrywise, hence \(0\le\Delta_u(A)\le G(u,u)\). If \(A\subseteq D\), then \(\Delta_u(A)\le\Delta_u(D)\). These are entrywise comparisons for nonnegative sources, not a Loewner-order assertion about covariance matrices.

The exact adopted CT14 source contraction gives
\[
 E_{\mathcal Q_R}\frac{\Delta_{w_R}(K_a)}V=\delta_R,\qquad
 0\le E_{\mathcal Q_R}\frac{\Delta_{w_R}(C_a)}V\le\delta_R.
 \tag{RBC5}
\]
In particular \(0\le\delta_R\le1\). CT14 is an actual infinite-law identity at every fixed summable source; it is not CT15's separately SQ-restricted observer estimate. No SQ assumption or defect-zero hypothesis is used in RBC5.

## 2. The all-scale normalization needed by the translation average

The all-scale CT2 sliding bound and CT4 Gaussian variance comparison imply
\[
 \lambda_R\asymp\chi_R,\qquad
 V\asymp R^3\chi_R,\qquad
 V_B\asymp R^3\chi_R,\qquad n_R\asymp R^3.
 \tag{RBC6}
\]
Here and below comparison constants depend only on the fixed original model.

For clarity, \(\lambda_R\ge e^{-3/2}\chi_R\). Split its upper sum into \(B_R\) and annuli \(B_{2^{j+1}R}\setminus B_{2^jR}\), \(j\ge0\). Sliding gives \(\chi_{2^{j+1}R}\le C2^{2j+2}\chi_R\), while the Gaussian is at most \(e^{-4^j/2}\) on that annulus; the resulting series converges. Thus \(\lambda_R\le C\chi_R\). CT4 then proves the comparison for \(V\). For the block variance, put \(m=\lfloor R\rfloor\):
\[
 (m+1)^3\chi_R\le V_B\le(2m+1)^3\chi_{2m}\le CR^3\chi_R.
\]
The first inequality counts pairs in \(B_m=B_R\) with displacement in \(B_m\). Every sliding use above is between integer radii: \(m\ge R/2\), and \(\lfloor2^{j+1}R\rfloor/m\le2^{j+2}\), so rounding changes only the fixed comparison constant. Thus RBC6 holds for all real \(R\ge1\).

Set
\[
 k_R=e^{-15/2}\frac{n_R\chi_R}{V}.
 \tag{RBC7}
\]
There is a model constant \(k_*>0\) with \(k_R\ge k_*\) for every real \(R\ge1\). The existence of this positive lower bound is the direction required in the next estimates. Its proof uses \(V\le CR^3\chi_R\), not a lower bound for \(V\).

Let \(h(z,n)\) be any nonnegative measurable functional of a rooted, single-current complete record. Under \(\mathcal Q_R\), restrict the nonnegative source sum to \(a\in B_R\) and \(b=a+z\), \(z\in B_R\), and evaluate \(h\) on the translated first-current record. Denote this restricted expectation by \(J_R(h)\). Translation covariance of the original critical current kernel gives
\[
 \begin{split}
 J_R(h)
 &=\frac1V\sum_{a\in B_R}\sum_{z\in B_R}
       w_R(a)w_R(a+z)G(z)\,
       E^{0\triangle z}\!h(z,n)\\
 &\ge k_R E_{\mathbb P_R}h.
 \end{split}
 \tag{RBC8}
\]
Indeed \(|a|_\infty\le R\), \(|a+z|_\infty\le2R\), so \(w_R(a)\ge e^{-3/2}\), \(w_R(a+z)\ge e^{-6}\). The conditional first-current kernel after translation is precisely the same \(P^{0\triangle z}\), with its complete internal integer record and zero boundary counts. The second current integrates to one.

RBC8 retains the diagonal \(z=0\). It does not condition the Gaussian prior on a single root atom, divide by a probability of order \(R^{-3}\), change the pairing kernel, or replace the full Gaussian source. It only discards nonnegative terms in an existing expectation. This is the elementary translation interface; the separate PR/PRW bounds for independent endpoint priors are not used as mathematical premises.

## 3. Containment in the fixed-root single-current law

The adopted CT9 has the exact scope
\[
 \mathcal Q_R(K_a\not\subset B_{MR})\le C_{\rm CT}/M
 \quad\text{for every real }R\ge R_{\rm CT},\ M\ge4.
 \tag{RBC9}
\]
It concerns the full Gaussian source and the complete sourced-plus-vacuum component in the original state. There is no SQ or \(\delta_R\to0\) antecedent. The radius convention in RBC1 agrees with CT's rounded lattice cubes.

If \(a\in B_R\) and \(C_a-a\not\subset B_{cR}\), then some \(x\in C_a\) has \(|x-a|_\infty>cR\), so \(|x|_\infty>(c-1)R\). Since \(C_a\subseteq K_a\), the latter component leaves \(B_{(c-1)R}\). Use RBC8 with \(h=1_{\{C\not\subset B_{cR}\}}\) and then RBC9, taking \(c\ge5\):
\[
 k_R\mathbb P_R(C\not\subset B_{cR})
 \le J_R(h)
 \le\mathcal Q_R(K_a\not\subset B_{(c-1)R})
 \le\frac{C_{\rm CT}}{c-1}.
 \tag{RBC10}
\]
Consequently there is a fixed \(A<\infty\) such that
\[
 \boxed{\mathbb P_R(C\not\subset B_{cR})\le\min\{1,A/c\}}
 \quad(R\ge R_{\rm CT},\ c\ge5).
 \tag{RBC11}
\]
Only the one-way inclusion in the genuine coupling is used; neither an equality of component laws nor monotonicity of current configurations under domain changes is asserted.

## 4. The original Gaussian defect controls the rooted block deletion loss

For each \(a\in B_R\), let \(b_R^a=1_{a+B_R}\). On its support \(|x|_\infty\le2R\), so \(b_R^a(x)\le e^6w_R(x)\). The entrywise nonnegativity in RBC4 implies for every finite \(D\)
\[
 \Delta_{b_R^a}(D)\le e^{12}\Delta_{w_R}(D).
 \tag{RBC12}
\]
Translation covariance of the actual induced free complement also gives
\(\Delta_{b_R^a}(C_a)=\Delta_{b_R}(C_a-a)\).
Put \(d_R(C)=\Delta_{b_R}(C)/V_B\in[0,1]\). Restrict the original Gaussian single-current expectation to the same positive source sector as RBC8, and use RBC12 before applying RBC8:
\[
 \begin{split}
 \delta_R
 &\ge E_{\mathcal Q_R}\frac{\Delta_{w_R}(C_a)}V\\
 &\ge e^{-12}\frac{V_B}{V}\,
       J_R(d_R)
 \ge e^{-12}\frac{V_B}{V}\,k_R E_{\mathbb P_R}d_R .
 \end{split}
 \tag{RBC13}
\]
The first inequality is RBC5; the second keeps the restricted sector, rather than asserting that the comparison of shifted block sources holds at every distant \(a\). By RBC6–7, the displayed coefficient has a fixed positive lower bound. Thus for a model constant \(D<\infty\),
\[
 \boxed{E_{\mathbb P_R}
  \frac{V_B-G_{C^c}(b_R,b_R)}{V_B}\le D\delta_R.}
 \tag{RBC14}
\]
This is an estimate in the fixed-root block-endpoint single-current law. The defect on its right remains that of the original full Gaussian source; no new block defect or conditional variance normalization is inserted.

## 5. A common positive-probability event and its limit order

Union bound and ordinary Markov, with no independence assumption, yield for all \(c\ge5\), \(\epsilon>0\),
\[
 \mathbb P_R\big(C\subset B_{cR},\
          G_{C^c}(b_R,b_R)\ge(1-\epsilon)V_B\big)
 \ge\max\{0,\,1-A/c-D\delta_R/\epsilon\}.
 \tag{RBC15}
\]
This concerns the same realized \(C\) in both conditions. For \(0<\delta_R\le1\), take \(\epsilon=\sqrt{\delta_R}\). If \(\delta_R=0\), RBC14 implies \(d_R=0\) almost surely, and the event with exact equality \(G_{C^c}(b_R,b_R)=V_B\) has probability at least \(1-A/c\). A negative displayed lower bound at a large defect is replaced by zero, not described as a positive floor.

In particular, on the already specified SQ branch with \(\delta_R\to0\), any fixed \(c\ge5\) obeys
\[
 \liminf_R\mathbb P_R\big(C\subset B_{cR},\
       d_R(C)\le\sqrt{\delta_R}\big)\ge\max\{0,1-A/c\},
 \tag{RBC16}
\]
using the zero branch just stated when necessary. A fixed sufficiently large \(c\) makes this a strictly positive probability. The conclusion applies to any real scale sequence with this Gaussian defect property; it selects no new scale family.

All arguments take place in the existing infinite critical laws at each fixed \(R\). Their construction starts with fixed finite physical sources and genuine free outer exhaustion, then restores the full summable Gaussian source for \(\mathcal Q_R\). The rooted mixture already has a finite endpoint set at fixed \(R\). Translation covariance is used only after these infinite-state kernels have been constructed; a finite outer box is not treated as translation invariant. The source restriction in RBC8 is finite and nonnegative inside an existing full law. No growing-source or growing-\(c\) limit is interchanged with the outer exhaustion.

## 6. The exterior attachment remains a separate requirement

Extend \(\mathbb P_R\) by sampling the genuine free FK configuration in \(C^c\), as in FRA. Equations RBC11–16 remain true under this extension because their events depend only on the current. Write \(d\nu_R=|K_{\rm FK}(0)\cap B_R|\,d\phi/\chi_R\) for the original FK root-mass bias. FRA's identity, applied to the rounded finite boxes \(B_R\) and \(B_{cR}\), is
\[
 \nu_R(K_{\rm FK}(0)\subset B_{cR})
 =E_{\mathbb P_R}\big[
   1_{\{C\subset B_{cR}\}}e^{-\beta_cN_{cR}(C,\omega)}\big].
 \tag{RBC17}
\]
Nothing in RBC15 bounds \(N_{cR}\) on its positive-probability event. A small free deletion loss concerns covariance between surviving source sites; the exponential in RBC17 tests attachment to a far-reaching exterior FK component. The second factor cannot be removed or bounded below using RBC15 alone.

The freshly read DG manuscript isolates the surviving-complement response under the original sourced-plus-vacuum law, and CL4 gives positive original-grid geometry kernels and a boundary pivotal-mass lower bound. Their stated estimates do not supply the missing attachment quantile. The existing PR/PRW comparison likewise keeps a common conditional kernel and supplies no positive geometry by itself. These sources were read for route selection and deduplication, not used as unproved bridges in RBC1–17.

The proved increment is therefore the all-scale rooted single-current containment, the original-Gaussian-defect bound on its genuine block deletion response, and their common event. FK confinement, CM's susceptibility-order grid lower bound, the original native informative floor and the non-Gaussian conformal scaling-limit goal remain open. The proof is analytic; no peer code, checker, simulation, numerical scan or new mathematical program was executed.

## Source binding

The direct mathematical inputs are CT2/CT4/CT9/CT14 in [CT](https://github.com/TheorySwampland/ising-model/blob/cc0e236eb3384b932223e6f150f04412ed4da9d5/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md), its [complete independent review](https://github.com/TheorySwampland/ising-model/blob/cc0e236eb3384b932223e6f150f04412ed4da9d5/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-component-containment-and-reflected-hilbert-tails.md), and the exact original law in [FRA](https://github.com/TheorySwampland/ising-model/blob/ebe8769d681ca616a0a58aabd38a867c66d98088/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/root-mass-fk-moments-and-current-attachment.md), with its completed NI review. The companion ledger binds their raw/canonical bytes, actual reading scopes, and the separately read route-selection sources. Existing current construction, sliding and switching ancestors retain their credited source chains; no new full-primary-paper review or additional ancestor review vote is claimed.
