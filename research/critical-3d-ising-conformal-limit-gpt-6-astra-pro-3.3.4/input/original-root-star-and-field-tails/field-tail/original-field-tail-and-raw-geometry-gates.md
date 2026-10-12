# Original colored-field tails and raw-geometry gates

Ising 3.3.4. **OFT-v1, a new scoped composition candidate by /root.** The original fixed-power, all-real-mesh non-Gaussian conformal-limit problem remains **OPEN**. This candidate has not yet received its separate postfreeze paper check. It uses the already constructed original critical law; no mathematical program or new simulation is used.

## 1. Original law and adopted inputs

At each real \(R\ge1\), retain the full Gaussian \(w_R\), \(W_R=\sum w_R\), \(V_R=\sum_{u,v}w_R(u)w_R(v)G(u-v)\), and \(\lambda_R=\sum_z w_R(z)G(z)\). The pre-color law \(P_R\) is the original two ordered pair priors and source-plus-vacuum double-current law. All four labels, collisions, complete integer currents and the completed ordinary record remain. Write \(\mathscr D\) for this pre-color data. Its extension \(\overline P_R\) uses the original fair raw-component colors and equal-color augmentation probability \(1-e^{-2\beta_c}\); it is not a new independent FK law.

Let \(K\) be the marked complete raw root, \(x_0=W_K\), and \(A_\Omega\) the mass of its complete augmented component. For all complete augmented components \(C\), set
\[
 \rho_R=\frac{\sum_C W_C^2}{V_R},\qquad
 Y_R=\frac{A_\Omega^2-x_0^2}{V_R},\qquad
 Y_R^0=\frac{A_\Omega^2}{V_R},\qquad
 \eta_R=E_{\overline P_R}Y_R.
 \tag{OFT1}
\]
The existing full-kernel construction gives \(0\le Y_R\le Y_R^0\le\rho_R\). WPV supplies the unselected field marginal and factorial moments
\[
 (\overline P_R)_{q,\Omega}=\rho_R\mathcal B_R,\qquad
 E_{\mathcal B_R}\rho_R^k\le k!\quad(k\ge1),\qquad
 E_{\overline P_R}Y_R^0=\delta_R+\tfrac32\upsilon_R.
 \tag{OFT2}
\]
The last identity concerns the marked augmented root. It is not asserted for its smaller raw root. In particular \(\eta_R= \delta_R+\tfrac32\upsilon_R-E_{P_R}x_0^2/V_R\).

The original likelihood \(\xi_R\ge1\) has \(E_{P_R}\xi_R\le3\). A selected density \(j_R\) below is always \(\mathscr D\)-measurable; its original finite mass is \(m_R=E_{P_R}j_R\). Expressions containing \(\Omega\) are integrated under \(\overline P_R\), with this same \(j_R\) pulled back. The targets cannot be integrated away inside a general selected expectation.

For the uncapped selected statements only, fix one IRM corridor \(\mathcal U_D\), with \(D\) and every moment order fixed before \(R\) varies. CMU7 pays, on this same unchanged corridor,
\[
 \sup_{R\in\mathcal U_D}E_{P_R}\xi_R^q<\infty\ (1<q<2),\qquad
 \sup_{R\in\mathcal U_D}E_{P_R}Z_R^p<\infty\ (1\le p<\infty),
 \quad Z_R=W_{K_a\cup K_b}/\lambda_R.
 \tag{OFT3}
\]
These are adopted CMU results, not new moment theorems. No order-two likelihood endpoint, growing corridor, all-radius extension of OFT3, or existence of a collapse family is assumed.

## 2. Exponential mass under the actual original source bias

The factorial bound and nonnegative summation give \(E_{\mathcal B_R}e^{\rho_R/2}\le2\). Since \(u e^{u/4}\le(4/e)e^{u/2}\) for \(u\ge0\), the exact unselected marginal in OFT2 yields
\[
 E_{\overline P_R}e^{\rho_R/4}
 =E_{\mathcal B_R}[\rho_Re^{\rho_R/4}]
 \le K_*:=8/e.
 \tag{OFT4}
\]
The field identity is used before any selection. This explicitly pays the extra source bias; the vacuum exponential bound alone would not be the right expectation.

