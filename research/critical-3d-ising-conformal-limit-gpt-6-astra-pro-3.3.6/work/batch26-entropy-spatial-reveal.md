# Entropy control of the unrevealed original Gaussian-source response

Unit **Ising 3.3.6**, 2026-10-12 UTC. Author: `/root`. This manuscript improves the quantitative residual in the accepted B25 GS construction. It does not modify GS or assume a quantitative blue-tail theorem. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

The [source ledger](../input/batch26-entropy-reveal-ledger.md) binds the exact published inputs and reading scopes. The entropy argument below is derived explicitly. Its changes are a weighted rare-event estimate and a source-normalized residual estimate in the already identified actual probability law.

## 1. Actual law, inputs and quantitative statement

Fix a real R at least one and retain the full source
\[
w(x)=e^{-|x|_2^2/(2R^2)},\quad X=\sum_xw(x)\sigma_x,
\quad C=E_0X^2>0,\quad W=\sum_xw(x)<\infty.
\tag{EG1}
\]
Here \(\mu_0\) is the prescribed nearest-neighbor critical infinite free state. At each real h, let \(d\mu_h=e^{hX}d\mu_0/Z(h)\), \(\psi(h)=\log Z(h)\), and \(M(h)=\psi'(h)\). The fixed-source X is bounded; these transforms and derivatives are finite at every fixed h. No homogeneous site field or finite critical susceptibility is assumed. Below the response and domain comparisons use h at least zero and a finite normalized bound u at least zero; the scalar transform is also evaluated at negative real arguments in Section 3.

Under two independent actual \(\mu_h\) replicas and their original local q-blue coin kernel, write
\[
Q=(X-X')/2,\quad T=(X+X')/2,\quad
D=\{x:\sigma_x\ne\sigma'_x\},\quad \rho_h=\operatorname{Law}(D).
\]
The entire GS conditional-sector theorem is an explicit input. Thus
\[
F(D)=E_h(Q^2\mid D),\qquad T_h(D)=E_h(T\mid D)
\]
are respectively the free zero-field source variance on the induced disagreement domain at doubled coupling and the actual complementary conditional source mean. In particular F does not depend on h. If \(\mathcal G_L=\sigma(D\cap B_L)\), then
\[
A(h)=-\operatorname{Cov}_{\rho_h}(F,T_h),\quad
A_L(h)=-\operatorname{Cov}_{\rho_h}
     (E(F\mid\mathcal G_L),E(T_h\mid\mathcal G_L)),
\quad 0\le A_L(h)\le A(h).
\tag{EG2}
\]
The inequality and complete nonnegative observation interpretation are the paid domain-FKG/Doob result GS15–16, not an assumed association of a source-current law.

For integers \(1\le m<L\), let \(F_{m,L}\) be the free variance on \(D\cap B_L\) with source restricted to \(B_m\), and \(F_m\) the same restricted source on the full D. GS17–20 give \(0\le F_{m,L}\le F_m\le F\). Define
\[
\gamma_m=\frac{C-C_m}{2C},\qquad
C_m=E_0\left(\sum_{x\in B_m}w(x)\sigma_x\right)^2,
\]
\[
a_{m,L}=P_0(\text{some q-blue cluster from }B_m
                         \text{ reaches the inner boundary of }B_L),
\quad p_* =\Theta(a_{m,L},u),
\]
\[
\Theta(a,u)=\exp[-(\sqrt{\log(1/a)}-u)_+^2],
\quad\Theta(0,u)=0.
\tag{EG3}
\]
The event uses ordinary unrooted original zero-field replicas and their actual blue edges. For \(0\le v\le u\), its probability at physical field \(v/\sqrt C\) is at most \(p_*\), by GS12–14. No critical current mixture is substituted.

For \(0<p\le1\), put
\[
\omega(p)=\min\left\{\frac12,\frac{\sqrt3}{2}\sqrt p,
                     2p[1+\log(1/p)]\right\},\qquad\omega(0)=0.
\]
All three functions inside the minimum are nondecreasing on [0,1], with the indicated continuous endpoints. Set
\[
\widetilde e_{m,L}(u)=\gamma_m+\omega(p_*),\qquad
b=\min\{\widetilde e_{m,L}(u),1/2\},
\quad g(b)=b\sqrt{\log\frac{3}{4b^2}},\quad g(0)=0.
\tag{EG4}
\]
The square root is real and g is increasing on [0,1/2].

**Theorem.** At every such fixed source, m,L and finite u, uniformly for \(0\le v\le u\),
\[
\boxed{0\le
\frac{4[A(v/\sqrt C)-A_L(v/\sqrt C)]}{C^{3/2}}
\le 8g(b).}
\tag{EG5}
\]
The GS interpolation proof separately remains valid with \(e\) replaced by b, so the right side may be replaced by
\[
\min\{8g(b),\;2\sqrt2(15b/8)^{1/4}\}.
\tag{EG6}
\]
The improvement as b tends to zero is \(O(b\sqrt{\log(1/b)})\). Neither EG5 nor EG6 is a positive lower amount of A_L. All constants use the original C and are independent of R. The unproved physical quantity remains the actual blue boundary probability, or an appropriate lower response amount.

## 2. An exponential moment of the actual cluster source mass

GS11 proves, for every integer k at least one and every h at least zero,
\[
E_hQ^{2k}\le(2k-1)!!(C/2)^k,
\qquad E_{\rho_h}F^k\le(2k-1)!!(C/2)^k.
\tag{EG7}
\]
These inequalities use domain stochastic decrease and the original zero-field Wick comparison. They are not a new positive-field higher-Ursell assumption.

Let \(S_2=\sum_K(\sum_{x\in K}w(x))^2\) over actual q-blue components. The complete conditional law and original-blue nonpercolation established in GS give
\(S_2=E_h(Q^2\mid D,\Omega)\). This identity is valid for the full summable source: total cluster mass is at most W, and finite component signs are conditionally fair and independent. Conditional Jensen and the nonnegative moment series therefore give
\[
E_h\exp(sS_2/C)
\le E_h\exp(sQ^2/C)
\le\sum_{k\ge0}\frac{(2k-1)!!}{2^kk!}s^k
=(1-s)^{-1/2},\qquad0\le s<1.
\tag{EG8}
\]
The k=0 term equals one. Boundedness at fixed source and monotone convergence justify the moment series. No interchange of growing source scale and infinite volume is needed.

For any event E in this actual extended law with probability p>0, conditional Jensen at s=1/2 implies
\[
\exp\left(\frac{E_h[S_2\mid E]}{2C}\right)
\le E_h[e^{S_2/(2C)}\mid E]
\le\frac{\sqrt2}{p}.
\]
Consequently
\[
\frac{E_h[S_2\mathbf1_E]}C
\le2p\log(\sqrt2/p)
\le2p[1+\log(1/p)].
\tag{EG9}
\]
The p=0 case has zero left side. Independently, EG7 and conditional Jensen give \(E_hS_2/C\le1/2\) and \(E_hS_2^2/C^2\le3/4\). Combining the mean bound, Cauchy–Schwarz and EG9 proves
\[
\frac{E_h[S_2\mathbf1_E]}C\le\omega(p).
\tag{EG10}
\]
The function with the extra 1 in EG9 is chosen for monotonicity; its exact sharper predecessor need not be monotone over the whole unit interval. No independence between cluster mass and E was used.

Apply this to the actual GS weighted FK boundary coupling. Its source-restricted connection difference is at most \(S_{2,m}\mathbf1_E\le S_2\mathbf1_E\); its omitted Gaussian source pairs contribute at most \(C\gamma_m\). Thus, for
\(H=F-F_{m,L}\ge0\),
\[
\frac{E_{\rho_h}H}C
\le\gamma_m+\omega(P_h(E))
\le\widetilde e_{m,L}(u),\qquad h=v/\sqrt C,\ 0\le v\le u.
\tag{EG11}
\]
The first term uses the original full-state C_m, not a variance in an isolated free cube. The monotone event transfer is taken after the fixed-source conditional construction. This is the only alteration to GS's spatial first-moment estimate.

## 3. Global scalar source curvature and a residual exponential moment

Zero-field spin-flip symmetry makes \(\psi\) even. The established GHS bound is \(0\le\psi''(h)\le C\) for h at least zero. Evenness extends it to **all real h**. Bounded-source differentiation is valid at every real argument. Taylor's integral remainder therefore proves, for all real r,h,
\[
0\le\psi(r)-\psi(h)-(r-h)\psi'(h)
\le\frac C2(r-h)^2.
\tag{EG12}
\]
The lower inequality is ordinary transform convexity. The use of negative r is important when an exponential moment is tested with a negative sign; it is paid by symmetry rather than a nonnegative-field hypothesis outside its range.

Under the actual pair law, \(E_hT=M(h)\). Independence of the two replicas and EG12 give the centered scalar-source estimate
\[
\log E_h e^{s(T-M(h))}
=2[\psi(h+s/2)-\psi(h)-(s/2)\psi'(h)]
\le Cs^2/4,\qquad s\in\mathbb R.
\tag{EG13}
\]
Set \(T_L=E_{\rho_h}(T_h\mid\mathcal G_L)\) and \(Y=T_h-T_L\). Both T_h and T_L are conditional expectations of the same physical T. Conditional Jensen, centered at the same deterministic M(h), bounds each of their moment-generating functions by the right side of EG13. Cauchy–Schwarz then gives
\[
E_{\rho_h}e^{sY}
\le\left(E_{\rho_h}e^{2s(T_h-M)}
          E_{\rho_h}e^{-2s(T_L-M)}\right)^{1/2}
\le e^{Cs^2},\qquad s\in\mathbb R.
\tag{EG14}
\]
Here \(E(Y\mid\mathcal G_L)=0\), hence EY=0. No conditional sub-Gaussian bound given the revealed domain is asserted. The unconditional bound follows from two conditional projections and costs the displayed factor of four in the variance proxy relative to EG13.

## 4. Entropy weighting of the nonnegative spatial residual

The exact covariance decomposition and \(\mathcal G_L\)-measurability of \(F_{m,L}\) yield
\[
A-A_L=-E_{\rho_h}(FY)=-E_{\rho_h}(HY),
\quad H=F-F_{m,L}\ge0.
\tag{EG15}
\]
Let \(\eta=E H/C\). Since \(H\le F\), the original-variance moment bounds imply
\[
0\le\eta\le\frac12,\qquad E H^2\le\frac34 C^2.
\tag{EG16}
\]
If \(\eta=0\), then H=0 almost surely and the claimed residual is zero. Suppose \(\eta>0\), and introduce only for this inequality the density
\[
r=H/(C\eta),\qquad d\nu=r\,d\rho_h.
\]
This is an auxiliary entropy weighting, not a replacement for the physical domain law or a root/current interpretation. At fixed source H is bounded. With \(0\log0=0\), its relative entropy is finite and obeys Jensen's inequality under \(\nu\):
\[
\mathcal H(\nu\mid\rho_h)=E_\nu\log r
\le\log E_\nu r=\log E_{\rho_h}r^2
\le\log\frac{3}{4\eta^2}.
\tag{EG17}
\]
For completeness, the entropy estimate needed here also follows from one Jensen step. For every t>0,
\[
-tE_\nu Y-\mathcal H(\nu\mid\rho_h)
=E_\nu\log\frac{e^{-tY}}r
\le\log E_{\rho_h}[e^{-tY}\mathbf1_{\{r>0\}}]
\le Ct^2,
\]
where EG14 supplies the last inequality. Optimizing t gives
\[
-E_\nu Y\le2\sqrt{C\mathcal H(\nu\mid\rho_h)}.
\tag{EG18}
\]
For zero entropy, the same bound follows by letting t decrease to zero. There is no problematic division on \(\{r=0\}\), which has \(\nu\)-measure zero.

Multiply EG18 by \(4C\eta/C^{3/2}\), and use EG15–17:
\[
0\le\frac{4(A-A_L)}{C^{3/2}}
\le8\eta\sqrt{\log\frac{3}{4\eta^2}}.
\tag{EG19}
\]
If \(L_\eta=\log[3/(4\eta^2)]\), the derivative of \(\eta\sqrt{L_\eta}\) is \((L_\eta-1)/\sqrt{L_\eta}\). On \((0,1/2]\), \(L_\eta\ge\log3>1\). Hence the expression is increasing there. EG11 and EG16 give \(\eta\le b\), proving EG5. The earlier GS interpolation only needs \(EH\le Cb\), \(EH^3\le15C^3/8\), and the actual complementary residual L2 bound \(\|Y\|_2\le\sqrt{C/2}\). These remain valid and prove EG6.

The new estimate improves the small-error order; it is not asserted to be pointwise smaller than GS's fourth-root bound at every b. EG6 states their valid minimum. With negligible Gaussian tail and \(p_*\downarrow0\), EG4–5 give the bound
\[
O\bigl(p_*[\log(1/p_*)]^{3/2}\bigr)
\tag{EG20}
\]
for the normalized response residual. For example, this follows whenever \(\gamma_m\le2p_*[1+\log(1/p_*)]\) for the considered sequence. The statement remains an upper error estimate.

## 5. Integrated original-normalizer certificate

Write \(m_R(u)=M(u/\sqrt C)/\sqrt C\) and use the actual quantities of GS23–27:
\[
\mathscr B_R(v)=4A(v/\sqrt C)/C^{3/2},\quad
\mathscr B_{R,L}(v)=4A_L(v/\sqrt C)/C^{3/2},
\]
\[
E_R(u)=u-m_R(u)=\int_0^u(u-v)\mathscr B_R(v)\,dv,
\quad E_{R,L}(u)=\int_0^u(u-v)\mathscr B_{R,L}(v)\,dv.
\]
Then \(0\le E_{R,L}\le E_R<u\) for u>0. Integrating EG5 yields
\[
0\le E_R(u)-E_{R,L}(u)\le4u^2g(b).
\tag{EG21}
\]
The actual finite-observation certificate is unchanged:
\[
\mathcal C_{R,L}(u)=\frac{3E_{R,L}(u)}{u^2[u-E_{R,L}(u)]}
\le\mathcal F_C(M;u/\sqrt C)\le\delta_R,
\quad\delta_R=\frac{3C^2-E_0X^4}{2C^2}.
\tag{EG22}
\]
The exact difference and the credited FC Jensen lower response are
\[
\mathcal F_C-\mathcal C_{R,L}
=\frac{3(E_R-E_{R,L})}{u\,m_R(u)[u-E_{R,L}(u)]},
\quad m_R(u)\ge\frac{u}{1+\delta_Ru^2/3}
                 \ge\frac{u}{1+u^2/3}.
\]
Here \(0\le\delta_R\le1\); the upper bound follows also from \(E_0X^4\ge C^2\). Thus EG21 gives
\[
\boxed{0\le\mathcal F_C-\mathcal C_{R,L}
\le\frac{12(1+\delta_Ru^2/3)^2}{u}g(b)
\le\frac{12(1+u^2/3)^2}{u}g(b),\qquad u>0.}
\tag{EG23}
\]
The first displayed inequality retains the actual deficit in the denominator estimate; the second is deficit-independent. The certificate itself still uses the original C, and its finite observation still consists of actual infinite-state conditional expectations. These inequalities do not assert that those values have been computed in a finite isolated model.

## 6. A less stringent accuracy requirement on the existing FC grid

This section is an application of the credited FC and MR conclusions, not a new lower bound on their deficit. Let \(q=q_R=C/W^2\). Their existing all-real-scale statements are \(q\to0\), \(\delta_R/q\to\infty\), and relative recovery by the exact-source grid
\[
u_j=2^{j/2}q^{1/8},\quad
0\le j\le\left\lceil\frac34\log_2(1/q)\right\rceil,
\quad U_R=\max_j u_j\le\sqrt2q^{-1/4}.
\tag{EG24}
\]
Select integers m and L>m so that
\[
\gamma_m\le q^2/2,\qquad
a_{m,L}\le
\exp\left[-\left(U_R+\sqrt{3\log(1/q)}\right)^2\right].
\tag{EG25}
\]
The first condition is paid by GS6, for example with
\(m\ge2R\sqrt{\log(4\sqrt2/q^2)}\). The second condition implies \(p_*\le q^3\). Hence for all sufficiently small q,
\[
\widetilde e_{m,L}(U_R)
\le q^2/2+2q^3[1+3\log(1/q)]\le q^2.
\tag{EG26}
\]
No rate for satisfying the second condition is proved in this manuscript. At each fixed R it is possible by the already paid qualitative original-blue nonpercolation. This selection is made after the fixed-source construction; it is not an interchange of limits.

On the entire grid, \((1+u_j^2/3)^2/u_j=O(q^{-3/4})\): its three terms have orders at most \(q^{-1/8}\), \(q^{-1/4}\) and \(q^{-3/4}\). Monotonicity of g and EG26 give \(g(b)\le2q^2\sqrt{\log(1/q)}\) for small q. Therefore
\[
0\le\max_j\mathcal F_C(u_j)-\max_j\mathcal C_{R,L}(u_j)
\le Kq^{5/4}\sqrt{\log(1/q)}=o(q),
\tag{EG27}
\]
with a fixed finite K. Dividing by \(\delta_R\), the accepted FC/MR inputs yield
\[
\frac{\max_j\mathcal C_{R,L}(u_j)}{\delta_R}\longrightarrow1.
\tag{EG28}
\]
This replaces GS28's source accuracy q^7 and transferred-event accuracy q^14/3 by sufficient accuracies q^2 and q^3. It is a quantitative improvement of that observation residual and its explicit requested accuracy, not of the actual deficit or an assertion that the resulting observation radius is near R. The leading cost from U_R in EG25 remains. No comparison with every other FC implementation is claimed.

## 7. Proof boundary and development record

The fixed-source GS conditional law, all q even moments, weighted boundary comparison, original-variance event transfer, Gaussian source-tail bound and original-normalizer FC identities are explicit accepted premises. The changes proved here are EG8–11, EG12–19 and their integrations. Standard centered transform/entropy inequalities are derived in full rather than used as unverified black boxes. The auxiliary entropy weighting is only an inequality device on the actual domain law.

The complete proof is analytical. No mathematical program, enumeration, simulation, fit or old checker rerun was used. File identity and source bookkeeping are document operations. Root developed this manuscript; its own checks are not independent review. A separate nonauthor review of the complete final freeze is required before adoption into a research batch.

No positive scale-uniform A_L, Binder floor, pure-power normalization, full-real-mesh non-Gaussian field/moment limit, complete OS/clustering package or conformal covariance has been proved. A quantitative ordinary-blue tail under investigation elsewhere is not an input here. Even such a tail would pay an upper approximation error and would leave the positive response amount to be proved.
