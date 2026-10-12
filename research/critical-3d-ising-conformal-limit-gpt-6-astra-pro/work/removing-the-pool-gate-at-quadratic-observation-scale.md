# Removing the pool gate at the quadratic observation scale

Ising 3.3.1; P66 author candidate UQE-v1, 2026-10-12 UTC. Sole new argument author: /root. This manuscript was formed after P65 was actually published at 60dc9066903d92c7f320d96c0eb9e83706952e45. There is no independent verdict at author freeze. P64 and all peer manuscripts remain unchanged. The original non-Gaussian conformal scaling-limit problem remains OPEN in O1–O5.

P64 QPE15 and QPE17 already pay two powers of the observation strength before the pool-mass gate is used. The present argument combines those estimates with an actual original-P sixth pool moment and the existing source-biased factorial budget. It gives an upper bound for the entire ungated optimal nonlinear pool predictor and a gate-removal error that remains uniform after division by alpha squared. On the critical lattice the uniform sixth moment is available on one specified strict record family. It is not asserted on all real scales or on an unrelated collapse family.

## 1. Exact experiment, notation and conclusions

Retain precisely P64 Sections 1–2: initially a connected finite loopless free zero-field ferromagnetic graph with homogeneous finite coupling J>0; a nonzero nonnegative source w with variance V>0; the original comparison unit lambda>0; two independent ordered priors pi(a,b)=w_a w_b G(a,b)/V and pi(x,y); the original integer currents with sources (a triangle b, empty); and the actual ordinary completed NS record beta. All repeated physical marks, positive even counts, queried zero counts and original future currents remain present.

Let D be the full pre-color data sigma(a,b,x,y,n1,n2,beta), E=E_beta the original pool and 0<=j<=B<infinity an arbitrary D-measurable density. The physical extension Pbar is the original full current–q–FK–spin kernel. Write
\[
 W_E=\sum_{z\in E}w_z,\quad X=W_E/\lambda,\quad
 U=M_1M_2/V,\quad M_i=\sum_z w_z\sigma_z^i,\quad
 m=E_Pj,\quad F=j\overline P .
 \tag{UQE1}
\]
Append independent standard Gaussian noises, keeping the actual pool observation
\[
 Y_z^i=\sqrt{\alpha w_z/\lambda}\,\sigma_z^i+Z_z^i
 \quad(z\in E,\ i=1,2),\qquad
 O=\sigma(\beta,Y_E^1,Y_E^2),\qquad \alpha\ge0.
 \tag{UQE2}
\]
The same notation F includes these probability noises. If m>0 set
\[
 \mathcal E_j(\alpha)
 =\int\left(E_{F/m}[U\mid O]\right)^2\,dF.
 \tag{UQE3}
\]
At m=0 its value is zero without forming a normalized law. The notation \(\mathcal E_{jG_L}\) always refers to this very same experiment restricted by the actual O-measurable gate \(G_L=1_{\{X\le L\}}\), not a restarted completion or a fresh physical kernel.

For complete augmented components C, with their original colors q_C, retain
\[
 r_C=W_C^2/V,\quad r_*=\sup_C r_C,\quad
 \rho=\sum_C r_C,\quad d=\sum_Cq_Cr_C,\quad
 T_4=\sum_Cr_C^2,\quad
 s=\delta+\upsilon,\quad t=\delta+\tfrac32\upsilon,\quad
 \upsilon=\operatorname{Var}_{\mathcal B}\rho .
 \tag{UQE4}
\]
Here \(\mathcal B\) is the original colored-FK base probability, and \(\delta=(3V^2-\langle M_w^4\rangle)/(2V^2)\) is the original Binder deficit. The already proved identities, with integer k>=1 in the factorial bound, are
\[
 \overline P_{q,\Omega}=\rho\mathcal B_{q,\Omega},\quad
 E_{\mathcal B}\rho^k\le k!,\quad
 E_{\mathcal B}d^2=s,\quad E_{\mathcal B}T_4=t,\quad
 |d|\le\rho,\quad r_*^2\le T_4\le\rho^2,\quad
 0\le s\le1,\quad s\le t\le\tfrac32s .
 \tag{UQE5}
\]
The first identity is only the hidden-mark output marginal, not a density on the complete integer-current space. The target prior and all dependencies inside j are retained.

