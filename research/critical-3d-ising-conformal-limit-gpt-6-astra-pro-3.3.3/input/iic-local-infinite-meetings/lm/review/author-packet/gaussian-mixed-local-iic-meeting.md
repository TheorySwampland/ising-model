# Gaussian-mixed IIC meeting with internal macroscopic witnesses

Ising 3.3.3; LM-v1; transport_review; 2026-10-09 UTC. Author manuscript awaiting complete nonauthor review. Root assigned the question and source-comparison checks but supplied no proof step. The candidate-preparation freeze preceded this manuscript. All older packets and repository objects remain unchanged.

The old SCC theorem already bounds collision of two independently augmented finite-source components at a bubble/source ratio. This note does not introduce a new nondegeneracy parameter. Its addition is a lower bound, at that same ratio, for two independent IICs with the original Gaussian root mixture to meet by paths both internal to one fixed multiple of the source scale. It retains AR's reflected-screen remainder before applying CT's all-scale two-point bound. The result does not prove uniform disappearance of MI's IIC truncation tail, does not pay the ratio's positive lower bound, and does not transfer IIC meeting to the physical two-current experiment.

## 1. Original normalization, reference law and statement

Use the prescribed zero-field critical free nearest-neighbor Ising model on Z³. Its covariance is \(G(z)=E\sigma_0\sigma_z\), with \(G(0)=1\). For real \(R\ge1\), retain the complete Gaussian source and its original variance:
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad F_R=G*w_R,\quad
 \lambda_R=F_R(0),\quad V_R=\sum_z w_R(z)F_R(z),\quad
 \pi_R(a,b)=w_R(a)w_R(b)G(a-b)/V_R.
 \tag{LM1}
\]
Write \(\Lambda_s=\{z:|z|_\infty\le s\}\), with real subscripts interpreted as the lattice cube, and set
\[
 b_R=\sum_z w_R(z)G(z)^2,\qquad
 h_R(x)=\sum_y w_R(y)G(y)G(y-x),\qquad
 \vartheta_R=\frac{\lambda_R^2}{R^3b_R}>0.
 \tag{LM2}
\]
Here \(b_R\) is the bubble, not the source variance or susceptibility. Weighted Cauchy--Schwarz gives \(\lambda_R^2\le W_Rb_R\), where \(W_R=\sum w_R\asymp R^3\); hence \(\vartheta_R\le C\). No positive uniform lower bound is assumed.

The marked reference is exactly MI's \({\cal I}_R\): first draw \((a,b),(c,d)\sim\pi_R^{\otimes2}\), then independently sample \(P^{a\infty,\varnothing}\) and \(P^{c\infty,\varnothing}\). Each experiment has its own sourced IIC current and independent vacuum. Keep all four physical labels, including coincidences; under this reference \(b,d\) are retained marks, not sources. Positive supports include positive even current counts. This law is not proper Q, the physical two-sourced-current law, or the finite-source four-current augmentation.

For \(D_{R,M}=\Lambda_{MR}\), let \(q_{R,M}(a,c)\) denote the conditional probability of a common vertex with a positive-support path from each root to it entirely within \(D_{R,M}\). A root outside this cube gives value zero. The new claim is: there are model constants \(R_0,M_0,c_0>0\), with \(M_0\) fixed independently of \(R\), such that
\[
 \boxed{\quad
 E_{\pi_R^{\otimes2}}q_{R,M}(a,c)\ge c_0\vartheta_R
 \quad(R\ge R_0,\ M\ge M_0).
 \quad} \tag{LM3}
\]
The proof below also supplies a uniform averaged one-hit return estimate. Both conclusions hold for all sufficiently large real \(R\), and therefore on the prescribed SQ family without choosing another subsequence. They do not assert that the right side stays positive as \(R\) increases.

## 2. Gaussian roots and their true one-hit intensity

