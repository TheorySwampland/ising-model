# First-order finite-cavity intensity and a combined Ising source charge

Unit **Ising 3.3.10**, batch **B38 / FCR38**, 2026-10-12 UTC. Contributors: **/root** and **/root/protected_patterns_continuation**. The complete frozen candidate received one full independent noncontributor review from **/root/native_response_continuation**, scoped PASS with zero mathematical R1. Root actually received the entire review and handoff by 22:42:04 UTC; the writing author did so by 22:44:41 UTC. Both accept the complete scope, and mathematical adoption is complete. CWC37 was published as **9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26**; its later status-only mapping and publication reception preserve the exact mathematical input identified in Section 7. These two status paragraphs supersede the historical pending states recorded at initial freeze. Author formation, reception and integration add zero independent votes. B38 publication is pending its actual remote write and readback. Original target: **OPEN**.

The ordinary interlacement finite-cavity probability has the expansion
\[
 f(u)=\kappa_f u+O(u^{3/2}),\qquad 0<\kappa_f<\infty.
\]
The coefficient is exactly the intensity of a single trajectory that avoids the origin and leaves it in a finite vacant component. Finite boxes approximate that coefficient with a stretched-exponential error. For the original Ising source, the geometric error in CWC37's conditional-budget comparison can be combined into the single term \(2q(u)=2\kappa u+O(u^{3/2})\), where \(q(u)\) is nonmembership in the infinite vacant component and \(\kappa=\kappa_f+\gamma^{-1}\). The primary regularity and percolation estimates are existing results; the proofs below specify their normalization and derive the coefficient and comparison applications. They do not estimate the remaining conditional FK budget.

## 1. Actual normalization and primary inputs

Write \(G_{\rm srw}(x,y)=\sum_{n\ge0}P_x(S_n=y)\) for the discrete simple-walk Green function used by the primary papers. Our walk has rate one on each of its six directed nearest-neighbor edges; the expected holding time per visit is \(1/6\). Thus
\[
g(x,y)=G_{\rm srw}(x,y)/6,\qquad
\operatorname{cap}_g K=6\operatorname{cap}_{\rm srw}K,\qquad
\mathcal O^u\stackrel{\rm law}=\mathcal I^{\,6u}.
\tag{FCR1}
\]
The capacity identity follows either by rescaling the minimum energy or by the actual equilibrium formula. It preserves the ordinary avoidance law \(P(\mathcal O^u\cap K=\varnothing)=e^{-u\operatorname{cap}_gK}\). Set \(\gamma=g(0,0)\), \(a=\gamma^{-1}\), and \(\mathcal V^u=\mathbb Z^3\setminus\mathcal O^u\). For integers \(L\ge1\), write \(Q_L=\{x\in\mathbb Z^3:\|x\|_\infty\le L\}\) and \(\partial Q_L=\{x:\|x\|_\infty=L\}\), the internal boundary.

