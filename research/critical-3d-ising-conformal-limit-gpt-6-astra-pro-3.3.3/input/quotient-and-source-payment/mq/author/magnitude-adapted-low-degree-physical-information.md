# Magnitude-adapted low-degree information of the physical allocation quotient

Unit Ising 3.3.3. Author: new_unit_intake. Status: author candidate, independent review pending. Root posed the question of allowing observed-magnitude-dependent coefficients; root supplied no proof step for this successor. The frozen GP candidate is an explicit mathematical dependency, still under independent review when this manuscript was written. Neither GP nor the previous PAI/QPI source packets are changed.

PAI's local residual cannot simply be deleted from products: §2 gives an exact original-law control variate demonstrating that obstruction. Nevertheless, conditioning on the actual full magnitude record gives a legitimate larger class of observations. Its random conditional reliabilities admit a complete-plane high-probability envelope. Combining that envelope with GP proves vanishing information for magnitude-adapted conditional-Walsh degrees, and therefore for the linear closure of **all square-integrable functions of at most that many complete continuous quotient coordinates**. The result remains below the full posterior.

## 1. The unchanged physical kernel and the enlarged space

Keep the actual nearest-neighbor three-dimensional zero-field critical free state, its prescribed SQ, its full original Gaussian source \(X_R=\sum_xw_R(x)\sigma_x\), \(w_R(x)=e^{-|x|^2/(2R^2)}\), and \(V_R=EX_R^2\). Use independent original replicas \(\sigma,\tau\), allocation \(q=\sigma\tau\), and exactly
\[
d_R=E(XX'/V_R\mid q),\qquad m_R=E(X^2/V_R\mid q).
\tag{MQ1}
\]
At a fixed radius let \(M\) be a finite number of copied parallel planes, at arbitrary integer heights \(s_j\), with deterministic strengths \(\alpha_j\ge0\). The original precisions are
\[
r_{j,u}=\alpha_j\zeta_R(u)/\Lambda_R,\quad
\zeta_R(u)=e^{-|u|^2/(2R^2)},\quad
S_2=\sum_{j=1}^M\alpha_j^2,\quad r_*=\max_j\alpha_j/\Lambda_R.
\tag{MQ2}
\]
Here \(\Lambda_R\) is the actual complete-Gaussian plane covariance norm, not a profile-dependent replacement chosen after observation. Retain PAI's entire quotient
\[
Z_i=(a_i,a'_i,\xi_i)
=(|Y_i|,|Y'_i|,\operatorname{sgn}Y_i\operatorname{sgn}Y'_i),\qquad
Y_i=\sqrt{r_i}\sigma_{x_i}+N_i,\quad Y'_i=\sqrt{r_i}\tau_{x_i}+N'_i.
\tag{MQ3}
\]
Copied physical sites may coincide. All copied noises and the two original replicas retain their original independence.

Write \(\mathcal M=(a_i,a'_i)_i\) for the **whole countable magnitude record**. For each coordinate the density of \(|N+\sqrt r\,\sigma|\) is independent of the latent sign. Conditional on both whole spin fields the magnitude law is consequently the same product measure, so \(\mathcal M\) is independent of \((\sigma,\tau)\), and its copied coordinate pairs are mutually independent. This statement includes repeated physical sites.

For fixed magnitudes define
\[
\theta_i(\mathcal M)=\tanh(\sqrt{r_i}a_i)\tanh(\sqrt{r_i}a'_i),\qquad
e_i(\mathcal M)=\theta_i(\mathcal M)^2.
\tag{MQ4}
\]
Directly dividing the two Gaussian densities gives
\(E(\operatorname{sgn}Y_i\mid a_i,\sigma)=\sigma_{x_i}\tanh(\sqrt{r_i}a_i)\).
The two replicas and copied noises therefore give the genuine conditional kernel
\[
\mathbb P(\xi_I=\varepsilon\mid\mathcal M,q)
=\prod_{i\in I}\frac{1+\varepsilon_i\theta_i(\mathcal M)q_{x_i}}2
\quad\text{for every finite }I.
\tag{MQ5}
\]
The original allocation law conditional on \(\mathcal M\) is unchanged. Thus the conditional variables \(U_i=\xi_i\) satisfy GP2 with the random reliabilities \(e_i(\mathcal M)\). These are not the deterministic unconditional reliabilities \(\bar e_i=ET_i^2\) from PAI. Positive finite \(r_i\) gives \(0<e_i(\mathcal M)<1\) almost surely; zero-rate signs contain only independent randomness.

Define \(\mathcal H_k^{\mathrm{mag}}\) as the closed \(L^2\) span of
\[
P=\sum_{\substack{S\subset I\\|S|\le k}}a_S(\mathcal M)\prod_{i\in S}\xi_i,
\qquad I\text{ finite},\qquad a_S\text{ bounded measurable}.
\tag{MQ6}
\]
Constants may be arbitrary bounded functions of the entire magnitude record. The closure also includes square-integrable finite polynomials with unbounded measurable coefficients: restrict to the increasing events where all their finitely many coefficients are bounded, then use dominated convergence on the polynomial itself. Dependence on independent observed plane-location metadata is allowed throughout.

This is a conditional-Walsh degree, not the old square-free degree in the unconditional local posteriors \(T_i=\theta_i\xi_i\). It includes every square-integrable \(f(Z_i:i\in I)\) with \(|I|\le k\): for bounded \(f\), its finite algebraic Walsh expansion in \(\xi_I\) has bounded coefficients depending on the local magnitudes. Truncate an arbitrary square-integrable \(f\) and pass in \(L^2\). Therefore it includes the closed linear span of all such few-coordinate functions, with arbitrary overlapping subsets. In fact MQ6 is larger because its coefficients may use all observed magnitudes.

## 2. A source-free residual can still improve a multicoordinate estimator

This calculation explains why PAI's additive residual argument did not already prove the extension. Take two distinct positive-rate copied coordinates \(i,j\), possibly at the same physical site, and put
\[
T_i=\theta_i\xi_i,\quad \bar e_i=ET_i^2,\quad
H_i=T_i^2-\bar e_i=e_i(\mathcal M)-\bar e_i,\quad
v_i=\operatorname{Var}(e_i(\mathcal M)),\quad c_{ij}=G(x_i,x_j)^2.
\tag{MQ7}
\]
The ancillary \(H_i\) is independent of the entire latent spin pair and of other copied output coordinates; \(EH_i=0\). In particular
\[
E(d_RH_iT_j)=0,\qquad E(H_iT_j)=0,\qquad
E[(H_iT_j)^2]=v_i\bar e_j.
\tag{MQ8}
\]
Yet conditional expectation with MQ5 gives
\[
E[T_iH_iT_j]
=E[H_ie_i(\mathcal M)]\,\bar e_j\,E(q_{x_i}q_{x_j})
=v_i\bar e_jc_{ij}.
\tag{MQ9}
\]
For positive finite precisions \(v_i>0\). Whenever \(c_{ij}>0\), as for coinciding physical sites or neighboring sites in the prescribed ferromagnet, the covariance is strictly positive. Consequently
\[
P=T_i-c_{ij}H_iT_j,\qquad
E(d_RP)=\bar e_i\,F_R(x_i)^2/V_R,\qquad
EP^2=\bar e_i-v_i\bar e_jc_{ij}^2<\bar e_i.
\tag{MQ10}
\]
The denominator is positive: \(v_i\le\bar e_i(1-\bar e_i)\) and \(\bar e_jc_{ij}^2\le1\) imply \(EP^2\ge\bar e_i^2>0\). Thus this two-coordinate control variate strictly improves the single-\(T_i\) Rayleigh ratio when its original source covariance is positive, without changing that covariance. It is not claimed to be an exact comparison with every already optimized additive estimator.

The local residual \(H_i\) is orthogonal to all source functions and to \(T_i\), exactly as PAI requires. The product \(H_iT_j\) is not orthogonal to \(T_i\). Equivalently it uses \(T_i^2T_j-\bar e_iT_j\), excluded by QPI's square-free convention. It belongs to \(\mathcal H_1^{\mathrm{mag}}\). This is a genuine conditional-kernel mechanism, not a counterexample to the original Ising source average or to GP's stated observable class.

## 3. A global amplitude envelope with its exact probability cost

Let \(L\ge1\) and assume
\[
36L^2r_*^2\le\tfrac12.
\tag{MQ11}
\]
In particular every \(r_i\le1\). Define the event \(\mathcal G_L\), using all copied sites on the complete planes and both replicas, by
\[
a_{j,u},a'_{j,u}
\le 1+\sqrt{\,2[L+|u|^2/(4R^2)]\,}.
\tag{MQ12}
\]
For an unbiased physical spin, each magnitude has the law of \(|N+\sqrt{r_i}|\). The standard two-sided Gaussian tail with shift at most one gives
\[
\mathbb P(\mathcal G_L^c)
\le4M e^{-L}\sum_{u\in\mathbb Z^2}e^{-|u|^2/(4R^2)}
\le CMR^2e^{-L}=:\eta_{R,L},\qquad R\ge1.
\tag{MQ13}
\]
The union is countable. It is crucial that the threshold grows with transverse displacement: an unweighted uniform bound on infinitely many Gaussian magnitudes would have probability zero. Neither independence among tail events nor a modified height prior is needed for this union bound.

On \(\mathcal G_L\), use \(\tanh t\le t\), and write \(x=|u|^2/R^2\). Since
\[
[1+\sqrt{2(L+x/4)}]^2\le6(L+x/4),\qquad
e^{-x/2}(L+x/4)^2\le L^2\quad(L\ge1,x\ge0),
\]
the random reliabilities satisfy
\[
e_{j,u}(\mathcal M)\le r_{j,u}^2a_{j,u}^2(a'_{j,u})^2
\le36L^2\frac{\alpha_j^2}{\Lambda_R^2}\zeta_R(u).
\tag{MQ14}
\]
The second scalar inequality follows because
\((1+x/(4L))^2e^{-x/2}\le(1+x/4)^2e^{-x/2}\le1\); its logarithmic derivative is \(2/(4+x)-1/2\le0\).
In particular MQ11 ensures \(\sup_i e_i(\mathcal M)\le1/2\) on this event.

Set \(T_2=36L^2S_2\). The right side of MQ14 has one Gaussian weight \(\zeta_R\), whereas GP's deterministic physical reliability bound had \(\zeta_R^2\). We do **not** identify these profiles or change the source radius. Instead the same actual QT/PC estimates directly give, uniformly on \(\mathcal G_L\),
\[
A(\mathcal M)\le C_0T_2/R^2,\qquad
B(\mathcal M)\le C_0T_2^2,\qquad
\kappa(\mathcal M)\le C_0T_2/R
\tag{MQ15}
\]
for one \(C_0\ge1\) independent of heights, observer size, \(L\), and the copied list. Here \(A,B,\kappa\) use GP3 with the conditional reliabilities and original \(F_R,V_R,G\).

For the first bound use \(F_R\le\lambda_R\), \(V_R\ge cR^3\lambda_R\), \(\sum_u\zeta_R(u)\le CR^2\), and \(\Lambda_R\asymp\lambda_R/R\). For the second use the QT3 fourth-power kernel
\(C\lambda_R^4[R^{-6}(1+|u-v|_\infty)^{-6}+R^{-12}]\).
Its doubly Gaussian-weighted transverse sums are \(O(R^2)\) and \(O(R^4)\), respectively, whether the weights are \(\zeta_R\) or \(\zeta_R^2\). For the third use its squared kernel with near power three: the weighted row is at most
\(CT_2\lambda_R^2\Lambda_R^{-2}(R^{-3}+R^{-4})\).
The positive Schur weight \(\sqrt{e_i(\mathcal M)}\) gives the operator bound. These arguments include the diagonal and all coinciding physical sites. They use the original SQ and PC's complete-Gaussian calibration, without choosing a new scale subsequence.

## 4. Integrating the conditional-Walsh bound

Condition on the entire \(\mathcal M\) and the independent location metadata. On \(\mathcal G_L\), the finite proof of GP4–5 applies to the original allocation with the actual conditional BSC kernel MQ5: that proof uses only conditional independence, the two moments GP2, parity, and the original spin-source coefficients, all verified here. It needs no additional formula relating a reliability to a deterministic physical precision. The original \(d_R,m_R,F_R,V_R\) are unchanged. Repeating GP22's substitution with the directly justified MQ15 gives the finite-fiber energy bounds
\[
\begin{aligned}
D_{2p+1}
&=(8C_0k)^{(k+3)^2}R^{-2}(1+T_2)^{(p+1)^2},\quad k=2p+1,\ p\ge0,\\
E_{2p}
&=(8C_0k)^{(k+3)^2}R^{-3}(1+T_2)^{p(p+1)},\quad k=2p,\ p\ge1.
\end{aligned}
\tag{MQ16}
\]
Off \(\mathcal G_L\) we use a true source-norm bound, not an assertion that the random reliabilities remain small:
\[
E d_R^2\le E[(XX'/V_R)^2]=1,\qquad
E(m_R-1)^2\le EX^4/V_R^2-1\le2.
\tag{MQ17}
\]
The last inequality is the ordinary ferromagnetic fourth-moment Wick bound, also inherited from DL's first-root recursion. These norms conditional on \(\mathcal M\) have exactly the same values because the entire magnitude record is independent of the latent pair.

For any finite polynomial \(P\) from MQ6 and either target \(h=d_R\) or \(h=m_R-1\), the conditional projection inequality yields
\[
|E(hP\mid\mathcal M)|\le
\sqrt{b(\mathcal M)}\,\sqrt{E(P^2\mid\mathcal M)},\qquad
b=D_k\mathbf1_{\mathcal G_L}+\mathbf1_{\mathcal G_L^c}
\]
in the odd case; replace \(D_k,1\) by \(E_k,2\) in the even case. Taking expectations and applying one Cauchy–Schwarz inequality gives
\(|E(hP)|^2\le E b\,EP^2\).
No measurable choice of optimal conditional coefficients or inverse matrix is needed. Extend by Hilbert-space closure and take the variational supremum to obtain
\[
\boxed{\begin{aligned}
\|\operatorname{Proj}_{\mathcal H_{2p+1}^{\mathrm{mag}}}d_R\|_2^2
&\le D_{2p+1}+\eta_{R,L},\\
\|\operatorname{Proj}_{\mathcal H_{2p}^{\mathrm{mag}}}(m_R-1)\|_2^2
&\le E_{2p}+2\eta_{R,L}.
\end{aligned}}\tag{MQ18}
\]
Parity holds conditional on every magnitude record: reversing one replica flips every \(\xi_i\) and \(q\) while preserving \(\mathcal M\). Thus the opposite-parity portion of an arbitrary polynomial cannot improve either estimate. The projection of \(m_R-1\) on \(\mathcal H_1^{\mathrm{mag}}\) is exactly zero, including all magnitude-only functions.

This argument pays coefficients depending on **all** observed magnitudes, including selection of copied signs using those magnitudes. It does not bound those coefficients pointwise or replace them by fixed constants. The only discarded records are paid through MQ13 and the actual source norms MQ17.

## 5. Original NDT strengths and increasing few-coordinate complexity

Retain the original NDT height law and fixed per-copy strength \(\alpha>0\). PAI12 bounds its number of planes by \(M_R=O(\sqrt{\log\log(3+R)})\) on the original SQ, so \(S_2=\alpha^2M_R\). Take
\[
L_R=8\log(3+R).
\tag{MQ19}
\]
The actual \(\Lambda_R\ge c\sqrt R\) makes MQ11 true eventually. The exceptional probability is
\(\eta_{R,L_R}\le C M_R R^2(3+R)^{-8}=R^{-6+o(1)}\).
Moreover
\[
T_2=O_\alpha((\log R)^2\sqrt{\log\log R}),\qquad
\log(1+T_2)\le2\log\log R+o(\log\log R).
\tag{MQ20}
\]
Every fixed degree therefore has vanishing magnitude-adapted odd and even information, including the closure of all functions of that many full continuous quotient coordinates. Degrees may also grow. For
\[
k_R=\left\lfloor\sqrt{\frac{\log R}{\log\log R}}\right\rfloor
\tag{MQ21}
\]
use the largest matching-parity degree at most \(k_R\). The logarithm of the GP prefactor is \((1/2+o(1))\log R\). The strength factor in each line of MQ16 contributes at most \((1/2+o(1))\log R\), since its exponent is \(k_R^2/4+O(k_R)\). Thus
\[
\boxed{\quad
\|\operatorname{Proj}_{\mathcal H_{k_R}^{\mathrm{mag}}}d_R\|_2^2
\le R^{-1+o(1)},\qquad
\|\operatorname{Proj}_{\mathcal H_{k_R}^{\mathrm{mag}}}(m_R-1)\|_2^2
\le R^{-2+o(1)}.
\quad}\tag{MQ22}
\]
These exponents are weaker than GP24's constant-coefficient exponents because the global amplitude envelope has an explicitly paid logarithmic strength cost. For \(k_R=o(\sqrt{\log R/\log\log R})\), with \(k_R\to\infty\), the corresponding bounds are \(R^{-2+o(1)}\) and \(R^{-3+o(1)}\).

All estimates are uniform before averaging over the independently observed ordered height list, including repetitions and arbitrary heights. The law of that list is not reweighted or conditioned. At each radius the sources and free outer boxes are passed as in GP, then finite sign observers and coefficient closures are exhausted with the full magnitude record fixed. Only afterwards does \(R\), and its chosen finite \(k_R\), vary. The Gaussian tail union already covers the complete countable planes at that fixed radius. No unquantified exchange of an observer limit with a scale limit is used.

## 6. Attribution and remaining gap

PAI already supplies the magnitude ancillarity and the conditional BSC structure; we reconstruct their exact product/source scope in MQ4–5 rather than attributing the kernel to this successor. PAI/QPI own the earlier additive and constant-coefficient classes. GP owns the finite explicit degree constants and the retained overlap operator factor; this manuscript relies on that frozen candidate and its eventual complete review. QT/PC/DL retain all previously identified primary inputs.

The additions here are the explicit residual control-variate identity, the complete-plane Gaussian amplitude envelope, and its integration into a larger magnitude-adapted conditional-Walsh class. This pays a stated class of arbitrary few-coordinate continuous functions. It does not identify that class with the complete posterior on all coordinates, nor show that an arbitrary estimator is approximable at the displayed growing degree. The raw physical RLS recovery and the hard-allocation MP lower bounds therefore remain compatible with these upper bounds. The original non-Gaussian amplitude and conformal-limit problem are still open.

No mathematical program, numerical scan, symbolic checker or test replay was run for this proof. All derivations above are analytic. Source copying and byte hashes are metadata checks only. Existing frozen objects remain unchanged; this is a separate author packet awaiting nonauthor review.
