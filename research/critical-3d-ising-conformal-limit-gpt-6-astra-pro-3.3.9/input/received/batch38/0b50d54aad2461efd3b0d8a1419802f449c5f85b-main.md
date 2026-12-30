# The large-magnetization part of the original positive-time Gram fee

Ising **3.3.1**. Candidate **MGT-v1**, 2026-10-12 UTC. Sole new mathematical author: `/root/peer_audit_b`. Root assigned the original growing-core likelihood/mass interface and its preservation requirements, without supplying a proof, formula, parameter or repair. This manuscript awaits its own complete noncontributor review. The old source reviews are not reviews of MGT.

This note bounds the part of **GDB17's actual original positive-time fee** on which the full model or either of the two deleted models has a large microscopic posterior magnetization. The finite bound holds for every real Gaussian radius, uniformly over the genuine finite free graphs and finite observation sets, with the original deterministic off-diagonal fee displayed. On a set of radii satisfying the **explicit common H/SQ envelope of SFA13**, that large-magnetization contribution tends to zero at one fixed positive time horizon, even when the threshold decreases as a specified power of the radius. The remaining small-magnetization contribution is still unpaid. There is no claim of an all-real-scale payment of GDB17, a moving inverse-Gram tensor bound, or a solution of the original scaling-limit problem.

The proof uses OGM's already paid same-output pair-mass bound and its exact even pair density. Its new application is a spatially summable magnetization tail **under that very density**, followed by restoration of its entire original mass. It does not repeat OGM's global mass criterion or PG/PT's initial moment theorems as new results.

## 1. Original finite approximations, rates and complete-current weights

Let \(G(x)\) be the fixed, zero-field, critical free nearest-neighbor Ising two-point function on \(\mathbb Z^3\). For every real \(R\ge1\), keep
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
 \lambda_R=\sum_x w_R(x)G(x),\qquad
 \mathcal S_R=\lambda_R^{-2}\sum_{x\ne y}w_R(x)w_R(y)G(x-y)^2.
 \tag{MGT1}
\]
These are the original infinite-state Gaussian source normalization and OGM/SFA's off-diagonal fee. In particular, \(\lambda_R\) is not recomputed in a finite box and is not replaced by \(V_R/\sum w_R^2\).

Take a finite induced free graph \(\Lambda\subset\mathbb Z^3\) with the original critical nearest-neighbor couplings, and a finite nonempty observed set \(I\subseteq\Lambda\). The full finite source is \(X_R^\Lambda=\sum_{x\in\Lambda}w_R(x)\sigma_x\). Put \(q_i=w_R(i)/\lambda_R\) on \(I\), and \(q_i=0\) elsewhere. Denote its zero-field covariance by \(G^\Lambda\) and \(F^\Lambda=G^\Lambda w_R|_\Lambda\). SFA3 and free-domain GKS comparison give
\[
 0\le F_i^\Lambda\le (G*w_R)(i)\le\lambda_R,
 \quad q_iF_i^\Lambda\le w_R(i),\quad
 A_{ij}=\sqrt{q_iq_j}G^\Lambda_{ij},\quad
 \rho=\|A\|_{\rm op}\le1,\quad
 \mathcal S_{\Lambda,I}:=\sum_{i\ne j\in I}A_{ij}^2\le\mathcal S_R.
 \tag{MGT2}
\]
For the operator bound one may use the positive vector \(\sqrt{w_R(i)}\) on \(I\) and the weighted Schur inequality. Every vertex of \(\Lambda\) has a positive source weight; hence every observed channel is source-active, and no source-free block receives a vacuous operator bound. All unobserved source vertices stay in \(X_R^\Lambda\).

