# The literal full Gaussian probe stays away from the actual stopped pool in L2

Ising 3.3.6; author: **/root/conformal_os_bridge**, 2026-10-12 UTC. Root supplied the routing question; the present author derived this note. This is a new author manuscript, not an independent-review verdict. The original positive-amplitude and complete non-Gaussian conformal-limit problem remain **OPEN**.

**Result.** In the original critical Gaussian-source experiment of SSG/WPV/SAC, the actual stopped pool captures only \(O(R^{-1})\) of the noise-coefficient mass of SAC's literal full-field statistic in selected finite-measure expectation at a fixed density bound. At bounded Gaussian strength, on every stipulated same-family selection with a fixed density bound and a positive mass floor, neither that linear statistic nor SAC's literal bounded tanh product can be approximated in ordinary L2 by functions of the actual pool observer. The proof uses the original pool moment, unchanged selected law and Gaussian noises. This is a statement about approximating these random probes. It is not an obstruction to a different pool test having the same \(U\)-response.

The accompanying source ledger binds the completely read canonical main/review pairs and their precise adoption scope. Old SSG block predictions, WPV pool moments, SAC anti-concentration and OPP optimal-energy bounds keep their original credit; no new review vote on them is claimed.

## 1. The original law and the observer

Use the infinite critical free zero-field nearest-neighbor Ising state \(\mu\) on \(\mathbb Z^3\), with fixed \(\beta_c\). For each real \(R\ge1\), retain the entire prescribed source and its original normalizers:
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
 W_R=\sum_z w_R(z),\quad
 V_R=\mu\left(\sum_z w_R(z)\sigma_z\right)^2,\quad
 \lambda_R=\sum_z w_R(z)G_c(0,z).
 \tag{PN1}
\]
All three normalizers are finite and strictly positive.

Let \(P_R\) denote exactly SSG/WPV's original mark/current probability: two independent ordered priors
\(\pi_R(a,b)=w_R(a)w_R(b)G_c(a,b)/V_R\), the original sourced-plus-vacuum integer currents, the stipulated NS ordinary completion, and its actual integer record \(\beta_R\). Repeated physical marks, both actual current arrays and queried-zero endpoints remain present. The pool is the same almost-surely finite \(E_R=E_{\beta_R}\). Append the unchanged natural full-graph current/color/augmentation/physical-sign kernel; write \(\overline P_R\) for this extension and \(M_i=\sum_z w_R(z)\sigma_z^i\).

Take the same actual completed pre-color density
\[
 0\le j_R\le B<\infty,\qquad m_R=E_{P_R}j_R.
 \tag{PN2}
\]
It may depend on the complete original pre-color data; observer measurability of \(j_R\) is not required. In particular this includes the stipulated IRM/RPF selectors when their stated fixed bound applies. No such family or positive mass is constructed here.

Append all original independent Gaussian noises, independent of the entire pre-noise experiment, at the unchanged deterministic finite strength \(\alpha_R>0\):
\[
 Y_z^i=\sqrt{\alpha_R w_R(z)/\lambda_R}\,\sigma_z^i+Z_z^i,
 \qquad i=1,2.
 \tag{PN3}
\]
The actual observer receives precisely
\[
 \mathcal O_R=\sigma(\beta_R,Y_{E_R}^1,Y_{E_R}^2).
 \tag{PN4}
\]
For a countable-coordinate definition, include the variables
\(1_{\{z\in E_R\}}Y_z^i\) and the record determining \(E_R\). It receives no pool-exterior Gaussian coordinate, unobserved spin, full unqueried current, color or augmentation component. Defining the full noise family in PN3 is only the common probability space used already by SAC.

Let \(\nu_R\) be the finite measure obtained by multiplying this full law by \(j_R\). It has mass \(m_R\). All integrals below are against this same finite measure. If \(m_R>0\), conditional expectations use the probability \(\widehat\nu_R=\nu_R/m_R\); we suppress that subscript after stating it. If \(m_R=0\), the unnormalized integrals are zero and no selected conditional probability is formed.

## 2. The paid original pool and source estimates

