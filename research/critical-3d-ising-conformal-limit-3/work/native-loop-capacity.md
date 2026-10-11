# Capacity of prescribed exterior-loop queries

Date: 2026-10-12. Batch baseline: `36dd5e1c`. The [entry](../ENTRY.md) was reread in full. Assume the positive-amplitude alternative \(A_c>0\) in [native momentum response](native-momentum-response.md). The actual critical covariance then has the two-sided Coulomb bound

\[
 \frac{c}{1+|x-y|_\infty}\le G(x,y)
 \le\frac{C}{1+|x-y|_\infty}.
 \tag{1}
\]

This note proves an upper bound under the original native law, rather than the sought capacity floor. If \(m\ge1\) vertices are prescribed from the source marks before the current is sampled, the union \(T\) of their unmarked parity components satisfies

\[
 \boxed{Q_w(\operatorname{cap}_G(T)\ge h)
 \le\min\{1,Cm\log(2m)/h\}\qquad(h>0).}
\]

Its expected capacity inside a region of diameter \(O(N)\) is at most \(Cm\log(2+N)\). Consequently bounded mark-prescribed templates find order-\(N\) exterior capacity with probability only \(O(N^{-1})\); more generally \(o(N/\log N)\) such queries cannot give a positive limiting probability.

The result restricts a concrete implementation of the [exterior-loop attachment mechanism](native-spreading-response.md). It does not apply to roots chosen after observing the native component. No positive-probability native capacity lower bound is established.

## The retained component comparison

Work first in a finite free graph \(H\), with homogeneous edge tangent \(t=\tanh\beta_c\). Let \(Y_H\) denote its even-parity partition polynomial, and let \(P_H^{ab}\) be the original parity law with source boundary \(\{a\}\mathbin\triangle\{b\}\), retaining both physical marks. Write \(S\) for its marked odd component and \(C_x\) for the odd component of a queried vertex \(x\), including isolated vertices.

For a complete connected even record \((C,\xi)\) containing \(x\), its vacuum probability is

\[
 P_H^\varnothing(C_x=C,\eta|_C=\xi)
 =t^{|\xi|}\frac{Y_{H\setminus C}}{Y_H}.
 \tag{2}
\]

If \(a,b\notin C\), its sourced probability as an unmarked component is

\[
 P_H^{ab}(C_x=C,\eta|_C=\xi,\ x\notin S)
 =t^{|\xi|}\frac{Y_{H\setminus C}}{Y_H}
       \frac{G_{H\setminus C}(a,b)}{G_H(a,b)}.
 \tag{3}
\]

If either physical mark is in \(C\), the event on the left is impossible. This includes coincident marks: their parity cancels, but their marked vertex cannot belong to an unmarked component.