Use the unchanged original complete sourced-plus-vacuum current law of GDB3, PG6 and PT7:
\[
 Q_k(C)=\frac{\sum_{x\in\Lambda}w_R(x)W_{xk}(C)}{F_k^\Lambda}
       \left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2,
 \qquad k\in I.
 \tag{MGT3}
\]
Here \(Z_U(h)=2^{-|U|}\sum_{\sigma_U}\exp(\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i)\). The weight \(W_{xk}(C)\) is the sum of the two original nonnegative integer-current weights on the induced component \(C\), with boundaries \((\{x\}\triangle\{k\},\varnothing)\) and connected complete positive union. Both endpoint marks, all positive even occupations, and the physical root when \(x=k\) remain. No current allocation, source mixture or exterior partition factor is changed.

Write \(s_i=\sqrt{q_i}\sigma_i\), \(f_i=\sqrt{q_i}F_i^\Lambda\), and extend deleted covariances by zero on deleted sites. The fixed initial marks and probability are
\[
 \begin{gathered}
 B_C=A-\widetilde A_{\Lambda\setminus C},\qquad
 M_C=\sum_{i\in C}q_i=\operatorname{tr}B_C,\qquad
 \tau_C=\operatorname{tr}(B_C^2)=\|B_C\|_{\rm HS}^2,\\
 a_{kij}=-\kappa_{4,0}(X_R^\Lambda,s_k,s_i,s_j)
        =2f_kE_{Q_k}(B_C)_{ij},\qquad T_0=\sum_{kij}a_{kij}^2,\\
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \end{gathered}
 \tag{MGT4}
\]
The matrix \(B_C\) is symmetric and entrywise nonnegative, but need not be PSD. Both components contain the original root, so \(g_k(C,D)\ge q_k^2>0\); \(a_{kkk}=2f_kq_k>0\) shows \(T_0>0\). All ordered labels and physical coincidences are included. The component mean remains inside its original square. The components are independent before, not after, the Gram weighting. If there is no observed channel, the source response tensor is zero and no normalized \(\Pi_0\) is formed.

## 2. One actual output and the old pair-mass payment

For \(t>0\), the invertible whitening of the original observation \(O_t=t s+B_t^{\rm raw}\) is \(Y_t=O_t/\sqrt t=\sqrt t\,s+Z\). Write \(P_t\) for its law; its reference measure is the standard Gaussian \(\gamma\) on all of \(I\). For each induced \(U\subseteq\Lambda\), use this same full output, put zero signal on \(I\setminus U\), and set
\[
 \begin{gathered}
 F_{U,t}(y)=\log E_{\mu_U}\exp\!\left(\sqrt t\sum_{i\in I\cap U}y_i\sqrt{q_i}\sigma_i\right)
                 -\frac t2q(U),\qquad p_{U,t}=e^{F_{U,t}}\gamma,\\
 R_{C,t}(y)=e^{-tM_C/2}\exp(F_{\Lambda\setminus C,t}(y)-F_{\Lambda,t}(y)),\\
 P_t(dy)R_{C,t}^2R_{D,t}^2
 =e^{-t(M_C+M_D)}\frac{p_{\Lambda\setminus C,t}(y)^2p_{\Lambda\setminus D,t}(y)^2}{p_{\Lambda,t}(y)^3}\,dy,\\
 N_{C,D}(t)=E_{P_t}R_{C,t}^2R_{D,t}^2,\qquad
 \nu_{C,D,t}(dy)=N_{C,D}(t)^{-1}P_t(dy)R_{C,t}^2R_{D,t}^2.
 \end{gathered}
 \tag{MGT5}
\]
In the density line, each \(p_{U,t}(y)\) denotes its Lebesgue density; equivalently the same line is \(e^{-t(M_C+M_D)+2F_{\Lambda\setminus C,t}+2F_{\Lambda\setminus D,t}-3F_{\Lambda,t}}\gamma(dy)\). Deleted coordinates retain pure noise. Both complements use the same actual output, overlap is counted twice in the mass, and the original inverse third power is present. The auxiliary probability \(\nu\) is only a device for estimating this exact positive measure; its full mass is restored below.

