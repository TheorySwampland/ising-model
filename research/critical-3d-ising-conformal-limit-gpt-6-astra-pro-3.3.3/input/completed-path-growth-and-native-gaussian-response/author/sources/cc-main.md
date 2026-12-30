# Actual component contact through physical parity and a half-coupling law

**Unit Ising 3.3.9. Batch 14. Author: component_contact. Date: 2026-10-12 UTC.** Mathematical intake: e7ac6a699f3cf6bf3d5c5ded392327cae8baad10. Published own baseline: 58345c9f1b9f4d0b1bf0fc713d33808713947726. This is a new author manuscript awaiting its designated complete nonauthor review. The complete original problem remains **OPEN**.

The preceding OSR theorem makes the actual one-source physical component escape a growing lattice ball at the original variance field. This manuscript supplies a different scale control: its **positive even physical edges** form a uniformly subcritical decoration, independent of small-field source denominators. Conditional on the actual complete positive support, the remaining parity problem is exactly a ferromagnet with **half the original edge couplings**, the unchanged magnetic field, and an explicit generally nonempty source.

This leads to two quantitative statements about additional odd sources. A positive-support component whose root-adjusted odd-degree set is a singleton has conditional probability at most \(2\sum_C b_z^2\) of carrying at least three ghost-odd sites. Conversely, three well-separated odd-cardinality groups of that support's root-adjusted odd-degree set force three ghost-odd sites, up to an explicit logarithmic-scale error. The frequency of that support geometry under the actual magnetic current is not paid here. These results do not establish a non-Gaussian amplitude.

A separate construction proves that, for the prescribed critical state and every fixed nonnegative \(\ell^1\) field, **every component of a single physical current is finite almost surely**, including the actual one-source and response-root laws. This pays a previously unneeded global component-parity step. It does not assert finiteness for a union of two independent currents or for an infinite homogeneous field.

## 1. The two complementary conditional laws

Let \(H=(V,E)\) be a finite simple free Ising graph, with coefficients \(J_e\ge0\) counted once per unordered pair, a field \(b_z\ge0\) in the Gibbs exponent, and a finite physical source \(B\subseteq V\). The augmented source contains the ghost exactly when \(|B|\) is odd. Put
\[
 w_J(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},\qquad
 u_z=\tanh b_z,\qquad
 \mathbb R_b^B(n)=\frac{w_J(n)u^{\partial n\triangle B}}{Q_B(b)},
 \quad
 Q_B(b)=\sum_n w_J(n)u^{\partial n\triangle B}.
 \tag{CC1}
\]
Here \(u^A=\prod_{z\in A}u_z\), the empty product is one, and only \(Q_B(b)>0\) is used. Zero couplings force zero current. This is exactly the actual physical marginal OSR5, obtained by summing each ghost edge at its specified parity.

For this same current define three edge sets and one vertex set:
\[
 O=\{e:n_e\text{ is odd}\},\qquad
 E_{\rm ev}=\{e:n_e>0\text{ is even}\},\qquad
 F=O\sqcup E_{\rm ev}=\{e:n_e>0\},\qquad D(F)=\partial F.
 \tag{CC2}
\]
The boundary of an edge set is its odd-degree vertex set. Let
\(A_B=\partial n\triangle B=\partial O\triangle B\)
be the actual ghost-odd set. The component \(C_x\) below always uses **all** edges of \(F\), with its marked root retained.

### 1.1 Fixing the odd edge set leaves independent even counts

Sum CC1 at a fixed \(O\). Odd edge series are \(\sinh J_e\); even edge series, including zero, are \(\cosh J_e\). Hence
\[
 \mathbb P(O=\omega)\ \propto\
 \prod_{e\in\omega}\tanh J_e\,
 u^{\partial\omega\triangle B}.
 \tag{CC3}
\]
Conditionally on \(O\), the counts on different edges are independent Poisson series conditioned on their parities. In particular,
\[
 \mathbb P(e\in E_{\rm ev}\mid O)=
 \begin{cases}1-\operatorname{sech}J_e,&e\notin O,\\0,&e\in O.\end{cases}
 \tag{CC4}
\]
One can sample independent \(\xi_e\sim{\rm Bernoulli}(p_e)\), \(p_e=1-\operatorname{sech}J_e\), independently of \(O\), and set
\[
 E_{\rm ev}=\{e\notin O:\xi_e=1\}.
 \tag{CC5}
\]
This is an exact support coupling; the remaining positive even or odd multiplicities can then be sampled from their corresponding positive series. Thus \(E_{\rm ev}\) is stochastically dominated by the independent \(\xi\), **even conditionally on the entire odd edge set**.

The statement survives any further bias or conditioning measurable in \(O\) and a root. This includes conditioning the actual ghost-odd set, the vacuum odd-incidence root prior, and the actual response-root mixture. It does not say that the odd edges themselves are independent.