For any event \(A\) in the extended experiment of probability \(p=\overline P_R(A)\), Markov's inequality and layer cake imply
\[
 E_{\overline P_R}[\rho_R1_A]\le H(p),\qquad
 H(p)=4p[1+\log(K_*/p)]\quad(0<p\le1),\qquad H(0)=0.
 \tag{OFT5}
\]
Indeed integrate \(\min\{p,K_*e^{-u/4}\}\) on \(u\ge0\), splitting at \(4\log(K_*/p)\). This all-real-\(R\) bound uses no corridor. In particular every original pre-color bad event of probability tending to zero has vanishing unselected true excess contribution, irrespective of the growth of \(W_R^2/V_R\).

For a selected bound choose \(q\in(1,2)\), \(r=q/(q-1)>2\), and \(\kappa=1/r\in(0,1/2)\). Put \(L=8\log(K_*/p)\). The elementary maximum \(u^re^{-u/8}\le(8r/e)^r\), together with OFT4, gives
\[
 E_{\overline P_R}[\rho_R^r1_A]
 \le pL^r+K_*(8r/e)^r e^{-L/8}
 =p[L^r+(8r/e)^r].
 \tag{OFT6}
\]
The first term restricts to \(\rho_R\le L\); the second bounds the entire \(\rho_R>L\) tail. For every original \(0\le j_R\le\xi_R\), Hölder under this same extension therefore yields
\[
 E_{\overline P_R}[j_R\rho_R1_A]
 \le \|\xi_R\|_{L^q(P_R)}
 p^\kappa[8\log(K_*/p)+8r/e]
 \le C_{D,\kappa}p^\kappa[1+\log(K_*/p)]
 \tag{OFT7}
\]
for \(R\in\mathcal U_D\), with value zero at \(p=0\). No independence of \(j_R\), \(A\) and the field was used. The strict \(\kappa<1/2\) retains CMU's available likelihood range. A bounded pre-color density \(0\le j_R\le B\) instead gives \(E[j_R\rho_R1_A]\le B H(p)\) at every real radius, without OFT3.

## 3. Paying the discarded part of an original raw-geometry gate

Let \(G_R\in\mathscr D\), \(p_R=P_R(G_R^c)\), and let \(b_R\ge0\) be a pre-color upper budget satisfying
\[
 E_{\overline P_R}[Y_R\mid\mathscr D]\le b_R.
 \tag{OFT8}
\]
The old DE budget gives the actual example \(b_R=B_0/V_R\); its finite, nonnegative path/tree construction is retained unchanged. If \(b_R\le\varepsilon_R\) on \(G_R\), for deterministic finite \(\varepsilon_R\ge0\), then
\[
 \eta_R\le\varepsilon_R+H(p_R).
 \tag{OFT9}
\]
For every actual \(0\le j_R\le\xi_R\), on the fixed corridor,
\[
 E_{\overline P_R}[j_RY_R]
 \le \varepsilon_R E_{P_R}[j_R1_{G_R}]
       +C_{D,\kappa}p_R^\kappa[1+\log(K_*/p_R)]
 \le3\varepsilon_R+C_{D,\kappa}p_R^\kappa[1+\log(K_*/p_R)].
 \tag{OFT10}
\]
For the good term condition on the full pre-color data and retain \(j_R1_{G_R}\). For the bad term use \(Y_R\le\rho_R\) and OFT5 or OFT7; the extension leaves the event probability equal to \(P_R(G_R^c)\). This does not require an upper bound for \(b_R\) on the bad event.

Consequently \(\varepsilon_R\to0\) and \(P_R(G_R^c)\to0\) suffice for the unselected gap to vanish; on this fixed corridor they suffice uniformly for all \(j_R\le\xi_R\). These are hypotheses on the **same original** experiment. The old deterministic remainder \((W_R^2/V_R)P_R(G_R^c)\) can therefore be replaced by a true-field tail. This is a weakening of the old sufficient bad-event rate requirement, not a proof that the old numerical bound is larger at every finite radius.

