# Root review of source Palm identities and the spatial obstruction

Completed whole-file review, 2026-10-06. The computations below independently reconstruct the statements in [root-source-palm-and-spatial-obstruction.md](root-source-palm-and-spatial-obstruction.md). The entire frozen manuscript was read, including its IIC limiting arguments, marked-root construction, provenance, and final spatial limitation. The root contributed some checks during the derivation and the strengthened product lower bound; this is disclosed and is not an additional external certification.

Reviewed author snapshot: **23,786 bytes; 499 lines; SHA-256 `d9e88536079f7fd62348cb11a9613c42abaafba20b80977b4acc694da029d48d`; Git blob `6d118aa7610a2a4f8d37f95a08ef354e192cf4c8`**. The verdict is that the exact identities, stated lower bounds, finite marked-root balance, and limitations are justified under the hypotheses recorded below. No first-order spatial rate or conformal scaling-limit conclusion follows from them.

No mathematical executable, graph enumeration, or numerical extrapolation is used. The older [one-edge source identity](../../critical-3d-ising-conformal-limit/work/current-source-transport.md), equations (1)–(4), and the own-unit [path occupation identities and obstructions](current-endpoint-response.md), Sections 1–5b, were read directly. They already contain the factorial source move, its walk extension, and substantial long-path and positive-mixture obstructions. Those are dependencies, not newly discovered mechanisms.

## 1. The exact one-edge law

On a finite connected positive-coupling graph let

\[
w(n)=\prod_e J_e^{n_e}/n_e!,\qquad
Z_A=\sum_{\partial n=A}w(n),\qquad
g_A=Z_A/Z_0,\qquad \mu_A=Z_A^{-1}w\mathbf1_{\partial n=A}.
\]

