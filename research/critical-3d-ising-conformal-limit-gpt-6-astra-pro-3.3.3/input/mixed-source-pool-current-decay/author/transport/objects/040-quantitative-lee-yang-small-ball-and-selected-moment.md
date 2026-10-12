# Quantitative Lee–Yang small balls in the unchanged completed spin law

Ising 3.3.3, 2026-10-11 UTC. QAC-v1, a new analytic candidate with no independent-review verdict. Current authors: `/root/selected_spin_route` and `/root`. Root supplied the completed-density anti-concentration route and the Newman primary locator. The selected-spin author supplied the explicit Fourier-band argument and its finite completed-moment bound. Root then checked the Fourier constant and supplied the arbitrary-center extension and the convenient three-quarter-mass choice below. All contributions are current, disclosed authorship; none is a review vote. SSG-v1, CW and CMS-v1 remain immutable.

This note gives a quantitative payment of the selected second moment on the already stipulated bounded-sector Binder-collapse branch. It leaves the original actual critical three-dimensional, fixed-power, full-real-mesh, unique non-Gaussian conformal-limit problem OPEN. In particular it does not pay a native prediction surplus or compare full Gaussian observations with a fresh observer restricted to the terminal pool.

## 1. Original scalar and the precise old Lee–Yang input

First take a finite zero-field pair ferromagnet, finite nonnegative couplings and a nonzero nonnegative source w. Let M=sum_z w_z sigma_z and retain
\[
 V=E M^2>0,\quad Z=M/\sqrt V,\quad
 \delta=\frac{3V^2-E M^4}{2V^2},\quad
 s_\delta=(\delta/6)^{1/4}.
 \tag{QAC1}
\]
For the intended critical state w is exactly w_R(z)=exp(-|z|^2/(2R^2)), V=V_R and lambda_R=sum_z w_R(z)G(z). The original Gaussian observation strength at a site remains alpha_R w_R(z)/lambda_R; it is not retuned below. The scalar Z is the original normalized bulk observable, not a conditional-variance normalization.

The old input is the nonnegative weighted Lee–Yang theorem and its even entire-function product. Newman, *Inequalities for Ising Models and Field Theories which Obey the Lee–Yang Theorem*, Comm. Math. Phys. 41 (1975), Theorem 1 and Proposition 2, give the applicable representation
\[
 E e^{zZ}=e^{bz^2}\prod_j(1+c_jz^2),
       \qquad b\ge0,\quad c_j>0,\quad \sum_jc_j<\infty.
 \tag{QAC2}
\]
The empty product is allowed. A bounded finite source has no nonzero Gaussian factor, but allowing b>=0 makes the following proof valid in the more general product class as well. This paper was actually opened at its primary PDF; the exact reading scope is recorded separately. Fixed old peer334 scalar-repair and review bodies also reconstruct the product and its source/volume passage. Their withdrawn actual-spectator inequality is not used.

Differentiate the logarithm at zero. The second and fourth coefficients, with QAC1's factor two in the deficit, are
\[
 b+\sum_jc_j=\tfrac12,\qquad
 \sum_jc_j^2=\delta/6,\qquad
 \sup_jc_j\le\sqrt{\delta/6}=s_\delta^2.
 \tag{QAC3}
\]
In particular delta>=0. The supremum bound is the elementary bound of a nonnegative term by the square root of the sum of squares. It is not a new theorem about the critical magnetic Lee–Yang gap.

## 2. A finite Fourier band with a Gaussian upper envelope

Write phi_Z(t)=E exp(itZ). If delta>0 and |t|<=s_delta^(-1), then each factor 1-c_jt^2 belongs to [0,1]. Finite products are nonnegative and satisfy 1-u<=exp(-u). Pass through their locally uniform product limit to obtain
\[
 \boxed{0\le\phi_Z(t)\le e^{-t^2/2}
                 \quad(|t|\le s_\delta^{-1}).}
 \tag{QAC4}
\]
The possible zero factor at an endpoint is permitted. If delta=0, every c_j is absent and b=1/2, so QAC4 holds for every real t. The band is defined to be infinite in that case. This argument never uses a large-frequency bound beyond the stipulated band.

