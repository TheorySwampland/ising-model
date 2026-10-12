# Smooth random probability densities with the exact marked pair intensities

**Ising 3.3.7 / batch 026 / 2026-10-12 UTC. Author candidate v1.** Mathematical contributors: **root / Lacia and peer032**. Author: **peer032**. A complete new noncontributor review is required after author freeze. The original problem remains **OPEN**.

## 1. The comparison model and its fixed normalization

We construct random probability measures whose first two intensities are exactly the marked Riesz intensities in [MSIL022 v2](marked-source-limit-intensity.md) and [MCI024](marked-continuum-intersection.md). Every realization in this construction has a smooth compactly supported density and support of Hausdorff dimension three. Its expected energy nevertheless has precisely the singular threshold already calculated from those intensities. Thus those moment data, even with their exact expected-energy identities, cannot by themselves imply a smaller support-dimension upper bound or almost-sure divergence of energy above that expectation threshold.

This is an explicitly designed continuum probability model. Its construction requires only the analytic data below. It is not identified with a subsequential Ising/FK source law. The original-model hypothesis H2 is needed when the existing marked intensities are related to the original critical spin state; it is not needed to construct the comparison model.

Fix
\[
 H=\{u\in\mathbb R^3:u_1>0\},\quad
 \theta(u_1,u_2,u_3)=(-u_1,u_2,u_3),\quad
 0\not\equiv f\in C_c^\infty(H),\quad f\ge0,
\]
\[
 K=\operatorname{supp}f,\quad d_0=\operatorname{dist}(K,\partial H)>0,
 \quad D_K=\operatorname{diam}K>0,\quad
 \tfrac12<\Delta<1,\quad p=2\Delta,\quad
 \alpha=\frac{3-2\Delta}{2}=\frac32-\Delta.
 \tag{MISR1}
\]
The source is extended by zero to a member of \(C_c^\infty(\mathbb R^3)\). Its compact support has finite positive three-dimensional volume \(|K|\). For \(\sigma\in\{-1,+1\}\), define, off the diagonal in \(H^2\),
\[
 R_\sigma(u,v)=|u-v|^{-p}+\sigma|u-\theta v|^{-p},\qquad
 z_\sigma=\frac12\iint_{H^2}f(u)f(v)R_\sigma(u,v)\,du\,dv,
\]
\[
 k_\sigma(u,v)=\frac{f(u)f(v)}{2z_\sigma}R_\sigma(u,v),\qquad
 m_\sigma(u)=\int_K k_\sigma(u,v)\,dv.
 \tag{MISR2}
\]
Use subscripts \(-,+\) for the two signs. Densities are extended by zero off \(K^2\) or \(K\); their diagonal values are immaterial and may be set to zero. Integrals of these deterministic density formulas below are nonnegative Lebesgue integrals of the off-diagonal functions. In particular a reflected difference is bounded pointwise before any possibly divergent integration. Energies of general measures in §5 retain their full diagonal convention.

For upper points,
\[
 |u-\theta v|^2-|u-v|^2=4u_1v_1>0,\qquad
 |u-\theta v|\ge2d_0\quad(u,v\in K).
 \tag{MISR3}
\]
Hence \(R_->0\) off the diagonal and \(R_+>0\). The direct singularity is integrable because \(p<3\). For example its integral over \(K^2\) is at most \(|K|4\pi D_K^{3-p}/(3-p)\). Since \(f\) is positive on a ball, this proves \(0<z_-<z_+<\infty\), \(\iint k_\sigma=1\), and \(\int m_\sigma=1\). Both marginals are bounded and positive wherever \(f>0\), using the same radial row bound and MISR3.

The original normalization being compared is [PK3–4](positive-kernel.md): for the original unit-nearest-neighbor, zero-field critical free state \(\mu\) on \(\mathbb Z^3\), H2 fixes a single \(c>0\) and assumes, along every positive real mesh \(a\downarrow0\),
\[
 \Phi_a(h)=ca^{3-\Delta}\sum_xh(ax)\sigma_x,\qquad
 \mu[\Phi_a(h)\Phi_a(j)]\longrightarrow
 Q(h,j)=\iint h(u)j(v)|u-v|^{-2\Delta}\,du\,dv
 \tag{MISR4}
\]
for all real compact smooth tests. Put \(q_x=(\sigma_x-\sigma_{\theta x})/2\), \(r_x=(\sigma_x+\sigma_{\theta x})/2\) and \(G(x,y)=\mu(\sigma_x\sigma_y)\). At the finite source below, \(z_{a,-}=\mu[(\sum_xw_{a,x}q_x)^2]\) and \(z_{a,+}=\mu[(\sum_xw_{a,x}r_x)^2]\). Under the actual folded FK law \(\mathbb B\), MIO5–10 select a complete active component \(C\) with probability \(\pi_a^\sigma(C)=W_C^2\mathbb B(E_C^\sigma)/z_{a,\sigma}\), where \(W_C=\sum_{x\in C}w_{a,x}\) and \(E_C^\sigma\) is its complete-component event. Conditional on \(C\), the mark measure is \(\nu_{a,C}^\sigma=\sum_{x\in C}w_{a,x}\delta_{ax}/W_C\); zero-weight components are not sampled or divided by their weight. This actual marking has pair mass
\[
 E_{\pi_a^\sigma}[\nu_a^\sigma(\{ax\})\nu_a^\sigma(\{ay\})]
 =\frac{w_{a,x}w_{a,y}}{z_{a,\sigma}}K_\sigma(x,y),\quad
 w_{a,x}=ca^{3-\Delta}f(ax),\quad
 K_\sigma(x,y)=\tfrac12[G(x,y)+\sigma G(x,\theta y)].
 \tag{MISR5}
\]
Repeated marks retain their activity probabilities. The t component can contain plane vertices, but its mark measure uses only this upper source. MSIL identifies the minus continuum density in MISR2 under H2 for its full \(1/2<\Delta<1\) range; MCI6–9 identify both densities in MCI's \(1/2<\Delta<3/4\) range. Reflection gives \(z_\sigma=\tfrac12[Q(f,f)+\sigma Q(f,\theta f)]\). There is no additional \(c^2\) in MISR2 because H2 already fixes the unit Riesz kernel. The analytic construction here treats both formulas throughout MISR1 without asserting a new actual FK limit law in the larger range.

