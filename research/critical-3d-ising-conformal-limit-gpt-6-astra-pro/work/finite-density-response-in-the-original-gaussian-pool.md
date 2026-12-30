# Finite-density response in the original Gaussian pool

Ising 3.3.1. LGR-v1 author candidate, 2026-10-12 UTC. Sole new-proof author: /root. A complete independent noncontributor review has not yet been received. All source authorship and earlier review roles remain with their original objects. Original O1–O5 remain OPEN.

PGR already gives a decaying positive response for bounded pre-color densities in the original completed-record Gaussian pool. PRT/RGT already give a finite-Lq conditional energy interface when an actual response lower bound and its gate costs are separately supplied. LQE already gives the upper bound for the entire nonlinear predictor at finite Lq cost. The bounded addition here is a direct extension of PGR's observed-root-block argument to possibly unbounded finite-Lq densities, followed by a comparison with LQE in the same experiment. The mass, density norm, pool moment and variance scale all remain in the formulas. No scale-independent positive response is proved.

## 1. One original probability, record and energy

At each real \(R\ge1\), use the prescribed critical free zero-field nearest-neighbor state \(\mu\) on \(\mathbb Z^3\). With its original covariance \(G\), put
\[
 w_z=e^{-|z|_2^2/(2R^2)},\quad
 W=\sum_z w_z,\quad W_2=\sum_z w_z^2,\quad
 V=\sum_{a,b}w_aw_bG_{ab},\quad
 \lambda=\sum_z w_zG_{0z},\quad
 \Lambda^{\rm pair}=V/W_2 .
 \tag{LGR1}
\]

The last quantity is PGR's \(\Lambda\). It is not an attachment cap. Under \(P=P_R\), retain exactly
\[
 (a,b)\sim\pi_R,\quad (x,y)\sim\pi_R\ \hbox{independently},\qquad
 \pi_R(a,b)=w_aw_bG_{ab}/V,\qquad
 (n_1,n_2)\mid(a,b)\sim P^{a\triangle b,\varnothing}.
 \tag{LGR2}
\]

Keep every physical coincidence, both actual integer currents and the original nominal synchronous policy, proper stop and ordinary completion. Let \(\beta\) be its ordinary completed integer record, \(F_\beta\) its queried edge set, \(E=E_\beta\) its actual pool, \(N=n_1+n_2\), and \(K_a\) the complete positive-support component containing \(a\). Its full raw colors, original equal-color augmentation and fair physical signs are appended through the unchanged kernel \(K_{\mathbb Z^3}(N)\). The conditional future is restored before applying that kernel.

Let \(\mathscr D\) be the original pre-color field of physical marks, full integer currents and the record. Take any nonnegative \(\mathscr D\)-measurable \(j\), with \(m=E_Pj<\infty\). Neither record measurability of \(j\) nor independence of \(j\) and the source marks is assumed. Append the original independent standard Gaussian noises, and write
\[
 X=W_E/\lambda,\quad
 U=M_w^1M_w^2/V,\quad
 Y_z^i=\sqrt{\alpha w_z/\lambda}\,\sigma_z^i+Z_z^i,\quad
 \mathcal O=\sigma(\beta,Y_E^1,Y_E^2),\quad
 F=j\overline P,\qquad
 \mathcal E_j(\alpha)=\int(E_{F/m}[U\mid\mathcal O])^2\,dF .
 \tag{LGR3}
\]

Here \(\overline P\) includes the physical and noise probability kernels. The energy is defined as zero when \(m=0\), without forming \(F/m\). At each fixed \(R\), \(|U|\le W^2/V\) and \(W_E\le W\); hence \(j\in L^1(P)\) suffices for all fixed-source energy integrals. Formula LGR3 is precisely LQE1 and PGR8,20. No current, color, augmentation graph or outside output is added to \(\mathcal O\).

## 2. The adopted original pair and observed-path contracts

The following are the already proved PGR5,9–12 contracts, with their GHSC/CPG/SP ancestry retained:
\[
 \partial(n_1 1_{F_\beta})=a\triangle b,\qquad
 \partial(n_2 1_{F_\beta})=\varnothing,\qquad
 1\le\lambda\le\Lambda^{\rm pair}<3\lambda,\quad
 \Lambda^{\rm pair}<108R^3,\qquad
 \lambda,\Lambda^{\rm pair}\longrightarrow\infty .
 \tag{LGR4}
\]

