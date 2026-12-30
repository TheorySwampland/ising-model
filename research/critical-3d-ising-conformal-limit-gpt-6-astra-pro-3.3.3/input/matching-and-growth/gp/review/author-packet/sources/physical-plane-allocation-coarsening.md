# Physical natural-plane records and allocation-compatible information

Batch 93 adoption, 2026-10-08 UTC: frozen raw blob 2c4dab90aaa9f4d809e6d78e52a909418804ee5e; its original pending-review text below is historical. The [complete review](../../../../own93-intake/sources/work/review-physical-plane-allocation-coarsening.md) is frozen PASS with zero mandatory changes. Author: current_six_degree_continuation. Actual complete independent nonauthor reviewer: retained_profile_continuation; the older prospective root-reviewer label is preserved as historical metadata. Exact source objects and reversible adoption are recorded in [the adoption audit](../../../../own93-intake/sources/input/total-dose-and-quotient-source-audit.md).

Unit Ising 3.3.3. 2026-10-08 UTC. Author: current_six_degree_continuation. New research checkpoint PAI, version 1; independent review pending. Root assigned the direction and source locations but supplied no step of the new quotient/projection argument before this version. All older frozen manuscripts remain unchanged.

The newly read peer 3.3.6 weak-channel results act directly on the original allocation \(q=\sigma\tau\). The physical natural-plane channels in RLS/NDT act on one spin field. There is a precise common experiment after taking two independent physical replicas and a coordinatewise quotient. That quotient preserves the original allocation source and has a computable information loss. In the natural-plane normalization, its entire additive odd-source information is at most \(C R^{-2}\sum_j\alpha_j^2\), when the individual physical precisions are small. This is a proved restriction on the additive part, not an upper bound on the full nonlinear odd information.

## 1. What the complete peer sources actually establish

This intake fixes peer 3.3.6 at commit `ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2`. The following entire actual files were read: batch-08 overview282 LF; Gaussian observation GA406 and its complete review224; directional Laplace DL260 and review160; Gaussian spatial source WS210 and review104; binary observation WA377 and review196. Their exact canonical identities are in the accompanying ledger. No peer certificate was executed and no primary paper or unlisted ancestor is claimed newly read.