A common positive source rescaling \(f\mapsto b f\) multiplies \(z_\sigma\) by \(b^2\). It leaves \(k_\sigma,m_\sigma\), and the random probability laws constructed below unchanged. At finite mesh the common source factor similarly cancels between MISR5's numerator and denominator. This amplitude invariance does not change the prescribed normalization of the original field problem.

## 2. Heat factorization on the half-space, including the constant

Write
\[
 p_t(x)=(4\pi t)^{-3/2}\exp[-|x|^2/(4t)],\qquad
 p_t^\sigma(u,\xi)=p_t(u-\xi)+\sigma p_t(u-\theta\xi),
 \quad t>0, u,\xi\in H,
\]
\[
 C_\alpha=\frac{4^\alpha\pi^{3/2}}{\Gamma(\Delta)},\qquad
 \Gamma(\Delta)=\int_0^\infty y^{\Delta-1}e^{-y}\,dy.
 \tag{MISR6}
\]
The minus kernel is strictly positive on \(H^2\), because the distance difference in MISR3 applies with \(v=\xi\). The plus kernel is strictly positive as well. These are the usual reflected Dirichlet and Neumann heat kernels; all properties used here are proved directly below. No boundary PDE uniqueness theorem is required.

First, for \(s,t>0\), completing the square gives
\[
 \frac{|u-\xi|^2}{s}+\frac{|v-\xi|^2}{t}
 =\frac{s+t}{st}\left|\xi-\frac{tu+sv}{s+t}\right|^2
       +\frac{|u-v|^2}{s+t}.
\]
The Gaussian integral in \(\xi\) is \((4\pi st/(s+t))^{3/2}\); multiplying the two heat prefactors yields
\[
 \int_{\mathbb R^3}p_s(u-\xi)p_t(v-\xi)\,d\xi
       =p_{s+t}(u-v).
 \tag{MISR7}
\]
Extend the reflected formula for \(p_t^\sigma(u,\xi)\) to all \(\xi\in\mathbb R^3\). It satisfies \(p_t^\sigma(u,\theta\xi)=\sigma p_t^\sigma(u,\xi)\). The product of two kernels with the same sign is therefore reflection invariant, and its half-space integral is half its whole-space integral. Expanding the four integrable Gaussian products, the two direct terms give \(2p_{s+t}(u-v)\) and the two cross terms give \(2\sigma p_{s+t}(u-\theta v)\). Thus
\[
 \int_H p_s^\sigma(u,\xi)p_t^\sigma(v,\xi)\,d\xi
 =p_{s+t}^\sigma(u,v),\qquad
 \int_H p_{t/2}^\sigma(u,\xi)p_{t/2}^\sigma(v,\xi)\,d\xi
 =p_t^\sigma(u,v).
 \tag{MISR8}
\]
All terms in the expansion are finite at fixed positive times. In the half-space the kernels being multiplied are nonnegative.

For a distance \(r>0\), the substitution \(y=r^2/(4t)\) and \(3/2-\alpha=\Delta\) give
\[
 \begin{aligned}
 \int_0^\infty t^{\alpha-1}p_t(r)\,dt
 &=(4\pi)^{-3/2}(r^2/4)^{\alpha-3/2}
             \Gamma(3/2-\alpha)\\
 &=\frac{\Gamma(\Delta)}{4^\alpha\pi^{3/2}}r^{-2\Delta}.
 \end{aligned}
 \tag{MISR9}
\]
Here \(p_t(r)\) denotes its radial value. Near zero the exponential supplies convergence, and near infinity \(\Delta>0\) supplies convergence. The Gamma integral is finite and positive. At \(r=0\) the time integral diverges at zero; this affects only the Lebesgue-null diagonal in the ensuing pair densities.

For \(u\ne v\) in \(H\), both distances are positive, so the two time integrals are separately finite and MISR9 gives the exact normalization
\[
 C_\alpha\int_0^\infty t^{\alpha-1}p_t^\sigma(u,v)\,dt
       =R_\sigma(u,v).
 \tag{MISR10}
\]
For the minus sign, the integrand itself is positive. Subsequent unbounded integrals will use that positive kernel, not a formal difference of divergent quantities.

## 3. A genuine latent probability law and smooth samples

The latent space is the Borel space \(\mathcal T=(0,\infty)\times H\), with coordinates \((t,\xi)\); the spatial latent variable is distinguished from the normalizer \(z_\sigma\). Set
\[
 W_\sigma(t,\xi)=\int_H f(u)p_{t/2}^\sigma(u,\xi)\,du,
 \qquad
 0<W_\sigma(t,\xi)\le 2p_{t/2}(0)\|f\|_1<\infty.
 \tag{MISR11}
\]
Strict positivity holds for every latent point because the kernel is strictly positive on the positive source ball. Compact support of \(f\) and local bounds on all heat derivatives show that \(W_\sigma\) is smooth in \((t,\xi)\): differentiation under its integral is justified on each compact parameter set. Define
\[
 \boxed{\quad
 \Lambda_\sigma(dt\,d\xi)=\frac{C_\alpha}{2z_\sigma}
                t^{\alpha-1}W_\sigma(t,\xi)^2\,dt\,d\xi.
 \quad}
 \tag{MISR12}
\]
This is a nonnegative Borel density. To prove that it is a probability, apply Tonelli to the nonnegative heat products, then MISR8 and MISR10:
\[
 \begin{aligned}
 \Lambda_\sigma(\mathcal T)
 &=\frac{C_\alpha}{2z_\sigma}\iint f(u)f(v)
     \int_0^\infty t^{\alpha-1}
       \int_H p_{t/2}^\sigma(u,\xi)p_{t/2}^\sigma(v,\xi)
                \,d\xi\,dt\,du\,dv\\
 &=\frac1{2z_\sigma}\iint f(u)f(v)R_\sigma(u,v)\,du\,dv=1.
 \end{aligned}
 \tag{MISR13}
\]
Finiteness of the last integral was proved in §1. This calculation pays the entire unbounded time and latent-space integration; it does not assume an unproved tail bound. Diagonal values do not affect it. The latent space contains only finite positive times and strictly upper latent points, and \(W_\sigma\) never vanishes there.