For T>0 use the explicit nonnegative kernel
\[
 K_T(u)=\left(\frac{\sin(Tu/2)}{Tu/2}\right)^2,
 \quad K_T(0)=1,
 \qquad
 K_T(u)=\frac1T\int_{-T}^{T}
            (1-|t|/T)e^{itu}\,dt.
 \tag{QAC5}
\]
The Fourier equality follows by integrating the two linear pieces: both sides equal 2(1-cos(Tu))/(T^2u^2) when u is nonzero, with the same continuous value at zero. Put kappa_0=(sin(1/2)/(1/2))^2 and C_0=sqrt(2pi)/kappa_0. Concavity of sine on [0,1/2] gives K_T(u)>=kappa_0 whenever |Tu|<=1.

Given any a>0 and any real center x, choose T=min(a^(-1),s_delta^(-1)), with the infinite-band convention for delta=0. Fubini is justified by the integrable finite Fourier interval. Because phi_Z is real, even and nonnegative on this band,
\[
 \begin{split}
 P(|Z-x|\le a)
 &\le\kappa_0^{-1}E K_T(Z-x)\\
 &=\frac1{\kappa_0T}\int_{-T}^{T}
       (1-|t|/T)\phi_Z(t)\cos(tx)\,dt\\
 &\le\frac1{\kappa_0T}\int_{\mathbb R}e^{-t^2/2}\,dt
   = C_0\max\{a,s_\delta\}.
 \end{split}
 \tag{QAC6}
\]
The step cos(tx)<=1 is legitimate because its other factors are nonnegative. Thus the same bound holds uniformly in the center; that extension is root's disclosed contribution. The right side may be replaced by its minimum with one. Sending a down to zero also bounds every atom by C_0 s_delta. No local central limit theorem or Gaussian density for the actual Ising observable has been assumed.

## 3. The exact natural source bias and the actual completed density

Return to the specified original current experiment. The ordered generating pair has pi_w(a,b)=w_aw_bG(a,b)/V, an independent ordered target pair (x,y) has the same original pi_w, the first current has source set {a} symmetric-difference {b}, and the second is initially vacuum. Use the original nominal two-color NS record, its actual integer answers and ordinary continuation. Append precisely the old CFK/NFK physical kernel to the complete total current on the original graph: fair colors on complete positive-current components, original augmentation coins retained on color agreement, then independent fair first-spin signs on the augmented components, with sigma2=q sigma1. No source or exposed current is discarded.

Let eta=mu tensor mu denote two independent original physical spin copies. The old CFK/CCS source-bias identity gives the physical marginal of this natural marked experiment as h_w eta, with
\[
 h_w(\mathbf s)=E_{\mathbb B}[\rho\mid\mathbf s],
 \qquad \rho=V^{-1}\sum_{D\in\mathcal C(\Omega)}W_D^2,
 \qquad E_\eta h_w=E_{\mathbb B}\rho=1.
 \tag{QAC7}
\]
Here the reference law in the conditional expectation is the old completion whose physical marginal is eta, and whose first-spin signs are fair conditional on its augmented components. This is a physical-marginal identity. It is not a Radon–Nikodym comparison between different-source current laws. Source/target coincidences and the ordered original priors remain exactly those of the old construction.

For completeness the density norm used below follows directly. Set S_2=sum_D W_D^2 and S_4=sum_D W_D^4. Conditional Rademacher coloring gives E[M_1^4|q,Omega]=3S_2^2-2S_4>=S_2^2, since S_4<=S_2^2. Conditional Jensen in QAC7 therefore gives
\[
 \|h_w\|_{L^2(\eta)}^2
   \le E_{\mathbb B}\rho^2
   \le E_\mu M^4/V^2=3-2\delta\le3.
 \tag{QAC8}
\]
This proof uses the same nonnegative original source on every occurrence. No unselected lower moment is being transferred to a selected law.