The old CT4 and MI5 inputs give
\[
 F_R(z)\le\lambda_R,\quad F_R(z)\ge w_R(z)\lambda_R,\quad
 V_R\asymp R^3\lambda_R,\quad
 cR^{-3}w_{R/\sqrt2}(a)\le\rho_R(a):=\frac{w_R(a)F_R(a)}{V_R}
 \le CR^{-3}w_R(a).
 \tag{LM4}
\]
The lower convolution estimate uses evenness and \(\cosh\ge1\), as proved in MI5. These are homogeneous infinite-state statements, not finite-box translation identities. GW4 gives \(\lambda_{sR}\le s^3\lambda_R\) for \(s\ge1\); its constant is one in that normalization. Constants below absorb only fixed dilation factors and model constants.

Under one reference experiment, the full one-hit probability averaged over its original root is, by AR17/GM,
\[
 p_R(y)=\sum_a\rho_R(a)G(y-a),\qquad
 p_R(y)\le C\lambda_R/R^3\quad(y\in\mathbb Z^3),\qquad
 p_R(y)\ge c\lambda_R/R^3\quad(y\in\Lambda_R).
 \tag{LM5}
\]
For the upper bound use LM4 and the spectral maximum \((G*w_R)(y)\le\lambda_R\). For the lower bound use \(\rho_R\ge cR^{-3}w_{R/\sqrt2}\), followed by
\((G*w_{R/\sqrt2})(y)\ge w_{R/\sqrt2}(y)\lambda_{R/\sqrt2}\ge e^{-3}\lambda_R/(\sqrt2)^3\) on \(\Lambda_R\). In particular the lower constant is independent of the vertex and width.

For every \(K\ge1\), Gaussian exponent splitting and GW4 also give the stronger tail of the hit intensity
\[
 \sum_{a\notin\Lambda_{KR}}\rho_R(a)G(y-a)
 \le C e^{-K^2/4}\lambda_R/R^3\qquad(y\in\mathbb Z^3).
 \tag{LM6}
\]
Indeed \(w_R(a)\mathbf1_{|a|_\infty>KR}\le e^{-K^2/4}w_{\sqrt2R}(a)\). Convolve with \(G\), take the spectral maximum, and use \(\lambda_{\sqrt2R}\le(\sqrt2)^3\lambda_R\). A mere Gaussian bound on the probability of a far root would lose the hit-intensity factor and would not suffice here.

## 3. What the macroscopic overlap ratio measures; old SCC attribution

The root difference distribution under the unchanged \(\pi_R^{\otimes2}\) is \(v_R(x)=\sum_a\rho_R(a)\rho_R(a+x)\). Completing the square in the product of two lattice Gaussians, and bounding the shifted Gaussian sum above and below by constant multiples of \(R^3\), gives from LM4
\[
 cR^{-3}w_R(x)\le v_R(x)\le CR^{-3}w_{\sqrt2R}(x).
 \tag{LM7}
\]
The shifted-sum constants are uniform in the shift: a cube of radius proportional to \(R\) gives the lower count, and unit cubes or Gaussian shells give the upper bound. Thus no parity of the displacement or half-lattice shift is lost.

Tonelli, LM7, CT4 and MI5 now imply
\[
 c\frac{\lambda_R^2}{R^3}
 \le E_{\pi_R^{\otimes2}}h_R(c-a)
 \le C\frac{\lambda_R^2}{R^3},\qquad
 E_{\pi_R^{\otimes2}}\frac{h_R(c-a)}{b_R}\asymp\vartheta_R.
 \tag{LM8}
\]
For the lower estimate the convolution with the lower Gaussian in LM7 is \(F_R(y)\ge w_R(y)\lambda_R\), leaving \(\lambda_R\lambda_{R/\sqrt2}\). The upper estimate uses \(\lambda_{\sqrt2R}\lambda_R\). Fixed dilations compare both with \(\lambda_R^2\). This is an identity of scale up to constants, not a positive lower bound on \(\vartheta_R\).

