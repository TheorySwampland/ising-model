# Partial parity saturation with an explicit coefficient tail

Unit **Ising 3.3.10**, batch **B40 / PPS40**, 2026-10-12 UTC. **Mathematical adoption complete: one full independent noncontributor review, scoped PASS with zero mathematical R1.** Contributors are **/root** and **/root/native_response_continuation**; the sole reviewer is **/root/batch24_integration**. Root actually received the complete review158 and handoff365 by 23:13:27 UTC; the writing author did so by 23:15:40 UTC, and root received its full author receipt128 by 23:17:55 UTC. The direct mathematical sources remain the published, exactly identified CWC37 and ORM27 mains, with all new arguments written in full below. Only this paragraph and the final freeze/adoption paragraph have changed. Contributor reception and integration add zero independent votes. Actual B40 publication awaits remote write and readback. Original target: **OPEN**.

For a fixed finite set of removed bonds, imposing only some of the feasible parity conditions gives an upper bound on the original same-source Ising loss. The omitted coefficients have an explicit price: their relative mass multiplies the off-diagonal source weight. The denominator remains the denominator of the actual full FK experiment; a deterministic distribution on coefficients is never substituted for the full vacuum law.

Optimizing over the finitely many partial conditions, while retaining the old all-open option, produces a budget no larger than either of CWC37's full-repair budgets. A finite square gives strict improvement. For the ordinary correlated obstacle, the physical comparison has this improved budget plus the same combined source fee \(2q(u)\). Neither the partial-conditioning cost nor its coefficient tail is controlled at the original macroscopic scale.

## 1. Original model and sources

Except for the explicitly identified finite-graph calibration, use the original zero-field, unit-coupling nearest-neighbor Ising model on \(\mathbb Z^3\) at \(\beta_c\). Let \(E\) be its undirected edge set, let \(K\subset E\) be finite, and put \(H=E\setminus K\), retaining every vertex. All infinite laws are the canonical increasing limits of finite free volumes. Set \(t=\tanh\beta_c\in(0,1)\), \(p=1-e^{-2\beta_c}\), and denote the free \(q=2\) FK laws by \(\phi_H,\phi_E\). The actual \(H\)-edge marginal of \(\phi_E\) is \(\psi_K\).

Write \(G_H(x,y)=\langle\sigma_x\sigma_y\rangle_H=\phi_H(x\leftrightarrow_Hy)\), and similarly for \(E\). For nonnegative summable sources, \(G_H(r,s)=\sum_{x,y}r_xs_yG_H(x,y)\). Define, for **every** \(z\ge0\) in \(\ell^1\), without a component restriction at this definition,
\[
\begin{split}
S_H(\omega;z)&=\sum_{x,y}z_xz_y\mathbf1_{\{x\leftrightarrow_Hy\}},\\
\operatorname{diag}(z)&=\sum_xz_x^2,\qquad
S_{H,\mathrm{off}}(z)=S_H(z)-\operatorname{diag}(z),\\
Q(z)&=\sum_{x\ne y}z_xz_y=\|z\|_1^2-\|z\|_2^2.
\end{split}
\tag{PPS1}
\]
The pairs are ordered. The diagonal in \(S_H\) and in the physical covariance is retained. All sums are bounded by \(\|z\|_1^2\); \(Q\) removes only the identically unchanged diagonal of a same-source bond-restoration loss. The **loss comparison** proved below requires \(z\) to lie in one deterministic \(H\)-component. Defining the budgets for all nonnegative sources is necessary for the later source-enlargement step.

The finite arguments use a finite free graph with homogeneous \(\beta>0\), its edge partition \(E_0=H\sqcup K\), and \(t=\tanh\beta\). They apply before the fixed-\(K\) passage in Section 5. No doubled coupling, external field, folded source, alternate Ising temperature or source-biased current law is used in the infinite critical conclusions.

## 2. Feasible labels and positive conditioning events

For a finite even vertex set \(A\), let \(I_A(\omega)\) indicate that every \(H\)-open cluster contains an even number of its marks. In particular \(I_\varnothing=1\). For \(B\subset K\), let \(\partial B\) be its odd-degree vertex set and put
\[
\mathcal B_K=\{B\subset K:\ |\partial B\cap C|\text{ is even
 for every deterministic }H\text{-component }C\}.
\tag{PPS2}
\]
These are exactly the labels having a finite \(H\)-edge repair \(R\) with \(\partial R=\partial B\). Necessity is handshaking in each component. For sufficiency, pair the finitely many marks in each component, connect each pair by a finite \(H\)-path, and take the symmetric difference of the paths. This proof includes finite \(H\)-components and does not require a bound on their diameter.