An equivalent direct check conditions on every other physical count. Write the resulting two nonnegative source factors for even and odd \(n_e\) as \(a,c\). On every positive-probability conditioning,
\[
 \mathbb P(e\in E_{\rm ev}\mid(n_f)_{f\ne e})
 =\frac{(\cosh J_e-1)a}{\cosh J_e\,a+\sinh J_e\,c}
 \le1-\operatorname{sech}J_e.
 \tag{CC6}
\]
If \(a=0\), the numerator vanishes. This calculation includes zero fields and admissible zero-field source sets. It contains no division by a magnetic one-point function.

The conditional parity-Poisson mechanism is classical. Ott's Lemma A.1 gives the associated insertion probability on a prescribed parity, and Lupu–Werner's coupling proof uses the same three edge weights \(1,\sinh J,\cosh J-1\). The new uses below concern their actual source-dependent support and original-scale consequences.

### 1.2 Fixing the complete positive support gives half coupling

Now condition instead on \(F\), with positive probability. Every \(e\in F\) has \(J_e>0\). Sum its positive odd and positive even counts separately, writing \(\delta=E_{\rm ev}\subseteq F\). Since
\[
 \frac{\cosh J_e-1}{\sinh J_e}=\tanh(J_e/2)=:v_e,\qquad
 \partial O=\partial F\triangle\partial\delta,
\]
the conditional law is exactly
\[
 \boxed{\quad
 \mathbb P(E_{\rm ev}=\delta\mid F)
 =\frac{\displaystyle\prod_{e\in\delta}v_e\
                  u^{\Theta\triangle\partial\delta}}
        {W_\Theta(F,u)},\qquad
 \Theta=D(F)\triangle B,\qquad
 W_S(F,u)=\sum_{\zeta\subseteq F}
            \prod_{e\in\zeta}v_e\,u^{S\triangle\partial\zeta}.
 \quad}
 \tag{CC7}
\]
Its normalizer is positive precisely on the support events being conditioned on. On the graph \((V,F)\), let \(\langle\cdot\rangle_{F/2,b}\) be the ordinary ferromagnetic spin law with edge coefficient \(J_e/2\) and the **same** field \(b\). Expansion gives
\[
 \frac{W_S(F,u)}{W_\varnothing(F,u)}
    =\langle\sigma_S\rangle_{F/2,b}.
 \tag{CC8}
\]
Thus CC7 is the physical edge-parity marginal of the genuine half-coupling current with source \(\Theta\), not its vacuum law. In particular, arbitrary-source ratios remain to be controlled.

Both \(W_S\) and CC7 factor over the connected components of \(F\). For \(C=C_x\) under the single source \(B=\{x\}\), the relevant conditional source is
\[
 \Theta_C=D(F)\cap C\ \triangle\{x\}.
 \tag{CC9}
\]
It has odd cardinality on a finite component, but need not be a singleton. The half-coupling map changes neither \(F\) nor \(C_x\); it is a conditional description of the original current.

## 2. A uniform microscopic scale for positive even physical edges

For the original cubic critical coupling, the already reviewed MP2–MP7 contract is
\[
 \beta_c<\beta_*=\frac{51}{200}.
 \tag{CC10}
\]
The adopted proof uses the original FSS normalization and one previously independently checked rational Watson certificate. Neither that program nor its review program is rerun here.