Define fixed constants and actual norms
\[
 K_6=(E_PX^6)^{1/6},\quad
 A_3=770,\quad
 C_{\rm energy}=\left[1+2\sqrt2(3/2)^{1/3}\right]^2,\quad
 C_{\rm tail}=(1+2\sqrt2)^2\sqrt{120},
\]
\[
 \Psi_3(0)=0,\qquad
 \Psi_3(s)=
 \left\{s\left[1+\{2\log(770/s)\}^2\right]\right\}^{1/3}
 \quad(0<s\le1).
 \tag{UQE6}
\]
At every fixed finite graph, or at every fixed original critical source scale after Section 5's passage, K_6 is its actual unselected norm. The following bounds hold whenever K_6<infinity:
\[
 \boxed{\quad
 \mathcal E_j(\alpha)
 \le C_{\rm energy}\,B\,\alpha^2K_6^2\Psi_3(s)^2 .
 \quad}
 \tag{UQE7}
\]
For every L>0 they also give
\[
 \boxed{\quad
 0\le\mathcal E_j(\alpha)-\mathcal E_{jG_L}(\alpha)
 \le C_{\rm tail}\,B\,\alpha^2K_6^3/L .
 \quad}
 \tag{UQE8}
\]
These are unnormalized upper bounds. They require no positive selected mass and no independence of j, X and the physical kernel output. The normalized version of UQE7 additionally divides by its actual positive mass. UQE8 is a difference of unnormalized energies; a difference normalized using two different masses is not asserted to have this sign or this tail bound. At B=0 or alpha=0 the displayed energies and differences are zero. For positive s the rate in UQE7 is a fixed constant times \(s^{2/3}[\log(770/s)]^{4/3}\).

## 2. Use the published pre-gate projection estimates

Let epsilon_C be the fair first-spin sign on C. P64 QPE9 gives the exact decomposition
\[
 U=d+Z,\qquad
 Z=2\sum_{C<D:q_C=q_D}
 q_C\sqrt{r_Cr_D}\,\epsilon_C\epsilon_D .
 \tag{UQE9}
\]
For each fixed summable source, X<=W/lambda, where W is its finite total mass. Choose a finite deterministic gate level L0>=W/lambda in P64. Then jG_(L0)=j exactly. Thus QPE15 and QPE17, before their use of X<=L0, directly imply
\[
 \|P_Od\|_{L^2(F)}^2
 \le\alpha^2E_{\overline P}[jX^2d^2],\qquad
 \|P_OZ\|_{L^2(F)}^2
 \le8\alpha^2E_{\overline P}[jX^2r_*^2].
 \tag{UQE10}
\]
Here P_O is the conditional projection for F/m when m>0. There is no limiting L0 argument. Its value may depend on the fixed source, and it disappears from UQE10.

The diagonal estimate uses the two fair global physical phases left after revealing relative q colors and relative first-spin signs. Both phases must be inferred through their original dose alpha X; each binary posterior pays one factor of alpha X. The off-diagonal estimate uses a different valid upper enlargement and P64's component-pair posterior. Neither enlargement is declared available to the actual observer. Their published proofs are inherited, not recounted as a new result. The triangle inequality yields
\[
 \mathcal E_j(\alpha)^{1/2}
 \le\alpha\left\{
 (E_{\overline P}[jX^2d^2])^{1/2}
 +2\sqrt2(E_{\overline P}[jX^2r_*^2])^{1/2}
 \right\}.
 \tag{UQE11}
\]
This still controls all measurable nonlinear statistics of O. It is not a reversed Rayleigh certificate for a single response coefficient. UQE10–11 apply unchanged to any smaller nonnegative pre-color density, including j times the pool-tail indicator.

## 3. A sixth moment pays the source-biased L3 factors

The p=3 instance of ACW10–11 is sufficient, independently of the different three-factor exponent restrictions in ACW's coefficient theorem. Explicitly, UQE5 and the nonnegative binomial series give
\[
 E_{\mathcal B}[\rho^4e^{\rho/2}]
 \le\sum_{k\ge0}\frac{(k+4)!}{k!\,2^k}
 =2^5\,4!=768\le770.
\]
For H>=1, on rho<=H one has
\[
 \rho|d|^3\le H^2d^2,\qquad
 \rho r_*^3\le H^2T_4.
\]
On rho>H both left sides are at most rho^4. Therefore, using exactly the genuine source-biased marginal,
\[
 E_{\overline P}|d|^3
 \le sH^2+770e^{-H/2},\qquad
 E_{\overline P}r_*^3
 \le tH^2+770e^{-H/2}.
 \tag{UQE12}
\]
For 0<s<=1 set H=2log(770/s)>1 and use t<=3s/2. This gives
\[
 \|d\|_{L^3(\overline P)}\le\Psi_3(s),\qquad
 \|r_*\|_{L^3(\overline P)}
 \le(3/2)^{1/3}\Psi_3(s).
 \tag{UQE13}
\]
At s=0, both d and T_4 vanish under the base law; the genuine marginal then makes d and r_* vanish under Pbar. The same conclusions hold without a logarithm.