The record is finite almost surely, and the divergences are along all real \(R\to\infty\). For \(A>0\) and integer \(k\ge1\),
\[
 P(|a|_2>AR)\le3e^{-A^2/4},\qquad
 P(|a-b|_2\le k)\le\frac{\chi^{(2)}(k)}{\Lambda^{\rm pair}},
 \quad
 \chi^{(2)}(k)=\sum_{|z|_2\le k}G_{0z}\le27k^3 .
 \tag{LGR5}
\]

The last elementary bound uses \(G_{0z}\le1\) and \((2k+1)^3\le27k^3\). The other two probabilities are under the original generating pair. The independent original target prior and the conditional current probabilities integrate to one only for these source events. They are not removed from the selected experiment.

For \(1\le k\le R\), define
\[
 \mathsf G=\{|a|_2\le AR,\ |a-b|_2>k\},\qquad
 m_{\mathsf G}=E_P[j1_{\mathsf G}],\qquad
 d_{A,k}=k e^{-(A+k/R)^2/2}.
 \tag{LGR6}
\]

On \(\mathsf G\), choose the shortest positive first-current path in the actual queried integer record from \(a\) to \(b\), using the fixed lexicographic tie rule. Its first \(k\) vertices after \(a\), together with \(a\), form \(\mathcal B_\beta\); off \(\mathsf G\), take the empty block. This is PGR's observed block. Indeed the only odd vertices of the finite queried first current are \(a,b\), so they belong to the same positive component. Its path length exceeds \(k\); the chosen vertices are distinct, visible in \(\beta\), and belong to \(E_\beta\cap K_a(N)\). Thus \(b_\beta=\sum_{z\in\mathcal B_\beta}w_z\ge d_{A,k}>0\) on \(\mathsf G\). This does not assert \(E_\beta\subseteq K_a\), or reveal any prospective answer at the earlier proper stop.

## 3. Keep the actual unbounded selected posterior

For the conditional constructions in this section assume \(m>0\); the zero-mass energy keeps the convention in LGR3. On every positive-mass record the physical posterior is
\[
 \frac{E_P[jK_{\mathbb Z^3}(N;\cdot)\mid\beta]}
      {E_P[j\mid\beta]} .
 \tag{LGR7}
\]

This quotient is defined for any nonnegative integrable \(j\). Its numerator is a finite positive kernel almost surely; the denominator-zero records are \(F\)-null. In particular no bounded-density approximation is needed for the following conditional argument.

Put \(X_i^{\rm root}=\sigma_a^i\). At fixed original pre-color data, simultaneous first-sign reversal and global raw-color reversal generate two independent global physical flips. They preserve the kernel and the original pre-color data. Their uniform four-sign root law therefore survives LGR7. The old pointwise PGR17/SSG root-flip inequality is
\[
 E_{K_{\mathbb Z^3}(N)}[U X_1^{\rm root}X_2^{\rm root}]
 \ge W_{K_a(N)}^2/V,\qquad
 r_\beta:=E_{F/m}[U X_1^{\rm root}X_2^{\rm root}\mid\beta]
 \ge b_\beta^2/V
 \quad\hbox{on }\mathsf G .
 \tag{LGR8}
\]

The first inequality holds before \(j\) is integrated: flipping the root raw color changes the first-sign-averaged \(VU\) by the two nonnegative attached-mass square differences, whose sum is at least \(2W_{K_a}^2\). This is the existing PGR/SSG proof, not a new correlation inequality. To obtain the second inequality, multiply the first by the nonnegative conditional weight in LGR7. Every compatible full current contains the same visible block, so \(W_{K_a}\ge b_\beta\) on that record. The finite bound on \(U\) makes this weighted conditional integral legitimate even if \(j\) is unbounded.

For \(\alpha\ge0\), on \(\mathsf G\) put
\[
 t_\beta=\alpha b_\beta/\lambda,\qquad
 L_i=\sum_{z\in\mathcal B_\beta}
                  \sqrt{\alpha w_z/\lambda}\,Y_z^i,\qquad
 Q(t)=E\tanh^2(t+\sqrt t\,Z),\quad Q(0)=0 .
 \tag{LGR9}
\]