The complete WPV26 theorem, also restated and reviewed as OPP21, gives
\[
 E_{P_R}W_{E_R}^2\le \frac{2\lambda_R^2}{p_{\rm D}^2},
 \qquad W_{E_R}=\sum_{z\in E_R}w_R(z),\qquad
 p_{\rm D}=\tanh^2\beta_c>0.
 \tag{PN5}
\]
This is the original unselected pool moment. Its old proof first averages genuine padding at the coarse parity record and then uses the original source-component identity. It is not a product-padding assertion after full integer conditioning or selection. Here selection enters only through the explicit bound \(j_R\le B\).

Put
\[
 r_R=\frac{W_{E_R}}{W_R}\in[0,1],\qquad
 \varepsilon_R=\int r_R\,d\nu_R.
 \quad\text{Then}\quad
 \varepsilon_R
 \le\frac{\sqrt2 B}{p_{\rm D}}\frac{\lambda_R}{W_R}.
 \tag{PN6}
\]
Indeed \(E[j_RW_{E_R}]\le B E W_{E_R}\), and Cauchy followed by PN5 proves the displayed bound. No independence of \(j_R\) and the pool is used.

The classical infrared bound in the original model, stated with its exact parameter range in Duminil-Copin–Panis (1.6), yields \(G_c(0,x)\le C_{\rm IR}/|x|_\infty\) for \(x\ne0\). Thus
\[
 \lambda_R\le C_1R^2,\qquad
 W_R\ge e^{-3/2}R^3,\qquad
 \varepsilon_R\le C_2B/R
 \quad(R\ge1).
 \tag{PN7}
\]
Here and below constants use the fixed original model. For completeness, the infinity-norm shell \(n\ge1\) has \(24n^2+2\) points, and its Gaussian weight is at most \(e^{-n^2/(2R^2)}\). Therefore
\[
 \lambda_R
 \le1+26C_{\rm IR}\sum_{n\ge1}n e^{-n^2/(2R^2)}
 \le1+26C_{\rm IR}\bigl(R^2+\sqrt{\pi/2}\,R\bigr).
\]
For the last inequality integrate \((x+1)e^{-x^2/(2R^2)}\) on each interval \([n-1,n]\). The cube \(|z_i|\le\lfloor R\rfloor\) has at least \(R^3\) points and each of its weights is at least \(e^{-3/2}\), proving the lower bound for \(W_R\). These estimates hold for every real \(R\ge1\); no exponent or family selection is assumed.

We also need the old homogeneous source comparison in the opposite direction to SSG31:
\[
 V_R\le \lambda_RW_R.
 \tag{PN8}
\]
The elementary spectral step is recalled to fix its scope. The covariance \(G_c\) has a finite positive spectral measure on the torus. The Fourier transform of the lattice Gaussian is nonnegative; explicitly it is
\((2\pi)^{3/2}R^3\sum_{n\in\mathbb Z^3}e^{-R^2|k+2\pi n|_2^2/2}\).
Consequently \(G_c*w_R\) is positive definite and
\(\lvert(G_c*w_R)(x)\rvert\le(G_c*w_R)(0)=\lambda_R\).
Pointwise nonnegativity of \(G_c,w_R\) gives \(0\le G_c*w_R\le\lambda_R\). Summing against \(w_R\) proves PN8. This is exactly the spectral source fact used in WPV25/OPP21 and reconstructed in their complete reviews. It is not a comparison on arbitrary deleted graphs or finite boxes.

Finally the original physical output density satisfies the already proved SAC2/WPV14 contract
\[
 d\overline P_R^{\rm phys}=h_R\,d(\mu\otimes\mu),\qquad
 \|h_R\|_2^2\le2-\delta_R\le2.
\]
Here \(\delta_R=(3V_R^2-\mu[(\sum_z w_R(z)\sigma_z)^4])/(2V_R^2)\) is the original nonnegative half-Binder deficit. Cauchy against that independent reference pair and the original fourth-moment ceiling give
\[
 E_{\overline P_R}M_i^2\le\sqrt6\,V_R,\qquad
 \int M_i^2\,d\nu_R\le B\sqrt6\,V_R.
 \tag{PN9}
\]
Only the reference pair is independent; the actual selected physical replicas have not been replaced by it.

