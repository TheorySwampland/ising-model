# A positive semigroup law for the original Ising source

Ising 3.3.7, batch 002. Date: 2026-10-08 UTC. Initial repository snapshot: `3af321246c5c24f3961748deda8c5d8b2675df69`. Author: root / Lacia. The complete problem remains open.

## 1. Result and purpose

For a variance-one positive linear Ising source \(Y=\sum_i a_i\sigma_i\), a monotone heat-bath semigroup gives a positive probability law on a spin configuration, two source marks and an auxiliary time. Its source-mark marginal is exactly
\[
 \mathbb Q_f(I=i,J=j)=a_i a_jG(i,j).
 \tag{S1}
\]
Thus the source normalization is the original two-point normalization. The spin-configuration marginal is the explicitly weighted law \(T_f\,d\mu\), not \(\mu\). This weighting has an exact interpretation: uniformly interpolating the selected single-spin flip gives the classical zero-bias distribution of \(Y\).

The corresponding fourth-moment identity is
\[
 \boxed{\quad
 D_f:=3-\mathbb E_\mu Y^4
 =-3\operatorname{Cov}_\mu(T_f,Y^2)
   +2\sum_i a_i^3(Ga)_i.
 \quad}
 \tag{S2}
\]
The last term is at most \(2\|a\|_\infty^2\). In the original critical state, for the all-real-scale Gaussian source this error tends to zero. The desired persistent Binder deficit is therefore equivalent to a persistent negative covariance with a precise positive, nonlocal response weight.

There is also a rigorous limitation on time truncation. With one heat-bath clock of rate one at each lattice site, the selected time \(\mathcal T\) satisfies
\[
 \mathbb Q_f(\mathcal T\le t)
 \le1-\exp[-t\,\mathcal E(Y,Y)]
 \le t\sum_i a_i^2.
 \tag{S3}
\]
For the critical Gaussian source of scale \(N\), \(\sum_i a_i^2\le C/\chi_{\lfloor N\rfloor}\to0\). Consequently any time cutoff \(t_N=o(\chi_{\lfloor N\rfloor})\) captures a vanishing fraction of this exact variance measure. This is a response-measure form of the elementary slow-relaxation lower bound; it is not claimed as a new critical dynamic exponent.

The construction and (S2) hold directly in the specified infinite-volume critical free state. No infinite-volume \(L^2\) Poisson inverse is assumed to exist: the nonnegative gradient integrals are constructed separately and proved integrable. A uniform non-Gaussian lower bound is not obtained.

## 2. Finite graph: generator and positive gradients

Start with a finite graph and finite nonnegative pair couplings \(J_{ij}\), at zero external field. The Ising measure \(\mu\) has full support and spin-flip symmetry. Let
\[
 m_i=\tanh\!\left(\sum_jJ_{ij}\sigma_j\right),\quad
 v_i=1-m_i^2,\quad
 q_i(\sigma)=\frac{1-\sigma_i m_i}{2}.
 \tag{S4}
\]
Write \(\sigma^i\) for the configuration with spin \(i\) flipped and
\[
 \delta_i F=\frac{F(\sigma_i=+1)-F(\sigma_i=-1)}2,\qquad
 LF=\sum_iq_i(\sigma)[F(\sigma^i)-F(\sigma)].
 \tag{S5}
\]
Equivalently \(L=\sum_i(E_i-I)\), where \(E_i\) conditions on all other spins. Each site has update-clock rate one, including updates that retain its spin. Detailed balance follows from the two-point conditional law.

The associated Dirichlet form is
\[
 \mathcal E(F,H)
 =\langle F,-LH\rangle_\mu
 =\frac12\mathbb E_\mu\sum_iq_i\Delta_iF\,\Delta_iH
 =\sum_i\mathbb E_\mu[v_i\delta_iF\,\delta_iH].
 \tag{S6}
\]
Here \(\Delta_iF=F(\sigma^i)-F(\sigma)=-2\sigma_i\delta_iF\). In particular
\[
 -L\sigma_i=\sigma_i-m_i,\qquad
 \mathbb E[(\sigma_i-m_i)F]=\mathbb E[v_i\delta_iF].
 \tag{S7}
\]

