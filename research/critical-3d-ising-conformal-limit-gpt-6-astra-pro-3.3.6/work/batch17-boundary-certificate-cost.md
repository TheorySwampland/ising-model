# Susceptibility cost of the boundary response certificate

Unit: Ising 3.3.6. Batch 17. Date: 2026-10-09, UTC. Author: boundary contributor. Status: complete author manuscript, awaiting a separate nonparticipant review. The coordinator independently suggested the row comparison used in Section 3 and checked the scope of the sliding input; those contributions are development, not independent review.

## 1. Result and scope

The original zero-field, nearest-neighbor, unit-coupling critical Ising free state on the full cubic lattice is retained. The source is the same full Gaussian as in the reviewed [B16 magnetic manuscript](batch16-magnetic-crossover-boundary.md). Every source scale below is a real number. No critical exponent or power asymptotic is assumed.

For integer \(L\ge1\), let \(b_L\) be the plus-boundary center magnetization, let \(Q_L\) be the local free covariance kernel defined below, and put
\[
 \kappa_L=\sum_z Q_L(z),\qquad
 \rho_R(L)=\frac{B_{R,L}}{C_R}.
\]
The prior local magnetic upper bound and the prior Lee–Yang Jensen lower bound yield the numerical lower certificate
\[
 \mathcal D_R(L)=3H(\rho_R(L))^2\frac{q_R}{b_L^2},
 \qquad
 H(\rho)=\max_{s\ge0}\left[\frac{s}{1+s^2}-\rho s\right].
 \tag{BC1}
\]
Here \(q_R=C_R/W_R^2\), and the fourth deficit obeys \(\delta_R\ge\mathcal D_R(L)\). The new estimate controls this entire certificate family:
\[
 \boxed{\quad
 \mathcal D_R(L)\le
 C\,\frac{\chi(R)^2}{R^3}\min\left\{1,\frac RL\right\}
 \quad(R\ge R_0,\ L\in\mathbb N,\ L\ge1).
 \quad}
 \tag{BC2}
\]
The constant depends only on the fixed model and the already proved comparison constants. In particular it is independent of \(R\) and \(L\).

The estimate has two consequences for the pending bridge. First,
\[
 \sup_{L\ge1}\mathcal D_R(L)\le C\,\frac{\chi(R)^2}{R^3}.
 \tag{BC3}
\]
Optimizing the radius separately at every source field, or averaging valid affine upper bounds over radii, cannot improve this supremum within this family. If the original susceptibility had a sequence \(R_j\to\infty\) with \(\chi(R_j)=o(R_j^{3/2})\), the entire optimized certificate would tend to zero along it. This is a conditional obstruction to this particular method; no such sequence is asserted to exist.

Second, for each fixed \(0<\gamma<1\), the B16 retained covariance radius satisfies
\[
 \boxed{\quad
 \kappa_{L_R(\gamma)}\asymp_\gamma
 \chi(L_R(\gamma))\asymp_\gamma\chi(R).
 \quad}
 \tag{BC4}
\]
Consequently its pending boundary amplitude has the unconditional lower bound
\[
 \boxed{\quad
 A_R(\eta)=\frac{W_Rb_{L_R(\eta/2)}}{\sqrt{C_R}}
 \ge c_\eta\,\frac{R^{3/2}}{\chi(R)}
 \quad(0<\eta<1).
 \quad}
 \tag{BC5}
\]
All comparisons in BC4–BC5 hold for every sufficiently large real \(R\), with the starting scale allowed to depend on the displayed fixed fraction.

BC2 is an upper bound on the explicit lower certificate, not an upper bound on the actual fourth deficit. It does not prove Gaussianity, a failure of non-Gaussianity, or an upper bound for every possible boundary argument. In particular it does not bound certificates that retain the actual nonlinear plus-box response, or the sharper source and slope specific to a realized free domain. The boundary amplitude upper bound sought in B16 remains unproved. The useful replacement established here is a precise necessary susceptibility cost for the complete common-radius affine certificate, together with an identification of its retained radius as an inverse susceptibility level.