For every \((t,\xi)\in\mathcal T\), let
\[
 g_\sigma^{t,\xi}(u)=
   \frac{f(u)p_{t/2}^\sigma(u,\xi)}{W_\sigma(t,\xi)}\quad(u\in H),
 \qquad g_\sigma^{t,\xi}(u)=0\quad(u\notin H),\qquad
 \nu_\sigma^{t,\xi}(du)=g_\sigma^{t,\xi}(u)\,du.
 \tag{MISR14}
\]
It is a probability density by MISR11. Because \(f\) vanishes on a neighborhood of the plane, extending by zero preserves all derivatives. Thus \(g_\sigma^{t,\xi}\in C_c^\infty(\mathbb R^3)\). Its nonzero set and support are exactly
\[
 \{u:g_\sigma^{t,\xi}(u)>0\}=\{u:f(u)>0\},\qquad
 \operatorname{supp}\nu_\sigma^{t,\xi}=K.
 \tag{MISR15}
\]
Indeed the heat factor is positive at every upper point, and the closure of the positive set of a nonnegative continuous density is its measure support. Each sample has a finite bound
\[
 \|g_\sigma^{t,\xi}\|_\infty
       \le\frac{2p_{t/2}(0)\|f\|_\infty}{W_\sigma(t,\xi)}<\infty.
 \tag{MISR16}
\]
This bound is not asserted uniform in the latent variables or integrable against \(\Lambda_\sigma\).

Fix once and for all \(u_0\in H\) and \(R_0,b_0>0\) with \(\overline B(u_0,R_0)\subset H\) and \(f\ge b_0\) on that ball. For each latent point, the minimum of its positive continuous heat factor on the ball is positive. Division by its finite positive \(W_\sigma\) gives a sample-dependent lower bound \(g_\sigma^{t,\xi}\ge b_{t,\xi,\sigma}>0\) there. No common positive lower bound over latent points is needed.

The map \((t,\xi)\mapsto\nu_\sigma^{t,\xi}\in\mathcal P(K)\) is Borel, indeed weakly continuous. For any \(h\in C(K)\), its evaluation is the ratio of \(\int_K h f p_{t/2}^\sigma\) and the positive continuous \(W_\sigma\); locally uniform bounds on the compact source justify continuity. These continuous evaluations determine the weak topology. Joint smoothness also gives local continuity of the densities and all their derivatives on the fixed compact support. Sampling \(\Lambda_\sigma\) therefore defines an honest random probability measure \(\nu^\sigma\). All the stated sample properties hold at every point of its latent space.

## 4. Exact ordinary Borel intensities

For every nonnegative Borel function \(F\) on \(K^2\), Tonelli, cancellation of the two factors of \(W_\sigma^{-1}\), and MISR8–10 give
\[
 \begin{aligned}
 E_{\Lambda_\sigma}\iint F(u,v)\nu^\sigma(du)\nu^\sigma(dv)
 &=\frac{C_\alpha}{2z_\sigma}\iint F(u,v)f(u)f(v)
      \int_0^\infty t^{\alpha-1}\int_H
       p_{t/2}^\sigma(u,\xi)p_{t/2}^\sigma(v,\xi)
                 \,d\xi\,dt\,du\,dv\\
 &=\iint F(u,v)k_\sigma(u,v)\,du\,dv.
 \end{aligned}
 \tag{MISR17}
\]
These are extended nonnegative identities, valid even when the answer is infinity. In particular they identify the full ordinary second moment measure, not just continuous product tests. Taking a marginal, using that each \(\nu^\sigma\) has mass one, gives
\[
 \boxed{\quad E[\nu^\sigma\otimes\nu^\sigma](du,dv)
       =k_\sigma(u,v)du\,dv,\qquad
 E\nu^\sigma(du)=m_\sigma(u)du.\quad}
 \tag{MISR18}
\]
The first identity also follows pointwise off the diagonal by the same calculation. The first-intensity formula is finite everywhere on \(K\) with the version in MISR2, by its radial row bound. The measures are nonatomic because every sample has a density. Their expected diagonal pair mass is zero because the pair intensity is absolutely continuous in six dimensions. There is no factorial-moment removal of repeated marks. Infinite pointwise density moments on a Lebesgue-null diagonal do not change the Borel pair-measure equality.

MISR17–18 prove the claimed realization of the exact first two marked intensities, including their source normalization. They do not identify a full marked probability law from those intensities. No Ising limit, mesh sequence, Gaussian hypothesis or lattice envelope enters this construction.

## 5. Sample energy and the different threshold in expectation

For a positive finite measure \(\gamma\) on \(K\) and any \(s>0\), use the extended energy
\[
 I_s(\gamma)=\iint|u-v|^{-s}\gamma(du)\gamma(dv),
 \qquad |u-u|^{-s}=+\infty.
 \tag{MISR19}
\]
It is a measurable function of a random finite measure: \(\min\{N,|u-v|^{-s}\}\), with value \(N\) on the diagonal, is bounded continuous on \(K^2\); its pair integrals are measurable and increase to the energy as integer \(N\uparrow\infty\). We will only use nonnegative limits in unbounded-kernel calculations.