In the full cubic ambient graph, use the same deterministic repair set as [CWC37][CWC]:
\[
P(K)=\bigcup_{\substack{\Pi\text{ elementary coordinate plaquette}\\
                         \partial_2\Pi\cap K\ne\varnothing}}
             (\partial_2\Pi\setminus K),\qquad |P(K)|\le12|K|.
\tag{PPS3}
\]
It repairs every feasible label. Here is the finite argument. A finite even edge set is a symmetric difference of closed walks. In a closed walk word, commuting steps in different coordinate directions changes its mod-two edge set by one plaquette boundary. Grouping the coordinate directions then cancels opposite steps. Thus every finite cycle is a sum of finitely many plaquette boundaries. For a feasible \(B\), fill the finite cycle \(B\triangle R\). Keep only filling plaquettes meeting \(K\). Their boundary \(C\) has \(C\cap K=B\), since the discarded plaquettes have no \(K\)-edges. Hence \(C\setminus K\subset P(K)\) repairs \(B\). The cardinality bound uses four plaquettes per edge and at most three other edges per plaquette.

For a general finite ambient graph one may instead choose any common finite repair set; taking the union of one repair for each feasible label suffices. The cubic locality and cardinality estimate PPS3 is not claimed on that different graph.

Let
\[
\begin{aligned}
D_K(\omega)&=\sum_{B\subset K}t^{|B|}I_{\partial B}(\omega),\\
d_K&=\sum_{B\in\mathcal B_K}t^{|B|},\qquad Z_K=\phi_HD_K,\\
q_K(B)&=\frac{t^{|B|}\phi_H(I_{\partial B})}{Z_K},\qquad
d\psi_K=\frac{D_K}{Z_K}\,d\phi_H.
\end{aligned}
\tag{PPS4}
\]
The last line is the actual full-vacuum parity restriction and actual full-FK marginal, as in CWC8; its finite verification is also included in Section 3. An infeasible indicator is identically zero. The empty label has weight one, so \(1\le D_K\le d_K\) and \(1\le Z_K\le d_K\).

Choose a deterministic family \(\mathcal F\subseteq\mathcal B_K\) **containing the empty label as an element**, and set
\[
d_{\mathcal F}=\sum_{B\in\mathcal F}t^{|B|}\ge1,\qquad
T_{\mathcal F}=d_K-d_{\mathcal F},\qquad
\mathsf E_{\mathcal F}=\bigcap_{B\in\mathcal F}\{I_{\partial B}=1\}.
\tag{PPS5}
\]
Each \(I_A\) is increasing: merging clusters preserves the property that every cluster carries even parity. Thus \(\mathsf E_{\mathcal F}\) is increasing. Write \(\mathsf P_K=\{\text{all }P(K)\text{ edges open}\}\), which is CWC's \(\mathsf Q_K\). Each feasible label has its prescribed repair inside \(P(K)\) open there, so \(\mathsf P_K\subseteq\mathsf E_{\mathcal F}\). The all-open event of an empty repair set is the whole space.

In a finite free volume, the single-edge conditional open probability of \(q=2\) FK is either \(p\) or \(p/(2-p)=t\), depending on connectivity of its endpoints without that edge. Successively requiring the finitely many repair edges to be open gives \(\phi_H(\mathsf E_{\mathcal F})\ge\phi_H(\mathsf P_K)\ge t^{|P(K)|}>0\), without edge independence. The fixed-cylinder lower bound passes to the canonical free limit as proved in Section 5. The event is fixed before the subsequent FK sample. On it, \(D_K=d_{\mathcal F}+D_{\mathrm{tail}}\), where \(0\le D_{\mathrm{tail}}\le T_{\mathcal F}\).

For every nonnegative summable \(z\), define
\[
C_K^{\mathcal F}(z)
=\phi_H(S_H(z)\mid\mathsf E_{\mathcal F})-\phi_HS_H(z)
=\sum_{x,y}z_xz_y\!
 \left[\phi_H(x\leftrightarrow_Hy\mid\mathsf E_{\mathcal F})
                  -\phi_H(x\leftrightarrow_Hy)\right].
\tag{PPS6}
\]
FK association makes every bracket nonnegative, so \(0\le C_K^{\mathcal F}(z)\le\|z\|_1^2\), and \(C_K^{\mathcal F}\) increases under pointwise nonnegative source enlargement. This uses association of the **unconditioned** law with the increasing event, not association of the conditioned law.

The ratios \(t^{|B|}/d_K\) form a deterministic distribution on feasible coefficients. They are useful for specifying the omitted coefficient mass, but they are not \(q_K\) in PPS4. The latter retains its correlation weight and its full normalizer.

## 3. The conditional spin-color numerator

First work in the finite free experiment. Given the \(H\)-edge FK configuration, assign independent symmetric signs to its open clusters. Their spin law is the Edwards–Sokal conditional color law. Restoring the \(K\)-interactions multiplies it by
\[
\prod_{\{a,b\}\in K}e^{\beta\sigma_a\sigma_b}
=(\cosh\beta)^{|K|}\sum_{B\subset K}t^{|B|}\sigma_{\partial B}.
\]
Its color expectation is the common factor times \(D_K\). Conditional on the spins, the existing \(H\)-bonds still have their original independent Edwards–Sokal law. Adding the \(K\)-bonds according to the same conditional rule therefore produces the actual full joint FK/spin law. Normalization cancels the common \(\cosh\) factor and proves the marginal density in PPS4.

