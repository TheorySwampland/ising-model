# Prediction at weak observation strength in a bounded original pool

Ising 3.3.1; P64 author candidate QPE-v1, 2026-10-12 UTC. Sole new proof author: /root. This argument was formed after the actual publication of P63 at 8712082be31f1f8c868d9a447f36c340db986727. There is no independent verdict at author freeze. P62/P63 and every peer manuscript remain unchanged. The original non-Gaussian conformal scaling-limit target is OPEN in O1–O5.

The new bound preserves the two unknown global physical signs when estimating the diagonal part of the target. At every fixed pool-mass gate it controls the entire original optimal nonlinear energy after division by the square of the observation strength, uniformly down to arbitrarily small positive strengths. It is an upper bound. Neither positive selected physical second moment nor the bounded gate supplies a positive pool response.

## 1. Original experiment and theorem

First take the finite original free zero-field ferromagnetic experiment of P62: a connected finite loopless graph with common finite coupling J>0, a nonzero nonnegative source w, original variance V, both original ordered priors pi(a,b)=w_a w_b G(a,b)/V, original currents with sources (a triangle b, empty), and the ordinary completed NS integer record beta. The independently sampled target pair is retained, including all repeated physical marks. Let D denote the full pre-color data sigma(a,b,x,y,n1,n2,beta). The original pool E=E_beta contains every queried-zero endpoint and the marked root a; no new graph or kernel is substituted.

Let 0<=j<=B be an actual D-measurable density, and append the same original current–q–FK–physical-spin kernel as in P62/SSG. The complete probability is denoted Pbar. Its output after hiding marks and currents has density rho relative to the original colored-FK base Bcal; this is not a density on the complete integer-current space. The physical target remains
\[
 U=M_1M_2/V,\qquad M_i=\sum_z w_z\sigma_z^i.
 \tag{QPE1}
\]
On a finite graph lambda>0 is its retained comparison unit. The critical application always uses the original lambda_R. Put
\[
 X=W_E/\lambda,\quad W_E=\sum_{z\in E}w_z,\quad
 G_L=1_{\{X\le L\}},\quad j_L=jG_L,\quad m_L=E_Pj_L,\qquad L>0.
 \tag{QPE2}
\]
The gate is measurable in beta before any physical sign or Gaussian noise is sampled. It does not resample the selector, the target prior or the original ordinary future.

For deterministic alpha>=0, the actual pool observation is
\[
 Y_z^i=\sqrt{\alpha w_z/\lambda}\,\sigma_z^i+Z_z^i
 \quad(z\in E,\ i=1,2),\qquad
 O=\sigma(\beta,Y_E^1,Y_E^2).
 \tag{QPE3}
\]
The noises are independent standard Gaussians independent of the original experiment. Let F_L be the finite measure j_L Pbar with these noises appended. If m_L>0, define
\[
 {\cal E}_{j,L}(\alpha)
 =\int\left(E_{F_L/m_L}[U\mid O]\right)^2dF_L .
 \tag{QPE4}
\]
Its value is zero if m_L=0. No normalized probability is then formed.

For complete augmented components C, with their original q colors, set
\[
 a_C=W_C,\quad b_C=W_{C\cap E},\quad r_C=a_C^2/V,\quad
 r_*=\sup_C r_C,\quad
 \rho=\sum_Cr_C,\quad d=\sum_C q_Cr_C,\quad T_4=\sum_Cr_C^2.
 \tag{QPE5}
\]
All components and zero-weight components are retained. The inherited original base identities are
\[
 s:=E_{Bcal}d^2=\upsilon+\delta,\qquad
 t:=E_{Bcal}T_4=\tfrac32\upsilon+\delta,\qquad
 \upsilon=\operatorname{Var}_{Bcal}\rho,\qquad
 0\le s\le1,\quad s\le t\le\tfrac32s .
 \tag{QPE6}
\]
Define f(0)=0 and f(x)=x[1+2 log(96/x)] for 0<x<=3/2.