Here is a deterministic bound paying the sample assertion. If \(\gamma(du)=h(u)du\), \(h\ge0\), \(h\) bounded and supported on \(K\), and \(M=\int h<\infty\), then
\[
 I_s(\gamma)\le \|h\|_\infty M
       \frac{4\pi D_K^{3-s}}{3-s}<\infty\qquad(0<s<3).
 \tag{MISR20}
\]
For each \(u\in K\), the inner integration is bounded by the radial integral over \(B(u,D_K)\); integration of the remaining \(h(u)\) gives MISR20. Conversely, if \(h\ge b>0\) on \(B(u_0,R_0)\), put \(\epsilon_0=R_0/2\). For any \(0<\delta<\epsilon_0\), restrict to \(u\in B(u_0,R_0/2)\) and \(\delta<|u-v|<\epsilon_0\) to obtain
\[
 I_s(\gamma)\ge b^2|B(u_0,R_0/2)|\,4\pi
                  \int_\delta^{\epsilon_0}r^{2-s}\,dr.
 \tag{MISR21}
\]
At \(s=3\) this radial integral is \(\log(\epsilon_0/\delta)\); for \(s>3\) it equals \((\delta^{3-s}-\epsilon_0^{3-s})/(s-3)\). It diverges as \(\delta\downarrow0\). The divergence is paid away from the diagonal, and is compatible with nonatomicity.

Apply these facts to every density in MISR14. They prove simultaneously, for every latent sample,
\[
 \boxed{\quad I_s(\nu^\sigma)<\infty\ (0<s<3),\qquad
 I_s(\nu^\sigma)=\infty\ (s\ge3),\qquad
 \dim_{\rm H}\operatorname{supp}\nu^\sigma=3.\quad}
 \tag{MISR22}
\]
For the dimension statement, the support equals \(K\) and contains the fixed positive source ball. A cover of this ball by sets of diameters \(d_j\) has \(\sum_jd_j^3\) bounded below by a positive constant, by three-dimensional volume and containment of each covering set in a ball of its diameter. Thus the ball has Hausdorff dimension at least three. Bounded subsets of \(\mathbb R^3\) have dimension at most three by finite grid covers of arbitrarily small size. This proves the asserted equality directly. The deterministic arguments hold for all real energy orders at each sample, so no uncountable probabilistic intersection is required.

For comparison, the extended expectation from MISR17 is
\[
 EI_s(\nu^\sigma)=\frac1{2z_\sigma}\iint f(u)f(v)|u-v|^{-s}
                    R_\sigma(u,v)\,du\,dv,
 \qquad d_*=3-2\Delta\in(1,2).
 \tag{MISR23}
\]
Equivalently first integrate each bounded continuous truncation in MISR19 and then increase \(N\). No sample or expectation finiteness is assumed in this identity.

For \(0<s<d_*\), use \(R_-\le |u-v|^{-p}\) and \(R_+\le2|u-v|^{-p}\). The complete finite bounds are
\[
 EI_s(\nu^-)\le\frac{\|f\|_\infty^2|K|}{2z_-}
       \frac{4\pi D_K^{d_*-s}}{d_*-s},\qquad
 EI_s(\nu^+)\le\frac{\|f\|_\infty^2|K|}{z_+}
       \frac{4\pi D_K^{d_*-s}}{d_*-s}.
 \tag{MISR24}
\]
Every probability on \(K\) has \(I_s\ge D_K^{-s}>0\), in the extended sense, so these expected energies are strictly positive.

For the divergent side, choose
\(0<\epsilon\le\min\{R_0/2,2d_0\,2^{-1/p}\}\).
For \(u\in B(u_0,R_0/2)\) and \(0<|u-v|<\epsilon\), both source values are at least \(b_0\) and
\(R_-(u,v)\ge\tfrac12|u-v|^{-p}\); the same lower bound holds for \(R_+\). Thus, for either sign and every \(0<\delta<\epsilon\),
\[
 EI_s(\nu^\sigma)\ge\frac{b_0^2}{4z_\sigma}
       |B(u_0,R_0/2)|\,4\pi\int_\delta^\epsilon r^{2-s-p}\,dr.
 \tag{MISR25}
\]
At \(s=d_*\) the integral is \(\log(\epsilon/\delta)\); above it the integral is \((\delta^{d_*-s}-\epsilon^{d_*-s})/(s-d_*)\). Increasing the domain towards the diagonal proves
\[
 \boxed{\quad 0<EI_s(\nu^\sigma)<\infty\ (0<s<3-2\Delta),\qquad
 EI_s(\nu^\sigma)=\infty\ (s\ge3-2\Delta).\quad}
 \tag{MISR26}
\]
In particular for every \(s\in[3-2\Delta,3)\), the energy is finite at every latent sample and has infinite expectation. The fixed choice \(s=2\) is already an example throughout \(1/2<\Delta<1\). The sample-dependent bounds in MISR16 and MISR20 do not yield an integrable common bound. This realizes exactly the distinction between expectation and sample behavior in MSIL's energy conclusion.

## 6. Independent sampling and identification of the MCI intersection

In this section and the next, impose the additional restriction
\[
 \tfrac12<\Delta<\tfrac34,\qquad 4\Delta<3,
 \qquad (\mathcal T\times\mathcal T,\Lambda_-\otimes\Lambda_+).
 \tag{MISR27}
\]
The two latent points, and hence \(\nu^-\) and \(\nu^+\), are independent by this explicit product choice. Write their sample densities as \(g_-\) and \(g_+\). Define directly
\[
 h(u)=g_-(u)g_+(u),\qquad \tau_0(du)=h(u)du,
 \qquad L=\int h(u)du.
 \tag{MISR28}
\]
For every pair of latent points, \(h\in C_c^\infty\), \(0<L<\infty\), its positive set is \(\{f>0\}\), and its measure support is \(K\). Finiteness uses bounded densities on a compact support; positivity uses their common positive source ball. The map from the pair of latent points to \(h\) is locally continuous on \(K\), so \(\tau_0\) is a Borel random finite measure and \(L\) is a positive finite measurable random variable.

MISR2–3 give
\[
 0\le k_-(u,v)\le\frac{\|f\|_\infty^2}{2z_-}|u-v|^{-2\Delta},
 \qquad
 0\le k_+(u,v)\le\frac{\|f\|_\infty^2}{z_+}|u-v|^{-2\Delta},
 \qquad k_-,k_+\in L^2(\mathbb R^6).
 \tag{MISR29}
\]
Indeed either squared bound integrates over \(K^2\) by \(|K|4\pi D_K^{3-4\Delta}/(3-4\Delta)\). Together with independence and MISR18, this verifies all hypotheses of the **general compact-support lemma MCI11–23**, whose full construction is in MCI §§3–4. We invoke that analytic lemma, not MCI24's selection of actual Ising subsequential laws.