## 2. Exact quantity and adopted input

Write
\[
 G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\mathrm f},
 \qquad
 \chi(t)=\sum_{\|z\|_\infty\le\lfloor t\rfloor}G(z),
 \qquad
 \Lambda_L=[-L,L]^3\cap\mathbb Z^3.
\]
The field parameter multiplies the magnetic observable directly in the Gibbs exponent; no additional factor \(\beta_c\) is hidden in it. For real \(R\ge1\),
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 W_R=\sum_xw_R(x),\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 C_R=E X_R^2,\quad q_R=\frac{C_R}{W_R^2},
\]
\[
 \delta_R=\frac{3C_R^2-E X_R^4}{2C_R^2},
 \qquad M_R(h)=\frac{d}{dh}\log E e^{hX_R}.
 \tag{BC6}
\]
At fixed \(R\), the source is absolutely summable and \(X_R\) is bounded. All displayed source sums retain its full tail.

The local comparison quantities are
\[
 b_L=\langle\sigma_0\rangle_{\Lambda_L,\beta_c,0}^{+}>0,\qquad
 Q_L(z)=\mathbf1_{\Lambda_L}(z)
       \langle\sigma_0\sigma_z\rangle_{\Lambda_L,\beta_c,0}^{\mathrm f},
\]
\[
 \kappa_L=\sum_z Q_L(z),\qquad
 B_{R,L}=\sum_{x,y}w_R(x)w_R(y)Q_L(y-x).
 \tag{BC7}
\]
The plus boundary uses the original nearest-neighbor couplings to exterior spins fixed at plus. The finite free kernel is a comparison coefficient. It does not change the law defining \(X_R,C_R,\delta_R\).

The following are adopted, credited inputs.

1. The reviewed Gaussian source comparison gives
\[
 W_R\asymp R^3,\qquad C_R\asymp R^3\chi(R),
 \qquad q_R\asymp\frac{\chi(R)}{R^3}.
 \tag{BC8}
\]
2. The original same-domain variance retention from SD/MR, used in B16 MC25, gives a constant \(K_0\) such that, for integer \(n\ge8R\),
\[
 C_{\Lambda_{n-1},R}
 \ge E^\varnothing C_{S_n,R}
 \ge(1-K_0R/n)C_R,
 \qquad
 B_{R,2n}\ge C_{\Lambda_{n-1},R}.
 \tag{BC9}
\]
Here \(C_{S,R}\) is the variance of \(\sum_{x\in S}w_R(x)\sigma_x\) in the ordinary induced free Ising law on \(S\), and \(S_n\subset\Lambda_{n-1}\) is the original one-vacuum-current domain. No alternate current law is introduced.
3. At the fixed critical inverse temperature, the sliding infrared estimate gives
\[
 \chi(t)\le K_{\rm sl}(t/r)^2\chi(r)
 \quad(t\ge r\ge1).
 \tag{BC10}
\]
An enlarged constant handles real radii and their integer floors. This is a relative estimate at arbitrary scale ratios, not a consequence of the absolute upper bound \(\chi(t)\le C(t+1)^2\) alone.
4. If \(m_c(h)\) is the homogeneous infinite-volume critical magnetization at positive dimensionless field \(h\), there exist \(c_0,h_0>0\) with
\[
 m_c(h)\ge c_0h^{1/3}\quad(0<h\le h_0).
 \tag{BC11}
\]
Only this small-field lower bound is used.
5. The complete B16 proof and its designated complete review establish
\[
 \frac{C_Rh}{1+\delta_R C_Rh^2/3}
 \le M_R(h)\le W_Rb_L+hB_{R,L}\quad(h\ge0).
 \tag{BC12}
\]
Their exact optimizer is BC1. The local envelope and its optimizer retain the earlier attribution to Ising 3.3.9.