**Theorem.** On the same original experiment, for every finite B,L and every deterministic alpha>=0,
\[
 \boxed{\quad
 {\cal E}_{j,L}(\alpha)
 \le B\alpha^2L^2
       \left[\sqrt{f(s)}+2\sqrt2\,\sqrt{f(t)}\right]^2
 \le B\alpha^2L^2(1+2\sqrt3)^2 f(s).
 \quad}
 \tag{QPE7}
\]
No positive mass premise is needed for this unnormalized upper bound. The exact theorem is valid at each original real critical source scale after the fixed-source limiting construction in Section 6. B,L and alpha may also be inserted as scale-dependent values in the finite-scale bound; any limiting conclusion must retain their displayed costs.

Thus, on any given original family with s_R->0, fixed B,L and arbitrary deterministic 0<alpha_R<=alpha_0<infinity,
\[
 {\cal E}_{j,L}(\alpha_R)/\alpha_R^2\longrightarrow0.
 \tag{QPE8}
\]
In fact the finite bound places no upper restriction on alpha; the displayed bounded-strength range is the one needed when combining with the existing P63 probe. With varying B_R,L_R it suffices here that B_R L_R^2 f(s_R)->0. Normalizing the energy by its actual mass additionally divides the right side by m_{L,R}>0.

## 2. Two target parts and their different legitimate upper enlargements

Write the original fair first-spin sign on C as epsilon_C, so sigma1=epsilon_C and sigma2=q_C epsilon_C there. Conditional on the full pre-spin field A=D join sigma(q,Omega), these signs are independent and fair. The exact old four-sign decomposition is
\[
 U=d+Z,\qquad
 Z=2\sum_{\substack{C<D\\q_C=q_D}}
       q_C\sqrt{r_Cr_D}\,\epsilon_C\epsilon_D .
 \tag{QPE9}
\]
The order C<D uses any fixed measurable component enumeration. The diagonal contribution is exactly d. P62's upper enlargement revealed q itself and therefore revealed d without observing Gaussian data. Its valid upper bound consequently did not have a uniform alpha-squared factor for this part.

Here the two summands in QPE9 are estimated separately. All conditional expectations in the next argument use the same finite measure F_L and its normalized probability when m_L>0. If P_O denotes conditional projection onto O, then
\[
 \|P_OU\|_{L^2(F_L)}
 \le \|P_Od\|_{L^2(F_L)}+\|P_OZ\|_{L^2(F_L)} .
 \tag{QPE10}
\]
Each term may be bounded by projecting onto a different larger sigma-field. No comparison between the two auxiliary fields is required. Both are used only for upper bounds on their respective terms; neither is declared available to the actual observer.

### 2.1 Retain both global phases for the diagonal term

Let C0 be the augmented component containing the actual marked root a. Let zeta=q_a and define the relative colors
\[
 \widetilde q_C=q_Cq_a,\qquad
 d_0=\sum_C\widetilde q_C r_C,\qquad d=\zeta d_0.
 \tag{QPE11}
\]
Global reversal of all raw q colors preserves augmentation eligibility, its original coins and Omega. Conditional on D, the relative q configuration and Omega, zeta is consequently independent and fair. This follows from the actual fair raw-component law; independence of arbitrary augmented-component q colors given Omega is not asserted.

Additionally reveal the relative first signs
\[
 v_C=\epsilon_C\epsilon_{C0}.
\]
Given D, relative q, Omega and all v_C, the two remaining phases
\[
 A_0=\epsilon_{C0},\qquad B_0=\zeta\epsilon_{C0}
 \tag{QPE12}
\]
are independent fair signs. One can verify this by first conditioning on D,q,Omega and using the independent fair epsilon law: relative epsilon leaves epsilon_C0 fair, and the global q involution leaves zeta fair without affecting any revealed quantity. Equivalently the two global physical replica flips act freely on these four phase choices. The pre-color density j_L is fixed at this conditioning and changes none of these conditional phase probabilities.