The semigroup \(P_t=e^{tL}\) preserves increasing functions. To prove this, use the same update site, time and uniform random number in two ordered configurations. The probability \((1+m_i)/2\) of updating to plus increases in every other spin because all \(J_{ij}\ge0\). The ordering is preserved at each update. Therefore
\[
 \delta_iP_t\sigma_j\ge0,\qquad
 \delta_iP_tY\ge0
 \quad\text{when all }a_j\ge0.
 \tag{S8}
\]
No high-temperature contraction is used.

For \(\mathbb EY=0\), \(\mathbb EY^2=1\), the finite-graph Poisson solution
\[
 F_Y=\int_0^\infty P_tY\,dt,\qquad -LF_Y=Y
 \tag{S9}
\]
exists because the finite irreducible reversible chain has a positive spectral gap. Its mean is zero. Its gradients are nonnegative by (S8). Define
\[
 T_i=a_i(1-\sigma_i m_i)\delta_iF_Y,\qquad
 T_f=\sum_iT_i.
 \tag{S10}
\]
All \(T_i\ge0\). Conditional expectation over \(\sigma_i\), followed by (S6), gives
\[
 \mathbb ET_i
 =a_i\mathbb E[v_i\delta_iF_Y]
 =a_i\mathbb E[\sigma_iY]
 =a_i(Ga)_i,\qquad \mathbb ET_f=1.
 \tag{S11}
\]
The variance normalization makes \(T_f\,d\mu\) a probability law.

The factor \(1-\sigma_i m_i\) in (S10) cannot be replaced pointwise by \(v_i\). Only its expectation against a function independent of \(\sigma_i\) can be replaced. The edge-reversal argument below needs the first factor.

## 3. Time and source marks

Define
\[
 \boxed{\quad
 \mathbb Q_f(d\sigma,I=i,J=j,\mathcal T\in dt)
 =\mu(d\sigma)\,
   a_i a_j(1-\sigma_i m_i)\delta_iP_t\sigma_j\,dt.
 \quad}
 \tag{S12}
\]
It is nonnegative by (S8). To compute its mass, set
\(C_{ij}(t)=\langle\sigma_i,P_t\sigma_j\rangle_\mu\). Then
\[
 -C'_{ij}(t)
 =\langle -L\sigma_i,P_t\sigma_j\rangle_\mu
 =\mathbb E[v_i\delta_iP_t\sigma_j].
 \tag{S13}
\]
Since \(P_t\sigma_j\to0\) in \(L^2(\mu)\),
\[
 \int_0^\infty \mathbb E[v_i\delta_iP_t\sigma_j]\,dt=G(i,j).
 \tag{S14}
\]
Conditional averaging replaces the factor in (S12) by \(v_i\). Integrating proves (S1); summing \(i,j\) gives total mass one. Summing the marks and time at fixed \(\sigma\) gives (S10). The first-mark marginal is
\[
 \mathbb Q_f(I=i)=a_i(Ga)_i.
 \tag{S15}
\]

If the original random-current source-pair law is also introduced with weights \(a_i a_jG(i,j)\), its endpoint marginal agrees with (S1). One may couple the endpoint labels using this equality. It does not identify the current record with a heat-bath history or compare current-intersection probabilities with \(\mathcal T\).

The law (S12) has an exact flip symmetry, with \(i,j,t\) held fixed:
\[
 (\sigma,i,j,t)\longmapsto(\sigma^i,i,j,t).
 \tag{S16}
\]
Indeed, \(\delta_iP_t\sigma_j\) is independent of \(\sigma_i\), and detailed balance says
\(\mu(\sigma)(1-\sigma_i m_i)=\mu(\sigma^i)(1+\sigma_i m_i)\).
This observation is valid also when some \(a_i=0\); those marks simply have zero mass.

## 4. Single-flip interpolation and fourth deficit