Fix an admissible mollifier: \(\phi\in C_c^\infty(\mathbb R^3)\) is nonnegative, even and has integral one, with \(\phi_\epsilon(u)=\epsilon^{-3}\phi(u/\epsilon)\). The MCI lemma forms
\(\tau_\epsilon^\phi(du)=(\phi_\epsilon*\nu^+)(u)\nu^-(du)\)
and obtains a positive finite random measure \(\tau\), with convergence of every fixed continuous test in \(L^2\) and weak convergence in probability as \(\epsilon\downarrow0\). In the present model there is also a direct samplewise identification. Since \(g_+\) is smooth with compact support on all of \(\mathbb R^3\),
\[
 \begin{aligned}
 \int_{\mathbb R^3}
  |g_-(u)(\phi_\epsilon*g_+)(u)-g_-(u)g_+(u)|\,du
 &\le\|\phi_\epsilon*g_+-g_+\|_\infty\\
 &\le\epsilon\|\nabla g_+\|_\infty
                  \int_{\mathbb R^3}|y|\phi(y)\,dy
       \longrightarrow0.
 \end{aligned}
 \tag{MISR30}
\]
This holds at every latent pair along the full positive smoothing parameter. It gives convergence of the densities in \(L^1\), hence weak convergence of their measures, to \(\tau_0\). Uniqueness of a limit in probability identifies the MCI random measure with \(\tau_0\) almost surely. More explicitly, identify the two limits on a countable dense set of continuous tests including the mass, then use finiteness and density to identify the measures on one common event. We take \(\tau=\tau_0\) as its everywhere-defined version. For each other fixed admissible mollifier the same deterministic estimate holds. No uniform bound on the random gradient or uncountable-common-event claim for MCI's general input laws is needed. Input exchange gives the same product density.

Independence and the full Borel identities MISR17–18, with Tonelli, now give
\[
 E\tau(du)=m_-(u)m_+(u)du,\qquad
 E[\tau\otimes\tau](du,dv)=b(u,v)du\,dv,
\]
\[
 b(u,v)=k_-(u,v)k_+(u,v)
 =\frac{f(u)^2f(v)^2}{4z_-z_+}
       [|u-v|^{-4\Delta}-|u-\theta v|^{-4\Delta}].
 \tag{MISR31}
\]
For instance expand any nonnegative Borel pair test against \(g_-(u)g_-(v)g_+(u)g_+(v)\), then average the two independent latent draws separately. This proves the equality of ordinary Borel moment measures directly. The density \(b\) is integrable by MISR29 and Cauchy–Schwarz, or by its displayed nonnegative Riesz difference. Consequently
\[
 0<EL=\int_Km_-m_+<\infty,\qquad
 0<EL^2=\iint_{K^2}b(u,v)du\,dv<\infty.
 \tag{MISR32}
\]
The first finiteness uses bounded marginals; their positivity on the source ball makes it positive. The second identity is also the MCI mass-square identity for these inputs. Here \(L>0\) holds for every latent pair because their densities are positive on the same ball. That stronger sample assertion is specific to this constructed pair law.

## 7. The intersection's sample energies and exact mean threshold

The deterministic bounds MISR20–21 applied to \(h=g_-g_+\) give, at every latent pair,
\[
 I_s(\tau)\le\|g_-g_+\|_\infty L
              \frac{4\pi D_K^{3-s}}{3-s}<\infty\quad(0<s<3),
 \qquad I_s(\tau)=\infty\quad(s\ge3),
\]
\[
 \operatorname{supp}\tau=K,\quad \dim_{\rm H}\operatorname{supp}\tau=3,
 \qquad \widehat\tau=\tau/L\in\mathcal P(K),\quad
 I_s(\widehat\tau)=I_s(\tau)/L^2.
 \tag{MISR33}
\]
Both normalization and energy statements are pointwise; \(L\) is finite positive everywhere. The normalized density is also smooth, with the same support and the same sample energy threshold three. Its map into \(\mathcal P(K)\) is Borel because its continuous evaluations are divided by a positive measurable mass. No expected inverse power of \(L\) is used or asserted. The first two intensities of \(\widehat\tau\) are not obtained by dividing MISR31 by an expected mass or mass square.

By MISR31 and monotone truncation as in MISR19, the exact extended expectation for the unnormalized intersection is
\[
 EI_s(\tau)=\frac1{4z_-z_+}\iint_{K^2}f(u)^2f(v)^2|u-v|^{-s}
       [|u-v|^{-4\Delta}-|u-\theta v|^{-4\Delta}]\,du\,dv,
 \qquad e_*=3-4\Delta\in(0,1).
 \tag{MISR34}
\]
For \(0<s<e_*\), discarding the reflected subtraction and integrating the radial bound gives
\[
 EI_s(\tau)\le\frac{\|f\|_\infty^4|K|}{4z_-z_+}
       \frac{4\pi D_K^{e_*-s}}{e_*-s}<\infty.
 \tag{MISR35}
\]
It is positive because \(I_s(\tau)\ge D_K^{-s}L^2\) in the extended sense and \(EL^2>0\).