Equations (2)–(3) are the fixed-pair specialization of the inherited complete-component exchange in [native thermal response and even remainder, Section 4](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-thermal-response-and-even-remainder.md#4-removing-the-native-component-average-from-the-remainder). That source already gives the source-averaged factor \(V_w(H\setminus C)/V_w(H)\). Here the unsummed form is retained because the query location will be allowed to depend on \((a,b)\).

Domain GKS bounds the last ratio in (3) by one. Therefore, for every nonnegative function \(F\) of the complete queried component,

\[
 \boxed{
 E_H^{ab}[F(C_x);\ x\notin S]
 \le E_H^\varnothing F(C_x).}
 \tag{4}
\]

This is domination of an unmarked-component subprobability. It does not condition on \(x\notin S\), divide by its probability, or assert stochastic domination of the sourced current by a vacuum current. It is uniform in the feasible marks and the queried vertex.

## A vacuum component has logarithmic expected capacity

Use the unchanged full-space critical covariance to define

\[
 \operatorname{cap}_G(T)=
 \left[\inf_{\substack{\nu\ge0,\ \operatorname{supp}\nu\subseteq T\\\sum_x\nu_x=1}}
       \sum_{x,y}\nu_xG(x,y)\nu_y\right]^{-1},
 \qquad \operatorname{cap}_G(\varnothing)=0.
 \tag{5}
\]

Let \(U_N\) be any deterministic finite set of diameter at most \(L N\), where \(L\) is fixed and \(N\ge1\). In the actual infinite critical vacuum parity law, let
\(R_x=\max_{y\in C_x}|y-x|_\infty\).
The lower half of (1), applied to every probability charge, gives

\[
 \operatorname{cap}_G(C_x\cap U_N)
 \le C_L\min\{N,1+R_x\}.
 \tag{6}
\]

The inherited reflected single-current estimate [vacuum cycle localization, (VC36)–(VC37)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/vacuum-cycle-localization.md#82-finite-first-exit-cylinders-and-the-critical-three-dimensional-bound) gives, uniformly in the translated root,

\[
 P^\varnothing(R_x\ge r)
 \le\frac{C}{1+r},\qquad r\ge1.
 \tag{7}
\]

That estimate concerns the positive support of one original vacuum current and therefore also bounds its smaller odd component. It is not a double-current arm estimate. Summing the tail in (7) through scale \(N\), and using (6), proves

\[
 \boxed{
 E^\varnothing\operatorname{cap}_G(C_x\cap U_N)
 \le C_L\log(2+N),}
 \tag{8}
\]

uniformly in \(x\), including roots outside \(U_N\).

For clarity about the passage in (4), first fix the marks, root and observation set and exhaust by free boxes. The adopted native localization theorem supplies local parity convergence and finiteness of the marked component. Coincident marks give vacuum component finiteness at every fixed root, hence simultaneously at all vertices. For fixed distinct marks, a deterministic finite path toggle identifies the sourced and vacuum parity sectors with bounded density ratios. It changes only finitely many edges and can merge only finitely many finite vacuum components, so every queried component is finite in the sourced law as well. Local convergence of each complete finite record and exhaustion of its limiting mass now give the joint complete-record convergence needed for (4). The observation in (6) is bounded by \(C_LN\), so (4) passes to the critical infinite law before (7) is used. No monotonicity of finite-box vacuum arm events, and no reflection symmetry of a random punctured domain, is assumed.

## Queries prescribed from the original marks

Use the original smooth source \(w_{N,x}=f(x/N)\), with \(0\ne f\ge0\) compact and smooth, variance \(V_N\), and ordered mark law

\[
 Q_{w_N}(a,b)=\frac{w_{N,a}w_{N,b}G(a,b)}{V_N}.
 \tag{9}
\]

For each ordered pair, prescribe vertices
\(x_1(a,b),\ldots,x_{m_N}(a,b)\)
before sampling the parity graph. Locations, repetition, and dependence on both marks are unrestricted. Independent auxiliary randomness in this prescription is also permitted by conditioning on it first. Define the actual unmarked union

\[
 T_N=\bigcup_{j:\,x_j(a,b)\notin S}C_{x_j(a,b)}.
 \tag{10}
\]

For nonnegative kernels, the capacity in (5) is subadditive:

\[
 \operatorname{cap}_G\left(\bigcup_jA_j\right)
 \le\sum_j\operatorname{cap}_G(A_j).
 \tag{11}
\]

To verify this, partition any probability charge among disjoint pieces assigned to the \(A_j\), with masses \(s_j\). Discarding nonnegative cross energies leaves at least \(\sum_j s_j^2/\operatorname{cap}_G(A_j)\), which is at least \(1/\sum_j\operatorname{cap}_G(A_j)\) by Cauchy–Schwarz. Empty pieces contribute zero. Taking the infimum over charges proves (11).

Apply (4) at each fixed source pair and its prescribed root, then (8), and only then average with the unchanged weights (9). Equations (10)–(11) give

\[
 \boxed{
 E_{Q_{w_N}}\operatorname{cap}_G(T_N\cap U_N)
 \le C_L m_N\log(2+N).}
 \tag{12}
\]

The probability estimate is sharper than Markov's inequality applied to (12). The same radius comparison without the intersection with \(U_N\), together with (4) and (7), gives the uniform tail

\[
 X_j:=\mathbf1_{\{x_j(a,b)\notin S\}}\operatorname{cap}_G(C_{x_j(a,b)}),
 \qquad Q_{w_N}(X_j>s)\le\frac{C}{1+s}\quad(s\ge0).
 \tag{12a}
\]

Each complete component is finite almost surely. To sum these possibly dependent variables, put \(a=h/(2m_N)\). If \(\sum_jX_j\ge h\), either some \(X_j>h\), or \(\sum_jX_j\mathbf1_{\{a<X_j\le h\}}\ge h/2\). The union bound and truncated layer cake give

\[
 \begin{aligned}
 Q_{w_N}\left(\sum_jX_j\ge h\right)
 &\le\frac{Cm_N}{1+h}
   +\frac2h\sum_j E[X_j\mathbf1_{\{a<X_j\le h\}}],\\
 E[X_j\mathbf1_{\{a<X_j\le h\}}]
 &\le aQ(X_j>a)+\int_a^hQ(X_j>s)\,ds\\
 &\le C\left[1+\log\frac{1+h}{1+a}\right]
 \le C[1+\log(2m_N)].
 \end{aligned}
 \tag{12b}
\]

No independence is needed. Capacity subadditivity therefore proves, for \(m_N\ge1\) and \(h>0\),

\[
 \boxed{
 Q_{w_N}(\operatorname{cap}_G(T_N)\ge h)
 \le\min\left\{1,\frac{Cm_N\log(2m_N)}h\right\}.}
 \tag{12c}
\]

This bound holds for the entire queried union, including portions outside the source region. In particular, for every fixed \(c>0\),

\[
 \boxed{
 Q_{w_N}\bigl(\operatorname{cap}_G(T_N\cap U_N)\ge cN\bigr)
 \le\min\left\{1,\frac{Cm_N\log(2m_N)}{cN}\right\}.}
 \tag{13}
\]

For a bounded nonempty template this is \(O(N^{-1})\); for \(m_N=o(N/\log N)\) it vanishes. An empty template has zero capacity. No Gaussian fourth-deficit hypothesis is needed in (12)–(13), beyond the two-sided Coulomb consequence of \(A_c>0\). The component factorization and the reflected arm bound are inherited; their use for mark-dependent exterior queries and the capacity estimate are the present deduction.

## Consequence for the attachment route

A separate, simpler obstruction applies to the earlier valid-fibre event for a nonempty plaquette family fixed in absolute lattice coordinates. Choose the first prescribed anchor endpoint \(u_N\). On that event the canonical native component, and hence the actual native component for every toggle outcome, contains \(u_N\). The native-to-augmented one-visit upper bound gives

\[
 Q_{w_N}(\mathcal A)
 \le Q_{w_N}(u_N\in S)
 \le\frac{F_N(u_N)^2}{V_N}
 \le\frac{C_f}{N},
 \quad F_N(u)=\sum_xw_{N,x}G(x,u),
 \tag{14}
\]

where \(\sup_uF_N(u)\le C_fN^2\) and \(V_N\asymp_fN^5\) follow from (1). Thus one such deterministic family's valid event cannot have a positive limiting probability, regardless of the size of the family. A union over many families or a genuine adaptive family changes this question and must retain its law.

Prescribing a family from the source marks avoids that particular absolute-anchor estimate. However, (13) still excludes obtaining macroscopic exterior capacity from only \(o(N/\log N)\) prescribed exterior vertices. On a valid attachment fibre, the full attachable union consists of vertices already in the actual native component together with the unselected exterior components queried at the opposite plaquette vertices. Therefore the distinction between native capacity and newly found exterior capacity remains explicit.

An adaptive rule that reads \(S\), an explored path, or previously observed parity components before selecting its roots lies outside (12). Its query locations can be biased toward large exterior components. The bounded inverse-load theorem in the preceding note pays a transformation once a useful family is found; it does not prove that this adaptive exploration finds macroscopic capacity. No such lower probability, quantitative continuation estimate, or critical single-loop mixing theorem was obtained in this batch. The full research problem remains open.