Take \((\widehat\sigma,I,J,\mathcal T)\) with law (S12), independently \(U\) uniform on \([0,1]\), and put
\[
 \widetilde Y=Y(\widehat\sigma),\qquad
 Y^\star=(1-U)Y(\widehat\sigma)+U Y(\widehat\sigma^I).
 \tag{S17}
\]
For \(g\in C^1(\mathbb R)\), the segment integral and (S6) imply
\[
\begin{aligned}
 \mathbb E_{\mathbb Q_f,U}g'(Y^\star)
 &=\frac12\mathbb E_\mu\sum_iq_i
       \Delta_iF_Y\,\Delta_i g(Y)\\
 &=\mathcal E(F_Y,g(Y))
 =\mathbb E_\mu[Yg(Y)].
\end{aligned}
 \tag{S18}
\]
On a finite graph every smooth function is bounded on the relevant compact interval; one may alternatively require bounded \(g,g'\). Thus \(Y^\star\) has the classical variance-one zero-bias law of \(Y\). This terminology and the Gaussian fixed-point characterization are inherited from Goldstein–Reinert, not introduced here.

Let
\[
 B_f:=\sum_i a_i^3(Ga)_i=\mathbb E_{\mathbb Q_f}a_I^2.
 \tag{S19}
\]
By (S15) and normalization,
\[
 0\le B_f\le\|a\|_\infty^2.
 \tag{S20}
\]
The flip symmetry gives equal second moments for the two endpoints of (S17). Integrating its squared value in \(U\) yields
\[
 \mathbb E(Y^\star)^2
 =\mathbb E_\mu[T_fY^2]-\frac23B_f.
 \tag{S21}
\]
Taking \(g(y)=y^3/3\) in (S18) gives
\(\mathbb E(Y^\star)^2=\mathbb EY^4/3\). Consequently
\[
 \mathbb EY^4=3\mathbb E[T_fY^2]-2B_f.
 \tag{S22}
\]
Since \(\mathbb ET_f=\mathbb EY^2=1\), this is (S2).

There are useful direct error bounds. If \(\nu_f\) denotes the law of \(\widetilde Y\), then
\[
 W_2\bigl(\nu_f,\mathcal L(Y^\star)\bigr)^2
 \le\mathbb E(Y^\star-\widetilde Y)^2
 =\frac43B_f.
 \tag{S23}
\]
For \(g'\) Lipschitz,
\[
 \left|\mathbb E[Yg(Y)]-\mathbb E[T_fg'(Y)]\right|
 \le \|g''\|_\infty\mathbb E_{\mathbb Q_f}a_I
 \le\|g''\|_\infty\|a\|_\infty.
 \tag{S24}
\]
This follows by integrating the distance along the segment, whose expected distance from its first endpoint is \(a_I\). It does not assert that \(T_f\) itself is close to one.

Because \(D_f\ge0\) for the positive-source Lee–Yang class,
\[
 \int y^2\,d\nu_f(y)=1-\frac{D_f-2B_f}{3}
 \le1+\frac23\|a\|_\infty^2.
 \tag{S25}
\]
Comparison of second-moment square roots under any coupling gives
\[
 \boxed{\quad
 W_2\bigl(\mathcal L(Y),\nu_f\bigr)
 \ge\frac{(D_f-2B_f)_+}{6}.
 \quad}
 \tag{S26}
\]
If \(D_f>2B_f\), the square root in (S25) is at most one and
\(1-\sqrt{1-(D_f-2B_f)/3}\ge(D_f-2B_f)/6\).
Otherwise (S26) is the zero lower bound. No assertion about the sign of an inverse covariance matrix is used.

## 5. Direct construction in the specified infinite critical state

Let now \(\mu=\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\). This is the unique critical Gibbs state by the established critical-continuity theorem of Aizenman–Duminil-Copin–Sidoravicius for the nearest-neighbor three-dimensional model. In particular it is tail trivial and spin-flip invariant.

Here is the functional-analytic setup, to distinguish it from an assumed infinite Poisson inverse. On \(L^2(\mu)\), each \(E_i\) is an orthogonal projection and
\[
 \mathcal E(F,F)=\sum_i\|(I-E_i)F\|_2^2
 =\sum_i\mathbb E[v_i(\delta_iF)^2].
 \tag{S27}
\]
Use the domain where this sum is finite. This is a closed densely defined nonnegative form: completeness follows from completeness in \(L^2\) and Fatou for the sum of the bounded projection forms. Local functions give a dense domain. Normal contractions decrease every conditional variance, so its associated self-adjoint semigroup is Markov. Finite sums of the heat-bath generators converge to it by monotone convergence of nonnegative closed forms. Each finite-update semigroup preserves increasing functions by the coupling in §2. Positivity of the discrete gradients passes to the strong limit. Finite energy,
\[
 v_i\ge v_*=\operatorname{sech}^2(6\beta_c)>0,
 \tag{S28}
\]
makes \(\delta_i\) a bounded map from \(L^2(\mu)\) to \(L^2(\mu)\), as is also immediate from (S27) for one site.

The kernel of this generator consists of constants. A zero-energy function is unchanged by every single-site update. Finite energy then makes it unchanged by every finite spin modification and hence measurable outside every finite set. Tail triviality makes it constant. The spectral theorem therefore gives
\[
 P_tF\longrightarrow\mathbb EF\quad\text{in }L^2(\mu).
 \tag{S29}
\]
This establishes the only long-time limit used in (S14); it supplies no mixing rate.

For each coordinate spin, the form identity against every form-domain test function gives \(-L\sigma_i=\sigma_i-m_i\), so \(\sigma_i\) belongs to the generator domain. Let \(a_i\ge0\), \(\sum_i a_i<\infty\), and normalize \(Y=\sum_i a_i\sigma_i\) to variance one. Finite partial sums of \(Y\) and their generators converge uniformly, because \(|\sigma_i-m_i|\le2\). Closedness of the generator therefore places \(Y\) in its domain, with \(-LY=\sum_i a_i(\sigma_i-m_i)\). Both sums are bounded at this fixed source.

Equations (S13)–(S14) now follow directly using \(\sigma_i\) in the generator domain and (S29). Their integrands are nonnegative. Define
\[
 u_i^{(a)}=\int_0^\infty\delta_iP_tY\,dt
          =\sum_j a_j\int_0^\infty\delta_iP_t\sigma_j\,dt.
 \tag{S30}
\]
Both equalities are in the nonnegative-integral sense. Tonelli and (S14) give
\[
 \mathbb E[v_i u_i^{(a)}]=(Ga)_i\le\sum_j a_j<\infty.
 \tag{S31}
\]
By (S28), every \(u_i^{(a)}\) is finite almost surely. This does not claim that
\(\int_0^\infty P_tY\,dt\) is an \(L^2\) function.

Define \(T_i=a_i(1-\sigma_i m_i)u_i^{(a)}\).
Tonelli and (S31) give \(\sum_i\mathbb ET_i=1\), so \(T_f=\sum_iT_i\) is finite almost surely and integrable. The density (S12) is a probability law on the countable marks, finite positive time, and the original configuration space. In particular no mass at \(\mathcal T=\infty\) is introduced.

For (S18), integrate
\[
 -\frac d{dt}\langle P_tY,g(Y)\rangle
 =\mathcal E(P_tY,g(Y))
\]
first over a finite time interval. For Lipschitz \(g\), one has \(|\delta_i g(Y)|\le a_i\operatorname{Lip}(g)\), and the absolute-integrability bound is
\[
 \int_0^\infty\sum_i\mathbb E\!
 [v_i\,|\delta_iP_tY\,\delta_i g(Y)|]\,dt
 \le\operatorname{Lip}(g)\sum_i a_i(Ga)_i
 =\operatorname{Lip}(g).
\]
Equation (S29) removes the terminal term. At this fixed \(\ell^1\) source \(Y\) is bounded, so polynomial \(g\)'s can be restricted to its deterministic range. This proves (S18) and therefore (S1)–(S26) in the actual infinite state.

The argument uses the standard representation theorem and monotone-convergence theorem for closed nonnegative forms. It does not identify the auxiliary heat-bath time with a Euclidean field coordinate, and it proves no OS or conformal statement.

## 6. The exact time budget at critical scales

Set \(\rho_f(t)=\langle Y,P_tY\rangle_\mu\).
Summing (S13) gives the probability density \(-\rho_f'(t)\), so
\[
 \mathbb Q_f(\mathcal T>t)=\rho_f(t).
 \tag{S32}
\]
The spectral theorem represents \(\rho_f(t)=\int e^{-\lambda t}\,d\zeta_f(\lambda)\), where \(\zeta_f\) is a probability measure on \((0,\infty)\). The possible absence of a positive spectral gap is harmless. Its first spectral moment is
\[
 \int\lambda\,d\zeta_f(\lambda)=\mathcal E(Y,Y)
 =\sum_i a_i^2\mathbb Ev_i.
 \tag{S33}
\]
Jensen proves \(\rho_f(t)\ge e^{-t\mathcal E(Y,Y)}\), giving (S3), and also
\[
 \mathbb E_{\mathbb Q_f}\mathcal T
 =\int\lambda^{-1}\,d\zeta_f(\lambda)
 \ge\frac1{\mathcal E(Y,Y)}.
 \tag{S34}
\]
The left side is allowed to be infinite.

For the required original state define, at every real \(N\ge1\),
\[
 w_N(x)=e^{-|x|^2/(2N^2)},\quad
 V_N=\mathbb E\left(\sum_xw_N(x)\sigma_x\right)^2,\quad
 a_{N,x}=w_N(x)/\sqrt{V_N},\quad
 \chi_R=\sum_{|z|_\infty\le R}G(z).
 \tag{S35}
\]
The source is Schwartz, nonnegative and not zero. Put \(R=\lfloor N\rfloor\). In the variance sum keep \(x\in[-R,R]^3\) and \(y=x+z\), \(z\in[-R,R]^3\). Then both weights are bounded below by fixed positive constants, because \(|x|_\infty\le R\), \(|y|_\infty\le2R\) and \(R\le N\). Hence
\[
 V_N\ge c R^3\chi_R,\qquad
 \sum_xw_N(x)^2\le C N^3.
 \tag{S36}
\]
Since \(N/R\le2\),
\[
 \sum_xa_{N,x}^2\le C/\chi_R,\qquad
 \|a_N\|_\infty^2=1/V_N\le C/(N^3\chi_R).
 \tag{S37}
\]
The established critical susceptibility divergence gives \(\chi_R\to\infty\). One way to verify its applicability is the Ising finite-size criterion in Duminil-Copin–Tassion: at \(\beta_c\), every finite set containing the origin has boundary quantity at least one. For nested nearest-neighbor graph-distance balls, summing those boundary quantities forces divergence of the infinite-volume two-point sum. Critical uniqueness identifies its state with the free state used here. This is an imported sharpness consequence, not a newly proved critical estimate.

It follows at all real scales that
\[
 \boxed{\quad
 \mathbb Q_{f_N}(\mathcal T\le t_N)\le C\,t_N/\chi_R\to0
 \quad\text{if }t_N=o(\chi_R).
 \quad}
 \tag{S38}
\]
Equivalently, for the nonnegative truncated response
\[
 T_{f_N}^{\le t}
 =\sum_i a_{N,i}(1-\sigma_i m_i)
       \int_0^t\delta_iP_sY_N\,ds,
\]
\[
 0\le T_{f_N}^{\le t}\le T_{f_N},\qquad
 \mathbb E T_{f_N}^{\le t_N}\to0,\qquad
 \mathbb E T_{f_N}=1.
 \tag{S39}
\]
This is a concrete failure of bounded-time response truncation in the original critical model. It does not exclude a useful renormalized long-time description.

## 7. What would close the non-Gaussian part

By (S2) and (S37), for the original source family
\[
 D_N=-3\operatorname{Cov}(T_{f_N},Y_N^2)
      +O((N^3\chi_R)^{-1}).
 \tag{S40}
\]
Thus proving
\[
 \limsup_{N\to\infty}\operatorname{Cov}(T_{f_N},Y_N^2)<0
 \tag{S41}
\]
would prove a uniform positive fourth deficit. No bound (S41) is proved.

A transport formulation is equivalent at the level of zero-deficit subsequences. For any sequence of positive variance-one Ising sources with \(\|a\|_\infty\to0\),
\[
 D_f\to0
 \quad\Longleftrightarrow\quad
 W_2(\mathcal L(Y),\nu_f)\to0.
 \tag{S42}
\]
For the forward implication, the actual symmetric Lee–Yang product from the retained batch-001 proof has \(g+\sum p_j=1\) and \(\sum p_j^2=D_f/3\). On each fixed complex disk its logarithm converges to \(z^2/2\), since \(\max p_j\le\sqrt{D_f/3}\) and the logarithmic remainder is \(O(D_f|z|^4)\). This proves convergence to a variance-one Gaussian, including all moments. The zero-bias moments
\(\mathbb E(Y^\star)^k=\mathbb EY^{k+2}/(k+1)\), together with the Gaussian moment bounds, imply Gaussian convergence in \(W_2\) for \(Y^\star\). For clarity, these bounds follow coefficient by coefficient from the nonnegative-coefficient product: \(1+p_jz^2/2\) is coefficientwise bounded by \(\exp(p_jz^2/2)\), so \(\mathbb EY^{2k}\le(2k-1)!!\). The corresponding zero-bias even moments have the same Gaussian bounds; moment determinacy and convergence of second moments then give the stated \(W_2\) convergence. Equation (S23) transfers this to \(\nu_f\), and the triangle inequality proves the forward implication. For the reverse implication, (S26) gives
\[
 D_f\le6W_2(\mathcal L(Y),\nu_f)+2\|a\|_\infty^2.
\]
The Lee–Yang fourth-moment characterization and zero-bias fixed-point principle are inherited results; the specific positive response weight and its unchanged source-pair marginal are the interface provided here.

Neither positivity nor (S38) proves (S41). In fact replacing the generator by \(cL\) multiplies its rates by \(c\), divides its Poisson gradients by \(c\), and leaves \(T_f\), \(\nu_f\), and \(D_f\) unchanged while rescaling the selected time. The microscopic clock was fixed explicitly in (S5), but a time-budget estimate alone cannot determine the fourth deficit.

The unknown pure-power normalization, uniqueness for the complete mesh, full moment convergence of the spin field, off-diagonal regularity, and special conformal covariance remain separate obligations.

## 8. Sources and comparison scope

1. **Goldstein–Reinert**, *Stein's method and the zero bias transformation with application to simple random sampling*, Ann. Appl. Probab. 7 (1997), 935–952. [Author PDF](https://dornsife.usc.edu/larry-goldstein/wp-content/uploads/sites/221/2023/06/zertr.pdf); [arXiv record](https://arxiv.org/abs/math/0510619). Inspected Definition 1.1 and Lemma 2.1, including the fixed-point, moment and interpolation statements and their proofs. These establish provenance; (S18)–(S23) have their complete direct proof above.
2. **Bresler–Nagaraj**, *Stein's method for stationary distributions of Markov chains and application to Ising models*, [arXiv:1712.05743v3](https://arxiv.org/pdf/1712.05743), Ann. Appl. Probab. 29 (2019), 3230–3265, DOI 10.1214/19-AAP1479. Inspected §2.2 (Poisson equation and principal solution), §2.3 and §5.1 (heat bath and monotone coupling). The principal-solution and coupling method are antecedents. No fast-mixing, expander or Curie–Weiss estimate is imported at criticality.
3. **Aizenman–Duminil-Copin–Sidoravicius**, [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3), Theorem 1.2 and Corollaries 1.4–1.5, previously checked in batch 001. Used for critical uniqueness and hence tail triviality in the specified nearest-neighbor \(d=3\) state.
4. **Duminil-Copin–Tassion**, [arXiv:1502.03050v3](https://arxiv.org/pdf/1502.03050), §2.2, item 4 and Proposition 2.2, statement and complete short proof. This asserts divergence in the plus state. The previously checked critical uniqueness identifies it with the prescribed free state. No quantitative susceptibility exponent is imported.
5. The complete own-unit [quadratic-source proof](zero-spectrum.md) supplies the actual Lee–Yang product, its normalization and fourth-deficit identity. No new claim is made for the fourth-moment characterization.
6. Pinned peer [review-dlr-score-stein-and-sources.md](https://github.com/TheorySwampland/ising-model/blob/3af321246c5c24f3961748deda8c5d8b2675df69/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-dlr-score-stein-and-sources.md) was inspected for the exact local score calculus and its §4–§7 coefficient and limit. That coefficient is a bounded local average for a score field. The present \(T_f\) uses long-time gradients of the spin source. Their local even-observable self-averaging estimate is not applied to this nonlocal weight.
7. Pinned peer [positive-potential-resolvents-and-markov-boundary.md](https://github.com/TheorySwampland/ising-model/blob/3af321246c5c24f3961748deda8c5d8b2675df69/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/positive-potential-resolvents-and-markov-boundary.md), §5, gives an exact mixed-field MTP2 counterexample. The initial root candidate “MTP2 implies inverse-covariance M-matrix” was not adopted. Its zero-field generalization remains undecided here. Sokal's [1982 paper](https://www.numdam.org/item/AIHPA_1982__37_4_317_0.pdf), §5.1a p.374, already posed the inverse-propagator sign question; Lauritzen–Uhler–Zwiernik [arXiv:1905.00516v1](https://arxiv.org/pdf/1905.00516v1), Proposition 5.3, proves a zero-field cycle case. These were inspected to prevent an unqualified Gaussian-to-Ising transfer. Numerical searches without a sign violation are not evidence of a theorem.

The associated finite check validates the Poisson, source-pair, fourth-moment and interpolation identities on actual finite Ising graphs. It does not estimate \(\beta_c\), a critical exponent, or the macroscopic negative covariance (S41).