For the endpoint and above, choose
\(0<\epsilon\le\min\{R_0/2,2d_0\,2^{-1/(4\Delta)}\}\).
For \(u\in B(u_0,R_0/2)\) and \(0<|u-v|<\epsilon\), the sources are at least \(b_0\) and the positive difference in MISR34 is at least \(\tfrac12|u-v|^{-4\Delta}\). Therefore, for every \(0<\delta<\epsilon\),
\[
 EI_s(\tau)\ge\frac{b_0^4}{8z_-z_+}|B(u_0,R_0/2)|\,4\pi
                \int_\delta^\epsilon r^{2-s-4\Delta}\,dr.
 \tag{MISR36}
\]
At \(s=e_*\) the last integral is \(\log(\epsilon/\delta)\); above it the integral is \((\delta^{e_*-s}-\epsilon^{e_*-s})/(s-e_*)\). The lower bound is taken on a positive integrand before integration. Thus
\[
 \boxed{\quad 0<EI_s(\tau)<\infty\ (0<s<3-4\Delta),\qquad
 EI_s(\tau)=\infty\ (s\ge3-4\Delta).\quad}
 \tag{MISR37}
\]
For every \(s\in[3-4\Delta,3)\), \(I_s(\tau)\) is finite at every latent pair but has infinite expectation. The fixed choice \(s=1\) suffices throughout the strict range in MISR27. These are the precise MCI expected-energy values, now realized by an intersection whose support has dimension three at every sample. No expectation-threshold claim for the randomly normalized \(\widehat\tau\) follows from this calculation.

## 8. Exact quadratic consistency under a change of source

This section retains the whole single-source range \(1/2<\Delta<1\) for the analytic heat family. Fix a smooth function \(h:\mathbb R^3\to[0,\infty)\) with \(f_h:=fh\not\equiv0\). Its restriction to the compact \(K\) is bounded. This \(h\) is a new source multiplier; it is distinct from the product density denoted \(h\) in §§6–7. All source-indexed quantities below keep the same sign and the same \(\Delta\). View laws for \(f_h\), whose support can be smaller, also as laws on \(\mathcal P(K)\).

For a probability \(\nu\) with \(\nu(h)>0\), define \(T_h\nu=h\nu/\nu(h)\). The heat family satisfies at every latent point
\[
 W_{\sigma,f_h}(t,\xi)
 =W_{\sigma,f}(t,\xi)\nu_{\sigma,f}^{t,\xi}(h)>0,
 \qquad
 \nu_{\sigma,f_h}^{t,\xi}=T_h\nu_{\sigma,f}^{t,\xi}.
 \tag{MISR38}
\]
The first equality is the defining integral after inserting MISR14. It is positive because \(f_h\) is positive on a ball and the heat kernel is positive. Dividing that same equality into the two density formulas proves the second. Both source normalizers are positive finite by §1. Their latent densities in MISR12 consequently obey the exact Radon–Nikodym identity
\[
 \frac{d\Lambda_{\sigma,f_h}}{d\Lambda_{\sigma,f}}(t,\xi)
 =\frac{z_{\sigma,f}}{z_{\sigma,f_h}}
       \bigl[\nu_{\sigma,f}^{t,\xi}(h)\bigr]^2.
 \tag{MISR39}
\]
There is no missing time or spatial factor; they cancel at the same latent point. Write \(\mathscr P_{\sigma,f}\) for the heat law of \(\nu^\sigma\) with source \(f\). Changing measure by MISR39 and then using MISR38 gives, for every bounded Borel function \(F\) on \(\mathcal P(K)\),
\[
 \boxed{\quad
 \mathscr P_{\sigma,f_h}(F)=\frac{z_{\sigma,f}}{z_{\sigma,f_h}}
 E_{\mathscr P_{\sigma,f}}[\nu(h)^2F(T_h\nu)],\qquad
 E_{\mathscr P_{\sigma,f}}\nu(h)^2
       =\frac{z_{\sigma,f_h}}{z_{\sigma,f}}.
 \quad}
 \tag{MISR40}
\]
The second identity is the first with \(F=1\), or follows from MISR18 and the definition of \(z_{\sigma,f_h}\). Thus the source-changed law is a squared-mass tilt followed by a transform. It is not asserted to be the unweighted pushforward under \(T_h\). No uniform positive lower bound on the Radon–Nikodym density is asserted.

For clarity, the corresponding relation for the actual finite-mesh marking can also be proved in full from the already read MIO law. Let \(\mathscr P_{a,\sigma,f}\) be its source-measure law on \(\mathcal P(K)\), at a mesh sufficiently small that both \(f\) and \(f_h\) give nonempty sources and positive denominators. These properties follow from their fixed positive balls and MIO's fixed-source positivity. The component events \(E_C^\sigma\) use the same actual \(\mathbb B\) for both sources. For \(W_{a,f,C}>0\), their weights satisfy
\(W_{a,f_h,C}=W_{a,f,C}\nu_{a,C}^{\sigma,f}(h)\).
If \(W_{a,f,C}=0\), then \(W_{a,f_h,C}=0\); if only the second is zero its source-changed weight is zero. On components with positive second weight the mark measure is \(T_h\nu_{a,C}^{\sigma,f}\). Substitute these facts into
\(W_{a,f_h,C}^2\mathbb B(E_C^\sigma)/z_{a,\sigma,f_h}\)
and sum over complete finite components. This proves
\[
 \mathscr P_{a,\sigma,f_h}(F)=\frac{z_{a,\sigma,f}}{z_{a,\sigma,f_h}}
 E_{\mathscr P_{a,\sigma,f}}[\nu(h)^2F(T_h\nu)],\qquad
 E_{\mathscr P_{a,\sigma,f}}\nu(h)^2
       =\frac{z_{a,\sigma,f_h}}{z_{a,\sigma,f}}.
 \tag{MISR41}
\]
At \(\nu(h)=0\) the weighted integrand is defined to be zero; no value of \(T_h\nu\) is required there. This convention is essential for general actual marked measures, even though the heat samples have \(\nu(h)>0\) everywhere. For bounded Borel \(F\), absolute convergence of the component sum follows from the source-changed probability mass and \(\|F\|_\infty\). The second equality follows by taking \(F=1\). This uses the same complete marking and its original source normalization, with no change to the physical prior.

The passage of this identity along a fixed base-law subsequence is also elementary. The map \(\nu\mapsto T_h\nu\) is weakly continuous on the open set \(\{\nu:\nu(h)>0\}\): continuous test evaluations are the ratios \(\nu(hj)/\nu(h)\). For bounded continuous \(F\), the weighted function \(\Psi_{h,F}(\nu)=\nu(h)^2F(T_h\nu)\), set to zero on the complement, is bounded continuous on all \(\mathcal P(K)\). At a zero-mass point this follows from
\(|\Psi_{h,F}(\nu)|\le\|F\|_\infty\nu(h)^2\to0\).
It is Borel for bounded Borel \(F\) by the same definition on the open positive-mass set.