Fix an edge \(e=\{u,w\}\), an even source set \(A\), and put
\(A'=A\triangle\{u,w\}\), \(r=Z_{A'}/Z_A\), \(J=J_e\), and \(t=\tanh J\). Set
\(a=Z_A(G\setminus e)\), \(b=Z_{A'}(G\setminus e)\). These numbers are nonnegative and not both zero. Summing all even and odd edge counts gives

\[
Z_A=\cosh J\,a+\sinh J\,b,\qquad
Z_{A'}=\sinh J\,a+\cosh J\,b.
\tag{R1}
\]

In particular \(t\le r\le t^{-1}\). Inverting the two equations yields

\[
\frac a{Z_A}=\cosh J(1-tr),\qquad
\frac b{Z_A}=\cosh J(r-t).
\tag{R2}
\]

Write \(p_J(j)=e^{-J}J^j/j!\). Since \(e^J\cosh J=(1-t)^{-1}\), the entire marginal law, without truncation, is

\[
\mu_A(n_e=j)=p_J(j)\bigl[1+(r-1)h_t(j)\bigr],
\quad
h_t(j)=
\begin{cases}
-t/(1-t),&j\text{ even},\\
1/(1-t),&j\text{ odd}.
\end{cases}
\tag{R3}
\]

This is nonnegative even at the two extreme values of \(r\). Under \(p_J\), the even and odd probabilities are \((1+t)^{-1}\) and \(t/(1+t)\), respectively. With \(\mathrm{TV}=\sup_E|\mu(E)-\nu(E)|\), it follows exactly that

\[
\mathrm{TV}(\mathcal L_{\mu_A}(n_e),\operatorname{Pois}(J))
=\frac{t}{1-t^2}|r-1|.
\tag{R4}
\]

Thus the single-edge marginal convergence in this assertion has precisely the same quantitative content as its source-partition ratio. It supplies no improved convergence rate.

## 2. Forgetting an edge is different from comparing full source laws

Let \(q=n|_{E\setminus\{e\}}\). For an admissible such configuration, the parity \(\eta_A(q)\) required of \(n_e\) is uniquely determined by \(\partial q\) and \(A\). For example it is
\(\mathbf1_{u\in A}-\sum_{f\ni u,\ f\ne e}q_f\pmod2\). The requirement for \(A'\) is the opposite parity. Conditional on \(q\), the count at \(e\) has law

\[
\kappa_{J,\eta}(j)=
\frac{\mathbf1_{j\equiv\eta\ (2)}J^j/j!}
{\cosh J\,\mathbf1_{\eta=0}+\sinh J\,\mathbf1_{\eta=1}}.
\tag{R5}
\]

The ratio of these two complete conditional partition sums is
\(\psi_e(q)=t^{1-2\eta_A(q)}\). Consequently the laws \(\bar\mu_A,\bar\mu_{A'}\) of the retained counts satisfy

\[
\frac{d\bar\mu_{A'}}{d\bar\mu_A}(q)=\frac{\psi_e(q)}r.
\tag{R6}
\]

To reconstruct the full changed-source current one must additionally sample \(n_e\) from the opposite-parity law in (R5). The full original and changed-source laws themselves live on disjoint boundary sectors. Equation (R6) is not a Radon–Nikodym derivative between those full laws.

The original even and odd edge probabilities are

\[
p_0=\frac{1-tr}{1-t^2},\qquad
p_1=\frac{t(r-t)}{1-t^2}.
\]

Because \(t/r\le1\le1/(tr)\), summing the negative part of (R6) gives

\[
\mathrm{TV}(\bar\mu_A,\bar\mu_{A'})
=p_0(1-t/r)
=\frac{(1-tr)(r-t)}{r(1-t^2)}.
\tag{R7}
\]

This formula and (R4) concern different observation spaces. In particular one must not infer a small value of (R7) from a small value of (R4).

## 3. Passage to the actual local current IIC

Take the specified critical nearest-neighbor free state, fix \(u,w\), and let an odd remote set \(P\) of fixed cardinality escape. Here \(A=P\triangle\{u\}\); for sufficiently distant \(P\) it is the disjoint union \(uP\). The published [local source-color theorem](local-odd-cluster-source-channel.md) gives the local current IIC, and the established root ratio gives \(r\to1\).

Every bounded-cylinder use of (R1)–(R7) passes directly. For the full retained sigma-algebra in (R6), first use cylinder tests excluding \(e\), then the uniqueness of finite measures from their cylinder values. The multiplier \(\psi_e\) is bounded and depends only on finitely many edges incident to \(u\). No limit of a nonlocal connectivity event is needed.

It follows that an edge incident to the IIC root has the exact \(\operatorname{Pois}(J)\) count distribution, and that

\[
\mathrm{TV}(\bar\mu_{u\infty},\bar\mu_{w\infty})
=\frac{1-t}{1+t}=e^{-2J}>0.
\tag{R8}
\]

The statement is about each incident edge separately. Independence of several incident edge counts would contradict the odd source parity at the root and is not asserted.

For \(\xi_e=\psi_e-1\), the same exact marginal calculation gives

\[
E_{\mu_{uP}}\xi_e=r-1,\qquad
E_{\mu_{u\infty}}\xi_e=0,\qquad
E_{\mu_{u\infty}}\xi_e^2=\frac{(1-t)^2}{t}>0.
\tag{R9}
\]

The positive variance prevents an argument that treats this local score as becoming deterministic. Its mean can still be small; no lower bound on its correlation with a particular remote observable follows merely from that variance.

For unbounded local tests, there is an independent uniform-integrability argument. Conditional on the parity vector on a fixed finite edge set \(D\), all its integer counts are independent with the corresponding laws (R5). This follows by summing the remaining graph first: the outside source partition depends only on the parity vector, not on the magnitudes of those local counts. For every fixed positive \(s\),

\[
\sup_A E_{\mu_A}\exp\!\left(s\sum_{e\in D}n_e\right)
\le\prod_{e\in D}\max_{\eta=0,1}
\sum_j\kappa_{J_e,\eta}(j)e^{sj}<\infty.
\tag{R10}
\]

The bound is uniform in volumes and source positions, at the fixed couplings on \(D\). It justifies the finite-volume and IIC limits of every fixed local factorial polynomial. It is not uniform over edge sets whose size grows with the mesh.

The manuscript uses the slightly weaker alternative obtained directly from the one-edge exponential moment and Hölder's inequality: for \(d=|D|\), bound the same expectation by \(\prod_{e\in D}M_e(ds)^{1/d}\). This is also valid uniformly in the sources and volumes, and is sufficient for every unbounded local limiting step in the manuscript. No independence of the parity vector itself is required in either argument.

## 4. Factorial moments, the exact subset formula, and its lower bound

For a nonnegative integer current \(k\) of finite support define

\[
W_k(n)=\prod_e\frac{(n_e)_{k_e}}{J_e^{k_e}}.
\]

The elementary reindexing \(n=m+k\) gives the already established identity

\[
E_{\mu_A}[W_kF(n-k)]
=\frac{g_{A\triangle\partial k}}{g_A}
E_{\mu_{A\triangle\partial k}}F.
\tag{R11}
\]

Terms with insufficient counts are zero. The factor multiplying \(F\) is a falling factorial, including when an edge is traversed repeatedly. Retaining an independent second current inside \(F\) does not affect the change of variables.

For an IIC rooted at \(x\), (R10), (R11), and the published odd response theorem imply

\[
E_{\mu_{x\infty}}W_k
=\ell(\{x\}\triangle\partial k).
\tag{R12}
\]

For a fixed walk from \(x\) to \(y\), its boundary is \(\{x\}\triangle\{y\}\), and the right side is \(\ell(\sigma_y)=1\). Each path is fixed before taking the remote-source limit. The conclusion then holds separately for every finite path length.

For such a walk, the stronger transformed identity \(E_{\mu_{x\infty}}[W_kF(n-k)]=E_{\mu_{y\infty}}F\) first follows for bounded cylinder tests by (R10) and (R11). The weighted pushforward on the left is a finite positive measure of mass one, by taking \(F=1\). Its agreement with the IIC measure on the cylinder algebra therefore extends to every bounded measurable \(F\). This does not require convergence of arbitrary odd-source current laws: for general finite \(k\), the first-moment identity (R12) uses only the already established ratio functional \(\ell\).

Let \(\gamma\) be an edge-simple path of length \(L\), and write \(W_\gamma=\prod_{e\in\gamma}n_e/J_e\). Expand every \(n_e^2=(n_e)_2+n_e\), choosing the latter term on a subset \(D\subseteq\gamma\). The resulting exponent current has odd boundary \(\partial D\); the extra coefficient is \(\prod_{e\in D}J_e^{-1}\). Hence the exact finite-source and IIC formulas are

\[
\begin{aligned}
E_{\mu_A}W_\gamma^2
&=\sum_{D\subseteq\gamma}
\left(\prod_{e\in D}J_e^{-1}\right)
\frac{g_{A\triangle\partial D}}{g_A},\\
E_{\mu_{x\infty}}W_\gamma^2
&=\sum_{D\subseteq\gamma}
\left(\prod_{e\in D}J_e^{-1}\right)
\ell(\{x\}\triangle\partial D).
\end{aligned}
\tag{R13}
\]

GKS gives \(g_{A\triangle\partial D}\ge g_Ag_{\partial D}\). Applying it repeatedly to the edge spin products also gives
\(g_{\partial D}\ge\prod_{e=uv\in D}G_{uv}\). The already proved bound on \(\ell\) gives the identical estimate for the second line of (R13). Therefore

\[
E W_\gamma^2\ge
\prod_{e=uv\in\gamma}\left(1+\frac{G_{uv}}{J_e}\right).
\tag{R14}
\]

For the homogeneous critical lattice, translation and cubic symmetry give \(G_{uv}=g_1>0\) on every edge. Thus the IIC variance is at least
\((1+g_1/J)^L-1\). A simple cycle has mean one already under every finite source law, so the finite version of the same variance lower bound also applies to that cycle.

This bound holds for all positive couplings. It does not improve the earlier \(J^{-L}\) estimate in every parameter regime; at the actual critical coupling the older lower bound may be stronger. The new information is the exact subset expansion and a lower bound valid without \(J<1\). It excludes a uniform second-moment argument for this one prescribed path estimator. It does not exclude carefully signed cancellations or claims about one specific connection observable.

## 5. The finite marked-root chain supplies no additional spatial equation

Fix a finite odd set \(P\) and let

\[
\mathscr X_P=\{(x,n):x\in V,\ \partial n=P\triangle\{x\}\}.
\]

Source collisions \(x\in P\) are allowed and use the symmetric difference. Give this space the probability

\[
\pi_P(x,n)=\frac{w(n)}{\sum_{z\in V}Z_{P\triangle\{z\}}}.
\tag{R15}
\]

The root marginal is proportional to the actual source partition \(Z_{P\triangle\{x\}}\). Across \(e=\{x,y\}\), keep all other counts fixed, change the root to \(y\), and resample \(n_e\) from (R5) with the opposite parity. Give this transition rate

\[
c_e(n)=\frac{\psi_e(n)}{1+\psi_e(n)}.
\tag{R16}
\]

To verify detailed balance, fix the retained counts and their required parity \(\eta\). Denote the two conditional edge partition sums by \(s_\eta\) and \(s_{1-\eta}\). Then
\(c_e=s_{1-\eta}/(s_\eta+s_{1-\eta})\). The unnormalized forward flow between opposite-parity values \(j,j'\) is

\[
w(q)\frac{J^j}{j!}
\frac{s_{1-\eta}}{s_\eta+s_{1-\eta}}
\frac{J^{j'}/j'!}{s_{1-\eta}}
=\frac{w(q)(J^j/j!)(J^{j'}/j'!)}{s_\eta+s_{1-\eta}}.
\tag{R17}
\]

It is symmetric in the two endpoint states. Summing proves reversibility for (R15). The total jump rate is bounded by the finite degree, so this verification does not involve an explosion issue or a separate mixing theorem.

The conditional mean rate can also be computed completely. For
\(r=Z_{P\triangle\{y\}}/Z_{P\triangle\{x\}}\), (R3) gives

\[
E_{\mu_{P\triangle\{x\}}}c_e
=\frac{t}{(1+t)^2}(1+r).
\tag{R18}
\]

Multiplying by its root weight yields

\[
Z_{P\triangle\{x\}}E_{\mu_{P\triangle\{x\}}}c_e
=\frac{t}{(1+t)^2}
\bigl(Z_{P\triangle\{x\}}+Z_{P\triangle\{y\}}\bigr).
\tag{R19}
\]

The same expression arises from the reverse direction. Thus the integrated flux cancels separately on every bond. Summing stationarity does not impose a new discrete harmonic equation on the unknown source correlations. Nor does the root coordinate alone become a Markov chain merely by replacing its configuration-dependent rates by their stationary conditional averages.

## 6. The precise limit on the proposed use

For finite \(P\), the full current source set at a root \(x\) is \(P\triangle\{x\}\). For the current IIC rooted at \(x\), every fixed local source parity passes from the escaping pair law: its boundary is the singleton \(\{x\}\). At a fixed \(p\in P\) different from \(x\), the finite-source law gives odd parity and the IIC gives even parity. The two full laws are therefore mutually singular.

The marked-root transition preserves \(\partial n\triangle\{x\}\). It cannot turn the finite fixed tail set \(P\) into the empty tail set of the IIC. A local marginal may be compared after the far parity constraints are forgotten, but this requires its actual boundary density and quantitative control. The local TV theorem by itself supplies neither its spatial derivative nor an energy bound for that density.

The manuscript's zero-order conclusion is exactly (R9): a centered local score has a nondegenerate fixed local law and a mean tending to zero. The required quantity for a first-order source response remains the mean divided by the mesh; its limit need not be zero. Neither the exact Poisson marginal, the factorial path identity, nor finite marked-root detailed balance bounds that quotient. The whole-file review accepts the proof note with this stated scope. The original conformal scaling-limit requirements remain unresolved.