For z in C,
\[
 \sigma_z^1=A_0v_C,\qquad
 \sigma_z^2=B_0\widetilde q_Cv_C,\qquad
 d=A_0B_0d_0 .
 \tag{QPE13}
\]
Both known coefficient patterns have absolute value one. Orient the actual pool Gaussian coordinates by these patterns and project onto their weighted vectors. For W_E>0 the two sufficient statistics have exactly the form
\[
 S_1=\sum_{z\in E}\sqrt{w_z/W_E}\,v_{C(z)}Y_z^1
        =\sqrt h\,A_0+N_1,\quad
 S_2=\sum_{z\in E}\sqrt{w_z/W_E}\,
          \widetilde q_{C(z)}v_{C(z)}Y_z^2
        =\sqrt h\,B_0+N_2,\qquad h=\alpha X.
 \tag{QPE14}
\]
The remaining orthogonal coordinates are pure Gaussian noise. N1,N2 are independent standard Gaussians, independent of both phases at this conditioning. The original profile is unchanged. On the actual supported prior w_a>0 and a in E, so W_E>0; a formal zero-weight pool has zero dose and zero prediction of d.

For a fair binary A observed through sqrt(h)A+N, the posterior mean is tanh(sqrt(h)S). Write
\[
 Q(h)=E\tanh^2(h+\sqrt h N),\qquad
 0\le Q(h)\le\min\{1,h\},\qquad Q(0)=0 .
\]
These are SSG/P62's binary identities. The exact conditional prediction of d under this auxiliary enlargement is
\(d_0\tanh(\sqrt hS_1)\tanh(\sqrt hS_2)\).
Its conditional squared norm is \(d_0^2Q(h)^2\). Projection contraction and Q(h)<=h therefore give
\[
 \boxed{\quad
 \|P_Od\|_{L^2(F_L)}^2
 \le E_{\overline P}[j_Ld^2Q(\alpha X)^2]
 \le\alpha^2 E_{\overline P}[j_Ld^2X^2].
 \quad}
 \tag{QPE15}
\]
The QPE15 expectation simply integrates the exact same kernel after the auxiliary information is forgotten. Revealing the absolute q phase instead would destroy this two-channel payment.

### 2.2 The existing component-pair posterior pays the off-diagonal term

For Z alone enlarge to the full original A=D join sigma(q,Omega), retaining absolute q but not the epsilon signs. The observations on one augmented component have the original combined two-channel precision
\(\tau_C=2\alpha b_C/\lambda\).
P62's directly derived component-pair posterior identity gives
\[
 \|E[Z\mid A,Y_E]\|_{L^2(F_L)}^2
 =4E_{\overline P}\!\left[
 j_L\sum_{\substack{C<D\\q_C=q_D}}
 r_Cr_D Q(2\alpha b_C/\lambda)Q(2\alpha b_D/\lambda)
 \right].
 \tag{QPE16}
\]
The conditional component means are independent and centered, so distinct unordered pair products are orthogonal even when they share one component. The coefficient in QPE9 is squared here; no second diagonal d term occurs.

Since Q(u)<=u and all retained terms are nonnegative,
\[
 \begin{split}
 \|P_OZ\|_{L^2(F_L)}^2
 &\le16\alpha^2 E_{\overline P}
       \left[j_L\sum_{C<D:q_C=q_D}
            r_Cr_D b_Cb_D/\lambda^2\right]\\
 &\le8\alpha^2E_{\overline P}
       \left[j_L\left(\sum_Cr_C b_C/\lambda\right)^2\right]
 \le8\alpha^2E_{\overline P}[j_Lr_*^2X^2].
 \end{split}
 \tag{QPE17}
\]
There is no degree truncation of the actual predictor in QPE15–17. Conditional projection and the exact auxiliary predictors bound all measurable actual pool statistics.

## 3. Retain the source bias and finish the theorem