The first primary input is Drewitz–Ráth–Sapozhnikov, [Local percolative properties of the vacant set of random interlacements with small intensity](https://arxiv.org/abs/1206.6635v3), Theorem 1.1, equation (1.2). For every \(d\ge3\), there are \(v_1>0,C<\infty,\eta>0\) such that, uniformly for \(0\le v\le v_1\) and integer \(L\ge1\), the probability that the vacant infinite component fails to intersect the sup-norm box \(Q_L\) is at most \(C e^{-L^\eta}\). The theorem directly concerns the infinite component. No substitution of a merely large finite cluster is involved. Their Section 2.1 defines their balls using the sup norm. Sections 2.2–2.3 give the discrete Green normalization, actual entrance law \(Q_K\), and Poisson intensity \(\nu_{\rm srw}(dw^*)\,dv\).

The second primary input is Sznitman, [On the \(C^1\)-property of the percolation function of random interlacements and a related variational problem](https://arxiv.org/abs/1910.04737), [author's 2020 PDF](https://math.ethz.ch/content/dam/ethz/special-interest/math/department/Research/Research_Groups/Sznitman/Publications/2020_c1property.pdf). His \(\theta_0(v)=P(0\text{ does not belong to a vacant infinite component at level }v)\). Theorem 1 gives \(C^1\) regularity on \([0,\widehat v)\), with \(\widehat v>0\). Its Section 1 proof, specifically equation (39), gives the stronger local difference-quotient estimate used below.

These are existing primary results. A linear low-intensity rate is already their consequence and is not a new literature claim. The constants here are analytic constants supplied by the primary theorems and the proofs; no numerical value for \(v_1\) or \(\theta_0'(0)\) is asserted.

## 2. A random-box marking proof of a linear upper bound

Fix \(u_0>0\) with \(6u_0\le v_1\). Let \(\nu_g=6\nu_{\rm srw}\), so that \(\nu_g(W_K^*)=\operatorname{cap}_gK\). Sample the *unmarked* trajectory Poisson measure \(\Xi\) with intensity \(u_0\nu_g\). Every atom is a transient two-sided trajectory modulo shift. Each trajectory visits some \(Q_n\); the number visiting a fixed \(Q_n\) is finite almost surely. Since \(W^*=\bigcup_{n\ge1}W_{Q_n}^*\), the cloud is countable and is locally finite in this finite-box sense.

Independently attach to its atoms independent uniform marks on \([0,u_0]\). Retaining atoms with mark at most \(u\) realizes the full ordinary monotone coupling for \(0\le u\le u_0\). This is the marking representation of the product Poisson intensity \(\nu_g(dw^*)\,dt\), not a claim that occupied vertices are independently thinned. Conditional on the entire unmarked cloud, all these marks remain independent. The statement follows first on each finite-measure trajectory region \(W_{Q_n}^*\); the increasing countable exhaustion gives the full-cloud version.

Let \(\mathcal C_\infty^{u_0}\) be the infinite vacant component for the trace of the full cloud. It is a function of the unmarked cloud alone. Define the finite integer random radius and counts
\[
D=\min\{n\ge1:Q_n\cap\mathcal C_\infty^{u_0}\ne\varnothing\},
\qquad N_n=\Xi(W_{Q_n}^*),\qquad N_D=\sum_{n\ge1}N_n\mathbf1_{\{D=n\}}.
\tag{FCR2}
\]
Measurability of infinite-cluster membership follows from the countable intersection of finite connection events. DRS gives \(P(D>n)\le C e^{-n^\eta}\), so \(D<\infty\) almost surely. Each \(N_n\) is Poisson with mean \(\lambda_n=u_0\operatorname{cap}_gQ_n\). The Green lower bound \(g(x,y)\ge c/n\) on \(Q_n\times Q_n\) gives \(\operatorname{cap}_gQ_n\le Cn\): for any \(x\in Q_n\), the actual nonnegative equilibrium charge satisfies \(1=\sum_{y\in Q_n}g(x,y)e_{Q_n}(y)\ge(c/n)\operatorname{cap}_gQ_n\). This uses the Green estimate and equilibrium identity in DRS Section 2.2, with (FCR1). Hence
\[
E N_n^2=\lambda_n+\lambda_n^2\le C_{u_0}(n+n^2).
\tag{FCR3}
\]
No independence between \(D\) and these counts is used. Split according to \(D=1\) and \(2^{k-1}<D\le2^k\), and use Cauchy–Schwarz:
\[
\begin{split}
E N_D
&\le E N_1+\sum_{k\ge1}
   (E N_{2^k}^2)^{1/2}P(D>2^{k-1})^{1/2}\\
&\le \lambda_1+
   C_{u_0}\sum_{k\ge1}2^k
   \exp\{-\tfrac12\,2^{(k-1)\eta}\}<\infty .
\end{split}
\tag{FCR4}
\]
The same calculation only requires summability of \(2^kP(D>2^{k-1})^{1/2}\); for example a polynomial tail exponent strictly greater than two would suffice. The present primary input is stronger.

If no trajectory hitting \(Q_D\) has a retained mark, \(Q_D\) is completely vacant at level \(u\). It is a connected nearest-neighbor box containing 0 and a point of \(\mathcal C_\infty^{u_0}\). The latter remains vacant at level \(u\). A path inside the cleared box and an infinite path in that component therefore connect 0 to infinity at level \(u\).

Define \(q(u)=P(0\notin\mathcal C_\infty^u)=\theta_0(6u)\), with infinite membership interpreted as membership in any infinite vacant component if necessary. Conditional on \(\Xi\), the probability that at least one of the \(N_D\) relevant atoms is retained is \(1-(1-u/u_0)^{N_D}\). Consequently
\[
q(u)\le E[1-(1-u/u_0)^{N_D}]
\le (u/u_0)E N_D\le C u,\qquad 0\le u\le u_0.
\tag{FCR5}
\]
The random radius is chosen before the independent level marks; it is not chosen from the low-level obstacle after conditioning on its marks. There is no independence assertion about the spatial field, no optional-stopping argument, and no exchange of a random domain with its mean.

## 3. The existing \(C^1\) proof gives a quantitative expansion

Use Sznitman's notation only in this paragraph. Choose a fixed \(0<\beta<\widehat v\), so that the uniform no-large-finite-cluster assumption on \([0,\beta]\) holds. Equation (39) of his Section 1 states, uniformly for \(v\in[0,\beta/2]\) and \(0<h\le h_0(\beta)\), that
\[
\left|\theta_0'(v)-\frac{\theta_0(v+h)-\theta_0(v)}{h}\right|
\le C_\beta h^{1/2}.
\]
Take \(v=0\) and use \(\theta_0(0)=0\). Under (FCR1), with
\[
\kappa=6\theta_0'(0),
\]
this gives the actual ordinary-level expansion
\[
q(u)=\kappa u+O(u^{3/2}).
\tag{FCR6}
\]
This remainder is an application of the cited old estimate, not a new regularity theorem. The proof of that estimate, including Lemmas 1–2 and Proposition 1, has been actually read in full; the later variational-problem proofs are not an input.

Let
\[
f(u)=P(0\in\mathcal V^u\text{ and the vacant component of 0 is finite}).
\]
The occupied event and this finite-vacant event partition nonmembership in the infinite component. Since \(P(0\in\mathcal O^u)=1-e^{-au}\), equation (FCR6) gives
\[
f(u)=q(u)-(1-e^{-au})
     =(\kappa-a)u+O(u^{3/2}).
\tag{FCR7}
\]
Nonnegativity alone would only imply \(\kappa-a\ge0\). The next section pays strict positivity.

## 4. A single trajectory creates a positive first-order cavity term

Let \(S=\{\pm e_1,\pm e_2,\pm e_3\}\), \(b=e_1\), and
\[
\mathcal A=\{w^*:S\subseteq\operatorname{range}(w^*),
                      \ 0\notin\operatorname{range}(w^*)\}.
\qquad \rho=\nu_g(\mathcal A).
\tag{FCR8}
\]
The event is measurable: visiting a specified vertex is a countable union of coordinate events, and avoiding 0 a countable intersection; these events are invariant under shifts. Since every trajectory in \(\mathcal A\) hits \(b\),
\[
\rho\le\nu_g(W_{\{b\}}^*)=\operatorname{cap}_g\{b\}=a<\infty.
\]

We prove \(\rho>0\) directly from the actual entrance law, DRS (2.12)–(2.13), taking \(K=\{b\}\). Under \(Q_{\{b\}}\), the forward walk starts at \(b\) with its ordinary simple-walk law, while the independent reversed past starts at \(b\) and is conditioned never to return to \(b\) after time zero; its prefactor is \(e_{\{b\}}(b)=1/G_{\rm srw}(0,0)>0\).

For the reversed past, prescribe its first steps as \(b,2e_1,\ldots,Me_1\). Afterwards require it to avoid \(\{0,b\}\). For large fixed M this last event has positive probability: the union bound and the singleton hitting formula bound its complement by
\[
\frac{G_{\rm srw}(Me_1,0)+G_{\rm srw}(Me_1,b)}
     {G_{\rm srw}(0,0)}\longrightarrow0.
\]
The prescribed finite path has positive probability and avoids both sites after leaving \(b\). It follows that
\[
P_b(H_{\{0\}}=\infty,\ \widetilde H_{\{b\}}=\infty)>0.
\]
After division by \(P_b(\widetilde H_{\{b\}}=\infty)>0\), the reversed-past condition therefore still has positive probability.

For the forward walk, select a finite nearest-neighbor path in \(\mathbb Z^3\setminus\{0\}\), starting at \(b\), visiting all six vertices of S, and ending at a far point z. Such a path exists because the punctured lattice is connected. Explicitly, an occurrence of a path segment \(x,0,y\), with x,y neighbors of 0, can be removed if x=y, replaced by \(x,x+y,y\) if \(y\ne\pm x\), or replaced by \(x,x+e_j,e_j,-x+e_j,-x\) when \(y=-x\), with \(e_j\) perpendicular to x. These replacements avoid 0, proving the required connectivity and allowing the six finite visits to be concatenated. The chosen path has probability \(6^{-\ell}>0\). From a sufficiently far endpoint z the probability of never hitting 0 is positive by the same Green bound. The resulting forward event is thus positive.

The entrance-law product of these two positive events is supported on \(\mathcal A\), proving
\[
0<\rho\le a.
\tag{FCR9}
\]
No iid vertex event or finite-energy property for interlacement vacancies has been used.

The trajectory categories \(\mathcal A\) and \(W_{\{0\}}^*\) are disjoint. Their Poisson counts up to ordinary level u are independent, with means \(u\rho\) and \(ua\). The event of no trajectory hitting 0 and at least one trajectory from \(\mathcal A\) forces 0 to be vacant and all six neighbors occupied, so its vacant component is the singleton \(\{0\}\). Therefore, for every \(u\ge0\),
\[
f(u)\ge e^{-au}(1-e^{-\rho u}).
\tag{FCR10}
\]
Combining (FCR7) with (FCR10) and letting \(u\downarrow0\) proves
\[
\kappa_f:=6\theta_0'(0)-\gamma^{-1}\ge\rho>0,
\qquad
f(u)=\kappa_f u+O(u^{3/2}).
\tag{FCR11}
\]
In particular, finite cavities cannot be declared \(o(u)\) merely because the overall low-level obstacle density tends to zero. This statement concerns the actual ordinary obstacle geometry; it does not by itself estimate any Ising response.

## 5. The coefficient is the intensity of disconnecting single trajectories

For integer \(L\ge1\), let
\[
\begin{split}
q_L(u)&=P(0\text{ is not connected to }\partial Q_L
                   \text{ in }\mathcal V^u\cap Q_L),\\
\mathcal D_L&=\{w^*:0\text{ is not connected to }\partial Q_L
                   \text{ in }Q_L\setminus\operatorname{range}(w^*)\},\\
\kappa_L&=\nu_g(\mathcal D_L),\qquad C_L=\operatorname{cap}_gQ_L.
\end{split}
\tag{FCR12}
\]
An absent origin is counted as disconnected. Connecting to the internal boundary can always be witnessed before first leaving \(Q_L\), so these are finite-box trace events. In particular \(\mathcal D_L\subset W_{Q_L}^*\) and \(\kappa_L\le C_L\le CL\).

The number of trajectories hitting \(Q_L\) at level u is Poisson with mean \(uC_L\). Zero trajectories cannot cause this disconnection. Conditional on exactly one trajectory, its law is \(\nu_g(\,\cdot\cap W_{Q_L}^*)/C_L\). Consequently
\[
q_L(u)=u\kappa_L e^{-uC_L}+r_L(u),
\qquad 0\le r_L(u)\le P(\operatorname{Poi}(uC_L)\ge2)
                           \le \tfrac12 u^2C_L^2.
\]
Since \(\kappa_L\le C_L\) and \(1-e^{-s}\le s\),
\[
|q_L(u)-u\kappa_L|\le\tfrac32u^2C_L^2.
\tag{FCR13}
\]
This is an exact finite-box Poisson expansion with a controlled remainder, not an interchange of infinite intensity and differentiation.

DRS Corollary 1.2, equation (1.4), also applies in \(d=3\) uniformly below the selected fixed small level. A vacant origin that reaches \(\partial Q_L\) but fails to belong to an infinite component has a finite cluster of diameter at least \(L\). After (FCR1), it follows that
\[
0\le q(u)-q_L(u)\le C e^{-cL^\eta},
\qquad 0\le u\le u_*,\quad L\ge1,
\tag{FCR14}
\]
for fixed \(u_*>0,c,\eta\). The constants do not depend on u or L. This is the primary uniform no-large-finite-cluster estimate with its actual small-level range.

The classes \(\mathcal D_L\) increase in L: any path to a larger boundary must meet each smaller boundary. Their union consists of trajectories whose removal either removes 0 or leaves its vacant component finite. Indeed an infinite connected component in the locally finite lattice meets arbitrarily distant boxes; conversely connections to arbitrarily distant boundaries force infinitely many vertices in the component. Denote this union by \(\mathcal D_\infty\).

The coefficient identification can be established before using the existing \(C^1\) result. For every fixed \(L\), (FCR13) and \(q(u)\ge q_L(u)\) give
\[
 \kappa_L\le\liminf_{u\downarrow0}q(u)/u\le C,
\]
where the last bound is the marking estimate (FCR5). Thus the monotone limit \(\kappa_\infty=\lim_L\kappa_L\) is finite. For small \(u>0\), choose
\[
L(u)=\left\lceil [3c^{-1}\log(1/u)]^{1/\eta}\right\rceil .
\]
Equations (FCR13)–(FCR14) give
\[
\left|\frac{q(u)}u-\kappa_{L(u)}\right|
\le C u L(u)^2+C u^{-1}e^{-cL(u)^\eta}\longrightarrow0.
\]
As \(L(u)\to\infty\), the right side tends to zero and \(\kappa_{L(u)}\to\kappa_\infty\). Therefore \(q(u)/u\) has the limit \(\kappa_\infty\). This proves the first-order identification from marking, finite-box Poisson probabilities and the existing DRS tail alone. Continuity of the measure from below, followed by comparison with the already known derivative in (FCR6), yields
\[
\nu_g(\mathcal D_\infty)=\lim_{L\to\infty}\kappa_L
                         =6\theta_0'(0)=\kappa<\infty.
\tag{FCR15}
\]
Every trajectory hitting 0 belongs to every \(\mathcal D_L\). Removing this disjoint class gives the exact finite-cavity coefficient
\[
\kappa_f
=\nu_g\{w^*:0\notin\operatorname{range}(w^*),
       \text{ the component of 0 in }\mathbb Z^3\setminus\operatorname{range}(w^*)
       \text{ is finite}\}
\ge\rho>0.
\tag{FCR16}
\]
This represents the coefficient by the ordinary single-trajectory intensity. The single-trajectory set is permitted to create an arbitrarily large finite cavity; its total intensity is finite by the argument, not by an assumed finite cutoff.

The coefficient also has a quantitative finite-box approximation. From (FCR6), (FCR13) and (FCR14), for all sufficiently small u,
\[
0\le\kappa-\kappa_L
\le C u^{1/2}+C uL^2+C u^{-1}e^{-cL^\eta}.
\]
For large L take \(u=\exp\{-(2c/3)L^\eta\}\). Polynomial factors are absorbed by the extra exponential decay, giving
\[
0\le\kappa-\kappa_L
 =\kappa_f-(\kappa_L-a)
\le C' e^{-c'L^\eta}.
\tag{FCR17}
\]
Enlarging \(C'\) covers the remaining finitely many \(L\). The only regularity estimate used for this quantitative error is the old equation (39); the displayed finite-box identification and its application here are not advertised as a literature novelty.

For an entirely finite formula, write \(\nu_{Q_L}(T)\) for the trace-jump rates in [ORM27][ORM], equation ORM7. The actual Poisson cloud gives \(\nu_{Q_L}(T)=\nu_g\{w^*:\operatorname{range}(w^*)\cap Q_L=T\}\) for nonempty \(T\). Finite avoidance inclusion–exclusion and the single-trajectory first-order term give, explicitly,
\[
 \nu_{Q_L}(T)
 =-\sum_{B\subseteq T}(-1)^{|B|}
       \operatorname{cap}_g\bigl((Q_L\setminus T)\cup B\bigr).
\]
Hence \(\kappa_L\) is the finite sum of these rates over those \(T\) for which 0 cannot reach \(\partial Q_L\) in \(Q_L\setminus T\); \(\kappa_L-a\) restricts this sum further to \(0\notin T\). This proves a finite approximation identity and the error (FCR17); no mathematical enumeration or numerical evaluation has been run.

## 6. One combined source-removal and cavity fee

The following derivation uses the actually fully read frozen [CWC37][CWC] manuscript and published [ORM27][ORM]. Their precise source status is recorded below. In this section \(G_E,G_H\) are the *original zero-field, unit-coupling nearest-neighbor Ising two-point kernels* at \(\beta_c\), defined by increasing finite free volumes. They are distinct from the walk Green function \(g\) in Sections 1–5. Write \(G_H(r,s)=\sum_{x,y}r_xs_yG_H(x,y)\), with ordered pairs and the diagonal retained. For a vertex set \(D\), write \(V_w(D)\) for the induced-graph Ising quadratic sum, with a missing endpoint contributing zero.

### 6.1 Exact conditional quantities imported from CWC37

For finite \(K\subset E\), let \(H=E\setminus K\) retain every vertex, let \(\phi_H\) be its canonical free FK law at \(p=1-e^{-2\beta_c}\), and set \(t=\tanh\beta_c>0\). For a finite even set \(A\), \(I_A\) is the indicator that each open cluster contains an even number of its marks. For \(B\subset K\), \(\partial B\) is the set of vertices of odd degree in \(B\); call \(B\) feasible when it has a finite \(H\)-edge repair \(F\) with \(\partial F=\partial B\). Define
\[
 \begin{aligned}
 D_K(\omega)&=\sum_{B\subset K}t^{|B|}I_{\partial B}(\omega),
 &d_K&=\sum_{B\subset K:\,B\text{ feasible}}t^{|B|},\\
 P(K)&=\bigcup_{\substack{Q\text{ elementary coordinate plaquette}\\
                         \partial_2Q\cap K\ne\varnothing}}
                  (\partial_2Q\setminus K),\\
 \mathsf Q_K&=\{\text{all edges in }P(K)\text{ are open}\},
 &\mathsf J_K&=\{D_K=d_K\}.
 \end{aligned}
\]
Here \(\partial_2Q\) is the four-edge plaquette boundary. CWC10–13 prove that this deterministic finite \(P(K)\) repairs every feasible label, that \(1\le D_K\le d_K\), and that \(\mathsf Q_K\subseteq\mathsf J_K\) with \(\phi_H(\mathsf Q_K)\ge t^{|P(K)|}>0\). The density of the actual full FK law restricted to \(H\) is \(D_K/(\phi_HD_K)\); it is constant on each of these events. This is the precise full-vacuum law used by CWC's comparison. Empty \(K\) uses the whole-space event.

For a nonnegative summable source \(r\), set
\[
 \begin{split}
 \mathsf S_H(\omega;r)&=\sum_{x,y}r_xr_y
                         \mathbf1_{\{x\leftrightarrow_Hy\}},\\
 C^P_K(r)&=\phi_H(\mathsf S_H(r)\mid\mathsf Q_K)
                         -\phi_H\mathsf S_H(r),\\
 C^J_K(r)&=\phi_H(\mathsf S_H(r)\mid\mathsf J_K)
                         -\phi_H\mathsf S_H(r),\\
 C^*_K(r)&=\min\{C^P_K(r),C^J_K(r)\}.
 \end{split}
\]
These are genuine conditional expectations with positive denominators, bounded by \(\|r\|_1^2\). Each connection-kernel increment is nonnegative by association with the increasing conditioning event. Thus \(C^P_K,C^J_K\), and their pointwise minimum, increase under nonnegative source enlargement; no ordering between the two conditional laws is needed. The exact imported CWC19 conclusion, for \(r\) supported in one deterministic component of \(H\), is
\[
 0\le G_E(r,r)-G_H(r,r)\le C^*_K(r).
\]
The full CWC proof of this same-component conclusion, including its fixed-\(K\) free-volume passage, is used at the exact mathematical version whose later adoption-only status mapping is registered in Section 7. The new comparison below concerns the source outside that component.

### 6.2 Combine the discarded source before averaging

Fix deterministic \(0\ne w\ge0\) in \(\ell^1(\mathbb Z^3)\), and write \(V=G_E(w,w)>0\). For a finite vertex obstacle \(O'\), let \(K=K(O')\) be all edges incident to it, \(H=E\setminus K\), \(z=w\mathbf1_{O'^c}\), and \(C_\infty(O')\) the unique infinite deterministic retained component. Its uniqueness follows because the complement of a sufficiently large box containing \(O'\) is connected and unmodified, and every infinite component must reach it. Put
\[
w_\infty=w\mathbf1_{C_\infty(O')},\qquad b=w-w_\infty.
\tag{FCR18}
\]
The source b contains both deleted source and retained finite-component source, on disjoint supports. Since \(0\le w_\infty\le z\) and the Ising kernel is entrywise nonnegative,
\[
G_H(z,z)\ge G_H(w_\infty,w_\infty).
\]
The exact full-source expansion and CWC19 now give
\[
\begin{split}
0\le V-G_H(z,z)
&\le [G_E(w_\infty,w_\infty)-G_H(w_\infty,w_\infty)]
      +2G_E(b,w)-G_E(b,b)\\
&\le C^*_K(w_\infty)+2G_E(b,w)
 \le C^*_K(z)+2G_E(b,w).
\end{split}
\tag{FCR19}
\]
The CWC19 hypothesis holds because \(w_\infty\) is supported in one deterministic retained component; if \(w_\infty=0\), its inequality is immediate. The final step is precisely the source monotonicity established in Section 6.1. The lower bound follows from original ferromagnetic domain monotonicity, together with nonnegative source removal. These remain the original Ising kernels throughout.

Now take any obstacle-measurable **finite** \(O'\subseteq\mathcal O^u\), chosen before its later quenched FK experiment. If x belongs to an infinite component of the full vacant set, that whole component persists in \(O'^c\); by uniqueness for the finite deletion it lies in \(C_\infty(O')\). Therefore
\[
\{x\notin C_\infty(O')\}
\subseteq\{x\text{ is not in an infinite component of }\mathcal V^u\}.
\]
Tonelli, full-obstacle translation invariance, and the unchanged deterministic source yield
\[
E[2G_E(b,w)]
\le2q(u)\sum_xw_x(G_Ew)(x)=2q(u)V.
\tag{FCR20}
\]
This charges the union of source removal and finite cavities once. It does not add another occupied-endpoint fee. The bound is uniform in every such finite obstacle selection and every deterministic nonnegative summable w. Countability of finite lattice subsets and the bounded, positive-denominator quenched kernels established in CWC make these selections and expectations measurable.

Combining (FCR19)–(FCR20),
\[
0\le1-\frac{E V_w(O'^c)}V
\le\frac{E C^*_{K(O')}(w\mathbf1_{O'^c})}V+2q(u).
\tag{FCR21}
\]
The random finite obstacle may depend on the entire actual obstacle field. Its quenched graph and conditioning events are fixed before the subsequent FK sample.

### 6.3 Fixed-source physical exhaustion and the original response measure

For completeness define the full-obstacle quantities that enter the conclusion:
\[
 \begin{split}
 A_w(u)&=\frac{E V_w(\mathcal V^u)}{V_w},
       \qquad V_w=G_E(w,w),\\
 \mathcal H_w(t)&=
 E\!\sum_{x,y\in\mathcal V^t}w_xw_y
      \operatorname{cap}_g\{x,y\}\,G_{\mathcal V^t}(x,y),\\
 \mathcal I_w(u)&=
 V_w-EV_w(\mathcal V^u)-\int_0^u\mathcal H_w(t)\,dt .
 \end{split}
\]
For \(x=y\), the capacity in this formula is the singleton capacity \(a\). ORM3–4 and ORM20 prove that \(\mathcal I_w\) is the continuous nondecreasing cumulative retained-endpoint response, the limit of the integrated actual finite-volume response, with \(0\le\mathcal I_w(u)/V_w\le1-A_w(u)\). This use imports the measure already constructed in ORM; it assumes no pointwise infinite-volume response density or absolute continuity.

For the full obstacle, use \(O_N=\mathcal O^u\cap Q_N\) and the exact CWC4 definition
\[
\mathfrak W_w(u)=\liminf_{N\to\infty}
 \frac{E\min\{C_N^P(w,u),C_N^J(w,u)\}}{V_w}.
\]
Here \(C_N^T(w,u)=C^T_{K(O_N)}(w\mathbf1_{O_N^c})\) for \(T=P,J\); each conditional law is taken in that particular finite obstacle's retained graph. The minimum is taken before the obstacle expectation.

At each fixed \(w,u\), ORM14–15 imply the deterministic, uniform induced-domain error
\[
0\le V_w(O_N^c)-V_w((\mathcal O^u)^c)\le E_N(w)\to0.
\]
Here is the exact bound used for this passage. With \(W=\|w\|_1\) and \(m_N(x)\) the plus magnetization in the full original box \(Q_N\), ORM14–15 give
\[
 0\le V_w(D)-V_w(D\cap Q_N)\le
 E_N(w):=2W\sum_{x\notin Q_N}w_x+
         4W\sum_{x\in Q_N}w_xm_N(x)\longrightarrow0
\]
uniformly over deterministic induced \(D\). Its proof uses the original critical zero-magnetization theorem and a finite heat-bath coupling: the product discrepancy in a retained inner graph is bounded by \(2[m_N(x)+m_N(y)]\), uniformly in the exterior graph and spins. Summability and \(m_N(x)\to0\) then give the displayed limit, with no rate. For \(D_N=O_N^c\) and \(D=(\mathcal O^u)^c\), one has \(D_N\cap Q_N=D\cap Q_N\). The uniform bound plus domain monotonicity therefore gives \(0\le V_w(D_N)-V_w(D)\le E_N(w)\), as claimed.

This complete operative passage is in ORM14–15 and CWC29–30 and was actually read here; the older magnetization paper itself was not newly audited in this batch. Thus the left side of (FCR21) converges to \(1-A_w(u)\). Taking the scalar liminf of its right side, with the pointwise minimum still inside the expectation, gives
\[
\boxed{\quad
0\le\frac{\mathcal I_w(u)}{V_w}
\le1-A_w(u)
\le\mathfrak W_w(u)+2q(u).
\quad}
\tag{FCR22}
\]
The first inequality chain is exactly ORM4's nonnegative integrated retained-response measure. No conditional FK kernel is sent to an infinite all-open or saturation event, no liminf is exchanged with expectation, and no cutoff monotonicity of the conditional increments is asserted.

Combining (FCR6) with (FCR22) yields the source-uniform small-\(u\) cost
\[
2q(u)=12\theta_0'(0)u+O(u^{3/2}).
\tag{FCR23}
\]
In particular for the unchanged original Gaussian source \(w_R(x)=e^{-|x|^2/(2R^2)}\) and every real \(R\to\infty\), at \(u_R=\alpha/R\) for fixed \(\alpha>0\) this fee is \(12\theta_0'(0)\alpha/R+O_\alpha(R^{-3/2})\). The normalizer is the full original \(V_{w_R}\). The cutoff liminf is already taken at each fixed \(w,R,u\); no common cutoff rate \(N(R)\) is inferred. The actual conditional budget \(\mathfrak W_{w_R}(\alpha/R)\) remains unestimated, so this comparison alone supplies no positive response, no response collapse, and no original scaling limit.

## 7. Source reading, formation roles and adoption boundary

The continuation author's actual DRS source reading covered PDF webpage lines 0–673, including the complete Theorem 1.1 and Corollary 1.2, the sup-norm convention, discrete Green and equilibrium formulas, and the full marked-process definition. Additional bounded proof-location snippets and a later reread of Theorem 1.1 were read. The complete 38-page DRS proof was not newly audited. Equations (1.2) and (1.4) are imported as existing primary theorems, with their actual \(d\ge3\) and sufficiently-small-level scope. In particular the first input already states intersection with the infinite component; no unproved cross-scale cluster chain is being substituted for it.

For Sznitman, the introduction through Theorem 1 and complete Section 1 were actually read. In the ETH PDF text coordinates the uninterrupted proof section is lines 375–1380; complete retrieved displays covered lines 359–1042 and 815–1485, with earlier lines 0–161 giving the definitions and Theorem 1. Equation (39) and its surrounding proof were subsequently reread. The later variational sections are not an input. The linear expansion, \(C^1\) regularity and difference-quotient rate are existing results, not new B38 regularity claims.

The complete local source **CWC37** was actually read in LF 1–230 / 231–455, and **ORM27** in LF 1–255, with identities checked by **22:05:18 UTC**. The read CWC version is **42,811 B / 455 LF**, blob **e0ec8d3fa53dc8a41b3757a34232bf7fb0065af9**, SHA256 **7f7c63d844d984bf1a1dc62be32c002653b44d372bf3b6c5de77daa70ba85e29**, [work/conditional-wiring-cavity-bound.md][CWC]. At that reception it was the frozen B37 candidate undergoing its own sole independent review; that historical full reading does not preassert a later verdict or publication. The read ORM version is **22,312 B / 255 LF**, blob **70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c**, SHA256 **a8404386f5d1f804ff9109b7127d15e8171f5320bf6a4f4ee0e3e59228bd5137**, [work/obstacle-response-measure.md][ORM], at its recorded published pin **4903a290a54b0547c9d31fc6ddbceeede021ccf0**. This author did not newly read its separate 314-LF review or every ancestor, and did not personally audit the remote publication. The source record separates this actual local reading from attributed publication metadata.

At **22:16:31 UTC**, the continuation author completed a subsequent source-status reception: all **49 LF** of **batch37-cwc-status-diff.json** and the canonical new paragraphs **LF 3/445** were actually read; reversing exactly those paragraphs reproduced the full initial CWC identity above. The adopted canonical source is **43,498 B / 455 LF**, blob **771c76d6a98d8cf99730c0db1e72f7b01924a608**, SHA256 **0105854b440f03df34c63305c292349c47b19a1900a4cf6c1ea086ae431d088d**, with zero mathematical changes. Root's status record attributes one complete scoped PASS, zero mathematical R1, and both complete author receptions to B37. This author has received that source-status evidence, has not newly read the entire B37 review, and adds zero review votes. The immutable B37 publication pin was not yet registered at this formation checkpoint.

CWC19's conditional same-component comparison and source-monotonicity kernel were directly assessed through its fully written proofs. ORM's fixed-source induced-domain bound, physical exhaustion and integrated response measure were likewise actually read. Operative definitions and estimates were reread in CWC LF 60–173 / 316–352 and ORM LF 1–69 during final formation. An intervening truncated locator search was used only to locate these sections and does not count as full reading. The new combined algebra (FCR19)–(FCR22) is written in full above. No peer GR/LP/QF original main or review is newly audited by reading its reconstruction and source table in CWC; those earlier attributed reads remain CWC's authors' reads.

Root supplied the fixed-box starting estimate, dyadic integrability observations, the combined source charge, the positive isolated-origin trajectory route, and the coefficient-identification and truncation arguments. The continuation author located and actually read the primary inputs, developed the independently marked random-box proof, and completed the entrance-law construction, event measurability, finite-box Poisson proof, finite trace-rate formula and full comparison. Root independently read the cited primary inputs and the earlier scratch version as a contributor; those reads add no independent vote. The continuation author actually read all **104 LF** of root's completed checkpoint, **batch38-root-combined-charge-and-trajectory-coefficient.md** (**10,621 B**, blob **530fffb75ab08d872a00c1f10b026a434e1fc0db**, SHA256 **c0aa149397ac9b66fb57cd8ab4e7813d2b7fe10442bcf98500113392ecda03ed**), and all **310 LF** of the expanded author scratch before completing this candidate. No pre-review B38 formation messages or scratch proof drafts have been sent to the designated future noncontributor reviewer.

[CWC]: ../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/conditional-wiring-cavity-bound.md
[ORM]: ../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/obstacle-response-measure.md

**Freeze/adoption boundary.** The initial B38 candidate, complete source record and freeze were fixed before the sole independent review. The complete review is scoped PASS with zero mathematical R1 and has actually been received by root and the writing author. The published CWC37 input is registered without altering its mathematical content. Only this paragraph and the opening status paragraph differ from the 392 LF mathematical freeze; their exact inverse is recorded. Source-depth, trajectory-law, fixed-source limit-order and original-problem restrictions remain in force. No numerical experiment, enumeration, CAS or proof-assistant calculation supports the mathematical claims. B38 publication awaits the actual remote commit and readback. No other unit is modified. The conditional budget and original Ising conformal-limit problem remain **OPEN**.