The source for BC10 is Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Theorem 5.6, (5.24). Its hypotheses are nearest-neighbor ferromagnetic Ising in \(d>2\), at \(\beta\le\beta_c\), for all \(L\ge\ell\ge1\). Its \(\chi_L\) is the infinite homogeneous covariance truncated in space, not \(\kappa_L\). The factor \(1/\beta\) is absorbed at the fixed \(\beta_c>0\). The known scale-normalization problem in the intermediate printed (5.35) is not imported. The complete reconstruction in [GO, Section 2](batch11-spatial-global-observers.md), and its [complete independent review](../msg/batch11-spatial-global-review.md), were read for the exact normalization and critical free-state passage. In that reconstruction the change \(q=(L/\ell)p\) is made before multiplication by \(L^d\); the resulting estimate is \(\widetilde\chi_L\le C(L/\ell)^2(\widetilde\chi_\ell+C/\beta)\), with the additive term absorbed by \(\widetilde\chi_\ell\ge1\). No finite free susceptibility is substituted into that theorem.

BC11 is the standard critical lower magnetic response already adopted in B16, with its small-field convention checked against Duminil-Copin–Tassion, [arXiv:1502.03050v3](https://arxiv.org/html/1502.03050v3), Proposition 2.3 and the complete Section 2.6 argument. It supplies no magnetic upper bound. No new proof of either primary theorem is claimed here.

Free-volume monotonicity gives \(0\le Q_L\le G\), \(\kappa_L\le\chi(L)\), and \(B_{R,L}\uparrow C_R\). In fact
\[
 0<B_{R,L}<C_R\quad\text{for every finite }L.
 \tag{BC13}
\]
For strictness, choose a displacement outside \(\Lambda_L\). Its Gaussian convolution weight is positive and \(G(z)>0\), as follows by retaining a finite nearest-neighbor path with positive couplings and applying GKS. This strictly positive contribution is absent from \(Q_L\), while all differences are nonnegative. Thus BC1 is defined for every finite radius.

## 3. Free center susceptibility

**Proposition 1.** There is a fixed \(c_\kappa>0\) such that
\[
 c_\kappa\chi(L)\le\kappa_L\le\chi(L)
 \quad(L\in\mathbb N,\ L\ge1).
 \tag{BC14}
\]
In particular,
\[
 \kappa_{L+1}\le K_\kappa\kappa_L
 \quad(L\ge1)
 \tag{BC15}
\]
for a fixed constant \(K_\kappa\).

**Proof.** The upper comparison follows from free-volume monotonicity. Fix once and for all an integer \(K\ge\max\{8,2K_0\}\). For all sufficiently large integer \(L\), put
\[
 n=\lfloor L/2\rfloor,\qquad R=n/K.
\]
Then \(R\ge1\), \(n\ge8R\), and BC9 gives
\[
 C_{\Lambda_{n-1},R}\ge\frac12 C_R.
 \tag{BC16}
\]
For every \(x\in\Lambda_{n-1}\), the translated domain satisfies
\[
 \Lambda_{n-1}-x\subset\Lambda_{2n-2}\subset\Lambda_L.
\]
Translation invariance and finite free-volume monotonicity therefore give, for \(x,y\in\Lambda_{n-1}\),
\[
 \langle\sigma_x\sigma_y\rangle_{\Lambda_{n-1}}^{\mathrm f}
 \le Q_L(y-x).
\]
Using \(0<w_R(y)\le1\) before summing a row,
\[
 \begin{aligned}
 C_{\Lambda_{n-1},R}
 &\le\sum_{x\in\Lambda_{n-1}}w_R(x)
       \sum_{y\in\Lambda_{n-1}}w_R(y)Q_L(y-x)\\
 &\le W_R\kappa_L.
 \end{aligned}
 \tag{BC17}
\]
Combining BC8, BC16 and BC17 gives \(\kappa_L\ge c\chi(R)\). For \(L\ge3\), \(n\ge L/3\), so \(L/R=KL/n\le3K\). BC10 now gives
\[
 \chi(L)\le K_{\rm sl}(3K)^2\chi(R).
\]
This proves the lower bound in BC14 for all large \(L\). The finite set of remaining radii is absorbed by decreasing \(c_\kappa\), since \(\kappa_L\ge Q_L(0)=1\) and each \(\chi(L)\) is finite.

Finally BC10 at \(L+1,L\), with \((L+1)/L\le2\), and BC14 give
\[
 \kappa_{L+1}\le\chi(L+1)
 \le4K_{\rm sl}\chi(L)
 \le4K_{\rm sl}c_\kappa^{-1}\kappa_L.
\]
This is BC15. \(\square\)

This proposition is a new derivation in the present research chain from the already paid same-domain retention estimate. It is not a new proof of retention, and no claim of literature novelty is made. The coordinator independently proposed the same \(n=\lfloor L/2\rfloor,\ R=n/K\) row comparison while this branch was exploring it.

## 4. A magnetic lower cost for the boundary intercept

**Proposition 2.** For every integer \(L\ge1\) and every \(h\ge0\),
\[
 m_c(h)\le b_L+h\kappa_L.
 \tag{BC18}
\]
Consequently, with
\[
 \Psi(s)=\sup_{h>0}\bigl(m_c(h)-sh\bigr)_+,
\]
one has
\[
 b_L\ge\Psi(\kappa_L),\qquad b_L^2\kappa_L\ge c_b>0,
 \tag{BC19}
\]
where \(c_b\) is uniform in \(L\).

**Proof.** FKG boundary monotonicity bounds the infinite homogeneous magnetization by the center mean in \(\Lambda_L\) with plus boundary and the same homogeneous field \(h\). Equivalently, one can first make this comparison in an enclosing finite box and then exhaust the outer box at fixed \(L,h\). Denote the resulting finite plus-box center mean by \(f_L(h)\). Then \(f_L(0)=b_L\), and
\[
 f_L'(h)=\sum_{z\in\Lambda_L}
 \operatorname{Cov}_{\Lambda_L,h}^{+}(\sigma_0,\sigma_z).
\]
The plus boundary is represented by finite nonnegative fields on the inner boundary. After the boundary replacement, all fields are nonnegative. Pointwise GHS permits lowering both those fields and the homogeneous source field to zero in each pair covariance. Thus \(f_L'(h)\le\kappa_L\). Integration gives BC18. The possible repeated label \(z=0\) obeys the same GHS inequality.

Taking the positive part and the supremum proves the first part of BC19. For the uniform lower bound, recall \(\kappa_L\ge1\). Choose a fixed
\[
 a=\min\{h_0,(c_0/2)^{3/2}\}>0
\]
and evaluate BC18 at \(h=a\kappa_L^{-3/2}\). This field lies in \((0,h_0]\). BC11 gives
\[
 \begin{aligned}
 b_L
 &\ge c_0h^{1/3}-h\kappa_L\\
 &=\bigl(c_0a^{1/3}-a\bigr)\kappa_L^{-1/2}
 \ge\frac{c_0}{2}a^{1/3}\kappa_L^{-1/2}.
 \end{aligned}
\]
Squaring proves BC19 with \(c_b=(c_0^2/4)a^{2/3}\). \(\square\)

The comparison BC18 uses the same FKG-before-GHS mechanism as the credited local envelope. The additional use here is to turn the actual homogeneous lower response into an unavoidable cost for its finite free intercept. The functional \(\Psi\) retains the full homogeneous curve if a stronger original-model lower estimate later becomes available. It is a lower bound for \(b_L\), and therefore cannot itself provide the missing boundary upper amplitude.

Combining BC19 with the absolute infrared estimate recovers \(b_L\ge c/(L+1)\). Such a mean-field lower one-arm bound is already known; it is not counted as new here. The stronger bookkeeping variable for the present method is \(\kappa_L\), which by BC14 is of order \(\chi(L)\).

## 5. The retained radius as a susceptibility level

For completeness, the Gaussian convolution appearing in \(B_{R,L}\) is exact:
\[
 J_R(z):=\sum_xw_R(x)w_R(x+z)
 =e^{-|z|_2^2/(4R^2)}
   \sum_x e^{-|x+z/2|_2^2/R^2}.
 \tag{BC20}
\]
Uniformly in real \(R\ge1\) and in every shift \(v\in\mathbb R^3\),
\[
 cR^3\le\sum_{x\in\mathbb Z^3}e^{-|x+v|_2^2/R^2}
 \le CR^3.
 \tag{BC21}
\]
An elementary counting proof suffices. In one coordinate, at least \(\lfloor2R\rfloor\ge R\) integers lie in a closed interval of length \(2R\); the corresponding three-dimensional cube contributes at least \(e^{-3}R^3\). For the upper bound, each strip \(jR\le|x_i+v_i|<(j+1)R\) contains at most \(2R+2\le4R\) integers. Sum \(4R\sum_{j\ge0}e^{-j^2}\) in each coordinate and multiply. This also proves uniformity in the shift.

Since \(B_{R,L}=\sum_zJ_R(z)Q_L(z)\), BC20–BC21 imply
\[
 B_{R,L}\le CR^3\kappa_L\quad\text{for all }L,
\]
\[
 c_D R^3\kappa_L\le B_{R,L}\le CR^3\kappa_L
 \quad\text{whenever }L\le DR,
 \tag{BC22}
\]
for each fixed \(D<\infty\). In the lower bound, \(|z|_2^2\le3D^2R^2\) on \(\Lambda_L\). No tail is cut off or renormalized.

Fix \(0<\gamma<1\). The B16 definition is
\[
 L_R(\gamma)=\max\{L\in\mathbb N:L\ge1,\ B_{R,L}\le\gamma C_R\}.
 \tag{BC23}
\]
Its nonempty finite admissible set and the bound \(L_R(\gamma)\le D_\gamma R\) for all sufficiently large real \(R\) were already proved in B16 MC22–MC25. They are not re-proved here.

Put \(L_*=L_R(\gamma)\). The defining upper threshold and BC22 give
\[
 \kappa_{L_*}\le C_\gamma C_R/R^3.
\]
Maximality gives \(B_{R,L_*+1}>\gamma C_R\). The all-radius upper bound in BC22 and the bounded jump BC15 therefore give
\[
 \gamma C_R<B_{R,L_*+1}
 \le CR^3\kappa_{L_*+1}
 \le CK_\kappa R^3\kappa_{L_*}.
\]
Using BC8 proves \(\kappa_{L_*}\asymp_\gamma\chi(R)\); using BC14 proves BC4. In fact BC22 also shows
\[
 0<c_\gamma\le\rho_R(L_R(\gamma))\le\gamma.
 \tag{BC24}
\]
The lower constant is allowed to depend on \(\gamma\). The result identifies a susceptibility level, not a proof that \(L_R(\gamma)\) is bounded below by a fixed positive multiple of \(R\).

Finally BC19 and the upper half of BC4 give \(b_{L_R(\eta/2)}\ge c_\eta/\sqrt{\chi(R)}\). Inserting BC8 yields BC5. Hence the B16 sufficient condition \(\sup_{R\ge R_\eta}A_R(\eta)<\infty\), if it holds, forces
\[
 \chi(R)\ge c_\eta'R^{3/2}
 \quad\text{for every sufficiently large real }R.
 \tag{BC25}
\]
This matches the necessary all-scale susceptibility cost already found in B16 for its homogeneous magnetic crossover. It does not establish equivalence of the two sufficient response conditions.

## 6. The full radius optimization

The source-relative tail of the local slope is the decisive input when \(L\) is much larger than \(R\).

**Lemma 3.** There is a fixed \(K_1\ge1\) such that, for every real \(R\ge1\) and integer \(L\ge1\),
\[
 0<1-\rho_R(L)\le
 \min\left\{1,K_1\frac RL\right\}.
 \tag{BC26}
\]

**Proof.** If \(L\ge32R\), set \(n=\lfloor L/2\rfloor\). Then \(n\ge8R\), \(n\ge L/3\), and \(2n\le L\). Monotonicity and BC9 give
\[
 B_{R,L}\ge B_{R,2n}\ge(1-K_0R/n)C_R.
\]
Thus \(1-\rho_R(L)\le3K_0R/L\). If \(L<32R\), the trivial bound \(1-\rho_R(L)\le1\) suffices. Take \(K_1=\max\{32,3K_0\}\) and combine the cases. Positivity follows from BC13. \(\square\)

**Lemma 4.** The prior optimizer satisfies the uniform endpoint estimate
\[
 H(\rho)^2\le\frac14(1-\rho)^3
 \quad(0\le\rho<1).
 \tag{BC27}
\]

**Proof.** At its unique positive maximizer put \(y=s^2\). The already proved explicit optimizer has
\[
 0<y\le1,\qquad
 \rho=\frac{1-y}{(1+y)^2},\qquad
 H(\rho)=\frac{2y^{3/2}}{(1+y)^2}.
\]
Therefore
\[
 1-\rho=\frac{y(3+y)}{(1+y)^2},\qquad
 \frac{H(\rho)^2}{(1-\rho)^3}
 =\frac{4(1+y)^2}{(3+y)^3}.
\]
The last function is increasing on \([0,1]\), since its logarithmic derivative is \((3-y)/((1+y)(3+y))>0\). Its value at \(y=1\) is \(1/4\), proving BC27. In particular the decay is cubic in the unused slope fraction; its ratio tends to \(4/27\) as \(\rho\uparrow1\). \(\square\)

**Theorem 5.** BC2–BC3 hold.

**Proof.** The intercept cost BC19, the free-volume upper bound \(\kappa_L\le\chi(L)\), and BC26–BC27 give
\[
 \begin{aligned}
 \mathcal D_R(L)
 &=3q_R\,\frac{H(\rho_R(L))^2}{b_L^2}\\
 &\le \frac3{c_b}q_R\kappa_L H(\rho_R(L))^2\\
 &\le Cq_R\chi(L)
       \min\left\{1,(R/L)^3\right\}.
 \end{aligned}
 \tag{BC28}
\]
All constants here are independent of both radii. This intermediate profile can be retained if more detailed information about \(\chi(L)\) becomes available.

For \(L\le R\), use \(\chi(L)\le\chi(R)\) in BC28. For \(L\ge R\), BC10 gives
\[
 \chi(L)\le K_{\rm sl}(L/R)^2\chi(R),
\]
so the remaining factor in BC28 is at most \(K_{\rm sl}R/L\). BC8 now yields BC2, and taking the supremum yields BC3. For real \(R\), the same calculation uses \(\lfloor R\rfloor\ge R/2\) when needed; one enlarged constant works for all \(R\ge R_0\ge2\). \(\square\)

The relative scale estimate BC10 is essential in this proof. Replacing it by \(\chi(L)\le CL^2\) in the large-radius regime would lose the factor \(\chi(R)\) required in BC2. The same-source retention bound BC9 is also essential: a statement that \(B_{R,L}\uparrow C_R\) with no rate would not pay the cubic endpoint factor uniformly in \(R\).

The precise method implication is
\[
 \liminf_{R\to\infty}\sup_{L\ge1}\mathcal D_R(L)>0
 \quad\Longrightarrow\quad
 \liminf_{R\to\infty}\frac{\chi(R)}{R^{3/2}}>0.
 \tag{BC29}
\]
Conversely, the right side alone is not shown sufficient. The previously adopted strict \(4/3\) growth and a limsup exponent at least \(3/2\) do not imply the right side with its all-real-scale quantifier. BC29 neither upgrades those facts nor asserts a violating sequence.

## 7. A radius depending on the magnetic field

For each \(L\), put
\[
 U_L(h)=W_Rb_L+B_{R,L}h,\qquad
 U_*(h)=\inf_{L\ge1}U_L(h).
\]
By BC12, \(M_R(h)\le U_*(h)\) for \(h\ge0\). For \(h>0\), \(M_R(h)>0\), hence \(U_*(h)>0\). The direct rearrangement of the Jensen lower response gives the nonnegative lower certificate
\[
 \mathcal F(U;h)=
 3\left[\frac1{hU(h)}-\frac1{C_Rh^2}\right]_+
 \le\delta_R.
 \tag{BC30}
\]
It is decreasing as a function of the positive value \(U(h)\). Thus, including nonattained infima by continuity,
\[
 \mathcal F(U_*;h)=\sup_{L\ge1}\mathcal F(U_L;h).
 \tag{BC31}
\]

For a fixed \(L\), write \(u=h\sqrt{C_R}\) and \(A=W_Rb_L/\sqrt{C_R}>0\). Then
\[
 \mathcal F(U_L;h)
 =3\left[\frac1{u(A+\rho_R(L)u)}-\frac1{u^2}\right]_+.
\]
The exact optimizer of these same two response inequalities gives
\[
 \sup_{h>0}\mathcal F(U_L;h)
 =\frac{3H(\rho_R(L))^2}{A^2}
 =\mathcal D_R(L).
 \tag{BC32}
\]
One way to verify the equality, rather than only one inequality, is to ask for the smallest \(d\ge0\) such that \(u/(1+du^2/3)\le A+\rho u\) for every \(u>0\). Rearrangement says it is \(\sup_u\mathcal F\). For \(d>0\), the substitution \(s=\sqrt{d/3}\,u\) says precisely \(A\ge\sqrt{3/d}\,H(\rho)\), whose threshold is \(d=3H(\rho)^2/A^2>0\).

The suprema over \(h\) and the countable set of radii commute. Hence
\[
 \boxed{\quad
 \sup_{h>0}\mathcal F(U_*;h)
 =\sup_{L\ge1}\mathcal D_R(L)
 \le C\,\frac{\chi(R)^2}{R^3}.
 \quad}
 \tag{BC33}
\]
This includes arbitrary choices \(L=L(R,h)\). A probability average of the functions \(U_L(h)\), whenever finite, is at least their pointwise infimum; an infinite average supplies no stronger finite upper bound. Such averaging therefore cannot improve BC33. This claim concerns selection or averaging of the scalar upper functions. It does not concern a different spatial construction with a separate local radius at each source site, or the exact nonlinear plus-box response.

## 8. Ordinary variance-retaining domain

For a finite ordinary induced free domain \(S\), let
\[
 X_{S,R}=\sum_{x\in S}w_R(x)\sigma_x,\qquad
 C_{S,R}=E_S X_{S,R}^2,\qquad
 \delta_{S,R}=\frac{3C_{S,R}^2-E_S X_{S,R}^4}{2C_{S,R}^2}.
\]
Fix \(0<\eta<1\) and consider those \(S\) with \(C_{S,R}\ge\eta C_R\). The common B16 upper envelope remains \(W_Rb_L+hB_{R,L}\), with the full original \(W_R,B_{R,L}\). Its conservative uniform certificate is
\[
 \mathcal D_{R,\eta}(L)=
 \begin{cases}
 3\eta H\!\left(B_{R,L}/(\eta C_R)\right)^2q_R/b_L^2,
      & B_{R,L}<\eta C_R,\\
 0,& B_{R,L}\ge\eta C_R.
 \end{cases}
 \tag{BC34}
\]
The reviewed finite-domain comparison gives \(\delta_{S,R}\ge\mathcal D_{R,\eta}(L)\) for every such \(S\). Its actual deficit still uses the actual conditional variance \(C_{S,R}\); no denominator has been silently changed.

Since \(H\) is nonincreasing and \(B_{R,L}/(\eta C_R)\ge\rho_R(L)\),
\[
 0\le\mathcal D_{R,\eta}(L)
 \le\eta\mathcal D_R(L)
 \le C\eta\,\frac{\chi(R)^2}{R^3}
        \min\left\{1,\frac RL\right\}.
 \tag{BC35}
\]
Therefore the same method obstruction holds for this common certificate uniformly across all retained domains, including the original \(S_n\) on its variance-retention event. The prior probability estimate for that event, if used, stays unchanged. No extra conditioning, current tilting, or fourth-cumulant monotonicity is used.

A sharper realized-domain certificate may use \(W_{S,R}\) and \(B_{R,L}(S)\), rather than the common upper values in BC34. BC35 is not an upper bound for that sharper certificate: \(\kappa_L\) and \(B_{R,L}\) alone do not compare its two domain-specific coefficients in the direction needed. Retaining this distinction prevents the present method result from being mistaken for a no-go theorem for the original domain bridge.

## 9. Source decision and remaining research question

The fresh peer intake was frozen at repository revision \(\texttt{3f4424e14234e47fa5fc8c49252d5959a7e515cd}\). The complete current Ising 3.3.9 real-response, magnetic-scale and magnetic-scale-10 manuscripts and their complete available reviews were read, as were the complete current Ising 3.3.2 scalar-magnetic-envelope-with-uniform-response manuscript and review. Their actual strings, Git blobs, SHA-256 identities and read scopes are retained in [the source archive](../input/batch17-boundary-source.json). The real-response review names an earlier main hash; that mismatch is disclosed, and it is not treated as a full current-version certificate. B16's complete reviewed adoption and direct reading of the current relevant proof supply the present dependency chain. The magnetic-scale and MS10 review bindings were checked. The MGB review's final binding to the current canonical main was read in full.

The current MS10 result sharpens the homogeneous crossover to a statement about the whole normalized zero spectrum, but does not control the finite-box boundary amplitude. MGB rules out using a broad class of scalar response, regularity and row-bubble summaries by themselves in its varying finite-graph class. These are direction filters, not hypotheses or counterexamples for the fixed cubic model. The three other current candidates core-response, pinned-curvature and radial-local-comparison were retrieved and inspected only through their first 700 UTF-16 code units for routing; their unread proofs and reviews supply no adopted claim.

A public one-arm search was checked against van Engelenburg–Garban–Panis–Severo, [arXiv:2510.23423v1](https://arxiv.org/html/2510.23423v1). Its useful wired upper bound has dimension at least four; its discussed dimension-three asymptotic lower statement has an additional exponent-existence assumption. Neither pays the required three-dimensional boundary upper amplitude. The established mean-field lower mechanism is consistent with BC19, but no new upper estimate was extracted. The exact inspected sections and failed anchor retrieval are recorded in the source archive and development note.

The next useful input must exceed what is summarized by BC18, BC26 and the affine local slope. Possibilities that remain materially different are an original-model upper estimate on \(b_{L_R(\eta/2)}\), a quantitative use of the actual nonlinear plus-box response, or a realized-domain comparison that preserves its smaller intercept and slope together. Repeating the radius optimization of the present common affine family cannot produce a larger certificate than BC33, which already optimizes over every finite radius and every positive source field.

No positive uniform Binder floor has been proved in this manuscript. The original target of a non-Gaussian field with the prescribed fixed-power normalization, full mixed-Schwartz all-scale convergence, OS properties and full Möbius covariance remains unresolved. The complete original target and the frozen Defect Ultra starting point remain unchanged.