The vacuum formula there can also be checked directly: restricting a zero-source even edge set to \(K\) leaves an \(H\)-edge set with boundary \(\partial B\). Its partition sum divided by the zero-source \(H\) partition sum is \(\langle\sigma_{\partial B}\rangle_H=\phi_H(I_{\partial B})\). Summation over \(B\) gives the same \(Z_K\). This is the full vacuum restriction, including the actual boundary weight.

With \(\sigma_x\sigma_y\) inserted into the color expectation the numerator is
\[
N_{xy}(\omega)=\sum_{B\subset K}t^{|B|}
 I_{\partial B\triangle\{x\}\triangle\{y\}}(\omega).
\tag{PPS7}
\]
For \(x=y\), symmetric difference removes both extra marks and \(N_{xx}=D_K\). For every event \(A\) measurable in the \(H\)-edges, the normalized finite-experiment identity is
\[
\phi_E\!\left(\mathbf1_A\mathbf1_{\{x\leftrightarrow_Ey\}}\right)
 =Z_K^{-1}\phi_H(\mathbf1_A N_{xy}).
\tag{PPS8}
\]
Indeed the left side equals the full joint expectation of \(\mathbf1_A\sigma_x\sigma_y\), by first conditioning on all full FK edges. Expanding the added spin interactions before averaging the original \(H\)-cluster colors gives the right side. Thus \(N_{xy}/D_K\) is a genuine conditional full-connection probability. The integral identity PPS8 will suffice below, so no unsupported infinite-color conditional representation is needed.

Now suppose \(x,y\) lie in the same **deterministic** \(H\)-component. An infeasible \(B\) contributes zero to \(N_{xy}\): toggling two vertices in that same component leaves unchanged the parity in every deterministic component, whereas the all-even open-cluster event requires each such total parity to be even. This conclusion would fail for two endpoints in different deterministic components.

On \(\mathsf E_{\mathcal F}\), every selected label has all its open-cluster parities even. Toggling \(x,y\) then preserves that property exactly when the two endpoints are already in the same \(H\)-open cluster:
\[
I_{\partial B\triangle\{x\}\triangle\{y\}}
=\mathbf1_{\{x\leftrightarrow_Hy\}}
\quad\text{on }\mathsf E_{\mathcal F},\qquad B\in\mathcal F.
\tag{PPS9}
\]
This includes \(x=y\). For the same-component source \(z\), put \(N_{\mathrm{off}}(z)=\sum_{x\ne y}z_xz_yN_{xy}\). Every omitted feasible indicator is at most one, and the infeasible terms vanish as just proved. Hence
\[
N_{\mathrm{off}}(z)
\le d_{\mathcal F}S_{H,\mathrm{off}}(z)+T_{\mathcal F}Q(z)
\quad\text{on }\mathsf E_{\mathcal F}.
\tag{PPS10}
\]
The diagonal is exactly \(D_K\operatorname{diag}(z)\). It is not charged to the omitted-label bound.

## 4. Partial-saturation comparison and finite optimization

Full FK association applies to the increasing full-source connection sum and the increasing \(H\)-event:
\[
G_E(z,z)=\phi_ES_E(z)
\le\phi_E(S_E(z)\mid\mathsf E_{\mathcal F}).
\]
Let \(s_{\mathcal F}(z)=\phi_H(S_{H,\mathrm{off}}(z)\mid\mathsf E_{\mathcal F})\) and \(\tau_{\mathcal F}=\phi_H(D_{\mathrm{tail}}\mid\mathsf E_{\mathcal F})\). PPS8 and PPS10 give the **actual** conditional ratio
\[
\begin{split}
\phi_E(S_{E,\mathrm{off}}(z)\mid\mathsf E_{\mathcal F})
&=\frac{\phi_H(N_{\mathrm{off}}(z)\mid\mathsf E_{\mathcal F})}
        {d_{\mathcal F}+\tau_{\mathcal F}}\\
&\le\frac{d_{\mathcal F}s_{\mathcal F}(z)+T_{\mathcal F}Q(z)}
              {d_{\mathcal F}+\tau_{\mathcal F}}
\le s_{\mathcal F}(z)+\frac{T_{\mathcal F}}{d_{\mathcal F}}Q(z).
\end{split}
\tag{PPS11}
\]
The final step uses only \(\tau_{\mathcal F}\ge0\) and \(s_{\mathcal F}(z)\ge0\). In particular the full marginal density need not be constant on \(\mathsf E_{\mathcal F}\). There is no random-denominator/mean-denominator exchange: numerator and denominator are the two deterministic conditional expectations resulting from PPS8.

Restoring the equal diagonal terms, and subtracting the same original \(G_H(z,z)\), yields
\[
\boxed{\quad
0\le G_E(z,z)-G_H(z,z)
\le C_K^{\mathcal F}(z)+
          \frac{T_{\mathcal F}}{d_{\mathcal F}}Q(z),
\quad z\text{ supported in one deterministic }H\text{-component}.
\quad}
\tag{PPS12}
\]
The lower bound is ferromagnetic bond monotonicity. A single-site source has \(Q(z)=0\) and an identically zero same-source loss, as the formula requires.