Hölder on the complete original extended law, with \(1/2=1/6+1/3\), now gives
\[
 (E_{\overline P}[jX^2d^2])^{1/2}
 \le\sqrt B\,K_6\|d\|_{L^3(\overline P)},\qquad
 (E_{\overline P}[jX^2r_*^2])^{1/2}
 \le\sqrt B\,K_6\|r_*\|_{L^3(\overline P)} .
 \tag{UQE14}
\]
Appending the physical probability kernel does not change the pre-color moment E_PX^6. No product of separately reweighted laws is used. Substitution into UQE11 proves UQE7. The source-bias factor rho was explicitly paid in UQE12; it is never inserted into the whole current law.

## 4. A tail bound before division by the observation strength

Because G_L is O-measurable, the conditional predictor under F/m agrees on the gate with the predictor under jG_L Pbar normalized by its own mass. This follows directly from the ratio
\[
 E_{F/m}[U\mid O]
 =\frac{E_{\overline P}[jU\mid O]}{E_{\overline P}[j\mid O]}
\]
on its positive denominator set: multiplication of j by either G_L or 1-G_L cancels in that ratio on the corresponding set. Zero-mass sets contribute nothing. Consequently,
\[
 \mathcal E_j-\mathcal E_{jG_L}
 =\mathcal E_{j(1-G_L)}\ge0.
 \tag{UQE15}
\]
UQE5 and the actual source bias also give
\[
 E_{\overline P}d^4\le E_{\mathcal B}\rho^5\le5!=120,\qquad
 E_{\overline P}r_*^4\le E_{\mathcal B}\rho^5\le120.
 \tag{UQE16}
\]
For L>0 and H equal to either d or r_*, Cauchy and \(X^4 1_{\{X>L\}}\le L^{-2}X^6\) imply
\[
 \begin{split}
 E_{\overline P}[j1_{\{X>L\}}X^2H^2]
 &\le B(E_P[X^4 1_{\{X>L\}}])^{1/2}
          (E_{\overline P}H^4)^{1/2}\\
 &\le B\,K_6^3\sqrt{120}/L .
 \end{split}
 \tag{UQE17}
\]
Apply UQE11 to the tail density and use UQE15. Both squared-norm terms share the last UQE17 bound, yielding exactly UQE8. In contrast to the earlier unscaled exponential U-tail bound in QPE21, this bound has an explicit alpha squared before any scale limit. At alpha=0 UQE10 makes the same zero conclusion without dividing.

## 5. What is uniform on the original critical scale family

Now use only the fixed critical free zero-field nearest-neighbor model on Z^3, the full Gaussian source
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad
 \lambda_R=\sum_z w_R(z)G(0,z),\quad
 V_R=\sum_{x,y}w_R(x)w_R(y)G(x,y),\qquad R\ge1.
\]
As in P64 Section 6, construct the fixed-source critical law through outer free boxes with fixed physical marks, the full original current and physical kernel, and then the entire summable source. Define the original completion and the actual selector on this completed law. No threshold continuity in finite-volume approximations is presumed. At each fixed real R, W_R<infinity, V_R>0 and the actual pool is finite almost surely. The L2 conditional projections, phase arguments and convergent component sums are precisely those of P64. UQE10 follows with a finite L0 at this fixed R. Only afterwards does R vary.

For the uniform high moment retain exactly the strict original record family of OPRM/PRT/ACW:
\[
 \Xi(R)=\sum_z e^{-|z|^2/(4R^2)}G(0,z),\qquad
 s_j^{\rm rec}=\log_2\Xi(2^j),
\]
\[
 I_\eta=\{j\ge1:s_j^{\rm rec}-\eta j>
             \max_{0\le i<j}(s_i^{\rm rec}-\eta i)\},\qquad
 E_\eta=\bigcup_{j\in I_\eta}[2^j,2^{j+1}).
 \tag{UQE18}
\]
The wider Gaussian in Xi, the strict inequality, the initial index zero and the half-open real intervals are part of this definition. The symbol s_j^rec is unrelated to s_R=delta_R+upsilon_R.