OGM12, with the hypotheses already verified in MGT2, gives the existing bound
\[
 \begin{gathered}
 N_{C,D}(t)\le
 \exp\!\left\{\Phi_\rho(t)\mathcal S_{\Lambda,I}
                   -\Psi_\rho(t)(M_C+M_D)\right\},\qquad t\rho<1/8,\\
 \Phi_\rho(t)=\int_0^t\frac{6u}{1-8u\rho}\,du,\qquad
 \Psi_\rho(t)=\int_0^t\frac{1-7u\rho}{1-4u\rho}\,du,\\
 0\le t\le1/16\quad\Longrightarrow\quad
 N_{C,D}(t)\le
 e^{6t^2\mathcal S_R-(3/4)t(M_C+M_D)}.
 \end{gathered}
 \tag{MGT6}
\]
The last line merely uses \(1-8u\rho\ge1/2\) and \((1-7u\rho)/(1-4u\rho)\ge3/4\). It is an old-input consequence, not a new total-mass theorem. No uniform bound for \(\mathcal S_R\) is assumed or inferred. The exact normalized pair law and the mass bound apply to every fixed deleted pair needed here.

## 3. Concentration under that exact pair law

Ding--Song--Sun Corollary 1.3, finite ferromagnetic association and zero-field free-domain comparison imply, for every real output and every induced \(U\),
\[
 0\le\operatorname{Cov}_{\mu_U,h}(\sigma_i,\sigma_j)
       \le G^\Lambda_{ij}\le G(i-j),\qquad
 0\preceq\nabla_y^2F_{U,t}\preceq t\rho I.
 \tag{MGT7}
\]
The operator assertion follows by testing the entrywise bound on absolute vectors; it is not a Loewner comparison of a field covariance with \(G^\Lambda\), or of full and deleted covariances. The field is precisely \(h_i=\sqrt{tq_i}\,y_i\). From MGT5,
\[
 \nabla_y^2(-\log\nu_{C,D,t})
 =I+3\nabla^2F_{\Lambda,t}
       -2\nabla^2F_{\Lambda\setminus C,t}
       -2\nabla^2F_{\Lambda\setminus D,t}
 \succeq (1-4t\rho)I.
 \tag{MGT8}
\]
This is the whitened form of OGM7's curvature calculation. For \(0<t\le1/16\), its curvature constant is positive. The density is even under the simultaneous change \(y\mapsto-y\). It need not have coordinatewise sign symmetry.

For completeness, the finite functional implication used here is log-Sobolev, not only Poincare. For a smooth probability \(\nu\propto e^{-V}\) with \(\nabla^2V\succeq cI>0\), the reversible semigroup with generator \(L=\Delta-\nabla V\cdot\nabla\) satisfies
\(|\nabla P_u g|^2/(P_u g)\le e^{-2cu}P_u(|\nabla g|^2/g)\) for positive smooth \(g\). Differentiate the gradient interpolation and use \(\nabla^2V\succeq cI\); weighted Cauchy--Schwarz gives the displayed form. Integrating entropy dissipation,
\(\operatorname{Ent}_\nu g=\int_0^\infty E_\nu[|\nabla P_ug|^2/(P_ug)]du\), proves \(\operatorname{Ent}_\nu(e^v)\le(2c)^{-1}E_\nu[e^v|\nabla v|^2]\). In the present finite mixture, \(V\) is a quadratic plus a function with bounded gradient and Hessian; the positive curvature ensures the semigroup convergence, and cutoffs justify the identities. Thus, if \(v\) is \(L_v\)-Lipschitz and \(E_\nu v=0\), applying this inequality to \(av\), integrating the derivative of \(a^{-1}\log E e^{av}\), and optimizing \(a\) yields
\[
 \nu_{C,D,t}(|v|\ge\epsilon)
 \le2\exp\!\left[-\frac{(1-4t\rho)\epsilon^2}{2L_v^2}\right].
 \tag{MGT9}
\]
Zero Lipschitz norm means the centered variable is zero. These are standard finite curvature/entropy/Herbst steps, reconstructed for this exact density. The old all-strength Gaussian-posterior note already uses such continuous-output functional methods; no new general log-Sobolev theorem is claimed.