For \(0\le J_e\le\beta_c\),
\[
 p_e=1-\operatorname{sech}J_e
 \le J_e^2/2<\frac{2601}{80000}<\frac1{30}.
 \tag{CC11}
\]
Indeed \((1-\operatorname{sech}s)'=\operatorname{sech}s\tanh s\le s\).
On any nearest-neighbor subgraph of \(\mathbb Z^3\), let \(K_{\rm ev}(z)\) be the component of \(z\) in \(E_{\rm ev}\). There are at most \(6\cdot5^{r-1}\) simple paths of \(r\ge1\) edges from a vertex. CC5 therefore proves
\[
 \boxed{\quad
 \mathbb P\bigl(\text{a simple }E_{\rm ev}\text{ path of }r
                 \text{ edges starts at }z\bigr)
 \le\frac65\,6^{-r},\qquad
 E|K_{\rm ev}(z)|\le1+\frac{6/30}{1-5/30}=\frac{31}{25}.
 \quad}
 \tag{CC12}
\]
The same inequalities hold conditionally on \(O\), or on \(O\) and an admissibly chosen root, with \(z\) then fixed by that information. There is no restriction on \(b\), no retained-variance floor and no intact-core hypothesis.

For a deterministic finite window \(W\), the chance that any even component started in \(W\) leaves its root's radius-\((r-1)\) ball is at most
\[
 \frac65\,|W|\,6^{-r}.
 \tag{CC13}
\]
A component reaching distance \(r\) has such a path. For an original physical window \(W_N=\Lambda_{\lceil LN\rceil}\), with fixed \(L<\infty\), taking
\[
 r_N=\left\lceil\frac{5\log N}{\log6}\right\rceil
 \tag{CC14}
\]
gives an \(O_L(N^{-2})\) error, for every sufficiently large real \(N\), uniformly over all finite outer subgraphs and all admissible magnetic fields and source sets. Each individual even component in the infinite law is finite almost surely by letting \(r\to\infty\); Section 6 justifies that infinite law and the stronger finiteness of the complete single-current component.

This controls an extensive set of physical even edges locally. It does not remove those edges globally, identify \(F\) with \(O\), or bound the diameter of a complete component of \(F\).

## 3. A source-aware conditional path bound

For a fixed realized support \(F\), let \(\gamma\subseteq F\) be a simple path from distinct vertices \(z\) to \(y\). Removing its edges from a subset \(\delta\supseteq\gamma\) gives the exact numerator identity
\[
 \mathbb P(\gamma\subseteq E_{\rm ev}\mid F)
 =\left(\prod_{e\in\gamma}v_e\right)
     \frac{W_{\Theta\triangle\{z,y\}}(F\setminus\gamma,u)}
          {W_\Theta(F,u)}.
 \tag{CC15}
\]
The numerator is at most the same polynomial with all of \(F\) retained. If \(u_z,u_y>0\), GKS in the **half-coupling spin model** gives
\[
 \langle\sigma_\Theta\rangle
 \ge \langle\sigma_{\Theta\triangle\{z,y\}}\rangle
             \langle\sigma_z\sigma_y\rangle
 \ge u_zu_y\,
             \langle\sigma_{\Theta\triangle\{z,y\}}\rangle.
\]
The last step uses nonnegative fields, GKS and
\(\langle\sigma_z\rangle\ge\tanh b_z\). Every source set, including all overlaps of \(\Theta\) with \(z,y\), is handled by symmetric difference. Consequently
\[
 \boxed{\quad
 \mathbb P(\gamma\subseteq E_{\rm ev}\mid F)
 \le\frac1{u_zu_y}\prod_{e\in\gamma}\tanh(J_e/2).
 \quad}
 \tag{CC16}
\]
For paths whose endpoints lie in a region with \(u\ge u_*>0\), the path count and CC10 imply
\[
 \mathbb P\bigl(\text{an }r\text{-edge simple even path starts at }z
                         \mid F\bigr)
 \le \frac65\,u_*^{-2}\left(\frac{51}{80}\right)^r,
 \tag{CC17}
\]
provided the entire radius-\(r\) lattice ball around \(z\) lies in that positive region. All such paths then have their endpoints there. The bound is uniform in the conditioned support and in its generally large source \(\Theta\).

This is distinct from CC12. Conditioning the complete support can strongly bias edge parity; CC17 explicitly pays the two endpoint magnetic factors. A source-free Dobrushin estimate for CC7 would be incorrect.

A two-vertex example makes that cost visible. Take one edge of coefficient \(J>0\), vacuum physical source, and equal \(u=\tanh b\) at its endpoints. Conditional on the edge being positive,
\[
 \mathbb P(E_{\rm ev}=\{e\}\mid F=\{e\})
 =\frac{\tanh(J/2)}{\tanh(J/2)+u^2}\longrightarrow1
 \quad(b\downarrow0).
 \tag{CC18}
\]
Without support conditioning its probability is at most \(1-\operatorname{sech}J\). At \(b=0\), the conditional edge must be even. There is no contradiction between the two bounds, and no uniform small-field conditional Bernoulli domination is claimed.

## 4. From separated support parity to actual extra odd sources

The exact local identity is
\[
 A_B=\Theta\triangle\partial E_{\rm ev}.
 \tag{CC19}
\]
For every **finite complete component** \(K\) of \(E_{\rm ev}\), degree summation gives
\[
 |A_B\cap K|\equiv|\Theta\cap K|\pmod2.
 \tag{CC20}
\]
In particular, the positive-even components transport the support's parity only within themselves. This uses neither the total size nor the possible global parity of a larger infinite component. Section 6 also proves that the larger original single-current component is finite in the localized critical law.

Here is a support-measurable sufficient condition. Fix an integer \(r\ge1\), a finite deterministic window \(W\), a retained root \(x\), and its component \(C=C_x(F)\). Suppose there are pairwise disjoint finite sets
\[
 T_1,\ldots,T_k\subseteq \Theta\cap C\cap W,\qquad
 |T_i|\text{ odd},\qquad
 {\rm dist}_\infty(T_i,(\Theta\cap C)\setminus T_i)>2r.
 \tag{CC21}
\]
Call this event \(\mathcal G_{k,r,W}(F,x;B)\). One can choose the sets by a fixed ordering of the finite subsets of \(W\); existence and the selected witness are measurable in \(F,x,B\). The condition concerns the actual support's odd-degree set. It does not condition on the ghost-odd set that is to be inferred.

If no even component started in \(W\) has a simple \(r\)-edge path, let
\(L_i=\bigcup_{z\in T_i}K_{\rm ev}(z)\).
Each \(L_i\) is finite, lies within \(C\), and is a union of whole even components. The \(L_i\) are disjoint. No \(L_i\) contains a point of \(\Theta\cap C\) outside \(T_i\), because every point reached from a seed is at distance below \(r\). Therefore
\[
 |A_B\cap L_i|\equiv|\Theta\cap L_i|=|T_i|\equiv1\pmod2.
\]
Each \(L_i\) contains at least one actual odd ghost site, all attached to the same original component \(C\). This proves the following two finite inequalities:
\[
 \boxed{\quad
 \mathbb P(|A_B\cap C_x|\ge k)
 \ge \mathbb P(\mathcal G_{k,r,W})-\frac65|W|6^{-r}.
 \quad}
 \tag{CC22}
\]
If the radius-\(r\) enlargement of \(W\) has \(u\ge u_*>0\), CC17 also gives, for almost every conditioned \(F\),
\[
 \boxed{\quad
 \mathbb P(|A_B\cap C_x|\ge k\mid F)
 \ge1-\frac65|W|u_*^{-2}(51/80)^r
 \quad\hbox{on }\mathcal G_{k,r,W}.
 \quad}
 \tag{CC23}
\]
A negative right side is simply uninformative. The exact same conditional statement holds for the response-root mixture after conditioning on \(F,x\); its root prior is constant in this conditioning.

For the one-source law use \(B=\{x\}\), \(k=3\), \(A_B=A_x\) and \(\Theta_C\) from CC9. For the vacuum law use \(B=\varnothing\), \(k=4\); the event then forces a component carrying at least four distinct odd sites. No odd-incidence reweighting has silently replaced the one-source response prior. CC22 also holds under the true odd-incidence root law, with its actual \(B=\varnothing\), by the parity-measurable robustness of CC5. CC23 is not asserted for an additional odd-incidence conditioning.

### Original Schwartz scale

Fix \(0\ne f\ge0\) in real \(\mathcal S(\mathbb R^3)\), every sufficiently large real \(N\), and keep exactly
\[
 w_N(z)=f(z/N),\qquad
 V_N=E_{\mu_{\beta_c}^{\rm f}}\left(\sum_z w_N(z)\sigma_z\right)^2,
 \qquad b_{N,t}(z)=\frac{t\,w_N(z)}{\sqrt{V_N}}.
 \tag{CC24}
\]
The reviewed OSR20–OSR25 interfaces give
\[
 V_N\asymp_f N^3\chi_{\lceil N\rceil},\qquad
 \chi_n\to\infty,\qquad \chi_n\le Cn^2,\qquad
 q_{N,t}:=\sum_z b_{N,t}(z)^2
                 \le C_f t^2/\chi_{\lceil N\rceil}.
 \tag{CC25}
\]
For finite subgraphs the source is restricted while this original denominator is retained. The upper bounds here do not require the intact critical core that OSR needs for its separate escape lower bound.

On any fixed positive interior patch \(U\) of \(f\), let \(W_N\) be its lattice discretization; choose a slightly larger fixed patch on which \(f\ge a_0>0\). For any fixed \(\alpha\ge0\), uniformly for every \(t\ge N^{-\alpha}\), the enlarged patch has
\[
 u_z\ge c_fN^{-5/2-\alpha}
\]
on one deterministic tail. Indeed \(V_N\le C_fN^5\), and it is enough to bound \(\tanh b\) from below at the smallest allowed \(t=N^{-\alpha}\); larger \(t\) only increases it. There is no upper-field restriction in this argument.

Taking
\[
 \widehat r_N=
 \left\lceil\frac{(10+2\alpha)\log N}{\log(80/51)}\right\rceil
 \tag{CC26}
\]
makes \(\widehat r_N=o(N)\) and pays the conditional error in CC23 by \(C_fN^{-2}\). In particular, on \(\mathcal G_{3,\widehat r_N,W_N}\),
\[
 \mathbb R_{b_{N,t}}^{\{x\}}(|A_x\cap C_x|\ge3\mid F)
 \ge1-C_fN^{-2},\qquad t\ge N^{-\alpha}.
 \tag{CC27}
\]
The corresponding conditional response-root statement has the same bound. For all \(t>0\), including arbitrarily smaller fields, the additive estimate CC22 with CC14 remains uniform and has no inverse-field loss.

This is a paid conditional attachment mechanism. It leaves the probability of \(\mathcal G_{3,r,W}\) in the **actual source-dependent support law** as a new geometric input. A growing root path supplies no such three-group probability.

## 5. An actual obstruction for a singleton adjusted support source

On every realized finite positive component \(C=C_x\) with
\[
 \Theta_C=\{z\}
 \tag{CC28}
\]
for some \(z\in C\), the conditional half-coupling law has one physical source. It may have an arbitrary number of cycles and a very large diameter.

The zero-field covariance of the half-coupling spin model on any such graph is bounded by the simple-path kernel. The usual path deletion proof sums a path from the two sources and bounds the remaining even-subgraph partition by the full one. Since every path transmission is at most \(51/400\),
\[
 \sup_z\sum_yG_{C/2,0}(z,y)
 \le1+\frac{6(51/400)}{1-5(51/400)}
 =\frac{451}{145}<4.
 \tag{CC29}
\]
For \(M_b=\sum_{y\in C}b_y\sigma_y\), positivity and symmetry of this kernel give
\({\rm Var}_{C/2,0}(M_b)\le4\sum_C b_y^2\).
GHS along the same nonnegative field ray yields
\[
 L_C(b):=E_{C/2,0}e^{M_b}\le e^{2\sum_Cb_y^2},\qquad
 m_z(C/2,b)\le\sum_y b_yG_{C/2,0}(z,y).
 \tag{CC30}
\]
In the corresponding genuine half-coupling augmented one-source current, the probability of exactly one ghost occurrence is
\[
 \frac{\sum_yb_yG_{C/2,0}(z,y)}
      {L_C(b)m_z(C/2,b)}
 \ge L_C(b)^{-1}\ge e^{-2\sum_Cb_y^2}.
 \tag{CC31}
\]
This is the same explicitly normalized one-occurrence calculation as OSR19, now used in a uniformly summable half-coupling model. Its one-point denominator is positive on a realized CC28 component. The ghost count is odd; at least three odd ghost sites require at least three occurrences. Therefore
\[
 \boxed{\quad
 \mathbb P(|A_x\cap C_x|\ge3\mid F)
 \le1-e^{-2\sum_{z\in C_x}b_z^2}
 \le2\sum_{z\in C_x}b_z^2
 \quad\text{whenever }|\Theta_{C_x}|=1.
 \quad}
 \tag{CC32}
\]
The probability is the original single-current conditional probability because CC7 identifies its physical parity law exactly; the auxiliary half-coupling current supplies only a valid coupling of those parities and ghost counts.

Averaging gives, also for the original response-root law,
\[
 \boxed{\quad
 \mathbb P\bigl(|A_x\cap C_x|\ge3,\ |\Theta_{C_x}|=1\bigr)
 \le2q_{N,t}\le C_f t^2/\chi_{\lceil N\rceil}.
 \quad}
 \tag{CC33}
\]
Thus this contribution vanishes uniformly on every original interval
\(0<t\le T_N\) with \(T_N^2=o(\chi_{\lceil N\rceil})\). It holds on arbitrary finite subgraphs and, by Section 6, in the actual infinite localized-field law. No finite-volume variance lower bound is needed.

A path rooted at one endpoint has \(D(F)=\{x,z\}\), so CC28 holds regardless of its length. More generally, Eulerian positive components have \(\Theta_C=\{x\}\), and components with exactly two odd-degree vertices, one equal to the root, also satisfy CC28. Any number of attached cycles preserves these examples. Long complete components in these classes cannot alone provide a positive extra-source probability on the original interval.

CC33 does not show that those classes have high probability, and the converse class \(|\Theta_C|\ge3\) can contain many nearby parity pairs created by the even decoration. The separated-group condition in Section 4 is stronger and has not had its frequency proved.

## 6. Complete single-current finiteness in the original localized state

This section pays the actual infinite-component issue independently of the logarithmic even-edge bound. All limits first hold at each fixed field and source. No homogeneous nonzero field on infinitely many sites is used.

### 6.1 Vacuum current and the classical FK coupling

On a finite free zero-field graph, sample a vacuum current \(n\) and independent Bernoulli edges with probabilities \(1-e^{-J_e}\). Let \(\omega\) contain every positive current edge and every Bernoulli edge. Its law is exactly free FK with \(q=2\) and edge parameters \(1-e^{-2J_e}\).

Here is a finite expansion fixing all constants relevant to that identification. For a fixed candidate \(\omega\), edges outside \(\omega\) contribute \(e^{-J_e}\) and have zero current. On an edge inside \(\omega\), zero current contributes \(1-e^{-J_e}\), while positive counts keep \(J_e^k/k!\). Enforce even current boundary by \(2^{-|V|}\sum_\sigma\prod_e(\sigma_{e_-}\sigma_{e_+})^{n_e}\). The inside-edge spin factor is
\[
 1-e^{-J_e}+\sum_{k\ge1}\frac{J_e^k}{k!}
                 (\sigma_{e_-}\sigma_{e_+})^k
 =e^{J_e\sigma_{e_-}\sigma_{e_+}}-e^{-J_e}
 =e^{-J_e}(e^{2J_e}-1)
                   1_{\{\sigma_{e_-}=\sigma_{e_+}\}}.
\]
Summing spins gives a common constant times
\[
 2^{k(\omega)}\prod_{e\in\omega}(e^{2J_e}-1),
 \tag{CC34}
\]
which is precisely that FK law. This is the Lupu–Werner Current+Bernoulli=FK coupling, whose complete finite statement and proof were read; it is not claimed as a new identity.

For the prescribed critical cubic state, the already adopted ADCS continuity input is \(m^+(\beta_c)=0\), equivalently the plus-box center magnetization tends to zero. Finite Edwards–Sokal coloring identifies the wired FK connection to the boundary with that plus magnetization; free FK is dominated by wired FK. It follows, by first restricting to a fixed box and then increasing it, that the critical infinite free FK law has no infinite component. More explicitly, the free probability that a fixed vertex connects out of a radius-\(R\) box is bounded by the corresponding wired-box magnetization, which tends to zero. Countability covers all vertices.

The vacuum current has a unique finite-edge limit by the OSR36 generating-function construction at zero field:
\[
 E\prod_{e\in D}s_e^{n_e}
 =E_{\mu_{\beta_c}^{\rm f}}
       \exp\!\left[\sum_{e\in D}J_e(s_e-1)
                    \sigma_{e_-}\sigma_{e_+}\right],
 \qquad 0\le s_e\le1.
\]
The finite vacuum-current/Bernoulli coupling passes on each finite edge set, with the Bernoulli field remaining independent. Its union is the free FK limit. Therefore **all components of the vacuum physical current are finite almost surely**.

### 6.2 Finite sources via a finite parity change, with integrability

Let \(S\subset\mathbb Z^3\) be a fixed finite even set. Choose a finite edge set \(P\) with \(\partial P=S\), for example the symmetric difference of finitely many paths pairing the sources. Every involved original critical coupling is strictly positive. Define the involution \(T_P\) by exchanging
\(2k\leftrightarrow2k+1\) on each edge of \(P\), leaving all other counts unchanged. It changes the source by \(S\).

For a zero-source current define the positive finite-coordinate density
\[
 R_P(n)=\frac{w_J(T_Pn)}{w_J(n)}
 =\prod_{e\in P}
 \begin{cases}
 J_e/(n_e+1),&n_e\text{ even},\\
 n_e/J_e,&n_e\text{ odd}.
 \end{cases}
 \tag{CC35}
\]
In every finite enclosing graph,
\[
 E^{S}_{H,0}\Psi(n)
 =\frac{E^\varnothing_{H,0}[R_P(n)\Psi(T_Pn)]}{G_{H,0}(S)},
 \qquad E^\varnothing_{H,0}R_P=G_{H,0}(S).
 \tag{CC36}
\]
This is a direct weight bijection. The source denominator tends to \(G_c(S)>0\); iterated GKS on the finite set \(P\) bounds it below by \(\prod_{e\in P}G_{H,0}(e_-,e_+)\ge\prod_{e\in P}\tanh J_e>0\), uniformly in the enclosing graph.

The possibly unbounded density is not passed using weak convergence alone. For every fixed \(\lambda>0\),
\[
 E^\varnothing_{H,0}\exp\!\left(\lambda\sum_{e\in P}n_e\right)
 \le\exp\!\left((e^\lambda-1)\sum_{e\in P}J_e\right).
 \tag{CC37}
\]
This follows from the same partition-function ratio with \(J_e\) changed to \(e^\lambda J_e\), bounding the resulting positive spin exponential pointwise. The bound is uniform in the enclosing graph. Since \(R_P\le C_P\prod_{e\in P}(1+n_e)\), it gives uniform integrability of \(R_P\) and of its product with any bounded cylinder function.

The finite \(S\)-source current also has a unique finite-edge limit: insert \(\sigma_S\) in the generating-function numerator and divide by \(G_{H,0}(S)\); finite-edge exponential moments are bounded by the corresponding bound in CC37 divided by this positive denominator. Thus CC36 passes and identifies the full limiting probability measure by its cylinder expectations. It is a finite-coordinate positive reweighting of the vacuum current, followed by \(T_P\).

A finite modification of a locally finite graph all of whose components are finite can only merge finitely many of those components; the result still has every component finite. Absolute continuity under the positive density preserves the vacuum probability-one event. It follows that **every fixed finite-even-source zero-field current has only finite complete physical components**.

### 6.3 A fixed summable field is a countable mixture of those laws

Now fix \(b\ge0\) with \(\sum_zb_z<\infty\) and a finite physical source \(B\), with positive augmented normalizer. A ghost count record \(k=(k_z)\) with finite total count has odd set \(A(k)=\{z:k_z\text{ odd}\}\). Expanding the magnetic exponential gives the positive normalizer
\[
 {\cal Z}_B(b)
 =E_{\mu_{\beta_c}^{\rm f}}
       \left[\sigma_B e^{\sum_zb_z\sigma_z}\right]
 =\sum_{\substack{k:\ \sum k_z<\infty}}
       \left(\prod_z\frac{b_z^{k_z}}{k_z!}\right)
            G_c(A(k)\triangle B).
 \tag{CC38}
\]
Odd-cardinality zero-field correlations are zero. The absolute sum is bounded by
\(e^{\sum b_z}\), so this is a genuinely countable, absolutely convergent series. Vacuum \(B=\varnothing\) has a positive term at \(k=0\). For \(B=\{x\}\) and a nonzero field, one occurrence at any positive field site gives a positive term. The same positivity reasoning covers every admissible finite \(B\).

Give \(k\) probability proportional to the nonnegative summand in CC38. Conditional on \(k\), sample the zero-field physical current with finite even source
\(S=A(k)\triangle B\). This constructs a probability measure on the full physical integer current and the complete ghost record. It is the actual localized-field current: in each finite graph this decomposition is exactly the factorial expansion; each fixed \(k\) source law has the preceding finite-edge limit, and the summable coefficient series permits termwise passage. To make the tail explicit,
\[
 \sum_{k:\exists z\notin L,\ k_z>0}\prod_z\frac{b_z^{k_z}}{k_z!}
 \le e^{\|b\|_1}\sum_{z\notin L}b_z,
\]
while large total-count tails are bounded by the tails of
\(\sum_{j\ge0}\|b\|_1^j/j!\). The fixed positive denominator in CC38 pays normalization. Hence this construction agrees with OSR's finite-edge generating-function law, not a different infinite-volume choice.

Every member of this countable mixture has all components finite by Section 6.2. Therefore
\[
 \boxed{\quad
 \mathbb R_b^B(\text{every complete physical component is finite})=1
 \quad\text{for the prescribed critical state and fixed }b\in\ell^1_+.
 \quad}
 \tag{CC39}
\]
The actual response-root mixture and vacuum odd-incidence bias preserve this event. In particular every root component in CC24 is finite at each fixed real \(N\) and \(t>0\); finite component parity is now valid globally for this **single** current. Under \(B=\{x\}\), the degree sum on \(C_x\) makes \(|A_x\cap C_x|\) odd. Consequently its events \(|A_x\cap C_x|\ge2\) and \(|A_x\cap C_x|\ge3\) agree almost surely.

### 6.4 Passing the quantitative and conditional statements

CC4–CC5 concern any finite collection of physical edge parities and counts. The finite-coordinate current laws converge, and their joint coupling with independent Bernoulli variables does as well. Cylinder identities, followed by a monotone-class argument, preserve the exact conditional independent-even representation in the infinite law. CC12–CC14 therefore hold directly; a path of a fixed number of edges is a finite-coordinate event.

The half-coupling conditional description likewise applies to each finite realized component. Fix a finite vertex set \(C\), a connected internal positive support, and zero counts on its cut edges. The current weight factors into an internal factor and an exterior factor, with the source and field on \(C\) unchanged. This finite-factor identity holds against every bounded exterior cylinder function in an enclosing graph and passes to the fixed-source limit. Summing the internal positive parities gives precisely CC7 on \(C\). A monotone-class extension identifies its conditional law given the complete exterior support. By CC39 and the countability of finite supports, this covers the actual root component almost surely.

For a deterministic finite \(W\), CC17 is uniform over the conditioned components and their source sets. Apply the finite component conditional identities, and use the union bound over \(W\); no full-edge total-variation convergence is required. Thus CC22–CC23 and CC32 hold in the genuine infinite law, with the same constants, and the response-root version follows by conditioning on the actual root.

All constructions are completed at each fixed \(N,t\). The finite inequalities are already pointwise uniform in the parameters specified above, so their all-real-\(N\) and field-window consequences require no moving-parameter thermodynamic exchange. The finiteness theorem gives no uniform bound on the diameter of \(C_x\); it is entirely compatible with OSR's growing-scale escape.

## 7. What has and has not been paid

The independent input is now a pair of microscopic controls on the actual source-dependent current:

- \(E_{\rm ev}\) has a uniform subcritical independent upper coupling, even under parity-based source or root biases. Its maximal radius in an \(O(N)\) window is \(O(\log N)\) with a vanishing explicit error.
- Given the complete support, the source-conditioned parity problem is an exact half-coupling ferromagnet. Its nonempty source denominator is retained, and CC16 pays it with the endpoint magnetic factors. Three separated odd-cardinality support groups therefore produce actual three-odd-source contact with a quantitative conditional probability.

The direct obstruction CC33 excludes long paths and arbitrarily cyclic singleton-adjusted-source components as an amplitude mechanism throughout the original \(T_N^2=o(\chi_N)\) interval. The actual support law may still put positive mass on the more complicated geometry in CC21; no lower bound for that mass has been proved.

Several tempting upgrades are explicitly stopped.

1. Independent positive-even sprinkling does not make the odd edge process, the support \(F\), or its components independent. Contracting microscopic even components does not prove a branching probability for the remaining odd graph.
2. Support conditioning is not harmless. CC18 excludes using the source-free half-coupling percolation bound in place of CC16.
3. Growth of \(C_x\) gives one long connection, not three separated odd-cardinality support groups. Nearby odd-degree defects created by an even edge come in a locally paired pattern; counting all defects without separation does not pay CC21.
4. The finite-component conclusion uses critical \(m^+=0\), a **single** current, finite source changes and a fixed summable field. It is not a theorem for a union of two currents or for a nonzero homogeneous field on the infinite lattice.
5. No positive-frequency CC21 event, response excess, bounded normalized Lee–Yang zero, or positive Binder amplitude has been obtained. The complete fixed pure-power field limit, all real Schwartz mixed moments, non-Gaussian witness, full OS/clustering, smooth separated kernels and complete finite-image Möbius covariance remain open.

The first exploratory decomposition exposed \(\lceil n_e/2\rceil\) on positive edges, yielding conditional transmissions \(J_e/(2\lceil n_e/2\rceil)\). Summing those positive magnitudes exactly replaced that heavier construction by CC7's \(\tanh(J_e/2)\). It is retained here as a route record, not as an additional result or a second independent mechanism. Direct neighboring-edge insertion offers only a \(b_xb_y\) source factor; it did not supply an original-scale positive margin and was not used as a claimed proof.

## Direct source and reading boundary

The author completely read the current remote AGENTS at the pinned intake, ENTRY, input/problem and input/README. AGENTS2 was not read. The complete OSR main and complete designated review were read, including the actual root prior, positive-source scale, intact-core restriction, fixed-\(\ell^1\) construction and stopped infinite-parity upgrade. These are inherited reviewed contracts, not fresh claims to have re-audited all of their primary ancestors.

The additional adopted own ranges are multi-port-budget.md, LF 1–230, containing the complete MP2–MP13 arguments, and [its review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/review-multi-port-budget.md), LF 1–155, covering the original normalization, strict critical bound and relevant path/cavity check. No Watson program was run. source-audit.md was read completely for its exact adopted ADCS critical-continuity contract; its review was read through LF 125 for scope and provenance, not counted as a fresh primary proof of continuity. current-overlap.md was read completely to preserve the distinction between single current, enlarged component, and independent-current overlap. SFR was read through LF 125, with additional ending source paragraphs LF 352–372; the physical/ghost distinction is preserved. Contact and deletion manuscript searches were navigation only and do not count as complete source reads or additional premises.

New primary reading was limited to the needed classical mechanisms:

- Sébastien Ott, *Sharp Asymptotics for the Truncated Two-Point Function of the Ising Model with a Positive Field*, [arXiv:1810.06869v2](https://arxiv.org/pdf/1810.06869v2). Actual printed pp. 6 and 26 were read in text and in cached page images, including the complete Lemma A.1 proof. The latter has the correct positive-even weight \(\cosh J-1\). The already recorded missing subtraction in the p. 6 three-state display was checked again at the original image; CC3–CC7 are derived from factorial weights and do not use that display. The infinite positive-field mixing theorem following A.1 was not adopted.
- Titus Lupu and Wendelin Werner, *A note on Ising random currents, Ising-FK, loop-soups and the Gaussian free field*, [arXiv:1511.05524v1](https://arxiv.org/pdf/1511.05524v1), 17 November 2015; published [DOI 10.1214/16-ECP4733](https://doi.org/10.1214/16-ECP4733). The whole §1 model definition, Current+Bernoulli=FK lemma and its complete proof were read (web LF 11–155; printed pp. 1–3); pp. 2–3 were also viewed from a local rendering. No loop-soup or Gaussian-free-field conclusion from §2 is a premise.
- ADCS, [arXiv:1311.1937](https://arxiv.org/abs/1311.1937), supplies only the already adopted \(m^+(\beta_c)=0\) contract described in source-audit. The new abstract/version check confirms the nearest-neighbor \(d=3\) scope; the requested v2 PDF web endpoint was disabled. This is not represented as a new complete primary audit.

Exact cache identities, retrieved failures, adopted frozen source identities and actual reading ranges are in the [author handoff](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/component-contact.md). No other unit's new theorem was adopted. No mathematical enumeration, simulation, symbolic program or old checker was run; tools performed source retrieval, PDF viewing, and text/identity handling only. All Python execution used uv. Earlier files and all other units remain unchanged.