To compare both original sectors at their quoted common scope, assume H2 and \(1/2<\Delta<3/4\). Suppose \(\mathscr P_{a_n,\sigma,f}\Rightarrow\mathscr P^\sigma\) along one chosen base-source sequence. H2 and reflection in MISR4 give the positive limits \(z_{a_n,\sigma,f}\to z_{\sigma,f}\) and \(z_{a_n,\sigma,f_h}\to z_{\sigma,f_h}\). The second identity in MISR41 and continuity of \(\nu(h)^2\) give its same expectation under \(\mathscr P^\sigma\). Hence
\[
 \mathscr Q_h^\sigma(F):=\frac{z_{\sigma,f}}{z_{\sigma,f_h}}
 E_{\mathscr P^\sigma}[\nu(h)^2F(T_h\nu)]
 \quad\text{defines a probability law},\qquad
 \mathscr P_{a_n,\sigma,f_h}\Rightarrow\mathscr Q_h^\sigma.
 \tag{MISR42}
\]
The first assertion is the pushforward of the normalized nonnegative tilted base measure, with its zero-weight set omitted. For every continuous \(F\), weak convergence of the base law and continuity of \(\Psi_{h,F}\) let MISR41 pass to exactly MISR42, proving the second assertion. Thus this fixed new source uses the same chosen base sequence and needs no further extraction. It is a conditional statement about a given base-law limit, not uniqueness or an identification of that base law with the heat model.

If the base law has pair intensity \(k_{\sigma,f}\), its tilted image has the correct full Borel pair intensity
\[
 E_{\mathscr Q_h^\sigma}[\eta\otimes\eta](du,dv)
 =\frac{z_{\sigma,f}}{z_{\sigma,f_h}}h(u)h(v)k_{\sigma,f}(u,v)du\,dv
 =k_{\sigma,f_h}(u,v)du\,dv.
 \tag{MISR43}
\]
Indeed the two denominators from \(T_h\nu\) cancel the squared tilt before integrating any nonnegative Borel pair test. On \(\nu(h)=0\), the positive measure \(h\nu\) itself is zero, so this cancellation loses no mass. Tonelli and the original pair identity then give MISR43; taking a marginal gives the new first intensity. For the heat family, MISR40 identifies this whole tilted law exactly with \(\mathscr P_{\sigma,f_h}\), throughout its larger analytic parameter range. The smooth comparison therefore also respects this exact quadratic source-consistency relation. These law identities do not identify a joint realization for all original sources or a unique full original marked law.

## 9. What this realization does and does not determine

The completed comparison is:

| Random measure in this model | Parameter range | Expected energy is finite exactly for | Sample energy is finite exactly for | Sample support dimension |
| --- | --- | --- | --- | --- |
| \(\nu^-\) or \(\nu^+\), probability | \(1/2<\Delta<1\) | \(0<s<3-2\Delta\) | \(0<s<3\) | \(3\) |
| \(\tau=g_-g_+\,du\), positive finite measure | \(1/2<\Delta<3/4\) | \(0<s<3-4\Delta\) | \(0<s<3\) | \(3\) |

The endpoints in the expectation column have logarithmic divergence; above them the radial lower bounds diverge by a power. The sample assertions are valid everywhere on the stated latent spaces. The intersection normalization \(\widehat\tau\) preserves the last two sample columns, while its expected-energy profile is not identified here.

MISR18 matches the entire first and second Borel intensities, not merely their singular exponents. MISR31 matches the entire first and second intensities of the independent MCI intersection. Accordingly, an implication based only on these data that forced sample energy divergence already at \(3-2\Delta\), or \(3-4\Delta\) for the intersection, would be false. Likewise, these data alone cannot force the corresponding numbers as support-dimension upper bounds. The finite-energy lower bounds in MSIL and MCI remain fully consistent with this construction; a lower bound can be strict.

The complete family also obeys the quadratic source-change relation in §8 for every allowed \(f_h=fh\). Its direct proof includes the actual finite-source formula and its conditional same-sequence limit. Thus adding this specific law-level source consistency to the first two intensity data still does not imply the excluded upper-dimension or sample-divergence conclusions. No claim is made for additional original joint or higher-moment constraints.

This conclusion concerns the sufficiency of the stated moment information. The comparison law has not been shown to satisfy the additional joint, geometric, spatial Markov or higher-moment constraints of actual Ising/FK source measures. It is not a constructed actual cluster subsequence, an identification of any such subsequence, a proof of uniqueness of its full law, or an assertion of smoothness of actual limiting cluster measures. It supplies no independently sampled interpretation of the original simultaneous q/t law: independence was imposed in MISR27 on two new latent draws.

The latent construction in §§2–7 has no mesh limit. The time variable \(t\) is a sampled positive latent parameter, not a lattice mesh or original-model scale cutoff. Its full integral is paid in MISR13 and MISR17. The smoothing limit used to recognize MCI's measure occurs after the two continuum draws have been fixed. It is not exchanged with a lattice limit. MISR42 separately passes the exact original finite-source identity along a given base-law sequence with fixed \(f,h\); no heat sampling or smoothing parameter enters that conditional passage. The larger single-source range in MISR1 is not used to invoke the MCI \(L^2\) lemma beyond its strict integrability condition \(4\Delta<3\).

No Gaussian hypothesis is used or excluded. A hypothetical Gaussian original spin-field limit would not identify hidden cluster laws with either this comparison model or an independent product. Neither the positive intersection mass nor the energy identities control FCS's original source-weighted deletion loss minus reflection-edge compensation. No positive normalized physical response floor is paid. The original non-Gaussian full conformal scaling-limit problem, including the fixed pure-power normalization along all real meshes, all specified Schwartz mixed moments, OS/clustering and complete finite-image conformal covariance, remains **OPEN**. Even its H2 input remains conditional in the original model.