The base physical replicas are independent original Ising copies. Existing conditional Jensen and ordinary nonnegative-source Wick domination give
\[
 E_{Bcal}\rho^k\le k!\quad(k\ge1),\qquad
 E_{Bcal}[\rho^3e^{\rho/2}]\le96 .
 \tag{QPE18}
\]
For any 0<=H<=rho^2 with E_Bcal H=x<=3/2, the elementary old WPV cutoff at L_x=2 log(96/x) proves
\[
 E_{Bcal}[\rho H]\le L_xx+96e^{-L_x/2}=f(x).
\]
At x=0 the nonnegative H is zero almost surely and the same conclusion holds. This paragraph restates the old source-biased cutoff; no higher-cumulant monotonicity or faulty literal repeated-label ADC hierarchy is used.

The true unselected output density is rho Bcal. Because d^2<=rho^2, r_*^2<=T4<=rho^2, QPE6 and QPE18 give
\[
 E_{\overline P}d^2=E_{Bcal}[\rho d^2]\le f(s),
 \qquad
 E_{\overline P}r_*^2
 \le E_{Bcal}[\rho T_4]\le f(t).
 \tag{QPE19}
\]
The target prior integrates to one only in these unselected moments. Inside j_L it remains present; its dependence is bounded only by the actual j_L<=B. Applying X<=L on the gate to QPE15 and QPE17, and then using QPE10, proves the first QPE7 inequality.

For 0<s<=1, f is increasing up to 3/2 and
\(f(3s/2)=(3/2)f(s)-3s\log(3/2)\le(3/2)f(s)\).
The last inequality of QPE7 follows from t<=3s/2. The s=0 case has t=0 and both terms zero. This completes the proof, including alpha=0.

## 4. What the bounded gate retains, and what its removal still costs

The original critical full-Gaussian pool estimate remains exactly
\[
 E_PX^2\le 2/p_D^2,\qquad p_D=\tanh^2\beta_c>0 .
\]
It is the P62/GM/SP/PPD same-law input, not a new higher pool-moment bound. Thus, for m=E_Pj,
\[
 \epsilon_L:=E_P[j1_{\{X>L\}}]\le\frac{2B}{p_D^2L^2},
 \qquad
 m_L=m-\epsilon_L.
 \tag{QPE20}
\]
If m>=m0>0 and \(L\ge2\sqrt{B/m_0}/p_D\), then m_L>=m0/2. This retains mass on the same actual family at one fixed L. It does not prove a positive response on that gate.

Because G_L is O-measurable, restriction from j to j_L leaves the conditional predictor unchanged on the gate, even when j itself is not O-measurable. Indeed the factors G_L cancel in the ratio E[j_L U|O]/E[j_L|O] wherever the denominator is positive. Therefore
\[
 0\le{\cal E}_{j}(\alpha)-{\cal E}_{j,L}(\alpha)
 \le E_{\overline P}[j1_{\{X>L\}}U^2]
 \le16\epsilon_L\left[
     \log^2(2B/\epsilon_L)+2\log(2B/\epsilon_L)+2\right].
 \tag{QPE21}
\]
The last step uses exactly P62's original physical exponential moment
\(E_{\overline P}e^{|U|/4}\le2\) and its layer-cake proof. It applies to this bounded nonnegative tail density independently of the earlier IRM no-hit interpretation. At epsilon_L=0 the error is zero. B=0 gives the zero measure throughout.

On arbitrary finite graphs QPE20 instead uses its exact E_P X^2. QPE21 is uniform in the common intensity, but after division by alpha_R^2 its displayed tail cost remains. Fixed L and positive retained mass do not erase that cost. In particular QPE8 is a theorem about the bounded-pool energy; no unproved normalized full-pool tail uniformity is inferred from E X^2 alone.

## 5. A precise full-versus-pool innovation on a hypothetical joint-collapse family

