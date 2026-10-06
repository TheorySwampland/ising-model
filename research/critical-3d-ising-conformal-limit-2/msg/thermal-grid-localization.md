# Thermal experiment on a sparse grid

Date: 2026-10-06. A deterministic grid of microscopic spins asymptotically retains the entire weak thermal experiment, in total variation on the full spin configuration. The result uses the actual critical free state, nearest-neighbor DLR, an unconditional energy covariance bound, and the accepted [energy exponential estimate](native-energy-independence.md). It has no Gaussian-limit premise. The complete proof passes the [fresh independent review](thermal-grid-localization-review.md).

For bounded thermal profiles in a fixed macroscopic box, the grid can contain \(O(N^2L_N)\) spins, where \(L_N\to\infty\) arbitrarily slowly. Given the observed grid, reconstruct the rest of the configuration using the original critical conditional law. This single reconstruction kernel works uniformly over the bounded profile class and a fixed small signed thermal interval. Every fixed interval of weakening is also covered. A finite-grid version for spatially decaying profiles is proved below.

## Actual state and experiment

Let \(P_c\) be the infinite-volume free, zero-field, nearest-neighbor critical Ising state on \(\mathbb Z^3\). Assume
\[
 G_c(x-y)=E_c[\sigma_x\sigma_y]\le C(1+|x-y|)^{-p},
 \qquad 1<p<\frac32,
 \qquad \chi_N=N^{3-p}.
 \tag{1}
\]
Only the upper power bound is used. Fix \(L,B<\infty\), and let \(b_N=(b_{N,e})\) be any deterministic real profile with \(|b_{N,e}|\le B\), supported on bonds whose endpoints lie in \(\Lambda_{LN}\). No smoothness, nonnegative source, source normalization, or spin scaling limit is required. The energy normalization is fixed under the coupling change:
\[
 E_N=Z_N(b_N)
 =\frac1{\chi_N}\sum_{e=uv}b_{N,e}
              [\sigma_u\sigma_v-G_c(u-v)],
 \qquad E_cE_N=0.
 \tag{2}
\]
For a real parameter \(\lambda\), set
\[
 \mathcal Z_N(\lambda)=E_c e^{\lambda E_N},
 \qquad
 dP_{N,b,\lambda}
       =\frac{e^{\lambda E_N}}{\mathcal Z_N(\lambda)}\,dP_c.
 \tag{3}
\]
This is exactly the actual free-exhaustion Gibbs state with \(K_e=\beta_c+\lambda b_{N,e}/\chi_N\). The critical centering cancels from the normalized Gibbs density. The fixed-\(N\) identification is proved in [the energy theorem](native-energy-independence.md#energy-exponential-moment), using finite-support Gibbs reweighting before the macroscopic limit.

There is a fixed \(\lambda_*>0\), depending only on the displayed profile bounds and (1), such that
\[
 \sup_{N,b,\ |\lambda|\le\lambda_*}E_c e^{2\lambda E_N}
       \le C_{L,B},
 \qquad \mathcal Z_N(\lambda)\ge1.
 \tag{4}
\]
The first inequality is the accepted two-sided energy exponential estimate, with its radius reduced to leave room for \(2\lambda\); the second is Jensen. For nonnegative \(b_N\) and \(\lambda=-t\), (4) holds uniformly for \(0\le t\le T\), for every fixed \(T<\infty\), with a constant depending on \(T\), for all sufficiently large \(N\). These changed couplings are then nonnegative. None of the estimates below uses a pointwise correlation bound in a strengthened or conditionally pinned state.

## Finite grid and conditional residual

Take an integer \(2\le\ell\le N\). The coordinate grid and its open cells are
\[
 \mathcal G_\ell
    =\{x\in\mathbb Z^3:\ x_j\in\ell\mathbb Z
                              \text{ for at least one }j\},
 \qquad
 I_k=\prod_{j=1}^3\{k_j\ell+1,\ldots,(k_j+1)\ell-1\}.
 \tag{5}
\]
Observe only the finite set
\[
 T_{N,\ell}=\mathcal G_\ell\cap\Lambda_{LN+2\ell},
 \qquad
 \mathcal F_{N,\ell}=\sigma(\sigma_x:x\in T_{N,\ell}).
 \tag{6}
\]
It has \(|T_{N,\ell}|\le C_LN^3/\ell\). Every cell touching a selected nongrid bond has its entire nearest-neighbor exterior boundary in this observed set.

Assign each selected bond with a nongrid endpoint to its unique cell \(I_k\). This is well-defined: a nearest-neighbor bond cannot connect two different open cells. Bonds with both endpoints on the grid are already observable. Write the corresponding unnormalized centered cell energy as
\[
 U_k=\sum_{e\ {\rm assigned\ to}\ I_k}
                b_{N,e}[\sigma_u\sigma_v-G_c(u-v)].
\]
Conditionally on \(\mathcal F_{N,\ell}\), the selected open-cell spin configurations are independent under \(P_c\). To see this directly in the actual infinite state, apply finite-set DLR to their finite union. Given all exterior spins, its Gibbs kernel factors over the cells and depends only on their observed boundary spins. Conditioning down to \(\mathcal F_{N,\ell}\) preserves that product kernel. The boundary colors may have either sign; no zero-field assertion inside a conditioned cell is made.

Let \(\Pi_{N,\ell}\) denote conditional expectation onto \(\mathcal F_{N,\ell}\), acting as an orthogonal projection in \(L^2(P_c)\). Conditional independence and the observable grid-grid terms give exactly
\[
 \|(I-\Pi_{N,\ell})E_N\|_2^2
 =\frac1{\chi_N^2}\sum_k E_c\operatorname{Var}_c(U_k\mid\mathcal F_{N,\ell})
 \le\frac1{\chi_N^2}\sum_k\operatorname{Var}_c(U_k).
 \tag{7}
\]
The last inequality is the law of total variance, applied separately to each original critical cell observable. This annealed step is essential: it does not apply a zero-field bond covariance inequality after arbitrary pins.

For original critical bonds \(e,f\), GKS and Lebowitz imply
\[
 0\le Q_{e,f}:=\operatorname{Cov}_c(\sigma_e,\sigma_f)
          \le C(1+|x_e-x_f|)^{-2p},
 \tag{8}
\]
where \(x_e\) is any consistently chosen endpoint of \(e\), and \(\sigma_e=\sigma_u\sigma_v\). Neighbor shifts cost only a fixed constant. The bonds assigned to a cell have diameter \(O(\ell)\), so
\[
 \sup_{e}\sum_{f\ {\rm in\ that\ cell}}Q_{e,f}
       \le C\ell^{3-2p}.
\]
Schur's bound on this unconditional covariance matrix, or \(2|b_eb_f|\le b_e^2+b_f^2\), therefore yields
\[
 \operatorname{Var}_c(U_k)
       \le C\ell^{3-2p}\sum_{e\ {\rm assigned\ to}\ I_k}b_{N,e}^2.
 \tag{9}
\]
This permits arbitrary coefficient signs. Summing (9) in (7) proves the useful profile-dependent estimate
\[
 \boxed{\quad
 \|(I-\Pi_{N,\ell})E_N\|_2^2
 \le\frac{C\ell^{3-2p}}{\chi_N^2}\sum_e b_{N,e}^2
 \le C_{L,B}\left(\frac{\ell}{N}\right)^{3-2p}.
 \quad}
 \tag{10}
\]
No lower variance bound for \(E_N\) has entered.

## Reconstruction in total variation

For a finite observed set \(T\), let
\[
 K_T(\tau,d\sigma)=P_c(d\sigma\mid\sigma_T=\tau).
\]
This is a fixed critical reconstruction kernel, independent of \(b_N\) and \(\lambda\). Finite energy gives positive probability to every assignment on \(T\); conditional probabilities are consequently well-defined without a choice on null assignments. Observing \(\sigma_T\) under \(P_{N,b,\lambda}\) and then applying \(K_T\) gives the law
\[
 d\widehat P_{N,b,\lambda,T}
 =\frac{E_c[e^{\lambda E_N}\mid\sigma_T]}
        {\mathcal Z_N(\lambda)}\,dP_c.
 \tag{11}
\]
It retains the actual perturbed grid marginal exactly. Its conditional law of the remaining spins, given the grid, is the original critical conditional law. In particular, the likelihood is the conditional expectation of the full exponential, not the exponential of the conditional mean energy.

Here is a general bound used with (10). For any centered \(E\in L^2(P)\), finite sigma-field \(\mathcal F\), \(m=E_P[E\mid\mathcal F]\), and parameter for which \(E_Pe^{2\lambda E}<\infty\), put \(Z=E_Pe^{\lambda E}\). With the convention \(\|P-Q\|_{\rm TV}=\sup_A|P(A)-Q(A)|\),
\[
 \begin{aligned}
 \left\|\frac{e^{\lambda E}}ZP
       -\frac{E_P[e^{\lambda E}\mid\mathcal F]}ZP\right\|_{\rm TV}
 &\le\frac{E_P|e^{\lambda E}-e^{\lambda m}|}{Z}\\
 &\le
 \frac{2|\lambda|}{Z}\,
       \|E-m\|_2\,(E_Pe^{2\lambda E})^{1/2}.
 \end{aligned}
 \tag{12}
\]
For the first step, subtract the \(\mathcal F\)-measurable \(e^{\lambda m}\), use \(L^1\) contraction of conditional expectation, and retain the factor \(1/2\) in total variation. For the second, use
\[
 |e^{\lambda x}-e^{\lambda y}|
       \le|\lambda||x-y|(e^{\lambda x}+e^{\lambda y}),
\]
Cauchy--Schwarz, and conditional Jensen, which gives \(E_Pe^{2\lambda m}\le E_Pe^{2\lambda E}\). The estimate holds for either sign of \(\lambda\).

Apply (12) with \(P=P_c\), \(E=E_N\), and the finite grid sigma-field. Equations (4) and (10) give the main theorem:
\[
 \boxed{\quad
 \|P_{N,b,\lambda}
       -\widehat P_{N,b,\lambda,T_{N,\ell}}\|_{\rm TV}
 \le C_{L,B}|\lambda|
          \left(\frac{\ell}{N}\right)^{(3-2p)/2},
 \qquad |\lambda|\le\lambda_* .
 \quad}
 \tag{13}
\]
The estimate is uniform over every allowed signed profile array. For nonnegative profiles it also holds uniformly on \(\lambda=-t\), \(0\le t\le T\), with \(C_{L,B,T}\), for each fixed \(T\).

This total variation has the exact conditional interpretation
\[
 \boxed{\quad
 \|P_{N,b,\lambda}-\widehat P_{N,b,\lambda,T}\|_{\rm TV}
 =
 E_{P_{N,b,\lambda}^{\,T}}
 \left[
  \|P_{N,b,\lambda}(\,\cdot\mid\sigma_T)
       -P_c(\,\cdot\mid\sigma_T)\|_{\rm TV}
 \right].
 \quad}
 \tag{14}
\]
It follows by disintegration over the common grid marginal. The averaging measure is the actual perturbed grid marginal. Thus the entire conditional bulk law, not merely a fixed smear, returns to its critical reference on average after the grid is retained.

Observing the grid is an exact deterministic operation on a full sample. Conversely, the same kernel \(K_T\) reconstructs a full sample within (13), uniformly over the thermal parameters. This gives asymptotic sufficiency of the grid for this family of actual thermal experiments. It is an existence statement for a reconstruction kernel, not a claim of an efficient sampling algorithm.

## Observation count

Write \(\alpha=(3-2p)/2>0\). Choose any \(L_N\to\infty\) with \(L_N=o(N)\), and let \(\ell_N=\lfloor N/L_N\rfloor\), eventually at least two. Then
\[
 |T_{N,\ell_N}|\le C_LN^2L_N,
 \qquad
 \sup_b\sup_{|\lambda|\le\lambda_*}
 \|P_{N,b,\lambda}-\widehat P_{N,b,\lambda,T_{N,\ell_N}}\|_{\rm TV}
          \le C_{L,B}L_N^{-\alpha}\longrightarrow0.
 \tag{15}
\]
The same conclusion holds for every fixed weakening interval with nonnegative profiles. The grid is chosen independently of the profile and parameter. Taking \(L_N=N^{o(1)}\), for example \(L_N=\log(2+N)\), gives \(N^{2+o(1)}\) observed spins in the fixed macroscopic box, a vanishing fraction of its \(O(N^3)\) spins. This does not replace the microscopic grid values by smooth plane averages.

## Decaying profile with finite observation

The extension uses the weighted exponential and stochastic-tail estimates already proved in [the energy theorem](native-energy-independence.md#weighted-energy-exponential-moment). Suppose
\[
 |b_{N,\{x,x+e_\nu\}}|
       \le B(1+|x|/N)^{-m},\qquad m>3.
 \tag{16}
\]
At fixed \(N\), the centered series (2) converges absolutely and its Gibbs tilt is the actual inhomogeneous free-exhaustion state. The same theorem gives a uniform two-sided exponential neighborhood, every fixed weakening parameter for nonnegative profiles, and, for any \(3<m_0<m\), the cutoff estimate
\[
 \|E_N-E_N^{(R)}\|_2
       \le C_{B,m,m_0}\varepsilon_R,
 \qquad
 \varepsilon_R=(1+R)^{-(m-m_0)}.
 \tag{17}
\]
Here \(b_N^{(R)}\) retains only bonds with anchor in \(\Lambda_{RN}\), and \(E_N^{(R)}\) uses the original critical centering. Constants in this section are uniform over the profile class (16). Also \(\sum_e b_{N,e}^2\le C_{B,m}N^3\).

Let \(R\ge1\), and observe the finite grid
\[
 T_{N,\ell,R}=\mathcal G_\ell\cap\Lambda_{RN+1+2\ell},
 \qquad |T_{N,\ell,R}|\le C R^3N^3/\ell.
 \tag{18}
\]
Let \(\Pi_T\) be its critical conditional-expectation projection. Applying the first bound in (10) to \(E_N^{(R)}\), and using the weighted square sum, gives a bound independent of \(R\). Since \(I-\Pi_T\) is an \(L^2\) contraction, (17) yields
\[
 \begin{aligned}
 \|(I-\Pi_T)E_N\|_2
 &\le \|(I-\Pi_T)E_N^{(R)}\|_2
          +\|E_N-E_N^{(R)}\|_2\\
 &\le C_{B,m,m_0}
       \left[\left(\frac{\ell}{N}\right)^\alpha+\varepsilon_R\right].
 \end{aligned}
 \tag{19}
\]
There is no extra volume factor in the first term. It was controlled by the original coefficient square sum, rather than the volume of the truncation box.

Use the exact projected likelihood \(E_c[e^{\lambda E_N}\mid\sigma_T]\) of the original full profile in (11), not a truncated Gibbs likelihood. The uniform weighted MGF and (12), (19) then prove
\[
 \boxed{\quad
 \|P_{N,b,\lambda}-\widehat P_{N,b,\lambda,T_{N,\ell,R}}\|_{\rm TV}
 \le C|\lambda|
       \left[\left(\frac{\ell}{N}\right)^\alpha+\varepsilon_R\right].
 \quad}
 \tag{20}
\]
The same small signed and fixed weakening ranges apply, with constants depending on the stated envelope and parameter range.

For example, put \(\ell_N=\lfloor N/L_N\rfloor\), where \(R_N,L_N\to\infty\) and both grow subpolynomially. Then the finite observation count is \(O(N^2R_N^3L_N)=N^{2+o(1)}\), while the error in (20) tends to zero. Choosing both \(R_N\) and \(L_N\) equal to \(\log(2+N)\) gives the explicit count \(O(N^2\log^4(2+N))\). At no stage is an infinite grid observed. The uniform-in-\(N\) tail passage uses the stochastic energy estimate (17), not the nonuniform deterministic sum of microscopic coefficients.

## Scope

The theorem localizes the actual likelihood for a weak thermal change onto finitely many microscopic grid spins. It does not reduce that likelihood to a function of continuum Gaussian traces or smooth grid averages. No convergence theorem for those conditional likelihood functions has been assumed.

In particular, (10) bounds only the first term in
\[
 \operatorname{Var}_c(E_N)
 =E_c\operatorname{Var}_c(E_N\mid\mathcal F_{N,\ell})
   +\operatorname{Var}_c(E_c[E_N\mid\mathcal F_{N,\ell}]).
 \tag{21}
\]
The variance of the grid conditional mean may remain nonzero. Thus the result proves neither vanishing of a bare-energy limit nor positive response of a macroscopic spin smear, and does not exclude the Gaussian branch. Its new conclusion is the parameter-independent reconstruction of the complete thermal experiment, with an explicit finite observation count and total-variation error.

The subsequent [noisy bulk-record theorem](thermal-noisy-record.md), with [independent review](thermal-noisy-record-review.md), makes this distinction sharper on the hypothetical Gaussian branch. At every fixed natural strength, the entire bounded-region Gaussian record asymptotically loses all conditional polynomial information about each finite bare-energy vector, with conditional Wasserstein convergence to its marginal law. If a positive energy variance survives, that record cannot recover the energy in \(L^2\), while the present raw grid can. The noisy-record theorem provides no uniformity as strength diverges and does not make the energy variance vanish.