## 3. Exact missing noise and every pool-measurable approximation

SAC16/SSG30's literal full statistics and bounded probe are
\[
 \begin{split}
 T_i&=\sum_z\sqrt{w_R(z)/W_R}\,Y_z^i
       =\mu_i+\sum_z c_zZ_z^i,\\
 c_z&=\sqrt{w_R(z)/W_R},\qquad
 \mu_i=\sqrt{\alpha_R/(\lambda_RW_R)}\,M_i,\\
 F_R&=\tfrac12[1+\tanh(T_1)\tanh(T_2)].
 \end{split}
 \tag{PN10}
\]
At fixed \(R\), the signal sum is absolutely convergent and \(\sum_zc_z^2=1\), so the noise sum exists in L2. Bounded selection preserves these limits. No white-noise sequence is asserted to lie in \(\ell^2\).

For the proof alone, enlarge \(\mathcal O_R\) to \(\mathcal H_R\), which additionally knows every original pre-color variable and both complete physical spin configurations. Thus \(j_R,r_R,\mu_i\) are known, and each observed \(Z_z^i\), \(z\in E_R\), can be recovered by subtracting the known signal from \(Y_z^i\). Define
\[
 \xi_i=\mu_i+\sum_{z\in E_R}c_zZ_z^i.
 \qquad
 (T_1,T_2)\mid\mathcal H_R
 \ \stackrel{\rm law}{=}\
 (\xi_1+\sqrt{1-r_R}\,Z_1,\,
  \xi_2+\sqrt{1-r_R}\,Z_2),
 \tag{PN11}
\]
where the two noises on the right are independent standard Gaussians.

To justify PN11, first condition on the pre-noise variables: the finite pool and both spin configurations are then fixed. The noises on the complement of that pool remain independent of its observed noises, with coefficient variance \(\sum_{z\notin E_R}c_z^2=1-r_R\). Multiplication by \(j_R\), chosen before those noises, leaves this kernel unchanged. Finite-coordinate limits give the stated countable sums. The enlargement is used to prove a lower bound on approximation error; no information has been added to the actual observer.

For **every** real \(A\in L^2(\mathcal O_R,\nu_R)\), Gaussian orthogonality in the larger field gives
\[
 \int(T_i-A)^2\,d\nu_R
 =\int(\xi_i-A)^2\,d\nu_R+m_R-\varepsilon_R.
\]
In particular
\[
 \inf_{A\in L^2(\mathcal O_R,\nu_R)}
       \int(T_i-A)^2\,d\nu_R
 \ge m_R-\varepsilon_R
 \ge m_R-\frac{\sqrt2 B\lambda_R}{p_{\rm D}W_R}.
 \tag{PN12}
\]
This allows arbitrary nonlinear pool functions, not only the restricted linear statistic. The exact identity also holds for \(\mathcal H_R\)-measurable \(A\); its infimum there is \(m_R-\varepsilon_R\), attained by \(\xi_i\). A fixed positive selected mass therefore prevents an L2 approximation of the literal full statistic even with that enlarged spin information. PN12 needs no upper bound on the finite strength \(\alpha_R\).

## 4. A positive L2 distance for the actual bounded tanh probe

Assume the same fixed constants
\[
 0<m_0\le m_R,\qquad j_R\le B,\qquad
 0<\alpha_R\le\alpha_0<\infty.
 \tag{PN13}
\]
Let
\[
 D_0=B(\sqrt6\,\alpha_0+1),\qquad
 K=\sqrt{8D_0/m_0},\qquad
 p_K=P\{Z\ge\sqrt2(K+1)\}>0.
 \tag{PN14}
\]
Then, whenever \(\varepsilon_R\le m_0/8\),
\[
 \boxed{\quad
 \inf_{A\in L^2(\mathcal O_R,\nu_R)}
       \int(F_R-A)^2\,d\nu_R
 \ge m_0p_K^3\tanh^4(1)>0.
 \quad}
 \tag{PN15}
\]
PN7 makes this condition valid at every sufficiently large real \(R\), uniformly over the stipulated class. No Binder-collapse premise is needed.