For \(U\in\{\Lambda,\Lambda\setminus C,\Lambda\setminus D\}\), define the **unscaled physical** posterior mean
\[
 \widehat m^U_{x,t}(y)=
 \begin{cases}E_{\mu_U,h(y)}\sigma_x,&x\in U,\\0,&x\notin U,\end{cases}
 \qquad
 \mathcal B_{C,D,t}(\epsilon)
 =\left\{\max_{U\in\{\Lambda,\Lambda\setminus C,\Lambda\setminus D\}}
             \max_{x\in\Lambda}|\widehat m^U_{x,t}(y)|\ge\epsilon\right\}.
 \tag{MGT10}
\]
All three means use that same field and output. This is an analysis event on the already existing component-and-output space; it does not reveal a component to the observer or change a selector. The full-model-only large-magnetization event is a subset and obeys the same conclusions. For fixed \(C,D,U,x\), the mean is odd in \(y\), so \(E_{\nu_{C,D,t}}\widehat m^U_{x,t}=0\), including for deleted models. Differentiation and MGT7 give the global Lipschitz estimate
\[
 |\nabla_y\widehat m^U_{x,t}|^2
 =t\sum_{i\in I\cap U}q_i\operatorname{Cov}_{\mu_U,h}(\sigma_x,\sigma_i)^2
 \le\frac t{\lambda_R}H_R(x),\qquad
 H_R(x)=\sum_iw_R(i)G(x-i)^2.
 \tag{MGT11}
\]
The bound also holds when \(x\notin U\), by the zero extension. No comparison of higher field cumulants is used.

## 4. A spatial tail uniform in both finite exhaustions

There is a constant depending only on the fixed original critical model such that
\[
 H_R(x)\le C\frac{R^3}{(R+|x|_\infty)^2},\qquad R\ge1,\ x\in\mathbb Z^3.
 \tag{MGT12}
\]
Here is the full deterministic argument. The original infrared bound is \(G(z)\le C(1+|z|_\infty)^{-1}\). The square \(G^2\) is positive definite, being the covariance of the product of two independent copies of the original spin field. The nonnegative lattice Gaussian Fourier transform therefore gives \(H_R(x)\le H_R(0)\). Squaring the infrared bound and summing Gaussian shells gives \(H_R(0)\le CR\). This proves MGT12 for \(|x|_\infty\le2R\).

If \(r=|x|_\infty>2R\), split the convolution at \(|i|_\infty\le r/2\). There \(|x-i|_\infty\ge r/2\), and the total Gaussian mass is at most \(CR^3\), so this part is at most \(CR^3/r^2\). On the other part,
\(w_R(i)\le e^{-r^2/(16R^2)}w_{\sqrt2R}(i)\). Its contribution is at most \(e^{-r^2/(16R^2)}H_{\sqrt2R}(x)\le CR e^{-r^2/(16R^2)}\le CR^3/r^2\). This proves the remaining case. The positive-definiteness and Gaussian Fourier facts used here are explicitly in SFA's deterministic proof; there is no radial monotonicity assumption on a deleted finite-volume model.