This corollary uses already published P63, not a new positive actual pool test. Suppose a given original critical family has fixed B, m_R>=m0>0 and
\(\delta_R+\upsilon_R\to0\).
Fix one L satisfying QPE20 and one finite alpha0>0. The actual pre-color density j_{L,R} still has bound B and mass at least m0/2. P63 SAC14 and SAC18–19 therefore give a constant k0>0 depending only on the retained B,m0,alpha0 and the original homogeneous Gaussian comparison, such that eventually
\[
 {\cal E}_{j_L,Y_{\rm all}}(\alpha_R)\ge k_0^2\alpha_R^2/B
 \quad\hbox{for every deterministic }0<\alpha_R\le\alpha_0.
\]
Append all original Gaussian sites on one common probability space and set
\(O_{\rm all}=\sigma(\beta,Y_{\mathbb Z^3}^1,Y_{\mathbb Z^3}^2)\).
It contains the actual pool O and the Gaussian-only field used by P63. Pythagoras for the nested conditional projections, with the same finite measure F_L, now proves
\[
 \boxed{\quad
 \int\left|E[U\mid O_{\rm all}]-E[U\mid O]\right|^2dF_L
 \ge\alpha_R^2\left[
       k_0^2/B-BL^2(1+2\sqrt3)^2f(s_R)\right].
 \quad}
 \tag{QPE22}
\]
The bracket is eventually at least k0^2/(2B). Both conditional expectations use F_L/m_L; the shorthand does not change the selected law. This lower bound describes information still supplied by the additional exterior Gaussian observations, conditional on the stated family. It is compatible with a vanishing bounded-pool energy and is not a contradiction.

No such joint-collapse family is newly constructed. The corollary does not identify a fresh terminal spin law, a natural-versus-fresh surplus, a Binder floor or non-Gaussianity of the original unweighted field. Its purpose is to state exactly why a full-space positive signal can remain while the original bounded pool has no response at the alpha-squared scale.

## 6. Critical passage, attribution and remaining work

All algebra starts on the finite original graph. For the actual critical application, inherit the already verified CFK/SSG/P62 construction: fixed physical source marks and finite source support, outer free boxes and complete current components including their zero boundaries, the full original physical kernel, then the entire summable Gaussian source at a fixed real R. Define the actual selector and gate on that completed original law; do not assume threshold continuity in finite-volume approximations.

The global phase decomposition is a measurable operation in the constructed countable kernel. C0 contains the retained marked root. The component enumeration is fixed; every relative first sign is an actual sign ratio to epsilon_C0. The independent fair root phase follows on all finite collections of relative signs and extends to their generated sigma-field. The same global q involution preserves the entire augmentation construction. No infinite-component or allocation-graph uniqueness theorem is introduced.

At fixed R the source mass W_R is finite and V_R>0. The sums defining d, d0, rho and Z are absolutely dominated by powers of W_R. The actual pool is finite almost surely under the inherited ordinary NS construction. Its Gaussian reductions are consequently finite; the formal zero-weight case was covered. Conditional projection uses L2, justified by the existing original physical-source moments and bounded density. For QPE22, the countable all-site Gaussian statistics have the same l2 coefficient tail control as P63. Only after all these objects are fixed does R vary through the given family of real scales.

SSG's binary posterior and global-flip symmetry, WPV/P62's exact component expansion and source-biased cutoff, and GM/SP/PPD's critical pool norm retain their existing attribution. QPE16 is the off-diagonal part of P62's already proved auxiliary posterior identity. QPE20–21 are applications of existing pool and exponential-tail inputs to an actual observer-measurable gate. The new step is QPE11–15's phase-preserving upper enlargement for d, paired with QPE17 and the same source bias to give QPE7–8 for the entire bounded-pool nonlinear predictor. QPE22 is a nested-projection consequence after combining this result with the already published P63 premise.

The bounded duplicate search covers the hydrated own work and the operative peer333 Gaussian-pool sources; no existing phase-quotient two-replica diagonal estimate was found there. This is not a repository-wide or literature-wide priority claim. The generic binary-channel, conditioning and triangle-inequality methods are standard; only their stated original-law application is under review.

No numerical program, graph enumeration or simulation was used to prove these claims. Source scripts verify bytes and identities only. A complete noncontributor review is requested after author freeze. Positive actual IRM pool response, the exact weighted P60 light-first-current/large-connector fee, the sole fixed-L original-plane fine-count KL challenger, and all original O1–O5 obligations remain open.