If \(d_{\mathcal F}\ge(1-\varepsilon)d_K\), \(0\le\varepsilon<1\), then
\[
\frac{T_{\mathcal F}}{d_{\mathcal F}}Q(z)
\le\frac{\varepsilon}{1-\varepsilon}\,Q(z).
\tag{PPS13}
\]
Here coefficient mass is measured by \(t^{|B|}/d_K\), not by the true vacuum law \(q_K\).

For the full family \(\mathcal F=\mathcal B_K\), the tail is zero and \(\mathsf E_{\mathcal F}=\mathsf J_K:=\{D_K=d_K\}\); thus \(C_K^{\mathcal B_K}=C_K^J\). For \(\mathcal F=\{\varnothing\}\), the event is the whole space, the conditional increment is zero, and PPS12 becomes the coarse but valid \((d_K-1)Q(z)\) bound.

Also retain \(C_K^P(z)=\phi_H(S_H(z)\mid\mathsf P_K)-\phi_HS_H(z)\), with the exact common repair set PPS3. On \(\mathsf P_K\), every feasible label is saturated, so \(D_K=d_K\) and the same-component numerator is \(d_K\mathbf1_{\{x\leftrightarrow_Hy\}}\). Repeating PPS8–11 with this increasing event proves the CWC37 bound \(G_E(z,z)-G_H(z,z)\le C_K^P(z)\). This is an explicit reconstruction at the same genuine conditional law.

There are finitely many families for fixed \(K\). Define, for **all** \(z\ge0\) in \(\ell^1\),
\[
\mathsf B_K(z)=
\min\left\{C_K^P(z),\quad
 \min_{\substack{\mathcal F\subseteq\mathcal B_K\\
                  \varnothing\in\mathcal F}}
 \left[C_K^{\mathcal F}(z)+
             \frac{d_K-d_{\mathcal F}}{d_{\mathcal F}}Q(z)\right]\right\}.
\tag{PPS14}
\]
Every entry in this finite minimum is nonnegative and source-monotone: PPS6 gives that property for the conditional increments, and \(Q\) has nonnegative off-diagonal coefficients. A minimum of finitely many source-monotone functions is source-monotone even if its optimizer changes. Each entry separately bounds the same-component loss. Consequently
\[
\begin{gathered}
0\le G_E(z,z)-G_H(z,z)\le\mathsf B_K(z)
\quad\text{for a source in one deterministic }H\text{-component},\\
0\le\mathsf B_K(z)\le\min\{C_K^P(z),C_K^J(z)\}
\le\|z\|_1^2\qquad\text{for every }z\ge0.
\end{gathered}
\tag{PPS15}
\]
The optimizer may depend on the fixed graph and deterministic source, or on the quenched obstacle before its fresh FK sample. It cannot be selected from the realized FK configuration. Finite lattice edge sets and their label families form countable collections, and a fixed order breaks ties. No claim is made that conditioning on a larger label family orders the conditional laws; such an order is unnecessary.

## 5. Fixed-\(K\) passage, including finite deterministic components

Here are the limit details for the infinite critical free laws. They also explain why the finite color calculation has not been applied to an invented infinite conditional experiment.

First fix \(K\) and a finite source support. Take a free box containing \(K\), \(P(K)\), the source sites, and finite \(H\)-path witnesses for every pair of relevant vertices lying in the same deterministic \(H\)-component. There are only finitely many relevant vertices, namely \(V(K)\) and the source support. Such witnesses exist by the definition of a component, also when that component is finite. The common repair set ensures that box feasibility and full-\(H\) feasibility already agree. The additional witnesses ensure agreement of all needed same-component source relations. These properties persist in every larger box.

Couple the increasing free-box \(H\)-FK laws monotonically after padding exterior edges closed. For a finite mark set, every connection in the limiting configuration has a finite open path, whose finitely many edges are eventually present in the coupled sequence. Since there are finitely many marked pairs, their connection partition eventually agrees with the limiting partition. Equivalently, \(I_A\) is an increasing union of finite pairing-path cylinder events. Thus all the finitely many indicators in \(D_K,N_{xy}\) and \(\mathsf E_{\mathcal F}\) converge. They are bounded by a deterministic finite sum of coefficients. The same argument applies to the increasing full-graph free laws and their \(H\)-edge restrictions.

For any bounded \(H\)-cylinder observable, the finite identity PPS8 therefore passes by bounded convergence. Cylinder events determine finite measures on the countable edge configuration space, so equality extends to every \(H\)-measurable event, including \(\mathsf E_{\mathcal F}\). Taking \(x=y\) gives the full marginal density as well. On boxes containing \(P(K)\), the bound \(t^{|P(K)|}>0\) holds uniformly for each \(\phi_H(\mathsf E_{\mathcal F})\); \(D_K\ge1\) and \(Z_K\le d_K\) then give positive full-law conditional denominators too. This is the fixed-\(K\) passage underlying the source CWC8, now applied also to the two-mark numerator.

Association can either be passed first for finite cylinders and then finite-path approximations, or applied to the limiting free FK law and those approximations. In both cases it is association of the actual unconditioned full or retained law. No arbitrary increasing tilt or conditioned law is assumed associated.