There is also a genuine macroscopic-root upper estimate. For every fixed \(\alpha>0\), at all sufficiently large real \(R\),
\[
 \sup_{|x|_\infty\ge\alpha R}\frac{h_R(x)}{b_R}
 \le C_\alpha\vartheta_R.
 \tag{LM9}
\]
For each \(y\), either \(|y|_\infty\ge\alpha R/2\) or \(|y-x|_\infty\ge\alpha R/2\). Apply CT3 to that factor with inner radius \(r=\min(1,\alpha/2)R\), taking \(R\) large enough that \(r\ge R_0\). Since \(\lambda_r\le\lambda_R\), it bounds that factor by \(C_\alpha\lambda_R/R^3\). Summing the remaining factor against \(w_R\) costs at most \(\lambda_R\), including the shifted case by the spectral maximum. This proves LM9 for arbitrary, not just bounded, larger separations. It supplies no reverse pointwise inequality.

To compare exactly with SCC (5)–(8), let \(D=\Lambda_R\), \(B_D=\|(G(i-j)^2)_{i,j\in D}\|_{2\to2}\) and \(A_D=\sum_{i\in D}F_R(i)^4\). Then
\[
 B_D\asymp b_R,\qquad
 \frac{A_D}{B_DV_R^2}\asymp\vartheta_R.
 \tag{LM10}
\]
Here is a proof of the comparisons, so the attribution does not depend on an unproved identification. The row sum is at most \(\sum_{|u|_\infty\le2R}G(u)^2\le e^6b_R\). The constant vector Rayleigh quotient is at least \(c\sum_{|u|_\infty\le R}G(u)^2\), because a displacement in that inner cube has at least a fixed fraction of \(|D|\) ordered pairs; rounding only changes that fraction. To bound this box bubble below by \(cb_R\), use the old Schur-product fact that \(G^2\) is positive definite and the same Gaussian spectral argument as GW4: \(b_{sR}\le s^3b_R\). Choose a fixed large \(K\). The part of \(b_{R/K}\) outside \(\Lambda_R\) is at most \(e^{-K^2/4}b_{\sqrt2R/K}\le(\sqrt2)^3e^{-K^2/4}b_{R/K}\le b_{R/K}/2\). Hence the box bubble is at least \(b_{R/K}/2\ge b_R/(2K^3)\). Finally LM4 gives \(A_D\asymp R^3\lambda_R^4\), proving LM10.

SCC already yields a lower bound of order this ratio for two finite-source augmented full components to share a vertex of \(D\). It does not require their connecting paths to stay in \(D\). LM10 is the Gaussian specialization and attribution of that old parameter, not a new bubble nondegeneracy theorem. H2's logarithmic lower bound for \(b_R\), and BI's divergence/fixed-root bounds, do not themselves provide a lower bound for the quotient in LM2. Their linked conditional or selected-scale extensions are not imported here.

If \(\vartheta_R\to0\) on a specified original family, LM8–9 show that the actual averaged overlap ratio and every fixed-macroscopic-separation upper bound tend to zero there. In particular BI's old numerical lower certificate \(\tfrac14(h_R/b_R)^2\) has vanishing average, since \(0\le h_R/b_R\le1\). This is a precise limitation of that certificate. It is not a proof that \(\vartheta_R\) vanishes, a counterexample to actual IIC meeting, or an obstruction to another argument. Fixed \(x\) and \(o(b_R)\) must not be substituted for \(|x|\asymp R\).

## 4. Paying the root-mixed one-hit return at the original scale

Let \(p_{R,M}^{\mathrm{loc}}(y)\) be the original-root average of
\(P^{a\infty,\varnothing}(a\leftrightarrow_{D_{R,M}}y)\), with zero value for a root outside \(D_{R,M}\). For model constants, all \(M\ge32\), all sufficiently large real \(R\), and \(y\in\Lambda_R\),
\[
 0\le p_R(y)-p_{R,M}^{\mathrm{loc}}(y)
 \le C\frac{\lambda_R}{R^3}\bigl(M^{-1}+e^{-cM^2}\bigr).
 \tag{LM11}
\]
This estimate concerns an actual path restricted to the observed cube, not the event that the full component merely contains \(y\).