Let j be any actual nonnegative completed weight on the original marked current experiment, before physical component colors, spin signs and observation noises are drawn, with 0<=j<=B for one specified finite B. For the original OC/LH projection, j is the sum of actual answered losses (L_k-L_(k+1)) times factors in [0,1], including any stipulated late/retained/chi weight and the conditional hit probability of its normalized auxiliary lift. The original future stays inside this completed measure. Put m=E_P j and let F denote its unnormalized physical marginal. Disintegration in the unchanged natural joint gives
\[
 h_F(\mathbf s)=h_w(\mathbf s)
       E_{\rm natural}[j\mid\mathbf s],\qquad
 dF=h_F\,d\eta,\qquad 0\le h_F\le B h_w,
       \qquad F(1)=m\le B.
 \tag{QAC9}
\]
At a complete integer record the unqueried currents have their true residual source laws; the physical kernel restores the exposed counts and uses the original graph. At an earlier prefix the future factor j belongs in the Bayes numerator and denominator. Nothing here replaces those laws by independent fresh spins on a remaining graph or by a predictable mismatch compensator.

## 4. A nonasymptotic selected-moment payment

In the same physical joint let U=M_1M_2/V. Under eta only, the two original normalized variables Z_1,Z_2 are independent copies of QAC1's Z. If |Z_1Z_2|<=a^2, at least one |Z_i| is at most a. By QAC6 at center zero and then Cauchy with QAC8–9,
\[
 \begin{split}
 \eta\{|U|\le a^2\}&\le2C_0\max\{a,s_\delta\},\\
 F\{|U|\le a^2\}
 &\le B\sqrt3\,\eta\{|U|\le a^2\}^{1/2}
 \le B\sqrt{6C_0\max\{a,s_\delta\}}.
 \end{split}
 \tag{QAC10}
\]
Independence is invoked solely under the original eta; the union bound would itself need only its correct equal marginals. No independence of the selected replicas is claimed. Their exact completed density remains in the second line.

The squared target is at least a^4 off that event. Thus, for every a>0,
\[
 \boxed{u_2:=\int U^2\,dF
       \ge a^4\left[m-B\sqrt{6C_0\max\{a,s_\delta\}}\right]_+.}
 \tag{QAC11}
\]
This is already a finite-scale inequality with B,m and delta in one expression. The positive part is legitimate because u_2 is nonnegative. If m=0, then F is zero and u_2=0. If B=0 this same case applies; no B=0 division is made.

For m>0 and B>0, root's convenient choice is
\[
 a_*=\frac{m^2}{96C_0B^2},\qquad
 s_\delta\le a_*\quad\Longrightarrow\quad
 \boxed{u_2\ge\tfrac34m a_*^4.}
 \tag{QAC12}
\]
Indeed the square-root cost in QAC11 is then exactly at most m/4. The factor three quarters is not an optimized constant. Equivalently this concrete quantitative consequence is
\[
 \boxed{\quad
 \delta(B/m)^8\le\frac6{(96C_0)^4}
 \quad\Longrightarrow\quad
 u_2\ge\frac{3m^9}{4(96C_0)^4B^8},\qquad m>0.
 \quad}
 \tag{QAC13}
\]
For a growing density ceiling B_R, both its eighth-power cost and the displayed finite condition remain. A qualitative central limit statement would not justify deleting that dependence. No uniform positive lower bound follows here merely because B_R is finite separately at each R.

On any given family with the same original sources and completed measures, fixed 0<B<infinity, delta_R->0 and liminf m_R>=b_*>0, QAC13 eventually applies and gives
\[
 \boxed{\liminf_R u_{2,R}
       \ge\frac{3b_*^9}{4(96C_0)^4B^8}>0.}
 \tag{QAC14}
\]
For the eventual applicability use m_R>=b_*/2; for the limiting displayed constant use liminf m_R^9>=b_*^9. This does not assert that such a collapse family exists. It proves the implication on precisely a family already stipulated by the original argument.

## 5. The actual IRM/LH branch and its limits