Finally, for a nonnegative summable \(z\) in one deterministic component, increase finite truncations of its support. All physical quadratic sums converge separately and are bounded by \(\|z\|_1^2\). Conditional sums converge by nonnegative summation with their fixed positive denominators. \(Q(z)\) also increases to its full value. Since the family collection is finite for fixed \(K\), its minimum converges as well. This proves PPS12–15 for the announced infinite free laws and all such sources. It also proves the definitions and source monotonicity for arbitrary nonnegative summable sources without imposing the loss comparison on sources meeting different deterministic components.

The order here is fixed \(K\), finite source, free volume; then the source truncation is removed. There is no growing-\(K\) conditional limit, uniform path-length estimate, or common scale-dependent free-box bound.

## 6. One combined source charge for a finite vertex obstacle

Fix a deterministic \(0\ne w\ge0\) in \(\ell^1(\mathbb Z^3)\), and write \(V_w=G_E(w,w)>0\). For a finite vertex obstacle \(O'\), let \(K(O')\) consist of every edge incident to it, put \(H=E\setminus K(O')\), and set
\[
z=w\mathbf1_{O'^c},\qquad
w_\infty=w\mathbf1_{C_\infty(O')},\qquad b=w-w_\infty.
\tag{PPS16}
\]
Here \(C_\infty(O')\) is the unique infinite deterministic retained component. To see uniqueness, take a box containing \(O'\); its exterior is connected and unchanged, and every infinite component must reach that exterior. All deleted vertices are isolated in the spanning graph \(H\), and \(z\) removes their source.

Since \(0\le w_\infty\le z\le w\), nonnegative kernels, the exact quadratic expansion, the one-component inequality and source monotonicity give
\[
\begin{split}
0\le V_w-G_H(z,z)
&\le [G_E(w_\infty,w_\infty)-G_H(w_\infty,w_\infty)]
       +2G_E(b,w)-G_E(b,b)\\
&\le\mathsf B_{K(O')}(w_\infty)+2G_E(b,w)-G_E(b,b)\\
&\le\mathsf B_{K(O')}(z)+2G_E(b,w).
\end{split}
\tag{PPS17}
\]
If \(w_\infty=0\), its comparison is immediate. The first source is supported in one deterministic component; the last source may meet several, and only monotonicity of the **defined budget**, not the one-component loss theorem, is used in that last step. The negative \(G_E(b,b)\) may be dropped because it is nonnegative. This complete algebra is reproduced here and uses no B38 theorem or adoption status.

Now use the actual ordinary interlacement obstacle \(\mathcal O^u\), independently of the Ising/FK experiments. Its native walk has rate one on each of the six outgoing nearest-neighbor edges; write \(g=G_{\rm srw}/6\), \(\gamma=g(0,0)\), and \(P(\mathcal O^u\cap A=\varnothing)=e^{-u\operatorname{cap}_g A}\). Its trajectory intensity is \(\nu_g=6\nu_{\rm srw}\), normalized by \(\nu_g(W_A^*)=\operatorname{cap}_gA\), where \(W_A^*\) is the class of trajectories hitting \(A\). Thus native level \(u\) is standard level \(6u\), as fixed in CWC37. Define \(q(u)=P(0\text{ is not in any infinite component of }\mathbb Z^3\setminus\mathcal O^u)\).

Let \(O'\subseteq\mathcal O^u\) be any measurable **finite** selection made before its fresh quenched FK sample. It may depend on the entire obstacle field. A full-vacant infinite component persists after the partial deletion, so
\[
\begin{split}
\{x\notin C_\infty(O')\}
&\subseteq\{x\text{ is not in a full-vacant infinite component}\},\\
E[2G_E(b,w)]
&\le2q(u)\sum_xw_x(G_Ew)(x)=2q(u)V_w.
\end{split}
\tag{PPS18}
\]
The second line uses stationarity and Tonelli with the same deterministic nonnegative \(w\); no independence between the selected source mask and the obstacle is assumed. The discarded source \(b\) combines deleted endpoints and retained finite components, so there is no additional endpoint fee.

For an induced vertex set \(D\), let \(V_w(D)\) be the original free Ising quadratic sum, with absent endpoints contributing zero. Since \(G_H(z,z)=V_w(O'^c)\), PPS17–18 yield
\[
0\le1-\frac{EV_w(O'^c)}{V_w}
\le\frac{E\,\mathsf B_{K(O')}(w\mathbf1_{O'^c})}{V_w}+2q(u).
\tag{PPS19}
\]
Finite lattice subsets form a countable family. Each quenched budget is defined by finitely many bounded conditional kernels with positive denominators, and PPS15 bounds it by \(\|w\|_1^2\). This supplies the needed measurability and integrability even for an unbounded random finite obstacle. The minimizing option and family are chosen before FK; no posterior choice from fresh clusters is allowed.

## 7. Full correlated obstacle and the actual response measure

The following passage uses the published [ORM27][ORM] at its precise original-model assumptions. Write \(\mathcal V^u=(\mathcal O^u)^c\) and
\[
\begin{split}
A_w(u)&=\frac{EV_w(\mathcal V^u)}{V_w},\\
\mathcal H_w(s)&=
 E\sum_{x,y\in\mathcal V^s}w_xw_yG_{\mathcal V^s}(x,y)
                   \operatorname{cap}_g\{x,y\},\\
\mathcal I_w(u)&=
 V_w-EV_w(\mathcal V^u)-\int_0^u\mathcal H_w(s)\,ds.
\end{split}
\tag{PPS20}
\]
For repeated endpoints, \(\operatorname{cap}_g\{x,x\}=\gamma^{-1}\), so the diagonal is not counted twice. All capacities are probe capacities, distinct from the original Ising kernels \(G_D\).

For clarity, the operative measure construction is as follows. In a finite free vertex window \(J\), the true trajectory-trace rates are \(\nu_J(T)=\nu_g\{w^*:\operatorname{range}(w^*)\cap J=T\}\) for nonempty \(T\subseteq J\). Their total is \(\operatorname{cap}_gJ\), and the sum over traces hitting a fixed \(A\subseteq J\) is \(\operatorname{cap}_gA\). For \(D\subseteq J\), the retained-endpoint response is
\[
R_J(D)=\sum_{\varnothing\ne T\subseteq J}\nu_J(T)
 \sum_{x,y\in D\setminus T}w_xw_y
       [G_D(x,y)-G_{D\setminus T}(x,y)]\ge0.
\tag{PPS21}
\]
Set \(\mathcal H_{w,J}(u)=E\sum_{x,y\in J\setminus\mathcal O^u}w_xw_yG_{J\setminus\mathcal O^u}(x,y)\operatorname{cap}_g\{x,y\}\), with the finite free kernel on that retained graph. Splitting each finite jump into removed-endpoint and retained-endpoint pairs gives exactly
\(-\frac{d}{du}EV_w(J\setminus\mathcal O^u)=\mathcal H_{w,J}(u)+ER_J(J\setminus\mathcal O^u)\).
This is the generator of the actual correlated trace union process, not independent single-site deletion. Integrating it before passing to infinite volume gives \(\mathcal I_w\) in PPS20.

The needed physical approximation is uniform over deterministic induced domains. Let \(\Lambda_N=[-N,N]^3\cap\mathbb Z^3\), \(W=\|w\|_1\), and \(m_N(x)\) be the plus magnetization in the original full box. ORM14–15 prove
\[
\begin{split}
0\le G_D(x,y)-G_{D\cap\Lambda_N}(x,y)
&\le2[m_N(x)+m_N(y)],\quad x,y\in D\cap\Lambda_N,\\
0\le V_w(D)-V_w(D\cap\Lambda_N)
&\le E_N(w):=
2W\sum_{x\notin\Lambda_N}w_x+
4W\sum_{x\in\Lambda_N}w_xm_N(x)\longrightarrow0.
\end{split}
\tag{PPS22}
\]
Here is the operative proof and its premise. In a larger finite free graph, condition outside \(\Lambda_N\). The retained inner law and the free inner law are sandwiched by the same all-plus/all-minus boundary laws using shared heat-bath clocks and uniforms. A spin mismatch is bounded by their disagreement, whose probability is the retained plus magnetization. GKS embeds that magnetization below \(m_N(x)\) of the full original box. A two-spin product changes by at most twice the sum of the two mismatch indicators. This gives the first bound; the source tail and summation give the second. The established original critical zero-magnetization theorem gives \(m_N(x)\to0\); summability gives the displayed limit. This uses its zero limit, with no rate or new audit of the original magnetization proof.

The same estimate applies to endpoint-capacity sums because \(\gamma^{-1}\le\operatorname{cap}_g\{x,y\}\le2\gamma^{-1}\). It gives uniform finite-window approximation of \(EV_w(\mathcal V^u)\) and \(\mathcal H_w(u)\). On compact intensity intervals the integrated finite responses therefore converge uniformly to PPS20. Each finite cumulative response is continuous, nondecreasing and zero at zero, so the limit is too. Thus \(\mathcal I_w\) is the cumulative function of the nonnegative atomless retained-response measure already constructed in ORM, and \(0\le\mathcal I_w(u)/V_w\le1-A_w(u)\). No pointwise infinite response density or absolute continuity is inferred.

Use the actual finite obstacle truncations \(O_N=\mathcal O^u\cap\Lambda_N\). Set \(D_N=O_N^c\), \(D=(\mathcal O^u)^c\). They have the same intersection with \(\Lambda_N\), and \(D\subseteq D_N\). Hence PPS22 and domain monotonicity give the pointwise bound
\[
0\le V_w(D_N)-V_w(D)\le E_N(w)\longrightarrow0.
\tag{PPS23}
\]
The convergence and its obstacle expectation hold at each fixed \(w,u\). This conclusion concerns physical covariances; no monotonicity or convergence of the conditional budgets is needed.

Define the new and old annealed budgets at this fixed source and level by
\[
\begin{split}
\mathfrak B_w(u)&=
 \liminf_{N\to\infty}\frac{
 E\,\mathsf B_{K(O_N)}(w\mathbf1_{O_N^c})}{V_w},\\
\mathfrak W_w(u)&=
 \liminf_{N\to\infty}\frac{
 E\min\{C_{K(O_N)}^P(w\mathbf1_{O_N^c}),
        C_{K(O_N)}^J(w\mathbf1_{O_N^c})\}}{V_w}.
\end{split}
\tag{PPS24}
\]
The second quantity is exactly CWC37's budget with the same obstacle, source, repair set and normalization. Both finite minima are taken **before** obstacle expectation; the scalar liminf is taken **after** expectation. PPS15 implies the pointwise budget domination at each \(N\), hence domination of these liminfs. Taking the scalar liminf in PPS19, using PPS23 on its convergent left side, proves
\[
\boxed{\qquad
0\le\frac{\mathcal I_w(u)}{V_w}
\le1-A_w(u)\le\mathfrak B_w(u)+2q(u),
\qquad 0\le\mathfrak B_w(u)\le\mathfrak W_w(u).
\qquad}
\tag{PPS25}
\]
There is no exchange of liminf with expectation, no minimum moved outside expectation, and no conditioning on an infinite union of all repair edges or an infinite saturation event.

For the unchanged Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\), this holds for every real \(R\ge1\), in the full original variance normalization, and in particular at native ordinary intensity \(u_R=\alpha/R\). The free volume and physical obstacle cutoff are already removed at fixed \(R,w_R,u_R\) before an outer real-\(R\) limit. No common cutoff rate \(N(R)\) is obtained. This batch needs no first-order or \(C^1\) assertion about \(q(u)\), and uses no pending B38 result.

The tail still has its actual price. A selected family's term, after normalization, is
\[
\frac{C_K^{\mathcal F}(z)}{V_w}
+\frac{T_{\mathcal F}}{d_{\mathcal F}}\frac{Q(z)}{V_w}.
\]
PPS13 only controls its coefficient. It does not pay \(Q(z)/V_w\), nor make the conditioned connection increment small. For obstacle-dependent families these costs must be averaged under the actual obstacle law before taking the stated liminf. No quantitative small-tail selection or estimate of \(\mathfrak B_{w_R}(\alpha/R)\) is proved here.

## 8. Exact finite calibration: strict reduction is possible

This is an actual **finite four-vertex nearest-neighbor square**, with free boundary and homogeneous \(\beta>0\); it is not an example asserted in the infinite critical cubic model. Remove one edge \(K=\{e\}\), whose endpoints are \(a,b\). The retained graph \(H\) is a path of length three. Let \(z=\delta_a+\delta_b\), so \(Q(z)=2\). Both labels are feasible and \(d_K=1+t\).

The source endpoints have
\[
G_H(a,b)=t^3,\qquad
G_E(a,b)=\frac{t+t^3}{1+t^4}.
\tag{PPS26}
\]
The first formula is the tree expansion. The second follows because the even subgraphs of the single cycle are the empty set and the full cycle, whereas the two-point numerator has the direct edge and the complementary three-edge path.

The entire retained path is a common repair set in this finite graph. Its all-open event and full saturation are both the event \(a\leftrightarrow_Hb\). Consequently
\[
C_K^P(z)=C_K^J(z)=2(1-t^3),\qquad
C_K^{\{\varnothing\}}(z)+(d_K-1)Q(z)=2t.
\tag{PPS27}
\]
There are only the empty-label family and the full family in the optimization, so \(\mathsf B_K(z)=\min\{2t,2(1-t^3)\}\). The actual same-source loss is
\[
G_E(z,z)-G_H(z,z)
=\frac{2t(1-t^6)}{1+t^4}\le2t.
\tag{PPS28}
\]
At \(t=1/4\), this loss is \(4095/8224\), the optimized partial budget is \(1/2\), and both full-repair increments are \(63/32\). Thus the optimized budget is strictly smaller than each old increment on this finite genuine Ising experiment.

This example also displays the difference between coefficient mass and true vacuum mass:
\[
\frac{t^{|\{e\}|}}{d_K}=\frac{t}{1+t},\qquad
q_K(\{e\})=\frac{t\,\phi_H(a\leftrightarrow_Hb)}{Z_K}
          =\frac{t^4}{1+t^4}.
\tag{PPS29}
\]
At \(t=1/4\) these are \(1/5\) and \(1/257\), respectively. The comparison used the latter law wherever a physical vacuum restriction was relevant; it used the former only for its explicitly labeled coefficient remainder. The calculation is exact finite Ising algebra. No simulation, enumeration, numerical optimizer or computer algebra supports the claims, and no macroscopic critical consequence follows from this calibration.

## 9. Exact sources, actual readings and formation credit

The two direct local sources have equal evidentiary status with any other unit: their use here is by their actual hypotheses and proofs, not by unit numbering or an accumulated review count.

| Direct source | Exact mathematical identity and adopted role |
| --- | --- |
| [CWC37][CWC] | Published commit **9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26**; canonical **43,498 B / 455 LF**, blob **771c76d6a98d8cf99730c0db1e72f7b01924a608**, SHA256 **0105854b440f03df34c63305c292349c47b19a1900a4cf6c1ea086ae431d088d**. The actual vacuum/FK identities, finite plaquette repair, fixed-\(K\) free-law passage and old conditional budget are the adopted source. Their operative proofs are reconstructed above where needed. |
| [ORM27][ORM] | Published commit **4903a290a54b0547c9d31fc6ddbceeede021ccf0**; canonical **22,312 B / 255 LF**, blob **70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c**, SHA256 **a8404386f5d1f804ff9109b7127d15e8171f5320bf6a4f4ee0e3e59228bd5137**. The original-model uniform induced-domain estimate, integrated retained-response measure and fixed-source physical limit are adopted at their exact stated assumptions. |

The continuation author historically coauthored and completely read CWC37's initial **455 LF** in ranges **1–160 / 161–320 / 321–455**. Its initial mathematical identity was **42,811 B**, blob **e0ec8d3fa53dc8a41b3757a34232bf7fb0065af9**, SHA256 **7f7c63d844d984bf1a1dc62be32c002653b44d372bf3b6c5de77daa70ba85e29**. Before B40, the author actually read the full **49-LF** status diff and the new canonical paragraphs **3/445**, and verified that reversing exactly those changes reproduces the original bytes. The B37 publication receipt was completely read in all **16 LF** by **22:29:20 UTC**: **712 B**, blob **4da9cfa6cf3f5d09071df8a58436cc9c18953bbb**, SHA256 **087a3589804cfe24656780276d2223f608c10058febc7db314a339d1f140036b**. Root's actual remote readback at **22:28:15 UTC** is attributed to root; the continuation author did not perform a second remote publication audit.

In B40 the continuation author freshly read CWC's complete operative LF **60–221**, and freshly read **all 255 LF** of ORM in **1–135 / 136–255**, finishing these source displays by **22:44:51 UTC**. These are the actual direct reads used here. Reading their bibliographies does not constitute a new full audit of peer GR/LP/QF, the separate ORM review, the NCO/FOC ancestors, or their reviewers' sources. Standard finite Edwards–Sokal, FK association and GKS are used as classical ingredients, with their actual finite experiments and applications written above. The original critical zero-magnetization premise is the established theorem recorded in ORM; this batch does not newly audit its full primary proof or claim a rate.

Root supplied the complete precursor **batch40-root-partial-parity-saturation-formation.md**, **12,948 B / 169 LF**, blob **9be84d83865af42d9828adb3ce8347007f4a6691**, SHA256 **b02034e4ea9366c9096396cd103ebacf413c89a4cae5ea327f3681ee3ad0db8b**. The continuation author actually read all **169 LF** and verified its identity by **22:42:08 UTC**. It contains PP1–16: the partial-color numerator, explicit tail comparison, finite optimization, proposed fixed-source application and square calibration. Root's historical CWC/ORM source readings reported there remain root's readings.

The continuation author independently reconstructed that proposal as a contributor, made the distinction between budget definitions for arbitrary sources and the single-component loss theorem explicit, supplied the complete finite-to-infinite two-mark identity and conditional-denominator passage including finite deterministic components, reproduced the common repair and full-obstacle response proofs, and added the explicit finite calibration of true vacuum versus coefficient mass. These are formation contributions, not independent review votes. Prior B38 reviewing did not make its theorem an input: the combined source algebra and physical passage are proved here from the named published sources. No B39 formation was read or used.

[CWC]: https://github.com/TheorySwampland/ising-model/blob/9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/conditional-wiring-cavity-bound.md
[ORM]: https://github.com/TheorySwampland/ising-model/blob/4903a290a54b0547c9d31fc6ddbceeede021ccf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/obstacle-response-measure.md

## 10. Adoption boundary and remaining problem

The finite partial-saturation comparison is a genuine upper bound for the same original source in one deterministic retained component. Its optimized budget is pointwise no larger than the old full-repair budget, and the square shows that equality is not automatic. The full-obstacle result is the fixed-source upper comparison PPS25. It does not provide a positive response lower bound, a response collapse theorem, a scale-uniform small tail, a native-capacity estimate or a Binder consequence.

The original Gaussian source and variance have been preserved. The non-Gaussian limiting law, fixed pure-power normalization for all real meshes, OS reconstruction and Möbius/conformal covariance remain unproved. A useful partial family must pay both its actual conditioned-connection increment and its coefficient remainder multiplied by \(Q/V_w\) under the original correlated obstacle; no such macroscopic payment is supplied here.

**Freeze/adoption boundary.** The initial complete B40 candidate, its source and byte-identical scratch mirror were frozen before the sole complete noncontributor review. Their historical pending state is preserved verbatim in the original source and freeze records. The entire 399-LF candidate has now received scoped PASS, zero mathematical R1, and both forming authors have actually received the complete review and handoff; root has also received the full writing-author receipt. The two status changes invert exactly to the reviewed initial bytes. No formula, operative proof, denominator, component restriction or limit order has changed. Status, documentation and navigation add no independent vote. Source proofs remain credited at their actual scope; no B38/B39 premise or predecessor vote is imported. Actual publication awaits remote write and readback. Other units remain outside this unit write scope. The original problem remains **OPEN**.