To prove it, first discard roots outside \(\Lambda_{MR/8}\) using LM6 with \(K=M/8\). For every remaining root put \(z=y-a\), \(L=\lfloor MR/2\rfloor\). Then \(a+\Lambda_L\subset D_{R,M}\) and \(L\ge2|z|_\infty+2\), uniformly for \(M\ge32\) and sufficiently large \(R\). AR17 in the translated true IIC law gives
\[
 0\le G(z)-P^{a\infty,\varnothing}
       (a\leftrightarrow_{a+\Lambda_L}y)
 \le2\sum_{\theta\in\mathcal F_L}G(\theta z).
 \tag{LM12}
\]
There are six reflections in the planes at coordinates \(\pm(L+1)\), in root-centered coordinates. Each reflected displacement has norm at least
\(2(L+1)-|z|_\infty\ge MR-(M/8+1)R\ge MR/2\).
Use CT3 with inner radius \(R\), not a radius tied to the reflected distance, to obtain
\(G(\theta z)\le C\lambda_R/(MR^3)\). The six terms have the same uniform bound. Averaging over the retained roots costs at most total mass one; enlarging the root-centered internal-path box to \(D_{R,M}\) only increases its connection event. Add the discarded-root cost and obtain LM11.

AR17 was proved by fixing its root, displacement and finite box, taking the true far-source/local IIC limit with its independent vacuum, and then using the reflected-screen remainder. Its resulting inequality holds for every admissible lattice displacement and box with uniform constants. LM12 uses that already established inequality at each particular \(R,a,y,L\). It does not exchange a moving-window far-source limit, or compare the finite-source record with the IIC record in TV.

Combining LM5 and LM11, choose a fixed \(M_0\ge32\) large enough that the error coefficient is less than half the lower coefficient in LM5. Then
\[
 p_{R,M}^{\mathrm{loc}}(y)\ge c\lambda_R/R^3
 \quad(y\in\Lambda_R, M\ge M_0, R\ge R_0).
 \tag{LM13}
\]
The choice of \(M_0\) uses only model constants, not \(\vartheta_R\), \(b_R\), a root pair, or a new subsequence. Summing LM11 over the inner cube also bounds the expected number of lost one-hit vertices by \(C\lambda_R(M^{-1}+e^{-cM^2})\). The factor \(\lambda_R/R^3\) was paid before this summation; summing the coarser AR \(C/L\) bound would not give this conclusion.

## 5. An internal meeting witness and its second moment

For the two independent reference experiments define the finite random count
\[
 J_{R,M}=\sum_{y\in\Lambda_R}
   \mathbf1_{\{a\leftrightarrow_{D_{R,M}}y\}}
   \mathbf1_{\{c\leftrightarrow_{D_{R,M}}y\}}.
 \tag{LM14}
\]
The event \(J_{R,M}>0\) is contained in MI's internal meeting event: it provides both internal paths to the same point of the inner cube. Independence includes the two original pair priors and the two vacuum currents. Thus LM13 gives
\[
 E_{{\cal I}_R}J_{R,M}
 =\sum_{y\in\Lambda_R}p_{R,M}^{\mathrm{loc}}(y)^2
 \ge c\lambda_R^2/R^3\qquad(M\ge M_0).
 \tag{LM15}
\]
For the upper second moment, replace internal events only by larger full-component events. BI2/GM give for a single root \(a\)
\(P(y,z\in C_a)\le G(y-z)[G(y-a)+G(z-a)]\).
After summing the unchanged root prior, this is at most
\(G(y-z)[p_R(y)+p_R(z)]\le C(\lambda_R/R^3)G(y-z)\).
Therefore, including all diagonal and repeated labels,
\[
 E_{{\cal I}_R}J_{R,M}^2
 \le C\frac{\lambda_R^2}{R^6}
       \sum_{y,z\in\Lambda_R}G(y-z)^2
 \le C\frac{\lambda_R^2b_R}{R^3}.
 \tag{LM16}
\]
For the last inequality, every row is at most \(\sum_{|u|_\infty\le2R}G(u)^2\le e^6b_R\), and the number of rows is at most \(CR^3\). No assertion that internal two-hit probabilities factor within a single experiment is made. Only the two experiments are independent.