## 10. Exact sources, actual reading and contribution boundary

The mathematical analytic input is the explicit Riesz pair density and, for its recognition as an MCI intersection, the complete general compact-support construction in MCI §§3–4. The actual finite-source comparison in §8 adopts the complete MIO5–10 law and its fixed-source passage; the conditional limit uses the already read H2 normalizer calculation. The half-space semigroup, Gamma normalization, latent-law normalization, Borel intensity calculation, deterministic smooth-density energy argument and source-change algebra are proved in this manuscript. No external PDE, spectral or fractional-Laplacian theorem is imported. No first-discovery priority is claimed for the classical heat-kernel representation or energy integral method.

For this author formation, peer032 actually re-read the original texts in the ranges below and recomputed all listed byte identities. Each listed interval was fully displayed without clipping. A separate clock after these fresh source readings returned **2026-10-12 18:09:45 UTC**. This is a reading checkpoint, not an exact timestamp for the mathematical derivation or a review acceptance.

| Source and use | Frozen identity and actual source reading |
| --- | --- |
| [MCI024 main](marked-continuum-intersection.md): MCI6–10 intensities, complete MCI11–23 analytic construction, MCI25–35 moment/energy scope | **36,090 B / 385 LF**; blob **01da6d801aff9e57a05fe68ffae6207a795c1937**; SHA-256 **1f634c558cac53ab8b979f25f72a630ee96dadf3db7933c1fd60c43f105fad2c**. Fresh full read **1–150, 151–305, 306–385**. The original proof was read, not replaced by its review or an abstract. |
| [MCI024 accepted handoff](../msg/marked-continuum-intersection.md): author acceptance scope only | **23,458 B / 127 LF**; blob **3976b8796aada15213b57aee142ca3f34eb5e82c**; SHA-256 **6f0e71e629e950f3f52c0a37f50160f01530dfab808a0d0b9e7d82371d57b5b9**. Fresh actual acceptance read **116–127**; the pre-handoff had been completely read at **1–60, 61–115** for the distinct MCI review. The preserved 115-LF prefix is blob **dfd3581233f4fbd497d40df253373cc65c2a7c76**. |
| [MCI024 complete review](review-marked-continuum-intersection.md): old role disclosure, not a new premise or vote | **36,446 B / 270 LF**; blob **92558c60b3d4b196dc6fc6ee5bb286b00abef4f1**; SHA-256 **0edefdb8d42eee04b4ebc85fe8825df4db24fabe9c670bfdae7de0d3a4156dde**. Peer032 authored that separate noncontributor review and actually read its saved full text at **1–90, 91–180, 181–270** before its prior freeze. Only its identity was freshly rechecked for this source ledger. |
| [MSIL022 v2 main](marked-source-limit-intensity.md): exact minus intensity, full Borel interpretation and expected-energy boundary | **30,560 B / 454 LF**; blob **6b59d7bc65b2c553458e852c708a47cd6912fc72**; SHA-256 **166dd652c6715eb00d6dde460271be5220b5532e93b132692e9f24ad4020cce4**. Fresh **109–233, 234–390**; earlier whole-object review reads were **1–115, 116–230, 231–345, 346–454**. The current fresh read includes the complete mean-energy proof through line 380; it does not claim a new full MSIL review. |
| [MIO022 main](marked-independent-overlap.md): actual q/t marking, repeated activity and original fixed-source passage | **29,990 B / 379 LF**; blob **42c26b53e10d47258a852008b3836532f2900898**; SHA-256 **6c63ba311b4996a3270718cf24fb37a607b947ea7994e62ec0f95e8f7733b178**. Fresh **1–127**, including MIO1–10 and the complete unnumbered fixed-source passage. Peer032 previously coauthored it with root and read its full saved main at **1–190, 191–379**. Its H2-plus-envelope lattice overlap bound is not an analytic premise here. |
| [PK013](positive-kernel.md): original state and fixed H2 normalization only | **35,888 B / 605 LF**; blob **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**; SHA-256 **19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548**. Fresh **32–53**, including PK3–4; retained earlier read **1–111**. Its Gaussian conditional-kernel theorem is not used. |

FSC/FCS supply the older actual-law foundations credited directly in MIO and MCI. They are not new analytic premises of this explicit latent construction, and no new whole-source re-review of them is claimed here. MSC's capacity theorem or covering argument is not needed: MISR22 proves the support dimension of the constructed densities directly. The separate batch025 formation is not opened or adopted for this task.

Root proposed the smooth-realization question, the reflected heat-kernel mixture, its exact candidate normalizing constant, the independent product comparison, and the requested physical-scope distinctions. Before author freeze, root also proposed the quadratic source-consistency extension, including the weighted continuity at zero mass. Peer032 independently checked the Gaussian square completion, half-space factor, Gamma substitution, positive finite mixture mass and every amplitude constant; supplied the complete measurable sampling, Borel intensity and infinite-integral arguments; established the samplewise energy and support facts; identified the MCI version by deterministic density convergence; proved the complete heat and actual finite-source reweighting identities and the conditional base-subsequence passage in §8; and wrote the manuscript and handoff. Both are contributors to this new object. Peer032's prior MCI/MSIL/MSC/FQE/CDG reviewer roles and DBM/CWR/MIO author roles concern different objects. They supply no independent review vote for MISR026.

Before writing, both authorized new target paths were actually checked absent. Only **work/marked-intensity-smooth-realization.md** and **msg/marked-intensity-smooth-realization.md** are authored for this task. All prior manuscripts, reviews and accepted handoffs, including MCI024, remain frozen. Root AGENTS.md was actually read and respected; AGENTS2.md was not read. Python is used only via **uv run** for document metadata and actual read-back. No mathematical program, CAS, numerical experiment, simulation, enumeration, formal checker or test is run. No publication, commit, push, ref change or Forum action is performed by this author. The new complete noncontributor review and a subsequent genuine author acceptance remain future actions, not pre-recorded events.