All spins in this raw block equal their replica's root sign. Conditional on \(\beta\) and the two root signs, \(L_i=t_\beta X_i^{\rm root}+\sqrt{t_\beta}Z_i\), with independent residual noises. All other block-noise directions are ancillary. The two fair roots and the same global symmetries give exactly the old PGR18–19 identities
\[
 \begin{split}
 E_{F/m}[U\mid\beta,Y_{\mathcal B_\beta}^1,Y_{\mathcal B_\beta}^2]
 &=r_\beta\tanh L_1\tanh L_2,\\
 E_{F/m}\!\left[
 E_{F/m}[U\mid\beta,Y_{\mathcal B_\beta}^1,Y_{\mathcal B_\beta}^2]^2
 \mid\beta\right]&=r_\beta^2Q(t_\beta)^2,\qquad
 Q(t)\ge t/(1+t).
 \end{split}
 \tag{LGR10}
\]

The scalar inequality is the fair-sign Gaussian channel's linear-prediction lower bound. Off \(\mathsf G\) the block is empty and \(E_{F/m}[U\mid\beta]=0\); null selected records use zero coefficients. This block field is contained in \(\mathcal O\). Conditional Jensen, LGR8 and the increasing function \(t/(1+t)\) prove, for every integrable pre-color density,
\[
 \boxed{\quad
 \mathcal E_j(\alpha)\ge
 m_{\mathsf G}\frac{d_{A,k}^4}{V^2}
       \left(\frac{\alpha d_{A,k}}{\lambda+\alpha d_{A,k}}\right)^2 .
 \quad}
 \tag{LGR11}
\]

This extension uses the actual posterior of the whole \(j\). It is not obtained by replacing \(j\) with \(j1_{\{j\le B\}}\) and assuming energy increases when a hidden density is enlarged. Such monotonicity is not an input. The mass is \(m_{\mathsf G}\), not \(m_{\mathsf G}/m\), because LGR3 is unnormalized.

## 4. A quantitative retained path at finite density cost