Here is the full proof, including constants. Independence and zero mean of the observed noises give, using PN8–9,
\[
 \int \xi_i^2\,d\nu_R
 =\frac{\alpha_R}{\lambda_RW_R}
        E_{\overline P_R}[j_RM_i^2]+\varepsilon_R
 \le B\sqrt6\,\alpha_0+B=D_0.
\]
The second inequality also uses \(\varepsilon_R\le m_R\le B\). The \(\mathcal H_R\)-measurable event
\(\mathcal G_R=\{r_R\le1/2,\ |\xi_1|\le K,\ |\xi_2|\le K\}\)
therefore has mass
\[
 \nu_R(\mathcal G_R)
 \ge m_R-2\varepsilon_R-2D_0/K^2
 \ge m_0/2.
\]
This is Markov for \(r_R\) and the two squared centers, followed by the union bound. It does not select a different family or change \(j_R\).

On this event set \(v=1-r_R\in[1/2,1]\) and \(f_i=\tanh(\xi_i+\sqrt v\,Z_i)\). If \(Z_i\ge\sqrt2(K+1)\), its argument is at least \(1\); if \(Z_i\le-\sqrt2(K+1)\), it is at most \(-1\). Put \(a=\tanh(1)>0\). Hence
\[
 E[f_i^2\mid\mathcal H_R]\ge2p_Ka^2,\qquad
 \operatorname{Var}(f_i\mid\mathcal H_R)\ge4p_K^2a^2.
\]
For the second inequality use an independent copy \(f_i'\) in
\(\operatorname{Var}(f_i)=\tfrac12E(f_i-f_i')^2\).
The two opposite tail-event orders have total probability \(2p_K^2\), and their squared difference is at least \(4a^2\). Conditional independence of \(f_1,f_2\) now yields
\[
 \begin{split}
 \operatorname{Var}(F_R\mid\mathcal H_R)
 &=\tfrac14\operatorname{Var}(f_1f_2\mid\mathcal H_R)\\
 &\ge\tfrac14\operatorname{Var}(f_1\mid\mathcal H_R)
                    E[f_2^2\mid\mathcal H_R]\\
 &\ge2p_K^3a^4\quad\hbox{on }\mathcal G_R.
 \end{split}
\]
Every \(\mathcal O_R\)-measurable \(A\) is \(\mathcal H_R\)-measurable. Conditional squared-error decomposition, then integration on \(\mathcal G_R\), proves PN15. In fact this proof gives the same lower bound for every \(\mathcal H_R\)-measurable \(A\). Normalized selected error, if desired, is at least \((m_0/B)p_K^3\tanh^4(1)\).

## 5. Why this does not obstruct every pool response

The physical target remains \(U_R=M_1M_2/V_R\). It is \(\mathcal H_R\)-measurable. Define
\[
 \begin{split}
 \gamma_v(x)&=E_Z\tanh(x+\sqrt v\,Z),\\
 F_R^{\mathcal H}
 &=E[F_R\mid\mathcal H_R]
 =\tfrac12[1+\gamma_{1-r_R}(\xi_1)
                     \gamma_{1-r_R}(\xi_2)],\\
 F_R^{\mathcal O}
 &=E[F_R^{\mathcal H}\mid\mathcal O_R]
   =E[F_R\mid\mathcal O_R],\qquad
 u_R^{\mathcal O}=E[U_R\mid\mathcal O_R].
 \end{split}
 \tag{PN16}
\]
\(F_R^{\mathcal O}\) is an abstract bounded pool-measurable function; no effective computation or approximation rate for it is claimed. The intermediate probe still contains the complete physical source sums and is generally not pool measurable.

The missing Gaussian noise has exactly zero weighted response:
\[
 \int U_R(F_R-F_R^{\mathcal H})\,d\nu_R=0.
\]
The relevant transfer difference is instead the exact conditional covariance
\[
 \begin{split}
 2\int U_RF_R\,d\nu_R-2\int U_RF_R^{\mathcal O}\,d\nu_R
 &=2\int
   (U_R-u_R^{\mathcal O})
   (F_R^{\mathcal H}-F_R^{\mathcal O})\,d\nu_R,\\
 \left|\text{this difference}\right|
 &\le2\sqrt{3\sqrt3 B}\,
       \left(\int
        (F_R^{\mathcal H}-F_R^{\mathcal O})^2\,d\nu_R
       \right)^{1/2}.
 \end{split}
 \tag{PN17}
\]
The identity follows by two conditional-expectation properties; the bound uses Cauchy and the old SSG24/SAC17 ceiling \(\int U_R^2d\nu_R\le3\sqrt3 B\). It removes no source bias or selected factor.

There is also the exact orthogonal decomposition
\[
 \int(F_R-F_R^{\mathcal O})^2d\nu_R
 =\int(F_R-F_R^{\mathcal H})^2d\nu_R
  +\int(F_R^{\mathcal H}-F_R^{\mathcal O})^2d\nu_R.
 \tag{PN18}
\]
PN15 is paid already by the first term. It gives no lower bound, upper bound tending to zero, or sign for the response-relevant second term in PN18 or the covariance in PN17.

On a family where SAC18 supplies \(2\int U_RF_Rd\nu_R\ge k_*\alpha_R\), a sufficient further estimate would be
\(\int(F_R^{\mathcal H}-F_R^{\mathcal O})^2d\nu_R=o(\alpha_R^2)\).
Then PN17 would transfer that response up to \(o(\alpha_R)\). This estimate is **not proved here**. It still asks the actual restricted observation to capture a full-source, spin-dependent function under the same completed selection. SAC's positive selected second moment does not supply it. Nor do PN12 or PN15 show that another actual pool probe cannot have positive response.

## 6. Source, duplicate and endpoint boundaries

The direct project inputs are the completely read canonical SAC main, review and two source records at e939f2339f308fb4fa47d9b16a4aa76b033fcab3; the completely read SSG and WPV main/review pairs at their fixed SAC input pin 7ff512d8cf5a69fa91b8282a1420848d311578e8; and the complete OPP main/review pair at e939f2339f308fb4fa47d9b16a4aa76b033fcab3 for the additional duplicate and observation audit. Their ten exact bodies total 2453 LF / 232695 bytes.

SSG already proves the legal monochromatic-block prediction with its exact accumulated dose, and the full Gaussian probe/moment inequalities. WPV already proves the original pool second moment and whole-pool quadratic upper bound. SAC already pays its bounded-selection second moment on the stipulated small-deficit family. OPP already controls the entire optimal pool predictor under simultaneous Binder and complete colored-FK variance collapse, and pays one same-observer no-hit restriction. None is recast as this note's new theorem. In those completely read bodies and reviews I found no displayed all-pool-function L2 lower bound for the literal SAC full probe of the form PN12/PN15. This bounded comparison is not a repository-wide or literature-wide novelty claim.

The underlying CFK/GM/SP/PPD ancestral bodies and reviews were not recursively re-audited. PN5 is adopted as the exact reviewed WPV26/OPP21 theorem; PN8's elementary spectral step is reproduced above. The direct primary check was limited to the model/free-state conventions and the applicable infrared statement (1.6) in [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2). Its original infrared proof, newer lower-bound results and full paper were not newly audited.

All constructions occur on the already justified original critical law at fixed real \(R\), with its full source, original marks, completion and appended noises. Only afterwards does \(R\) vary. Positive selected mass and the fixed bound are hypotheses of the same family, not newly generated outputs. There is no finite-free-box replacement, retuned noise profile, selected-mark fixed dose, new graph comparison or changed observer.

All new calculations are analytic. Python, only through uv run, was used for exact text/JSON/hash metadata; no mathematical program, symbolic checker, enumeration, scan or simulation was used. Only the new scratch investigation was written. No repository, Forum, other unit, old source, old review or frozen manuscript was edited; AGENTS2, Actions and root's unassigned candidates were not read.

This note closes a specific possible strong-norm approximation strategy for the literal full probe, while identifying the weaker actual conditional covariance that such a response transfer still needs. It proves no positive actual pool amplitude, Binder floor, field limit, OS40 approximation, or full conformal covariance. The original joint target remains **OPEN**.