The same argument applies to the old ARE tripod gate \(\mathcal T_0\le\Gamma_Rx_0^2\) on \(G_R\), with deterministic finite \(\Gamma_R\ge1\). Its conditional excess bound and the already adopted original raw second-moment bound \(E_{P_R}x_0^2\le2\lambda_R^2\) give, at every real radius,
\[
 \eta_R\le2(\Gamma_R-1)\lambda_R^2/V_R+H(p_R).
 \tag{OFT11}
\]
For selected \(j_R\le\xi_R\), use \(x_0/\lambda_R\le Z_R\). OFT3 and Hölder give \(E_{P_R}[\xi_R Z_R^2]\le C_D\), hence
\[
 E_{\overline P_R}[j_RY_R]
 \le C_D(\Gamma_R-1)\lambda_R^2/V_R
       +C_{D,\kappa}p_R^\kappa[1+\log(K_*/p_R)]
 \quad(R\in\mathcal U_D).
 \tag{OFT12}
\]
The same calculation pays \(E_{P_R}[j_Rx_0^2]/V_R\le C_D\lambda_R^2/V_R\). The ratio remains explicit; no new susceptibility exponent or amplitude follows. No original high-probability tripod gate or direct-budget gate is constructed here.

## 4. Transfer of the actual unselected gap through an uncapped selection

The selection cost can also be paid directly from the actual mean \(\eta_R\), without introducing a raw gate. For the same \(r>2\), let \(A_r=\max\{2e,K_*(8r/e)^r\}\). Since \(0\le Y_R\le\rho_R\) and \(E_{\overline P_R}\rho_R=E_{\mathcal B_R}\rho_R^2\le2\), \(0\le\eta_R\le2\). For \(\eta_R>0\) choose \(L=8\log(A_r/\eta_R)\ge8\). Splitting by \(\rho_R\le L\) gives
\[
 E_{\overline P_R}Y_R^r
 \le L^{r-1}\eta_R+K_*(8r/e)^r e^{-L/8}
 \le\eta_R(L^{r-1}+1).
 \tag{OFT13}
\]
Hölder therefore proves, uniformly for \(0\le j_R\le\xi_R\) on the fixed corridor,
\[
 E_{\overline P_R}[j_RY_R]
 \le C_{D,\kappa}\eta_R^\kappa
       [1+\log(A_r/\eta_R)]^{1-\kappa}.
 \tag{OFT14}
\]
At \(\eta_R=0\), nonnegativity makes \(Y_R=0\) almost surely, so the right side is defined as zero. The same proof holds for \(Y_R^0\), with mean \(\delta_R+\tfrac32\upsilon_R\). For \(j_R=\xi_R\), the lower bound \(\eta_R\le E[\xi_RY_R]\) also holds; thus their zero limits are equivalent along any given fixed-corridor family. For arbitrary \(j_R\le\xi_R\) only the displayed upper implication is asserted.

If normalizing by selected mass, divide every selected bound by the actual \(m_R\). A specified lower bound \(m_R\ge m_0>0\) permits uniform normalized statements. Positive retained mass alone gives no positive excess or response, and a vanishing selected mass cannot be silently normalized away.

## 5. Sources, contribution and remaining obligation

WPV owns the full colored-field construction, source-biased marginal, factorial moments and augmented-root identity. GM's fixed-source identity as integrated in the prior ADE report owns the raw second moment. ARE and DE own the original revelation/tripod/direct upper budgets. The frozen DE author clarification fixes the measure on every selected term containing augmentation. CMU owns the fixed-corridor likelihood and original root moments used here. Hölder, layer cake and exponential-tail splitting are standard arguments.

The new contribution is their explicit application to the **actual augmented excess and arbitrary original pre-color bad events**: the discarded contribution costs \(H(p_R)\), or \(p_R^\kappa\log(K_*/p_R)\) for the uncapped original class. The hypothetical geometric gate no longer needs the deterministic total-Gaussian-mass tail rate. OFT14 separately records how an actual unselected excess estimate transfers through the retained original density. These are scoped compositions, with no claim of exhaustive novelty.

Canonical source pins and exact bytes are in the companion source ledger. Root began exploring the transfer after reading the complete new CMU main and most of its review; the final 15 review lines were separately recovered before this manuscript was written. Old WPV/GM/ARE/DE are exact earlier personal reads, with relevant current rereading recorded separately. The root-star author's present independent candidate was not received during this formation. Current peer/Forum navigation is not an additional mathematical premise or an independent vote.

The actual missing input remains a useful original-law event \(G_R\) and its vanishing on-event budget, or a direct quantitative estimate of \(E_{\overline P_R}(A_\Omega^2-x_0^2)/V_R\). The direction in which such an estimate is useful must retain its intended collapse-family/contradiction hypothesis. No unconditional vanishing of the physical excess, positive Binder floor, unique fixed-power field, all-order Schwartz limit, clustering or Möbius/SCT covariance is proved.