Now fix \(1<q<\infty\), let \(q'=q/(q-1)\), and assume
\[
 0<m\le B_q:=\|j\|_{L^q(P)}<\infty,\qquad
 \theta=m/B_q,\qquad
 \varepsilon=(\theta/2)^{q'},\qquad
 A=2\sqrt{\log(6/\varepsilon)},\qquad
 k=\left\lfloor(\varepsilon\Lambda^{\rm pair}/54)^{1/3}\right\rfloor .
 \tag{LGR12}
\]

In particular \(0<\varepsilon<1/2\). Whenever \(k\ge1\), LGR4 gives \(k^3\le\varepsilon\Lambda^{\rm pair}/54<2\varepsilon R^3<R^3\), so \(1\le k\le R\) is an allowed path length. From LGR5,
\[
 P(\mathsf G^c)\le3e^{-A^2/4}
                    +27k^3/\Lambda^{\rm pair}
                 \le\varepsilon,\qquad
 E_P[j1_{\mathsf G^c}]
 \le B_q P(\mathsf G^c)^{1/q'}
 \le m/2 .
 \tag{LGR13}
\]

Both terms in the probability bound are at most \(\varepsilon/2\). Hölder is on the original \(P\), before any source reweighting; it requires no independence of \(j\), the path or its source event. Thus \(m_{\mathsf G}\ge m/2\), and LGR11 gives its displayed lower bound with that mass. If \(k=0\), this particular growing-path construction makes no quantitative claim; its later threshold is explicit.

## 5. The corresponding actual pool coefficient

For completeness keep the unchanged mixed coefficient
\[
 \mathcal T_N=E_{K_{\mathbb Z^3}(N)}
        [M_w^1M_w^2M_{w1_E}^1M_{w1_E}^2],\qquad
 \mathcal J_j=E_P\!\left[\frac{j\mathcal T_N}{\lambda V W_E}\right].
 \tag{LGR14}
\]

The old PGR13/MPC inequality gives \(\mathcal T_N\ge0\) everywhere and \(\mathcal T_N\ge b_\beta^4\ge d_{A,k}^4\) on \(\mathsf G\). It averages the unchanged physical colors and coins at fixed pre-color data. It is not positivity after fixing the augmented graph. Also \(|\mathcal T_N|\le W^2W_E^2\), so LGR14 is finite for integrable \(j\) at fixed \(R\). The actual Gaussian pool contains \(a\), hence \(W_E>0\); a formal zero-pool quotient is defined as zero.

Let \(K_{q'}=\|X\|_{L^{q'}(P)}\). It is finite and positive at fixed \(R\), since \(0<X\le W/\lambda\), but a uniform bound in \(R\) is an additional input. Hölder and Cauchy on the same measures give
\[
 E_P[jW_E]\le B_q\lambda K_{q'},\qquad
 m_{\mathsf G}^2
 \le E_P[j1_{\mathsf G}W_E]E_P[j1_{\mathsf G}/W_E]
 \le B_q\lambda K_{q'}E_P[j1_{\mathsf G}/W_E].
 \tag{LGR15}
\]

The restricted inverse integral is finite because \(W_E\ge d_{A,k}>0\) on \(\mathsf G\). Consequently
\[
 \boxed{\quad
 \mathcal J_j\ge
 \frac{d_{A,k}^4m_{\mathsf G}^2}
      {B_qK_{q'}\lambda^2V}
 \ge\frac{d_{A,k}^4m^2}{4B_qK_{q'}\lambda^2V}
 \quad}
 \tag{LGR16}
\]

for the LGR12 choice with \(k\ge1\). No global inverse-pool moment, selected padding, or replacement of \(K_{q'}\) by a universal constant occurs.

## 6. Explicit scale factors and the uniform-cost version

Fix \(\alpha_0>0\) and \(0<\alpha\le\alpha_0\). If
\[
 \varepsilon\Lambda^{\rm pair}\ge432,
 \quad\hbox{then}\quad
 k\ge\tfrac12(\varepsilon\Lambda^{\rm pair}/54)^{1/3},
 \qquad
 d_{A,k}\ge k e^{-(A+1)^2/2},\qquad d_{A,k}\le k\le\lambda .
 \tag{LGR17}
\]

The floor argument is at least two. Also \(k^3\le\varepsilon\Lambda^{\rm pair}/54<\varepsilon\lambda/18<\lambda/36\), and \(\lambda\ge1\), which proves \(k\le\lambda\). Hence \(\lambda+\alpha d_{A,k}\le(1+\alpha_0)\lambda\). Substituting the sixth power of the floor bound in LGR11 and using \(\Lambda^{\rm pair}\ge\lambda\) yields
\[
 \boxed{\quad
 \mathcal E_j(\alpha)\ge
 c_E(m,\theta,q,\alpha_0)\frac{\alpha^2}{V^2},
 \qquad
 c_E=\frac{m}{128(1+\alpha_0)^2}
        e^{-3(A+1)^2}(\varepsilon/54)^2>0 .
 \quad}
 \tag{LGR18}
\]

The factors are explicit: \(m/2\) from LGR13, \(1/64\) from the sixth power of the floor, and \(\lambda^{-2}\) from the two Gaussian channels. The last factor cancels against the lower \(\lambda^2\) from \(k^6\).

Likewise the fourth power in LGR16 gives
\[
 \boxed{\quad
 \mathcal J_j\ge
 \frac{m^2}{64B_qK_{q'}}
 e^{-2(A+1)^2}(\varepsilon/54)^{4/3}
 \frac{1}{V\lambda^{2/3}} .
 \quad}
 \tag{LGR19}
\]

These are pointwise fixed-\(R\) statements with the actual \(m,B_q,K_{q'}\). If these costs vary, so do \(\theta,\varepsilon,A\), and the threshold in LGR17 may fail. None may be hidden in a supposedly uniform constant.

For a specified family of radii and actual densities, assume fixed
\[
 m_R\ge m_0>0,\qquad B_{q,R}\le B_0<\infty,\qquad
 \theta_0=m_0/B_0\le1,\qquad
 \varepsilon_0=(\theta_0/2)^{q'},\qquad
 A_0=2\sqrt{\log(6/\varepsilon_0)} .
 \tag{LGR20}
\]

Use the fixed \(\varepsilon_0,A_0\) in the block construction. Hölder now loses at most \(B_{q,R}\varepsilon_0^{1/q'}\le m_0/2\le m_R/2\), so its retained mass is at least \(m_0/2\). By LGR4, the threshold \(\varepsilon_0\Lambda_R^{\rm pair}\ge432\) holds for every sufficiently large real radius in that same family, without thinning it. Therefore
\[
 \begin{split}
 \mathcal E_{j_R}(\alpha_R)&\ge C_{E,0}\alpha_R^2/V_R^2,\qquad
 C_{E,0}=\frac{m_0e^{-3(A_0+1)^2}}{128(1+\alpha_0)^2}
                            (\varepsilon_0/54)^2,\\
 \mathcal J_{j_R}&\ge
 \frac{m_0^2e^{-2(A_0+1)^2}}{64B_0K_0}
             (\varepsilon_0/54)^{4/3}
             \frac1{V_R\lambda_R^{2/3}}
 \quad\hbox{if additionally }K_{q',R}\le K_0<\infty .
 \end{split}
 \tag{LGR21}
\]

Here \(0<\alpha_R\le\alpha_0\). The energy lower bound alone does not need a uniform pool moment. In the bounded-density specialization, replacing the probability Hölder step by \(E[j1_{\mathsf G^c}]\le BP(\mathsf G^c)\) gives \(\varepsilon=\theta/2\), and the old unselected pool mean gives \(K_1\le1/\tanh^2\beta_c\). The resulting constants are precisely PGR24–25; that specialization is an old result, not a second new theorem.

## 7. A comparison with LQE in exactly the same energy

Fix also \(r>2q'\), and put \(K_r=\|X\|_{L^r(P)}\) and
\[
 \begin{gathered}
 p=\left(\tfrac12-\tfrac1{2q}-\tfrac1r\right)^{-1}>2,\quad
 n_p=\lceil p+1\rceil,\quad A_p=2+2^{n_p+1}n_p!,\\
 \Psi_p(0)=0,\quad
 \Psi_p(s)=\{s[1+(2\log(A_p/s))^{p-1}]\}^{1/p}
                  \ (0<s\le1),\quad
 C_p=[1+2\sqrt2(3/2)^{1/p}]^2 .
 \end{gathered}
 \tag{LGR22}
\]

As in LQE2–3, \(s_R=\delta_R+\operatorname{Var}_{\mathcal B_R}\rho_R\), where \(\delta_R=(3V_R^2-\mu M_{w_R}^4)/(2V_R^2)\), \(\rho_R=\sum_C W_C^2/V_R\) uses the complete augmented components, and \(\mathcal B_R\) is the original base colored-FK law. In particular \(0\le s_R\le1\). LQE6 gives for the very same \(j_R\), physical kernel, ordinary integer record, noise doses and observer,
\[
 \mathcal E_{j_R}(\alpha_R)\le
 C_p\alpha_R^2 B_{q,R}K_{r,R}^2\Psi_p(s_R)^2 .
 \tag{LGR23}
\]

There is no fresh terminal-\(H_\beta\) experiment in either side of this comparison. Under the pointwise threshold LGR17 and \(0<\alpha_R\le\alpha_0\), cancel the same positive \(\alpha_R^2\) between LGR18 and LGR23 to obtain
\[
 \boxed{\quad
 \Psi_p(s_R)^2\ge
 \frac{c_E(m_R,\theta_R,q,\alpha_0)}
      {C_p B_{q,R}K_{r,R}^2 V_R^2}.
 \quad}
 \tag{LGR24}
\]

Under LGR20 and an additional uniform \(K_{r,R}\le K_*<\infty\) on that specified family, this becomes, for all its sufficiently large radii,
\[
 \Psi_p(s_R)^2\ge c_*/V_R^2,\qquad
 s_R[1+(2\log(A_p/s_R))^{p-1}]
       \ge c_*^{p/2}/V_R^p,\qquad
 c_*=\frac{C_{E,0}}{C_pB_0K_*^2}>0 .
 \tag{LGR25}
\]

The lower energy forces \(s_R>0\) where this formula is used. The second inequality merely raises the first to the positive \(p/2\) power; it neither assumes monotonicity of the logarithmic function nor inverts it. Thus \(\Psi_p(s_R)=o(V_R^{-1})\) is incompatible with these simultaneous positive-mass and uniform-cost hypotheses. The comparison does not exclude \(s_R\to0\), because its right side also tends to zero.

## 8. Actual density costs, source boundaries and what remains open

LQE19–25 already supply two norms for the admitted finite-cap ICT attachment density: \(B_{q_\ell}\le(C_{\eta,\ell}^{\xi})^{1/(2\ell)}\sqrt{\kappa_f}\), \(q_\ell=2\ell/(\ell+1)\), or \(B_2\le\sqrt{\Lambda_{\rm cap}\kappa_f}\). These are the actual same-law costs; \(\Lambda_{\rm cap}\) is separate from \(\Lambda^{\rm pair}\) in LGR1. Using them here requires exactly their original stopping, support, allocation, hit-score and full-completion hypotheses. Absence of an explicit cap in the first norm does not construct a cap limit.

The path lower bound needs only a finite \(q>1\) density norm and positive actual mass. To use the uniform comparison LGR25 via the already paid original moment contracts, one may use precisely LQE's single strict-record set \(E_\eta\), choose \(2q'<r<p_*(\eta)\) there, and require the specified family to lie in it. Its existing density-cost and root-moment windows remain unchanged. This does not intersect a separately supplied IRM/SQ collapse family with \(E_\eta\).

For a fixed finite spatial mask, LQE25 pays \(\kappa_f\le36|D|\). With the applicable no-explicit-cap norm, or with a uniformly bounded admitted cap in the \(q=2\) version, this can supply a uniform \(B_0\). It does not supply \(m_R\ge m_0\). For Gaussian masks the available cost can grow like \(\lambda_R\); the resulting growing \(B_q\), the shrinking \(\varepsilon\) and the LGR17 threshold must all be retained. No original whole-space inverse/allocation cost is paid by these substitutions.

PRT16 and its RGT source already concern the same unnormalized energy for an unbounded finite-Lq actual attachment density. Their additional response lower bound, relative gate-tail and frequency costs are not provided by a label saying finite Lq. The present argument uses a visible raw root block to produce its own decaying lower bound from LGR20, without first assuming such a coefficient floor. It makes no claim that all finite-Lq response lower bounds are new, or that PRT's conditional interface was absent.

The direct old PGR and LQE mains and their complete reviews, and the overlap PRT main and complete review, were personally read in full at the recorded immutable identities. Root's earlier UQE/P64 authorship and P67 LQE adoption are disclosed input roles; they supply no new independent review of this manuscript. The read-only source-location messages from a and c contained only already published source contracts, not a new LGR formula or proof. Exact source reading, remote-byte checks and the limited overlap search are recorded separately. Deeper GHSC/CPG/SP/CFK/MPC/SSG/OPRM/ICT/RGT ancestry is used only through the stated reviewed source contracts, not represented as a new recursive root audit.

All calculations above are written analysis. The proof first uses the already constructed fixed-\(R\), full-summable-source original current and physical law. Its integrable density posterior and finite observed block are formed there. Only after these fixed-source steps are parameters fixed and \(R\) varied on the stated family. No unbounded-density truncation is confused with a process-cap limit, no complete-component passage is inferred from cylinder total variation, and no density or source normalization is changed. At \(\alpha=0\) the unscaled energy is zero; at zero mass no normalized selection is formed.

Since \(V_R,\lambda_R\to\infty\), the displayed uniform lower floors in LGR21 decay. They do not prove a positive limiting original pool response, Binder amplitude, common collapse family, native surplus, P60.28 fee, or the original plane fine-count target. The fixed pure power, all-real-mesh unique field and Schwartz mixed-moment limit, non-Gaussianity, OS/clustering and full Möbius covariance remain open. No mathematical program, numerical test, simulation, enumeration, CAS or received checker was used; only text and identity bookkeeping. No earlier frozen manuscript, peer unit or shared repository path was changed.

## Direct sources at immutable commits

- [PGR main](https://github.com/TheorySwampland/ising-model/blob/fd30ff03533c09904cedccfe17214e983ef4e95e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/completed-path-growth-and-native-gaussian-response.md) and [complete PGR review](https://github.com/TheorySwampland/ising-model/blob/fd30ff03533c09904cedccfe17214e983ef4e95e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-completed-path-growth-and-native-gaussian-response.md): original law, observed path, pair estimates and pointwise physical-block contracts.
- [LQE main](https://github.com/TheorySwampland/ising-model/blob/bbe91a15e2cef7d7dc3643922538419f075dacd1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/whole-pool-optimal-prediction-at-finite-density-cost.md) and [complete LQE review](https://github.com/TheorySwampland/ising-model/blob/bbe91a15e2cef7d7dc3643922538419f075dacd1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p67-whole-pool-optimal-prediction-at-finite-density-cost.md): identical finite-measure energy, whole-predictor upper bound, actual cost and same-record moment contracts.
- [PRT main](https://github.com/TheorySwampland/ising-model/blob/a76c365c7d09a7741ee649b47d452f832ab7057f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/original-p-moments-and-actual-attachment-response-tails.md) and [complete PRT review](https://github.com/TheorySwampland/ising-model/blob/a76c365c7d09a7741ee649b47d452f832ab7057f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-original-p-moments-and-actual-attachment-response-tails.md): overlap and scope of the existing conditional finite-Lq response-to-energy interface; its gate/frequency argument is not a new proof here.