Take eta=5/4. OPRM31 and its explicit fixed n=27 example prove a uniform original-P sixth moment of W_(K_a)/lambda_R on this very E_(5/4); K_a is the complete generating raw-current root under the original two ordered priors. Its stated moment ceiling is r<7, so the sixth moment is strictly interior. No proper-Q or relative-root law is used. The underlying record result has lower logarithmic density at least 1/21 and upper logarithmic density at least 1/7, without a bounded-gap or intersection assertion.

The already proved genuine-padding transfer PRT9/ACW16 is performed before selection. With \(p_D=\tanh^2\beta_c\), the original parity field makes E measurable and has
\[
 p_DW_E\le E_P[W_T\mid\mathscr H_{\rm par}],\qquad T\subset K_a .
\]
Conditional Jensen with exponent six, followed by integration under that same original P, gives
\[
 E_PX_R^6\le p_D^{-6}
     E_P(W_{K_a}/\lambda_R)^6,\qquad
 \mathcal K_6:=\sup_{R\in E_{5/4}}\|X_R\|_{L^6(P_R)}<\infty.
 \tag{UQE19}
\]
No j is put inside the parity conditional expectation. The parity field is not replaced by the full integer history. This is the existing moment transfer, with its true p_D fee, not a pointwise comparison W_E<=p_D^(-1)W_(K_a).

UQE7–8 now imply the uniform statements
\[
 \sup_{\substack{R\in E_{5/4}\\ \alpha>0\\0\le j\le B\ {\rm pre\!-\!color}}}
 \frac{\mathcal E_j(\alpha)-\mathcal E_{jG_L}(\alpha)}{\alpha^2}
 \le C_{\rm tail}B\mathcal K_6^3/L\longrightarrow0
 \quad(L\to\infty),
 \tag{UQE20}
\]
and, on any specified unbounded subfamily \(\mathscr R\subset E_{5/4}\) for which \(s_R\to0\),
\[
 \frac{\mathcal E_{j_R}(\alpha_R)}{\alpha_R^2}
 \le C_{\rm energy}B\mathcal K_6^2\Psi_3(s_R)^2
 \longrightarrow0
 \quad(R\in\mathscr R),\qquad \alpha_R>0 .
 \tag{UQE21}
\]
The densities may vary with R and with the deterministic intensity, provided they remain pre-color and have the same bound B. No upper or lower positive bound on alpha_R is needed in this upper-bound theorem. For the individually normalized full-pool energies in UQE21, a common positive lower bound on m_R suffices; without it the mass denominator is retained. UQE20 keeps its unnormalized energy difference. For varying B_R or varying actual K_(6,R), the finite bounds retain those costs exactly.

No collapse family is constructed here. In particular a hypothetical collapse sequence outside E_(5/4) is not moved into that family. All-real uniform high moments, all-real conformal limits, positive pool response and positive selected mass are not consequences of UQE19–21.

## 6. Attribution and remaining original problem

The directly used published inputs are P64 QPE9–17 and its critical passage; ACW4–5 and ACW10–11's source-biased moment budget; OPRM31's original-P root sixth moment on E_(5/4); and PRT9/ACW16's original genuine-padding transfer. Their complete main/review bodies are separately identified in the author source ledger. P64's phase-preserving proof and every older moment or transfer argument retain their prior credit.

The addition here is the explicit original-law combination UQE7–8, including the O-measurable exact energy splitting and a tail estimate uniform at the alpha-squared scale, together with its same-record-family corollaries UQE20–21. Hölder, conditional projection and Cauchy are standard methods. The bounded overlap check covers the eight listed main/review bodies and the stated own/peer operative context; it is not a repository-wide or literature-wide novelty claim. The independent reader's old-source preparation supplied no candidate proof, equation or repair.

This pays the scaled pool-gate removal on the family where the actual sixth moment is available. It supplies no positive actual pool statistic, no whole-plane KL estimate, no payment of the P60 weighted light-first-current/large-connector remainder, and no contradiction from the full Gaussian observer. The active original response route still requires its actual positive certificate or the exact remaining attachment payment. O1–O5, including existence, uniqueness over all real scales, non-Gaussianity and full conformal covariance, remain open.

No numerical program, simulation, enumeration or computer algebra proves any mathematical statement here. Administrative scripts only read, copy, hash and form text/JSON identities. A complete noncontributor review is requested only after the manuscript and its source ledger have been fully self-read and frozen.