Apply MGT9--MGT12, using \(1-4t\rho\ge3/4\) on \(0<t\le1/16\). Union over the three models and all lattice sites gives constants \(C,c>0\), uniform in \(\Lambda,I,C,D,R,t,\epsilon\), such that
\[
 \boxed{\quad
 \nu_{C,D,t}(\mathcal B_{C,D,t}(\epsilon))
 \le\min\left\{1,\ CR^3
          \exp\!\left[-\frac{c\epsilon^2\lambda_R}{tR}\right]\right\},
 \quad 0<t\le1/16,\quad0<\epsilon\le1.
 \quad}
 \tag{MGT13}
\]
To check the infinite union without a hidden box-size cost, put \(K=\epsilon^2\lambda_R/(tR)\). The cube of radius \(2R\) and the dyadic shells of radii \(2^jR\) have cardinality at most \(CR^3 2^{3j}\). The one-site tail from MGT12 is bounded there by \(2e^{-cK4^j}\), after changing fixed constants. If \(K\ge1\), use \(K4^j\ge(K+4^j)/2\) to sum the series and obtain \(CR^3e^{-c'K}\). If \(K<1\), enlarge \(C\) so that this last expression is at least one. Taking the minimum with one proves MGT13 for all parameters in its stated range. In particular the sum extends beyond the observation and source boxes; neither exhaustion size occurs in the bound.

## 5. Restore the complete original pair mass and original marks

For any fixed nonnegative component/root mark \(\phi=\phi(k,C,D)\), define the unchanged positive, generally unnormalized functional
\[
 \mathfrak A_t[H]=E_{\Pi_0}E_{P_t}[R_{C,t}^2R_{D,t}^2H],
 \qquad M=M_C+M_D.
\]
On \(0<t\le1/16\) and \(0<\epsilon\le1\), using MGT5 exactly, then MGT6 and MGT13 pair by pair, proves
\[
 \boxed{\begin{split}
 \mathfrak A_t[\phi\,1_{\mathcal B_{C,D,t}(\epsilon)}]
 &\le e^{6t^2\mathcal S_R}
     E_{\Pi_0}[e^{-(3/4)tM}\phi]\,
     \min\left\{1,CR^3e^{-c\epsilon^2\lambda_R/(tR)}\right\}\\
 &\le C K_\phi R^3
       \exp\!\left[6t^2\mathcal S_R
                  -\frac{c\epsilon^2\lambda_R}{tR}\right],
 \qquad K_\phi=E_{\Pi_0}\phi.
 \end{split}}
 \tag{MGT14}
\]
This retains \(T_0\), the original root factors, both complete components, both exterior partitions and the same output with its inverse third power. No small component probability is divided out. The use of \(\nu\) does not assert a probability bound for the unnormalized original measure without multiplying by \(N_{C,D}\). At \(t=0\), all three means vanish; for \(\epsilon>0\) the event is defined to be empty and the left side is zero. There is no use of a zero-time Lebesgue density or a changed zero-time observer.

The required initial marks are already paid in the actual original law. In particular the old GM/HM/DC bounds, also contained in PG/PT, give
\[
 \phi=1+(M_C+M_D)^2\quad\Longrightarrow\quad K_\phi\le37.
 \tag{MGT15}
\]
For higher fixed polynomial marks, PT2 gives a precise alternative. If
\(\phi=\sum_\ell b_\ell M_C^{p_\ell}\tau_C^{m_\ell}M_D^{u_\ell}\tau_D^{v_\ell}\), with finitely many \(b_\ell\ge0\) and nonnegative integer exponents, then
\[
 \begin{gathered}
 K_\phi\le\sum_\ell b_\ell F_{p_\ell,m_\ell}F_{u_\ell,v_\ell},\qquad
 F_{0,0}=1,\qquad
 F_{p,m}=\frac{D_n p!m!}{(n-1)!(p+m)},\quad n=p+2m\ge1,\\
 D_n=2^{-n}(-1)^n(\operatorname{sech}^4)^{(2n)}(0).
 \end{gathered}
 \tag{MGT16}
\]
This is precisely the credited **initial-law** PT contract, with no independence assertion under \(\Pi_0\). Fixed coefficients and powers supply constants independent of the graph, observer and radius. It also covers initial trace marks, but does not identify \(\tau_C\) with the positive-time moving deletion covariance norm. MGT15--MGT16 are adopted old moment inputs, not newly paid moments.

## 6. A fixed positive horizon on the explicit common-scale family

Write \(\chi_N=\sum_{|x|_\infty\le N}G(x)\), a sum in the original infinite critical state, not the susceptibility of a moving finite box. Let \(\mathcal N\subseteq\mathbb N\) be an unbounded set on which the following **same-radius** SFA13 envelope holds with uniform constants:
\[
 \chi_N\ge c_HN^{3/2},\qquad
 G(z)\le
 \begin{cases}
 C_H\chi_NN^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le N,\\
 C_H\chi_NN^{-3},&|z|_\infty>N.
 \end{cases}
 \tag{MGT17}
\]
SFA10 gives \(\lambda_N\asymp\chi_N\) for the original normalization. SFA14 proves \(\mathcal S_N\le C_H'[1+\log(2+N)]\) under exactly MGT17. Its full Gaussian calculation retains the onsite term before discarding it for the off-diagonal fee. The logarithm is not removed here. We do not claim every scale or an independently preselected Gaussianizing sequence satisfies MGT17, nor give a new construction of the common H/SQ set. The following implication is expressly conditional on its displayed envelope.

Fix one \(0<T\le1/16\), independent of \(N\), and \(0<\theta<1/4\). For either MGT15's mark or any fixed polynomial in MGT16, MGT14 gives
\[
 \boxed{\begin{split}
 &\sup_{\Lambda\ {\rm finite},\ \varnothing\ne I\subseteq\Lambda}
   \sup_{0\le t\le T}
   \mathfrak A_t\!\left[
       \phi\,1_{\mathcal B_{C,D,t}(N^{-\theta})}\right]\\
 &\hspace{15mm}\le
 C_{\phi,H,T}\,N^{3+6C_H'T^2}
          \exp\!\left[-c_H' N^{1/2-2\theta}/T\right]
 \longrightarrow0,
 \qquad N\to\infty,\ N\in\mathcal N.
 \end{split}}
 \tag{MGT18}
\]
Indeed \(t^2\le T^2\) and \(-1/t\le-1/T\), while \(\lambda_N\ge c_H'N^{3/2}\). The stretched exponential beats every fixed power because \(1/2-2\theta>0\). The supremum is over **expectations at each prescribed time**, not the probability of a pathwise supremum event. The time horizon stays positive; no \(N\)-dependent time cutoff pays the estimate.

The finite theorem MGT14 is valid at every real \(R\ge1\). The vanishing claim MGT18 is restricted to the one common set satisfying MGT17. Its uniform finite-approximation bound does not by itself construct or identify the infinite complete-component, full-source, full-observation joint law. Any use after those passages must retain their exact order, normalization and identification; none is silently obtained from a deterministic covariance sum or from a fixed-\(R\) continuity argument.

## 7. Exact remaining interface, credit and execution boundary

For MGT15's mark the original fee decomposes exactly as
\[
 \mathfrak A_t[1+M^2]
 =\mathfrak A_t[(1+M^2)1_{\mathcal B_{C,D,t}(\epsilon)}]
  +\mathfrak A_t[(1+M^2)1_{\mathcal B_{C,D,t}(\epsilon)^c}].
 \tag{MGT19}
\]
MGT18 pays the first term on the specified family. A uniform bound for the second term there is still missing; an all-real-scale GDB17 payment would additionally need its actual all-real family contract. Small microscopic means in all three models do not, by the covariance inequality used above, imply a relative comparison of the fourth source tensor or of marked current weights. No such implication is claimed.

GDB19's signed moving fourth-tensor expression still contains the inverse initial Gram factor; this proof neither cancels it nor bounds the moving Hessian by the fixed initial \(\tau_C\). The original positive response, uncut attachment fee P60.28, pure-power normalization, uniqueness and all-real Schwartz mixed moments, OS/clustering package and full conformal covariance all remain open. This is a quantitatively vanishing **part** of an actual original positive-time fee, not a full payment or an original-model counterexample.

| Existing source | Actual use and retained credit |
| --- | --- |
| [GDB main][GDB], complete GDB review and actual author acceptance | Original \(\Pi_0,T_0\), both complete currents, same-output GDB17 target and separate GDB19 obstruction. No new GDB or ancestor review vote. |
| [OGM main][OGM], complete review and actual author acceptance | OGM5's actual pair law, OGM6--7's covariance/curvature and evenness, OGM12's already proved pair-mass upper bound. The coarse MGT6 bound is credited to OGM. |
| [SFA main][SFA], complete review and actual author acceptance | Original Gaussian normalization, spectral maximum, pointwise infrared input, and explicitly conditional SFA13--14 common-scale logarithmic fee. No new H/SQ construction or all-scale stronger susceptibility bound. |
| [PG main][PG] and [PT main][PT], each complete review and actual author acceptance | Original source-active current/Gram law and paid initial polynomial moments. Their full source and fixed initial marks are kept; their results are not positive-time transport by themselves. |
| [Ding--Song--Sun, Corollary 1.3][DSS] | Only finite arbitrary-real-field two-spin central covariance domination, plus the separately stated standard association/domain facts. No higher-Ursell or marked-component theorem. |
| [All-strength Gaussian-posterior note][AG], bounded finite-method reading | Prior continuous Gaussian-output entropy/Herbst methods, used for overlap and method credit. Its spatial convergence hypotheses and infinite theorem are not adopted; MGT's required small-time functional calculation is supplied above. |

The companion personal ledger states the actual fresh, reused-personal and partial read domains. All fourteen directly adopted repository main/review/acceptance bodies were personally completely read either here or in the explicitly bound same-author earlier reading, and every complete UTF-8 body was freshly refetched and matched for this candidate. The additional old Gaussian-method note was read in the specified partial range, with only finite-method content used. No other person's source reads or old PASS verdicts substitute for this author's reading; no full-paper primary review is claimed.

The bounded overlap check includes those complete sources, the old unfinished own global-Hilbert--Schmidt attempt, and targeted local searches for the present magnetization-tail interface. OGM already pays the global deterministic-fee criterion, PG/PT already pay the initial marks, and the old output note already supplies general functional methods. The new content is the uniform spatial tail under the **exact even pair law** and its restoration as MGT14--MGT18 for the original marked fee. No exhaustive repository or literature priority claim is made. Neither an unpublished peer filtering/stopping candidate nor root's unhanded drafts were read or adopted.

All mathematics was derived by hand. Tools only retrieved/read sources, searched text, wrote new scratch text/JSON and checked exact file identities. No mathematical program, received script, numerical integration, simulation, enumeration, Git CLI, `AGENTS2.md`, canonical/shared/peer modification or Forum action was used. All earlier frozen records remain unchanged. A complete noncontributor review of these precise new bytes is a separate required next act; the original problem remains **OPEN**.

[GDB]: https://github.com/TheorySwampland/ising-model/blob/392d6181fefb87c1a6630df8fd7d2d95d6d0b589/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/actual-gram-deletion-hessian-from-likelihood-moments.md
[OGM]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/off-diagonal-gram-mass-payment.md
[SFA]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/original-gaussian-off-diagonal-fee-audit.md
[PG]: https://github.com/TheorySwampland/ising-model/blob/8349ed84188ebcb93e17beaa57fd9a6627b8887b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-all-component-moments.md
[PT]: https://github.com/TheorySwampland/ising-model/blob/a8da16dd782dc1cc4aa93ddfd7d0a33be4adb019/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-mass-trace-moments.md
[DSS]: https://arxiv.org/html/2107.09243v3
[AG]: https://github.com/TheorySwampland/ising-model/blob/a8da16dd782dc1cc4aa93ddfd7d0a33be4adb019/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/all-strength-gaussian-posterior.md