The elementary second-moment inequality \(P(J>0)\ge(EJ)^2/EJ^2\), applied to this finite nonnegative count, proves LM3. Its proof uses the original marks without conditioning them to be close. At \(a=c\) the two samples are still independent and both retained roots count normally; if a far mark coincides with its root, the reference definition, not finite-source parity, still determines the IIC color. No collision sector is deleted.

## 6. Exact interface to MI and limits of the payment

Keep MI's actual finite-source augmented probability \(A_R\), physical deficit \(\delta_R=-\kappa_4(X_{w_R})/(2V_R^2)\), one-sided local discrepancy \(E_R(M)\), and augmentation gap \(\Gamma_R=A_R-\delta_R\ge0\). Directly from their old definitions and LM3,
\[
 \boxed{\quad
 \delta_R\ge c_0\vartheta_R-E_R(M)-\Gamma_R
 \quad(M\ge M_0, R\ge R_0).
 \quad} \tag{LM17}
\]
Indeed the actual internal augmented probability is at least the reference internal probability minus its positive discrepancy; the actual global probability is larger; then subtract \(\Gamma_R\). This uses the same \(\pi_R^{\otimes2}\) and the same four-to-two-current correction as MI. It does not insert a proper-Q second-source connection certificate or a native stopping cost into this formula.

The new local estimate bypasses a proof of uniform smallness of \(\Omega_R(M)\) for this weaker sufficient route. It does not prove that smallness. If \(I_R=E q_\infty\), then it only entails the coarse identity bound \(\Omega_R(M)\le I_R-c_0\vartheta_R\le1-c_0\vartheta_R\), not \(\lim_{M\to\infty}\limsup_{R\in\mathcal S}\Omega_R(M)=0\). The same-scale ratio's positive lower bound and the one-sided/augmentation costs in LM17 remain unpaid. SCC's old finite-source augmented collision result may be used directly for a different route; no claim is made that LM17 improves that old route's scalar parameter or removes augmentation.

Every displayed estimate is made after the fixed-source finite-free passage and construction of the true infinite IIC law already established in AR/GM. A finite graph does not carry a singleton-source current. At each fixed \(R,M\), the original Gaussian pair prior is a countable probability measure with its exact \(V_R\). Finite mark truncations converge by bounded convergence for meeting events and by domination for the finite count \(J_{R,M}\); covariance convolutions are absolutely summable because the Gaussian is summable and \(0\le G\le1\). No simultaneous outer-box/width limit or data-dependent observation is introduced. The constants in CT3, GW4 and AR17 then permit the stated all-real bounds, and restrictions to the already prescribed SQ family preserve their order.

Fresh and retained source scopes are recorded separately in the frozen author preparation. SCC's actual proof is read for its finite-source law and ratio; its unseen linked notes are not premises. H2 and external bubble divergence are not needed for LM3, although they explain why BI's fixed-root result has a different limit. The author also wrote AR, GM, BI, MI and OQ; their old reviews are not self-certification of LM. Root's questions and source-risk checks are not new proof contributions. No mathematical program or received helper was run. A complete independent review is required before adoption.

The original three-dimensional non-Gaussian conformal scaling-limit problem remains OPEN. This continuation pays one localized reference-law estimate at an explicitly unproved nondegeneracy ratio; it proves neither actual non-Gaussian amplitude nor uniqueness, fixed-power normalization or conformal invariance.