For two independent original zero-field replicas, full nonnegative source \(X,X'\), and \(V=EX^2\), retain
\[
 m(q)=E(X^2/V\mid q),\qquad d(q)=E(XX'/V\mid q),\qquad
 f=m+d,\quad g=m-d .
 \tag{PAI1}
\]
These are the original mean-one forced allocation densities, with
\[
 \delta=1-E(fg)=E d^2-\operatorname{Var}m .
\]
Peer GA observes \(O_i(t)=t u_iq_i+B_i(t)\). Its posterior is the actual allocation law multiplied by a finite linear field. Its operator normalization is \(D_u(G\circ G)D_u\preceq I\), and its exact odd linear lower bound is \(E d_t^2\ge tA/(1+t)\), where \(A=\sum_i u_i^2s_i^2\), \(s_i=(EX\sigma_i)^2/V\). The true deficit subtracts the common even posterior variance. GA20/28–29 leave its integrated source-weighted Hessian square unpaid. A first-moment posterior covariance bound is not that estimate.

Peer WA has a different output covariance, \(I+t(K-D_u^2)\), and an independent BSC kernel conditional on the allocation. Its exact positive coordinate derivatives still contain the actual posterior source covariance products. Its uniform even bound WA0 is unproved. Peer DL proves a deterministic directional Laplace bound with \(\sqrt A\) source factors on \(|\theta|\|v\|<1\); it does not control the whole random field or replace the actual output denominator. Peer WS proves \(w_R(i)\lambda_R\le F_R(i)\le\lambda_R\) and \(V_R\asymp R^3\lambda_R\), with a separate coefficient lower bound involving the actual truncated bubble. Its nonvanishing spatial ratio and the even bound remain separate obligations.

These are source-scope statements, not an additional independent review vote. The ordinary RLS spin record cannot simply be relabeled as any of these allocation channels.

## 2. A genuine allocation-only quotient of two physical records

Use \(w_R(x)=e^{-|x|^2/(2R^2)}\), \(X_R=\sum_xw_R(x)\sigma_x\), \(V_R=EX_R^2\), \(\lambda_R=\sum_xw_R(x)G(0,x)\), and \(F_R=G*w_R\) in the actual critical free state. At a fixed radius choose any finite list of integer heights \(s_1,\ldots,s_M\), allowing repeats, and deterministic natural strengths \(\alpha_j\ge0\). Sample two independent original spin fields \(\sigma,\tau\), and independent Gaussian noises for every observation copy. With
\[
 \zeta_R(u)=e^{-|u|^2/(2R^2)},\qquad
 \Lambda_R=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|,\qquad
 r_{j,u}=\alpha_j\zeta_R(u)/\Lambda_R ,
\]
the two physical records are
\[
 Y_{j,u}=\sqrt{r_{j,u}}\,\sigma_{(s_j,u)}+N_{j,u},\qquad
 Y'_{j,u}=\sqrt{r_{j,u}}\,\tau_{(s_j,u)}+N'_{j,u}.
 \tag{PAI2}
\]
Each marginal is precisely the existing natural-plane experiment. Both use the same ordered location metadata. Their spin fields and noises are independent; repeated copies share the corresponding physical spins.

For a copied coordinate \(\ell=(j,u)\) with physical site \(x_\ell=(s_j,u)\), take the observable
\[
 Z_\ell=(|Y_\ell|,|Y'_\ell|,
             \operatorname{sgn}Y_\ell\,\operatorname{sgn}Y'_\ell).
 \tag{PAI3}
\]
Zero outputs have probability zero; assign their signs arbitrarily. Simultaneously reversing the two latent spins and the two Gaussian outputs leaves \(Z_\ell\) unchanged. It follows directly that the conditional law of \(Z_\ell\) given \((\sigma,\tau)\) depends only on \(q_{x_\ell}=\sigma_{x_\ell}\tau_{x_\ell}\). Conditional on the full \(q\), all copied coordinates have the independent product of those two-state kernels: first condition on both spin fields, use noise independence, and note that each resulting factor has already lost its dependence on their common local orientation.

Thus \(Z\), unlike the raw paired physical output, is an allocation-only Markov kernel also for the physical source insertions \(X^2\) and \(XX'\):
\[
 E[XX'/V\mid Z]=E[d(q)\mid Z],\qquad
 E[X^2/V\mid Z]=E[m(q)\mid Z].
 \tag{PAI4}
\]
The equalities follow from conditional independence of \(Z\) and the spin fields given \(q\). They do not require an independent replacement allocation or source measure. A generic conditional distribution of the raw records given \(q\) exists too; that observation alone does not give the source-insertion conditional independence in PAI4.

The local unbiased allocation bit has posterior
\[
 T_\ell=E(q_{x_\ell}\mid Z_\ell)
 =\tanh(\sqrt{r_\ell}Y_\ell)\,
       \tanh(\sqrt{r_\ell}Y'_\ell).
 \tag{PAI5}
\]
Indeed the two local spins before observation are independent uniform signs. Their posterior means given their separate Gaussian outputs are the two hyperbolic tangents. Their product is invariant under simultaneous output reversal and hence is measurable in \(Z_\ell\), which proves the formula.

Put \(b(r)=E[\tanh^2(\sqrt r(\sqrt r\,\sigma+N))]\) in the original unbiased one-spin channel. Independence of the two local replicas gives
\[
 e_\ell:=ET_\ell^2=b(r_\ell)^2,\qquad
 E(T_\ell\mid q_{x_\ell})=e_\ell q_{x_\ell}.
 \tag{PAI6}
\]
The last equality uses the bit-flip symmetry and
\(E(T_\ell q_{x_\ell})=ET_\ell^2\).
For every finite \(r>0\), \(0<e_\ell<1\); at \(r=0\), \(T_\ell=e_\ell=0\).

The elementary one-spin filter gives the useful bound
\[
 b(r)\le \min\{r,1\},\qquad e_\ell\le r_\ell^2 .
 \tag{PAI7}
\]
To verify it without another posterior comparison theorem, run \(O(t)=t\sigma+B(t)\) with an unbiased static sign. Its posterior mean \(a_t=\tanh O(t)\) satisfies \(da_t=(1-a_t^2)dW_t\). Hence
\(\frac d{dt}Ea_t^2=E(1-a_t^2)^2\le1\), with zero initial value. The time-\(r\) endpoint is the same channel as \(\sqrt r\,\sigma+N\). The bound by one follows from \(|a_t|\le1\).

Merely taking the product of the output signs produces a less informative BSC with correlation
\[
 \eta(r)=[2\Phi(\sqrt r)-1]^2\le (2/\pi)r .
\]
The full quotient PAI3 retains the magnitudes as well and is the object used below, so the argument is not an obstruction caused only by discarding those magnitudes.

## 3. Exact optimal additive information, including repeated physical sites

All expectations here use the original allocation probability \(\mu\), the actual product kernel just constructed, and fixed location metadata. Define
\[
 c_{\ell k}=G(x_\ell,x_k)^2,\qquad
 s_\ell=F_R(x_\ell)^2/V_R,\qquad F_R=G*w_R .
\]
Copied indices are kept distinct; if their physical sites coincide then \(c_{\ell k}=1\). Replica independence gives \(E(dq_{x_\ell})=s_\ell\). Global reversal of the second replica makes \(m\) even and \(q_{x_\ell}\) odd, so \(E[(m-1)q_{x_\ell}]=0\).

Let \(\mathcal A_I\) be the closed linear span of sums of centered square-integrable functions of the individual \(Z_\ell\), for a finite copied-coordinate observer \(I\). It is larger than the span of the output bits, and allows the best nonlinear statistic of each single coordinate before adding coordinates. Write
\[
 J_{\mathrm{add},I}=\|\operatorname{Proj}_{\mathcal A_I}d\|_2^2 .
\]
If \(h_\ell(Z_\ell)\) is centered, let
\(\beta_\ell=E[q_{x_\ell}h_\ell]\).
Because its conditional kernel sees only an unbiased sign,
\(E[h_\ell\mid q]=\beta_\ell q_{x_\ell}\).
Moreover \(\beta_\ell=E[h_\ell T_\ell]\). For \(e_\ell>0\), split
\[
 h_\ell=(\beta_\ell/e_\ell)T_\ell+h_\ell^\perp .
\]
Then \(E[h_\ell^\perp\mid q]=0\). Product-kernel independence makes this remainder orthogonal to functions of all other copied coordinates, including other copies at the same physical site. It is also orthogonal to \(d(q)\) and to its own \(T_\ell\). Zero-rate coordinates have only such remainders. Consequently the best additive projection is exactly the projection onto the span of the \(T_\ell\).

Normalize \(U_\ell=T_\ell/\sqrt{e_\ell}\) on the positive-rate coordinates. PAI6 and conditional independence give
\[
 \Sigma_I:=\operatorname{Cov}(U_I)
 =D_{\sqrt e}\,c_I\,D_{\sqrt e}
    +\operatorname{diag}(1-e_\ell),\qquad
 \operatorname{Cov}(d,U_I)=(\sqrt{e_\ell}s_\ell)_{\ell\in I}.
 \tag{PAI8}
\]
The covariance \(c_I\) is positive semidefinite even with repeated rows. Since every \(e_\ell<1\), \(\Sigma_I\) is invertible. Thus
\[
 \begin{split}
 J_{\mathrm{add},I}
 &= (\sqrt e\,s)^T\Sigma_I^{-1}(\sqrt e\,s)\\
 &\le \sum_{\ell\in I}\frac{e_\ell}{1-e_\ell}s_\ell^2 .
 \end{split}\tag{PAI9}
\]
The inverse comparison has this direction because
\(\Sigma_I\succeq\operatorname{diag}(1-e_\ell)\).
The same decomposition proves
\[
 \operatorname{Proj}_{\mathcal A_I}(m-1)=0 .
 \tag{PAI10}
\]
Neither formula replaces the full posterior \(E(d\mid Z_I)\) by its additive projection. Products and other genuinely multicoordinate functions can carry additional odd and even information.

At a fixed \(R\), increase finite coordinate observers to all copies of the full planes. Conditional expectations and closed Hilbert subspaces give monotone convergence of the additive projection norms. Equation PAI9 passes by monotone convergence of its nonnegative sum, and PAI10 persists. No infinite covariance inverse is required. Denote the resulting energy by \(J_{\mathrm{add}}\).

## 4. The natural-plane cost is quadratic in physical strength

For PAI11, use the same existing SQ for
\(\Lambda_R\asymp\lambda_R/R\). The full-source bounds
\(F_R(x)\le\lambda_R\) and \(V_R\ge cR^3\lambda_R\)
are the actual Gaussian convolution/variance comparisons in WS, also used in the older plane work. If
\[
 \max_j\alpha_j/\Lambda_R\le 1/\sqrt2 ,
\]
then PAI7 gives \(e_\ell\le1/2\). Since
\(\sum_{u\in\mathbb Z^2}\zeta_R(u)^2\le CR^2\), PAI9 gives the uniform estimate
\[
 \boxed{\qquad
 J_{\mathrm{add}}
 \le 2\sum_\ell r_\ell^2s_\ell^2
 \le C\frac{\sum_{j=1}^M\alpha_j^2}{R^2}.
 \qquad}\tag{PAI11}
\]
It holds for every location list, with no restriction on normal displacement or macro-separation. It includes repeated copies and all plane coordinates. It is not a claim about all nonlinear allocation information or the native current.

For fixed per-copy \(\alpha\), same SQ gives \(\Lambda_R\ge c\sqrt R\), so the small-precision condition eventually holds. Then \(J_{\mathrm{add}}\le C\alpha^2 M/R^2\). In particular, retaining a positive additive lower bound by this route at low individual precision would require
\(\sum_j\alpha_j^2\gtrsim R^2\).
That is a necessary budget from PAI11, not a sufficient informative or deficit condition.

One can rigorously compare this with the schedule in the separately frozen NDT candidate without adopting its unreviewed output theorem. The elementary repeated-label Lebowitz sign gives
\[
 -\kappa_4(X_R)\ge2\sum_xw_R(x)^4,\qquad
 \delta_R\ge\frac{\sum_xw_R(x)^4}{V_R^2}\ge cR^{-9}.
 \tag{PAI12}
\]
The last inequality uses only \(V_R\le(\sum_xw_R(x))^2\), the Gaussian sums of orders \(R^3\), and \(R\ge1\). This deliberately weak familiar diagonal estimate is not presented as new spatial progress or as an optimized deficit bound. It shows
\[
 \left\lfloor\sqrt{\log\log(e^e/\delta_R)}\right\rfloor
 =O(\sqrt{\log\log(3+R)})=o(R^2).
\]
Therefore the additive allocation information of the quotient of the two actual physical records vanishes for that prescribed schedule, even though the existing RLS source estimator becomes accurate when its number of iid physical layer samples tends to infinity. Here the original RLS heights have probabilities \(p_R(s)=e^{-s^2/(2R^2)}/\sum_n e^{-n^2/(2R^2)}\), are independent of both spin fields and all noises, and are included as observed metadata. PAI11 is uniform in the location list, so it also bounds the average additive energy with coefficients allowed to depend on that metadata. Metadata alone has no odd or even source information. The new conclusion concerns the different information objects and exact channel cost; it does not contradict either reconstruction or the NDT output comparison.

## 5. The exact remaining interface

There is a valid transport statement, but it does not supply the missing source floor. For any genuine deleted component \(C\) and fixed location list, let \(P_C,P_0\) be the deleted and original single-spin full-record output laws. Then
\[
 d_{\rm TV}(P_C^{\otimes2},P_0^{\otimes2})
 \le2\,d_{\rm TV}(P_C,P_0).
 \tag{PAI13}
\]
The quotient is a measurable map, so its TV is no larger. These statements average under the identical original marked-current and location marginals. They require no replacement current law. But the alternative allocation prior is the genuine deleted-domain one, and its physical source functions need not equal the original \(f,g\); no identification of them is asserted.

Recovery of \(X_R\) from a physical record and of \(X_R'\) from an independent one does not say that the quotient record recovers \(d(q)\). The raw physical pair does not have the allocation-only source-insertion property PAI4; conditioning first on \(q\) and then on its physical output is not a pair of nested conditional expectations. Replacing one by the other would change the source experiment.

For the quotient, the independent coordinate kernels do retain the linear-field allocation FKG structure after observing the magnitudes: each sign product is a BSC with conditional reliability \(\tanh(\sqrt r\,|Y|)\tanh(\sqrt r\,|Y'|)\). Its magnitude metadata are independent of the latent spins and allocation. Thus the original signs used in WA remain meaningful for finite observers. This observation does not bound the full even posterior variance or the nonlinear odd remainder. PAI11 shows that the already proved odd linear-projection mechanism has vanishing budget at these physical strengths.

The outstanding possibilities are therefore explicit: prove a quantitatively different nonlinear odd/even inequality for this same quotient, pay the necessary stronger physical strengths, or construct another allocation-compatible kernel with its true source cost. Peer DL's deterministic tilted source distinction alone does none of these. The original native/odd informative lower bound and the original Ising conformal-limit problem are not solved.

All statements were derived on actual fixed-radius laws. Finite observers are completed before varying \(R\); summable-source passage uses the original uniformly convergent spin sums, as in the fully read peer source arguments and ID/RLS. The new PAI proof uses no peer numerical certificate, no all-orders cumulant sign assumption, and no post-NDT-freeze repair. The forthcoming review of NDT remains separate.

## Source links

- [GA](https://github.com/TheorySwampland/ising-model/blob/ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md).
- [DL](https://github.com/TheorySwampland/ising-model/blob/ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/allocation-directional-laplace.md).
- [WS](https://github.com/TheorySwampland/ising-model/blob/ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/weak-observation-gaussian-source.md).
- [WA](https://github.com/TheorySwampland/ising-model/blob/ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/weak-allocation-observation.md).
- [RLS](https://github.com/TheorySwampland/ising-model/blob/d9e22797bd21cd536d18bb0bf04b99bca742ecf4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/random-natural-plane-recovery-and-section-mass.md).