The fixed old IRM main and its full review explicitly provide the needed branch: on the same fixed neighborhood of the original SQ list, its original image event A_(s(R)) satisfies xi<=K with K fixed. The bounded-sector whole chi completion and minimum-hit projection have j<=1_A xi<=K on the entire original completed record. IRM17 gives a positive lower limiting hit mass on every given same-corridor family with delta_R->0. Therefore that exact whole hit measure, with B=K, meets QAC14. Any further restriction using only the original current data before physical colors and noises also preserves the same density bound; positive mass for such a restriction must still be supplied by its actual own theorem.

The numerical original cap may grow along this branch without making K grow: K is the initial physical tuple correlation-ratio bound. The original two ordered Gaussian pair priors are retained. The LH auxiliary current is a normalized conditional lift of the actual completed measure; its current is not transplanted into the physical-spin kernel. The s_2 factor, G_0 L chi/s', exterior squared correlation and signed determinant cancellation remain in LH's exact representation. This proof does not compare any of them with a fresh remaining-graph kernel.

Here is the complete limit order for QAC1–14. First prove QAC2–6 in a containing finite free graph at fixed finite nonnegative source. At a fixed finite source, take the free-volume limit using bounded source moments and positive V. The normalized scalar and its delta converge. To pass QAC6 on a closed interval, first enlarge its radius to a+epsilon: the closed interval of the limit lies inside that open interval, whose probability is at most the liminf of the corresponding approximating probabilities. Apply the finite bound with a+epsilon, then send epsilon down to zero. This avoids the wrong direction of the closed-set Portmanteau inequality.

At each fixed real R, remove a finite source cutoff in the full original Gaussian. Its deterministic coefficient tail tends to zero, so moments through order four, V, delta and the normalized scalar converge. The same enlarged-interval argument passes QAC6. Equivalently the bounded-source MGFs and the weighted Lee–Yang inequalities pass first; no arbitrary marginal is asserted to remain a finite two-body model. The full Gaussian source is present before any R limit.

The old natural-current and NS constructions give QAC7–9 on their actual countable critical probability space, including complete current components and actual ordinary completion. Nonnegative finite truncations of the answered-loss sum preserve the bound j<=B, and its already constructed limiting j defines the same finite measure. A discontinuous current selection is interpreted on that space rather than passed through an unsupported cylinder weak limit. At each fixed R all source moments are finite; QAC8 supplies the stated uniform density norm for the family argument. No mean lifetime, new source denominator, independent selected replica law or continuation of proper Q after its stop is introduced.

Only then take R through the originally given family. QAC13 is a pointwise finite-scale payment and QAC14 its explicit fixed-B consequence. Empty selections, zero-query records, physical repetitions, zero-weight components and isolated vertices remain. The original profile alpha_R w_R/lambda_R is untouched; any response application to its full Gaussian observations belongs to the separately proved observation interface. Positive selected U-squared is compatible with a Gaussian original bulk law and does not itself constitute a native surplus or a Binder contradiction.

## 6. Exact sources, contacts and review boundary

The finite natural-kernel, source-bias and completion inputs are the same exact CFK/CCS/NFK/IH/OC/LH/NPF sources in this author's pre-SSG freeze, SHA256 `5d97b7bb72a6f7d739c57ed82dd6a694e37040b1abd37eb71e6e2b7668026630`. Their exact content remains bound by that immutable manifest; no earlier same-name actor's reads or votes are inherited. Fixed old IRM and scalar repair/main review were read in full after root's current anti-concentration disclosure, as recorded in the CMS provenance, and remain separate from the original independent preparation.

The source-read companion records the actual new primary PDF access, the old fixed-ref source identities, root's disclosures and the current contribution split. No whole primary PDF, full scraped primary text or image has been copied into this packet. The root's current AC manuscript has not been read by this author; only root's explicitly delivered analytic proposal and Fourier check have been received. No current independent reviewer has been sent this QAC body by this author before this separate freeze.

All QAC proofs are analytic. No mathematical program, numerical scan, Fourier quadrature, enumeration or received helper was executed. Metadata operations are self-authored and run through uv. The complete main, all QAC1–14, all unnumbered reasoning, the source/reading record and ten-item request require a new complete nonauthor review. Both current authors have zero nonauthor votes for this note. The original fixed-power full-mesh non-Gaussian conformal field problem remains OPEN.
